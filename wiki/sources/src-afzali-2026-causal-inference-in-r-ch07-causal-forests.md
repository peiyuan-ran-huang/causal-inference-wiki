---
title: "Causal Inference in R — Chapter 7: Causal forests"
type: source
tags: [textbook-chapter, afzali, causal-inference-in-r, causal-forest, CATE, ATE, heterogeneity, honesty, random-forest, R, machine-learning, RCT, simulation, code, precision-medicine]
created: 2026-11-16
last_updated: 2026-11-28
status: cross-verified
audit_scope: facts-only
audited_on: 2026-11-27
audited_by: CI-wiki-audit-v0.25
cross_model_verified_by: codex(gpt-6.2-sol)
cross_model_verified_on: 2026-11-28
sources: [afzali2026causalinferenceinr]
citation_key: afzali2026causalinferenceinr
study_design: textbook-chapter
paradigm: Rubin
estimand: CATE
url: https://kamran-afzali.github.io/Bookdown_Causality/
source_commit: a17343fa22ca73210e2796a7d3d28a63033e5679
book_chapter: "07"
data_provenance: simulated
licence: unverified
drafted_by: claude(claude-opus-5-5)
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-11-28 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://kamran-afzali.github.io/Bookdown_Causality/)

# Causal Inference in R — Chapter 7: Causal forests

## TL;DR

Chapter 7 of Kamran Afzali's *Causal Inference in R* presents causal forests as an estimator of the conditional average treatment effect function $`\tau(x)`$ (§Introduction (L23)): trees split to maximise treatment-effect heterogeneity, honest sample splitting separates structure from estimation, forest weights give a locally weighted difference in means, and asymptotic normality supports confidence intervals (§Introduction (L17–35)). Its R code (seven fences, six executable `{r}` chunks and one plain `r` fence) simulates a randomised trial of a new diabetes medication with `set.seed(789)` and `n <- 2000`, fits `causal_forest()` from the `grf` package, and then runs variable importance, prediction plots, a quartile-based targeting rule and partial dependence curves (§Precision Medicine Case Study: Personalized Diabetes Treatment (L37–326)); an average-effect and calibration test is written in its one plain `r` fence, which does not execute (L167–189). Every number in the case study is a simulated illustration (the HbA1c figures in the opening scenario, L5, are a hypothetical framing, and the reference list's numbers are bibliographic); the source holds no run outputs.

## Background

The chapter is chapter 7 of a bookdown book whose R Markdown sources were copied byte-identical from the author's repository at the evidence version recorded in `source_commit` (backlog entry `queue_order: 8`; `docs/adr/0020-rmd-chapter-source-ingest-adaptation.md`). The book key's year, 2026, is the repository's last-push date, not a stated publication date (ADR 0020, decision b). This page cites the `.Rmd` file only; the rendered website is not the evidence version.

The motivating problem (§Introduction (L5–15)) is treatment-effect heterogeneity: a hypothetical scenario in which "[c]linical trials show an average improvement of 0.8 percentage points in HbA1c levels", while some patients "might experience dramatic improvements exceeding 2 percentage points, while others show minimal response" (L5; a framing example, not the simulation). The chapter contrasts this with "[t]raditional regression models", which it says assume a common effect, need the modifying characteristics guessed in advance, and assume smooth variation (L11). It names "three key innovations" of causal forests (L13): automatic discovery of effect patterns, nonparametric flexibility, and honest inference with valid confidence intervals.

The chapter ends with its own reference list (§References (L374–380), five items): Wager and Athey (2018), Athey, Tibshirani and Wager (2019), Chernozhukov et al. (2018), Künzel et al. (2019), and the `grf` package (Tibshirani et al., 2020, printed as "*R package version*, 1."). These are the chapter's citations; none was checked for this page, none is added to `sources:`, and the prose attributes no method to a named author.

**Paradigm note.** The chapter works "[u]nder the potential outcomes framework" with $`Y_i(0)`$, $`Y_i(1)`$, the individual effect $`\tau_i = Y_i(1) - Y_i(0)`$, unconfoundedness, overlap and SUTVA (L21–25). No DAG or structural-equation notation appears. `paradigm: Rubin` is assigned on that framing; `hybrid` is the alternative an audit may weigh (mantra gate logged; the chapter itself names no paradigm).

## Methods

