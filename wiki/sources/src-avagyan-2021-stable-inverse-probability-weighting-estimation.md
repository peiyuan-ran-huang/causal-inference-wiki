---
title: "Stable Inverse Probability Weighting Estimation for Longitudinal Studies"
type: source
tags:
  - IPW
  - MSM
  - longitudinal
  - weight-stability
  - time-varying-treatment
  - ATE
  - causal-inference
  - CBPS
  - calibration-estimation
  - propensity-score
  - AIPW
created: 2026-06-06
last_updated: 2026-12-29
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-10
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources:
  - avagyan2021stableinverseprobability
citation_key: avagyan2021stableinverseprobability
study_design: methods-paper
doi: 10.1111/sjos.12542
paradigm: Robins
estimand: ATE
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1111/sjos.12542](https://doi.org/10.1111/sjos.12542)

# Stable Inverse Probability Weighting Estimation for Longitudinal Studies

**Avagyan V, Vansteelandt S.** *Scandinavian Journal of Statistics.* 2021;48(3):1046-1067. doi:10.1111/sjos.12542

## TL;DR

Proposes a new estimating-equation-based approach (called SEAVE -- Stable Estimand AdaptiVE IPW estimation) for fitting the propensity score nuisance parameters in inverse probability weighting (IPW) estimators for longitudinal studies. The method uses calibration equations that enforce covariate balancing conditions between treated and whole-sample covariate means, producing more stable inverse probability weights than standard maximum likelihood estimation (MLE) or the covariate balancing propensity score (CBPS). A key distinguishing feature is that the estimating equations adapt to the target estimand: different equations are solved depending on whether the target is $`E(Y^1)`$ or $`E(Y^0)`$, which ensures weight stability for the specific counterfactual mean being estimated.

## Background

Inverse probability weighting (IPW) is widely used in causal inference to adjust for confounding or selection in both cross-sectional and longitudinal observational studies (Hernán & Robins, 2006). IPW assigns each subject a weight equal to the inverse of the conditional probability of their observed treatment given covariates. This requires fitting a propensity score model -- typically via maximum likelihood estimation (MLE) of a logistic regression model (p. 1047).

Despite its popularity, IPW has important drawbacks. The method is sensitive to the estimation method for the propensity score: MLE-based propensity scores can produce highly volatile and unstable weights, especially when some treated subjects have very low estimated probability of treatment given their covariates (Kang & Schafer, 2007; Ridgeway & McCaffrey, 2007; Zubizarreta, 2015). These unstable weights substantially increase finite-sample bias and variance of the weighted estimators (Robins et al., 2007; Seaman & White, 2013). The instability problem is "especially problematic in longitudinal studies, where inverse probability weights are often accumulated as a product of inverse weights across time" (p. 1047).

Several methods have been proposed for stable weight estimation in fixed time-period (point treatment) studies: entropy balancing (Hainmueller, 2012), covariate balancing propensity score (CBPS; Imai & Ratkovic, 2014), stable balancing weights (SBW; Zubizarreta, 2015), covariate association eliminating weights (Yiu & Su, 2018). However, "[r]elatively few have been designed for longitudinal studies" (p. 1047) -- exceptions include Han (2016) and Kallus & Santacatterina (2018). The paper positions its contribution as filling this gap by extending calibration estimation ideas from the survey sampling literature (Deville & Sarndal, 1992) to the longitudinal causal inference setting.

## Methods

### Target estimand

The paper targets the estimation of the **counterfactual mean** $`\phi = E(Y^{\bar{r}})`$ under a chosen treatment regime $`\bar{r} = (r_0, \ldots, r_T)`$ in a longitudinal setting with $`T+1`$ time periods (pp. 1048-1049). The abstract frames this as "estimation of the average effect of time-varying dichotomous exposure on outcome" (p. 1046). In the MSM extension (Section 6), the target becomes the MSM coefficients $`\rho = (\rho_0, \ldots, \rho_{T+1})`$ parameterizing $`E(Y^{\bar{r}}) = \rho_0 + \sum_{t=0}^{T} \rho_{t+1} r_t`$ (p. 1060).

### Standard IPW estimation (Section 2)

For the **point treatment** case: $`R_i`$ is binary treatment, $`X_i`$ is a $`p`$-dimensional covariate vector, $`Y_i`$ is the outcome, and $`Y^r`$ is the potential outcome under treatment $`r`$. The propensity score model is $`P(R = 1 | X) = \pi(\gamma; X)`$, with unknown nuisance parameter $`\gamma`$. The Horvitz-Thompson IPW estimator of $`\mu = E(Y^r)`$ is (Equation 1, p. 1048):

```math
\hat{\mu}_{\text{IPW}}(\hat{\gamma}) = \frac{1}{n} \sum_{i=1}^{n} \frac{I(R_i = r) Y_i}{\hat{\pi}^r(1 - \hat{\pi})^{1-r}}
```

For the **longitudinal** case: $`R_{t,i}`$ is binary treatment at time $`t`$, $`X_{t,i}`$ is the covariate vector at time $`t`$, and the IPW estimator of $`\phi = E(Y^{\bar{r}})`$ involves the product of time-specific inverse probability weights (Equation 2, p. 1049):

```math
\hat{\phi}_{\text{IPW}}(\hat{\eta}) = \frac{1}{n} \sum_{i=1}^{n} \frac{I(R_{0,i} = r_0) \cdots I(R_{T,i} = r_T) Y_i}{\hat{\pi}_{0,i}^{r_0}(1 - \hat{\pi}_{0,i})^{1-r_0} \cdots \hat{\pi}_{T,i}^{r_T}(1 - \hat{\pi}_{T,i})^{1-r_T}}
```

The paper emphasizes that "[t]he choice of estimation method for the nuisance parameters can drastically affect the performance" (p. 1049) because MLE does not guarantee stability of the product weights.

### Proposed methodology: SEAVE (Section 3)

**Fixed time period case (Section 3.1)**: For estimating $`\gamma`$ in the propensity score $`\pi(\gamma; X) = \text{expit}(\gamma'(1, X')')`$, the authors propose solving a system of $`p + 1`$ estimating equations (Equation 3, p. 1049):

```math
0 = \sum_{i=1}^{n} \left(1 - \frac{I(R_i = r)}{\pi^r(\gamma, X_i)(1 - \pi(\gamma, X_i))^{1-r}}\right) (1, X_i')'
```

These are called **calibration equations** because they originate from the survey sampling literature on calibration weighting (Deville & Sarndal, 1992; Kott & Liao, 2012; Wu, 2003).

Three key properties of these estimating equations (p. 1050):

1. **Efficiency and robustness**: When the outcome mean is linear in $`X`$ (i.e., $`E(Y | R = r, X) = m(\beta_r, X) = \beta_r'(1, X')'`$), the IPW estimator using these calibration-derived weights equals the augmented IPW (AIPW) estimator, which is doubly robust (DR) -- consistent if either the propensity score or the outcome model is correctly specified (Scharfstein et al., 1999).

2. **Weight stability**: The estimating equations impose two constraints: (a) the sum of inverse weights for treated subjects equals the sample size $`n`$, i.e., $`\sum_{i=1}^{n} \frac{R_i}{\pi(\hat{\gamma}, X_i)} = n`$; and (b) the weighted average of covariates for treated subjects equals the sample average, i.e., $`\sum_{i=1}^{n} \frac{R_i}{\pi(\hat{\gamma}, X_i)} X_i = \sum_{i=1}^{n} X_i`$. These are covariate balancing conditions.

3. **Estimand-adaptive**: Crucially, depending on whether the target is $`E(Y^1)`$ or $`E(Y^0)`$, different estimating equations are solved (Equations 4 vs 5, p. 1049). This ensures stability of weights specifically for the estimand being targeted -- a feature the authors highlight as distinguishing SEAVE from other approaches.

**Longitudinal case (Section 3.2)**: The proposal is extended to logistic propensity score models $`\pi_t(\gamma_t; \bar{X}_t) = \text{expit}(\gamma_t'(1, \bar{X}_t')')`$ with time-varying parameters $`\gamma_0, \ldots, \gamma_T`$. The system of estimating equations (Equation 6, p. 1050-1051) enforces stability at each time point by requiring inverse probability weights at each period to satisfy calibration conditions. For the regime $`\bar{r} = (1, \ldots, 1)`$, taken for simplicity, these equations ensure (p. 1051):

- At any time point $`t = 0, \ldots, T`$, the sum of the cumulative inverse weights equals $`n`$ (Equation 7, p. 1051):

```math
\sum_{i=1}^{n} \frac{R_{0,i} \cdots R_{t,i}}{\hat{\pi}_{0,i} \cdots \hat{\pi}_{t,i}} = n
```

- Covariate balancing conditions hold at each time point $`t > 0`$ (Equation 8, p. 1051):

```math
\sum_{i=1}^{n} \frac{R_{0,i} \cdots R_{t,i}}{\hat{\pi}_{0,i} \cdots \hat{\pi}_{t,i}} X_{k,i} = \sum_{i=1}^{n} \frac{R_{0,i} \cdots R_{t-1,i}}{\hat{\pi}_{0,i} \cdots \hat{\pi}_{t-1,i}} X_{k,i}
```

for the set of covariates $`X_k`$ at time point $`k = 0, \ldots, t`$.

**Remark 1** (p. 1052): When the number of time periods is large, it is likely that some historical covariates cannot be included. A set $`W_t`$, containing $`X_t`$ and a subset of the covariates in $`\bar{X}_{t-1}`$, can be used instead, with the propensity score model $`P(R_t = 1 | W_t, \bar{R}_{t-1}) = \pi_t^*(\gamma_t^*, W_t)`$.

**Remark 2** (p. 1055): When convergence is not attained for SEAVE's estimating equations, the authors recommend penalizing the estimating function with a ridge penalty $`\epsilon \gamma_t`$ where $`\epsilon`$ is a small positive value (e.g., $`\epsilon = 0.001`$).

### Connection to AIPW

The IPW estimator using SEAVE weights equals the AIPW estimator when the outcome model is linear at each time $`t`$ -- specifically, $`E(Y | \bar{R}_T = \bar{r}, \bar{X}_T) = \beta'_{T,\bar{r}}(1, \bar{X}'_T)'`$ and $`E(m_{t+1} | \bar{R}_t = \bar{r}_t, \bar{X}_t) = \beta'_{t,\bar{r}_t}(1, \bar{X}'_t)'`$ for each $`t = 0, \ldots, T-1`$ (p. 1051). The AIPW estimator is doubly robust and locally efficient. The SEAVE approach thus provides inverse probability weights that are not only stable but also yield the efficient estimator when the outcome model is linear.

### Extension to marginal structural models (Section 6)

For MSMs of the form $`E(Y^{\bar{r}}) = \rho_0 + \sum_{t=0}^{T} \rho_{t+1} r_t`$, the weights $`w_i(\bar{r}, \bar{X}_{T,i}) = \prod_{t=0}^{T} \frac{1}{\hat{\pi}_{t,i}^{r_t}(1 - \hat{\pi}_{t,i})^{1-r_t}}`$ are obtained for each feasible treatment regime $`\bar{r}`$ separately. The MSM coefficients $`\hat{\rho}`$ are estimated via weighted least squares (p. 1061).

### Comparison with existing methods (Section 4)

- **CBPS** (Imai & Ratkovic, 2014): Balances a function $`f(X)`$ between treated and control groups, solving $`0 = \sum_{i=1}^{n} \left(\frac{R_i}{\pi(\gamma, X_i)} - \frac{1 - R_i}{1 - \pi(\gamma, X_i)}\right) f(X_i)`$ (Equation 11, p. 1052). SEAVE's equations additionally ensure the weighted averages equal the **sample** averages. Under CBPS with $`f(x) = (1, x')'`$, the first moments are balanced between treated and control, but not necessarily equal to the sample average.

