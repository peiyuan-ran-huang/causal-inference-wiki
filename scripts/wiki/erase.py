"""Take one page out of the wiki, with every trace of it that the tools can see.

  python scripts/wiki/erase.py plan <page> --reason "<why>"
  python scripts/wiki/erase.py apply <page> <plan hash> --reason "<the same words>"

`plan` shows every change and a hash, and writes nothing. `apply` works the plan out again and
goes on only if it gives the same hash, that is, if the page, the reason, the day and every file
concerned are still the same. The page and its pictures are moved to `_trash/`; nothing is deleted
for good, and the history of the repository is not touched.

What stands from a Personal Notes heading on is never read, so a link there is neither found nor
changed. Python 3.9 or later, standard library only, no network.
"""
from __future__ import annotations

import argparse
import contextlib
import datetime
import difflib
import hashlib
import json
import os
import posixpath
import re
import sys
import unicodedata
from pathlib import Path

import pages as pg
import wikilib as w

LISTS = ("Connections", "See also", "Further reading")
BIB = "references.bib"
DICTIONARY = "_meta/constitution/disambiguation-dictionary.md"


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def plain(text: str) -> str:
    """The text without accents, as in page names: Hernán becomes Hernan."""
    return "".join(c for c in unicodedata.normalize("NFD", text) if not unicodedata.combining(c))


def excerpt(old: str, new: str, around: int = 70) -> tuple:
    """Two versions of a line, cut to the part that differs, so that a change far along is seen."""
    a = 0
    while a < min(len(old), len(new)) and old[a] == new[a]:
        a += 1
    b = 0
    while b < min(len(old), len(new)) - a and old[-1 - b] == new[-1 - b]:
        b += 1

    def cut(line: str) -> str:
        i, j = max(0, a - around), min(len(line), len(line) - b + around)
        part = line[i:j] if j - i <= 400 else line[i:i + 300] + " … " + line[j - 90:j]
        return ("… " if i else "") + part + (" …" if j < len(line) else "")
    return cut(old), cut(new)


def unlink(text: str, page: str, gone: str, name: str, drop_bullets: bool, numbers: list = None):
    """The text without links to the page `gone`. In the list sections a bullet whose links all go
    there is dropped; anywhere else the link becomes plain words. `numbers` takes the old number of
    each line that stays."""
    lines = text.split("\n")
    by_line = {}
    for x in w.links(text, page):
        by_line.setdefault(x.line, []).append(x)
    in_list = set()
    if drop_bullets:
        for title, a, b, _ in w.sections(text):
            if title in LISTS:
                in_list.update(range(a, b + 1))
    drop = set()
    for k, found in by_line.items():
        mine = [x for x in found if x.target == gone]
        if not mine:
            continue
        line = lines[k - 1]
        m = re.match(r"^(\s*)(?:[-*+]|\d+[.)])\s+", line)
        if k in in_list and m and len(mine) == len([x for x in found if x.target]):
            last = k                    # with the lines that continue the bullet
            while last < len(lines) and re.match(rf"^\s{{{len(m.group(1)) + 1},}}\S", lines[last]):
                last += 1
            others = [x for j in range(k + 1, last + 1) for x in by_line.get(j, []) if x.target != gone]
            if not others:
                drop.update(range(k, last + 1))
                continue
        for x in reversed(mine):
            words = f"{x.text} {name}" if x.text in w.VERBS else x.text
            line = line[:x.start] + words + line[x.end:]
        lines[k - 1] = line
    if numbers is not None:
        numbers += [k for k in range(1, len(lines) + 1) if k not in drop]
    return "\n".join(x for k, x in enumerate(lines, 1) if k not in drop)


def sentences(line: str) -> list:
    """(start, sentence) of each sentence of a line; `et al.` and the like do not end one."""
    cuts = [0] + [m.end() for m in re.finditer(
        r"(?<!\bal\.)(?<!\bvs\.)(?<!\be\.g\.)(?<!\bi\.e\.)(?<=[.!?])\s+(?=[A-Z\[(*\"])", line)]
    return [(a, line[a:b].strip()) for a, b in zip(cuts, cuts[1:] + [len(line)])]


