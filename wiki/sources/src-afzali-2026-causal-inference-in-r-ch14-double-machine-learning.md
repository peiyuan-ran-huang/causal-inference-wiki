---
title: "Causal Inference in R — Chapter 14: Double machine learning"
type: source
tags: [textbook-chapter, afzali, causal-inference-in-r, DML, ATE, R, machine-learning, cross-fitting, orthogonal-score, partially-linear-model, unconfoundedness, overlap, simulation, code]
created: 2026-11-16
last_updated: 2026-11-27
status: cross-verified
audit_scope: facts-only
audited_on: 2026-11-27
audited_by: CI-wiki-audit-v0.25
cross_model_verified_by: codex(GPT-6)
cross_model_verified_on: 2026-11-27
sources: [afzali2026causalinferenceinr]
citation_key: afzali2026causalinferenceinr
study_design: textbook-chapter
paradigm: Rubin
estimand: ATE
url: https://kamran-afzali.github.io/Bookdown_Causality/
source_commit: a17343fa22ca73210e2796a7d3d28a63033e5679
book_chapter: "14"
data_provenance: simulated
licence: unverified
drafted_by: claude(claude-opus-5-5)
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-11-27 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://kamran-afzali.github.io/Bookdown_Causality/)

# Causal Inference in R — Chapter 14: Double machine learning

## TL;DR

Chapter 14 of Kamran Afzali's *Causal Inference in R* presents double machine learning (DML) for the average treatment effect under unconfoundedness with high-dimensional confounders: a partially linear model, an orthogonal score built from an outcome regression and a propensity score, and K-fold cross-fitting (§Introduction > Theoretical Framework: Understanding the Double Machine Learning Approach (L17–41)). Its R code (four chunks) simulates an electronic-health-record-style study of intensive versus standard blood pressure control with `set.seed(2024)` and `n <- 3000`, fits `DoubleMLPLR` from the `DoubleML` package with random-forest learners (`ranger`) and then gradient-boosting learners (`xgboost`) through `mlr3`, and draws overlap, balance and residual-on-residual diagnostics (§Cardiovascular Disease Prevention: A DML Case Study (L43–364)). Every data value and estimate in the chapter's code is a simulated illustration; the source holds no run outputs.

## Background

The chapter is chapter 14 (file `14-DML.Rmd`) of a bookdown book whose R Markdown sources were copied byte-identical from the author's repository at the evidence version recorded in `source_commit` (backlog entry `queue_order: 8`; `docs/adr/0020-rmd-chapter-source-ingest-adaptation.md`). The book key's year, 2026, is the repository's last-push date, not a stated publication date (ADR 0020, decision b). This page cites the `.Rmd` file only; the rendered website is not the evidence version.

The motivating problem (§Introduction (L3–15)) is an observational question with "hundreds of potential confounders" (L5): including all of them risks overfitting, selecting a few risks omitted-variable confounding. The chapter frames DML as the resolution and names "three key innovations" (L11): orthogonal score functions with the Neyman orthogonality property, cross-fitting, and asymptotic normality that supports confidence intervals (L13). The chapter states that "[t]raditional approaches that simply plug machine learning predictions into causal estimators fail" because regularisation and model-selection bias propagate into the effect estimate (L11).

The chapter refers back to "our causal forests discussion" for the potential outcomes framework (L19), which is chapter 7 of the same book. It has no reference list and names no author of the method: a read of L1–413 found no bibliography heading and no cited name, so this page attributes DML to no one.

**Paradigm note.** The chapter sets the method in "the potential outcomes framework" with potential outcomes $`Y_i(0), Y_i(1)`$, the estimand $`\theta_0 = \mathbb{E}[Y_i(1) - Y_i(0)]`$, unconfoundedness and overlap (L19–23). No DAG or structural-equation notation appears. `paradigm: Rubin` is assigned on that framing; `hybrid` is the alternative an audit may weigh (mantra gate logged; the chapter itself names no paradigm).

## Methods

### The method as the chapter states it (prose, L17–41)

