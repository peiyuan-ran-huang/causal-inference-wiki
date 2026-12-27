---
title: Inverse probability weighted estimation of risk under representative interventions in observational studies
type: source
tags:
  - IPW
  - MSM
  - g-formula
  - causal-inference
  - representative-interventions
  - random-dynamic-intervention
  - longitudinal
  - survival
  - observational
  - time-varying-treatment
  - g-methods
created: 2026-06-21
last_updated: 2026-12-27
status: cross-verified
sources:
  - young2018inverseprobabilityweighted
citation_key: young2018inverseprobabilityweighted
study_design: methods-paper
doi: 10.1080/01621459.2018.1469993
paradigm: Robins
audit_scope: facts-only
audited_on: 2026-06-21
audited_by: opus-confirming-audit-v1
cross_model_verified_by: codex(gpt-6)
cross_model_verified_on: 2026-12-27
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-27 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1080/01621459.2018.1469993](https://doi.org/10.1080/01621459.2018.1469993)

# Inverse probability weighted estimation of risk under representative interventions in observational studies

## TL;DR

This paper shows that inverse probability weighted (IPW) estimators of marginal structural models (MSMs), previously developed for deterministic static interventions on binary time-varying treatments, can be directly applied to estimate the risk under representative interventions — a class of random dynamic interventions on continuous time-varying treatments that maintain treatment within a prespecified range. The key insight is that the g-formula for risk under a representative intervention has an equivalent IPW representation that depends not on the distribution of treatment at each time but on the probability that treatment falls within the prespecified range given the measured past. The method is applied to estimate 28-year coronary heart disease (CHD) risk under lifestyle interventions in the Nurses' Health Study.

## Background

Researchers are often interested in estimating the effect on a health outcome of maintaining a continuous treatment within a prespecified range over time (e.g., "always exercise at least 30 minutes per day"). Many precise interventions could achieve this range. Taubman (2007), Taubman et al. (2008), and Picciotto et al. (2012) referred to one of them, with random draws from the observed distribution of treatment, as an example of a *representative intervention*. The paper states representative interventions more generally (p. 938): for a given subject, treatment in interval $`k`$ is randomly assigned from the observed distribution of treatment in interval $`k`$ among individuals who, in the observational study, (i) had the same treatment and confounder history the subject has under intervention and (ii) had treatment within the prespecified range. A representative intervention is a special case of a *random dynamic intervention* — an intervention under which treatment assignment is nondeterministic and may depend on a subject's measured past.

Prior work by Picciotto et al. (2012) estimated the effects of representative interventions via g-estimation of structural nested cumulative failure time models (SNCFTMs). This paper develops an alternative approach based on IPW of MSMs. The result was previously noted by Taubman (2007) and Taubman et al. (2008), and by Stitelman, Hubbard, and Jewell (2010) for the special case of a point treatment. The formalization of the present paper generalizes to the setting where treatment and confounders vary over time (p. 938).

## Methods

### Intervention taxonomy

The paper classifies interventions on a continuous time-varying treatment $`A_k`$ along two dimensions:

- **Deterministic vs. random**: deterministic if the intervention density $`f^{\text{int}}(a_k | \bar{l}_k, \bar{a}_{k-1}, \bar{Y}_k = 0)`$ may only equal zero or one for all $`k`$ and $`(\bar{a}_k, \bar{l}_k)`$; random otherwise.
- **Static vs. dynamic**: static if the intervention density does not depend on $`\bar{l}_k`$ for any $`k`$; dynamic otherwise.

Four examples are given (using daily exercise with range "at least 30 minutes"):

1. **Deterministic static**: assign exactly 30 min/day to all subjects in all intervals.
2. **Deterministic dynamic**: assign 60 min if BMI < 25 kg/mm$`^3`$ (so printed in the source — an apparent typographical error for the conventional BMI unit kg/m²); assign 30 min otherwise.
3. **Random static**: assign 30 min with probability 0.8, 60 min with probability 0.2, regardless of covariates.
4. **Random dynamic (representative intervention)**: assign treatment randomly from the observed conditional distribution of treatment among those with the history the subject has under intervention who exercised at least 30 min/day. Formally: $`f^{\text{int}}(a_k | \bar{l}_k, \bar{a}_{k-1}, \bar{Y}_k = 0) = f^{\text{obs}}(a_k | R_k = 1, \bar{l}_k, \bar{a}_{k-1}, \bar{Y}_k = 0)`$, where $`R_k = I(A_k \in \mathcal{A}'_k)`$ is the indicator that treatment is within the prespecified range, $`\mathcal{A}'_k`$ being the subset of the support $`\mathcal{A}_k`$ of $`A_k`$ that contains only values within that range.

### Key theoretical result

The g-formula (Robins 1986) with the intervention density of a representative intervention (Equation 7 in the paper) has an equivalent representation in terms of discrete-time hazards (Equation 8). The proof relies on the positivity condition alone; if consistency and exchangeability hold as well, both expressions, taken at $`\bar{r} = \bar{1}`$, identify the counterfactual risk under the representative intervention (p. 941):

```math
\sum_v \sum_{k=0}^{K} \lambda_k^{\bar{r}}(v) \prod_{j=0}^{k-1} [1 - \lambda_j^{\bar{r}}(v)] f(v)
```

where $`\lambda_k^{\bar{r}}(V) = E[Y_{k+1}(1-Y_k) W_k^{\bar{r}} | V] / E[(1-Y_k) W_k^{\bar{r}} | V]`$ (the counterfactual discrete-time hazard conditional on baseline covariates $`V`$) and $`W_k^{\bar{r}} = \prod_{j=0}^{k} I(R_j = r_j) / f(R_j | \bar{L}_j, \bar{A}_{j-1}, \bar{Y}_j = 0)`$.

The critical insight is that $`W_k^{\bar{r}}`$ depends on $`f(R_j | \bar{L}_j, \bar{A}_{j-1}, \bar{Y}_j = 0)`$ — the probability that treatment is within (or outside) the prespecified range given the measured past — rather than on the full continuous treatment density $`f^{\text{obs}}(a_k | \bar{l}_k, \bar{a}_{k-1}, \bar{Y}_k = 0)`$. This makes IPW estimation computationally simple, using the same pooled logistic regression machinery developed for binary treatments under deterministic static interventions.

### MSM specification and IPW estimation algorithm

The paper specifies an MSM (Equation 12) for the discrete-time hazard conditional on baseline covariates $`V`$. The equality holds at the true value $`\psi = \psi^*`$, $`h`$ is a known inverse link function constrained between zero and one (the expit function in Equation 18), and it is under exchangeability that the equation is an MSM (p. 942):

```math
h\{\gamma(k, \bar{r}_k, V; \psi)\} = E[Y_{k+1}(1-Y_k)W_k^{\bar{r}} | V] / E[(1-Y_k)W_k^{\bar{r}} | V]
```

The IPW estimation algorithm proceeds as:

1. Fit a pooled logistic regression model for $`\Pr[R_k = 1 | \bar{L}_k, \bar{A}_{k-1}, \bar{Y}_k = 0; \alpha]`$ (the denominator of the compound treatment weight).
2. Attach compound treatment weights to each subject-interval line.
3. Fit a weighted pooled logistic regression with dependent variable $`Y_{k+1}`$ and independent variables as functions of $`(k, \bar{R}_k, V)`$.

Stabilized weights are constructed using a numerator model $`\Pr[R_k = 1 | \bar{R}_{k-1}, V, Y_k = 0; \alpha^{\text{num}}]`$ to reduce weight variability.

### Relationship to standard IPW for static binary treatments

The estimation algorithm is equivalent to the widely used approach of Hernán, Brumback, and Robins (2000) for deterministic static interventions on binary time-varying treatments, with three one-to-one replacements: (i) replace $`\bar{R}_K`$ with $`\bar{A}_K`$, (ii) replace $`\bar{r}_K`$ with $`\bar{a}_K`$, (iii) replace $`\bar{W}_K = (\bar{L}_K, \bar{A}_{K-1})`$ with $`\bar{L}_K`$.

### Variance estimation

Unlike the g-formulas of some other random dynamic interventions (e.g., "shift" interventions of Díaz Muñoz and van der Laan 2012, or "threshold interventions" of Taubman et al. 2009 — both defined by a function of the observed treatment density; for the second the paper cites Young, Hernán, and Robins 2014), the g-formula (Equation 7) characterized by the representative intervention density (Equation 6) is *not* a function of the nuisance parameter $`f(R_j | \bar{L}_j, \bar{A}_{j-1}, \bar{Y}_j = 0)`$. Therefore, the standard robust sandwich variance estimator for $`\hat{\psi}`$, which uses Equation 23 to estimate the variance of the estimating function, is asymptotically conservative, provided the compound treatment model is correctly specified (van der Laan and Robins 2002). This contrasts with the result of Haneuse and Rotnitzky (2013) showing that, for IPW estimators of the effects of random dynamic interventions, variance estimators that fail to account for estimation of nuisance parameters can be anti-conservative; they show that this may occur when the intervention density depends on the observed treatment density (p. 943).

## Identification

The paper states three identifying conditions for a deterministic regime $`g`$ and each $`k = 0, \ldots, K`$; given that they hold for all deterministic regimes, the g-formula gives the risk under a user-chosen intervention density, of which a representative intervention is a special case (p. 940):

1. **Consistency**: If $`\bar{A}_k = \bar{A}_k^g`$ then $`\bar{Y}_{k+1} = \bar{Y}_{k+1}^g`$ and $`\bar{L}_{k+1} = \bar{L}_{k+1}^g`$.
2. **Exchangeability** (no unmeasured confounders): $`(Y_{k+1}^g, \ldots, Y_{K+1}^g) \perp\!\!\!\perp A_k | \bar{L}_k = \bar{l}_k, \bar{A}_{k-1} = \bar{a}_{k-1}^g, Y_k = 0`$. The paper notes this condition is "expected to hold in an experiment where the treatment $`A_k`$ is physically randomized at each $`k`$ possibly depending on treatment and covariate history $`(\bar{L}_k, \bar{A}_{k-1})`$" but is "not, however, guaranteed to hold in an observational study and cannot be empirically examined."
3. **Positivity**: $`f_{\bar{A}_{k-1}, \bar{L}_k, Y_k}(\bar{a}_{k-1}^g, \bar{l}_k, 0) \neq 0 \Rightarrow f^{\text{obs}}(a_k^g | \bar{l}_k, \bar{a}_{k-1}^g, \bar{Y}_k = 0) > 0`$ w.p.1.

The paper also discusses a stronger **Joint Exchangeability Assumption** (Equation 11), under which the g-formula (Equation 7) for $`\bar{r} = \bar{1}`$ may also identify the risk under a *partial* representative intervention (where subjects whose natural treatment value is within range are not intervened upon). The paper writes this stronger condition following Richardson and Robins (2013) (p. 941).

## Results

The method is applied to the Nurses' Health Study to estimate 28-year coronary heart disease (CHD) risk under five lifestyle representative interventions. Never smoking is a special case: its range contains a single value, so that it is equivalent to a static deterministic intervention (p. 944). The analytic cohort was n = 78,743 participants who returned the 1982 questionnaire and had no prior history of CHD, followed over $`K + 1 = 14`$ biennial intervals (28 years). During follow-up, 4% of subjects had a recorded CHD event, 26% were censored due to incomplete follow-up (after an average follow-up of 10 years), and 14% died of a competing risk.

The estimated 28-year CHD risk under the natural course was 5.0% (95% CI 4.8, 5.2). Each individual representative intervention was estimated to reduce or leave unchanged the CHD risk relative to the natural course: never smoke 4.2% (RR 0.8), exercise ≥ 30 min/day 4.3% (RR 0.9), diet in the top two quintiles 5.0% (RR 1.0), and consume ≥ 5 g/day alcohol 5.0% (RR 1.0). The joint intervention (all four behaviors) yielded the lowest estimated risk, 3.9% (RR 0.8). These estimates (Table 2) are based on stabilized weights truncated at the 99th percentile (p. 944). Full point estimates, 95% confidence intervals (based on 500 bootstrap samples), weight distributions, and truncation/model-choice sensitivity analyses are tabulated in the `## Figures` section below (Tables 1–4). The parametric g-formula estimate of the natural-course risk agreed with the IPW estimate (5.0%); a nonparametric estimate, valid under the more restrictive assumption of "no selection bias" due to censoring (Table 4 note, p. 945), was 4.9%.

## Figures

### Table 1 (p. 945)

Summary of the distribution of stabilized weights prior to truncation used in construction of the five IPW behavioral intervention risk estimates presented in Table 2.

| Intervention | Mean | Max | Median | 95th Percentile | 99th Percentile |
|---|---|---|---|---|---|
| 1 Never smoke | 1.3 | 9 × 10⁴ | 0.96 | 1.5 | 2.2 |
| 2 Exercise ≥ 30 min/day | 1.0 | 1 × 10² | 0.95 | 1.7 | 2.9 |
| 3 Diet in top two quintiles | 1.0 | 1 × 10² | 0.91 | 2.2 | 4.6 |
| 4 Consume ≥ 5 g/day alcohol | 1.0 | 7 × 10¹ | 0.95 | 1.6 | 3.2 |
| 5 Joint 1–4 | 1.2 | 3.0 × 10⁴ | 0.85 | 2.6 | 6.1 |

### Table 2 (p. 945)

IPW estimates of risk by 28-year follow-up in the Nurses' Health Study under representative interventions consistent with interventions 1–5. Risk ratios (RRs) are constructed relative to the natural course and 95% confidence intervals based on 500 bootstrap samples.

| Intervention | Risk (%) | 95% CI | RR | 95% CI |
|---|---|---|---|---|
| 0 Natural course | 5.0 | 4.8, 5.2 | 1 | — |
| 1 Never smoke | 4.2 | 4.0, 4.4 | 0.8 | 0.8, 0.9 |
| 2 Exercise ≥ 30 min/day | 4.3 | 3.7, 4.9 | 0.9 | 0.7, 1.0 |
| 3 Diet in top two quintiles | 5.0 | 4.5, 5.5 | 1.0 | 0.9, 1.1 |
| 4 Consume ≥ 5 g/day alcohol | 5.0 | 4.5, 5.6 | 1.0 | 0.9, 1.1 |
| 5 Joint 1–4 | 3.9 | 3.0, 4.8 | 0.8 | 0.6, 0.9 |

### Table 3 (p. 945)

Sensitivity of IPW estimates of 28-year CHD risk under the five behavioral interventions to different truncation levels.

| Intervention | 99th Percentile | 95th Percentile | Fixed value 10 |
|---|---|---|---|
| 1 Never smoke | 4.2 | 4.2 | 4.2 |
| 2 Exercise ≥ 30 min/day | 4.3 | 4.3 | 4.3 |
| 3 Diet in top two quintiles | 5.0 | 4.7 | 5.1 |
| 4 Consume ≥ 5 g/day alcohol | 5.0 | 4.8 | 5.2 |
| 5 Joint 1–4 | 3.9 | 3.5 | 4.1 |

### Table 4 (p. 945)

Sensitivity to model choices: empirical comparison of estimates of 28-year CHD risk under the five behavioral interventions using IPW under different choices of $`\gamma_1(k, \bar{R}_k, V; \psi_1)`$ in the model (26) and using the parametric g-formula indexed by a representative intervention.

| Intervention | MSM 1 | MSM 2 | MSM 3 | MSM 4 | Parametric g-formula |
|---|---|---|---|---|---|
| 1 Never smoke | 4.2 | 4.1 | 4.1 | 4.0 | 4.2 |
| 2 Exercise ≥ 30 min/day | 4.3 | 4.8 | 4.8 | 4.9 | 4.3 |
| 3 Diet in top two quintiles | 5.0 | 4.9 | 5.1 | 5.1 | 4.6 |
| 4 Consume ≥ 5 g/day alcohol | 5.0 | 4.9 | 4.9 | 4.8 | 4.4 |
| 5 Joint 1–4 | 3.9 | 4.1 | 4.2 | 4.6 | 3.0 |

Notes on MSM specifications (from paper's Table 4 footnotes):

- MSM 1: $`\gamma_1(k, \bar{R}_k, V; \psi_1) = \psi_{11}R_k + \psi_{12}R_{k-1}`$ as defined by Equation (27), used in Table 2; for the joint intervention, a sum of four terms of this form, one for each behavior, takes its place (Section 6.3).
- MSM 2: $`\gamma_1(k, \bar{R}_k, V; \psi_1) = \psi_{11}R_k + \psi_{12}\text{cumavg}(\bar{R}_{k-1})`$ where $`\text{cumavg}(\bar{R}_{k-1}) = \sum_{m=0}^{k-1} R_m / k`$ if $`k > 0`$ and zero otherwise.
- MSM 3: MSM 2 plus $`\psi_{13}^{\mathsf{T}}V_{\text{sub}}R_k + \psi_{14}^{\mathsf{T}}V_{\text{sub}}\text{cumavg}(\bar{R}_{k-1})`$ where $`V_{\text{sub}}`$ is a subset of baseline covariates $`V`$.
- MSM 4: MSM 2 plus $`\psi_{13}^{\mathsf{T}}g(k)R_k + \psi_{14}^{\mathsf{T}}g(k)\text{cumavg}(\bar{R}_{k-1})`$, with $`g(k)`$ the vector of the interval indicators $`I(k = 0), \ldots, I(k = 13)`$ (defined in Section 6.2, not in the footnote).

The parametric g-formula estimate of the natural course risk by 28 years was the same as that obtained via IPW (5.0%) as described in Appendix E. A nonparametric estimate of this risk, valid under the more restrictive assumption of "no selection bias" due to censoring, was 4.9%.

## Limitations

1. The paper gives the IPW estimator $`\hat{\psi}`$ as consistent and asymptotically normal if the MSM and the model for the denominator of the weights are correctly specified (p. 942); the approach is subject to bias due to model misspecification (p. 941). The authors note that "saturated models will not be practical" and misspecification of the MSM may introduce bias (Section 5.1 Remark).

2. The parametric g-formula alternative can be computationally intensive and may be especially prone to bias due to model misspecification. Some misspecification can be guaranteed in typical longitudinal settings when the null is true, the **g-null paradox** (Robins and Wasserman 1997): if the g-formula nonparametrically identifies the risk, the measured time-varying confounders are themselves affected by past treatment, and the null hypothesis of no time-varying treatment effect is true, it is not possible to correctly characterize the components of the g-formula with parsimonious parametric models.

3. In the face of extreme estimated weights, the sampling distribution of the IPW estimator "can be skewed and highly variable" (p. 941). In the application, very few subjects actually follow the joint intervention (intervention 5) at any time (p. 946): the percentage of surviving subjects with behaviors consistent with the prespecified ranges ranged between only 0% and 6% across follow-up intervals (compared with 72%–95%, 13%–21%, 1%–54%, and 28%–35% for the individual interventions 1–4, respectively).

4. For some exposures not measured in all intervals, covariate values were carried forward from the last interval of actual measurement, which may result in unmeasured confounding. For exposures not measured in all intervals, "our effect estimates cannot be interpreted in terms of sustained interventions but rather interventions that occur at times in which the exposure is measured" (p. 944).

5. The joint intervention risk estimates showed greater sensitivity to arbitrary implementation choices (MSM functional form, weight truncation) compared with individual interventions, and greater differences between IPW estimation and the parametric g-formula. The authors add that for the joint intervention both the parametric g-formula and the IPW estimator rely most heavily on extrapolation, as very few subjects follow it at any time (p. 946).

6. A representative intervention "depends on the distribution of the observational data under analysis" (Section 1, p. 938): it assigns treatment according to the observed distribution among those with the treatment and confounder history the subject has under intervention and treatment within range; of the exercise example the paper says that it is "defined by characteristics of the observational study" (Section 3, p. 939). The paper states this as a property, not as a limitation; that the estimand is therefore study-specific rather than universally transportable is this page's inference.

## Connections

- [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) (uses) — this paper extends the IPW/MSM framework of What If Ch12 to representative (random dynamic) interventions on continuous treatments
- [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md) (uses) — the g-formula (Robins 1986) is the identification backbone; this paper derives its equivalent IPW representation and compares the IPW estimates with those of the parametric g-formula
- [src-hernan-2020-what-if-ch19-time-varying-treatments](src-hernan-2020-what-if-ch19-time-varying-treatments.md) — the application involves time-varying treatments and time-varying confounders
- [src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments](src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments.md) — the effects of representative interventions are estimated with methods of the g-methods family (g-formula, IPW of MSMs, g-estimation of SNCFTMs)
- [src-mcgrath-2020-gformula-r-package-parametric-g-formula](src-mcgrath-2020-gformula-r-package-parametric-g-formula.md) — this wiki's link: the gfoRmula R package (not named in the main article; the supplement was not checked) implements the parametric g-formula, one of the alternative estimators discussed
- [src-keogh-2023-sequential-trials-and-msm](src-keogh-2023-sequential-trials-and-msm.md) — related methodological work on MSMs for sustained treatment strategies
- [ip-weighting](../methods/ip-weighting.md) (uses) — this paper extends standard IP weighting to the representative intervention setting
- [consistency](../assumptions/consistency.md) (assumes) — consistency is one of the three identifying assumptions

## Common confusions

- **Identification vs Estimation** (Disambiguation Dictionary): This paper carefully separates the *identification* step (Section 4, showing that the g-formula identifies the risk under a user-chosen intervention on treatment, given that consistency, exchangeability, and positivity hold for all deterministic interventions, p. 940) from the *estimation* step (Section 5, developing the IPW estimator based on parametric models for the weight denominator and the MSM). The identification result is nonparametric; model misspecification is an estimation concern, not an identification concern.

- **Estimand vs Estimator vs Estimate** (Disambiguation Dictionary): In the terms of this row, the paper has an estimand (the counterfactual risk under a representative intervention, identified by the g-formula), an estimator (the IPW algorithm based on weighted pooled logistic regression of an MSM), and estimates (the 28-year CHD risk percentages reported in Table 2). The MSM (Equation 12) is a model for the discrete-time hazard conditional on $`V`$, from which the risk is computed (Equation 13); its misspecification may introduce bias (p. 942).

- **Conditional vs Marginal effect measure** (Disambiguation Dictionary): The IPW estimator targets a marginal (population-level) risk under the representative intervention, but the MSM can incorporate baseline covariates $`V`$ to give conditional hazards. The authors note a practical trade-off for their setting, in which effect modification by $`V`$ is not of primary interest: including more covariates in $`V`$ will tend to reduce the variability of the stabilized weights in finite samples, generally at the expense of an increased risk of bias due to model misspecification, particularly when the choice of $`V`$ is high-dimensional (Section 5.2).

- **Static vs dynamic vs random/representative interventions**: This paper classifies interventions in two dimensions (deterministic/random × static/dynamic), one more than the static-vs-dynamic distinction has. A representative intervention is random and dynamic (with a range of a single value it is equivalent to a static deterministic one, p. 944) — it assigns treatment from the *observed* distribution among those with the treatment and confounder history the subject has under intervention and treatment within range, which is nondeterministic (random) and may depend on the subject's measured past (dynamic). This is distinct from a deterministic dynamic regime (which assigns a single value depending on covariates) and from a deterministic static regime (which assigns a value in each interval regardless of covariates). This taxonomy is not a standard Disambiguation Dictionary pair but is central to understanding the paper's contribution.

## Quotes

> "Researchers are often interested in using observational data to estimate the effect on a health outcome of maintaining a continuous treatment within a prespecified range over time, for example, 'always exercise at least 30 minutes per day.' There may be many precise interventions that could achieve this range. In this article, we consider representative interventions." (p. 938)

> "A representative intervention is a special case of a random dynamic intervention which is an intervention under which treatment assignment is nondeterministic and may depend on a subject's measured past." (p. 938)

> "[W]e show that the risk under a representative intervention on a time-varying continuous treatment can be consistently estimated via computationally simple IPW methods traditionally used for deterministic static (i.e., 'nonrandom' and 'nondynamic') interventions for binary treatments." (p. 938)

> "The exchangeability condition (3) is expected to hold in an experiment where the treatment $`A_k`$ is physically randomized at each $`k`$ possibly depending on treatment and covariate history $`(\bar{L}_k, \bar{A}_{k-1})`$. This condition is not, however, guaranteed to hold in an observational study and cannot be empirically examined. Exchangeability is sometimes referred to as the assumption of 'no unmeasured confounders' and $`\bar{L}_k`$ the 'measured confounder history through $`k`$.'" (p. 940)

> "[T]he proposed IPW estimator follows directly from the identification result that the g-formula (Robins 1986) for risk had, contrary to fact, all subjects followed a representative intervention has an equivalent IPW representation that does not depend on the distribution of treatment at each time but, instead, on the probability that treatment at each time is within the prespecified range given the measured past." (p. 938)

> "In contrast to classical results for IPW estimators of the effects of deterministic static interventions, Haneuse and Rotnitzky (2013) recently showed that variance estimators for IPW estimators of the effects of random dynamic interventions that fail to account for estimation of nuisance parameters can be anti-conservative." (p. 943)

## Personal Notes

_(user reflection space — not AI-written)_

## Open Questions

1. How does the representative intervention framework relate to the modified treatment policies of Díaz Muñoz and van der Laan (2012) and Haneuse and Rotnitzky (2013)? The paper notes these are distinct classes of random dynamic interventions with different variance estimation properties — but a systematic comparison of the estimands and their practical interpretation would be valuable.

2. The paper's Remark (Section 4) mentions that under the stronger Joint Exchangeability Assumption (11), the g-formula for $\bar{r} = \bar{1}$ may *also* identify the risk under a *partial* representative intervention (Richardson and Robins 2013; Young, Hernán, and Robins 2014). How common is this stronger assumption in practice, and when would the partial representative intervention be preferred?

3. What is the practical guidance for choosing between IPW of MSMs and the parametric g-formula for representative interventions, especially for joint interventions where the two approaches diverge substantially (Table 4, intervention 5)?

## Wiki Log

- 2026-06-22 — Cross-model re-verify (option-B concurrent-batch re-pass; `/cross-verify`, verifier codex(gpt-5.5)). §Quotes — a blockquote that stitched the introduction's opening clause to the abstract's tail (matching no single source sentence verbatim) was replaced with the **introduction's verbatim sentence**: "A representative intervention is a special case of a random dynamic intervention which is an intervention under which treatment assignment is nondeterministic and may depend on a subject's measured past." (p. 938). Round-2 reconverged (remaining flags all REFUTED: straight-vs-curly/single-vs-double quote glyphs, LaTeX math typography in another quote, and a defensible Remark locator). Report: `_meta/audit-reports/2026-06-22-reverify-b-option-b.md`. Stays `ai-verified`.
- 2026-06-23 [hardening-sweep]: H1 inward-hardening ADR-0009 3-finder sweep (red-line 2 main-agent independent re-verification vs raw PDF extract). **0 finder candidates → swept clean**; no change, no stale-reverify. Consolidated report `_meta/audit-reports/2026-06-23-hardening-sweep-h1-consolidated-clean.md`. Stays `ai-verified`.

4. The application used 14 biennial intervals (28-year follow-up). How sensitive are the results to the choice of interval width, and does the representative intervention concept generalize naturally to continuous-time settings?
