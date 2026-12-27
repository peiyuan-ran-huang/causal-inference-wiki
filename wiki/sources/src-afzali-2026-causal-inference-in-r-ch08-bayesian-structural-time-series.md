---
title: "Causal Inference in R — Chapter 8: Bayesian structural time series"
type: source
tags: [textbook-chapter, afzali, causal-inference-in-r, BSTS, bayesian-structural-time-series, state-space-model, spike-and-slab, counterfactual-forecast, time-series, R, simulation, code]
created: 2026-11-16
last_updated: 2026-11-16
status: draft
sources: [afzali2026causalinferenceinr]
citation_key: afzali2026causalinferenceinr
study_design: textbook-chapter
paradigm: hybrid
url: https://kamran-afzali.github.io/Bookdown_Causality/
source_commit: a17343fa22ca73210e2796a7d3d28a63033e5679
book_chapter: "08"
data_provenance: simulated
licence: unverified
drafted_by: claude(claude-opus-5-5)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://kamran-afzali.github.io/Bookdown_Causality/)

# Causal Inference in R — Chapter 8: Bayesian structural time series

## TL;DR

Chapter 8 of Kamran Afzali's *Causal Inference in R* presents Bayesian structural time series (BSTS) for intervention analysis: a state-space model with trend, seasonal and regression components is fitted to the pre-intervention period, projected forward as a counterfactual, and the effect at each post-intervention time is the observed minus the predicted outcome; spike-and-slab priors select control series (§Introduction (L3–37)). Its R code has two executable `{r}` chunks. The first simulates 60 months of smoking-related admissions with `set.seed(12345)` and a tax effect that builds to about -8, fits `bsts` with a local linear trend, a 12-month seasonal component and five control series, predicts the post-period and plots observed against counterfactual (§R Implementation examples Healthcare > Tobacco Tax Policy (L43–201)). The second simulates 104 weeks of mental-health emergency visits with a teletherapy effect but fits no model (> Teletherapy Program Assessment (L204–250)). Every number in the chapter is a simulated illustration; the source holds no run outputs. The prose reports variable-selection results that no code line prints (see Limitations).

## Background

The chapter is chapter 8 of the 14 chapters of a bookdown book whose R Markdown sources were copied byte-identical from the author's repository at the evidence version recorded in `source_commit` (backlog entry `queue_order: 8`; `docs/adr/0020-rmd-chapter-source-ingest-adaptation.md`). The book key's year, 2026, is the repository's last-push date, not a stated publication date (ADR 0020, decision b). This page cites the `.Rmd` file only; the rendered website is not the evidence version.

The chapter motivates BSTS for "evaluating population-level health interventions, policy changes, and medical treatments" where trials are "infeasible, unethical, or impractical" (§Introduction (L5)), and contrasts it with difference-in-differences, whose parallel-trends condition it says "rarely holds in complex healthcare data" (L5). Its two applications, a state tobacco tax (L45–47) and a state-wide teletherapy programme during COVID-19 (L206), are illustrative.

The file has no reference list and no "Further Reading" section (searched L1–268 for "References": no hit; its headings are at L1, L3, L33, L41, L43, L204, L252 and L260), and the prose attributes no method to a named author.

**Paradigm and estimand note.** The chapter defines the effect as observed minus predicted counterfactual (L27–28) but writes no potential-outcome notation and draws no DAG; its machinery is a Bayesian state-space forecast (L11–16, L35–37). `paradigm: hybrid` is assigned for that reason; `Rubin` is the alternative an audit may weigh, on the counterfactual framing (mantra gate logged; the chapter names no paradigm). No `estimand` is set: the chapter's target is the pointwise effect on the one treated series, $`\text{Effect}_t = y_t - \hat{y}_t^{\text{counterfactual}}`$ (L28), and it names none of the enum values in prose; the code prints the post-period mean of the simulated effect as "True average treatment effect" (L114). `ATT` (the effect on the treated series) is the candidate an audit may weigh; the key is omitted under Convention 2 rather than asserted.

## Methods

### The method as the chapter states it (prose, L9–37)

