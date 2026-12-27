---
title: "Causal Inference in R — Chapter 11: G-computation"
type: source
tags: [textbook-chapter, afzali, causal-inference-in-r, g-computation, g-formula, parametric-g-formula, time-varying-confounding, dynamic-regime, monte-carlo, R, observational, longitudinal, simulation, code]
created: 2026-11-16
last_updated: 2026-11-16
status: draft
sources: [afzali2026causalinferenceinr]
citation_key: afzali2026causalinferenceinr
study_design: textbook-chapter
paradigm: hybrid
estimand: ATE
url: https://kamran-afzali.github.io/Bookdown_Causality/
source_commit: a17343fa22ca73210e2796a7d3d28a63033e5679
book_chapter: "11"
data_provenance: simulated
licence: unverified
drafted_by: claude(claude-opus-5-5)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://kamran-afzali.github.io/Bookdown_Causality/)

# Causal Inference in R — Chapter 11: G-computation

## TL;DR

Chapter 11 of Kamran Afzali's *Causal Inference in R* presents G-computation: the G-formula for a point treatment under exchangeability and positivity, its longitudinal form for time-varying treatments and confounders, and the parametric G-formula algorithm of model specification, Monte Carlo simulation and effect estimation (§Introduction (L7–31)). Its R code (four executable `{r}` chunks) simulates six time points of hypertension treatment, adherence, systolic blood pressure and incident cardiovascular events for 1000 patients with `set.seed(123)`, fits a linear SBP model, a beta-regression adherence model and a logistic event model, simulates forward under four treatment strategies (never, always, delayed from time 2, and a threshold rule at SBP 140) with 500 Monte Carlo runs each, and reports risk differences and ratios (§Case Study: Hypertension Management Over Time (L33–486)). Every number in the chapter is a simulated illustration; the source holds no run outputs. Despite the file name `11-G_Estimation.Rmd`, the chapter is about G-computation, not g-estimation; and despite the prose, the code never calls the `gfoRmula` package and has no bootstrap, so its "95% CI" values are Monte Carlo spreads around fixed fitted models (see Limitations).

## Background

The chapter is chapter 11 of the 14 chapters of a bookdown book whose R Markdown sources were copied byte-identical from the author's repository at the evidence version recorded in `source_commit` (backlog entry `queue_order: 8`; `docs/adr/0020-rmd-chapter-source-ingest-adaptation.md`). The book key's year, 2026, is the repository's last-push date, not a stated publication date (ADR 0020, decision b). This page cites the `.Rmd` file only; the rendered website is not the evidence version. The file is named `11-G_Estimation.Rmd`, but its title is "G-Computation for Causal Inference" (L1) and the words "g-estimation" and "G-estimation" do not occur in it.

The motivating case (§Introduction (L5)) is a clinician weighing a statin for a hypertensive patient over the next decade (a framing example, not the simulation). The chapter presents G-computation as modelling the outcome process, in contrast to "propensity score methods that focus on modeling treatment assignment" (L7), and lists its strengths: time-varying treatments that depend on earlier outcomes, mediation, conditional and marginal effects, and dynamic regimes (L11).

Two attributions are the chapter's own and were not checked for this page: it says G-computation was "[d]eveloped by Jamie Robins in the 1980s" (L7), and that its theoretical foundation "rests on the potential outcomes framework and Pearl's do-calculus" (L13). The file has no reference list (searched L1–522 for a "References" heading and "et al": none; the only four-digit year is the "1980s" at L7).

**Paradigm note.** The chapter grounds the method in both "the potential outcomes framework and Pearl's do-calculus" (L13) and uses potential-outcome notation $`Y^{a}`$ (L13–15); it draws no DAG and uses no do-operator in any formula. `paradigm: hybrid` is assigned on the L13 sentence; `Robins`, on the chapter's attribution at L7, is the alternative an audit may weigh (mantra gate logged).

**Estimand note.** The chapter defines the causal effect as $`\mathbb{E}[Y^{1} - Y^{0}]`$ (L13) and $`\mathbb{E}[Y^{1}] - \mathbb{E}[Y^{0}]`$ (L17), and the case study contrasts the five-year risk under sustained and dynamic treatment strategies, as risk differences and risk ratios (L35, L396). `estimand: ATE` is assigned on L13 and L17; the regime contrasts of the case study are described below in the chapter's terms (mantra gate logged).