- **Setting** (L19): patient $`i`$ with covariates $`X_i \in \mathbb{R}^p`$ ("$`p`$ might be hundreds or thousands"), binary treatment $`W_i \in \{0,1\}`$, continuous outcome $`Y_i`$.
- **Naive alternatives** (L25, L29): a linear outcome model $`\mathbb{E}[Y_i | W_i, X_i] = \alpha + \theta W_i + \beta^\top X_i`$ breaks down in high dimensions; residualising $`Y`$ on $`\hat{g}(X)`$ alone and regressing the residuals on $`W`$ "fails because the bias in $`\hat{g}(X_i)`$ propagates into $`\hat{\theta}`$" (L29).
- **Partially linear regression model** (L27): $`Y_i = \theta_0 W_i + g_0(X_i) + U_i`$, with $`g_0(X_i) = \mathbb{E}[Y_i | X_i]`$ as printed, $`U_i`$ mean-zero, and no functional form assumed for $`g_0(\cdot)`$, a nuisance parameter.
- **Propensity score and orthogonal score** (L31): $`m_0(X_i) = \mathbb{E}[W_i | X_i]`$; $`\psi(W_i, Y_i, X_i; \theta, g, m) = (W_i - m(X_i))(Y_i - g(X_i) - \theta W_i)`$, whose derivative with respect to $`(g, m)`$ at the truth is zero (Neyman orthogonality).
- **Cross-fitting** (L35): random partition into $`K`$ folds, "typically $`K=5`$ or $`K=10`$"; nuisance models $`\hat{g}^{(-k)}, \hat{m}^{(-k)}`$ trained on the other $`K-1`$ folds and used to predict fold $`k`$.
- **Estimator** (L37): $`\hat{\theta}`$ solves $`\frac{1}{n}\sum_i \hat{\psi}_i = 0`$, printed in closed form as $`\hat{\theta} = \frac{\sum_i (W_i - \hat{m}^{(-k)}(X_i))(Y_i - \hat{g}^{(-k)}(X_i))}{\sum_i W_i(W_i - \hat{m}^{(-k)}(X_i))}`$.
- **Inference** (L39): $`\sqrt{n}(\hat{\theta} - \theta_0)`$ is asymptotically normal when the nuisance estimators converge at rate $`o_p(n^{-1/4})`$; the chapter lists random forests, boosted trees, neural networks and penalised regression as satisfying this "when used appropriately".

### The code, chunk by chunk

The chapter has four R code fences, none labelled. No package version is stated anywhere in the file. Chunks 1 and 3 call `install.packages()` when a package is missing; nothing on this page was obtained by running the code (ADR 0020, decision a). The only seed is `set.seed(2024)` in chunk 1; chunks 2–4 depend on the objects chunk 1 creates.

**Chunk 1: simulated data** (§Cardiovascular Disease Prevention: A DML Case Study > chunk 1 (L49–150)). Loads `DoubleML`, `mlr3`, `mlr3learners`, `data.table`, `ggplot2` and `ranger` (L51–63), sets `set.seed(2024)` (L65) and `n <- 3000` (L68). The data-generating design values (simulated illustration, seed 2024):

