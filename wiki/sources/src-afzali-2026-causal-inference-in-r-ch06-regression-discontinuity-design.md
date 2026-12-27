---
title: "Causal Inference in R — Chapter 6: Regression discontinuity design"
type: source
tags: [textbook-chapter, afzali, causal-inference-in-r, RDD, regression-discontinuity, sharp-RD, fuzzy-RD, running-variable, bandwidth, placebo-test, LATE, R, simulation, code]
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
book_chapter: "06"
data_provenance: simulated
licence: unverified
drafted_by: claude(claude-opus-5-5)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://kamran-afzali.github.io/Bookdown_Causality/)

# Causal Inference in R — Chapter 6: Regression discontinuity design

## TL;DR

Chapter 6 of Kamran Afzali's *Causal Inference in R* presents the regression discontinuity design (RDD): a treatment that switches at a known cutoff of a running variable, the effect at the cutoff $`\tau_{RDD} = \mathbb{E}[Y_i(1) - Y_i(0) | X_i = c]`$ as target, continuity of the potential-outcome means at the cutoff as the identifying assumption, sharp and fuzzy designs, and local polynomial estimation with a bandwidth (§Introduction (L3–52)). Its R code (four executable `{r}` chunks) simulates 2000 emergency patients with `set.seed(456)`, APACHE scores drawn uniformly between 10 and 20, sharp ICU admission at 15 and a binary 30-day mortality outcome with a stated effect of -0.15, then fits a linear model with an interaction on all observations, `rdrobust` at the true cutoff and at a placebo cutoff of 13, and draws a binned plot with fitted lines (§Healthcare Application: ICU Admission and Mortality (L54–238)). Every number in the chapter is a simulated illustration; the source holds no run outputs. Read from the code, the clamp of probabilities at zero means the drop in mortality probability built in at the cutoff cannot reach the stated 0.15 (see Limitations).

## Background

The chapter is chapter 6 of the 14 chapters of a bookdown book whose R Markdown sources were copied byte-identical from the author's repository at the evidence version recorded in `source_commit` (backlog entry `queue_order: 8`; `docs/adr/0020-rmd-chapter-source-ingest-adaptation.md`). The book key's year, 2026, is the repository's last-push date, not a stated publication date (ADR 0020, decision b). This page cites the `.Rmd` file only; the rendered website is not the evidence version.

The chapter calls itself "[t]his essay" (§Introduction (L7)). It motivates RDD with policy thresholds such as scholarship eligibility, diagnostic thresholds and firm size (L7), and applies it to "the causal effect of intensive care unit admission on 30-day mortality risk for emergency department patients" (§Healthcare Application: ICU Admission and Mortality > Scenario (L58)), with ICU admission "mandated for scores of 15 or higher" on the APACHE score (L60). The clinical framing is illustrative.

The chapter ends with its own reference list (§References (L270–275), four items): Lee and Lemieux (2010), Imbens and Kalyanaraman (2012), Calonico, Cattaneo and Titiunik (2014) and Cattaneo, Idrobo and Titiunik (2019). None was checked for this page, none is added to `sources:`, and the prose attributes no method to a named author.

**Paradigm and estimand note.** The chapter writes potential outcomes $`Y_i(1), Y_i(0)`$ in its estimand and continuity assumption (L23, L29) and draws no DAG. `paradigm: Rubin` is assigned on that notation; `hybrid` is the alternative an audit may weigh (mantra gate logged; the chapter names no paradigm). `estimand: LATE` follows the chapter's own wording, "[t]his local average treatment effect (LATE) applies specifically to units at the cutoff" (L39); the chapter's formal target is the effect at the cutoff (L23). Because that target is an average conditional on $`X_i = c`$ rather than a complier effect, `ATE` (at the cutoff) and `CATE` are alternatives an audit may weigh; the label is hedged, and `confidence_in_my_understanding` is set to `low` under the mantra rule (the estimand is a substance item).

## Methods

### The method as the chapter states it (prose, L5–52)

