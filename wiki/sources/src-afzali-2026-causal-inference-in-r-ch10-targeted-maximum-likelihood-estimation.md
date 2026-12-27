---
title: "Causal Inference in R — Chapter 10: Targeted maximum likelihood estimation"
type: source
tags: [textbook-chapter, afzali, causal-inference-in-r, TMLE, ATE, double-robustness, efficient-influence-function, SuperLearner, propensity-score, positivity, R, machine-learning, observational, simulation, code]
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
book_chapter: "10"
data_provenance: simulated
licence: unverified
drafted_by: claude(claude-opus-5-5)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://kamran-afzali.github.io/Bookdown_Causality/)

# Causal Inference in R — Chapter 10: Targeted maximum likelihood estimation

## TL;DR

Chapter 10 of Kamran Afzali's *Causal Inference in R* presents targeted maximum likelihood estimation (TMLE) for the average treatment effect: the effect is written as a functional $`\Psi(P_0)`$ of the data distribution, the efficient influence function is given, and TMLE is described as initial machine-learning fits of the outcome regression and the propensity score, a targeting step along a "clever covariate", and a substitution estimator, with double robustness as its selling point (§Introduction (L9–35)). Its R code (six executable `{r}` chunks) simulates an observational comparison of ACE inhibitors with calcium channel blockers with `set.seed(456)` and `n <- 5000`, fits `tmle()` from the `tmle` package with a five-algorithm SuperLearner library, inspects the nuisance fits and the targeting step, refits with `SL.glm` in place of the library to probe double robustness, and runs subgroup TMLE fits (§Healthcare Application: Comparative Effectiveness of Hypertension Treatments (L37–436)). Every number in the chapter is a simulated illustration; the source holds no run outputs. A reader should know that the code's "Base treatment effect" of -0.4 is not multiplied by the treatment indicator, so it shifts every patient's outcome logit and is not part of the treatment effect (see Methods and Limitations).

## Background

The chapter is chapter 10 of the 14 chapters of a bookdown book whose R Markdown sources were copied byte-identical from the author's repository at the evidence version recorded in `source_commit` (backlog entry `queue_order: 8`; `docs/adr/0020-rmd-chapter-source-ingest-adaptation.md`). The book key's year, 2026, is the repository's last-push date, not a stated publication date (ADR 0020, decision b). This page cites the `.Rmd` file only; the rendered website is not the evidence version. The file name is `10-TLME.Rmd`; the chapter title and text use "Targeted Maximum Likelihood Estimation" and "TMLE" (L1, L9).

