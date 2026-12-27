---
title: "Effect of the 2022 COVID-19 booster vaccination campaign in people aged 50 years in England: Regression discontinuity analysis in OpenSAFELY-TPP"
type: source
tags: [regression-discontinuity, IV, vaccination, observational]
created: 2026-11-23
last_updated: 2026-12-27
status: draft
sources: [schaffer2025effect2022covid19]
citation_key: schaffer2025effect2022covid19
study_design: observational
doi: "10.1016/j.vaccine.2025.127257"
pmid: "40398326"
drafted_by: codex(unreported)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1016/j.vaccine.2025.127257](https://doi.org/10.1016/j.vaccine.2025.127257) · [PubMed 40398326](https://pubmed.ncbi.nlm.nih.gov/40398326/)

# Effect of the 2022 COVID-19 booster vaccination campaign in people aged 50 years in England: Regression discontinuity analysis in OpenSAFELY-TPP

## TL;DR

Schaffer et al. (2025, *Vaccine* 59:127257) used the age-50 eligibility threshold to evaluate the combined autumn COVID-19 booster and influenza vaccination campaigns in England. The estimated change in six-week risk of the severe COVID-19 composite at the threshold was −0.4 per 100,000 (95% CI −7.8 to 7.1). The separate fuzzy regression discontinuity analysis of COVID-19 booster receipt among compliers was imprecise.

## Background

People aged 50–64 outside clinical priority groups became eligible for the autumn COVID-19 booster when the campaign broadened on 15 October 2022. The rollout coincided with expansion of influenza vaccination. The study asked whether the combined campaign reduced severe COVID-19 outcomes in people around age 50 with at least two prior COVID-19 vaccinations and without identified clinical vulnerability (§§1, 2.1).

## Methods

- **Population and data.** Adults aged 45–54 were identified in OpenSAFELY-TPP using linked primary care, emergency care, inpatient and death records. The cohort required at least 90 days of registration at one GP practice before 3 September 2022 and complete age and sex information. Exclusions included groups prioritised earlier, people without the two-dose primary course, people recently vaccinated and people who were housebound or receiving end-of-life care. Death or deregistration before an analysis index date was an additional exclusion for that analysis (§§2.1–2.4; Supplementary Table 1).
- **Assignment and receipt.** Eligibility was operationalised as age at least 50 at the start of follow-up. Age was grouped in three-month intervals, with date of birth imputed to the 15th because only the birth month was available. Autumn booster receipt was defined by a record of a third or fourth COVID-19 vaccination on or after 5 September 2022 (§2.3.2).
- **Timing and outcomes.** The primary six-week analysis began on 26 November 2022, six weeks after the campaign broadened and when booster coverage began to plateau. The composite counted a COVID-19 unplanned admission, A&E attendance or death, with at most one event per person. Secondary outcomes were the composite of unplanned respiratory admission or respiratory death, any unplanned admission, and any death. Additional index dates included 3 September and 15 October as negative controls and daily starts from 26 November through 9 December (§§2.3.1, 2.4; Table 3; Supplementary Table 2).
- **Estimation.** The sharp analysis modelled risk against centred age and allowed the intercept and slope to change at age 50. The primary bandwidth was five years on each side. The secondary fuzzy analysis used threshold eligibility as an instrument for booster receipt in two-stage least squares. Models used unrounded counts and risks. Sensitivity analyses varied bandwidth, excluded people born in the index month in the sharp analysis, and added recorded prior influenza vaccination in the fuzzy analysis (§§2.5–2.6).

## Identification

The sharp analysis targets the local effect of eligibility for the combined campaigns. The interpretation relies on smooth counterfactual outcome risk at age 50 and comparable distributions of confounders immediately around the cutoff. The authors reported no visible discontinuity in the measured demographic distributions or prior COVID-19 dose counts (Supplementary Figs. 1–5). This evidence addresses the measured characteristics.

The fuzzy analysis targets the local average treatment effect (LATE), also called the complier average causal effect (CACE), among people at the threshold who would receive the booster when eligible and would forgo it otherwise. It requires a first-stage change in booster receipt, monotonicity, an exclusion restriction and the absence of common causes of threshold eligibility and the outcome as specified in §2.4.1. Recorded influenza vaccination also changed near age 50. A pathway from eligibility through influenza vaccination to the outcome would threaten the COVID-19 booster-specific exclusion restriction. Supplementary Table 6 assesses sensitivity to including recorded influenza vaccination, which the authors describe as incompletely ascertained (§§2.4.1, 4.4).

## Results

The reported cohort comprised 1,917,375 people (Table 1). At the primary index date, COVID-19 booster coverage was 11.1% at age 49.75, 31.1% at age 50.00 and 39.7% at age 50.25 (§3.1, Fig. 1). The first-stage model estimated a 28% complier proportion at the cutoff (§3.2).

**Sharp analysis at age 50, 26 November 2022 index date.** Estimated differences in six-week risk per 100,000 population (Table 4, p. 7):

| Outcome | Risk difference (95% CI) |
| --- | ---: |
| COVID-19 composite | −0.4 (−7.8 to 7.1) |
| Respiratory composite | −0.6 (−13.5 to 12.3) |
| Any unplanned admission | 5.0 (−40.7 to 50.8) |
| Any death | 3.0 (−2.7 to 8.6) |

The sharp estimates were similar with other index dates or when excluding people born in the index month. Narrower bandwidths yielded wider intervals (Table 4, Supplementary Tables 3–4). In the fuzzy analysis, the estimated difference for the COVID-19 composite was 2.1 per 100,000 compliers (95% CI −11.3 to 15.4). Including recorded influenza vaccination gave 5.4 per 100,000 (95% CI −24.9 to 35.8). The authors reported similar conclusions across bandwidths (§3.2; Supplementary Tables 5–7).

## Figures

- **Fig. 1 (journal p. 3).** Cumulative COVID-19 booster coverage and coverage by three-month age intervals on 26 November 2022.
- **Fig. 2 (journal p. 6).** Fitted risks at the primary index date. Points use disclosure-rounded counts and the COVID-19 composite and death points use six-month age bins for display.
- **Fig. 3 (journal p. 8).** Sharp discontinuity estimates and confidence intervals across index dates.
- **Supplementary Figs. 1–5 (appendix PDF pp. 5–8).** Sex, deprivation, ethnicity, region and previous COVID-19 dose counts by age.
- **Supplementary Fig. 6 (appendix PDF p. 8).** Influenza vaccination coverage by age. The caption prints "26 November 2023" for the 2022/23 vaccine. The primary COVID-19 follow-up starts on 26 November 2022. The exact influenza coverage date represented in the figure remains uncertain.

Main Tables 1–4 are on journal pp. 4–5 and 7. Supplementary Tables 1–2 report exclusions and outcome codes. Supplementary Tables 3–7 contain the sensitivity and fuzzy estimates.

### Figure 1 (p. 3)
![Figure 1](../source-figures/schaffer-2025-covid-booster-rdd/curated/fig-01-page-3.png)

*Figure 1. Coverage (%) of COVID-19 autumn booster by age.*

*Figure from Schaffer et al. (2025), [original source](https://doi.org/10.1016/j.vaccine.2025.127257). Reproduced under CC BY 4.0.*

### Figure 2 (p. 6)
![Figure 2](../source-figures/schaffer-2025-covid-booster-rdd/curated/fig-02-page-6.png)

*Figure 2. Predicted values (dashed line) and 95 % confidence interval (shaded area) from sharp regression discontinuity analysis of 6-week outcomes by age in 3-month intervals with 26 November as the index date.*

*Figure from Schaffer et al. (2025), [original source](https://doi.org/10.1016/j.vaccine.2025.127257). Reproduced under CC BY 4.0.*

### Figure 3 (p. 8)
![Figure 3](../source-figures/schaffer-2025-covid-booster-rdd/curated/fig-03-page-8.png)

*Figure 3. Estimated difference in 6-week outcome risk per 100,000 among people aged 50 years using different index dates.*

*Figure from Schaffer et al. (2025), [original source](https://doi.org/10.1016/j.vaccine.2025.127257). Reproduced under CC BY 4.0.*

### Supplementary Figure 1 (supplement, PDF p. 5)
![Supplementary Figure 1](../source-figures/schaffer-2025-covid-booster-rdd/curated/suppl-fig-01-suppl-page-5.png)

*Supplementary Figure 1. Sex relative frequency distribution by age in 3-month intervals based on age at 3 September 2022*

*Figure from Schaffer et al. (2025), [original source](https://doi.org/10.1016/j.vaccine.2025.127257). Reproduced under CC BY 4.0.*

### Supplementary Figure 2 (supplement, PDF p. 5)
![Supplementary Figure 2](../source-figures/schaffer-2025-covid-booster-rdd/curated/suppl-fig-02-suppl-page-5.png)

*Supplementary Figure 2. IMD relative frequency distribution by age in 3-month intervals based on age at 3 September 2022*

*Figure from Schaffer et al. (2025), [original source](https://doi.org/10.1016/j.vaccine.2025.127257). Reproduced under CC BY 4.0.*

### Supplementary Figure 3 (supplement, PDF p. 6)
![Supplementary Figure 3](../source-figures/schaffer-2025-covid-booster-rdd/curated/suppl-fig-03-suppl-page-6.png)

*Supplementary Figure 3. Ethnicity relative frequency distribution by age in 3-month intervals based on age at 3 September 2022*

*Figure from Schaffer et al. (2025), [original source](https://doi.org/10.1016/j.vaccine.2025.127257). Reproduced under CC BY 4.0.*

### Supplementary Figure 4 (supplement, PDF p. 7)
![Supplementary Figure 4](../source-figures/schaffer-2025-covid-booster-rdd/curated/suppl-fig-04-suppl-page-7.png)

*Supplementary Figure 4. Region relative frequency distribution by age in 3-month intervals based on age at 3 September 2022*

*Figure from Schaffer et al. (2025), [original source](https://doi.org/10.1016/j.vaccine.2025.127257). Reproduced under CC BY 4.0.*

### Supplementary Figure 5 (supplement, PDF p. 8)
![Supplementary Figure 5](../source-figures/schaffer-2025-covid-booster-rdd/curated/suppl-fig-05-suppl-page-8.png)

*Supplementary Figure 5. Relative frequency distribution of previous number of COVID-19 vaccine doses by age in 3-month intervals based on age at 3 September 2022*

*Figure from Schaffer et al. (2025), [original source](https://doi.org/10.1016/j.vaccine.2025.127257). Reproduced under CC BY 4.0.*

### Supplementary Figure 6 (supplement, PDF p. 8)
![Supplementary Figure 6](../source-figures/schaffer-2025-covid-booster-rdd/curated/suppl-fig-06-suppl-page-8.png)

*Supplementary Figure 6. Coverage of 2022/23 influenza vaccination by 26 November 2023 by age in 3-month intervals*

*Figure from Schaffer et al. (2025), [original source](https://doi.org/10.1016/j.vaccine.2025.127257). Reproduced under CC BY 4.0.*

## Limitations

The study had few severe COVID-19 events in this relatively low-risk cohort with substantial prior immunity. Modest uptake limited the contrast in receipt across the cutoff, and the fuzzy estimates were imprecise. The primary comparison captures the joint campaigns. Pharmacist-administered influenza vaccines were incompletely captured. Spillover from changes in transmission could attenuate the sharp contrast. The study focused on severe outcomes and the age-50 threshold in this setting. It did not estimate effects on mild disease, infections or transmission (§§4.3–4.4).

## Connections

- [src-li-2024-sta640-ch07-regression-discontinuity](src-li-2024-sta640-ch07-regression-discontinuity.md) — design reference for local threshold contrasts.
- [instrumental-variable-estimation](../methods/instrumental-variable-estimation.md) — relevance, exclusion and the local effect among compliers.
- [src-schaffer-2026-aki-alert-regression-discontinuity](src-schaffer-2026-aki-alert-regression-discontinuity.md) — application of eligibility-versus-receipt reasoning to acute kidney injury alerts.

## Common confusions

- **Campaign eligibility versus booster receipt.** The sharp comparison measures the policy offer at the age threshold, where receipt changed incompletely. The fuzzy analysis estimates the receipt effect for compliers under additional IV assumptions.
- **Broad age-group risks versus the discontinuity.** Table 3 describes risks for the two broad age groups. Table 4 reports the local fitted jump at age 50 using separate age trends.
- **Small point estimate versus precise null.** The fuzzy confidence interval leaves room for effects in either direction. The rare outcome also makes absolute and relative effect scales important to distinguish.

## Quotes

> "The monotonicity assumption is untestable, but likely to hold in our study." (p. 3)

## Open Questions

- How much of the local outcome contrast could be attributed separately to the COVID-19 booster and influenza vaccination if their eligibility rules differed and both vaccines were completely captured?
- How might indirect protection across the age cutoff affect the local eligibility contrast?

## Personal Notes


<!--
Q1 Source-grounding: yes. Methods, results, and limitations are tied to the article and appendix.
Q2 Out-of-source: yes. The possible influenza pathway is phrased conditionally from the study's eligibility and exclusion-restriction discussion.
Q3 Term-drift: yes. The assignment effect, receipt effect, and compliance type are distinguished.
Q4 Common confusions: yes. Local fitted jumps are distinguished from grouped risks and imprecise estimates from a precise null.
Q5 Quantitative fidelity: yes. Printed primary estimates, uptake, and fuzzy results were checked.
Q6 Negation and qualification fidelity: yes. The scope of the measured covariates and assumptions is explicit.
Q7 Causal versus associational language: yes. Counterfactual interpretation is conditional on the design assumptions.
Q8 Cross-page conflict: yes. No substantive conflict surfaced in the relevant threshold and IV references.
-->
