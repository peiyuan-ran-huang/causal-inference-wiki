---
title: "Treatment heterogeneity with right-censored outcomes using grf"
type: source
tags:
  - causal-inference
  - CATE
  - RMST
  - ATE
  - RATE
  - causal-survival-forest
  - survival-analysis
  - right-censoring
  - grf
  - doubly-robust
  - treatment-effect-heterogeneity
  - machine-learning
created: 2026-06-25
last_updated: 2026-12-27
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-26
audited_by: opus-confirming-ci-audit-wf-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-26
sources:
  - sverdrup2023treatmentheterogeneityrightcensored
citation_key: sverdrup2023treatmentheterogeneityrightcensored
study_design: methods-paper
arxiv_id: 2312.02482
doi: 10.48550/arXiv.2312.02482
paradigm: Rubin
estimand: CATE
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-26 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.48550/arXiv.2312.02482](https://doi.org/10.48550/arXiv.2312.02482)

# Treatment heterogeneity with right-censored outcomes using grf

## TL;DR
A software-review / tutorial article (Sverdrup & Wager) walking through how to estimate **conditional average treatment effects (CATEs)** for **right-censored time-to-event outcomes** using the function `causal_survival_forest` (Cui et al., 2023) in the R package **grf**. The default estimand is the CATE on the **restricted mean survival time (RMST)**, $`\tau(x) = E[\min(T_i(1), h) - \min(T_i(0), h) \mid X_i = x]`$, with an option (`target = "survival.probability"`) to instead target the difference in survival probabilities at a horizon $`h`$. Worked on the National Job Training Partnership Act employment-training RCT (~11 000 subjects; time-to-job outcome subject to random censoring), the piece demonstrates several tools for heterogeneity analysis: a doubly robust ATE, the CATE distribution, `best_linear_projection`, and the RATE / TOC / AUTOC machinery for testing whether the estimated CATE function detects real treatment-effect heterogeneity.

## Background
This is a **software-review / tutorial piece**, not an empirical study or a methods-development paper. It walks the reader through using an existing function rather than developing or proving new theory; the underlying method and its assumptions are referred to the primary methods paper, **Cui et al. (2023)** ("Estimating heterogeneous treatment effects with right-censored data via causal survival forests", *JRSS-B*, 85(2), 2023). The implementation builds on the **grf** ("generalized random forests") package — Athey, Tibshirani & Wager (2019, *Annals of Statistics*) and the package itself (Tibshirani et al., 2024, R package version 2.3.2) — and the forest construction extends Breiman's (2001) random forests.

**Provenance / venue note** (the gotcha worth recording): the byline reads "Stanford GSB, February 2024", and the document is **arXiv version 3** (`arXiv:2312.02482v3 [stat.CO]`, 25 Feb 2024). Its arXiv record calls it a "[s]oftware review article prepared for January 2024 ASA Lifetime Data Science newsletter" and lists no journal reference (looked up 2026-12-26); whether the newsletter printed it was not checked. It should *not* be described as a preprint awaiting publication. The citation-key/slug year is **2023** (BibTeX) while the year of the newsletter issue it was prepared for is **2024** — both are true and refer to different things.

## Methods
Adapting the source-template Methods structure to a software-tutorial:

**Setting.** An unconfounded binary treatment $`W_i \in \{0, 1\}`$, covariates $`X_i`$, and a right-censored time-to-event outcome. The survival time $`T_i`$ is not necessarily observed; instead one observes the recorded time $`Y_i = \min(T_i, C_i)`$ (where $`C_i`$ is the $`i`$-th unit's censoring time) together with the event indicator $`D_i = \mathbb{1}(T_i \le C_i)`$.

**Estimand.** The CATE on the restricted mean survival time (RMST):
```math
\tau(x) = E[\min(T_i(1), h) - \min(T_i(0), h) \mid X_i = x],
```
where $`T_i(1), T_i(0)`$ are the potential survival outcomes in the two treatment arms and $`h`$ is "some chosen maximum considered time" (a truncation horizon). A **Remark** notes the function can instead target the conditional difference in survival probabilities,
```math
\tau(x) = P[T_i(1) > h \mid X_i = x] - P[T_i(0) > h \mid X_i = x],
```
by supplying the argument `target = "survival.probability"`.

**Algorithm (`causal_survival_forest`).** A flexible forest-based approach that extends Breiman's (2001) random forest. Two stages: (1) estimate a number of auxiliary **"nuisance" components** — such as propensity scores and survival curves for both the survival and the censoring process — using **regression forests** and **random survival forests** respectively; (2) train a **final forest** that directly targets the CATEs via a **Neyman-orthogonal construction** using those nuisance-component estimates. The full algorithm is referred to Cui et al. (2023).

**Data application.** The National Job Training Partnership Act employment-training **randomized controlled trial** (the source's prose abbreviates this "JPTA"; the dataset and code comments label it "JTPA"). It assessed the impact of eligibility for an employment-training program on employment outcomes; unemployed participants were interviewed at enrollment (before randomization) and re-interviewed between one and three years post-enrollment. The processed copy used (~11 000 entries) was made available on GitHub by Crommen et al. (2023). Variables: outcome `Y` = days of unemployment; event indicator `D` = 1 if the subject had a job by the second survey, 0 = censored; treatment `W` = 1 if eligible to enroll; covariates = age, high-school diploma (`hsged`), race (white), children, marital status, and gender (male).

**RCT-specific handling.** Because the trial was randomized, the data are analyzed "as an RCT" by passing the **sample average treatment fraction** as the propensity score via the argument `W.hat`; the truncation parameter $`h`$ is supplied via `horizon`. The truncation time was set to **2 years ($`h = 720`$ days)** — chosen from the histogram of outcomes by event status, "at which point most subsequent observations are censored." The treatment indicator was **relabeled** `W.relabeled = 1 - W` so that the analysis measures the effect of *not* being offered the program (avoiding a negative sign standing for a beneficial effect — a positive sign then indicates the program is beneficial).

**Heterogeneity-analysis tools.** `best_linear_projection` (a doubly robust estimate of the linear projection $`\tau(X_i) = \beta X_i + \varepsilon_i`$ of the CATE onto chosen covariates); and `rank_average_treatment_effect` (**RATE**), which tests whether the estimated CATE function $`\hat\tau(\cdot)`$ can find stable subgroups that benefit more than others — operationalized via the **Targeting Operator Characteristic (TOC)** curve and the area under it (**AUTOC**).

## Identification
The source states two identifying assumptions explicitly and one identification requirement:

- **Unconfoundedness.** The treatment is described as an "unconfounded binary treatment". In the application this is delivered by randomization: the sample average treatment fraction is passed as the propensity score via `W.hat`.
- **Ignorable censoring.** "We assume that censoring is ignorable; see Cui et al. (2023) for a precise statement." In the worked example the censoring (driven by different survey delays post-enrollment) "appears plausibly ignorable here and so causal survival forests can be used to correct for it."
- **RMST truncation for identification.** "Our estimand is the RMST, and so we need to choose some suitable truncation time for the mean survival time to be identified." A finite horizon $`h`$ is required so the (restricted) mean is identified despite censoring of long durations.

Estimation uses a **Neyman-orthogonal** construction: the final forest targets the CATEs using the estimated nuisance components (such as propensity, survival, censoring). The source also calls its ATE and `best_linear_projection` estimates doubly robust.

## Results
All numbers below are copied verbatim from the source's output blocks.

- **Doubly robust ATE** for $`E[\min(T_i(1), h) - \min(T_i(0), h)]`$: **estimate 27.2, std.err 5.4**. "The ATE is positive and significant, indicating that not being offered the program led to a longer spell of unemployment. That is, the program appears on average to be beneficial."
- **CATE distribution** — `summary(tau.hat)` of the out-of-bag CATE estimates:

  | Min. | 1st Qu. | Median | Mean | 3rd Qu. | Max. |
  |---|---|---|---|---|---|
  | −80 | 0 | 24 | 27 | 51 | 163 |

  Most point estimates for $`\hat\tau(X_i)`$ are large and positive, "suggesting the program offering reduces the unemployment duration, and that the magnitude of the effect varies across individuals."

- **`best_linear_projection(cs.forest, X)`** — "Best linear projection of the conditional average treatment effect", with confidence intervals "cluster- and heteroskedasticity-robust (HC3)":

  | Term | Estimate | Std. Error | t value | Pr(>\|t\|) |
  |---|---|---|---|---|
  | (Intercept) | 44.359 | 19.380 | 2.29 | 0.022 * |
  | age | −0.623 | 0.563 | −1.11 | 0.268 |
  | high.school.diploma | 4.118 | 10.803 | 0.38 | 0.703 |
  | race.white | −15.096 | 11.069 | −1.36 | 0.173 |
  | children | 9.532 | 12.613 | 0.76 | 0.450 |
  | married | 29.184 | 14.620 | 2.00 | 0.046 * |
  | male | −9.282 | 11.975 | −0.78 | 0.438 |

  (Signif. codes: `0 '***' 0.001 '**' 0.01 '*' 0.05 '.' 0.1 ' ' 1`.) The source says that this analysis suggests that treatment heterogeneity is "largely explained by marital status here (married participants benefit more)", but cautions the significance "is not strong enough to withstand a multiple testing correction (e.g., a Bonferroni correction)."

- **RATE / AUTOC.** Output: `"AUTOC: 13.87 +/- 11.58"` (the $`\pm`$ is $`1.96 \times`$ the standard error). A 95 % confidence interval for the area under the TOC "does not cover 0, which suggests that causal forests are in fact detecting real treatment heterogeneity here." The TOC curve indicates that the $`q = 20`$ percent of units with the largest estimated effect (as predicted by $`\hat\tau`$) have an unemployment duration "around on average 30 days longer than the overall ATE of 27 days." The TOC is defined as

```math
\mathrm{TOC}(q) = E[\min(T_i(1), h) - \min(T_i(0), h) \mid S(X_i) \ge q\text{-th quantile}] - \mathrm{ATE}.
```

- **Covariate means**, full sample vs the top 20% of units by predicted decrease in unemployment duration:

  | Group | age | high.school.diploma | race.white | children | married | male |
  |---|---|---|---|---|---|---|
  | full.sample | 29 | 0.48 | 0.56 | 0.49 | 0.23 | 0.43 |
  | top.20 | 27 | 0.45 | 0.50 | 0.63 | 0.38 | 0.41 |

  According to the source, this "appears to indicate there are a larger fraction of parents and married people in the group that is predicted to have a large effect."

## Figures

### Unnumbered figure 1 (p. 3)
![Unnumbered figure 1](../source-figures/sverdrup-2023-treatment-heterogeneity-right-censored-grf/curated/unnumbered-fig-01-page-3.png)

*Unnumbered figure 1. Title printed in the plot: Histogram of Y*

*Figure from Sverdrup and Wager (2023), [original source](https://doi.org/10.48550/arXiv.2312.02482). © its authors or publisher; not covered by this repository's licence.*

### Unnumbered figure 2 (p. 5)
![Unnumbered figure 2](../source-figures/sverdrup-2023-treatment-heterogeneity-right-censored-grf/curated/unnumbered-fig-02-page-5.png)

*Unnumbered figure 2. Title printed in the plot: TOC: By decreasing CATE estimates*

*Figure from Sverdrup and Wager (2023), [original source](https://doi.org/10.48550/arXiv.2312.02482). © its authors or publisher; not covered by this repository's licence.*

## Limitations
Cautions and scope limits the authors state (verbatim where quoted, paraphrase tagged otherwise):

- **Multiple-testing caution on the BLP.** The marital-status signal "is not strong enough to withstand a multiple testing correction (e.g., a Bonferroni correction)."
- **Noisy non-parametric point estimates.** "The numbers above are noisy non-parametric point estimates, and by themselves don't necessarily yield insight into robust signs of treatment effect heterogeneity" — the source then turns to `best_linear_projection` and the RATE/AUTOC inference.
- **Truncation dependence.** The RMST estimand requires a chosen horizon $`h`$; at $`h = 720`$ days "most subsequent observations are censored", so the analysis is restricted to the 2-year window.
- **Censoring-ignorability is assumed, not tested.** The precise statement of the ignorable-censoring condition is deferred to Cui et al. (2023).
- **Over-fitting of the targeting rule.** For the RATE metric, "strategies to avoid over-fitting based on train/test splits" are referred to Yadlowsky et al. (2021) and the online package documentation, rather than worked here.
- **Tutorial scope.** The full algorithm and identification details are referred to Cui et al. (2023); this piece demonstrates usage rather than re-deriving the method.

## Connections
- [src-hernan-2020-what-if-ch17-causal-survival-analysis](src-hernan-2020-what-if-ch17-causal-survival-analysis.md) — causal survival analysis (right-censoring, survival/hazard contrasts); the broad methodological setting this software piece operationalizes with forests.
- [src-moccia-2024-machine-learning-causal-inference](src-moccia-2024-machine-learning-causal-inference.md) (uses) — machine learning for causal inference; the same doubly-robust / orthogonal-moment family (TMLE / AIPW / DML) of which the Neyman-orthogonal causal survival forest is a forest-based instance.
- [src-hernan-2020-what-if-ch4-effect-modification](src-hernan-2020-what-if-ch4-effect-modification.md) — effect modification / treatment-effect heterogeneity; the conceptual target of the CATE.
- [src-hernan-2020-what-if-ch16-instrumental-variable-estimation](src-hernan-2020-what-if-ch16-instrumental-variable-estimation.md) — instrumental variables; the cited data papers (Crommen et al., 2023; Frandsen, 2015) treat censoring/endogeneity with IV methods, a different route to the same JTPA data.
- grf — the **grf** ("generalized random forests") R package providing `causal_survival_forest`, `best_linear_projection`, and `rank_average_treatment_effect`. *(forward-ref ⚠ MVI-advisory — software entity not yet populated)*
- causal-survival-forest (uses) — the method itself (Cui et al., 2023). *(forward-ref ⚠ MVI-advisory)*
- rank-average-treatment-effect · targeting-operator-characteristic — RATE / TOC / AUTOC for testing CATE-function quality. *(forward-refs ⚠ MVI-advisory)*
- cate (uses) · restricted-mean-survival-time — the CATE estimand and the RMST scale it is defined on. *(forward-refs ⚠ MVI-advisory)*
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) · censoring-ignorability (assumes) — the two identifying assumptions (unconfoundedness; ignorable censoring). *(censoring-ignorability is a forward-ref ⚠ MVI-advisory)*

## Common confusions
- **Conditional effect measure vs Marginal effect measure** (Disambiguation Dictionary) — the whole tutorial turns on this axis: the headline object is the **conditional** average treatment effect $`\tau(x) = E[\min(T_i(1), h) - \min(T_i(0), h) \mid X_i = x]`$ (a per-covariate, within-stratum effect estimated by the forest), while `average_treatment_effect` returns the population-averaged **marginal** ATE (27.2). The RATE/TOC machinery exists precisely to ask whether the *conditional* function carries information beyond the single *marginal* number.
- **Estimand vs Estimator vs Estimate** (Disambiguation Dictionary) — the three can be told apart here, although the source never uses the word "estimator": the **estimand** is the RMST contrast ("Our estimand is the RMST"); the **estimator** is the rule `causal_survival_forest` (with `best_linear_projection`, `rank_average_treatment_effect`); the **estimates** are the numbers it returns in this sample (ATE 27.2, std.err 5.4; AUTOC 13.87 ± 11.58; the BLP coefficients). A truncation horizon $`h`$ is needed for the estimand to be *identified* at all.

## Quotes
> "This article walks through how to estimate conditional average treatment effects (CATEs) with right-censored time-to-event outcomes using the function causal_survival_forest (Cui et al., 2023) in the R package grf (Athey et al., 2019, Tibshirani et al., 2024)." (p. 1)

> "The approach then trains a final forest that directly targets CATEs via a Neyman-orthogonal construction using these nuisance component estimates." (p. 1)

> "Our estimand is the RMST, and so we need to choose some suitable truncation time for the mean survival time to be identified." (p. 2)

> "we caution that the statistical significance is not strong enough to withstand a multiple testing correction (e.g., a Bonferroni correction)." (p. 4)

> "A 95 % confidence interval for the area under the TOC does not cover 0, which suggests that causal forests are in fact detecting real treatment heterogeneity here:" (p. 5)

## Open Questions
- The precise statement of the **ignorable-censoring** assumption is deferred to Cui et al. (2023) and not reproduced here — a dedicated assumption page would let it be stated formally.
- **RATE over-fitting controls** (train/test splits) are referred to Yadlowsky et al. (2021); how these interact with the out-of-bag CATE estimates used here is not detailed in the tutorial.
- The source's prose acronym ("JPTA") for the **National Job Training Partnership Act** disagrees with the dataset/code label ("JTPA"); the latter is the program's standard acronym — worth a one-line note if a JTPA-data entity page is ever created.
- The tutorial covers a single (unconfounded, randomized) binary treatment with ignorable censoring; whether/how `causal_survival_forest` is meant to extend to unmeasured confounding, competing risks, or time-varying treatments is outside this piece's scope.

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

<!--
Tier-1 light review (8 questions): yes / no / unsure(reason)
Q1 source-grounding: yes — every claim traces to Sverdrup & Wager (sverdrup2023treatmentheterogeneityrightcensored); algorithm/assumption details that the piece itself defers to Cui et al. (2023) are reported AS deferrals, not asserted as the source's own derivation.
Q2 out-of-source: yes (clean) — no outside knowledge added; the venue/newsletter provenance note is flagged as ingest-provided context, not asserted from the text; the JPTA-vs-JTPA acronym observation is internal to the source (its prose vs its code).
Q3 term-drift: yes — CATE / ATE / RMST / RATE / TOC / AUTOC / nuisance / Neyman-orthogonal / doubly robust / ignorable censoring all used as in source and consistent with the Disambiguation Dictionary.
Q4 common-confusions: yes — cites "Conditional effect measure vs Marginal effect measure" (CATE vs ATE) and "Estimand vs Estimator vs Estimate" (RMST estimand / causal_survival_forest estimator / numerical estimates).
Q5 quantitative-fidelity: yes — ATE 27.2 (SE 5.4); summary(tau.hat) −80/0/24/27/51/163; full BLP table (intercept 44.359 … male −9.282) with HC3 note; AUTOC 13.87 +/- 11.58; q=20% ≈ 30 days vs ATE 27; covariate-means table; h=720 days (2 years); ~11 000 entries — all copied verbatim and cross-checked against the PDF pages.
Q6 negation/qualification: yes — preserved "we don't necessarily observe", "appears plausibly ignorable", "not strong enough to withstand a multiple testing correction", "by themselves don't necessarily yield insight", "appears on average to be beneficial", "suggesting"/"suggests".
Q7 causal-vs-associational: yes — source's causal terms (treatment effect, CATE, ATE, "causal forests", "the program appears on average to be beneficial") preserved at original (appropriately hedged) strength; no associational↔causal up/down-grade.
Q8 cross-page-conflict: no conflict — no existing canonical vault page is contradicted; this is a software/method tutorial complementing the causal-survival-analysis and ML-for-causal-inference pages.
mantra-hedges:
  - paradigm: Rubin — INFERRED from the source's potential-outcomes notation (T_i(1), T_i(0)), "unconfounded" treatment, and ATE/CATE framing (the Neyman-Rubin potential-outcomes tradition; "Neyman-orthogonal" is named for Neyman). The source never self-identifies a paradigm, and the doubly-robust/orthogonal-moment machinery has Robins-tradition roots, so "hybrid" is defensible too; field is RECOMMENDED-not-required for methods-paper. confidence capped at medium.
  - venue = "ASA Lifetime Data Science newsletter, January 2024 / version of record / never journal-published": taken from ingest-provided context (gotcha), NOT verifiable from the source text alone (byline only says "Stanford GSB, February 2024"); stated with that framing and flagged here.
  - estimand: CATE — grounded in the title and the central object τ(x); ATE is also computed but treated as the population summary, so kept scalar (not arrayed).
audit-fix (blind fresh-context, 2026-06-25): findings C=0/M=0/m=1; applied=0; residual=0.
-->