- Baseline characteristics (L71–76): `age` from `rnorm(n, 65, 10)` clipped to 40–85 with `pmax`/`pmin` (out-of-range draws set to the bound); `bmi` from `rnorm(n, 28, 5)` clipped to 18–45; binary `diabetes`, `smoking`, `kidney_disease` and `prior_cvd` from `rbinom` with logistic (`plogis`) probabilities in age, BMI and earlier conditions (e.g. `plogis(-2.5 + 0.05 * age + 0.4 * diabetes + 0.6 * smoking)` for `prior_cvd`, L76).
- Laboratory values (L79–82), each clipped to its range: `cholesterol` (mean `200 + 20 * diabetes`, SD 35, 120–300), `hdl` (mean `50 - 5 * bmi/28`, SD 12, 20–100), `creatinine` (mean `1.0 + 0.5 * kidney_disease + 0.01 * age`, SD 0.3, 0.5–3.0), `hba1c` (mean `5.5 + 3 * diabetes`, SD 1.2, 4.5–12.0).
- `baseline_sbp` (L85–88): `120 + 15 * (age - 65)/20 + 8 * (bmi - 28)/5 +` terms in diabetes, smoking, kidney disease and prior CVD (10, 5, 12, 8), plus `rnorm(n, 0, 12)`, clipped to 110–180.
- Further covariates (L91–98): `education_years`, `exercise_hours`, `medications_count` (`rpois(n, lambda = 1 + prior_cvd + diabetes + kidney_disease)`), `family_history`, and two interaction features, `age_bmi_interaction <- scale(age * bmi)` and `diabetes_smoking_interaction <- diabetes * smoking`. The data frame `X` (L101–106) lists 17 columns.
- Treatment (L109–116): `propensity_score <- plogis(` a linear index with intercept `-2.5` in age, baseline SBP, prior CVD, diabetes, kidney disease, cholesterol, HDL, smoking, `0.15 * age_bmi_interaction` and `- 0.2 * (medications_count > 3)`; then `W <- rbinom(n, 1, propensity_score)`.
- Treatment effect (L119–123): `true_ate <- -3.5` is the constant term of `individual_effects`, to which the code adds `0.8 * (baseline_sbp - 140)/10 - 0.5 * (age > 70)`, `0.6 * prior_cvd - 0.4 * kidney_disease` and `rnorm(n, 0, 1.5)`. The effect is therefore heterogeneous by construction, and these added terms are not centred, so the sample mean of `individual_effects` need not equal -3.5; that mean is what the code later prints as the true ATE (L148, L184).
- Potential outcomes (L126–135): `Y0 <- 15 + 0.15 * (age - 65) + 0.1 * (bmi - 28) +` linear terms in diabetes, smoking, kidney disease, prior CVD, baseline SBP, cholesterol, HDL and creatinine, plus `rnorm(n, 0, 3.5)`; `Y1 <- Y0 + individual_effects`; `Y <- W * Y1 + (1 - W) * Y0`.
- Read from the code (no prose statement): `hba1c`, `education_years`, `exercise_hours`, `family_history` and `diabetes_smoking_interaction` enter neither `propensity_score` nor `Y0` nor `individual_effects`; `medications_count` and `age_bmi_interaction` enter `propensity_score` only.
- Output: `data_dml <- data.table(Y = Y, W = W, X)` (L138) and `cat()` lines printing group sizes, the mean and range of the propensity score, the naive difference in means, the "True average treatment effect" `round(mean(individual_effects), 3)` and the "Confounding bias" (L140–149). The source holds none of these values.

**Chunk 2: DML fit with random forests** (§Cardiovascular Disease Prevention: A DML Case Study > chunk 2 (L154–186)).

- `obj_dml_data <- DoubleMLData$new(data_dml, y_col = "Y", d_cols = "W")` (L156); the call names no covariate columns.
- Learners (L160–163): `lrn("regr.ranger", num.trees = 500, max.depth = 8,` `min.node.size = 20, mtry = 5)` for `learner_g`, and the same hyperparameters with `"classif.ranger"` for `learner_m`.
- Model (L166–170): `DoubleMLPLR$new(obj_dml_data,` with `ml_g = learner_g`, `ml_m = learner_m`, `n_folds = 5`, `score = "partialling out"`; then `dml_plr$fit()` (L173), commented "Fit the model using cross-fitting".
- Output (L175–185): the estimate `dml_plr$coef`, `dml_plr$se`, an interval built as `round(dml_plr$coef - 1.96 * dml_plr$se, 3)` and `round(dml_plr$coef + 1.96 * dml_plr$se, 3)`, `dml_plr$pval`, the true ATE and the estimation error. No values in the source.

