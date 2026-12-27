---
title: "The effect of herpes zoster vaccines on incident dementia in England: Protocol for an OpenSAFELY regression discontinuity study"
type: source
tags: [RDD, IV, observational, protocol, vaccination, dementia]
created: 2026-11-23
last_updated: 2026-12-27
status: draft
sources: [walker2026effectherpeszoster]
citation_key: walker2026effectherpeszoster
study_design: observational
doi: "10.64898/2026.09.03.26362052"
url: "https://www.medrxiv.org/content/10.64898/2026.09.03.26362052v1"
drafted_by: codex(unreported)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.64898/2026.09.03.26362052](https://doi.org/10.64898/2026.09.03.26362052) · [web page](https://www.medrxiv.org/content/10.64898/2026.09.03.26362052v1)

# The effect of herpes zoster vaccines on incident dementia in England: Protocol for an OpenSAFELY regression discontinuity study

## TL;DR

This medRxiv v1 protocol (posted 7 September 2026) specifies two regression discontinuity analyses of incident recorded dementia in linked English OpenSAFELY data. The sharp analyses target effects of vaccine eligibility, and the fuzzy analyses target effects of vaccine receipt among compliers at the respective cutoffs.

## Background

England introduced Zostavax on 1 September 2013 and replaced it with Shingrix on 1 September 2023. Aim 1 adapts the study of Zostavax rollout in Wales (protocol reference 2, Eyting et al.). Aim 2 studies Shingrix eligibility at age 65. An analysis of Shingrix eligibility at age 70 requires a protocol amendment if feasible because adults aged 70 to 80 could receive either vaccine during the transition (pp. 1–3).

## Methods

- **Data and cohort.** Link TPP primary care records, hospital admissions and ONS registered deaths in OpenSAFELY. At the policy threshold date, require participants to be alive, registered for at least 90 days with an English GP using TPP, and to have known region, deprivation and age. Exclude prior receipt of the vaccine under study, shingles in the preceding 28 days and pre-index recorded dementia. Aim 1 also excludes immunodeficiency or current immunosuppressive therapy at the threshold date. The main text and Supplementary Table 1 give different Aim 1 cohort boundaries and dementia exclusion dates (pp. 5–6, 9, 12, 18–19, detailed below).
- **Aim 1, Zostavax.** The catch-up offer covered people aged 79 on 1 September 2013 with a stated birth window of 2 September 1933 to 1 September 1934. The protocol also says those born on or before 31 August 1933 were never offered Zostavax. The running variable is month of birth centred at the threshold month. The Key dates section pre-specifies 1 February 2014 as the index date and expects approximately 50% coverage among eligible people by then. The preliminary analysis examines whether coverage actually jumps around the threshold at that date (pp. 4, 9).
- **Aim 2, Shingrix.** The eligibility contrast at the 1 September 2023 policy change compares those turning 65 on or after that date with those already aged 65 before it, who would become eligible at age 70. Age in months centred at the eligibility threshold is the running variable. Preliminary analyses of vaccine uptake and time from the 65th birthday to vaccination, conducted without outcome data, will set the minimum age at the policy date and a common index date corresponding to a plateau in coverage among newly eligible adults. Receipt is the first dose of the two-dose vaccine (pp. 4, 6–9).
- **Follow-up and outcomes.** The main text starts follow-up at the index date and ends it at last data collection, outcome, deregistration or death, whichever comes first. For Shingrix, cap follow-up at 5 years minus the age bandwidth and the gap from threshold date to index date, to avoid eligibility crossover at age 70 among the oldest participants. Primary outcomes are dementia, shingles, postherpetic neuralgia and all-cause mortality. Alzheimer's disease and vascular dementia are secondary outcomes. Diagnosis ascertainment uses post-index primary care diagnoses, hospital admissions with the diagnosis coded in any position, and primary or contributory causes on death records. Hospital and death data become available in 2016 and 2019, respectively (pp. 5–8).
- **Estimation.** Estimate a local risk difference (95% CI) for each outcome using sharp RD for eligibility and fuzzy RD with eligibility as the instrument for receipt. The fuzzy analysis describes two-stage least squares and the local average treatment effect (LATE) at the cutoff. The implementation specifies local linear fits in `rdrobust` (`p = 1`), a triangular kernel, HC0 standard errors, and a mean-squared-error-optimal bandwidth (`mserd`). Report both conventional and robust bias-corrected coefficients and 95% CIs (pp. 9–12).
- **Sensitivity analyses.** Compare bandwidths of 0.5 and 2 times the MSE-optimal bandwidth and fixed windows of 1 and 2 years. Other checks omit the threshold birth month, restrict the dementia codelist to overlap with the SNOMED CT-mapped Charlson list, examine other morbidity outcomes and annual follow-up windows, and vary the kernel and polynomial order. For Zostavax, the protocol also proposes a primary-care-only outcome analysis and sharp analyses dropping the prior-vaccination and dementia exclusions, including alternative threshold dates of 1 September 2010 and 1 September 2016 (pp. 12–13).
- **Supplementary Table 2.** The workbook linked on p. 21 identifies the protocol DOI on its `metadata` sheet. The `codelists` sheet lists SNOMED and ICD-10 entries for dementia, shingles and postherpetic neuralgia, plus the Charlson-based dementia sensitivity definition, dementia subtypes, exclusions, covariates and candidate negative controls. It also lists dm+d entries among the exclusion and balance-check groups. Vaccine product ascertainment is specified separately in the protocol's Exposures section (p. 8).

## Identification

The sharp analysis relies on outcome risk being continuous across the threshold in the absence of the intervention and on comparable distributions of confounders just above and below the threshold. The protocol proposes plotting baseline covariates and counting prior dementia diagnoses by eligibility before excluding them. For the fuzzy analysis it additionally states IV relevance, independence, exclusion restriction and monotonicity. The uptake discontinuity evaluates relevance. Candidate negative-control outcomes can reveal problems with the assumptions, and a null finding cannot establish their validity (pp. 9–13).

## Results

This document is a pre-specified protocol. It gives planned analyses and illustrative follow-up paths. Empirical English outcome estimates remain to be reported. The approximately 50% Zostavax coverage figure is a planning expectation in the Key dates section (p. 4).

## Figures

- Figure 1 (p. 6, PDF p. 8) and Figure 2 (p. 7, PDF p. 9) illustrate possible Zostavax and Shingrix patient pathways. The illustrated 1 September 2025 study end and ±2-year age bandwidth are examples.
- Table 1 (p. 2, PDF p. 4) lists the routine and catch-up programme changes. Supplementary Table 1 (pp. 18–21, PDF pp. 20–23) describes deviations from the Welsh analysis. The link to the Supplementary Table 2 codelist workbook is on p. 21 (PDF p. 23).
- The two swimmer plots and the first page of Supplementary Table 1 were checked against annotation-hidden PDF renders.

### Figure 1 (p. 6)
![Figure 1](../source-figures/walker-2026-herpes-zoster-dementia-rdd-protocol/curated/fig-01-page-8.png)

*Figure 1. Swimmer plot demonstrating potential patient pathways for aim 1 (Zostavax)*

*Figure from Walker et al. (2026), [original source](https://doi.org/10.64898/2026.09.03.26362052). Reproduced under CC BY 4.0.*

### Figure 2 (p. 7)
![Figure 2](../source-figures/walker-2026-herpes-zoster-dementia-rdd-protocol/curated/fig-02-page-9.png)

*Figure 2. Swimmer plot demonstrating potential patient pathways for aim 2 (Shingrix)*

*Figure from Walker et al. (2026), [original source](https://doi.org/10.64898/2026.09.03.26362052). Reproduced under CC BY 4.0.*

## Limitations

- Effects are local to the age bandwidth around each threshold. The date of first record reflects clinical ascertainment of dementia, and changing coding practices can affect comparability across calendar time (pp. 13–14).
- Birth month is the most granular available measure. For Zostavax, the stated day-level eligibility window starts on 2 September 1933, while the never-offered group is described as born on or before 31 August 1933. The handling of 1 September 1933 and of the threshold month in the primary analysis needs clarification. The protocol proposes excluding the threshold month in sensitivity analysis (pp. 4, 8, 12).
- **Zostavax dates in v1.** The main Key dates and Preliminary analyses sections and the supplement's Key dates row give 1 February 2014 as the index date (pp. 4, 9, 18). The dementia exclusion text instead calls 1 February 2013 the index date (pp. 6, 9, 12, 18–19). The supplementary follow-up row says follow-up starts on the threshold date (p. 18), while the main Follow-up section starts it on the index date (p. 6).
- **Zostavax cohort in v1.** The main text gives dates of birth from 1 September 1920 to 1 September 1948 (ages 65–93, p. 5). Supplementary Table 1 gives 1 September 1923 to 1 September 1948 (ages 65–90, p. 18). The analysis inputs need clarification.

## Connections

- [src-li-2024-sta640-ch07-regression-discontinuity](src-li-2024-sta640-ch07-regression-discontinuity.md) — local comparisons and sharp and fuzzy RD.
- [src-schaffer-2025-covid-booster-rdd](src-schaffer-2025-covid-booster-rdd.md) — another OpenSAFELY-TPP rollout study with separate eligibility and receipt contrasts.
- [src-taquet-2024-recombinant-shingles-vaccine-dementia](src-taquet-2024-recombinant-shingles-vaccine-dementia.md) — related evidence on the recombinant vaccine and dementia.

## Common confusions

- **Policy threshold and index date.** The policy date fixes the eligibility discontinuity. The index date starts outcome follow-up and is specified separately.
- **Eligibility and receipt.** The sharp analysis estimates the effect of eligibility at the threshold. In the fuzzy analysis, the eligibility jump instruments receipt to estimate a local effect among people who vaccinate only if eligible.
- **Clinical ascertainment and onset.** The first dementia code marks the date of observation in routine care. Onset can precede that date.

## Quotes

> The recorded diagnosis date therefore reflects the time of clinical ascertainment rather than disease onset. (p. 14)

## Open Questions

- Which Aim 1 birth range, baseline dementia lookback date and follow-up start will be used in the analysis?
- How will the September 1933 birth month be assigned in the main analysis, given date granularity?
- Which Shingrix index date and minimum age will result from inspecting uptake and vaccine timing?
- The Covariate balance section specifies monthly age intervals, while the Limitations section describes 3-month intervals (pp. 10, 13). Which interval will be used?

## Personal Notes


<!--
Q1 Source-grounding: yes. Main protocol, integrated Supplementary Table 1 and the linked local Supplementary Table 2 support the claims.
Q2 Out-of-source: yes. The page describes the specified analyses and keeps empirical estimates outside the protocol summary.
Q3 Term-drift: yes. Eligibility, receipt, risk difference and LATE retain distinct meanings.
Q4 Common confusions: yes. Separates policy threshold from index date, eligibility from receipt and ascertainment from onset.
Q5 Quantitative fidelity: yes. Dates, age limits, bandwidths and periods checked against the protocol. Conflicting specifications are reported with their respective locators.
Q6 Qualifications: yes. Outcome-blind index selection for Shingrix, requirement for an amendment for the age-70 comparison, IV assumptions and unresolved Zostavax inputs are explicit.
Q7 Causal and associational language: yes. Causal contrasts are planned and conditional on their identifying assumptions.
Q8 Cross-page conflict: yes. No substantive conflict identified with the linked sources. Conflicting details within the protocol are documented as source ambiguities.
-->
