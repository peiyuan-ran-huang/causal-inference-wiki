---
title: "Causal Inference in R — Chapter 9: Meta-learners for heterogeneous treatment effects"
type: source
tags: [textbook-chapter, afzali, causal-inference-in-r, meta-learner, CATE, heterogeneity, propensity-score, random-forest, R, machine-learning, observational, simulation, code, precision-medicine]
created: 2026-11-16
last_updated: 2026-11-16
status: draft
sources: [afzali2026causalinferenceinr]
citation_key: afzali2026causalinferenceinr
study_design: textbook-chapter
paradigm: Rubin
estimand: CATE
url: https://kamran-afzali.github.io/Bookdown_Causality/
source_commit: a17343fa22ca73210e2796a7d3d28a63033e5679
book_chapter: "09"
data_provenance: simulated
licence: unverified
drafted_by: claude(claude-opus-5-5)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://kamran-afzali.github.io/Bookdown_Causality/)

# Causal Inference in R — Chapter 9: Meta-learners for heterogeneous treatment effects

## TL;DR

Chapter 9 of Kamran Afzali's *Causal Inference in R* presents three meta-learners, the S-, T- and X-learner, as ways to turn a supervised learning algorithm into an estimator of the conditional average treatment effect function $`\tau(x)`$ (§Introduction: The Promise and Peril of Machine Learning for Causal Inference (L7–9); §Theoretical Foundation: From Prediction to Causal Inference (L15)). Its R code, six plain `r` fences of which none is an executable `{r}` chunk, simulates an observational study of a new antihypertensive medication with `set.seed(456)` and `n <- 3000`, implements each learner as a function built on `randomForest`, compares them against the simulated effects, and draws effect profiles over age and baseline systolic blood pressure from the X-learner (§Practical Implementation: Hypertension Treatment Optimization (L47–367)). Every number in the chapter is a simulated illustration; the source holds no run outputs. Two source-internal points matter for a reader: the code builds in larger reductions at older ages while its comment and prose say younger patients benefit more, and the prose description of the X-learner's weights is the reverse of the printed formula and code (see Limitations).

## Background

The chapter is chapter 9 of the 14 chapters of a bookdown book whose R Markdown sources were copied byte-identical from the author's repository at the evidence version recorded in `source_commit` (backlog entry `queue_order: 8`; `docs/adr/0020-rmd-chapter-source-ingest-adaptation.md`). The book key's year, 2026, is the repository's last-push date, not a stated publication date (ADR 0020, decision b). This page cites the `.Rmd` file only; the rendered website is not the evidence version.

The motivating problem (§Introduction: The Promise and Peril of Machine Learning for Causal Inference (L5)) is a cardiologist facing "an average systolic blood pressure reduction of 8 mmHg" that masks individual variation, from "dramatic 20 mmHg reductions" to "minimal response or even adverse effects" (a framing example, not the simulation). The chapter's pitch is that meta-learners "leverage the extensive ecosystem of machine learning algorithms" by restructuring the prediction problem rather than developing new causal methods (L7).

The file has no reference list and cites no author or year for any method (searched L1–393 for "References", "et al", four-digit years from 1900 to 2099, and the names Künzel, Athey and Wager: no hit). This page therefore attributes no learner to a named author.

**Paradigm note.** The chapter states that the framework "operates within the potential outcomes framework" with $`Y_i(0)`$, $`Y_i(1)`$ and $`\tau_i = Y_i(1) - Y_i(0)`$ (L13), and names unconfoundedness, overlap and SUTVA (L17). No DAG or structural-equation notation appears. `paradigm: Rubin` is assigned on that framing; `hybrid` is the alternative an audit may weigh (mantra gate logged; the chapter itself names no paradigm).

## Methods

### The method as the chapter states it (prose, L11–45)

