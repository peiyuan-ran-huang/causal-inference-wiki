---
title: "STA 640 — Chapter 10: Bayesian causal inference"
type: source
tags: [slides, STA640, fan-li, duke, bayesian, potential-outcomes, BART, propensity-score, PATE, SATE, posterior-predictive, prior-dogmatism, ATE]
created: 2026-06-25
last_updated: 2026-12-27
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
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-25 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html)

# STA 640 — Chapter 10: Bayesian causal inference

## TL;DR

Causal inference under the potential-outcome framework is a **missing-data problem** (Holland, 1986), and the **Bayesian** approach (Rubin, 1978) treats the missing potential outcomes like unknown parameters — **imputing them from their posterior predictive distribution**, after which *any* causal estimand follows automatically. The deck (based on Li, Ding and Mealli, 2023, *"Bayesian Causal Inference: A Critical Review"*) factorizes the joint model $`\Pr\{Y(0), Y(1), Z, X \mid \theta\}`$ into assignment-, outcome-, and covariate-models, and distinguishes **three versions of the ATE**: the **SATE** $`\tau^s = N^{-1}\sum_i\{Y_i(1) - Y_i(0)\}`$ (a *finite-sample* average of ITEs — depends on the $`Y(1)`$–$`Y(0)`$ correlation, with the *shortest* credible interval), the **PATE** $`\tau^p = \int\tau(x;\theta)F(dx;\theta)`$ (a *population* parameter — does *not* depend on that correlation), and the **MATE** $`\tau^m = N^{-1}\sum_i\tau(X_i;\theta)`$ (the *average of CATEs*, a convenient empirical-covariate-distribution approximation to the PATE). The deck's intellectual core is a set of **what's-special-about-Bayesian-causal** issues: (1) the **paradoxical role of the propensity score** — under ignorability + **prior independence** the posterior of the causal effect **does not depend on the PS** (whereas the PS is central in frequentist inference), which raises the question where the **design** stage, to which the PS belongs, comes in when Bayesian outcome modeling is all **analysis** stage (the two stages after Rubin, 2007); (2) **overlap still matters** because outcome models are rarely correctly specified and extrapolate in poor-overlap regions (the same "[r]egression (or any model) comes with a package" toy example as Chapter 3.1); (3) ways to **bring the PS back in** — as an extra covariate (Zigler, 2016; Hahn et al., 2020 Bayesian causal forest), via **dependent priors** (Wang et al., 2012; Little, 2004), posterior-predictive DR estimation (Saarela et al., 2016), or the Bayesian bootstrap (Rubin, 1981) — and the **feedback** problem (joint PS-outcome modeling breaks unconfoundedness when the outcome model is misspecified), with two remedies that cut it (slide 33); and (4) in **high dimensions**, **regularization-induced confounding** (Hahn et al., 2018) and **prior dogmatism** (Linero, 2023: "Bayesian ignorability is an informative prior" — the Bayesian Robins–Ritov problem), the latter mitigated by adding the (estimated) PS to the outcome model. **Identifiability becomes a continuum** (weak vs. strong), not all-or-nothing. Take-home: *"being Bayesian should be a tool, not a goal"*.

## Background

This is Chapter 10 of STA 640 (Fan Li, Duke), an explicitly review-style deck based on **Li, Ding and Mealli (2023)**, *Bayesian Causal Inference: A Critical Review* (Phil. Trans. R. Soc. A). It opens with the standard potential-outcome setup (Neyman, 1923; Rubin, 1974, 1978), the estimands (ITE $`\tau_i = Y_i(1) - Y_i(0)`$, CATE $`\tau(x) = \mathbb{E}[Y(1) - Y(0) \mid X = x]`$, PATE $`\tau = \mathbb{E}[Y(1) - Y(0)]`$), the **fundamental problem** (Holland, 1986 — at most one potential outcome observed per unit, $`Y_i = Z_iY_i(1) + (1-Z_i)Y_i(0)`$, so causal inference is **missing data**), and **ignorability** (unconfoundedness + overlap), with the propensity score of Rosenbaum and Rubin (1983). The Bayesian contribution is to view *everything* — parameters *and* missing potential outcomes — as random variables and derive posterior inference. The slides print no authoring date and no course URL, so the `deck_authored` and `url` values in the frontmatter are not verified against the deck. What this page says of other chapters and decks of the course is a cross-reference of the vault; the deck names none of them.

