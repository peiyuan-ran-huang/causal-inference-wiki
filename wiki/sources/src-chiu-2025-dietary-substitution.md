---
title: "Identification and estimation of the average causal effects under dietary substitution strategies"
type: source
tags:
  - dietary-substitution
  - modified-treatment-policy
  - natural-value-of-treatment
  - TMLE
  - doubly-robust
  - influence-functions
  - g-formula
  - SWIG
  - nutritional-epidemiology
  - observational
  - causal-inference
created: 2026-06-16
last_updated: 2026-12-27
status: cross-verified
sources:
  - chiu2025identificationestimationaverage
citation_key: chiu2025identificationestimationaverage
study_design: methods-paper
doi: 10.1002/sim.70007
paradigm: Robins
estimand: ATE
audit_scope: facts-only
audited_on: 2026-06-16
audited_by: opus-confirming-ci-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1002/sim.70007](https://doi.org/10.1002/sim.70007)

## TL;DR

A *Statistics in Medicine* methods paper (Yu-Han Chiu & Lan Wen, equal contribution) that formalizes **non-parametric identification** and **efficient (doubly robust) estimation** of the **average causal effect of dietary substitution strategies** — e.g., replacing processed red meat with chicken — using observational data under a **point-exposure** setting. The key move is to define the substitution, similarly to interventions that can **depend on the natural value of exposure** ("modified treatment policies"), by the intended intake: the strategy `g` sets the substituted food to 0 and increases the substitute by the same amount the person *would have* eaten of the original, keeping other foods at their intended levels. Working in a potential-outcome / FFRCISTG causal model with SWIGs, the target estimand is `E(Y^g)` (the average counterfactual outcome under `g`) and the causal contrast `Δ = E(Y) − E(Y^g)`. Under four assumptions (consistency, determinism, exchangeability, positivity) the estimand is identified by a g-formula-type expression; the authors give an outcome-regression, an inverse-probability-weighted, and a doubly robust **TMLE** estimator (with a Highly Adaptive Lasso option for machine-learning nuisance estimation), plus a marginal-structural-model extension. Applied to the Nurses' Health Study (n = 33,621), substituting processed red meat with chicken (≤ 7 servings/week) was estimated to lower 2-year all-cause mortality risk from 1.97% to 1.68% — a risk difference of 0.29% (95% CI 0.06%–0.52%).

## Background

The 2020–2025 Dietary Guidelines suggest that most people can improve their diet by changes that in many cases are **simple substitutions** (chicken for processed red meat, whole grains for refined grains, olive oil for butter, low-fat for whole milk). Standard "substitution analyses" in nutritional epidemiology typically estimate such effects by including all relevant food groups (in the paper's example of processed red meat and chicken, all protein food groups) plus total caloric intake in an outcome-regression model and taking the difference in fitted coefficients as the effect of a one-unit swap. The authors argue these analyses (1) have not explicitly defined their **causal estimand** or the assumptions needed to identify/estimate it; (2) mostly ignore an individual's **natural dietary behavior** and the real-world feasibility of the strategy (e.g., the swap cannot be applied to someone who eats no meat, and may exceed the support of the observational data for heavy chicken consumers); and (3) in many cases rely on **unrealistic parametric assumptions** (linearity, no interaction). This paper provides the missing formal framework for a single point-in-time intervention in a complex, multiple-exposure dietary setting.

## Methods

**Motivating target trial.** To fix ideas: estimate the average causal effect of substituting processed red meat with equal servings of chicken on 2-year all-cause mortality. The target population is individuals aged 60 and above with no prior diagnosis of diabetes, cardiovascular disease, or cancer (excluding severe disease — e.g., Parkinson's, ALS, multiple sclerosis, ulcerative colitis — or extreme obesity, BMI ≥ 40 kg/m²). Eligible individuals would be randomized to **Strategy 1** (maintain the regular diet they would have eaten absent intervention) or **Strategy 2** (same, except replace all servings of processed red meat they *would* have eaten with equivalent servings of chicken, keeping other foods unchanged). Because under Strategy 2 the natural intake is unobserved once assigned, the design distinguishes **planned/intended intake** (what a person would eat absent intervention) from **actual intake**, and an emulation must collect or assume the planned intake.

**Causal model + notation.** The framework is potential-outcome based, assuming a causal DAG that depicts the **Finest Fully Randomized Causally Interpreted Structural Tree Graph (FFRCISTG)** model, and uses **Single World Intervention Graphs (SWIGs)** (Richardson & Robins) to represent the joint intervention on multiple food-group exposures. Notation (rendered descriptively; see Open Questions — the math glyph layer is degraded in the source extract): the food being substituted (processed red meat), the substitute (chicken), and all other foods; for each, the **planned** weekly servings (intended, absent intervention, written with a tilde) versus the **actual** weekly servings; a binary outcome `Y` (mortality); potential baseline confounders affecting both planned intake and outcome; and potential baseline factors (e.g., dietary preference) influencing planned intake.

**Substitution strategy as a natural-value intervention.** A strategy `g` is an intervention rule specifying how intake levels are set. The proposed substitution `g`: if a person plans to eat `a` servings of the original food and `b` servings of the substitute, then they eat 0 of the original and `a + b` of the substitute, keeping other foods at intended levels. To avoid positivity violations (pushing heavy-substitute consumers beyond the data support), a refined strategy caps the substitute at a threshold `x` (often `max{supp}` of the substitute, or a lower a-priori level). These are similar to interventions that can **depend on the natural value of exposure**, first defined by Robins et al., studied further in later work and also called "modified treatment policies" (Haneuse & Rotnitzky; Díaz et al.), and considered for a single exposure by Young et al. They are generalized here to the harder multiple-exposure case where the intervened value of one exposure may depend on the intended values of several.

## Identification

The target is `E(Y^g)`, the average counterfactual outcome under strategy `g`; the causal contrast of interest is `Δ = E(Y) − E(Y^g)`, the reduction in 2-year mortality risk had all participants followed the substitution. Identification rests on four assumptions:

- **Assumption 1 (Consistency)** — observed outcomes equal counterfactual outcomes at the realized exposure levels.
- **Assumption 2 (Determinism)** — planned intake equals subsequent actual intake in the absence of intervention (with probability 1). This strong assumption is invoked because observational studies often record only actual intake (as NHS does), not planned intake; when planned intake *is* measured, determinism is not needed and the identifying formula is essentially unchanged (with planned-intake distributions replacing actual-intake ones).
- **Assumption 3 (Exchangeability)** — within strata of the actual intake of the other foods and baseline covariates there are no unmeasured common causes of the actual-intake exposures and the outcome; this implies that planned intake has no direct effect on the outcome except through actual intake.
- **Assumption 4 (Positivity)** — an exposure combination that can arise under the strategy within a stratum of other-food intake and baseline covariates also has non-zero probability there without intervention.

**Theorem 1** gives a g-formula-type identifying expression for `E(Y^g)` under Assumptions 1–4 (with an inverse-probability-weighted representation). A comparable capped-substitution strategy (capping the substitute while holding the combined original+substitute intake fixed) is identified in the supplement.

## Results

**Estimation.** Three estimators of `E(Y^g)` are developed: an **outcome-regression estimator (ORE)**, an **inverse-probability-weighted (IPW)** estimator, and — from the efficient influence function — a **doubly robust Targeted Maximum Likelihood Estimator (TMLE)** that is consistent and asymptotically normal, under standard regularity conditions, under a union model (either the exposure or the outcome nuisance models correctly specified). Nuisance functions may be fit parametrically or with machine learning; the authors use the **Highly Adaptive Lasso (HAL)** (`hal9001` R package), which can attain an ~n^(−1/3) rate if the nuisance functions have a finite sectional variation norm. A **marginal structural model (MSM)** extension summarizes how the average counterfactual outcome varies across subpopulations (a working-model projection of the causal quantity), with its own TMLE.

**Simulations (two studies).** Study 1 (n = 5000, 1000 datasets) compared ORE, IPW, and TMLE of the two parameters of a marginal structural model (`expit(θ₀ + θ₁L)`, § 6.1) under parametric model misspecification: with all models correct, all estimators were nearly unbiased; under outcome-model or exposure-model misspecification, **TMLE remained nearly unbiased whereas IPW and ORE were not all unbiased** (ORE had the smallest standard error; the doubly robust estimator achieved near-nominal coverage in all settings considered, the singly robust ones typically except where working models were misspecified). Study 2 (n = 1000/5000/10000, 1000 cohorts; true (least-false) MSM parameters (θ₀, θ₁) = (0.933, 0.268), reported in Table 1) used HAL for nuisance estimation: TMLE's bias was smaller than that of ORE and IPW in all scenarios, and the authors infer from the convergence rates that it tends to zero faster (ORE and IPW are not expected to converge at √n rates under machine-learning nuisances), albeit with a larger standard error than ORE, and with coverage approaching nominal as n grew (e.g., for θ̂₀, printed as β̂₀ in this sentence of the source, 95% coverage (91.2, 93.2, 94.2) at n = (1000, 5000, 10000)).

**Nurses' Health Study application.** Among **33,621** eligible NHS participants (returned the 2010 questionnaire; excluded implausible caloric intake < 500 or > 3500 kcal/d or missing data on diet and covariates, ~0.9%), the median (Q1, Q3) intake was **1 (0, 2)** serving/week of processed red meat and **2 (1, 4)** servings/week of chicken; about **26%** consumed no processed red meat. Comparing **g₁** (no intervention) with **g₂** (replace all processed red meat with chicken, capped at **x = 7** servings/week, aligned with US guidance of 26 oz of meats (not including fish), poultry, or eggs weekly), TMLE with HAL estimated a 2-year all-cause mortality risk of **1.97% (95% CI 1.82%–2.11%)** under no intervention and **1.68% (95% CI 1.42%–1.94%)** under substitution — a risk difference **Δ̂ = 0.29% (95% CI 0.06%–0.52%)**, i.e., mortality risk under the substitution strategy would be 0.29% lower. TMLE with parametric nuisance models gave similar estimates; sensitivity analyses (x = {8, 9, 10}) closely mirrored the result for x = 7, and the 4-year cumulative-risk results were similar to the 2-year results.

## Figures

The source math/figure glyph layer is heavily degraded (see Open Questions).

### Figure 1 (p.3) — observational data structure DAG
![Figure 1](../source-figures/chiu-2025-dietary-substitution/curated/fig-01-page-3.png)

A simplified Directed Acyclic Graph depicting the data structure of the observational data: planned weekly portions (with tilde) and actual weekly portions for the three food groups, a binary outcome `Y`, a set of potential baseline confounders affecting planned dietary intake and outcome, and a set of potential baseline common causes of planned dietary-intake decisions; bold arrows emphasize assumed equivalence relationships. Source: Chiu & Wen (2025), Figure 1.

*Figure from Chiu and Wen (2025), [original source](https://doi.org/10.1002/sim.70007). Reproduced under CC BY.*

### Figure 2 (p.4) — SWIG for the substitution intervention
![Figure 2](../source-figures/chiu-2025-dietary-substitution/curated/fig-02-page-4.png)

A Single World Intervention Graph depicting intervention `g` (Section 3); bold arrows emphasize assumed equivalence relationships. Source: Chiu & Wen (2025), Figure 2.

*Figure from Chiu and Wen (2025), [original source](https://doi.org/10.1002/sim.70007). Reproduced under CC BY.*

### Figures 3–4 (pp.9–10) — simulation study 1
![Figure 3](../source-figures/chiu-2025-dietary-substitution/curated/fig-03-page-9.png)
![Figure 4](../source-figures/chiu-2025-dietary-substitution/curated/fig-04-page-10.png)

Box-plot results and coverage probability for simulation study 1 across the correctly-specified / outcome-misspecified / exposure-misspecified scenarios ("Method.1", "Method.2", "Method.3"). Source: Chiu & Wen (2025).

*Figure from Chiu and Wen (2025), [original source](https://doi.org/10.1002/sim.70007). Reproduced under CC BY.*

### Figures 5–6 + Table 1 — application + simulation summary
![Figure 5](../source-figures/chiu-2025-dietary-substitution/curated/fig-05-page-11.png)
![Figure 6](../source-figures/chiu-2025-dietary-substitution/curated/fig-06-page-11.png)

Figure 5: boxplot of planned intake for processed red meat, chicken, and their total, with the x = 7 / x = 10 thresholds. Figure 6: estimated cumulative risk and causal contrast (TMLE with parametric vs HAL nuisance estimation). Table 1: simulation bias / SE / MSE for ORE, IPW, TMLE at n = (1000, 5000, 10000) under non-parametric (HAL) nuisance estimation (Simulation Study 2), true (least-false) (θ₀, θ₁) = (0.933, 0.268). Bias in this order of n: ORE −0.124, −0.067, −0.049 for θ₀ and 0.042, 0.042, 0.038 for θ₁; IPW 0.165, 0.122, 0.108 and −0.279, −0.199, −0.179; TMLE −0.012, −0.014, −0.008 and 0.024, 0.027, 0.013. TMLE's MSE is larger than ORE's in all six cells (θ₀: 0.392, 0.244, 0.229 against 0.196, 0.189, 0.194; θ₁: 0.377, 0.247, 0.238 against 0.223, 0.204, 0.202). Source: Chiu & Wen (2025).

*Figure from Chiu and Wen (2025), [original source](https://doi.org/10.1002/sim.70007). Reproduced under CC BY.*

## Limitations

- The NHS application relies on the strong **determinism assumption** (planned = actual intake absent intervention), because the cohort records only actual intake; the authors note that with planned intake measured, determinism is unnecessary. In lieu of determinism, two alternative estimands are discussed (assuming the planned-intake distribution equals the actual-intake distribution; or an actual-intake-based modification à la Haneuse & Rotnitzky), whose identifying formulas coincide with the proposed one under certain conditions.
- Substitution effects are **replacement-food specific** — the average causal effect depends on which food is the substitute (e.g., chicken or fish), and without data on the *planned* diet one cannot tell which substitution a person actually made.
- Positivity can fail for heavy consumers of the substitute; the capped strategy (threshold `x`) is introduced to stay within data support.
- The estimators inherit standard requirements: under standard regularity conditions, TMLE's doubly robust guarantee holds if at least one of the exposure/outcome nuisance models is correct (or if their joint ML convergence is sufficiently fast); ORE/IPW are singly robust.

## Connections

- [src-young-2014-natural-value-of-treatment-interventions](src-young-2014-natural-value-of-treatment-interventions.md) — this paper's ref 27 (Young, Hernán & Robins): interventions that depend on the **natural value of treatment**, cited as related work on a single exposure (here there are multiple food-group exposures).
- [src-hernan-2016-does-water-kill](src-hernan-2016-does-water-kill.md) — ref 28 (Hernán, "Does Water Kill?"): the well-defined-intervention argument, cited for the consistency assumption.
- [src-tomova-2022-theory-performance-substitution](src-tomova-2022-theory-performance-substitution.md) — ref 5 (Tomova, Gilthorpe & Tennant): the prior theory/performance analysis of nutritional substitution models.
- [src-chiu-2021-estimating-effect-nutritional-interventions](src-chiu-2021-estimating-effect-nutritional-interventions.md) — ref 15 (Chiu, Chavarro, Dickerman et al.): the lead author's prior nutritional-intervention emulation, in three cohorts of which the NHS is one.
- The *What If* textbook ([src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md) and the broader [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md)) — ref 12 (Hernán & Robins 2024); the g-formula / IPW / MSM machinery the estimators instantiate.
- Referenced in prose (no page yet, except Díaz et al. 2023): the **modified-treatment-policy** line — Robins, Hernán & Siebert 2004 (ref 7), Haneuse & Rotnitzky 2013 (ref 9), Díaz, Williams, Hoffman & Schenck 2023 (ref 11; [src-diaz-2023-longitudinal-modified-treatment-policies](src-diaz-2023-longitudinal-modified-treatment-policies.md)); **Richardson & Robins 2013** SWIGs (ref 10); **Robins 1986** (FFRCISTG / sustained-exposure, ref 24); **Petersen et al. 2014** (longitudinal MSM TMLE, ref 33); **van der Laan / Hejazi et al.** (HAL, refs 35–38); **Dahabreh, Ung, Hernán & Chiu 2024** (per-protocol vs treatment-strategy effect, ref 13).

## Common confusions

Per CLAUDE.md Disambiguation Dictionary (Tier 1 Q4):

- **Identification vs estimation** (cf. Disambiguation "Identification vs Estimation") — the paper is explicitly structured as identification first (Sections 3–4: define `E(Y^g)`, state the g-formula under Assumptions 1–4, with the proof in the supplement) then estimation (Section 5: ORE, IPW, doubly robust TMLE). It criticises many existing substitution analyses for using outcome-regression *coefficients* as a direct estimate of the average causal effect, without having explicitly considered the identifying assumptions.
- **Estimand vs estimator vs estimate** (cf. Disambiguation "Estimand vs Estimator vs Estimate") — the paper keeps apart the **estimand** (`E(Y^g)`, the average counterfactual outcome under the substitution strategy), the **estimators** (ORE / IPW / TMLE, with parametric or HAL nuisances), and the **estimate** (e.g., the 1.68% risk). Standard substitution analyses, it argues, have "not explicitly considered the definition of their causal estimand".

## Quotes

> "we will show the conditions under which the average causal effects of substitution strategies can be non-parametrically identified, and provide efficient estimators for our proposed dietary substitution strategies."

> "This approach is problematic because it attempts to define a causal estimate based on an intervention targeting total energy intake rather than the specific foods themselves. Since total energy intake is a downstream variable of overall food intake, there are multiple ways to achieve the same level of total energy intake."

## Open Questions

- **The math glyph layer of the source extract is heavily degraded** (the pdftotext output renders most of the formal notation, Theorem statements, the g-formula identifying expression, the efficient influence function (Eq. 5), and the IPW/TMLE estimating equations as placeholder boxes). This page therefore reconstructs the **framework and assumptions in prose** and renders only the readable, plain-ASCII results (the NHS numbers, simulation summaries, assumption names); it deliberately does **not** transcribe the symbol-level formulas or the single-letter variable names (A/B/C/L/Z-type notation), which cannot be verified from the extract; the marginal structural model of § 6.1, given in § Results, is an exception. The full derivations and notation should be checked against the published PDF. (Two glyph-degraded symbols were recovered against the published PDF during the confirming audit: the MSM working-model parameter is **θ** — true (θ₀, θ₁) = (0.933, 0.268) — and the substitute-intake cap threshold is denoted **x**, e.g., x = 7; the extract rendered both as placeholder boxes.)
- `paradigm: Robins` reflects the FFRCISTG causal model, g-formula identification, modified-treatment-policy interventions, and the CAUSALab lineage; the paper also uses SWIGs (Richardson–Robins, a counterfactual–graphical unification) and van der Laan-style TMLE/influence-function machinery, so a `hybrid` reading is defensible — `Robins` is tagged as the dominant framework, hedged.
- `estimand: ATE` reflects the population-average causal contrast `Δ = E(Y) − E(Y^g)` of the substitution strategy. In target-trial terms this is the effect of *the treatment strategy* (a per-protocol-style effect, since the observational emulation targets following the strategy rather than assignment); the MSM extension yields conditional/subpopulation (CATE-like) effects. ATE is tagged as the primary population estimand, with these refinements noted rather than co-tagged.
- The NHS numbers (n = 33,621; 1.97% vs 1.68%; Δ̂ 0.29% [0.06%–0.52%]; medians; x = 7) and simulation values (true (θ₀,θ₁) = (0.933, 0.268); coverage (91.2, 93.2, 94.2)) are transcribed from the readable prose/Table 1; the corresponding figures (3–6) are images recorded by caption only, and Table 1's parameter labels (θ₀/θ₁) were glyph-degraded in the extract (recovered against the PDF).

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-21 — [hardening-sweep] (full-80 batch3, audit-only — status stays ai-verified): clean. 3 blind finders returned 0 candidates; main-agent ch7-lesson spot-check found 0 multi-year citations and no section/figure cross-ref anomaly. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch3.md`.

</details>