- **Estimand** (L15): $`\tau(x) = \mathbb{E}[Y_i(1) - Y_i(0) | X_i = x]`$, "the expected treatment benefit for individuals with characteristics $`x`$".
- **Identification** (L19): under the three assumptions, $`\tau(x) = \mu_1(x) - \mu_0(x)`$ with $`\mu_w(x) = \mathbb{E}[Y_i | X_i = x, W_i = w]`$, which the chapter says "reduces to the problem of estimating conditional mean functions" (L19).
- **S-learner** (§Theoretical Foundation: From Prediction to Causal Inference > The S-Learner: Simplicity with Hidden Complexity (L23–27)): one model $`\mu(x, w)`$ with treatment as a feature; $`\hat{\tau}(x) = \hat{\mu}(x, 1) - \hat{\mu}(x, 0)`$ (L23). The chapter warns that when effects are small relative to outcome variation the algorithm may favour main effects over treatment-covariate interactions (L25), and says it works best when effects are large relative to noise and the algorithm captures interactions, naming tree-based methods (L27).
- **T-learner** (> The T-Learner: Divide and Conquer (L31–35)): $`\hat{\mu}_0(x)`$ fitted on controls only and $`\hat{\mu}_1(x)`$ on treated only; $`\hat{\tau}(x) = \hat{\mu}_1(x) - \hat{\mu}_0(x)`$ (L31). Suited to treatment that changes the covariate-outcome relationship (L33); weakened by imbalance between groups and by ignoring the other group's observations (L35).
- **X-learner** (> The X-Learner: Sophisticated Synthesis (L39–45)): stage one fits $`\hat{\mu}_0(x)`$ and $`\hat{\mu}_1(x)`$ as in the T-learner (L39); imputed effects are $`\tilde{\tau}_1^{(i)} = Y_i - \hat{\mu}_0(X_i)`$ for treated and $`\tilde{\tau}_0^{(i)} = \hat{\mu}_1(X_i) - Y_i`$ for control individuals (L41); $`\hat{\tau}_0(x)`$ is fitted to the control imputations and $`\hat{\tau}_1(x)`$ to the treated imputations, and combined as $`\hat{\tau}(x) = g(x) \cdot \hat{\tau}_0(x) + (1 - g(x)) \cdot \hat{\tau}_1(x)`$, with $`g(x)`$ "typically" equal to the propensity score $`\hat{e}(x)`$ (L43). The next paragraph (L45) says that as the propensity score approaches 1 the estimate "relies primarily on" $`\hat{\tau}_1(x)`$; read from the printed formula, a weight $`g(x) = \hat{e}(x)`$ near 1 falls on $`\hat{\tau}_0(x)`$ instead. Recorded as printed (see Limitations).

### The code, chunk by chunk

The chapter has six R code fences, none labelled, and all six are plain `r` fences (L51, L110, L152, L195, L255, L311), not executable `{r}` chunks; ADR 0020 decision (e) counts them all the same. None would run when the book is rendered, and no output of any of them is in the file or reported here. No package version is stated anywhere in the file, and no chunk installs packages. Nothing on this page was obtained by running the code (ADR 0020, decision a). The only seed is `set.seed(456)` in chunk 1; every later chunk depends on objects created earlier (`X`, `Y`, `W`, `true_tau`, and the learner functions and their results).

**Chunk 1: simulated observational data** (§Practical Implementation: Hypertension Treatment Optimization > chunk 1 (L51–104)). Loads `randomForest`, `glmnet`, `ggplot2`, `dplyr` and `gridExtra` (L53–57), sets `set.seed(456)` (L59) and `n <- 3000` (L62). The prose before it states that the outcome is the change in systolic blood pressure after three months, "where more negative values indicate better blood pressure control" (L49). The design values (simulated illustration, seed 456):