## Methods

### The method as the chapter states it (prose, L13–31)

- **Point-treatment G-formula** (L13–17): with treatment $`A`$, outcome $`Y`$ and baseline confounders $`L`$, under exchangeability $`Y^{a} \perp A \mid L`$ and positivity $`P(A = a \mid L = l) > 0`$, $`\mathbb{E}[Y^{a}] = \sum_{l} \mathbb{E}[Y \mid A = a, L = l] \cdot P(L = l)`$ (L15); the effect is the difference of these standardised means (L17).
- **Longitudinal G-formula** (L19–23): for treatments $`A_0, \ldots, A_K`$, confounders $`L_0, \ldots, L_K`$ measured before each treatment and outcome $`Y`$ at $`K+1`$, $`\mathbb{E}[Y^{\bar{a}}] = \sum_{\bar{l}} \mathbb{E}[Y \mid \bar{A} = \bar{a}, \bar{L} = \bar{l}] \prod_{k=0}^{K} P(L_k = l_k \mid \bar{A}_{k-1} = \bar{a}_{k-1}, \bar{L}_{k-1} = \bar{l}_{k-1})`$ (L21). Exact summation is "computationally infeasible in practice", so it is approximated "through parametric modeling and Monte Carlo simulation" (L23).
- **Parametric G-formula algorithm** (L25–31): (1) model specification, a model for $`\mathbb{E}[Y \mid \bar{A}, \bar{L}]`$ and one for each $`P(L_k \mid \bar{A}_{k-1}, \bar{L}_{k-1})`$ (L27); (2) Monte Carlo simulation forward from the observed $`L_0`$, assigning each regime's treatment and drawing confounders from the fitted models (L29); (3) estimation by averaging predicted outcomes over individuals under each regime, with confidence intervals that "require bootstrap resampling, where we repeat the entire procedure on bootstrap samples" (L31).
- The chapter says the models "need not be correct in all details" but must capture the relationships "accurately enough to provide unbiased effect estimates" (L27; similarly L495).

### The code, chunk by chunk

The chapter has four R code fences, all executable `{r}` chunks (L42, L233, L339, L406), none labelled. No package version is stated anywhere in the file. Chunk 1 calls `install.packages()` for any of five packages that `require()` does not find (L43–47); nothing on this page was obtained by running the code (ADR 0020, decision a). The only seed is `set.seed(123)` in chunk 1; every later chunk depends on objects created earlier (`hypertension_data`, `models`, `results`, `effect_summary`).

**Chunk 1: simulated longitudinal data and the fitted models** (§Case Study: Hypertension Management Over Time > chunk 1 (L42–223)). Installs if missing and loads `data.table`, `ggplot2`, `dplyr`, `betareg` and `survival` (L43–53) and sets `set.seed(123)` (L55). `simulate_hypertension_data <- function(n = 1000, time_points = 6)` (L58), called with the same values (L149). The design values (simulated illustration, seed 123):