- **SBW** (Zubizarreta, 2015): Directly estimates weights via convex optimization, simultaneously minimizing variance and balancing covariates under a tolerance. Designed for fixed time-period settings only.

- **Han (2016)**: Calibrated estimating equations for longitudinal studies with dropout, targeting AIPW efficiency rather than weight stability directly. Unlike SEAVE, requires estimation of $`E(Y | \bar{X}_{t-1})`$ and calibrated propensity scores are not guaranteed to lie in $`(0, 1)`$.

- **KOW** (Kallus & Santacatterina, 2018): Kernel optimal weighting for MSMs, directly estimating inverse weights via quadratic optimization balancing time-dependent confounders with kernels while controlling the precision of the MSM.

## Identification

The paper relies on the following identifying assumptions (stated explicitly pp. 1048-1049):

- **Sequential exchangeability** (sequential randomization): At each time point $`t`$, the potential outcome $`Y^{\bar{r}}`$ is conditionally independent of the treatment $`R_t`$ given the history of covariates and prior treatments -- formally, $`Y^{\bar{r}} \perp\!\!\!\perp R_t \mid \bar{X}_t, \bar{R}_{t-1} = \bar{r}_{t-1}`$ for $`\bar{r}_t = (r_0, \ldots, r_t)`$ where $`r_j \in \{0, 1\}`$ for $`j = 0, \ldots, t`$. The paper calls this "the assumption of sequential randomization" (p. 1048), citing Robins (1986, 1999).