- Continuous covariates (L65–67), each truncated with `pmax`/`pmin`: `age` from `rnorm(n, 58, 14)` to 30–85; `baseline_sbp` from `rnorm(n, 165, 18)` to 140–200; `bmi` from `rnorm(n, 28.5, 5.2)` to 18–45.
- Comorbidities (L68–70), each an independent `rbinom` draw with the stated probability: `diabetes` 0.35, `ckd` 0.22, `cvd_history` 0.28.
- Covariates (L73): `X <- data.frame(age, baseline_sbp, bmi, diabetes, ckd, cvd_history)`, six named columns.
- Treatment (L75–79), commented "Treatment assignment with slight imbalance (observational study)": `propensity_logits <- -0.2 + 0.01*age + 0.003*baseline_sbp - 0.02*bmi +` `0.3*diabetes + 0.15*ckd + 0.25*cvd_history`; `propensity_scores <- plogis(propensity_logits)`; `W <- rbinom(n, 1, propensity_scores)`. Assignment depends on all six covariates and on nothing outside `X`. `propensity_scores` is not used again in the file.
- Effect (L81–85), commented "Larger benefits for higher baseline BP and younger age" (L82): `true_tau <- -5 - 0.08*(baseline_sbp - 165) - 0.05*(age - 58) +` `rnorm(n, 0, 2)`, then `true_tau <- pmax(-25, pmin(2, true_tau))`. Read from the code: before the noise and the clipping, the effect equals -5 at baseline SBP 165 and age 58 and becomes more negative (a larger reduction, by L49) as baseline SBP rises and as age rises. `true_tau` carries its own `rnorm(n, 0, 2)` term, so it is not a function of the covariates alone, and the upper bound of 2 allows positive values (a rise in blood pressure).
- Potential outcomes (L88–94): `Y0 <- 2 + 0.05*age + 0.03*(baseline_sbp - 165) + 0.2*bmi +` `3*diabetes + 2*ckd + 2.5*cvd_history + rnorm(n, 0, 6)`; `Y1 <- Y0 + true_tau + rnorm(n, 0, 3)`; `Y <- W * Y1 + (1 - W) * Y0`. Read from the code: the individual difference `Y1` minus `Y0` is `true_tau` plus a further mean-zero draw; BMI and the comorbidities shift `Y0` and the propensity but do not enter `true_tau`.
- Output (L96–103): `cat()` lines headed "Clinical Trial Summary:" printing the sample size, group sizes, treatment prevalence, mean age, mean baseline SBP and a "Naive ATE" (difference in group means). The source holds none of these values.

**Chunk 2: the S-learner** (§Practical Implementation: Hypertension Treatment Optimization > Implementing the S-Learner > chunk 2 (L110–144)). `s_learner_rf <- function(X, Y, W, X_test = NULL)`, with `if(is.null(X_test)) X_test <- X` (L112–113).

- `X_with_treatment <- cbind(X, treatment = W)` (L116); `model <- randomForest(X_with_treatment, Y, ntree = 500,` with `mtry = floor(sqrt(ncol(X_with_treatment))))` (L119–120).
- Predictions with the treatment column set to 1 and to 0: `X_test_treated <- cbind(X_test, treatment = 1)`, `X_test_control <- cbind(X_test, treatment = 0)` (L123–124); `tau_hat <- pred_1 - pred_0` (L129). The function returns `tau_hat`, `mu_0`, `mu_1` and `model` (L131–134).
- `s_results <- s_learner_rf(X, Y, W)` (L138), with no test data, so the predictions are for the same patients the model was fitted on. Output (L140–143): mean and SD of `tau_hat` and `cor(true_tau, s_results$tau_hat)`. No values in the source.

**Chunk 3: the T-learner** (§Practical Implementation: Hypertension Treatment Optimization > Implementing the T-Learner > chunk 3 (L152–187)). `t_learner_rf` (L154–178) with the same `X_test` default (L155) splits the data by `W == 0` and `W == 1` (L158–161), fits `model_0 <- randomForest(X_control, Y_control, ntree = 500)` and `model_1 <- randomForest(X_treated, Y_treated, ntree = 500)` (L164–165), predicts both on `X_test` (L168–169) and returns `tau_hat <- pred_1 - pred_0` (L171) with both predictions and models (L173–177). `t_results <- t_learner_rf(X, Y, W)` (L181); output (L183–186) as in chunk 2. No values in the source.

**Chunk 4: the X-learner** (§Practical Implementation: Hypertension Treatment Optimization > Implementing the X-Learner > chunk 4 (L195–247)). `x_learner_rf` (L197–238), same `X_test` default (L198).

