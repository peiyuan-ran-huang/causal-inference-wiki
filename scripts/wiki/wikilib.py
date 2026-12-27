"""Shared code of the wiki tools: reading pages, frontmatter, links, the index.

Python 3.9 or later, standard library only. No network, no other program is started here.

The one rule everything in this file is built around: the part of a page from its
`## Personal Notes` heading to the end of the file belongs to the maintainer. It is split off as
bytes, never decoded for use, never searched, never printed, and written back unchanged.
"""
from __future__ import annotations

import contextlib
import hashlib
import html
import os
import posixpath
import re
import tempfile
import unicodedata
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

TYPE_DIRS = {
    "method": "methods", "concept": "concepts", "assumption": "assumptions",
    "estimand": "estimands", "comparison": "comparisons", "pitfall": "pitfalls",
    "synthesis": "syntheses", "entity": "entities", "dag": "dags", "diagram": "diagrams",
    "source": "sources",
}
TYPE_PLURAL = {t: d.capitalize() for t, d in TYPE_DIRS.items()}
TYPE_PLURAL.update({"dag": "DAGs"})
STATUSES = ("draft", "audit-passed", "cross-verified", "reviewed", "canonical", "archived")
STUDY_DESIGNS = ("observational", "RCT", "MR", "TTE", "methods-paper", "textbook-chapter",
                 "commentary")
PARADIGMS = ("Rubin", "Pearl", "Robins", "hybrid")
ESTIMANDS = ("ATE", "ATT", "CATE", "LATE", "ITT", "per-protocol", "NDE", "NIE", "CDE", "TCE")
CONFIDENCE = ("zero", "low", "medium", "high")
IDENTIFIERS = ("pmid", "doi", "isbn", "arxiv_id", "biorxiv_id", "url")
VERBS = ("uses", "assumes", "depends-on", "contradicts", "supersedes", "extends",
         "signalled-by", "operationalized-by", "grounds", "defines")
# the fields that a change of status writes; they are left out of a page's fingerprint
STATUS_FIELDS = ("status", "last_updated", "audit_scope", "audited_on", "audited_by",
                 "cross_model_verified_by", "cross_model_verified_on", "superseded_by")
OTHER_TOPIC = "Other source pages"
INDEX = "wiki/index.md"
OVERVIEW = "wiki/overview.md"
LOG = "wiki/log.md"
QUEUE = "_meta/ingest-pipeline/queue.yml"
NAVIGATION = (INDEX, OVERVIEW, LOG)


class WikiError(Exception):
    """A problem the reader has to see; the tools print it and stop."""


# ---------------------------------------------------------------------------------------------
# the Personal Notes cut
#
# A page is cut at the first line that names Personal Notes in any spelling, so that a heading
# broken up by markup or invisible characters still protects what follows it.

_IGNORABLE = (
    (0x00AD, 0x00AD), (0x034F, 0x034F), (0x061C, 0x061C), (0x115F, 0x1160),
    (0x17B4, 0x17B5), (0x180B, 0x180F), (0x200B, 0x200F), (0x202A, 0x202E),
    (0x2060, 0x206F), (0x3164, 0x3164), (0xFE00, 0xFE0F), (0xFEFF, 0xFEFF),
    (0xFFA0, 0xFFA0), (0xFFF0, 0xFFF8), (0x1BCA0, 0x1BCA3), (0x1D173, 0x1D17A),
    (0xE0000, 0xE0FFF),
)
_INLINE_TAG = re.compile(r"<[^<>]*>")
_INLINE_MARKUP = tuple(re.compile(p) for p in (
    r"%%.*?%%", r"<!--.*?-->", r"""<[A-Za-z/!?][^>"']*(?:(?:"[^"]*"|'[^']*')[^>"']*)*>""",
    r"\[\^[^\]]*\]", r"\]\([^)]*\)", r"\[\[[^\]|]*\|"))


_DROP = dict.fromkeys(code for a, b in _IGNORABLE for code in range(a, b + 1))
_DROP.update(dict.fromkeys(
    code for code in range(0x110000) if unicodedata.category(chr(code)) == "Cf"))
_PLAIN = re.compile(r"[^a-z0-9]+")
_MARKED = re.compile(r"[&<%\[\]]")


def _fold(t: str) -> str:
    """Letters and digits only, lower case, without invisible characters."""
    if t.isascii():
        return _PLAIN.sub("", t.lower())
    t = unicodedata.normalize("NFKC", t).translate(_DROP)
    t = unicodedata.normalize("NFKC", t.casefold()).translate(_DROP)
    return "".join(ch for ch in t if ch.isalnum())