### The method as the chapter states it (prose, L17–35)

- **Setting** (L19): $`n`$ patients with characteristics $`X_i`$ ("age, BMI, medical history"), treatment $`W_i`$ ("new drug vs. standard care") and outcome $`Y_i`$ ("change in HbA1c levels").
- **Estimand** (L23): $`\tau(x) = \mathbb{E}[Y_i(1) - Y_i(0) | X_i = x]`$, "the expected treatment benefit for patients with characteristics $`x`$".
- **Splitting criterion** (L27): for a candidate split of $`S`$ into $`S_L`$ and $`S_R`$, $`\Delta(S, S_L, S_R) = |S_L| \cdot (\hat{\tau}(S_L) - \hat{\tau}(S))^2 + |S_R| \cdot (\hat{\tau}(S_R) - \hat{\tau}(S))^2`$, which prefers child nodes whose effects are "substantially different from the parent node", "maximizing treatment effect heterogeneity rather than outcome predictability" (L27).
- **Honesty** (L29): one subsample chooses the splits, "a completely separate subsample" estimates the effects within each leaf.
- **Forest weights** (L31): $`\alpha_i(x) = \frac{1}{B} \sum_{b=1}^{B} \frac{\mathbf{1}(X_i \in L_b(x))}{|L_b(x)|}`$, with $`B`$ trees, $`L_b(x)`$ the leaf of tree $`b`$ containing $`x`$ and $`|L_b(x)|`$ its number of training patients.
- **Estimator** (L33): $`\hat{\tau}(x) = \sum_{i=1}^{n} \alpha_i(x) \cdot W_i \cdot Y_i - \sum_{i=1}^{n} \alpha_i(x) \cdot (1-W_i) \cdot Y_i`$, described as "a locally-weighted difference in means between treated and control patients". Read from the printed formulas (no prose statement): by the L31 definition each tree's term sums to one over the training patients, so the weights sum to one over all $`n`$ patients, and the printed expression does not renormalise them within the treated and the control groups. Recorded as printed (see Open Questions).
- **Inference** (L35): $`\text{Var}(\hat{\tau}(x)) = \sigma^2(x) \cdot V(x)`$, with $`\sigma^2(x)`$ the conditional variance of outcomes and $`V(x)`$ called "the effective sample size $`V(x)`$ accounting for forest weighting"; asymptotic normality gives "honest confidence intervals".

### The code, chunk by chunk

The chapter has seven R code fences, none labelled. Chunks 1–3 and 5–7 are executable `{r}` chunks; chunk 4 is a plain `r` fence (L167), which ADR 0020 decision (e) distinguishes from executable chunks and counts all the same. No package version is pinned in the code; the only version string in the file is the reference list's truncated `grf` entry, "*R package version*, 1." (L380). Chunk 1 calls `install.packages()` when a package is missing; nothing on this page was obtained by running the code (ADR 0020, decision a). The only seed is `set.seed(789)` in chunk 1; every later chunk depends on objects created earlier (`X`, `Y`, `W`, `data`, `true_tau`, `cf`, `tau_hat`, `tau_se`).

**Chunk 1: simulated trial data** (§Precision Medicine Case Study: Personalized Diabetes Treatment > Data Generation and Setup > chunk 1 (L44–103)). Installs if missing and loads `grf`, `ggplot2`, `dplyr` and `reshape2` (L46–54), sets `set.seed(789)` (L57) and `n <- 2000` (L60). The design values (simulated illustration, seed 789):

