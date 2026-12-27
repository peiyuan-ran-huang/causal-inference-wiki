---
title: "Causal Inference in R — Chapter 12: Structural equation modeling"
type: source
tags: [textbook-chapter, afzali, causal-inference-in-r, SEM, structural-equation-modeling, mediation, latent-variable, measurement-model, lavaan, indirect-effect, R, simulation, code]
created: 2026-11-16
last_updated: 2026-11-16
status: draft
sources: [afzali2026causalinferenceinr]
citation_key: afzali2026causalinferenceinr
study_design: textbook-chapter
paradigm: Pearl
url: https://kamran-afzali.github.io/Bookdown_Causality/
source_commit: a17343fa22ca73210e2796a7d3d28a63033e5679
book_chapter: "12"
data_provenance: simulated
licence: unverified
drafted_by: claude(claude-opus-5-5)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://kamran-afzali.github.io/Bookdown_Causality/)

# Causal Inference in R — Chapter 12: Structural equation modeling

## TL;DR

Chapter 12 of Kamran Afzali's *Causal Inference in R* presents structural equation modeling (SEM) for mediation: a measurement model linking latent constructs to indicators, a structural model of linear equations among them, identification from the covariance structure, path diagrams, and indirect effects as products of path coefficients (§Introduction (L3–27)). Its R code (six executable `{r}` chunks) simulates 800 patients in a randomised exercise trial with `set.seed(456)`, three latent mediators (exercise, depression, adherence) each with three or four bounded indicators and an HbA1c-change outcome, fits a `lavaan` model with labelled paths and defined indirect and total effects, prints fit measures, draws a path diagram, builds a mediation table, compares a model without the direct path, bootstraps the indirect effects and computes reliability measures (§A Mediation Analysis: Physical Activity, Mental Health, and Diabetes Control (L29–379)). Every number in the chapter is a simulated illustration; the source holds no run outputs. Read from the code, the simulation has no direct effect of the intervention on the outcome, the code's `total_indirect` does not match the paths it declares, and at typical simulated values the depression items sit at their ceiling and the adherence items at their floor (see Limitations).

## Background

The chapter is chapter 12 of the 14 chapters of a bookdown book whose R Markdown sources were copied byte-identical from the author's repository at the evidence version recorded in `source_commit` (backlog entry `queue_order: 8`; `docs/adr/0020-rmd-chapter-source-ingest-adaptation.md`). The book key's year, 2026, is the repository's last-push date, not a stated publication date (ADR 0020, decision b). This page cites the `.Rmd` file only; the rendered website is not the evidence version.

The chapter opens with a diabetes prevention programme whose mechanism is unclear (§Introduction (L5)) and argues that regression "treats each relationship in isolation" (L7), while SEM estimates "multiple regression equations while explicitly modeling measurement error and unobservable latent constructs" (L9). The application is a simulated randomised exercise intervention in type 2 diabetes with depression and adherence as mediators (§A Mediation Analysis: Physical Activity, Mental Health, and Diabetes Control (L31, L119)). The clinical framing is illustrative.

The file has no reference list and no "Further Reading" section (searched L1–407 for "Reference" and "Further Reading": no hit), and the prose attributes no method to a named author.

**Paradigm and estimand note.** The chapter's apparatus is structural: simultaneous structural equations "where Greek letters represent causal effects" (L17), identification from the covariance structure (L23–25) and path diagrams with directed arrows (L27). It writes no potential outcomes and no do-operator (searched for "potential outcome", "counterfactual" and "do(": no hit). `paradigm: Pearl` is assigned on the structural-equation apparatus; `hybrid` is the alternative an audit may weigh, since the chapter's tradition is psychometric SEM rather than graphical causal models and it names no author or paradigm (mantra gate logged). No `estimand` is set: the chapter defines direct, indirect and total effects only as path coefficients and their products (L143–146, L161), not counterfactually, so none of `NDE`, `NIE`, `CDE` or `TCE` can be assigned from its text; the key is omitted under Convention 2.

## Methods

