---
title: "Causal Inference in R — Chapter 3: Propensity scores, doubly robust estimators and inverse probability weighting"
type: source
tags: [textbook-chapter, afzali, causal-inference-in-r, propensity-score, matching, IPW, doubly-robust, ATE, R, observational, simulation, code]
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
book_chapter: "03"
data_provenance: simulated
licence: unverified
drafted_by: claude(claude-opus-5-5)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://kamran-afzali.github.io/Bookdown_Causality/)

# Causal Inference in R — Chapter 3: Propensity scores, doubly robust estimators and inverse probability weighting

## TL;DR

Chapter 3 of Kamran Afzali's *Causal Inference in R* is a short chapter (140 lines) on three propensity-score approaches to the average treatment effect in observational data: matching, inverse probability weighting (IPW) and a doubly robust estimator (§Propensity Scores, Doubly Robust Estimators, and Inverse Probability Weighting (L2)). It states the propensity score, conditional ignorability and overlap (§Propensity Score Methods (L6)), prints an estimator formula for each approach (L11, L64–70, L92), and ends with a summary table and a four-item reference list (L119–140). Its R code (four executable `{r}` chunks) simulates one data set with `set.seed(42)` and `n <- 2000`, fits a logistic propensity model, then estimates the effect by nearest-neighbour matching (`MatchIt`), by a weighted regression (`survey`) and by a hand-coded doubly robust formula. Every number in the chapter is a simulated illustration; the source holds no run outputs. The simulated effect is the constant 2 for every unit, and both nuisance models the code fits have the same form as the generating model.

## Background

The chapter is chapter 3 of the 14 chapters of a bookdown book whose R Markdown sources were copied byte-identical from the author's repository at the evidence version recorded in `source_commit` (backlog entry `queue_order: 8`; `docs/adr/0020-rmd-chapter-source-ingest-adaptation.md`). The book key's year, 2026, is the repository's last-push date, not a stated publication date (ADR 0020, decision b). This page cites the `.Rmd` file only; the rendered website is not the evidence version.

The text is written as a blog series: it opens with "[t]he previous post", which "investigated the foundations of Randomized Controlled Trials and Regression Adjustment" (L2), calls itself "this essay" (L2) and "[t]his post" (L131), and announces that "[t]he next installment will explore Matching, Difference-in-Differences, and Instrumental Variables" (L131). Its motivation is that in observational data "simple regression models rely heavily on conditional independence and correct model specification" (L2), and that propensity-score methods "alleviate some assumptions but introduce others such as positivity and model correctness" (L2).

The chapter ends with its own reference list (§References (L133–140), four items): Rosenbaum and Rubin (1983), Robins and Rotnitzky (1995), Bang and Robins (2005), and Hernán and Robins (2020), *Causal Inference: What If*. These are the chapter's citations; none was checked for this page, none is added to `sources:`, and the prose attributes no method to a named author.

**Paradigm note.** The chapter states its assumption with potential outcomes, $`Y(1),Y(0) \perp D \mid X`$ (L6), and draws no DAG. `paradigm: Rubin` is assigned on that notation; `hybrid` and `Robins` are the alternatives an audit may weigh, given that three of the four listed references include Robins (mantra gate logged; the chapter itself names no paradigm).

## Methods

### The methods as the chapter states them (prose, L6–107)

