"""Check the wiki for structural faults. Reads only; writes nothing.

  python scripts/wiki/lint.py                 all checks
  python scripts/wiki/lint.py --page <page>   only what concerns this page
  python scripts/wiki/lint.py --check 5,14    only these checks
  python scripts/wiki/lint.py --all           list every finding (default: 20 per check)
  python scripts/wiki/lint.py --json          the findings as JSON

An error is a broken rule and sets exit code 1. A warning is something to look at.
The text from a page's Personal Notes heading to its end is never read, so faults there are not
reported. Python 3.9 or later, standard library only, no network.
"""
from __future__ import annotations

import argparse
import datetime
import json
import posixpath
import re
import sys
from collections import defaultdict
from pathlib import Path

import pages as pg
import wikilib as w

CHECKS = {
    1: "Frontmatter: fields and values; the title above the text",
    2: "Source pages have an identifier",
    3: "Links between methods and what they assume, use or estimate go both ways",
    4: "Pages that no other page links to",
    5: "Links and anchors that lead nowhere",
    7: "Status and the fields it needs",
    9: "Placeholders and to-do notes",
    10: "Similar page names without a dictionary row",
    13: "Keys in `sources:` belong to a source page",
    14: "Index and map agree with the pages",
    16: "Pictures exist",
    21: "Pages changed after their last check",
    22: "Queue and pages that wait for a check",
    23: "Relation words in Connections",
    24: "Sources cited in the text are listed in `sources:`",
    25: "Pages whose sources changed after their last check",
    26: "Status banner agrees with the status",
}
# numbers of the private working copy's checks that have no counterpart here, and why
LEFT_OUT = {
    6: "drift of terms: needs reading, so /audit does it (question 3)",
    8: "progress of the private wiki's own project plan: there is no such plan here",
    11: "age of the maintainer's own confidence ratings: the public pages do not carry them",
    12: "pages written under an older schema: no version of the public rules so far asks for a change of existing pages",
    15: "form of the index rows: part of check 14, which compares the index with a fresh one",
    17: "list of a page's extracted pictures: such lists are not published",
    18: "number of pictures against that list: the same",
    19: "that list against the PDF: neither is published",
    20: "size of the private wiki's rule file: a budget of its own set-up",
}
# tags with their own spelling; every other tag is all lower or all upper case in each part
OWN_SPELLING = {"SuperLearner", "PSweight", "PStrata", "UK-Biobank", "Project-Viva", "Botswana",
                "Sub-Saharan-Africa", "Cox-regression", "Monte-Carlo", "Markov-equivalence",
                "Bayesian"}
PLACEHOLDER = re.compile(r"\b(TBD|FIXME|TODO|PLACEHOLDER)\b")
RELATED_ONLY = ("Connections", "See also", "Open Questions", "Wiki Log", "Further reading",
                "Knowledge Conflict", "Figures")
DEPENDS = ("uses", "assumes", "depends-on", "extends", "grounds", "signalled-by",
           "operationalized-by")
RULE_FILES = ("README.md", "CLAUDE.md", "AGENTS.md")