### The method as the chapter states it (prose, L13–27)

- **Measurement model** (§Introduction (L13–15)): indicators reflect a latent construct with error, $`Y_{ij} = \lambda_j \eta_i + \epsilon_{ij}`$ (L15), illustrated with depression items.
- **Structural model** (L17): for physical activity $`X`$, depression $`\eta_1`$, adherence $`\eta_2`$ and outcome $`Y`$: $`\eta_1 = \gamma_1 X + \zeta_1`$, $`\eta_2 = \beta_{21} \eta_1 + \gamma_2 X + \zeta_2`$ and $`Y = \beta_Y \eta_2 + \gamma_Y X + \epsilon_Y`$.
- **Simultaneous estimation** (L19): standard errors account for the interdependence of the equations.
- **Causal assumptions** (L21): correct specification of all relevant relationships and no omitted confounders "of the relationships we model", which is "considerably more demanding than in simple regression".
- **Identification** (L23–25): a model is identified when its parameters are uniquely determined by the observed covariances; overidentified models allow fit tests (L23); latent variables must be scaled "either by fixing one factor loading to one or by standardizing the latent variable variance" (L25); non-recursive models may need instrumental variables or exclusion restrictions (L25).
- **Path diagrams** (L27): exogenous and endogenous variables, directed arrows and curved double-headed arrows for covariances.
- **Indirect effects** (§A Mediation Analysis: Physical Activity, Mental Health, and Diabetes Control (L161)): "products of path coefficients along specific causal chains, with standard errors computed via the delta method".
- **Fit and measurement criteria stated** (L206, L327, L377): CFI and TLI above 0.95, RMSEA below 0.06, SRMR below 0.08; standardised loadings above 0.5 adequate and above 0.7 strong; omega above 0.7 and AVE above 0.5.

### The code, chunk by chunk

The chapter has six R code fences, all executable `{r}` chunks (L33, L121, L163, L208, L275, L329), none labelled. No package version is stated anywhere in the file. Chunk 1 installs `lavaan`, `semPlot`, `ggplot2` and `dplyr` when `requireNamespace` does not find them (L35–38). Nothing on this page was obtained by running the code (ADR 0020, decision a). The only seed is `set.seed(456)` in chunk 1 (L46); the bootstrap in chunk 5 sets no seed of its own.

**Chunk 1: simulated trial** (§A Mediation Analysis: Physical Activity, Mental Health, and Diabetes Control > chunk 1 (L33–117)). The design values (simulated illustration, seed 456):

- Baseline (L49–54): `n <- 800`; `age <- rnorm(n, 58, 10)`; `bmi <- rnorm(n, 32, 5)`; `baseline_hba1c <- rnorm(n, 8.2, 1.1)`.
- Randomisation (L57): `intervention <- rbinom(n, 1, 0.5)`.
- Latent constructs, commented "unobserved in practice" (L59–67): `exercise_level <- 0.8 * intervention + 0.15 * (40 - age) / 10 -` `0.1 * (bmi - 30) / 5 + rnorm(n, 0, 0.6)`; `depression <- 0.5 + 0.1 * bmi + 0.08 * baseline_hba1c -` `0.4 * exercise_level + rnorm(n, 0, 0.5)`; `adherence <- 0.6 - 0.45 * depression + 0.25 * exercise_level +` `rnorm(n, 0, 0.4)`.
- Outcome, "HbA1c change (negative = improvement)" (L69–71): `hba1c_change <- 0.3 - 0.25 * exercise_level - 0.35 * adherence -` `0.15 * depression + 0.08 * baseline_hba1c + rnorm(n, 0, 0.6)`.
- Indicators (L74–88), each clamped to its range with `pmax` and `pmin`: four depression items on 0–3 with weights 1, 0.9, 0.85 and 0.95; three exercise items on 0–5 with weights 1, 1.1 and 0.95; three adherence items on 0–4 with weights 1, 0.9 and 1.05; each with its own normal error.
- `sem_data` (L91–107) holds the intervention, the three baseline variables, the ten indicators and the outcome; group sizes and mean HbA1c change by arm are printed (L109–116).
- Read from the code: (a) `intervention` enters only `exercise_level` (L60); it is absent from the depression, adherence and outcome equations (L63–71), so in the simulation the intervention's direct paths to depression, adherence and the outcome are zero; (b) every latent and outcome equation has its own independent `rnorm` error, so the simulation has no unmeasured common cause of mediators and outcome; (c) the outcome equation subtracts `0.15 * depression` (L70–71), so in the generating model higher depression lowers the HbA1c change, which L69 codes as improvement; (d) at the simulated means of BMI (32) and baseline HbA1c (8.2) (L53–54), the depression term `0.5 + 0.1 * bmi + 0.08 * baseline_hba1c` already exceeds 3, the cap of every depression item (L75–78), and the exercise term lowers it by only 0.4 per unit of `exercise_level` (L64); latent adherence `0.6 - 0.45 * depression + 0.25 * exercise_level` is then negative, below the floor of 0 of every adherence item (L86–88). At typical values the depression items therefore sit at their cap and the adherence items at their floor; how many values are clamped cannot be read without running the code.