- "Stage 1" (L200–207): `model_0` and `model_1` as in chunk 3, `ntree = 500`.
- "Stage 2" (L209–216): `pred_control_for_treated <- predict(model_0, X_treated)` and `tau_1 <- Y_treated - pred_control_for_treated` (L211–212); `pred_treated_for_control <- predict(model_1, X_control)` and `tau_0 <- pred_treated_for_control - Y_control` (L215–216).
- "Stage 3" (L218–220): `tau_model_0 <- randomForest(X_control, tau_0, ntree = 500)` and `tau_model_1 <- randomForest(X_treated, tau_1, ntree = 500)`.
- Propensity (L222–224): `propensity_model <- randomForest(X, as.factor(W), ntree = 500)` and `e_hat <- predict(propensity_model, X_test, type = "prob")[, 2]`, an estimated propensity from a random-forest classifier rather than the simulated `propensity_scores`.
- Combination (L227–230): `tau_hat_0 <- predict(tau_model_0, X_test)`, `tau_hat_1 <- predict(tau_model_1, X_test)`, and `tau_hat <- e_hat * tau_hat_0 + (1 - e_hat) * tau_hat_1`, the L43 formula with $`g(x) = \hat{e}(x)`$. The function returns `tau_hat`, `tau_hat_0`, `tau_hat_1`, `e_hat` and both stages' models (L232–237).
- `x_results <- x_learner_rf(X, Y, W)` (L241); output (L243–246) as in chunk 2. No values in the source.

**Chunk 5: comparison** (§Practical Implementation: Hypertension Treatment Optimization > Comparative Analysis and Model Selection > chunk 5 (L255–303)). `results_df` holds age, baseline SBP, BMI, treatment, `true_effect = true_tau` and the three learners' `tau_hat` (L257–266). For each learner (L269–272): `cor(true_tau, results_df[[m]])`, the MSE `mean((true_tau - results_df[[m]])^2)` and the bias `mean(results_df[[m]] - true_tau)`, collected in `performance_table` with correlation rounded to 3 decimals and MSE and bias to 2 (L274–279) and printed (L281). `p1`, `p2` and `p3` (L284–300) plot each learner's prediction against `true_effect` (points in blue, green and purple) with a red dashed identity line (`geom_abline(slope = 1, intercept = 0, color = "red", linetype = "dashed")`), arranged by `grid.arrange(p1, p2, p3, ncol = 3)` (L302). All metrics are computed on the patients the learners were fitted on.

**Chunk 6: effect profiles from the X-learner** (§Practical Implementation: Hypertension Treatment Optimization > Clinical Pattern Discovery and Interpretation > chunk 6 (L311–367)).

- Grids (L314–315): `age_seq <- seq(35, 80, by = 5)` and `sbp_seq <- seq(145, 190, by = 5)`.
- Age profile (L317–328): `interpretation_data` is `expand.grid(` over `age = age_seq` with `baseline_sbp = 165` and `bmi = 28.5` (each commented "Fix at mean") and `diabetes = 0`, `ckd = 0`, `cvd_history = 0` (each commented "Fix at mode"); `age_predictions <- x_learner_rf(X, Y, W, interpretation_data)` (L327).
- SBP profile (L341–351): the same with `age = 58` ("Fix at mean") and `baseline_sbp = sbp_seq`; `sbp_predictions <- x_learner_rf(X, Y, W, interpretation_data_sbp)` (L350).
- Read from the code: each profile call refits the whole X-learner (L327, L350) with no new seed, so the two profiles come from fits other than chunk 4's `x_results`; and the values fixed "at mean", 165, 28.5 and 58, are the `rnorm` means of chunk 1 (L65–67), not means computed from the simulated data.
- `p_age` (L330–338) and `p_sbp` (L353–361) are line-and-point plots with a dashed `geom_hline(yintercept = 0, ...` and the y-axis label "Predicted SBP Reduction (mmHg)"; both are arranged by `grid.arrange(p_age, p_sbp, ncol = 2)` (L363) and printed again singly (L365–366).

## Identification

The chapter names three identifying assumptions (§Theoretical Foundation: From Prediction to Causal Inference (L17)):

- **Unconfoundedness**: $`\{Y_i(0), Y_i(1)\} \perp W_i | X_i`$, treatment "effectively random conditional on observed covariates"; it "rules out unmeasured confounders that simultaneously influence treatment decisions and outcomes".
- **Overlap**: $`0 < e(x) < 1`$ for all $`x`$ in the support of the covariates, with $`e(x) = \mathbb{P}(W_i = 1 | X_i = x)`$ the propensity score.
- **SUTVA**: "each individual's potential outcomes depend only on their own treatment assignment, ruling out interference effects".