- **Sharp assignment** (§Introduction (L9–18)): $`D_i = 1`$ if $`X_i \geq c`$ and $`D_i = 0`$ if $`X_i < c`$ (L12–15), with $`c`$ the cutoff; in fuzzy RDD "the assignment rule creates jumps in treatment probability rather than certainty" (L18).
- **Estimand** (L20–24): $`\tau_{RDD} = \mathbb{E}[Y_i(1) - Y_i(0) | X_i = c]`$.
- **Identifying assumption** (L26–39): $`\mathbb{E}[Y_i(0) | X_i = x]`$ and $`\mathbb{E}[Y_i(1) | X_i = x]`$ are continuous at $`x = c`$ (L29); then $`\tau_{RDD} = \lim_{x \to c^+} \mathbb{E}[Y_i | X_i = x] - \lim_{x \to c^-} \mathbb{E}[Y_i | X_i = x]`$ (L35).
- **Sharp vs fuzzy** (L41): in a sharp design the probability of treatment jumps from 0 to 1; a fuzzy design needs "two-stage estimation similar to instrumental variables, where the cutoff serves as an instrument for treatment receipt", with the effect the ratio of the outcome jump to the treatment-probability jump, "analogous to the Wald estimator".
- **Estimation** (L44–46): a parametric approach with separate polynomials on each side and the effect as the treatment-indicator coefficient; a nonparametric approach with local linear regression, kernel weights and a bandwidth $`h`$; bandwidth choice as a bias-variance trade-off, using cross-validation or mean squared error criteria (L46).
- **Comparison** (> Comparison with Other Methods (L50–52)): IV needs exogenous instruments; difference-in-differences needs parallel trends and panel data; RDD needs "only continuity of potential outcomes" (L50) but gives only local identification (L52).
- **Diagnostics named** (§Healthcare Application: ICU Admission and Mortality > Assumptions and Validity (L64–66)): manipulation of scores as a threat (L64); density tests, continuity tests on predetermined covariates and placebo tests at false cutoffs (L66).

### The code, chunk by chunk

The chapter has four R code fences, all executable `{r}` chunks (L72, L123, L135, L147), none labelled. No package version is stated anywhere in the file. Chunk 1 installs `rdrobust`, `ggplot2` and `dplyr` when `requireNamespace` does not find them (L74–76). Nothing on this page was obtained by running the code (ADR 0020, decision a). The only seed is `set.seed(456)` in chunk 1 (L82); later chunks use no new random draws.

**Chunk 1: simulation and the parametric estimate** (§Healthcare Application: ICU Admission and Mortality > R Implementation > chunk 1 (L72–121)). Loads `rdrobust`, `ggplot2` and `dplyr` (L77–79), sets `set.seed(456)` (L82). The design values (simulated illustration, seed 456):

- `n <- 2000`, `cutoff <- 15` (L85–86).
- Running variable (L89): `apache_score <- runif(n, 10, 20)`.
- Treatment (L92): `icu_admission <- as.numeric(apache_score >= cutoff)`, a sharp design.
- Baseline risk (L95): `baseline_risk <- 0.1 + 0.03 * (apache_score - 15) + 0.001 * (apache_score - 15)^2`, commented as a "smooth function of APACHE score" (L94).
- Effect and outcome (L98–103): `true_effect <- -0.15`, commented "15 percentage point reduction" (L97); `mortality_prob <- baseline_risk + true_effect * icu_admission`; then `mortality_prob <- pmax(0, pmin(1, mortality_prob + rnorm(n, 0, 0.05)))` and `mortality <- rbinom(n, 1, mortality_prob)`.
- Data frame (L106–111) with `apache_score`, `icu_admission`, `mortality` and `centered_score = apache_score - cutoff`.
- Parametric model (L114–117), commented "Parametric estimation with local linear regression" (L113): `param_model <- lm(mortality ~ icu_admission + centered_score +` `I(centered_score * icu_admission), data = data)`; the `icu_admission` coefficient and its standard error are printed to four decimals (L119–120).
- Read from the code: (a) the parametric model uses all 2000 observations, with no bandwidth, and is linear on each side while `baseline_risk` has a quadratic term (L95); (b) at a score of 15, `baseline_risk` is 0.1 (L95), so `baseline_risk + true_effect` (0.1 plus -0.15) is negative for treated patients at the cutoff, and the `pmax(0, ...)` clamp (L102) sets every negative probability to 0; the drop in mortality probability at the cutoff therefore cannot reach 0.15 in the generated data, although the code comment (L97), the prose (L70, L242) and the printed "True effect" line (L233) all state -0.15; (c) only a sharp design is simulated; the fuzzy design of L41 and L250 is not coded.

