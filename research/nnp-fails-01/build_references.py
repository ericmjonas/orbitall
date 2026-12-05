"""Build reference/papers.yaml from the papers the agents listed.

Run it from this folder, in the project's env:

    python build_references.py

Each search page in initial-agent-ask/ ends with a json list of papers. An agent
can get a citation wrong or make one up, so nothing is copied from those lists
except what the agent said about a paper. This script looks every paper up in
Crossref, arXiv, DataCite and OpenAlex, by the IDs the agent gave and by title,
and takes the title, authors, date, journal, DOI and abstract from there. It
says so in the entry when a lookup fails or an ID belongs to another paper.

It writes, in reference/:

- papers.yaml: one entry per paper, with CSL field names (see reference/README.md)
- papers.md: the same papers as a page of links, by area
- identifiers.txt: one DOI or arXiv ID per line, to paste into Zotero

It reads two files that we write by hand, if they exist: reference/areas.yaml
maps each agent's own areas to our tags, and reference/overrides.yaml corrects
single papers. Lookups are saved in reference/.cache/, which Git ignores, so a
second run is fast and asks only for what's new.
"""

import hashlib
import html
import json
import re
import sys
import time
import unicodedata
from collections import Counter
from difflib import SequenceMatcher
from pathlib import Path
from urllib.parse import quote
from xml.etree import ElementTree

import requests
import yaml

from ask_agents import OUT as ASK
from ask_agents import last_json_block, model_text

REFERENCE = Path(__file__).parent / "reference"
CACHE = REFERENCE / ".cache"

# No contact details: we don't put names or addresses in requests.
HEADERS = {"User-Agent": "reference-check/0.1"}

# Seconds to wait before a request that isn't in the cache. arXiv asks for 3.
WAIT = {"crossref": 0.25, "arxiv": 3.0, "datacite": 0.25, "openalex": 0.2, "web": 0.5}

