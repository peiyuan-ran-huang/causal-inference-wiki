"""Find the details of new sources, compare them with the wiki, and keep the queue.

  python scripts/wiki/intake.py lookup <doi, pmid, arXiv number, link or "title"> [...]
  python scripts/wiki/intake.py add <doi, pmid, arXiv number or link> [--note "<text>"]
  python scripts/wiki/intake.py open <number in the queue> [--email <your address>]
  python scripts/wiki/intake.py attach <number in the queue> <file> [--keywords "<short phrase>"]
  python scripts/wiki/intake.py list

`lookup` writes nothing. `add` adds one entry to the queue unless the wiki or the queue has the
source already. `open` downloads a copy only where Europe PMC, arXiv, Crossref (with a Creative
Commons licence) or, if you give an e-mail address for it, Unpaywall names one as open. It asks each
address once, in the plain way; if the site does not hand over a PDF, the script says so and you
download the file yourself. `attach` copies a file that you have into raw/.

The exit code is 0, 1 if `add` finds the source here already, and 2 after an error. `lookup` goes
on with the other items after an error and ends with 2; that nothing is found is no error. `open`
also ends with 2 if it saved nothing and Unpaywall could not be asked.

This is the only script here that uses the network. It sends the identifiers or the title that you
give it, nothing about you or your wiki, and it never stores an e-mail address.
Python 3.9 or later, standard library only.
"""
from __future__ import annotations

import argparse
import datetime
import difflib
import html
import json
import re
import shutil
import sys
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

import wikilib as w

AGENT = "wiki-intake/1.0 (Python urllib)"
MAX_BYTES = 100 * 1024 * 1024
PATH_LIKE = re.compile(r"^(?:[A-Za-z]:[\\/]|[~.]{0,2}[\\/])|\\")
FILE_LIKE = re.compile(r"\.(?:pdf|docx?|txt|html?|md|epub|rtf|odt)$", re.I)
WHOLE_DOI = re.compile(r"^(?:doi:\s*|(?:https?://)?(?:dx\.)?doi\.org/)?(10\.\d{4,9}/\S+)$", re.I)
DOI = re.compile(r"\b10\.\d{4,9}/[^\s\"<>]+", re.I)
ARXIV = re.compile(r"(?:arxiv\.org/(?:abs|pdf)/|arxiv:|^)(\d{4}\.\d{4,5})(?:v\d+)?(?:\.pdf)?$", re.I)


class NotThere(w.WikiError):
    """The service answered that it has no such record."""