class Lint:
    def __init__(self, root: Path):
        self.root = Path(root)
        self.found = defaultdict(list)          # check number: (level, page, text)
        self.pages, self.unread = {}, []
        for rel in w.page_paths(root):
            try:
                self.pages[rel] = w.Page(root, rel)
            except w.WikiError as err:
                self.error(1, rel, str(err).split(": ", 1)[-1])
        self.links = {rel: w.links(p.head, rel) for rel, p in self.pages.items()}
        self.by_key = defaultdict(list)
        for rel, p in self.pages.items():
            if p.get("type") == "source" and p.get("citation_key"):
                self.by_key[str(p.get("citation_key"))].append(rel)
        self.anchor_cache = {}
        self.unseen = 0

    def error(self, n, page, text):
        self.found[n].append(("error", page, text))

    def warn(self, n, page, text):
        self.found[n].append(("warning", page, text))

    # -- single pages ------------------------------------------------------------------------

    def check_1(self):
        for rel, p in self.pages.items():
            for x in p.problems:
                self.error(1, rel, x)
            if p.odd_cut:
                self.error(1, rel, f"line {p.notes_at} names Personal Notes and is not the heading "
                                   "`## Personal Notes`; the tools read nothing from there on")
            if not p.fields:
                continue
            for name in ("title", "type", "tags", "created", "last_updated", "status"):
                if not p.get(name):
                    self.error(1, rel, f"the field {name} is missing or empty")
            if "sources" not in p.fields:
                self.error(1, rel, "the field sources is missing (an empty list is `[]`)")
            for name, allowed in (("type", tuple(w.TYPE_DIRS)), ("status", w.STATUSES)):
                if p.get(name) and p.get(name) not in allowed:
                    self.error(1, rel, f"{name}: {p.get(name)!r} is not one of the allowed values")
            t = p.get("type")
            if t in w.TYPE_DIRS and rel.split("/")[1] != w.TYPE_DIRS[t]:
                self.error(1, rel, f"a {t} page belongs in wiki/{w.TYPE_DIRS[t]}/")
            need = {"source": ("citation_key", "study_design"), "method": ("paradigm",),
                    "assumption": ("paradigm",), "dag": ("paradigm",)}.get(t, ())
            if t == "entity" and "software" in w.as_list(p.get("tags")):
                need = ("version_date",)
                if not p.get("software_version"):
                    self.warn(1, rel, "software page without software_version (right only if the "
                                      "publisher gives no version)")
            for name in need:
                if not p.get(name):
                    self.error(1, rel, f"a {t} page needs the field {name}")
            for name, allowed in (("study_design", w.STUDY_DESIGNS), ("paradigm", w.PARADIGMS),
                                  ("estimand", w.ESTIMANDS),
                                  ("confidence_in_my_understanding", w.CONFIDENCE)):
                for v in w.as_list(p.get(name)):
                    if v not in allowed:
                        self.warn(1, rel, f"{name}: {v!r} is not one of the listed values")
            for name in ("created", "last_updated", "audited_on", "cross_model_verified_on",
                         "version_date"):
                v = p.get(name)
                if v and not self.day(v):
                    self.error(1, rel, f"{name}: {v!r} is not a date YYYY-MM-DD")
            for name in ("tags", "sources"):
                if name in p.fields and not isinstance(p.get(name), list):
                    self.error(1, rel, f"{name} must be a list")
            for tag in w.as_list(p.get("tags")):
                parts = [x for x in re.split(r"[-_/ ]", tag) if x]
                if tag not in OWN_SPELLING and any(x not in (x.lower(), x.upper()) for x in parts):
                    self.warn(1, rel, f"tag {tag!r}: write words lower case and abbreviations "
                                      "upper case (a name keeps its own spelling)")
            if rel.startswith("wiki/sources/") and not posixpath.basename(rel).startswith("src-"):
                self.error(1, rel, "the file name of a source page starts with src-")
            if not any(k > p.body_at and re.match(r" {0,3}#[ \t]+\S", x)
                       for k, x, _ in w.visible_lines(p.head)):
                self.error(1, rel, "no title: a line `# <title>` stands above the text")
            if p.notes_at is None:
                self.warn(1, rel, "no `## Personal Notes` heading at the end")

    @staticmethod
    def day(v):
        try:
            return datetime.date.fromisoformat(str(v)) if re.fullmatch(r"\d{4}-\d\d-\d\d", str(v)) else None
        except ValueError:
            return None

    def check_2(self):
        def has(rel):
            return any(self.pages[rel].get(i) for i in w.IDENTIFIERS)
        for rel, p in self.pages.items():
            if p.get("type") != "source" or has(rel):
                continue
            parents = [r for k in w.as_list(p.get("sources")) for r in self.by_key.get(k, ()) if r != rel]
            if not any(has(r) for r in parents):
                self.error(2, rel, "no identifier (" + ", ".join(w.IDENTIFIERS) + ") on the page or "
                                   "on a source it names in `sources:`")

    def check_7(self):
        need = {"audit-passed": ("audit_scope", "audited_on", "audited_by")}
        need["cross-verified"] = need["audit-passed"] + ("cross_model_verified_by",
                                                         "cross_model_verified_on")
        for rel, p in self.pages.items():
            st = p.get("status")
            for name in need.get(st, ()):
                if not p.get(name):
                    self.error(7, rel, f"status {st} needs the field {name}")
            if st == "draft":
                for name in need["cross-verified"]:
                    if p.get(name):
                        self.error(7, rel, f"a draft must not carry the field {name}")
            if st == "audit-passed" and p.get("cross_model_verified_by"):
                self.error(7, rel, "an audit-passed page must not carry cross_model_verified_by")
            sup = str(p.get("superseded_by") or "")
            if st == "archived":
                if not sup:
                    self.error(7, rel, "an archived page needs the field superseded_by")
                elif (sup if sup.endswith(".md") else sup + ".md") not in self.pages:
                    self.error(7, rel, f"superseded_by: {sup} is not a page")
            elif sup:
                self.error(7, rel, f"superseded_by is set but the status is {st}")

    def check_9(self):
        for rel, p in self.pages.items():
            for name, value in p.fields.items():
                for v in w.as_list(value):
                    if PLACEHOLDER.search(v):
                        self.warn(9, rel, f"{name}: {v}")
            for k, _, masked in w.visible_lines(p.head):
                if k > p.body_at and re.search(r"<!--\s*(TODO|FIXME|TBD)", masked, re.I):
                    self.warn(9, rel, f"line {k}: to-do note")

    def check_16(self):
        for rel in self.pages:
            for x in self.links[rel]:
                if x.image and x.target == "..":
                    self.error(16, rel, f"line {x.line}: picture {x.url} lies outside the repository")
                elif x.image and x.target and not (self.root / x.target).is_file():
                    self.error(16, rel, f"line {x.line}: picture {x.url} does not exist")

    def check_26(self):
        for rel, p in self.pages.items():
            if p.problems:
                continue
            body = [x for x in p.body.split("\n") if x.strip()]
            m = re.match(r"^> \*\*Status: ([a-z-]+)\.\*\*", body[0]) if body else None
            if not m:
                self.error(26, rel, "the first line under the frontmatter is not the status banner")
            elif m.group(1) != p.get("status"):
                self.error(26, rel, f"the banner says {m.group(1)}, the frontmatter {p.get('status')}")
            else:
                try:
                    want = pg.banner(p, p.fields, self.root)
                except (KeyError, w.WikiError):
                    continue            # check 7 names the missing field
                if want != body[0]:
                    self.warn(26, rel, "the wording of the banner differs from what the fields say")

    # -- links -------------------------------------------------------------------------------

    def check_3(self):
        to = {rel: {x.target for x in ls if x.target} for rel, ls in self.links.items()}
        for rel, p in self.pages.items():
            if p.get("type") != "method":
                continue
            for t in sorted(to[rel] - {rel}):
                other = self.pages.get(t)
                if other is None:
                    continue
                kind = other.get("type")
                if kind in ("assumption", "entity") or (kind == "estimand" and p.get("estimand")):
                    if rel not in to[t]:
                        self.warn(3, t, f"does not link back to {rel}")

    def check_4(self):
        linked = {x.target for rel, ls in self.links.items() for x in ls if x.target != rel}
        cited = {k for p in self.pages.values() if p.get("type") != "source"
                 for k in w.as_list(p.get("sources"))}
        for rel, p in self.pages.items():
            if p.get("type") == "synthesis" or rel in linked:
                continue
            if p.get("type") == "source" and p.get("citation_key") in cited:
                continue
            self.warn(4, rel, "no page links to it" + (
                " and no other page names its citation key" if p.get("type") == "source" else ""))

    def anchors_of(self, target):
        """Anchors of a file; None when some of its headings stand in a part that is not read."""
        if target not in self.anchor_cache:
            if target in self.pages:
                self.anchor_cache[target] = (w.anchors(self.pages[target].head),
                                             self.pages[target].notes_at is not None)
            elif target.lower().startswith("wiki/"):    # perhaps a page in another spelling
                head, _, line = w.split_notes((self.root / target).read_bytes())
                self.anchor_cache[target] = (w.anchors(head.decode("utf-8").replace("\r\n", "\n")),
                                             line is not None)
            else:
                self.anchor_cache[target] = (w.anchors(w.read_text(self.root / target)), False)
        return self.anchor_cache[target]

    def link_faults(self, n, rel, found):
        for x in found:
            if x.image or x.target is None:
                continue
            if x.target == "..":
                self.error(n, rel, f"line {x.line}: {x.url} leads out of the repository")
            elif not (self.root / x.target).exists():
                self.error(n, rel, f"line {x.line}: {x.url} does not exist")
            elif "\\" in x.url:
                self.warn(n, rel, f"line {x.line}: {x.url} has backslashes and will not work on the web; use /")
            elif x.anchor and x.target.endswith(".md"):
                known, more = self.anchors_of(x.target)
                if x.anchor not in known:
                    if more:
                        self.unseen += 1    # it may stand below Personal Notes
                    else:
                        self.warn(n, rel, f"line {x.line}: no heading for #{x.anchor} in {x.target}")

    def check_5(self):
        for rel, p in self.pages.items():
            self.link_faults(5, rel, self.links[rel])
            for k, _, masked in w.visible_lines(p.head):
                if re.search(r"\[\[[^\[\]]+\]\]", masked):
                    self.warn(5, rel, f"line {k}: a [[wikilink]]; this wiki uses [text](path.md)")
        others = [f for f in RULE_FILES + (w.OVERVIEW,) if (self.root / f).is_file()]
        for folder in ("docs", "_meta/constitution"):
            d = self.root / folder
            others += sorted(f"{folder}/{x.name}" for x in d.glob("*.md")) if d.is_dir() else []
        for f in others:
            text = w.read_text(self.root / f)
            self.link_faults(5, f, w.links(text if f == "_meta/constitution/source-template.md" else w.own_part(text)[0], f))

    def check_23(self):
        graph, kinds = defaultdict(set), defaultdict(set)
        for rel, p in self.pages.items():
            for name, a, b, _ in w.sections(p.head):
                if name != "Connections":
                    continue
                for x in self.links[rel]:
                    if a < x.line <= b and x.target in self.pages:
                        if x.text in w.VERBS:
                            kinds[rel, x.target].add(x.text)
                            if x.text == "supersedes":
                                graph[rel].add(x.target)
                        elif re.fullmatch(r"[a-z]+(-[a-z]+)*", x.text) and x.text.endswith(("s", "by", "on")) \
                                and x.text != w.page_name(x.target):
                            self.warn(23, rel, f"line {x.line}: `{x.text}` is not one of the ten "
                                               "relation words")
        for (a, b), verbs in sorted(kinds.items()):
            if "contradicts" in verbs and verbs & {"uses", "assumes", "depends-on"}:
                self.warn(23, a, f"both contradicts and {', '.join(sorted(verbs - {'contradicts'}))} {b}")
        for start in sorted(graph):
            seen, todo = set(), list(graph[start])
            while todo:
                at = todo.pop()
                if at == start:
                    self.warn(23, start, "supersedes itself through a circle of links")
                    break
                if at not in seen:
                    seen.add(at)
                    todo += graph.get(at, ())

    # -- sources -----------------------------------------------------------------------------

    def check_13(self):
        parents = {k for p in self.pages.values() if p.get("type") == "source" and p.get("citation_key")
                   for k in w.as_list(p.get("sources"))}
        for rel, p in self.pages.items():
            for k in w.as_list(p.get("sources")):
                if k in self.by_key:
                    continue
                if p.get("type") == "source" or k in parents:
                    continue            # the key of a parent work, such as the book of a chapter
                if p.get("type") == "entity" and (p.get("doi") or p.get("url")):
                    continue            # the product's own key; the page carries its identifier
                self.error(13, rel, f"{k}: no source page has this citation key")

    def check_24(self):
        for rel, p in self.pages.items():
            if p.get("type") == "source":
                continue
            mine = set(w.as_list(p.get("sources")))
            skip = [(a, b) for name, a, b, _ in w.sections(p.head) if name in RELATED_ONLY]
            done = set()
            for x in self.links[rel]:
                src = self.pages.get(x.target or "")
                if src is None or src.get("type") != "source" or x.target in done \
                        or any(a <= x.line <= b for a, b in skip):
                    continue
                done.add(x.target)
                key = src.get("citation_key")
                if key not in mine and not mine & set(w.as_list(src.get("sources"))):
                    self.error(24, rel, f"line {x.line}: cites {x.target}, but `sources:` lacks "
                                        f"its key {key}")

    # -- index, checks, queue ----------------------------------------------------------------

    def check_14(self):
        path = self.root / w.INDEX
        if not path.is_file():
            self.error(14, w.INDEX, "is missing; `python scripts/wiki/pages.py index` builds it")
        else:
            have = want = w.read_text(path)
            try:
                want = w.build_index(self.root, {r: p for r, p in self.pages.items() if p.fields})
            except w.WikiError as err:
                self.error(14, w.INDEX, str(err))
            if have.rstrip("\n") != want.rstrip("\n"):
                a, b = w.own_part(have)[0].split("\n"), w.own_part(want)[0].split("\n")
                for x in [x for x in a if x.startswith("| [") and x not in set(b)]:
                    self.error(14, w.INDEX, f"wrong row: {x}")
                for x in [x for x in b if x.startswith("| [") and x not in set(a)]:
                    self.error(14, w.INDEX, f"missing row: {x}")
                self.error(14, w.INDEX, "differs from what the pages say; "
                                        "`python scripts/wiki/pages.py index` rebuilds it")
        path = self.root / w.OVERVIEW
        if not path.is_file():
            self.error(14, w.OVERVIEW, "is missing")
            return
        listed = set()
        for k, _, title, target, st in w.overview_entries(w.own_part(w.read_text(path))[0]):
            listed.add(target)
            p = self.pages.get(target)
            if p is None:
                self.error(14, w.OVERVIEW, f"line {k + 1}: {target} does not exist")
            elif st != p.get("status"):
                self.error(14, w.OVERVIEW, f"line {k + 1}: says {st}, the page says {p.get('status')}")
            elif title != w.esc_link(str(p.get("title"))):
                self.error(14, w.OVERVIEW, f"line {k + 1}: the title differs from the page's")
        for rel in sorted(set(self.pages) - listed):
            self.warn(14, rel, f"is not listed in {w.OVERVIEW}")

    def reports(self):
        """The newest report with a passed verdict, for each page and kind of check."""
        out = {}
        folder = self.root / "_meta" / "audit-reports"
        def order(f):       # x.md, x-2.md, x-3.md
            m = re.match(r"(.*?)(?:-(\d{1,2}))?$", f.stem)
            return m.group(1), int(m.group(2) or 1)
        for f in sorted(folder.glob("*.md"), key=order) if folder.is_dir() else ():
            r = pg.report_fields(f)
            if r.get("verdict") in ("passed", "converged") and r.get("page"):
                key = (r["page"], r.get("check"))
                if key not in out or r.get("date", "") >= out[key].get("date", ""):
                    out[key] = r
        return out

    def check_21(self):
        reports = self.reports()
        for rel, p in self.pages.items():
            st = p.get("status")
            kind, on = {"audit-passed": ("audit", p.get("audited_on")),
                        "cross-verified": ("cross-verify", p.get("cross_model_verified_on"))
                        }.get(st, (None, None))
            if not kind or not on:
                continue
            rep = reports.get((rel, kind))
            if rep and rep.get("date") == on and rep.get("fingerprint"):
                if rep["fingerprint"] != p.fingerprint():
                    self.warn(21, rel, f"changed after the {kind} of {on} (its report has another "
                                       "fingerprint)")
            elif str(p.get("last_updated")) > str(on):
                self.warn(21, rel, f"last updated {p.get('last_updated')}, {kind} on {on}")

    def check_22(self):
        _, entries, problems = w.read_queue(self.root)
        for x in problems:
            self.error(22, w.QUEUE, x)
        for n, e in enumerate(entries, 1):
            who = f"entry {n} ({str(e.get('title', 'no title'))[:60]})"
            if e.get("state") not in w.QUEUE_STATES:
                self.error(22, w.QUEUE, f"{who}: state {e.get('state')!r} is not one of "
                                        + ", ".join(w.QUEUE_STATES))
            if e.get("state") == "drafted" and e.get("page") not in self.pages:
                self.error(22, w.QUEUE, f"{who}: its page {e.get('page')!r} does not exist")
            if e.get("state") == "ready" and not (
                    e.get("file") and w.inside(str(e["file"])) and (self.root / str(e["file"])).is_file()):
                self.warn(22, w.QUEUE, f"{who}: marked ready, but its file is not here")
        waiting = [e for e in entries if e.get("state") in ("to-download", "ready")]
        if waiting:
            self.warn(22, w.QUEUE, f"{len(waiting)} source(s) wait for a page")
        for st, tool in (("draft", "/audit"), ("audit-passed", "/cross-verify")):
            n = sum(p.get("status") == st for p in self.pages.values())
            if n:
                self.warn(22, "wiki", f"{n} {st} page(s) wait for {tool}")

    def check_25(self):
        def sources_of(rel):
            p, out = self.pages[rel], set()
            linked = {x.target for x in self.links[rel]}
            for k in w.as_list(p.get("sources")):
                own = self.by_key.get(k, [])
                out.update([r for r in own if r in linked] or own)
            return out
        for rel, p in self.pages.items():
            on = p.get("cross_model_verified_on")
            if p.get("status") != "cross-verified" or p.get("type") == "source" or not on:
                continue
            seen, todo, hits = {rel}, [rel], set()
            while todo:
                at = todo.pop()
                deps = {x.target for x in self.links[at] if x.text in DEPENDS and x.target in self.pages}
                for r in (sources_of(at) | deps) - seen:
                    seen.add(r)
                    if self.pages[r].get("type") != "source":
                        todo.append(r)
                    elif str(self.pages[r].get("last_updated")) > str(on):
                        hits.add(r)
            if hits:
                self.warn(25, rel, f"checked on {on}; {len(hits)} source page(s) changed later: "
                          + ", ".join(sorted(posixpath.basename(h)[:-3] for h in hits)[:4])
                          + (" …" if len(hits) > 4 else ""))

    def check_10(self):
        path = self.root / "_meta" / "constitution" / "disambiguation-dictionary.md"
        rows = w.read_text(path).lower() if path.is_file() else ""
        names = defaultdict(list)
        for rel, p in self.pages.items():
            if p.get("type") not in ("source", "synthesis") and "-vs-" not in rel:
                names[w.page_name(rel)].append(rel)
        for a in sorted(names):
            for b in sorted(names):
                if a != b and (b.startswith(a + "-") or b.endswith("-" + a)):
                    if not all(x.replace("-", " ") in rows for x in (a, b)):
                        self.warn(10, names[b][0], f"its name contains that of {names[a][0]}; is the "
                                                   "difference in the disambiguation dictionary?")

    def run(self, only=()):
        for n in CHECKS:
            if not only or n in only:
                getattr(self, f"check_{n}")()