- Baseline (L61–67): `age = rnorm(n, 55, 8)`, `diabetes = rbinom(n, 1, 0.3)`, `smoking = rbinom(n, 1, 0.25)`, `baseline_sbp = rnorm(n, 145, 15)`, none truncated.
- Starting state per patient (L74–76): `sbp` equal to `baseline_sbp`, `treatment <- 0`, `adherence <- 1`; so every patient is untreated at time 0.
- Each time point `t` in `0:(time_points - 1)` (L95) first records the current `sbp`, `treatment` and `adherence` (L97–99), then, if no event has occurred, draws an event with `event_prob <- plogis(-8 + 0.04 * sbp + 0.05 * baseline$age[i] +` `0.8 * baseline$diabetes[i] + 0.6 * baseline$smoking[i] -` `0.5 * treatment * adherence)` (L103–106). `cvd_event` is 1 only in the row of the event (L114); later rows of the same patient stay in the data with `cvd_event` 0 and the simulation of their treatment and SBP continues.
- Updates for the next time point (L118–134), commented "based on previous blood pressure and risk factors" (L119): `treatment_prob <- plogis(-2 + 0.03 * sbp + 0.5 * baseline$diabetes[i] +` `0.3 * baseline$smoking[i])` and `treatment <- rbinom(1, 1, treatment_prob)` (L120–122), drawn afresh at each step; `adherence_mean <- plogis(1 - 0.5 * treatment + 0.01 * (sbp - 120))` and `adherence <- pmin(0.99, pmax(0.01, rnorm(1, adherence_mean, 0.15)))` (L125–127); `treatment_effect <- -12 * treatment * adherence` and `sbp <- 0.7 * sbp + 0.3 * baseline$baseline_sbp[i] +` `treatment_effect + rnorm(1, 0, 5)`, then `sbp <- pmax(90, pmin(200, sbp))` (L130–133).
- Read from the code: in a given row, `treatment` was chosen from the previous row's SBP, and that row's SBP already includes the effect of that row's treatment and adherence; treatment lowers SBP by 12 times adherence before noise, lowers the event logit by 0.5 times adherence, and lowers the mean of adherence through the `- 0.5 * treatment` term.
- Lags (L152–160): grouped by `id`, `sbp_lag = lag(sbp, default = first(sbp))`, `treatment_lag = lag(treatment, default = 0)`, `adherence_lag = lag(adherence, default = 1)`.
- Summaries (L163–178): counts, baseline `summary()`, and per time point the incident events `sum(cvd_event)` and the cumulative incidence `mean(!is.na(event_time) & event_time <= time)`.
- `fit_confounder_models` (L182–215):
  - SBP: `sbp_model <- lm(sbp ~ sbp_lag + treatment + treatment_lag +` `adherence + adherence_lag + diabetes + smoking + age + time,` on rows with `data$time > 0` (L185–187).
  - Adherence: `adherence_model <- betareg(adherence ~ treatment + sbp_lag + diabetes + time,` on rows with `time > 0` and adherence strictly between 0 and 1 (L192–194).
  - Event: `outcome_model <- glm(cvd_event ~ sbp + treatment + adherence +` `age + diabetes + smoking + time,` with `family = binomial()`, on `data = data` (L199–202), that is, on every row, including the rows after a patient's event.
  - Diagnostics printed: the SBP model's R-squared, the adherence model's pseudo R-squared and the event model's AIC (L205–207); the function also returns `sbp_sigma = sigma(sbp_model)` (L213).
- Read from the code: the SBP model omits `baseline_sbp`, which the generating update uses (L131), and neither the SBP nor the event model has the `treatment * adherence` product that the generating expressions use (L105, L130).
- `models <- fit_confounder_models(hypertension_data)` (L217); the `treatment` coefficient rows of the SBP and event models are printed (L219–222). The source holds none of these values.

**Chunk 2: Monte Carlo simulation under four strategies** (§Case Study: Hypertension Management Over Time > Fitting the G-Formula Model > chunk 2 (L233–335)).

- `simulate_counterfactual_mc <- function(data, models, treatment_strategy,` `n_simulations = 500, verbose = TRUE)` (L234–235). Each run starts from the observed time-0 rows (L237, L247), sets time-0 treatment by the strategy (L248) and starts everyone event-free (L249–250); no event is simulated at time 0.
- For `t in 1:5` (L252): lags from the previous time (L256–260); treatment from the strategy (L263); adherence as the beta-regression prediction plus `rnorm(nrow(new_data), 0, 0.1)`, clipped to 0.01–0.99 (L266–268); SBP as the linear-model prediction plus `rnorm(nrow(new_data), 0, models$sbp_sigma)`, clipped to 90–200 (L271–273); an event drawn from the logistic model's predicted probability (L276–277), counted only for those still event-free (L280–281).
- Per run, the share with an event by each time and by time 5 (L287–292); returned are the means over runs, their SDs (named `risk_trajectory_se` and `cumulative_incidence_se`) and every run's cumulative incidence (L295–301).
- Strategies (L305–313): `never_treat` (all 0), `always_treat` (all 1), `delayed_treat` (`ifelse(time >= 2, 1, 0)`), and `threshold_strategy` (0 at time 0, then `ifelse(data$sbp > 140, 1, 0)`). Read from the code: when the strategy is called at L263, `new_data` is still a copy of the previous time's rows (L256), so the threshold applies to the previous time's SBP.
- Each strategy is run with `n_simulations = 500` (L319–331), printing its "Cumulative incidence at 5 years" and "SE". Read from the code: the models are fitted once (L217) and never refitted or resampled inside `simulate_counterfactual_mc`, so the 500 runs vary only the simulated draws.