def _unescaped(line: str) -> str:
    if line.isascii() and "&" not in line:
        return _fold(line)
    t = unicodedata.normalize("NFKD", html.unescape(line))
    return _fold("".join(ch for ch in t if not unicodedata.category(ch).startswith("M")))


def _untagged(line: str) -> str:
    return _unescaped(_INLINE_TAG.sub("", line))


def _unmarked(line: str) -> str:
    for rx in _INLINE_MARKUP:
        line = rx.sub("", line)
    return _unescaped(line)


NOTES = "## Personal Notes"
_HEADING_LIKE = re.compile(r"^\s*[^\sA-Za-z0-9\"'(*_|$>+-]")


def notes_line(lines: list):
    """1-based number of the first line that names Personal Notes, or None. The two words side by
    side count on every line; with something between them only on a short line that starts like a
    heading or markup."""
    best = None
    simple = {}         # lines without markup look the same in every view
    for view in (_fold, _unescaped, _untagged, _unmarked):
        parts, owner = [], []
        for k, line in enumerate(lines, 1):
            v = simple.get(k)
            if v is None:
                v = view(line.rstrip("\r"))
                if line.isascii() and not _MARKED.search(line):
                    simple[k] = v
            parts.append(v)
            owner.extend([k] * len(v))
            i = v.find("personal")
            if i >= 0 and v.find("notes", i + 8) >= 0 and (best is None or k < best) and (
                    "personalnotes" in v or (len(v) <= 80 and _HEADING_LIKE.match(line))):
                best = k
        i = "".join(parts).find("personalnotes")
        if i >= 0 and (best is None or owner[i] < best):
            best = owner[i]
    return best


def split_notes(raw: bytes):
    """(head, tail, line): head + tail == raw; tail starts at the 1-based line, or is empty and
    line is None when the page has no Personal Notes heading."""
    lines = raw.decode("utf-8").split("\n")
    k = notes_line(lines)
    if k is None:
        return raw, b"", None
    if k > 1 and lines[k - 2].strip() == "<!--":
        k -= 1
    pos = 0
    for _ in range(k - 1):
        pos = raw.index(b"\n", pos) + 1
    return raw[:pos], raw[pos:], k


# ---------------------------------------------------------------------------------------------
# frontmatter: `key: value`, `key: [a, b]`, and `key:` followed by `- item` lines

_KEY = re.compile(r"^([A-Za-z_][A-Za-z0-9_-]*):(?:[ \t]+(.*))?$")
_MORE = re.compile(r"^\s*-\s|^\s+[^\s#]")      # a further line of the field above it


def _scalar(s: str) -> str:
    s = s.strip()
    m = re.match(r"""(?:"((?:[^"\\]|\\.)*)"|'((?:[^']|'')*)')\s*(?:\s#.*)?$""", s)
    if m and m.group(1) is not None:
        return re.sub(r'\\(["\\/])', r"\1", m.group(1))
    if m:
        return m.group(2).replace("''", "'")
    if s[:1] in ('"', "'"):
        raise ValueError("a quotation mark is not closed, or text follows it")
    if s[:1] in "{&*!|>%@`":
        raise ValueError("this kind of value is not supported; use text, a number or a list")
    if ": " in s or s.endswith(":"):
        raise ValueError("a value that holds a colon and a space must stand in quotation marks")
    s = re.split(r"\s#", s, maxsplit=1)[0].rstrip()
    return "" if s in ("null", "~") else s


def _items(s: str) -> list:
    """The items of an inline list, without its brackets; commas inside quotes are kept."""
    out, cur, quote, k = [], "", "", 0
    while k < len(s):
        ch = s[k]
        if quote:
            cur += ch
            if ch == "\\" and quote == '"' and k + 1 < len(s):
                cur += s[k + 1]
                k += 1
            elif ch == quote:
                quote = ""
        elif ch in "\"'" and not cur.strip():
            quote = ch
            cur += ch
        elif ch == ",":
            out.append(cur)
            cur = ""
        elif ch in "[]{}":
            raise ValueError("a list inside a list is not supported")
        else:
            cur += ch
        k += 1
    if quote:
        raise ValueError("a quotation mark is not closed")
    if cur.strip() or not out:
        out.append(cur)
    return [_scalar(x) for x in out if x.strip()]