- **No unmeasured confounding** (point treatment case): $`Y^r \perp\!\!\!\perp R \mid X`$ for $`r \in \{0, 1\}`$ (p. 1048), citing Rosenbaum & Rubin (1983). "It is assumed that there is no unmeasured confounding" (p. 1048).

- **Positivity**: The propensity score $`\pi(\gamma; X)`$ is "bounded away from zero and one with probability one" (p. 1048). Similarly in the longitudinal case, $`\pi_t(\gamma_t; \bar{X}_t) \in (0, 1)`$ at each time point (p. 1048).

- **Consistency** (implicit, not explicitly named): The paper does not explicitly enumerate the consistency assumption (SUTVA), but it is implicit in the potential outcomes framework used throughout -- the notation $`Y^r`$ presupposes that the observed outcome under treatment $`r`$ equals the potential outcome $`Y^r`$.

- **Propensity score model specification**: The IPW estimator "is consistent if the propensity score model is correctly specified" (p. 1048). With SEAVE weights it equals the AIPW estimator when the outcome model is linear, and is then consistent if either the propensity score model or that linear outcome model is correctly specified (p. 1050). The weight stability constraints follow from the estimating equations themselves (pp. 1050-1051).

## Results

### Simulation study (Section 5, pp. 1054-1060)

