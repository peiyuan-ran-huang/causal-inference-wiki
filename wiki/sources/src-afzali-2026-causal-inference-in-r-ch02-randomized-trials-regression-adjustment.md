---
title: "Causal Inference in R — Chapter 2: Randomized controlled trials and regression adjustment"
type: source
tags: [textbook-chapter, afzali, causal-inference-in-r, RCT, randomization, regression-adjustment, ATE, exchangeability, propensity-score, overlap, R, simulation, code]
created: 2026-11-16
last_updated: 2026-11-16
status: draft
sources: [afzali2026causalinferenceinr]
citation_key: afzali2026causalinferenceinr
study_design: textbook-chapter
paradigm: Rubin
estimand: ATE
url: https://kamran-afzali.github.io/Bookdown_Causality/
source_commit: a17343fa22ca73210e2796a7d3d28a63033e5679
book_chapter: "02"
data_provenance: simulated
licence: unverified
drafted_by: claude(claude-opus-5-5)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://kamran-afzali.github.io/Bookdown_Causality/)

# Causal Inference in R — Chapter 2: Randomized controlled trials and regression adjustment

## TL;DR

Chapter 2 of Kamran Afzali's *Causal Inference in R* contrasts the randomized controlled trial, where randomization gives exchangeability and the difference in means estimates the average treatment effect, with regression adjustment in observational data, which needs no unmeasured confounding, a correctly specified model and overlap (§1. Randomized Controlled Trials: Design and Analysis (L13–76); §2. Regression Adjustment: A Model-Based Approach to Causal Inference (L80–154)). Its R code (four executable `{r}` chunks) simulates a randomized trial and an observational data set with one confounder, each with `set.seed(123)` and `n <- 1000`, estimates the effect by difference in means and by naive and adjusted linear regressions, and plots propensity-score densities to look at overlap. Every number in the chapter is a simulated illustration; the source holds no run outputs. In both simulations the treatment effect is the constant 2 and the fitted models have the generating form.

## Background

The chapter is chapter 2 of the 14 chapters of a bookdown book whose R Markdown sources were copied byte-identical from the author's repository at the evidence version recorded in `source_commit` (backlog entry `queue_order: 8`; `docs/adr/0020-rmd-chapter-source-ingest-adaptation.md`). The book key's year, 2026, is the repository's last-push date, not a stated publication date (ADR 0020, decision b). This page cites the `.Rmd` file only; the rendered website is not the evidence version.

Like chapter 3, the text is written as a blog series: it refers to "the first post of this series", an overview of methods (§Introduction (L5)), calls itself "this follow-up post" and "[t]his essay" (L5), and announces that "[t]he next entry in this series will turn to **Propensity Score Methods**" (§Conclusion (L172); bold in the source). It presents RCTs as "the epistemic benchmark for causal inference" (L7) and both methods as "the conceptual and statistical scaffolding" for matching, weighting and doubly robust estimators (L9).

The file has no reference list and cites no author or year (searched L1–174 for a "References" heading, "et al", four-digit years, "Rubin", "Neyman" and "Fisher": no hit).

**Paradigm note.** The chapter defines the effect with potential outcomes $`Y(1)`$ and $`Y(0)`$ (L19–22) and states ignorability as $`Y(1), Y(0) \perp D \mid X`$ (L87); it draws no DAG. `paradigm: Rubin` is assigned on that notation; `hybrid` is the alternative an audit may weigh (mantra gate run; the chapter names no paradigm). `estimand: ATE` follows the chapter's own definition $`\text{ATE} = \mathbb{E}[Y(1) - Y(0)]`$ (L22).

## Methods

### The methods as the chapter states them (prose, L17–154)

