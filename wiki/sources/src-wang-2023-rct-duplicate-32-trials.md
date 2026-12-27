---
title: "Emulation of randomized clinical trials with nonrandomized database analyses: results of 32 clinical trials"
type: source
tags: [TTE, RWE, RCT-emulation, benchmarking, pharmacoepidemiology, propensity-score-matching, concordance, negative-control-outcomes, claims-data, RCT-DUPLICATE]
created: 2026-06-20
last_updated: 2026-12-27
status: cross-verified
sources: [wang2023emulationrandomizedclinical]
citation_key: wang2023emulationrandomizedclinical
study_design: TTE
paradigm: hybrid
doi: 10.1001/jama.2023.4221
pmid: 37097356
audit_scope: facts-only
audited_on: 2026-06-20
audited_by: opus-confirming-ci-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1001/jama.2023.4221](https://doi.org/10.1001/jama.2023.4221) · [PubMed 37097356](https://pubmed.ncbi.nlm.nih.gov/37097356/)

# Emulation of randomized clinical trials with nonrandomized database analyses: results of 32 clinical trials

## TL;DR

The **RCT-DUPLICATE** Initiative (Wang & Schneeweiss et al.) emulated the designs of **30 completed and 2 ongoing RCTs** (32 total) of medications with US-claims **database studies**, prespecifying observational analogues of each trial's PICOT design parameters and registering all 32 protocols on ClinicalTrials.gov before inferential analyses. Across these **highly selected, nonrepresentative** trials, RCT vs database-emulation effect estimates correlated at **Pearson r = 0.82 (95% CI, 0.64-0.91)**; 2 of the 32 had no pooled database result. In a *post hoc* subset of **16 RCTs that could be closely emulated**, concordance was higher (**Pearson r = 0.93; 95% CI, 0.79-0.97**); in the other **16 RCTs** where close emulation of some PICOT element was not possible, it was weaker (**Pearson r = 0.53; 95% CI, 0.00-0.83**; 2 of the 16 excluded because their results could not be pooled). Conclusion: real-world-evidence database studies can reach similar conclusions as RCTs **when design and measurements can be closely emulated, but this may be difficult to achieve**, and database studies are **not a substitute for RCTs**; emulation differences, chance, and residual confounding can contribute to divergence and are difficult to disentangle.

## Background

RCTs are the accepted standard for understanding the efficacy of medical products, but cannot be conducted for every drug effect in every population segment relevant to clinical practice. Real-world evidence (RWE) — derived from nonrandomized data, including routinely collected data such as longitudinal insurance claims and EHRs — is of interest to decision-makers, but the proliferation of studies with variable methodological rigor makes it hard to know when RWE yields valid causal conclusions. A natural validity check compares an RWE study's result against a well-conducted RCT (the reference standard for valid causal inference). Prior RCT-vs-RWE comparisons reached mixed conclusions, but used RWE studies **not designed to mimic the RCTs** — the varying design–question mismatch made agreement hard to assess. **RCT-DUPLICATE** instead uses RCT results as a reference standard and asks whether similar clinical conclusions would be drawn if the RCT protocol were translated and implemented as a database-study protocol, emulating RCT designs **under the best possible circumstances**.

## Methods

This is a benchmarking study built on **target-trial emulation** of RCT designs with claims-data analogues.

- **Trial selection (nonrepresentative, by design)**: trials were selected on (1) observability of key study parameters in claims data and (2) feasibility — treatment, comparator, outcome, and key inclusion/exclusion criteria measurable in the data; key confounders measurable and balanced after PS matching; and patient counts sufficient for power **at least equal to the RCT**. The 32 trials spanned: 8 cardiovascular-outcome trials of antidiabetic drugs; 1 of antidiabetic effect on HbA1c; 3 of antiplatelet agents; 3 of DOACs for atrial fibrillation; 5 of DOACs for venous thromboembolism; 2 antihypertensive; 2 osteoporosis; 1 chronic kidney disease; 1 heart failure; 2 asthma; 3 COPD; 1 prostate-cancer CV-outcomes trial.
- **Data sources (3 US claims databases)**: Optum Clinformatics (2004-2019), IBM MarketScan (2003-2017), Medicare Parts A/B/D (2011-2017 for diabetes/heart-failure patients; 2009-2017 for oral-anticoagulant dispensings). Because cause of death was not recorded, **cardiovascular death in trial outcomes was substituted with all-cause death**, assuming that after trial-specified exclusions most deaths would be cardiovascular.
- **Design & analysis**: drug-initiator (new-user) cohort designs; balance sought on **>100 preexposure characteristics** via **propensity-score matching with a caliper of 1%**; outcome models were **primarily Cox proportional hazards models with on-treatment analysis** (persistence is shorter in clinical practice, whereas adherence is typically higher in RCTs). Analyses were run per database and pooled by fixed-effects meta-analysis if the p-value of the chi-square test for heterogeneity was >0.05 (Supplement 1, p. 4). Conducted on the **Aetion Evidence Platform** with **SAS 9.4** and **Cran R 4.1.1**. Emulations conducted **2017 through 2022**; all 32 protocols registered on ClinicalTrials.gov before inferential analyses.
- **Emulation process** (7 steps): extract RCT PICOT → create claims analogues → feasibility analysis (power ≥ RCT after matching; balance on key confounders, standardized differences <0.1) → document primary/secondary/control-outcome analyses → register full protocol on ClinicalTrials.gov → implement all prespecified designs → record and compare results.
- **Binary agreement metrics** (p. 1379, and the notes to Table 1, p. 1378): *full statistical significance agreement*, adjusted database study and RCT estimates and CIs on the same side of the null; *partial significance agreement*, the prespecified noninferiority criteria are met even though the database study may have indicated superiority; *estimate agreement*, the adjusted database study point estimate falls within the trial's 95% CI; *standardized difference agreement*, |z| < 1.96, where z is the RCT estimate minus the database estimate (usually log hazard ratios) divided by the square root of the sum of their variances.

## Identification

The premise: a well-conducted RCT provides the reference standard for valid causal inference, and emulating its PICOT design with claims data tests whether an observational analogue leads to similar clinical conclusions. In this wiki's reading (the article does not name the conditions), identification within each emulation relies on **no-unmeasured-confounding after propensity-score matching** on prespecified risk factors (confounding controlled "through design" plus PS adjustment) and **consistency / well-defined interventions** (new-user active-comparator design with a target-trial protocol). The authors state there is **"no perfect emulation of an actual RCT's design with secondary clinical data"**: when close observational analogues to trial-design elements cannot be identified, the database study may address a **different operational research question** than the RCT. **Negative- and positive-control outcomes** (control outcomes with well-described null/positive/negative associations) were used as a proxy for expected net bias from residual confounding, measurement, or follow-up differences.

## Results

**Headline concordance** (overall, pooled across databases; 32 emulated trials, of which 2, ISAR-REACT 5 and VERO, had no pooled primary database result):

- Pearson correlation coefficient **r = 0.82 (95% CI, 0.64-0.91)**; intraclass correlation coefficient **0.81 (95% CI, 0.64-0.91)**.
- Mean difference between the effect-estimate coefficients (e.g., log hazard ratio) for RCT-database pairs **= 0.01**, with 95% CIs ranging from **−0.38 to 0.39**; no clear trend in the Bland-Altman plot.
- Chance-corrected agreement **Cohen κ = 0.57 (95% CI, 0.34-0.81)**.
- *Post hoc* exploration suggested that removal of 1-2 possible outliers (Bland-Altman or calibration plot) produced correlation coefficients **between 0.44 and 0.86**.

**Binary agreement metrics: three printed sets.** The Results text (p. 1380) reports **75% met statistical-significance agreement (56% full, 19% partial), 66% estimate agreement, and 72% standardized-difference agreement**. The **Abstract** (p. 1376) instead states **72% meeting statistical significance, 66% estimate agreement, and 75% standardized-difference agreement**. The Key Points box (p. 1377) gives **75% / 66% / 75%**. By this wiki's own count, the entries of the printed Table 1 (p. 1378) come to 24 of 32 for statistical-significance agreement (18 full, 6 partial), 21 of 32 for estimate agreement and 24 of 32 for standardized-difference agreement, i.e., 75%, 66% and 75% ("SD", printed in the significance column for study 24 and in the estimate column for study 26, is not counted in those columns). The 24 for statistical significance include the "SA" still printed for INSPIRE (study 30), whose trial interval (0.84-1.12) includes the null while its database interval (0.90-0.96) does not; without it the count is 23 of 32, i.e., the 72% of the Abstract, and the subgroup percentages below (94% and 50% of 16 trials each) also come to 23. The published correction (JAMA 2024;331(14):1236, doi 10.1001/jama.2024.5022) gives the same result: 72% instead of 75%, because INSPIRE had been categorized wrongly. The article was **Corrected on April 9, 2024**, "to fix the statistical significance agreement for the INSPIRE trial in the abstract and text and to fix statistical significance designation for 3 trials in Table 1", and the three printed sets still differ in the corrected PDF. The Results text lists 8 pairs that did not meet statistical-significance agreement: 4 RCTs were significant at α=.05 while the database 95% CIs included the null; 2 database studies could not be pooled (heterogeneity); 1 database study was significant while the RCT was not (RCT CI upper bound = 1.05); 1 pair was significant on opposite sides of null.

**Subset analyses** (*post hoc* stratification by whether PICOT design parameters could be closely emulated):

- **Close emulation, n = 16**: Pearson **r = 0.93 (95% CI, 0.79-0.97)**; **κ = 0.89 (95% CI, 0.69-1.00)**.
- **Not closely emulable, n = 16**: Pearson **r = 0.53 (95% CI, 0.00-0.83)**; **κ = 0.31 (95% CI, 0.04-0.59)**; 2 of 16 excluded for heterogeneity / inability to combine across databases (for Cohen κ, Supplement 1, p. 4, says that such a pair "was coded as discordant").
- Binary-metric contrast (close vs more-different subgroup): full-or-partial significance agreement **94% vs 50%**; full significance agreement **75% vs 31%**; estimate agreement **88% vs 50%**; standardized-difference agreement **88% vs 69%**.
- The 2 ongoing-trial predictions were classified as close emulations; after the trial results were public, the RCT-database pairs agreed on all 3 prespecified binary metrics.

**Control outcomes**: 35 control outcomes evaluated; expected result confirmed in **83%** (Results text, p. 1380; the printed Table 2 lists 33 results, 5 of them marked "No"). Of the 6 that did not meet expectation, 2 were major bleeding (possible effect modification by age/other characteristics) and for the other 4 "confounding or other biases may explain the results"; 5 of the 6 corresponding trial emulations nevertheless showed strong agreement.

**Composition / emulation quality**: 13 of 32 RCTs (41%) were superiority trials; the rest noninferiority. Comparator emulation: good for 21 trials (66%), moderate 8 (25%), poor 3 (studies 5-7). Outcome emulation: good 19 (59%), moderate 13 (41%) in the Results text (p. 1380), while the printed Figure 2 marks 21 as good and 11 as moderate. Placebo comparator in 10 trials (31%); in-hospital initiation in 3 (9%; studies 9-11); loading-dose/titration in 11 (34%); run-in phase in 13 (41%); discontinuation of maintenance therapy at randomization in 9 (28%); delayed/time-varying effect over long follow-up in 3 (9%; studies 22-24, where median on-treatment follow-up in database studies was 4-18 months vs 24-36 months in the trials). More generally, "due to high rates of non-adherence in clinical practice, the duration of follow up in the database studies was usually shorter than that of the trials" (Supplement 1, p. 4). A case study of HORIZON-PIVOTAL (study 22) shows what this can do to a hazard ratio: the trial reported 0.59 (0.42-0.83) over 36 months and the emulation 0.72 (0.55-0.94; eTable 4 gives 0.75, 0.58-0.97, as the pooled primary result and notes that this primary analysis was intention-to-treat) with a median follow-up of 18 months, and from the trial's cumulative incidence plot the authors calculated that the trial's hazard ratio "would have been 0.75 at 18 months" (Supplement 1, p. 8).

**Table 1 — RCT vs database effect estimates (95% CI)**, pooled across databases. (Per-pair agreement classifications SA/SAP/EA/SD are given in source Table 1; aggregate rates above. "Crude" = design-only, no PS adjustment; "Adjusted" = PS-matched.)

| # | Trial | RCT (95% CI) | Database adjusted (95% CI) | Database crude (95% CI) | Std. diff. |
|---|---|---|---|---|---|
| 1 | LEADER | 0.87 (0.78-0.97) | 0.82 (0.76-0.87) | 0.57 (0.54-0.61) | 0.90 |
| 2 | DECLARE-TIMI 58 | 0.83 (0.73-0.95) | 0.69 (0.59-0.81) | 0.47 (0.41-0.53) | 1.76 |
| 3 | EMPA-REG | 0.86 (0.74-0.99) | 0.83 (0.73-0.95) | 0.63 (0.57-0.70) | 0.35 |
| 4 | CANVAS | 0.86 (0.75-0.97) | 0.77 (0.70-0.85) | 0.58 (0.54-0.62) | 1.34 |
| 5 | CARMELINA | 1.02 (0.89-1.17) | 0.90 (0.84-0.96) | 0.90 (0.86-0.95) | 1.61 |
| 6 | TECOS | 0.98 (0.88-1.09) | 0.89 (0.86-0.91) | 0.81 (0.79-0.84) | 1.71 |
| 7 | SAVOR-TIMI | 1.00 (0.89-1.12) | 0.81 (0.76-0.86) | 0.65 (0.62-0.69) | 3.16 |
| 8 | LEAD-2 | 0 (−0.20-0.20) | 0.05 (−0.11-0.22) | 0.01 (−0.11-0.13) | −0.37 |
| 9 | TRITON-TIMI | 0.81 (0.73-0.90) | 0.88 (0.79-0.97) | 0.70 (0.65-0.76) | −1.11 |
| 10 | PLATO | 0.84 (0.77-0.92) | 0.92 (0.83-1.02) | 0.84 (0.78-0.91) | −1.31 |
| 11 | ISAR-REACT 5 | 1.36 (1.09-1.70) | NA | NA | NA |
| 12 | ARISTOTLE | 0.79 (0.66-0.95) | 0.68 (0.61-0.76) | 0.66 (0.62-0.71) | 1.36 |
| 13 | RE-LY | 0.66 (0.53-0.82) | 0.73 (0.60-0.90) | 0.67 (0.58-0.78) | −0.66 |
| 14 | ROCKET AF | 0.79 (0.66-0.96) | 0.70 (0.62-0.80) | 0.76 (0.69-0.84) | 1.00 |
| 15 | EINSTEIN DVT | 0.68 (0.44-1.04) | 0.75 (0.62-0.90) | 0.85 (0.76-0.95) | −0.42 |
| 16 | EINSTEIN PE | 1.12 (0.75-1.68) | 0.67 (0.55-0.80) | 0.73 (0.64-0.83) | 2.28 |
| 17 | RE-COVER II | 1.08 (0.64-1.80) | 1.15 (0.74-1.78) | 1.48 (1.09-2.00) | −0.18 |
| 18 | AMPLIFY | 0.84 (0.60-1.18) | 0.81 (0.54-1.23) | 0.64 (0.50-0.82) | 0.13 |
| 19 | RECORD1 | 0.25 (0.14-0.47) | 0.17 (0.10-0.29) | 0.25 (0.18-0.34) | 0.63 |
| 20 | TRANSCEND | 0.92 (0.81-1.05) | 0.88 (0.81-0.96) | 0.80 (0.74-0.85) | 0.55 |
| 21 | ONTARGET | 1.01 (0.94-1.09) | 0.83 (0.77-0.90) | 0.68 (0.64-0.72) | 3.46 |
| 22 | HORIZON-PFT | 0.59 (0.42-0.83) | 0.72 (0.55-0.94) | 1.08 (0.86-1.35) | −0.90 |
| 23 | VERO | 0.44 (0.29-0.68) | NA | NA | NA |
| 24 | DAPA-CKD | 0.61 (0.51-0.72) | 0.80 (0.52-1.26) | 0.41 (0.29-0.58) | −1.10 |
| 25 | PARADIGM-HF | 0.80 (0.73-0.87) | 1.02 (0.91-1.14) | 0.95 (0.90-1.02) | −3.42 |
| 26 | P04334 | 0.56 (0.44-0.72) | 0.78 (0.62-0.97) | 0.87 (0.76-0.99) | −1.95 |
| 27 | D5896 | 1.07 (0.70-1.65) | 1.38 (0.90-2.13) | 1.41 (1.00-1.98) | −0.81 |
| 28 | IMPACT | 0.85 (0.80-0.90) | 1.13 (1.04-1.23) | 1.22 (1.15-1.30) | −5.46 |
| 29 | POET-COPD | 0.83 (0.77-0.90) | 1.02 (0.93-1.12) | 1.05 (0.99-1.12) | −3.27 |
| 30 | INSPIRE | 0.97 (0.84-1.12) | 0.93 (0.90-0.96) | 0.83 (0.81-0.85) | 0.56 |
| 31 | CAROLINA | 0.98 (0.84-1.14) | 0.91 (0.79-1.05) | 0.92 (0.83-1.01) | 0.70 |
| 32 | PRONOUNCE | 1.28 (0.59-2.79) | 1.35 (0.94-1.93) | 1.70 (1.30-2.21) | −0.12 |

Notes (source Table 1 footnotes): for ISAR-REACT 5 (11) and VERO (23), database results were heterogeneous across databases (χ²) and not pooled (NA). P04334 (26) and IMPACT (28) had coprimary comparisons (first-listed used). For IMPACT, the estimated hazard ratio from secondary analyses of time to first occurrence, not the rate ratio, was the comparison for the database study (recurrent-outcome measurement challenge); INSPIRE's RCT rate ratio was approximated by a hazard ratio in the database emulation. PRONOUNCE and CAROLINA were the 2 trials emulated, registered, and analyzed **before** the trial results were public.

**Table 2 — Negative/positive control outcomes** (expected HR direction vs database result; "met expectation"). Trials for which no control outcomes were evaluated (blank cells in the source) are left out here.

| # | Trial | Control outcome | Expected HR | Database study | Met? |
|---|---|---|---|---|---|
| 1 | LEADER | Severe hypoglycemia | <1 | 0.73 (0.65-0.81) | Yes |
| 2 | DECLARE | Diabetic ketoacidosis | >1 | 1.36 (0.78-2.37) | Yes |
| 3 | EMPA-REG | HF hospitalization / Diabetic ketoacidosis | <1 / >1 | 0.35 (0.27-0.46) / 1.25 (0.89-1.76) | Yes / Yes |
| 4 | CANVAS | HF hospitalization / Diabetic ketoacidosis | <1 / >1 | 0.36 (0.30-0.44) / 1.70 (1.29-2.25) | Yes / Yes |
| 5 | CARMELINA | End-stage kidney disease | ≅1 | 1.04 (0.81-1.33) | Yes |
| 6 | TECOS | Severe hypoglycemia | <1 | 0.40 (0.38-0.43) | Yes |
| 7 | SAVOR-TIMI | Severe hypoglycemia | <1 | 0.37 (0.33-0.41) | Yes |
| 9 | TRITON-TIMI 38 | Major bleeding / Pneumonia hospitalization | >1 / ≅1 | 1.17 (1.01-1.34) / 0.83 (0.73-0.95) | Yes / No |
| 10 | PLATO | Major bleeding / Pneumonia hospitalization | ≅1 / ≅1 | 1.16 (0.98-1.39) / 1.01 (0.84-1.22) | Yes / Yes |
| 11 | ISAR-REACT 5 | Major bleeding / Pneumonia hospitalization | ≅1 / ≅1 | 1.01 (0.75-1.35) / 0.88 (0.60-1.27) | Yes / Yes |
| 12 | ARISTOTLE | Major bleeding | <1 | 0.64 (0.60-0.68) | Yes |
| 13 | RE-LY | Major bleeding | ≅1 | 0.91 (0.84-0.98) | No |
| 14 | ROCKET AF | Major bleeding | ≅1 | 1.17 (1.09-1.25) | No |
| 15 | EINSTEIN DVT | Major bleeding | ≅1 | 1.00 (0.87-1.16) | Yes |
| 16 | EINSTEIN PE | Major or clinically relevant nonmajor bleeding | ≅1 | 1.12 (0.98-1.28) | Yes |
| 17 | RE-COVER II | Major bleeding | ≅1 | 1.07 (0.73-1.55) | Yes |
| 18 | AMPLIFY | Major bleeding | <1 | 0.75 (0.53-1.08) | Yes |
| 19 | RECORD1 | Major bleeding | ≅1 | 0.68 (0.40-1.17) | Yes |
| 21 | ONTARGET | Angioedema | <1 | 0.89 (0.28-2.82) | No |
| 24 | DAPA-CKD | Genital infections | >1 | 2.63 (2.04-3.39) | Yes |
| 25 | PARADIGM-HF | Major bleeding | ≅1 | 1.08 (0.78-1.50) | Yes |
| 26 | P04334 | Pneumonia | >1 | 0.89 (0.50-1.59) | No |
| 27 | D5896 | Pneumonia | ≅1 | 1.25 (0.85-1.83) | Yes |
| 28 | IMPACT | Pneumonia | ≅1 | 1.09 (0.90-1.32) | Yes |
| 29 | POET-COPD | Pneumonia | ≅1 | 1.02 (0.84-1.23) | Yes |
| 30 | INSPIRE | Pneumonia | >1 | 1.18 (1.10-1.26) | Yes |
| 31 | CAROLINA | Severe hypoglycemia / End-stage kidney disease | <1 / ≅1 | 0.42 (0.32-0.56) / 1.08 (0.66-1.79) | Yes / Yes |

## Figures

<!-- Data tables transcribed inline in ## Results. -->

### Figure 1 (p. 1380) — Bland-Altman plot of agreement in RCT–database pairs
![Figure 1](../source-figures/wang-2023-rct-duplicate-32-trials/curated/fig-01-page-5.png)

*The difference between the RCT and database-study model coefficients for the effect estimates (e.g., log hazard ratio) plotted against the averaged value for each pair; 3 blue dashed lines reflect the mean and 95% CIs for the difference. Each number is the RCT-database pair from Table 1/Table 2/Figure 2; black = close emulation, orange = more design-emulation differences. Source: Wang & Schneeweiss et al. (2023), JAMA, p. 1380.*

*Figure from Wang et al. (2023), [original source](https://doi.org/10.1001/jama.2023.4221). © its authors or publisher; not covered by this repository's licence.*

### Figure 2 (p. 1382) — Emulation challenges (per-trial matrix)
![Figure 2](../source-figures/wang-2023-rct-duplicate-32-trials/curated/fig-02-page-7.png)

*Per-trial classification of comparator-emulation quality, outcome-emulation quality, age/sex distribution differences, run-in window, placebo control, in-hospital start, dose titration, discontinuation of maintenance therapy, delayed effect, and the binary "[c]lose emulation" composite indicator (blue = closer emulation, orange = more differences). Source: Wang & Schneeweiss et al. (2023), JAMA, p. 1382.*

*Figure from Wang et al. (2023), [original source](https://doi.org/10.1001/jama.2023.4221). © its authors or publisher; not covered by this repository's licence.*

**Supplementary materials (Supplement 1/2)**
*eMaterials 1-5 (emulation methods, post-hoc close-emulation indicator definition, 2 case studies, additional interpretation of results), eTables 1-5 (trial selection, NCT registrations, outcomes, database-specific + ITT results, event rates), eFigures 1-4 (calibration plot; distribution of age and sex differences; those differences against agreement metrics). The `… (Suppl).pdf` appendix folds here per Convention 11.*

### eFigure 1 (supplement, PDF p. 22)
![eFigure 1](../source-figures/wang-2023-rct-duplicate-32-trials/curated/efig-01-suppl-page-22.png)

*eFigure 1. Calibration plot*

*Figure from Wang et al. (2023), [original source](https://doi.org/10.1001/jama.2023.4221). © its authors or publisher; not covered by this repository's licence.*

### eFigure 2 (supplement, PDF p. 23)
![eFigure 2](../source-figures/wang-2023-rct-duplicate-32-trials/curated/efig-02-suppl-page-23.png)

*eFigure 2. Distribution of the differences in age and sex across RCT-database study pairs*

*Figure from Wang et al. (2023), [original source](https://doi.org/10.1001/jama.2023.4221). © its authors or publisher; not covered by this repository's licence.*

### eFigure 3 (panels A and B) (supplement, PDF p. 24)
![eFigure 3 (panels A and B)](../source-figures/wang-2023-rct-duplicate-32-trials/curated/efig-3-panels-a-and-b-suppl-page-24.png)

*eFigure 3 (panels A and B). Age differences between database studies and RCTs plotted against agreement metrics*

*Figure from Wang et al. (2023), [original source](https://doi.org/10.1001/jama.2023.4221). © its authors or publisher; not covered by this repository's licence.*

### eFigure 3 (panels C and D) (supplement, PDF p. 25)
![eFigure 3 (panels C and D)](../source-figures/wang-2023-rct-duplicate-32-trials/curated/efig-3-panels-c-and-d-suppl-page-25.png)

*eFigure 3 (panels C and D). Age differences between database studies and RCTs plotted against agreement metrics*

*Figure from Wang et al. (2023), [original source](https://doi.org/10.1001/jama.2023.4221). © its authors or publisher; not covered by this repository's licence.*

### eFigure 4 (panels A and B) (supplement, PDF p. 26)
![eFigure 4 (panels A and B)](../source-figures/wang-2023-rct-duplicate-32-trials/curated/efig-4-panels-a-and-b-suppl-page-26.png)

*eFigure 4 (panels A and B). Sex differences between database studies and RCTs plotted against agreement metrics*

*Figure from Wang et al. (2023), [original source](https://doi.org/10.1001/jama.2023.4221). © its authors or publisher; not covered by this repository's licence.*

### eFigure 4 (panels C and D) (supplement, PDF p. 27)
![eFigure 4 (panels C and D)](../source-figures/wang-2023-rct-duplicate-32-trials/curated/efig-4-panels-c-and-d-suppl-page-27.png)

*eFigure 4 (panels C and D). Sex differences between database studies and RCTs plotted against agreement metrics*

*Figure from Wang et al. (2023), [original source](https://doi.org/10.1001/jama.2023.4221). © its authors or publisher; not covered by this repository's licence.*

## Limitations

Author-stated limitations:

- They **assumed each single RCT was internally valid**, which is not guaranteed. The Discussion adds that differences in the research question, potential bias and random error can each contribute to disagreement, that "[s]imilar issues affect RCT-RCT pairs", and that "chance, mixed with other factors, may contribute to disagreement in RCT results" (p. 1383); the supplement speaks of "the limitation of RCT-DUPLICATE relying on a single RCT to establish a treatment effect size" (Supplement 1, p. 9).
- **Apparent agreement could be spurious** if the effects of multiple factors (chance, emulation differences, bias) **cancel each other out**.
- The 32 emulations may have **limited generalizability** due to the multistep selection process and feasibility requirements (highly selected, nonrepresentative).
- In practice, many highly controlled trials **cannot be emulated** with database studies, and many questions of interest may never have trials to calibrate against.
- Additional in-text caveats: imperfect outcome-measurement alignment; shorter on-treatment persistence in practice; lack of placebo in practice; substitution of all-cause for cardiovascular death; poor placebo-proxy comparators for 3 trials (studies 5-7) with expected residual socioeconomic confounding; run-in-phase responder selection (studies 26, 30); discontinuation-of-maintenance-therapy effects.

## Connections

- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) — the target-trial-emulation framework; this study runs 32 emulations.
- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) — the "emulate a target trial" concept underpinning the RCT-DUPLICATE premise.
- [src-pearce-2023-tte-gold-standard-observational-studies](src-pearce-2023-tte-gold-standard-observational-studies.md) — argues that TTE cannot be universally adopted as the gold standard for observational studies; this paper is the large empirical RWE-vs-RCT benchmarking complement.
- [src-dang-2023-causal-roadmap](src-dang-2023-causal-roadmap.md) and [src-nance-2024-roadmap-simulations](src-nance-2024-roadmap-simulations.md) — the Causal Roadmap for generating high-quality RWE; the link to RCT-DUPLICATE and its calibration against RCTs is this page's.
- [src-lipsitch-2010-negative-controls](src-lipsitch-2010-negative-controls.md) and [src-nunez-2025-detection-bias-negative-control-outcomes](src-nunez-2025-detection-bias-negative-control-outcomes.md) — negative/positive control outcomes (the paper cites Lipsitch 2010, ref 16; Arnold & Ercumen negative-control outcomes, ref 17; Desai et al. positive-and-negative controls in observational database studies, ref 18) used here as a proxy for expected net bias.
- **Disambiguation note**: this is **Shirley V. Wang** (pharmacoepidemiology, RCT-DUPLICATE) — distinct from the different first author of [src-wang-2019-minimal-dispersion-approximately-balancing-weights](src-wang-2019-minimal-dispersion-approximately-balancing-weights.md) (balancing-weights estimation with Zubizarreta).
- Referenced in prose (not ingested): Franklin & Schneeweiss et al. (earlier papers, refs 12-15); Hernán & Robins per-protocol analyses (ref 44) and Hernán & Hernández-Díaz beyond-the-ITT (ref 45); Dahabreh et al. transportability (ref 41).

## Common confusions

Per CLAUDE.md Disambiguation Dictionary (Tier 1 Q4):

- **ITT vs per-protocol (TTE)** — the database emulations used primarily **on-treatment analyses**, chosen "to mimic the high adherence typically observed in the RCT's analysis for the primary outcome" (Supplement 1, p. 4); an "intention-to-treat" analysis was prespecified as a sensitivity analysis, and database-specific and ITT database results are reported in eTable 4. The paper notes that in some cases emulation difficulties may have led the trial and its database study to "address different operational research questions" (p. 1379). The rest is the wiki's reading, not the paper's: an on-treatment analysis is an analysis procedure and does not by itself deliver a per-protocol effect, and wherever the benchmark trial's own estimate is **intention-to-treat**, the comparison may mix a difference in what is estimated with emulation and measurement differences.
- **Confounding vs selection bias** — divergence sources are not all confounding: **residual confounding** (e.g., expected with the placebo-proxy comparators in studies 5-7) is distinct from the **selection** of treatment responders by run-in phases (studies 26, 30) and from the emulation of in-hospital initiation (studies 9-11), where database follow-up began at the first dispensation after discharge and "only included patients who survived the index hospitalization" (p. 1381). Each can contribute to divergence.

## Quotes

> "Real-world evidence studies can reach similar conclusions as RCTs when design and measurements can be closely emulated, but this may be difficult to achieve." (p. 1376, Conclusions and Relevance)

> "There is no perfect emulation of an actual RCT's design with secondary clinical data." (p. 1379)

> "In post hoc analyses, results of database studies were closely concordant with those of RCTs when the trial's design and measurements could be closely emulated; however, database studies are not a substitute for RCTs." (p. 1383)

> "Emulation differences, chance, and residual confounding can contribute to divergence in results and are difficult to disentangle." (p. 1376, Conclusions and Relevance)

## Open Questions

- The **Abstract↔Results binary-agreement discrepancy** (statistical-significance vs standardized-difference percentages stated in swapped form, 72%/75% vs 75%/72%) persists in the April-9-2024-corrected PDF; the published correction gives 72% for statistical-significance agreement (see `## Results`).
- The per-trial agreement classifications (SA / SAP / EA / SD) in source Table 1 were not transcribed cell-by-cell here (dense-table extraction-displacement risk); the aggregate rates are reported. A future figure/table backfill could capture them from the source table image.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-21 — [hardening-sweep] (full-80 batch6, audit-only — status stays ai-verified): two beyond-cosmetic fidelity fixes against the source. (1) §Figures Figure 2 caption — reordered the per-trial column list to match the source Figure 2 header ("…Run-in window | Placebo control | In-hospital start | Dose titration | Discontinuation of maintenance therapy | Delayed effect | Close emulation"); "delayed effect" had been misplaced before "in-hospital start" rather than after "discontinuation of maintenance therapy" (figure-caption structural). (2) §Connections — completed the control-outcome citation set from "refs 16, 17" to "refs 16–18", adding Desai et al. 2017 (Med Care 55(3):244-251), which the source cites alongside Lipsitch 2010 (ref 16) and Arnold & Ercumen 2016 (ref 17) at the "16-18" call-out (citation completeness — a documented cross-verify blind spot). Both were surfaced by a blind audit subagent and independently re-verified against the source extract by the main agent. Beyond-cosmetic → appended to cross-verify-queue (stale-reverify). `last_updated` deliberately unchanged per the audit-only red-line.
- 2026-06-22 — [cross-verify] Stale-reverify GPT /cross-verify gate (verifier codex(gpt-5.5), 3 chunks, 2 rounds) re-verifying the 2026-06-21 hardening-sweep batch6 fixes. CONVERGED round 2. Round 1 surfaced 1 beyond-sweep fix (re-verified vs source page-footers): §Results binary-agreement-metrics locator `(p. 1379)` → `(p. 1380)` — the "75% met statistical-significance agreement (56% full, 19% partial), 66% … 72% …" sentence sits on p.1380 (the extract's page-1379 footer precedes it, the page-1380 footer follows; the Results section heading starts on p.1379 but this sentence runs onto p.1380). Round 2 0 confirmed (the "RCT's" curly-vs-straight apostrophe REFUTED). `last_updated` now bumped to 2026-06-22 — the audit-only red-line's deferral is resolved (the stale-reverify cycle is complete). Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch6.md` §8 (stale-reverify outcome). Stays ai-verified.

</details>