In the simulation, treatment depends only on the six covariates in `X` through `propensity_logits` (L76–79), so unconfoundedness given `X` holds by construction, not by randomisation; the code does not inspect overlap. The chapter does not name consistency, positivity or exchangeability in this file (searched L1–393 for "consistency", "positivity" and "exchangeab": no hit); its SUTVA sentence states no interference only and says nothing about versions of treatment. Unmeasured confounding reappears only as a topic of future work (L391).

## Results

The `.Rmd` holds no outputs, and no number on this page comes from running the code; with every fence a plain `r` fence, none of the code would run in the rendered book either. What the chapter states (simulated illustration, seed 456, n = 3000, covariate-dependent treatment; the clinical framing is illustrative):

- **S-learner**: "achieves reasonable performance" while "the correlation with true treatment effects reveals limitations in capturing the full heterogeneity pattern" (L146).
- **T-learner**: "typically shows improved correlation with true treatment effects compared to the S-learner" (L189).
- **X-learner**: "often achieves the highest correlation with true treatment effects" (L249) and "typically achieves superior performance across multiple metrics, particularly in realistic scenarios with treatment imbalance" (L305); the conclusion repeats this for "realistic scenarios with treatment imbalance and modest effect sizes" (L389).
- **Pattern**: "younger patients and those with higher baseline blood pressure experience greater treatment benefits" (L369), repeated as a "discovery" in the conclusion (L387). The baseline SBP direction matches the design term `- 0.08*(baseline_sbp - 165)`; the age direction is the reverse of the design term `- 0.05*(age - 58)`, which gives older patients the larger built-in reductions (L83; see Limitations).

No printed value stands behind any of these statements, and much of the wording is "typically" or "often". No clinical conclusion follows from any of this (ADR 0020, decision f).

## Figures

No figure is extracted: the source is an `.Rmd` file with no rendered outputs, and all six fences are plain `r` fences that would not run when the book is rendered (ADR 0020, decision d; precedent: the prose-only `## Figures` of [src-li-2024-sta640-ch01-introduction](src-li-2024-sta640-ch01-introduction.md)). Run by hand, the chunks would produce:

- Chunks 1–4: console text only (`cat()` summaries).
- Chunk 5 (L255–303): the printed `performance_table`, and `p1`, `p2` and `p3`, each learner's predicted against true effects with a red dashed identity line, side by side in three columns.
- Chunk 6 (L311–367): `p_age` and `p_sbp`, the X-learner's predicted effect over the age grid (35 to 80 by 5) and the baseline SBP grid (145 to 190 by 5), each with a dashed line at zero, shown side by side and then singly.

## Limitations

The chapter's own cautions (§Implementation Considerations and Best Practices (L373–379); §Conclusion: Democratizing Causal Machine Learning (L389–391)), paraphrased:

- Sample size needs differ by learner; the T-learner is the most sensitive to imbalance (L373).
- Cross-validation should keep model fitting and evaluation separate, given the two-stage nature of effect estimation (L373).
- With few relevant covariates or mainly linear relationships, regularised linear models "may provide superior performance with better interpretability" (L375).
- Validation should target effect-estimation accuracy, not outcome-prediction accuracy, using "held-out randomized trial data or careful simulation studies" where possible (L379).
- The X-learner's gains need "careful implementation and validation" (L389); uncertainty quantification, multiple treatments and unmeasured confounding are named as future developments (L391).

Recorded from the file itself (source-internal points, as printed):

