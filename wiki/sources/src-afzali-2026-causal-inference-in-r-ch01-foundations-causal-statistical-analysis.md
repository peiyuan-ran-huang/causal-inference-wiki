---
title: "Causal Inference in R — Chapter 1: Foundations of causal statistical analysis"
type: source
tags: [textbook-chapter, afzali, causal-inference-in-r, overview, causal-inference-methods, triangulation, DAG, identifiability, R]
created: 2026-11-16
last_updated: 2026-11-16
status: draft
sources: [afzali2026causalinferenceinr]
citation_key: afzali2026causalinferenceinr
study_design: textbook-chapter
paradigm: hybrid
url: https://kamran-afzali.github.io/Bookdown_Causality/
source_commit: a17343fa22ca73210e2796a7d3d28a63033e5679
book_chapter: "01"
data_provenance: none
licence: unverified
drafted_by: claude(claude-opus-5-5)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://kamran-afzali.github.io/Bookdown_Causality/)

# Causal Inference in R — Chapter 1: Foundations of causal statistical analysis

## TL;DR

The book's first chapter, in `index.Rmd`, is an overview with no code: it frames causal inference as a tension between "**identifiability** and **assumptions**" (§Foundations of Causal Statistical Analysis > Introduction (L42–43); bold in the source), argues that "there is no universally 'best' method" (L51–52), gives a 15-row summary table of techniques with their key assumptions, use cases, strengths, limitations and software (§Summary Table: Techniques for Causal Statistical Analysis (L76–92)), a one-paragraph description of 14 of them (§Methodological Deep Dive with Practical Guidance (L96–176)), and a discussion of triangulation, causal reasoning with DAGs, interpretability, validation of machine-learning methods and equity (§Discussion (L180–241)). It ends with a six-item reference list (§References (L243–253)). The file holds substantive chapter content, not only front matter, so it is ingested as chapter 01 under ADR 0020 decision (e), which names `index.Rmd` as chapter 1's file.

## Background

The chapter is the first of the 14 chapters of a bookdown book whose R Markdown sources were copied byte-identical from the author's repository at the evidence version recorded in `source_commit` (backlog entry `queue_order: 8`; `docs/adr/0020-rmd-chapter-source-ingest-adaptation.md`). The book key's year, 2026, is the repository's last-push date, not a stated publication date (ADR 0020, decision b). This page cites the `.Rmd` file only; the rendered website is not the evidence version.

`index.Rmd` opens with the book's YAML header (L1–9): `title: "Causal Inference in R"`, `author: "Kamran Afzali"`, a `date` given by the inline R expression `` `r Sys.Date()` `` (L4), so a rendered copy shows its own build date, and `site: bookdown::bookdown_site`. The chapter heading follows at L11.

The chapter presents itself as "the first in a multi-part series on the foundations of causal statistical analysis" (L28–29), says later posts will use "open-source statistical packages in R and Python" and include "real-world case studies drawn from public health, education, and policy evaluation" (L60–64), and repeats the promise of "real-world case studies" in its closing paragraph (L237–239).

Its reference list (L243–253) has six items: Hernán and Robins (2020), *Causal Inference: What If*; Pearl, Glymour and Jewell (2016), *Causal Inference in Statistics: A Primer*; VanderWeele (2015), *Explanation in Causal Inference*; and three web pages (a causality blog, a Netflix technology blog post and an education blog series, each given as a URL). None was checked for this page, none is added to `sources:`, and the prose attributes no method to a named author.

**Paradigm note.** The chapter surveys methods from several traditions without adopting one: it names "counterfactual reasoning", "structural modeling" and "machine learning" as routes to modelling the data-generating process (L48–49) and gives DAGs a central role in "causal reasoning" (L201–207). `paradigm: hybrid` is assigned on that survey framing; the chapter itself names no paradigm (mantra gate logged). No `estimand` is set: the chapter makes no estimand claim of its own (Convention 2, the field is omitted).

## Methods

### The chapter's content (prose, L15–241)