- Continuous covariates (L63–65), each clipped with `pmax`/`pmin` (out-of-range draws set to the bound): `age` from `rnorm(n, 60, 12)` to 25–85; `bmi` from `rnorm(n, 30, 6)` to 20–50; `baseline_hba1c` from `rnorm(n, 8.5, 1.2)` to 6.0–12.0.
- Comorbidities (L68–70), each an independent `rbinom` draw with the stated probability: `hypertension` 0.6, `cvd` 0.3, `kidney_disease` 0.25 (the comments call these prevalences).
- Covariate matrix (L73–74): `X <- cbind(age, bmi, baseline_hba1c, hypertension, cvd, kidney_disease)`, six named columns.
- Treatment (L76–77): `W <- rbinom(n, 1, 0.5)`, commented "Randomized treatment assignment"; it depends on no covariate.
- Effect function (L81–82): `true_tau <- -0.5 - 0.02 * (age - 60) - 0.3 * (baseline_hba1c - 8.5)`, then `true_tau <- pmax(-2.5, pmin(0, true_tau))`, commented "Constrain to realistic range". The effect therefore depends on age and baseline HbA1c only, equals -0.5 at age 60 and baseline HbA1c 8.5, and is bounded between -2.5 and 0, so the conditional effect is never positive (individual differences can be, through the noise added to `Y1`).
- Potential outcomes (L85–91): `Y0 <- -0.3 + 0.01 * age + 0.02 * bmi + 0.1 * baseline_hba1c +` `0.2 * hypertension + 0.15 * cvd + 0.25 * kidney_disease + rnorm(n, 0, 0.8)`; `Y1 <- Y0 + true_tau + rnorm(n, 0, 0.3)`; `Y <- W * Y1 + (1 - W) * Y0`. Read from the code: the individual effect, `Y1` minus `Y0`, is `true_tau` plus mean-zero noise, so `true_tau` is the conditional effect given age and baseline HbA1c; BMI and the three comorbidities shift `Y0` but do not modify the effect.
- Output (L94–102): `data <- data.frame(X, W = W, Y = Y, true_tau = true_tau)` and `cat()` lines printing the sample size, group sizes, group mean outcomes and a "Naive ATE estimate" (difference in means). Apart from the total, fixed by `n <- 2000` (L60), the source holds none of these values.
- `reshape2` is loaded but no function from it is called in the file (a search for `melt`, `dcast` and `reshape` found only L49 and L54).

**Chunk 2: fitting the forest** (§Precision Medicine Case Study: Personalized Diabetes Treatment > Fitting the Causal Forest > chunk 2 (L107–129)).

- `cf <- causal_forest(X, Y, W,` with `num.trees = 2000`, `honesty = TRUE`, `honesty.fraction = 0.5` and `ci.group.size = 2` (L109–113). The inline comments read "Sufficient for stable estimates", "Enable honest inference", "Split sample equally" and "Individual confidence intervals"; the chunk's opening comment calls these "optimal hyperparameters" (L108), but no tuning step appears in the chunk or the chapter.
- `tau_hat <- predict(cf)$predictions` (L116), with no new data passed; `tau_se <- sqrt(predict(cf, estimate.variance = TRUE)$variance.estimates)` (L117); intervals `tau_hat - 1.96 * tau_se` and `tau_hat + 1.96 * tau_se` (L120–121).
- Output (L123–128): mean and SD of `tau_hat`, mean of `true_tau`, `cor(true_tau, tau_hat)` and the mean interval width. No values in the source.

**Chunk 3: variable importance** (§Precision Medicine Case Study: Personalized Diabetes Treatment > Variable Importance Analysis > chunk 3 (L135–161)). `var_importance <- variable_importance(cf)` (L137), put in a data frame with `colnames(X)` and sorted with `arrange(desc(Importance))` through `%>%` (L138–142); a loop prints the ranking with `sprintf("%d. %s: %.3f\n", ...)` (L145–147); `p_importance` is a horizontal bar chart (`geom_col`, `coord_flip`) titled "Variable Importance for Treatment Effect Heterogeneity" (L150–158), printed at L160.

**Chunk 4: average effect and calibration test** (§Precision Medicine Case Study: Personalized Diabetes Treatment > Statistical Testing for Heterogeneity > chunk 4 (L167–189)). Written as a plain `r` fence, not an executable `{r}` chunk.

- `ate <- average_treatment_effect(cf)` (L169); prints `ate["estimate"]`, `ate["std.err"]` and an interval `ate["estimate"] - 1.96 * ate["std.err"]` to `ate["estimate"] + 1.96 * ate["std.err"]` (L171–174).
- `het_test <- test_calibration(cf)` (L177), commented "Test for significant heterogeneity" (L176); prints `het_test["estimate"]` as "Test statistic" and `het_test["pval"]` as "P-value" (L179–180).
- A branch on `het_test["pval"] < 0.05` (L182) prints either "Significant heterogeneity detected" with "Personalized treatment rules recommended", or "No significant heterogeneity detected" with "One-size-fits-all treatment may be appropriate" (L183–187).
- The prose after it (L191) describes what the test evaluates; it reports no result.

