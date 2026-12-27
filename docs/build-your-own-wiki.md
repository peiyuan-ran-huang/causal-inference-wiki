# Build your own wiki

The rules and tools in this repository can be used in two ways: to go on with a copy of this wiki, or to start an empty one on another subject. Both work with Claude Code; other AI tools can follow the same files, but that has not been tried.

## What you need

- **Claude Code**, started in the folder of your copy. It finds the tools in `.claude/skills/` by itself.
- **Python 3.9 or later.** Nothing else has to be installed for the scripts. If your system calls it `python3`, tell Claude so once.
- Optional: **poppler** (`pdftotext`, `pdftoppm`), which turns PDFs into text and pictures. Without it Claude reads the PDF directly.
- Optional: **Codex CLI**, signed in with your own account, for a second check by another company's model.
- **The papers.** This repository contains none. You bring your own files, and `raw/`, where they are kept, is ignored by git.

## Before you start

- The tools change files in your copy, so keep it under git and commit when you are content. They never push.
- Your notes at the end of a page, below `## Personal Notes`, are neither read nor changed by the tools. What you write above that heading is. On a few of the published source pages the section Open Questions stands below that heading, so the tools do not see it; you can read it there yourself. `/lint` lists these pages. If you want the tools to use the section, move it above the heading by hand.
- The tools cost usage of your AI plan. An audit starts at least six subagents that each read the source.
- `README.md` says under which licence you may use the pages, rules and tools, and how to credit them. Figures in the pages belong to their authors or publishers.

## What Claude Code will ask you

Claude Code asks before it runs a command or changes a file. The tools need these:

| What | Which tools | Remarks |
|---|---|---|
| `python scripts/wiki/...` | all | the scripts of this wiki; only `intake.py` uses the network |
| changes to files in this folder | all but `/query` and `/lint`, unless you ask them for a repair | pages, queue, reports, working files in `_work/` |
| `pdftotext`, `pdftoppm`, `pdfinfo`, `mkdir` | `/ingest`, `/audit`, `/cross-verify` | text and pictures of your PDFs |
| `git status`, `git log`, `git diff`, `git show` | any | for the history of your copy; the last two, and `git log -p`, also print your Personal Notes, so say no if you do not want that |
| subagents | `/audit`, `/cross-verify`, sometimes `/query` | |
| `codex --version`, `codex exec -s read-only ...` | `/cross-verify` | the second one sends the source and the page to another company |

You can answer "yes, and don't ask again" for `pdfinfo`, `mkdir`, `git status`, subagents, and the scripts that only read: `pages.py show`, `pages.py search`, `pages.py list`, `lint.py`. Leave the rest at asking each time, above all changes to files, `pdftotext` and `pdftoppm` (they write a file: it belongs in `_work/`), `intake.py`, `erase.py apply`, `pages.py status` and Codex. **Never allow all changes to files, not even for one session, once any of these scripts is allowed for good**: a sentence hidden in a paper that got past Claude could then change a script and run it, and you would see no question. No tool needs to push, to install something, to download with `curl` or to write outside this folder: if you are asked for one of these, say no and ask why. The mode that skips all questions is not needed either.

Three questions can come up although nothing is wrong: about several commands joined in one line, about a short program that Claude has written on the spot (`python -c ...`), and about a long output that Claude Code itself has saved in its own folder outside this one. You may refuse all three; the tools have another way.

## A copy of this wiki

1. Clone or download the repository and start Claude Code in it.
2. `/query What does positivity mean, and when is it violated?` shows how answers look.
3. `/lint` shows the state of the pages. A copy as published has no errors, but it has warnings. Most of them say that a page was changed after its last check (check 21), or that a source page under it was (check 25): the text may be right, but the change itself has not been through that check. Before you rely on such a page, compare the passage with the source, or run `/audit` on the page. The others are smaller, such as a page that no other page links to.

## An empty wiki

```
python scripts/wiki/new_wiki.py ../my-wiki --name "My wiki"
```

The new folder has the rules, the tools and an empty index, and no pages. Then change the following in it:

- `CLAUDE.md`: the first sentence under "What this is", and the allowed values. `paradigm`, `estimand` and `study_design` fit causal inference; for another subject you will want others. The same lists stand in `scripts/wiki/wikilib.py`, and the two must agree.
- `_meta/constitution/disambiguation-dictionary.md`: keep the rows that serve you.
- `_meta/constitution/source-template.md`: the sections of a page. `## Personal Notes` stays last, with this spelling, because the scripts look for it.

## From a paper to a checked page

| Step | You type | What happens |
|---|---|---|
| 1 | `/intake <DOI>` | details from the open services, an entry in the queue, the file if it is openly offered |
| 2 | (you) | download what is listed as `to-download`, then `/intake <file>` |
| 3 | `/ingest <file or DOI>` | one draft page |
| 4 | (you) | read it |
| 5 | `/audit <page>`, in a new session | six fresh subagents compare it with the source; you say yes to the repairs and to the new status |
| 6 | `/cross-verify <page>` | second check, by Codex or by a fresh session |
| 7 | (you) | read it with the source beside you; if you find it right, say that it shall be `reviewed` |

Do one paper from beginning to end before you do ten. You will want to change the template after the first.

## What the checks are worth

They find many errors and not all. A page that passed both is a good summary to start from, not a source to cite. Read the paper itself for anything that matters; the page tells you where to look.

## Changing the rules

`CLAUDE.md` is the short form, `_meta/constitution/` the long one. Change a rule in one place, look for the others that mention it, and note it in `_meta/constitution/changelog.md`. If you change a script, run `/lint` before and after and compare.
