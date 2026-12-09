---
title: "STA 640 — Chapter 10: Bayesian causal inference"
type: source
tags: [slides, STA640, fan-li, duke, bayesian, potential-outcomes, BART, propensity-score, PATE, SATE, posterior-predictive, prior-dogmatism, ATE]
created: 2026-06-25
last_updated: 2026-07-24
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-25
audited_by: opus-confirming-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-25
sources: [li2024sta640causalinference]
citation_key: li2024sta640causalinference
study_design: textbook-chapter
paradigm: Rubin
estimand: ATE
url: https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html
deck_chapter: "10"
deck_title: "Bayesian Causal Inference"
deck_pages: 47
deck_authored: 2024-04-19
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-25 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-07-24, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html)

# STA 640 — Chapter 10: Bayesian causal inference

## TL;DR

Causal inference under the potential-outcome framework is a **missing-data problem** (Holland, 1986), and the **Bayesian** approach (Rubin, 1978) treats the missing potential outcomes like unknown parameters — **imputing them from their posterior predictive distribution**, after which *any* causal estimand follows automatically. The deck (based on Li, Ding and Mealli, 2023, *"Bayesian Causal Inference: A Critical Review"*) factorizes the joint model $`\Pr\{Y(0), Y(1), Z, X \mid \theta\}`$ into assignment-, outcome-, and covariate-models, and distinguishes **three versions of the ATE**: the **SATE** $`\tau^s = N^{-1}\sum_i\{Y_i(1) - Y_i(0)\}`$ (a *finite-sample* average of ITEs — depends on the $`Y(1)`$–$`Y(0)`$ correlation, with the *shortest* credible interval), the **PATE** $`\tau^p = \int\tau(x;\theta)F(dx;\theta)`$ (a *population* parameter — does *not* depend on that correlation), and the **MATE** $`\tau^m = N^{-1}\sum_i\tau(X_i;\theta)`$ (the *average of CATEs*, a convenient empirical-covariate-distribution approximation to the PATE). The deck's intellectual core is a set of **what's-special-about-Bayesian-causal** issues: (1) the **paradoxical role of the propensity score** — under ignorability + **prior independence** the posterior of the causal effect **does not depend on the PS** (whereas the PS is central in frequentist inference), because Bayesian outcome modeling lives in the **analysis** stage while the PS governs the **design** stage (Rubin, 2007); (2) **overlap still matters** because outcome models are misspecified and extrapolate in poor-overlap regions (the same "regression comes with a package" toy example as Chapter 3.1); (3) ways to **bring the PS back in** — as an extra covariate (Zigler, 2016; Hahn et al., 2020 Bayesian causal forest), via **dependent priors** (Wang et al., 2012; Little, 2004), posterior-predictive DR estimation (Saarela et al., 2016), or the Bayesian bootstrap (Rubin, 1981) — while **cutting the feedback** (joint PS-outcome modeling breaks unconfoundedness under misspecification); and (4) in **high dimensions**, **prior dogmatism / regularization-induced confounding** (Hahn et al., 2018; Linero, 2023: "Bayesian ignorability is an informative prior" — the Bayesian Robins–Ritov problem), mitigated by adding the PS to the outcome model. **Identifiability becomes a continuum** (weak vs. strong), not all-or-nothing. Take-home: *"being Bayesian should be a tool, not a goal."*

## Background

This is Chapter 10 of STA 640 (Fan Li, Duke), an explicitly review-style deck based on **Li, Ding and Mealli (2023)**, *Bayesian Causal Inference: A Critical Review* (Phil. Trans. R. Soc. A). It opens with the standard potential-outcome setup (Neyman, 1923; Rubin, 1974, 1978), the estimands (ITE $`\tau_i = Y_i(1) - Y_i(0)`$, CATE $`\tau(x) = \mathbb{E}[Y(1) - Y(0) \mid X = x]`$, PATE $`\tau = \mathbb{E}[Y(1) - Y(0)]`$), the **fundamental problem** (Holland, 1986 — at most one potential outcome observed per unit, $`Y_i = Z_iY_i(1) + (1-Z_i)Y_i(0)`$, so causal inference is **missing data**), and **ignorability** (unconfoundedness + overlap; Rosenbaum and Rubin, 1983). The Bayesian contribution is to view *everything* — parameters *and* missing potential outcomes — as random variables and derive posterior inference.

## Methods

