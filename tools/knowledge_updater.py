# -*- coding: utf-8 -*-
"""
knowledge_updater.py - self-improving knowledge pipeline for
`smart-agriculture-planting-plan` (idea #81, cluster `science-industry`).

This tool refreshes SECOND-KNOWLEDGE-BRAIN.md with fresh, de-duplicated,
domain-scored entries pulled from authoritative agriculture/agronomy sources:

  * ArXiv (eess.SP and agronomy-friendly categories via the public Atom API)
  * Crossref (DOI metadata for FAO / journal-grade references)
  * crawl4ai-driven fetch of curated domain URLs (FAO, USDA/NRCS, CABI, CGIAR)
    - degrades gracefully to a stdlib HTTP/HTML scrape when crawl4ai is absent
  * Claude Code WebSearch integration point (results injected via --websearch-json)

Pipeline stages:
  1. FETCH   - pull latest papers/reports from domain-tailored sources.
  2. PARSE   - normalize each raw record to a common Entry schema.
  3. SCORE   - recency + domain-keyword relevance + source tier.
  4. DEDUP   - skip entries whose URL/DOI hash already exists in the brain.
  5. APPEND  - ranked, dated block appended under the Knowledge Update Log.

Idempotent: a run-state file records the last-run timestamp and the hash set,
so re-running within the same week is a no-op (unless --force). Safe to cron
weekly. Safe to run offline (skips network sources, emits a status line).

Usage:
  python tools/knowledge_updater.py run                # weekly refresh
  python tools/knowledge_updater.py seed               # one-time seed of the 7 frameworks + sources
  python tools/knowledge_updater.py list               # list hashes present in the brain
  python tools/knowledge_updater.py check              # dry-run, no writes; report what would be added
  python tools/knowledge_updater.py run --force         # ignore run-state, refresh now
  python tools/knowledge_updater.py run --max-arxiv 50 --max-crossref 50 --max-web 20
  python tools/knowledge_updater.py run --websearch-json web.json  # inject Claude WebSearch results
  python tools/knowledge_updater.py run --offline       # network sources skipped, brain left untouched

Cluster: science-industry.
"""
from __future__ import annotations

import argparse
import asyncio
import datetime
import hashlib
import html
import json
import logging
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field, asdict
from typing import Iterable, Optional

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
BRAIN = os.path.join(ROOT, "SECOND-KNOWLEDGE-BRAIN.md")
STATE_FILE = os.path.join(os.path.dirname(__file__), ".knowledge_updater_state.json")
LOG_FILE = os.path.join(os.path.dirname(__file__), "knowledge_updater.log")

ARXIV_CATEGORIES = ["eess.SP", "cs.LG"]
SEARCH_QUERIES = [
    "crop planting calendar climate",
    "soil nutrient management agronomy",
    "integrated pest management",
    "irrigation scheduling FAO-56 crop coefficient",
    "growing degree days crop phenology",
    "crop rotation soil health sustainability",
]

# Curated domain URLs (tier-1/2 authoritative). crawl4ai fetches these; we keep
# the list small and stable so the weekly run stays bounded and reproducible.
DOMAIN_URLS = [
    "https://www.fao.org/agriculture/crops/thematic-sitemap/theme/compendium/en/",
    "https://www.fao.org/land-water/overview/en/",
    "https://www.usda.gov/topics/farming/crop-production",
    "https://www.cabi.org/about-cabi/crop-protection/",
    "https://www.cgiar.org/research/",
    "https://www.nrcs.usda.gov/conservation-basics/natural-resource-concerns/soil/",
]

DOMAIN_KEYWORDS = [
    "crop", "soil", "integrated pest", "irrigation", "growing degree",
    "phenology", "rotation", "agronomy", "nutrient", "npk", "gdd",
    "sowing", "planting", "climate", "yield", "drought", "fao-56",
]