ATOM = {"atom": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
CROSSREF_TYPES = {
    "journal-article": "article-journal",
    "proceedings-article": "paper-conference",
    "posted-content": "article",
    "book-chapter": "chapter",
    "dissertation": "thesis",
}
# The Crossref types we'd rather cite, best first.
PREFERRED = ["journal-article", "proceedings-article", "book-chapter", "posted-content"]
KINDS = {"blog": "post-weblog", "preprint": "article", "conference": "paper-conference"}
SKIPPED_WORDS = {"a", "an", "the", "on", "of", "in", "for", "to", "and", "is", "are"}


class Folded(str):
    """A long string that YAML should write as a folded block."""


def represent_folded(dumper, value):
    return dumper.represent_scalar("tag:yaml.org,2002:str", str(value), style=">")


yaml.add_representer(Folded, represent_folded, Dumper=yaml.SafeDumper)


def fetch(service, url, params=None):
    """GET a URL. Return (status, text), from the cache if we've asked before."""
    full = requests.Request("GET", url, params=params).prepare().url
    saved = CACHE / f"{hashlib.sha256(full.encode()).hexdigest()}.json"
    if saved.exists():
        answer = json.loads(saved.read_text())
        return answer["status"], answer["text"]
    response = None
    for attempt in range(5):
        time.sleep(WAIT[service] * (attempt + 1))
        try:
            response = requests.get(full, headers=HEADERS, timeout=60)
        except requests.RequestException:
            continue
        if response.status_code not in (429, 500, 502, 503, 504):
            break
        retry_after = response.headers.get("Retry-After", "")
        time.sleep(float(retry_after) if retry_after.isdigit() else 10 * (attempt + 1))
    if response is None:
        return 0, ""
    # Keep only definite answers, so that a failure is asked again next time.
    if response.status_code in (200, 404):
        CACHE.mkdir(parents=True, exist_ok=True)
        saved.write_text(
            json.dumps(
                {"url": full, "status": response.status_code, "text": response.text}
            )
        )
    return response.status_code, response.text


def plain(text):
    """Return the text as lowercase letters and digits, to compare titles and names."""
    text = html.unescape(re.sub(r"<[^>]+>", "", str(text or "")))
    text = unicodedata.normalize("NFKD", text)
    text = "".join(char for char in text if not unicodedata.combining(char))
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def tidy(text):
    """Return text from an API without markup, and with single spaces."""
    text = html.unescape(re.sub(r"<[^>]+>", " ", str(text or "")))
    return re.sub(r"\s+", " ", text).strip()


def similar(first, second):
    return SequenceMatcher(None, plain(first), plain(second)).ratio()


def is_same_paper(record, title, families, sure, unsure):
    """Say if a record we looked up is the paper an agent meant.

    A title that is at least `sure` similar is enough. One that is at least
    `unsure` similar also needs one of the agent's authors among the record's.
    """
    score = similar(record["title"], title)
    names = plain(" ".join(record["author_names"])).split()
    shared = any(family in names for family in families)
    return score >= sure or (score >= unsure and shared)


def family_names(authors):
    """Return the plain family names of the first three authors an agent gave."""
    if isinstance(authors, str):
        authors = re.split(r";|,? and |, (?=[A-Z][a-z])", authors)
    families = []
    for name in authors or []:
        name = re.sub(r"\bet al\.?", "", str(name)).strip()
        if not name:
            continue
        family = name.split(",")[0] if "," in name else name.split()[-1]
        families.append(plain(family).split()[-1] if plain(family) else "")
    return [family for family in families[:3] if family]


def claimed_doi(paper):
    """Return the DOI an agent gave, in lowercase, or None. Not arXiv's own DOIs."""
    found = re.search(r"10\.\d{4,9}/[^\s\"<>]+", str(paper.get("doi") or ""))
    if not found:
        return None
    doi = found.group(0).rstrip(".,;)").lower()
    return None if doi.startswith("10.48550/") else doi


def claimed_arxiv(paper):
    """Return the arXiv ID an agent gave, without a version, or None."""
    places = [paper.get("arxiv")]
    places += [
        value
        for value in (paper.get("url"), paper.get("doi"))
        if "arxiv" in str(value or "").lower()
    ]
    for place in places:
        found = re.search(r"(?<!\d)(\d{4}\.\d{4,5})(?:v\d+)?(?!\d)", str(place or ""))
        if found:
            return found.group(1)
    return None


def crossref_record(work):
    """Return the fields we use from a Crossref work."""
    parts = ((work.get("issued") or {}).get("date-parts") or [[]])[0]
    authors = []
    for author in work.get("author") or []:
        if author.get("family"):
            person = {"family": author["family"]}
            if author.get("given"):
                person["given"] = author["given"]
        else:
            person = {"literal": author.get("name", "")}
        authors.append(person)
    abstract = re.sub(
        r"^\s*abstract\b[:.]?\s*", "", tidy(work.get("abstract")), flags=re.IGNORECASE
    )
    relation = work.get("relation") or {}
    published_as = [
        item["id"].lower()
        for item in relation.get("is-preprint-of") or []
        if item.get("id-type") == "doi"
    ]
    return {
        "source": "crossref",
        "kind": work.get("type"),
        "doi": work["DOI"].lower(),
        "title": tidy((work.get("title") or [""])[0]),
        "authors": authors,
        "author_names": [" ".join(person.values()) for person in authors],
        "issued": "-".join(f"{part:02d}" for part in parts if part),
        "container": tidy((work.get("container-title") or [""])[0]),
        "publisher": work.get("publisher"),
        "volume": work.get("volume"),
        "issue": work.get("issue"),
        "page": work.get("page") or work.get("article-number"),
        "abstract": abstract,
        "published_as": published_as[0] if published_as else None,
    }


def crossref_by_doi(doi):
    status, text = fetch(
        "crossref", f"https://api.crossref.org/works/{quote(doi, safe='/')}"
    )
    return crossref_record(json.loads(text)["message"]) if status == 200 else None


def crossref_by_title(title, families):
    """Search Crossref for a title. Return the best record that matches, or None."""
    query = " ".join([title, *families[:1]])
    status, text = fetch(
        "crossref",
        "https://api.crossref.org/works",
        {"query.bibliographic": query, "rows": 8},
    )
    if status != 200:
        return None
    records = [crossref_record(work) for work in json.loads(text)["message"]["items"]]
    records = [
        record
        for record in records
        if record["kind"] in PREFERRED
        and is_same_paper(record, title, families, 0.97, 0.9)
    ]
    records.sort(key=lambda record: PREFERRED.index(record["kind"]))
    return records[0] if records else None


def datacite_by_doi(doi):
    """Look up a DOI that Crossref doesn't have, such as Zenodo's."""
    status, text = fetch(
        "datacite", f"https://api.datacite.org/dois/{quote(doi, safe='/')}"
    )
    if status != 200:
        return None
    fields = json.loads(text)["data"]["attributes"]
    authors = []
    for creator in fields.get("creators") or []:
        if creator.get("familyName"):
            person = {"family": creator["familyName"]}
            if creator.get("givenName"):
                person["given"] = creator["givenName"]
        else:
            person = {"literal": creator.get("name", "")}
        authors.append(person)
    abstracts = [
        tidy(item.get("description"))
        for item in fields.get("descriptions") or []
        if item.get("descriptionType") == "Abstract"
    ]
    return {
        "source": "datacite",
        "kind": "posted-content",
        "doi": doi,
        "title": tidy((fields.get("titles") or [{}])[0].get("title")),
        "authors": authors,
        "author_names": [" ".join(person.values()) for person in authors],
        "issued": str(fields.get("publicationYear") or ""),
        "container": "",
        "publisher": fields.get("publisher"),
        "volume": None,
        "issue": None,
        "page": None,
        "abstract": abstracts[0] if abstracts else "",
        "published_as": None,
    }


def arxiv_records(text):
    """Return the papers in an arXiv API answer, by arXiv ID."""
    records = {}
    for entry in ElementTree.fromstring(text).findall("atom:entry", ATOM):
        link = entry.findtext("atom:id", "", ATOM)
        if "/abs/" not in link:
            continue
        arxiv_id = re.sub(r"v\d+$", "", link.split("/abs/")[1])
        names = [
            tidy(name.text) for name in entry.findall("atom:author/atom:name", ATOM)
        ]
        authors = []
        for name in names:
            given, family = name.rpartition(" ")[::2]
            authors.append(
                {"family": family, "given": given} if given else {"literal": name}
            )
        records[arxiv_id] = {
            "source": "arxiv",
            "arxiv": arxiv_id,
            "title": tidy(entry.findtext("atom:title", "", ATOM)),
            "authors": authors,
            "author_names": names,
            "issued": entry.findtext("atom:published", "", ATOM)[:10],
            "abstract": tidy(entry.findtext("atom:summary", "", ATOM)),
            "journal_doi": (entry.findtext("arxiv:doi", "", ATOM) or "").lower()
            or None,
            "journal_ref": tidy(entry.findtext("arxiv:journal_ref", "", ATOM)),
        }
    return records


def arxiv_by_ids(arxiv_ids):
    """Look up many arXiv IDs, 40 in each request."""
    arxiv_ids = sorted(set(arxiv_ids))
    records = {}
    for start in range(0, len(arxiv_ids), 40):
        some = arxiv_ids[start : start + 40]
        status, text = fetch(
            "arxiv",
            "https://export.arxiv.org/api/query",
            {"id_list": ",".join(some), "max_results": len(some)},
        )
        if status == 200:
            records.update(arxiv_records(text))
    return records


def arxiv_by_title(title, families):
    """Search arXiv for a title. Return the record that matches, or None."""
    status, text = fetch(
        "arxiv",
        "https://export.arxiv.org/api/query",
        {"search_query": f'ti:"{plain(title)}"', "max_results": 5},
    )
    if status != 200:
        return None
    for record in arxiv_records(text).values():
        if is_same_paper(record, title, families, 0.97, 0.9):
            return record
    return None


def openalex_by_doi(doi):
    """Return what OpenAlex adds for a DOI: an abstract, an arXiv ID, a free copy."""
    status, text = fetch("openalex", f"https://api.openalex.org/works/doi:{doi}")
    if status != 200:
        return {}
    work = json.loads(text)
    words = sorted(
        (position, word)
        for word, positions in (work.get("abstract_inverted_index") or {}).items()
        for position in positions
    )
    found = {
        "abstract": tidy(" ".join(word for position, word in words)),
        "free_copy": (work.get("open_access") or {}).get("oa_url"),
    }
    for location in work.get("locations") or []:
        link = f"{location.get('landing_page_url')} {location.get('pdf_url')}"
        match = re.search(r"arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})", link)
        if match:
            found["arxiv"] = match.group(1)
    return found


def read_candidates():
    """Return every paper in the json blocks of the agents' search pages."""
    candidates = []
    for page in sorted(ASK.glob("*/search-*.md")):
        block = last_json_block(model_text(page))
        try:
            papers = json.loads(block.group(1)) if block else None
        except json.JSONDecodeError:
            papers = None
        if not isinstance(papers, list):
            print(f"{page}: no json list of papers at the end", file=sys.stderr)
            continue
        for paper in papers:
            if isinstance(paper, dict) and paper.get("title"):
                paper["agent"] = page.parent.name
                paper["area"] = re.sub(r"^search-\d+-", "", page.stem)
                candidates.append(paper)
    return candidates


def resolve(paper, preprints):
    """Look one candidate up. Return (published record, arXiv record, problems)."""
    title = paper["title"]
    families = family_names(paper.get("authors"))
    who = paper["agent"]
    problems = []
    work = None
    preprint = None

    arxiv_id = claimed_arxiv(paper)
    if arxiv_id:
        record = preprints.get(arxiv_id)
        if record and is_same_paper(record, title, families, 0.85, 0.6):
            preprint = record
        elif record:
            problems.append(f"{who} gave arXiv:{arxiv_id}, which is another paper")
        else:
            problems.append(f"{who} gave arXiv:{arxiv_id}, which arXiv doesn't have")

    doi = claimed_doi(paper)
    if doi:
        record = crossref_by_doi(doi) or datacite_by_doi(doi)
        if record and is_same_paper(record, title, families, 0.85, 0.6):
            work = record
        elif record:
            problems.append(f"{who} gave DOI {doi}, which is another paper")
        else:
            problems.append(f"{who} gave DOI {doi}, which doesn't resolve")

    if work is None and preprint and preprint["journal_doi"]:
        work = crossref_by_doi(preprint["journal_doi"])
    if work is None:
        work = crossref_by_title(title, families)
    if work and work["published_as"]:
        work = crossref_by_doi(work["published_as"]) or work

    extra = openalex_by_doi(work["doi"]) if work else {}
    if work and not work["abstract"]:
        work["abstract"] = extra.get("abstract", "")
        work["abstract_source"] = "openalex" if work["abstract"] else None
    if work:
        work["free_copy"] = extra.get("free_copy")
    if preprint is None and extra.get("arxiv"):
        preprint = arxiv_by_ids([extra["arxiv"]]).get(extra["arxiv"])
    if preprint is None and paper.get("kind") != "blog":
        preprint = arxiv_by_title(title, families)
    return work, preprint, problems


def make_entry(papers, work, preprint, problems, tags):
    """Return one entry for papers.yaml, from every agent's listing of a paper."""
    best = work or preprint
    first = papers[0]
    entry = {"id": None}
    if best:
        entry["type"] = CROSSREF_TYPES.get(best.get("kind"), "article")
        entry["title"] = best["title"]
        entry["author"] = best["authors"]
        entry["issued"] = best["issued"]
    else:
        entry["type"] = KINDS.get(first.get("kind"), "document")
        entry["title"] = tidy(first["title"])
        authors = first.get("authors") or []
        authors = [authors] if isinstance(authors, str) else authors
        entry["author"] = [{"literal": tidy(name)} for name in authors]
        entry["issued"] = str(first.get("year") or "")
    if work:
        for key, field in [
            ("container-title", "container"),
            ("publisher", "publisher"),
            ("volume", "volume"),
            ("issue", "issue"),
            ("page", "page"),
        ]:
            if work.get(field):
                entry[key] = work[field]
        entry["DOI"] = work["doi"]
        entry["URL"] = f"https://doi.org/{work['doi']}"
    elif preprint:
        entry["publisher"] = "arXiv"
        entry["number"] = f"arXiv:{preprint['arxiv']}"
        entry["DOI"] = f"10.48550/arxiv.{preprint['arxiv']}"
        entry["URL"] = f"https://arxiv.org/abs/{preprint['arxiv']}"
    elif first.get("url"):
        entry["URL"] = first["url"]

    abstract, source = "", None
    if preprint and preprint["abstract"]:
        abstract, source = preprint["abstract"], "arxiv"
    elif work and work["abstract"]:
        abstract, source = (
            work["abstract"],
            work.get("abstract_source") or work["source"],
        )
    if abstract:
        entry["abstract"] = Folded(abstract)

    agents = sorted({paper["agent"] for paper in papers})
    custom = {"found_by": agents}
    custom["checked"] = best["source"] if best else "no"
    # A blog post or web page has no record to look up. See if its address opens.
    address = str(entry.get("URL", ""))
    if best is None and address.startswith("http") and fetch("web", address)[0] == 200:
        custom["checked"] = "url"
    if preprint:
        custom["arxiv"] = preprint["arxiv"]
        custom["arxiv_url"] = f"https://arxiv.org/abs/{preprint['arxiv']}"
        if preprint["journal_ref"]:
            custom["arxiv_journal_ref"] = preprint["journal_ref"]
    if work and work.get("free_copy") and not preprint:
        custom["free_copy"] = work["free_copy"]
    if source:
        custom["abstract_source"] = source
    venues = sorted({tidy(paper["venue"]) for paper in papers if paper.get("venue")})
    if venues and not (work and work["container"]):
        custom["venue_as_reported"] = venues
    custom["areas"] = sorted(
        {
            tag
            for paper in papers
            for tag in tags.get(paper["agent"], {}).get(paper["area"], [])
        }
    )
    custom["agent_areas"] = {
        agent: sorted({paper["area"] for paper in papers if paper["agent"] == agent})
        for agent in agents
    }
    evidence = sorted(
        {str(paper["evidence"]) for paper in papers if paper.get("evidence")}
    )
    if evidence:
        custom["evidence"] = evidence[0] if len(evidence) == 1 else "mixed"
    custom["claims"] = {}
    for paper in papers:
        if paper.get("claim") and paper["agent"] not in custom["claims"]:
            custom["claims"][paper["agent"]] = Folded(tidy(paper["claim"]))
    if best is None:
        problems = [
            *problems,
            "not in Crossref or arXiv; everything here is as the agents gave it",
        ]
    if problems:
        custom["problems"] = sorted(set(problems))
    entry["custom"] = custom
    return entry


def cite_key(entry):
    """Return a key such as fu2023forces: first author, year, first real title word."""
    author = (entry["author"] or [{}])[0]
    family = plain(author.get("family") or author.get("literal") or "anon").split()[-1]
    words = [
        word for word in plain(entry["title"]).split() if word not in SKIPPED_WORDS
    ]
    return f"{family}{entry['issued'][:4]}{words[0] if words else ''}"


def link_line(entry):
    """Return one paper as a markdown list item."""
    custom = entry["custom"]
    author = (entry["author"] or [{}])[0]
    name = author.get("family") or author.get("literal") or "Unknown"
    if len(entry["author"]) > 1:
        name += " et al."
    venue = entry.get("container-title") or entry.get("publisher") or ""
    venue = venue or ", ".join(custom.get("venue_as_reported", []))
    title = (
        f"[{entry['title']}]({entry['URL']})" if entry.get("URL") else entry["title"]
    )
    parts = [f"**{title}**", f"{name} ({entry['issued'][:4] or 'no date'})"]
    if venue:
        parts.append(f"*{venue}*")
    if custom.get("arxiv_url") and custom["arxiv_url"] != entry.get("URL"):
        parts.append(f"[arXiv:{custom['arxiv']}]({custom['arxiv_url']})")
    parts.append(f"`{entry['id']}`")
    parts.append("found by " + ", ".join(custom["found_by"]))
    if custom["checked"] == "url":
        parts.append("web page, not a paper")
    if custom["checked"] == "no":
        parts.append("**not confirmed to exist**")
    return "- " + ". ".join(parts) + "."


def write_page(entries, tags):
    """Write papers.md: every paper once under each of its areas."""
    names = tags.get("tags", {})
    confirmed = sum(
        entry["custom"]["checked"] not in ("no", "url") for entry in entries
    )
    lines = [
        "# Papers on where neural network potentials fail",
        "",
        (
            "*`build_references.py` writes this page from [`papers.yaml`](papers.yaml); "
            "don't edit it. See [the reference README](README.md).*"
        ),
        "",
        (
            f"{len(entries)} papers and other sources, {confirmed} of them confirmed in "
            "Crossref, arXiv or DataCite. A paper is listed under each area it belongs to. "
            "The code after each one is its `id` in `papers.yaml`, where its abstract and "
            "what the agents said about it are."
        ),
        "",
    ]
    groups = [
        *names,
        *sorted(
            {tag for entry in entries for tag in entry["custom"]["areas"]} - set(names)
        ),
    ]
    for tag in [*groups, None]:
        chosen = [
            entry
            for entry in entries
            if (
                tag in entry["custom"]["areas"] if tag else not entry["custom"]["areas"]
            )
        ]
        if not chosen:
            continue
        lines += [f"## {names.get(tag, tag) if tag else 'No area yet'}", ""]
        chosen.sort(key=lambda entry: (entry["issued"][:4], entry["id"]), reverse=True)
        lines += [link_line(entry) for entry in chosen]
        lines.append("")
    (REFERENCE / "papers.md").write_text("\n".join(lines))


def main():
    tags = {}
    if (REFERENCE / "areas.yaml").exists():
        tags = yaml.safe_load((REFERENCE / "areas.yaml").read_text()) or {}
    overrides = {}
    if (REFERENCE / "overrides.yaml").exists():
        listed = yaml.safe_load((REFERENCE / "overrides.yaml").read_text()) or []
        overrides = {plain(item["title"]): item for item in listed}

    candidates = []
    for paper in read_candidates():
        change = overrides.get(plain(paper["title"]), {})
        if change.get("drop"):
            continue
        for key in ("doi", "arxiv", "url"):
            if key in change:
                paper[key] = change[key]
        if change.get("note"):
            paper["note"] = change["note"]
        candidates.append(paper)
    print(f"{len(candidates)} listings in the agents' pages", flush=True)

    preprints = arxiv_by_ids(filter(None, map(claimed_arxiv, candidates)))
    # Listings of one paper come together once each is looked up: they share a
    # DOI, or an arXiv ID, or failing both a title.
    found = {}
    for number, paper in enumerate(candidates, start=1):
        work, preprint, problems = resolve(paper, preprints)
        if work:
            key = f"doi:{work['doi']}"
        elif preprint:
            key = f"arxiv:{preprint['arxiv']}"
        else:
            key = f"title:{plain(paper['title'])}"
        group = found.setdefault(key, {"papers": [], "problems": []})
        group["papers"].append(paper)
        group["problems"] += problems
        group["work"] = work or group.get("work")
        group["preprint"] = preprint or group.get("preprint")
        if number % 25 == 0:
            print(f"looked up {number} of {len(candidates)}", flush=True)

    entries = []
    for group in found.values():
        notes = [paper["note"] for paper in group["papers"] if paper.get("note")]
        entry = make_entry(
            group["papers"], group["work"], group["preprint"], group["problems"], tags
        )
        if notes:
            entry["custom"]["notes"] = sorted(set(notes))
        entries.append(entry)

    # Two papers can share a first author, year and title word, so add a letter.
    counts = Counter(cite_key(entry) for entry in entries)
    seen = Counter()
    entries.sort(key=lambda entry: (cite_key(entry), entry["title"]))
    for entry in entries:
        key = cite_key(entry)
        if counts[key] > 1:
            seen[key] += 1
            key += "abcdefghijklmnopqrstuvwxyz"[seen[key] - 1]
        entry["id"] = key

    header = (
        "# Papers on where neural network potentials fail. build_references.py writes\n"
        "# this file; don't edit it. To correct a paper, add it to overrides.yaml and\n"
        "# run the script again. The fields are explained in README.md.\n"
    )
    body = yaml.safe_dump(
        {"references": entries}, sort_keys=False, allow_unicode=True, width=88
    )
    (REFERENCE / "papers.yaml").write_text(header + body)
    write_page(entries, tags)
    identifiers = [
        entry["DOI"] if not entry["DOI"].startswith("10.48550/") else entry["number"]
        for entry in entries
        if entry.get("DOI")
    ]
    (REFERENCE / "identifiers.txt").write_text("\n".join(identifiers) + "\n")

    missing = [entry for entry in entries if entry["custom"]["checked"] == "no"]
    print(f"{len(entries)} papers, {len(missing)} of them not found:")
    for entry in missing:
        print(f"  {entry['id']}: {entry['title']}")


if __name__ == "__main__":
    main()