- **Propensity score** (§Propensity Score Methods (L6)): $`e(x) = P(D=1 \mid X=x)`$, which "compresses multivariate covariate information into a single scalar"; under conditional ignorability and overlap "adjusting for $`e(x)`$ suffices to remove bias due to observed covariates" (L6).
- **The "propensity score–adjusted estimator"** (L8–12): $`\widehat{\text{ATE}} = \frac{1}{n} \sum_{i=1}^n \left( \frac{D_i Y_i}{\hat e(X_i)} - \frac{(1-D_i)Y_i}{1 - \hat e(X_i)} \right)`$, with $`e(x)`$ "normally" modelled by logistic regression (L14).
- **Matching** (L41–55): the chapter says the treatment coefficient after matching "gives the ATE among matched units, interpretable under the assumption of balance on $`X`$", and that diagnostics "should include covariate balance checks after matching" (L55).
- **IPW** (§Inverse Probability Weighting (IPW) (L61–73)): weights $`w_i = \frac{D_i}{\hat e(X_i)} + \frac{1-D_i}{1-\hat e(X_i)}`$ (L64) make "the weighted treated and control groups become exchangeable" (L61); the estimator is printed as $`\widehat{\text{ATE}}_{\text{IPW}} = \frac{\sum_i w_i Y_i}{\sum_i w_i}`$ (L70). Read from the printed formula: with every $`w_i`$ positive, this is a weighted mean of all outcomes over both groups, not a difference between groups; the code (chunk 3) estimates a difference instead (see Limitations). The chapter says IPW estimates "hinge critically on correctly specified propensity scores and stable overlap" (L73).
- **Doubly robust** (§Doubly Robust Estimators (L89–95)): consistent "if **either** model is correctly specified" (L89; bold in the source); $`\widehat{\text{ATE}}_{\text{DR}} = \frac{1}{n} \sum_{i=1}^{n} \left[ m_1(X_i) - m_0(X_i) + \frac{D_i(Y_i - m_1(X_i))}{\hat{e}(X_i)} - \frac{(1 - D_i)(Y_i - m_0(X_i))}{1 - \hat{e}(X_i)} \right]`$ (L92), where the text defines "$`\hat m(D, X)`$" as "an estimated regression of outcome on treatment and covariates" (L95) while the formula writes $`m_1`$ and $`m_0`$ without hats.
- **Summary table** (§Summary Table (L121–125)): for each method its model requirement, "Consistency If", estimator and primary strength; the doubly robust row reads "Either model correctly specified" and "Robust to misspecification, efficient".

### The code, chunk by chunk

The chapter has four R code fences, all executable `{r}` chunks (L16, L43, L75, L97), none labelled. No package version is stated anywhere in the file, and no chunk installs packages. Nothing on this page was obtained by running the code (ADR 0020, decision a). The only seed is `set.seed(42)` in chunk 1; every later chunk depends on `data`, which chunks 1 and 3 extend.

**Chunk 1: simulated data and the propensity model** (§Propensity Score Methods > chunk 1 (L16–39)). Loads `tidyverse` (L17), sets `set.seed(42)` (L19) and `n <- 2000` (L20). The design values (simulated illustration, seed 42):

- Covariates (L21–22): `x1 <- rnorm(n)`; `x2 <- rbinom(n,1,0.3)`.
- Propensity and treatment (L23–24): `e <- plogis(-0.5 + 0.8 * x1 - 0.4 * x2)`; `d <- rbinom(n,1,e)`.
- Outcome (L25): `y <- 3 + 2 * d + 1.2 * x1 - 0.5 * x2 + rnorm(n)`. Read from the code: the treatment term `2 * d` has no interaction, so every simulated unit's effect is 2, and the average effect over any subset of units, matched or weighted, is also 2.
- `data <- tibble(x1, x2, treatment = d, outcome = y)` (L26).
- Propensity model (L28–29): `ps_model <- glm(treatment ~ x1 + x2, data = data, family = binomial)` and `pscore` added with `predict(ps_model, type = "response")`. Read from the code: this logistic model has the same linear predictor terms as the generating `e` (L23).
- A density plot of `pscore` by treatment group, titled "Propensity Score by Treatment Group" (L31–33); the chunk ends with blank lines (L34–38).