**Chunk 5: prediction and heterogeneity plots** (§Precision Medicine Case Study: Personalized Diabetes Treatment > Visualization and Pattern Discovery > chunk 5 (L195–236)). `plot_data` collects age, baseline HbA1c, BMI, `tau_hat`, `true_tau`, `tau_se` and a treatment factor (L197–205). `p1` (L208–217) plots predicted against true effects with `geom_abline(intercept = 0, slope = 1, ...` dashed, a `geom_smooth(method = "lm", se = TRUE, ...)` line and the correlation in the subtitle. `p2` (L221–233), commented "Create treatment effect heatmap" but drawn with `geom_point(aes(fill = predicted_effect), shape = 21, ...)`, places patients by age and baseline HbA1c, coloured by `scale_fill_gradient2(low = "darkgreen", mid = "white", high = "darkred",` with `midpoint = -0.75` and `labels = function(x) paste0(x, "%")` (L224–227). The chapter gives no basis for the midpoint. Both plots are printed (L219, L235).

**Chunk 6: a targeting rule** (§Precision Medicine Case Study: Personalized Diabetes Treatment > Personalized Treatment Strategy Development > chunk 6 (L242–276)).

- `high_benefit_threshold <- quantile(tau_hat, 0.25)`, commented "Bottom quartile (most negative)" (L244); `high_benefit_patients <- tau_hat <= high_benefit_threshold` (L245). By construction this flags at least a quarter of the sample, and about a quarter when no predictions tie at the threshold; the source prints no realised share (L249-250).
- Mean age, baseline HbA1c and BMI are printed for the flagged and the other patients (L253–264).
- Strategy comparison (L267–275): `control_outcome <- mean(Y[W == 0])`; `treat_all_outcome <- control_outcome + mean(tau_hat)`; `selective_outcome <- control_outcome + mean(tau_hat[high_benefit_patients]) * mean(high_benefit_patients)`; the printed "Selective strategy benefit" is `selective_outcome - control_outcome`. Read from the code: the strategies are scored with `tau_hat`, the forest's predictions for the same patients it was fitted on (chunk 2 passes no new data), with no held-out outcomes, and the chunk computes no uncertainty for them.

**Chunk 7: partial dependence** (§Precision Medicine Case Study: Personalized Diabetes Treatment > Partial Dependence Analysis > chunk 7 (L282–326)). For each value in `age_sequence <- seq(30, 80, by = 5)` (L284) the code sets the `age` column of a copy of `X` to that value and averages `predict(cf, X_modified)$predictions` (L285–289); likewise for `hba1c_sequence <- seq(7, 11, by = 0.5)` with `baseline_hba1c` (L291–296). `p3` (L302–311) and `p4` (L313–322) draw these averages as lines with points and a dashed `geom_hline(yintercept = 0, ...)`, and are printed at L324–325.

## Identification

The chapter names three identifying assumptions (§Introduction (L25)):

- **Unconfoundedness**: $`\{Y_i(0), Y_i(1)\} \perp W_i | X_i`$, treatment "effectively random conditional on observed characteristics"; it "rules out hidden factors that influence both treatment decisions and outcomes".
- **Overlap**: $`0 < \mathbb{P}(W_i = 1 | X_i = x) < 1`$ for all $`x`$, guaranteeing treated and control patients "across the covariate space".
- **SUTVA**: "each patient's potential outcomes depend only on their own treatment, ruling out interference effects".

In the simulation, treatment is assigned by `rbinom(n, 1, 0.5)` regardless of covariates (L77), so unconfoundedness and overlap hold by design; the chapter itself notes that "randomized trial data eliminates this concern by design" for unmeasured confounding (L346). The chapter does not name consistency, positivity or exchangeability in this file (searched L1–380 for "consistency", "positivity" and "exchangeab": no hit); its SUTVA sentence states no interference only and says nothing about versions of treatment.

## Results

The `.Rmd` holds no outputs, and no number on this page comes from running the code. What the chapter states about its simulation (simulated illustration, seed 789, n = 2000, randomised treatment; the clinical framing is illustrative):