def by_hand(root: Path, page, key: str, users: list, key_goes: bool, speaks) -> list:
    """(file, line, text, remark) of what the script never changes by itself: the entry of the key
    in references.bib, and the sentences of the dictionary that link to the page or, for a source
    page, name its source."""
    out = []
    if key and (Path(root) / BIB).is_file():
        text = (Path(root) / BIB).read_bytes().decode("utf-8", "replace").replace("\r\n", "\n")
        for k, line in enumerate(text.split("\n"), 1):
            if re.match(rf"\s*@\w+\s*[{{(]\s*{re.escape(key)}\s*,", line):
                if not key_goes:
                    remark = f"still needed: {len(users)} other page(s) have the key, such as {users[0]}"
                elif users:
                    remark = (f"{len(users)} other page(s) have the key in `sources:`; the plan takes "
                              "it out there, and then no page has it")
                else:
                    remark = "no other page has the key in `sources:`"
                out.append((BIB, k, line.strip(), remark))
    if (Path(root) / DICTIONARY).is_file():
        text = w.own_part(w.read_text(Path(root) / DICTIONARY))[0]
        starts = {}
        for x in w.links(text, DICTIONARY):
            if x.target == page.rel:
                starts.setdefault(x.line, []).append(x.start)
        for k, line in enumerate(text.split("\n"), 1):
            for a, part in sentences(line):
                if part and (any(a <= s < a + len(part) + 1 for s in starts.get(k, [])) or speaks(part)):
                    out.append((DICTIONARY, k, part, ""))
    return out


