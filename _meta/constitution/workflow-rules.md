# Working rules

## From source to page

1. `/intake` finds the details and puts the source into the queue; it gets the file only where it is openly offered.
2. `/ingest` writes one draft page from one source and answers the eight questions.
3. `/audit` checks it. What it finds is repaired, and the repaired page is audited again.
4. `/cross-verify` checks it a second time, up to three rounds.

Drafting and checking are separate pieces of work. The session that wrote a page does not judge it: both checks are done by fresh sessions or subagents that see the page and the source, not the conversation in which the page was written. Best start `/audit` in a new session.

One source at a time. Do not let two sessions change the wiki at once: the index, the map, the log and the queue are shared files.

## Hedging

A claim that can be neither confirmed nor refuted is worded with a hedge, or it goes. A hedge is not a repair: if the source shows what is right, correct the page.

Ask what a reader would do wrong if the claim were false. If the answer touches the research question, the design, the estimand, the identifying assumptions, the main results or how they are read, tell the maintainer; a hedge alone is then not enough.

## Changing a page after its check

Use `python scripts/wiki/pages.py replace`. The page keeps its status, and `/lint` (check 21) lists it until the check is run again, because the check saw another text. Small repairs of spelling count too: the script compares the text, not the intention. Decide with the maintainer when to check again; before a page is cited is a good moment.

If a source page changes, pages that rest on it may need a second look. `/lint` (check 25) lists them. That is a reminder, not a fault.

## Repairing a finding

- Delete first: words that the source does not support go. Then replace with words, numbers or qualifiers taken from the source, with their place. Add new sentences last, and only with a place for every part.
- Repairs cause new errors, mostly in the sentences that join facts. So the next check looks at the whole page, not only at what was changed.
- Never write into a page that it was repaired or checked. That stands in the report and the log.

## The same source twice

Compare identifiers first, then titles. A preprint and its journal article are one work in two versions: normally one page, on the published version. Two files or pages that seem to be the same are shown to the maintainer side by side; no tool merges or deletes them.