The motivating setting (§Introduction (L5–11)) is an electronic-health-record comparison of hypertension medications, with the tension between parametric models "that may be wrong" and nonparametric approaches "that may be inefficient or unstable" (L7). The chapter presents TMLE as resolving this through "double robustness—valid causal estimates when either the treatment assignment model or the outcome model is correctly specified, but not necessarily both" (L9; the source's dash kept).

The file has no reference list and cites no author or year for any method (searched L1–496 for "References", "et al", four-digit years from 1900 to 2099, "Laan", "Robins" and "Rubin": no hit). This page therefore attributes TMLE to no named author.

**Paradigm note.** The chapter writes the target as $`\mathbb{E}[Y^1 - Y^0]`$ (L13), a potential-outcome contrast, and works with the statistical functional $`\Psi(P_0)`$ and its efficient influence function (L15–23). It draws no DAG and gives no structural equations. `paradigm: Rubin` is assigned on the potential-outcome target; `Robins` and `hybrid` are the alternatives an audit may weigh (mantra gate logged; the chapter itself names no paradigm).

## Methods

### The method as the chapter states it (prose, L13–35)

- **Target** (L13–15): the average treatment effect $`\mathbb{E}[Y^1 - Y^0]`$, expressed as $`\Psi(P_0) = \mathbb{E}_{P_0}[\mathbb{E}_{P_0}[Y|A=1,W] - \mathbb{E}_{P_0}[Y|A=0,W]]`$, with $`W`$ patient characteristics, $`A`$ treatment and $`Y`$ outcome; the outcome regression $`\mathbb{E}[Y|A,W]`$ and the propensity score $`\mathbb{E}[A|W]`$ are the nuisance parameters (L15).
- **Efficiency bound** (L17): any regular and asymptotically linear estimator of $`\Psi(P_0)`$ has asymptotic variance bounded below by $`\text{Var}(D^*(O))`$, with $`D^*(O)`$ the efficient influence function.
- **Efficient influence function** (§Introduction > Double Robustness and TMLE (L23)): $`D^*(O) = \frac{A(Y - \bar{Q}(A,W))}{g(A|W)} - \frac{(1-A)(Y - \bar{Q}(A,W))}{1-g(A|W)} + \bar{Q}(1,W) - \bar{Q}(0,W) - \Psi(P_0)`$, with $`\bar{Q}(A,W) = \mathbb{E}[Y|A,W]`$ and $`g(A|W) = \mathbb{P}(A=1|W)`$ (L25).
- **Double robustness** (L25–27): if either $`\bar{Q}`$ or $`g`$ is correctly specified, "the bias terms involving the misspecified function disappear asymptotically" (L25); the weighted residuals correct a wrong outcome model when $`g`$ is right, and the term $`\bar{Q}(1,W) - \bar{Q}(0,W)`$ gives the contrast when $`\bar{Q}`$ is right (L27).
- **Algorithm** (L29–35): initial machine-learning estimates of both nuisance parameters (L31); a targeting step that fits $`\bar{Q}_n^*(\epsilon) = \bar{Q}_n^0 + \epsilon \cdot H(A,W)`$ with $`H(A,W) = \frac{A}{g_n(1|W)} - \frac{1-A}{g_n(0|W)}`$, which "ensures that the score equation for $`\epsilon`$ equals the empirical mean of the efficient influence function" (L33); and the substitution estimate $`\hat{\Psi} = \frac{1}{n}\sum_{i=1}^n[\bar{Q}_n^*(1,W_i) - \bar{Q}_n^*(0,W_i)]`$ (L35). The submodel is printed on the scale of $`\bar{Q}`$ itself, with no link function.

### The code, chunk by chunk

The chapter has six R code fences, all executable `{r}` chunks (L43, L153, L202, L261, L311, L376), none labelled; the bold lines between them (for example "Implementing TMLE with SuperLearner Ensembles", L149) are not headings, so every chunk's locator runs from the section heading. No package version is stated anywhere in the file. Chunk 1 calls `install.packages()` for any of six packages that is missing (L45–50); nothing on this page was obtained by running the code (ADR 0020, decision a). The only seed is `set.seed(456)` in chunk 1; every later chunk depends on objects created earlier (`data`, `SL_library`, `tmle_result`, `ate_tmle`, `g_estimates`).

**Chunk 1: simulated observational data** (§Healthcare Application: Comparative Effectiveness of Hypertension Treatments > chunk 1 (L43–147)). Installs if missing and loads `tmle`, `SuperLearner`, `randomForest`, `glmnet`, `ggplot2` and `dplyr` (L45–57), sets `set.seed(456)` (L60) and `n <- 5000` (L63). The design values (simulated illustration, seed 456):

- Demographics (L66–70): `age` from `rnorm(n, 65, 12)` truncated to 40–85; `sex <- rbinom(n, 1, 0.52)`, commented "52% female"; `race_white`, `race_black` and `race_hispanic` from independent `rbinom` draws with probabilities 0.75, 0.15 and 0.08. Read from the code: the three race indicators are drawn independently, so a simulated patient can have more than one or none.
- Clinical (L73–78): `systolic_bp` from `rnorm(n, 155, 15)` truncated to 140–200; `diastolic_bp` from `rnorm(n, 95, 10)` truncated to 90–120; `diabetes` 0.35, `chronic_kidney_disease` 0.25, `coronary_artery_disease` 0.30 and `heart_failure` 0.15, each an independent `rbinom` draw.
- Utilisation (L81–83): `prior_hospitalizations <- rpois(n, 1.2)`; `specialist_visits <- rpois(n, 2.5)`; `medication_adherence` from `rnorm(n, 0.8, 0.2)` truncated to 0.3–1.0.
- Covariate matrix (L86–94): the 14 variables in a matrix `W`, renamed with `colnames(W)` (for example `chronic_kidney_disease` becomes `ckd`, `coronary_artery_disease` becomes `cad`, `prior_hospitalizations` becomes `prior_hosp` and `medication_adherence` becomes `med_adherence`).
- Treatment (L96–109), with $`A = 1`$ for an ACE inhibitor: `propensity_linear <- -2.5 +` `0.02 * (age - 65) +` `0.3 * sex +` `0.5 * diabetes +` `0.4 * heart_failure +` `-0.3 * (systolic_bp > 170) +` `0.2 * race_black +` `0.15 * (medication_adherence - 0.8) +` `rnorm(n, 0, 0.3)`, the last term commented "Unmeasured physician preferences" (L107); `A <- rbinom(n, 1, plogis(propensity_linear))` (L109). The comment block at L97–98 says ACE inhibitors are "more likely for younger patients" and calcium channel blockers "more likely for older patients"; read from the code, the age coefficient `0.02 * (age - 65)` raises the probability of an ACE inhibitor with age. The noise term enters the treatment expression only; it does not appear in the outcome expression below.
- Baseline outcome logit (L111–123), "Cardiovascular events over 2-year follow-up" (L112): `baseline_risk <- -3.0 +` `0.03 * (age - 65) +` `0.2 * sex +` `0.01 * (systolic_bp - 155) +` `0.01 * (diastolic_bp - 95) +` `0.4 * diabetes +` `0.3 * chronic_kidney_disease +` `0.6 * coronary_artery_disease +` `0.5 * heart_failure +` `0.1 * prior_hospitalizations +` `-0.5 * medication_adherence`. `race_white`, `race_hispanic`, `race_black` and `specialist_visits` do not enter it.
- Treatment term (L125–132): `treatment_effect <- -0.4 +` (commented "Base treatment effect"), `-0.3 * diabetes * A +`, `-0.2 * heart_failure * A +`, `0.15 * (age > 70) * A +`, `-0.1 * (medication_adherence - 0.8) * A`. Read from the code: the -0.4 is not multiplied by `A`, so it is added to the logit of treated and untreated patients alike; on the logit scale the effect of `A` is only the sum of the four interaction terms, which is zero for a patient without diabetes or heart failure, aged 70 or under, with adherence 0.8.
- Outcome (L134): `Y <- rbinom(n, 1, plogis(baseline_risk + treatment_effect))`, a binary cardiovascular event.
- Output (L137–146): `data <- data.frame(W, A = A, Y = Y)` and `cat()` lines (headed "Dataset Summary:") printing the sample size, group sizes and percentages, event rates overall and by group and the "Crude risk difference". The source holds none of these values.

**Chunk 2: TMLE with SuperLearner** (§Healthcare Application: Comparative Effectiveness of Hypertension Treatments > chunk 2 (L153–194)).

- `SL_library <- c("SL.glm",` `"SL.glm.interaction",` `"SL.stepAIC",` `"SL.randomForest",` `"SL.glmnet")` (L156–160).
- `tmle_result <- tmle(Y = data$Y,` with `A = data$A`, `W = data[, 1:14]` (commented "All covariates except treatment and outcome"), `Q.SL.library = SL_library`, `g.SL.library = SL_library` and `family = "binomial"` (L163–168).
- `ate_tmle <- tmle_result$estimates$ATE$psi`; `ate_se <- sqrt(tmle_result$estimates$ATE$var.psi)`; an interval `ate_tmle - 1.96 * ate_se` to `ate_tmle + 1.96 * ate_se`; `ate_pvalue <- 2 * (1 - pnorm(abs(ate_tmle / ate_se)))` (L171–175). The printout labels `100 * ate_tmle` "Risk Difference (%)" (L182).
- Comparisons (L185–193): `crude_diff` (difference in event proportions) and a standardised logistic-regression estimate: `glm_model <- glm(Y ~ A + ., data = data, family = binomial)`, then the mean of predictions with `transform(data, A = 1)` minus that with `transform(data, A = 0)` (L186–188). Read from the code: this model has main terms only, while the generating outcome logit contains interactions of `A` with diabetes, heart failure, age over 70 and adherence (L129–132).
- No values in the source.

**Chunk 3: nuisance diagnostics** (§Healthcare Application: Comparative Effectiveness of Hypertension Treatments > chunk 3 (L202–253)).

- `Q_estimates <- tmle_result$Qinit$Q`, `g_estimates <- tmle_result$g$g1W`, `Q_treated <- tmle_result$Qinit$Q1W`, `Q_control <- tmle_result$Qinit$Q0W` (L204–209); mean absolute residuals within the treated and the control patients (L212–217).
- "Prediction accuracy" of the propensity model (L220–221): `predicted_treatment <- rbinom(length(g_estimates), 1, g_estimates)` and `mean(predicted_treatment == data$A)`, a comparison with a random draw from the fitted propensities, not with a thresholded classification.
- Mean and range of `g_estimates` (L225–226); shares below 0.05 and above 0.95 (L229–234), commented as a check for "positivity violations" (L228).
- `p1` (L237–252): histograms of `g_estimates` by treatment group (`bins = 30`, `position = "identity"`), subtitled "Overlap assessment for positivity assumption".

**Chunk 4: the targeting step** (§Healthcare Application: Comparative Effectiveness of Hypertension Treatments > chunk 4 (L261–303)).

- `initial_Q <- tmle_result$Qinit$Q[1]`, `targeted_Q <- tmle_result$Qstar[1]`, `epsilon <- tmle_result$epsilon` (L263–265); printed: `epsilon[1]` and the means of `initial_Q`, `targeted_Q` and their absolute difference (L268–271). Read from the code: the `[1]` index selects a single element, so these "Mean" lines, and `adjustment_data` and `p2` below, are built from one value each rather than from every patient's prediction.
- Clever covariate (L274–276): `H_1 <- data$A / g_estimates`, `H_0 <- (1 - data$A) / (1 - g_estimates)`, `clever_covariate <- H_1 - H_0`, the $`H(A,W)`$ of L33; its mean, SD and range are printed (L279–281).
- `p2` (L284–302): `adjustment = targeted_Q - initial_Q` against `initial` coloured by treatment, with a dashed line at zero, titled "TMLE Targeting Adjustment".

**Chunk 5: misspecification check** (§Healthcare Application: Comparative Effectiveness of Hypertension Treatments > chunk 5 (L311–368)).

- Three refits (L314–335), each with `W = data[, 1:14]` and `family = "binomial"`: `tmle_misspec_Q` with `Q.SL.library = "SL.glm"` (commented "Misspecified outcome model") and `g.SL.library = SL_library` (commented "Correct propensity model"); `tmle_misspec_g` with the roles reversed; `tmle_misspec_both` with `"SL.glm"` for both.
- `results_comparison` collects the four `psi` values and the square roots of the four `var.psi` values (L338–348); the intervals here are `results_comparison$ATE - 2.5 * results_comparison$SE` to `results_comparison$ATE + 2.5 * results_comparison$SE` (L350–351), not the 1.96 used in chunks 2 and 6.
- `p3` (L355–367): the four estimates with error bars and a red dashed line at `ate_tmle`, subtitled "Double robustness protects against single model failures".
- Read from the code: no chunk computes the true risk difference implied by the generating model, so the check compares the four estimates with each other and with the full-library estimate, not with the truth.

**Chunk 6: subgroup TMLE** (§Healthcare Application: Comparative Effectiveness of Hypertension Treatments > chunk 6 (L376–434)).

- Subgroups (L381–391): `data$diabetes == 1`, `data$heart_failure == 1`, `data$age > 70`, and "High Risk" `(data$cad == 1 | data$heart_failure == 1 | data$diabetes == 1)`.
- For each subgroup with `sum(subgroup_idx) > 100` (L404, commented "Ensure adequate sample size"), a `tmle()` fit with the full library on the subgroup rows and `W = subgroup_data[, 1:14]` (L405–412); `psi`, its SE and a two-sided p-value are appended with `rbind` (L414–424). Read from the code: `W` still contains the variable that defines the subgroup, which is constant within it.
- Percent risk differences and 1.96-SE intervals are rounded to 2 decimals and printed with the p-values (L429–433). No values in the source.

## Identification

The chapter gives no formal list of identifying assumptions. In prose it names "the untestable assumption of no unmeasured confounding" (§Limitations and Practical Implementation (L442)) and the positivity assumption, "that patients with similar characteristics have positive probability of receiving either treatment" (L446; also L228, L245, L255). The identifying formula is implicit in writing $`\mathbb{E}[Y^1 - Y^0]`$ (L13) as the functional $`\Psi(P_0)`$ of the observed-data distribution (L15), without a stated assumption that links them. The chapter does not name consistency, SUTVA, interference, exchangeability or unconfoundedness in this file (searched L1–496 for "consistency", "SUTVA", "interference", "exchangeab" and "unconfound": no hit).

In the simulation, treatment depends on the covariates in `W` and on the noise term `rnorm(n, 0, 0.3)` (L99–107); that term does not enter `baseline_risk` or `treatment_effect` (L113–132). Positivity is examined only through the estimated propensities (chunk 3).

## Results

The `.Rmd` holds no outputs, and no number on this page comes from running the code. What the chapter states (simulated illustration, seed 456, n = 5000, covariate-dependent treatment; the clinical framing is illustrative):

- **Overall effect** (L374): "ACE inhibitors reduce cardiovascular events by approximately 2-3 percentage points compared to calcium channel blockers", which the chapter translates to "roughly 1 out of every 40 patients", and says "aligns with clinical expectations based on biological mechanisms and prior research" (no research is cited). No printed estimate stands behind the range.
- **Robustness** (L370): with either model fitted by SuperLearner, estimates "remain stable and close to the fully-specified result"; with both misspecified, "bias can emerge". No printed estimate; the code compares against the full-library estimate, not a known truth (chunk 5).
- **Subgroups** (L436): patients with diabetes and heart failure "show larger benefits" and elderly patients "show smaller benefits". The directions match the design's interaction terms on the logit scale, `-0.3 * diabetes * A`, `-0.2 * heart_failure * A` and `0.15 * (age > 70) * A` (L129–131); the chapter's explanations ("additional cardioprotective mechanisms", "competing risks or reduced physiological responsiveness") are framing for a simulation and are not tested.

No clinical conclusion follows from any of this (ADR 0020, decision f).

## Figures

No figure is extracted: the source is an `.Rmd` file with no rendered outputs (ADR 0020, decision d; precedent: the prose-only `## Figures` of [src-li-2024-sta640-ch01-introduction](src-li-2024-sta640-ch01-introduction.md)). The chunks would produce:

- Chunks 1, 2 and 6: console text only (`cat()` summaries and the printed subgroup table).
- Chunk 3 (L202–253): `p1`, overlaid histograms of the estimated propensity score for the CCB and ACE inhibitor groups.
- Chunk 4 (L261–303): `p2`, targeting adjustment against initial prediction, coloured by treatment, with a dashed line at zero.
- Chunk 5 (L311–368): `p3`, the four TMLE estimates ("Full SuperLearner", "Misspec Outcome", "Misspec Propensity", "Both Misspec") with 2.5-SE error bars and a dashed line at the full-library estimate.

## Limitations

The chapter's own limitations (§Limitations and Practical Implementation (L442–488)), paraphrased:

- No unmeasured confounding is untestable; sensitivity analyses "remain essential" (L442).
- Machine-learning nuisance fits can be unstable in finite samples; SuperLearner weights "can vary substantially" across resamples, especially in smaller datasets (L444).
- Near-deterministic assignment makes the clever covariate extreme, "leading to unstable estimates and inflated standard errors"; truncation helps at a bias-variance cost (L446).
- Computation: with "10-fold cross-validation" and "five candidate algorithms", "a single TMLE analysis requires fitting 100 models (10 CV folds × 5 algorithms × 2 nuisance parameters)" (L452); memory grows with sample size and algorithm complexity (L454).
- The chapter says "[t]he honesty principle underlying TMLE's theoretical guarantees requires sample splitting" and that TMLE "may be most appropriate for large healthcare databases" (L456); "[h]ealthcare datasets with fewer than several thousand observations may not provide sufficient power" (L474).
- Covariate selection still matters: instrumental variables "can worsen performance by increasing variance without reducing bias" (L476).
- EHR data bring missingness, timing and dimensionality problems (L466–470).
- Alternatives named (L448): augmented inverse probability weighting, double machine learning and Bayesian approaches.

Recorded from the file itself (source-internal points, as printed):

- **The "Base treatment effect" is not a treatment effect.** The -0.4 in `treatment_effect` (L128) is not multiplied by `A`, so it shifts every patient's outcome logit; only the four `* A` terms (L129–132) make up the effect of treatment.
- **Age and treatment choice.** The comments say ACE inhibitors are "more likely for younger patients" (L97) and calcium channel blockers "more likely for older patients" (L98), while `0.02 * (age - 65)` (L100) raises the probability of an ACE inhibitor with age.
- **Interval multipliers.** Chunks 2 and 6 use 1.96 standard errors (L173–174, L430–431); chunk 5 uses 2.5 (L350–351).
- **Targeting summaries from one element.** `initial_Q` and `targeted_Q` take `[1]` (L263–264), so chunk 4's means and `p2` describe a single value.
- **Propensity "accuracy" is random.** It compares treatment with a fresh `rbinom` draw from the fitted propensities (L220–221), so it changes with the random state.
- **No truth in the robustness check.** Chunk 5 labels SuperLearner fits "Correct" (L318, L325) without a check, and compares estimates with the full-library estimate rather than with the generating model's risk difference, which no chunk computes.
- **Main-terms comparison model.** The logistic regression in chunk 2 (L186) has no interactions with `A`, while the generating logit does (L129–132).
- **Splitting.** The code passes no sample-splitting option to `tmle()`, and the file does not show where the splitting that L456 calls a requirement takes place.
- **Subgroup fits keep the defining covariate** in `W` (L409), where it is constant.
- **Prose numbers without output.** The "2-3 percentage points" and "1 out of every 40" (L374) have no printed estimate behind them.
- **Packages.** `randomForest` and `glmnet` are loaded (L54–55) and named only through the SuperLearner wrappers `SL.randomForest` and `SL.glmnet` (L159–160); `dplyr` is loaded (L57) with no call to it (searched for `%>%`, `mutate`, `filter(`, `select(`, `arrange(`, `summari` and `group_by`: no hit). No package version is stated, so whether the object components the code reads (for example `Qinit$Q1W`, L208) exist cannot be checked from the file.
- **Real-data check** (decision f): a search of the file for `lalonde`, `nhefs`, `url(`, `download`, `read.`, `read_`, `load(`, `data(`, `fread` and `readRDS` found no hit; all data come from chunk 1's seeded draws.

## Connections

- [src-afzali-2026-causal-inference-in-r-ch14-double-machine-learning](src-afzali-2026-causal-inference-in-r-ch14-double-machine-learning.md): chapter 14 of the same book; this chapter says double machine learning methods "achieve similar robustness through different sample splitting strategies" (L448).
- [ip-weighting](../methods/ip-weighting.md): the chapter contrasts TMLE with "inverse probability weighting or outcome regression alone" (L494) and names augmented inverse probability weighting (L448).
- [src-moccia-2024-machine-learning-causal-inference](src-moccia-2024-machine-learning-causal-inference.md): a tutorial-style review on integrating machine learning into causal effect estimation, tagged TMLE and doubly robust on its page.
- [positivity](../assumptions/positivity.md) (assumes): the chapter's positivity assumption (L446) and its propensity diagnostics (chunk 3).
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes): the chapter's "no unmeasured confounding" (L442); the chapter does not use the term exchangeability.
- [ate-vs-att-vs-ato](../comparisons/ate-vs-att-vs-ato.md): the chapter targets the ATE (L13) and reports it as a risk difference (L182).