- **Recovery**: the forest "achieves excellent performance, with strong correlation between predicted and true treatment effects" (L131); the prediction plot "shows strong agreement between true and predicted effects" (L238).
- **Importance**: "[a]s expected from our simulation design, baseline HbA1c and age emerge as the most important predictors" (L163).
- **Pattern**: younger patients with higher baseline HbA1c have the largest benefits and older patients with better control "show minimal response" (L238); the partial dependence plots show "declining benefits with advancing age" and greater benefit with worse initial control (L328).
- **Effect sizes in prose** (L332–334): "HbA1c reductions exceeding 2 percentage points" for the best candidates (L332), and benefits that "decrease approximately 0.02 percentage points per year of age" (L334), with "[e]ach 1% increase in baseline HbA1c" associated with greater benefit (L334). In the code a more negative `true_tau` is a larger benefit (more negative outcome values mean better control, L40), so the term `- 0.02 * (age - 60)` (L81) makes the benefit grow by 0.02 per year of age wherever the clamp at 0 (L82) does not bind (where the unclamped value would be positive, as for young patients with low baseline HbA1c, `true_tau` is held at 0): the magnitude matches the prose, but the direction is the reverse of L334 and of the code's own comment "Younger patients and those with worse baseline control benefit more" (L80). The direction for baseline HbA1c matches the term `- 0.3 * (baseline_hba1c - 8.5)` (L81). Within the covariate bounds (L63–65) the conditional effect `true_tau` reaches at most a 2.05-point reduction (age 85, baseline HbA1c 12.0), so it exceeds a 2-point reduction only for the oldest patients with the highest baseline HbA1c (age above 82.5 and baseline HbA1c above 11.8), not for the younger patients L332 names; individual simulated differences add noise (L88) and are not bounded this way. No printed estimate stands behind any of them.

The rest of the chapter is prose with no code. It describes building the model into electronic health records (L336) and says the intervals around individual predictions are wider "in regions of the covariate space where fewer patients provide evidence" (L338); no interval is printed. After its limitations it names extensions (L348–354): instrumental-variable versions for observational studies, integration with adaptive experimental designs, equity constraints within causal forest algorithms, and multi-outcome models; the chapter cites no work for any of them. The Conclusion (§Conclusion (L356–370)) restates the case study and says "[s]uccessful implementation requires careful attention to sample size requirements, assumption verification, and validation strategies" (L364).

No clinical conclusion follows from any of this (ADR 0020, decision f).

## Figures

No figure is extracted: the source is an `.Rmd` file with no rendered outputs (ADR 0020, decision d; precedent: the prose-only `## Figures` of [src-li-2024-sta640-ch01-introduction](src-li-2024-sta640-ch01-introduction.md)). The chunks would produce:

- Chunks 1, 2 and 6: console text only (`cat()` summaries).
- Chunk 3 (L135–161): `p_importance`, a horizontal bar chart of variable importance for the six covariates.
- Chunk 4 (L167–189): console text only, and only if run by hand (plain `r` fence).
- Chunk 5 (L195–236): `p1`, predicted against true effects with a dashed identity line and a linear smooth; `p2`, patients by age and baseline HbA1c coloured by predicted effect on a green–white–red scale centred at -0.75, with legend labels suffixed "%".
- Chunk 7 (L282–326): `p3` and `p4`, average predicted effect over the age grid (30 to 80 by 5) and the baseline HbA1c grid (7 to 11 by 0.5), each with a dashed line at zero.

## Limitations

The chapter's own limitations (§Clinical Insights and Limitations (L340–346)), paraphrased:

- Causal forests need large samples, especially with many covariates; datasets "with fewer than several thousand patients may lack sufficient power" (L340).
- Honesty reduces the effective sample size, a tradeoff that "may favor alternative approaches in moderate-sized datasets" (L342).
- The decision rules are less transparent than parametric ones and need post-hoc tools such as partial dependence and variable importance (L342).
- The method assumes heterogeneity "amenable to tree-based discovery" and may miss other patterns (L344).
- Causal forests "cannot overcome violations of the unconfoundedness assumption" in observational data (L346).

Recorded from the file itself (source-internal points, as printed):