**Chunk 3: learner sensitivity with gradient boosting** (§Cardiovascular Disease Prevention: A DML Case Study > chunk 3 (L192–222)). Installs `xgboost` if missing (L195; no `library()` call). Learners `lrn("regr.xgboost", nrounds = 100, max_depth = 6,` `eta = 0.1, objective = "reg:squarederror")` and the `"classif.xgboost"` counterpart with `objective = "binary:logistic"` (L197–200); the same `DoubleMLPLR` call with `n_folds = 5` and `score = "partialling out"` (L202–206), then `dml_plr_boost$fit()` (L208). It prints both estimates with standard errors and their absolute difference, and labels the result stable when `abs(dml_plr$coef - dml_plr_boost$coef) < 0.5` (L217), a threshold the chapter does not justify.

**Chunk 4: diagnostics and plots** (§Cardiovascular Disease Prevention: A DML Case Study > chunk 4 (L228–364)). The fence is written with a space, ``` {r} ```, and is counted as an R fence. It loads `gridExtra` (L231) and calls `reshape2::melt` (L292), neither of which any chunk installs. A comment states that it assumes chunk 1's and chunk 2's objects exist in the global environment (L233–235).

- Overlap and covariate plots (L238–253): density of `propensity_score` by `factor(W)` (`p1`), and densities of `age` (`p2a`) and `baseline_sbp` (`p2b`) by treatment.
- Balance (L257–300): a hand-written `compute_smd <- function(x, w, treat)` returning the weighted mean difference over a pooled SD `sqrt((var0 + var1)/2)` (L257–271), for seven variables (L274), unweighted and with inverse probability weights `ipw <- with(df, ifelse(W==1, 1/propensity_score, 1/(1-propensity_score)))` (L280) normalised by `ipw <- ipw / mean(ipw)` (L282; the code comments this as stabilising). The weights use the simulation's own `propensity_score` vector, not an estimated one. `p3` is a dodged bar chart of the SMDs with `geom_hline(yintercept = 0.1, linetype = 'dashed', color = 'darkred')` (L299).
- Residual-on-residual plot (L303–333): the code's own warning reads "WARNING: not cross-fit" (L303); `fit_g <- ranger(Y ~ . - W, data = df, num.trees = 500)` (L309) and `fit_m <- glm(W ~ . - Y, data = df, family = binomial)` (L312) are fitted on the full sample, residuals `res_y` and `res_w` are formed (L316–317), and `p4` plots `res_y` against `res_w` with `geom_smooth(method = 'lm', se = TRUE)` (L323), annotated with the chunk-2 estimate as `'DML ATE = '` (L333).
- Heterogeneity visual (L336–342): `p5` plots points at `y = res_y/res_w` but smooths `y = res_y` with loess against `baseline_sbp`, under the axis label "Residualized outcome (Y - g_hat)"; the inline comment calls dividing by `res_w` unstable (L337).
- Estimate comparison (L345–358): naive difference, chunk-2 estimate and `true_ate <- mean(individual_effects)` (L346, which overwrites chunk 1's constant), with error bars only for the DML estimate (`p6`).
- Display (L360–363): under the comment "Arrange and save plots" the chunk calls `grid.arrange(p1, p3, p4, p6, ncol = 2)`; nothing is written to a file, and `p2a`, `p2b` and `p5` are built but not displayed.

## Identification

The chapter names two identifying assumptions (§Introduction > Theoretical Framework: Understanding the Double Machine Learning Approach (L21–23)):

- **Unconfoundedness**: $`\{Y_i(0), Y_i(1)\} \perp W_i | X_i`$, "conditional on observed characteristics, treatment assignment is effectively random" (L21); it "rules out unmeasured confounding" (L21).
- **Overlap**: printed as $`0 < \mathbb{P}(W_i = 1 | X_i = x) < 0`$ for all $`x`$ in the support (L23). The upper bound is printed as 0, which no probability can satisfy; the accompanying sentence ("positive probability of receiving either treatment or control", L23) describes the usual two-sided condition. Recorded as printed.

The chapter does not name consistency, SUTVA or no interference in this file (searched L1–413 for "consistency", "SUTVA", "interference" and "positivity": no hit; the word "consistent" at L33 refers to an estimator). The chapter 7 source page ([src-afzali-2026-causal-inference-in-r-ch07-causal-forests](src-afzali-2026-causal-inference-in-r-ch07-causal-forests.md)) records that chapter 7 names SUTVA; this file does not.

Estimation conditions the chapter adds: the partially linear form with a constant $`\theta_0`$ (L27); the nuisance rate $`o_p(n^{-1/4})`$ (L39); and a product-of-errors condition (L41). The chapter describes double robustness in two ways: an estimator "that remains consistent if either model is correctly specified" (L33), and an estimate that stays approximately unbiased "[e]ven when both the outcome model $`g_0(\cdot)`$ and the propensity score model $`m_0(\cdot)`$ are misspecified ... provided the product of the errors in the two models converges to zero sufficiently fast" (L41). The next sentence of L41 returns to the first reading ("getting either model approximately right suffices for valid inference"), as does L377; the product condition recurs at L407. Both are recorded as the chapter states them.

The § Assumptions and Potential Violations (L379–391) adds a third practical condition: that the learners "can adequately estimate nuisance parameters at sufficient convergence rates" (L389), assessed by the prediction performance of the two nuisance models.

## Results

The `.Rmd` holds no outputs, and no number on this page comes from running the code. What the chapter states about its simulation (simulated illustration, seed 2024, n = 3000; the clinical framing is illustrative):

- **Confounding**: the naive difference in means "differs meaningfully from the true causal effect" (L152).
- **DML estimate**: it "successfully recovers the true average treatment effect within sampling error", and the confidence interval "appropriately covers the true parameter" (L188); the Conclusion repeats that the analysis "successfully recovered the true treatment effect" (L409).
- **Overlap**: "good overlap ... across most of the covariate space", with "minimal overlap at the extremes" (L190).
- **Learner sensitivity**: estimates "remain stable across different machine learning methods" (L224).
- **Effect size**: intensive control "reduces five-year cardiovascular risk by approximately 3.5 percentage points on average compared to standard control" (L369), with a 95% interval "excluding zero" (L371). Three points stand against reading this as more than a statement about the design: the code's constant is `true_ate <- -3.5` (L119), while the quantity it prints and plots as the true ATE is `mean(individual_effects)` (L148, L346), whose value is not in the source; the outcome is described as "a continuous risk score" (L45) and plotted as "change in 5-year risk score" (L357), not in percentage points; and the prose describes outputs with no printed values.

No clinical conclusion follows from any of this (ADR 0020, decision f).

## Figures

No figure is extracted: the source is an `.Rmd` file with no rendered outputs (ADR 0020, decision d; precedent: the prose-only `## Figures` of [src-li-2024-sta640-ch01-introduction](src-li-2024-sta640-ch01-introduction.md)). The chunks would produce:

- Chunks 1–3: console text only (`cat()` summaries).
- Chunk 4 (L228–364): seven `ggplot2` objects, of which four are displayed in one 2-column grid by `grid.arrange(p1, p3, p4, p6, ncol = 2)` (L363): `p1`, propensity-score densities by treatment group; `p3`, unweighted and IPW-weighted standardised mean differences for seven covariates with a dashed reference line at 0.1; `p4`, the full-sample residual-on-residual scatter with a linear smooth and the DML estimate as a text label; `p6`, the naive, DML and true-ATE estimates, with an error bar of plus or minus 1.96 standard errors for the DML estimate only. Built but not displayed: `p2a` (age densities), `p2b` (baseline SBP densities) and `p5` (residualised outcome against baseline SBP with a loess smooth).

The prose discusses the overlap plot (L190) and the residual-on-residual plot (L226) before chunk 4, which builds them.

## Limitations

The chapter's own § Assumptions and Potential Violations (§Cardiovascular Disease Prevention: A DML Case Study > Assumptions and Potential Violations (L379–391)), paraphrased:

- DML gives no protection against unmeasured confounding (L381); researchers should consider potential unmeasured confounders through clinical knowledge and sensitivity analyses, and instrumental-variable or other identification strategies may be needed when unconfoundedness is implausible (L383).
- Under poor overlap the estimates "become unstable and potentially biased" (L385); trimming or restricting to the overlap region can improve reliability at the cost of generalisability, and the target subpopulation must then be communicated (L387).
- The learners may fail to reach the needed convergence rates when samples are small relative to dimension or the functional forms are very complex (L389); sensitivity to hyperparameter choices or instability across learners signals potential violations of the convergence-rate assumption (L391).

Recorded from the file itself (source-internal points, as printed):

- The overlap condition is printed with an upper bound of 0 (L23).
- The constant-effect partially linear model (L27) is fitted to data whose effect is heterogeneous by construction (L119–123); the chapter does not discuss what $`\theta_0`$ represents in that case.
- The chapter's two descriptions of double robustness differ: one model suffices, "correctly specified" (L33), "approximately right" (L41 third sentence) or capturing "the confounding structure adequately" (L377), against a product-of-errors condition with both models misspecified (L41 second sentence, L407); L41 states both in consecutive sentences.
- L226 refers to "this manual calculation" and its "slight difference" from the DML estimate, but no chunk prints a residual-on-residual slope; `p4` shows the residual scatter with a fitted line and its standard-error band and the DML label, but no slope value.
- The effect size in prose is in "percentage points" (L369) while the outcome is a continuous risk score (L45, L357).
- The balance weights in chunk 4 use the true simulated propensity score (L280).
- `gridExtra` and `reshape2` are used without an install guard, `xgboost` without `library()`, and no package version is stated, so the code's behaviour depends on whatever versions the reader has installed.
- Real-data check (decision f): a search of the file for `lalonde`, `nhefs`, `read.`, `url(`, `download`, `load(` and `data(` found no hit; all data come from chunk 1's seeded draws.

## Connections

- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes): the chapter's unconfoundedness assumption (L21).
- [positivity](../assumptions/positivity.md) (assumes): the chapter's overlap assumption (L23), printed with a typographical upper bound.
- [confounding](../concepts/confounding.md): the high-dimensional confounding the method targets (L5–7, L47).
- [ip-weighting](../methods/ip-weighting.md): chunk 4 uses inverse probability weights only as a balance diagnostic (L280–284), not as the estimator.
- [instrumental-variable-estimation](../methods/instrumental-variable-estimation.md): the chapter names a DML extension for local average treatment effects with instruments (L397), described only in prose.
- [mediator](../concepts/mediator.md): the chapter names DML mediation analysis as an extension, with extra assumptions on mediator-outcome confounding (L399).
- [treatment-confounder-feedback](../concepts/treatment-confounder-feedback.md): the chapter's dynamic-treatment-regime extension mentions time-varying confounding where "past outcomes influence future treatment decisions" (L401).
- [ate-vs-att-vs-ato](../comparisons/ate-vs-att-vs-ato.md): the chapter's estimand is the ATE (L21).
- [src-afzali-2026-causal-inference-in-r-ch07-causal-forests](src-afzali-2026-causal-inference-in-r-ch07-causal-forests.md): chapter 7 of the same book (causal forests), referred to at L19 and L395.