- **Setting** (§Introduction (L9)): outcome $`y_t`$ for $`t = 1, \dots, T`$, intervention at $`T_0 + 1`$; the goal is the counterfactual $`y_t`$ after $`T_0`$ without the intervention.
- **State-space model** (L11–16): observation equation $`y_t = Z_t^T \alpha_t + \epsilon_t`$, $`\epsilon_t \sim \mathcal{N}(0, \sigma_t^2)`$ (L14); state equation $`\alpha_{t+1} = T_t \alpha_t + R_t \eta_t`$, $`\eta_t \sim \mathcal{N}(0, Q_t)`$ (L16).
- **Decomposition** (L18–25): $`y_t = \mu_t + \gamma_t + \beta^T x_t + \epsilon_t`$ (L19), with a local linear trend $`\mu_{t+1} = \mu_t + \delta_t + u_{\mu, t}`$, $`\delta_{t+1} = \delta_t + u_{\delta, t}`$ (L23), a seasonal component $`\gamma_t`$ (L24), and a regression on control time series $`x_t`$ that the intervention does not affect (L25).
- **Effect** (L27–29): $`\text{Effect}_t = y_t - \hat{y}_t^{\text{counterfactual}}`$ for $`t > T_0`$ (L28); the model "is fit using data only from the pre-intervention period" and projected forward (L29).
- **Control selection** (> Control Variable Selection (L33–37)): spike-and-slab priors $`\beta_j | \pi_j \sim (1 - \pi_j) \cdot \mathcal{N}(0, \tau^2) + \pi_j \cdot \delta_0`$ (L36), with $`\pi_j`$ "the probability of the coefficient being in the "spike"" (L37) and posterior inclusion probabilities estimated by MCMC (L37).

The chapter's equations are written in the file with escaped markdown (for example `$y\_t$`, `$\\alpha\_t$`); they are transcribed here in plain LaTeX.

### The code, chunk by chunk

The chapter has two R code fences, both executable `{r}` chunks (L51, L210), neither labelled. No package version is stated anywhere in the file, and no chunk installs packages. Nothing on this page was obtained by running the code (ADR 0020, decision a). Chunk 1 sets `set.seed(12345)` (L58) and passes `seed = 123` to `bsts` (L134); chunk 2 sets `set.seed(456)` (L212).

**Chunk 1: tobacco tax** (§R Implementation examples Healthcare > Tobacco Tax Policy > chunk 1 (L51–197)). Loads `bsts`, `ggplot2` and `dplyr` (L53–55). The design values (simulated illustration, seed 12345):

- Time (L59–66): `n_months <- 60`, `intervention_month <- 36`, `pre_period <- 1:intervention_month`, `post_period <- (intervention_month + 1):n_months`; monthly dates from 2020-01-01 (L65).
- Seasonality (L69–70): `seasonal_respiratory <- 5 * sin(2 * pi * time_idx / 12 - pi/2)` ("Winter peak") and `seasonal_stress <- 3 * cos(2 * pi * time_idx / 12 + pi/4)` ("Holiday effects").
- Trend (L73): `baseline_trend <- 50 + cumsum(rnorm(n_months, mean = 0.1, sd = 0.5))`.
- Controls (L76–86): `unemployment_rate <- 6 + 2 * sin(2 * pi * time_idx / 12) + rnorm(n_months, 0, 0.5)`; `healthcare_access <- 80 + cumsum(rnorm(n_months, 0, 1))`; `population_65plus <- 15 + 0.05 * time_idx + rnorm(n_months, 0, 0.2)`; `neighboring_state_admissions <- baseline_trend * 0.8 + seasonal_respiratory * 0.7 + rnorm(n_months, 0, 2)`, commented "A strong predictor"; `economic_index <- 100 + cumsum(rnorm(n_months, 0, 0.8))`, commented "A noise variable"; all five bound into `X`.
- Effect (L89–95): zero before month 37; for post-period month `i`, `reduction <- -8 * (1 - exp(-0.15 * i)) + rnorm(1, 0, 0.5)`, commented "Effect builds over time and plateaus".
- Outcome (L98–103): `baseline_admissions <- baseline_trend + seasonal_respiratory + seasonal_stress +` `unemployment_rate * 0.8 +` `population_65plus * 0.6 +` `neighboring_state_admissions * 0.4 +` `rnorm(n_months, 0, 2)`; `observed_admissions <- baseline_admissions + true_effect`.
- Printed (L111–114): pre- and post-intervention mean admissions and "True average treatment effect", the mean of `true_effect` over the post-period.
- Model (L120–134): `pre_period_data <- full_data[pre_period, ]` (preceded by the comment "✅ FIX: Define pre_period_data BEFORE using it in state specification", L119); `ss <- AddLocalLinearTrend(ss, y = pre_period_data$admissions)`; `ss <- AddSeasonal(ss, y = pre_period_data$admissions, nseasons = 12)`; `bsts(admissions ~ .,` with `state.specification = ss`, `data = pre_period_data`, `niter = 3000`, `ping = 0` and `seed = 123`. The comment says "Fit the BSTS model using spike-and-slab for variable selection" (L128); no prior argument is passed.
- Prediction (L139–148): `predict(bsts_model,` with `newdata = post_period_covariates`, `horizon = length(post_period)` and `burn = 500`; `pred_mean <- colMeans(predictions$distribution)`; pointwise `quantile` values 0.025 and 0.975 by column.
- Effect estimates (L151–154): `causal_effect <- observed_post - pred_mean`; `effect_lower <- observed_post - pred_upper` and `effect_upper <- observed_post - pred_lower`.
- Printed results (L159–164): the true and the estimated average effect "admissions per 100k"; a "Cumulative effect 95% credible interval" running from the sum of `effect_lower` to the sum of `effect_upper`; and "Posterior probability of a negative effect" computed as `round(mean(predictions$distribution > observed_post), 3) * 100` with a "%" sign.
- Plot (L167–196): observed admissions for all 60 months, the counterfactual mean and band for months 37 to 60, a dotted red line at month 36 labelled "Tax Increase", and the title "BSTS Causal Impact of Tobacco Tax on Hospital Admissions".
- Read from the code: (a) the five controls are generated without reference to `true_effect`, so none is affected by the tax in the simulation (L76–82, L89–95); (b) `healthcare_access` and `economic_index` do not enter the outcome (L98–102); (c) the effect itself carries noise, `rnorm(1, 0, 0.5)` per month (L93), so the "true" average is a random quantity; (d) the cumulative interval adds 24 pointwise bounds (L153–154, L162) rather than taking quantiles of the summed effect over the posterior draws; (e) the file does not display `predictions$distribution`; the column-wise `colMeans` and `apply(..., 2, ...)` (L146–148) treat its columns as months, and if it is a draws-by-month matrix, the comparison with the 24-element `observed_post` at L164 recycles that vector element by element down the columns, so draws are not in general matched to their own month, and the printed share averages over all months rather than referring to one cumulative effect.