**Chunk 2: model specification and fit** (§A Mediation Analysis: Physical Activity, Mental Health, and Diabetes Control > chunk 2 (L121–157)).

- Measurement model (L125–127): `depression =~ dep_mood + dep_energy + dep_sleep + dep_worth`; `exercise =~ ex_frequency + ex_duration + ex_intensity`; `adherence =~ adh_medication + adh_monitoring + adh_diet`.
- Structural model (L130–134): `exercise ~ b1*intervention + age + bmi`; `depression ~ b2*exercise + b3*intervention + bmi + baseline_hba1c`; `adherence ~ b4*depression + b5*exercise + b6*intervention`; `hba1c_change ~ b7*exercise + b8*depression + b9*adherence +` `b10*intervention + baseline_hba1c`. The structural model contains every generating term plus the three intervention paths `b3`, `b6` and `b10`.
- Defined parameters (L137–146): `indirect_ex_dep := b2 * b8`; `indirect_ex_adh := b5 * b9`; `indirect_ex_dep_adh := b2 * b4 * b9`; `indirect_dep_adh := b4 * b9`; `total_indirect := b2*b8 + b5*b9 + b2*b4*b9 + (b2*b4 + b3)*b9 + b3*b8`; `total_effect := b10 + total_indirect`.
- Fit (L150–156): `sem(sem_model, data = sem_data,` with `fixed.x = FALSE` and `std.lv = FALSE`, then `summary(sem_fit, fit.measures = TRUE, standardized = TRUE, rsquare = TRUE)`.
- Read from the code, applying the chapter's own rule that an indirect effect is the product of the path coefficients along a chain (L161) to the paths declared at L130–134: the intervention's chains to `hba1c_change` are intervention → exercise → outcome (b1 × b7), → exercise → depression → outcome (b1 × b2 × b8), → exercise → adherence → outcome (b1 × b5 × b9), → exercise → depression → adherence → outcome (b1 × b2 × b4 × b9), → depression → outcome (`b3*b8`), → depression → adherence → outcome (b3 × b4 × b9) and → adherence → outcome (b6 × b9). `total_indirect` (L143) differs: its exercise terms lack the factor `b1`; `b2*b4*b9` appears twice (once alone and once inside `(b2*b4 + b3)*b9`); it contains b3 × b9, which is not a declared chain, in place of b3 × b4 × b9; and it contains neither b6 × b9 nor b1 × b7. `total_effect` (L146) and the proportion mediated (L264) inherit this expression.
- Read from the code, on scaling: the model string frees no loading and `std.lv = FALSE` is set (L152), while L159 says "[t]he first factor loading for each construct is freely estimated rather than fixed to one". By the chapter's own identification rule (L25), one of the two anchors is needed. Under lavaan's usual default the first loading is fixed to one when `std.lv = FALSE`; the file does not display this, so whether the prose or the code describes the fitted model is written here conditionally.