Three simulation scenarios were conducted, each with 1000 replications. Performance measures: Monte Carlo Bias, Root Mean Square Error (RMSE), Median of Absolute Errors (MAE), Monte Carlo Standard Deviation (MCSD), Average of Sandwich Standard Errors (ASSE), and Coverage of 95% confidence intervals (COV).

Estimators compared: Horvitz-Thompson IPW and sample-bounded IPW (SB-IPW), each with nuisance parameters estimated via MLE, CBPS, and SEAVE.

**Scenario 1** (2 time periods, Table 1, p. 1058): Estimating $`E(Y^{(1,1)})`$, sample sizes $`n = 500, 1000, 2000`$.

| Estimator | n | Bias | RMSE | MAE | MCSD | ASSE (top/bottom) | COV (top/bottom) |
|---|---|---|---|---|---|---|---|
| IPW(MLE) | 500 | -0.011 | 0.551 | 0.092 | 0.552 | 0.195 / 0.159 | 0.984 / 0.929 |
| IPW(CBPS) | 500 | 0.012 | 0.224 | 0.119 | 0.224 | 0.189 / 0.158 | 0.970 / 0.889 |
| IPW(SEAVE) | 500 | 0.0009 | 0.129 | 0.084 | 0.129 | 0.164 / 0.121 | 0.988 / 0.926 |
| SB-IPW(MLE) | 500 | 0.023 | 0.339 | 0.158 | 0.338 | 0.253 / 0.199 | 0.901 / 0.819 |
| SB-IPW(CBPS) | 500 | -0.074 | 0.298 | 0.153 | 0.289 | 0.276 / 0.193 | 0.946 / 0.848 |
| SB-IPW(SEAVE) | 500 | 0.0009 | 0.129 | 0.084 | 0.129 | 0.246 / 0.121 | 0.997 / 0.926 |
| IPW(MLE) | 2000 | 0.004 | 0.120 | 0.053 | 0.120 | 0.096 / 0.082 | 0.963 / 0.916 |
| IPW(CBPS) | 2000 | 0.0002 | 0.131 | 0.064 | 0.132 | 0.100 / 0.090 | 0.935 / 0.894 |
| IPW(SEAVE) | 2000 | -0.0001 | 0.066 | 0.042 | 0.066 | 0.087 / 0.063 | 0.984 / 0.931 |

