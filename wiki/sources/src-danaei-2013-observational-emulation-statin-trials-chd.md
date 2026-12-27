---
title: "Observational data for comparative effectiveness research: an emulation of randomised trials of statins and primary prevention of coronary heart disease"
type: source
tags:
  - TTE
  - target-trial-emulation
  - sequential-trials
  - ITT
  - per-protocol
  - as-treated
  - IPW
  - MSM
  - artificial-censoring
  - confounding-by-indication
  - prevalent-user-bias
  - comparative-effectiveness
  - pooled-logistic-regression
  - statins
  - EHR
  - THIN
created: 2026-10-06
last_updated: 2026-12-26
status: cross-verified
sources:
  - danaei2013observationaldatacomparative
citation_key: danaei2013observationaldatacomparative
study_design: methods-paper
doi: 10.1177/0962280211403603
paradigm: Robins
estimand: [ITT, per-protocol]
drafted_by: claude(claude-opus-5-5)
audit_scope: facts-only
audited_on: 2026-10-12
audited_by: CI-wiki-audit-v0.21
cross_model_verified_by: codex(gpt-6.1-sol)
cross_model_verified_on: 2026-10-19
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-10-19 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-26, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1177/0962280211403603](https://doi.org/10.1177/0962280211403603)

# Observational data for comparative effectiveness research: an emulation of randomised trials of statins and primary prevention of coronary heart disease

Danaei G, García Rodríguez LA, Fernández Cantero O, Logan R, Hernán MA. *Stat Methods Med Res* 2013;22(1):70–96 (doi:10.1177/0962280211403603; the PDF prints "© The Author(s) 2011"; year 2013 per `references.bib`, the print issue). Locators are the printed page numbers (pp. 70–96; PDF page = printed page − 69). The Appendix (pp. 90–96) is part of the article. The SAS program the abstract mentions is not in the PDF and was not used.

## TL;DR

The article reviews how to use observational data to emulate a hypothetical randomised trial by comparing initiators with non-initiators of a treatment, and applies it to statins for primary prevention of coronary heart disease (CHD) in UK electronic medical records (THIN, 2000–2006). Because the first monthly "trial" had too few initiators and too few CHD cases among them, the authors emulate a sequence of 83 monthly non-randomised "trials" and pool the 844,800 person-trials in one pooled logistic model with a robust variance. The analogue of the intention-to-treat HR was 0.89 (0.73, 1.09); IP-weighted per-protocol (continuous use vs no use, via artificial censoring) 0.84 (0.54, 1.30); IP-weighted as-treated (2 years of use vs no use) 0.79 (0.41, 1.41). A conventional "current versus never users" comparison gave 1.31 (1.04, 1.66) among those who did not develop selected chronic diseases during follow-up and 1.42 (1.16, 1.73) without this restriction (Table 4); the authors say that this average HR "may be difficult to interpret" for at least two reasons: the analysis may not appropriately adjust for measured confounders affected by prior treatment, and "only a small difference between the unadjusted (1.65) and the fully adjusted (1.42) HRs" "suggests that either this attempt to adjust for confounding is unsuccessful or that it introduces selection bias" (p. 85; illustrated with a signed DAG in the Appendix, pp. 95–96), and person-time near the start of therapy has on average a higher HR, possibly from unmeasured confounding (abstract, p. 70; Section 4.5, pp. 81–82; Section 5, p. 85).

## Background

Randomised trials are "usually considered the 'gold standard'" for comparative effectiveness, but a relevant trial "is not always ethical, feasible or timely", so evidence often comes from observational data, increasingly from electronic medical records (p. 71). Causal inference from such data may be questionable because treatments are not randomly allocated, which may result in confounding by indication, and because some common analytic approaches, e.g. comparing current users with non-users or never users, "may lead to estimates that are biased or hard to interpret" (p. 71, refs 4, 5). One approach to the latter problem is "using the observational data to emulate a hypothetical randomised trial" (p. 71, refs 6, 7: Hernán et al. 2008 on postmenopausal hormone therapy and Hernán & Robins 2008, the authors' response, both in *Epidemiology*).

Statins and CHD were chosen because randomised trials have shown that statin therapy reduces CHD risk (ref 8) while observational studies show "the magnitude of the confounding by indication is very large" (refs 9, 10); "[t]he combination of a well-known effect and large confounding makes this a good case study to test the limitations of both the observational data and our analytic approach" (p. 71). The authors write that the article "was supposed to demonstrate the limitations of observational data to estimate the intended effects of a medical intervention" (p. 86).

## Methods

**Data (Section 2, pp. 71–72).** The Health Improvement Network (THIN), UK general-practice electronic medical records; in 2009 it covered 6.2 million individuals from about 350 practices. The subset available covered January 2000 to December 2006. Treatment initiation was the first statin prescription; discontinuation was computed from the number of pills, and therapy was taken as uninterrupted if the gap between successive prescription periods was less than 60 days (a 30-day gap "did not materially change our results"). CHD was a definite MI diagnosis or CHD death: 10,041 potential CHD diagnoses were identified in the database; the validity of a random sample of 500 cases had been confirmed in a previous analysis (ref 13), and the authors reviewed the records of 4126 later cases with the same criteria, considering 92% definite; only definite cases were included. Implausible values (0.03% of eligible observations) were set to missing; last observed values were carried forward up to 12 months (SBP, LDL, HDL) or 24 months (BMI, alcohol, smoking). SAS 9.2.

**Hypothetical randomised trial and its emulation, grouped under target-trial components (eligibility criteria, treatment strategies, assignment procedure and follow-up period: Section 3, pp. 72–74; outcome: Section 2, p. 71; causal contrast and analysis plan: Section 4, from p. 76):**

- *Eligibility criteria.* Trial: age 55–84, no history of CHD, stroke, peripheral vascular disease, heart failure, cancer, schizophrenia or dementia, no signs of subclinical CHD, no statin use for at least 2 years before enrolment (washout). Emulation: THIN individuals aged 55–84 at the trial's start (January 2000 for the first trial), with at least 2 years of continuous recording (operationalised as at least 2 years since the first recorded prescription for any drug), at least one health contact and no statin prescriptions in those 2 years; excluded for a recorded history of CHD, angina, revascularisation, stroke, peripheral vascular disease, heart failure, cancer, schizophrenia or dementia, use of digoxin or antipsychotics, or incomplete data on all potential confounders. The trial's exclusion of subclinical CHD by examination and tests is not emulated, so many patients with undiagnosed CHD will be included (p. 74).
- *Treatment strategies.* Initiate a statin vs not; the trial's treatment group gets a pre-defined daily dose of a selected statin for the duration of the trial, its control group placebo (blind design) or no pills (open-label, "as is common in 'pragmatic' comparative effectiveness trials").
- *Assignment procedure.* Random in the trial; in the emulation, initiators are those who started statins during the trial's enrolment month and non-initiators those who did not, with adjustment for baseline confounders.
- *Follow-up period.* From the start of each trial to the first of CHD, death, loss to follow-up or administrative end (December 2006 or age 85).
- *Outcome.* Definite CHD (MI or CHD death).
- *Causal contrast.* The observational analogue of the intention-to-treat effect (initiators vs non-initiators), plus analogues of per-protocol (continuous treatment vs no treatment) and as-treated (2 years of use vs no use) effects.
- *Analysis plan.* Pooled logistic models; IP weighting for the selection bias introduced by artificial censoring in the per-protocol analysis and for time-varying confounding in the as-treated analysis (below).

**Sequence of trials (Section 3.2.3, p. 73; Appendix, p. 90).** The January 2000 trial had 3178 eligible individuals, 18 initiators and 91 CHD cases (1 among initiators), too few for a meaningful analysis, so the approach was applied to every month from January 2000 to November 2006: 83 trials, each with a 1-month enrolment period (Table A1 gives participants, initiators and cases by trial). 74,806 individuals met the eligibility criteria for at least one trial; of these 635 had CHD, 1667 died from other causes, 307 were lost to follow-up and 72,197 reached the end of follow-up alive and without CHD. On average each eligible individual took part in 11 trials: non-initiators often remain eligible the next month, whereas initiators become ineligible because they were treated during the next trial's washout. Pooled: 844,800 person-trials, 13,599 initiators, 6335 CHD cases (117 among initiators); mean follow-up 25.8 months (initiators) and 29.6 months (non-initiators) (p. 73; Figure 1). The Appendix shows how the data are expanded to one record per person-trial-month (Tables A2, A3).

**Intention-to-treat analogue (Section 4.1, p. 76).** In a trial, the ITT HR is often estimated by a Cox model with time since start of follow-up as time scale and the assignment indicator as only covariate, or approximately by the odds ratio from a pooled logistic model with a flexible function of follow-up time (ref 16). The observational analogue replaces assignment with observed initiation and adds baseline confounders (Table 1 variables, chosen "based on a priori knowledge and a review of observational studies on the effectiveness of statins", p. 74). All 844,800 person-trials were pooled in one model rather than pooling 83 trial-specific HRs; the model included month of the trial's baseline (1–83) and month of follow-up, with squared terms. Because many individuals appear in more than one trial, a robust variance estimator was used to estimate "conservative" 95% CIs (ref 17). A propensity-score version used indicators for 20 quantile categories of the estimated score (p. 76).

**Per-protocol analogue (Section 4.2, pp. 76–78).** The target is the "effect of continuous treatment" (refs 19, 20): CHD risk if all initiators had stayed on statins compared with the risk if all non-initiators had refrained from statins during the study period. Each person-trial is artificially censored when it deviates from its initial treatment (initiators when they stop, non-initiators when they start), so that "all initiators are continuous users and all non-initiators are never-users"; the ITT model is then fit to the censored population, so that the HR "compares continuous treatment versus no treatment (conditional on the measured covariates at baseline)" (p. 77). Because censoring depends on treatment history and "may share common causes with the outcome, i.e. censoring may be informative" (ref 21), it introduces time-varying selection bias that needs adjustment, which "applies to per-protocol analyses of both randomised trials and observational studies" (p. 78).

**As-treated analogue (Section 4.3, p. 78).** The initiation indicator is replaced by a function of treatment history, in the primary analysis the time-varying "total duration of treatment" and its square, estimating the average HR for each additional month of treatment "(conditional on the measured baseline covariates)" (p. 78); the HR for 2 years vs none is derived from it. A sensitivity analysis uses "average duration of treatment" instead (Appendix, p. 94).

**IP weighting (Section 4.4, pp. 79–81; Appendix, pp. 94–95).** Time-varying stabilised IP weights adjust for the selection bias from artificial censoring (per-protocol) and time-varying confounding (as-treated). Denominator: pooled logistic models for statin use that include all Table 1 variables at baseline and most recent value, baseline calendar year, duration of the last treatment episode, calendar month of follow-up (with squared terms) and months since last SBP, LDL and HDL measurement (in six categories); fitted separately for those on and off treatment in the previous month, with covariate values carried forward indefinitely until a new measurement. Numerator: the same models without time-varying covariates. Weights were truncated at 10, "larger than the 99th percentile of IP weights" in both analyses; mean (SD) after truncation 0.97 (0.47) before censoring non-adherent person-time (as-treated) and 1.02 (0.21) after (per-protocol). The first two person-months after initiation were excluded from the weight models because the 60-day grace gap makes their probability of treatment 1 (p. 94). The estimates "can be considered as a special case of IP-weighted estimation of a history-adjusted marginal structural model" (p. 95, refs 40, 41). "Because the numerator of the weights was conditional on the baseline variables L0, the weighted disease models included these variables as well" (p. 95). IP weights for censoring by loss to follow-up were also examined.

**Unmeasured confounding by undiagnosed disease (Section 4.5, pp. 81–82).** Excluding early follow-up (at least the latent period) is discussed as an ad hoc method (refs 10, 27, 28), with exclusions in 3-month increments up to 24 months (Figure 3).

**Current versus never users (Section 5, pp. 84–86).** The conventional as-treated contrast of current users with never users at each time, adjusted for time-varying covariates, with several missing-data treatments and a restriction to those without selected chronic diseases during follow-up (Table 4), and a "long-term current users" (persistent users) variant.

## Identification

The authors interpret the emulation's estimates under the assumption of no unmeasured confounding: "If we assume that all important confounders are included in the model, then the HR of 0.89 can be interpreted as the intention-to-treat average HR of CHD conditional on the confounders" (p. 76), and "All the analyses presented in the previous sections assume no unmeasured confounding" (p. 81). For the IP-weighted analyses: "In the absence of unmeasured confounding, the parameters of our weighted pooled logistic model consistently estimate the parameters of a marginal structural model" (p. 81, refs 25, 26). IP weighting creates a pseudo-population in which measured confounders are not associated with treatment, eliminating bias from measured confounding and from selection bias due to artificial censoring (p. 79).

Differences between the hypothetical trial and the emulation, as the authors list them (Section 3.3, pp. 73–74): treatment was not randomised, and initiators had worse prognostic factors (confounding by indication; Table 1); many people with undiagnosed CHD at baseline will be included and may be likelier to initiate if their doctors suspected disease, so "there may be unmeasured or residual confounding"; and patients and doctors know the treatment, so, as in open-label trials, the initiation effect combines pharmacological effects and behavioural changes. The authors note that whether open-label or double-blind is preferable "depends on the question of interest" (p. 74).

Positivity: "In the THIN data positivity approximately holds as shown by the extent of the overlap between the distribution of the estimated propensity scores" (p. 87; Figure 4); a propensity-score-matched analysis was run "[t]o guarantee positivity". Instrumental variables: "In our example, we were not able to identify any potential instrument in the database" (p. 88). The paper does not state consistency (well-defined treatment strategies), positivity during follow-up for the time-varying IP weights, or correct specification of the weight models (pp. 70–96): it truncated the stabilised weights "at a maximum value of 10" without relating this to positivity (p. 79).

The Appendix uses a causal DAG with signed edges (Figure A1; the signs as suggested by VanderWeele et al., refs 42, 43) to show that conditioning on time-varying prognostic factors $`L_1`$ (a vector, e.g. LDL) affected by prior treatment $`A_0`$ opens the path $`A_1 \leftarrow A_0 \rightarrow L_1 \leftarrow U \rightarrow D_2`$ (arrow directions as given by the edges the Appendix text describes, p. 95: $`A_0 \rightarrow L_1`$, $`U \rightarrow L_1`$, $`U \rightarrow D_2`$, $`A_0 \rightarrow A_1`$; the arrows of the printed path are not legible in the text layer or the page render) ($`L_1`$ a collider; $`U`$ "an unmeasured variable (e.g. poor diet or genetic factors)"; $`D_2`$ the indicator of disease, here CHD, during month 2; p. 95), so that the current-user coefficient, which under this DAG "should be zero if the model is correctly specified", will not be zero (p. 95) and, with the signs shown, if all variables are dichotomous and there is no interaction between $`A_0`$ and $`U`$ (refs 42, 43), is biased upwards (a positive bias; pp. 95–96); the initiator-vs-non-initiator comparison "prevents this problem because it conditions on $`A_0`$ by design" (p. 96).

## Results

**Baseline imbalance (Table 1, p. 75; render checked).** Non-initiators vs initiators (831,201 vs 13,599 person-trials), e.g. LDL-cholesterol 3.53 (0.9) vs 4.11 (1.0) mmol/L, diabetes 12.7% vs 30.6%, doctor visits in the past 3 months 2.7 (2.5) vs 5.0 (2.7), aspirin use 9.3% vs 27.3%. The footnote says the SDs do not take into account that individuals may contribute to more than one trial.

**Adherence (Section 4.2, pp. 76–77; Figure 2).** 17% of initiators stopped statins within 1 year (30% within 5 years); 10% of non-initiators started within 1 year (39% within 5 years).

**Determinants of treatment (Table 2, pp. 80–81; text p. 79).** Among non-users, strong determinants of starting were male sex, age 65–74, antihypertensive use, high LDL-cholesterol, high SBP, diabetes and more doctor visits; among users, strong determinants of continuing were low LDL-cholesterol, antihypertensive use, not using other lipid-lowering drugs and more doctor visits; initiation became more likely in later trials. Table 2's odds ratios are not transcribed here (its text layer is row-shifted).

**Table 3, transcribed from the page render (p. 84).** HR (95% CI) of CHD.

| | Intention-to-treat: initiator vs non-initiators | Per-protocol: continuous users vs never users | As-treated: 2 years of use vs no use |
|---|---|---|---|
| *Entire follow-up* | | | |
| Unique cases | 635 | 488 | 635 |
| Unique persons | 74,806 | 74,806 | 74,806 |
| Cases | 6335 | 4849 | 6335 |
| Person-trials | 844,800 | 844,800 | 844,800 |
| Unadjusted | 1.37 (1.14, 1.66) | 1.70 (1.20, 2.41) | 1.24 (0.88, 1.74) |
| Age–sex adjusted | 1.29 (1.06, 1.56) | 1.54 (1.09, 2.18) | 1.11 (0.79, 1.56) |
| Adjusted for baseline covariates | 0.89 (0.73, 1.09) | 0.86 (0.59, 1.27) | 0.73 (0.50, 1.06) |
| Adjusted for baseline and time-varying covariates | n/a | 0.84 (0.54, 1.30) | 0.79 (0.41, 1.41) |
| *Excluding first year of follow-up* | | | |
| Unique cases | 425 | 304 | 425 |
| Unique persons | 58,602 | 58,602 | 58,602 |
| Cases | 4122 | 2936 | 4122 |
| Person-trials | 626,006 | 626,006 | 626,006 |
| Unadjusted | 1.06 (0.81, 1.39) | 1.14 (0.66, 1.96) | 1.17 (0.83, 1.67) |
| Age–sex adjusted | 1.00 (0.77, 1.31) | 1.02 (0.59, 1.76) | 1.06 (0.74, 1.52) |
| Adjusted for baseline covariates | 0.71 (0.53, 0.94) | 0.56 (0.31, 1.01) | 0.72 (0.49, 1.06) |
| Adjusted for baseline and time-varying covariates | n/a | 0.53 (0.27, 1.02) | 0.68 (0.35, 1.31) |

Footnotes: baseline variables in Table 1 were covariates in the CHD model; time-varying variables were used to estimate IP weights, and the model also included baseline variables.

**Other ITT-analogue results (pp. 76, 87).** No strong indication of heterogeneity across trials (Wald test for a product term between initiation and trial month, p-value 0.65). Propensity-score adjustment (20 categories) 0.88 (0.72, 1.08). Propensity-score matching (each initiator person-trial to up to five non-initiators within 0.01 callipers on a 1–100 scale; 75,540 person-trials, 36,634 distinct individuals), Cox model: 0.83 (0.67, 1.03). Age–sex-adjusted ITT HR before restricting to individuals with non-missing confounders 1.19 (1.08, 1.30), vs 1.29 (1.06, 1.56) after restriction, which "suggests that restriction did not contribute much to limit confounding in this context" (p. 87).

**IP-weighted analyses (pp. 79–81).** Per-protocol 0.84 (0.54, 1.30); as-treated, 2 years vs none, 0.79 (0.41, 1.41); estimates "did not change materially" with product terms between selected pairs of variables in the weight models. With average instead of total duration of treatment, the as-treated HR for 2 years vs none was 0.88 (0.50, 1.57). Censoring weights for loss to follow-up gave almost identical results; only 0.4% of individuals were lost to follow-up.

**Early follow-up (Section 4.5, p. 82; Figure 3).** Average HR 1.61 (1.17, 2.21) in the first 6 months and 1.17 (0.89, 1.53) in the first 12 months, whereas trials indicate statins do not affect CHD risk in the first 6–12 months (ref 29), so the estimates are "likely" affected by unmeasured confounding during early follow-up. ITT HR 0.71 (0.53, 0.94) after excluding 12 months and 0.66 (0.45, 0.97) after excluding 24 months; per-protocol 0.53 (0.27, 1.02) and 0.48 (0.19, 1.20).

**Current versus never users (Table 4, p. 85; render checked).** 2,479,873 person-months (74,806 individuals, mean follow-up 33.2 months), of which 475,489 current-user and 1,953,878 never-user months (p. 85).

| Analysis | Current users vs never-users | Selected current vs never-users | Selected current vs never-users, LOCF |
|---|---|---|---|
| *All current users* | | | |
| Unique cases | 635 | 513 | 513 |
| Unique persons | 74,806 | 61,490 | 61,490 |
| Unadjusted | 1.65 (1.38, 1.98) | 1.53 (1.24, 1.89) | 1.53 (1.24, 1.89) |
| Age–sex adjusted | 1.48 (1.23, 1.77) | 1.38 (1.11, 1.71) | 1.38 (1.11, 1.71) |
| Adjusted for covariates | 1.42 (1.16, 1.73) | 1.31 (1.04, 1.66) | 1.41 (1.11, 1.78) |
| *Current users with at least 1 year of statin use* | | | |
| Unadjusted | 1.16 (0.89, 1.51) | 1.00 (0.72, 1.40) | 1.00 (0.72, 1.40) |
| Age–sex adjusted | 1.01 (0.77, 1.31) | 0.88 (0.62, 1.23) | 0.88 (0.62, 1.23) |
| Adjusted for covariates | 1.05 (0.79, 1.40) | 0.95 (0.66, 1.35) | 1.04 (0.72, 1.49) |

Footnotes: all models include month of follow-up and its square; "Selected" = restricted to those who did not develop selected chronic diseases (cancer, schizophrenia, psychosis, renal diseases, liver diseases, dementia) during follow-up; the first two columns use missing indicators for values missing more than 12 or 24 months; LOCF = last observation carried forward indefinitely; covariates are those of Table 2. The abstract's "conventional comparison" HR of 1.31 (1.04, 1.66) is the selected current vs never-users column. Long-term current users of at least 24 months vs never users: 0.77 (0.51, 1.18) (p. 86).

**Discontinuation (p. 87).** Among those on treatment for at least 6 months, 3561 stoppers and 202,749 non-stoppers; "intention-to-stop" HR 1.49 (0.96, 2.33) unadjusted and 1.30 (0.83, 2.03) adjusted for baseline covariates, which the authors read as suggesting that cessation increases CHD risk.

**Interpretation (pp. 83–84, 86–87).** The gap between the unadjusted (1.37) and adjusted (0.89) ITT HRs "indicates the large magnitude of confounding by indication". The unweighted per-protocol (0.86) and as-treated (0.73) estimates indicate "that either the time-varying confounding was of moderate magnitude, or that we had insufficient information on the time-varying confounders" (p. 84). The ITT estimate "underestimated the benefit suggested by randomised clinical trials (0.72, 95% CI: 0.65, 0.79)" (p. 87, ref 8), which "may be explained by residual confounding by indication and higher adherence to treatment in the randomised trials". Two earlier observational studies of statin initiation reported 0.86 (0.76, 0.97) for MI after excluding the first year (Smeeth et al., THIN, ref 10) and 0.69 (0.52, 0.93) with propensity-score matching (Seeger et al., US claims, ref 9) (p. 87).

## Figures

### Figure 1 (page 5)
![Figure 1](../source-figures/danaei-2013-observational-emulation-statin-trials-chd/raw/fig-04-page-5.png)

*Figure 1. Flowchart of person-trials in the analysis (THIN database 2000–2006). Source: Danaei, García Rodríguez, Fernández Cantero, Logan & Hernán (2013), Stat Methods Med Res 22(1):70–96, doi:10.1177/0962280211403603, p. 74.*

*Figure from Danaei et al. (2013), [original source](https://doi.org/10.1177/0962280211403603). © its authors or publisher; not covered by this repository's licence.*

### Figure 2 (page 8)
![Figure 2](../source-figures/danaei-2013-observational-emulation-statin-trials-chd/raw/fig-05-page-8.png)

*Figure 2. Adherence to statin treatment by initiation status (THIN 'trials' 2000–2006). Source: Danaei, García Rodríguez, Fernández Cantero, Logan & Hernán (2013), Stat Methods Med Res 22(1):70–96, doi:10.1177/0962280211403603, p. 77.*

*Figure from Danaei et al. (2013), [original source](https://doi.org/10.1177/0962280211403603). © its authors or publisher; not covered by this repository's licence.*

### Figure 3 (page 14)
![Figure 3](../source-figures/danaei-2013-observational-emulation-statin-trials-chd/raw/fig-06-page-14.png)

*Figure 3. Impact of excluding varying periods of early follow-up (from 0 to 24 months) on the intention-to-treat HR (a), and the HR for continuous use vs. no use (b), THIN 'trials' 2000–2006. Notes: Vertical bars represent 95% CIs. Early follow-up was excluded from the outcome model but not from the model used to estimate the IP weights. Source: Danaei, García Rodríguez, Fernández Cantero, Logan & Hernán (2013), Stat Methods Med Res 22(1):70–96, doi:10.1177/0962280211403603, p. 83.*

*Figure from Danaei et al. (2013), [original source](https://doi.org/10.1177/0962280211403603). © its authors or publisher; not covered by this repository's licence.*

### Figure 4 (page 19)
![Figure 4](../source-figures/danaei-2013-observational-emulation-statin-trials-chd/raw/fig-07-page-19.png)

*Figure 4. Distribution of estimated propensity for treatment initiation by treatment status at the start of the THIN 'trials' 2000–2006. Source: Danaei, García Rodríguez, Fernández Cantero, Logan & Hernán (2013), Stat Methods Med Res 22(1):70–96, doi:10.1177/0962280211403603, p. 88.*

*Figure from Danaei et al. (2013), [original source](https://doi.org/10.1177/0962280211403603). © its authors or publisher; not covered by this repository's licence.*

### Figure A1 (page 27)
![Figure A1](../source-figures/danaei-2013-observational-emulation-statin-trials-chd/raw/fig-08-page-27.png)

*Figure A1. Causal relationships between treatment, confounders and outcome in the first 2 months of the study with the direction of the effects designated by signed arrows. Source: Danaei, García Rodríguez, Fernández Cantero, Logan & Hernán (2013), Stat Methods Med Res 22(1):70–96, doi:10.1177/0962280211403603, p. 96.*

*Figure from Danaei et al. (2013), [original source](https://doi.org/10.1177/0962280211403603). © its authors or publisher; not covered by this repository's licence.*

<!-- Page numbering: each heading's "(page N)" is the manifest page_no, i.e. the PDF page index; captions and body locators use the printed page (printed = PDF index + 69). Docling ground truth (raw/) holds 8 crops: fig-04 to fig-08 are Figures 1-4 and A1; fig-01 ("Check for updates" badge), fig-02 (SMMR journal logo) and fig-03 (SAGE logo) are page-1 publisher furniture, preserved in raw/ and excluded from this view. Figure A1 (fig-08) has no Docling caption, and the manifest's Figure 3 caption is truncated after "but not from the"; both captions are transcribed from the PDF text layer. Figures 1 and 3 and A1 checked against their crops. Docling also extracted 9 tables (not copied to the manifest). Tables 1, 3 and 4 checked against the page renders of PDF pp. 6, 15, 16 (the pdftotext layout layer shifts Table 3 and Table 4 values one row against their labels); Tables 1, 3, 4 used here, Table 2 summarised from the text only, Tables A1-A3 not transcribed. Figure-label inventory: 5 figure labels (Figures 1-4, A1) and 7 table labels (Tables 1-4, A1-A3) in the text layer; all 5 figures extracted. -->

## Limitations

As stated by the authors:

- Residual and unmeasured confounding, including by undiagnosed disease at baseline that may prompt prescription without being recorded (pp. 74, 81); the early-follow-up HR above 1 suggests such confounding, because randomised trials indicate no effect of statins on CHD risk in the first 6–12 months (p. 82).
- Excluding early follow-up is hard to interpret: a change in the HR "is arithmetically expected even in the absence of unmeasured confounding" because the overall HR is a weighted average of time-varying HRs, and a downward change "may be due to introduced selection bias" when treatment affects the outcome early (the hormone-therapy example, refs 6, 30, 31); "In most cases, it will be unclear whether excluding early follow-up decreases the net bias" (p. 82).
- Replacing current users by long-term current users ("persistent users") may introduce selection bias (pp. 85–86): the move of the fully adjusted HR from 1.31–1.42 to 0.95–1.05 "may be incorrectly interpreted as better adjustment for confounding", since the age- and sex-adjusted HRs "were in fact more 'improved' (ranged between 0.88 and 1.01)"; "[t]his counterintuitive result may be explained by selection bias because the persistent users are, by definition, selected initiators who survived a year without CHD" (p. 86). "[O]ne can vary the period to define persistent use, and thus the magnitude of selection bias, to obtain a desired value for the HR", e.g. 0.77 (0.51, 1.18) for at least 24 months (p. 86). "Note that the presence of a truly time-varying effect (rather than selection bias) is always a potential alternative, or complementary, explanation that cannot be ruled out empirically. Without further information on how the true effects change over time, it is impossible to know whether a 'current vs. never users' HR is an appropriate method to adjust for imperfect adherence" (p. 86). In the hormone-therapy re-analyses, the long-term-user contrast "restricted analysis to selected users who had survived without CHD" (p. 86, refs 6, 33).
- The as-treated estimates are "generally sensitive to the dose–response function" (p. 81); "total duration of treatment" does not distinguish patterns of use with the same total duration (p. 78).
- A per-protocol analysis with artificial censoring does not require a correctly specified dose–response function but may give a wider CI; the as-treated model may give a narrower CI "at the risk of model misspecification" (p. 78). The stabilised weights are relatively inefficient, which explains the wider CI for the weighted as-treated than per-protocol analysis (p. 95).
- The ITT estimate had a wide CI and underestimated the benefit seen in randomised trials (p. 87).
- The ITT HR depends on adherence: in a population with a different degree of adherence, or different factors reducing it, "the intention-to-treat HR is guaranteed to differ from our estimate of 0.89", and in comparisons of therapy with no therapy "imperfect adherence moves the intention-to-treat effect towards the null, which may result in missing small beneficial or harmful effects" (p. 77).
- Unweighted and weighted estimates were close, which may mean moderate time-varying confounding or "insufficient information on the time-varying confounders" (p. 84).
- No instrument could be identified, and IV assumptions for continuous treatment are "often implausible" (p. 88).
- The effect of continuous treatment "would be a poor choice of effect measure if the treatment had frequent toxic effects"; if the protocol then calls for stopping treatment, an extension of the per-protocol censoring can be used (p. 88, ref 19).
- A more formal sensitivity analysis would build assumptions about the timing of effects into g-estimation of a structural model, which is "harder to implement" (p. 84, ref 32).

## Connections

- [target-trial-emulation](../methods/target-trial-emulation.md) (uses): the paper's sequence of 'trials' each "emulates the eligibility criteria, washout period, treatment groups and follow-up period of a hypothetical randomised trial" (Section 3.3, p. 73).
- [src-keogh-2023-sequential-trials-and-msm](src-keogh-2023-sequential-trials-and-msm.md): the vault's methods account of sequential trials with MSM; this paper is an earlier application of a sequence of monthly trials pooled in one model. Keogh 2023 is not cited by this 2013 paper.
- [trial-emulation-r-package](../entities/trial-emulation-r-package.md): the package Description cites this paper by its DOI (doi:10.1177/0962280211403603), as the entity page records; the entity page identifies this paper by that DOI and links to this page.
- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md): later statement of the target trial framework by the last author; not cited by this paper.
- [src-dickerman-2020-case-control-statins-colorectal](src-dickerman-2020-case-control-statins-colorectal.md): another statin emulation. Not cited by this paper.
- [intention-to-treat](../estimands/intention-to-treat.md) / [per-protocol](../estimands/per-protocol.md) / [itt-vs-per-protocol](../comparisons/itt-vs-per-protocol.md): the observational analogues of the ITT and per-protocol effects are, with the as-treated one, the paper's main contrasts.
- [src-smith-2021-itt-per-protocol-as-treated](src-smith-2021-itt-per-protocol-as-treated.md): ITT, per-protocol and as-treated analyses in trials; not cited by this paper.
- [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) (uses): stabilised IP weights and MSMs (refs 22–26 in the paper are on IP weighting and MSMs).
- [positivity](../assumptions/positivity.md) (assumes): checked with the propensity-score overlap (Figure 4).
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes): the paper's assumption of no unmeasured confounding ("All the analyses presented in the previous sections assume no unmeasured confounding", p. 81).
- [consistency](../assumptions/consistency.md): not named in the paper's text (pp. 70–96).
- [collider-bias](../pitfalls/collider-bias.md) / [selection-collider-bias-family](../syntheses/selection-collider-bias-family.md): the Appendix explains the current-vs-never-users bias as conditioning on a collider $`L_1`$.
- [src-hansford-2026-design-related-biases-target-trial-framework](src-hansford-2026-design-related-biases-target-trial-framework.md): design-related biases in observational studies and the target trial framework; not cited by this paper.

## Common confusions

- **Per-protocol analysis vs per-protocol effect**: the paper uses "per-protocol analysis" for an analysis targeting the "effect of continuous treatment", obtained by artificial censoring plus IP weighting; it notes that the naive per-protocol restriction in trials (per-protocol population, or per-protocol person-time with censoring) also needs adjustment for time-varying covariates (pp. 76–78).
- **As-treated analysis vs the paper's as-treated estimate**: here "as-treated" is a dose–response model on a function of treatment history, reported for 2 years of use vs no use, IP-weighted to adjust for time-varying confounding (p. 79), and presented alongside the per-protocol analysis as a route to "the effect of continuous treatment" (p. 78); the "current versus never users" comparison is called "[a] common version of as-treated analysis" (p. 84) and adjusts "for time-varying covariates in a multivariate survival model" (p. 85), that is, by conditioning on them (p. 95). Neither is an estimand in the vault's enum.
- **Person-trials vs persons**: counts of 844,800 person-trials and 6335 cases count each individual once per trial; there were 74,806 individuals and 635 unique cases.
- **Average HR over follow-up vs time-specific HR**: the main estimates are average HRs over follow-up; the first reason in Section 4.5 for not reading a change of the HR as better adjustment depends on the HR varying over time (p. 82).
- **Initiators vs non-initiators vs current vs never users**: the paper's proposed contrast is defined at each trial's baseline; the conventional contrast is defined at each time during follow-up.

## Quotes

> The basic idea is using an observational study to emulate a hypothetical randomised trial by comparing initiators versus non-initiators of treatment. (Abstract, p. 70)

> To increase the number of initiators and cases, we applied the above approach to every month between January 2000 and November 2006. Thus, we emulated 83 'trials', each of them with a 1-month enrolment period. (p. 73)

> If we assume that all important confounders are included in the model, then the HR of 0.89 can be interpreted as the intention-to-treat average HR of CHD conditional on the confounders. (p. 76)

> Therefore, using contrasts based on current users is a gamble in which the investigators bet that the amount of selection bias introduced is less than the amount of confounding eliminated. (p. 86)

> Rather, this article demonstrated that the combination of subject-matter knowledge (to choose the potential confounders), high-quality data (electronic medical records with careful validation of the outcome of interest) and a sound methodology (emulation of 'trials') may overcome much confounding and selection bias. (p. 86)

> Our success, however, was not complete. (p. 87)

## Open Questions

- The early-follow-up HR above 1 is read as unmeasured confounding by undiagnosed disease; how much of the gap between the ITT analogue (0.89) and the trial estimate (0.72) does it explain compared with lower adherence?
- The authors used a robust variance because individuals recur across trials and describe the resulting CIs as "conservative"; how does it compare with the bootstrap and other variance estimators later studied for sequential trial emulation?
- The as-treated estimate depends on the chosen function of treatment history (0.79 with total duration, 0.88 with average duration); which function best matches what is known about statin pharmacology?

## Personal Notes

<!-- User's reflection zone. AI does not read or write this section (Convention 7). -->

<!--
## __ingest_review

Tier 1 light review (2026-10-06, drafted_by claude(claude-opus-5-5), ingest-only session):

1. Source-grounding: yes. Every claim cites a printed page, section, table or figure of the article; sources: holds the one citation_key.
2. Out-of-source: yes. Connections entries the paper does not cite (Keogh 2023, Hernán 2016, Dickerman 2020, Smith 2021, Hansford 2026, vault estimand/method/pitfall pages) are labelled as vault links. Refs 6, 7, 8, 9, 10 named in prose only (no vault page checked for Hernán 2008).
3. Term-drift: yes. Checked against "ITT vs Per-protocol", "As-treated analysis vs As-treated estimand" (the paper's as-treated is an analysis, a dose-response model, and its current-vs-never comparison "a common version of as-treated analysis"; kept as the paper's terms), "Sequential trial emulation vs Clone-censor-weight" (this is the sequential side: monthly trials, artificial censoring at deviation, pooled model, robust variance; the paper does not use the term "sequential trial emulation"; "sequence of non-randomised 'trials'" is its term), "Censoring vs Competing event" and "Informative vs Non-informative censoring" (artificial censoring "may be informative", handled by IP weights).
4. Common confusions: yes. Section present; row citations not required on source pages (v2.23).
5. Quantitative fidelity: yes. Abstract HRs 0.89 (0.73, 1.09), 0.84 (0.54, 1.30), 0.79 (0.41, 1.41), 1.31 (1.04, 1.66) matched against pdftotext -enc UTF-8 output and the Table 3/Table 4 renders. Table 3 and Table 4 transcribed from the PDF p. 15 and p. 16 renders (the layout text layer shifts their values one row). Table 1 values checked against the PDF p. 6 render. Flowchart numbers against the Figure 1 crop. Table 2 not transcribed.
6. Negation & qualification fidelity: yes. Kept: "If we assume that all important confounders are included", "assume no unmeasured confounding", "may be informative", "did not change materially", "not straightforward", "In most cases, it will be unclear", "may not have a causal interpretation" (as-treated, Section 4.3, paraphrased in Limitations as sensitivity to the dose-response function), "were not able to identify any potential instrument", "Our success, however, was not complete".
7. Causal vs associational language: yes. The paper's own "effect" / "benefit" language is kept with its stated conditions (no unmeasured confounding); "potential benefit" (abstract) and "suggests" are preserved.
8. Cross-page conflict: no conflict with an existing canonical page; the TrialEmulation entity page describes this paper only as absent from the vault, which this ingest changes; no ## Knowledge Conflict block.

Frontmatter (mantra):
- study_design methods-paper: the abstract opens "This article reviews methods for comparative effectiveness research using observational data" and presents the statin analysis "As an example"; TTE is the alternative (the paper is also a full emulation with results), left for audit. Sibling Keogh 2023 and Hernán 2016 pages use methods-paper.
- paradigm Robins: candidates Robins / hybrid. Methods are IP weighting of a (history-adjusted) marginal structural model, artificial censoring with IP weights, and pointers to g-estimation of structural models (refs 22-26, 32, 40, 41; Robins/Hernán); potential-outcome notation is not used; a signed causal DAG appears only in the Appendix (Figure A1) to explain the current-vs-never-users bias. Scope searched: whole article incl. Appendix. Sibling sequential-trial/TTE pages (Keogh 2023, Maringe 2020, Dickerman 2020, Hernán 2016) carry Robins. hybrid remains a defensible alternative because of the DAG appendix.
- estimand [ITT, per-protocol]: the Discussion proposes ITT as the first step and per-protocol and as-treated analyses as the second (p. 88); Table 3 reports all three. As-treated (2 years of use vs no use) is not in the enum; it is reported alongside and not encoded.
-->