- **RCT** (§1. Randomized Controlled Trials: Design and Analysis > Theoretical Foundations (L17–31)): randomization makes groups "statistically equivalent on all covariates, observed and unobserved" on average; the core assumption is **exchangeability**, "that the potential outcomes are independent of treatment assignment conditional on randomization" (L17; bold in the source). The estimator $`\widehat{\text{ATE}} = \bar{Y}_1 - \bar{Y}_0`$ (L28) "is unbiased and consistent, provided randomization is successfully implemented and compliance is perfect" (L31).
- **Regression in an RCT** (> Model-Based Inference (L64–72)): used "to improve precision or adjust for residual imbalances", and "descriptive rather than corrective" (L64); added covariates "should not substantially alter the point estimate, though it may reduce variance" (L72).
- **Diagnostics** (> Diagnostics and Integrity (L76)): balance checks such as standardized mean differences; with imbalance, covariate adjustment "can improve efficiency but not eliminate bias due to poor randomization".
- **Regression adjustment** (§2. Regression Adjustment: A Model-Based Approach to Causal Inference > Conceptual Overview (L84–98)): requires **no unmeasured confounding**, "often called conditional ignorability", $`Y(1), Y(0) \perp D \mid X`$ (L84–87); the model $`Y = \beta_0 + \beta_1 D + \beta_2 X + \varepsilon`$ (L95), with $`\beta_1`$ "interpreted as the average treatment effect, assuming the model is correctly specified and all relevant confounders are included" (L98).
- **Limits** (> Limitations and Diagnostics (L131–135); > Causal Interpretation (L152)): omitted variables, multicollinearity and functional form (L131); regression "does not address **overlap**" (L133; bold in the source); propensity-score densities to assess overlap (L135); the estimate is unbiased "only under strong assumptions: no unmeasured confounding, correct model specification, and sufficient overlap" (L152).

### The code, chunk by chunk

The chapter has four R code fences, all executable `{r}` chunks (L37, L66, L104, L137), none labelled. No package version is stated anywhere in the file, and no chunk installs packages. Nothing on this page was obtained by running the code (ADR 0020, decision a). The seed is set twice, `set.seed(123)` in chunk 1 (L42) and again in chunk 3 (L106).

**Chunk 1: a simulated RCT** (§1. Randomized Controlled Trials: Design and Analysis > R Implementation > chunk 1 (L37–58)). `library(tidyverse)` (L39); `set.seed(123)` (L42); `n <- 1000` (L45); `data_rct <- tibble(` with `treatment = rbinom(n, 1, 0.5)` and `outcome = 5 + 2 * treatment + rnorm(n)` (L46–49) (simulated illustration, seed 123). The ATE is computed by `group_by(treatment)`, `summarise(mean_outcome = mean(outcome))` and `summarise(ATE = diff(mean_outcome))` (L52–55) and printed (L57). Read from the code: the effect is 2 for every unit, and the simulated trial has no covariates.

**Chunk 2: regression on the RCT** (§1. Randomized Controlled Trials: Design and Analysis > Model-Based Inference > chunk 2 (L66–70)). `lm_rct <- lm(outcome ~ treatment, data = data_rct)` and `summary(lm_rct)`. The prose after it says the treatment coefficient "provides an estimate of the ATE" (L72). Read from the code: with no covariates in `data_rct`, the chunk does not show the covariate adjustment that L64 and L72 discuss.

**Chunk 3: observational data with one confounder** (§2. Regression Adjustment: A Model-Based Approach to Causal Inference > R Implementation > chunk 3 (L104–125)). `set.seed(123)`, `n <- 1000` (L106–107); `x <- rnorm(n)`; `d <- rbinom(n, 1, plogis(0.5 * x))`; `y <- 5 + 2 * d + 1.5 * x + rnorm(n)` (L108–110) (simulated illustration, seed 123); `data_obs` with columns `treatment`, `covariate` and `outcome` (L112–116). `lm_naive <- lm(outcome ~ treatment, data = data_obs)` (L119) and `lm_adjusted <- lm(outcome ~ treatment + covariate, data = data_obs)` (L123), each with `summary()`. Read from the code: the adjusted model has exactly the generating terms, and the effect is the constant 2.

**Chunk 4: propensity-score overlap** (§2. Regression Adjustment: A Model-Based Approach to Causal Inference > Limitations and Diagnostics > chunk 4 (L137–146)). `ps_model <- glm(treatment ~ covariate, data = data_obs, family = binomial())` (L139); `pscore` added with `predict(ps_model, type = "response")` (L140); a density plot of `pscore` filled by treatment group, titled "Propensity Score Overlap" (L143–145).