SEAVE shows lower RMSE and MAE than MLE and CBPS across all sample sizes. Coverage with corrected standard errors is closer to nominal for SEAVE "for most of the considered settings" (p. 1057); not, for example, against IPW(MLE) at $`n = 500`$.

**Scenario 2** (3 time periods, Table 2, p. 1059): Estimating $`E(Y^{(1,1,1)})`$, $`n = 500, 1000, 2000`$. No convergence was attained for SEAVE in 24 of 1000 runs at $`n = 500`$. Results pattern similar to Scenario 1: SEAVE provides lower RMSE and MAE. At $`n = 2000`$: IPW(SEAVE) Bias = -0.003, RMSE = 0.095, MAE = 0.062, COV (corrected) = 0.927; vs IPW(MLE) Bias = 0.003, RMSE = 0.190, MAE = 0.074, COV (corrected) = 0.920.

**Scenario 3** (2 time periods with instrumental variables, Tables 3-4, pp. 1060-1061): Estimating $`E(Y^{(1,1)})`$, $`n = 3000, 6000`$. This scenario, previously used by Imai & Ratkovic (2015) with three time periods, includes instrumental variables; it is cut to two periods for the convergence of SEAVE, and smaller sample sizes "lead to unidentified estimates of the proposed method" (p. 1057). MLE and CBPS provide the lowest bias for IPW and SB-IPW respectively, but "both methods provide high RMSE and MAE as a result of high variability in the estimated inverse weights" (p. 1057). With additional balancing conditions (Table 4), SEAVE performance improves substantially: at $`n = 6000`$, IPW(SEAVE) Bias = -0.029, RMSE = 1.879, MAE = 1.306 vs IPW(MLE) Bias = 0.324, RMSE = 21.35, MAE = 10.17 (p. 1061).

### MSM simulation (Section 6, Table 5, p. 1063)

For MSM coefficients $`\rho_0, \rho_1, \rho_2`$ under Scenario 1 data-generating mechanism with $`E(Y^{(r_0, r_1)}) = 1 + r_0 + 0.5 r_1`$:

At $`n = 500`$: SEAVE provides lower RMSE and MAE than MLE and CBPS for all three MSM coefficients. For example, for $`\rho_0`$: SEAVE Bias = -0.034, RMSE = 0.251, MAE = 0.170 vs MLE Bias = -0.166, RMSE = 0.518, MAE = 0.337 vs CBPS Bias = -0.061, RMSE = 0.412, MAE = 0.264.

### Empirical application (Section 7, Tables 6-7, p. 1064)

The data come from Blackwell (2013): 114 US election races from 2000-2006, 5-week periods. The outcome ($`Y`$) is the "Democratic" percentage of votes. Treatment ($`R_{t,i}`$): whether candidate $`i`$ ran a negative campaign in week $`t`$. Covariates: campaign length, share of polls, type of office, baseline share, and baseline proportion of undecided voters.

**Two time periods** (Table 6, p. 1064): Under regime $`\bar{r} = (1,1)`$ (negative both weeks), all three methods yield similar estimates (MLE: 48.56, CBPS: 48.86, SEAVE: 49.07 for IPW estimator). Under $`\bar{r} = (0,0)`$ (positive both weeks), SEAVE shows relatively lower corrected standard error: MLE SE = 1.733, CBPS SE = 7.623, SEAVE SE = 0.897. "The results show that under the regime $`\bar{r} = (0, 0)`$ the inverse probability weights estimated using the proposed SEAVE approach are slightly more stable than those estimated using MLE or CBPS methods" (p. 1062).

**Three time periods** (Table 7, p. 1064): Under $`\bar{r} = (0,0,0)`$, SEAVE again shows lower corrected SE for the IPW estimator (0.946) vs MLE (9.695) and CBPS (34.58). Under this regime, "the proposed SEAVE method shows relatively lower corrected standard error" (p. 1064). CBPS provides propensity score estimates close to one with three time periods, "which leads to extreme target estimates and standard errors for the IPW estimator" (Table 7 footnote, p. 1064).

