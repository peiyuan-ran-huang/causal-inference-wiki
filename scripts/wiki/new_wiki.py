"""Start an empty wiki of your own, with the rules and tools of this one.

  python scripts/wiki/new_wiki.py <folder> [--name "<name of the wiki>"]

The folder must not exist yet, or be empty. The rules, the seven tools and the scripts are copied;
pages, pictures, sources and the log are not. Python 3.9 or later, standard library only, no network.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import wikilib as w

COPY_DIRS = (".claude/skills", "_meta/constitution", "scripts/wiki")
OBSIDIAN = ".obsidian"                 # reader settings for Obsidian, see obsidian_files()
COPY_FILES = ("CLAUDE.md", "AGENTS.md", ".gitignore", "docs/build-your-own-wiki.md")
# the licence of this wiki goes under a name of its own: it does not cover the new wiki's pages
LICENCE, LICENCE_COPY = "LICENSE", "LICENSE-rules-and-tools"

README = """# {name}

A wiki whose pages are drafted by an AI model from sources that I choose, and checked in steps.

- [wiki/overview.md](wiki/overview.md) is the map of the wiki.
- [wiki/index.md](wiki/index.md) lists every page with its status.
- [docs/build-your-own-wiki.md](docs/build-your-own-wiki.md) explains how to work with it.

Each page opens with a banner that gives its status. Read the status before you rely on a page, and
check a claim against the original source before you cite it.

The rules, tools and page format come from the Causal Inference Wiki by Peiyuan (Ran) Huang.{licence}
"""
LICENCE_NOTE = """ The
licence in [LICENSE-rules-and-tools](LICENSE-rules-and-tools) holds for these rules and tools, not for
the pages of this wiki, which are yours to license."""
INDEX = "> Every page carries a banner that gives its status. See [About this wiki](../README.md).\n\n"



def obsidian_files(root: Path) -> list:
    """The Obsidian settings, without window layout, cache and the stored data of plug-ins, which
    may hold keys of the reader."""
    out = []
    for f in sorted((root / OBSIDIAN).rglob("*")):
        parts = f.relative_to(root).parts[1:]
        if not f.is_file() or f.name.startswith("workspace") or "cache" in parts[:-1]:
            continue
        if parts[0] == "plugins" and f.name not in ("main.js", "manifest.json", "styles.css"):
            continue
        out.append(f.relative_to(root).as_posix())
    return out


def bookmarks(data: bytes, there: set) -> bytes:
    """Bookmarks to files that the new wiki has; other kinds stay, emptied groups go."""
    def keep(items: list) -> list:
        out = []
        for x in items:
            if isinstance(x, dict) and x.get("type") == "group":
                x = dict(x, items=keep(x.get("items") or []))
                if not x["items"]:
                    continue
            elif isinstance(x, dict) and "path" in x:
                path = str(x["path"]).strip("/")
                if path not in there and not any(t.startswith(path + "/") for t in there):
                    continue
            out.append(x)
        return out
    try:
        top = json.loads(data.decode("utf-8-sig"))
        top["items"] = keep(top["items"])
    except (ValueError, KeyError, TypeError):
        raise w.WikiError(f"{OBSIDIAN}/bookmarks.json cannot be read; nothing was written")
    return (json.dumps(top, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def main(argv: list) -> int:
    ap = argparse.ArgumentParser(prog="new_wiki.py", description=__doc__.split("\n")[0])
    ap.add_argument("--root", default=str(w.ROOT), help=argparse.SUPPRESS)
    ap.add_argument("folder")
    ap.add_argument("--name", default="My wiki")
    a = ap.parse_args(argv)
    root, new = Path(a.root).resolve(), Path(a.folder).expanduser().resolve()
    if new == root or root in new.parents:
        raise w.WikiError("choose a folder outside this wiki")
    if new.exists() and (not new.is_dir() or any(new.iterdir())):
        raise w.WikiError(f"{new} is not an empty folder; nothing was written")
    todo = [f for f in COPY_FILES if (root / f).is_file()]
    todo += obsidian_files(root)
    for d in COPY_DIRS:
        if not (root / d).is_dir():
            raise w.WikiError(f"{d} is missing in this copy; nothing was written")
        todo += sorted(f.relative_to(root).as_posix() for f in (root / d).rglob("*")
                       if f.is_file() and "__pycache__" not in f.parts)
    licence = next((f for f in (LICENCE, LICENCE_COPY) if (root / f).is_file()), None)
    there = set(todo) | {w.QUEUE, "README.md", w.INDEX, w.OVERVIEW} | ({LICENCE_COPY} if licence else set())
    marks = f"{OBSIDIAN}/bookmarks.json"
    changed = {marks: bookmarks((root / marks).read_bytes(), there)} if marks in todo else {}
    for f in todo:
        data = changed.get(f) or (root / f).read_bytes()
        if f.endswith(".md"):
            text = data.decode("utf-8")
            # links to pages of this wiki would lead nowhere in an empty one
            found = [x for x in w.links(text.replace("\r\n", "\n"), f)
                     if (x.target or "").startswith("wiki/") and x.target not in w.NAVIGATION]
            lines = text.replace("\r\n", "\n").split("\n")
            for x in sorted(found, key=lambda x: (x.line, x.start), reverse=True):
                line = lines[x.line - 1]
                lines[x.line - 1] = line[:x.start] + x.text + line[x.end:]
            data = "\n".join(lines).encode("utf-8")
        w.write_bytes(new / f, data)
    if licence:
        w.write_bytes(new / LICENCE_COPY, (root / licence).read_bytes())
    top, _, _ = w.read_queue(root)
    w.write_text(new / w.QUEUE, w.queue_text(top, []))
    w.write_text(new / "README.md", README.format(name=" ".join(a.name.split()),
                                                licence=LICENCE_NOTE if licence else ""))
    w.write_text(new / w.INDEX, INDEX + w.INDEX_START)
    w.write_text(new / w.INDEX, w.build_index(new, {}))
    w.write_text(new / w.OVERVIEW, INDEX + "# Map of the wiki\n\nThe pages by type, and the source "
                 "pages by topic, each with its status.\n\n## Pages by type\n\n## Source pages by "
                 "topic\n")
    print(f"An empty wiki is in {new} ({len(there)} files).\n"
          "Next: open the folder in Claude Code and give it a first source with /intake or /ingest.\n"
          "To keep a history, run `git init` there yourself.")
    return 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    try:
        sys.exit(main(sys.argv[1:]))
    except w.WikiError as err:
        print(f"new_wiki.py: {err}", file=sys.stderr)
        sys.exit(2)