def parse_fields(lines: list, first: int = 1):
    """(fields, problems) of frontmatter lines. Every value is a string or a list of strings."""
    fields, problems, key = {}, [], None
    for k, line in enumerate(lines, first):
        line = line.rstrip("\r")
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        item = re.match(r"^\s*-\s+(.*)$", line)
        try:
            if item and key is not None and isinstance(fields[key], list):
                fields[key].append(_scalar(item.group(1)))
                continue
            m = _KEY.match(line)
            if not m:
                raise ValueError("neither `field: value` nor a list item")
            name, value = m.group(1), (m.group(2) or "").strip()
            if name in fields:
                raise ValueError(f"the field {name} is given twice")
            key = None
            if value.startswith("["):
                end = re.match(r"^\[(.*)\]\s*(?:#.*)?$", value)
                if not end:
                    raise ValueError("the list is not closed on the same line")
                fields[name] = _items(end.group(1))
            elif value:
                fields[name] = _scalar(value)
            else:
                fields[name] = []
                key = name
        except ValueError as err:
            problems.append(f"line {k}: {err}")
    for name, value in fields.items():
        if value == [] and not any(re.match(rf"^{re.escape(name)}:\s*\[", x) for x in lines):
            fields[name] = ""
    return fields, problems


def as_list(value) -> list:
    if isinstance(value, list):
        return value
    return [value] if value else []


def field_line(name: str, value) -> str:
    def one(v: str) -> str:
        v = re.sub(r"[\x00-\x1f]+", " ", str(v))
        plain = re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9 ._()/+-]*", v) and v == v.strip()
        low = v.lower() in ("null", "true", "false", "yes", "no", "on", "off")
        number = re.fullmatch(r"\d+\.\d*|0\d+", v)     # 2603.15920 would lose its last digit elsewhere
        return v if plain and not low and not number else '"' + v.replace("\\", "\\\\").replace('"', '\\"') + '"'
    if isinstance(value, list):
        return f"{name}: [" + ", ".join(one(v) for v in value) + "]"
    return f"{name}: {one(value)}"


# ---------------------------------------------------------------------------------------------
# pages

ONE_VALUE = ("title", "type", "status", "created", "last_updated", "citation_key", "study_design",
             "audited_on", "audited_by", "cross_model_verified_by", "cross_model_verified_on",
             "superseded_by", "drafted_by")