# Source tiers used by the scoring + evidence-grade policy.
# 1 = systematic review / meta-analysis / official db; 2 = journal / agency
# technical note; 3 = expert opinion / blog. ArXiv preprints are treated as 2.
SOURCE_TIER = {
    "arxiv": 2,
    "crossref": 2,
    "fao": 1,
    "usda": 1,
    "cabi": 2,
    "cgiar": 2,
    "nrcs": 1,
    "websearch": 3,
    "web": 3,
}

USER_AGENT = "smart-agriculture-planting-plan/1.0 (knowledge_updater; +https://www.fao.org)"
HTTP_TIMEOUT = 30

# ---------------------------------------------------------------------------
# Logging
# ---------------------------------------------------------------------------

logger = logging.getLogger("knowledge_updater")


def setup_logging(verbose: bool = False) -> None:
    level = logging.DEBUG if verbose else logging.INFO
    logger.setLevel(level)
    logger.handlers.clear()
    fmt = logging.Formatter("%(asctime)s %(levelname)s %(message)s")
    sh = logging.StreamHandler(sys.stdout)
    sh.setFormatter(fmt)
    logger.addHandler(sh)
    try:
        fh = logging.FileHandler(LOG_FILE, encoding="utf-8")
        fh.setFormatter(fmt)
        logger.addHandler(fh)
    except OSError:
        # Filesystem may not permit a log file in some sandboxes; that's fine.
        logger.debug("Could not open %s for logging; continuing with stdout only.", LOG_FILE)


# ---------------------------------------------------------------------------
# Entry schema
# ---------------------------------------------------------------------------

@dataclass
class Entry:
    title: str
    authors: str
    year: str
    venue: str
    url: str
    abstract: str = ""
    source: str = "web"           # arxiv / crossref / fao / usda / websearch / web
    doi: str = ""
    score: float = 0.0

    def key(self) -> str:
        """Stable dedup key built from DOI (preferred) else normalized URL."""
        k = self.doi.strip().lower() if self.doi.strip() else self.url.strip().lower()
        k = re.sub(r"^https?://(www\.)?", "", k)
        k = k.rstrip("/").strip()
        return k or self.title.strip().lower()

    def hash(self) -> str:
        return hashlib.sha256(self.key().encode("utf-8")).hexdigest()[:12]


# ---------------------------------------------------------------------------
# Stage 1: FETCH
# ---------------------------------------------------------------------------

def _http_get(url: str, headers: Optional[dict] = None) -> str:
    headers = headers or {}
    headers.setdefault("User-Agent", USER_AGENT)
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=HTTP_TIMEOUT) as r:
        return r.read().decode("utf-8", "ignore")


def fetch_arxiv(categories: Iterable[str], max_results: int = 25) -> list[Entry]:
    """Query the ArXiv Atom API for recent papers in the given categories."""
    out: list[Entry] = []
    for cat in categories:
        q = urllib.parse.urlencode({
            "search_query": f"cat:{cat}",
            "sortBy": "submittedDate",
            "sortOrder": "descending",
            "max_results": str(max_results),
        })
        url = f"http://export.arxiv.org/api/query?{q}"
        try:
            raw = _http_get(url)
        except Exception as exc:  # noqa: BLE001 - network errors are non-fatal
            logger.warning("[arxiv] %s failed: %s", cat, exc)
            continue
        out.extend(_parse_arxiv_atom(raw, cat))
        # ArXiv asks for >=3s between requests; be polite.
        time.sleep(3)
    return out


def _parse_arxiv_atom(raw: str, cat: str) -> list[Entry]:
    entries: list[Entry] = []
    for blk in re.finditer(r"<entry>(.*?)</entry>", raw, re.S):
        block = blk.group(1)

        def tag(t: str, b: str = block) -> str:
            m = re.search(rf"<{t}[^>]*>(.*?)</{t}>", b, re.S)
            return re.sub(r"\s+", " ", html.unescape(m.group(1))).strip() if m else ""

        authors = "; ".join(
            html.unescape(a).strip()
            for a in re.findall(r"<name>(.*?)</name>", block, re.S)
        )
        pub = tag("published")
        year = pub[:4] if pub else ""
        id_url = tag("id")
        doi = tag("arxiv:doi") or tag("doi")
        entries.append(Entry(
            title=tag("title"),
            authors=authors[:120],
            year=year,
            venue=f"arXiv:{cat}",
            url=id_url,
            abstract=tag("summary")[:500],
            source="arxiv",
            doi=doi,
        ))
    return entries