**Chunk 3: effect measures** (§Case Study: Hypertension Management Over Time > Fitting the G-Formula Model > chunk 3 (L339–390)). `calculate_effect` (L342–355), commented "calculate risk difference and ratio with bootstrap CI" (L341), pairs the runs of two strategies: `risk_diff <- ref_samples - comp_samples` and `risk_ratio <- ref_samples / comp_samples` (L346–347), summarised by their means and `quantile(..., c(0.025, 0.975))` (L350–353). Three comparisons are printed (L358–388): `never_treat` against `always_treat`, `never_treat` against `threshold_strategy`, and `always_treat` against `threshold_strategy`; `delayed_treat` is simulated but not compared. With the never-treat strategy as reference, a positive difference means fewer events under the comparator. No values in the source.

**Chunk 4: plots and the "best" strategy** (§Case Study: Hypertension Management Over Time > Interpreting Results and Model Diagnostics > chunk 4 (L406–486)).

- `p1` (L408–436): mean cumulative incidence over time 0–5 per strategy, with ribbons at the mean plus or minus `1.96 * results[[strategy]]$risk_trajectory_se` (L412–415), subtitled "Mean ± 95% CI from 500 Monte Carlo simulations" (L427).
- `p2` (L439–457): bars of the three risk differences with the quantile intervals as error bars, a red dashed line at zero and labels formatted `"%.1f%%"`, titled "Treatment Effects: Absolute Risk Reduction".
- `p3` (L460–475): the three risk ratios with intervals and a dashed line at 1.
- `best_strategy` (L479): the strategy with the smallest mean cumulative incidence, printed with the 2.5% and 97.5% quantiles of its runs as a "95% CI" (L480–484).

## Identification

The chapter names (§Introduction (L15)):

- **Exchangeability**, "also known as unconfoundedness or no unmeasured confounding": $`Y^{a} \perp A \mid L`$ for all $`a`$.
- **Positivity**: $`P(A = a \mid L = l) > 0`$ for all relevant $`a`$ and $`l`$.

These are stated for the point-treatment case; for the longitudinal formula (L21) the chapter describes time-dependent confounding (L19) but states no time-varying version of the two assumptions. The chapter does not name consistency (as an assumption), SUTVA or interference in this file (searched L1–522 for "consistency", whose only hit is "[e]nsuring consistency across models" at L503, "SUTVA" and "interference"). It calls no unmeasured confounding "[t]he fundamental assumption" that "cannot be empirically verified" (L499).

In the simulation, treatment depends on the previous SBP, diabetes and smoking only (L120–122), and SBP feeds back from treatment and adherence (L130–131), so SBP is the time-varying confounder the chapter describes (L38); all of these are in the data the models see.

## Results

The `.Rmd` holds no outputs, and no number on this page comes from running the code. The chapter's prose states no numerical or directional result for its case study: its interpretation section (L396–400) describes what the estimates are ("risk under each treatment regime", risk differences "quantifying absolute risk reduction from intensive treatment", and risk ratios, L396) and how to check the models, without reporting any value. Against the design (simulated illustration, seed 123), treatment lowers SBP and the event logit, both scaled by adherence (L105, L130). No clinical conclusion follows (ADR 0020, decision f).

## Figures

No figure is extracted: the source is an `.Rmd` file with no rendered outputs (ADR 0020, decision d; precedent: the prose-only `## Figures` of [src-li-2024-sta640-ch01-introduction](src-li-2024-sta640-ch01-introduction.md)). The chunks would produce:

- Chunks 1–3: console text only (summaries, model diagnostics, coefficient rows and the effect printout).
- Chunk 4 (L406–486): `p1`, cumulative incidence over time 0–5 by strategy with shaded bands; `p2`, a bar chart of the three risk differences with error bars and a dashed zero line; `p3`, the three risk ratios with error bars and a dashed line at 1; then a console line naming the "Best performing strategy".

## Limitations

The chapter's own limitations (§Practical Considerations and Limitations (L495–511)), paraphrased:

- Model specification is "the most critical challenge"; unlike propensity-score methods, G-computation needs accurate outcome and covariate models, though "models need not be perfectly specified" (L495).
- Longitudinal G-computation needs "at least several hundred subjects with complete follow-up" as "a rough guideline" (L497).
- No unmeasured confounding cannot be verified; sensitivity analyses are recommended (L499).
- Bootstrap inference is computationally heavy, "hours rather than minutes" for complex analyses (L501).
- Covariate and outcome models can be mutually incompatible, which may bias the estimates "even if individual models appear well-specified" (L503).
- Extensions named: doubly robust estimation with inverse probability weighting (L505), machine-learning G-computation (L507), TMLE (L509) and mediation (L511).

Recorded from the file itself (source-internal points, as printed):

- **No `gfoRmula` in the code.** The prose says the `gfoRmula` package provides the implementation (L228) and that the case study "demonstrates practical implementation using the `gfoRmula` package" (L517); no chunk loads or calls it, and the G-formula is hand-coded (chunks 2–3).
- **No bootstrap.** The prose requires bootstrap resampling for confidence intervals (L31) and says the intervals "reflect bootstrap uncertainty" (L400), and chunk 3's comment says "bootstrap CI" (L341); the code fits the models once (L217) and its intervals are quantiles or SDs over Monte Carlo runs with those fixed models (L297–299, L351–353, L412–415, L483–484), so they do not include the sampling variability of the fitted models.
- **No natural-course check.** The prose recommends comparing simulated and observed covariate distributions "under the natural course" (L398–400); no strategy reproduces the observed treatment process, and no chunk makes that comparison.
- **Event model risk set.** The event model is fitted on every row (L199–202), including rows after a patient's first event, which carry `cvd_event` 0 (L114).
- **Model forms against the generating process.** The SBP model omits `baseline_sbp` (L131, L185–186); neither the SBP nor the event model includes the `treatment * adherence` product (L105, L130); the simulated adherence noise has SD 0.1 (L267) where the data were generated with 0.15 (L127).
- **Time 0.** The simulation starts event-free at time 0 (L250) and draws no time-0 events, while the generated data can have events at time 0 (L95–106).
- **Strategies against the stated goal.** The goal is "sustained intensive blood pressure control versus standard control" (L35); the code compares binary never, always, delayed and threshold strategies (L305–313), and `delayed_treat` enters no comparison (L358–362).
- **Timing wording.** L38 says blood pressure "at time $`t`$ affects treatment decisions at time $`t`$"; in the code's rows, treatment at a time is chosen from the previous time's SBP (L119–122).
- **File name.** `11-G_Estimation.Rmd` holds a chapter on G-computation; g-estimation is not discussed.
- **Packages.** `survival` is installed and loaded (L47, L53) but none of its functions is called (searched for `Surv`, `coxph` and `survfit`: no call). No package version is stated.
- **Real-data check** (decision f): a search of the file for `lalonde`, `nhefs`, `url(`, `download`, `read.`, `read_`, `load(`, `fread` and `readRDS` found no hit, and the only `data(` is `simulate_hypertension_data(` (L149); all data come from chunk 1's seeded draws.

## Connections

- [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md): a source page on standardization and the parametric g-formula, the subject of this chapter.
- [ipw-vs-g-formula-vs-g-estimation](../comparisons/ipw-vs-g-formula-vs-g-estimation.md): the vault's comparison page that separates the g-formula from g-estimation, the distinction this chapter's file name blurs.
- [g-methods](../methods/g-methods.md): the vault's g-methods page.
- [src-afzali-2026-causal-inference-in-r-ch10-targeted-maximum-likelihood-estimation](src-afzali-2026-causal-inference-in-r-ch10-targeted-maximum-likelihood-estimation.md): chapter 10 of the same book; this chapter names TMLE as "a more efficient alternative to standard G-computation" (L509).
- [src-afzali-2026-causal-inference-in-r-ch03-propensity-scores-weighting-doubly-robust](src-afzali-2026-causal-inference-in-r-ch03-propensity-scores-weighting-doubly-robust.md): chapter 3 of the same book covers the propensity-score methods this chapter contrasts with (L7, L495) and the doubly robust idea it names as an extension (L505).
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes): the chapter's exchangeability $`Y^{a} \perp A \mid L`$ (L15).
- [positivity](../assumptions/positivity.md) (assumes): the chapter's positivity (L15).