class Page:
    """One page: `head` is its text above Personal Notes with LF line ends; `tail` is the rest,
    as bytes that nothing here looks into."""

    def __init__(self, root: Path, rel: str):
        self.root, self.rel = Path(root), rel
        self.raw = (self.root / rel).read_bytes()
        try:
            head, self.tail, self.notes_at = split_notes(self.raw)
            text = head.decode("utf-8")
        except UnicodeDecodeError as err:
            raise WikiError(f"{rel}: not valid UTF-8 ({err.reason} at byte {err.start})")
        self.bom = text.startswith("\ufeff")
        if self.bom:
            text = text[1:]
        self.crlf = "\r\n" in text
        self.mixed = self.crlf and "\n" in text.replace("\r\n", "")
        self.head = text.replace("\r\n", "\n")
        self.load()

    def load(self) -> None:
        """Read the frontmatter and find where the body starts."""
        self.fields, self.problems, self.body_at = {}, [], 0
        lines = self.head.split("\n")
        if lines[0] != "---":
            self.problems.append("no frontmatter: the first line must be ---")
            return
        try:
            end = lines.index("---", 1)
        except ValueError:
            self.problems.append("the frontmatter is not closed by a line ---")
            return
        self.fields, self.problems = parse_fields(lines[1:end], 2)
        for name in ONE_VALUE:
            if isinstance(self.fields.get(name), list) and self.fields[name]:
                self.problems.append(f"the field {name} takes one value, not a list")
                self.fields[name] = ""
        self.body_at = end + 1          # 0-based line where the body starts

    @property
    def odd_cut(self) -> bool:
        """True if the unread part starts at a line other than the plain heading."""
        if self.notes_at is None:
            return False
        return self.tail.split(b"\n", 1)[0].decode("utf-8").strip() != NOTES

    @property
    def questions_unseen(self) -> bool:
        """True for a source page with no Open Questions section in the part that is read, although
        an unread part follows: the section may stand there. It is not looked for."""
        return (self.notes_at is not None and self.get("type") == "source"
                and not re.search(r"^## Open Questions\s*$", self.head, re.M))

    def get(self, name: str, default=""):
        return self.fields.get(name, default)

    @property
    def body(self) -> str:
        return "\n".join(self.head.split("\n")[self.body_at:])

    def bytes_for(self, head: str) -> bytes:
        if self.mixed:
            raise WikiError(f"{self.rel}: mixed line ends (LF and CRLF); make them uniform first")
        text = head.replace("\n", "\r\n") if self.crlf else head
        return (b"\xef\xbb\xbf" if self.bom else b"") + text.encode("utf-8") + self.tail

    def save(self, head: str) -> None:
        """Write a new head; the Personal Notes part must come back byte for byte."""
        new = self.bytes_for(head)
        cut = split_notes(new)
        if self.notes_at is None and cut[1].decode("utf-8").strip() == NOTES:
            # a page without the section gets it, empty
            head = head[:head.rindex(NOTES)]
            self.tail, self.notes_at = cut[1], cut[2]
        elif cut[1] != self.tail:
            raise WikiError(f"{self.rel}: the change would move or touch Personal Notes, or names "
                            "them in another line; not written")
        if (self.root / self.rel).read_bytes() != self.raw:
            raise WikiError(f"{self.rel}: the file was changed by something else meanwhile; not written")
        write_bytes(self.root / self.rel, new)
        self.raw, self.head = new, head
        self.load()

    def with_fields(self, changes: dict) -> str:
        """The head with frontmatter fields set, or removed where the value is None."""
        if not self.body_at:
            raise WikiError(f"{self.rel}: {'; '.join(self.problems)}")
        lines = self.head.split("\n")
        end = self.body_at - 1
        front = lines[1:end]
        for name, value in changes.items():
            at = next((k for k, x in enumerate(front) if re.match(rf"^{re.escape(name)}:", x)), None)
            stop = at
            if at is not None:
                stop = at + 1
                for k in range(stop, len(front)):
                    if _MORE.match(front[k]):
                        stop = k + 1
                    elif front[k].strip() and not front[k].lstrip().startswith("#"):
                        break
            new = [] if value is None else [field_line(name, value)]
            if at is not None:      # remarks between the items stay, below the new line
                new += [x for x in front[at + 1:stop] if x.lstrip().startswith("#")]
            if at is None:
                front += new
            else:
                front[at:stop] = new
        return "\n".join(["---"] + front + ["---"] + lines[end + 1:])

    def fingerprint(self) -> str:
        """SHA-256 of what a check judges: the head without the banner and the status fields, so
        a change of status keeps it and any other change does not."""
        lines = self.head.split("\n")
        keep, skip = [], False
        for line in lines[:self.body_at]:
            m = _KEY.match(line)
            if m:
                skip = m.group(1) in STATUS_FIELDS
            elif not _MORE.match(line):
                skip = False
            if not skip:
                keep.append(line)
        body = lines[self.body_at:]
        at = next((k for k, x in enumerate(body) if x.strip()), None)
        if at is not None and body[at].startswith("> **Status: "):      # the banner, only there
            del body[at]
        text = "\n".join(keep) + "\n" + "\n".join(body).strip("\n") + "\n"
        return hashlib.sha256(text.encode("utf-8")).hexdigest()


_written = None         # inside all_or_nothing: path -> [content before, content written last]


def write_bytes(path: Path, data: bytes) -> None:
    """Write through a temporary file in the same folder, so a crash leaves the old file."""
    path = Path(path)
    if path.exists() and not os.access(path, os.W_OK):
        raise WikiError(f"{path}: the file is write-protected")
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=".wiki-", dir=str(path.parent))
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        if _written is not None:
            _written.setdefault(path, [path.read_bytes() if path.exists() else None, None])[1] = data
        # a temporary file is private to its writer; give it the usual rights
        os.chmod(tmp, path.stat().st_mode & 0o777 if path.exists() else 0o644)
        os.replace(tmp, str(path))
    except BaseException:
        if os.path.exists(tmp):
            os.chmod(tmp, 0o600)        # Windows does not delete a read-only file
            os.unlink(tmp)
        raise


def put_back() -> list:
    """Undo what this run has written since all_or_nothing began. A file that something else has
    changed since then is left as it is. Returns the names of the files that were not put back."""
    global _written
    done, _written, left = _written or {}, None, []
    for p, (old, new) in done.items():
        try:
            now = p.read_bytes() if p.exists() else None
            if now == old:
                continue
            if now != new:
                left.append(f"{p} (changed by something else meanwhile, left as it is)")
            elif old is None:
                p.unlink()
            else:
                write_bytes(p, old)
        except (OSError, WikiError) as err:
            left.append(f"{p} ({getattr(err, 'strerror', None) or err})")
    return left