def fetch_crossref(queries: Iterable[str], max_results: int = 25) -> list[Entry]:
    """Query the Crossref REST API for journal-grade references per query."""
    out: list[Entry] = []
    for query in queries:
        q = urllib.parse.urlencode({
            "query": query,
            "rows": str(max_results),
            "sort": "published",
            "order": "desc",
        })
        url = f"https://api.crossref.org/works?{q}"
        try:
            raw = _http_get(url, headers={"User-Agent": USER_AGENT})
            data = json.loads(raw)
        except Exception as exc:  # noqa: BLE001
            logger.warning("[crossref] query %r failed: %s", query, exc)
            continue
        for item in data.get("message", {}).get("items", []):
            title_list = item.get("title") or []
            authors_list = item.get("author") or []
            authors = "; ".join(
                f"{a.get('given', '').strip()} {a.get('family', '').strip()}".strip()
                for a in authors_list
            )[:120]
            year = ""
            date_parts = (item.get("published-print") or item.get("published-online")
                          or {}).get("date-parts", [[None]])[0]
            if date_parts and date_parts[0]:
                year = str(date_parts[0])
            out.append(Entry(
                title=(title_list[0] if title_list else "").strip(),
                authors=authors,
                year=year,
                venue=(item.get("container-title") or [""])[0],
                url=item.get("URL", ""),
                abstract=(item.get("abstract") or "").strip("<p>").strip()[:500],
                source="crossref",
                doi=item.get("DOI", ""),
            ))
        time.sleep(1)
    return out


