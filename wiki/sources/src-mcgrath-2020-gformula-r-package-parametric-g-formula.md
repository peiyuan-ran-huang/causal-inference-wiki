---
title: "gfoRmula: An R Package for Estimating the Effects of Sustained Treatment Strategies via the Parametric g-formula"
type: source
tags:
  - g-formula
  - g-methods
  - time-varying-treatment
  - time-dependent-confounding
  - competing-events
  - sustained-strategies
  - software
  - R
  - Monte-Carlo
created: 2026-06-21
last_updated: 2026-12-27
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-21
audited_by: opus-confirming-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources:
  - mcgrath2020gformulapackageestimating
citation_key: mcgrath2020gformulapackageestimating
study_design: methods-paper
paradigm: Robins
estimand: per-protocol
doi: 10.1016/j.patter.2020.100008
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1016/j.patter.2020.100008](https://doi.org/10.1016/j.patter.2020.100008)

# gfoRmula: An R Package for Estimating the Effects of Sustained Treatment Strategies via the Parametric g-formula

## TL;DR
McGrath, Lin, Zhang, Petito, Logan, Hernán & Young (*Patterns* 2020) present **`gfoRmula`**, an open-source R package implementing the **parametric g-formula**, one of the estimators derived from Robins's g-formula, for estimating the causal effects of **sustained treatment strategies** (time-varying interventions) from longitudinal observational data with **treatment–confounder feedback**, where conventional regression generally fails to recover such effects. The package handles survival outcomes (with or without competing events) and binary/continuous end-of-follow-up outcomes; static or dynamic, deterministic or random interventions, plus interventions that depend on the natural value of treatment; joint interventions on multiple treatments; eight pre-programmed covariate distribution types plus custom fits; bootstrap confidence intervals and parallelisation. It has many of the capabilities of the older GFORMULA SAS macro and some that overlap with those of the Stata `gformula` command, and is benchmarked against the SAS macro on simulated data based on HIV-CAUSAL data. Current version at publication: **0.3.1** (CRAN, GPL-3). *(The main text states version 0.3.1; Appendix C.6 and reference 3 cite 0.3.0 — a minor source-internal version discrepancy.)*

## Background
Researchers often want the causal effect of a **sustained treatment strategy** (rule, policy) — a hypothetical intervention on a time-varying treatment — on a population outcome mean. Standard regression for confounding control generally fails to recover such effects when **time-varying confounders are themselves affected by past treatment** (treatment–confounder feedback). The paper's example: antiretroviral-treatment strategies on long-term mortality in HIV-positive individuals, where CD4 cell count at follow-up time *k* is both a risk factor for future treatment and mortality **and** is affected by past treatment.

In these settings, estimators derived from **Robins's g-formula** may recover effects of sustained interventions. The g-formula characterised by a user-specified strategy is in general a high-dimensional sum/integral over a function of (1) the observed outcome mean (or, for survival, time-varying hazards) conditional on each treatment-and-confounder history, (2) the observed joint distribution of confounders at each *k* conditional on history, and (3) an intervention density defining the strategy. The **parametric g-formula** estimates (1) and (2) via parametric models and approximates the sum via Monte Carlo simulation. The paper notes that the parametric g-formula, although introduced in the 1980s, had not been widely used for lack of open-source software — the gap `gfoRmula` fills.

## Methods
A **methods/software paper** in the Robins/Hernán g-methods tradition. The package's main function is `gformula`. `outcome_type` selects `'survival'` (contrasts in failure risk by a follow-up time *k* ≤ *K*+1), `'continuous_eof'`, or `'binary_eof'` (contrasts in the outcome mean at end of follow-up *K*+1; death, if present, must then be treated as a censoring event, p. 3). Input must be an R `data.table` with one record per follow-up time *k* per subject (time index starting at 0, or below 0 where pre-baseline records are included, increments of 1), time-varying covariates $`Z_{j,k}`$, and time-fixed baseline confounders.

**Interventions.** `intvars` / `interventions` / `int_times` jointly define strategies, classified (Appendix A.2) as **deterministic vs random** and **static vs dynamic**. Pre-coded: `static` (fixed value per *k*), `threshold` (an intervention that depends on the **natural value of treatment** — set to the natural value if within a range, else the range bound), and `natural` (natural course, always computed by default (p. 5) and the default reference for the risk (or mean) ratios and differences, `ref_int = 0`, p. 4). Users may write **custom interventions** (e.g., the random dynamic strategy "start combined antiretroviral therapy (cART) within *m* months if CD4 cell count first drops below *x*", Appendix C.9.2). **Joint interventions** on multiple treatments are supported.

**Competing events** (survival outcomes). The user may treat competing events as censoring (→ the algorithm targets a particular **direct effect** — the source's own term — a contrast under an additional intervention that eliminates competing events) or not (→ a particular **total effect**, a contrast of counterfactual cause-specific cumulative incidences). Hazard ratios (`intcomp`) are available but **the authors generally discourage reporting them as causal effect measures** (even counterfactual hazard-ratio contrasts generally lack a causal interpretation; subdistribution HR when competing events modelled, else a quantity that, depending on underlying assumptions, can be interpreted as either a marginal or a cause-specific HR).

**Estimation algorithm** (Appendix B.1, survival outcomes; for end-of-follow-up outcomes, B.2 puts the outcome mean in place of the hazard), in the two steps of p. 3:
1. **Fit conditional models** on all subject-interval records: (a) for *k* > 0, conditional densities of each $`Z_{j,k}`$ given history, among those still uncensored and event-free (joint distribution factorised as a product over a generally arbitrary ordering of the *p* components of $`Z_k`$; certain orderings are preferred when the distribution of some components given others is known a priori); (b) the discrete-time **hazard** of the event $`p_k(\bar l_k,\bar a_k)`$ via a pooled-over-time logistic model; (c) for competing events not treated as censoring, the competing-event hazard $`q_k`$.
2. **Monte Carlo simulation** of *s* ≥ 10,000 histories: start from the observed values at *k* = 0 and, for *k* > 0, iteratively draw covariates from the step-1 estimates, replacing the observed (at *k* = 0) or simulated (natural) treatment value with the value consistent with the user-specified strategy; compute the intervention risk estimate (eq. 9). The natural-course nonparametric estimate is also reported automatically (the complement of a product-limit survival estimator or, when competing events are present and not treated as censoring, an Aalen–Johansen estimator), serving as an informal check on gross model misspecification. When there are censoring events in the data, this nonparametric estimate is completely unadjusted: it relies on marginal exchangeability for censoring (Appendix B.1).

**Covariate distribution types** (`covtypes`, Appendix C.2): eight pre-programmed — `binary`, `normal`, `categorical`, `bounded normal`, `zero-inflated normal`, `truncated normal`, `absorbing`, `categorical time` — plus a user-supplied custom option (Appendix C.7's instructions set `covtype` to `'other'` with `covfits_custom`/`covpredict_custom`, e.g. random forests; the code example there and the C.11 argument summary have `"custom"` instead — a source-internal naming inconsistency). **History functions** (`histories`): `lagged`, `cumavg`, `lagavg`, plus custom. Advanced features: pre-baseline records, deterministic-knowledge restrictions (`restrictions`, `yrestrictions`, `compevent_restrictions`), visit processes (`visitprocess`), and parallelised bootstrapping (`nsamples`, `parallel`, `ncores`).

## Identification
The g-formula identifies the mean/risk of *Y* under a sustained intervention under **three g-specific identifying conditions** (Appendix A.3), each stated for a deterministic strategy *g*:
1. **Exchangeability** (sequential) — $`Y^g \perp (A_k, C_{k+1}) \mid \bar L_k=\bar l_k, \bar A_{k-1}=\bar a^g_{k-1}, C_k=0`$ for all *k*; sometimes referred to as "**no unmeasured confounding**" given the measured confounder history, here for treatment and censoring jointly. Not empirically testable.
2. **Positivity** — the probability of remaining uncensored times the observed treatment density at the intervention-consistent value is positive within every covariate-history stratum that occurs among the uncensored who have followed the strategy so far.
3. **Consistency** — if $`\bar A_K=\bar a^g_K`$ and $`\bar C_{K+1}=0`$ then $`Y=Y^g`$ and $`\bar L_K=\bar L^g_K`$.

Interventions that depend on the **natural value of treatment** (e.g., threshold rules) generally require **stronger** identifying conditions and the *extended* g-formula of Robins et al. The estimand is a **marginal** (population-average) counterfactual risk/mean; implicit in every intervention is "abolish censoring throughout follow-up".

## Results
The paper's "Results" describe the use of the package and give worked examples on example datasets; Appendix D adds a benchmark. There is no substantive empirical study.

**Example 1 — static strategies, survival** (`basicdata_nocomp`: **13,170** observations on **2,500** individuals, max **7** follow-up times, no censoring). Comparing "never treat" vs "always treat", risk by *K*+1 = 7: parametric g-formula risk **0.731** ("never treat"), **0.234** ("always treat"), **0.505** (natural course); nonparametric natural-course risk **0.506** (close to the parametric estimate — supports, but does not guarantee, absence of gross misspecification). Risk ratio "never treat" vs natural course **1.45** (precise Box-4 values: never-treat g-form 0.7314631, RR 1.4489355, RD 0.2266352; always-treat 0.2339747, RR 0.4634741, RD −0.2708533; `nsimul = 10000`, `seed = 1234`).

**Example 2 — threshold intervention, binary end-of-follow-up** (`binary_eofdata`: **17,500** observations on **2,500** individuals, max **7**). g-formula mean outcome at *K*+1 = 7: **0.099** (natural course), **0.093** ("never treat"), **0.088** (threshold "lower bound 1"); nonparametric natural-course mean **0.099**. With 95% CIs from 20 bootstrap samples (illustrative). Increasing to **500** bootstrap samples took **32 min** on a MacBook Air (i5, 1.6 GHz, 8 GB RAM, R 3.6.2).

**Example 3 — continuous end-of-follow-up** (`continuous_eofdata`: **7,500** observations on **2,500** individuals, max **7**), illustrating a restricted cubic spline via `Hmisc::rcspline.eval`. g-formula mean: **−4.35** (natural course), **−3.11** ("never treat"), **−4.60** ("always treat"); nonparametric natural-course mean −4.41 (Box-6 values −4.348234 / −3.107835 / −4.603006; mean differences 1.2403990 and −0.2547717).

**Benchmark vs GFORMULA SAS macro** (Appendix D), on simulated data based on the **HIV-CAUSAL Collaboration** data (**5,000** individuals followed up to **60** months), estimating 5-year risk of death under "never treat" vs "always treat" with antiretroviral therapy:

| Implementation | 5-yr risk, "never treat" | 5-yr risk, "always treat" |
|---|---|---|
| `gfoRmula` (R) | 0.0888 | 0.0452 |
| GFORMULA SAS macro | 0.0878 | 0.0444 |

Computation time (Dell R730 PowerEdge, 2×8-core XEON E5-2667 3.2 GHz, 320 GB RAM, CentOS 7.7, R 3.4.3, SAS 9.4): R **3.01 min** (no bootstrap) / **27.71 min** (10 bootstrap); SAS **0.62 min** / **4.95 min** — the R package is slower than the SAS macro when both are run without parallelization or multithreading.

## Figures
<!-- The numbered "Box 1–6" elements are code listings (illustrative gformula() calls + console output), not extractable figures/tables. -->

### Figure 1 (p. 7)
![Figure 1](../source-figures/mcgrath-2020-gformula-r-package-parametric-g-formula/curated/fig-01-page-8.png)

"Comparison of the Nonparametric and Parametric g-formula Estimates of the Event Risk by Each Follow-Up Time, and Covariate Means, under the Natural Course". *(Four panels — L1, L2, A covariate means and the event risk vs follow-up time t0 — output by `plot(gform_basic)` in Example 1; they compare the parametric with the nonparametric estimates under the natural course.)*

*Figure from McGrath et al. (2020), [original source](https://doi.org/10.1016/j.patter.2020.100008). Reproduced under CC BY 4.0.*

- **Boxes 1–6** (pp. 4–9): code listings (not figures) — `gformula()` syntax for history functions (Box 1), pre-coded interventions `static`/`threshold`/`natural` (Box 2), `int_times` (Box 3), and the three worked examples (Boxes 4–6 with console output).

## Limitations
Stated or implied by the authors:
- The validity of the parametric g-formula relies on **correct specification of a larger number of models** (covariate-distribution models + outcome model and, where it is used, competing-event model) than competing estimators. On the other hand, it may more naturally accommodate complex treatment strategies and, based on joint density modelling as in this package, can, unlike the other estimators, incorporate knowledge of confounder distributions when available (p. 10). Closeness to the nonparametric natural-course estimate gives only an informal check on gross misspecification, not a guarantee; with censoring, that estimate relies on marginal exchangeability for censoring (Appendix B.1).
- The parametric g-formula based on joint density modelling is **one of several** g-formula estimators (iterative-conditional-expectation, IPW, doubly robust); all are nonparametrically equivalent but **may give different estimates under model misspecification**, and its performance relative to the others has not been thoroughly studied.
- Can be **computationally expensive**, especially with a large number of bootstrap samples; slower than the SAS macro in the benchmark.
- Hazard-ratio outputs are provided but **generally discouraged** as causal effect measures.
- A covariate attached to a visit process must be measured at baseline for all individuals (version 0.3.0 constraint).

## Connections
- [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md) (uses) — the standardization / parametric g-formula foundation (textbook treatment of the same estimator).
- [src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments](src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments.md) (uses) — g-methods for time-varying treatments (g-formula, IP weighting, g-estimation).
- [src-hernan-2020-what-if-ch19-time-varying-treatments](src-hernan-2020-what-if-ch19-time-varying-treatments.md) (assumes) — sequential exchangeability / positivity for time-varying treatments.
- [src-hernan-2020-what-if-ch20-treatment-confounder-feedback](src-hernan-2020-what-if-ch20-treatment-confounder-feedback.md) — treatment–confounder feedback, the setting where standard regression generally fails and g-methods are used.
- [src-young-2014-natural-value-of-treatment-interventions](src-young-2014-natural-value-of-treatment-interventions.md) (uses) — identification/estimation under interventions that depend on the natural value of treatment (the `threshold` intervention; ref 13/3).
- [src-keogh-2023-sequential-trials-and-msm](src-keogh-2023-sequential-trials-and-msm.md) — this wiki's link: a later paper on MSM-IPTW and the sequential trials approach.
- Young, Logan, Robins & Hernán 2019 (*JASA*) "Inverse probability weighted estimation of risk under representative interventions in observational studies" (ref 14/4) — the IPW companion estimator ([src-young-2018-ipw-representative-interventions](src-young-2018-ipw-representative-interventions.md)); Young et al. 2020 (*Stat Med*, sim.8471) — the competing-events causal-framework that grounds the direct/total-effect distinction.

## Common confusions
- **Estimand vs Estimator vs Estimate** (Disambiguation Dictionary): the **g-formula** is an identified functional (the estimand's identifying formula); the **parametric g-formula** is one **estimator** of it. Other estimators — iterative conditional expectation, IPW, doubly robust — are **nonparametrically equivalent** but may give different estimates under misspecification. `gfoRmula` implements the joint-density-modelling parametric estimator specifically.
- **Identification vs Estimation** (Disambiguation Dictionary): identification of the sustained-strategy effect rests on the assumptions given under Identification and holds regardless of estimator; estimation is the modelling/Monte-Carlo machinery the package provides. The package cannot rescue a non-identified estimand.
- **ITT vs Per-protocol** (Disambiguation Dictionary): the effect of a **sustained** strategy (such as "always treat" or "never treat") is read here as a per-protocol-type effect, not an intention-to-treat effect; the frontmatter `estimand: per-protocol` reflects this reading (the paper's own term is "effects of sustained treatment strategies").
- **Conditional vs Marginal effect measure** (Disambiguation Dictionary): the package returns **marginal** (population-standardized) risks/means and their contrasts, not conditional (within-stratum) effects; the hazard-ratio outputs, which the authors generally discourage as causal effect measures, are a separate quantity that generally lacks a causal interpretation.

## Quotes
> "However, conventional regression methods cannot appropriately adjust for confounding in the presence of treatment-confounder feedback. In contrast, estimators derived from Robins's g-formula may correctly adjust for confounding even if treatment-confounder feedback exists." (Summary, p. 1)

> "Although this methodology was introduced in the 1980s, it has not been widely used due to the lack of open-source software." (The Bigger Picture, p. 1)

> "All these approaches are nonparametrically equivalent, but they may give different estimates in realistic settings with some degree of model misspecification." (Discussion, p. 10)

> "We include these hazard ratios as options for users but generally discourage reporting these as causal effect measures because even counterfactual contrasts in any of these versions of the hazard ratio generally do not have a causal interpretation." (Appendix C.10)

## Open Questions
- How does the parametric g-formula (joint-density modelling) compare in finite-sample performance to ICE / IPW / doubly-robust g-formula estimators across realistic misspecification regimes? The authors flag this as not thoroughly studied and a use-case the package itself enables.
- Practical guidance on the **ordering** of the factorised covariate density (the arbitrary permutation of $`Z_k`$) and its sensitivity — the package allows any permutation but a preferred one when deterministic knowledge exists.

## Personal Notes

<details>
<summary>Maintenance history</summary>

- 2026-06-21 [ingest]: created via `/ingest` (final external-intake batch, sub-batch 2, paper 1/4). Docling figure extraction deferred — `## Figures` holds a hand-transcribed caption inventory (single figure); run `extract-figures.py` to backfill the `raw/` image + `figures_manifest`.
- 2026-06-22 — Cross-model re-verify (option-B concurrent-batch re-pass; `/cross-verify`, verifier codex(gpt-5.5)). §Quotes "All these approaches are nonparametrically equivalent…" locator **(Discussion, p. 9)→(p. 10)** — the DISCUSSION heading and the quote both sit between the p.9 and p.10 page-footers (Patterns running footer). Round-2 reconverged (residual codex flags all REFUTED: the `cross_model_verified_by` frontmatter field, an Example-2 outcome-type flag matched against the wrong example's variable list, and a ref-3 misread — ref [3] is the Lin et al. gfoRmula CRAN citation with version 0.3.0, not Young-Hernán-Robins 2014 which is ref [13]). Report: `_meta/audit-reports/2026-06-22-reverify-b-option-b.md`. Stays `ai-verified`.
- 2026-06-23 [hardening-sweep]: H1 inward-hardening ADR-0009 3-finder sweep (red-line 2 main-agent independent re-verification vs raw PDF extract). **0 finder candidates → swept clean**; no change, no stale-reverify. Consolidated report `_meta/audit-reports/2026-06-23-hardening-sweep-h1-consolidated-clean.md`. Stays `ai-verified`.

</details>