## Methods

**Bayesian inference of causal effects (slides 8–9; Rubin, 1978).** Four quantities per unit $`(Y(0), Y(1), Z, X)`$, three observed; the missing $`Y^{mis} = Y(1-Z)`$ is **imputed from its posterior predictive distribution**, "no different from unknown parameters". The joint model factorizes (i.i.d. given a parameter $`\theta = (\theta_z, \theta_y, \theta_x)`$):
```math
\Pr\{Y(0), Y(1), Z, X \mid \theta\} = \Pr\{Z \mid Y(0), Y(1), X; \theta_z\}\,\Pr\{Y(0), Y(1) \mid X; \theta_y\}\,\Pr(X; \theta_x),
```
the assignment-, potential-outcome-, and covariate-models; under **ignorability** the assignment model reduces to the **propensity-score model** $`\Pr(Z \mid X; \theta_z)`$.

**Three versions of the ATE (slides 10–13).**
- **SATE** $`\tau^s = N^{-1}\sum_i\{Y_i(1) - Y_i(0)\}`$ — a *finite-sample* average of ITEs; **depends on the association between $`Y(1)`$ and $`Y(0)`$**; often a target estimand in randomized experiments; Bayesian inference needs a model to impute the missing potential outcomes.
- **PATE** $`\tau^p = \int\tau(x;\theta_y)F(dx;\theta_x)`$ — a *population* parameter (a function of the potential-outcome and covariate distributions); **does not depend on the $`Y(1)`$–$`Y(0)`$ correlation**; needs posterior distributions of $`(\theta_y, \theta_x)`$.
- **MATE** $`\tau^m = \int\tau(x;\theta_y)\hat{\mathbb{F}}_X(dx) = N^{-1}\sum_i\tau(X_i;\theta_y)`$ — a *hybrid*: the **average of CATEs** over the empirical covariate distribution (conditioning on $`X`$ rather than modeling $`\Pr(X)`$); a convenient approximation to the PATE, "often done implicitly in Bayesian inference".

The SATE/PATE/MATE (population/sample/mixed) distinction applies to **non-additive** estimands too. The deck states that the uncertainty of the SATE comes only from imputing $`Y`$, and that the SATE has *less* uncertainty (shorter credible interval) than PATE and MATE (slide 17). The worked example is a completely randomized experiment with a continuous outcome and a **bivariate-normal** joint potential-outcome model (slides 13, 19–20).

**Prior independence and the SATE algorithm (slides 14–20).** **Assumption 3 (prior independence):** the assignment-, outcome-, and covariate-model parameters are *a priori* distinct and independent. Under this assumption **and ignorability**, the posterior of $`\theta_x`$ and $`\theta_y`$, and thus of the **PATE, does not depend on the PS** (slide 15). For PATE and MATE one usually specifies only the marginal outcome models $`\Pr\{Y(z) \mid X; \theta_y\}`$, for the PATE also a model for $`X`$ or a Bayesian bootstrap step (slide 16); **SATE is more complex** (it depends on the $`Y(0)`$–$`Y(1)`$ correlation), inferred by **data augmentation** — iteratively draw $`\theta`$ from $`\Pr(\theta \mid Y, Y^{obs}, Z, X)`$ and the missing $`\tilde Y`$ from $`\Pr(Y \mid Y^{obs}, Z, X, \theta)`$ (imputing $`Y(0)`$ for treated, $`Y(1)`$ for controls), plug into the SATE; the imputation **crucially depends on the outcome model** (e.g. the bivariate-normal conditional draws).

**Identifiability — a Bayesian continuum (slide 21).** Frequentist identifiability is **all-or-none** (a parameter is a function of the observed-data distribution or not). Bayesian identifiability is a **continuum** (Lindley, 1972: with proper priors all parameters are identifiable; Gustafson, 2015: weak identifiability = posterior sensitivity to the prior) — common in causal inference because of the fundamental problem; the deck points to **transparent parametrization**, separating identifiable from non-identifiable parameters (Richardson, Evans and Robins, 2010).