**Chunk 3: parameter tables and fit measures** (§A Mediation Analysis: Physical Activity, Mental Health, and Diabetes Control > chunk 3 (L163–204)). `parameterEstimates(sem_fit, standardized = TRUE)` (L165), split into structural paths (`op == "~"`), loadings (`op == "=~"`) and defined parameters (`op == ":="`), each printed with estimate, standard error, p-value and `std.all` (L169–183); `fitMeasures` for chi-square, df, p-value, CFI, TLI, RMSEA with its interval and SRMR (L186–189), printed with the thresholds "(good fit > 0.95)", "(good fit < 0.06)" and "(good fit < 0.08)" (L192–203).

**Chunk 4: path diagram, mediation table and proportion mediated** (§A Mediation Analysis: Physical Activity, Mental Health, and Diabetes Control > chunk 4 (L208–271)).

- `semPaths(sem_fit,` with `what = "std"` and `layout = "tree"` (L211–224).
- `mediation_summary` (L227–251) has six rows: "Exercise → Depression → HbA1c", "Exercise → Adherence → HbA1c", "Exercise → Depression → Adherence → HbA1c", "Intervention → Exercise → HbA1c (Direct)", "Intervention → All Mediators → HbA1c (Total Indirect)" and "Intervention → HbA1c (Total Effect)". Estimates come from `coef(sem_fit)[...]` for the defined parameters and from `coef(sem_fit)["b1"] * coef(sem_fit)["b7"]` for the fourth row (L235–240); standard errors from `params` for the defined parameters and, for the fourth row, `sqrt((coef(sem_fit)["b1"]^2 * vcov(sem_fit)["b7", "b7"]) +` `(coef(sem_fit)["b7"]^2 * vcov(sem_fit)["b1", "b1"]))` (L246–247), which has no covariance term. Intervals are the estimate plus or minus 1.96 standard errors and p-values `2 * pnorm(-abs(mediation_summary$Estimate / mediation_summary$SE))` (L253–255).
- Proportion mediated (L261–270): `direct_effect <- coef(sem_fit)["b10"]`, `prop_mediated <- total_indirect / total_effect`, printed times 100 with a "%" sign.
- Read from the code: (a) the row labelled "(Direct)" is the product b1 × b7, a chain through exercise, while the chapter's direct effect elsewhere is `b10` (L261); (b) the first three rows are chains that start at exercise, not at the intervention; (c) whether `coef(sem_fit)` returns the `:=` parameters is not shown in the file; if it returns only estimated parameters, those entries are missing.

**Chunk 5: restricted model and bootstrap** (§A Mediation Analysis: Physical Activity, Mental Health, and Diabetes Control > chunk 5 (L275–323)).

- `restricted_model` (L278–287) is the structural model without the intervention → outcome path; it is fitted with `fixed.x = FALSE` (L289) and compared with `anova(restricted_fit, sem_fit)` (L293).
- Decision rule (L296–302): if the `Pr(>Chisq)` value in the second row of `comparison` is below 0.05, print "Direct intervention effect is statistically necessary"; otherwise print "Measured mediators fully account for intervention effects" and "All benefits operate through exercise, depression, and adherence pathways".
- Bootstrap (L308–322): the full model refitted with `se = "bootstrap"` and `bootstrap = 1000`; percentile intervals (`boot.ci.type = "perc"`, `level = 0.95`) printed for defined parameters whose name contains "indirect", which includes `total_indirect`.
- Read from the code: the else branch reads a non-rejection as full mediation (L300–301); in the simulation the direct path is zero by construction (L60–71).

