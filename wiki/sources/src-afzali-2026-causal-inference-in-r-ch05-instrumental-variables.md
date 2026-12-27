---
title: "Causal Inference in R — Chapter 5: Instrumental variables"
type: source
tags: [textbook-chapter, afzali, causal-inference-in-r, IV, instrumental-variable, LATE, 2SLS, wald-estimator, unmeasured-confounding, exclusion-restriction, R, simulation, code]
created: 2026-11-16
last_updated: 2026-11-16
status: draft
sources: [afzali2026causalinferenceinr]
citation_key: afzali2026causalinferenceinr
study_design: textbook-chapter
paradigm: Rubin
estimand: LATE
url: https://kamran-afzali.github.io/Bookdown_Causality/
source_commit: a17343fa22ca73210e2796a7d3d28a63033e5679
book_chapter: "05"
data_provenance: simulated
licence: unverified
drafted_by: claude(claude-opus-5-5)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://kamran-afzali.github.io/Bookdown_Causality/)

# Causal Inference in R — Chapter 5: Instrumental variables

## TL;DR

Chapter 5 of Kamran Afzali's *Causal Inference in R* presents instrumental variable (IV) estimation as a remedy for unmeasured confounding: three instrument conditions (relevance, exclusion restriction, independence), the local average treatment effect (LATE) for compliers as the target, the Wald ratio for a binary instrument and two-stage least squares (2SLS) with covariates (§Introduction (L3–57)). Its R code (two executable `{r}` chunks) simulates 1000 patients with `set.seed(123)`, a binary proximity instrument, a binary hospital-quality treatment and a recovery-time outcome with a built-in effect of -4 days, then fits a first-stage regression, 2SLS with `ivreg` (package `AER`), an unadjusted Wald ratio and an adjusted OLS, plots the four values, and runs an income balance test and a complier-share calculation (§Healthcare Case Study: Hospital Quality and Recovery Time (L59–262)). Every number in the chapter is a simulated illustration; the source holds no run outputs. Read from the code, the variable the code calls an unmeasured confounder does not enter the treatment model, so the adjusted OLS the chapter calls biased is not confounded by it in the simulation (see Limitations).

## Background

The chapter is chapter 5 of the 14 chapters of a bookdown book whose R Markdown sources were copied byte-identical from the author's repository at the evidence version recorded in `source_commit` (backlog entry `queue_order: 8`; `docs/adr/0020-rmd-chapter-source-ingest-adaptation.md`). The book key's year, 2026, is the repository's last-push date, not a stated publication date (ADR 0020, decision b). This page cites the `.Rmd` file only; the rendered website is not the evidence version.

The chapter calls itself "[t]his guide" (§Introduction (L9)) and motivates IV with a healthcare question: whether high-quality hospitals improve patient outcomes when "wealthier, more health-conscious patients often select premium facilities" (L5). It frames IV as "nature's randomized experiment" (L11) and proposes geographic proximity to a high-quality hospital as the instrument (L13). The clinical framing is illustrative.

The chapter ends with a three-item "Further Reading" list (§Further Reading (L294–298)): Angrist and Pischke (2009), Hernán and Robins (2020) and Imbens and Rubin (2015). None was checked for this page, none is added to `sources:`, and the prose attributes no method to a named author.

**Paradigm note.** The chapter writes the independence condition in potential outcomes, $`Z \perp \{Y(1), Y(0)\} \mid X`$ (L29), and states the target as the effect for compliers (L34, L233); it also gives the 2SLS equations in econometric form (L44–48) and draws no DAG. `paradigm: Rubin` is assigned on the potential-outcome notation; `hybrid` is the alternative an audit may weigh (mantra gate logged; the chapter names no paradigm). `estimand: LATE` is the chapter's own stated target (L34, L50, L55).

## Methods

### The method as the chapter states it (prose, L16–57)

- **Three instrument conditions** (§Introduction (L16–31)), each with a "[m]athematical condition", a practical note and an example:
  1. Relevance: $`\text{Cov}(Z, D) \neq 0`$; "*Practical test*: First-stage F-statistic > 10" (L19–20).
  2. Exclusion restriction: $`Y = f(D, X, \varepsilon)`$ with $`Z \notin f`$ (L24); it "[r]equires subject matter expertise and careful reasoning" (L25).
  3. Independence: $`Z \perp \{Y(1), Y(0)\} \mid X`$ (L29); "[o]ften the most challenging assumption to defend" (L30).
