---
title: "Causal Inference in R — Chapter 4: Difference-in-differences"
type: source
tags: [textbook-chapter, afzali, causal-inference-in-r, difference-in-differences, parallel-trends, ATT, placebo-test, panel-data, R, simulation, code]
created: 2026-11-16
last_updated: 2026-11-16
status: draft
sources: [afzali2026causalinferenceinr]
citation_key: afzali2026causalinferenceinr
study_design: textbook-chapter
paradigm: Rubin
estimand: ATT
url: https://kamran-afzali.github.io/Bookdown_Causality/
source_commit: a17343fa22ca73210e2796a7d3d28a63033e5679
book_chapter: "04"
data_provenance: simulated
licence: unverified
drafted_by: claude(claude-opus-5-5)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://kamran-afzali.github.io/Bookdown_Causality/)

# Causal Inference in R — Chapter 4: Difference-in-differences

## TL;DR

Chapter 4 of Kamran Afzali's *Causal Inference in R* presents the two-group, two-period difference-in-differences (DiD) design: the ATT as target, the interaction coefficient of a two-way regression as estimator, and parallel trends as the key assumption (§Difference-in-Differences: Theoretical Framework (L9–64)). Its R code (four executable `{r}` chunks) simulates readmission rates for 200 clinics in 2023 and 2025 with `set.seed(123)`, plots a separately simulated pre-period and the two observed years, fits the DiD regression with an age covariate, computes the DiD by hand and runs a placebo regression on two pre-treatment years (§Application: Evaluating a Telemedicine Program in Healthcare (L66–180)). Every number in the chapter is a simulated illustration; the source holds no run outputs. The prose gives the true effect as a 3% reduction (L70, L190) while the code sets `true_effect <- -5` (L87) (see Limitations).

## Background

The chapter is chapter 4 of the 14 chapters of a bookdown book whose R Markdown sources were copied byte-identical from the author's repository at the evidence version recorded in `source_commit` (backlog entry `queue_order: 8`; `docs/adr/0020-rmd-chapter-source-ingest-adaptation.md`). The book key's year, 2026, is the repository's last-push date, not a stated publication date (ADR 0020, decision b). This page cites the `.Rmd` file only; the rendered website is not the evidence version.