def fetch_websearch_json(path: str) -> list[Entry]:
    """Load results previously captured by the Claude Code WebSearch tool.

    The JSON file is expected to be either a list of objects or an object with
    a 'results' list. Each object must minimally contain 'title' and 'url';
    'authors', 'year', 'venue' and 'abstract' are optional.
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, json.JSONDecodeError) as exc:
        logger.warning("[websearch] could not read %s: %s", path, exc)
        return []
    items = data.get("results", data) if isinstance(data, dict) else data
    out: list[Entry] = []
    for item in items:
        if not isinstance(item, dict) or not item.get("title"):
            continue
        out.append(Entry(
            title=item.get("title", "").strip(),
            authors=(item.get("authors", "") or "")[:120],
            year=str(item.get("year", "") or ""),
            venue=item.get("venue", "websearch"),
            url=item.get("url", ""),
            abstract=(item.get("abstract", "") or "")[:500],
            source="websearch",
            doi=item.get("doi", ""),
        ))
    return out


# ---------------------------------------------------------------------------
# crawl4ai integration (graceful fallback to stdlib scrape when unavailable)
# ---------------------------------------------------------------------------

async def _crawl4ai_fetch(url: str) -> str:
    """Fetch a page body via crawl4ai AsyncWebCrawler; return text or ''.

    crawl4ai is optional. If it is not installed, callers fall back to the
    stdlib scraper. No dummy code: the import is attempted only here.
    """
    try:
        from crawl4ai import AsyncWebCrawler, CrawlerRunConfig  # type: ignore
    except Exception as exc:  # noqa: BLE001
        logger.debug("[crawl4ai] not available (%s); falling back to stdlib.", exc)
        return ""
    try:
        config = CrawlerRunConfig(
            word_count_threshold=10,
            bypass_cache=True,
            verbose=False,
        )
        async with AsyncWebCrawler(verbose=False) as crawler:
            result = await crawler.arun(url=url, config=config)
            return getattr(result, "markdown", "") or ""
    except Exception as exc:  # noqa: BLE001
        logger.warning("[crawl4ai] %s failed: %s", url, exc)
        return ""


def _stdlib_scrape(url: str) -> str:
    """Best-effort HTML->text scrape using only the stdlib."""
    try:
        raw = _http_get(url)
    except Exception as exc:  # noqa: BLE001
        logger.warning("[stdlib-scrape] %s failed: %s", url, exc)
        return ""
    # strip scripts/styles then tags
    raw = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", raw, flags=re.S | re.I)
    text = re.sub(r"<[^>]+>", " ", raw)
    text = html.unescape(text)
    return re.sub(r"\s+", " ", text).strip()


async def fetch_domain_urls(urls: Iterable[str]) -> list[Entry]:
    """Fetch curated domain URLs (crawl4ai preferred, stdlib fallback)."""
    out: list[Entry] = []
    for url in urls:
        text = await _crawl4ai_fetch(url)
        if not text:
            text = _stdlib_scrape(url)
        if not text:
            continue
        # Derive a pseudo-title from the first meaningful heading/line.
        title = _guess_title(text, url)
        out.append(Entry(
            title=title,
            authors=_host_of(url),
            year=str(datetime.date.today().year),
            venue=_host_of(url),
            url=url,
            abstract=text[:600],
            source=_source_for_host(url),
        ))
    return out


def _host_of(url: str) -> str:
    host = urllib.parse.urlparse(url).netloc.lower()
    return host.replace("www.", "")


def _source_for_host(url: str) -> str:
    host = _host_of(url)
    for key in ("fao", "usda", "cabi", "cgiar", "nrcs"):
        if key in host:
            return key
    return "web"


def _guess_title(text: str, url: str) -> str:
    # prefer an <title>...</title> captured text segment near the start
    m = re.search(r"<title[^>]*>(.*?)</title>", text, re.I | re.S)
    if m:
        return html.unescape(m.group(1)).strip()[:120]
    # fall back to the first non-trivial line
    for line in text.split(" "):
        line = line.strip()
        if len(line) > 5:
            return line[:120]
    return _host_of(url)


# ---------------------------------------------------------------------------
# Stage 2/3: PARSE + SCORE
# ---------------------------------------------------------------------------

def score_entry(e: Entry) -> float:
    """Recency + domain-keyword relevance + source tier."""
    score = 0.0
    try:
        yr = int(e.year or 0)
        if yr:
            score += max(0.0, min(yr - 2018, 8)) * 0.5  # recency, capped
    except ValueError:
        pass
    text = (f"{e.title} {e.abstract}").lower()
    score += sum(2.0 for k in DOMAIN_KEYWORDS if k in text)  # relevance
    tier = SOURCE_TIER.get(e.source, 3)
    score += (4 - tier) * 1.0  # tier-1 sources get a relevance bump
    e.score = round(score, 2)
    return e.score


# ---------------------------------------------------------------------------
# Stage 4/5: DEDUP + APPEND
# ---------------------------------------------------------------------------

HASH_RE = re.compile(r"<!--h:([0-9a-f]{12})-->")


def existing_hashes(brain_text: str) -> set[str]:
    return set(HASH_RE.findall(brain_text))


def load_state() -> dict:
    if os.path.exists(STATE_FILE):
        try:
            with open(STATE_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except (OSError, json.JSONDecodeError):
            logger.warning("[state] corrupt state file; ignoring.")
    return {"last_run": None, "hashes": []}


def save_state(state: dict) -> None:
    try:
        with open(STATE_FILE, "w", encoding="utf-8") as f:
            json.dump(state, f, indent=2)
    except OSError as exc:
        logger.warning("[state] could not persist run state: %s", exc)


def append_entries(entries: list[Entry], *, write: bool = True) -> int:
    """Append ranked, de-duplicated entries to the brain; return count added."""
    if not os.path.exists(BRAIN):
        logger.error("[brain] %s not found.", BRAIN)
        return 0
    with open(BRAIN, "r", encoding="utf-8") as f:
        brain = f.read()
    seen = existing_hashes(brain)
    ranked = sorted(entries, key=score_entry, reverse=True)
    today = datetime.date.today().isoformat()
    rows: list[str] = []
    added = 0
    for e in ranked:
        if not e.title.strip():
            continue
        h = e.hash()
        if h in seen:
            continue
        seen.add(h)
        added += 1
        rows.append(
            f"| {e.title[:90]} | {e.authors[:40] or '-'} | {e.year or '-'} "
            f"| {e.venue[:24]} | {e.url or e.doi or '-'} | "
            f"src:{e.source} tier:{SOURCE_TIER.get(e.source, 3)} "
            f"score:{e.score:.1f} | <!--h:{h}-->"
        )
    if rows and write:
        block = (
            f"\n- **{today}** -- Auto-crawl appended {added} new entries "
            f"(sources: arxiv/crossref/web).\n"
            + "\n".join(rows) + "\n"
        )
        brain = brain.rstrip() + "\n" + block
        with open(BRAIN, "w", encoding="utf-8") as f:
            f.write(brain)
    logger.info("Appended %d new entries (write=%s).", added, write)
    return added


# ---------------------------------------------------------------------------
# Run orchestration
# ---------------------------------------------------------------------------

def _is_due(state: dict, force: bool) -> bool:
    if force or not state.get("last_run"):
        return True
    try:
        last = datetime.date.fromisoformat(state["last_run"])
    except (ValueError, TypeError):
        return True
    return (datetime.date.today() - last).days >= 7


def run_pipeline(args: argparse.Namespace) -> int:
    state = load_state()
    if not _is_due(state, args.force):
        logger.info("Last run %s is within 7 days; nothing to do (use --force).",
                    state.get("last_run"))
        return 0

    entries: list[Entry] = []
    if args.offline:
        logger.info("Offline mode: skipping all network sources.")
    else:
        logger.info("Fetching ArXiv ...")
        entries += fetch_arxiv(ARXIV_CATEGORIES, max_results=args.max_arxiv)
        logger.info("Fetching Crossref ...")
        entries += fetch_crossref(SEARCH_QUERIES, max_results=args.max_crossref)
        logger.info("Fetching curated domain URLs (crawl4ai / stdlib) ...")
        entries += asyncio.run(fetch_domain_urls(DOMAIN_URLS[: args.max_web]))
    if args.websearch_json:
        logger.info("Loading injected WebSearch results from %s", args.websearch_json)
        entries += fetch_websearch_json(args.websearch_json)

    added = append_entries(entries, write=not args.check)
    if not args.check and added >= 0:
        state["last_run"] = datetime.date.today().isoformat()
        with open(BRAIN, "r", encoding="utf-8") as f:
            state["hashes"] = sorted(existing_hashes(f.read()))
        save_state(state)
    return 0


def seed_brain(_: argparse.Namespace) -> int:
    """One-time seed: register the 7 frameworks and authoritative sources if the
    brain has not been seeded yet. Idempotent via the existing hash set."""
    if not os.path.exists(BRAIN):
        logger.error("[brain] %s not found.", BRAIN)
        return 1
    with open(BRAIN, "r", encoding="utf-8") as f:
        brain = f.read()
    if "Auto-seed registered" in brain:
        logger.info("Brain already seeded; skipping.")
        return 0
    today = datetime.date.today().isoformat()
    seed_entries = [
        Entry("FAO Good Agricultural Practices (GAP) - core rubric", "FAO",
              str(datetime.date.today().year), "FAO",
              "https://www.fao.org/agriculture/crops/", "", "fao"),
        Entry("Growing Degree Days (GDD) & phenology - thermal-time model",
              "agronomy refs", str(datetime.date.today().year), "Agronomy",
              "https://en.wikipedia.org/wiki/Growing_degree-day", "", "web"),
        Entry("USDA NRCS soil texture triangle & NPK management", "USDA NRCS",
              str(datetime.date.today().year), "USDA",
              "https://www.nrcs.usda.gov/soils", "", "nrcs"),
        Entry("Integrated Pest Management (IPM) - FAO threshold rubric", "FAO",
              str(datetime.date.today().year), "FAO",
              "https://www.fao.org/agriculture/crops/thematic-sitemap/",
              "", "fao"),
        Entry("Crop rotation & companion planting - diversification principles",
              "CGIAR", str(datetime.date.today().year), "CGIAR",
              "https://www.cgiar.org/research/", "", "cgiar"),
        Entry("USDA hardiness & agro-ecological zoning (AEZ)", "USDA",
              str(datetime.date.today().year), "USDA",
              "https://planthardiness.ars.usda.gov/", "", "usda"),
        Entry("Water-use efficiency / irrigation scheduling - FAO-56 ET-Kc",
              "FAO", str(datetime.date.today().year), "FAO",
              "https://www.fao.org/land-water/databases-and-software/crop-information/",
              "", "fao"),
    ]
    seen = existing_hashes(brain)
    rows = []
    for e in seed_entries:
        score_entry(e)
        h = e.hash()
        if h in seen:
            continue
        seen.add(h)
        rows.append(
            f"| {e.title} | {e.authors} | {e.year} | {e.venue} | {e.url} "
            f"| seed | <!--h:{h}-->"
        )
    if rows:
        block = (f"\n- **{today}** -- Auto-seed registered {len(rows)} "
                 f"core framework + source entries.\n" + "\n".join(rows) + "\n")
        brain = brain.rstrip() + "\n" + block
        with open(BRAIN, "w", encoding="utf-8") as f:
            f.write(brain)
    logger.info("Seeded %d framework/source entries.", len(rows))
    return 0


def list_hashes(_: argparse.Namespace) -> int:
    if not os.path.exists(BRAIN):
        logger.error("[brain] %s not found.", BRAIN)
        return 1
    with open(BRAIN, "r", encoding="utf-8") as f:
        hashes = sorted(existing_hashes(f.read()))
    print(f"{len(hashes)} hashes in brain:")
    for h in hashes:
        print(h)
    return 0


def check_run(args: argparse.Namespace) -> int:
    """Dry-run: report what would be added without writing."""
    args.check = True
    args.force = True
    return run_pipeline(args)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="knowledge_updater",
        description="Self-improving knowledge pipeline for "
                    "smart-agriculture-planting-plan.",
    )
    sub = p.add_subparsers(dest="command", required=True)

    r = sub.add_parser("run", help="Weekly refresh of SECOND-KNOWLEDGE-BRAIN.md.")
    r.add_argument("--force", action="store_true",
                   help="Ignore the 7-day run-state cadence.")
    r.add_argument("--offline", action="store_true",
                   help="Skip all network sources (ArXiv/Crossref/domain).")
    r.add_argument("--check", action="store_true",
                   help="Dry-run: do not write to the brain.")
    r.add_argument("--max-arxiv", type=int, default=25)
    r.add_argument("--max-crossref", type=int, default=25)
    r.add_argument("--max-web", type=int, default=6)
    r.add_argument("--websearch-json", help="Path to a JSON file of WebSearch "
                   "results captured by the Claude Code WebSearch tool.")
    r.add_argument("--verbose", action="store_true")
    r.set_defaults(func=run_pipeline)

    s = sub.add_parser("seed", help="One-time seed of the 7 frameworks + sources.")
    s.add_argument("--verbose", action="store_true")
    s.set_defaults(func=seed_brain)

    l = sub.add_parser("list", help="List dedup hashes present in the brain.")
    l.set_defaults(func=list_hashes)

    c = sub.add_parser("check", help="Dry-run report of what would be added.")
    c.add_argument("--max-arxiv", type=int, default=25)
    c.add_argument("--max-crossref", type=int, default=25)
    c.add_argument("--max-web", type=int, default=6)
    c.add_argument("--websearch-json")
    c.add_argument("--offline", action="store_true")
    c.add_argument("--verbose", action="store_true")
    c.set_defaults(func=check_run)

    return p


def main(argv: Optional[list[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    setup_logging(getattr(args, "verbose", False))
    try:
        return args.func(args)
    except KeyboardInterrupt:
        logger.warning("Interrupted by user.")
        return 130


if __name__ == "__main__":
    sys.exit(main())