## Common confusions

- **Overlap vs positivity**: the chapter's "overlap assumption" (L23) is the condition the vault calls positivity; the chapter does not use the word "positivity".
- **Unconfoundedness vs conditional exchangeability**: the chapter's term and notation (L21) correspond to the vault's conditional exchangeability page; the chapter does not use "exchangeability".
- **Design constant vs true ATE in the code**: `true_ate <- -3.5` (L119) is a design constant; the code's "True ATE" (L184, L349) is the sample mean of the heterogeneous `individual_effects` (L148, L346).
- **Interactive regression model**: the chapter's § Extensions writes it as $`Y_i = g_0(X_i) + X_i^\top \theta_0 W_i + U_i`$ (L395), effects varying linearly in $`X`$; recorded as printed, not compared with any package's model of the same name.
- **Balance weights vs DML estimate**: chunk 4's IPW weights (L280) are a diagnostic with the true propensity score; the DML estimate in chunk 2 uses cross-fitted learner predictions.

## Quotes

> "we can use flexible machine learning methods to remove confounding, but we must do so carefully to preserve the statistical properties needed for valid inference" (§Introduction (L11))

> "This Neyman orthogonality property ensures that even when machine learning models for outcomes and treatment propensities are slightly wrong, the bias in treatment effect estimates remains negligible." (§Introduction (L13))