def make_plan(root: Path, rel: str, reason: str) -> dict:
    """Everything the erasure would do: files to move, new contents, blockers, lines to look at."""
    today = datetime.date.today().isoformat()
    pages = w.load_pages(root)
    page = pages[rel]
    name = w.page_name(rel)
    title, key = str(page.get("title")), str(page.get("citation_key") or "")
    rest = {r: p for r, p in pages.items() if r != rel}
    blockers, writes, move, look = [], {}, [rel], []

    for r, p in rest.items():
        sup = str(p.get("superseded_by") or "")
        if sup and (sup if sup.endswith(".md") else sup + ".md") == rel:
            blockers.append(f"{r} is archived because this page supersedes it; decide about it first")

    pictures = re.sub(r"^src-", "", name)
    folder = Path(root) / "wiki" / "source-figures" / pictures
    if not re.match(r"\w", pictures):
        blockers.append("the name of this page is not of the usual form; rename the file first")
    elif folder.is_dir():
        if folder.is_symlink():
            blockers.append(f"{folder.name}: the picture folder is a link to another place")
        else:
            prefix = folder.relative_to(root).as_posix() + "/"
            users = sorted({r for r, p in rest.items() for x in w.links(p.head, r)
                            if (x.target or "").startswith(prefix)})
            if users:
                blockers.append(f"pictures in {prefix} are also used by {', '.join(users)}")
            move += sorted(f.relative_to(root).as_posix() for f in folder.rglob("*") if f.is_file())

    # a citation key goes only with the last page that carries it (the chapters of a book share one)
    key_goes = bool(key) and not any(
        key == p.get("citation_key") or (p.get("type") == "source" and key in w.as_list(p.get("sources")))
        for p in rest.values())
    users = [r for r, p in rest.items() if key and (
        key in w.as_list(p.get("sources")) or key == p.get("citation_key"))]
    author = re.match(r"^src-([a-z-]+?)-(\d{4})-", name)
    hints = [re.escape(x) for x in (plain(title), name) if len(x) > 7] + ([re.escape(key)] if key else [])
    if author:      # "Fu 2026", "Fu et al. (2026)", "Fu, Harhay, and Hernan 2026"
        hints.append(rf"\b{author.group(1).replace('-', '[ -]')}\b"
                     rf"(?:[^.;()]|(?<=\bal)\.|\((?=\d)){{0,40}}\b{author.group(2)}")
    hint = re.compile("|".join(hints), re.I) if hints else None

    def speaks(text: str) -> bool:
        return bool(hint and hint.search(plain(text)))
    cited = None
    if author:      # pages that build on this one often name its author without a year
        cited = re.compile(rf"\b{author.group(1).replace('-', '[ -]')}(?: et al\b|,? (?:and|&) [\w-]+)"
                           rf"(?!\.?,? [(\[]?(?!{author.group(2)})(?:19|20)\d\d\b)(?![\w-])", re.I)

    for r, p in rest.items():
        numbers = []
        head = unlink(p.head, r, rel, title, True, numbers)
        left = list(zip(numbers, head.split("\n")))
        near = head != p.head or (key and key in w.as_list(p.get("sources")))
        if key_goes and key in w.as_list(p.get("sources")):
            old = p.head
            p.head = head
            p.load()
            if p.body_at:
                head = p.with_fields({"sources": [k for k in w.as_list(p.get("sources")) if k != key]})
            p.head = old
            p.load()
        if head != p.head:
            new = w.Page(root, r)
            new.head = head
            new.load()
            if new.body_at:
                new.head = new.with_fields({"last_updated": today})
                new.load()
            if not new.problems and new.get("status"):
                new.head = pg.with_banner(new.head, pg.banner(new, new.fields, root))
            if new.problems and not p.problems:
                blockers.append(f"{r}: its frontmatter would no longer be valid ({new.problems[0]}); "
                                "take the link to this page, or its key, out of that field by hand first")
            writes[r] = p.bytes_for(new.head)
        field = ""                      # the lines of `sources:` change by the plan, or name the key only
        for at, (k, line) in enumerate(left):
            if at and line.rstrip() == "---":
                break
            if re.match(r"[A-Za-z_]", line):
                field = line.split(":")[0]
            if field == "sources":
                left[at] = (k, "")
        look += [(r, k, line.strip()) for k, line in left if line
                 and (speaks(line) or (near and cited and cited.search(plain(line))))]

    def other(path: str, text: str) -> None:
        raw = (Path(root) / path).read_bytes()
        if text == w.read_text(Path(root) / path):
            return                      # mixed line ends stay as they are
        head, own = (text, "") if path.endswith("source-template.md") else w.own_part(text)
        was = w.own_part(raw.decode("utf-8"))[1] if own else ""
        same = own == was.replace("\r\n", "\n")        # no: rows or entries of ours stand below it
        if b"\r\n" in raw:
            head, own = head.replace("\n", "\r\n"), own.replace("\n", "\r\n")
        data = (head + (was if same else own)).encode("utf-8")
        if data != raw:
            writes[path] = data

    if (Path(root) / w.INDEX).is_file():
        other(w.INDEX, w.build_index(root, rest))
    if (Path(root) / w.OVERVIEW).is_file():
        text, own = w.own_part(w.read_text(Path(root) / w.OVERVIEW))
        gone = {e[0] for e in w.overview_entries(text) if e[3] == rel}
        text = "\n".join(x for k, x in enumerate(text.split("\n")) if k not in gone)
        other(w.OVERVIEW, unlink(text, w.OVERVIEW, rel, title, False) + own)
    files = [f for f in ("README.md", "CLAUDE.md", "AGENTS.md") if (Path(root) / f).is_file()]
    for d in ("docs", "_meta/constitution"):
        if (Path(root) / d).is_dir():
            files += sorted(f"{d}/{f.name}" for f in (Path(root) / d).glob("*.md"))
    for f in files:
        text = w.read_text(Path(root) / f)
        text, own = (text, "") if f == "_meta/constitution/source-template.md" else w.own_part(text)
        other(f, unlink(text, f, rel, title, False) + own)
    kept_files = []
    top, entries, problems = w.read_queue(root)
    if problems and (Path(root) / w.QUEUE).is_file():
        blockers.append(f"{w.QUEUE}: {problems[0]}")
    elif any(e.get("page") == rel for e in entries):
        kept_files = [e["file"] for e in entries if e.get("page") == rel and e.get("file")]
        stay = [e for e in entries if e.get("page") != rel]
        if entries[-1].get("page") == rel:      # comments below the last entry are not about it
            if stay:
                stay[-1].below = entries[-1].below
            else:
                top += "".join(x + "\n" for x in entries[-1].below)
        out = w.queue_text(top, stay)
        other(w.QUEUE, out)

    hand = by_hand(root, page, key, users, key_goes,
                   speaks if page.get("type") == "source" else lambda part: False)
    before = {f: sha((Path(root) / f).read_bytes()) for f in sorted(set(move) | set(writes))}
    core = {"page": rel, "reason": reason, "day": today, "move": move, "before": before,
            "after": {f: sha(d) for f, d in sorted(writes.items())}, "blockers": blockers,
            "by_hand": hand}
    return {"hash": sha(json.dumps(core, sort_keys=True).encode("utf-8"))[:16], "move": move,
            "writes": writes, "blockers": blockers, "look": look, "before": before,
            "by_hand": hand,
            "unread": sum(p.notes_at is not None for p in rest.values()),
            "kept": kept_files, "day": today}