## Common confusions

- **The code's "Base treatment effect" vs the effect of treatment**: the -0.4 (L128) applies to everyone; the effect of `A` is in the interaction terms (L129–132).
- **TMLE vs a plain substitution estimate**: chunk 2's standardised logistic regression (L186–188) substitutes predictions without a targeting step; TMLE first updates the outcome model along $`H(A,W)`$ (L33) and then substitutes (L35).
- **Clever covariate as covariate and as weight**: $`H(A,W)`$ (L33; code L274–276) enters the targeting fit as a covariate, while L446 speaks of "the clever covariate weights", which become extreme as propensities approach 0 or 1.
- **Double robustness vs efficiency**: the chapter states consistency when either nuisance model is correct (L9, L25) and, separately, optimal efficiency "when our models are approximately correct" (L11) and "when identifying assumptions hold" (L494).
- **Overall ATE vs subgroup estimates**: chunk 6 refits TMLE within subgroups (L407–412); the chapter's comment calls these "conditional effects for specific patient populations" (L378).
- **Positivity vs overlap**: the chapter uses "positivity" (L446) and describes the histogram as an "Overlap assessment for positivity assumption" (L245).

## Quotes

> "Unlike conventional approaches that require choosing between parametric efficiency and nonparametric robustness, TMLE provides double robustness" (§Introduction (L9))