- **Age direction.** The design term `- 0.05*(age - 58)` (L83) makes the built-in effect more negative, a larger reduction by L49, at older ages, while the comment at L82 and the prose at L369 and L387 say younger patients benefit more. The baseline SBP direction agrees across code, comment and prose. Recorded as printed; the chapter does not comment on it.
- **X-learner weights.** The formula (L43) and the code (L230) weight $`\hat{\tau}_0(x)`$ by $`\hat{e}(x)`$; the prose at L45 says that a propensity near 1 makes the estimate rely on $`\hat{\tau}_1(x)`$ and a propensity near 0 on $`\hat{\tau}_0(x)`$, the reverse of what the printed formula gives. Recorded as printed; no outside source is used to adjudicate it.
- **The "truth" is noisy.** `true_tau` includes `rnorm(n, 0, 2)` (L84) and is clipped to -25 to 2 (L85), so the correlations, MSE and bias in chunks 2–5 (L143, L186, L246, L270–272) are computed against a target that is not a function of the covariates.
- **Study label.** The data are commented as an "observational study" (L75) with covariate-dependent assignment, while the console heading reads "Clinical Trial Summary:" (L96).
- **In-sample evaluation.** Each learner defaults to `X_test <- X` (L113, L155, L198), so every comparison in chunk 5 scores predictions for the patients the learners were fitted on, although the chapter itself recommends separating fitting from evaluation (L373) and held-out validation (L379).
- **Refitting in chunk 6.** The profiles refit the X-learner twice with no new seed (L327, L350); the values fixed "at mean" are the `rnorm` means (L65–67), not computed means.
- **Axis label.** The profile plots label the y-axis "Predicted SBP Reduction (mmHg)" (L337, L360) for a quantity on which negative values are the benefit (L49).
- **Plain fences.** All six fences are plain `r` fences, so none of the code would run in the rendered book, and none of the performance statements (L146, L189, L249, L305) has a rendered result behind it in this file.
- **Packages.** `glmnet` and `dplyr` are loaded (L54, L56) but no function from either is called (searched for `glmnet(`, `cv.`, `%>%`, `mutate`, `filter`, `select(`, `arrange(` (two hits, both `grid.arrange`), `summarise`/`summarize`, `group_by`, `left_join`, `bind_rows`, `case_when`, `if_else`, `pull(`, `rename(`, `n()` and `tibble`). No package version is stated.
- **Real-data check** (decision f): a search of the file for `lalonde`, `nhefs`, `url(`, `download`, `read.`, `read_`, `load(`, `data(`, `fread` and `readRDS` found no hit; all data come from chunk 1's seeded draws.

## Connections

- [src-afzali-2026-causal-inference-in-r-ch07-causal-forests](src-afzali-2026-causal-inference-in-r-ch07-causal-forests.md): chapter 7 of the same book targets the same CATE function with a causal forest and names the same three assumptions; this chapter does not refer to it.
- [src-li-2024-sta640-ch04-2-machine-learning](src-li-2024-sta640-ch04-2-machine-learning.md): another source page that presents the S- and T-learners and the T-learner's difficulty when one arm is small; that page's excerpts on meta-learners name the S- and T-learner, not the X-learner.
- [src-feuerriegel-2024-causal-machine-learning-treatment-outcomes](src-feuerriegel-2024-causal-machine-learning-treatment-outcomes.md): as recorded on that page, its Box 3 groups the S- and T-learner as plug-in learners and declines to give rules for choosing among meta-learners; this chapter instead says the X-learner "typically achieves superior performance" (L305). The two statements are recorded side by side, not ranked.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes): the chapter's unconfoundedness assumption (L17).
- [positivity](../assumptions/positivity.md) (assumes): the chapter's overlap assumption (L17).
- [consistency](../assumptions/consistency.md): the chapter's SUTVA (L17) is stated as no interference only, with no statement about versions of treatment.

## Common confusions

- **CATE function vs the simulated `true_tau`**: the chapter's estimand is $`\tau(x)`$ (L15); in the code `true_tau` adds `rnorm(n, 0, 2)` before clipping (L83–85), and `Y1` adds a further draw (L91), so neither the individual differences nor `true_tau` itself equal the conditional effect given the covariates.
- **Imputed effects vs CATE estimates**: the X-learner's $`\tilde{\tau}_1^{(i)}`$ and $`\tilde{\tau}_0^{(i)}`$ (L41; `tau_1`, `tau_0` at L212, L216) are per-observation targets for the stage-three models, not the final estimate.
- **Which arm the propensity weight multiplies**: in the formula and the code the weight $`\hat{e}(x)`$ multiplies $`\hat{\tau}_0(x)`$ (L43, L230); the prose at L45 describes the opposite.
- **S-learner vs T-learner**: one model with treatment as a feature (L23) against one model per arm (L31).
- **Profiles vs averaged partial dependence**: chunk 6 predicts at one covariate profile with the other covariates fixed at stated values (L317–348); chapter 7's chunk 7 averages predictions over the sample instead.
- **Overlap vs positivity**: the chapter's "overlap assumption" (L17) is the condition the vault calls positivity; the chapter does not use the word "positivity".
- **Unconfoundedness vs conditional exchangeability**: the chapter's term and notation (L17) correspond to the vault's conditional exchangeability page; the chapter does not use "exchangeability".
- **SUTVA vs consistency**: the chapter's SUTVA sentence covers interference only (L17).