**Bayesian inference of causal effects (slides 8–9; Rubin, 1978).** Four quantities per unit $`(Y(0), Y(1), Z, X)`$, three observed; the missing $`Y^{mis} = Y(1-Z)`$ is **imputed from its posterior predictive distribution**, "no different from unknown parameters." The joint model factorizes (i.i.d. given a parameter $`\theta = (\theta_z, \theta_y, \theta_x)`$):
```math
\Pr\{Y(0), Y(1), Z, X \mid \theta\} = \Pr\{Z \mid Y(0), Y(1), X; \theta_z\}\,\Pr\{Y(0), Y(1) \mid X; \theta_y\}\,\Pr(X; \theta_x),
```
the assignment-, potential-outcome-, and covariate-models; under **ignorability** the assignment model reduces to the **propensity-score model** $`\Pr(Z \mid X; \theta_z)`$.

**Three versions of the ATE (slides 10–13).**
- **SATE** $`\tau^s = N^{-1}\sum_i\{Y_i(1) - Y_i(0)\}`$ — a *finite-sample* average of ITEs; **depends on the association between $`Y(1)`$ and $`Y(0)`$**; the usual target in randomized experiments; Bayesian inference needs a model to impute the missing potential outcomes.
- **PATE** $`\tau^p = \int\tau(x;\theta_y)F(dx;\theta_x)`$ — a *population* parameter (a function of the potential-outcome and covariate distributions); **does not depend on the $`Y(1)`$–$`Y(0)`$ correlation**; needs posterior distributions of $`(\theta_y, \theta_x)`$.
- **MATE** $`\tau^m = \int\tau(x;\theta_y)\hat{\mathbb{F}}_X(dx) = N^{-1}\sum_i\tau(X_i;\theta_y)`$ — a *hybrid*: the **average of CATEs** over the empirical covariate distribution (conditioning on $`X`$ rather than modeling $`\Pr(X)`$); a convenient approximation to the PATE, "often done implicitly in Bayesian inference."

The SATE/PATE/MATE (population/sample/mixed) distinction applies to **non-additive** estimands too. Worked on a completely-randomized continuous-outcome example with a **bivariate-normal** joint potential-outcome model: SATE has *less* uncertainty (shorter credible interval) than PATE/MATE because its only uncertainty is from imputation.

**Prior independence and the SATE algorithm (slides 14–20).** **Assumption 3 (prior independence):** the assignment-, outcome-, and covariate-model parameters are *a priori* distinct and independent. Then **PATE and MATE do not depend on the PS** (they use only the marginal outcome models $`\Pr\{Y(z) \mid X; \theta_y\}`$); **SATE is more complex** (it depends on the $`Y(0)`$–$`Y(1)`$ correlation), inferred by **data augmentation** — iteratively draw $`\theta`$ and the missing $`\tilde Y`$ from $`\Pr(Y \mid Y^{obs}, Z, X, \theta)`$ (imputing $`Y(0)`$ for treated, $`Y(1)`$ for controls), plug into the SATE; the imputation **crucially depends on the outcome model** (e.g. the bivariate-normal conditional draws).

**Identifiability — a Bayesian continuum (slide 21).** Frequentist identifiability is **all-or-none** (a parameter is a function of the observed-data distribution or not). Bayesian identifiability is a **continuum** (Lindley, 1972: with proper priors all parameters are identified; Gustafson, 2015: weak identifiability = posterior sensitivity to the prior) — common in causal inference because of the fundamental problem; the remedy is **transparent parametrization** separating identifiable from non-identifiable parameters (Richardson, Evans and Robins, 2010).