> "This cross-fitting procedure eliminates the overfitting bias that would arise if we used the same data for both model training and treatment effect estimation." (§Introduction > Theoretical Framework: Understanding the Double Machine Learning Approach (L35))

> "Unmeasured confounding remains the Achilles heel of observational causal inference, and DML provides no protection against bias from hidden confounders that affect both treatment and outcomes." (§Cardiovascular Disease Prevention: A DML Case Study > Assumptions and Potential Violations (L381))

> "Researchers must carefully communicate when estimates apply only to subpopulations where overlap is adequate rather than the entire patient population." (§Cardiovascular Disease Prevention: A DML Case Study > Assumptions and Potential Violations (L387))

Code excerpts (short, verbatim; chunk locators as above):

> `dml_plr <- DoubleMLPLR$new(obj_dml_data,` ... `n_folds = 5,` ... `score = "partialling out")` (§Cardiovascular Disease Prevention: A DML Case Study > chunk 2 (L166–170))

> `# For visualization we'll train nuisance models on the full sample (WARNING: not cross-fit)` (§Cardiovascular Disease Prevention: A DML Case Study > chunk 4 (L303))

## Open Questions

- What does $`\theta_0`$ of the constant-effect partially linear model target when, as in this simulation, the effect varies with baseline SBP, age, prior CVD and kidney disease (L27 vs L119–123)?
- What is the sample value of `mean(individual_effects)` under seed 2024, and how does it compare with the constant -3.5 and the prose's "approximately 3.5 percentage points" (L369)? Answering needs a run of the code, which is outside the source.
- Which "manual calculation" does L226 mean?
- The chapter's own reference list is absent; the route to a primary citation for DML is not given in this chapter.
- Licence of the author's text and code is unverified (ADR 0020, decision g).

