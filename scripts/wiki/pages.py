"""Read and change wiki pages without touching their Personal Notes.

  python scripts/wiki/pages.py list [--type T] [--status S] [--tag T]
  python scripts/wiki/pages.py search "<words or pattern>" [--type T]
  python scripts/wiki/pages.py show <page> [--lines <first>-<last>]
  python scripts/wiki/pages.py fingerprint <page>
  python scripts/wiki/pages.py replace <page> <edits.json>
  python scripts/wiki/pages.py add <page> [--topic "<heading on the map page>"]
                                      [--queue <number of its queue entry>]
  python scripts/wiki/pages.py status <page> <status> [--report <file>] [--reason "<why>"]
                                      [--superseded-by <page>] [--maintainer-decided]
  python scripts/wiki/pages.py index

`show`, `search` and `replace` know only the part of a page above its Personal Notes heading.
`status` changes the status everywhere it stands: in the frontmatter, in the banner, in
wiki/index.md and wiki/overview.md; and it adds a line to wiki/log.md.
Python 3.9 or later, standard library only, no network.
"""
from __future__ import annotations

import argparse
import datetime
import json
import re
import sys
from pathlib import Path

import wikilib as w

BANNER = "> **Status: "


def family(name: str) -> str:
    """The company family of a model or audit label: Claude, OpenAI or unknown ("")."""
    n = name.lower()
    if re.search(r"claude|opus|sonnet|haiku|fable|ci-(wiki-)?audit", n):
        return "Claude"
    return "OpenAI" if re.search(r"codex|gpt|openai", n) else ""


def banner(page: w.Page, fields: dict, root: Path) -> str:
    """The status line under the frontmatter, in words that say no more than the fields show."""
    st = fields["status"]
    if st not in w.STATUSES:
        raise w.WikiError(f"{page.rel}: status '{st}' is not one of {', '.join(w.STATUSES)}; "
                          "correct it by hand first")
    need = {"cross-verified": ("cross_model_verified_by", "cross_model_verified_on"),
            "archived": ("superseded_by",)}.get(st, ())
    if [f for f in need if not fields.get(f)]:
        raise w.WikiError(f"{page.rel}: status {st} without {' and '.join(need)}")
    old = next((x for x in page.head.split("\n") if x.startswith(BANNER)), "")
    link = re.search(r"See \[About this (?:reader edition|wiki)\]\((?:\.\./)*README\.md\)\.$", old)
    see = link.group(0) if link else f"See [About this wiki]({w.rel_url(page.rel, 'README.md')})."
    drafted = "This page was drafted by an AI model."
    by_audit = {"Claude": "a Claude model", "OpenAI": "an OpenAI model"}.get(
        family(str(fields.get("audited_by", ""))), "an AI model")
    audit = ("passed an AI audit of its facts, citations, attributions, classifications and "
             f"terminology, run by {by_audit}")
    human = "The maintainer has not reviewed it."
    if st == "draft":
        text = (f"{drafted} It has not yet passed this wiki's AI audit or its cross-model check. "
                f"{human}")
    elif st == "audit-passed":
        text = f"{drafted} It {audit}. It has not yet passed the cross-model check. {human}"
    elif st == "cross-verified":
        by, on = str(fields["cross_model_verified_by"]), str(fields["cross_model_verified_on"])
        if by.lower().startswith("codex("):
            model = by[6:].rstrip(")")
            who = "a GPT model run through Codex" if "gpt" in by.lower() else (
                f"the model {model}, run through Codex")
            text = (f"{drafted} It {audit}, and on {on} a cross-model check by {who}, whose last "
                    "full pass had no confirmed findings.")
            if family(str(fields.get("drafted_by", ""))) == "OpenAI":
                text += (" This page records Codex as its drafting tool; Codex normally runs an "
                         "OpenAI model, so the check by a different model family is the Claude "
                         "audit." if by_audit == "a Claude model" else
                         " This page also records an OpenAI tool as its drafting tool, so this is "
                         "not a check by a different model family.")
        else:
            text = (f"{drafted} It {audit}. On {on} it passed a second check by a fresh AI session "
                    f"({by}), which saw only the source and a list of the page's claims; this is "
                    "not a check by a different model family. The last full pass of that check had "
                    "no confirmed findings.")
        if str(fields["last_updated"]) > on:
            text += (f" It was last updated on {fields['last_updated']}, after that check, so later "
                     "changes may not have been checked again.")
        text += f" {human}"
    elif st in ("reviewed", "canonical"):
        # a maintainer may leave steps out; then the line must not claim them
        both = fields.get("audited_by") and fields.get("cross_model_verified_by")
        did = (f"{drafted} It passed this wiki's AI checks, " if both else
               f"{drafted} It has not been through both of this wiki's AI checks; ")
        text = (f"{did}{'and ' if both else ''}the maintainer has reviewed it." if st == "reviewed" else
                f"{did}the maintainer has reviewed it, and it is marked as ready to cite." if not both else
                f"{did}the maintainer has reviewed it, and after a further, more detailed AI review "
                "it is marked as ready to cite.")
    else:
        # compared as text, never opened: the value may come from someone else's copy
        target = str(fields["superseded_by"])
        target += "" if target.endswith(".md") else ".md"
        if target not in w.page_paths(root):
            raise w.WikiError(f"{page.rel}: superseded_by is not a page of this wiki")
        text = (f"{drafted[:-1]} and is archived: it has been superseded by "
                f"[{w.page_name(target)}]({w.rel_url(page.rel, target)}) and is kept for "
                f"reference only. {human}")
    return f"{BANNER}{st}.** {text} {see}"