def show(root: Path, rel: str, reason: str, plan: dict) -> None:
    print(f"Plan to erase {rel}\nReason: {reason}\n")
    print(f"Moved to _trash/ ({len(plan['move'])} file(s)):")
    for f in plan["move"][:30]:
        print(f"  {f}")
    if len(plan["move"]) > 30:
        print(f"  … {len(plan['move']) - 30} more")
    print(f"\nChanged ({len(plan['writes'])} file(s)); on each page also `last_updated`, and the "
          "banner where it names that date:")
    for f, data in plan["writes"].items():
        old, new = w.read_text(Path(root) / f), data.decode("utf-8").replace("\r\n", "\n")
        if f in w.page_paths(root):     # compare only what stands above Personal Notes
            old = w.Page(root, f).head
            new = w.split_notes(data)[0].decode("utf-8").replace("\r\n", "\n")
        print(f"  {f}")
        a, b = old.split("\n"), new.split("\n")
        for tag, i, i2, j, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if tag == "equal":
                continue
            if i2 - i == j2 - j:
                for before, after in zip(a[i:i2], b[j:j2]):
                    if not before.startswith(("last_updated: ", pg.BANNER)):
                        before, after = excerpt(before, after)
                        print(f"    -{before}\n    +{after}")
                continue
            for sign, part in (("-", a[i:i2]), ("+", b[j:j2])):
                for line in part:
                    if not line.startswith(("last_updated: ", pg.BANNER)):
                        print(f"    {sign}{line[:240]}{' …' if len(line) > 240 else ''}")
    if plan["look"]:
        print(f"\nNot changed: {len(plan['look'])} line(s) that seem to speak of this page or its "
              "source. Read them (pages.py show <page> --lines); the wiki may have to say something "
              "else there. Line numbers are those before the change:")
        by_page = {}
        for r, k, line in plan["look"]:
            by_page.setdefault(r, []).append((k, line))
        for r, found in by_page.items():
            print(f"  {r}: {', '.join(str(k) for k, _ in found)}")
            if len(plan["look"]) <= 40:
                for k, line in found:
                    print(f"    {k}: {line[:150]}")
    if plan["by_hand"]:
        print("\nNot changed either: decide about these by hand (in the dictionary a link to the page "
              "becomes plain words, the sentence stays):")
        for f, k, line, remark in plan["by_hand"]:
            print(f"  {f}:{k}: {line}" + (f"\n    {remark}" if remark else ""))
    for f in plan["kept"]:
        print(f"\nNot touched: your copy of the source, {f}")
    print(f"\nNot searched: the part of {plan['unread']} page(s) from their Personal Notes heading on.")
    print("Not touched: the history of the repository, where the page can still be found.")