**Chunk 2: nonparametric estimate** (§Healthcare Application: ICU Admission and Mortality > R Implementation > chunk 2 (L123–133)). `rd_result <- rdrobust(y = data$mortality, x = data$apache_score, c = cutoff)` with default settings (L125); `nonparam_effect` and `nonparam_se` take the row named `"Robust"` of `rd_result$coef` and `rd_result$se` (L126–127); `optimal_bandwidth <- rd_result$bws["h", "left"]` (L128). The estimate, the "Robust standard error" and the "Optimal bandwidth" are printed (L130–132). The file does not display the `rdrobust` object, so what the `"Robust"` row holds is not shown in the source.

**Chunk 3: placebo cutoff** (§Healthcare Application: ICU Admission and Mortality > R Implementation > chunk 3 (L135–145)). `false_cutoff <- 13` (L138); `placebo_result <- rdrobust(y = data$mortality, x = data$apache_score, c = false_cutoff)` on all observations (L139); the `"Robust"` estimate and standard error (L140–141); a two-sided normal p-value, `round(2 * (1 - pnorm(abs(placebo_effect / placebo_se))), 4)` (L144). Read from the code: the placebo uses the full sample, including treated patients from 15 upward, 2 points above the false cutoff; whether any of them enter the placebo estimate depends on the bandwidth `rdrobust` selects, which the file does not show (L242 says the bandwidth typically includes "observations within 1-3 units of the cutoff").

**Chunk 4: plot, results table and interpretation** (§Healthcare Application: ICU Admission and Mortality > R Implementation > chunk 4 (L147–238)).

- Fitted lines (L150–176): a grid `seq(10, 20, 0.1)`; `left_model` and `right_model` are linear fits of `mortality` on `centered_score` on each full side of the cutoff (L155–156); predictions with `se.fit = TRUE` and bands at `predicted` plus or minus `1.96 * plot_data$se` (L175–176).
- Binned means (L179–185): bins `round(apache_score * 2) / 2`, mean and `sd(mortality) / sqrt(n())` per bin, kept for bins 12 to 18.
- Plot `p1` (L188–214): points with ±1.96 standard-error bars, the two fitted lines and bands coloured "Control" and "Treatment", a dashed red line at the cutoff, the title "RDD: Effect of ICU Admission on 30-Day Mortality" and a label "ICU Cutoff" at `y = 0.25` (L210–212).
- Results table (L217–229): "Parametric", "Nonparametric" and "Placebo Test" with estimate, standard error and intervals at the estimate plus or minus 1.96 standard errors.
- Interpretation lines (L232–237): the true effect with "(15 percentage point reduction)", then each estimate as `round(abs(param_effect) * 100, 1)` (and likewise for the nonparametric estimate) followed by "percentage point reduction in mortality". Read from the code: the absolute value means a positive estimate would also print as a "reduction".
- No values in the source.

## Identification

The chapter's identifying assumption is continuity of $`\mathbb{E}[Y_i(0) | X_i = x]`$ and $`\mathbb{E}[Y_i(1) | X_i = x]`$ at the cutoff (§Introduction (L26–39); repeated at L64), with manipulation of the running variable named as the threat (L64). For fuzzy designs it adds an exclusion restriction and monotonicity, "that crossing the cutoff never decreases treatment probability for any individual" (§Extensions and Robustness (L250)). It also writes "[t]he key insight: individuals near the cutoff are exchangeable" (L18). It does not name consistency, SUTVA, interference or positivity in this file (searched L1–275 for "consistency", "SUTVA", "interference" and "positivity": no hit).

In the simulation, assignment is sharp at 15 (L92), the running variable is drawn uniformly with no sorting (L89), and `baseline_risk` is continuous at the cutoff (L95); the simulated data contain no covariate other than the score (L106–111).

## Results

The `.Rmd` holds no outputs, and no number on this page comes from running the code. What the chapter states (simulated illustration, seed 456):

- The simulated data have "2000 emergency department patients with APACHE scores ranging from 10 to 20", and "[t]he true treatment effect is a 15 percentage point reduction in mortality risk for ICU patients at the cutoff" (§Healthcare Application: ICU Admission and Mortality > R Implementation (L70)).
- "The parametric and nonparametric estimates should approximate the true treatment effect of -0.15 if the design assumptions hold" (§Interpretation and Diagnostics (L242)).
- The `rdrobust` bandwidth is described as "typically including observations within 1-3 units of the cutoff" and nonparametric intervals as "often" wider (L242).
- On the density test: "In our simulation, the p-value should exceed conventional significance levels since we generated random APACHE scores without manipulation" (L242). The code runs no density test (see Limitations).
- "Successful placebo tests show estimates close to zero with insignificant p-values" (L242).