def with_banner(head: str, line: str) -> str:
    """The head with this banner directly under the frontmatter."""
    lines = head.split("\n")
    end = lines.index("---", 1)
    body = lines[end + 1:]
    at = next((k for k, x in enumerate(body) if x.strip()), len(body))
    if at < len(body) and body[at].startswith(BANNER):
        body[at] = line
        return "\n".join(lines[:end + 1] + body[at:])
    return "\n".join(lines[:end + 1] + [line, ""] + body[at:])


def report_fields(path: Path) -> dict:
    """The `- Name: value` lines at the top of a check report, before its first ## heading."""
    top = re.split(r"^## ", w.read_text(path), maxsplit=1, flags=re.M)[0]
    return {m.group(1).lower(): m.group(2).strip().strip("`")
            for m in re.finditer(r"^- ([A-Z][A-Za-z ]*): (.+)$", top, re.M)}


def checked_report(root: Path, page: w.Page, arg: str, check: str, verdict: str) -> dict:
    """Read a report and refuse unless it is about this page as it stands now."""
    if not arg:
        raise w.WikiError(f"this status needs --report <the {check} report>")
    path = (Path(root) / arg).resolve()
    folder = (Path(root) / "_meta" / "audit-reports").resolve()
    if folder not in path.parents or not path.is_file():
        raise w.WikiError(f"{arg}: not a report in _meta/audit-reports/")
    rep = report_fields(path)
    for name, want in (("page", page.rel), ("check", check), ("verdict", verdict),
                       ("fingerprint", page.fingerprint())):
        if rep.get(name) != want:
            hint = " (the page was changed after the check: run the check again)" \
                if name == "fingerprint" else ""
            raise w.WikiError(f"{arg}: `{name.capitalize()}` is {rep.get(name)!r}, "
                              f"needed {want!r}{hint}")
    for name in ("checked by", "date"):
        if not rep.get(name):
            raise w.WikiError(f"{arg}: the line `- {name.capitalize()}: …` is missing")
    if not re.fullmatch(r"\d{4}-\d\d-\d\d", rep["date"]):
        raise w.WikiError(f"{arg}: the date must be written YYYY-MM-DD")
    return rep