**Outcome-model specification (slides 22–23).** **S-learner** (one model $`\mu(x, z)`$) vs **T-learner** (separate $`\mu_1(x), \mu_0(x)`$) — equivalent for linear models with treatment–covariate interaction, not for nonlinear; popular flexible choices: splines/power series, ML (trees, forests, neural nets), and Bayesian **BART** (Chipman et al., 2010; Hill, 2011), **GP**, **DP mixtures**. **Bayesian causal forest** (Hahn et al., 2020; so named on slide 30, "Bayesian random forest" on slide 23) reparametrizes $`\mu(x, z) = g_1(x) + g_2(x)\,z`$ (the deck's symbols, slide 23: $`g_1(x)`$ baseline $`Y(0)`$, $`g_2(x)`$ heterogeneity), with separate BART priors.

**The paradoxical role of the propensity score (slides 24–27).** Under ignorability + prior independence, **Bayesian causal inference does not depend on the PS** — yet the PS is central in frequentist causal inference (Rosenbaum and Rubin, 1983) with vast empirical support. The deck then asks where the design stage comes in: causal studies have a **design** stage (without $`Y`$ — matching/weighting/overlap, where the PS lives) and an **analysis** stage (with $`Y`$; Rubin, 2007); pure Bayesian outcome modeling is *all analysis*. **Overlap still matters** because outcome models are rarely correct and **extrapolate** in poor-overlap regions (the toy heart-attack / "[r]egression (or any model) comes with a package" example of Chapter 3.1, with complete lack of overlap $`Z \cdot X = 0`$).

**Bringing the PS back (slides 28–38).** Slide 28 names two places to improve robustness: the design stage (good covariate balance — in an RCT even a misspecified outcome model gives a consistent estimate of the SATE, Lin, 2013) and the analysis stage (flexible outcome models, and the PS brought into the outcome model). Four approaches to incorporate the PS:
1. **PS as an additional covariate** (Zigler et al., 2013; Zigler, 2016; Rubin, 1985, has it as the *only* covariate, which the deck calls sensitive and of poor empirical performance): $`\mu(x, z) = f(x, z, e(x))`$ — a continuous version of mixing PS-stratification with outcome modeling, a **Bayesian analogue of double robustness** (redundant if the model is right; results less sensitive to the model if it is misspecified, because covariates balance within $`e(x)`$). Specifications: Little and An (2004) / Zhou et al. (2019) $`g_1(x, z) + g_2\{e(x)\}`$; Hahn et al. (2020) BCF $`g_1(x, e(x)) + g_2(x)\,z`$ (slide 30 — baseline in $`(x, e(x))`$ plus $`z\times`$ heterogeneity; Hahn et al. show empirically that it is crucial to include the PS in the baseline); GP priors (Roy et al.).
2. **Dependent priors** (replace Assumption 3): priors on the outcome model that depend on the PS — Wang et al. (2012) spike-and-slab joint variable selection; Little (2004) putting the PS in the *conditional variance* (whose PATE posterior mean, with flat priors on the two means, equals the Hájek IPW estimator when the PS is known); GP-prior constructions (Harmeling and Toussaint, 2007); the Ritov et al. (2014) / Sims (2012) debate with Robins and Wasserman.
3. **Posterior-predictive DR estimation** (Saarela et al., 2016; Antonelli et al., 2021): draw the PS and missing potential outcomes from their posterior predictive distributions, plug into the **doubly-robust** ATE estimator.
4. **Bayesian bootstrap** (Rubin, 1981): simulate the posterior of $`\hat\tau_{ipw}`$ / $`\hat\tau_{dr}`$ (estimating-equation solutions) via the Dirichlet-process limit — a recipe to fold frequentist procedures into Bayesian inference (Taddy et al., 2016).

**The feedback problem (slides 31–33).** Jointly (fully-Bayesian) modeling the PS and outcome propagates PS uncertainty (McCandless et al., 2009), but under outcome-model **misspecification** the outcome model informs the PS estimates ("**feedback**") and **breaks unconfoundedness** — empirically causing severe bias. Hence **cut the feedback** (two-stage: build a Bayesian PS model, plug its posterior draws into the outcome model; or use the estimated PS as an additional covariate) — admittedly "not fully Bayesian", a self-inflicted problem unique to Bayesian causal inference, reflecting Rubin's (2007) design-vs-analysis separation ("Why does true outcome generating mechanism depend on the assignment mechanism (PS)?" — Robins et al., 2015).

**High dimensions and prior dogmatism (slides 39–43).** Two high-dim regimes (many parameters; many covariates), handled by regularizing informative priors (BNP, sparsity). But **regularization-induced confounding** (Hahn et al., 2018): shrinkage on nuisance parameters can bias the effect; **prior dogmatism** (Linero, 2023): under prior independence, standard shrinkage priors for the outcome and the PS model make the selection-bias term $`\Delta(z) = \mathbb{E}[Y \mid Z=z] - \mathbb{E}[Y(z)]`$ (slide 42 — a function of the *treatment* level $`z`$: observed mean under $`Z=z`$ minus the potential-outcome mean $`\mathbb{E}[Y(z)]`$) concentrate *a priori* sharply around 0 as dimension grows — "**Bayesian ignorability is an informative prior**" (from the title of Linero, 2023, slide 47), the Bayesian analogue of the **Robins–Ritov** problem; **adding the (estimated) PS to the outcome model mitigates it**.

## Identification

Identification reuses **ignorability** (unconfoundedness + overlap) and the outcome-modeling identity $`\mu_z(x) = \mathbb{E}[Y \mid Z=z, X=x]`$, so $`\tau(x) = \mu_1(x) - \mu_0(x)`$ and the PATE/MATE follow by averaging. The deck's distinctive identification message is **Bayesian**: with proper priors, *all* parameters are "identifiable" (Lindley, 1972), but in causal inference **weakly identified** parameters are common because of the fundamental problem (slide 21) — identification is a **continuum** of posterior diffuseness, not a clean cut. The **prior-independence** assumption is, together with ignorability, *why* the PS drops out of the posterior of the PATE (slide 15), but in high dimensions, with standard shrinkage priors for the outcome and the PS model, it acts as a strong (over-confident) prior that the selection bias is close to zero (the prior-dogmatism / Robins–Ritov caution). The honest stance (slide 46): a full Bayesian causal model is *only* the analysis stage, so **proper Bayesian causal inference must still account for the design** (the assignment mechanism / PS), in one stage or the other.

## Results

A review/teaching deck; the quantitative content is illustrative, not empirical.

- **Regression-adjustment example (slides 13, 19–20).** A completely randomized experiment with a bivariate-normal joint potential-outcome model is used to write out five estimands (ITE, as slide 13 prints it, $`(\beta_1 - \beta_0)'X_i`$, CATE $`(\beta_1 - \beta_0)'x`$ — slide 13 uses the *same* $`\beta`$ coefficients as the bivariate-normal means $`\beta_z'X_i`$, not a separate symbol; MATE and PATE as its averages over the sample and the population covariates; the SATE stays $`N^{-1}\sum_i\{Y_i(1) - Y_i(0)\}`$); the observed likelihood does not depend on the correlation $`\rho`$ of the two potential outcomes (posterior = prior for $`\rho`$, slide 19), and the missing potential outcomes are drawn from the bivariate-normal conditionals.
- **Toy overlap example (slides 26–27).** The same heart-attack / "[r]egression (or any model) comes with a package" example as Chapter 3.1 (complete lack of overlap $`Z \cdot X = 0`$): a no-interaction regression silently extrapolates on an untestable homogeneity assumption, illustrating why the *outcome model alone* ignores poor overlap.
- **Nonparametric-prior toy (slide 41; slide 40 cites Papadogeorgou and Li, 2020, for the wish that a prior reflect uncertainty by degree of overlap).** Counterfactual `age`-vs-outcome curves and CATEs by a linear model (LM), GP and BART, illustrating the sensitivity to the prior in **poor-overlap** regions (BART assumes the same tree structure regardless of overlap; GP adapts its uncertainty).

## Figures

> The pictures from the slides and labs of this lecture course are not shown in this public edition, because they are teaching material of the course and carry no open licence that we found. The captions are kept, and the originals can be seen through the [course page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html).

The figure slides are noted: the LM/GP/BART counterfactual-and-CATE comparison plot (slide 41), illustrating prior sensitivity under poor overlap, summarized under §Results; and the histograms of $`\Delta`$ for $`P = 1`$, $`10`$ and $`50`$, which get narrower around 0 (slide 43).

### Slide 41
*STA 640, Chapter 10, slide 41. Slide title: "Choice of nonparametric priors: A toy example". Caption on the slide: "Estimates of counterfactuals and CATE and corresponding uncertainty band as a function of the single covariate 'Age' by: linear model (LM), Gaussian Process (GP), BART. $`\times`$: treated; $`\circ`$: control." The slide gives no source.* (figure not shown)

### Slide 43
*STA 640, Chapter 10, slide 43. Slide title: "Prior Dogmaticism as $`p`$ increases". The slide gives no source.* (figure not shown)

## Limitations

- **The PS paradox is real but not a free pass.** The posterior of the causal effect leaves out the PS under ignorability and prior independence (slides 15, 24), and the posterior of the outcome-model parameter $`\theta_y`$ is all that is needed if the outcome model is correctly specified (slide 25). Outcome models are rarely correct, though, and in regions of poor overlap they rely on extrapolation, so overlap and the design stage matter again (slides 24–25).
- **Feedback breaks unconfoundedness.** Fully-Bayesian joint PS-outcome modeling can be *severely* biased under outcome misspecification; the two fixes that cut the feedback (a two-stage method; the estimated PS as an additional covariate) are "not fully Bayesian" (slides 31–33).
- **Prior dogmatism in high dimensions.** With prior independence, standard shrinkage priors for the outcome and the PS model make the selection bias $`\Delta(z)`$ concentrate *a priori* sharply around 0 as the dimension grows — the Bayesian Robins–Ritov problem; adding the PS to the outcome model mitigates it (slides 42–43).
- **Poor overlap → prior sensitivity.** Where overlap fails, results depend heavily on the choice of prior / outcome model and uncertainty is often not quantified accordingly (slides 25, 40–41, 44).
- **SATE vs PATE/MATE differ.** They are different estimands with different uncertainty (SATE's interval is *shorter*); the deck adds that ITE and CATE are sometimes conflated in the literature (slides 4, 10–12, 17).

## Connections

Companion vault pages already present:

- [src-li-2024-sta640-ch03-1-observational-outcome-regression](src-li-2024-sta640-ch03-1-observational-outcome-regression.md) — the **identical** "[r]egression (or any model) comes with a package" toy overlap example and the outcome-modeling identification; this deck takes both up again in a Bayesian setting.
- [src-li-2024-sta640-ch04-2-machine-learning](src-li-2024-sta640-ch04-2-machine-learning.md) (uses) — the S-learner / T-learner, **BART** (Hill, 2011), and **Bayesian causal forest** (Hahn et al., 2020) outcome models, here as choices for the outcome model of a Bayesian analysis (slides 22–23).
- [src-li-2024-sta640-ch03-4-observational-ps-weighting](src-li-2024-sta640-ch03-4-observational-ps-weighting.md) — the propensity score whose **paradoxical** disappearance from the Bayesian posterior of the causal effect under ignorability and prior independence (and the Hájek-IPW connection of Little's prior) the deck dissects.
- [src-li-2024-sta640-ch03-5-observational-doubly-robust](src-li-2024-sta640-ch03-5-observational-doubly-robust.md) (uses) — the doubly-robust estimator, into which posterior-predictive draws are plugged here (slide 37); the PS as an additional covariate is called a "Bayesian analogue of double robustness" (slide 29).
- [src-li-2024-sta640-ch06-2-principal-stratification](src-li-2024-sta640-ch06-2-principal-stratification.md) — the page has the Bayesian mixture-model inference for principal causal effects (attributed on that page to Imbens and Rubin, 1997; not cited in this deck); this deck counts post-treatment confounding among the settings for which Bayesian causal inference is "[p]articularly suitable" (slide 45).
- [src-li-2024-sta640-ch09-longitudinal-time-varying](src-li-2024-sta640-ch09-longitudinal-time-varying.md) — the complex (sequential-treatment) settings for which the deck calls Bayesian causal inference "[p]articularly suitable" (slide 45).

Forward-references in prose:

- The Bayesian spatial/temporal-model tools the deck cites (and the combination with decision theory for dynamic decision making, slide 45) connect to the longitudinal and survival chapters and beyond the course.

## Common confusions

Per CLAUDE.md § Disambiguation Dictionary (Tier 1 Q4):

- **Estimand vs estimator vs estimate** — the deck's SATE/PATE/MATE distinction is precisely about *which estimand* (finite-sample vs population vs mixed average), independent of the Bayesian *estimator*; conflating them gives wrong uncertainty (SATE's credible interval is the shortest).
- **Conditional vs marginal effect measure** — CATE $`\tau(x)`$ is conditional; the PATE and the MATE are its averages over the population and the empirical covariate distribution, respectively, while the SATE is the average of the ITEs in the sample (slides 11–12).
- **Identification vs estimation** — Bayesian inference treats all quantities as random variables (slide 8), and with proper priors all parameters are identifiable, so the frequentist identification line gives way to a **weak-identifiability continuum** (slides 21, 44).

Deck-internal distinctions worth flagging:

- **SATE vs PATE vs MATE** — finite-sample average of ITEs (depends on the $`Y(0)`$–$`Y(1)`$ correlation; shortest interval) vs. a population parameter (correlation-free) vs. the average of CATEs over the empirical covariate distribution (a PATE approximation) (slides 10–12, 16–17).
- **ITE vs CATE** — the individual realization $`Y_i(1) - Y_i(0)`$ vs. the conditional mean $`\tau(x)`$; "different, but sometimes conflated" (slide 4).
- **Design vs analysis stage** — the PS belongs to the *design* (no outcome) stage; Bayesian outcome modeling is *analysis*-only, so the design must still be accounted for (slides 24, 46; Rubin, 2007).
- **Prior independence vs dependent priors** — Assumption 3 (independent priors), together with ignorability of the assignment, makes the PS ignorable, but with standard shrinkage priors for the outcome and the PS model it leads to prior dogmatism in high dimensions; dependent priors, or the PS as an additional covariate, bring the PS back in (slides 15, 29, 34, 42–43).

## Quotes

> "Any complication that creates problems for one form of inference creates problems for all forms of inference, just in different ways" (slide 44, quoting Donald Rubin, 2014)

> "For causal inference (or anything in statistics), being Bayesian should be a tool, not a goal" (slide 46)

> "Regression (or any model) comes with a package, you need to know and acknowledge what assumptions—explicit or implicit—come with that model" (slide 27, the shared Chapter-3.1 take-home)

## Open Questions

- **Estimand field set to `ATE`.** The deck's organizing estimand is the **ATE in its three versions — SATE, PATE, MATE** (sample / population / mixed); `estimand: ATE` (the enum value) is used. The ITE and CATE are introduced as the heterogeneity estimands but the Bayesian-inference development centres the (S/P/M)ATE; the SATE/PATE/MATE distinction itself has no separate enum representation and is recorded here.
- **`paradigm: Rubin`.** Bayesian causal inference *is* the Rubin tradition — Rubin (1978) "Bayesian inference for causal effects: the role of randomization", potential outcomes as missing data, posterior-predictive imputation, ignorability, the design-vs-analysis separation (Rubin, 2007). Tagged `paradigm: Rubin`; the deck engages Robins (the Robins–Ritov problem, Robins et al. 2015 on feedback) critically but from within the Rubin Bayesian framework.
- **Deck is a review of Li, Ding and Mealli (2023).** The deck's subtitle states it is "Based on 'Bayesian Causal Inference: A Critical Review'", *Phil. Trans. R. Soc. A* 381:2022.0153 (Li, Ding and Mealli, 2023) — Fan Li's own review paper; the page is grounded in the deck, with the review as the underlying source the deck summarizes.
- **Shared toy example with Chapter 3.1.** The complete-lack-of-overlap toy example and the "[r]egression (or any model) comes with a package" quote (slides 26–27) are the *same* as in Chapter 3.1 (observational outcome regression); recorded so the cross-deck repetition is not mistaken for an independent result.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