<!-- no figures extracted; this source is text-only or figure-extract was skipped -->
## Limitations

The paper's own stated limitations (Section 8, p. 1065):

1. **Separate model requirement**: Solving the estimating equations (6) "requires a separate model in each time period" (p. 1065), and the equations "may become difficult to solve at the larger time points where the observed treatment regime becomes sparse" (p. 1065).

2. **Scalability with time periods and confounders**: "The proposed approach may therefore not be flexible in problems where the number of time periods is large or there are many confounders in the study" (p. 1065).

3. **Convergence issues**: Remark 2 (p. 1055) notes that convergence is not always attained. The authors recommend a ridge penalty as a workaround. In simulation Scenario 2 at $`n = 500`$, no convergence was attained in 24 of 1000 runs (Table 2 footnote, p. 1059). In Scenario 3 with additional balancing conditions, no convergence in 1 of 1000 runs at $`n = 3000`$ (Table 4 footnote, p. 1061). The application uses at most three of the five time periods, since using all five "leads to convergence issues for the considered approaches" (p. 1064).

4. **Future work**: The authors suggest applying generalized method of moments (GMM; Hansen et al., 1996) to solve the estimating equations simultaneously, which "will significantly increase the usability of the proposed method in settings such as the estimation of MSMs" (p. 1065).

## Connections

- Methodology: [ip-weighting](../methods/ip-weighting.md) -- the core method this paper improves upon
- Methodology: [marginal-structural-models](../methods/marginal-structural-models.md) -- Section 6 extends SEAVE to MSM coefficient estimation
- Methodology: [propensity-score](../methods/propensity-score.md) -- SEAVE proposes a new way to estimate the propensity score nuisance parameters
- Assumption: [conditional-exchangeability](../assumptions/conditional-exchangeability.md) -- underlying no-unmeasured-confounding assumption
- Assumption: [positivity](../assumptions/positivity.md) -- propensity scores bounded away from 0 and 1
- Assumption: [consistency](../assumptions/consistency.md) -- implicit in the potential outcomes framework used
- Assumption: sequential-exchangeability -- the longitudinal extension assumes sequential randomization (Robins 1986, 1999)
- Pitfall: extreme-weights -- the central problem this paper addresses
- Related source (vault): [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) -- What If Ch12 discusses IP weighting and MSMs; cites Avagyan & Vansteelandt 2021 as part of the active research frontier on stable weight estimation (p. 171)
- Synthesis (Group A): [stable-ip-weight-estimation-2015-2021](../syntheses/stable-ip-weight-estimation-2015-2021.md) -- this paper is one of five Group A sources feeding this synthesis page
- Related source (not yet ingested): Imai & Ratkovic 2015 -- robust estimation of inverse probability weights for MSMs, the longitudinal extension of CBPS, discussed in Section 4 (p. 1053); the simulations use "exactly identified" CBPS, estimated for each period (p. 1055)
- Related source (not yet ingested): Kallus & Santacatterina 2018 -- kernel optimal weighting for MSMs, an alternative approach to stable longitudinal weights

## Common confusions

Per CLAUDE.md Disambiguation Dictionary (Tier 1 Q4 mandatory):

- **Estimand vs Estimator vs Estimate** -- This paper carefully distinguishes between the estimand (the counterfactual mean $`\phi = E(Y^{\bar{r}})`$ or MSM coefficients $`\rho`$), the estimators (Horvitz-Thompson IPW, sample-bounded IPW, AIPW), and the nuisance parameter estimation method (MLE, CBPS, SEAVE) that indexes the weights. The paper stresses that the choice of the *nuisance parameter estimation method* "can drastically affect" the performance of the estimator (p. 1049). Its key feature -- estimand-adaptivity -- means the nuisance parameter estimating equations change depending on which estimand is targeted.