**Chunk 6: reliability** (§A Mediation Analysis: Physical Activity, Mental Health, and Diabetes Control > chunk 6 (L329–375)). A function `reliability_analysis` (L331–360) takes the standardised loadings of one factor; `sum_loadings` is assigned (L337) and not used afterwards; error variances are `1 - params[params$lhs == ind & params$op == "~~" &` `params$rhs == ind, "std.all"]^2` (L344–345); `omega <- sum_squared_loadings / (sum_squared_loadings + sum_error_vars)` (L349); `ave <- sum_squared_loadings / length(loadings)` (L352). The loop (L365–374) prints, per factor, the number of indicators, omega labelled "(Good)" above 0.7 and "(Adequate)" otherwise, AVE labelled "(Good)" above 0.5 and "(Below threshold)" otherwise, and the loadings. Read from the code: an omega at or below 0.7 is labelled "(Adequate)", whatever its value (L370). What `std.all` holds on the indicators' `~~` rows is not displayed in the file, so what the error-variance line computes is not asserted here.

## Identification

The chapter's causal conditions are correct specification and no unmeasured confounding of the modelled relationships (§Introduction (L21); §Clinical Interpretation and Limitations (L389, L393, L397)), plus identification of the covariance structure with an anchored latent scale (L23–25). It relies on randomisation for the intervention's effects and calls the mediator relationships "observational" (L119, L389). It also lists linearity (L391) and single-factor measurement without cross-loadings (L395). It does not name SUTVA, interference, positivity or exchangeability in this file, and "consistency" appears only as "internal consistency" of scales (L377) (searched L1–407 for "SUTVA", "interference", "positivity", "exchangeab" and "consistency").

In the simulation, the intervention is randomised (L57), the structural model contains every generating term (L60–71 against L130–134), and the mediators and outcome share no unmeasured cause (point (b) of chunk 1).

## Results

The `.Rmd` holds no outputs, and no number on this page comes from running the code. What the chapter states (simulated illustration, seed 456):