> "TMLE accomplishes this through targeted bias correction that specifically optimizes the parts of our models most relevant for the causal parameter of interest, rather than attempting to model every aspect of the data generating process with equal precision." (§Introduction (L11))

> "When propensity scores approach 0 or 1, the clever covariate weights become extreme, leading to unstable estimates and inflated standard errors." (§Limitations and Practical Implementation (L446))

> "Including variables that predict treatment assignment or outcomes without being confounders improves efficiency, while including instrumental variables can worsen performance by increasing variance without reducing bias." (§Limitations and Practical Implementation (L476))

Code excerpts (short, verbatim; chunk locators as above):

> `treatment_effect <- -0.4 +` ... `-0.3 * diabetes * A +` (§Healthcare Application: Comparative Effectiveness of Hypertension Treatments > chunk 1 (L128–129))

> `tmle_result <- tmle(Y = data$Y,` ... `Q.SL.library = SL_library,` ... `g.SL.library = SL_library,` (§Healthcare Application: Comparative Effectiveness of Hypertension Treatments > chunk 2 (L163–167))

> `clever_covariate <- H_1 - H_0` (§Healthcare Application: Comparative Effectiveness of Hypertension Treatments > chunk 4 (L276))

## Open Questions

- Is the -0.4 at L128 meant to be multiplied by `A`, as its comment "Base treatment effect" suggests?
- Is the age term in the treatment model (L100) meant to have the sign its comments (L97–98) describe?
- What is the true risk difference implied by the generating model, against which chunk 5's estimates could be judged? The code does not compute it.
- Which `tmle` and `SuperLearner` versions does the code assume? None is stated.