def main(argv: list) -> int:
    ap = argparse.ArgumentParser(prog="lint.py", description=__doc__.split("\n")[0])
    ap.add_argument("--root", default=str(w.ROOT), help=argparse.SUPPRESS)
    ap.add_argument("--page")
    ap.add_argument("--check", default="")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    try:
        only = {int(x) for x in a.check.split(",") if x.strip()}
    except ValueError:
        raise w.WikiError(f"--check {a.check}: give check numbers, such as 5,14")
    if only - set(CHECKS):
        raise w.WikiError(f"no such check: {', '.join(map(str, sorted(only - set(CHECKS))))}")
    page = w.page_arg(Path(a.root), a.page) if a.page else ""
    lint = Lint(Path(a.root))
    lint.run(only)
    found = {n: [x for x in lint.found.get(n, []) if not page or x[1] == page or page in x[2]]
             for n in CHECKS if not only or n in only or lint.found.get(n)}
    errors = sum(x[0] == "error" for xs in found.values() for x in xs)
    warnings = sum(x[0] == "warning" for xs in found.values() for x in xs)
    if a.json:
        print(json.dumps({"pages": len(lint.pages), "errors": errors, "warnings": warnings,
                          "anchors_not_checked": lint.unseen,
                          "open_questions_not_seen": [r for r, p in lint.pages.items()
                                                      if p.questions_unseen],
                          "checks": [{"check": n, "name": CHECKS[n], "findings": [
                              {"level": x[0], "page": x[1], "text": x[2]} for x in xs]}
                              for n, xs in found.items()]}, ensure_ascii=False, indent=1))
        return 1 if errors else 0
    for n, xs in found.items():
        e = sum(x[0] == "error" for x in xs)
        mark = "ERROR" if e else ("warn " if xs else "ok   ")
        count = f"  ({e} error(s), {len(xs) - e} warning(s))" if xs else ""
        print(f"{mark} {n:>2}  {CHECKS[n]}{count}")
        xs = sorted(xs, key=lambda x: x[0])
        for level, rel, text in xs if a.all else xs[:20]:
            print(f"          {level}: {rel}: {text}")
        if len(xs) > 20 and not a.all:
            print(f"          … {len(xs) - 20} more; --all lists them")
    print(f"\n{len(lint.pages)} pages, {errors} error(s), {warnings} warning(s).")
    if lint.unseen:
        print(f"{lint.unseen} link(s) to a heading that may stand below Personal Notes were not checked.")
    unseen = [r for r, p in lint.pages.items() if p.questions_unseen and page in (None, "", r)]
    if unseen and (page or not only):
        print(f"{len(unseen)} source page(s) have no Open Questions section above Personal Notes; it may stand "
              "below, where no tool reads. To let the tools see it, move it above by hand:")
        for r in unseen:
            print(f"      {r}")
    if not only and not a.page:
        print("\nNot checked here:")
        for n, why in LEFT_OUT.items():
            print(f"      {n:2d}  {why}")
    print("The text from each Personal Notes heading on was not read.")
    return 1 if errors else 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    try:
        sys.exit(main(sys.argv[1:]))
    except w.WikiError as err:
        print(f"lint.py: {err}", file=sys.stderr)
        sys.exit(2)