**Chunk 2: nearest-neighbour matching** (§Propensity Score Methods > chunk 2 (L43–53)). `library(MatchIt)` (L44); `match_out <- matchit(treatment ~ x1 + x2, data = data, method = "nearest", ratio = 1)` (L45); `matched <- match.data(match_out)` (L46); `lm(outcome ~ treatment, data = matched)` and, for comparison, the same model on the unmatched `data` (L47–50), each with `summary()`; and `plot(match_out, type = "qq", interactive = FALSE)` (L51). The prose after it recommends `plot(match_out, type="jitter")` (L55), which the chunk does not call. No values in the source.

**Chunk 3: IPW by weighted regression** (§Inverse Probability Weighting (IPW) > chunk 3 (L75–81)). `library(survey)` (L76); `data$wt <- with(data, ifelse(treatment == 1, 1/pscore, 1/(1-pscore)))` (L77), the L64 weights; `design <- svydesign(ids = ~1, weights = ~wt, data = data)` (L78); `ipw_mod <- svyglm(outcome ~ treatment, design = design)` (L79); `summary(ipw_mod)` (L80). The chapter says "[t]he coefficient on **treatment** gives the IPW-estimated ATE" (L83; bold in the source). It then advises checking extreme weights with `summary(data_obs$wt)` and considering trimming (L83); no object `data_obs` is created anywhere in the file, and no chunk summarises or trims the weights. No values in the source.

**Chunk 4: the doubly robust estimate** (§Doubly Robust Estimators > chunk 4 (L97–105)).

- Outcome model (L98–100): `om_mod <- lm(outcome ~ treatment + x1 + x2, data = data)`; `mu1_hat` and `mu0_hat` from `predict(om_mod, newdata = transform(data, treatment = 1))` and `transform(data, treatment = 0)`. Read from the code: the model has the same terms as the generating `y` (L25).
- Estimate (L103): `dr_ate <- with(data, mean((treatment/pscore - (1-treatment)/(1-pscore))*(outcome - (treatment*mu1_hat + (1-treatment)*mu0_hat)) + mu1_hat - mu0_hat))`, printed at L104. Read from the code: for a treated unit the summand is `mu1_hat - mu0_hat` plus the residual from `mu1_hat` divided by `pscore`, and for a control unit `mu1_hat - mu0_hat` minus the residual from `mu0_hat` divided by `1 - pscore`, which is the L92 formula.
- The prose says the estimate is "consistent if either propensity or outcome model is correct" and that "[p]ractical use involves bootstrapping for variance" (L107); the chunk computes no variance and no bootstrap.

## Identification

The chapter names (§Propensity Score Methods (L6); §Integrative Interpretation (L115)):

- **Conditional ignorability**: $`Y(1),Y(0) \perp D \mid X`$ (L6); "ignorability" again at L115.
- **Overlap**: $`0 < e(x) < 1`$ (L6), with "stable overlap" for IPW (L73).
- **Model correctness**: listed with ignorability and overlap as the "core assumptions" each method "remains anchored in" (L115).

L2 uses "positivity" for the assumption propensity methods introduce. In the simulation, treatment depends only on `x1` and `x2` (L23–24), so ignorability given the two covariates holds by construction, and `plogis` keeps every propensity strictly between 0 and 1. The chapter does not name SUTVA, interference or unconfoundedness in this file; "consistency" appears only as the summary-table column "Consistency If" (L121), about estimators, not as an identifying assumption (searched L1–140 for "consistency", "SUTVA", "interference" and "unconfound").

## Results

The `.Rmd` holds no outputs, and no number on this page comes from running the code. The chapter states no numerical result for any of its estimates; its claims are qualitative and general: matching gives "the ATE among matched units" (L55), the weighted regression's coefficient gives "the IPW-estimated ATE" (L83), and `dr_ate` is "doubly robust" (L107). Against the design (simulated illustration, seed 42), each estimator targets a constant effect of 2 (L25). The data are simulated, and the chapter draws no clinical or substantive conclusion; this page draws none either (ADR 0020, decision f).

