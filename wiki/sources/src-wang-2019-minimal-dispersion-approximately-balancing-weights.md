---
title: "Minimal Dispersion Approximately Balancing Weights: Asymptotic Properties and Practical Considerations"
type: source
tags:
  - balancing-weights
  - IPW
  - propensity-score
  - ATE
  - ATT
  - weight-stability
  - causal-inference
  - semiparametric-efficiency
  - covariate-balance
  - missing-data
  - methods-paper
created: 2026-06-06
last_updated: 2026-06-12
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-10
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources:
  - wang2019minimaldispersionapproximately
citation_key: wang2019minimaldispersionapproximately
study_design: methods-paper
paradigm: hybrid
estimand: ATE
doi: 10.1093/biomet/asz050
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1093/biomet/asz050](https://doi.org/10.1093/biomet/asz050)

# Minimal Dispersion Approximately Balancing Weights: Asymptotic Properties and Practical Considerations

**Wang Y, Zubizarreta JR.** *Biometrika.* 2019; advance access, article asz050. doi:10.1093/biomet/asz050. arXiv:1705.00998v3.

## TL;DR

This paper studies the class of weights of minimum dispersion that approximately balance covariates, called *minimal weights*. The key theoretical observation is that approximate covariate balance is equivalent to shrinkage estimation (specifically $`\ell_1`$ regularization) of the propensity score. This connection enables three results: (1) minimal weights are consistent estimates of the true inverse probability weights under standard smoothness conditions; (2) the resulting weighting estimator is consistent, asymptotically normal, and semiparametrically efficient; (3) a finite-sample oracle inequality bounds the loss from balancing too many covariate functions. The paper also provides a bootstrap-based tuning algorithm for selecting the degree of approximate balance $`\delta`$. Four empirical studies demonstrate that approximate balance is preferable to exact balance, especially under limited overlap, reducing root mean squared error by as much as a half.

## Background

Weighting methods are widely used to adjust for covariates in observational studies, sample surveys, and regression settings with missing or mismeasured covariates (p. 2). Conventionally, weights are estimated by modeling propensities and inverting the predicted propensity scores. This approach has two practical problems: (1) balancing covariates only in expectation (by the law of large numbers), which can be difficult in finite samples, especially with small samples or sparse covariates (Zubizarreta et al. 2011); and (2) instability from a few observations receiving very large weights (Kang and Schafer 2007).

To address these problems, a number of methods have been proposed that directly balance covariates instead of explicitly modeling propensities (p. 2). Examples include entropy balancing weights (Hainmueller 2012), stable balancing weights (Zubizarreta 2015), empirical balancing calibration weights (Chan et al. 2016), and methods by Zhao and Percival (2017), Wong and Chan (2018), and Zhao (2018). Most of these methods balance covariates *exactly* rather than approximately. The paper notes that approximate balance can trade bias for variance, may admit a solution where exact balance cannot, and can balance more functions of the covariates than exact balance for a fixed sample size (p. 3).

The paper studies minimal weights under a common optimization framework (Problem (1), p. 4-5) and establishes their connection to $`\ell_1`$-regularized propensity score estimation, enabling both theoretical and practical developments.

## Methods

### Problem formulation

For exposition, the paper focuses on estimating a population mean from a sample with incomplete outcome data (the missing data / survey sampling framing), noting the analogy to estimating an average treatment effect under strong ignorability (Rosenbaum and Rubin 1983; p. 4). The estimator is the linear weighted estimator $`\hat{Y}_w = \sum_{i=1}^n w_i Z_i Y_i`$, where $`Z_i`$ is the response (treatment) indicator and $`w_i`$ are the weights to be determined.

### The minimal weights optimization problem (Problem (1), p. 4-5)

Minimal weights solve the mathematical program:

```math
\min_w \sum_{i=1}^n Z_i f(w_i)
```

subject to approximate covariate balance constraints:

```math
\left| \sum_{i=1}^n w_i Z_i B_k(X_i) - \frac{1}{n} \sum_{i=1}^n B_k(X_i) \right| \leq \delta_k, \quad k = 1, \ldots, K
```

where $`f`$ is a convex function of the weights (the dispersion measure), $`B_k(\cdot)`$ are basis functions of the covariates, $`\delta_k \geq 0`$ are tolerance parameters, and optional constraints enforce $`\sum w_i = 1`$, $`0 \leq w_i \leq 1`$ (non-negative, bounded). The name "minimal weights" reflects: minimal dispersion (they minimize $`f`$), approximate balancing (they have the flexibility to approximately rather than exactly balance covariates), and weights (the $`w_i`$).

Special cases include:
- Entropy balancing weights (Hainmueller 2012): $`f(x) = x \log x`$, $`\delta = 0`$
- Stable balancing weights (Zubizarreta 2015): $`f(x) = (x - 1/r)^2`$, $`\delta \in \mathbb{R}_0^+`$
- Empirical balancing calibration weights (Chan et al. 2016): $`f(x) = D(x, 1)`$ for a distance measure $`D`$, $`\delta = 0`$

### Dual formulation and connection to propensity score shrinkage (Theorem 1, p. 6)

Theorem 1 shows that the dual of Problem (1) is an unconstrained optimization problem equivalent to estimating a generalized linear model on the basis functions $`B_k(\cdot)`$ with link function $`\rho'`$ (a transformation of the dispersion measure), regularized by the weighted $`\ell_1`$ norm of the coefficients in $`\lambda`$ (the dual variables), with regularization parameter $`\delta`$:

```math
\min_\lambda \frac{1}{n} \sum_{j=1}^n \left[ -Z_j n \rho\{B(X_j)^\top \lambda\} + B(X_j)^\top \lambda \right] + |\lambda|^\top \delta
```

The primal solution satisfies $`w_j^* = \rho'\{B(X_j)^\top \lambda^\dagger\}`$, connecting the estimated weights to a propensity score model. The key equation connecting minimal weights to the propensity score $`\pi(x)`$ is: the expectation of the loss function is minimized when $`\{n\pi(x)\}^{-1} = \rho'\{B(x)^\top \lambda\} = w^*`$ (p. 6, Eq. 4).

The dual variables $`\lambda`$ can be interpreted as shadow prices of the covariate balance constraints (Boyd and Vandenberghe 2004, Section 5.6). The $`\ell_1`$ penalty decreases the dependence of the weights on covariates that are hard to balance (p. 6).

### Asymptotic properties (Section 3, Theorems 2 and 3)

Under Assumptions 1.1-1.7 (standard regularity, compactness, smoothness, basis function growth rate, uniform approximation of the inverse propensity score function; pp. 7-8):

**Theorem 2** (p. 8): Minimal weights are consistent estimates of the true inverse probability weights in both the $`\ell_2`$ and $`\ell_\infty`$ norms:
- $`\sup_{x \in \mathcal{X}} |nw^*(x) - 1/\pi(x)| = O_p\{K(\log K)/n + K^{1-r_\pi}\} = o_p(1)`$
- $`||nw^*(x) - 1/\pi(x)||_{P,2} = O_p\{K(\log K)/n + K^{1-r_\pi}\} = o_p(1)`$

The smoothness assumptions required are among the weakest in the literature: $`s/d > 1`$ on the propensity score function and $`s/d > 1/2`$ on the outcome function (where $`s`$ is the smoothness parameter and $`d`$ is the covariate dimension), compared to $`s/d > 7`$ on the propensity score function and $`s/d > 1`$ on the outcome function required by Hirano et al. (2003), and $`s/d > 13`$ on the propensity score function and $`s/d > 3/2`$ on the outcome function required by Chan et al. (2016) (pp. 9-10).

**Theorem 3** (p. 9): Under Assumptions 1 and 2 (the latter adding regularity on the outcome), the resulting weighting estimator $`\hat{Y}_{w^*}`$ is:
- Consistent for the population mean $`\bar{Y}`$
- Asymptotically normal: $`n^{1/2}(\hat{Y}_{w^*} - \bar{Y}) \xrightarrow{d} \mathcal{N}(0, V_{opt})`$
- Semiparametrically efficient, where $`V_{opt} = \text{var}\{Y(X_i)\} + E\{\text{var}(Y_i | X_i) / \pi(X_i)\}`$ equals the semiparametric efficiency bound (Hahn 1998)

A consistent variance estimator $`\hat{V}_K`$ is also provided (p. 9).

### Oracle inequality (Section 4.1, Theorems 4 and 5)

**Theorem 4** (p. 10): An oracle inequality bounds the excess risk of approximate balancing relative to exact balancing:

```math
E\{L(\lambda^\dagger) - L(\lambda_1^*)\} \leq 3E\{L(\lambda^\ddagger) - L(\lambda_1^*)\} + c_0 ||\lambda^\ddagger||_0
```

where $`\lambda^\dagger`$ is the minimal weights dual solution, $`\lambda^\ddagger`$ is the exact balancing dual solution with a cap on active constraints, and $`\lambda_1^*`$ is the oracle solution. This shows that the excess risk of approximate balancing is of the same order as exact balancing with a capped number of active constraints. Approximate balance can thus be seen as implicitly capping the number of active balancing constraints (p. 10).

**Theorem 5** (p. 34, Appendix C): The formal oracle inequality under Assumptions 3 and 4, established via Theorem 2.2 of Van de Geer (2008) for lasso estimators under general convex loss. With probability at least $`1 - \alpha`$:

```math
\mathscr{E}(w_{\lambda^\dagger}) \leq 3\mathscr{E}(nw_{\lambda^*}) + 225\bar{\lambda}^2 ||\lambda^*||_0
```

### Tuning algorithm for $`\delta`$ (Section 4.2, Algorithm 1)

Algorithm 1 (p. 11) proposes a bootstrap-based procedure for choosing $`\delta`$:
1. For each $`\delta`$ in a grid $`\mathscr{D} \subset [0, K^{-1/2}]`$ of candidate imbalances, compute the minimal weights $`\{w_i\}_{i=1}^n`$
2. For each basis function $`k \in \{1, \ldots, K\}`$, draw a bootstrap sample and evaluate covariate balance $`C_k`$ on the bootstrapped sample
3. Compute the mean covariate balance $`C_S(\delta) = \sum_{k=1}^K C_k / K`$
4. Output $`\delta^* = \arg\min_{\delta \in \mathscr{D}} C_S(\delta)`$

The intuition is that well-calibrated weights should balance both the population and samples from it; bootstrapped covariate balance serves as a proxy for target parameter estimation quality (p. 11). The authors recommend choosing values of $`\delta`$ smaller than $`K^{-1/2}`$ because larger values are likely to break the conditions in Assumption 1 (p. 11); more specifically, for Assumption 1.7, required by Theorem 3, to hold (p. 13).

## Identification

The paper's framework relies on the following identifying assumptions (stated on p. 4, using the missing data framing):

- **Overlap / positivity**: the propensity score $`\pi(x) = \Pr(Z = 1 | X = x)`$ satisfies $`0 < \pi(x) < 1`$ for all $`x`$ in the support (p. 4, stated as "assume there is overlap"). This is the standard positivity assumption.
- **Missing at random / strong ignorability**: the responses (outcomes) are missing at random, i.e., missingness can be fully explained by the observed covariates: $`Y_i \perp\!\!\!\perp Z_i | X_i`$ (p. 4, citing Robins and Gill 1997). The paper explicitly states this is closely related to the strong ignorability assumption (Rosenbaum and Rubin 1983), making it analogous to estimating an average treatment effect in an observational study (p. 4). In the causal inference context, this is **conditional exchangeability** (no unmeasured confounding given measured covariates).
- **Consistency**: implied by the potential outcomes framework used (the observed outcome $`Y_i`$ corresponds to the potential outcome under the observed treatment/response).

The paper additionally requires standard technical conditions (Assumptions 1 and 2, pp. 7-8) on the smoothness of the propensity score and outcome functions, the growth rate of the number of basis functions, and the boundedness of basis function moments.

## Results

The paper's main results are theoretical (Theorems 1-5). Empirical results come from four simulation/data studies. Quantitative results reproduced verbatim:

### Right heart catheterization study (Section 4.3, Table 1, p. 13)

Data set: 2998 observations, 77 variables (23 covariates balanced). 1000 simulated data sets, two overlap scenarios ($`c = 10`$ good overlap, $`c = 1`$ bad overlap). Three dispersion measures: absolute deviation, variance, negative entropy.

**Table 1(a): Root mean squared error for the average treatment effect**

| Dispersion | Good Overlap (Exact) | Good Overlap (Approx.) | Bad Overlap (Exact) | Bad Overlap (Approx.) |
|---|---|---|---|---|
| Abs. Dev. | 0.19 | **0.18** | - | **0.27** |
| Variance | **0.16** | 0.17 | - | **0.26** |
| Neg. Ent. | **0.16** | **0.16** | - | **0.27** |

The symbol "-" indicates exact balancing does not admit a solution under bad overlap.

**Table 1(b): Root mean squared error for the average treatment effect on the treated**

| Dispersion | Good Overlap (Exact) | Good Overlap (Approx.) | Bad Overlap (Exact) | Bad Overlap (Approx.) |
|---|---|---|---|---|
| Abs. Dev. | 0.10 | **0.10** | 0.24 | **0.08** |
| Variance | **0.09** | **0.09** | 0.18 | **0.07** |
| Neg. Ent. | 0.10 | **0.09** | 0.20 | **0.10** |

Under bad overlap, approximate balance reduces the error of the ATT estimator by a half compared to exact balance (p. 13).

### Kang and Schafer example (Appendix D.2, Table 2, p. 37)

Data: 4 unobserved covariates, 4 observed transformations (data generation follows Kang and Schafer 2007; sample size $`n`$ and number of simulations not stated in this paper).

**Table 2(a): RMSE for mean unobserved outcome**

| Minimize | Good Overlap (Exact) | Good Overlap (Approx.) | Bad Overlap (Exact) | Bad Overlap (Approx.) |
|---|---|---|---|---|
| Abs. Dev. | **6.38** | **6.38** | 7.83 | **7.20** |
| Variance | **5.71** | 5.79 | 5.99 | **5.65** |
| Neg. Ent. | **5.55** | 5.99 | 5.75 | **5.30** |

**Table 2(b): RMSE for mean outcome**

| Minimize | Good Overlap (Exact) | Good Overlap (Approx.) | Bad Overlap (Exact) | Bad Overlap (Approx.) |
|---|---|---|---|---|
| Abs. Dev. | 6.38 | **5.01** | 4.87 | **4.80** |
| Variance | **4.50** | 4.59 | 4.98 | **4.85** |
| Neg. Ent. | **3.70** | 3.85 | 4.97 | **4.87** |

### LaLonde data set (Appendix D.3, Table 3, p. 39)

Experimental benchmark for ATT: $1794 with 95% CI [551, 3038]. Treatment group: 185 participants (NSW). Observational control: 15992 nonparticipants (CPS).

**Table 3: ATT estimates as mean(sd)**

| Minimize | Exact | Approx. |
|---|---|---|
| Abs. Dev. | 712 (2602) | **744 (1257)** |
| Variance | 1668 (1076) | **1387 (886)** |
| Neg. Ent. | 1706 (958) | **1382 (1078)** |

All 95% confidence intervals contain the experimental 95% confidence interval. Approximate balance produces more efficient estimates while remaining close to the target (p. 38-39).

### Wong and Chan simulation (Appendix D.4, Table 4, p. 40)

$`N = 5000`$, 10 covariates, two outcome models (A = linear, B = nonlinear).

**Table 4(a): RMSE for ATT**

| Minimize | Model A (Exact) | Model A (Approx.) | Model B (Exact) | Model B (Approx.) |
|---|---|---|---|---|
| Abs. Dev. | 0.67 | **0.66** | **0.26** | **0.26** |
| Variance | **0.72** | 0.79 | 0.26 | **0.25** |
| Neg. Ent. | **0.78** | 0.89 | **0.25** | **0.25** |

**Table 4(b): RMSE for ATE**

| Minimize | Model A (Exact) | Model A (Approx.) | Model B (Exact) | Model B (Approx.) |
|---|---|---|---|---|
| Abs. Dev. | 0.47 | **0.45** | **0.23** | 0.24 |
| Variance | 1.35 | **0.51** | 0.31 | **0.21** |
| Neg. Ent. | **0.44** | 0.52 | **0.21** | **0.21** |

## Figures

The full-PDF Docling extraction crashed with a Windows access violation (0xC0000005, a memory/render OOM on this 41-page preprint), so the four figures were extracted per-page via a pypdf single-page split + per-page Docling run (the documented per-page-OOM workaround, which isolates the offending page). Captions are reproduced verbatim from the PDF text layer (to preserve the δ glyph, which the per-page Docling caption slot rendered as "-"); the superscript in $`K^{-1/2}`$ is normalized from the text-layer "K−1/2". All four images were visually verified against their captions. (Figures 2 and 3 carry the same caption text in the source — both the Kang and Shafer study — but plot different results.)

### Figure 1 (PDF p. 14)
![Figure 1](../source-figures/wang-2019-minimal-dispersion-approximately-balancing-weights/raw/fig-01-page-14.png)

*Figure 1: Mean squared error and bootstrapped covariate balance for different values of the tuning parameter δ. In the horizontal axis, δ starts at 0. The vertical dotted line indicates δ = K^(−1/2), where K is the number of basis functions balanced. Selecting δ according to the bootstrapped covariate balance, as in Algorithm 1, often coincides with or neighbors the optimal δ with the smallest error. We recommend choosing values of δ smaller than K^(−1/2) as greater values are likely to break the conditions in Assumption 1. Source: Wang & Zubizarreta (2019), Biometrika.*

*Figure from Wang and Zubizarreta (2019), [original source](https://doi.org/10.1093/biomet/asz050). © its authors or publisher; not covered by this repository's licence.*

### Figure 2 (PDF p. 37)
![Figure 2](../source-figures/wang-2019-minimal-dispersion-approximately-balancing-weights/raw/fig-02-page-37.png)

*Figure 2: Bootstrapped covariate balance CS and mean squared error for different values of δ for the average treatment effect on the treated in the Kang and Shafer study. Using CS to select δ as in Algorithm 1 coincides with or neighbors the optimal δ with the smallest error. (The horizontal axis start from δ = 0. The vertical dotted line indicates δ = K^(−1/2), where K is the number of covariates being balanced. We recommend not choosing δ's bigger than K^(−1/2) because they likely break the assumptions required by the asymptotics.) Source: Wang & Zubizarreta (2019), Biometrika.*

*Figure from Wang and Zubizarreta (2019), [original source](https://doi.org/10.1093/biomet/asz050). © its authors or publisher; not covered by this repository's licence.*

### Figure 3 (PDF p. 38)
![Figure 3](../source-figures/wang-2019-minimal-dispersion-approximately-balancing-weights/raw/fig-03-page-38.png)

*Figure 3: Bootstrapped covariate balance CS and mean squared error for different values of δ for the average treatment effect on the treated in the Kang and Shafer study. Using CS to select δ as in Algorithm 1 coincides with or neighbors the optimal δ with the smallest error. (The horizontal axis start from δ = 0. The vertical dotted line indicates δ = K^(−1/2), where K is the number of covariates being balanced. We recommend not choosing δ's bigger than K^(−1/2) because they likely break the assumptions required by the asymptotics.) Source: Wang & Zubizarreta (2019), Biometrika.*

*Figure from Wang and Zubizarreta (2019), [original source](https://doi.org/10.1093/biomet/asz050). © its authors or publisher; not covered by this repository's licence.*

### Figure 4 (PDF p. 41)
![Figure 4](../source-figures/wang-2019-minimal-dispersion-approximately-balancing-weights/raw/fig-04-page-41.png)

*Figure 4: Bootstrapped covariate balance CS and mean squared error for different values of δ for the average treatment effect on the treated in the Wong and Chan study. Using CS to select δ as in Algorithm 1 coincides with or neighbors the optimal δ with the smallest error, especially in estimating the average treatment effect. (The horizontal axis start from δ = 0. The vertical dotted line indicates δ = K^(−1/2), where K is the number of covariates being balanced. We recommend not choosing δ's bigger than K^(−1/2) because they likely break the assumptions required by the asymptotics.) Source: Wang & Zubizarreta (2019), Biometrika.*

*Figure from Wang and Zubizarreta (2019), [original source](https://doi.org/10.1093/biomet/asz050). © its authors or publisher; not covered by this repository's licence.*

## Limitations

The paper's stated or implied limitations:

1. **Missing data framing only** (p. 4): the main theoretical development uses the missing-at-random / survey-sampling framing. The extension to causal inference under strong ignorability is noted as analogous but the full treatment-effect framework (e.g., with time-varying treatments) is not formally developed.

2. **Basis function selection and delta tuning**: the paper identifies two practical problems in minimal weights -- choosing the number of basis functions and selecting the degree of approximate balance (p. 3-4) -- and addresses both: the oracle inequality (Theorem 4) bounds the loss from balancing too many basis functions, and Algorithm 1 provides a bootstrap-based procedure for selecting $`\delta`$. However, the oracle inequality is an existence/bound result rather than a constructive selection rule, and Algorithm 1's bootstrap tuning does not extend to basis function selection.

3. **Bootstrap tuning limitations under treatment-covariate interactions** (p. 40): in the Wong and Chan simulation, "when the treatment indicator interacts with potential confounders $`Z`$'s, classical bootstrap agnostic to the treatment indicator does not serve as a good indicator of downstream estimation performance." The performance with outcome model A is "less stable" (p. 40).

4. **Point-treatment setting**: the paper addresses point-treatment (single time-point) weighting. The conclusion notes extensions to matching, doubly robust estimation, and instrumental variables / regression discontinuity settings (p. 15), but these are stated as future work directions rather than developed results.

5. **Smoothness requirements**: though weaker than prior work (Hirano et al. 2003, Chan et al. 2016), the asymptotic results still require the propensity score and outcome functions to belong to Holder classes with smoothness $`s/d > 1`$ and $`s/d > 1/2`$ respectively (p. 9-10).

## Connections

- Method: [ip-weighting](../methods/ip-weighting.md) -- minimal weights are shown to be consistent estimates of the true inverse probability weights (Theorem 2)
- Identifying assumption: `[[wiki/assumptions/conditional-exchangeability]]` -- the paper's "missing at random" / "strong ignorability" assumption is operationally equivalent (per Disambiguation Dictionary row 1)
- Identifying assumption: `[[wiki/assumptions/positivity]]` -- overlap is a stated requirement ($`0 < \pi(x) < 1`$, p. 4)
- Estimand: `[[wiki/estimands/ate]]`, `[[wiki/estimands/att]]` -- both estimands are targeted in the empirical studies (Table 1)
- Related source (What If): [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) -- Chapter 12 discusses IPW instability and signals this paper as part of the methodological frontier on stable weight estimation
- Related source (What If): [src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores](src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores.md) -- propensity score methods context
- Synthesis: [stable-ip-weight-estimation-2015-2021](../syntheses/stable-ip-weight-estimation-2015-2021.md) -- this paper is one of the named Group A papers feeding the stable-IPW synthesis (Wang and Zubizarreta 2019 = the "minimal weights" contribution)
- Method: `[[wiki/methods/propensity-score]]` -- the dual formulation (Theorem 1) establishes minimal weights as $`\ell_1`$-regularized propensity score estimation
- Pitfall: `[[wiki/pitfalls/extreme-weights]]` -- the paper is motivated by the instability of standard IPW when a few observations have very large weights (Kang and Schafer 2007)

## Common confusions

Per CLAUDE.md Disambiguation Dictionary (Tier 1 Q4 mandatory):

- **Estimand vs Estimator vs Estimate** -- this paper carefully distinguishes the estimand (the population mean $`\bar{Y} = E(Y_i)`$, or equivalently the ATE/ATT), the estimator (the linear weighting estimator $`\hat{Y}_w = \sum w_i Z_i Y_i`$), and the estimate (the specific numerical values from the empirical studies). The dual formulation (Theorem 1) and the oracle inequality (Theorem 4) both operate at the estimator level while their targets are properties of the estimand.

- **Conditional exchangeability (Hernán-Robins) vs No unmeasured confounding (Rubin)** -- the paper's "missing at random" assumption (citing Robins and Gill 1997) and explicit connection to "strong ignorability" (Rosenbaum and Rubin 1983) instantiate the same identifying condition under different terminology. The paper uses both framings interchangeably (p. 4).

- **PSM vs IPW** -- this paper is firmly in the IPW tradition (weighting, not matching), but the conclusion (p. 15) notes that "the theoretical results developed in this work can be extended to matching, where covariates are balanced approximately but with weights that encode an assignment between matched units." Approximate balance provides a unifying lens across both approaches.

## Quotes

> "In this paper, we study the class of weights of minimum dispersion that approximately balance the covariates. We call these weights *minimal dispersion approximately balancing weights*, or simply *minimal weights*." (p. 3)

> "The key observation is the connection between approximate covariate balance and shrinkage estimation of the propensity score. This connection leads to both theoretical and practical developments." (p. 3)

> "approximate balance can trade bias for variance whereas exact balance cannot. Also, exact balance may not admit a solution whereas approximate balance may do so. For a fixed sample size, approximate balance may balance more functions of the covariates than exact balance." (p. 3)

> "Equation (2) comes down to $`\ell_1`$ shrinkage estimation. The inverse propensity score function is estimated as a generalized linear model on the basis functions $`B`$ with link function $`\rho'`$." (p. 6)

> "In these studies, we show that the root mean squared error of the weighting estimator can be reduced by as much as a half with approximate balance." (p. 1-2, Abstract)

> "The theoretical results developed in this work can be extended to matching, where covariates are balanced approximately but with weights that encode an assignment between matched units." (p. 15)

## Open Questions

1. How does the tuning algorithm (Algorithm 1) perform in high-dimensional settings where $`K`$ is much larger than presented in the empirical studies? The paper's simulations use at most 23 covariates (right heart catheterization) or 10 covariates (Wong and Chan); modern observational studies may have hundreds of potential confounders.

2. The paper notes the extension to matching (p. 15) and to instrumental variables and regression discontinuity settings. Have these extensions been formally developed in subsequent work?

3. The bootstrap tuning limitation under treatment-covariate interactions (Appendix D.4 Wong-Chan simulation, outcome model A) raises the question: can the tuning algorithm be modified to account for treatment-covariate interaction structure, or does this require a fundamentally different approach?

4. How do minimal weights interact with doubly robust estimation? The paper notes that "promising directions for future work include doubly robust estimation (Robins and Rotnitzky, 1995) where propensity score modeling weights can be substituted by minimal weights" (p. 15). Has this been pursued?

5. The connection between minimal weights and $`\ell_1`$-regularized propensity score estimation (Theorem 1) suggests a link to the broader literature on regularized regression for causal inference. What are the implications for variable selection in propensity score models?

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-06 — [figures-backfill]: Extracted 4 figures from the source PDF into `source-figures/wang-2019-minimal-dispersion-approximately-balancing-weights/`; added the `## Figures` section + `figures_manifest:`. The full-PDF Docling run crashed (0xC0000005 render OOM on the 41-page preprint), so figures were extracted per-page via a pypdf single-page split + per-page Docling run (per-page-OOM workaround). Captions transcribed verbatim from the PDF text layer (PyMuPDF) to preserve δ/λ glyphs. All 4 images visually verified against their captions. Content augmentation only — `status` stays `audit-passed` (`audit_scope`/`audited_on`/`audited_by` preserved); `last_updated` already 2026-06-06.
- 2026-06-09 — [fidelity-fix]: Figure 1–4 caption labels restored to the source's colon form (`Figure N:` not `Figure N.`), confirmed verbatim via the PDF text layer (pdftotext). Content augmentation; `status` stays `audit-passed`; `last_updated` → 2026-06-09.
- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 4 fixes applied: (F01) Limitations item 2 reversed paper's claim from "remain open" to correctly noting the paper addresses both problems while acknowledging the oracle inequality is non-constructive; (F02) Kang-Schafer example removed out-of-source inferred n=200 and 1000-simulations values; (F03) tuning algorithm Assumption 1.7/Theorem 3 phrasing and page reference corrected; (F04) Hirano et al. smoothness comparison now specifies which bound applies to propensity score vs outcome function. 1 fix skipped (F05, frontmatter estimand single-value schema constraint; body already documents both ATE and ATT). status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-10 — [residual-fix]: confirming-audit residual WANG-R01 applied — removed the hedge "roughly" from the Results RHC ATT summary; the source's Table 1 caption states the error is reduced "by a half" without hedging (p. 13). `status` unchanged (`audit-passed`); `last_updated`/`audited_on` → 2026-06-10.
- 2026-06-12 — Cross-model check-triage-fix gate (`/cross-verify`, v2.4 `audit-passed → ai-verified`; verifier codex(gpt-5.5), 113k extract → 3 chunks). 2 genuine fidelity errors caught + fixed: (1) Theorem 2 ℓ₂ (P,2) norm rate second term `K^{1/2−r_π}` → `K^{1−r_π}` (the page imported the proof's intermediate λ-convergence rate into the theorem statement; source Theorem 2 statement p.8 has `K^{1−r_π}` for both norms, matching the page's own sup-norm line); (2) LaLonde empirical claim "All 95% confidence intervals contain the experimental benchmark" → "…contain the experimental 95% confidence interval" (source p.38: the estimated CIs contain the experimental CI, a range, not a benchmark point). Round 2 (targeted chunk1+chunk3 re-run on the fixed page): both VERDICT=CLEAN, fixes held; 0 confirmed → converged → promoted ai-verified. The chunk-2 "first-term K^{1/2}(log K)/n" flag was refuted (verifier compared the page against the proof λ-rate, not the theorem statement). Report: `_meta/audit-reports/2026-06-12-xmodel-wang-2019-minimal-dispersion-balancing-weights.md`. Verification ladder: cross-model gate.
- 2026-06-21 [hardening-sweep]: clean (0 confirmed fidelity findings; F1/F2/F3 finders clean + main-agent multi-year-cite spot-check = 0 multi-year cites). (report _meta/audit-reports/2026-06-21-hardening-sweep-wang-2019.md)

</details>