- "Approximately 60% of the total intervention effect operates through measured mediators—increased physical activity, reduced depressive symptoms, and improved treatment adherence—while the remaining 40% represents direct biological effects or unmeasured mechanisms such as improved insulin sensitivity and inflammatory modulation" (§Clinical Interpretation and Limitations (L383); the source's dashes kept). No printed output stands behind the 60% and 40%, and the simulation contains no direct intervention path (chunk 1, point (a)).
- "The most potent pathway operates through exercise reducing depression, which subsequently enhances medication adherence, ultimately improving glycemic control" and this chain "contributes substantially more to total effects than direct exercise effects on metabolism" (L385). In the generating code the chain's coefficients are 0.4, 0.45 and 0.35, each entering with a minus sign (L64, L66, L70), and the direct exercise → outcome coefficient is 0.25, also with a minus sign (L70).
- Patients without depression reduction "show attenuated intervention benefits" and the model "suggests heterogeneity in treatment response" (L385, L387); the simulation and the model are linear with no interaction term (L60–71, L130–134).
- The conclusion says the analysis "demonstrates how the method reveals that psychological mechanisms like depression reduction often contribute more substantially to intervention benefits than the direct biological effects typically emphasized in clinical research" (§Conclusion (L403)).

No clinical conclusion follows (ADR 0020, decision f).

## Figures

No figure is extracted: the source is an `.Rmd` file with no rendered outputs (ADR 0020, decision d; precedent: the prose-only `## Figures` of [src-li-2024-sta640-ch01-introduction](src-li-2024-sta640-ch01-introduction.md)). The chunks would produce:

- Chunk 1 (L33–117): console text (sample and arm summaries).
- Chunk 2 (L121–157): the `lavaan` model summary.
- Chunk 3 (L163–204): parameter tables and fit statistics.
- Chunk 4 (L208–271): a `semPaths` path diagram of standardised estimates in a tree layout (L211–224), then the mediation table and the proportion mediated.
- Chunk 5 (L275–323): the model comparison table, an interpretation line and bootstrap intervals.
- Chunk 6 (L329–375): per-factor reliability text.

## Limitations

The chapter's own limitations (§Clinical Interpretation and Limitations (L389–399)), paraphrased:

- Mediator-outcome relations are observational and may be confounded by factors such as health literacy, social support or genetic predispositions (L389); this is called "perhaps the most serious threat" (L393).
- Linearity may miss threshold or inverted-U relations; generalised SEM needs larger samples (L391).
- Indicators may cross-load; exploratory SEM is suggested (L395).
- Misspecification can bias estimates and give misleading fit statistics (L397).
- The chi-square test "typically rejects even well-fitting models in large samples" (L206).

Recorded from the file itself (source-internal points, as printed):

- **No direct intervention effect in the simulation.** The intervention enters only the exercise equation (L60), yet L383 reports a 40% direct share; no code prints that split.
- **`total_indirect` does not match the declared paths.** By the chapter's product-of-paths rule (L161), the expression at L143 lacks `b1` on the exercise chains, counts `b2*b4*b9` twice, uses b3 × b9 for b3 × b4 × b9, and omits b6 × b9 and b1 × b7 (see Methods, chunk 2); `total_effect` and the proportion mediated inherit this.
- **Exercise chains described as intervention chains.** L161 says `indirect_ex_dep := b2 * b8` "captures how much intervention effects on HbA1c change operate through the pathway of increasing exercise"; the product has no intervention → exercise factor.
- **A chain labelled "(Direct)".** The fourth row of the mediation table, "Intervention → Exercise → HbA1c (Direct)", is the product b1 × b7 (L231, L238).
- **Bounded indicators.** At typical simulated values the depression items are at their cap of 3 and the adherence items at their floor of 0 (chunk 1, point (d)).
- **Depression's sign in the outcome.** The outcome equation lowers HbA1c change as depression rises (L71), while the narrative has depression reduction improving glycemic control (L161, L385).
- **First loadings.** L159 says the first loadings are freely estimated; the code sets `std.lv = FALSE` and frees none (L125–127, L152), and L25 requires an anchor.
- **"Sensitivity analyses".** L389 refers to analyses "quantifying how strong unmeasured confounding would need to be"; the chunk headed "Sensitivity analysis" (L276) compares a model without the direct path and bootstraps intervals, and its else branch reads a non-rejection as full mediation (L300–301).
- **Programme and analysis.** The introduction and conclusion speak of a diabetes prevention programme with nutrition, exercise and stress components (L5, L403); the code simulates an exercise intervention in patients with type 2 diabetes (L31, L57, L119).
- **Real-data check** (decision f): a search of the file for `lalonde`, `nhefs`, `url(`, `download`, `read.`, `read_`, `load(`, `data(`, `fread` and `readRDS` found no hit; all data come from the seeded draws. No package version is stated (`sessionInfo` and `packageVersion` not found).

## Connections

- [mediator](../concepts/mediator.md): the vault's concept page for mediators; the chapter treats exercise, depression and adherence as mediators of the intervention (L31).
- [controlled-direct-effect](../estimands/controlled-direct-effect.md): a counterfactual direct-effect estimand; this chapter's direct effect is the path coefficient `b10` (L261), defined without counterfactuals.
- [confounder-vs-mediator-vs-collider](../comparisons/confounder-vs-mediator-vs-collider.md): the vault's comparison of variable roles; the chapter warns of unmeasured confounding of mediator-outcome relations (L389, L393).
- [src-afzali-2026-causal-inference-in-r-ch13-directed-acyclic-graphs](src-afzali-2026-causal-inference-in-r-ch13-directed-acyclic-graphs.md): the book's DAG chapter, which uses structural equations and the do-operator; this chapter uses path diagrams without a do-operator (L27).
- [src-afzali-2026-causal-inference-in-r-ch01-foundations-causal-statistical-analysis](src-afzali-2026-causal-inference-in-r-ch01-foundations-causal-statistical-analysis.md): the book's overview chapter, whose summary table lists SEM with the key assumptions "Correct structure, no unmeasured confounding" and the R tool `lavaan` (index.Rmd L90).

## Common confusions

- **Total effect vs direct effect**: the chapter's `total_effect` adds the direct path `b10` to `total_indirect` (L146); a direct effect is what remains once mediating paths are blocked (Disambiguation Dictionary, Total causal effect (TCE) vs Direct effect). The mediation table's "(Direct)" row is a mediated chain (L231, L238).
- **Path-coefficient direct effect vs natural or controlled direct effect**: the chapter defines direct and indirect effects as coefficients and their products (L143–146, L161) and does not use the natural/controlled distinction (searched for "natural" and "controlled direct": no hit) (Disambiguation Dictionary, NDE (natural direct effect) vs CDE (controlled direct effect)).
- **Mediator vs confounder**: depression and adherence are mediators of the intervention (L31, L119), but in the depression → adherence and adherence → outcome relations other variables can act as confounders, which the chapter names as the main threat (L389) (Disambiguation Dictionary, Mediator vs Confounder).
- **Randomised exposure vs observational mediators**: randomisation protects the intervention's effects on the mediators and the outcome, not the mediator-outcome relations (L119, L389).
- **Model fit vs causal validity**: good fit indices (L206) do not show that the causal structure is correct; the chapter says misspecified models can give "misleading fit statistics" (L397).

## Quotes

> "The method assumes we have correctly specified all relevant causal relationships and omitted no important confounders of the relationships we model." (§Introduction (L21))

> "Latent variables have no inherent scale, so we must anchor them either by fixing one factor loading to one or by standardizing the latent variable variance." (§Introduction (L25))

> "While intervention randomization ensures unconfounded effects on mediators, the mediator-outcome relationships remain observational and potentially confounded." (§Clinical Interpretation and Limitations (L389))

Code excerpts (short, verbatim; chunk locators as above):

> `total_indirect := b2*b8 + b5*b9 + b2*b4*b9 + (b2*b4 + b3)*b9 + b3*b8` (§A Mediation Analysis: Physical Activity, Mental Health, and Diabetes Control > chunk 2 (L143))

> `exercise ~ b1*intervention + age + bmi` (§A Mediation Analysis: Physical Activity, Mental Health, and Diabetes Control > chunk 2 (L130))

## Open Questions

- Should `total_indirect` (L143) be the sum of the intervention's declared chains, including `b1`, b6 × b9 and b1 × b7?
- Should the simulation include a direct intervention → outcome path, given the 60%/40% split stated at L383?
- Are the indicator caps (L75–88) meant to bind at the simulated means?
- Which package versions does the code assume? None is stated.

## Personal Notes


<!--
Tier 1 light review, ingest 2026-11-16, claude(claude-opus-5-5): 8 questions -> 8/8 pass, 0 flagged.
Q1 source-grounding: yes. Every claim cites a line of 12-SEM.Rmd; Connections cite existing vault pages by link; the ch01 row cites index.Rmd L90.
Q2 out-of-source: yes. "Read from the code" statements follow from the printed code and the chapter's own rules (product of path coefficients, L161; scale anchoring, L25): no intervention term outside the exercise equation, the total_indirect expansion, indicator caps against the generating means, the outcome's depression sign. Points that depend on lavaan behaviour the file does not display (first-loading default, coef() for := parameters, std.all on ~~ rows) are written conditionally or not asserted. Path products the chapter does not write are given in plain text, not as code spans.
Q3 term-drift: yes. Checked before commit against the Disambiguation Dictionary rows Total causal effect (TCE) vs Direct effect, NDE vs CDE and Mediator vs Confounder; the chapter's path-coefficient "direct", "indirect" and "total" effects are kept as the source's wording, with the distinguishing notes in ## Common confusions. No estimand key is set (effects defined only as coefficient products; Convention 2).
Q4 common confusions: yes. Five entries.
Q5 quantitative fidelity: yes. Every design value and line number re-read against the .Rmd; no run output is cited; the 60%/40% split is quoted as the chapter's statement with no output behind it; no share of clamped values is computed.
Q6 negation and qualification: yes. "perhaps the most serious threat", "potentially confounded", "cannot eliminate these concerns entirely" kept; negative assertions carry their search scope (L1-407, Python substring scan).
Q7 causal vs associational: yes. The chapter's causal reading of path coefficients is reported as the chapter's; no clinical conclusion is drawn.
Q8 cross-page conflict: yes (no conflict with a canonical page found).
-->
