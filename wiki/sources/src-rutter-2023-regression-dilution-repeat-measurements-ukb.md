---
title: "Exploring regression dilution bias using repeat measurements of 2858 variables in ≤49 000 UK Biobank participants"
type: source
tags:
  - regression-dilution
  - measurement-error
  - ICC
  - regression-calibration
  - UK-Biobank
  - attenuation
  - confounding
created: 2026-07-01
last_updated: 2026-12-27
status: cross-verified
sources:
  - rutter2023exploringregressiondilution
citation_key: rutter2023exploringregressiondilution
study_design: methods-paper
doi: 10.1093/ije/dyad082
audit_scope: facts-only
audited_on: 2026-07-01
audited_by: confirming-CI-audit-opus
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-07-01
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-07-01 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1093/ije/dyad082](https://doi.org/10.1093/ije/dyad082)

# Exploring regression dilution bias using repeat measurements of 2858 variables in ≤49 000 UK Biobank participants

## TL;DR
Rutter et al. (*International Journal of Epidemiology*, 2023) assess random measurement error, via intraclass correlation coefficients (ICCs), for 2858 continuous UK Biobank (UKB) variables that have repeat measurements and met the inclusion criteria, and demonstrate how to correct exposure–outcome (and confounder–outcome) associations for regression dilution bias (RDB) using two methods — ICC-based correction (error in the exposure only) and regression calibration (error in the exposure and confounders) — with red blood cell distribution width (RDW), C-reactive protein (CRP) and 25-hydroxyvitamin D [25(OH)D] versus all-cause mortality as illustrative examples. Random measurement error is "often non-negligible" and varies widely by variable category; the authors provide the summary statistics and adaptable code so other researchers can explore and correct for it.

## Background
Measurement error when estimating the association between two variables can be **random** (measurements fluctuate unpredictably around their true values) or **systematic** (measurements fluctuate predictably around their true values); the paper's focus is on random error. **Regression dilution bias (RDB)**, also called **attenuation by errors**, is defined as the attenuation *towards the null* of an estimate between any covariable (exposure, confounder or mediator) and an outcome, due to random measurement error in that covariable.

The authors note that epidemiological studies often remark that findings "might be underestimated because of RDB in an exposure" without considering random error in *confounders*, which may bias the main exposure–outcome estimate "in either direction" depending on the (unbiased) direction and size of the confounders' effects on exposure and outcome. Although some cohorts (the Avon Longitudinal Study of Parents and Children [ALSPAC]; UKB) invite a subset of participants back for repeat assessments expressly to enable this kind of correction, the authors "have only identified three papers in ALSPAC and four papers in UKB that have utilized repeat measures, in all cases to correct for RDB in exposure–outcome associations only" — so the data are "rarely used," and the resources, time and effort spent on collecting them "largely wasted." The aim is therefore to (i) assess random (and systematic) error for all continuous UKB variables with repeat measures, using ICCs and accuracy coefficients, and (ii) demonstrate via an illustrative example how to account for random error in both exposures and confounders using ICCs and regression calibration.

## Methods

**Data.** UKB is a large prospective cohort of >500 000 adults, target age range 40–69 years at recruitment (5.5% response of those invited); initial assessment 2006–2010. Around 20 000 participants were invited back for a repeat visit in 2012–13; additional repeated information was collected via online questionnaires (e.g. the 24-h diet survey) for ≤49 000 participants (~10%); imaging data collected from 2014 and repeated from 2019 (here, the first 4498 participants with repeat measures). Variables were excluded if they lacked repeat measures, were not feasible covariables in regression, were not continuous (or integer measures with >20 distinct values treatable as continuous), had >20% of participants sharing the same value, or had <100 participants with repeated measurements (see Figure 1).

**Assessing error in repeat measures.**
- **ICC** — computed for each variable as the level of agreement between the two sets of measurements. In this test–retest setting the authors use a **two-way mixed-effects model**; the ICC usually lies between 0 and 1, with higher ICC suggesting lower random measurement error.
- **Accuracy coefficient** — a measure of systematic bias computed using **Lin's method**; it reflects how close the line of best fit between the two repeat measures is to a 45° line through the origin. It is always >0 and ≤1; at values close to 1 systematic error is less likely (average difference between paired measurements close to 0).

**Correction for random measurement error** — two commonly used methods:
- **ICC method** (Frost & Thompson 2000) — can correct for RDB due to random error in the *exposure* only; it is *not possible* to account for random error in confounders with this method. The correction factor **λ̂ is the reciprocal of the ICC**; the uncorrected main estimate β̂ (e.g. difference in means, log odds, logit or log hazard) is multiplied by λ̂ to give the corrected estimate β̂*. The confidence interval for β̂* uses a formula (Frost & Thompson 2000) that takes account of the uncertainty in the correction factor; the covariance cov(β̂, 1/λ̂) is treated as ~0 because the repeated-measures sample is a small subset of the main sample (so the two parameters are treated as independent).
- **Regression calibration** (Keogh & White 2014) — can be used to correct for bias due to random error in the exposure *and* confounders together. It regresses the repeat measure of the exposure on the initial measure, including the same confounders as the main model (first-stage model), then uses the fitted/predicted exposure values in place of the observed values in the main model (second-stage model). To also correct confounders, a first-stage model is run for each error-prone covariable (adjusted for all others). Bootstrapping the whole process is recommended to obtain corrected confidence intervals.
- Both methods can give unbiased estimates for linear regression and approximately unbiased estimates for non-linear Cox proportional hazards and logistic regression.

**Illustrative example.** Associations of RDW, CRP and 25(OH)D with all-cause mortality (three exposures chosen for evidence of modest to strong random error and known links to chronic conditions/mortality). Cox proportional hazards models used date of baseline assessment and date of death or end of follow-up (**28 February 2021**); mortality via UKB linkage to UK death registries. Confounders (selected a priori as known/plausible determinants of exposure and mortality): sex, age, ethnicity, Townsend area-deprivation score, lifetime smoking pack-years, alcohol consumption and body mass index (BMI). Of the continuous confounders (age, area deprivation, smoking, BMI), only **smoking pack-years and BMI** were corrected for random error (age difference reflected true ageing; area deprivation had no repeat measure). Four result models were presented for each exposure: (i) no correction; (ii) exposure RDB corrected via ICC; (iii) exposure RDB corrected via regression calibration; (iv) exposure + two of the continuous confounders (BMI, smoking) corrected via regression calibration. Bootstrapping over the whole regression-calibration process used **10 000 replicates**. Analysis in **Stata version 16**; code at `github.com/MRCIEU/measurement_error_adjustment` (git tag v0.1).

## Identification
This is a measurement-error / bias-correction paper rather than a causal-identification paper; the authors even note the correction is relevant "whether the multivariable regression analysis is exploring causality or just association." The paper's own "Assumptions of correcting for random measurement error including RDB" subsection lists these:

1. There is some **true underlying or average value** of the exposure of interest that is measured with error, fluctuates regularly, or both. If instead a *specific* measurement at a particular time point is the target (rather than the underlying average), "then adjusting for RDB would not be appropriate."
2. The random error estimated from repeat measures is an **accurate estimate of the error**. If it is not, it may be **differential** with respect to the outcome (the estimated random error in the covariable is related to observed outcome values, "when by definition true random error would not be"). If this assumption does not hold, "the association could be biased in either direction and results of adjustment could be invalid."
3. **No other error/bias**: an implicit assumption that, for the corrected result to be an unbiased estimate, no other (e.g. binary or categorical) confounders are also subject to random measurement error and no other bias exists (residual confounding, selection bias, systematic measurement error); otherwise results "may still be biased in either direction", and adjusting when bias from another source runs opposite to the bias from random measurement error "may cause estimates to be further from the true value."
4. The **accuracy coefficient is used as a proxy** to identify possible systematic changes, under the assumption that non-random error would show up as a difference in the mean values of the two measurements — with the explicit caveat that "some systematic changes will not be identified this way" (e.g. offsetting increases and decreases in different groups can yield the same mean).

The authors recommend that where it is unclear whether the assumptions hold, "results adjusted for measurement error in covariables might be best considered as sensitivity analyses."

## Results

**Variable inventory and ICC distribution.** Of **8081** available UKB variables, correction factors could be provided for **2858** continuous variables with repeat measures, split into three groups: **529 baseline-visit** variables, **22 online diet by 24-h recall** variables and **2307 medical-imaging-visit** variables. Most excluded variables were due to not having a repeat measure (n = 3721) or not being continuously measured (n = 762) (Figure 1).
- Sample size across variables: **"from 109 to 49 121"** (Abstract) — note the Results text instead reports **"from 135 to 45 836"** (internal source discrepancy; both transcribed verbatim).
- Median (IQR) ICC by group: **baseline visit 0.64 (0.57, 0.83)** per the Abstract — the Results text gives the IQR as **(0.57, 0.82)** (minor internal discrepancy, both verbatim); **online diet by 24-h recall 0.35 (0.30, 0.40)** (lowest); **imaging 0.85 (0.73, 0.94)** (highest).
- Across all variables: **7%** had ICCs <0.50; **28%** between 0.50 and 0.74; **29%** between 0.75 and 0.89; **36%** ≥0.90.
- Highest ICCs were in anthropometric, medical-history and dual-energy X-ray absorptiometry (DXA) scan variables; lowest in 24-h-recall dietary measures and heart magnetic resonance imaging (MRI) (Figure 2). Most variables had accuracy coefficients >0.95 (Figure 3), indicating generally low systematic error, though the amount differed by category.
- Median time between repeat measures: baseline measurements varied between **34 and 56 months**; all online diet by 24-h recall variables had a median of **4 months**; all imaging-visit variables one of **27 months**. (In discussion the across-category range is given as "from a median of 4 to 53 months", although Figures 2 and 3 print a median of 55 months for infectious disease (ID) antigens; the medical-history category median was 53 months; heart and brain MRI both 27 months.)

**Illustrative example — random and systematic error (Table 1).** Values are: UKB field number | variable | sample size | accuracy coefficient | ICC (95% CI) | correction factor λ̂ | Var(λ̂) | Var(1/λ̂).
- **30070 Red blood cell distribution width** — 18 379 | 1.00 | **0.52 (0.51, 0.53)** | **1.9356** | 0.000410 | 0.000029
- **30710 C-reactive protein** — 16 549 | 1.00 | **0.29 (0.27, 0.30)** | **3.4987** | 0.007635 | 0.000051
- **30890 25 hydroxyvitamin D** — 15 435 | 0.99 | **0.55 (0.54, 0.56)** | **1.8091** | 0.000335 | 0.000031
- **21001 Body mass index** — 20 257 | 1.00 | **0.93 (0.92, 0.93)** | **1.0794** | 0.000001 | 0.000001
- **20161 Pack-years of smoking** — 4744 | 1.00 | **0.85 (0.84, 0.86)** | **1.1745** | 0.000030 | 0.000016

By the paper, the ICC suggested "moderate random error" for RDW, "substantial random error" for CRP and "moderate random error" for 25(OH)D; "[l]ittle random error was found for BMI" and pack-years of smoking. "The accuracy coefficients for all five were ≥0.99 indicating little systematic error".

**Follow-up and mortality.** Across the three exposures there were between **3.57 and 3.81 million person-years** of follow-up, an average of **11.8 years per participant**. For RDW there were **23 509 deaths**, an all-cause mortality rate of **6.17 per 1000 person-years (95% CI 6.09, 6.24)**; comparative rates were **6.16 (6.08, 6.24)** for CRP and **6.14 (6.06, 6.22)** for 25(OH)D.

**Illustrative example — Cox proportional hazard results (Table 2).** In confounder-adjusted analyses, higher RDW and higher CRP were *associated with* higher risk of all-cause mortality, and higher 25(OH)D concentration was *associated with* lower risk. Effect scales: RDW per 1% increase (N = 324 467); CRP per 1-mg/L increase (N = 317 917); 25(OH)D per 1-nmol/L increase (N = 303 858). Hazard ratios (95% CI):

| Model | RDW (per 1%) | CRP (per 1-mg/L) | 25(OH)D (per 1-nmol/L) |
|---|---|---|---|
| (i) Uncorrected Cox PH | 1.203 (1.194, 1.212) | 1.029 (1.028, 1.031) | 0.993 (0.992, 0.994) |
| (ii) Corrected exposure — ICC | 1.430 (1.407, 1.453) | 1.107 (1.099, 1.116) | 0.988 (0.986, 0.989) |
| (iii) Corrected exposure — regression calibration | 1.482 (1.398, 1.567)ᵃ | 1.119 (1.095, 1.143)ᵃ | 0.988 (0.987, 0.990)ᵃ |
| (iv) Corrected exposure + BMI & smoking (confounders) — regression calibration | 1.480 (1.394, 1.565)ᵃ | 1.118 (1.095, 1.142)ᵃ | 0.989 (0.987, 0.990)ᵃ |

ᵃ Bootstrapped 95% CIs with 10 000 replications.

When corrected for random error in the *main exposure* (either ICC or regression calibration), all associations "moved further from the null." With further correction for random error in the smoking and BMI *confounders* there was "little further change" — attributed to those key confounders having high ICCs in this particular example (an outcome the authors caution "might not be the case" with different confounders, populations or measurement approaches).

## Figures

### Figure 1 (p. 1547)
![Figure 1](../source-figures/rutter-2023-regression-dilution-repeat-measurements-ukb/curated/fig-01-page-3.png)

*Figure 1. Data flow chart*

*Figure from Rutter et al. (2023), [original source](https://doi.org/10.1093/ije/dyad082). Reproduced under CC BY 4.0.*

<!-- Figure 1 "Data flow chart" is present (variable-exclusion cascade: UKB showcase 8,081 → with repeated measures 4,360 [only single measure 3,721] → classed as Data 4,293 [non-data 67] → primary/derived 3,822 [auxiliary/support 471] → continuous/integer 3,060 [categorical/compound/date/time/text 762] → three branches: baseline 685→651→603→559→529, online 25→25→24→23→22, imaging 2350→2344→2335→2329→2307 → total final variables 2,858). The flow numbers are transcribed into ## Results / ## Methods above. -->
### Figure 2 (p. 1550)
![Figure 2](../source-figures/rutter-2023-regression-dilution-repeat-measurements-ukb/curated/fig-02-page-6.png)

*Figure 2. Box and whisker plot of intraclass correlation coefficients measuring overall agreement between repeated measurements by variable category.*

*Figure from Rutter et al. (2023), [original source](https://doi.org/10.1093/ije/dyad082). Reproduced under CC BY 4.0.*

<!-- Figure 2 "Box and whisker plot of intraclass correlation coefficients ... by variable category" (median time between measures shown in brackets per category). -->
### Figure 3 (p. 1551)
![Figure 3](../source-figures/rutter-2023-regression-dilution-repeat-measurements-ukb/curated/fig-03-page-7.png)

*Figure 3. Box and whisker plot of accuracy coefficients measuring systematic difference between repeated measurements by variable category.*

*Figure from Rutter et al. (2023), [original source](https://doi.org/10.1093/ije/dyad082). Reproduced under CC BY 4.0.*

<!-- Figure 3 "Box and whisker plot of accuracy coefficients ... by variable category." -->
### Figure 4 (p. 1552)
![Figure 4](../source-figures/rutter-2023-regression-dilution-repeat-measurements-ukb/curated/fig-04-page-8.png)

*Figure 4. Intraclass correlation and accuracy coefficients for variables in anthropometry, diet by 24-h recall and heart magnetic resonance imaging.*

*Figure from Rutter et al. (2023), [original source](https://doi.org/10.1093/ije/dyad082). Reproduced under CC BY 4.0.*

<!-- Figure 4 "Intraclass correlation and accuracy coefficients for variables in anthropometry, diet by 24-h recall and heart magnetic resonance imaging" (per-variable ICC and accuracy with 95% CI). -->

## Limitations
The authors' "Study strengths and limitations" section states:
- **Strength** — the large sample size and breadth of variables in UKB, allowing exploration of how random error varies across categories; because UKB is widely used, the paper has "the potential ... to help increase the number of studies correcting for random error in exposures and confounders".
- **Limitation 1** — the length of time between repeat measurements in UKB, "which was greatest and most variable for the baseline assessment repeats (median 53 months)", with shorter, more consistent gaps for online-diet and imaging variables; with longer periods, differences "may be more likely to reflect true systematic differences" rather than random error.
- **Limitation 2** — random misclassification in *categorical* covariables can cause bias, "but current methods for dealing with bias due to random measurement error cannot address this (unless there are a large number of ordinal categories that can be treated as continuous)."

Related caveat (from the assumptions subsection): where it is unclear whether the correction's assumptions are met, measurement-error-adjusted results "might be best considered as sensitivity analyses"; and, from the conclusions, where repeat measures are unavailable in a study, it may be possible to use a correction factor from another study (such as those provided here) for exposure–outcome RDB correction only (not confounder error), assuming the variable was measured the same way in both studies.

## Connections
- [src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams](src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams.md) — regression dilution bias is a form of measurement/information bias; What If Ch9 gives the structural (DAG-based) framework for measurement bias generally, including the differential/non-differential distinction. Rutter et al. focus specifically on *non-differential random* measurement error (which attenuates towards the null when it is in the exposure, and can bias the exposure–outcome estimate in either direction when it is in a confounder) and on how to *correct* for it.
- [src-hernan-2020-what-if-ch10-random-variability](src-hernan-2020-what-if-ch10-random-variability.md) — related but a **distinct sense of "random"**: What If Ch10 concerns statistical *sampling* variability (the estimation problem), whereas Rutter's "random measurement error" is noise in the *measured value* of a covariable. The link is that Rutter's confidence intervals still quantify sampling variability (e.g. the uncertainty in the correction factor). [FLAG: cross-topic link — kept for the disambiguation, not because the two "random"s are the same.]
- [src-hutcheon-2010-random-measurement-error-regression-dilution](src-hutcheon-2010-random-measurement-error-regression-dilution.md) — Rutter et al.'s reference 2 (Hutcheon, Chiolero & Hanley, "Random measurement error and regression dilution bias", BMJ 2010), on the same phenomenon.

## Common confusions
- **Confounding vs Selection bias** (Disambiguation Dictionary) — regression dilution bias is a **measurement/information bias**, mechanistically distinct from both confounding (a shared cause opening a backdoor path) and selection bias (conditioning on a shared effect / collider): it arises from random error in the *measured value* of a covariable, not from the causal structure linking variables. Rutter et al. keep these separate, listing "residual confounding, selection bias, systematic measurement error" as *other* biases that random-error correction does not address (and which, if present, can leave an estimate "biased in either direction"). The paper also sharpens a within-topic asymmetry that is easily conflated: random error in the **exposure** biases the exposure–outcome association *towards the null* (classic regression dilution), whereas random error in a **confounder** can bias the exposure–outcome estimate in *either* direction — so "correcting for measurement error" is not a single, uniform, always-de-attenuating adjustment.

## Quotes
> "Regression dilution bias (RDB), also known as attenuation by errors, refers to attenuation of an estimate between any covariable (i.e. exposure, confounder or mediator) and an outcome towards the null due to random measurement error in that covariable." (p. 1546)

> "Random measurement error in the exposure and confounders can bias the association between exposure and outcome towards or away from the null." (p. 1546)

> "Adjusting for RDB in the exposure only will never result in a weaker association being found. However, if there is also random error in the confounders then the estimates could be biased in either direction." (p. 1554)

> "Random measurement error varies widely and is often non-negligible." (p. 1545)

## Open Questions
- The correction assumes the estimand is the effect of the *underlying/average* value of the exposure; for a 24-h-recall dietary measure a person's true daily intake may genuinely vary day to day (so a single day's report can be "accurate"). How should analysts decide, per variable, whether RDB correction targets the right estimand?
- The illustrative example found confounder correction changed little because BMI and smoking had high ICCs. In what settings (which confounders / populations / measurement methods) does confounder measurement-error correction materially change exposure–outcome estimates, and how should one screen for those cases?
- The paper corrects only continuously-measured error-prone covariables; random *misclassification* of categorical confounders is left unaddressed by current methods. What is the practical impact of this residual, uncorrected bias?

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

<!--
Tier 1 light review (2026-07-01):
Q1 source-grounding: yes — every claim traces to Rutter et al. 2023 (IJE 52(5):1545–1556); no external sources introduced beyond the paper's own cited method references (Frost & Thompson 2000, Keogh & White 2014, Lin's method) which the paper itself names.
Q2 out-of-source (no LLM filler): yes — method descriptions (two-way mixed-effects ICC, Lin accuracy coefficient, ICC-reciprocal correction factor, two-stage regression calibration) are the paper's own; the CI formula was described generically rather than transcribed (the text-layer rendering of the Frost 2000 formula was garbled — deliberately not reproduced to avoid fabricating a formula).
Q3 term-drift vs Disambiguation Dictionary: yes — regression dilution bias / measurement (information) bias / confounding / selection bias used consistently with the dictionary; the exposure-error-vs-confounder-error asymmetry preserved as the paper states it.
Q4 common-confusions cited: yes — Confounding vs Selection bias row, situating RDB as a distinct measurement-bias mechanism.
Q5 quantitative fidelity: yes — Table 1 and Table 2 values, person-years/deaths/rates, and Figure 1 flow counts transcribed verbatim from the rendered page images (pg-09 = journal p.1553 for tables; pg-03 = p.1547 for Figure 1) because the -layout text extract displaced/garbled the table columns. Two genuine INTERNAL SOURCE discrepancies preserved verbatim and flagged: (a) sample-size range "109 to 49 121" (Abstract) vs "135 to 45 836" (Results); (b) baseline-visit ICC IQR "(0.57, 0.83)" (Abstract) vs "(0.57, 0.82)" (Results). Not "fixed" — both faithfully recorded.
Q6 negation/qualification fidelity: yes — "will never result in a weaker association," "could be biased in either direction," "did not substantially change ... [in] our illustrative examples," "might not be the case in other studies," "cannot address this (unless ...)," "≥0.99," "best considered as sensitivity analyses" preserved with original force.
Q7 causal vs associational language: yes — exposures reported as "associated with" higher/lower risk (associational, not upgraded to causal); the paper's own MR-derived "causal effect of higher CRP on schizophrenia, though not cardiovascular disease" not overstated; the "exploring causality or just association" framing preserved.
Q8 cross-page conflict with a canonical page: no — no canonical page contradicted; What If ch9 (measurement bias) and ch10 (random variability) are consistent framing sources.
8/8 pass, 0 blocking; 3 flags recorded (2 internal-discrepancy transcriptions + 1 cross-topic link caveat).

Five-question mantra (frontmatter classification + attribution gate):
- study_design = methods-paper: mantra-triggered. candidates = methods-paper / observational / commentary. The journal categorises it as an "Original article" in the "Methods" section; its PURPOSE is methodological (assess + correct random measurement error, providing ICCs + code as a reusable resource), with an illustrative example built on observational UKB cohort data. Classified methods-paper (primary intent methodological). Defensible alternative = observational (the illustrative Cox analysis is an observational cohort analysis); noted. Confidence: medium-high.
- paradigm: OMITTED. RECOMMENDED (not REQUIRED) for methods-paper post-MVI. The paper is a measurement-error / regression-calibration paper and does not engage the Rubin/Pearl/Robins causal-inference paradigm machinery (no potential-outcome or DAG-identification framing of its own). Per the mantra (no clean single answer) + Convention 2 (omit uncertain RECOMMENDED fields), omitted rather than forced.
- estimand: OMITTED. The paper reports hazard ratios as exposure–outcome associations and explicitly notes analysis may be "exploring causality or just association"; it makes no ATE/ATT/LATE-type causal estimand claim. Omitted.
- figures_manifest: OMITTED — figure image extraction deferred to the figure-backfill phase (Convention 11); no manifest yet, MVI/backfill-acceptable per schema-layer-2.
- No author/school attribution or negative-assertion claim requiring hedging beyond the above; method-reference attributions (Frost & Thompson 2000; Keogh & White 2014; Lin 1989) are the paper's own citations.
-->