@contextlib.contextmanager
def all_or_nothing(undo=lambda: []):
    """If the block fails, everything it wrote through write_bytes is put back, after `undo`, which
    returns the names of what it could not undo."""
    global _written
    _written = {}
    try:
        yield
    except BaseException as err:
        left = undo() + put_back()
        why = str(err) or type(err).__name__
        if not left and re.search(r"nothing was (?:written|changed)|not written", why, re.I):
            raise                       # it says so already
        raise WikiError(f"{why}. " + ("Nothing was changed" if not left else
                                      "This stopped half-way; not put back: " + "; ".join(left))) from err
    finally:
        _written = None


def read_text(path: Path) -> str:
    try:
        return Path(path).read_bytes().decode("utf-8").replace("\r\n", "\n")
    except UnicodeDecodeError as err:
        raise WikiError(f"{path}: not valid UTF-8 ({err.reason} at byte {err.start})")


def write_text(path: Path, text: str) -> None:
    """Write text and keep the line ends that the file has."""
    path = Path(path)
    crlf = path.exists() and b"\r\n" in path.read_bytes()
    write_bytes(path, (text.replace("\n", "\r\n") if crlf else text).encode("utf-8"))


def page_paths(root: Path) -> list:
    """Every content page: the .md files in the folders of the page types."""
    out = []
    for folder in TYPE_DIRS.values():
        d = Path(root) / "wiki" / folder
        if d.is_dir():
            out += [f"wiki/{folder}/{p.name}" for p in d.iterdir()
                    if p.suffix == ".md" and not p.is_symlink()]
    return sorted(out)


def load_pages(root: Path) -> dict:
    return {rel: Page(root, rel) for rel in page_paths(root)}


def page_arg(root: Path, arg: str) -> str:
    """The repository path of a page the reader named: a path, or just the file name."""
    text = arg.strip().replace("\\", "/")
    p = Path(text)
    full = p if p.is_absolute() else Path(root) / text
    try:
        rel = full.resolve().relative_to(Path(root).resolve()).as_posix()
    except ValueError:
        raise WikiError(f"{arg}: outside this wiki")
    pages = page_paths(root)
    if rel in pages:
        return rel
    if "/" in text:
        raise WikiError(f"{arg}: no such page")
    name = posixpath.basename(text)
    name = name if name.endswith(".md") else name + ".md"
    hits = [x for x in pages if posixpath.basename(x) == name]
    if len(hits) == 1:
        return hits[0]
    raise WikiError(f"{arg}: " + ("no such page" if not hits else "several pages: " + ", ".join(hits)))


# ---------------------------------------------------------------------------------------------
# links

_FENCE = re.compile(r"^ {0,3}(?:> ?)*\s*(`{3,}|~{3,})(.*)$")
_CODE = re.compile(r"(?<!`)(`+)(?!`)(.+?)(?<!`)\1(?!`)")
LINK = re.compile(r"(!?)\[((?:[^\[\]\\]|\\.|\[[^\[\]]*\])*)\]\(\s*(<[^<>]*>|[^()\s]*(?:\([^()\s]*\)[^()\s]*)*)"
                  r"(?:\s+(?:\"[^\"]*\"|'[^']*'))?\s*\)")
SCHEME = re.compile(r"^(?:[A-Za-z][A-Za-z0-9+.-]*:|//)")


def visible_lines(text: str) -> list:
    """(line number, line, line with code blanked) outside fenced blocks."""
    out, fence = [], ""
    for k, line in enumerate(text.split("\n"), 1):
        m = _FENCE.match(line)
        if fence:
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence) and not m.group(2).strip():
                fence = ""
            continue
        if m and not (m.group(1)[0] == "`" and "`" in m.group(2)):
            fence = m.group(1)
            continue
        out.append((k, line, _CODE.sub(lambda c: "\x00" * len(c.group(0)), line)))
    return out


def inside(path: str) -> bool:
    """False for a path that leaves this folder: absolute, with a drive or a server, or with `..`."""
    return not re.match(r"/|[A-Za-z]:|\.\.(?:/|$)", posixpath.normpath(path.replace("\\", "/")))


class Link:
    def __init__(self, line, start, end, image, text, url, target, anchor):
        self.line, self.start, self.end, self.image = line, start, end, image
        self.text, self.url, self.target, self.anchor = text, url, target, anchor