def set_status(root: Path, page: w.Page, new: str, a) -> list:
    old, today = page.get("status"), datetime.date.today().isoformat()
    if new not in w.STATUSES:
        raise w.WikiError(f"{new}: not a status; use one of {', '.join(w.STATUSES)}")
    ch = {"status": new}        # last_updated stays: the page's own words do not change here
    rank = {s: k for k, s in enumerate(w.STATUSES)}
    back = old in rank and rank[new] < rank[old]
    note = ""
    if new == "audit-passed" and not back:
        if old not in ("draft", "audit-passed"):
            raise w.WikiError(f"{page.rel} is {old}; only a draft can become audit-passed")
        rep = checked_report(root, page, a.report, "audit", "passed")
        ch.update(audit_scope="facts-only", audited_on=rep["date"], audited_by=rep["checked by"])
        note = f"report {a.report}"
    elif new == "cross-verified" and not back:
        if old not in ("audit-passed", "cross-verified"):
            raise w.WikiError(f"{page.rel} is {old}; it must be audit-passed first")
        rep = checked_report(root, page, a.report, "cross-verify", "converged")
        by = rep["checked by"]
        if not re.fullmatch(r"(codex|fresh-session)\([^()]+\)", by):
            raise w.WikiError(f"{a.report}: `Checked by` must read codex(<model>) or "
                              f"fresh-session(<model>), not {by!r}")
        ch.update(cross_model_verified_by=by, cross_model_verified_on=rep["date"])
        note = f"report {a.report}"
    else:
        if not a.maintainer_decided:
            raise w.WikiError(f"{old} to {new} is the maintainer's own decision: ask, and only after "
                              "a clear yes run this again with --maintainer-decided")
        if not a.reason:
            raise w.WikiError("this change needs --reason \"<why>\"; it goes into wiki/log.md")
        note = f"reason: {a.reason}"
        need = {"audit-passed": ("audited_on", "audited_by"),
                "cross-verified": ("audited_on", "audited_by", "cross_model_verified_by",
                                   "cross_model_verified_on")}.get(new, ())
        missing = [f for f in need if not page.get(f)]
        if missing:
            raise w.WikiError(f"{page.rel} lacks {', '.join(missing)}; go back to a lower status")
        if new == "archived":
            if not a.superseded_by:
                raise w.WikiError("an archived page needs --superseded-by <page>")
            target = w.page_arg(root, a.superseded_by)
            if target == page.rel:
                raise w.WikiError("a page cannot be superseded by itself")
            ch["superseded_by"] = target
        if new == "draft":
            ch.update(audit_scope=None, audited_on=None, audited_by=None)
        if new in ("draft", "audit-passed"):
            ch.update(cross_model_verified_by=None, cross_model_verified_on=None)
    if new != "archived" and page.get("superseded_by"):
        ch["superseded_by"] = None
    fields = {k: v for k, v in {**page.fields, **ch}.items() if v is not None}
    head = with_banner(page.with_fields(ch), banner(page, fields, root))
    before = page.fingerprint()
    page.head = head
    page.load()
    if page.fingerprint() != before:
        raise w.WikiError(f"{page.rel}: the checked text changed with the status; please report "
                          "this as a fault of pages.py")
    sync(root, [page])
    w.log(root, today, f"[status] {page.rel}: {old} to {new}; {note}")
    page.save(head)
    return [f"{page.rel}: {old} to {new}"]


def sync(root: Path, changed: list, topic: str = "") -> None:
    """Rebuild wiki/index.md and bring the map page's bullets of the changed pages up to date. The
    changed pages are saved after this, so a run that is cut off can simply be repeated."""
    pages = {**w.load_pages(root), **{p.rel: p for p in changed}}
    w.write_text(Path(root) / w.INDEX, w.build_index(root, pages))
    path = Path(root) / w.OVERVIEW
    text = w.read_text(path) if path.exists() else "# Map of the wiki\n"
    for page in changed:
        if any(e[3] == page.rel for e in w.overview_entries(w.own_part(text)[0])):
            text = w.overview_set(text, page)
        else:
            text = w.overview_add(text, page, topic)
    w.write_text(path, text)


def need_clean(page: w.Page) -> None:
    if page.problems:
        raise w.WikiError(f"{page.rel}: frontmatter: " + "; ".join(page.problems))
    missing = [f for f in ("title", "type", "tags", "created", "last_updated", "status")
               if not page.get(f)]
    if missing:
        raise w.WikiError(f"{page.rel}: missing in the frontmatter: {', '.join(missing)}")
    if page.get("type") not in w.TYPE_DIRS:
        raise w.WikiError(f"{page.rel}: unknown page type {page.get('type')!r}")
    if page.rel.split("/")[1] != w.TYPE_DIRS[page.get("type")]:
        raise w.WikiError(f"{page.rel}: a {page.get('type')} page belongs in "
                          f"wiki/{w.TYPE_DIRS[page.get('type')]}/")