- **Target** (L34): IV identifies "the **Local Average Treatment Effect**—the causal effect for "compliers," individuals whose treatment status is influenced by the instrument" (the source's dash and inner quotes kept). The chapter calls this both a strength ("unbiased causal estimates") and a limitation (generalisability) (L34).
- **Wald ratio for a binary instrument and treatment** (L36–40): $`\widehat{\text{LATE}} = \frac{\mathbb{E}[Y \mid Z = 1] - \mathbb{E}[Y \mid Z = 0]}{\mathbb{E}[D \mid Z = 1] - \mathbb{E}[D \mid Z = 0]}`$, read as the "reduced-form" effect scaled by the "first-stage" effect (L40).
- **2SLS with covariates** (L42–50): first stage $`D_i = \pi_0 + \pi_1 Z_i + \pi_2^\top X_i + \nu_i`$ (L45); second stage $`Y_i = \alpha_0 + \alpha_1 \hat{D}_i + \alpha_2^\top X_i + \varepsilon_i`$ (L48); "$`\alpha_1`$ provides our LATE estimate" (L50).
- **Comparison table** (L53–57): IV (valid instrument; "LATE (compliers only)"), propensity scores ("Conditional ignorability"; "ATE/ATT") and difference-in-differences ("Parallel trends"; "ATT").
- **Case-study design** (§Healthcare Case Study: Hospital Quality and Recovery Time (L61–78)): treatment $`D_i = 1`$ for high-quality hospitals (L63); outcome $`Y_i`$ recovery time in days, "lower is better" (L64); instrument $`Z_i = 1`$ "if patient lives within 10 miles of a high-quality hospital" (L65). The assumption discussion (L71–78) argues relevance from convenience, lists three channels the exclusion restriction must rule out (L74–76), and states independence after "controlling for income, education, and urban/rural status" (L78).

### The code, chunk by chunk

The chapter has two R code fences, both executable `{r}` chunks (L84, L251), neither labelled. No package version is stated anywhere in the file. Chunk 1 installs `AER`, `ggplot2` and `dplyr` when `requireNamespace` does not find them (L86–88). Nothing on this page was obtained by running the code (ADR 0020, decision a). The only seed is `set.seed(123)` in chunk 1 (L94).

**Chunk 1: simulation, four estimators and a plot** (§Healthcare Case Study: Hospital Quality and Recovery Time > R Implementation > chunk 1 (L84–221)). Loads `AER`, `ggplot2` and `dplyr` (L89–91), sets `set.seed(123)` (L94). The design values (simulated illustration, seed 123):

- Size (L95–96): `n <- 1000`, `p <- 5`.
- Covariates (L99–100): `X <- matrix(rnorm(n * p), nrow = n)`, columns named `age`, `income`, `education`, `comorbidities` and `urban`; all five are independent standard-normal draws.
- Instrument (L103–104): `proximity_prob <- plogis(-0.5 + 0.3 * X[, "urban"] + 0.1 * X[, "income"])`; `Z <- rbinom(n, 1, proximity_prob)`.
- Treatment (L108–110): `hospital_choice_prob <- plogis(-0.5 + 1.2 * Z + 0.3 * X[, "income"] +` `0.2 * X[, "education"] + 0.1 * X[, "urban"])`; `D <- rbinom(n, 1, hospital_choice_prob)`. The comment says "Strong first stage ensures instrument relevance" (L107).
- The "unmeasured confounder" (L113–114): `health_consciousness <- rnorm(n, mean = 0.2 * X[, "education"] + 0.1 * X[, "income"])`, commented "affects both hospital choice and recovery" (L113).
- Outcome (L117–122): `true_late <- -4`; `recovery_time <- 25 + true_late * D +` `2 * X[, "age"] +` `1.5 * X[, "comorbidities"] +` `2 * health_consciousness +` `rnorm(n, sd = 3)`.
- Data frame (L125–134) with `recovery_time`, `hospital_quality = D`, `proximity = Z` and the five covariates; `health_consciousness` is not in it.
- Read from the code: (a) `health_consciousness` does not appear in the treatment model (L108–109); it shares only its mean's dependence on `education` and `income` with treatment, and both are columns of `data`; (b) the effect is the constant -4 for every patient (L118), so in the simulation the LATE equals the effect in every subgroup; (c) `Z` enters the outcome only through `D` (L118–122), so the exclusion restriction holds by construction; (d) `Z` depends on `urban` and `income` (L103), and `income` enters the outcome through the mean of `health_consciousness` (L114, L121); (e) `urban` is a continuous standard-normal draw (L99–100), while L78 speaks of "urban/rural status"; (f) there is no distance variable: `Z` is a Bernoulli draw, not the "within 10 miles" indicator of L65.

The analysis steps (L136–169):

- **Step 1, first stage** (L137–146): `first_stage <- lm(hospital_quality ~ proximity + age + income + education +` `comorbidities + urban, data = data)`; `f_stat <- first_stage_summary$fstatistic[1]` (L140) printed as "First-stage F-statistic" with the line "Rule of thumb: F > 10 indicates strong instrument" (L143–144); the proximity coefficient and its p-value are printed (L145–146). The file does not display the `fstatistic` object; if it is the usual `summary.lm` component, its first element is the F statistic for all six regressors jointly, not a test of `proximity` alone.
- **Step 2, 2SLS** (L149–152): `iv_model <- ivreg(recovery_time ~ hospital_quality + age + income + education +` `comorbidities + urban | proximity + age + income + education +` `comorbidities + urban, data = data)`; covariates on both sides of the `|`.
- **Step 3, Wald** (L155–157): `reduced_form <- lm(recovery_time ~ proximity, data = data)`; `first_stage_simple <- lm(hospital_quality ~ proximity, data = data)`; `wald_estimate` is the ratio of the two `proximity` coefficients. The comment calls it the "simple version without covariates" (L154).
- **Step 4, "Naive OLS"** (L160–161): `ols_model <- lm(recovery_time ~ hospital_quality + age + income + education +` `comorbidities + urban, data = data)`, commented "biased due to unmeasured confounding" (L159). It adjusts for the same five covariates as the 2SLS model.
- Printing (L164–169): the true LATE "(simulation parameter)", the 2SLS estimate and standard error, the Wald estimate and the OLS estimate, the last four rounded to two decimals.

The plot (L172–220): a data frame of four methods ("2SLS", "Wald", "OLS", "True LATE") with standard errors for 2SLS (from the `ivreg` summary) and OLS and `NA` for Wald and the truth; `Lower` and `Upper` are `Estimate - 1.96 * SE` and `Estimate + 1.96 * SE` (L188–189); a bar chart with error bars, a dashed red line at `true_late`, the title "Hospital Quality Effect on Recovery Time" and the subtitle "Comparison of estimation methods with 95% confidence intervals" (L208–209). Bars are coloured "IV Methods", "Biased" (OLS) and "Truth" (L190–194).

**Chunk 2: robustness checks** (§Healthcare Case Study: Hospital Quality and Recovery Time > Robustness Checks > chunk 2 (L251–262)).

- Balance (L254–256): `t.test(data$income[data$proximity == 1],` `data$income[data$proximity == 0])`, printed as "Income difference by proximity (p-value)". Read from the code: `income` is one of the two inputs to the instrument's probability (L103), so an income difference by proximity is built into the simulation.
- Complier share (L259–261): the difference in mean `hospital_quality` between `proximity == 1` and `proximity == 0`, printed times 100 with a "%" sign as "Estimated complier share". It is the unadjusted first-stage difference.
- No values in the source.

## Identification

The chapter's identifying conditions are relevance, the exclusion restriction and independence conditional on $`X`$ (§Introduction (L16–31)), with LATE as the target (L34). It does not name monotonicity, defiers, always-takers, never-takers, consistency, SUTVA, interference or positivity in this file (searched L1–298 for "monoton", "defier", "always-taker", "never-taker", "consistency", "SUTVA", "interference", "positivity" and "exchangeab": no hit). Its definition of compliers is "patients who would choose high-quality hospitals when living nearby but standard hospitals when living far away" (L233).

In the simulation, the exclusion restriction holds by construction (L118–122) and the effect is constant (L118). The independence condition in L29 is conditional on $`X`$; the instrument depends on two covariates (L103), one of which (`income`) also reaches the outcome (L114, L121). The 2SLS model conditions on all five covariates (L149–151); the Wald ratio conditions on none (L155–157).

## Results

The `.Rmd` holds no outputs, and no number on this page comes from running the code. What the chapter states (simulated illustration, seed 123):

- "**2SLS** should recover the true LATE (-4 days) with appropriate uncertainty" (§Healthcare Case Study: Hospital Quality and Recovery Time > Interpreting the Results (L228)).
- The Wald estimator "provides similar point estimates but may be less precise without covariate adjustment" (L229).
- "**Naive OLS** typically shows bias toward zero due to unmeasured confounding" (L230). Read from the code, the adjusted OLS of L160–161 is not confounded by `health_consciousness` (see Limitations), and no printed estimate stands behind the expected bias.
- On first-stage strength: "Values above 10 indicate a strong instrument; above 20 is considered very strong. Weak instruments (F < 10) lead to biased and imprecise estimates" (L225).

No clinical conclusion follows (ADR 0020, decision f).

## Figures

No figure is extracted: the source is an `.Rmd` file with no rendered outputs (ADR 0020, decision d; precedent: the prose-only `## Figures` of [src-li-2024-sta640-ch01-introduction](src-li-2024-sta640-ch01-introduction.md)). The chunks would produce:

- Chunk 1 (L84–221): console text (first-stage diagnostics and the four estimates, L142–169) and the bar chart "Hospital Quality Effect on Recovery Time" (L198–220), with error bars for 2SLS and OLS only.
- Chunk 2 (L251–262): console text (the balance p-value and the complier share).

## Limitations

The chapter's own limitations, paraphrased:

- Threats to validity (§Healthcare Case Study: Hospital Quality and Recovery Time > Interpreting the Results (L238–247)): weak instruments (L240); exclusion restriction violations through other medical facilities, socioeconomic sorting or environmental factors (L242–245); independence violations from unmeasured differences between near and far patients (L247).
- Caution is advised when instruments are weak (F < 10), when the exclusion restriction is questionable and when treatment effects are "highly heterogeneous" (§Practical Considerations and Extensions > When to Use IV (L273–276)).
- Results concern compliers and "may not generalize to the full population" (L34); the conclusion repeats that interpretation is "limited to complier populations" (L289).
- Wide intervals may indicate weak instruments, small samples or high outcome variability (L235).
- Extensions are listed, not shown (> Advanced Topics (L280–283)): the Hansen J-test for overidentification, continuous treatments, regularized IV and the marginal treatment effects framework.

Recorded from the file itself (source-internal points, as printed):

- **The "unmeasured confounder" does not confound the adjusted OLS.** The comment says `health_consciousness` "affects both hospital choice and recovery" (L113), but the treatment model (L108–109) does not contain it; its mean depends on `education` and `income` (L114), which the OLS model adjusts for linearly (L160–161). Read from the code, the adjusted OLS has no omitted common cause of treatment and outcome, so the expected "bias toward zero" (L230) and the "Biased" label (L193) are not supported by this simulation.
- **The Wald ratio drops the conditioning.** The instrument depends on `urban` and `income` (L103), and `income` reaches the outcome through `health_consciousness` (L114, L121); the Wald ratio (L155–157) adjusts for neither, while the chapter's independence condition is conditional on $`X`$ (L29). The size of the resulting departure cannot be read from the file.
- **The balance check tests a built-in imbalance.** Income is an input to the instrument (L103), so the t-test of L254–256 checks a difference the code creates; the prose frames it as "[a]dditional diagnostic: Examine balance on observables" (L252).
- **The F statistic.** If `fstatistic[1]` is the usual `summary.lm` overall F (the file does not display it), the "First-stage F-statistic" of L143 tests all six first-stage regressors jointly, while L20 states the F > 10 rule for instrument relevance.
- **The instrument as described and as coded.** L65 defines $`Z_i`$ as living within 10 miles of a high-quality hospital and L78 speaks of urban/rural status; the code has no distance variable and draws `urban` as a continuous standard-normal value (L99–104).
- **Unbiased and biased.** L34 says IV gives "unbiased causal estimates"; L225 says weak instruments "lead to biased and imprecise estimates". The chapter does not reconcile the two.
- **Real-data check** (decision f): a search of the file for `lalonde`, `nhefs`, `url(`, `download`, `read.`, `read_`, `load(`, `data(`, `fread` and `readRDS` found no hit; all data come from the seeded draws. No package version is stated (`sessionInfo` and `packageVersion` not found).

## Connections

- [src-hernan-2020-what-if-ch16-instrumental-variable-estimation](src-hernan-2020-what-if-ch16-instrumental-variable-estimation.md): What If chapter 16 on IV estimation, which the chapter's Further Reading lists by book (L297); that page discusses the conditions under which the ratio of L38 equals the LATE, including monotonicity, which this chapter does not name.
- [src-li-2024-sta640-ch06-1-instrumental-variables](src-li-2024-sta640-ch06-1-instrumental-variables.md): a source page on IV with the Wald estimator, 2SLS and compliance types.
- [instrumental-variable-estimation](../methods/instrumental-variable-estimation.md): the vault's method page for IV estimation.
- [src-afzali-2026-causal-inference-in-r-ch01-foundations-causal-statistical-analysis](src-afzali-2026-causal-inference-in-r-ch01-foundations-causal-statistical-analysis.md): the book's overview chapter, whose summary table lists IV with the key assumptions "Relevance, exclusion restriction" and the R tools `ivreg` and `AER` (index.Rmd L83).
- [src-afzali-2026-causal-inference-in-r-ch04-difference-in-differences](src-afzali-2026-causal-inference-in-r-ch04-difference-in-differences.md): the DiD chapter, which the comparison table of L53–57 contrasts with IV.

## Common confusions

- **Reduced form vs IV-scaled effect**: the numerator of L38 contrasts outcomes across instrument levels; dividing by the first stage rescales it to the treatment (L40) (Disambiguation Dictionary, Reduced-form effect (ITT on the instrument) vs IV-scaled exposure effect). That row lists monotonicity for a LATE reading; this chapter's three conditions (L16–31) do not include it.
- **Instrument vs treatment**: the estimated effect is that of hospital quality ($`D`$), not of proximity ($`Z`$) (L61–65) (Disambiguation Dictionary, Instrument vs Exposure under test).
- **Estimand vs estimator**: the chapter calls the ratio at L38 "the IV estimand" (L36) while writing it with a hat, $`\widehat{\text{LATE}}`$; the chapter's wording is kept here, and the population ratio and its sample version are different objects (Disambiguation Dictionary, Estimand vs Estimator / Estimate).
- **LATE vs ATE**: the chapter's IV target is the effect for compliers (L34, L55), not the population ATE that its table assigns to propensity scores (L56); in the simulation the two coincide because the effect is constant (L118).
- **Independence vs exclusion restriction**: independence (L28–31) concerns the instrument's relation to unmeasured confounders; the exclusion restriction (L23–26) concerns direct paths from the instrument to the outcome. The chapter's threats list keeps them apart (L242–247).

## Quotes

> "The key insight: if we find something that influences treatment assignment but doesn't directly affect outcomes, we can use it to isolate the causal effect we're interested in." (§Introduction (L11))

> "This ratio scales the "reduced-form" effect (instrument → outcome) by the "first-stage" effect (instrument → treatment)." (§Introduction (L40))

> "This effect applies specifically to "compliers"—patients who would choose high-quality hospitals when living nearby but standard hospitals when living far away." (§Healthcare Case Study: Hospital Quality and Recovery Time > Interpreting the Results (L233))

Code excerpts (short, verbatim; chunk locators as above):

> `health_consciousness <- rnorm(n, mean = 0.2 * X[, "education"] + 0.1 * X[, "income"])` (§Healthcare Case Study: Hospital Quality and Recovery Time > R Implementation > chunk 1 (L114))

> `wald_estimate <- coef(reduced_form)["proximity"] / coef(first_stage_simple)["proximity"]` (§Healthcare Case Study: Hospital Quality and Recovery Time > R Implementation > chunk 1 (L157))

## Open Questions

- Should `health_consciousness` enter the treatment model (L108–109), as the comment of L113 says it does, so that the adjusted OLS is confounded?
- Is the "First-stage F-statistic" meant to test `proximity` alone (L20, L140–143)?
- Which package versions does the code assume? None is stated.

## Personal Notes


<!--
Tier 1 light review, ingest 2026-11-16, claude(claude-opus-5-5): 8 questions -> 8/8 pass, 0 flagged.
Q1 source-grounding: yes. Every claim cites a line of 05-IV.Rmd; Connections cite existing vault pages by link; the ch01 row cites index.Rmd L83.
Q2 out-of-source: yes. "Read from the code" statements follow from the printed code (constant effect, exclusion by construction, health_consciousness absent from the treatment model, income imbalance built in); the fstatistic reading is written conditionally because the file does not display the object. No Mendelian randomization content added.
Q3 term-drift: yes. Checked before commit against the Disambiguation Dictionary rows Reduced-form effect vs IV-scaled exposure effect, Instrument vs Exposure under test, Estimand vs Estimator / Estimate and ATE vs ATT; the chapter's wording ("the IV estimand" for a hatted ratio) is kept as the source's, with the distinguishing note in ## Common confusions.
Q4 common confusions: yes. Five entries.
Q5 quantitative fidelity: yes. Every design value and line number re-read against the .Rmd; no run output is cited; -4 is the code's parameter and the prose's stated truth (L117, L228).
Q6 negation and qualification: yes. "should recover", "may be less precise", "typically shows", "may not generalize" kept; negative assertions carry their search scope (L1-298, Python substring scan).
Q7 causal vs associational: yes. "effect" means the effect built into the simulation; no clinical conclusion is drawn.
Q8 cross-page conflict: yes (no conflict with a canonical page found; the What If ch16 page's monotonicity condition is noted as not named here, not as a conflict).
-->
