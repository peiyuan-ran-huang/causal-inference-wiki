---
title: "Random measurement error and regression dilution bias"
type: source
tags:
  - measurement-error
  - regression-dilution
  - attenuation
  - reliability-coefficient
  - bias
  - linear-regression
  - epidemiology
created: 2026-07-01
last_updated: 2026-12-27
status: cross-verified
sources:
  - hutcheon2010randommeasurementerror
citation_key: hutcheon2010randommeasurementerror
study_design: methods-paper
doi: 10.1136/bmj.c2289
audit_scope: facts-only
audited_on: 2026-07-01
audited_by: confirming-CI-audit-opus
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-07-01
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-07-01 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1136/bmj.c2289](https://doi.org/10.1136/bmj.c2289)

# Random measurement error and regression dilution bias

## TL;DR
Hutcheon, Chiolero & Hanley (*BMJ*, 2010), in a Research Methods & Reporting tutorial, use a simple hypothetical example to show that random measurement error biases regression estimates *differently depending on which variable carries the error*: random error in the **exposure (X)** attenuates (flattens) the regression slope towards the null — a phenomenon called attenuation or regression dilution bias — whereas random error in the **outcome (Y)** leaves the slope estimate essentially unchanged but inflates its standard error and widens confidence intervals, making a true association harder to detect. A key practical corollary: increasing sample size only makes an estimate with error in the exposure "more precisely wrong."

## Background
Random measurement error occurs when measurements fluctuate unpredictably around their true values, caused by imprecise measurement tools or true biological variability, or both (the paper's blood-pressure example: rounding error, plus diurnal / day-to-day variation, so a single reading may differ by an unpredictable amount from an individual's usual blood pressure). The authors distinguish it from **systematic** measurement error, where the error does not average out to zero after multiple measurements (measurements are consistently wrong in one direction — e.g., an improperly calibrated sphygmomanometer or wrong cuff size — and averaging repeated measurements does not help).

The paper's motivating problem: while the impact of systematic error is generally well appreciated, the impact of random error is often less well appreciated. Because the total random error averages out to zero, many people assume it has no effect on the estimate of the association between an exposure (risk factor) and an outcome (disease) obtained from a regression model. Others have observed that random error can bias the regression slope coefficient downwards towards the null — "a phenomenon known as attenuation or regression dilution bias." The authors state that in reality the estimate is attenuated by random error in some situations but remains unchanged in others; the article uses a simple example to show *when, to what extent, and why*, and how the effect differs according to whether the error is in the exposure or the outcome.

**Glossary of terms** (from the paper's own glossary — some entries quoted verbatim, others lightly condensed):
- **Random measurement error** — occurs when the recorded values of a study variable fluctuate randomly around the true values, such that some recorded values will be higher than the true values and other recorded values will be lower.
- **Linear regression model** — a statistical model used to evaluate the relation between one or more exposure variables and an outcome measured on a continuous scale; the linear relation between an exposure (X) and outcome (Y) is $`E(Y) = \beta_0 + \beta_1 X`$, where $`E(Y)`$ is the expected (average) value of Y, $`\beta_0`$ is the intercept, and $`\beta_1`$ is the slope.
- **Regression slope** — the slope of the line between an exposure and an outcome variable; its estimate is also referred to as the "beta coefficient estimate" or "slope coefficient estimate."
- **Regression dilution bias** — a statistical phenomenon whereby random measurement error in the values of an exposure variable (X) causes an attenuation or "flattening" of the slope of the line describing the relation between the exposure (X) and an outcome (Y) of interest.

## Methods
This is a **didactic methodological demonstration**, not a hypothesis-testing analysis of real data. For illustration the authors consider the simplistic case of a study in **four hypothetical individuals** assessing the association between the exposure **systolic blood pressure** and the outcome **left ventricular mass index (LVMI)** (elevated blood pressure being known to associate with a large LVMI). Both variables are first assumed measured without error and perfectly correlated, so all four observations fall on the regression line, giving a slope $`\beta`$ = 1.00 g/m²/mm Hg (detailed calculation in an online appendix on bmj.com, not reproduced in this PDF); i.e., for every 1 mm Hg difference in systolic blood pressure, LVMI is on average 1 g/m² higher.

Three arrangements are then compared, shown in the table (sections a/b/c) and Figure 1:
- **(a)** no error;
- **(b)** random error in the exposure X: ±10 or ±20 mm Hg;
- **(c)** random error in the outcome Y: ±10 or ±20 g/m².

The regression slope (and its standard error) is re-estimated in each arrangement and compared.

## Identification
This is a tutorial about **bias in an estimate of association**, not about causal identification; it does not invoke a causal-inference paradigm or a formal counterfactual estimand. Its logic is the statistical behaviour of the ordinary least-squares slope under measurement error, since the line is fitted by minimising the *vertical* distance between observations and their predicted values:
- Error that spreads observations along the **X axis** (exposure error) flattens the best-fit line to accommodate the increased horizontal spread → attenuation.
- Error that spreads observations along the **Y axis** (outcome error) adds to the residual (unexplained) variance without changing the expected slope → unchanged slope, larger standard error.

The paper's simple account holds under **non-differential** random error: the authors explicitly note that "[a]dditional bias beyond the effects of random measurement error can be introduced if the degree of random error differs according to case or control status (or exposed *v* unexposed status)" — this "differential" measurement error is treated elsewhere (their ref 13). They also note that error **correlated** between variables (as was argued might occur between 24-hour sodium excretion and blood pressure in the Intersalt debate) breaks the simple correction and would produce highly inflated estimates of the association between the two. For error in the outcome, the paper works from the model $`Y = \beta_0 + \beta X + \varepsilon`$ (equation 1); replacing Y with the error-prone $`Y^* = Y + \text{random error}`$ and rearranging yields $`Y^* = \beta_0 + \beta X + \varepsilon + \text{random error}`$ (equation 2), so the measurement error is simply added to the existing error term $`\varepsilon`$, inflating the unexplained variance (and hence the standard error of $`\beta`$) without biasing $`\beta`$ itself.

## Results
**Slope and standard error across the three arrangements** (from Figure 1 panel labels):
- No error: $`\beta`$ 1.00 (SE 0.00).
- Random error in **X** ±10 mm Hg: $`\beta`$ 0.71 (SE 0.31).
- Random error in **X** ±20 mm Hg: $`\beta`$ 0.38 (SE 0.34).
- Random error in **Y** ±10 g/m²: $`\beta`$ 1.00 (SE 0.45).
- Random error in **Y** ±20 g/m²: $`\beta`$ 1.00 (SE 0.89).

**Exposure (X) error — attenuation.** As measurement error in systolic blood pressure increases, observations spread further apart on the X axis. While the systolic blood pressure values without measurement error range from 120 to 160 mm Hg, the horizontal range increases to 100–170 mm Hg with ±20 mm Hg error; the vertical (Y-axis) range remains constant. The slope $`\beta`$ decreases from 1.00 to 0.71 g/m²/mm Hg with ±10 mm Hg random error, and to 0.38 g/m²/mm Hg with ±20 mm Hg random error. In an extreme case the spread could become so large that the best-fit line would be virtually flat — a complete attenuation of the association.

The extent of the bias in the error-prone slope $`\beta^*`$ (Figure 2) is:

```math
\beta^* = \beta \times \frac{\text{variance}(X)}{\text{variance}(X^*)} = \beta \times \frac{\text{variance (true X values)}}{\text{variance (true X values)} + \text{variance (random error)}} = \beta \times \frac{\text{variance in true X values}}{\text{variance in observed values}}
```

where $`X^*`$ is the observed (error-prone) exposure. The ratio of variation in error-free (true) X values to variation in the observed error-prone values is known as the **reliability coefficient, attenuation factor, or intra-class correlation**. Because the variation in observed values is greater than the variation in error-free values, this ratio is lower than 1, and $`\beta^*`$ is reduced in proportion — a typical case of regression dilution bias.

*Applied illustration (exposure error):* a well-known example is the underestimation of the association between usual blood pressure and cardiovascular disease; random measurement error in estimates of usual blood pressure (from a limited number of readings) may underestimate the relative risk of cardiovascular disease due to elevated blood pressure by **up to 60%**. This helps explain why cardiovascular risk is more strongly associated with 24-hour ambulatory blood pressure (many readings, less random error) than office blood pressure (fewer readings). Consistently, using home blood pressure measurements, the hazard ratio for cardiovascular disease was **1.020 per unit of mm Hg based on one measurement versus 1.035 per unit of mm Hg based on the average of eight measurements** (their ref 12).

**Outcome (Y) error — no attenuation, reduced precision.** When error-prone LVMI values are regressed on systolic blood pressure, the vertical distance between each observation and the regression line increases, but the slope minimising these distances is identical, so no attenuation occurs and the coefficient remains $`\beta`$ = 1.00 g/m²/mm Hg. The increased vertical distance is reflected instead in the standard errors around $`\beta`$, which increase from **0 with no measurement error, to 0.45 with ±10 g/m² error, and to 0.89 with ±20 g/m² error**. If a confidence interval is widened enough to include zero (for example, an estimate of the slope of 0.4 but with a 95% confidence interval from −0.1 to 0.9), the exposure would no longer be considered a statistically significant risk factor, even though the estimate of $`\beta`$ itself is not affected. In essence, random measurement error in the outcome variable makes a study **underpowered to detect a true effect of an exposure**. (Applied examples: ultrasound estimates of fetal weight are prone to a large degree of random error, ±10–15%; spirometry readings are also prone to substantial random error.)

The impact is not restricted to continuous outcomes — it also occurs for binary outcomes or survival times, and, if correlation is used, the correlation coefficient is reduced if random error occurs in **either** X or Y.

**Recommendations / correction.** The best strategy is to minimise random error at the design stage (more precise instruments or repeated measurements). With error in the **exposure**, increasing the sample size will *not* reduce the bias — it will only make estimates more precisely wrong. If the extent of error is known (via the reliability coefficient $`R`$ from internal validation studies or the literature), coefficients can be corrected for the expected downward bias, though such corrections rely on assumptions that may often not be met and are difficult to verify (the Intersalt de-attenuation debate is cited as illustrating the limitations of addressing measurement error at the analysis stage; corrections "may be better used for exploratory or sensitivity analyses"). With error in the **outcome**, researchers should increase the sample size or the number of measurements per subject to offset the lost precision. The increase in the number of subjects required can be estimated by the formula $`n/R`$, where $`n`$ is the sample size needed with error-free measurements and $`R`$ is the reliability coefficient — e.g., if 100 patients are required with error-free measurements, error-prone measurements with $`R`$ = 0.6 increase the requirement to $`n/R`$ = 100/0.6 = **167** patients. For increasing measurements per subject, the Spearman-Brown formula for stepped-up reliability can be used.

**Summary of the exposure-vs-outcome asymmetry** (the paper's central teaching):
- Random measurement error in the **exposure (X)** variable will bias the regression coefficient (slope) towards the null (regression dilution bias, attenuation).
- Random measurement error in the **outcome (Y)** variable will have minimal effect on the regression coefficient, but will decrease the precision of the estimate (increase the standard error).

## Figures

### Figure 1 (web print, p. 3)
![Figure 1](../source-figures/hutcheon-2010-random-measurement-error-regression-dilution/curated/fig-01-page-3.png)

*Figure 1. Effect of random measurement error on relation between systolic blood pressure (exposure) and left ventricular mass index (LVMI) (outcome).*

*Figure from Hutcheon et al. (2010), [original source](https://doi.org/10.1136/bmj.c2289). © its authors or publisher; not covered by this repository's licence.*

<!-- Figure 1 (multi-panel: (a) "No error" scatter with fitted line, β 1.00 (SE 0.00); (b) "Random error on X" ±10 mm Hg [β 0.71 (SE 0.31)] and ±20 mm Hg [β 0.38 (SE 0.34)], showing progressive flattening of the fitted line vs the true line; (c) "Random error on Y" ±10 g/m² [β 1.00 (SE 0.45)] and ±20 g/m² [β 1.00 (SE 0.89)], showing increased vertical scatter but unchanged slope). The key numeric values (β and SE for every panel, X-axis ranges) are transcribed verbatim into ## Results above. -->

### Figure 2 (web print, p. 4)
![Figure 2](../source-figures/hutcheon-2010-random-measurement-error-regression-dilution/curated/fig-02-page-4.png)

*Figure 2. Degree of bias in a regression slope in the presence of random measurement error in the exposure variable (X)*

*Figure from Hutcheon et al. (2010), [original source](https://doi.org/10.1136/bmj.c2289). © its authors or publisher; not covered by this repository's licence.*

<!-- Figure 2 (schematic of the attenuation formula: b* = b × variance(X)/variance(X*) = b × variance(true X)/[variance(true X) + variance(random error)] = b × variance in true X / variance in observed values, annotated "Observed slope", "True slope", "Variance you would like to measure", "Variance you actually measure"). The formula is transcribed into ## Results above, with β for the figure's b. -->

<!-- Unnumbered table ("Values of exposure variable systolic blood pressure and outcome variable left ventricular mass index (LVMI) with different degrees of random measurement error", sections a/b/c) is referenced in the source but rendered only as "View popup / View inline" links in this web-print PDF; its individual cell values were not available in the extracted pages. The derived slope/SE values (which the table underlies) are captured from the Figure 1 panels in ## Results. -->

## Limitations
The tutorial contains no formal limitations section (a Research Methods & Reporting didactic article). By design it uses a deliberately simplistic hypothetical example of four individuals to isolate the mechanism. The authors' own stated caveats concern the **analysis-stage correction** for regression dilution: such corrections "rely on assumptions that may often not be met and are difficult to verify"; the Intersalt de-attenuation controversy "serves to underline the limitations of addressing measurement error in the analysis stage of a study," because any correlation in the errors between variables "would produce highly inflated estimates" of the association between sodium and blood pressure; consequently these corrections "may be better used for exploratory or sensitivity analyses." The paper does not treat "differential" measurement error, whose impact it says is "described elsewhere" (their ref 13), and recommends the textbook of Carroll et al. for a comprehensive treatment (including measurement error in confounder variables).

## Connections
- [src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams](src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams.md) — Hernán & Robins' structural (causal-diagram) treatment of measurement bias; this paper gives the complementary regression / variance account of the same phenomenon (attenuation from exposure error) using ordinary least squares rather than DAGs.
- [src-hernan-2020-what-if-ch10-random-variability](src-hernan-2020-what-if-ch10-random-variability.md) — random variability and the meaning of statistical inference; connects to this paper's outcome-error result, where random error inflates the standard error and widens confidence intervals (a precision, not bias, effect). *(Somewhat broader link: Ch10 concerns sampling variability, whereas this paper concerns measurement error; the shared thread is random error inflating uncertainty of the estimate.)*

## Common confusions
- **Confounding vs Selection bias** (Disambiguation Dictionary) — regression dilution bias is a *third* structural mechanism, information / measurement bias, distinct from both. Confounding arises from a shared cause (an open backdoor path) and selection bias from conditioning on a shared effect (a collider); random measurement error arises from imprecise measurement tools or true biological variability, or both. This matters practically because the remedies differ, and because measurement error can bias in a *predictable direction* (random error in the exposure attenuates *towards the null*), whereas confounding can bias in either direction. The paper's central asymmetry is that exposure error attenuates the point estimate while outcome error only widens the confidence interval.
- **Estimand vs Estimator / Estimate** (Disambiguation Dictionary) — the paper implicitly turns on this three-way distinction: the true slope $`\beta`$ (the target parameter, i.e., the estimand) versus the error-prone slope $`\beta^*`$ that the naive least-squares *estimator* returns from error-prone data (its realised value, the *estimate*). Regression dilution means the naive estimator is *biased / inconsistent* for the estimand when the exposure is measured with error — the estimate $`\beta^*`$ = $`\beta \times R`$ systematically undershoots $`\beta`$ — so no increase in sample size closes the gap (the estimate becomes "more precisely wrong").

## Quotes
> "Regression dilution bias—A statistical phenomenon whereby random measurement error in the values of an exposure variable (X) causes an attenuation or 'flattening' of the slope of the line describing the relation between the exposure (X) and an outcome (Y) of interest" (p. 2 of 11).

> "Increasing sample size will help minimise the impact of measurement error in an outcome variable but will only make estimates more precisely wrong when the error is in an exposure variable" (Summary points, p. 1 of 11).

> "With random measurement error in the exposure (X) variable, increasing the sample size will not minimise the bias from random error. Increasing the sample size will only make the estimates more precisely wrong." (p. 6 of 11).

> "Random measurement error in the outcome variable (Y) will have minimal effect on the regression coefficient, but will decrease the precision of the estimate (that is, increase the standard error)." (p. 6 of 11).

## Open Questions
- The paper notes that de-attenuation corrections (using the reliability coefficient $`R`$) exist but rely on assumptions that are hard to verify, and that correlated errors can inflate corrected estimates (the Intersalt debate). When is analysis-stage correction for regression dilution appropriate, and when does it risk over-correction — and how does one detect correlation between the errors of two variables in practice?
- Regression dilution bias is foundational to instrumental-variable and Mendelian randomization reasoning (IV/MR estimators are, under their assumptions, robust to classical random error in the exposure). This paper does not discuss IV or MR; how does its regression / variance account relate to the IV correction of exposure measurement error? *(Cross-reference note by the ingesting agent — not a claim made in the source.)*

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

<!--
Tier 1 light review (2026-07-01):
Q1 source-grounding: yes — every claim traces to Hutcheon, Chiolero & Hanley 2010 (BMJ 340:c2289); no external sources introduced beyond the paper's own cited examples (which are attributed as the paper attributes them, e.g. HR 1.020 vs 1.035 = their ref 12).
Q2 out-of-source (no LLM filler): yes, with two explicitly-flagged exceptions confined to ## Connections and ## Open Questions: (a) the Ch9/Ch10 wiki cross-references are framed as wiki relationships, not paper claims; (b) the IV/MR remark in ## Open Questions is explicitly tagged "not a claim made in the source." The estimand/estimator mapping in ## Common confusions is my framing of the paper's own β-vs-β* distinction, labelled as such.
Q3 term-drift vs Disambiguation Dictionary: yes — "measurement error", "attenuation", "regression dilution bias", "bias towards the null", "confounding", "selection bias" used consistently with the dictionary; kept the paper's own random-vs-systematic distinction.
Q4 common-confusions cited: yes — TWO real Disambiguation rows cited (Confounding vs Selection bias; Estimand vs Estimator vs Estimate), both genuinely relevant.
Q5 quantitative fidelity: yes — all numbers verbatim from the rendered PDF page images (the pdftotext text layer was EMPTY — 0 lines — so every value was read from the pg-*.png renders): β 1.00/0.71/0.38 and SE 0.00/0.31/0.34 (X error); β 1.00 with SE 0.45/0.89 (Y error); SBP range 120-160 → 100-170 mm Hg; ±10/±20 mm Hg; ±10/±20 g/m²; ±10-15% ultrasound; up to 60%; HR 1.020 vs 1.035 per unit mm Hg; eight measurements; n/R = 100/0.6 = 167; R = 0.6; slope 0.4 with 95% CI −0.1 to 0.9; four hypothetical individuals. Attenuation formula and equations 1/2 transcribed verbatim.
Q6 negation/qualification fidelity: yes — "will not minimise", "only make ... more precisely wrong", "minimal effect", "does not average out to zero", "rely on assumptions that may often not be met", "may be better used for exploratory or sensitivity analyses", "non-differential"/"differential" scope restriction preserved.
Q7 causal vs associational language: yes — the paper predominantly uses "association", "risk factor", "relation between exposure and outcome"; preserved that register. Kept the paper's few stronger phrasings verbatim where present ("underpowered to detect a true effect of an exposure"; "causes an attenuation"). Did not upgrade any "associated with" to causal.
Q8 cross-page conflict with a canonical page: no — no existing page covers regression dilution / measurement error as its subject; What If Ch9 (measurement bias) is a consistent complementary treatment, not contradicted. No canonical page contradicted (all candidate neighbours are ai-verified, none canonical).
8/8 pass, 0 blocking; 2 out-of-source items proactively flagged and quarantined to Connections/Open Questions.

Five-question mantra:
- study_design = methods-paper: mantra-triggered (frontmatter classification). candidates = methods-paper / commentary / observational. authority = the article itself (BMJ "Research Methods & Reporting" section header, p.1). cheap check = read p.1 header + confirm no real-data hypothesis test (the example is four HYPOTHETICAL individuals). independence = the classification rests on the article's own section label + content, independent of the suggested value. confidence = high. It is a didactic methods tutorial, not an opinion/editorial (rules out commentary) and not a real-cohort analysis (rules out observational). Matches the task's suggested value.
- paradigm: OMITTED. candidates = Rubin / Pearl / Robins / hybrid / (none). The paper is classical regression / measurement-error statistics; it does not self-identify any causal-inference paradigm and makes no counterfactual or DAG argument. Per the mantra (no clean single answer) + Convention 2 (omit uncertain RECOMMENDED fields; paradigm is RECOMMENDED-not-REQUIRED for methods-paper post-MVI) the field is omitted rather than forced.
- estimand: OMITTED. The paper concerns a regression slope (a measure of association), not any causal estimand in the enum (ATE/ATT/LATE/…). No specific causal-estimand claim is made → omit.
- No author/school attribution or negative-existence claim requiring separate hedging (the IV/MR relationship is posed as an open question and explicitly tagged non-source, not asserted).
-->