def apply(root: Path, rel: str, reason: str, plan: dict) -> str:
    """Do what the plan says; on any error put everything back. The page itself goes last: if the run is
    cut off before, it is still there, and a new plan does the rest."""
    root = Path(root)
    trash = f"_trash/{plan['day']}-{w.page_name(rel)[:60]}-{plan['hash'][:8]}"
    if any(x.is_file() for x in (root / trash).rglob("*")):
        raise w.WikiError(f"{trash} exists already")
    locked = [f for f in [*plan["writes"], *plan["move"], w.LOG]
              if (root / f).exists() and not os.access(root / f, os.W_OK)]
    if locked:
        raise w.WikiError(f"write-protected: {', '.join(locked)}. Nothing was changed")

    def undo() -> list:
        left = []
        for f in plan["move"]:
            here, there = root / f, root / trash / f
            try:
                if there.exists() and not here.exists():
                    here.parent.mkdir(parents=True, exist_ok=True)
                    there.rename(here)
                elif there.exists():
                    left.append(f"{f} (a new file stands in its place; the old one is in {trash}/{f})")
            except OSError as err:
                left.append(f"{f} (it is in {trash}/{f}: {err.strerror or err})")
        for d, _, _ in os.walk(root / trash, topdown=False):
            with contextlib.suppress(OSError):      # not empty: something is left in it
                os.rmdir(d)
        with contextlib.suppress(OSError):
            os.rmdir(root / "_trash")
        return left

    def same(f: str) -> Path:
        if sha((root / f).read_bytes()) != plan["before"][f]:
            raise w.WikiError(f"{f} was changed by something else meanwhile; make a new plan")
        return root / f

    with w.all_or_nothing(undo):
        for f, data in plan["writes"].items():
            w.write_bytes(same(f), data)
        w.log(root, plan["day"], f"[erase] {rel}; reason: {reason}; plan {plan['hash']}; "
                                 f"{len(plan['move'])} file(s) in {trash}")
        for f in [*plan["move"][1:], plan["move"][0]]:
            to = root / trash / f
            to.parent.mkdir(parents=True, exist_ok=True)
            same(f).rename(to)
    for d in sorted({posixpath.dirname(f) for f in plan["move"][1:]}, key=len, reverse=True):
        while d.startswith("wiki/source-figures/"):         # folders that are empty now
            try:
                (Path(root) / d).rmdir()
            except OSError:
                break
            d = posixpath.dirname(d)
    return trash


def main(argv: list) -> int:
    ap = argparse.ArgumentParser(prog="erase.py", description=__doc__.split("\n")[0])
    ap.add_argument("--root", default=str(w.ROOT), help=argparse.SUPPRESS)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for cmd in ("plan", "apply"):
        p = sub.add_parser(cmd)
        p.add_argument("page")
        if cmd == "apply":
            p.add_argument("hash")
        p.add_argument("--reason", required=True)
    a = ap.parse_args(argv)
    root = Path(a.root)
    reason = " ".join(a.reason.split())
    if not 3 <= len(reason) <= 300:
        raise w.WikiError("the reason must have 3 to 300 characters")
    if w.page_arg(root, a.page) != posixpath.normpath(a.page.replace("\\", "/")):
        raise w.WikiError(f"give the full path of the page: {w.page_arg(root, a.page)}")
    rel = w.page_arg(root, a.page)
    plan = make_plan(root, rel, reason)
    if a.cmd == "plan":
        show(root, rel, reason, plan)
    if plan["blockers"]:
        print("\nThis page cannot be erased yet:")
        for x in plan["blockers"]:
            print(f"  {x}")
        return 1
    if a.cmd == "plan":
        print(f"\nPlan hash: {plan['hash']}\nNothing was written.")
        return 0
    if a.hash.lower() != plan["hash"]:
        raise w.WikiError("the plan hash does not fit: the reason, the day or a file is no longer "
                          "what it was when the plan was made. Nothing was written; make a new plan")
    trash = apply(root, rel, reason, plan)
    print(f"{rel} erased: {len(plan['move'])} file(s) moved to {trash}, {len(plan['writes'])} "
          "file(s) changed, one line added to wiki/log.md.")
    return 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    try:
        sys.exit(main(sys.argv[1:]))
    except (w.WikiError, OSError) as err:
        print(f"erase.py: {err}", file=sys.stderr)
        sys.exit(2)
