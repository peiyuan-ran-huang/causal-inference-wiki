---
title: "Seven ways to improve observational epidemiology and build trust"
type: source
tags: [observational-epidemiology, research-integrity, causal-claims, publication-bias, ecological-studies, science-communication]
created: 2026-11-22
last_updated: 2026-11-22
status: draft
sources: [meyerowitz-katz2026sevenwaysimprove]
citation_key: meyerowitz-katz2026sevenwaysimprove
doi: "10.1038/s44360-026-00199-7"
study_design: commentary
drafted_by: codex(unreported)
source_sha256: "a4afcf0c5f6e22fc5de5ea353a2aaa0fe94a9d0de80fb71a5c0cefadb1904a13"
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1038/s44360-026-00199-7](https://doi.org/10.1038/s44360-026-00199-7)

# Seven ways to improve observational epidemiology and build trust

Meyerowitz-Katz G and Pai M. *Nature Health*. Published 26 August 2026. [Publisher's Comment](https://www.nature.com/articles/s44360-026-00199-7). Locators below use the local PDF page number. The journal article occupies PDF pp. 2–4 after the library cover.

## TL;DR

Meyerowitz-Katz and Pai argue that easier access to large observational datasets and pressure to publish have increased opportunities for low-value analyses and selective reporting. They propose seven practices, from matching the design to the causal question to communicating results and uncertainty in ways that support public trust (PDF pp. 2–3).

## Background

The authors revisit Doug Altman's criticism of incentives that reward publication volume. They use large linked datasets, the rapid production of COVID-19 research, and the growth of AI-generated submissions to illustrate their concerns about how studies are selected, reported and reviewed (PDF p. 2).

## Methods

This Comment develops its recommendations through examples and references. The authors discuss repeated analyses within the same cohort, the value of observational follow-up where randomized evidence is already strong, and the interpretation of studies that use aggregate data (PDF pp. 2–3).

## Identification

For a causal question, the authors call for a study design and analysis capable of addressing the proposed causal contrast. They recommend trying to disconfirm the proposed relationship and using causal diagrams to make the hypothesized connections explicit. They use a regression containing all available variables as an example of how coefficient interpretation becomes unclear. The guidance applies across study designs (PDF pp. 2–3).

## Results

Table 1 pairs six problems with recommendations (PDF p. 3, paraphrased).

| Problem | Recommendation |
|---|---|
| Causal conclusions based on descriptive or associational work | Choose a design and analysis suited to the causal question. |
| Mechanisms proposed with little supporting evidence | Put forward plausible mechanisms that can be investigated and use DAGs to make the hypothesized relationships explicit. |
| Questions chosen because the data are readily available | Prioritize analyses that would add to existing knowledge. |
| Selective reporting of favourable associations | Report the full set of analyses. |
| Design or analysis unsuited to the question | Involve biostatisticians as core team members. |
| Individual conclusions drawn from aggregate data | State the assumptions and limits of ecological studies. |

The text gives concrete examples. Where robust trials already answer the main question, the authors suggest using observational studies to confirm findings or investigate harms that earlier studies did not uncover, such as long-term drug safety outcomes. To support verification they recommend sharing data, materials, code and documentation openly. They also argue for bringing biostatisticians into design and, ideally, grant development, and giving them authorship credit. The seventh recommendation, developed in the closing section outside Table 1, calls for research that improves public understanding and for training in knowledge translation so scientists can engage the public, media and policy-makers (PDF p. 3).

## Figures

<!-- no figures extracted; this source is text-only or figure-extract was skipped -->

The opening page contains an unnumbered editorial illustration (PDF p. 2). Table 1 is summarized under Results (PDF p. 3).

## Limitations

The recommendations are argued positions supported by examples and references. The authors identify institutional incentives, limited access to biostatisticians and the wider communication environment as barriers to implementation (PDF pp. 2–3).

## Connections

- [src-westreich-2013-table-2-fallacy](src-westreich-2013-table-2-fallacy.md) — cited as ref. 11 in the Comment. The original paper explains how coefficients in one model can have different causal interpretations.
- [dag](../concepts/dag.md) — distinguishes hypothesized causal structure from what can be inferred under the graph's assumptions.
- [src-lesko-2022-descriptive-epidemiology](src-lesko-2022-descriptive-epidemiology.md) — illustrates how to define a useful descriptive question and its target separately from a causal question.

## Common confusions

- **Regression coefficients and causal effects** — Interpret each coefficient in relation to the causal question and the role of the adjusted variables. See the Table 2 fallacy reference above.
- **A causal diagram and evidence for a mechanism** — A diagram states the hypothesized structure. The authors ask researchers to probe those hypotheses with evidence.
- **Aggregate patterns and individual effects** — The authors view ecological results as a starting point. An individual-level conclusion requires assumptions beyond the aggregate pattern (PDF p. 3).

## Quotes

> “Causal claims require causal analyses” (PDF p. 2, section heading).
>
> “Publish all analyses” (PDF p. 3, section heading).

## Open Questions

- What criteria would distinguish a study that adds new evidence from one that repeats a question already answered well?
- Which approaches to reporting all analyses and communicating uncertainty can be evaluated against public trust outcomes?

## Personal Notes


<!--
Q1 Source-grounding: yes. The Comment and Table 1 are located on PDF pp. 2–3.
Q2 Out-of-source additions absent: yes. Connections give context. The seven recommendations are attributed to the authors.
Q3 Term-drift absent: yes. Causal, descriptive, and associational questions are distinguished. Commentary uses the schema enum.
Q4 Common confusions addressed: yes. Coefficient interpretation, causal diagrams, and aggregate-to-individual inference are distinguished.
Q5 Quantitative fidelity: yes. Table and page labels, the number of recommendations, and the publication date match the renders.
Q6 Negation and qualification fidelity: yes. The robust-trial condition, reasons for observational follow-up, and limited ecological interpretation are preserved.
Q7 Causal versus associational language: yes. The causal language describes the questions and design requirements.
Q8 Absence of cross-page conflict: yes. Checked linked pages on the Table 2 fallacy, DAG assumptions, and descriptive epidemiology.
-->