def links(text: str, from_page: str) -> list:
    """Every Markdown link and image outside code. `target` is the repository path it points to,
    or None for a web address, or `..` if it leads out of the repository."""
    out = []
    for k, line, masked in visible_lines(text):
        for m in LINK.finditer(masked):
            if m.start() and masked[m.start() - 1] == "\\":
                continue
            url = m.group(3).strip("<>")
            target, anchor = None, ""
            if url and not SCHEME.match(url):
                path, _, anchor = url.partition("#")
                path = urllib.parse.unquote(path).replace("\\", "/")
                target = (posixpath.normpath(posixpath.join(posixpath.dirname(from_page), path))
                          if path else from_page)
                if re.match(r"[/\\]|[A-Za-z]:", path) or not inside(target):
                    target = ".."
            out.append(Link(k, m.start(), m.end(), bool(m.group(1)),
                            line[m.start(2):m.end(2)], url, target, anchor))
    return out


def rel_url(from_page: str, to_path: str, anchor: str = "") -> str:
    rel = posixpath.relpath(to_path, posixpath.dirname(from_page))
    return urllib.parse.quote(rel, safe="/-._~") + ("#" + anchor if anchor else "")


def slug(heading: str) -> str:
    """The anchor GitHub gives a heading (without the -1, -2 of repeated headings)."""
    t = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", heading.strip())
    t = re.sub(r"[`*]", "", t).lower()
    return "".join(c for c in t.replace(" ", "-") if c.isalnum() or c in "-_")


def anchors(text: str) -> set:
    seen, out = {}, set()
    for _, line, _ in visible_lines(text):
        m = re.match(r"^ {0,3}#{1,6}\s+(.*?)\s*#*\s*$", line)
        if m:
            s = slug(m.group(1))
            n = seen.get(s, 0)
            seen[s] = n + 1
            out.add(f"{s}-{n}" if n else s)
        out.update(re.findall(r'<a\s+(?:id|name)="([^"]+)"', line))
    return out


def sections(text: str) -> list:
    """(heading, first line, last line, section text) of each level-2 section; line numbers are
    1-based in the text given."""
    lines = text.split("\n")
    heads = [(k, re.match(r"^##\s+(.*?)\s*$", line)) for k, line, _ in visible_lines(text)]
    heads = [(k, m.group(1)) for k, m in heads if m]
    out = []
    for n, (k, name) in enumerate(heads):
        stop = heads[n + 1][0] - 1 if n + 1 < len(heads) else len(lines)
        out.append((name, k, stop, "\n".join(lines[k - 1:stop])))
    return out


# ---------------------------------------------------------------------------------------------
# index and overview

def esc_link(s: str) -> str:
    return re.sub(r"(?<!\\)([\[\]|])", r"\\\1", s)


def esc_cell(s: str) -> str:
    return re.sub(r"(?<!\\)\|", r"\\|", s)


def page_name(rel: str) -> str:
    return posixpath.basename(rel)[:-3]


INDEX_START = ("# Index of pages\n\nEvery content page, grouped by page type, with its status.\n")


_OWN = re.compile(r"^ {0,3}#{1,6}\s+\W*personal\W+notes\b", re.I)


def own_part(text: str) -> tuple:
    """(text, rest) of the index, the map or the README: the rest starts at a Personal Notes heading
    and is the maintainer's, as on a page."""
    lines = text.split("\n")
    k = next((k for k, x in enumerate(lines) if _OWN.match(x)), len(lines))
    return "\n".join(lines[:k]) + ("\n" if 0 < k < len(lines) else ""), "\n".join(lines[k:])


_TABLE = rf"## (?:{'|'.join(t.capitalize() for t in TYPE_DIRS)}) pages \(\d+\)"
_HEAD = re.compile(r"\|\s*Page\s*\|\s*Title\s*\|\s*Status\s*\|\s*")
_LINE = re.compile(r"\|(?:\s*:?-+:?\s*\|)+\s*")
_ROW = re.compile(rf"\|\s*\[(.*?)\]\(((?:{'|'.join(TYPE_DIRS.values())})/[^)\s]+\.md)\)\s*\|(.*)")
_CELLS = re.compile(rf"(?:\\.|[^|\\])*\|\s*(?:{'|'.join(STATUSES)}|unknown)\s*\|\s*")


def _row(line: str, whole: bool = True) -> bool:
    """A row as build_index writes it; whole=False: at least its first cell."""
    m = _ROW.fullmatch(line)
    return bool(m and m.group(1) == esc_link(page_name(urllib.parse.unquote(m.group(2))))
                and (not whole or _CELLS.fullmatch(m.group(3))))