def cmd_add(root: Path, page: w.Page, a) -> list:
    need_clean(page)
    if page.get("status") != "draft":
        raise w.WikiError(f"{page.rel}: a new page starts as draft")
    if page.notes_at is None:
        raise w.WikiError(f"{page.rel}: the page must end with an empty `## Personal Notes` section")
    if page.odd_cut:
        raise w.WikiError(f"{page.rel}: line {page.notes_at} names Personal Notes before the heading "
                          "`## Personal Notes`, so the tools would stop reading there; word it otherwise")
    first = next((x for x in page.body.split("\n") if x.strip()), "")
    if first.startswith(BANNER):
        raise w.WikiError(f"{page.rel} has its status banner already, so it was entered before")
    top, entries, problems = w.read_queue(root) if a.queue else ("", [], [])
    if a.queue and (problems or not 1 <= a.queue <= len(entries)):
        raise w.WikiError(problems[0] if problems else f"the queue has no entry {a.queue}")
    sync(root, [page], a.topic)
    if a.queue:
        entries[a.queue - 1].update(state="drafted", page=page.rel)
        w.write_queue(root, top, entries)
    w.log(root, datetime.date.today().isoformat(),
          f"[ingest] {page.rel} ({page.get('type')}, draft)" if page.get("type") == "source"
          else f"[new page] {page.rel} ({page.get('type')}, draft)")
    page.save(with_banner(page.head, banner(page, page.fields, root)))
    return [f"{page.rel}: banner, index row, map entry and log line written"]


def cmd_replace(root: Path, page: w.Page, a) -> list:
    data = sys.stdin.read() if a.edits == "-" else Path(a.edits).read_text(encoding="utf-8")
    try:
        edits = json.loads(data)
        pairs = [(e["old"], e["new"]) for e in edits]
    except (ValueError, KeyError, TypeError) as err:
        raise w.WikiError(f'the edits must be a JSON list of {{"old": "…", "new": "…"}} ({err})')
    head = page.head
    for n, (old, new) in enumerate(pairs, 1):
        count = head.count(old) if old else 0
        if count != 1:
            raise w.WikiError(f"edit {n}: its `old` text stands {count} times above Personal Notes, "
                              "needed exactly once; nothing was written")
        head = head.replace(old, new)
    lines = head.split("\n")
    end = lines.index("---", 1) if lines[0] == "---" and "---" in lines[1:] else 0
    fields, problems = w.parse_fields(lines[1:end], 2)
    if not end or problems:
        raise w.WikiError("the edit breaks the frontmatter: " + "; ".join(problems or ["not closed"]))
    locked = [f for f in w.STATUS_FIELDS if f != "last_updated" and fields.get(f) != page.fields.get(f)
              and not (f == "status" and not page.get(f) and fields.get(f) == "draft")]
    def rows(text: str) -> dict:        # whole lines: a remark behind a value counts too
        return {x.split(":")[0]: x for x in text.split("\n---\n")[0].split("\n") if ":" in x}
    was, now = rows(page.head), rows(head)
    locked += [f for f in w.STATUS_FIELDS if f != "last_updated" and f in was and f not in locked
               and was[f] != now.get(f)]
    if locked:
        raise w.WikiError(f"{', '.join(locked)}: only the command `status` changes these fields")
    if head != page.head:
        new = w.Page(root, page.rel)        # everything is worked out before anything is written
        new.head = head
        new.load()
        new.head = new.with_fields({"last_updated": datetime.date.today().isoformat()})
        new.load()
        need_clean(new)
        if any(x.startswith(BANNER) for x in page.head.split("\n")):
            new.head = with_banner(new.head, banner(new, new.fields, root))
            sync(root, [new])
            page.save(new.head)
        else:
            page.save(new.head)             # not entered yet; `add` writes banner and index row
    out = [f"{page.rel}: {len(pairs)} edit(s) written"]
    if page.get("status") in ("audit-passed", "cross-verified", "reviewed", "canonical"):
        out.append(f"The page keeps its status {page.get('status')}, but its last check saw the "
                   "text before this change; /lint lists it until it is checked again.")
    return out