## Personal Notes

<!--
## __ingest_review

Tier 1 light review, 2026-11-16 (ingest, claude(claude-opus-5-5), split mode):

1. Source-grounding: yes. Every claim traces to 14-DML.Rmd at the evidence version (book key afzali2026causalinferenceinr); vault-process statements cite ADR 0020 and the backlog entry.
2. Out-of-source: yes. Statements read from the code (variables that enter no model, uncentred effect terms, the 17-column count, fence count) are labelled as read from the code; no outside account of DML or the DoubleML package is added.
3. Term-drift: yes. The chapter's "unconfoundedness" and "overlap" are kept as its terms and mapped to the vault's conditional exchangeability and positivity in Common confusions.
4. Common confusions: yes. Five chapter-specific confusions listed; Disambiguation row citations are not owed on wiki/sources/.
5. Quantitative fidelity: yes. Every design value, hyperparameter and seed is copied from the chunk it is located in; a scratch script checked that each quoted span and each number above ## Personal Notes occurs in the .Rmd (exceptions: 17, a count of listed columns; 2026 and 0020, vault identifiers). No run output is cited.
6. Negation and qualification fidelity: yes. "within sampling error", "approximately", "provided the product of the errors ... sufficiently fast", "when used appropriately" kept; the negative assertions (no reference list, no consistency/SUTVA named) carry their search scope (L1-413).
7. Causal vs associational language: yes. "Effect" is the effect built into the simulation; the author's effect-size statement is marked a simulated illustration with seed 2024, and no clinical conclusion is written.
8. Cross-page conflict: yes (no conflict). No canonical page covers DML; the pages linked in Connections are cited for named assumptions only.

Mantra gate: paradigm Rubin hedged (hybrid the alternative; chapter names no paradigm), no-downgrade: a paradigm label changes no research question, estimand, assumption or result on this page. Estimand ATE stated by the chapter (L21), clean.
-->