## Identification

The chapter names exchangeability for the RCT (L17), and for regression adjustment no unmeasured confounding ("conditional ignorability", L84–87), correct model specification and overlap, "the requirement that all units have a non-zero probability of receiving each treatment conditional on covariates" (L133, L152). For the RCT difference in means it adds successful randomization and perfect compliance (L31). The chapter does not name consistency, SUTVA, interference or positivity in this file (searched L1–174: no hit for any of the four).

In the simulations, treatment is `rbinom(n, 1, 0.5)` in chunk 1 (L47) and depends only on the observed `x` in chunk 3 (L109), so exchangeability and ignorability given `x` hold by construction.

## Results

The `.Rmd` holds no outputs, and no number on this page comes from running the code. The chapter's only result statement is qualitative: "[t]he naive model, which omits the confounder, yields a biased estimate of the treatment effect", while the adjusted model "corrects this bias, provided all relevant confounders are included and the functional form is correct" (L127). Against the design (simulated illustration, seed 123), the target in both simulations is the constant effect 2 (L48, L110). No substantive conclusion follows (ADR 0020, decision f).

## Figures

No figure is extracted: the source is an `.Rmd` file with no rendered outputs (ADR 0020, decision d; precedent: the prose-only `## Figures` of [src-li-2024-sta640-ch01-introduction](src-li-2024-sta640-ch01-introduction.md)). The chunks would produce:

- Chunks 1–3: console text only (the ATE tibble and three `lm` summaries).
- Chunk 4 (L137–146): a density plot of the estimated propensity score by treatment group, titled "Propensity Score Overlap".

## Limitations

The chapter's own cautions, paraphrased:

- The difference-in-means estimator needs successful randomization and perfect compliance (L31).
- Randomization must be checked with balance diagnostics; adjustment cannot remove bias from poor randomization (L76).
- Regression adjustment depends on correct specification and on including every relevant confounder; residual plots, variance inflation factors and specification tests are recommended (L131).
- Poor overlap leads to "extrapolation and poor generalizability" (L133) and "high variance and questionable validity" (L148).

Recorded from the file itself (source-internal points, as printed):

- **Covariates in the RCT.** The trial simulation has no covariates (L46–49), so the claims about covariate adjustment in RCTs (L64, L72) and the balance diagnostics (L76) are not demonstrated.
- **Correct by construction.** The adjusted model in chunk 3 has exactly the generating terms (L110, L123), so the chunk shows the case the chapter's caveats exclude, not a misspecified one; the effect is constant, so conditional and average effects coincide.
- **Diagnostics described, not run.** Residual plots, variance inflation factors, specification tests and standardized mean differences (L76, L131) appear in no chunk.
- **Real-data check** (decision f): a search of the file for `lalonde`, `nhefs`, `url(`, `download`, `read.`, `read_`, `load(`, `data(`, `fread` and `readRDS` found no hit; all data come from the seeded draws in chunks 1 and 3. No package version is stated.

## Connections

- [src-hernan-2020-what-if-ch2-randomized-experiments](src-hernan-2020-what-if-ch2-randomized-experiments.md): a source page on randomized experiments and exchangeability.
- [src-li-2024-sta640-ch02-2-rct-covariate-adjustment](src-li-2024-sta640-ch02-2-rct-covariate-adjustment.md): a source page on covariate balance and adjustment in randomized experiments, the topic this chapter discusses in prose (L64–76) without a covariate in its code.
- [src-afzali-2026-causal-inference-in-r-ch03-propensity-scores-weighting-doubly-robust](src-afzali-2026-causal-inference-in-r-ch03-propensity-scores-weighting-doubly-robust.md): chapter 3 of the same book, announced as the next entry (L172). Its advice to check `summary(data_obs$wt)` (03-Weighting.Rmd L83) names the object `data_obs` that this chapter creates (L112), though no `wt` column is ever added to it.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes): the chapter's exchangeability (L17) and conditional ignorability (L84–87).
- [positivity](../assumptions/positivity.md) (assumes): the chapter's overlap requirement (L133).
- [ate-vs-att-vs-ato](../comparisons/ate-vs-att-vs-ato.md): the chapter defines the ATE (L22).