No clinical conclusion follows (ADR 0020, decision f).

## Figures

No figure is extracted: the source is an `.Rmd` file with no rendered outputs (ADR 0020, decision d; precedent: the prose-only `## Figures` of [src-li-2024-sta640-ch01-introduction](src-li-2024-sta640-ch01-introduction.md)). The chunks would produce:

- Chunk 1 (L72–121): console text (the parametric estimate and standard error).
- Chunk 2 (L123–133): console text (the nonparametric estimate, standard error and bandwidth).
- Chunk 3 (L135–145): console text (the placebo estimate and p-value).
- Chunk 4 (L147–238): the plot "RDD: Effect of ICU Admission on 30-Day Mortality" (binned means for scores 12 to 18 with error bars, linear fits and bands on each side, a dashed line at 15), then the printed results table and interpretation lines.

## Limitations

The chapter's own limitations (§Limitations and Considerations (L254–260)), paraphrased:

- Identification is local to the cutoff; effects may vary along the running variable, so cutoff estimates may not represent population-wide effects (L254).
- Sample sizes can be large; the chapter says that "RDD typically requires 2-3 times larger samples than randomized experiments to achieve comparable precision" (L256), without a citation.
- Parametric implementations risk functional-form misspecification, higher-order polynomials can create spurious discontinuities, and nonparametric approaches need careful bandwidth choice and may suffer boundary bias (L258).
- Measurement error in the running variable and uncertainty about the cutoff complicate estimation and interpretation (L260).
- Robustness checks named (§Extensions and Robustness (L248)): bandwidth sensitivity, functional-form comparisons and donut RDD; extensions named (L246): multiple cutoffs, geographic RDD and dynamic RDD. None is coded.

Recorded from the file itself (source-internal points, as printed):

- **The built-in effect and the clamp.** The stated effect is -0.15 (L70, L97–98, L233, L242), but at the cutoff the untreated baseline is 0.1 (L95) and probabilities are clamped at 0 (L102), so the drop in mortality probability at the cutoff in the generated data cannot reach 0.15.
- **The density test is described but not run.** L242 describes the density test and its expected p-value in "our simulation", and L66 names density and covariate-continuity tests; the code contains no density test, and the simulated data contain no covariate to test (search for "rddensity", "DCdensity" and "McCrary": no hit).
- **Local linear regression on all data.** The parametric model is commented as local linear regression (L113) but uses every observation with no bandwidth (L114–115).
- **The placebo cutoff is 2 points from the true one.** The placebo at 13 (L138–139) uses data that include treated patients from 15 upward; whether they enter depends on a bandwidth the file does not show.
- **Absolute-value interpretation.** The interpretation lines print `abs` of each estimate as a "reduction" (L234–237).
- **Spatial variation wording.** The comparison section says RDD "identifies effects through spatial rather than temporal variation" (L50); the chapter's own example uses a severity score as running variable (L60), and geographic RDD appears only as an extension (L246).
- **Significance wording.** L242 speaks of "[a] significant test statistic" and "insignificant p-values"; the code prints only the placebo p-value.
- **Real-data check** (decision f): a search of the file for `lalonde`, `nhefs`, `url(`, `download`, `read.`, `read_`, `load(`, `data(`, `fread` and `readRDS` found no hit; all data come from the seeded draws. No package version is stated (`sessionInfo` and `packageVersion` not found).

## Connections

- [src-li-2024-sta640-ch07-regression-discontinuity](src-li-2024-sta640-ch07-regression-discontinuity.md): a source page on sharp and fuzzy regression discontinuity designs, the running variable and bandwidths.
- [src-margelyte-2024-hpv-vaccine-regression-discontinuity](src-margelyte-2024-hpv-vaccine-regression-discontinuity.md): an applied sharp regression discontinuity analysis in the vault.
- [src-hernan-2020-what-if-ch16-instrumental-variable-estimation](src-hernan-2020-what-if-ch16-instrumental-variable-estimation.md): What If chapter 16, whose page lists regression discontinuity designs among its topics; this chapter treats a fuzzy design as IV-like (L41, L250).
- [src-afzali-2026-causal-inference-in-r-ch05-instrumental-variables](src-afzali-2026-causal-inference-in-r-ch05-instrumental-variables.md): the book's IV chapter, whose Wald ratio the fuzzy-design ratio of L41 is said to be analogous to.
- [src-afzali-2026-causal-inference-in-r-ch01-foundations-causal-statistical-analysis](src-afzali-2026-causal-inference-in-r-ch01-foundations-causal-statistical-analysis.md): the book's overview chapter, whose summary table lists RDD with the key assumptions "Sharp cutoff, local randomization" and the R tools `rdrobust` and `rddtools` (index.Rmd L84).

