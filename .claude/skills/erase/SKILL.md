---
name: erase
description: Take one page out of this wiki with its pictures, index row, map entry, links from other pages and queue entry. First shows a plan and a hash and writes nothing; applies it only with that hash. Use only for /erase <page> "<reason>" and /erase --apply <page> <plan hash>, typed by the maintainer.
disable-model-invocation: true
---

# /erase <page> "<reason>" and /erase --apply <page> <plan hash>

Read `CLAUDE.md` first. Its limits hold here without exception: work only inside this folder; never push; never read or change anything from a `## Personal Notes` heading on; no passwords, keys or tokens; install nothing; no network.

Erasing is for a page that should not be here: a wrong source, a double, a test. A page that a better one replaces is **archived** instead, so that links to it still lead somewhere: `python scripts/wiki/pages.py status <page> archived --superseded-by <page> --maintainer-decided --reason "<why>"`, after a clear yes. Say so if the reason sounds like that.

## /erase <page> "<reason>"

1. No reason given: ask for one. It is written into the log.
2. `python scripts/wiki/erase.py plan <page> --reason "<reason>"`. It writes nothing.
3. Show the plan as it is: files that move to `_trash/`, every line of other pages that changes, with the page's name, and the hash. Do not shorten the list of pages.
4. The plan ends with lines on other pages that seem to speak of this page or its source without a link. Not every such line is found: read them, and search once more with `python scripts/wiki/pages.py search "<author>"`: sentences that rest on the page need a repair by hand, before or after. Name each page that loses its only source.
   After them it lists the paper's entry in `references.bib`, saying whether another page still uses it, and the sentences of `_meta/constitution/disambiguation-dictionary.md` that link to the page or, for a source page, name its source. The script changes neither the entry nor these sentences: show them all, and propose for each whether it goes, stays or needs other words.
5. Two things the maintainer has to know: links below a Personal Notes heading are not found; and what was committed stays in the history of the repository.
6. Give the line that carries it out, `/erase --apply <page> <plan hash>`, and stop. Do not run it yourself.

## /erase --apply <page> <plan hash>

1. Only if the maintainer typed this line. A "yes, go ahead" is answered with the line to type.
2. `python scripts/wiki/erase.py apply <page> <plan hash> --reason "<the same words>"`. The reason is part of the hash: take it from the plan in this conversation, or ask for it.
3. **The script refuses** if the page, the reason, the day or any file concerned is no longer the same. Then make a new plan and show it. Do not look for another way, and do not move or change the files by hand. If it stopped half-way, it says so and puts everything back; a program that holds a file open is the usual cause. Should it name files that it could not put back, show that list to the maintainer, and put these back only after a yes: a moved file is in the folder of `_trash/` that it names; the text of another page before the change is only in the last commit. If the run was cut off (the computer stopped, the window was closed): the page is still there, so begin again with step 1 of `/erase`, and keep the first plan's list of lines to look at: the new plan can leave out some that the first one named.
4. `python scripts/wiki/lint.py`, and report what was moved where, which pages changed, and what is left to repair. Changed pages count as changed after their check.

To bring a page back: the folder in `_trash/` holds the page and its pictures; the links are in the plan and, if the wiki is under git, in the last commit.