**Chunk 2: teletherapy simulation** (§R Implementation examples Healthcare > Teletherapy Program Assessment > chunk 2 (L210–250)). The design values (simulated illustration, seed 456):

- Time (L213–214): `n_weeks <- 104` ("2 years of weekly data"), `intervention_week <- 52`.
- Seasonality (L218–220): `seasonal_mental <- 10 * sin(2 * pi * (1:n_weeks) / 52 - pi/4)`; `weekly_mental <- 3 * sin(2 * pi * (1:n_weeks) / 7)`, commented "Weekly pattern (e.g., Monday peaks) - Corrected formula".
- COVID-19 shock (L223–224): from week 13, `15 * exp(-0.02 * pmax(0, (1:n_weeks) - 13))`, else 0.
- Baseline (L227): `mental_baseline <- 40 + cumsum(rnorm(n_weeks, 0, 0.2))`.
- Controls (L230–233): `unemployment_weekly`, `hospital_capacity` and `control_region_ed`, each a function of the COVID-19 shock (and, for `control_region_ed`, of the baseline and the annual season) plus noise.
- Effect (L236–240): zero up to `intervention_week`; for post-period week `i`, `-6 * (1 - exp(-0.1 * i)) + rnorm(1, 0, 0.3)`.
- Outcome (L243–245): `mental_ed_visits <- mental_baseline + seasonal_mental + weekly_mental +` `covid_impact + unemployment_weekly * 0.5 +` `teletherapy_effect + rnorm(n_weeks, 0, 2)`.
- Printed (L247–249): the true average effect as `round(abs(mean(teletherapy_effect[post_weeks])), 1)` "ED visits per week".
- Read from the code: (a) the chunk fits no model and estimates nothing; it ends after the simulation; (b) with a weekly time index, `sin(2 * pi * (1:n_weeks) / 7)` repeats every 7 weeks, not within a week, so it cannot be a day-of-week ("Monday peaks") pattern; (c) the pre-intervention period is 52 weeks (L214).

## Identification