## Common confusions

- **Exchangeability vs conditional ignorability vs no unmeasured confounding**: the chapter uses "exchangeability" for the RCT (L17) and "**no unmeasured confounding**, often called conditional ignorability" for observational data (L84; bold in the source); the vault treats conditional exchangeability and no unmeasured confounding as operationally equivalent names for one condition (Disambiguation Dictionary, Conditional exchangeability vs No unmeasured confounding).
- **Conditional vs average treatment effect from a regression**: the chapter calls $`\beta_1`$ "the average treatment effect" (L98) and also says regressions "provide estimates of conditional treatment effects" (L152); the vault distinguishes conditional and marginal effect measures (Disambiguation Dictionary, Conditional effect measure vs Marginal effect measure). With a constant effect of 2 in the simulations (L48, L110), the two coincide.
- **Overlap vs positivity**: the chapter's "overlap" (L133) is the condition the vault calls positivity; the chapter does not use "positivity".
- **Design-based vs model-based inference**: randomization identifies the effect "through the randomization mechanism itself", while regression adjustment "relies entirely on the plausibility of its assumptions" (L160).

## Quotes

> "In an RCT, participants are randomly assigned to treatment or control groups. This process ensures that, on average, both groups are statistically equivalent on all covariates, observed and unobserved." (§1. Randomized Controlled Trials: Design and Analysis > Theoretical Foundations (L17))

> "This estimator is unbiased and consistent, provided randomization is successfully implemented and compliance is perfect." (§1. Randomized Controlled Trials: Design and Analysis > Theoretical Foundations (L31))

> "If substantial imbalances exist, especially in small samples, model-based covariate adjustment can improve efficiency but not eliminate bias due to poor randomization." (§1. Randomized Controlled Trials: Design and Analysis > Diagnostics and Integrity (L76))

> "The treatment effect estimated by regression adjustment is unbiased only under strong assumptions: no unmeasured confounding, correct model specification, and sufficient overlap." (§2. Regression Adjustment: A Model-Based Approach to Causal Inference > Causal Interpretation (L152))

Code excerpts (short, verbatim; chunk locators as above):

> `outcome = 5 + 2 * treatment + rnorm(n)` (§1. Randomized Controlled Trials: Design and Analysis > R Implementation > chunk 1 (L48))

> `y <- 5 + 2 * d + 1.5 * x + rnorm(n)` (§2. Regression Adjustment: A Model-Based Approach to Causal Inference > R Implementation > chunk 3 (L110))

## Open Questions

- Would a covariate in the trial simulation show the precision gain the chapter describes (L64, L72)?
- Would a misspecified adjustment model, or a second unmeasured confounder, illustrate the caveats of L127 and L152?
- Which package versions does the code assume? None is stated.

## Personal Notes


<!--
Tier 1 light review, ingest 2026-11-16, claude(claude-opus-5-5): 8 questions -> 8/8 pass, 0 flagged.
Q1 source-grounding: yes. Every claim cites a line of 02-RCT.Rmd; Connections cite existing vault pages by link.
Q2 out-of-source: yes. "Read from the code" statements follow from the printed code (constant effect 2, no covariates in the trial, adjusted model equal to the generating form).
Q3 term-drift: yes. Checked before commit against the Disambiguation Dictionary rows Conditional exchangeability vs No unmeasured confounding and Conditional effect measure vs Marginal effect measure; the chapter's wording is kept and the notes added in ## Common confusions.
Q4 common confusions: yes. Four entries.
Q5 quantitative fidelity: yes. Every design value and line number re-read against the .Rmd; no run output is cited.
Q6 negation and qualification: yes. "provided randomization is successfully implemented and compliance is perfect", "only under strong assumptions" kept; negative assertions carry their search scope.
Q7 causal vs associational: yes. "effect" means the effect built into the simulation.
Q8 cross-page conflict: yes (no conflict with a canonical page found).
-->