- **Conditional exchangeability (Hernán-Robins) vs No unmeasured confounding (Rubin)** -- The paper does not use the term exchangeability; it writes "no unmeasured confounding (Rosenbaum & Rubin, 1983)" in the point treatment case (p. 1048) and "the assumption of sequential randomization holds (Robins, 1986, 1999)" in the longitudinal case (p. 1048). The second is the counterpart of the first for a time-varying treatment: it conditions, at each time point, on the history of covariates and exposures.

- **PSM vs IPW** -- The paper exclusively uses IPW (not propensity score matching). The innovation is in *how* the propensity score nuisance parameter is estimated (MLE vs CBPS vs SEAVE), not in how the propensity score is used. All approaches use the propensity score to construct inverse probability weights; none match on the propensity score.

## Quotes

> "Despite the popularity of IPW, its performance is often poor due to instability of the estimated weights. We develop an estimating equation-based strategy for the nuisance parameters indexing the weights at each time point, aimed at preventing highly volatile weights and ensuring the stability of IPW estimation." (p. 1046, Abstract)

> "Obtaining stable inverse weights can be especially problematic in longitudinal studies, where inverse probability weights are often accumulated as a product of inverse weights across time." (p. 1047)

> "In contrast to the existing approaches for estimating inverse probability weights, the proposed approach adapts to the estimand. For example, depending on the target of interest $`E(Y^1)`$ or $`E(Y^0)`$, the nuisance parameter $`\gamma`$ is obtained by solving the estimating equations (4) or (5), respectively." (p. 1050)

> "We will refer to our proposed method as Stable Estimand AdaptiVE IPW estimation (hereafter SEAVE)." (p. 1051)

> "The proposed approach may therefore not be flexible in problems where the number of time periods is large or there are many confounders in the study." (p. 1065)

## Open Questions

1. How does SEAVE perform with continuous treatments rather than binary? The paper restricts to binary treatment at each time point -- extending to continuous or multi-valued treatments would require different calibration equations.

2. Can GMM-based simultaneous solution of the estimating equations (the authors' proposed future work, p. 1065) resolve the convergence issues observed in Scenarios 2-3, and does it change the finite-sample properties?

3. How does the ridge penalty workaround (Remark 2, $`\epsilon = 0.001`$) affect the theoretical guarantees of double robustness and the covariate balancing conditions?

4. What is the practical guidance for choosing between SEAVE and KOW (Kallus & Santacatterina, 2018) in longitudinal settings? Both target weight stability but through different mechanisms (parametric calibration vs kernel-based optimization).

5. How does SEAVE interact with weight truncation or trimming strategies commonly used in applied work to handle extreme weights? Are these strategies redundant when SEAVE is used, or complementary?

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 1 fix applied: AVA-01 corrected potential-outcome notation $`\phi = E(Y^{\bar{T}})`$ to $`\phi = E(Y^{\bar{r}})`$ in the longitudinal IPW estimator description, matching PDF p. 1049 Equation 2. Confirming re-audit: clean, no further deviations. Status unchanged (audit-passed); residual fixes + log consolidation in confirming round (2026-06-10); audited_on/audited_by refreshed.
- 2026-06-21 — [hardening-sweep] (full-80 batch2, audit-only — status stays ai-verified): clean. 3 blind finders (visual / structural / ref-provenance) returned 0 candidates; main-agent ch7-lesson spot-check confirmed the multi-year cite "Robins (1986, 1999)" complete against source p.1048, with no other anomaly. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch2.md`.
- 2026-06-22 [stale-reverify / cross-verify]: full-range cross-verify (re-verify C; verifier codex(gpt-5.5); converged round 2). 2 fidelity fixes: (i) §Comparison "Han (2016)… requires estimation of $`E(Y \mid \bar{X}_{t-1})`$" → "$`E(Y \mid X_{t-1})`$" (source p.1054 conditions on the single-time-point covariate $`X_{t-1}`$, not the overbarred covariate history); (ii) §Empirical-application two-period (Table 6) paragraph — deleted the unsupported sentence "The CBPS method produces propensity scores close to one under this regime, leading to extreme estimates" (the source states the close-to-one mechanism only for the *three*-period case, Remark 4 / Table 7, p.1064 — already correctly stated in the three-period paragraph). Report: `_meta/audit-reports/2026-06-22-reverify-c-full-range.md`. Stays ai-verified.

</details>
