---
name: intake
description: Put new sources into the queue of this wiki - find their details, compare them with what is there, download openly offered copies, and list what the maintainer has to download. Use for /intake <links, DOIs, PMIDs, arXiv numbers, titles or files>. Writes no wiki page.
---

# /intake <links, DOIs or files>

Read `CLAUDE.md` first. Its limits hold here without exception: work only inside this folder; never push; never read or change anything from a `## Personal Notes` heading on; no passwords, keys or tokens; install nothing; network only through `scripts/wiki/intake.py`. That script asks Crossref, PubMed, Europe PMC and arXiv, and, only if the maintainer gives an e-mail address for it, Unpaywall. It sends them the identifiers or titles, nothing about the maintainer.

It stops at the queue. `/ingest` is a separate step, so that somebody looks at the list in between.

## Steps

1. **Collect.** Make a list of what was given: identifiers, links, titles, files. For a file, read its first page for DOI and title, and look those up, never the path; do not trust the file name.
2. **Look up**: `python scripts/wiki/intake.py lookup "<item>" "<item>" …`. It shows the details, and pages or queue entries that are, or look like, the same source.
   - For a title it shows several candidates. Compare title, authors and year; if you are not sure, show them to the maintainer. Never guess an identifier.
   - If nothing is found, say so. Do not fill in details from memory.
3. **Same source already there?** Show both side by side and ask. A preprint and its journal article are one work: propose the published version.
4. **Add**: `python scripts/wiki/intake.py add <identifier>`, with `--note "<text>"` if there is something to remember. The script refuses a source that is already there. If only the title is similar and the maintainer says that it is another work, add `--even-if-similar`.
   - A source without any identifier (a web page, a report): write the entry into `_meta/ingest-pipeline/queue.yml` by hand, in the form that the file explains, with its `url`.
5. **Get the files.** `python scripts/wiki/intake.py list` shows the numbers in the queue.
   - The maintainer has the file: `python scripts/wiki/intake.py attach <number> "<file>"`. It is copied to `raw/` and named after the source; the original stays where it is.
   - Otherwise: `python scripts/wiki/intake.py open <number>`. It saves a copy only if one of the services names it as open and the address hands over a PDF.
   - `--email <address>` also asks Unpaywall, which requires an address. Ask the maintainer whether they want that, and for the address. Never take one from the settings, the repository or an earlier conversation. It is not stored.
   - If a site does not hand over the file, that is the end of it: put the source on the list for the maintainer. Do not try the site in another way, and do not use sites that offer papers without the right to do so.
   - Open each saved file and compare its first page with the entry. A wrong file: move it to `_trash/` and tell the maintainer.
6. **Report** in one table: number, first author, year, title, state (`ready` or `to-download`), and for each `to-download` the link where the maintainer can get it. Then what was left out, and why. Say how to go on: download, then `/intake <file>`, then `/ingest <file>`.

## Things to know

- `raw/` is ignored by git, on purpose: most papers may not be passed on.
- A supplement belongs to its paper: the same name with ` - Suppl` before the ending, put into the same folder, and named in the `note`.
- No network: say so. Files can still be put into `raw/` and entries written by hand.
