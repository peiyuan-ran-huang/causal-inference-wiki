# Causal Inference Wiki: Public Reader Edition

This is the public reader edition of a wiki on causal inference methods in epidemiology: e.g., target trial emulation, instrumental variables and Mendelian randomization, g-methods, mediation, triangulation, causal graphs, etc. It is shared with colleagues and peers to read and use, and to collect their corrections and suggestions. The wiki's design draws on Andrej Karpathy's [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) and Google Cloud's [Open Knowledge Format (OKF)](https://cloud.google.com/blog/products/data-analytics/how-the-open-knowledge-format-can-improve-data-sharing).

In short:

- Every content page was drafted by an AI model, and 218 of the 280 have passed both AI checks described below.
- The wiki is still at the test stage, so please check a claim against the original source before you cite it.
- Corrections and suggestions are welcome: see [Feedback](#feedback).

This wiki holds 282 pages in total: 280 content pages and 2 navigation pages. 240 of the content pages are source pages, each summarising one source such as a paper, a book chapter or openly available online course material; the other 40 are pages of other types (11 concept, 6 comparison, 6 method, 6 pitfall, 4 synthesis, 3 assumption, 3 estimand, 1 entity) that draw on those sources. This edition was built from the wiki snapshot of 2026-12-09 (commit `aa8af1e5` of the maintainer's private working repository).

## Start here

- [wiki/overview.md](wiki/overview.md) is a map of the wiki: the 40 pages that are not source pages, grouped by type; the source pages, grouped by topic; and a suggested reading order for target trial emulation.
- Go to [wiki/index.md](wiki/index.md), grouped by page type, for a list of every content page with its type and status.
- The workbook [docs/source-literature-catalog-2026-12-08.xlsx](docs/source-literature-catalog-2026-12-08.xlsx) catalogues the source literature, with authors, journals and links.

## How to read a page

- Each content page opens with a banner that gives its status. Read the status before you rely on a page.
- Above the banner, GitHub shows the page's metadata as a table, including its type, tags, dates, the sources it draws on (as citation keys) and, where set, the causal inference paradigm (Rubin, Pearl, Robins or hybrid) and the estimand.
- On a source page, a line under the banner links to the original source (its DOI, PubMed record or web page), where the page records one.
- A citation that says "source page", such as "(Hernán et al. 2022 source page, § Results)", points to a section of the wiki's own page on that source. A citation without it, such as "(Hernán et al. 2022, p. 2446)", normally points to the source itself. Some pages leave out the words "source page"; section names such as Identification, Quotes, Figures and Common confusions belong to the wiki's source pages.
- In a Connections section, a relation word such as "grounds" or "assumes", after a link or as its text, says how the two pages are related.
- Many pages end with a collapsed "Maintenance history" block: the AI's record of checks and fixes, in the private working repository's own terms.
- Some source pages include a collapsed "AI ingest self-check" block: the AI's answers to eight review questions it works through when it first drafts the page from its source. A few pages show the same record as a section headed "__ingest_review".
- Where a page mentions a "Disambiguation row", it refers to a row of the terminology dictionary kept in the private working repository, which this edition does not include.

## How the pages were made: AI disclosure

Every content page was drafted by an AI model, not written by hand. 48 pages record OpenAI's Codex as the drafting tool, without naming the model, and 38 pages record Anthropic's Claude; the other 194 pages do not record what drafted them.

Pages are then checked in two AI stages:

1. **AI subagent audit.** A Claude model audits the page's facts, citations, attributions, classifications and terminology against its sources, through several rounds of review by independent AI subagents. The audit covers this factual layer only.
2. **Cross-model verification.** A further AI check tests the page against the source evidence, Claude triages each finding, and confirmed errors are fixed. For a source page that evidence is the source itself; for any other page it is chiefly the wiki's own cross-verified source pages that the page cites, so an error in one of those source pages can carry over. The check is run again in full after each round of fixes, and a page passes only when one full pass has no confirmed findings, normally within three rounds; a few pages needed more. Claims that the check could neither confirm nor refute may stay on the page, worded with a hedge.

Of the 218 pages that passed the cross-model verification, 217 were checked by a GPT model run through Codex and 1 by Fable, a Claude-family model, used as a fallback when the GPT check was unavailable; that check is not a check by a different model family. Of the 217 pages checked by GPT, 1 records Codex as its drafting tool, 24 record Claude and 192 record neither. Codex normally runs an OpenAI model, so for the page drafted with Codex the check by a different model family was the Claude audit. Both models can work from the same source text, so both can miss the same error. The GPT check reads text only; checking tables and figures is left to the AI audit.

The `draft`, `audit-passed` and `cross-verified` statuses show progress through these formal AI checks.

## What each status means

| Status | Meaning | Pages |
| --- | --- | --- |
| draft | Drafted by an AI model; has not yet passed the AI audit or the cross-model verification. | 61 |
| audit-passed | Passed the AI audit; not yet through the cross-model verification. | 0 |
| cross-verified | Passed the AI audit and the cross-model verification. This is a usable floor, not the final level of checking: errors remain possible, so check a claim against the original source before you cite it. | 218 |
| reviewed | Checked and confirmed by a human expert that it gives a correct account of its topic, on top of the AI checks. | 0 |
| canonical | Critically reviewed by a human expert, then passed a further, more detailed AI review, with its findings fixed or accepted with reasons; ready to cite. | 0 |
| archived | Superseded by another page and kept for reference only. | 1 |

At the moment, no page is `reviewed` or `canonical`; `cross-verified` is the highest status any page has reached. The two pages without a status ([wiki/overview.md](wiki/overview.md) and [wiki/index.md](wiki/index.md)) are navigation pages.

## Known limitations

- **Figures are omitted.** To avoid copyright issues, the 538 embedded images on 90 pages are not part of the current version of this edition; each embed is replaced by a note, and its caption is kept. See the original source for the figure. Some figures may be added back in later versions, provided that compliance is confirmed.
- **Links into the private working repository** are shown as plain text when their target is not part of this edition; links to websites, such as a paper's DOI page, are kept. Some pages also mention files or tools of the private working repository that are not included here.
- **Personal Notes sections are copied unchanged.** 278 of the 282 pages keep a Personal Notes heading; the maintainer has written no personal notes. On 14 of these pages, everything from that heading to the end of the page is copied unchanged, so the wiki's own link syntax is not converted there and mathematical expressions keep their original delimiters, which GitHub may not display correctly.
- **Some cross-references are out of date.** Some pages say that a related page has not been written yet, although it now exists. The target trial emulation page, for example, says this of the pages on time zero, immortal time bias, prevalent-user bias, clone-censor-weight and sequential trial emulation. Use the map or the index to find them.
- **Statements that a source is wrong are unconfirmed.** Where a page says that a source contains an error or an inconsistency, that is an AI finding that the maintainer has not confirmed.
- **Two proposed changes are on hold:**
  - The source page on Hernández-Díaz et al., "Emulating a Target Trial of Interventions Initiated During Pregnancy with Healthcare Databases: The Example of COVID-19 Vaccination", already says that the paper handles confounding by baseline-covariate adjustment and matching, and lists calendar month among the baseline covariates. A proposed addition would quote the paper's sentence "To adjust for confounders, we could also match women on risk factors measured in that week, such as diabetes or calendar month." Whether to add it has not been decided.
  - On the source page on Keogh et al., "Causal inference in survival analysis using longitudinal observational data: sequential trials and marginal structural models", one probability in the summary of the paper's Section 5.1 example writes the treatment in the superscript as $`\bar a=a`$, where the paper writes $`a_0=a`$. Whether to change it has not been decided.
- **Lastly, and perhaps most importantly, the choice of sources is biased.** Every source was screened by hand before it joined the ingest queue, but which sources this wiki includes still depends on the maintainer's own judgement and taste, the maintainer's current work focus and learning and research interests, the maintainer's experience and the circles the maintainer moves in, how visible a source has been on social media, and even chance. The wiki is therefore not comprehensive, and some readers may consider some of the sources it includes to be of low quality in themselves. These biases are real, so please keep them in mind whenever you use this wiki. Any feedback is welcome as an issue (see Feedback below). Later versions will also provide more tools that let readers freely change their own clone of the wiki to suit their own needs, up to erasing a source from it completely (see Next steps below).

## Next steps

The wiki is a work in progress. These are the planned next steps, in no fixed order:

- **Check the remaining drafts.** Take the 61 draft pages through the AI audit and the cross-model verification described above.
- **Build up the pages that draw sources together.** The current focus of this wiki is target trial emulation, including fixing the out-of-date cross-references noted above. The focus aligns with the maintainer's current work tasks or plans for upcoming work, and may change over time.
- **Tools for everyday use.** In the private working repository, the maintainer uses custom skills for Claude Code on the wiki. One of them, `query`, answers a methods question from the wiki's pages alone: it cites the pages it draws on, quotes the sources, and says where the wiki has no answer. It is an early version, and its answers are advisory. Making `query` and similar skills available to readers is planned; none is part of this edition. For readers who want to build a wiki of their own, later versions will add the skills the private working repository has used throughout, including `intake` (takes a batch of new papers, checks for duplicates, fetches the freely available versions and adds them to the ingest queue), `ingest` (turns one paper into a draft source page on the wiki's template, with a built-in eight-question review), `audit` (checks a page's facts, citations, attributions and terminology through several rounds of review by independent AI subagents, a check the page must pass to leave draft status), `cross-verify` (has GPT, a model from another family, re-check a page's numbers, quotes and attributions against the source paper, or against the source pages it cites), `lint` (runs structural and consistency checks across the whole wiki, such as frontmatter, identifiers, links, orphan pages and terminology) and `erase` (removes one page and every live trace of it, while keeping the history).
- **Keep adding sources.** Good new papers and chapters will be added as the maintainer finds them, each first as a draft page. Suggestions are warmly welcome!

## Feedback

Corrections, comments and suggestions of papers are welcome. Open an issue in this repository's GitHub Issues and choose a form: "Problem with a page" or "Suggest a source". Issues are public, so do not include any patient data or other confidential information. If you do not have a GitHub account, email peiyuan.huang@bristol.ac.uk.

## Copyright and disclaimer

Copyright in this material belongs to the maintainer, Peiyuan (Ran) Huang, or to the maintainer's employer, the University of Bristol, as the case may be. All rights reserved. For now, no licence is granted to copy, adapt or redistribute this material, beyond the rights to view and fork it that GitHub's Terms of Service give GitHub users. You are welcome to read it and to comment on it; please get in touch before reusing any part of it. A proper licence (e.g., CC BY-NC-SA 4.0) is planned for a later version.

Quotations, captions and tables taken from third-party works remain the work of their authors and rights holders, and no rights in them are granted here. A rights holder who wants material removed can email the address above.

This wiki has not been peer-reviewed by human experts, and it is not medical or clinical advice.