## Common confusions

- **Effect at the cutoff vs population effect**: $`\tau_{RDD}`$ conditions on $`X_i = c`$ (L23), and the chapter stresses that it may not represent population-wide effects (L52, L254) (Disambiguation Dictionary, Conditional effect measure vs Marginal effect measure).
- **LATE at the cutoff vs LATE for compliers**: the chapter uses "local average treatment effect (LATE)" for the sharp-design effect at the cutoff (L39); in its IV chapter the LATE is the effect for compliers. Both are local, but the first is local in the running variable and the second in a compliance subgroup; the chapter's fuzzy design uses the cutoff as an instrument (L41).
- **Sharp vs fuzzy design**: in a sharp design the treatment probability jumps from 0 to 1 and the outcome jump is the effect; in a fuzzy design the outcome jump is divided by the treatment-probability jump (L41). The code simulates only a sharp design (L92).
- **Identification vs estimation**: continuity identifies the effect (L26–39); bandwidth, kernel and polynomial choices concern estimation (L44–46) (Disambiguation Dictionary, Identification vs Estimation).
- **Placebo cutoff vs density test vs covariate continuity**: three different checks (L66); the code runs only the first.

## Quotes

> "The key insight is that units with X values arbitrarily close to c are similar in all respects except treatment status, making the cutoff a source of quasi-random variation." (§Introduction (L9))

> "Bandwidth selection involves a bias-variance tradeoff." (§Introduction (L46))

> "Monotonicity assumes that crossing the cutoff never decreases treatment probability for any individual." (§Extensions and Robustness (L250))

Code excerpts (short, verbatim; chunk locators as above):

> `mortality_prob <- pmax(0, pmin(1, mortality_prob + rnorm(n, 0, 0.05)))` (§Healthcare Application: ICU Admission and Mortality > R Implementation > chunk 1 (L102))

> `rd_result <- rdrobust(y = data$mortality, x = data$apache_score, c = cutoff)` (§Healthcare Application: ICU Admission and Mortality > R Implementation > chunk 2 (L125))

## Open Questions

- Is the clamp at zero (L102) intended, given that it makes the effect at the cutoff smaller in magnitude than the stated -0.15?
- Should the density test described at L242 be added to the code?
- Which package versions does the code assume? None is stated.

## Personal Notes


<!--
Tier 1 light review, ingest 2026-11-16, claude(claude-opus-5-5): 8 questions -> 8/8 pass, 0 flagged.
Q1 source-grounding: yes. Every claim cites a line of 06-RDD.Rmd; Connections cite existing vault pages by link; the ch01 row cites index.Rmd L84.
Q2 out-of-source: yes. "Read from the code" statements follow from the printed code (all observations in the parametric model, the clamp at zero against a baseline of 0.1 at the cutoff, no density test, the placebo sample); what the rdrobust "Robust" row holds and which bandwidth it selects are not asserted, because the file does not display them.
Q3 term-drift: yes. Checked before commit against the Disambiguation Dictionary rows Conditional effect measure vs Marginal effect measure and Identification vs Estimation; the chapter's "LATE" for the effect at the cutoff (L39) is kept as the source's wording, with the distinguishing note in ## Common confusions.
Q4 common confusions: yes. Five entries.
Q5 quantitative fidelity: yes. Every design value and line number re-read against the .Rmd; no run output is cited; -0.15 is quoted as the code's parameter and the prose's stated truth.
Q6 negation and qualification: yes. "should approximate", "typically", "often", "only local identification" kept; negative assertions carry their search scope (L1-275, Python substring scan).
Q7 causal vs associational: yes. "effect" means the effect built into the simulation; no clinical conclusion is drawn.
Q8 cross-page conflict: yes (no conflict with a canonical page found).
-->