## Personal Notes


<!--
Tier 1 light review, ingest 2026-11-16, claude(claude-opus-5-5): 8 questions -> 8/8 pass, 0 flagged.
Q1 source-grounding: yes. Every claim cites a line of 10-TLME.Rmd; Connections cite existing vault pages by link.
Q2 out-of-source: yes. Statements marked "read from the code" follow from the printed code (the -0.4 outside the treatment terms, the [1] index, the 2.5 multiplier); no outside knowledge of the tmle or SuperLearner packages is used, and TMLE is attributed to no author.
Q3 term-drift: yes. "No unmeasured confounding" is mapped to conditional exchangeability and positivity to the vault page of that name, with the chapter's own words kept.
Q4 common confusions: yes. Six entries in ## Common confusions.
Q5 quantitative fidelity: yes. Every design value and line number re-read against the .Rmd; the prose numbers at L374 and L452 are quoted as author statements; no run output is cited.
Q6 negation and qualification: yes. "approximately", "roughly", "may", "can" kept; negative assertions carry their search scope.
Q7 causal vs associational: yes. "effect" means the effect built into the simulation; the subgroup directions are compared with the design terms on the logit scale only; no clinical conclusion is drawn.
Q8 cross-page conflict: yes (no conflict with a canonical page found).
-->
