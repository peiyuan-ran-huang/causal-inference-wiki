---
name: lint
description: Look for structural faults in this wiki - frontmatter, identifiers, links, index, map, status banners, pages changed after their check, sources that wait. Use for /lint, or when someone asks whether the wiki is in order. Reads only.
---

# /lint

Read `CLAUDE.md` first. Its limits hold here without exception: work only inside this folder; never push; never read or change anything from a `## Personal Notes` heading on; no passwords, keys or tokens; install nothing; no network. This tool reads and reports; it changes nothing by itself.

1. Run `python scripts/wiki/lint.py`. For one page: `--page <page>`. For some checks: `--check 5,14`. Everything in full: `--all`.
2. Report errors first, then warnings, in groups. An **error** breaks a rule. A **warning** is something to look at; many are fine as they are, and you say which kind it is.
3. Propose repairs, and make them only after a yes:
   - text or links of a page: `python scripts/wiki/pages.py replace <page> <edits.json>`; the page then counts as changed after its check;
   - index out of step: `python scripts/wiki/pages.py index`;
   - a status that disagrees with its fields: show it to the maintainer. Never write status fields by hand.
4. Run it again after repairs and give the new numbers.

| Check | What it looks at |
|---|---|
| 1 | frontmatter: required fields, allowed values, spelling of tags; the page's title, a line `# <title>` above the text |
| 2 | every source page has an identifier, its own or a parent's |
| 3 | links between a method and what it assumes, uses or estimates go both ways |
| 4 | pages that no other page links to |
| 5 | links and anchors that lead nowhere, also in the rules |
| 7 | a status has the fields it needs; an archived page names its successor |
| 9 | placeholders and to-do notes left in the text |
| 10 | pages with similar names and no row in the dictionary |
| 13 | keys in `sources:` belong to a source page |
| 14 | index and map agree with the pages |
| 16 | pictures exist |
| 21 | pages changed after their last check |
| 22 | the queue is readable; sources and pages that wait |
| 23 | relation words in `## Connections` are among the ten |
| 24 | a source cited in the text stands in `sources:` |
| 25 | pages whose sources changed after their last check |
| 26 | the banner agrees with the status |

Not checked here (numbers of the private working copy without a counterpart):

| Check | Why it is left out |
|---|---|
| 6 | drift of terms: needs reading, so /audit does it (question 3) |
| 8 | progress of the private wiki's own project plan: there is no such plan here |
| 11 | age of the maintainer's own confidence ratings: the public pages do not carry them |
| 12 | pages written under an older schema: no version of the public rules so far asks for a change of existing pages |
| 15 | form of the index rows: part of check 14, which compares the index with a fresh one |
| 17 | list of a page's extracted pictures: such lists are not published |
| 18 | number of pictures against that list: the same |
| 19 | that list against the PDF: neither is published |
| 20 | size of the private wiki's rule file: a budget of its own set-up |

No check can tell whether a page is right: that is what `/audit` and `/cross-verify` are for.