The chapter's assumptions are stated in its conclusion (§Conclusion (L262)): a "**no interference assumption**, which posits that the intervention does not affect the control variables", with spillover between regions as the threat; robustness to model **specification**; and **stable** relations between the controls and the outcome over time, which a concurrent event such as the pandemic could violate. Its regression component also requires controls "not affected by the intervention" (L25, L256). It does not name SUTVA, consistency, positivity or exchangeability in this file (searched L1–268 for "SUTVA", "consistency", "positivity" and "exchangeab": no hit).

In the tobacco simulation, the controls are generated independently of the effect (L76–95), so the chapter's condition that controls are unaffected by the intervention holds by construction.

## Results

The `.Rmd` holds no outputs, and no number on this page comes from running the code. What the chapter states (simulated illustration, seed 12345 for the tobacco example):

- "The analysis indicates a significant reduction in smoking-related hospital admissions following the tax increase" (§R Implementation examples Healthcare > Tobacco Tax Policy (L199)).
- "The model's variable selection automatically identified `neighboring_state_admissions` and `population_65plus` as strong predictors for the outcome, while correctly assigning low importance to the noisy `economic_index`" (L199). No line of the code prints inclusion probabilities or coefficients (see Limitations).
- "The estimated effect becomes more pronounced over time" (L201), matching the build-up written into the simulation (L93).
- For the teletherapy example the chapter states no result beyond the printed true effect (L248–249).

No clinical or policy conclusion follows (ADR 0020, decision f).

## Figures

No figure is extracted: the source is an `.Rmd` file with no rendered outputs (ADR 0020, decision d; precedent: the prose-only `## Figures` of [src-li-2024-sta640-ch01-introduction](src-li-2024-sta640-ch01-introduction.md)). The chunks would produce:

- Chunk 1 (L51–197): console text (simulation summary and results, L111–114 and L159–164) and the plot "BSTS Causal Impact of Tobacco Tax on Hospital Admissions" (L180–196), observed series against the dashed counterfactual mean with a shaded band after month 36.
- Chunk 2 (L210–250): console text (two lines).

## Limitations

The chapter's own limitations and guidance, paraphrased:

- The no-interference condition can fail through spillovers, for example people travelling from a control region to the treated region (§Conclusion (L262)).
- Conclusions can be sensitive to the choice of trend and seasonal components; robustness across model structures is advised (L262).
- Relations between controls and outcome are assumed stable; a major concurrent event can violate this, though such shocks "can often be accounted for by explicitly including them as control variables" (L262).
- Guidance (§R Implementation examples Healthcare > Implementation Guidelines for Healthcare Applications (L254–258)): a pre-intervention period of "at least 24 to 36 months" for monthly data and "100 or more observations" for weekly data (L254); controls related to the outcome but unaffected by the intervention (L256); multiple seasonal layers and a flexible local linear trend (L258).

Recorded from the file itself (source-internal points, as printed):

- **Results without printed evidence.** L199 reports which controls the model selected and that the reduction is "significant"; the code prints no inclusion probabilities, coefficients or model summary, and the `.Rmd` holds no outputs.
- **The cumulative interval and the "posterior probability".** The cumulative 95% interval is a sum of pointwise bounds (L153–154, L162), and the "Posterior probability of a negative effect" (L164) is computed by an element-wise comparison whose month alignment depends on the shape of an object the file does not display (see Methods, chunk 1, point (e)).
- **The teletherapy example stops at the simulation.** Chunk 2 fits no model (L210–250), although L206 says BSTS "can help assess the program's impact".
- **The weekly pattern.** The "Weekly pattern (e.g., Monday peaks)" (L219–220) repeats every 7 weeks on a weekly index.
- **Pre-period length against the chapter's guidance.** The teletherapy simulation has 52 pre-intervention weeks (L214), while L254 recommends 100 or more weekly observations.
- **Repair comments in the code.** Two comments mark an earlier fix ("✅ FIX: ...", L119; "✅ Now safe to use pre_period_data$admissions", L124).
- **Real-data check** (decision f): a search of the file for `lalonde`, `nhefs`, `url(`, `download`, `read.`, `read_`, `load(`, `data(`, `fread` and `readRDS` found no hit; all data come from the seeded draws. No package version is stated (`sessionInfo` and `packageVersion` not found).

## Connections

