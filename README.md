# Causal Inference Wiki: Public Reader Edition

This is the public reader edition of a wiki on causal inference methods in epidemiology: e.g., target trial emulation, instrumental variables and Mendelian randomization, g-methods, mediation, triangulation, causal graphs, etc. It is shared with colleagues and peers to read and use, and to collect their corrections and suggestions. The wiki's design draws on Andrej Karpathy's [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) and Google Cloud's [Open Knowledge Format (OKF)](https://cloud.google.com/blog/products/data-analytics/how-the-open-knowledge-format-can-improve-data-sharing).

In short:

- Every content page was drafted by an AI model, and 231 of the 303 have passed both AI checks described below.
- The wiki is still at the test stage, so please check a claim against the original source before you cite it.
- Corrections and suggestions are welcome: see [Feedback](#feedback).

This wiki holds 305 pages in total: 303 content pages and 2 navigation pages. 250 of the content pages are source pages, each summarising one source such as a paper, a book chapter, openly available online course material or a group of entries of an online catalogue; the other 53 are pages of other types (12 concept, 12 method, 7 comparison, 7 pitfall, 7 synthesis, 4 estimand, 3 assumption, 1 entity) that draw on those sources. This edition was built from the wiki snapshot of 2026-12-29 (commit `76f93c2b` of the maintainer's private working repository).

## Start here

- [wiki/overview.md](wiki/overview.md) is a map of the wiki: the 53 pages that are not source pages, grouped by type; the source pages, grouped by topic; and a suggested reading order for target trial emulation.
- Go to [wiki/index.md](wiki/index.md), grouped by page type, for a list of every content page with its type and status.
- The workbook [docs/source-literature-catalog-2026-12-28.xlsx](docs/source-literature-catalog-2026-12-28.xlsx) catalogues the source literature, with authors, journals and links.
- To read the wiki on your own computer, or to ask it questions, see [Read the wiki in Obsidian](#read-the-wiki-in-obsidian) and [Tools for everyday use](#tools-for-everyday-use).

## How to read a page

- A banner near the top of each content page gives its status. Read the status before you rely on a page.
- Above the banner, GitHub shows the page's metadata as a table, including its type, tags, dates, the sources it draws on (as citation keys, listed in [references.bib](references.bib)) and, where set, the causal inference paradigm (Rubin, Pearl, Robins or hybrid) and the estimand.
- On a source page, a line under the banner links to the original source (its DOI, PubMed record or web page), where the page records one. A line under each picture taken from a source names that source.
- A citation that says "source page", such as "(Hernán et al. 2022 source page, § Results)", points to a section of the wiki's own page on that source. A citation without it, such as "(Hernán et al. 2022, p. 2446)", normally points to the source itself. Some pages leave out the words "source page"; section names such as Identification, Quotes, Figures and Common confusions belong to the wiki's source pages.
- In a Connections section, a relation word such as "grounds" or "assumes", after a link or as its text, says how the two pages are related.
- Many pages end with a collapsed "Maintenance history" block: the AI's record of checks and fixes, in the private working repository's own terms.
- Some source pages include a collapsed "AI ingest self-check" block: the AI's answers to eight review questions it works through when it first drafts the page from its source. A few pages show the same record as a section headed "__ingest_review".
- The text of 32 pages names a field `confidence_in_my_understanding`: it belongs to the private working repository and is left out here, and where a page says that it is `low`, the page marks one of its own classifications, such as the paradigm, as a judgement.
- Where a page mentions a "Disambiguation row", it refers to a row of the [terminology dictionary](_meta/constitution/disambiguation-dictionary.md).

## Read the wiki in Obsidian

1. Clone or download this repository, and install [Obsidian](https://obsidian.md) if you do not have it.
2. In Obsidian choose "Open folder as vault" and select the folder that holds this README.
3. Obsidian asks whether you trust the author of the vault, because the folder brings one small plugin. "Trust author and enable plugins" shows every formula. In Restricted Mode the formulas within the text still show, but formulas on lines of their own appear as LaTeX source. The plugin is about ten lines long (`.obsidian/plugins/reader-math/main.js`), reads no files and uses no network.

Bookmarks lead to the overview, the index and the most linked pages; the graph view colours pages by type. Tested with Obsidian 1.15.1 and 1.16.2 on Windows; not tested on macOS, Linux or mobile. A link to a section may open its page at the top.

## Tools for everyday use

This repository brings the tools that a wiki like this one is made with, in a compact version for readers. Use them on your own copy, or start an empty wiki on another subject with them. They are commands for [Claude Code](https://code.claude.com/docs):

- `/query <question>` answers from the pages of the wiki, with quotations and the status of each page, and says where the wiki has no answer.
- `/intake <links, DOIs or files>` looks new sources up in open databases, compares them with the wiki, puts them into a queue and saves the files that are openly offered.
- `/ingest <file or DOI>` turns one source into one draft page.
- `/audit <page>` has six fresh AI reviewers compare a page with its source.
- `/cross-verify <page>` is the second check, by another company's model through Codex or, without Codex, by a fresh Claude session. The page then names which of the two it was.
- `/lint` checks the structure of the wiki, such as links, fields and the index.
- `/erase <page> "<reason>"` shows what taking a page out would change. Only a second command, which you type yourself, carries it out, and the page goes to a `_trash/` folder.

**What you need:** Claude Code, Python 3.9 or later, and the papers themselves, because this repository contains none. Poppler (for PDF text) and the Codex CLI are optional.

**How to start:** clone the repository, start Claude Code in its folder and type, for example, `/query What does positivity mean, and when is it violated?`. The tools change files only in your copy, ask before they raise the status of a page, and never push. [docs/build-your-own-wiki.md](docs/build-your-own-wiki.md) explains each step, the permissions Claude Code will ask for, and how to start an empty wiki; [CLAUDE.md](CLAUDE.md) holds the rules that the tools follow.

**What was tried:** all seven tools, exactly as they are here, were run on a copy of this wiki, on Windows, with Claude Code (Opus) and, for `/cross-verify`, Codex CLI 0.180.0. The way without Codex was tried with a slightly earlier version. In all trials together, four papers went from `/intake` to `cross-verified`, one of them in a wiki that began empty. Seven errors were planted on purpose in four pages, three before `/audit` and four before `/cross-verify`, and each was found; seven are too few to say how many the tools would miss. **Not tried:** macOS, Linux, and other AI tools than these.

## How the pages were made: AI disclosure

Every content page was drafted by an AI model, not written by hand. 48 pages record OpenAI's Codex as the drafting tool, without naming the model, and 61 pages record Anthropic's Claude; the other 194 pages do not record what drafted them.

Pages are then checked in two AI stages:

1. **AI subagent audit.** A Claude model audits the page's facts, citations, attributions, classifications and terminology against its sources, through several rounds of review by separate AI subagents. The audit covers this factual layer only.
2. **Cross-model verification.** A further AI check tests the page against the source evidence, Claude triages each finding, and confirmed errors are fixed. For a source page that evidence is the source itself; for any other page it is chiefly the wiki's own cross-verified source pages that the page cites, so an error in one of those source pages can carry over. The check is run again in full after each round of fixes, and a page passes only when one full pass has no confirmed findings, normally within three rounds; a few pages needed more. Claims that the check could neither confirm nor refute may stay on the page, worded with a hedge.

Of the 231 pages that passed the cross-model verification, 230 were checked by a GPT model run through Codex and 1 by Fable, a Claude-family model, used as a fallback when the GPT check was unavailable; that check is not a check by a different model family. Of the 230 pages checked by GPT, 1 records Codex as its drafting tool, 37 record Claude and 192 record neither. Codex normally runs an OpenAI model, so for the page drafted with Codex the check by a different model family was the Claude audit. Both models can work from the same source text, so both can miss the same error. The GPT check reads text only; checking tables and figures is left to the AI audit.

The `draft`, `audit-passed` and `cross-verified` statuses show progress through these formal AI checks.

## What each status means

| Status | Meaning | Pages |
| --- | --- | --- |
| draft | Drafted by an AI model; has not yet passed the AI audit or the cross-model verification. | 66 |
| audit-passed | Passed the AI audit; not yet through the cross-model verification. | 5 |
| cross-verified | Passed the AI audit and the cross-model verification. This is a usable floor, not the final level of checking: errors remain possible, so check a claim against the original source before you cite it. | 231 |
| reviewed | Checked and confirmed by a human expert that it gives a correct account of its topic, on top of the AI checks. | 0 |
| canonical | Critically reviewed by a human expert, then passed a further, more detailed AI review, with its findings fixed or accepted with reasons; ready to cite. | 0 |
| archived | Superseded by another page and kept for reference only. | 1 |

At the moment, no page is `reviewed` or `canonical`; `cross-verified` is the highest status any page has reached. The two pages without a status ([wiki/overview.md](wiki/overview.md) and [wiki/index.md](wiki/index.md)) are navigation pages.

## Known limitations

- **The figures of two books and of a lecture course are not shown.** Of the 932 pictures in the working snapshot, the 171 from Hernán and Robins, *Causal Inference: What If* and the 154 from Pearl, *Causality* (2009) are left out, out of respect for the copyright of their authors and publishers. The 102 from the slides and labs of Fan Li's lecture course *STA 640: Causal Inference* are left out as well, because they are teaching material of the course and carry no open licence that we found. The captions are kept, and the figures can be seen in the books themselves, those of the course through the [course page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html). The other 466 pictures are shown on 131 pages, each with its source; 39 logos, banners and icons that came out of the papers with the figures are left out as well.
- **Links into the private working repository** are shown as plain text when their target is not part of this edition; links to websites, such as a paper's DOI page, are kept. Some pages also mention files or tools of the private working repository that are not included here.
- **Personal Notes sections are copied unchanged.** 300 of the 305 pages keep a Personal Notes heading; the maintainer has written no personal notes. On 21 of these pages, everything from that heading to the end of the page is copied unchanged, so the wiki's own link syntax is not converted there and mathematical expressions keep their original delimiters, which GitHub may not display correctly. On 9 of these 21 pages, the Open Questions therefore stand below that heading, where the tools in this repository do not read them.
- **Many `cross-verified` pages have been corrected since their last check.** 152 of the 231 `cross-verified` pages have changed since their last cross-model verification and wait for a new one. In December 2026, further AI readers compared 63 source pages with their sources once more, and on 45 of them they found at least one error that the AI rated major or critical. The errors found have been corrected. Similar errors may remain on other pages.
- **Some cross-references are out of date.** A page may still say that a related page has not been written yet, although it now exists. Use the map or the index to find it.
- **Statements that a source is wrong are unconfirmed.** Where a page says that a source contains an error or an inconsistency, that is an AI finding that the maintainer has not confirmed.
- **Lastly, and perhaps most importantly, the choice of sources is biased.** Every source was screened by hand before it joined the ingest queue, but which sources this wiki includes still depends on the maintainer's own judgement and taste, the maintainer's current work focus and learning and research interests, the maintainer's experience and the circles the maintainer moves in, how visible a source has been on social media, and even chance. The wiki is therefore not comprehensive, and some readers may consider some of the sources it includes to be of low quality in themselves. These biases are real, so please keep them in mind whenever you use this wiki. Any feedback is welcome as an issue (see Feedback below). The tools in this repository let readers freely change their own clone of the wiki to suit their own needs, up to erasing a source from it completely.

## Next steps

The wiki is a work in progress. These are the planned next steps, in no fixed order:

- **Check the remaining drafts.** Take the 66 draft pages through the AI audit and the cross-model verification described above, and the 5 `audit-passed` pages through the cross-model verification.
- **Build up the pages that draw sources together.** The current focus of this wiki is target trial emulation, including fixing the out-of-date cross-references noted above. The focus aligns with the maintainer's current work tasks or plans for upcoming work, and may change over time.
- **Keep adding sources.** Good new papers and chapters will be added as the maintainer finds them, each first as a draft page. Suggestions are warmly welcome!

## Feedback

Corrections, comments and suggestions of papers are welcome. Open an issue in this repository's GitHub Issues and choose a form: "Problem with a page" or "Suggest a source". Pull requests are not merged here, because each edition is generated from a private working repository; please open an issue instead. Issues are public. If you do not have a GitHub account, or prefer not to write in public, email peiyuan.huang@bristol.ac.uk. Please keep patient data and other confidential information out of both.

## Licence, sources and takedown

**Our own work.** The wiki's own text, tables, diagrams and tools are licensed under the [Creative Commons Attribution-NonCommercial 4.0 International licence](LICENSE) (CC BY-NC 4.0), as far as the maintainer, Peiyuan (Ran) Huang, holds rights in them. You may share and adapt them for non-commercial purposes under the terms of that licence: give credit, link to the licence and say what you changed. Suggested credit: "Causal Inference Wiki, Peiyuan (Ran) Huang, https://github.com/peiyuan-ran-huang/causal-inference-wiki, CC BY-NC 4.0".

**Other people's work.** Figures, tables, captions and quotations taken from papers, books, course material and websites, and the abstracts in [references.bib](references.bib), remain the work of their authors, publishers and other rights holders. They are shown here, with their source, for study, comment and critical discussion. The licence above does not cover them, and this wiki claims no rights in them. Before you reuse one, check the licence and the credit line of that item in the original, and ask the rights holder where permission is needed.

**If something here should not be here.** This wiki exists because of the work of the authors it cites, and we want to treat that work fairly. We have tried to name every source, but we may have made mistakes. If you believe that something shown here infringes copyright or other rights, please write to the address in [Feedback](#feedback). It helps if you name the page, the material and the original work, and say whether you hold the rights or act for someone who does. We will look into every report in good faith and as soon as we reasonably can. If a report proves justified, we will correct, replace or take down the material in question, and let you know. Acting on a report does not mean that we accept a legal claim, and nothing here limits rights or exceptions that apply by law.

This wiki has not been peer-reviewed by human experts, and it is not medical or clinical advice.