**Outcome-model specification (slides 22–23).** **S-learner** (one model $`\mu(x, z)`$) vs **T-learner** (separate $`\mu_1(x), \mu_0(x)`$) — equivalent for linear models with interaction, not for nonlinear; popular flexible choices: splines/power series, ML (trees, forests, neural nets), and Bayesian **BART** (Chipman et al., 2010; Hill, 2011), **GP**, **DP mixtures**. **Bayesian causal forest** (Hahn et al., 2020) reparametrizes $`\mu(x, z) = g_1(x) + g_2(x)\,z`$ (the deck's symbols, slide 23: $`g_1(x)`$ baseline $`Y(0)`$, $`g_2(x)`$ heterogeneity), with separate BART priors.

**The paradoxical role of the propensity score (slides 24–25).** Under ignorability + prior independence, **Bayesian causal inference does not depend on the PS** — yet the PS is central in frequentist causal inference (Rosenbaum and Rubin, 1983) with vast empirical support. Resolution: causal studies have a **design** stage (without $`Y`$ — matching/weighting/overlap, where the PS lives) and an **analysis** stage (with $`Y`$; Rubin, 2007); pure Bayesian outcome modeling is *all analysis*. **Overlap still matters** because outcome models are rarely correct and **extrapolate** in poor-overlap regions (the toy heart-attack / "regression comes with a package" example of Chapter 3.1, with complete lack of overlap $`Z \cdot X = 0`$).

**Bringing the PS back (slides 28–38).** Improving robustness needs a design step (good covariate balance — even a misspecified outcome model is consistent in an RCT, Lin, 2013) plus a flexible analysis. Four approaches to incorporate the PS:
1. **PS as a covariate** (Rubin, 1985; Zigler et al., 2013; Zigler, 2016): $`\mu(x, z) = f(x, z, e(x))`$ — a continuous version of mixing PS-stratification with outcome modeling, a **Bayesian analogue of double robustness** (redundant if the model is right; protective if wrong, because covariates balance within $`e(x)`$). Specifications: Little and An (2004) / Zhou et al. (2019) $`g_1(x, z) + g_2\{e(x)\}`$; Hahn et al. (2020) BCF $`g_1(x, e(x)) + g_2(x)\,z`$ (slide 30 — baseline in $`(x, e(x))`$ plus $`z\times`$ heterogeneity; it is crucial to include the PS in the baseline); GP priors (Roy et al.).
2. **Dependent priors** (replace Assumption 3): priors on the outcome model that depend on the PS — Wang et al. (2012) spike-and-slab joint variable selection; Little (2004) putting the PS in the *conditional variance* (whose PATE posterior mean equals the Hájek IPW estimator when the PS is known); GP-prior constructions (Harmeling and Toussaint, 2007); the Ritov et al. (2014) / Sims (2012) debate with Robins and Wasserman.
3. **Posterior-predictive DR estimation** (Saarela et al., 2016; Antonelli et al., 2021): draw the PS and missing potential outcomes from their posteriors, plug into the **doubly-robust** ATE estimator.
4. **Bayesian bootstrap** (Rubin, 1981): simulate the posterior of $`\hat\tau_{ipw}`$ / $`\hat\tau_{dr}`$ (estimating-equation solutions) via the Dirichlet-process limit — a recipe to fold frequentist procedures into Bayesian inference (Taddy et al., 2016).

**The feedback problem (slides 31–33).** Jointly (fully-Bayesian) modeling the PS and outcome propagates PS uncertainty (McCandless et al., 2009), but under outcome-model **misspecification** the outcome informs the PS ("**feedback**") and **breaks unconfoundedness** — empirically causing severe bias. Hence **cut the feedback** (two-stage: build a Bayesian PS model, plug its posterior draws into the outcome model; or use the PS as a covariate) — admittedly "not fully Bayesian," a self-inflicted problem unique to Bayesian causal inference, reflecting Rubin's (2007) design-vs-analysis separation ("Why does true outcome generating mechanism depend on the assignment mechanism (PS)?" — Robins et al., 2015).

**High dimensions and prior dogmatism (slides 39–43).** Two high-dim regimes (many parameters; many covariates), handled by regularizing informative priors (BNP, sparsity). But **regularization-induced confounding** (Hahn et al., 2018): shrinkage on nuisance parameters can bias the effect; **prior dogmatism** (Linero, 2023): under prior independence, standard shrinkage priors make the selection-bias term $`\Delta(z) = \mathbb{E}[Y \mid Z=z] - \mathbb{E}[Y(z)]`$ (slide 42 — a function of the *treatment* level $`z`$: observed mean under $`Z=z`$ minus the potential-outcome mean $`\mathbb{E}[Y(z)]`$) concentrate *a priori* sharply around 0 as dimension grows — "**Bayesian ignorability is an informative prior**," the Bayesian analogue of the **Robins–Ritov** problem; **adding the (estimated) PS to the outcome model mitigates it**.

## Identification

Identification reuses **ignorability** (unconfoundedness + overlap) and the outcome-modeling identity $`\mu_z(x) = \mathbb{E}[Y \mid Z=z, X=x]`$, so $`\tau(x) = \mu_1(x) - \mu_0(x)`$ and the PATE/MATE follow by averaging. The deck's distinctive identification message is **Bayesian**: with proper priors, *all* parameters are "identified" (proper posteriors), but causal estimands are frequently only **weakly identified** because of the fundamental problem — identification is a **continuum** of posterior diffuseness, not a clean cut. The **prior-independence** assumption is doing covert identification work: it is *why* the PS drops out of the Bayesian posterior, but in high dimensions it acts as a strong (over-confident) prior on the no-confounding structure (the prior-dogmatism / Robins–Ritov caution). The honest stance (slide 46): a full Bayesian causal model is *only* the analysis stage, so **proper Bayesian causal inference must still account for the design** (the assignment mechanism / PS), in one stage or the other.

## Results

A review/teaching deck; the quantitative content is illustrative, not empirical.

- **Regression-adjustment example (slides 13, 19–20).** A completely randomized experiment with a bivariate-normal joint potential-outcome model gives all five estimands in closed form (ITE $`(\beta_1 - \beta_0)'X_i`$, CATE $`(\beta_1 - \beta_0)'x`$ — slide 13 uses the *same* $`\beta`$ coefficients as the bivariate-normal means $`\beta_z'X_i`$, not a separate symbol; SATE/MATE/PATE as the corresponding averages); the observed likelihood does not depend on the assignment mechanism (posterior = prior for $`\theta_z`$), and the missing potential outcomes are drawn from the bivariate-normal conditionals.
- **Toy overlap example (slides 26–27).** The same heart-attack / "regression comes with a package" example as Chapter 3.1 (complete lack of overlap $`Z \cdot X = 0`$): a no-interaction regression silently extrapolates on an untestable homogeneity assumption, illustrating why the *outcome model alone* ignores poor overlap.
- **Nonparametric-prior toy (slide 41; Papadogeorgou and Li, 2020).** Counterfactual `age`-vs-outcome curves and CATEs under LM / GP / BART priors, showing that the prior choice matters most in **poor-overlap** regions (BART assumes the same tree structure regardless of overlap; GP adapts its uncertainty).

## Figures

Per the per-deck figure policy (Convention 11; default skip for slide decks), no bitmaps are curated; the figure slides are noted: the LM/GP/BART counterfactual-and-CATE comparison plot (slide 41; Papadogeorgou and Li, 2020), illustrating prior sensitivity under poor overlap, summarized under §Results.

## Limitations

- **The PS paradox is real but not a free pass.** "PS-free" Bayesian inference holds *only* under correct outcome models + prior independence; with misspecification (the realistic case) overlap and the design stage reassert themselves (slides 24–25).
- **Feedback breaks unconfoundedness.** Fully-Bayesian joint PS-outcome modeling can be *severely* biased under outcome misspecification; the fixes (cut feedback / PS-as-covariate) are "not fully Bayesian" (slides 31–33).
- **Prior dogmatism in high dimensions.** Standard shrinkage + prior independence covertly impose near-zero confounding *a priori* — the Bayesian Robins–Ritov problem; one must add the PS to the outcome model to avoid it (slides 42–43).
- **Poor overlap → prior sensitivity.** Where overlap fails, results depend heavily on the choice of prior / outcome model and uncertainty is under-quantified (slides 25, 40–41).
- **SATE vs PATE/MATE differ.** They are different estimands with different uncertainty (SATE's interval is *shorter*); conflating them — or ITE with CATE — is a common error (slides 4, 10–12).

## Connections

Companion vault pages already present:

- [src-li-2024-sta640-ch03-1-observational-outcome-regression](src-li-2024-sta640-ch03-1-observational-outcome-regression.md) — the **identical** "regression comes with a package" toy overlap example and the outcome-modeling identification; this deck recasts both Bayesianly.
- [src-li-2024-sta640-ch04-2-machine-learning](src-li-2024-sta640-ch04-2-machine-learning.md) (uses) — the S-learner / T-learner, **BART** (Hill, 2011), and **Bayesian causal forest** (Hahn et al., 2020) outcome models, here placed in the Bayesian-imputation framework.
- [src-li-2024-sta640-ch03-4-observational-ps-weighting](src-li-2024-sta640-ch03-4-observational-ps-weighting.md) — the propensity score whose **paradoxical** disappearance from the Bayesian posterior (and the Hájek-IPW connection of Little's prior) the deck dissects.
- [src-li-2024-sta640-ch03-5-observational-doubly-robust](src-li-2024-sta640-ch03-5-observational-doubly-robust.md) (uses) — the doubly-robust estimator, here given a Bayesian (PS-as-covariate, posterior-predictive) analogue.
- [src-li-2024-sta640-ch06-2-principal-stratification](src-li-2024-sta640-ch06-2-principal-stratification.md) — the Bayesian mixture-model inference (Imbens and Rubin) for principal causal effects is an instance of "impute all potential outcomes → any estimand."
- [src-li-2024-sta640-ch09-longitudinal-time-varying](src-li-2024-sta640-ch09-longitudinal-time-varying.md) — the complex (sequential-treatment) settings for which the deck argues Bayesian imputation is "particularly suitable" (the Bayesian g-formula).

Forward-references in prose (target pages not yet ingested):

- The Bayesian spatial/temporal-model tools the deck cites (and decision-theoretic dynamic treatment regimes) connect to the longitudinal and survival chapters and beyond the course.

## Common confusions

Related distinctions:

- **Estimand vs estimator vs estimate** — the deck's SATE/PATE/MATE distinction is precisely about *which estimand* (finite-sample vs population vs mixed average), independent of the Bayesian *estimator*; conflating them gives wrong uncertainty (SATE's credible interval is the shortest).
- **Conditional vs marginal effect measure** — CATE $`\tau(x)`$ is conditional; the SATE/PATE/MATE are its marginal averages over (respectively) the sample ITEs, the population covariate distribution, and the empirical covariate distribution.
- **Identification vs estimation** — Bayesianly, *everything* is "estimated" (has a posterior), so the frequentist identification line blurs into a **weak-identifiability continuum**; the deck stresses this is a different notion, not a free lunch.

Deck-internal distinctions worth flagging:

- **SATE vs PATE vs MATE** — finite-sample average of ITEs (depends on the $`Y(0)`$–$`Y(1)`$ correlation; shortest interval) vs. a population parameter (correlation-free) vs. the average of CATEs over the empirical covariate distribution (a PATE approximation) (slides 10–12).
- **ITE vs CATE** — the individual realization $`Y_i(1) - Y_i(0)`$ vs. the conditional mean $`\tau(x)`$; "different but sometimes conflated" (slide 4).
- **Design vs analysis stage** — the PS belongs to the *design* (no outcome) stage; Bayesian outcome modeling is *analysis*-only, which is why the PS "vanishes" — and why the design must still be accounted for (Rubin, 2007).
- **Prior independence vs dependent priors** — Assumption 3 (independent priors) makes the PS ignorable but, in high dimensions, dogmatic; dependent priors (or PS-as-covariate) re-inject the design information (slides 15, 34, 42).

## Quotes

> "Any complication that creates problems for one form of inference creates problems for all forms of inference, just in different ways." (slide 44, quoting Donald Rubin, 2014)

> "For causal inference (or anything in statistics), being Bayesian should be a tool, not a goal." (slide 46)

> "Regression (or any model) comes with a package, you need to know and acknowledge what assumptions — explicit or implicit — come with that model." (slide 27, the shared Chapter-3.1 take-home)

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

## Open Questions

- **Estimand field set to `ATE`.** The deck's organizing estimand is the **ATE in its three versions — SATE, PATE, MATE** (sample / population / mixed); `estimand: ATE` (the enum value) is used. The ITE and CATE are introduced as the heterogeneity estimands but the Bayesian-inference development centres the (S/P/M)ATE; the SATE/PATE/MATE distinction itself has no separate enum representation and is recorded here.
- **`paradigm: Rubin`.** Bayesian causal inference *is* the Rubin tradition — Rubin (1978) "Bayesian inference for causal effects: the role of randomization", potential outcomes as missing data, posterior-predictive imputation, ignorability, the design-vs-analysis separation (Rubin, 2007). Tagged `paradigm: Rubin`; the deck engages Robins (the Robins–Ritov problem, Robins et al. 2015 on feedback) critically but from within the Rubin Bayesian framework.
- **Deck is a review of Li, Ding and Mealli (2023).** The deck's subtitle states it is "Based on 'Bayesian Causal Inference: A Critical Review,' *Phil. Trans. R. Soc. A* 381:2022.0153" (Li, Ding and Mealli, 2023) — Fan Li's own review paper; the page is grounded in the deck, with the review as the underlying source the deck summarizes.
- **Shared toy example with Chapter 3.1.** The complete-lack-of-overlap heart-attack example and the "regression comes with a package" quote (slides 26–27) are the *same* as in Chapter 3.1 (observational outcome regression); recorded so the cross-deck repetition is not mistaken for an independent result.
