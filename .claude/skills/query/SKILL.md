---
name: query
description: Answer a question on causal inference from the pages of this wiki, with the pages named and their status, and say plainly where the wiki has no answer. Use for /query <question>, or when someone asks what this wiki says about something.
---

# /query <question>

Read `CLAUDE.md` first. Its limits hold here without exception: work only inside this folder; never push; never read or change anything from a `## Personal Notes` heading on; no passwords, keys or tokens; install nothing; no network. Unless you are asked to save an answer, this tool writes nothing.

## Steps

1. **Find the pages.**
   - `python scripts/wiki/pages.py search "<word>"` for each main term of the question and its synonyms; `python scripts/wiki/pages.py list --type method` (or another type) for an overview; `wiki/overview.md` for the map.
   - For "what is the difference between A and B", look in `_meta/constitution/disambiguation-dictionary.md` first.
   - No hit for one word is no proof. Try at least two other words before you say that the wiki has nothing.
2. **Read them whole** with `python scripts/wiki/pages.py show <page>`. Never open a page in another way. Start with pages on the subject itself, then the source pages behind them. Leave out archived pages, and go to the page that replaces them. If the script says that Open Questions may stand below Personal Notes, pass that on instead of saying that the page has none.
3. **Answer.**
   - Only from what these pages say. Your own knowledge may help you to search, not to answer.
   - Link each page where you use it, with its status: `[IP weighting](wiki/methods/ip-weighting.md) (cross-verified)`.
   - Quote where the wording matters, exactly, and only words that stand on the page. Say whether the words are the source's (they stand there in quotation marks) or the page's.
   - Keep conditions, negations and numbers as they are. Do not turn "is associated with" into "causes".
   - If pages disagree, say so and show both. Do not choose silently.
4. **Say what is missing.** End with a line on what the wiki does not answer, or answers only on a `draft` or `audit-passed` page. If it has no answer at all, that is the answer; name the words you searched for. If the maintainer then wants one from your general knowledge, give it under its own heading, "Not from this wiki".
5. **Say how far to trust it**: a `cross-verified` page passed two checks by AI, which is no proof. Before anything is cited, the original source has to be looked at; the page names it.

Before you write that somebody holds a view, that a method has a property, or that something is *not* so, go through the five questions in `CLAUDE.md`.

## Saving an answer as a page

Only if the maintainer asks. Then:

1. Read `_meta/constitution/schema-layer-2.md` and `_meta/constitution/source-template.md`, "Pages of other types". Choose the type (mostly `synthesis` or `comparison`) and a file name of plain words.
2. Write `wiki/<folder of the type>/<name>.md` with `status: draft`, the citation keys of all sources used in `sources:`, and an empty `## Personal Notes` at the end. Every sentence is a quotation, a summary with its link, or marked as the wiki's own inference.
3. `python scripts/wiki/pages.py add wiki/<folder>/<name>.md`, then `python scripts/wiki/lint.py --page wiki/<folder>/<name>.md`. Repair what it reports.
4. Say that the page is a draft, and that `/audit` is the next step.