## Figures

No figure is extracted: the source is an `.Rmd` file with no rendered outputs (ADR 0020, decision d; precedent: the prose-only `## Figures` of [src-li-2024-sta640-ch01-introduction](src-li-2024-sta640-ch01-introduction.md)). The chunks would produce:

- Chunk 1 (L16–39): a `ggplot2` density plot of the estimated propensity score, coloured by treatment group, titled "Propensity Score by Treatment Group".
- Chunk 2 (L43–53): two printed `lm` summaries and a `MatchIt` QQ balance plot (`type = "qq"`).
- Chunk 3 (L75–81): a printed `svyglm` summary.
- Chunk 4 (L97–105): the printed value of `dr_ate`.

## Limitations

The chapter's own cautions, paraphrased:

- Propensity-score methods "introduce" positivity and model-correctness assumptions (L2).
- IPW depends on a correctly specified propensity score and stable overlap (L73); extreme weights should be checked and trimming considered (L83).
- Matching needs balance checks (L55); every method needs diagnostics, "such as balance checks after matching/IPW, weight summaries, and residual/outcome-model validation", before causal claims (L115).
- The doubly robust estimate needs bootstrapping for its variance (L107).

Recorded from the file itself (source-internal points, as printed):

- **The IPW formula is not a contrast.** As printed, L70 divides a weighted sum of all outcomes by the sum of all weights, which is a weighted mean outcome, not a difference between the treated and control groups; chunk 3 instead takes the treatment coefficient of a weighted regression (L79, L83).
- **Two estimator forms.** The "propensity score–adjusted estimator" at L11 is a difference of inverse-weighted sums divided by $`n`$; the IPW estimator at L70 is normalised by the sum of weights. The chapter does not say how they relate.
- **Both nuisance models match the generating model.** The propensity model (L28) and the outcome model (L98) have the same terms as the generating expressions (L23, L25), so chunk 4 does not exercise the case in which only one model is correct, which is what "doubly robust" (L89, L107) is about.
- **A constant effect.** With a homogeneous effect of 2 (L25), the matched-unit, weighted and doubly robust targets all equal 2, so the simulation cannot show any difference between "the ATE among matched units" (L55) and the population ATE.
- **Undefined object.** `summary(data_obs$wt)` (L83) refers to an object the file never creates; the weights are in `data$wt` (L77).
- **Steps described but not coded.** The jitter balance plot (L55), weight summaries and trimming (L83) and the bootstrap (L107) are recommended in prose; no chunk carries them out, and `dr_ate` is printed without a standard error.
- **Notation.** The text defines $`\hat m(D, X)`$ (L95) for a formula written with $`m_1`$ and $`m_0`$ without hats (L92).
- **Packages.** `tidyverse` (L17), `MatchIt` (L44) and `survey` (L76) are loaded where first used; no package version is stated.
- **Real-data check** (decision f): a search of the file for `lalonde`, `nhefs`, `url(`, `download`, `read.`, `read_`, `load(`, `fread` and `readRDS` found no hit, and the only `data(` is `match.data(match_out)` (L46); all data come from chunk 1's seeded draws.

## Connections

- [psm-vs-ipw](../comparisons/psm-vs-ipw.md): the vault's comparison of propensity-score matching and IPW, the first two of this chapter's three approaches.
- [ip-weighting](../methods/ip-weighting.md): the vault's IP weighting method page; this chapter's weights (L64) and weighted regression (chunk 3).
- [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) and [src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores](src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores.md): chapters of *Causal Inference: What If*, the book this chapter's reference list includes (L140).
- [src-afzali-2026-causal-inference-in-r-ch10-targeted-maximum-likelihood-estimation](src-afzali-2026-causal-inference-in-r-ch10-targeted-maximum-likelihood-estimation.md): chapter 10 of the same book returns to double robustness with TMLE; this chapter does not refer to it.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes): the chapter's conditional ignorability (L6).
- [positivity](../assumptions/positivity.md) (assumes): the chapter's overlap (L6) and positivity (L2).
- [ate-vs-att-vs-ato](../comparisons/ate-vs-att-vs-ato.md): the chapter calls the matched estimate "the ATE among matched units" (L55).