class OnlyHttps(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not newurl.startswith("https://"):
            raise w.WikiError(f"{urllib.parse.urlsplit(req.full_url).netloc} led to an address "
                              "without https; not followed")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


OPENER = urllib.request.build_opener(OnlyHttps)


def get(url: str, limit: int = 20 * 1024 * 1024) -> bytes:
    if not url.startswith("https://"):
        raise w.WikiError(f"{url}: only https addresses are used")
    req = urllib.request.Request(url, headers={"User-Agent": AGENT})
    try:
        with OPENER.open(req, timeout=60) as r:
            data = r.read(limit + 1)
    except urllib.error.HTTPError as err:
        raise (NotThere if err.code == 404 else w.WikiError)(
            f"{urllib.parse.urlsplit(url).netloc} answered {err.code}"
            + (" (too many requests; wait a minute)" if err.code == 429 else ""))
    except (urllib.error.URLError, OSError) as err:
        raise w.WikiError(f"{urllib.parse.urlsplit(url).netloc} could not be reached ({err})")
    if len(data) > limit:
        raise w.WikiError(f"{url}: larger than {limit // 1024 // 1024} MB")
    return data


def get_json(url: str):
    try:
        return json.loads(get(url).decode("utf-8"))
    except ValueError:
        raise w.WikiError(f"{urllib.parse.urlsplit(url).netloc} gave an answer that is not JSON")


def clean(s) -> str:
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", str(s or ""))).split())


def kind_of(text: str):
    """("doi" | "pmid" | "pmcid" | "arxiv" | "url" | "title", value) of what the reader gave."""
    t = text.strip()
    link = re.match(r"https?://", t, re.I)
    if not link and (PATH_LIKE.search(t) or Path(t).exists()):
        raise w.WikiError(f"{t}: this is a file on your computer and is not sent anywhere; look up "
                          "the DOI or the title on its first page")
    m = WHOLE_DOI.match(urllib.parse.unquote(t))
    if m and "?" not in t:
        return "doi", re.sub(r"[.,;\]]+$", "", m.group(1)).lower()
    if link:        # what follows ? or # may hold a personal access code; it is used only for a DOI
        parts = urllib.parse.urlsplit(t)
        inner = DOI.search(urllib.parse.unquote(parts.path)) or ARXIV.search(t.split("?")[0].split("#")[0])
        t = t.split("?")[0].split("#")[0] if inner else next(
            (v for vs in urllib.parse.parse_qs(parts.query).values() for v in vs if DOI.match(v)),
            t.split("?")[0].split("#")[0])
    m = ARXIV.search(t)
    if m:
        return "arxiv", m.group(1)
    m = re.search(r"10\.48550/arxiv\.(\d{4}\.\d{4,5})", t, re.I)
    if m:
        return "arxiv", m.group(1)
    m = DOI.search(urllib.parse.unquote(t))
    if m:
        return "doi", re.sub(r"(?:/(?:full|abstract|pdf|epdf))?[.,;)\]]*$", "", m.group(0)).lower()
    m = re.search(r"\bPMC\d+\b", t, re.I)
    if m:
        return "pmcid", m.group(0).upper()
    m = re.fullmatch(r"(?:pmid:?\s*)?(\d{5,8})", t, re.I) or \
        re.search(r"pubmed\.ncbi\.nlm\.nih\.gov/(\d+)", t)
    if m:
        return "pmid", m.group(1)
    if link:
        return "url", t
    if FILE_LIKE.search(t):
        raise w.WikiError(f"{t}: this looks like a file name; look up the DOI or the title on its "
                          "first page")
    return "title", t


# -- the open services --------------------------------------------------------------------------

def crossref_entry(m: dict) -> dict:
    parts = ((m.get("issued") or {}).get("date-parts") or [[None]])[0]
    names = [clean(", ".join(x for x in (a["family"], a.get("given")) if x) if a.get("family") else a.get("name"))
             for a in m.get("author") or []]
    e = {"title": clean((m.get("title") or [""])[0]), "authors": names,
         "year": str(parts[0]) if parts and parts[0] else "",
         "venue": clean((m.get("container-title") or [""])[0]), "doi": str(m.get("DOI", "")).lower()}
    cc = any("creativecommons.org" in str(x.get("URL", "")) for x in m.get("license") or [])
    e["_open"] = [x["URL"] for x in m.get("link") or [] if cc and "pdf" in str(x.get("content-type", ""))]
    return e


def crossref(doi: str) -> dict:
    return crossref_entry(get_json("https://api.crossref.org/works/"
                                   + urllib.parse.quote(doi, safe=""))["message"])


def crossref_title(title: str) -> list:
    q = urllib.parse.urlencode({"query.bibliographic": title, "rows": 25})
    hits = get_json(f"https://api.crossref.org/works?{q}")["message"]["items"]
    # reviews of a manuscript and parts of a paper have records of their own that bear its title
    return [crossref_entry(m) for m in hits if m.get("type") not in ("peer-review", "component")][:5]


def europepmc(query: str) -> dict:
    q = urllib.parse.urlencode({"query": query, "format": "json", "resultType": "core", "pageSize": 1})
    hits = get_json(f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?{q}")
    hits = (hits.get("resultList") or {}).get("result") or []
    if not hits:
        return {}
    r = hits[0]
    names = [clean(", ".join(x for x in (a["lastName"], a.get("initials")) if x) if a.get("lastName")
                   else a.get("fullName") or a.get("collectiveName"))
             for a in (r.get("authorList") or {}).get("author") or []]
    e = {"title": clean(r.get("title")).rstrip("."), "authors": names, "year": str(r.get("pubYear") or ""),
         "venue": clean(((r.get("journalInfo") or {}).get("journal") or {}).get("title")),
         "doi": str(r.get("doi") or "").lower(), "pmid": str(r.get("pmid") or "")}
    urls = (r.get("fullTextUrlList") or {}).get("fullTextUrl") or []
    e["_open"] = [u["url"] for u in urls if r.get("isOpenAccess") == "Y"
                  and u.get("documentStyle") == "pdf" and u.get("availabilityCode") == "OA"]
    return e


def pubmed(pmid: str) -> dict:
    q = urllib.parse.urlencode({"db": "pubmed", "id": pmid, "retmode": "json"})
    r = get_json(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?{q}")
    r = (r.get("result") or {}).get(pmid) or {}
    if not r or r.get("error"):
        return {}
    doi = next((x["value"] for x in r.get("articleids") or [] if x.get("idtype") == "doi"), "")
    year = re.match(r"\d{4}", str(r.get("pubdate") or ""))
    return {"title": clean(r.get("title")).rstrip("."), "authors": [re.sub(r" ([A-Z]{1,4})$", r", \1", clean(a["name"])) for a in r.get("authors") or []],
            "year": year.group(0) if year else "", "venue": clean(r.get("fulljournalname")),
            "doi": doi.lower(), "pmid": pmid, "_open": []}


def surname_first(name: str) -> str:
    """"Mark van der Laan" as "van der Laan, Mark": arXiv gives names in the spoken order."""
    m = re.match(r"^(.+?) ((?:[a-z][a-z'’]* )*\S+)$", name)
    return f"{m.group(2)}, {m.group(1)}" if m else name


def arxiv(number: str) -> dict:
    xml = get("https://export.arxiv.org/api/query?" + urllib.parse.urlencode({"id_list": number})).decode("utf-8")
    entry = re.search(r"<entry>(.*?)</entry>", xml, re.S)
    title = re.search(r"<title[^>]*>(.*?)</title>", entry.group(1), re.S) if entry else None
    year = re.search(r"<published>(\d{4})-", entry.group(1)) if entry else None
    if not title or not year:
        return {}
    return {"title": clean(title.group(1)), "year": year.group(1), "venue": "arXiv",
            "authors": [surname_first(clean(x)) for x in re.findall(r"<name>(.*?)</name>", entry.group(1), re.S)],
            "arxiv_id": number, "_open": [f"https://arxiv.org/pdf/{number}"]}


def details(kind: str, value: str) -> dict:
    """The entry for one identifier, from the services, or an empty one."""
    if kind == "arxiv":
        return arxiv(value)
    if kind == "doi":
        failed = None
        try:
            e = crossref(value)
        except NotThere:
            e = {}
        except w.WikiError as err:
            e, failed = {}, err
        more = europepmc(f'DOI:"{value}"')
        if more.get("doi") != value:
            more = {}
        if not e:
            if failed and not more:     # then nobody can say that there is nothing
                raise failed
            return more
        e["pmid"] = more.get("pmid", "")
        e["_open"] = more.get("_open", []) + e["_open"]
        return e
    if kind == "pmcid":
        return europepmc(f"PMCID:{value}")
    if kind == "pmid":
        e = europepmc(f"EXT_ID:{value} AND SRC:MED")
        return e if e.get("pmid") == value else pubmed(value)
    return {}


# -- comparing with what is there ---------------------------------------------------------------

def plain(title: str) -> str:
    t = unicodedata.normalize("NFKD", title).casefold()
    return " ".join(re.findall(r"[a-z0-9]+", "".join(c for c in t if not unicodedata.combining(c))))


def known(root: Path, e: dict) -> list:
    """Pages and queue entries that are, or look like, the same source."""
    out = []
    here = [(rel, p.fields) for rel, p in w.load_pages(root).items() if p.get("type") == "source"]
    here += [(f"queue entry {n}", x) for n, x in enumerate(w.read_queue(root)[1], 1)]
    for where, f in here:
        same = [i for i in ("doi", "pmid", "arxiv_id") if e.get(i) and
                str(f.get(i) or "").lower().replace("https://doi.org/", "") == str(e[i]).lower()]
        a, b = plain(str(f.get("title") or "")), plain(e.get("title", ""))
        if same:
            out.append((True, f"{where}: same {', '.join(same)}"))
        elif a and b and (a == b or difflib.SequenceMatcher(None, a, b).ratio() > 0.9):
            out.append((False, f"{where}: a very similar title, \"{f.get('title')}\""))
    return out


def show(e: dict) -> str:
    names = e.get("authors") or []
    who = "; ".join(names[:3]) + (" et al." if len(names) > 3 else "")
    ids = "; ".join(f"{i} {e[i]}" for i in ("doi", "pmid", "arxiv_id", "url") if e.get(i))
    return f"{who} ({e.get('year') or 'no year'}). {str(e.get('title')).rstrip('.')}. {e.get('venue') or 'no venue'}. {ids}"


# -- files --------------------------------------------------------------------------------------

def file_name(e: dict, keywords: str, suffix: str) -> str:
    """`Surname - Year - keywords.pdf`, in letters that every system can store."""
    if not e.get("authors") or not re.fullmatch(r"\d{4}", str(e.get("year") or "")):
        raise w.WikiError("the entry lacks its first author or a year of four digits; complete it in "
                          "the queue first")
    first = w.as_list(e["authors"])[0]
    surname = first.split(",")[0] if "," in first else first.split(" ")[0]
    words = keywords or " ".join(str(e["title"]).split()[:8])
    ascii_ = lambda s: re.sub(r"[^A-Za-z0-9 .-]+", " ", "".join(  # noqa: E731
        c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c)))
    known_as = ascii_(surname).strip() or re.sub(r'[\\/:*?"<>|.\s]+', " ", surname).strip() or "Unknown"
    words = " ".join(ascii_(words).split())
    if len(words) > 80:
        words = words[:81].rpartition(" ")[0] or words[:80]
    return f"{known_as} - {e['year']} - {words.strip(' .-')}{suffix}"


def entry_at(root: Path, n: int):
    top, entries, problems = w.read_queue(root)
    if problems:
        raise w.WikiError(f"{w.QUEUE}: {problems[0]}")
    if not 1 <= n <= len(entries):
        raise w.WikiError(f"the queue has no entry {n}")
    return top, entries, entries[n - 1]


def store(root: Path, n: int, data_from, keywords: str, suffix: str) -> str:
    top, entries, e = entry_at(root, n)
    folder = "raw/preprints" if e.get("arxiv_id") and not e.get("doi") else "raw/papers"
    rel = f"{folder}/{file_name(e, keywords, suffix)}"
    path = Path(root) / rel
    if path.exists() or path.is_symlink():
        raise w.WikiError(f"{rel} exists already")
    path.parent.mkdir(parents=True, exist_ok=True)
    data_from(path)
    e["file"] = rel
    if e.get("state") != "drafted":
        e["state"] = "ready"
    w.write_queue(root, top, entries)
    return rel


def cmd_open(root: Path, a) -> int:
    _, _, e = entry_at(root, a.number)
    kind = next(((k, e[f]) for k, f in (("arxiv", "arxiv_id"), ("doi", "doi"), ("pmid", "pmid"))
                 if e.get(f)), None)
    if not kind:
        raise w.WikiError("this entry has no DOI, PMID or arXiv number to ask about")
    urls = details(*kind).get("_open", [])
    code = 0
    if a.email and e.get("doi"):
        try:
            r = get_json(f"https://api.unpaywall.org/v2/{urllib.parse.quote(e['doi'], safe='')}?"
                         + urllib.parse.urlencode({"email": a.email}))
        except w.WikiError as err:
            print(f"  {err}")
            r = {}
            code = 0 if isinstance(err, NotThere) else 2
        best = r.get("best_oa_location") or {}
        urls += [best["url_for_pdf"]] if best.get("url_for_pdf") else []
    for url in dict.fromkeys(u.replace("http://", "https://", 1) for u in urls):
        try:
            data = get(url, MAX_BYTES)
        except w.WikiError as err:
            print(f"  {url}: {err}")
            continue
        if data[:1024].lstrip().startswith(b"%PDF-") and b"%%EOF" in data[-2048:]:
            rel = store(root, a.number, lambda p: w.write_bytes(p, data), "", ".pdf")
            print(f"{rel} saved from {url}\nCheck on its first page that it is the right paper.")
            return 0
        print(f"  {url}: did not hand over a PDF")
    page = f"https://doi.org/{e['doi']}" if e.get("doi") else e.get("url", "")
    print(("No open copy is named by these services." if not urls else "No copy could be saved.")
          + f" Please download it yourself ({page or 'see the entry'}), then run: "
          f"intake.py attach {a.number} <file>")
    return code


def main(argv: list) -> int:
    ap = argparse.ArgumentParser(prog="intake.py", description=__doc__.split("\n")[0])
    ap.add_argument("--root", default=str(w.ROOT), help=argparse.SUPPRESS)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("lookup").add_argument("what", nargs="+")
    p = sub.add_parser("add")
    p.add_argument("what")
    p.add_argument("--note", default="")
    p.add_argument("--even-if-similar", action="store_true")
    p = sub.add_parser("open")
    p.add_argument("number", type=int)
    p.add_argument("--email", default="")
    p = sub.add_parser("attach")
    p.add_argument("number", type=int)
    p.add_argument("file")
    p.add_argument("--keywords", default="")
    sub.add_parser("list")
    a = ap.parse_args(argv)
    root = Path(a.root)
    if a.cmd == "list":
        for n, e in enumerate(w.read_queue(root)[1], 1):
            print(f"{n}. [{e.get('state')}] {show({**e, 'authors': w.as_list(e.get('authors'))})}"
                  + (f" | {e['file']}" if e.get("file") else ""))
        return 0
    if a.cmd == "lookup":
        code = 0
        for what in a.what:
            print(f"\n{what}")
            try:
                kind, value = kind_of(what)
                found = crossref_title(value) if kind == "title" else [details(kind, value)]
            except w.WikiError as err:
                print(f"  {err}")
                code = 2
                continue
            for e in [x for x in found if x.get("title")]:
                print(f"  {show(e)}")
                print("    open copy named: " + ("yes" if e.get("_open") else "no"))
                for _, text in known(root, e):
                    print(f"    already here? {text}")
            if not any(x.get("title") for x in found):
                print("  nothing found" + ("; give the DOI, PMID or arXiv number" if kind == "url" else ""))
            elif kind == "title":
                print("  These are candidates. Compare title, authors and year before you add one.")
        return code
    if a.cmd == "add":
        kind, value = kind_of(a.what)
        if kind in ("title", "url"):
            raise w.WikiError("add needs a DOI, PMID, PMCID or arXiv number; find it with lookup")
        e = details(kind, value)
        if not e.get("title"):
            raise w.WikiError(f"no service knows {kind} {value}")
        same = known(root, e)
        if any(x[0] for x in same) or (same and not a.even_if_similar):
            print("Not added, the source seems to be here already:")
            for _, text in same:
                print(f"  {text}")
            print("If it is another work with a similar title, add --even-if-similar."
                  if not any(x[0] for x in same) else "")
            return 1
        top, entries, problems = w.read_queue(root)
        if problems:
            raise w.WikiError(f"{w.QUEUE}: {problems[0]}")
        e = {k: v for k, v in e.items() if not k.startswith("_") and v}
        e.update(state="to-download", added=datetime.date.today().isoformat())
        e["note"] = " ".join(["details looked up by intake.py in the open services;", *a.note.split()]
                             if a.note else ["details looked up by intake.py in the open services"])
        entries.append(e)
        w.write_queue(root, top, entries)
        print(f"Entry {len(entries)} added: {show(e)}")
        return 0
    if a.cmd == "open":
        return cmd_open(root, a)
    src = Path(a.file).expanduser()
    if not src.is_file():
        raise w.WikiError(f"{a.file}: no such file")
    if src.suffix.lower() == ".pdf" and not src.read_bytes()[:1024].lstrip().startswith(b"%PDF-"):
        raise w.WikiError(f"{a.file} is not a PDF, whatever its name says")
    rel = store(root, a.number, lambda p: shutil.copyfile(src, p), a.keywords, src.suffix.lower())
    print(f"{rel} copied; your own file stays where it is.")
    return 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    try:
        sys.exit(main(sys.argv[1:]))
    except w.WikiError as err:
        print(f"intake.py: {err}", file=sys.stderr)
        sys.exit(2)
