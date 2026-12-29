---
title: "Optimal Balancing of Time-Dependent Confounders for Marginal Structural Models"
type: source
tags:
  - MSM
  - IPW
  - IPTW
  - CBPS
  - balancing-weights
  - time-varying-treatment
  - time-dependent-confounding
  - ATE
  - causal-inference
  - convex-optimization
  - RKHS
  - informative-censoring
created: 2026-06-06
last_updated: 2026-12-29
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-09
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources:
  - kallus2021optimalbalancingtimedependent
citation_key: kallus2021optimalbalancingtimedependent
study_design: methods-paper
doi: 10.1515/jci-2020-0033
paradigm: Robins
estimand: ATE
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1515/jci-2020-0033](https://doi.org/10.1515/jci-2020-0033)

# Optimal Balancing of Time-Dependent Confounders for Marginal Structural Models

**Kallus N, Santacatterina M.** *Journal of Causal Inference.* 2021;9(1):345-369. doi:10.1515/jci-2020-0033. The version read is the preprint arXiv:1806.01083v2 (2019): all page, equation and figure locators, results and figures on this page are from it.

## TL;DR

The paper presents Kernel Optimal Weighting (KOW), a convex-optimization-based method for fitting marginal structural models (MSMs) that directly minimizes the imbalance of time-dependent confounders while simultaneously penalizing extreme weights to control precision. KOW addresses two key limitations of standard IPTW for MSMs: sensitivity to treatment model misspecification and extreme weights from near-positivity violations. The number of balancing conditions grows linearly in the number of time periods (not exponentially like the number of treatment regimes), and the method can be extended to handle informative censoring.

## Background

Marginal structural models (MSMs) estimate the causal effect of a time-varying treatment from longitudinal observational data (Robins, 2000; Robins et al., 2000). The standard approach uses inverse probability of treatment weighting (IPTW), which creates a pseudo-population where time-dependent confounders are balanced over time by weighting each subject by the inverse of their probability of being treated given covariates (Rosenbaum and Rubin, 1983; Robins et al., 2000, p. 3).

Two problems arise with standard IPTW in this setting (p. 3-4):

1. **Extreme weights from practical positivity violations.** Even when positivity holds theoretically, propensities close to 0 or 1 produce extreme and unstable weights, leading to high-variance estimates (Kang and Schafer, 2007; Robins et al., 1995; Scharfstein et al., 1999).
2. **Sensitivity to treatment model misspecification.** MSMs using IPTW are highly sensitive to misspecification of the treatment assignment model, which can produce biased estimates (Kang and Schafer, 2007; Lefebvre et al., 2008; Cole and Hernán, 2008).

Previous approaches to address these problems include: truncation of extreme weights (Cole and Hernán, 2008; Xiao et al., 2013), shrinkage (Santacatterina et al., 2019), stabilized-IPTW (sIPTW) which normalizes weights by the marginal probability of treatment (Robins et al., 2000), and covariate balancing propensity score (CBPS) which uses the generalized method of moments to find logistic regression coefficients that improve balance (Imai and Ratkovic, 2015).

The paper's proposed method, KOW, extends the kernel optimal matching approach of Kallus (2016) and Kallus et al. (2018) from the cross-sectional to the longitudinal setting with time-dependent confounders (p. 4-5).

## Methods

### Estimand

The target estimand is the parameter $`\boldsymbol{\beta}`$ of a marginal structural model $`E[Y(\bar{a})] = g(\bar{a}, \boldsymbol{\beta})`$, which models the mean potential outcome as a known function of the treatment regime $`\bar{a} \in \mathcal{A} = \{0,1\}^T`$ (eq. 3, p. 7). A commonly used MSM is the additive model $`g(\bar{a}, \boldsymbol{\beta}) = \beta_1 + \beta_2 \sum_{t=1}^{T} a_t`$, where $`\beta_2`$ is the causal parameter of interest (p. 7).

### Defining imbalance (Section 3.1)

Under the assumptions of consistency, positivity, and sequential ignorability, the authors decompose the difference between the weighted average of observed outcomes among the $`\bar{a}`$-treated units and the average potential outcome $`E[Y(\bar{a})]`$ into a sum of $`T`$ discrepancies, one for each time step (Theorem 1, p. 12):

```math
E[W \mathbb{1}[\bar{A} = \bar{a}] Y] - E[Y(\bar{a})] = \sum_{t=1}^{T} \delta_{a_t}^{(t)}(W, g_{\bar{a}}^{(t)})
```

where each discrepancy $`\delta_{a_t}^{(t)}`$ measures a discrepancy at time $`t`$ between the weighted units treated at level $`a_t`$ and the whole population: in the baseline confounders at $`t = 1`$, and in treatment and confounder histories, with the population weighted too, at $`t \geq 2`$ (p. 11). Imbalance is then defined as the average squared discrepancy over all treatment regimes (eq. 8, p. 12).

### Worst-case imbalance (Section 3.2)

Since the discrepancy functions depend on unknown functions $`g_{\bar{a}}^{(t)}`$, the authors consider worst-case discrepancies by taking suprema over unit-norm functions (p. 14). A key result is that the worst-case discrepancy at time $`t`$ depends only on the treatment at that time ($`a_t`$), not on the entire treatment trajectory $`\bar{a}`$ (p. 14). This means the number of discrepancies to minimize grows **linearly** in $`T`$ rather than exponentially like the number of treatment regimes $`2^T`$. [The decomposition in eq. 9 yields $`2T`$ terms: $`\Delta_0^{(t)}`$ and $`\Delta_1^{(t)}`$ at each time point.]

### KOW optimization problem (Sections 3.3-3.4)

The method finds weights by solving a quadratic optimization problem that minimizes worst-case imbalance plus a penalty for deviation from uniform weights (eq. 10, p. 15):

```math
\min_{W_{1:n} \in \mathcal{W}} \mathcal{B}^2(W_{1:n}) + \lambda \|W_{1:n} - e\|_2^2
```

where $`\mathcal{W}`$ is the space of nonnegative weights, $`e`$ is the vector of ones, and $`\lambda`$ controls the trade-off between imbalance and precision. When the seminorms are specified as RKHS norms given by kernels $`\mathcal{K}_t`$, the worst-case discrepancies become convex-quadratic functions of the weights (Theorem 2, p. 16), yielding the final KOW problem (eq. 12, p. 17):

```math
\min_{W_{1:n} \in \mathcal{W}} \frac{1}{2} W_{1:n}^T K_\lambda^\circ W_{1:n} - e^T K_\lambda W_{1:n}
```

which can be solved with off-the-shelf quadratic programming solvers.

### Practical guidelines (Section 4)

The authors recommend using product kernels $`\mathcal{K}_t = \mathcal{K}_t^{(1)} \cdot \mathcal{K}_t^{(2)}`$ with a linear kernel for the treatment history and a polynomial kernel for the confounder history (p. 17-18). In simulations, the product of a linear kernel and a quadratic kernel ($`d=2`$) outperformed all comparators with respect to MSE. Hyperparameters ($`\theta`$) and the penalization parameter $`\lambda`$ are tuned via Gaussian process marginal likelihood (p. 18-19).

### Extension to informative censoring (Section 6)

Under the additional assumption of sequentially ignorable censoring ($`Y(\bar{a}) \perp\!\!\!\perp \bar{C}_t \mid \bar{A}_t, \bar{X}_t`$, eq. 13, p. 33), KOW extends to handle informative censoring by restricting the discrepancies to uncensored units (Theorem 3, p. 34). The resulting optimization problem (eq. 16, p. 34) has the same quadratic form as the base KOW but with modified indicator matrices that condition on uncensored status.

## Identification

The paper explicitly states and relies on the following identifying assumptions (p. 7):

- **Consistency and non-interference** (also known as SUTVA; Rubin, 1980): the potential outcomes are well-defined and the observed outcome corresponds to the potential outcome of the treatment regime applied to that unit, i.e., $`Y = Y(\bar{A})`$. (p. 7, citing Imbens and Rubin, 2015; Hernán and Robins, 2010.)
- **Positivity**: for each time $`t = 1, \ldots, T`$, the probability of being treated at time $`t`$ conditioned on the treatment history up to time $`t-1`$ and the confounder history up to time $`t`$, is not 0 or 1 (eq. 1, p. 7).
- **Sequential ignorability** (sequential exchangeability): the potential outcome $`Y(\bar{a})`$ is independent of treatment assignment at time $`t`$, given the treatment history up to time $`t-1`$ and the confounder history up to time $`t`$ (eq. 2, p. 7). Formally: $`Y(\bar{a}) \perp\!\!\!\perp A_t \mid \bar{A}_{t-1}, \bar{X}_t`$ for all $`t`$.

For the informative censoring extension (Section 6), an additional assumption is required:

- **Sequentially ignorable censoring**: $`Y(\bar{a}) \perp\!\!\!\perp \bar{C}_t \mid \bar{A}_t, \bar{X}_t`$ (eq. 13, p. 33).

## Results

### Simulation study (Section 5)

The simulations used $`T = 3`$ time periods, 3 time-dependent confounders, sample sizes $`n = 100, \ldots, 1000`$, and 1,000 replications per scenario (p. 20-21). Two data-generating scenarios: (1) linear treatment model, (2) nonlinear (quadratic) treatment model. The true causal parameter $`\beta_2 = 0.8`$ in both scenarios (implicit from DGP, p. 21).

**Key simulation results** (Section 5.2, p. 23-24):

| Finding | Source location |
|---|---|
| KOW outperformed IPTW, sIPTW, and CBPS with respect to MSE across all sample sizes and all simulation scenarios | p. 23-24 |
| In the linear-overspecified scenario, KOW outperformed the other methods with respect to MSE across all sample sizes | p. 23, Figure 1 |
| In the nonlinear-misspecified scenario, KOW and sIPTW performed similarly with respect to bias, while KOW outperformed IPTW, sIPTW, and CBPS with respect to MSE across all sample sizes | p. 23, Figure 2 |
| In the nonlinear-correct scenario, KOW, IPTW, and sIPTW had similar bias, with KOW outperforming the other methods with respect to MSE across all sample sizes | p. 23-24, Figure 2 |
| In the linear-correct scenario, IPTW had lower bias than KOW in small samples, but for larger samples KOW had smaller bias | p. 23, Figure 1 |
| The marginal likelihood approach to tuning $`\lambda`$ produced values near the MSE-minimizing $`\lambda`$ across all scenarios | p. 27, Figures 3-4 |

**Computational time** (Section 5.2.3, p. 30-31):

| Finding | Source location |
|---|---|
| KOW was slower than both CBPS versions at small $`T`$; its time grew linearly in $`T`$, that of both CBPS versions exponentially | p. 31, Figure 5 |
| KOW computation time remained constant as number of covariates increased; both CBPS versions increased, CBPS-full more rapidly (CBPS-approx stayed the fastest in the right panel) | p. 31, Figure 5 |
| For $`T = 3`$: tuning parameters = 21% of KOW time, constructing matrices = 78.8%, solving QP = 0.2% | p. 31 |

### Application 1: HIV treatment and time to death (Section 7.1)

Data from the Multicenter AIDS Cohort Study (MACS). Sample: $`n = 344`$ people living with HIV (PLWH) who started treatment after 2001, 760 visits, maximum $`T = 8`$ visits per person (p. 35). Time-dependent confounders: CD4 cell count, white blood cell count, red blood cell count, platelets. Time-invariant confounder: age at baseline (p. 35).

| Method | Estimated HR | Robust SE | Source |
|---|---|---|---|
| KOW ($`\mathcal{K}_1`$, linear) | 0.40* | (0.30) | Table 1, p. 38 |
| KOW ($`\mathcal{K}_2`$, polynomial) | 0.48* | (0.28) | Table 1, p. 38 |
| IPTCW | 0.14 | (1.15) | Table 1, p. 38 |
| sIPTCW | 1.25 | (0.30) | Table 1, p. 38 |

\* indicates statistical significance at the 0.05 level. KOW solution time: 13.5 seconds (p. 37).

Both KOW kernel specifications showed a protective effect of HIV treatment on time to death (HR < 1, statistically significant). IPTCW showed a similar direction but with much lower precision (SE = 1.15), yielding a non-significant result. sIPTCW showed a non-significant result in the opposite direction (HR = 1.25) (p. 37).

### Application 2: Negative advertising and election outcomes (Section 7.2)

Data from Blackwell (2013): 114 US elections held 2000-2006 (58 US Senate, 56 gubernatorial), 5-week trajectories (p. 38-39). Outcome: binary election outcome. Time-dependent confounders: Democratic share of polls, proportion of undecided voters, campaign length. Time-invariant confounders: baseline Democratic vote share, proportion of undecided voters, status of incumbency, election year, and type of office (p. 39).

**Selected results from Table 2** (p. 41):

| Time period | KOW ($`\mathcal{K}_1`$) | KOW ($`\mathcal{K}_2`$) | IPTW | sIPTW | CBPS-full | CBPS-approx |
|---|---|---|---|---|---|---|
| Negative$`_4`$ (coeff / SE) | -7.16* / (2.57) | -7.22* / (2.75) | -8.77* / (1.54) | 2.34 / (3.11) | -3.55 / (3.71) | -3.12 / (3.59) |
| Cumulative (coeff / SE) | -0.59 / (0.58) | -0.37 / (0.64) | -0.93 / (1.57) | 1.91 / (1.15) | -0.28 / (0.65) | -0.41 / (0.77) |

\* indicates statistical significance at the 0.05 level. No significant cumulative effect of negative advertising was found by any method (p. 40). KOW computation time: 12.6 seconds vs 104 seconds for CBPS-full and 3.8 seconds for CBPS-approx (p. 40).

## Figures

The full-PDF Docling extraction crashed with a Windows access violation (0xC0000005, a memory/render OOM on this 52-page preprint), so the five figures were extracted per-page via a pypdf single-page split + per-page Docling run (the documented per-page-OOM workaround). Figure 2 (page 26) was recovered in a follow-up single-page run after the initial page-scan regex missed its caption. Captions are reproduced verbatim from the PDF text layer (to preserve δ/λ glyphs). All five images were visually verified against their captions.

### Figure 1 (PDF p. 25)
![Figure 1](../source-figures/kallus-2021-optimal-balancing-of-time-dependent-confounders/raw/fig-01-page-25.png)

*Figure 1: Bias and MSE of the estimated time-varying treatment effect using KOW (solid), IPTW (dashed), sIPTW (dotted) and CBPS (dashed-dotted) when increasing the sample size from n = 100 to n = 1,000 in the linear-correct scenario (top panels) and in the linear-overspecified scenario (bottom panels). Source: Kallus & Santacatterina, arXiv:1806.01083v2 (2019).*

*Figure from Kallus and Santacatterina (2021), [original source](https://doi.org/10.1515/jci-2020-0033). © its authors or publisher; not covered by this repository's licence.*

### Figure 2 (PDF p. 26)
![Figure 2](../source-figures/kallus-2021-optimal-balancing-of-time-dependent-confounders/raw/fig-02-page-26.png)

*Figure 2: Bias and MSE of the estimated time-varying treatment effect using KOW (solid), IPTW (dashed), sIPTW (dotted) and CBPS (dashed-dotted) when increasing the sample size from n = 100 to n = 1,000, in the nonlinear-misspecified scenario (top panels) and in the nonlinear-correct scenario (bottom panels). Source: Kallus & Santacatterina, arXiv:1806.01083v2 (2019).*

*Figure from Kallus and Santacatterina (2021), [original source](https://doi.org/10.1515/jci-2020-0033). © its authors or publisher; not covered by this repository's licence.*

### Figure 3 (PDF p. 28)
![Figure 3](../source-figures/kallus-2021-optimal-balancing-of-time-dependent-confounders/raw/fig-03-page-28.png)

*Figure 3: Ratios of squared biases and MSEs comparing KOW with IPTW (solid), sIPTW (dashed) and CBPS (dotted) across values of λ = 0, . . . , 1500 in the linear-correct scenario (top panels) and in the linear-overspecified scenario (bottom panels). Ratios above 1 means that KOW had a lower bias or MSE. Vertical bars show the mean value of λ, across simulations, obtained as described in Section 5.2.1. Source: Kallus & Santacatterina, arXiv:1806.01083v2 (2019).*

*Figure from Kallus and Santacatterina (2021), [original source](https://doi.org/10.1515/jci-2020-0033). © its authors or publisher; not covered by this repository's licence.*

### Figure 4 (PDF p. 29)
![Figure 4](../source-figures/kallus-2021-optimal-balancing-of-time-dependent-confounders/raw/fig-04-page-29.png)

*Figure 4: Ratios of squared biases and MSEs comparing KOW with IPTW (solid), sIPTW (dashed) and CBPS (dotted) across values of λ = 0, . . . , 3,000 in the nonlinear-misspecified scenario (top panels) and in the nonlinear-correct scenario (bottom panels). Ratios above 1 means that KOW had a lower bias or MSE. Vertical bars show the mean value of λ = 0, . . . , 3,000, across simulations, obtained as described in Section 5.2.1. Source: Kallus & Santacatterina, arXiv:1806.01083v2 (2019).*

*Figure from Kallus and Santacatterina (2021), [original source](https://doi.org/10.1515/jci-2020-0033). © its authors or publisher; not covered by this repository's licence.*

### Figure 5 (PDF p. 32)
![Figure 5](../source-figures/kallus-2021-optimal-balancing-of-time-dependent-confounders/raw/fig-05-page-32.png)

*Figure 5: Mean computational time in seconds of KOW (solid), CBPS with full covariate matrix (dashed), and CBPS with the low-rank approximation of the full matrix (dotted) over time periods when n = 100, p = 3 and T = 2, . . . , 10 (left panel) and over number of covariates, when n = 100, T = 5 and p = 3, . . . , 8 (right panel). Source: Kallus & Santacatterina, arXiv:1806.01083v2 (2019).*

*Figure from Kallus and Santacatterina (2021), [original source](https://doi.org/10.1515/jci-2020-0033). © its authors or publisher; not covered by this repository's licence.*

## Limitations

Limitations and caveats drawn from the paper, which has no limitations section of its own:

1. **Reliance on kernel choice.** The method's performance depends on the choice of kernel and its hyperparameters. The authors suggest using product kernels (linear for treatment history, polynomial for confounder history) and marginal likelihood tuning, but acknowledge "[m]any other choices of kernel are also possible and may be more appropriate in a particular application" (p. 18).
2. **Penalization parameter selection.** The choice of $`\lambda`$ controls the bias-variance trade-off; larger biases of KOW in some simulated cases are put down to choosing $`\lambda`$ "with an eye toward minimizing MSE" (p. 24); the authors use marginal likelihood but note that cross validation and other approaches may also be viable (p. 42-43). They also discuss reformulating the optimization as a constrained problem (bounded precision $`\xi`$ instead of penalized $`\lambda`$) following Santacatterina and Bottai (2018), which may be more interpretable for practitioners; the two formulations are equivalent via Lagrangian duality (p. 42).
3. **Quadratic penalty as a precision surrogate.** The squared distance from uniform weights serves as a convex surrogate for the variance of the WLS estimator (under homoskedasticity or bounded residual variances), but one may alternatively directly penalize the covariance matrix of the WLS estimator "at the cost of no longer being able to use convex-quadratic optimization" (p. 42).
4. **CBPS comparison incomplete in the HIV application.** CBPS was not compared in the HIV application because "it does not handle informative censoring" and "CBPS requires a complete $`n \times T`$ matrix of observed time-dependent confounders, while in the MACS dataset many entries are missing" (p. 36).
5. **Software dependencies.** The implementation used Gurobi as QP solver (the paper says that "off-the-shelf solvers" will do, p. 5) and Matlab's GPML toolbox for hyperparameter tuning, accessed from R via R.matlab (p. 22-23, 36-37).

## Connections

- Method root: [ip-weighting](../methods/ip-weighting.md) — KOW is proposed as an alternative to standard IPW for MSMs
- Identifying assumptions: [conditional-exchangeability](../assumptions/conditional-exchangeability.md), [positivity](../assumptions/positivity.md), [consistency](../assumptions/consistency.md), no-interference
- Related methods: [marginal-structural-models](../methods/marginal-structural-models.md), [propensity-score](../methods/propensity-score.md)
- Pitfalls addressed: extreme-weights, [model-misspecification](../pitfalls/model-misspecification.md)
- Synthesis: [stable-ip-weight-estimation-2015-2021](../syntheses/stable-ip-weight-estimation-2015-2021.md) (uses) — KOW contributes to the literature on stable IP weight estimation methods
- Related sources: Robins et al. (2000) foundational MSM paper; Imai and Ratkovic (2015) CBPS for MSMs; Hernán et al. (2000, 2001, 2002) MSM applications in HIV; Cole and Hernán (2008) constructing IPW for MSMs

## Common confusions

Per CLAUDE.md Disambiguation Dictionary (Tier 1 Q4 mandatory):

- **Estimand vs Estimator vs Estimate** — The paper's estimand is the MSM parameter $`\boldsymbol{\beta}`$ defined through $`E[Y(\bar{a})] = g(\bar{a}, \boldsymbol{\beta})`$, which is a population-level causal quantity (the estimand). KOW is the estimator: it produces weights that are plugged into WLS to yield the point estimate $`\hat{\boldsymbol{\beta}}`$. The paper compares estimators (KOW, IPTW, sIPTW, CBPS) targeting the same estimand but differing in how they construct weights.
- **Conditional exchangeability (Hernán-Robins) vs No unmeasured confounding (Rubin)** — The paper uses the term "sequential ignorability" (eq. 2, p. 7), citing both Imbens and Rubin (2015) and Hernán and Robins (2010). Sequential ignorability is the time-varying extension of conditional exchangeability: at each time point $`t`$, the potential outcome is independent of treatment assignment given the treatment and confounder history up to $`t`$.
- **PSM vs IPW** — KOW bypasses the propensity score estimation step entirely. Rather than first estimating propensity scores and then inverting them (as IPTW does) or matching on them (as PSM does), KOW directly optimizes weights to minimize covariate imbalance. The authors report that KOW is "more robust to model misspecification compared with the other methods" (p. 5); it requires a kernel specification and a QP solver.

## Quotes

> "Marginal structural models (MSMs) estimate the causal effect of a time-varying treatment in the presence of time-dependent confounding via weighted regression. The standard approach of using inverse probability of treatment weighting (IPTW) can lead to high-variance estimates due to extreme weights and be sensitive to model misspecification." (p. 2, Abstract)

> "Differently than IPTW, sIPTW and CBPS, in the next Section, we characterize imbalance as the discrepancies in observed average outcomes due to confounding, consider their worst case values, and use quadratic optimization to obtain weights that directly optimize the balance of time-invariant and time-dependent confounders over all possible weights while controlling precision." (p. 9)

> "What is important to note is that this shows that the discrepancies of interest are essentially the same regardless of the particular treatment regime trajectory $`\bar{a}`$. That is, to control the discrepancies for *all* trajectories $`\bar{a}`$ for *all* possible realizations of $`\overline{g}_{\bar{a}}`$, at any time point $`t`$, we are only concerned with the discrepancies of histories $`\bar{A}_{t-1}, \bar{X}_t`$ for those units treated at time $`t`$, $`A_t = 1`$, and for those not, $`A_t = 0`$." (p. 14)

> "In summary, KOW was less affected by the total number of time periods and covariates compared with CBPS with full and low-rank approximation matrix." (p. 31)

## Open Questions

1. How does KOW perform relative to more recent doubly-robust or targeted learning approaches (e.g., TMLE) for MSMs in the longitudinal setting? The paper compares only against IPTW, sIPTW, and CBPS.
2. Can the kernel choice be made adaptive or data-driven beyond the marginal likelihood approach? The authors acknowledge other kernels may be more appropriate for specific applications but do not provide a systematic selection framework.
3. What is the finite-sample behavior of KOW when the number of time periods $`T`$ is large relative to $`n`$? The HIV application had $`T = 8`$ with $`n = 344`$, but more extreme ratios were not explored.
4. The paper requires Gurobi (commercial) and Matlab. Is there an open-source implementation, and how does solver choice affect computational performance?
5. How does KOW extend to continuous or multi-valued treatments in the time-varying setting, beyond the binary treatment case studied here?

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-06 — [figures-backfill]: Extracted 5 figures from the source PDF into `source-figures/kallus-2021-optimal-balancing-of-time-dependent-confounders/`; added the `## Figures` section + `figures_manifest:`. The full-PDF Docling run crashed (0xC0000005 render OOM on the 52-page preprint), so figures were extracted per-page via a pypdf single-page split + per-page Docling run (per-page-OOM workaround). Captions transcribed verbatim from the PDF text layer (PyMuPDF) to preserve δ/λ glyphs. Figure 2 was recovered from page 26 in a follow-up run. All 5 images visually verified against their captions. Content augmentation only — `status` stays `audit-passed` (`audit_scope`/`audited_on`/`audited_by` preserved); `last_updated` already 2026-06-06.
- 2026-06-09 — [fidelity-fix]: Figure 1–5 caption labels restored to the source's colon form (`Figure N:` not `Figure N.`); the *Journal of Causal Inference* PDF uses colon labels, confirmed verbatim via the PDF text layer (pdftotext). Caption text otherwise unchanged. Content augmentation; `status` stays `audit-passed`; `last_updated` → 2026-06-09.
- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 4 fixes applied: (1) KAL-D6-01 restored 'covariates' in place of 'confounders' per p. 3 verbatim; (2) KAL-D3-01 bracketed the editorial 2T-term derivation to distinguish it from source text; (3) KAL-D3-02 restored 'non-interference' per p. 7 verbatim; (4) KAL-D3-03 restored 'to that unit' per p. 7 verbatim. status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-21 — [hardening-sweep] (full-80 batch4, audit-only — status stays ai-verified): clean (0 confirmed). Finder candidates triaged against the source; none was a raw→wiki fidelity error. Multi-year-citation spot-check (ch7-lesson extension): the page carries only an editorial cross-reference, no Author YYYY,ZZZZ citation to mis-split. No fix; status unchanged, not queued. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch4.md`.

</details>