The chapter calls itself "this post" (§Introduction (L7)) and applies DiD to "a realistic healthcare example—evaluating the impact of a telemedicine program on patient outcomes" (L7; the source's dash kept). The illustrative setting (L68) is a hospital system that rolls out telemedicine in selected clinics in 2024, with 30-day readmission rates observed in 2023 and 2025; the clinical framing is illustrative.

The chapter ends with its own reference list (§References (L201–206), four items): Angrist and Pischke (2009), Abadie (2005), Hernán and Robins (2020) and Wooldridge (2010). None was checked for this page, none is added to `sources:`, and the prose attributes no method to a named author.

**Paradigm note.** The chapter writes potential outcomes $`Y_{it}(1), Y_{it}(0)`$ (L22) and states the ATT and parallel trends in them (L27, L56); it draws no DAG. `paradigm: Rubin` is assigned on that notation; `hybrid` is the alternative an audit may weigh (mantra gate logged; the chapter names no paradigm). `estimand: ATT` is the chapter's own stated target (L24–27).

## Methods

### The method as the chapter states it (prose, L13–64)

- **Setting** (§Difference-in-Differences: Theoretical Framework > Mathematical Formalism (L17–22)): units $`i`$, times $`t \in \{0, 1\}`$, treatment indicator $`D_i`$, time indicator $`T_t`$, potential outcomes $`Y_{it}(1), Y_{it}(0)`$.
- **Estimand** (L24–27): $`\text{ATT} = \mathbb{E}[Y_{i1}(1) - Y_{i1}(0) \mid D_i = 1]`$.
- **Regression form** (L30–41): $`Y_{it} = \beta_0 + \beta_1 D_i + \beta_2 T_t + \delta (D_i \cdot T_t) + \epsilon_{it}`$, with $`\delta`$ "[t]he DiD estimator, representing the ATT" (L40).
- **Means form** (L43–49): $`\widehat{\text{DiD}} = \left( \bar{Y}_{1, \text{treated}} - \bar{Y}_{0, \text{treated}} \right) - \left( \bar{Y}_{1, \text{control}} - \bar{Y}_{0, \text{control}} \right)`$.
- **Parallel trends** (> Key Assumption: Parallel Trends (L53–59)): $`\mathbb{E}[Y_{i1}(0) - Y_{i0}(0) \mid D_i = 1] = \mathbb{E}[Y_{i1}(0) - Y_{i0}(0) \mid D_i = 0]`$ (L56), "untestable directly", its plausibility assessed from pre-treatment trends or by adjusting for covariates (L59).
- **Practicalities** (L61–64): panel or repeated cross-sectional data; covariates "unaffected by the treatment" for precision and to "adjust for time-varying confounders" (L62); pre-trend plots and placebo tests (L63); extensions to multiple periods and staggered adoption (L64).

### The code, chunk by chunk

The chapter has four R code fences, all executable `{r}` chunks (L76, L111, L139, L156), none labelled. No package version is stated anywhere in the file, and no chunk installs packages. Nothing on this page was obtained by running the code (ADR 0020, decision a). The only seed is `set.seed(123)` in chunk 1 (L82); chunk 2's draws continue from it.

**Chunk 1: simulated clinic panel** (§Application: Evaluating a Telemedicine Program in Healthcare > R Implementation > chunk 1 (L76–109)). Loads `ggplot2` and `dplyr` (L78–79), sets `set.seed(123)` (L82). The design values (simulated illustration, seed 123):

- Parameters (L85–88): `n_clinics <- 200`, commented "100 treated, 100 control"; `time_periods <- 2`, commented "2023 (pre), 2025 (post)"; `true_effect <- -5`, commented "Increased effect size to -5% for stronger impact"; `noise_sd <- 0.5`, commented "Reduced noise to make effect more detectable".
- Panel (L91–97): two rows per clinic with `time` 0 and 1 and `year` 2023 and 2025; `treated = rep(rep(c(0, 1), each = time_periods), times = n_clinics/2)`, so clinics alternate between control and treated and each clinic keeps one status; `age = rep(rnorm(n_clinics, mean = 65, sd = 5), each = time_periods)`, one draw per clinic.
- Outcome (L100–105), "readmission rates (%)": `data$readmission <- 20 +` `1 * data$treated +` `2 * data$time +` `true_effect * data$treated * data$time +` `0.1 * data$age +` `rnorm(nrow(data), mean = 0, sd = noise_sd)`.
- Read from the code: the effect built in is -5 on the readmission scale for treated clinics in 2025; without it, treated and control clinics share the same change of 2 between the two years, so parallel trends hold by construction; and `age` is drawn without reference to `treated`, so it is not a confounder in the simulation, although L70 says it is included "to account for potential confounding".
- `head(data)` (L108). No values in the source.

**Chunk 2: a separately simulated pre-period** (§Application: Evaluating a Telemedicine Program in Healthcare > R Implementation > chunk 2 (L111–137)). Commented "Check parallel trends: Pre-treatment data (2021-2023)" (L112). `data_pre` (L113–121) has three rows per clinic for 2021, 2022 and 2023 with the same alternating `treated` and `readmission = 20 +` `1 * rep(rep(c(0, 1), each = 3), times = n_clinics/2) +` `2 * rep(0:2, times = n_clinics) +` `rnorm(3 * n_clinics, 0, noise_sd)`. Means by year and group (L124–126) are plotted as lines and points titled "Pre-Treatment Trends in Readmission Rates" (L129–136). Read from the code: these pre-period values are new draws, not the 2023 rows of `data`; they omit the age term; their trend is 2 per year, while `data` rises by 2 between 2023 and 2025; and their trends are parallel by construction, so the plot cannot reveal a violation.

**Chunk 3: the two observed years** (§Application: Evaluating a Telemedicine Program in Healthcare > R Implementation > chunk 3 (L139–154)). Means of `data` by year and group (L141–143), plotted as "Post-Treatment Trends in Readmission Rates" (L146–153); the plot contains the 2023 and the 2025 means.

**Chunk 4: DiD estimates and a placebo** (§Application: Evaluating a Telemedicine Program in Healthcare > R Implementation > chunk 4 (L156–180)).

- `did_model <- lm(readmission ~ treated + time + treated:time + age, data = data)` and `summary(did_model)` (L158–161).
- Manual DiD (L164–174): group-by-time means and `did_estimate <- (y1_treated - y0_treated) - (y1_control - y0_control)`, printed with a "%" sign.
- Placebo (L177–179): `data_placebo` is `data_pre` for 2022 and 2023, and `did_placebo <- lm(readmission ~ treated * factor(year), data = data_placebo)` with `summary()`.
- No values in the source.

## Identification

The chapter's identifying assumption is parallel trends (§Difference-in-Differences: Theoretical Framework (L13, L53–59)). It also asks for covariates "unaffected by the treatment" (L62) and names time-varying confounders as a threat (L193). It does not name consistency, SUTVA, interference, exchangeability, positivity or no anticipation in this file (searched L1–207 for "consistency", "SUTVA", "interference", "exchangeab", "positivity" and "anticipation": no hit).

In the simulation, parallel trends hold by construction: the only term that differs between groups over time is the treatment effect (L100–105). Treatment starts between the two observed years (L68, L93–94).

## Results

The `.Rmd` holds no outputs, and no number on this page comes from running the code. What the chapter states (simulated illustration, seed 123):

- "[T]he estimated effect is close to the true effect (-3%), indicating that the telemedicine program reduced readmissions by approximately 3 percentage points" (L190). The code's built-in effect is `true_effect <- -5` (L87), and no printed estimate stands behind the prose value.
- The pre-treatment plot "checks if readmission rates for treated and control clinics followed parallel trends before 2023" (L186); the placebo regression "should yield an insignificant effect" (L188); "[t]he manual calculation confirms this estimate" (L187).

No clinical conclusion follows (ADR 0020, decision f).

## Figures

No figure is extracted: the source is an `.Rmd` file with no rendered outputs (ADR 0020, decision d; precedent: the prose-only `## Figures` of [src-li-2024-sta640-ch01-introduction](src-li-2024-sta640-ch01-introduction.md)). The chunks would produce:

- Chunk 1 (L76–109): console text (`head(data)`).
- Chunk 2 (L111–137): "Pre-Treatment Trends in Readmission Rates", mean readmission for control (blue) and treated (red) clinics in 2021–2023.
- Chunk 3 (L139–154): "Post-Treatment Trends in Readmission Rates", the 2023 and 2025 means for the two groups.
- Chunk 4 (L156–180): console text (two `lm` summaries and the manual DiD).

## Limitations

The chapter's own limitations (§Application: Evaluating a Telemedicine Program in Healthcare > Limitations and takeaways (L192–195)), paraphrased:

- Diverging pre-treatment trends can bias DiD; synthetic controls or triple differences are suggested (L192).
- Unobserved time-varying factors that change differently between groups can bias results; covariates mitigate this (L193).
- The ATT applies to the treated group; generalisation needs caution (L194).
- Staggered timing or multiple periods call for generalised DiD or fixed-effects regressions (L195).

Recorded from the file itself (source-internal points, as printed):

- **The true effect is stated two ways.** The prose says the true effect is "a 3% reduction in readmissions" (L70) and "-3%" (L190); the code sets `true_effect <- -5`, commented as an increase "to -5% for stronger impact" (L87).
- **The pre-trend check cannot fail.** The pre-period is simulated separately from the analysis data, without the age term and with parallel trends built in (L113–121), so the plot (L129–136) and the placebo test on it (L177–179) test the generator, not the clinics in `data`.
- **Different trend pace.** `data_pre` rises by 2 per year (L119); `data` rises by 2 from 2023 to 2025 (L102).
- **Age is not a confounder in the simulation.** It is drawn per clinic with no link to treatment (L96), although L70 says it is included "to account for potential confounding"; it is also time-invariant, while L62 speaks of adjusting for time-varying confounders.
- **Significance wording.** L188 expects the placebo to "yield an insignificant effect"; the code reports only `summary()` output.
- **Plot title.** "Post-Treatment Trends" (L149) shows both the pre- and the post-treatment year.
- **Real-data check** (decision f): a search of the file for `lalonde`, `nhefs`, `url(`, `download`, `read.`, `read_`, `load(`, `data(`, `fread` and `readRDS` found no hit; all data come from the seeded draws. No package version is stated.

## Connections

- [src-li-2024-sta640-ch08-did-synthetic-control](src-li-2024-sta640-ch08-did-synthetic-control.md): a source page on difference-in-differences and synthetic control; this chapter names synthetic controls as a remedy (L192) and as a future topic (L199).
- [src-craig-2025-natural-experiments-evaluation-framework](src-craig-2025-natural-experiments-evaluation-framework.md): a source page on natural-experiment evaluation that mentions difference-in-differences.
- [src-afzali-2026-causal-inference-in-r-ch01-foundations-causal-statistical-analysis](src-afzali-2026-causal-inference-in-r-ch01-foundations-causal-statistical-analysis.md): the book's overview chapter, whose summary table lists DiD with the key assumption "Parallel trends" (index.Rmd L82).
- [ate-vs-att-vs-ato](../comparisons/ate-vs-att-vs-ato.md): the chapter's target is the ATT (L24–27), and it notes that the ATT "applies to the treated group" (L194).

## Common confusions

- **ATT vs ATE**: the chapter's DiD target is the ATT (L27), not the population ATE (Disambiguation Dictionary, ATE vs ATT); the chapter's generalisability caution (L194) makes the same point.
- **Parallel trends vs no confounding**: DiD allows time-invariant group differences (the `1 * data$treated` term, L101) as long as the untreated changes are equal (L56); it does not require the groups to be comparable at baseline.
- **Time-invariant vs time-varying covariates**: the chapter's covariate advice concerns time-varying confounders (L62, L193); the code's covariate, age, is constant within each clinic (L96).
- **Placebo test vs pre-trend plot**: both use pre-treatment years (L177–179, L129–136); in this chapter both use the same separately simulated pre-period.

## Quotes

> "This assumption allows DiD to account for time-invariant differences between groups and common time trends affecting both groups." (§Difference-in-Differences: Theoretical Framework > Core Concept (L13))

> "While this assumption is untestable directly (since $`Y_{i1}(0)`$ is unobserved for the treated group post-treatment), we can assess its plausibility by examining pre-treatment trends or including covariates to adjust for potential confounders." (§Difference-in-Differences: Theoretical Framework > Key Assumption: Parallel Trends (L59))

> "Generalizing to other populations requires caution." (§Application: Evaluating a Telemedicine Program in Healthcare > Limitations and takeaways (L194))

Code excerpts (short, verbatim; chunk locators as above):

> `true_effect <- -5  # Increased effect size to -5% for stronger impact` (§Application: Evaluating a Telemedicine Program in Healthcare > R Implementation > chunk 1 (L87))

> `did_model <- lm(readmission ~ treated + time + treated:time + age, data = data)` (§Application: Evaluating a Telemedicine Program in Healthcare > R Implementation > chunk 4 (L158))

## Open Questions

- Which true effect is intended, the prose's -3% (L70, L190) or the code's -5 (L87)?
- Should the pre-trend plot and placebo test use the same clinics as the analysis data (L113–121 against L91–97)?
- Which package versions does the code assume? None is stated.

## Personal Notes


<!--
Tier 1 light review, ingest 2026-11-16, claude(claude-opus-5-5): 8 questions -> 8/8 pass, 0 flagged.
Q1 source-grounding: yes. Every claim cites a line of 04-DID.Rmd; Connections cite existing vault pages by link.
Q2 out-of-source: yes. "Read from the code" statements follow from the printed code (built-in -5, parallel trends by construction, separately simulated pre-period, age unlinked to treatment).
Q3 term-drift: yes. Checked before commit against the Disambiguation Dictionary row ATE vs ATT; the ATT target is the chapter's own and the note is in ## Common confusions.
Q4 common confusions: yes. Four entries.
Q5 quantitative fidelity: yes. Every design value and line number re-read against the .Rmd; the prose -3% and the code -5 are both quoted as printed; no run output is cited.
Q6 negation and qualification: yes. "untestable directly", "requires caution" kept; negative assertions carry their search scope.
Q7 causal vs associational: yes. "effect" means the effect built into the simulation; no clinical conclusion is drawn.
Q8 cross-page conflict: yes (no conflict with a canonical page found).
-->