## Common confusions

- **Ignorability vs exchangeability vs unconfoundedness**: the chapter's assumption is "conditional ignorability" (L6) and it describes weighted groups as "exchangeable" (L61); the vault's page for this condition is conditional exchangeability.
- **Overlap vs positivity**: the chapter uses both words, "overlap" for $`0 < e(x) < 1`$ (L6) and "positivity" in its opening (L2).
- **"Consistency If" vs the consistency assumption**: the summary-table column (L121) is about estimator consistency, not the identifying assumption the vault calls consistency.
- **"ATE among matched units" vs the population ATE**: the chapter's own qualification (L55); in this simulation the two coincide because the effect is constant (L25).
- **Weighted mean vs weighted difference**: the printed IPW formula (L70) is a weighted mean; the code estimates a weighted difference (L79).
- **Doubly robust vs both models correct**: double robustness concerns consistency when only one model is correct (L89); in chunk 4 both are correct by construction (L23, L25, L28, L98).

## Quotes

> "Propensity score methods serve to emulate a randomized trial by balancing observed confounders across treatment groups." (§Propensity Score Methods (L6))

> "IPW estimates the ATE without explicit modeling of $`E[Y \mid D, X]`$, but hinge critically on correctly specified propensity scores and stable overlap." (§Inverse Probability Weighting (IPW) (L73))

> "Doubly robust estimators combine outcome modeling and propensity weighting so that estimation remains consistent if **either** model is correctly specified." (§Doubly Robust Estimators (L89))

> "However, each method remains anchored in core assumptions: **ignorability**, **overlap**, and **model correctness**." (§Integrative Interpretation (L115))

Code excerpts (short, verbatim; chunk locators as above):

> `y <- 3 + 2 * d + 1.2 * x1 - 0.5 * x2 + rnorm(n)` (§Propensity Score Methods > chunk 1 (L25))

> `data$wt <- with(data, ifelse(treatment == 1, 1/pscore, 1/(1-pscore)))` (§Inverse Probability Weighting (IPW) > chunk 3 (L77))

## Open Questions

- Is L70 meant to be a difference of weighted means between the treated and control groups, as the code estimates?
- Would the doubly robust demonstration be more informative with one nuisance model deliberately misspecified? The chapter does not try it.
- What does `data_obs` (L83) refer to?
- Which package versions does the code assume? None is stated.

## Personal Notes


<!--
Tier 1 light review, ingest 2026-11-16, claude(claude-opus-5-5): 8 questions -> 8/8 pass, 0 flagged.
Q1 source-grounding: yes. Every claim cites a line of 03-Weighting.Rmd; Connections cite existing vault pages by link.
Q2 out-of-source: yes. Statements marked "read from the code" or "read from the printed formula" follow from the file (the constant effect of 2, the matching model forms, the L70 weighted mean); no outside knowledge of MatchIt or survey defaults is used; the reference list is named, not checked.
Q3 term-drift: yes. Ignorability, overlap and positivity are mapped to the vault's conditional exchangeability and positivity pages; "Consistency If" is distinguished from the consistency assumption.
Q4 common confusions: yes. Six entries in ## Common confusions.
Q5 quantitative fidelity: yes. Every design value and line number re-read against the .Rmd; no run output is cited.
Q6 negation and qualification: yes. "if either model", "interpretable under the assumption of balance", "normally" kept; negative assertions carry their search scope.
Q7 causal vs associational: yes. "effect" means the effect built into the simulation; no substantive conclusion is drawn.
Q8 cross-page conflict: yes (no conflict with a canonical page found).
-->