## Common confusions

- **G-computation vs g-estimation**: the file name says "G_Estimation", but the chapter is about the G-formula and its parametric, simulation-based computation (L1, L7–31); g-estimation does not appear in it.
- **Monte Carlo spread vs confidence interval**: the code's "SE" and "95% CI" come from repeated simulation with fixed fitted models (chunks 2–4), not from the bootstrap the prose prescribes (L31, L400).
- **Incident event vs absorbing state**: the data record an event only in its own row (L114), and the event model is fitted on all rows (L199–202), while the Monte Carlo step tracks `event_occurred` as absorbing (L281).
- **Static vs dynamic regimes**: never, always and delayed treatment are fixed in advance; the threshold rule depends on simulated SBP (L305–313), the kind of regime the chapter calls dynamic (L491).
- **Time-varying confounder vs mediator**: in the simulation SBP is affected by treatment (L130–131) and affects later treatment (L120); the chapter describes this feedback (L19, L38) and notes that a mediation analysis could separate an effect through blood pressure (L511).
- **Exchangeability vs unconfoundedness**: the chapter treats them as names for the same condition (L15).

## Quotes

> "Unlike propensity score methods that focus on modeling treatment assignment, G-computation directly models the outcome process, enabling estimation of effects in complex longitudinal settings with time-varying treatments and confounders." (§Introduction (L7))

> "While exact calculation requires summing over all possible covariate histories (computationally infeasible in practice), we can approximate this expectation through parametric modeling and Monte Carlo simulation." (§Introduction (L23))

> "Confidence intervals accounting for both sampling variability and model estimation uncertainty require bootstrap resampling, where we repeat the entire procedure on bootstrap samples of the original data to quantify estimation uncertainty." (§Introduction (L31))

> "When covariate models and outcome models make incompatible assumptions about the data-generating process, G-formula estimates may be biased even if individual models appear well-specified." (§Practical Considerations and Limitations (L503))

Code excerpts (short, verbatim; chunk locators as above):

> `sbp <- 0.7 * sbp + 0.3 * baseline$baseline_sbp[i] +` (§Case Study: Hypertension Management Over Time > chunk 1 (L131))

> `new_data$treatment <- treatment_strategy(new_data, t)` (§Case Study: Hypertension Management Over Time > Fitting the G-Formula Model > chunk 2 (L263))

> `risk_diff <- ref_samples - comp_samples` (§Case Study: Hypertension Management Over Time > Fitting the G-Formula Model > chunk 3 (L346))

## Open Questions

- Was a `gfoRmula` implementation intended (L228, L517), and would its bootstrap intervals replace the Monte Carlo spreads the code reports?
- Should the event model be fitted only on the rows at risk, given the "incident event" design (L114, L199–202)?
- What does the generating model imply for the never-treat and always-treat five-year risks, against which the simulated estimates could be judged? The code does not compute it.
- Which package versions does the code assume? None is stated.

## Personal Notes


<!--
Tier 1 light review, ingest 2026-11-16, claude(claude-opus-5-5): 8 questions -> 8/8 pass, 0 flagged.
Q1 source-grounding: yes. Every claim cites a line of 11-G_Estimation.Rmd; Connections cite existing vault pages by link.
Q2 out-of-source: yes. Statements marked "read from the code" follow from the printed code (fitted once, no refit or resample; event model on all rows; model forms against the generating expressions); no outside knowledge of gfoRmula or betareg is used.
Q3 term-drift: yes. Exchangeability and positivity map to the vault pages of those names; G-computation is kept distinct from g-estimation despite the file name.
Q4 common confusions: yes. Six entries in ## Common confusions.
Q5 quantitative fidelity: yes. Every design value and line number re-read against the .Rmd; the chapter states no numerical result and none is cited.
Q6 negation and qualification: yes. "need not be correct in all details", "rough guideline", "may be biased" kept; negative assertions carry their search scope.
Q7 causal vs associational: yes. "effect" means the effect built into the simulation; no clinical conclusion is drawn.
Q8 cross-page conflict: yes (no conflict with a canonical page found). The chapter's attributions to Robins (L7) and to Pearl's do-calculus (L13) are reported as the chapter's statements, unchecked.
-->
