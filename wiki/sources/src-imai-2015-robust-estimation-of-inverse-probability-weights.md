---
title: "Robust Estimation of Inverse Probability Weights for Marginal Structural Models"
type: source
tags:
  - IPW
  - MSM
  - CBPS
  - propensity-score
  - ATE
  - weight-stability
  - causal-inference
  - GMM
  - covariate-balance
  - time-varying-treatment
  - longitudinal
created: 2026-06-06
last_updated: 2026-12-29
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-10
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources:
  - imai2015robustestimationinverse
citation_key: imai2015robustestimationinverse
study_design: methods-paper
doi: 10.1080/01621459.2014.956872
paradigm: Robins
estimand: ATE
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1080/01621459.2014.956872](https://doi.org/10.1080/01621459.2014.956872)

# Robust Estimation of Inverse Probability Weights for Marginal Structural Models

**Imai K, Ratkovic M.** Robust Estimation of Inverse Probability Weights for Marginal Structural Models. *Journal of the American Statistical Association.* 2015;110(511):1013-1023. doi:10.1080/01621459.2014.956872

## TL;DR

Extends the covariate balancing propensity score (CBPS) methodology of Imai and Ratkovic (2014) from the cross-sectional setting to longitudinal data for marginal structural models (MSMs). Instead of fitting a standard logistic regression for the treatment assignment model at each time period, the CBPS estimates inverse probability weights by directly solving covariate balancing moment conditions via GMM, making the resulting weights robust to misspecification of the treatment assignment model. A low-rank approximation is proposed to address the exponential growth of balancing conditions with the number of time periods. Simulation studies show the CBPS significantly reduces bias and RMSE compared to standard logistic regression when the treatment model is misspecified.

## Background

Since their introduction by Robins (1999), marginal structural models (MSMs) have become a popular tool for causal inference from longitudinal data. MSMs can adjust for time-dependent observed confounders affected by prior treatment — a setting where standard regression models fail due to the "post-treatment bias" problem. The article that popularized MSMs in epidemiology (Robins, Hernán, and Brumback 2000) has more than 1000 Google citations as of March 2014 (p. 1013).

A main practical difficulty of MSMs is the required estimation of inverse probability weights. The weights are typically the product of propensity scores estimated separately at each time period, so MSMs can be highly sensitive to misspecification of the treatment assignment model even when the number of time periods is moderate (p. 1013; citing Mortimer et al. 2005; Kang and Schafer 2007; Cole and Hernán 2008; Lefebvre, Delaney, and Platt 2008; Howe et al. 2011). The effect of misspecification can propagate across time periods because the inverse probability weight is the product of period-specific propensity scores.

The CBPS was first introduced by Imai and Ratkovic (2014) for the cross-sectional case. In that setting, the key idea is to estimate the propensity score such that covariate balance conditions are satisfied, using the balancing conditions as estimating equations. This paper generalizes that idea to the longitudinal setting, where the balancing conditions become more complex because they must hold across all potential combinations of current and future treatment conditions given the past treatment sequence.

## Methods

### Estimand

The paper targets the marginal mean potential outcome under any treatment sequence $`\bar{t}_J`$, i.e., $`\mathbb{E}\{Y_i(\bar{t}_J)\}`$ for any $`\bar{t}_J \in \bar{\mathcal{T}}_J`$ (p. 1014). Contrasts between these marginal means yield average causal effects (ATEs) of different treatment sequences over time.

### MSM framework and standard weight estimation (Section 2)

The paper considers a simple random sample of size $`n`$ with $`J`$ time periods. At each time period $`j = 1, 2, \ldots, J`$, a binary treatment $`T_{ij}`$ and time-dependent confounders $`X_{ij}`$ are observed. The outcome $`Y_i`$ is measured at the end of the study (time $`J`$). The potential outcomes framework uses $`Y_i(\bar{t}_J)`$ for the potential outcome under treatment history $`\bar{t}_J`$ (p. 1014).

The standard (unstabilized) inverse probability weight for unit $`i`$ under treatment history $`\bar{t}_J`$ is (Eq. 3, p. 1014):

```math
w_i(\bar{t}_J, \bar{X}_{iJ}(\bar{t}_{J-1})) = \prod_{j=1}^{J} \frac{1}{P(T_{ij} = t_{ij} \mid \bar{T}_{i,j-1} = \bar{t}_{j-1}, \bar{X}_{ij}(\bar{t}_{j-1}))}
```

Stabilized weights replace this with $`w_i^*(\bar{t}_J, \bar{X}_{iJ}(\bar{t}_{J-1})) = P(\bar{T}_{iJ} = \bar{t}_J) / P(\bar{T}_{iJ} = \bar{t}_J \mid \bar{X}_{iJ}(\bar{t}_{J-1}))`$, where the numerator is the marginal treatment probability (the sample proportion for each treatment sequence), not conditional on covariates (p. 1014).

In practice, a parametric model (typically logistic regression applied independently at each time period) is used to estimate conditional treatment probabilities (Eq. 5, p. 1014):

```math
\pi_\beta(\bar{T}_{iJ}, \bar{X}_{iJ}) = \prod_{j=1}^{J} \text{expit}\{(2T_{ij} - 1)\beta_j^\top \vec{V}_{ij}^*\}
```

where $`\vec{V}_{ij}^* = [\bar{T}_{i,j-1}, \bar{X}_{ij}]`$ and $`\beta_j`$ is a vector of unknown coefficients for time $`j`$.

### CBPS methodology (Section 3)

The core idea: instead of fitting the treatment assignment model by maximum likelihood and then checking covariate balance post hoc, the CBPS directly incorporates covariate balancing conditions into the estimating equations for the propensity score parameters.

**Cross-sectional CBPS review (Section 3.1)**: In the cross-sectional case (Imai and Ratkovic 2014), the CBPS satisfies the balancing condition (Eq. 6, p. 1015):

```math
\mathbb{E}\left\{ \frac{T_i X_i}{\pi_\beta(1, X_i)} - \frac{(1 - T_i) X_i}{\pi_\beta(0, X_i)} \right\} = 0
```

This condition ensures that the weighted mean of covariates is balanced between treated and untreated groups.

**Two time period case (Section 3.2)**: For $`J = 2`$ time periods, the weights must balance covariates across all four possible treatment histories $`\bar{t}_2 \in \{(0,0), (0,1), (1,0), (1,1)\}`$. The balancing conditions at time 1 require that across all four treatment histories, the weight should balance the mean of the baseline covariate $`X_{i1}`$ (Eq. 7, p. 1015). This yields three moment conditions (one is redundant across the four histories).

The authors derive an orthogonal representation using a $`2^J`$ factorial design matrix, yielding compact moment conditions (Eqs. 8-10, p. 1015):

- $`\mathbb{E}\{(-1)^{T_{i1}} w_i X_{i1}\} = 0`$ (Eq. 8)
- $`\mathbb{E}\{(-1)^{T_{i2}} w_i X_{i1}\} = 0`$ (Eq. 9)
- $`\mathbb{E}\{(-1)^{T_{i1}+T_{i2}} w_i X_{i1}\} = 0`$ (Eq. 10)

At time 2, the conditions are conditional on the observed treatment at time 1 (Eq. 11, p. 1015), yielding two additional orthogonal conditions for covariates $`X_{i2}`$.

**Key insight**: the covariate balancing conditions at each time period require that the weights balance covariates across all potential current and future treatment conditions, conditional on the past treatment. This is summarized in Table 1 (p. 1015).

**General longitudinal case (Section 3.3)**: For $`J`$ time periods, the total number of covariate balancing conditions is $`\sum_{j=1}^{J} (2^J - 2^{j-1})`$ per covariate. The paper formalizes this using the $`2^J`$ factorial experiment framework (Box, Hunter, and Hunter 2005). A Hadamard matrix of order $`2^J`$ (whose rows are orthogonal) systematically enumerates all balancing conditions (Eq. 19, p. 1016). The "binding" conditions at each time period are identified by a selection matrix **R** that zeros out the non-binding first $`2^{j-1}`$ rows of the Hadamard matrix for time $`j`$ (Eq. 26, p. 1018). Table 2 (p. 1017) illustrates this for $`J = 3`$, showing which of the $`2^3 = 8`$ orthogonal conditions are binding at each time period.

**GMM estimation**: Since the number of moment conditions exceeds the number of parameters, the optimal GMM estimator (Hansen 1982) is used (Eq. 14, p. 1015):

```math
\hat{\beta} = \underset{\beta \in \Theta}{\text{argmin}} \text{vec}(\mathbf{G})^\top \mathbf{W}^{-1} \text{vec}(\mathbf{G})
```

where **G** is the sample moment matrix (Eq. 24, p. 1017) and **W** is the covariance matrix (Eq. 25, p. 1017).

### Low-rank approximation (Section 3.3)

Because the covariance matrix **W** has dimensions $`\{(2^J - 1) \times JK\} \times \{(2^J - 1) \times JK\}`$ (where $`K`$ is the number of covariates), which grows exponentially in $`J`$, the authors propose a low-rank approximation (CBPS-Approximate). Under the assumption that the correlation across balance conditions is zero, the covariance matrix simplifies to (Eq. 27, p. 1018):

```math
\tilde{\mathbf{W}} = \frac{1}{n} \sum_{i=1}^{n} \mathbf{I} \otimes \tilde{X}_i \tilde{X}_i^\top = \mathbf{I} \otimes \tilde{\mathbf{X}}^\top \tilde{\mathbf{X}}
```

This avoids the Kronecker product and inversion of a large matrix. The resulting estimator is still consistent even if the zero-correlation assumption does not hold, but no longer fully efficient (p. 1018). In simulations, the empirical performance is "not greatly affected by this approximation especially in a large sample size" (p. 1018).

### Extension to multiple binary treatments (Section 3.4)

Dynamic treatment regimes with $`J`$ time periods are a special case of $`J`$ multiple binary treatments. The difference is that for dynamic treatment regimes, some covariate balancing conditions (those corresponding to effects of past treatments and their interactions) are not binding for covariates at later time periods. For multiple binary treatments, all conditions are binding. The estimation proceeds identically aside from this difference (p. 1018-1019).

## Identification

The paper relies on the following identifying assumptions (stated in Section 2, p. 1014):

- **Sequential ignorability** (Eq. 1, p. 1014): $`Y_i(\bar{t}_J) \perp\!\!\!\perp T_{ij} \mid \bar{T}_{i,j-1} = \bar{t}_{j-1}, \bar{X}_{ij} = \bar{x}_j`$ at any time period $`j`$ for a given treatment history $`\bar{t}_J`$ and covariate history $`\bar{x}_j`$. This is the longitudinal generalization of conditional exchangeability (no unmeasured confounding at each time point, given the observed treatment and covariate history).

- **Positivity** (Eq. 2, p. 1014): $`0 < \Pr(T_{ij} = 1 \mid \bar{T}_{i,j-1} = \bar{t}_{j-1}, \bar{X}_{ij} = \bar{x}_j) < 1`$ at any time period $`j`$. The conditional probability of treatment is bounded away from zero and one.

- **Consistency**: "the observed outcome is given by $`Y_i = Y_i(\bar{T}_J)`$" (p. 1014) — the potential outcomes are linked to the observed outcome via the actually received treatment sequence.

- **No interference between units** (part of the consistency assumption): "[t]he assumption excludes the possible interference between units (but not between time periods), implying that the potential values of outcome and covariates are not influenced by the treatment history of other units" (p. 1014). The paper explicitly notes that it allows interference between time periods (i.e., past treatment can affect current covariates and outcomes) but not between units.

Under these assumptions, Robins (1999) showed that IPW can be used to consistently estimate $`\mathbb{E}\{Y_i(\bar{t}_J)\}`$ for any treatment sequence.

## Results

### Simulation studies (Section 4)

Four simulation scenarios with $`J = 3`$ time periods, sample sizes $`n \in \{500, 1000, 2500, 5000\}`$, and 2500 simulated datasets. Three methods compared: standard logistic regression (GLM), CBPS with optimal covariance matrix, and CBPS with low-rank approximation (CBPS-Approximate).

**Data-generating process**: Two structures for the treatment assignment model, illustrated in Figure 1 (p. 1017):
- Simulation 1 (Figure 1a): simple lag structure — treatment depends on exogenous covariates and the immediately previous treatment level only.
- Simulation 2 (Figure 1b): complex lag structure — treatment depends on exogenous covariates and all previous treatment levels.

Two covariate specifications per simulation: correct covariates vs. nonlinearly transformed covariates (to simulate functional form misspecification).

**Simulation 1 results (Figure 2, p. 1018)**:
- Correct model specification (rows 1, 3): all methods have small bias and RMSE, except that CBPS-Approximate has a greater bias than the other methods for one parameter in a small sample (p. 1019). "CBPS is slightly more efficient than the GLM" (p. 1019), consistent with the Hirano, Imbens, and Ridder (2003) overparameterization efficiency result.
- Misspecified model (rows 2, 4): "the bias and RMSE are large and even grow in sample size for GLM" (p. 1020). CBPS and CBPS-Approximate have "much smaller bias and RMSE across parameters" and "do not grow in sample size" (p. 1020).

**Simulation 2 results (Figure 3, p. 1020)**:
- Misspecified lag structure only (row 1): "the misspecified lag structure induces noticeable bias across all methods, with the CBPS methods showing modest gains in bias (first row) and RMSE (third row)" (p. 1020).
- Misspecified lag + transformed covariates (rows 2, 4): "standard GLM estimation leads to much larger bias and RMSE and this bias increases in the sample size. In contrast, the CBPS methods minimize the impact of model misspecification and stays within a reasonable range for bias and RMSE across all quantities of interest" (p. 1020).

### Empirical application (Section 5)

Application to Blackwell's (2013) negative campaign advertising dataset from political science, estimating the causal effect of negative advertising on candidate voteshare.

**Data**: 58 U.S. Senate and 56 gubernatorial candidates from 114 races held in 2000, 2002, 2004, and 2006. 126 races total in which ads were aired during the last five weeks. Five races dropped for missing data, seven noncompetitive races dropped. Five weekly time periods ($`t = 1, \ldots, 5`$). Binary treatment: whether candidate $`i`$ ran a negative campaign ($`T_{it} = 1`$) or remained positive ($`T_{it} = 0`$) (p. 1021).

**Covariates**: time-varying (Democratic share of polls, proportion of voters undecided, campaign length, lagged and twice-lagged treatment) and time-invariant (baseline Democratic voteshare, baseline proportion undecided, election year indicators, incumbency status, type of office) — 12 covariates per time period, yielding $`\sum_{j=1}^{5} 12 \times (2^5 - 2^{j-1}) = 1548`$ total covariate balancing conditions (p. 1021).

**Covariate balance results (Figure 4, p. 1021)**: The logistic regression produces greater imbalance than the CBPS more than 78% of the time across all balance conditions and time periods. The pattern is consistent over time, ranging from 75.6% (time 2) to 81.3% (time 4). Relative to the CBPS, the logistic regression has both a greater average absolute imbalance (0.84 vs. 0.24) and a larger spread in absolute imbalance (2.05 vs. 0.65) (p. 1021-1022).

**Treatment effect estimates (Table 3, p. 1022)**:

| Coefficient | GLM | CBPS | CBPS-Approx | GLM (cumulative) | CBPS (cumulative) | CBPS-Approx (cumulative) |
|---|---|---|---|---|---|---|
| (Intercept) | 55.69* (4.58) | 57.14* (1.83) | 57.38* (2.24) | 55.61* (3.06) | 57.08* (1.67) | 57.31* (1.96) |
| Negative (time 1) | 3.02 (4.51) | 5.86 (5.27) | 2.80 (4.72) | | | |
| Negative (time 2) | 3.54 (9.61) | 2.71 (9.21) | 4.81 (9.80) | | | |
| Negative (time 3) | -2.82 (12.44) | -3.93 (10.89) | -4.45 (13.62) | | | |
| Negative (time 4) | -8.22 (10.19) | -9.72 (7.75) | -8.69 (10.81) | | | |
| Negative (time 5) | -1.62 (0.96) | -1.98* (0.95) | -1.91 (0.99) | | | |
| Negative (cumulative) | | | | -1.18 (0.67) | -1.35* (0.38) | -1.43* (0.45) |
| $`R^2`$ | 0.05 | 0.14 | 0.10 | 0.03 | 0.10 | 0.08 |
| $`F`$ statistics | 1.03 | 3.44 | 2.49 | 3.08 | 12.43 | 10.06 |

(* indicates statistical significance at the 0.05 level; standard errors in parentheses; all results based on weighted linear regressions.)

Key empirical findings (p. 1022); the authors call the results "somewhat similar across the methods" before they turn to the differences:
- "[W]hen using the CBPS and CBPS-Approximate, the effects of negative advertisement are estimated appear to be more strongly negative than the GLM: the magnitude of estimates effects is larger and standard errors tend to be smaller."
- "$`R^2`$ and $`F`$ statistics are also greater when the weights are estimated using the CBPS and CBPS-Approximate."
- "[T]he low-rank approximation approach for the CBPS does not alter the results significantly."
- The computational time for the full CBPS was seven times as long as for CBPS-Approximate (p. 1021).

## Figures

Four figures were extracted from the source PDF via `extract-figures.py` (Docling 2.94.0); all four captions auto-matched at Tier 1 (Docling's primary caption slot) and all four images were visually verified against their captions. Three additional tables (Table 1, Table 2, Table 3) were backfilled as PNG renders from the Docling-detected bounding boxes (2026-06-09). Captions below reproduce the source with minor extraction spacing artifacts normalized (e.g., math spacing, the degree sign). Fidelity note: the auto-extracted image for Figure 3 captures the three coefficient-estimate columns but not the fourth (mean-potential-outcome) column its caption describes: the published figure itself has only three columns. This is flagged inline below.

### Figure 1 (PDF p. 5)
![Figure 1](../source-figures/imai-2015-robust-estimation-of-inverse-probability-weights/raw/fig-01-page-5.png)

*Figure 1. Treatment variable data-generating process in simulation studies. In the first set of simulations summarized by the diagram of panel (a), a relatively simple treatment assignment model is used and we only misspecify the functional form while maintaining the correct lag structure. In the second set of simulations summarized by the diagram of panel (b), a more complex data-generating process is used and we examine the impact of incorrectly specifying the lag structure. The results of these simulations are given in Figures 2 and 3, respectively. Source: Imai & Ratkovic (2015), JASA.*

*Figure from Imai and Ratkovic (2015), [original source](https://doi.org/10.1080/01621459.2014.956872). © its authors or publisher; not covered by this repository's licence.*

### Figure 2 (PDF p. 6)
![Figure 2](../source-figures/imai-2015-robust-estimation-of-inverse-probability-weights/raw/fig-02-page-6.png)

*Figure 2. Impact of treatment assignment model misspecification based on simulations with correct lag structure. Two cases are considered where the treatment assignment model is either correctly specified (first and third rows) or misspecified (second and fourth rows). In the latter scenario, the regression model is misspecified while the correct lag structure is maintained. The first three columns show the bias and root mean squared error (RMSE) for the estimated regression coefficients of the three treatment variables (one for each of the three time periods) from the marginal structural model. The final column presents the bias and RMSE for the estimated mean potential outcome, E(Y_i(t_1, t_2, t_3)), averaged across eight unique treatment sequences. Overall, CBPS (thick solid lines) and CBPS with low-rank approximation (thick dash lines) outperform the GLM (thin dot-dashed lines) when the model is misspecified. The dotted lines represent the results for the estimates based on the true weights. Source: Imai & Ratkovic (2015), JASA.*

*Figure from Imai and Ratkovic (2015), [original source](https://doi.org/10.1080/01621459.2014.956872). © its authors or publisher; not covered by this repository's licence.*

### Figure 3 (PDF p. 8)
![Figure 3](../source-figures/imai-2015-robust-estimation-of-inverse-probability-weights/raw/fig-03-page-8.png)

*Figure 3. Impact of treatment assignment model misspecification based on simulations with incorrect lag structure. Two cases are considered. In the first scenario, the lag structure is incorrectly specified. In the latter scenario, additionally the functional form is misspecified by transforming covariates. The first three columns show the bias and root mean squared error (RMSE) for the estimated regression coefficients of the three treatment variables (one for each of the three time periods) from the marginal structural model. The final column presents the bias and RMSE for the estimated mean potential outcome, E(Y_i(t_1, t_2, t_3)), averaged across eight unique treatment sequences. Overall, CBPS (thick solid lines) and CBPS-Approximate (thick dash lines) outperform the GLM (thin dot-dashed lines) when the model is misspecified. The dotted lines represent the results for the estimates based on the true weights. Source: Imai & Ratkovic (2015), JASA. (Note: the published figure shows only the three coefficient columns, although its caption describes a fourth.)*

*Figure from Imai and Ratkovic (2015), [original source](https://doi.org/10.1080/01621459.2014.956872). © its authors or publisher; not covered by this repository's licence.*

### Figure 4 (PDF p. 9)
![Figure 4](../source-figures/imai-2015-robust-estimation-of-inverse-probability-weights/raw/fig-04-page-9.png)

*Figure 4. Absolute imbalance for each covariate balancing condition by time period. The results are compared between the logistic regression (vertical axis) and the CBPS (horizontal axis). The imbalances for all balance conditions appear together in the top left plot, and they are broken out by time period in the remaining five plots. Points above the 45° line indicate that a better balance is achieved for the CBPS than the logistic regression. Overall, the covariate balance achieved by the logistic regression tends to be worse than the CBPS. Source: Imai & Ratkovic (2015), JASA.*

*Figure from Imai and Ratkovic (2015), [original source](https://doi.org/10.1080/01621459.2014.956872). © its authors or publisher; not covered by this repository's licence.*

### Table 1 (page 3)
![Table 1](../source-figures/imai-2015-robust-estimation-of-inverse-probability-weights/curated/table-1-page-3.png)

*Table 1. Orthogonal representation of covariate balancing moment conditions in the two time period case. Source: Imai & Ratkovic (2015), JASA.*

*Table from Imai and Ratkovic (2015), [original source](https://doi.org/10.1080/01621459.2014.956872). © its authors or publisher; not covered by this repository's licence.*

### Table 2 (page 5)
![Table 2](../source-figures/imai-2015-robust-estimation-of-inverse-probability-weights/curated/table-2-page-5.png)

*Table 2. Orthogonal representation of covariate balancing moment conditions in the three time period case using the 2³ factorial experiment framework. Source: Imai & Ratkovic (2015), JASA.*

*Table from Imai and Ratkovic (2015), [original source](https://doi.org/10.1080/01621459.2014.956872). © its authors or publisher; not covered by this repository's licence.*

### Table 3 (page 10)
![Table 3](../source-figures/imai-2015-robust-estimation-of-inverse-probability-weights/curated/table-3-page-10.png)

*Table 3. Estimated average causal effects of negative advertising on candidate's voteshare. Source: Imai & Ratkovic (2015), JASA.*

*Table from Imai and Ratkovic (2015), [original source](https://doi.org/10.1080/01621459.2014.956872). © its authors or publisher; not covered by this repository's licence.*

## Limitations

Stated limitations and caveats from the paper:

1. **Exponential growth of balancing conditions**: "the number of these conditions grows exponentially as the number of time period increases" (p. 1013, abstract). While the low-rank approximation addresses this computationally, the sparse-data problem with many time periods remains: "the data will become sparse and some treatment sequences have extremely small number of observations" (p. 1022).
2. **Binary treatment only**: The method as presented applies to binary treatments at each time period. The paper does not discuss extension to continuous treatments; the binary-only scope is evident from the method's design (treatment histories are elements of $`\{0,1\}^J`$) but is not explicitly flagged by the authors as a limitation or future direction.
3. **Low-rank approximation is not fully efficient**: "when this assumption [zero correlation across balance conditions] does not hold, the resulting GMM estimator is still consistent but no longer efficient" (p. 1018). However, empirical performance "is not greatly affected by this approximation especially in a large sample size."
4. **Moment selection**: "the application of moment selection methods may be useful" when the number of time periods is large and the data become sparse (p. 1022) — this is noted as an open research direction.
5. **Parametric treatment assignment model still required**: The CBPS improves robustness to functional form misspecification within a parametric model class (logistic regression), but the parametric form must still be specified. The authors identify nonparametric estimation via empirical likelihood as "[o]ne possible future research agenda" where "better covariate balance might be achieved" (p. 1022), framing it as a future direction rather than a limitation of the current work.

## Connections

- Method root: [ip-weighting](../methods/ip-weighting.md), [marginal-structural-models](../methods/marginal-structural-models.md)
- Synthesis (Group A — this paper is a named source): [stable-ip-weight-estimation-2015-2021](../syntheses/stable-ip-weight-estimation-2015-2021.md)
- IP weighting textbook treatment: [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) (depends-on) — Ch 12 signals this paper as part of the post-textbook methodological frontier on stable IP weight estimation (p. 171)
- Time-varying treatments textbook treatment: [src-hernan-2020-what-if-ch19-time-varying-treatments](src-hernan-2020-what-if-ch19-time-varying-treatments.md), [src-hernan-2020-what-if-ch20-treatment-confounder-feedback](src-hernan-2020-what-if-ch20-treatment-confounder-feedback.md), [src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments](src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments.md)
- Propensity scores: [src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores](src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores.md)
- Identifying assumptions: `[[wiki/assumptions/conditional-exchangeability|assumes]]`, `[[wiki/assumptions/positivity|assumes]]`, [consistency](../assumptions/consistency.md) (assumes), `[[wiki/assumptions/no-interference|assumes]]`
- Estimands: `[[wiki/estimands/ate]]`
- Related software: R package CBPS (Fong, Ratkovic, and Imai 2014), available on CRAN
- Related sources (not yet ingested): Imai and Ratkovic (2014) *JRSS-B* 76:243-263 (cross-sectional CBPS); Robins (1999) MSM introduction; Robins, Hernán, and Brumback (2000) *Epidemiology* 11:550-560 (MSMs in epidemiology)

## Common confusions

Per CLAUDE.md §Disambiguation Dictionary (Tier 1 Q4 mandatory):

- **Propensity score matching (PSM) vs Inverse probability weighting (IPW)** — This paper develops an improved IPW estimation procedure, not a matching procedure. Both PSM and IPW use the propensity score, but IPW reweights all observations by $`1/P(A|L)`$ (or its stabilized variant) whereas PSM matches treated to control units on the propensity score and discards unmatched units. The CBPS modifies how the propensity score (and hence the weights) are estimated, not the weighting-vs-matching choice. The improvement is in making the IPW weights more robust to treatment model misspecification by incorporating covariate balancing conditions into the estimation.

- **ATE vs ATT** — The paper targets the marginal mean potential outcome $`\mathbb{E}\{Y_i(\bar{t}_J)\}`$ for all possible treatment sequences $`\bar{t}_J`$, which corresponds to ATE (the average treatment effect over the entire population). ATT would restrict estimation to the treated subgroup. MSMs as described here estimate population-level effects via IPW, not treatment-group-restricted effects.

- **Estimand vs Estimator vs Estimate** — The estimand here is the marginal mean potential outcome or the MSM regression coefficient; how the IPW weights are computed belongs to the estimator. The CBPS proposes a different estimator (GMM-based propensity score estimation incorporating balance conditions) for the same estimand that standard logistic regression targets. The paper's contribution is entirely at the estimator level: making MSM weight estimation more robust, not redefining the causal estimand.

## Quotes

> "Despite their theoretical appeal, a main practical difficulty of MSMs is the required estimation of inverse probability weights. Using simulation and empirical studies, a number of previous studies have found that MSMs can be highly sensitive to misspecification of treatment assignment model even when the number of time periods is moderate [...]." (p. 1013)

> "The key idea of the CBPS is to estimate the propensity score such that the resulting covariate balance is improved. Therefore, the CBPS is robust in the sense that even under a misspecified treatment assignment model, the covariate balancing conditions, which are used as estimating equations, are improved." (p. 1014)

> "We show that, at every time period, MSM weights must balance across all potential future treatment assignments, conditional on the past treatment assignment." (p. 1013)

> "Unlike the GLM, both the bias and RMSE do not grow in sample size, thereby outperforming the standard estimation technique." (p. 1020, describing CBPS performance under misspecification)

> "The logistic regression produces greater imbalance more than 78% of the time, and this pattern is consistent over time, ranging from 75.6% in time 2 to 81.3% in time 4." (p. 1021-1022)

## Open Questions

Questions raised by the paper but not fully answered (own additions, traceable to the paper's scope):

1. **Continuous treatments**: The paper handles binary treatments at each time point. How does the CBPS framework extend to continuous treatments in the longitudinal setting? The paper does not discuss this extension, but it connects to the broader stable-weight estimation frontier signalled by Hernán-Robins Ch 12 (p. 171).
2. **Moment selection with many time periods**: When $`J`$ is large, the $`2^J`$ balancing conditions become combinatorially explosive and the data sparse. The authors note that "the application of moment selection methods may be useful" (p. 1022) — which conditions should be prioritized?
3. **Nonparametric estimation**: Can the CBPS be combined with nonparametric or semiparametric propensity score estimation (e.g., empirical likelihood, as the authors suggest on p. 1022) to eliminate reliance on logistic regression entirely?
4. **Double robustness**: The paper notes that because CBPS focuses on weight estimation alone, it can be combined with outcome modeling to achieve double robustness (citing Yu and van der Laan 2006; Graham, Campos de Xavier Pinto, and Egel 2012). How does this combination perform empirically in the longitudinal setting?
5. **Relationship to later balancing-weight methods**: How does this longitudinal CBPS relate to the entropy balancing (Hainmueller 2012, cited in the paper) and other optimization-based weighting methods that have since been developed for time-dependent confounding? *(Note: Hainmueller 2012 is cited in the paper; subsequent literature on optimal balancing weights is out-of-source context from the vault.)*

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-06 — [figures-backfill]: Extracted 4 figures from the source PDF via `extract-figures.py` (Docling 2.94.0) into `source-figures/imai-2015-robust-estimation-of-inverse-probability-weights/`; added the `## Figures` section + `figures_manifest:`. All four captions auto-matched at Tier 1; all four images visually verified against their captions. Fidelity note: the auto-extracted image for Figure 3 captures only the three coefficient-estimate columns, not the fourth (mean-potential-outcome) column its caption describes — Docling dropped that panel; flagged inline in the figure caption (`manifest.json` preserved as wrapper ground truth, not hand-edited). Content augmentation only — `status` stays `audit-passed` (`audit_scope`/`audited_on`/`audited_by` preserved); `last_updated` already 2026-06-06.
- 2026-06-09 — [table-backfill]: Backfilled 3 Docling-detected-but-not-copied tables (Table 1 p.3, Table 2 p.5, Table 3 p.10 — the orthogonal-moment-condition and voteshare-estimate tables) as PNG renders → `curated/`; added `## Figures` entries + `manifest.json` `figures[]` entries (Convention 11 v2.3 dropped-table-backfill case). Rendered from the Docling element bbox via PyMuPDF (BOTTOMLEFT→top-left clip); every cell cross-checked ≥2× (Docling grid + visual render + pdftotext) plus an independent Opus image-correspondence subagent check per table — the rendered images preserve the +/−, check/cross, superscript and significance-asterisk glyphs that the Docling text-grid had garbled. Content augmentation — `status` stays `audit-passed`; `last_updated` → 2026-06-09. Verification ladder: L3.
- 2026-06-09/06-10 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 4 fixes applied: (IMAI-D6-01) manifest idx 0-3 attribution corrected from solo-author to co-author format matching idx 4-6; (IMAI-D2-01) Limitations item 5 direct-quote voice restored to match PDF verbatim; (IMAI-D9-01) Figures introductory paragraph updated to acknowledge 3 backfilled tables; (IMAI-D2-02) Results inline quote p. 1022 removed spurious "to" — PDF reads "estimated appear to be", not "estimated to appear to be" (author's published grammar preserved verbatim); residual fixes + log consolidation in confirming round. status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-21 — [hardening-sweep] (full-80 batch4, audit-only — status stays ai-verified): 2 fixes. (1) §Methods GMM-estimator page-cite `(Eq. 14, p. 1016)` → `(Eq. 14, p. 1015)` — the optimal-GMM equation is on p. 1015 (PDF running-header confirmed). (2) §Limitations item 1 restored the abstract's verbatim wording inside the quotation marks ("the number of these conditions grows exponentially…", p. 1013); the page had substituted the paraphrase "covariate balancing conditions" inside the quote. Beyond-cosmetic (numeric page token + verbatim-quote restoration) → page appended to `cross-verify-queue.md` (stale-reverify); GPT /cross-verify deferred to the end-of-run stale-reverify phase. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch4.md`.

</details>