def _tables(lines: list) -> tuple:
    """(k, heading of the last table): the tool's tables, each of them whole, stand in lines[:k]."""
    k, last = 0, ""
    while True:
        at = k
        while at < len(lines) and not lines[at].strip():
            at += 1
        if at == len(lines) or not re.fullmatch(_TABLE, lines[at]):
            return at, last
        name, at = lines[at], at + 1
        while at < len(lines) and not lines[at].strip():
            at += 1
        if not (at + 1 < len(lines) and _HEAD.fullmatch(lines[at]) and _LINE.fullmatch(lines[at + 1])):
            return k, last
        at += 2
        while at < len(lines) and _row(lines[at]):
            at += 1
        k, last = at, name


def _stray(lines: list) -> bool:
    """Is a part of the tool's tables among these lines, which should be the maintainer's? Rows in
    a table with a header line do not count: that is a table of the maintainer's own."""
    for k, x in enumerate(lines):
        if re.fullmatch(_TABLE, x):
            return True
        if _row(x, False):
            top = k
            while top and lines[top - 1].startswith("|"):
                top -= 1
            if k - top < 2 or not _LINE.fullmatch(lines[top + 1]):
                return True
    return False


def build_index(root: Path, pages: dict) -> str:
    """wiki/index.md as it should be. What stands above its first table heading or below its last
    table is kept."""
    path = Path(root) / INDEX
    old = read_text(path) if path.exists() else INDEX_START
    first = re.search(rf"^{_TABLE}$", old, re.M)
    top = (old[:first.start()] if first else old).rstrip("\n")
    below = old[first.start():].split("\n") if first else []
    k, last = _tables(below)
    # the table of source pages is always written, as the last one
    if first and ((not last.startswith("## Source pages (")
                   and any(re.fullmatch(_TABLE, x) for x in below[k:]))
                  or _stray(own_part("\n".join(below[k:]))[0].split("\n"))):
        raise WikiError(f"{INDEX}, line {old[:first.start()].count(chr(10)) + k + 1}: this line is not the tool's. "
                        "Move your own text above the first table or below the last one, "
                        "a table with a header line of its own; it would be lost here")
    own = "\n".join(below[k:])
    out = [top, ""]
    for t in TYPE_DIRS:
        ps = [p for p, page in pages.items() if page.get("type") == t]
        if not ps and t in ("dag", "diagram"):
            continue
        ps.sort(key=lambda p: posixpath.basename(p) if t == "source"
                else (str(pages[p].get("title")).casefold(), p))
        out += [f"## {t.capitalize()} pages ({len(ps)})", "", "| Page | Title | Status |",
                "| --- | --- | --- |"]
        out += [f"| [{esc_link(page_name(p))}]({rel_url(INDEX, p)}) | "
                f"{esc_cell(str(pages[p].get('title')))} | "
                f"{pages[p].get('status') if pages[p].get('status') in STATUSES else 'unknown'} |" for p in ps]
        out.append("")
    return "\n".join(out) + ("\n" + own if own else "")


_BULLET = re.compile(r"^(\s*(?:-|\d+\.)\s+)\[((?:[^\[\]\\]|\\.|\[[^\]]*\])*)\]\(([^)\s]+)\) \(([a-z-]+)\)\s*$")


def overview_entries(text: str) -> list:
    """(0-based line, marker, title, page, status) of every page bullet on the map page."""
    out = []
    for k, line in enumerate(text.split("\n")):
        m = _BULLET.match(line)
        if m:
            target = posixpath.normpath(posixpath.join("wiki", urllib.parse.unquote(m.group(3))))
            out.append((k, m.group(1), m.group(2), target, m.group(4)))
    return out


def overview_set(text: str, page: Page) -> str:
    """Bring title and status of every bullet of this page up to date."""
    text, own = own_part(text)
    lines = text.split("\n")
    for k, marker, _, target, _ in overview_entries(text):
        if target == page.rel:
            lines[k] = (f"{marker}[{esc_link(page.get('title'))}]({rel_url(OVERVIEW, page.rel)}) "
                        f"({page.get('status')})")
    return "\n".join(lines) + own