- The simulation's `n <- 2000` (L60) is in tension with the chapter's own warning about datasets "with fewer than several thousand patients" (L340); the chapter does not comment on this.
- The printed estimator (L33) does not renormalise the forest weights within treatment arms (see Methods).
- $`V(x)`$ is called "the effective sample size" (L35) while it multiplies $`\sigma^2(x)`$ in a variance; recorded as printed.
- The age term of `true_tau` (L81) gives larger benefits to older patients, the reverse of the comment above it (L80) and of the prose that younger patients benefit more (L163, L238, L278, L328, L332–334, L368); the chapter does not comment on this (see Results).
- Chunk 4, the only chunk that calls `average_treatment_effect()` and `test_calibration()`, is a plain `r` fence (L167), which does not execute (ADR 0020, facts checked); the prose after it (L191) describes what the test evaluates and reports no result.
- Chunk 2's comment calls its settings "optimal hyperparameters" (L108) with no tuning step.
- Chunk 6 selects patients and scores the targeting rule with the same predictions, `tau_hat`, made for the patients the forest was fitted on, with no held-out outcomes (L244–269).
- The prose effect sizes (L332–334) carry no printed estimate; the 0.02 per year restates a data-generating coefficient, and chunk 5's legend appends "%" to effect values (L227).
- `reshape2` is installed and loaded but unused; the code pins no package version (the reference list's `grf` entry prints only "*R package version*, 1.", L380), so the code's behaviour depends on whatever versions the reader has installed.
- Real-data check (decision f): a search of the file for `lalonde`, `nhefs`, `url(`, `download`, `read.`, `read_`, `load(`, `data(`, `fread` and `readRDS` found no hit; all data come from chunk 1's seeded draws.

## Connections

- [src-afzali-2026-causal-inference-in-r-ch14-double-machine-learning](src-afzali-2026-causal-inference-in-r-ch14-double-machine-learning.md): chapter 14 of the same book refers back to "our causal forests discussion" (14-DML.Rmd L19) for the potential outcomes framework; this chapter's reference list includes Chernozhukov et al. (2018), while chapter 14 has none (chapter 14 side per 14-DML.Rmd, not checked against this chapter's source).
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes): the chapter's unconfoundedness assumption (L25).
- [positivity](../assumptions/positivity.md) (assumes): the chapter's overlap assumption (L25).
- [consistency](../assumptions/consistency.md): the chapter's SUTVA (L25) is stated as no interference only, with no statement about versions of treatment.
- [src-li-2024-sta640-ch04-2-machine-learning](src-li-2024-sta640-ch04-2-machine-learning.md): another source page on machine-learning approaches to treatment-effect heterogeneity that names the causal forest and the `grf` package.
- [src-sverdrup-2023-treatment-heterogeneity-right-censored-grf](src-sverdrup-2023-treatment-heterogeneity-right-censored-grf.md): a source page on treatment heterogeneity with right-censored outcomes using `grf`.
- [ate-vs-att-vs-ato](../comparisons/ate-vs-att-vs-ato.md): chunk 4's `average_treatment_effect(cf)` targets an average effect; the chapter's estimand is the CATE function (L23).

## Common confusions

- **CATE function vs individual effect**: the chapter defines $`\tau_i = Y_i(1) - Y_i(0)`$ (L21) and estimates $`\tau(x)`$ (L23); in the code `true_tau` is the conditional effect, while each simulated difference of `Y1` and `Y0` adds `rnorm(n, 0, 0.3)` noise to it (L88).
- **Overlap vs positivity**: the chapter's "overlap assumption" (L25) is the condition the vault calls positivity; the chapter does not use the word "positivity".
- **Unconfoundedness vs conditional exchangeability**: the chapter's term and notation (L25) correspond to the vault's conditional exchangeability page; the chapter does not use "exchangeability".
- **SUTVA vs consistency**: the chapter's SUTVA sentence covers interference only (L25).
- **Random forest vs causal forest splitting**: the chapter contrasts splitting for predictive accuracy with splitting for effect heterogeneity (L17, L27).
- **Partial dependence vs effect modification by design**: chunk 7 averages predictions over the sample with one covariate fixed (L285–296); the data-generating effect varies with age and baseline HbA1c only (L81).

## Quotes

> "While traditional random forests split tree nodes to maximize predictive accuracy, causal forests split nodes to maximize treatment effect heterogeneity." (§Introduction (L17))

> "The algorithm uses one subsample to determine tree structure (which variables to split on and where) and a completely separate subsample to estimate treatment effects within each leaf." (§Introduction (L29))

> "Clinical datasets with fewer than several thousand patients may lack sufficient power for stable treatment effect estimation, especially when investigating numerous patient characteristics simultaneously." (§Clinical Insights and Limitations (L340))