## Quotes

> "When treatment effects are small relative to the overall outcome variation, machine learning algorithms may focus on predicting the main effects of covariates while paying insufficient attention to treatment-covariate interactions that drive heterogeneous treatment effects." (§Theoretical Foundation: From Prediction to Causal Inference > The S-Learner: Simplicity with Hidden Complexity (L25))

> "When one treatment group contains significantly fewer observations than the other, the corresponding model suffers from reduced sample size and potentially higher variance." (§Theoretical Foundation: From Prediction to Causal Inference > The T-Learner: Divide and Conquer (L35))

> "When the propensity score approaches 1 (treatment is very likely), the estimate relies primarily on" ... (§Theoretical Foundation: From Prediction to Causal Inference > The X-Learner: Sophisticated Synthesis (L45); the sentence continues with $`\hat{\tau}_1(x)`$)

> "Validation strategies should emphasize treatment effect estimation accuracy rather than outcome prediction accuracy." (§Implementation Considerations and Best Practices (L379))

> "Such insights emerge naturally from the data without requiring researchers to prespecify which patient characteristics might modify treatment effects." (§Conclusion: Democratizing Causal Machine Learning (L387))

Code excerpts (short, verbatim; chunk locators as above):

> `true_tau <- -5 - 0.08*(baseline_sbp - 165) - 0.05*(age - 58) +` (§Practical Implementation: Hypertension Treatment Optimization > chunk 1 (L83))

> `tau_1 <- Y_treated - pred_control_for_treated` ... `tau_0 <- pred_treated_for_control - Y_control` (§Practical Implementation: Hypertension Treatment Optimization > Implementing the X-Learner > chunk 4 (L212–216))

> `tau_hat <- e_hat * tau_hat_0 + (1 - e_hat) * tau_hat_1` (§Practical Implementation: Hypertension Treatment Optimization > Implementing the X-Learner > chunk 4 (L230))

## Open Questions

- Which reading of the X-learner weights does the author intend: the formula and code (L43, L230), or the prose at L45?
- Is the age term's sign (L83) intended, given the comment at L82 and the prose at L369 and L387?
- Would the chapter's performance statements (L146, L189, L249, L305) hold on held-out patients, as its own L379 recommends, rather than on the fitting rows?
- Which package versions does the code assume? None is stated.

## Personal Notes


<!--
Tier 1 light review, ingest 2026-11-16, claude(claude-opus-5-5): 8 questions -> 8/8 pass, 0 flagged.
Q1 source-grounding: yes. Every claim cites a line of 09-Meta_learners.Rmd; the Connections and the chapter 7 contrast cite existing vault pages by link.
Q2 out-of-source: yes. Statements marked "read from the code" follow from the printed code; no outside method knowledge is used, and the X-learner weight inconsistency is recorded, not adjudicated.
Q3 term-drift: yes. Overlap, unconfoundedness and SUTVA are mapped to the vault's positivity, conditional exchangeability and consistency pages.
Q4 common confusions: yes. Eight entries in ## Common confusions.
Q5 quantitative fidelity: yes. Every design value and line number re-read against the .Rmd; no run output is cited.
Q6 negation and qualification: yes. "typically", "often", "may" and the chapter's hedges are kept; negative assertions carry their search scope.
Q7 causal vs associational: yes. "effect" means the effect built into the simulation; no clinical conclusion is drawn.
Q8 cross-page conflict: yes (no conflict with a canonical page). The differing statement on choosing meta-learners is on a cross-verified page and is recorded in Connections.
-->