- [src-li-2024-sta640-ch08-did-synthetic-control](src-li-2024-sta640-ch08-did-synthetic-control.md): a source page on difference-in-differences and synthetic control; this chapter calls BSTS "a Bayesian, probabilistic extension of the **Synthetic Control Method (SCM)**" (L265).
- [src-craig-2025-natural-experiments-evaluation-framework](src-craig-2025-natural-experiments-evaluation-framework.md): a source page on natural-experiment evaluation that mentions interrupted time series, which this chapter compares with BSTS (L265).
- [src-afzali-2026-causal-inference-in-r-ch04-difference-in-differences](src-afzali-2026-causal-inference-in-r-ch04-difference-in-differences.md): the book's DiD chapter; this chapter says BSTS "does not require the strict parallel trends assumption" (L265).
- [src-afzali-2026-causal-inference-in-r-ch01-foundations-causal-statistical-analysis](src-afzali-2026-causal-inference-in-r-ch01-foundations-causal-statistical-analysis.md): the book's overview chapter, whose summary table lists BSTS with the key assumption "No unmeasured confounders post-intervention" and the R tools `CausalImpact` and `bsts` (index.Rmd L87).

## Common confusions

- **The chapter's "no interference" vs no interference in SUTVA**: the chapter defines its no-interference assumption as the intervention not affecting the control variables (L262); in the vault's usage, no-interference means one unit's potential outcome does not depend on other units' treatments (Disambiguation Dictionary, SUTVA (the compound) vs Consistency + no-interference (the components)). The chapter's wording is kept here as the source's; its spillover example (L262) concerns people in a control region using a service in the treated region.
- **Counterfactual forecast vs control group**: BSTS builds the counterfactual from the treated series' own pre-period dynamics plus weighted control series (L5, L29, L265), not from a single comparison group as in DiD (L265).
- **Pointwise vs cumulative effect**: the chapter's effect is defined per post-period time point (L28); the code also reports an average (L161) and a cumulative interval (L162).
- **Credible interval vs confidence interval**: the chapter's intervals are posterior quantiles of the counterfactual prediction (L7, L147–148), which it calls credible intervals.

## Quotes

> "The model is fit using data only from the pre-intervention period ($`t \\le T\_0`$)." (§Introduction (L29))

> "Foremost among these is the **no interference assumption**, which posits that the intervention does not affect the control variables." (§Conclusion (L262))

> "The core principle is to choose predictors that are related to the healthcare outcome but remain unaffected by the intervention itself." (§R Implementation examples Healthcare > Implementation Guidelines for Healthcare Applications (L256))

Code excerpts (short, verbatim; chunk locators as above):

> `reduction <- -8 * (1 - exp(-0.15 * i)) + rnorm(1, 0, 0.5)` (§R Implementation examples Healthcare > Tobacco Tax Policy > chunk 1 (L93))

> `cat("Posterior probability of a negative effect:", round(mean(predictions$distribution > observed_post), 3) * 100, "%\n")` (§R Implementation examples Healthcare > Tobacco Tax Policy > chunk 1 (L164))

## Open Questions

- Which variable-selection results does L199 rest on? No code prints them.
- Is the teletherapy example meant to include a fitted model and an effect estimate (L210–250)?
- Which package versions does the code assume? None is stated.

## Personal Notes


<!--
Tier 1 light review, ingest 2026-11-16, claude(claude-opus-5-5): 8 questions -> 8/8 pass, 0 flagged.
Q1 source-grounding: yes. Every claim cites a line of 08-BSTS.Rmd; Connections cite existing vault pages by link; the ch01 row cites index.Rmd L87.
Q2 out-of-source: yes. "Read from the code" statements follow from the printed code (controls independent of the effect, noise inside the effect, summed pointwise bounds, no model in chunk 2, a 7-week cycle on a weekly index); the L164 alignment point is written conditionally because the file does not display predictions$distribution.
Q3 term-drift: yes. Checked before commit against the Disambiguation Dictionary row SUTVA (the compound) vs Consistency + no-interference (the components); the chapter's own "no interference assumption" (L262) is kept as the source's wording, with the distinguishing note in ## Common confusions. No estimand key is set (the chapter names no enum value; Convention 2).
Q4 common confusions: yes. Four entries.
Q5 quantitative fidelity: yes. Every design value and line number re-read against the .Rmd; no run output is cited; the effect forms (-8, -6) are quoted as coded.
Q6 negation and qualification: yes. "typically recommended", "can often be accounted for", "not affected by the intervention" kept; negative assertions carry their search scope (L1-268, Python substring scan).
Q7 causal vs associational: yes. "effect" means the effect built into the simulation; the chapter's "significant reduction" is quoted, not adopted; no policy conclusion is drawn.
Q8 cross-page conflict: yes (no conflict with a canonical page found).
-->