- **Framing** (§Foundations of Causal Statistical Analysis > Introduction (L15–72)): causal inference asks "what would happen under specific interventions, policies, or changes to a system" (L22–23); every method rests on assumptions, some emphasise "robustness through design (e.g., difference-in-differences, regression discontinuity, or instrumental variables)" and others model the data-generating process (L45–49).
- **Summary table** (L76–92), 15 rows, one per technique, with the columns Technique, Key Assumptions, Use Cases, Strengths, Limitations and Tools/Packages. The "Key Assumptions" entries, as printed: RCTs, "Random assignment ensures exchangeability"; regression adjustment, "No unmeasured confounders, correct model"; propensity score matching, "Conditional independence given observed covariates"; IPW, "Correct treatment model, positivity"; difference-in-differences, "Parallel trends"; instrumental variables, "Relevance, exclusion restriction"; regression discontinuity, "Sharp cutoff, local randomization"; causal forests, "Unconfoundedness, heterogeneity"; S-, T- and X-learners, "Ignorability, overlap, consistent outcome models"; BSTS, "No unmeasured confounders post-intervention"; TMLE, "Double robustness"; G-computation, "No unmeasured confounding, correct model"; SEM, "Correct structure, no unmeasured confounding"; DAGs, "Causal sufficiency, accurate knowledge"; double machine learning, "Conditional ignorability, consistent nuisance estimation". The Tools column names R and Python packages for each (for example `MatchIt` and `twang` for matching, L80; `gfoRmula` and `ltmle` for G-computation, L89; `DoubleML` for double machine learning, L92).
- **Deep dive** (L96–176): one paragraph per technique, for 14 of the table's 15 rows (double machine learning has none). Examples: IPW "handles time-varying confounding but can produce unstable weights, requiring trimming or stabilization" (L114–115); RDD "estimates only local effects near the threshold" and depends on "smoothness and non-manipulation at the cutoff" (L131–132); the meta-learner paragraph describes the S-, T- and X-learner, the last "imputing counterfactuals with T-learner models and then modeling pseudo-effects, often weighting by propensity scores" (L145–147); DAGs are "not an estimation method" but guide design and analysis "by identifying confounders, mediators, and colliders" (L174–176).
- **Discussion** (L180–241): "no single method guarantees valid causal inference in all contexts" (L182–183); triangulation across methods (L189–198); DAG-based reasoning against "controlling for colliders or mediators, both of which can induce bias" (L204–205); interpretability against complexity (L209–218); causal machine learning "cannot be validated through conventional cross-validation", so falsification, placebo and sensitivity analyses "become indispensable" (L222–226); equity, where adjusting for variables that are "proxies for systemic bias" can perpetuate inequality (L228–235).

### The code, chunk by chunk

The file has no R code fence and no data. Its only R is the inline `` `r Sys.Date()` `` in the YAML header (L4). Option A's chunk-by-chunk subsection therefore has nothing to list; ADR 0020's locator rule applies to prose only.

## Identification

The chapter states no identification argument of its own. It lists each technique's key assumptions in the summary table (L78–92), quoted above, and frames the field around "a tension between **identifiability** and **assumptions**" (L42–43). Exchangeability appears only in the RCT row (L78) and positivity only in the IPW row (L81); the chapter does not name consistency or SUTVA (searched L1–253 for "exchangeab", "positivity", "consistency" and "SUTVA").

## Results

The chapter reports no data and no results. Its conclusions are methodological: no method is universally best (L51–54, L182–183), triangulation is "often necessary" (L189–190), and causal inference is "inherently **iterative**" (L197; bold in the source).

## Figures

No figure: the file has no code and no images (ADR 0020, decision d; precedent: the prose-only `## Figures` of [src-li-2024-sta640-ch01-introduction](src-li-2024-sta640-ch01-introduction.md)). Its one table, the 15-row summary of techniques (L76–92), is described in Methods.

## Limitations

The chapter's own cautions, paraphrased:

- Each method is "powerful under the right conditions and misleading when applied uncritically" (L49–51).
- Methods that adjust for observed variables can perpetuate inequality when those variables proxy systemic bias (L230–232).
- Flexible machine-learning methods trade interpretability for flexibility (L209–215) and need falsification, placebo and sensitivity analyses (L224–226).

Recorded from the file itself and from the book's other files (source-internal points, as printed):

- **Promised real-world case studies.** L63–64 and L239 promise real-world case studies; ADR 0020 records that every chapter with code generates its data with a seeded random draw and that a search for real-data loads found none, and the chapter pages ingested so far each record the same check.
- **Promised Python workflows.** L60–62 promises workflows in R and Python; the book's chapters carry R code only (ADR 0020, facts checked).
- **Table entries that are not assumptions.** The TMLE row's "Key Assumptions" entry is "Double robustness" (L88), a property of the estimator rather than an assumption; the causal forest row lists "heterogeneity" (L85).
- **Uneven coverage.** Double machine learning has a table row (L92) but no deep-dive paragraph.
- **Inline R in the header.** The `date` field is `` `r Sys.Date()` `` (L4); ADR 0020's facts say the `.Rmd` files carry no inline R, which this header line qualifies.
- **References.** The six items (L245–253) are named, not checked; three are web pages.

## Connections

