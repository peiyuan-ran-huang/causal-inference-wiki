---
title: "Rethinking medication safety in pregnancy and infancy: how target trial emulation and real-world data bridge the evidence gap"
type: source
tags: [TTE, pharmacoepidemiology, pregnancy, infants, medication-safety, real-world-data]
created: 2026-11-23
last_updated: 2026-12-27
status: draft
sources: [hu2025rethinkingmedicationsafety]
citation_key: hu2025rethinkingmedicationsafety
doi: 10.1016/j.jclinepi.2025.111747
pmid: "40024480"
study_design: commentary
drafted_by: codex(unreported)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1016/j.jclinepi.2025.111747](https://doi.org/10.1016/j.jclinepi.2025.111747) · [PubMed 40024480](https://pubmed.ncbi.nlm.nih.gov/40024480/)

# Rethinking medication safety in pregnancy and infancy: how target trial emulation and real-world data bridge the evidence gap

## TL;DR

Hu, Said, and Cheong discuss how target trial emulation (TTE) with observational data can inform medication safety in pregnancy and infancy when randomized trials are impractical. The commentary illustrates how to represent exposures over gestation and early childhood and how time-varying confounding, selection, and limited treatment overlap can affect inference (pp. 2–6).

## Background

Pregnant women and infants are excluded from many trials, leaving gaps in information about medication safety. The authors discuss confounding by maternal health and its evolution during pregnancy, variation in exposure timing, and competing events such as preterm birth and fetal loss. They describe three potential data sources: electronic health records, dispensing records, and longitudinal cohorts (p. 2, §§1.1–1.3).

## Methods

- **Longitudinal framework (pp. 3–4, Figure and §2.2).** The authors distinguish maternal medication exposure ($`A`$) from child medication exposure ($`B`$), track exposure histories across time, and relate them to child health outcomes ($`Y`$). They discuss maternal factors ($`L_1`$, such as age and pre-existing conditions) and child factors ($`L_2`$, such as birth weight). The diagram and prose illustrate possible direct, indirect, confounding, and interaction pathways.
- **Design and analysis (p. 4, §2.3).** The authors discuss specifying eligibility and follow-up to reduce selection and immortal time bias. They propose inverse probability weighting and marginal structural models to address time-varying confounding and discuss Fine-Gray models and the g-formula in the context of competing events.
- **Illustrative protocol (p. 5, Table 1 and §2.4).** The example considers initiating antidepressants during pregnancy and childhood obesity. The table outlines the hypothetical randomized assignment and observational analogues of the intention-to-treat and per-protocol analyses. The entries are summarized below with their uncertainties.

## Identification

The commentary calls attention to unmeasured confounding, selection, and positivity violations. It highlights the risk of conditioning on live birth after prenatal treatment and of poor overlap when certain medications are prescribed only to high-risk patients. The role of child factors in the causal diagram depends on the pathway being considered. The article offers illustrative conditional-mean comparisons under different exposure histories and does not establish an identification result for the Table 1 example (pp. 3–6, §§2.2–2.4 and 4.1).

## Results

The authors' Data availability statement (p. 6) says that they used no data. The figure and table are illustrations.

**Table 1, p. 5. Illustrative antidepressant protocol (condensed from the published table).**

| Component | Published specification |
| --- | --- |
| Research question | Causal effect of antidepressant use in pregnancy on childhood obesity. |
| Eligibility criteria | Pregnant women aged 18–49 with clinical depression. The inclusion entry also mentions antidepressant dispensing through prescription or health records. Exclusions include contraindications, multiple gestation, history of psychiatric disorders or substance abuse, and antidepressant initiation earlier in the current pregnancy. |
| Treatment strategies | Initiate antidepressants during pregnancy or choose not to initiate despite a diagnosis of clinical depression. The table mentions a cohort survey for the latter group. |
| Treatment assignment | Random allocation to the two groups in the hypothetical trial. |
| Outcomes | Childhood obesity assessed by body mass index as the primary outcome. |
| Start and end of follow-up | From the child's birth to age 5. |
| Causal contrasts | The row refers to child mental health and secondary outcomes in children of mothers who used or did not use antidepressants during pregnancy. |
| Analysis plan | An observational analogue of intention-to-treat compares age-year mental health risks. The per-protocol analogue adjusts for prebaseline and postbaseline prognostic factors associated with adherence. The plan also calls for adjustment for prognostic factors associated with loss to follow-up in all analyses. |

The question, outcome row, and §2.4 refer to obesity, while the causal-contrast and intention-to-treat entries refer to mental health. The text also leaves eligibility for noninitiators unclear because the inclusion row mentions antidepressant dispensing. The table specifies child follow-up from birth after treatment initiation is considered during pregnancy. It does not explain how that timing would handle pregnancies that did not result in a live birth.

## Figures

### Figure (p. 3)
![Figure](../source-figures/hu-2025-tte-medication-safety-pregnancy-infancy/curated/fig-page-3.png)

*Figure. Target trial emulation of medication use and its causal effects on children's outcomes.*

*Figure from Hu et al. (2025), [original source](https://doi.org/10.1016/j.jclinepi.2025.111747). © its authors or publisher; not covered by this repository's licence.*

**Figure (p. 3).** The single unnumbered figure pairs a timeline from preconception to school entry with a causal diagram for maternal and child medication exposure and child health outcomes. The outcome-code inconsistency between the legend and the main text is recorded under Limitations.

**Table 1 (p. 5).** The hypothetical antidepressant protocol is summarized under Results.

## Limitations

- Prescription and health records may omit over-the-counter use, lifestyle factors, and patient-reported outcomes. Data linkage could improve measurement, while unrecorded factors and missing time-varying covariates could still bias estimates (pp. 5–6, §4.1).
- Prescribing concentrated in high-risk groups can limit overlap. Privacy rules and practical access constraints may also limit the available information (pp. 5–6, §§3.1 and 4.1).
- The Figure legend on p. 3 labels $`Y_0`$ as outcome present and $`Y_1`$ as absent. The main text on p. 4 reverses these labels. A consistent outcome coding cannot be inferred from those two passages.

## Connections

- [target-trial-emulation](../methods/target-trial-emulation.md) and [time-zero](../concepts/time-zero.md) link to the general emulation framework and the timing issues raised by the pregnancy example.
- [positivity](../assumptions/positivity.md) covers the overlap issue discussed in §4.1.
- [src-chiu-2024-metformin-first-trimester-nonlive-birth](src-chiu-2024-metformin-first-trimester-nonlive-birth.md) is a related application involving first-trimester exposure and nonlive birth.
- [censoring-vs-competing-events](../comparisons/censoring-vs-competing-events.md) gives context for the competing events discussed in §§1.2 and 2.3.

## Common confusions

- **Hypothetical assignment and emulation from records.** Random allocation is part of the target-trial specification in Table 1. The example would use observed treatment decisions in the emulation.
- **Prenatal treatment timing and outcome follow-up at birth.** Table 1 gives the start of outcome follow-up for the child. Assessing selection also requires specifying when maternal eligibility and treatment assignment are determined and what happens to pregnancies that end before live birth.

## Quotes

> No data was used for the research described in the article. (p. 6, Data availability)

## Open Questions

- For an implementable antidepressant protocol, what eligibility and initiation window would include both strategies, and when would maternal eligibility, strategy assignment, and follow-up be aligned?
- Which outcome should define the causal contrast and analysis in Table 1? How would the protocol address pregnancy losses before follow-up of children can begin?
- The authors propose linking records, data harmonization, open science, and broader representation (pp. 5–6, §§3–4). Which linked data would capture treatment histories, confounders, competing events, and child outcomes for a specific emulation?

## Personal Notes


<!--
Q1 Source-grounding: yes. The commentary and two illustrations are anchored to the journal PDF.
Q2 Out-of-source: yes. Design concerns are phrased as questions or attributed to the published specifications.
Q3 Term-drift: yes. The text separates hypothetical assignment, observational emulation, and outcome follow-up.
Q4 Common confusions: yes. The distinctions are mapped to the example protocol and timing at birth.
Q5 Quantitative fidelity: yes. The eligibility age range and age at follow-up end match Table 1. No numerical effect is attributed to the example.
Q6 Negation and qualification: yes. The published outcome and coding inconsistencies are preserved, and the absence of data is attributed to the article.
Q7 Causal and associational language: yes. The example causal question and proposed methods are separated from findings.
Q8 Cross-page conflict: yes. No contradiction was found in the directly linked entries. The internal source discrepancies are recorded above.
-->
