---
title: "Perinatal Outcomes Associated With Metformin Use During Pregnancy in Women With Pregestational Type 2 Diabetes Mellitus"
type: source
tags:
  - TTE
  - target-trial-emulation
  - ITT
  - RR
  - pharmacoepidemiology
  - pregnancy
  - metformin
  - type-2-diabetes
  - observational
  - claims-data
  - confounding-by-severity
  - selection-bias
  - SGA
created: 2026-07-01
last_updated: 2026-12-28
status: cross-verified
sources:
  - yland2024perinataloutcomesassociated
citation_key: yland2024perinataloutcomesassociated
study_design: TTE
doi: 10.2337/dc23-2056
estimand: ITT
audit_scope: facts-only
audited_on: 2026-07-01
audited_by: confirming-CI-audit-opus
cross_model_verified_by: codex(GPT-6)
cross_model_verified_on: 2026-11-18
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-11-18 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-28, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.2337/dc23-2056](https://doi.org/10.2337/dc23-2056)

# Perinatal Outcomes Associated With Metformin Use During Pregnancy in Women With Pregestational Type 2 Diabetes Mellitus

## TL;DR
An observational target trial emulation, using two U.S. health-care claims databases (2000–2020), of continuing versus discontinuing metformin during pregnancy among women with pregestational type 2 diabetes who used metformin plus insulin at conception. Continuing metformin was **not associated** with increased risk of the primary neonatal composite adverse outcome (pooled adjusted RR 0.92; 95% CI 0.81, 1.03), and results were largely consistent with the MiTy randomized trial; a possible increased risk of small-for-gestational-age (SGA) infants was seen among continuers in the commercially insured cohort only (adjusted RR 1.99; 95% CI 1.10, 3.62).

## Background
Pregestational diabetes mellitus is one of the most common conditions affecting pregnancy in the U.S., and hyperglycemia during pregnancy is associated with adverse outcomes including congenital malformations, macrosomia, cesarean delivery, and neonatal hypoglycemia. The American College of Obstetrics and Gynecology recommends treatment during pregnancy primarily with insulin, which does not cross the placental barrier and is considered safe and effective; this recommendation is supported by the relative paucity of evidence on the safety and efficacy of noninsulin agents for type 2 diabetes during pregnancy. Insulin has disadvantages (daily injections, weight gain, hypoglycemia risk, dosing complexity), so whether dual therapy with metformin and insulin could safely help manage diabetes with lower insulin doses "should be explored."

Two randomized trials had evaluated metformin during pregnancy for pregestational type 2 diabetes: Metformin in Women With Type 2 Diabetes in Pregnancy (MiTy) and Medical Optimization of Management of Overt Type 2 Diabetes in Pregnancy (MOMPOD). MiTy enrolled 502 women using insulin at random assignment (6–22 weeks' gestation), randomizing to add metformin or placebo; it reported no difference in a composite of perinatal events. MOMPOD enrolled 831 women with a singleton pregnancy between 10 and 22 weeks' gestation with preexisting type 2 diabetes requiring treatment with insulin or an oral agent. The authors note that the safety of metformin during pregnancy had not been evaluated in a real-world setting, and no study had assessed the effects of metformin **continuation** in individuals receiving both insulin and metformin at pregnancy recognition — patients who, in routine care, are often counseled to discontinue metformin during pregnancy.

## Methods
The authors "designed this study using a target trial framework," emulating a modified version of the MiTy trial. Data came from the Medicaid Analytic eXtract/Transformed Medicaid Statistical Information System Analytic Files (MAX/TAF; 2000–2018; publicly insured) and the MarketScan Research Database (2003–2020; commercially insured). All analyses used SAS version 9.4. Validated algorithms identified pregnancies, estimated gestational age, and linked mother–infant pairs; only livebirths were included.

**Target trial emulation — Hernán-Robins 7 components** (component structure follows the emulation column of Supplementary Table A1; operational details are from the main text and the supplement):

- **Eligibility criteria** — Age 18–45 years; still pregnant by the start of the second trimester; pregestational type 2 diabetes (validated algorithm using claims from LMP −180 through LMP +90 days); ≥1 dispensing each of both metformin and insulin during the 180 days before the last menstrual period (LMP); continuous maternal insurance enrollment with prescription benefits from LMP −180 through delivery +30 days; pregnancy linked to a liveborn infant. Requiring **both** metformin and insulin at baseline controls confounding by indication via restriction (a more homogeneous, more severe diabetes population). Exclusions: contraindications to metformin — significant gastrointestinal problems (Crohn disease, granulomatous enteritis, or ulcerative enterocolitis), metabolic acidosis, congestive heart failure, and excessive alcohol intake (ascertained during the 180 days before LMP).
- **Treatment strategies** — Metformin continuation versus discontinuation during the second trimester, operationalized over the treatment (assignment) window LMP +90 to LMP +150 days: (1) *continuing* = ≥1 insulin dispensing and ≥1 metformin dispensing during LMP +90 to LMP +150 and no other glucose-lowering treatments; (2) *discontinuing* = ≥1 insulin dispensing and no metformin dispensings during LMP +90 to LMP +150 and no other glucose-lowering treatments. Any glucose-lowering medications were allowed during the first trimester (typically a transitional period for treatment adjustment).
- **Assignment procedure** — No randomization. Patients were assigned to the strategy compatible with their observed treatment dispensations; the authors "assumed that treatment was random within levels of the measured covariates." Covariates were ascertained during LMP −180 through LMP +60 days (a 30-day gap before the treatment window to reduce conditioning on an intermediate).
- **Follow-up period** — Patients were observed for outcomes from LMP +150 (the end of the treatment assignment window) until delivery +30 days. Loss to follow-up because of disenrollment or lack of infant linkage was assumed noninformative; a similar assumption was made for stillbirths based on MiTy results.
- **Outcome** — Primary: a composite of perinatal events defined as occurrence of one or more of preterm birth, birth injury, respiratory distress, neonatal hypoglycemia, or NICU admission (for any duration). Secondary outcomes: individual components of the primary outcome, gestational hypertension, preeclampsia, maternal hypoglycemia, cesarean delivery, infants large for gestational age (LGA), infants small for gestational age (SGA), infant sepsis, and hyperbilirubinemia.
- **Causal contrast (estimand)** — The "[o]bservational analog of the intention to treat effect" (Supplementary Table A1). The corresponding target trial's causal contrasts were the intention-to-treat effect and the per-protocol effect, but the emulation targeted the ITT analog.
- **Analysis plan** — For each covariate, standardized differences between continuers and discontinuers were computed (absolute standardized difference <10% considered balanced). Poisson regression models with a log link estimated the risk ratio (RR) and 95% CI for each outcome, adjusting for the potential confounders that were unbalanced (standardized difference ≥10%). Analyses were conducted separately in the publicly and commercially insured cohorts; heterogeneity across cohorts was tested with a χ² test of homogeneity, and where there was no evidence of heterogeneity (P > 0.05) the RRs were pooled via fixed-effects meta-analysis. Adjusted covariates — publicly insured cohort: age, race/ethnicity, obesity, thyroid disease, anxiety, bipolar disorder, diabetic neuropathy, and baseline hyperglycemia; commercially insured cohort: age, geographic region, chronic hypertension, obesity, polycystic ovarian syndrome, diabetic neuropathy, and baseline hyperglycemia.

**Sensitivity analyses** — Two addressed exposure misclassification: (1) comparing patients who continued versus discontinued metformin during LMP +90 to LMP +150, regardless of insulin dispensings during the treatment window (assuming pre-pregnancy insulin users continued throughout); (2) lengthening the treatment window from 60 to 90 days (LMP +90 to LMP +180). Two addressed residual confounding: (a) a severity check comparing maternal hyperglycemia risk across treatment groups; (b) a quantitative bias analysis (QBA) estimating the RR that would have been observed with complete adjustment for confounding by obesity and by baseline hyperglycemia.

The authors focused their interpretation on the magnitude and precision of effect estimates and consistency across cohorts and analyses, "rather than dichotomizing P values into significant and not significant."

## Identification
The emulation identifies the observational analog of the ITT effect under the target-trial-emulation assumptions:

- **Conditional exchangeability** — Treatment strategy assumed random within levels of the measured baseline covariates (i.e., no unmeasured confounding conditional on the adjustment set). The design further mitigates **confounding by severity/indication** by restricting to a homogeneous dual-therapy population and adjusting for claims-based markers of baseline hyperglycemia and diabetes complications.
- **Positivity** (wiki addition; not stated in the paper or its supplement) — Both strategies (continue / discontinue) are assumed to be represented within covariate strata.
- **Consistency / well-defined interventions** (wiki addition; not stated in the paper or its supplement) — Treatment strategies operationalized precisely from dispensing patterns over a fixed window (a claims analog of trial assignment).
- **No/negligible interference (SUTVA)** (wiki addition; not stated in the paper or its supplement).
- **Non-informative censoring** — Loss to follow-up (disenrollment, no infant linkage) and stillbirth assumed noninformative.
- **Livebirth restriction as a potential selection (collider) bias** — Restricting to liveborn infants could open a backdoor path from exposure to outcome through fetal death (a collider) and a common cause of fetal death and the outcome; the authors argue the bias is "quite small," as few pregnancy losses occur after 150 (or even 90) gestational days and MiTy reported no effect of metformin on pregnancy loss.

## Results

**Study population.** Of 2,983 eligible patients, 72% discontinued use of metformin during pregnancy (Conclusions state "[a]pproximately 70%"). The average age at conception was 32 years, and the prevalence of several comorbidities was higher among continuers. In the publicly insured cohort (MAX/TAF), 2,255 eligible patients were included: 597 (26.5%) continuers (mean age 31.7 years) and 1,658 (73.5%) discontinuers (mean age 30.5 years); the proportion with baseline hyperglycemia claims was higher among continuers than discontinuers (31% vs. 17%). In the commercially insured cohort (MarketScan), 728 eligible patients were included: 241 (33.1%) continuers and 487 (66.9%) discontinuers (mean age 34 years in both groups). Across cohorts there were 838 continuers and 2,145 discontinuers.

**Table 1 — Baseline characteristics by treatment strategy, publicly insured cohort (MAX/TAF, 2000–2018).** Data are percentages unless otherwise indicated; standardized difference compares continuers vs. discontinuers. ‡ = cells based on <11 events not presented (CMS data suppression policy).

| Characteristic | Overall | Continue | Discontinue | Std. difference |
|---|---|---|---|---|
| N | 2,255 | 597 | 1,658 | — |
| Mean age (SD), years | 30.8 (5.5) | 31.7 (5.4) | 30.5 (5.4) | 0.22 |
| Race/ethnicity — Non-Hispanic White | 27.1 | 32.8 | 25.1 | 0.17 |
| Race/ethnicity — Non-Hispanic Black | 31.9 | 24.3 | 34.6 | −0.23 |
| Race/ethnicity — Non-Hispanic Asian | 3.2 | 3.5 | 3.1 | 0.02 |
| Race/ethnicity — Hispanic | 30.4 | 30.5 | 30.4 | 0.00 |
| Race/ethnicity — Other | 7.3 | 8.9 | 6.8 | 0.08 |
| Region — Northeast | 16.2 | 13.9 | 17.0 | −0.09 |
| Region — South | 25.1 | 24.1 | 25.5 | −0.03 |
| Region — West | 30.1 | 33.2 | 29.0 | 0.09 |
| Region — Midwest | 28.6 | 28.8 | 28.5 | 0.01 |
| Chronic hypertension | 34.1 | 35.9 | 33.4 | 0.05 |
| Kidney disease | 4.2 | 3.5 | 4.5 | −0.05 |
| Asthma | 7.6 | 7.0 | 7.8 | −0.03 |
| Hyperlipidemia | 24.0 | 23.8 | 24.0 | 0.00 |
| Obesity | 26.4 | 31.3 | 24.7 | 0.15 |
| Polycystic ovarian syndrome | 1.5 | ‡ | 1.7 | ‡ |
| Thyroid disease | 8.9 | 10.9 | 8.1 | 0.10 |
| Depression | 14.4 | 14.6 | 14.4 | 0.01 |
| Anxiety | 10.0 | 12.2 | 9.2 | 0.10 |
| Bipolar disorder | 4.2 | 5.7 | 3.6 | 0.10 |
| Complications of diabetes — Nephropathy | 3.4 | 2.4 | 3.7 | −0.08 |
| Complications of diabetes — Retinopathy | 3.8 | 4.0 | 3.7 | 0.02 |
| Complications of diabetes — Other ophthalmic complications | 2.4 | 2.5 | 2.4 | 0.01 |
| Complications of diabetes — Neuropathy | 7.7 | 10.1 | 6.9 | 0.11 |
| Complications of diabetes — Foot ulcer/neuropathic joint | 0.7 | ‡ | ‡ | ‡ |
| Complications of diabetes — Hypoglycemia | 1.8 | 1.7 | 1.9 | −0.02 |
| Complications of diabetes — Hyperglycemia | 20.8 | 30.8 | 17.2 | 0.32 |

**Table 2 — Baseline characteristics by treatment strategy, commercially insured cohort (MarketScan, 2003–2020).** Data are percentages unless otherwise indicated; standardized difference compares continuers vs. discontinuers.

| Characteristic | Overall | Continue | Discontinue | Std. difference |
|---|---|---|---|---|
| N | 728 | 241 | 487 | — |
| Mean age (SD), years | 34.0 (4.4) | 34.4 (4.2) | 33.8 (4.5) | 0.14 |
| Region — Northeast | 16.8 | 13.3 | 18.5 | −0.14 |
| Region — South | 44.1 | 43.6 | 44.4 | −0.02 |
| Region — West | 15.4 | 15.8 | 15.2 | 0.02 |
| Region — Midwest | 21.3 | 22.4 | 20.7 | 0.04 |
| Region — Unknown | 2.5 | 5.0 | 1.2 | 0.22 |
| Chronic hypertension | 37.1 | 42.7 | 34.3 | 0.17 |
| Kidney disease | 5.6 | 6.2 | 5.3 | 0.04 |
| Asthma | 4.3 | 3.7 | 4.5 | −0.04 |
| Hyperlipidemia | 32 | 32.8 | 31.6 | 0.03 |
| Obesity | 25.1 | 31.5 | 22.0 | 0.22 |
| Polycystic ovarian syndrome | 7.3 | 10.4 | 5.8 | 0.17 |
| Thyroid disease | 20.6 | 22.0 | 19.9 | 0.05 |
| Depression | 9.5 | 11.2 | 8.6 | 0.09 |
| Anxiety | 7.4 | 7.9 | 7.2 | 0.03 |
| Bipolar disorder | 0.8 | 1.2 | 0.6 | 0.06 |
| Complications of diabetes — Nephropathy | 4.8 | 5.0 | 4.7 | 0.01 |
| Complications of diabetes — Retinopathy | 4.7 | 5.0 | 4.5 | 0.02 |
| Complications of diabetes — Other ophthalmic complications | 2.3 | 2.1 | 2.5 | −0.03 |
| Complications of diabetes — Neuropathy | 2.9 | 1.7 | 3.5 | −0.11 |
| Complications of diabetes — Foot ulcer/neuropathic joint | 0.1 | 0.0 | 0.2 | −0.06 |
| Complications of diabetes — Hypoglycemia | 1.4 | 1.7 | 1.2 | 0.04 |
| Complications of diabetes — Hyperglycemia | 19.5 | 23.2 | 17.7 | 0.14 |

**Table 3 — Relative risks of perinatal outcomes comparing metformin continuation with discontinuation.** Data are n (%) unless otherwise indicated. For all outcomes except SGA, results were pooled across cohorts using a fixed-effects meta-analytic approach; there was evidence of heterogeneity for SGA, so it is presented by cohort (not pooled), with denominators shown in the SGA rows. Composite outcome = preterm birth, birth injury, respiratory distress, neonatal hypoglycemia, and NICU admission.

| Outcome | Continue (n = 838) | Discontinue (n = 2,145) | Unadjusted RR (95% CI) | Adjusted RR (95% CI) |
|---|---|---|---|---|
| Composite pregnancy outcome | 383 (45.7) | 1,022 (47.6) | 0.98 (0.78, 1.23) | 0.92 (0.81, 1.03) |
| — Preterm birth | 239 (28.5) | 662 (30.9) | 0.93 (0.80, 1.08) | 0.87 (0.75, 1.01) |
| — Birth injury | 36 (4.3) | 79 (3.7) | 1.18 (0.79, 1.77) | 1.15 (0.76, 1.74) |
| — Respiratory distress | 109 (13.0) | 283 (13.2) | 0.99 (0.80, 1.24) | 0.93 (0.74, 1.17) |
| — Neonatal hypoglycemia | 89 (10.6) | 183 (8.5) | 1.24 (0.96, 1.60) | 1.14 (0.87, 1.48) |
| — NICU admission | 228 (27.2) | 589 (27.5) | 0.99 (0.85, 1.15) | 0.92 (0.79, 1.08) |
| LGA | 115 (13.7) | 332 (15.5) | 0.88 (0.71, 1.09) | 0.86 (0.69, 1.07) |
| Sepsis | 44 (5.3) | 138 (6.4) | 0.82 (0.59, 1.16) | 0.84 (0.59, 1.18) |
| Hyperbilirubinemia | 333 (39.7) | 858 (40.0) | 0.98 (0.86, 1.11) | 0.94 (0.83, 1.07) |
| Gestational hypertension | 189 (22.6) | 368 (17.2) | 1.29 (1.08, 1.54) | 1.18 (0.98, 1.41) |
| Preeclampsia | 243 (29.0) | 558 (26.0) | 1.12 (0.96, 1.30) | 1.05 (0.90, 1.23) |
| Cesarean delivery | 577 (68.9) | 1,452 (67.7) | 1.00 (0.91, 1.11) | 0.98 (0.89, 1.09) |
| Maternal hypoglycemia | 58 (6.9) | 95 (4.4) | 1.55 (1.12, 2.14) | 1.28 (0.91, 1.79) |
| SGA — Publicly insured cohort | 20/597 (3.4) | 66/1,658 (4.0) | 0.84 (0.51, 1.39) | 0.80 (0.48, 1.33) |
| SGA — Commercially insured cohort | 24/241 (10.0) | 22/487 (4.5) | 2.20 (1.24, 3.93) | 1.99 (1.10, 3.62) |

**Primary composite outcome.** The risk was 45.7% in continuers and 47.6% in discontinuers; the pooled adjusted RR was 0.92 (95% CI 0.81, 1.03), unadjusted RR 0.98 (95% CI 0.78, 1.23). There was no evidence of heterogeneity in relative risk across cohorts for all outcomes except SGA.

**Birth injury (cohort-specific).** There was an increased risk of birth injury among continuers in the commercially insured cohort (RR 2.00; 95% CI 0.94, 4.30), based on only 14 events in the continuer group (5.8%) and 14 events in the discontinuer group (2.9%).

**SGA (heterogeneous).** In the publicly insured cohort, SGA risk was 3.4% in continuers and 4.0% in discontinuers (adjusted RR 0.80; 95% CI 0.48, 1.33); in the commercially insured cohort, SGA risk was 10.0% in continuers and 4.5% in discontinuers (adjusted RR 1.99; 95% CI 1.10, 3.62). The pooled SGA estimate, reported in the Discussion rather than the Results because of heterogeneity across cohorts, was RR 1.17 (95% CI 0.80, 1.73).

**Supplementary Table B1 — cohort-specific results (primary analysis).** Continue metformin vs. discontinue metformin; n (%), with unadjusted and adjusted RR (95% CI).

*Publicly insured (MAX/TAF, 2000–2018): continue n = 597, discontinue n = 1,658.*

| Outcome | Continue | Discontinue | Unadjusted RR | Adjusted RR |
|---|---|---|---|---|
| Composite pregnancy outcome | 277 (46.4%) | 803 (48.4%) | 0.96 (0.84, 1.10) | 0.92 (0.80, 1.05) |
| Preterm birth | 173 (29.0%) | 533 (32.2%) | 0.90 (0.76, 1.07) | 0.84 (0.71, 1.01) |
| Birth injury | 22 (3.7%) | 65 (3.9%) | 0.94 (0.58, 1.52) | 0.91 (0.56, 1.49) |
| Respiratory distress | 82 (13.7%) | 222 (13.4%) | 1.03 (0.80, 1.32) | 0.98 (0.76, 1.27) |
| Neonatal hypoglycemia | 61 (10.2%) | 140 (8.4%) | 1.21 (0.90, 1.63) | 1.11 (0.82, 1.52) |
| NICU admission | 164 (27.5%) | 435 (26.2%) | 1.05 (0.87, 1.25) | 0.99 (0.82, 1.19) |
| LGA | 78 (13.1%) | 252 (15.2%) | 0.86 (0.67, 1.11) | 0.84 (0.64, 1.08) |
| SGA | 20 (3.4%) | 66 (4.0%) | 0.84 (0.51, 1.39) | 0.80 (0.48, 1.33) |
| Sepsis | 34 (5.7%) | 106 (6.4%) | 0.89 (0.61, 1.31) | 0.95 (0.64, 1.40) |
| Hyperbilirubinemia | 221 (37.0%) | 635 (38.3%) | 0.97 (0.83, 1.13) | 0.93 (0.79, 1.09) |
| Gestational hypertension | 119 (19.9%) | 264 (15.9%) | 1.25 (1.01, 1.55) | 1.14 (0.91, 1.43) |
| Preeclampsia | 174 (29.2%) | 433 (26.1%) | 1.12 (0.94, 1.33) | 1.06 (0.88, 1.27) |
| Cesarean delivery | 389 (65.2%) | 1,068 (64.4%) | 1.01 (0.90, 1.14) | 0.99 (0.88, 1.11) |
| Maternal hypoglycemia | 41 (6.9%) | 68 (4.1%) | 1.67 (1.14, 2.47) | 1.36 (0.91, 2.03) |

*Commercially insured (MarketScan, 2003–2020): continue n = 241, discontinue n = 487.*

| Outcome | Continue | Discontinue | Unadjusted RR | Adjusted RR |
|---|---|---|---|---|
| Composite pregnancy outcome | 106 (44.0%) | 219 (45.0%) | 0.98 (0.78, 1.23) | 0.92 (0.72, 1.16) |
| Preterm birth | 66 (27.4%) | 129 (26.5%) | 1.03 (0.77, 1.39) | 0.95 (0.70, 1.28) |
| Birth injury | 14 (5.8%) | 14 (2.9%) | 2.02 (0.96, 4.24) | 2.00 (0.94, 4.30) |
| Respiratory distress | 27 (11.2%) | 61 (12.5%) | 0.89 (0.57, 1.41) | 0.80 (0.51, 1.28) |
| Neonatal hypoglycemia | 28 (11.6%) | 43 (8.8%) | 1.32 (0.82, 2.12) | 1.20 (0.73, 1.95) |
| NICU admission | 64 (26.6%) | 154 (31.6%) | 0.84 (0.63, 1.12) | 0.77 (0.57, 1.04) |
| LGA | 37 (15.4%) | 80 (16.4%) | 0.93 (0.63, 1.38) | 0.92 (0.62, 1.37) |
| SGA | 24 (10.0%) | 22 (4.5%) | 2.20 (1.24, 3.93) | 1.99 (1.10, 3.62) |
| Sepsis | 10 (4.2%) | 32 (6.6%) | 0.63 (0.31, 1.28) | 0.55 (0.27, 1.13) |
| Hyperbilirubinemia | 112 (46.5%) | 223 (45.8%) | 1.01 (0.81, 1.27) | 0.98 (0.78, 1.23) |
| Gestational hypertension | 70 (29.1%) | 104 (21.4%) | 1.36 (1.00, 1.84) | 1.26 (0.92, 1.71) |
| Preeclampsia | 69 (28.6%) | 125 (25.7%) | 1.12 (0.83, 1.50) | 1.04 (0.77, 1.40) |
| Cesarean delivery | 188 (78.0%) | 384 (78.9%) | 0.99 (0.83, 1.18) | 0.97 (0.81, 1.16) |
| Maternal hypoglycemia | 17 (7.1%) | 27 (5.5%) | 1.27 (0.69, 2.33) | 1.09 (0.59, 2.04) |

**Severity check (maternal hyperglycemia).** Using the primary exposure definition, the risk of maternal hyperglycemia during LMP +150 to delivery +30 days was 23.7% in continuers and 12.2% in discontinuers (adjusted RR 1.41; 95% CI 1.17, 1.71) — more frequent in continuers even after adjustment for baseline markers of diabetes progression and management.

**Sensitivity analyses.** (1) 556 women were excluded from the primary analyses because they had no insulin dispensings during the treatment assignment window; when they were included, the results were consistent with the primary analysis (Supplementary Tables B2 and B3). (2) Extending the exposure window from 60 to 90 days (LMP +90 to LMP +180) increased the sample size by approximately 5% overall, reclassifying some discontinuers as continuers; with the extended window there were 690 continuers and 1,687 discontinuers in the publicly insured cohort and 290 continuers and 485 discontinuers in the commercially insured cohort. Overall, the results were consistent with the main analysis (Supplementary Table B4); the RR of birth injury within the commercially insured cohort was 2.21 (95% CI 1.01, 4.82).

**Quantitative bias analysis (QBA).** The QBA indicated a small degree of upward bias for the composite outcome from residual confounding by obesity or hyperglycemia — i.e., metformin continuation might be associated with a slightly stronger protective effect than the primary analyses suggested; under the most extreme assumptions for hyperglycemia the corrected RR was 0.72 for the composite outcome, though most corrected RRs were closer to 0.90. For SGA in the commercially insured cohort, the corrected RRs ranged from 1.84 to 2.11 (a potential small magnitude of bias in either direction); the authors note the corrected SGA RR "would be at most 2.11 for SGA (i.e., our interpretation would not change)." Overall, the QBA indicated that potential residual confounding would not affect the conclusions.

**Comparison with the MiTy trial.** In MiTy, the RR for the composite outcome (pregnancy loss, preterm birth, birth injury, moderate or severe respiratory distress syndrome, neonatal hypoglycemia, NICU admission) among all pregnancies (n = 482) was 1.02 (95% CI 0.83, 1.26); excluding pregnancy losses (n = 461), the RR was 1.07 (95% CI 0.93, 1.24) — reasonably consistent with this study's finding (RR 0.92; 95% CI 0.81, 1.03). The twofold increase in SGA risk among commercially insured continuers was consistent with MiTy (MiTy RR 1.96; 95% CI 1.10, 3.64), but was not confirmed in the publicly insured cohort (RR 0.80; 95% CI 0.48, 1.33).

**Comparison with MOMPOD and other studies.** In MOMPOD, the odds ratio (OR) for the primary composite outcome comparing insulin plus metformin versus insulin plus placebo was 0.86 (95% CI 0.63, 1.19); the OR for LGA was 0.63 (95% CI 0.46, 0.86) and the OR for SGA was 1.17 (95% CI 0.68, 2.02). One trial randomly assigned 90 participants with type 2 or gestational diabetes using insulin at 20–34 weeks' gestation to add metformin or increase insulin dose; those receiving metformin had a reduction in neonatal hypoglycemia and NICU admissions. Another trial randomly assigned 250 participants with type 2 diabetes in pregnancy (not already using insulin) to metformin or insulin alone (median gestational age at enrollment ~10 weeks); most metformin-assigned patients ultimately added insulin (90 of 106); several outcomes were improved in the group that added insulin (n = 90) vs. insulin alone (n = 100) — gestational hypertension (23% vs. 36%), NICU stays (23% vs. 69%), and neonatal jaundice (10% vs. 25%) — but SGA increased (14% vs. 2%).

## Figures
### Figure 1 (p. 1690)
![Figure 1](../source-figures/yland-2024-metformin-pregnancy-pregestational-t2dm/curated/fig-01-page-4.png)

*Figure 1. Study design schematic*

*Figure from Yland et al. (2024), [original source](https://doi.org/10.2337/dc23-2056). © its authors or publisher; not covered by this repository's licence.*

<!-- Numeric values from Figure 1 (study design schematic) and Tables 1–3 are transcribed verbatim into ## Results and ## Methods above. Key windows from Figure 1: baseline/diabetes assessment LMP −180 to LMP +90; inclusion/exclusion LMP −180 to LMP; covariate assessment LMP −180 to LMP +60; treatment window LMP +90 to LMP +150; follow-up LMP +150 to delivery +30. -->

## Limitations
The authors' stated limitations:

- **Confounding by severity** — Women with worse hyperglycemia may be more likely to continue metformin and be at higher risk of adverse outcomes, biasing results. The authors attempted to mitigate this by restricting to patients on both insulin and metformin at baseline and adjusting for claims-based indicators of baseline hyperglycemia and diabetes complications; the exploratory maternal-hyperglycemia analysis showed residual imbalance (hyperglycemia more frequent in continuers even after adjustment). The QBA indicated potential residual confounding would not affect the conclusions.
- **Residual confounding by maternal adiposity/obesity** — Obesity is imperfectly measured in claims (a claims-based obesity indicator with high positive predictive value was used); the QBA indicated only a small degree of bias.
- **Outcome misclassification** — Validated algorithms were available for only two study outcomes (preeclampsia and preterm birth); the other outcome algorithms are expected to be highly specific, which would yield an unbiased RR even if sensitivity is low. Absolute risks were similar to those reported in other type 2 diabetes populations.
- **Selection bias from the livebirth restriction** — Estimating gestational age for nonlivebirths is imprecise in administrative databases, so only livebirths were included; this could induce collider-stratification selection bias if there is unmeasured confounding of the relationship between the study outcomes and fetal death, argued to be small because few pregnancy losses occur after 150 (or 90) gestational days and MiTy reported no metformin effect on pregnancy loss.
- **Heterogeneity across cohorts for SGA** — May be due to differences in adherence or clinical and demographic characteristics; the two cohorts gave discordant SGA estimates (publicly insured RR 0.80 vs. commercially insured RR 1.99).
- **Different clinical question than MiTy** — This study addressed continuing vs. discontinuing metformin among dual-therapy users at baseline, whereas MiTy compared adding metformin vs. placebo among insulin-only users; and unlike in MiTy, which randomly assigned treatment, real-world patients were channeled to a treatment strategy based on disease progression.

## Connections
- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) (uses) — the target-trial-emulation framework this study operationalizes (cited as ref 16).
- [src-hernan-2020-what-if-ch22-target-trial-emulation](src-hernan-2020-what-if-ch22-target-trial-emulation.md) (uses) — canonical exposition of target trial emulation.
- [src-caniglia-2023-sequence-target-trials-immortal-time](src-caniglia-2023-sequence-target-trials-immortal-time.md) — a vault companion on target-trial design against immortal-time and self-inflicted biases (this paper's own "[s]pecifying a target trial prevents immortal time bias… self-inflicted injuries" citation is to Hernán et al. 2016, its ref 15, not to Caniglia — the paper does not cite Caniglia).
- [src-chiodo-2023-tte-perinatal-pharmacoepidemiology](src-chiodo-2023-tte-perinatal-pharmacoepidemiology.md) — target trial emulation in perinatal pharmacoepidemiology.
- [src-chiu-2024-metformin-first-trimester-nonlive-birth](src-chiu-2024-metformin-first-trimester-nonlive-birth.md) — companion metformin-in-pregnancy TTE (shared authorship) targeting the per-protocol effect and nonlive birth.
- [src-huybrechts-2025-modern-evidence-generation-pregnancy](src-huybrechts-2025-modern-evidence-generation-pregnancy.md) — modern evidence generation for medication safety in pregnancy (shared authorship).
- [src-latour-2026-healthy-live-births-censoring-competing-events](src-latour-2026-healthy-live-births-censoring-competing-events.md) — the livebirth-restriction / competing-events / censoring issue relevant to this study's collider-selection concern.
- [src-hernan-2025-target-trial-framework-why-when](src-hernan-2025-target-trial-framework-why-when.md) — when and why to use the target trial framework.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — treatment assumed random within levels of measured covariates.
- [positivity](../assumptions/positivity.md) (assumes)
- [consistency](../assumptions/consistency.md) (assumes)

## Common confusions
- **ITT vs. Per-protocol (TTE).** The emulation targets the *observational analog of the intention-to-treat effect* (assignment at the treatment window, regardless of subsequent adherence), whereas the underlying target trial's causal contrasts included both ITT and the per-protocol effect. Per the Disambiguation Dictionary, ITT preserves randomization-style analysis while the per-protocol effect (sustained adherence) generally requires adjustment for prognostic factors that also bear on adherence, at baseline and during follow-up — this study does not estimate a per-protocol effect.
- **Confounding vs. Selection bias.** One threat the design is built against is *confounding* by severity/indication (the dual-therapy restriction was "primarily instituted ... to mitigate potential confounding by severity", Supplementary Material A, p. 2; a possible shared cause of continuing metformin and of adverse outcomes — an open backdoor path), addressed by restriction + adjustment. Separately, the *livebirth restriction* could raise *selection bias* via conditioning on a collider (fetal death), a distinct mechanism requiring distinct remediation (per the Confounding vs. Selection bias row).
- **Conditional exchangeability (Hernán-Robins) vs. No unmeasured confounding (Rubin).** The assumption that "treatment was random within levels of the measured covariates" is conditional exchangeability, operationally equivalent to no unmeasured confounding given the adjustment set.

## Quotes
> We emulated a modified randomized trial (Metformin in Women With Type 2 Diabetes in Pregnancy [MiTy]) to compare the perinatal outcomes in women continuing versus discontinuing metformin during pregnancy among those with type 2 diabetes treated with metformin plus insulin before pregnancy. (p. 1688)

> Continuing metformin during pregnancy was not associated with increased risk of a neonatal composite adverse outcome. However, a possible metformin-associated risk of SGA warrants further consideration. (p. 1688)

> Requiring both metformin and insulin during baseline allowed us to control for confounding by indication via restriction, which may be more effective than adjusting for claims-based indicators of hyper- and hypoglycemia. (p. 1689)

> In the interpretation of results, we focused on the magnitude and precision of the effect estimates and the consistency of the results across cohorts and analyses, rather than dichotomizing P values into significant and not significant. (p. 1691)

> This restriction could cause selection bias if there is unmeasured confounding of the relationship between the study outcomes and fetal death (this bias would arise via collider stratification bias...). However, the potential extent of this bias is quite small, as there are very few pregnancy losses after 150, or even 90 gestational days. (Supplementary Material A, p. 3)

## Open Questions
- Why does the SGA signal appear only in the commercially insured (MarketScan) cohort and not the publicly insured (MAX/TAF) cohort — differential adherence, demographics, measurement, or chance? The pooled SGA estimate (RR 1.17; 95% CI 0.80, 1.73) is imprecise.
- How much does the observational ITT-analog (assignment at a treatment window, ignoring later adherence) attenuate any true biological effect of sustained metformin exposure relative to a per-protocol contrast?
- What is the residual impact of the livebirth restriction on outcomes plausibly on the causal path from fetal loss, given exposure is assessed at LMP +90 to +150 and follow-up starts at LMP +150?

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

<details>
<summary>Maintenance history</summary>

- 2026-07-03 — [hardening-sweep] W2 Tier-A (ADR-0009, audit-only). 1 CONFIRMED ref-provenance fix: `## Connections` attributed the paper's "specifying a target trial prevents immortal time bias" citation to Caniglia, but that phrase is the title of Hernán et al. 2016 (this paper's ref 15, verified in the reference list); the paper does not cite Caniglia anywhere. Corrected the parenthetical (the caniglia-2023 wikilink is kept as a thematic vault cross-reference). Page stays `ai-verified`; queued stale-reverify. Report `_meta/audit-reports/2026-07-03-hardening-sweep-w2-tierA.md`.

</details>