def overview_add(text: str, page: Page, topic: str = "") -> str:
    """Add a bullet for a new page: by type, or for a source page under a topic heading."""
    text, own = own_part(text)
    lines = text.rstrip("\n").split("\n")
    if page.get("type") == "source":
        part, group = "Source pages by topic", topic or OTHER_TOPIC
    else:
        part, group = "Pages by type", TYPE_PLURAL[page.get("type")]

    def end_of(at: int, level: int) -> int:
        k = at + 1
        while k < len(lines) and not re.match(rf"^#{{1,{level}}}\s", lines[k]):
            k += 1
        return k

    if f"## {part}" not in lines:
        lines += ["", f"## {part}", ""]
    at = lines.index(f"## {part}")
    stop = end_of(at, 2)
    head = next((k for k in range(at, stop) if lines[k] == f"### {group}"), None)
    bullet = f"- [{esc_link(page.get('title'))}]({rel_url(OVERVIEW, page.rel)}) ({page.get('status')})"
    if head is None:
        lines[stop:stop] = [f"### {group}", "", bullet, ""]
    else:
        stop = end_of(head, 3)
        rows = [k for k in range(head, stop) if _BULLET.match(lines[k])]
        key = (posixpath.basename(page.rel) if page.get("type") == "source"
               else page.get("title").casefold())
        known = {e[0]: (posixpath.basename(e[3]) if page.get("type") == "source"
                        else re.sub(r"\\(.)", r"\1", e[2]).casefold())
                 for e in overview_entries("\n".join(lines))}
        after = next((k for k in rows if known[k] > key), rows[-1] + 1 if rows else head + 2)
        lines[after:after] = [bullet]
    return "\n".join(lines).rstrip("\n") + "\n" + ("\n" + own if own else "")


def log(root: Path, day: str, line: str) -> None:
    """Append one line to wiki/log.md under the heading of the day; earlier lines stay."""
    path = Path(root) / LOG
    text = read_text(path) if path.exists() else (
        "# Log\n\nWhat the tools did, by day. Lines are only added, never changed.\n")
    text = text.rstrip("\n") + "\n"
    days = re.findall(r"^## (\d{4}-\d\d-\d\d)$", text, re.M)
    if not days or days[-1] != day:
        text += f"\n## {day}\n\n"
    write_text(path, text + "- " + " ".join(line.split()) + "\n")


# ---------------------------------------------------------------------------------------------
# the queue: a list of flat entries

QUEUE_FIELDS = ("title", "authors", "year", "venue", "doi", "pmid", "arxiv_id", "url", "state",
                "file", "page", "added", "note")
QUEUE_STATES = ("to-download", "ready", "drafted", "skipped")


class Entry(dict):
    """An entry of the queue, with the comment lines above it, and below it if it is the last."""
    above = below = ()


def read_queue(root: Path):
    """(text above the entries, entries, problems) of the queue file."""
    path = Path(root) / QUEUE
    if not path.exists():
        return "queue:\n", [], [f"{QUEUE} is missing"]
    lines = read_text(path).split("\n")
    start = next((k for k, x in enumerate(lines) if re.match(r"^queue:", x)), None)
    if start is None:
        return "\n".join(lines), [], ["the line `queue:` is missing"]
    top = "\n".join(lines[:start]) + ("\n" if start else "") + "queue:\n"
    entries, problems, block, first, above, notes = [], [], [], 0, [], []

    def close():
        if block:
            fields, bad = parse_fields(block, first)
            problems.extend(bad)
            entries.append(Entry(fields))
            entries[-1].above = above

    for k, line in enumerate(lines[start + 1:], start + 2):
        if not line.strip():
            continue
        if line.lstrip().startswith("#"):
            notes.append(line)
            continue
        m = re.match(r"^  - (.*)$", line)
        if m:
            close()
            block, first, above, notes = [m.group(1)], k, notes, []
        elif block and re.match(r"^    \S", line):
            block.append(line[4:])
            above, notes = above + notes, []
        else:
            problems.append(f"line {k}: not part of an entry")
    close()
    if entries:
        entries[-1].below = notes
    else:
        top += "".join(x + "\n" for x in notes)
    return top, entries, problems


def queue_text(top: str, entries: list) -> str:
    out = top
    for e in entries:
        out += "".join(x + "\n" for x in getattr(e, "above", ()))
        names = [n for n in QUEUE_FIELDS if e.get(n)] + [n for n in e if n not in QUEUE_FIELDS and e[n]]
        for n, name in enumerate(names):
            out += ("  - " if n == 0 else "    ") + field_line(name, e[name]) + "\n"
        out += "".join(x + "\n" for x in getattr(e, "below", ()))
    return out


def write_queue(root: Path, top: str, entries: list) -> None:
    write_text(Path(root) / QUEUE, queue_text(top, entries))
