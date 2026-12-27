---
title: "A framework for descriptive epidemiology"
type: source
tags: [descriptive-epidemiology, estimands, selection-bias, measurement-error, competing-events]
created: 2026-11-22
last_updated: 2026-11-22
status: draft
sources: [lesko2022frameworkdescriptiveepidemiology]
citation_key: lesko2022frameworkdescriptiveepidemiology
study_design: methods-paper
doi: 10.1093/aje/kwac115
pmid: "35774001"
drafted_by: codex(unreported)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1093/aje/kwac115](https://doi.org/10.1093/aje/kwac115) · [PubMed 35774001](https://pubmed.ncbi.nlm.nih.gov/35774001/)

# A framework for descriptive epidemiology

## TL;DR

Lesko, Fox, and Edwards propose defining the target population, outcome, and measure of occurrence before analysing data. Prespecify the purpose of any auxiliary variables. Their example asks how to estimate viral suppression prevalence on December 31, 2019, among US adults with diagnosed HIV who had been linked to care (pp. 2063–2065).

## Background

The paper develops design and reporting guidance for questions about the distribution of actual health outcomes in a specified population. The authors contrast the problem of observing those outcomes for all target-population members with the problem of comparing potential outcomes under alternative interventions. They present a reporting checklist modelled on STROBE (p. 2063, Table 1).

## Methods

- Define the target population by person, place, and time. Specify the health outcome and its measurement rule, then choose an occurrence measure that answers the question. Specify the time anchor for a cross-sectional measure or the time origin and follow-up for a longitudinal measure (Table 1; p. 2065).
- Distinguish the target population from the study sample available in the data and the analytical sample in which the outcome can be assessed. If auxiliary variables enter the analysis, give their roles explicitly. Stratification can describe the distribution across groups. Standardization can adjust a sample to represent a target population or compare groups using a specified covariate distribution (pp. 2065–2066, 2068–2069).
- The worked question concerns people aged ≥18 years living in the United States with diagnosed HIV who were alive through December 31, 2019, and had attended ≥1 HIV care visit before that date with a clinician aware of their diagnosis and able to prescribe antiretroviral treatment (p. 2065).

## Identification

- Treat people absent from the study sample as missing rows from the ideal target-population dataset. Within the sample, outcomes or covariates can also be missing. If inclusion can plausibly be treated as missing at random given covariates available for target-population members outside the study sample, the authors suggest reweighting or standardization. They also discuss imputation or reweighting for missing outcomes within the study sample under a corresponding missing-data assumption (pp. 2066–2067).
- An imperfect outcome definition can substitute a mismeasured value for the true one. In the viral suppression example, the threshold defines the outcome, while accepting tests outside the target date trades temporal accuracy against missingness (p. 2067).
- For a descriptive risk in the presence of appreciable competing events, the authors recommend the cumulative incidence function. Their conditional risk refers to a hypothetical setting in which competing events are prevented without changing the hazard of the event of interest. They discuss assumptions for late entry and loss to follow-up separately. Inverse probability of censoring weighting can address selection through associations captured in the weight model. The weighted risk is interpreted under elimination of loss to follow-up and may differ from natural-course risk if the model misses relevant associations or loss to follow-up itself changes risk (pp. 2067–2068).

## Results

The article develops a reporting checklist and uses HIV surveillance and a clinical cohort as candidate data sources for the illustrative question. Surveillance data have broad coverage, with limitations from unreported diagnoses, potential duplicate records, and laboratory proxies for visits. Clinical cohorts can have stricter eligibility and different care settings. The authors consider using surveillance data in the primary analysis and using reweighted cohort data in secondary analyses (pp. 2066–2067).

For the outcome definition, the authors cite an earlier Baltimore cohort report. Its estimates for the proportion suppressed in a given year from 2010 to 2018 were 75% at <20 copies/mL and 89% at <400 copies/mL. These are threshold examples from reference 24. The framework paper's December 31, 2019, question illustrates the analysis choices (p. 2067). For a missing measure, transfer to another clinic and departure from care motivate different assumptions about suppression (p. 2068).

### Table 1. Reporting checklist for descriptive studies

Adapted from the 19 items in Table 1 (pp. 2064–2065).

| Item | Reporting recommendation |
| --- | --- |
| 1 | Identify the work as descriptive in the title or abstract. |
| 2 | In the abstract, summarize the target population and give a balanced account of the occurrence estimates. |
| 3 | Explain the question's motivation and any decision it is meant to inform. |
| 4 | Define the descriptive estimand by its target population, health state, occurrence measure, and any stratification variables. |
| 5 | Identify the design and target measure. Give the time origin and follow-up for a longitudinal design or the reference time for a cross-sectional design. |
| 6 | Describe the relevant place and periods for the target population and data collection. |
| 7 | Specify target membership by person, place, and time. Explain recruitment or implicit sampling, eligibility, and restrictions defining the analytical sample. |
| 8 | Describe how and when the outcome was measured, its sensitivity and specificity against a gold standard where assessable, and relevant secondary outcomes or competing events. |
| 9 | Identify stratification and adjustment variables and how they were measured or constructed. |
| 10 | Describe eligibility for inclusion in the data source and the original purpose of data collection where applicable. |
| 11 | State how and under what assumptions the analysis extends from the analytical sample to the study population and from there to the target population. |
| 12 | Describe the primary statistical methods and their assumptions in light of the data limitations. Explain the purpose of any adjustment or standardization. |
| 13 | Give counts at each study stage, with approximate target-population counts where needed. Consider a flow diagram. |
| 14 | Characterize the analytical sample and give missingness counts for each analysed variable. Include columns for the study or target population when reconstructed using weights or imputation. |
| 15 | Give an overall occurrence estimate, a crude analytical-sample estimate, and a corrected estimate when weighting or imputation was used. |
| 16 | Present prespecified stratum-specific, adjusted, or standardized results. |
| 17 | Relate the main findings to the stated objectives. |
| 18 | Discuss possible selection and measurement biases, their direction and magnitude, and steps taken to address them. Consider quantitative bias analysis. |
| 19 | Interpret differences across strata cautiously, keep descriptive interpretations descriptive, and explain how the findings could inform practice. |

<!-- no figures extracted; this source is text-only or figure-extract was skipped -->
## Limitations

A convenience sample can differ from its target on unmeasured characteristics. Without a clear sampling frame, authors may not know how many rows are missing from the ideal dataset. Measurement error, competing events, and incomplete observation of person-time require different considerations. The authors recommend leading with unadjusted descriptive results and justifying and interpreting adjustments when they are used (pp. 2065–2069).

## Connections

- [src-oberndorfer-2026-descriptive-causal-estimands](src-oberndorfer-2026-descriptive-causal-estimands.md) — related discussion of what covariate adjustment changes in a descriptive comparison.
- [src-smith-2020-selection-mechanisms](src-smith-2020-selection-mechanisms.md) — related treatment of selection and the link between a sample and its target.
- [src-hernan-2020-what-if-ch1-a-definition-of-causal-effect](src-hernan-2020-what-if-ch1-a-definition-of-causal-effect.md) — background on causal contrasts between potential outcomes.

## Common confusions

- **Descriptive estimand, causal estimand, and estimate.** A descriptive estimand summarizes actual outcomes in the target population. A causal estimand contrasts potential outcomes under specified interventions. A numerical estimate uses available data and an analysis to approximate one of these targets (pp. 2063–2065).
- **Target population, study sample, and analytical sample.** The target comes from the question. The study sample consists of eligible people captured in the data. The analytical sample is the subset used to estimate occurrence given practical data restrictions (pp. 2065–2066).
- **Prevalence, risk, and rate.** Prevalence describes the presence of a condition, risk describes the proportion of an initially at-risk population developing it over an interval, and a rate relates incident events to person-time. The authors discuss how the intended decision and feasible observation determine which summary is relevant (pp. 2067–2068).

## Quotes

> "The estimand for descriptive analyses is a function of the outcomes that occurred for everyone in the target population." (p. 2063)

## Open Questions

- What external information on care visits would help assess misclassification of linkage to care in the surveillance example?
- How sensitive would the point prevalence estimate be to the chosen measurement window and assumptions about people without a viral load measurement?

## Personal Notes

<!--
## __ingest_review
Q1 Source-grounding: yes. The publisher PDF and cited pages support the framework, worked example, and checklist.
Q2 Out-of-source: yes. The manuscript's cited Baltimore results are labelled as prior work. Unresolved choices are phrased as questions.
Q3 Term-drift: yes. Estimand, estimate, censoring, and competing-event language follow the vault distinctions, with the authors' conditional risk scoped to their example.
Q4 Common confusions: yes. The draft distinguishes estimand types, target and sampled populations, and measures of occurrence.
Q5 Quantitative fidelity: yes. Date, eligibility thresholds, Table 1 item numbers, and prior Baltimore results match the source.
Q6 Negation and qualifications: yes. Sampling and missingness assumptions, the intervention defining conditional risk, and the measurement-window trade-off remain explicit.
Q7 Causal versus associational language: yes. Actual-outcome summaries, hypothetical risks, and causal contrasts remain distinguished.
Q8 Absence of cross-page conflict: yes. The index contained no canonical entries.
-->