def main(argv: list) -> int:
    ap = argparse.ArgumentParser(prog="pages.py", description=__doc__.split("\n")[0])
    ap.add_argument("--root", default=str(w.ROOT), help=argparse.SUPPRESS)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("list")
    p.add_argument("--type")
    p.add_argument("--status")
    p.add_argument("--tag")
    p = sub.add_parser("search")
    p.add_argument("pattern")
    p.add_argument("--type")
    p.add_argument("--max", type=int, default=80)
    p = sub.add_parser("show")
    p.add_argument("page")
    p.add_argument("--lines", default="")
    sub.add_parser("fingerprint").add_argument("page")
    p = sub.add_parser("replace")
    p.add_argument("page")
    p.add_argument("edits")
    p = sub.add_parser("add")
    p.add_argument("page")
    p.add_argument("--topic", default="")
    p.add_argument("--queue", type=int, default=0)
    p = sub.add_parser("status")
    p.add_argument("page")
    p.add_argument("new")
    p.add_argument("--report", default="")
    p.add_argument("--reason", default="")
    p.add_argument("--superseded-by", default="")
    p.add_argument("--maintainer-decided", action="store_true")
    sub.add_parser("index")
    a = ap.parse_args(argv)
    root = Path(a.root)
    if a.cmd in ("list", "search"):
        pages = w.load_pages(root)
        if a.type:
            pages = {r: p for r, p in pages.items() if p.get("type") == a.type}
    if a.cmd == "list":
        for rel, p in pages.items():
            if (not a.status or p.get("status") == a.status) and \
                    (not a.tag or a.tag in w.as_list(p.get("tags"))):
                print(f"{rel} | {p.get('title')} | {p.get('type')} | {p.get('status')}")
        return 0
    if a.cmd == "search":
        try:
            rx = re.compile(a.pattern, re.I)
        except re.error:
            rx = re.compile(re.escape(a.pattern), re.I)
        total, shown = 0, 0
        for rel, p in pages.items():
            for k, line in enumerate(p.head.split("\n"), 1):
                m = rx.search(line)
                if not m:
                    continue
                total += 1
                if shown < a.max:
                    shown += 1
                    x = max(0, m.start() - 90)
                    print(f"{rel}:{k}: {'…' if x else ''}{line[x:m.end() + 110].strip()}")
        print(f"{total} line(s) match" + (f", the first {shown} shown" if total > shown else "")
              + "; text from the Personal Notes headings on is never searched")
        return 0
    if a.cmd == "index":
        sync(root, [])
        print(f"{w.INDEX} rebuilt")
        return 0
    page = w.Page(root, w.page_arg(root, a.page))
    if a.cmd == "show":
        lines = page.head.rstrip("\n").split("\n")
        if a.lines:
            m = re.fullmatch(r"(\d+)-(\d+)", a.lines)
            if not m or int(m.group(1)) < 1:
                raise w.WikiError("--lines takes two numbers, such as 1-80")
            first, last = int(m.group(1)), min(int(m.group(2)), len(lines))
            print("\n".join(lines[first - 1:last]))
            print(f"\n[pages.py: lines {first} to {last} of {len(lines)}]")
            return 0
        print("\n".join(lines))
        if page.notes_at:
            print(f"\n[pages.py: the rest, from line {page.notes_at} on, is the maintainer's Personal "
                  "Notes and what follows them; it is not shown]")
        if page.questions_unseen:
            print("[pages.py: no Open Questions section stands above Personal Notes. One may stand below; "
                  "do not say that this page has none]")
        return 0
    if a.cmd == "fingerprint":
        print(page.fingerprint())
        return 0
    with w.all_or_nothing():
        if a.cmd == "add":
            out = cmd_add(root, page, a)
        elif a.cmd == "replace":
            out = cmd_replace(root, page, a)
        else:
            need_clean(page)
            out = set_status(root, page, a.new, a)
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    try:
        sys.exit(main(sys.argv[1:]))
    except (w.WikiError, OSError) as err:
        print(f"pages.py: {err}", file=sys.stderr)
        sys.exit(2)
