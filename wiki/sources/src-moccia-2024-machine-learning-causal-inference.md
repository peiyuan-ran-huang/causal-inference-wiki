---
title: "Machine learning in causal inference for epidemiology"
type: source
tags:
  - machine-learning
  - targeted-learning
  - TMLE
  - AIPW
  - DML
  - doubly-robust
  - plug-in-bias
  - ATE
  - propensity-score
  - g-computation
  - SuperLearner
  - model-misspecification
  - causal-inference
created: 2026-06-16
last_updated: 2026-07-02
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-16
audited_by: opus-confirming-ci-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources:
  - moccia2024machinelearningcausal
citation_key: moccia2024machinelearningcausal
study_design: methods-paper
doi: 10.1007/s10654-024-01173-x
paradigm: Robins
estimand: ATE
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-07-02, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1007/s10654-024-01173-x](https://doi.org/10.1007/s10654-024-01173-x)

# Machine learning in causal inference for epidemiology

**Moccia C, Moirano G, Popovic M, Pizzi C, Fariselli P, Richiardi L, Ekstrøm CT, Maule M.** *European Journal of Epidemiology.* 2024. doi:10.1007/s10654-024-01173-x (Open Access, CC-BY 4.0)

## TL;DR

A tutorial-style review for epidemiologists on **integrating machine learning (ML) into causal effect estimation**. The motivating problem: traditional causal estimators (regression, propensity scores, g-methods) rely on **correct parametric model specification**, which is hard in high-dimensional settings; ML relaxes this (no functional-form assumptions) but, when ML predictions are **plugged directly into an effect formula**, introduces **"plug-in bias"** and slow (worse-than-$`1/\sqrt{n}`$) convergence. The solution is **doubly-robust estimators** that combine ML's predictive flexibility with the inferential properties of statistical theory. The review explains ML foundations (supervised learning, K-fold cross-validation, bias-variance, regularisation, **SuperLearner**), the **Causal Roadmap** and identifiability assumptions for the **average treatment effect (ATE)**, the distinction between singly-robust **plug-in** estimators (IPW, g-computation) and the three current state-of-the-art **doubly-robust** estimators — **AIPW, Double/Debiased ML (DML), and TMLE** — with their properties, software, and worked applications.

## Background

ML has been used mostly for *prediction* in epidemiology, but interest in using it for *causal inference* is rising. The standard causal-inference workflow: define a **causal estimand**, establish **identification** assumptions to express it in observed data, then **estimate** and do inference. A major threat is **confounding**; the common adjustment tools (multivariable regression, propensity scores, g-methods) "typically employ parametric models" whose validity hinges on **correct model specification** — especially fragile in high-dimensional data (genetic, environmental, social, life-course epidemiology). ML methods, requiring no functional-form specification, can reduce model-misspecification bias; the review's task is to show *how* to integrate ML without sacrificing valid inference. ("Exposure" and "treatment" are used interchangeably throughout.)

## Methods

The review's scope (no primary data; it explains methods and cites worked examples). Structure:

### ML foundations
- **Supervised learning**: learns a rule mapping predictors → label; develop/evaluate via **training / validation / testing**; **K-fold cross-validation** partitions data into K folds, fits on K−1 and validates on the held-out fold, repeats, and averages (e.g., MSE) for a robust performance estimate.
- **Bias-variance trade-off**: too-simple → underfit (high bias); too-flexible → overfit (high variance). Parametric models balance this by assuming distributions + limiting parameters; ML uses **regularisation** (lasso — L1, feature selection via shrinking coefficients to zero; ridge — L2, uniform shrinkage, good under multicollinearity; elastic net — combines both) + validation/tuning.
- **SuperLearner**: a cross-validation-based **stacking** ensemble that weights many candidate learners (parametric, lasso, random forest, SVM, neural nets); by an **oracle inequality** it performs asymptotically at least as well as the best weighted combination, solving the a-priori single-algorithm-selection problem.

### Model misspecification (the core problem)
Parametric models give useful asymptotics (efficiency, consistency, asymptotic normality) **only if correctly specified** — requiring the true data-generating process in the parametric family, correct interactions, and correct nonlinearities. Misspecification → **estimation bias**. Nonparametric/semiparametric + ML methods avoid functional-form restrictions and can still yield valid CIs in high dimensions.

### Estimating the ATE — plug-in vs doubly-robust
- Causal estimators fit **"nuisance models"**: the outcome mechanism $`E(Y\mid A,W)`$ and/or the exposure mechanism (propensity score $`P(A=1\mid W)`$). These are purely predictive, so ML helps — but ML-based **plug-in estimators** (IPW [needs the PS], g-computation [needs the outcome model]) are **singly robust** and incur **plug-in bias** (larger than $`1/\sqrt{n}`$, slow convergence — the "curse of dimensionality").
- **Doubly-robust estimators** use *both* a PS and an outcome model and are consistent if **either** is correct (not necessarily both); they achieve valid CIs even with ML nuisance models, provided **sample splitting + cross-fitting** (to restore efficiency lost to splitting). The bias is $`< 1/\sqrt{n}`$ if both nuisance errors are substantially $`< n^{-1/4}`$ — a condition ML can meet under smoothness/sparsity.

## Identification

The review uses the **Causal Roadmap** (Petersen-van der Laan; Fig 1A): (i) research question → (ii) causal model (e.g., a DAG) → (iii) causal estimand (e.g., the **ATE** $`= E[Y(1)-Y(0)]`$, potential outcomes) → (iv) statistical estimand → (v) estimation. The causal interpretation requires four **identifiability assumptions** (stated explicitly):

- **Counterfactual consistency** — observed outcome equals the potential outcome under the observed exposure.
- **No interference** — one unit's potential outcomes unaffected by others' exposure.
- **Exchangeability** — potential-outcome distribution equal across exposed/unexposed given covariates (i.e., no unmeasured confounding given $`W`$).
- **Positivity** — non-zero probability of each exposure level at all covariate levels.

The review carefully separates **identification bias** (causal-estimand vs the causal effect of interest; fixable only with a better causal model) from **estimation bias** (estimate vs causal estimand; fixable with better estimation methods) — the paper addresses the latter (footnote 4). It also distinguishes **confirmatory** causal research (a-priori causal model, e.g., DAG — the review's focus) from **exploratory** causal discovery.

*(Paradigm `Robins`, mantra: potential-outcomes estimand (ATE = E[Y(1)−Y(0)]), the four Hernán-Robins/VanderWeele identifiability assumptions, g-methods/IPW/g-computation, and the TMLE/AIPW/DML targeted-learning estimators — squarely the Robins / targeted-learning lineage; DAGs appear only as the Causal-Roadmap causal-model tool, not as a co-equal Pearl do-calculus framework.)*

## Results

The three doubly-robust estimators (the review's core):

- **AIPW (Augmented IPW)** — Robins et al. 1994 / Scharfstein et al. 1999; the IPW estimator augmented by an outcome-regression term (the weighted average of the two potential outcomes), which increases efficiency (smaller variance than IPW) and confers double robustness. If the PS is well specified AIPW ≈ IPW; if the PS is misspecified AIPW reduces to the outcome model. Estimating-equation-based.
- **DML (Double/Debiased ML)** — Chernozhukov et al. 2018; builds on AIPW with **sample splitting + cross-fitting**: ML predicts $`Y`$ and $`A`$ from covariates separately, then residuals of $`Y`$ are regressed on residuals of $`A`$ (a Neyman-orthogonal moment ensuring double robustness); well-suited to many covariates.
- **TMLE (Targeted Maximum Likelihood Estimation)** — van der Laan & Rubin 2006; a doubly-robust, **loss-based** (maximum-likelihood) estimator that adds a **"targeting" step** to an initial outcome estimate $`Q=E(Y\mid A,W)`$ using a **"clever covariate"** ($`1/P(A{=}1\mid W)`$ for exposed, $`-1/P(A{=}0\mid W)`$ for unexposed) and a **fluctuation parameter ε**, optimizing the bias-variance trade-off for the *target* parameter (ATE) rather than for $`Q`$, then averaging the updated potential-outcome differences.

**AIPW vs TMLE**: both are efficient-influence-function-based with similar asymptotics, but in finite samples AIPW is more variable; under **dual misspecification + near-positivity violations AIPW performs worse than TMLE** and is unstable when the PS is near 0 (TMLE, being loss-based / maximum-likelihood, constrains estimates to the valid data range — unlike estimating-equation methods, which the paper notes do not impose such constraints). AIPW is easier to implement (no iterative updating). Doubly-robust estimators are noted to be generally *less* efficient than a *correctly-specified* parametric model, and can be *worse* than a single misspecified MLE if **both** nuisance models are misspecified.

**Worked applications** (verbatim figures):
- **Luque-Fernandez et al. 2018 simulation** (cancer mono- vs dual-therapy, 1-year mortality; mild misspecification + near-practical-positivity violations): true ATE **19.3%**, marginal odds ratio (MOR) **2.5**. Naïve overestimated the MOR by **24%**, AIPW & TMLE-1 by **20%**; TMLE-3 (diverse SuperLearner library) reduced MOR bias to **12%**. For the risk difference (ATE): AIPW overestimated by **7%**, TMLE-1 by **3%**, TMLE-2 & TMLE-3 reduced bias to **0%**. A second simulation (correct PS, misspecified outcome — demonstrating double robustness): true ATE **22.4%**, MOR **2.6**; naïve overestimated MOR by **11%**, TMLE-3 reduced MOR bias to **4%**; for the ATE, AIPW & TMLE-1 overestimated by **1%**, TMLE-2 & TMLE-3 to **0%**.
- **Schnitzer et al.** (breastfeeding duration → gastrointestinal infections): for 3-6 vs 1-2 months, estimates ranged from **−0.021 (−0.042, 0.000)** (IPW) to **−0.039 (−0.062, −0.016)** (TMLE with SuperLearner); for 9+ vs 3-6 months, from **−0.013 (−0.020, −0.005)** (IPW) to **−0.024 (−0.038, −0.010)** (TMLE-SL).
- **Ehrlich et al. 2020** (n = 2286, Kaiser Permanente; first-trimester exercise → infant size): vigorous-exercise SGA risk difference IPW **0.0418 (−0.0113, 0.0949)** vs TMLE **0.0294 (−0.0107, 0.0695)** (similar).
- **Kreif et al.** (PICU feeding): discharge-alive-by-day-5 probability for "feed from day 3" — IPW **0.54 (0.47, 0.60)**, g-computation **0.59**, TMLE **0.53 (0.48, 0.59)** (similar).

TMLE is "becoming the most widely used doubly-robust approach," applied across non-communicable-disease, behavioural, pharmaco-, biomarker, environmental, and occupational epidemiology, and to exposome/molecular-epidemiology high-dimensional settings (e.g., TMLE-VIM for variable importance).

## Figures

The text layer labels one figure (Fig. 1, page 5); Docling extracted it with a tier-1 caption (the Table 1 image and 11 sub-threshold page fragments in `raw/` are omitted here — Table 1 is transcribed in prose below).

### Figure 1 (page 5) — visual synthesis
*[Figure omitted from the reader edition; see the original source.]* Figure 1
*Panel A: the steps of a causal-inference framework (the Causal Roadmap — question → causal model → causal estimand → statistical estimand → estimation). Panel B: the doubly-robust estimators integrating ML, bridging statistical inference and machine learning.*

### Table 1 — AIPW / DML / TMLE resources
*For each estimator: key theoretical articles, tutorials, worked examples, reviews, and R software (AIPW package; DoubleML package — ATE/ATT/ATC, PLR/PLIV/IVM/IRM/IIVM structural models; tmle package — ATE/ATT/ATC, MSM for a binary point treatment, mediator-stratified effects).*

## Limitations

Inherent to the review's scope + stated caveats:

1. **Doubly-robust ≠ free lunch** — these estimators are generally *less efficient* than a correctly-specified parametric model, and can be *worse* than a single misspecified MLE if **both** nuisance models are misspecified.
2. **Positivity sensitivity (esp. AIPW)** — AIPW shares IPW's positivity/unstable-weight weaknesses and is unstable when the PS is near 0; near-positivity violations degrade performance.
3. **Sample-splitting cost** — splitting halves the estimation sample (wider CIs); cross-fitting recovers efficiency but adds computation.
4. **Identification still required** — ML/doubly-robustness addresses *estimation* bias only; identification bias (the causal model / confounding control) is unaffected and remains the analyst's responsibility.
5. **Review, not benchmark** — the paper synthesizes methods and cites others' worked examples rather than conducting an original comparative evaluation.

## Connections

- [src-aris-2021-separating-algorithms-questions](src-aris-2021-separating-algorithms-questions.md) — applied TMLE/SuperLearner doubly-robust estimation (Project Viva); a worked instance of this review's machinery
- [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md) — g-computation / parametric g-formula (a singly-robust plug-in estimator here; ref 10 = What If)
- [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) — IPW (the other singly-robust plug-in estimator)
- [src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores](src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores.md) — propensity scores + outcome regression, the two nuisance models doubly-robust estimators combine
- [src-avagyan-2021-stable-inverse-probability-weighting-estimation](src-avagyan-2021-stable-inverse-probability-weighting-estimation.md) — stable IP-weight estimation (the IPW-instability problem AIPW/TMLE mitigate); AIPW connection
- [src-imai-2015-robust-estimation-of-inverse-probability-weights](src-imai-2015-robust-estimation-of-inverse-probability-weights.md) / [src-wang-2019-minimal-dispersion-approximately-balancing-weights](src-wang-2019-minimal-dispersion-approximately-balancing-weights.md) — weight-estimation methods in the same efficiency-vs-stability frontier
- [ip-weighting](../methods/ip-weighting.md) — IPW method page
- [consistency](../assumptions/consistency.md) (assumes) — counterfactual consistency (one of the 4 identifiability assumptions enumerated)
- Method (page not yet created): tmle (uses), g-formula (uses), propensity-score (uses)
- Estimand (page not yet created): ate (assumes) — the review's focal estimand
- Assumption: [positivity](../assumptions/positivity.md) (assumes), [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes)
- Related source (not yet ingested): van der Laan & Rubin (2006) TMLE (ref 31); Chernozhukov et al. (2018) DML (ref 28); Robins, Rotnitzky, Zhao (1994) AIPW (ref 32); Luque-Fernandez et al. (2018) TMLE tutorial (ref 45)

## Common confusions

Related distinctions:

- **Identification vs Estimation** — the review draws this distinction explicitly (footnote 4): **identification bias** = causal estimand vs the true causal effect (fixable only with a better *causal model*, not statistics), whereas **estimation bias** = estimate vs causal estimand (fixable with better *estimation methods*). The whole paper addresses estimation (plug-in bias, doubly-robustness); ML does *not* fix identification.
- **Estimand vs Estimator vs Estimate** — the Causal Roadmap chains a **causal estimand** (ATE = $`E[Y(1)-Y(0)]`$) → a **statistical estimand** (a function of the observed-data distribution) → an **estimator** (IPW, g-computation, AIPW, DML, TMLE) → an **estimate**; ML enters only at the nuisance-prediction layer of the estimator, not the estimand.
- **Conditional exchangeability vs No unmeasured confounding** — the review lists "exchangeability" as one of the four identifiability assumptions and defines it as the potential-outcome distribution being equal across exposure groups *given covariates* — i.e., the no-unmeasured-confounding-given-$`W`$ reading; the doubly-robust estimators assume it (they relax model form, not the identification assumptions).

## Quotes

> "when ML predictions are directly plugged in a predefined formula of the effect of interest, there is the risk of introducing a 'plug-in bias' in the effect measure." (Abstract)

> "They are called doubly-robust because they provide two opportunities to obtain an unbiased estimator of the ATE." (Doubly-robust estimators)

> "It is important to distinguish between identification bias and estimation bias." (footnote 4)

> "Under dual misspecification and near-positivity violations, it has been shown that AIPW performs worse than TMLE, and it is unstable when values of the PS are close to zero." (Comparison between AIPW and TMLE)

> "These estimators are resilient to model misspecification, flexible in handling high-dimensional data, and efficient in providing precise estimates. Additionally, they can accommodate a variety of causal estimands." (Conclusion)

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

## Open Questions

1. The review treats identification as a separate, prior step — but in practice, do ML-driven "causal discovery" / data-adaptive model-building approaches (mentioned as the exploratory branch) risk blurring identification and estimation, and how should that be guarded against?
2. Given that doubly-robust estimators can be *less* efficient than a correct parametric model and *worse* under dual misspecification, what practical diagnostics tell an applied epidemiologist when ML + doubly-robustness is actually worth the complexity over a well-specified parametric analysis?
3. How do these point-treatment doubly-robust estimators extend to the **time-varying treatment / treatment-confounder feedback** settings handled by the g-methods elsewhere in this batch (chiu2020, chiu2021) — i.e., longitudinal TMLE — and what new assumptions/positivity concerns arise?
4. For the highest-dimensional settings the review targets (exposome, omics), how reliable are the smoothness/sparsity conditions that the $`<n^{-1/4}`$ nuisance-error requirement depends on, and how would one know if they fail?

<details>
<summary>Maintenance history</summary>

- 2026-06-21 — [hardening-sweep] (full-80 batch5, audit-only — status stays ai-verified): clean. 1 finder candidate triaged → refuted: §Identification "the Causal Roadmap (Petersen–van der Laan; Fig 1A)" — the source cites Fig 1A's roadmap to ref [19] = Balzer & Petersen (2021), not Petersen & van der Laan. But the Causal Roadmap is canonically Petersen & van der Laan's framework (targeted-learning literature), so the wiki names the framework's genuine originators (correct domain attribution), distinct from this review's secondary citation choice. No misattribution of a fact; no change. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch5.md`.

</details>