> "The honesty requirement, while theoretically essential for valid inference, reduces effective sample sizes by requiring strict separation between structure learning and effect estimation." (§Clinical Insights and Limitations (L342))

> "Sensitivity to unmeasured confounding remains a fundamental challenge, as causal forests cannot overcome violations of the unconfoundedness assumption." (§Clinical Insights and Limitations (L346))

Code excerpts (short, verbatim; chunk locators as above):

> `true_tau <- -0.5 - 0.02 * (age - 60) - 0.3 * (baseline_hba1c - 8.5)` (§Precision Medicine Case Study: Personalized Diabetes Treatment > Data Generation and Setup > chunk 1 (L81))

> `cf <- causal_forest(X, Y, W,` ... `honesty = TRUE,` ... `honesty.fraction = 0.5,` (§Precision Medicine Case Study: Personalized Diabetes Treatment > Fitting the Causal Forest > chunk 2 (L109–112))

> `selective_outcome <- control_outcome + mean(tau_hat[high_benefit_patients]) * mean(high_benefit_patients)` (§Precision Medicine Case Study: Personalized Diabetes Treatment > Personalized Treatment Strategy Development > chunk 6 (L269))

## Open Questions

- Is the estimator printed at L33, with weights that sum to one over all patients rather than within each arm, the chapter's intended form? The chapter calls it "a locally-weighted difference in means" and does not discuss normalisation.
- Was chunk 4 (L167–189) meant to execute? As a plain `r` fence it produces no average-effect or calibration output; the prose at L191 describes what the test evaluates and reports no result.
- What is $`V(x)`$ (L35) beyond the chapter's phrase "effective sample size"? The chapter gives no formula.
- What would the code print under seed 789 (correlation, importance ranking, test p-value, strategy values)? Answering needs a run of the code, which is outside the source.
- The chapter's reference list (L376–380) is unverified; the route to primary citations for causal forests and honesty runs through it.
- Licence of the author's text and code is unverified (ADR 0020, decision g).

## Personal Notes

<!--
## __ingest_review

Tier 1 light review, 2026-11-16 (ingest, claude(claude-opus-5-5), split mode):

1. Source-grounding: yes. Every claim traces to 07-CSLFRST.Rmd at the evidence version (book key afzali2026causalinferenceinr), except the one quoted phrase "our causal forests discussion", which comes from 14-DML.Rmd L19 of the same book and is located as such; vault-process statements cite ADR 0020 and the backlog entry.
2. Out-of-source: yes. Statements read from the code or the printed formulas (weights sum to one, effect depends on age and baseline HbA1c only, bounds of true_tau, chunk 6 scoring with the fitted patients' own predictions, unused reshape2) are labelled as read from the code or formulas; no outside account of causal forests or the grf package (its defaults, what predict() returns without new data, test_calibration's output) is added.
3. Term-drift: yes. The chapter's "unconfoundedness", "overlap" and "SUTVA" are kept as its terms and mapped to the vault's conditional exchangeability, positivity and consistency pages in Common confusions.
4. Common confusions: yes. Six chapter-specific confusions listed; Disambiguation row citations are not owed on wiki/sources/.
5. Quantitative fidelity: yes. Every design value, hyperparameter, grid and seed is copied from the chunk it is located in; a scratch script checked that each quoted span and each number above ## Personal Notes occurs in the .Rmd (exceptions: 2026 and 0020, vault identifiers; the one chapter 14 phrase, checked in 14-DML.Rmd). No run output is cited.
6. Negation and qualification fidelity: yes. "may lack sufficient power", "approximately", "possibly", "cannot overcome" kept; the negative assertions (no consistency/positivity/exchangeability named, no tuning step, reshape2 unused, no real-data load) carry their search scope.
7. Causal vs associational language: yes. "Effect" is the effect built into the simulation; the chapter's "associates with" (L334) is kept; the prose effect sizes are marked as restating the design, and no clinical conclusion is written.
8. Cross-page conflict: yes (no conflict). No canonical page covers causal forests; the pages linked in Connections are cited for named assumptions or as related sources only.

Mantra gate: paradigm Rubin hedged (hybrid the alternative; chapter names no paradigm), no-downgrade: a paradigm label changes no research question, estimand, assumption or result on this page. Estimand CATE stated by the chapter (L23), clean.
-->