- [src-li-2024-sta640-ch01-introduction](src-li-2024-sta640-ch01-introduction.md): another course's introductory chapter page, a survey of causal inference methods.
- [src-afzali-2026-causal-inference-in-r-ch02-randomized-trials-regression-adjustment](src-afzali-2026-causal-inference-in-r-ch02-randomized-trials-regression-adjustment.md), [src-afzali-2026-causal-inference-in-r-ch03-propensity-scores-weighting-doubly-robust](src-afzali-2026-causal-inference-in-r-ch03-propensity-scores-weighting-doubly-robust.md), [src-afzali-2026-causal-inference-in-r-ch07-causal-forests](src-afzali-2026-causal-inference-in-r-ch07-causal-forests.md), [src-afzali-2026-causal-inference-in-r-ch09-meta-learners](src-afzali-2026-causal-inference-in-r-ch09-meta-learners.md), [src-afzali-2026-causal-inference-in-r-ch10-targeted-maximum-likelihood-estimation](src-afzali-2026-causal-inference-in-r-ch10-targeted-maximum-likelihood-estimation.md), [src-afzali-2026-causal-inference-in-r-ch11-g-computation](src-afzali-2026-causal-inference-in-r-ch11-g-computation.md), [src-afzali-2026-causal-inference-in-r-ch13-directed-acyclic-graphs](src-afzali-2026-causal-inference-in-r-ch13-directed-acyclic-graphs.md) and [src-afzali-2026-causal-inference-in-r-ch14-double-machine-learning](src-afzali-2026-causal-inference-in-r-ch14-double-machine-learning.md): the book's chapters on techniques this overview tabulates.
- [src-hernan-2020-what-if-ch2-randomized-experiments](src-hernan-2020-what-if-ch2-randomized-experiments.md): a chapter of *Causal Inference: What If*, the first item of this chapter's reference list (L245).
- [confounder-vs-mediator-vs-collider](../comparisons/confounder-vs-mediator-vs-collider.md): the chapter's warning against controlling for colliders or mediators (L204–205).

## Common confusions

- **Assumption vs estimator property**: the table lists "Double robustness" as TMLE's key assumption (L88); double robustness is what the estimator offers when one of two models is right (the book's chapter 10 states it that way).
- **Exchangeability vs conditional independence vs no unmeasured confounding vs ignorability**: the table uses all four phrasings for different rows (L78–80, L86, L92); the vault treats conditional exchangeability and no unmeasured confounding as operationally equivalent names (Disambiguation Dictionary, Conditional exchangeability vs No unmeasured confounding).
- **Mediator vs collider adjustment**: the chapter groups controlling for colliders and for mediators as two ways to "induce bias" (L204–205); the vault treats them as structurally opposite failures (Disambiguation Dictionary, Over-adjustment vs Collider bias).
- **Design-based vs model-based methods**: the chapter separates methods emphasising "robustness through design" from those that model the data-generating process (L45–49).

## Quotes

> "At the heart of this endeavor lies a tension between **identifiability** and **assumptions**." (§Foundations of Causal Statistical Analysis > Introduction (L42–43))

> "Each method is powerful under the right conditions and misleading when applied uncritically." (§Foundations of Causal Statistical Analysis > Introduction (L49–51))

> "Unlike predictive modeling, causal questions are inherently counterfactual and cannot be validated through conventional cross-validation." (§Discussion (L222–224))

> "Methods that adjust for observed variables can inadvertently perpetuate structural inequalities if those variables are themselves proxies for systemic bias." (§Discussion (L230–232))

## Open Questions

- Which real-world case studies did the author intend (L63–64, L239)? No chapter file loads real data.
- Was a deep-dive paragraph for double machine learning intended (L92)?

## Personal Notes


<!--
Tier 1 light review, ingest 2026-11-16, claude(claude-opus-5-5): 8 questions -> 8/8 pass, 0 flagged.
Q1 source-grounding: yes. Every claim cites a line of index.Rmd; the two cross-book points cite ADR 0020's recorded facts; Connections cite existing vault pages by link.
Q2 out-of-source: yes. No outside method knowledge is added; the reference list is named, not checked.
Q3 term-drift: yes. Checked before commit against the Disambiguation Dictionary rows Conditional exchangeability vs No unmeasured confounding and Over-adjustment vs Collider bias; the chapter's wording is kept and the notes added in ## Common confusions.
Q4 common confusions: yes. Four entries.
Q5 quantitative fidelity: yes. The file has no data; counts (15 table rows, 14 deep-dive paragraphs, six references) re-counted against the .Rmd; quotes checked against the line-joined text.
Q6 negation and qualification: yes. "no universally 'best' method", "not an estimation method", "cannot be validated" kept.
Q7 causal vs associational: yes. No effect claims are made.
Q8 cross-page conflict: yes (no conflict with a canonical page found).
-->
