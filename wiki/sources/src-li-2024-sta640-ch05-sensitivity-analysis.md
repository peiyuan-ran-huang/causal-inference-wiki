---
title: "STA 640 — Chapter 5: Sensitivity analysis"
type: source
tags: [slides, STA640, fan-li, duke, sensitivity-analysis, unconfoundedness, unmeasured-confounding, E-value, bounding-factor, negative-controls, falsification-test]
created: 2026-06-25
last_updated: 2026-12-28
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-25
audited_by: opus-confirming-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-25
sources: [li2024sta640causalinference]
citation_key: li2024sta640causalinference
study_design: textbook-chapter
paradigm: Rubin
estimand: ATE
url: https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html
deck_chapter: "5"
deck_title: "Sensitivity Analysis"
deck_pages: 57
deck_authored: 2024-03-28
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-25 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-28, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html)

# STA 640 — Chapter 5: Sensitivity analysis

## TL;DR

Because **unconfoundedness is inherently untestable** (overlap is testable; balance should always be checked), prudent observational analysis asks how sensitive its conclusions are to a violation. The deck covers two families. **(1) Indirect assessment / falsification tests** — exploiting *extra* data: **multiple control groups** (a testable implication if an extended joint-independence assumption holds), **lagged outcomes** (a pre-treatment proxy for $`Y(0)`$ whose ATE should be zero — Crump et al., 2008; links to difference-in-differences), and **negative control outcomes (NCO)** known to be causally unaffected by treatment (Sofer et al., 2016), with **negative control exposures (NCE)** giving *double* negative controls that allow nonparametric identification of the ATE (Miao, Geng and Tchetgen, 2018; Shi et al., 2020). **(2) Sensitivity analysis** proper — assuming unconfoundedness *fails* in specific, interpretable ways and tracking the resulting bias. The lineage runs from the **Cornfield (1959)** smoking/lung-cancer argument (a genetic confounder would need $`\mathrm{RR} \geq \mathrm{RR}^{\text{obs}} \approx 9`$ — implausibly strong), to **Rosenbaum and Rubin (1983)**'s latent-binary-confounder model (assignment + outcome logistic models with fixed sensitivity parameters on a grid; requires extra untestable assumptions, one binary confounder, parametric models), to **Rosenbaum (2002) bounds** (one design-sensitivity parameter $`\Gamma`$ bounding the treatment–confounder odds ratio, no outcome model, originally via randomization inference on a matched sample), to the modern **Ding and VanderWeele (2014, 2016) bounding factor** — *assumption-free*, two interpretable parameters: $`\mathrm{RR}^{\text{true}}_{ZY} \geq \mathrm{RR}^{\text{obs}}_{ZY} / \mathrm{BF}`$ with $`\mathrm{BF} = \frac{\mathrm{RR}_{ZU}\,\mathrm{RR}_{UY}}{\mathrm{RR}_{ZU} + \mathrm{RR}_{UY} - 1}`$ (no binary-confounder, no-interaction, or null-only restrictions; the classical Cornfield conditions are special cases). This motivates the **E-value** (VanderWeele and Ding, 2017) — $`\text{E-value} = \mathrm{RR} + \sqrt{\mathrm{RR}(\mathrm{RR} - 1)}`$ (with $`\mathrm{RR} = \mathrm{RR}^{\text{obs}}`$) — the **minimum** strength of association an unmeasured confounder would need with **both** treatment and outcome to fully explain away the observed effect, requiring no choice of confounder and leaving plausibility to the reader.

## Background

This is Chapter 5 of STA 640 (Fan Li, Duke). Observational causal inference rests on two key assumptions: **overlap/positivity** (a statement about the *observed* data — **testable**) and **unconfoundedness** $`\{Y(1), Y(0)\} \perp\!\!\!\perp Z \mid X`$ (a statement about *unmeasured* data — **inherently untestable**, since the data are uninformative about $`Y(0)`$ for the treated and $`Y(1)`$ for the controls). Balance is not an assumption but is closely related to both and should always be checked. Sensitivity analysis dates to the **Hill–Fisher debate** on smoking and lung cancer and was first formalized by **Cornfield et al. (1959, JNCI)**.

## Methods

Notation: treatment/exposure $`Z`$ (used interchangeably with "exposure"), outcome $`Y`$, observed covariates $`X`$, unmeasured confounder $`U`$, propensity score $`e(X)`$.

### Assessing the assumptions (slides 2–5)

**Overlap** is detected by plotting covariate distributions by treatment group — but in high dimensions inspecting *marginal* pairs is not necessarily informative (each covariate can match across arms while the multivariate PS is 0 or 1), so inspect the **propensity-score distribution** in both groups (overlapping histograms); units outside the common support add much uncertainty. **Unconfoundedness** can be re-framed via **balance**: randomization balances both covariates *and* potential outcomes, and what we really want is to balance $`\Pr(Y(0) \mid Z=1)`$ vs. $`\Pr(Y(0) \mid Z=0)`$ — in practice covariate balance is used as a *proxy* for potential-outcome balance.

### Indirect assessment / falsification tests (slides 6–11)

- **Method 1 — multiple control groups.** With a three-valued group indicator $`T \in \{-1, 0, 1\}`$ (the deck's symbol; e.g. ineligibles / eligible non-participants / participants) and $`Z = \mathbf{1}\{T = 1\}`$, extending unconfoundedness to $`\{Y(0), Y(1)\} \perp\!\!\!\perp T \mid X`$ yields a **testable implication** among the two control groups, $`Y(0) \perp\!\!\!\perp \mathbf{1}\{T = 0\} \mid X`$ for $`T \in \{-1, 0\}`$ — though its bearing on unconfoundedness itself depends on a further untestable extension.
- **Method 2 — lagged outcomes** (Crump et al., 2008). A pre-treatment outcome $`Y_{\text{lag}}`$ can be considered a proxy for $`Y(0)`$, unaffected by treatment; if its ATE is zero in every subpopulation $`V = X \setminus Y_{\text{lag}}`$ (testing $`H_0: \mathbb{E}(Y_{\text{lag},z=1} - Y_{\text{lag},z=0} \mid V = v) = 0\ \forall v`$), unconfoundedness is plausible. Closely connected to **difference-in-differences**; examples in Mercatanti and Li (2014) and Li and Li (2019).
- **Method 3 — negative control outcomes (NCO)** (Sofer et al., 2016). Pick an outcome $`W = ZW(1) + (1-Z)W(0)`$ known *not* to be causally affected by treatment; unconfoundedness implies $`\{W(1), W(0)\} \perp\!\!\!\perp Z \mid X`$, which can be tested because $`\mathbb{E}[W(1) - W(0) \mid X] = 0`$ (a lagged outcome is a special case). Example: flu shot ($`Z`$), influenza hospitalization ($`Y`$), injury hospitalization ($`W`$) (Shi et al., 2020). A **negative control exposure (NCE)** is dual; a **double negative control** (NCO + NCE) allows **nonparametric identification** of the ATE (Miao, Geng and Tchetgen, 2018; Shi et al., 2020). All three are **falsification tests**.

### Rosenbaum–Rubin (1983) latent-confounder sensitivity (slides 12–22)

The Cornfield (1959) smoking/lung-cancer argument: Fisher proposed a common gene causing both; Cornfield showed that *if* so, the gene–smoking association must satisfy $`\mathrm{RR} \geq \mathrm{RR}^{\text{obs}} \approx 9`$ — too strong to be realistic, so the association is (largely) causal. **Rosenbaum and Rubin (1983, JRSS-B)** formalized this: assume treatment is *not* unconfounded given $`X`$ alone but *is* given $`X`$ and an unobserved **binary** $`U`$ ("latent unconfoundedness"), $`\Pr(Z \mid Y(0), Y(1), X, U) = \Pr(Z \mid X, U)`$. With a binary outcome, one categorical covariate (a PS subclass), and $`U \sim \text{Bern}(\pi)`$, posit an **assignment model** $`\operatorname{logit}\Pr(Z=1 \mid U) = \gamma + \alpha U`$ and an **outcome model** $`\operatorname{logit}\Pr(Y(z)=1 \mid U) = \beta_z + \delta_z U`$ (intercept $`\beta_z`$; the $`U`$-coefficient $`\delta_z`$ is the log odds-ratio between $`Y(z)`$ and $`U`$). The **sensitivity parameters** $`(\pi, \alpha, \delta_1, \delta_0)`$ ($`\alpha, \delta`$ often assumed constant across strata of $`X`$ or the PS, for parsimony) are *not identified* ($`U`$ unobserved); fix them on a **grid** of substantively plausible values, estimate the treatment effect at each, and assess how much conclusions vary; one can also find the boundary where the effect is "explained away." **Limitations:** needs extra untestable assumptions; one binary confounder (conclusions are *more* sensitive to binary than to (normal) continuous unobservables — Wang and Krieger, 2006); parametric models; much literature assumes no interaction (homogeneity) $`\delta_1 = \delta_0`$ (Lin et al., 1998; Imbens, 2003).

### Rosenbaum's bounds (slides 23–24)

Rosenbaum (2002) replaced the outcome model with a **single design-sensitivity parameter** $`\Gamma`$ bounding the treatment–confounder odds ratio, $`1/\Gamma \leq \frac{\Pr(Z=1 \mid U=1)/\Pr(Z=0 \mid U=1)}{\Pr(Z=1 \mid U=0)/\Pr(Z=0 \mid U=0)} \leq \Gamma`$. Starting from a **matched sample** (mimicking an experiment), the original randomization-inference version (Rosenbaum, 1987) permutes the assignment within matched sets and asks: at what $`\Gamma`$ does the randomization-test p-value flip between significant and non-significant? Later generalized to bound a given estimator over the $`\Gamma`$-range.

### Later advancements (slides 25–26)

Imbens (2003) re-expresses the RR1983 parameters via **partial $`R^2`$**; Cinelli and Hazlett (2020) extend omitted-variable-bias $`R^2`$ sensitivity; Ichino, Mealli and Nannicini (2008) specify the distribution of $`U`$ given $`Z`$ and $`Y`$ nonparametrically, then simulate $`U`$; Bayesian versions better propagate SA uncertainty (Dorie et al., 2016; Franks et al., 2020). Many techniques often need extra assumptions (single binary $`U`$, no treatment–confounder interaction, focus on the no-effect null).

### Ding–VanderWeele bounding factor (slides 27–42)

**Assumption-free** sensitivity analysis (Ding and VanderWeele, 2014, 2016, *Biometrika*; 2016 *Epidemiology*), sharpening Cornfield. With a binary outcome and two sensitivity parameters — the maximal **treatment–confounder** risk ratio $`\mathrm{RR}_{ZU}`$ and the maximal **confounder–outcome** risk ratio $`\mathrm{RR}_{UY}`$ — the **main result** is
```math
\mathrm{RR}^{\text{true}}_{ZY} \geq \frac{\mathrm{RR}^{\text{obs}}_{ZY}}{\mathrm{BF}}, \qquad \mathrm{BF} = \frac{\mathrm{RR}_{ZU} \times \mathrm{RR}_{UY}}{\mathrm{RR}_{ZU} + \mathrm{RR}_{UY} - 1}.
```
The **bounding factor** BF is the maximum relative amount by which confounding can reduce an observed RR; divide the point estimate and the CI limits by BF to get the most the confounder could move them toward the null (when $`\mathrm{RR}^{\text{obs}} > 1`$; *multiply* if $`< 1`$). **Properties:** holds without any assumption on the (nature/number of) confounders ($`U`$ may be a vector, with $`\mathrm{RR}_{ZU}, \mathrm{RR}_{UY}`$ the max over category pairs); no no-interaction restriction; not limited to explaining away; symmetric and monotone in its two arguments; $`\mathrm{BF} < \min(\mathrm{RR}_{ZU}, \mathrm{RR}_{UY})`$; $`\mathrm{BF} = 1`$ if either argument is 1; $`\approx \tfrac{1}{2}\max(\mathrm{RR}_{ZU}, \mathrm{RR}_{UY})`$ for strong confounding. The **classical Cornfield conditions** are special cases: $`\mathrm{RR}_{ZU} \geq \mathrm{RR}^{\text{obs}}`$ (Cornfield) and $`\mathrm{RR}_{UY} \geq \mathrm{RR}^{\text{obs}}`$ (Schlesselman) follow from the general $`\mathrm{BF} \geq \mathrm{RR}^{\text{obs}}/\mathrm{RR}^{\text{true}}`$ (to explain away, $`\mathrm{RR}^{\text{true}} = 1`$). A **stronger ("high-threshold") inequality**: to explain away, $`\max(\mathrm{RR}_{ZU}, \mathrm{RR}_{UY}) \geq \mathrm{RR}^{\text{obs}} + \sqrt{\mathrm{RR}^{\text{obs}}(\mathrm{RR}^{\text{obs}} - 1)}`$.

### E-value (slides 43–53)

The high-threshold inequality (setting $`\mathrm{RR}_{ZU} = \mathrm{RR}_{UY}`$) **motivates the E-value** (VanderWeele and Ding, 2017, *Annals of Internal Medicine* — among the most-cited statistics papers of the decade): the **minimum strength of association**, on the RR scale, an unmeasured confounder would need with **both** treatment and outcome to fully explain away the observed effect (conditional on measured covariates),
```math
\text{E-value} = \mathrm{RR} + \sqrt{\mathrm{RR}(\mathrm{RR} - 1)}, \qquad \mathrm{RR} = \mathrm{RR}^{\text{obs}}_{ZY}.
```
It needs no choice of confounder, merely reporting the required magnitude and leaving plausibility to the reader. A reporting **template** (slide 46): *"The observed risk ratio of (put your point estimate here) could be explained away by an unmeasured confounder that was associated with both the treatment and the outcome by a risk ratio of (put your E-value here)-fold each, above and beyond the measured confounders, but weaker confounding could not do so."* **Remarks:** a continuous robustness measure; the lowest possible value is 1 (no confounding needed); higher = more robust; computable for OR/HR/mean-difference via conversion to RR; depends on the **magnitude** of the association (cannot be made arbitrarily large by simply increasing the sample size, unlike a p-value), with a separate E-value for the CI limit (which depends on the sample size but is bounded by the association strength). Connects to **Bradford Hill's (1965)** first criterion, *strength* of association: larger effects need larger bounding factors / stronger confounding to explain away.

## Identification

Sensitivity analysis is, by design, about what happens **when identification fails**: unconfoundedness is the (untestable) identifying assumption, and these tools quantify the bias of the effect estimates under a violation rather than restoring identification. Two partial exceptions *do* concern identification: the **double negative control** design (NCO + NCE) **allows nonparametric identification** of the ATE despite unmeasured confounding (Miao, Geng and Tchetgen, 2018) by using proxies of $`U`$; and the **bounding factor** delivers a lower bound on the causal risk ratio given the two sensitivity parameters. Otherwise the deck's stance is the standing one: identification under unconfoundedness is *assumed*, and the question is robustness, not testability.

## Results

A teaching deck; the numbers are illustrative applications of the bounding factor / E-value.

- **Bounding-factor numerical examples (slide 36).** Observed $`\mathrm{RR}^{\text{obs}} = 2.1`$, 95% CI $`[1.4, 3.1]`$. *Example 1:* $`(\mathrm{RR}_{ZU}, \mathrm{RR}_{UY}) = (2, 2) \Rightarrow \mathrm{BF} = \frac{2 \times 2}{2 + 2 - 1} = 1.33`$; causal $`\mathrm{RR} > 2.1/1.33 = 1.58 > 1`$ and lower limit $`> 1.4/1.33 = 1.05 > 1`$ — **cannot explain away** the RR or its lower limit. *Example 2:* $`(2.5, 3.5) \Rightarrow \mathrm{BF} = \frac{2.5 \times 3.5}{2.5 + 3.5 - 1} = 1.75`$; causal $`\mathrm{RR} > 2.1/1.75 = 1.20 > 1`$ but lower limit $`> 1.4/1.75 = 0.8 < 1`$ — cannot explain away the point estimate, but the lower limit now crosses 1.
- **Bounding-factor table (slide 35).** BF as a function of $`(\mathrm{RR}_{ZU}, \mathrm{RR}_{UY})`$, each ranging over $`\{1.3, 1.5, 1.8, 2, 2.5, 3, 3.5, 4, 5\}`$; e.g. $`\mathrm{BF}(1.3, 1.3) = 1.06`$, $`\mathrm{BF}(2, 2) = 1.33`$, $`\mathrm{BF}(3, 3) = 1.80`$, $`\mathrm{BF}(5, 5) = 2.78`$.
- **Smoking and lung cancer (slide 41).** Hammond and Horn (1958) case-cohort study: $`\mathrm{RR}^{\text{obs}} = 10.73`$, 95% CI $`[8.02, 14.36]`$. Even with strong confounding $`(\mathrm{RR}_{ZU}, \mathrm{RR}_{UY}) = (10.73, 10.73)`$, $`\mathrm{BF} = \frac{10.73 \times 10.73}{10.73 + 10.73 - 1} = 5.63`$; causal $`\mathrm{RR} \geq 10.73/5.63 = 1.91 > 1`$ and lower limit $`\geq 8.02/5.63 = 1.42 > 1`$ — the smoking–lung-cancer association is robust.
- **E-value example (slide 47).** For $`\mathrm{RR}^{\text{obs}} = 3.9`$, $`\text{E-value} = 3.9 + \sqrt{3.9 \times (3.9 - 1)} = 7.26`$ — relatively strong confounding would be required to explain it away; if one of $`\mathrm{RR}_{ZU}, \mathrm{RR}_{UY}`$ is below the E-value the other must exceed it.

## Figures

> The pictures from the slides and labs of this lecture course are not shown in this public edition, because they are teaching material of the course and carry no open licence that we found. The captions are kept, and the originals can be seen through the [course page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html).

Some of the figure slides are noted: the Cornfield smoking-DAG schematic (slide 13); the RR1983 worked example (slide 21); the "(RR_ZU, RR_UY) to explain away" contour plot (slide 42; its axes/legend use the surface form RR_EU / RR_UD where the title and body use RR_ZU / RR_UY); and the E-value computation table (slide 48, "Table 1. Calculating the E-Value for Risk Ratios" — the CI / RR<1 conversion table; the reporting *template* is the text on slide 46). The numeric content (BF table, examples) is reproduced under §Results.

### Slide 13
*STA 640, Chapter 5, slide 13. Slide title: "Smoking and Lung Cancer: Revisited".* (figure not shown)

### Slide 17
*STA 640, Chapter 5, slide 17. Slide title: "Sensitivity analysis".* (figure not shown)

### Slide 42
*STA 640, Chapter 5, slide 42. Slide title: "($`RR_{ZU}`$, $`RR_{UY}`$) to explain away RR and Lower Conf. Limit".* (figure not shown)

## Limitations

- **Unconfoundedness is untestable.** No method *verifies* it; the falsification tests (multiple controls, lagged outcomes, negative controls) test *implications*, for multiple control groups under a *further* untestable assumption (slide 7), and sensitivity analysis is different from testing, more of an "insurance" check (slide 12).
- **Classical SA needs extra structure.** Rosenbaum–Rubin (1983) assumes a single **binary** confounder and parametric models; many later techniques often require a single binary confounder, **no treatment–confounder interaction**, or a focus on the no-effect null (slides 22, 26).
- **Binary-confounder pessimism.** Conclusions are *more* sensitive to a binary unobservable than to a (normal) continuous one (Wang and Krieger, 2006) — though the binary-confounder assumption is **not crucial** in the Ding–VanderWeele framework (slide 52).
- **Scale dependence.** With sensitivity parameters on the **risk-difference** scale the results depend on the number of categories of $`U`$ and become weaker with more — "not appropriate" for SA (Ding and VanderWeele, 2014); the parameters are put on the RR scale for both RR and RD (slide 53).
- **The E-value is a floor, not a verdict.** It reports the *minimum* required confounding; whether confounding of that magnitude is plausible is left to substantive judgement, and the E-value cannot certify the absence of bias.

## Connections

Companion vault pages already present:

- [src-haneuse-2019-e-value-unmeasured-confounding](src-haneuse-2019-e-value-unmeasured-confounding.md) — the **direct counterpart**: a dedicated treatment of the E-value (VanderWeele and Ding, 2017) for unmeasured confounding, whose formula $`\mathrm{RR} + \sqrt{\mathrm{RR}(\mathrm{RR} - 1)}`$ and interpretation this deck derives from the Ding–VanderWeele bounding factor.
- [src-li-2024-sta640-ch03-1-observational-outcome-regression](src-li-2024-sta640-ch03-1-observational-outcome-regression.md) — where unconfoundedness and overlap were introduced as the identifying assumptions this deck stress-tests.
- [src-li-2024-sta640-ch03-4-observational-ps-weighting](src-li-2024-sta640-ch03-4-observational-ps-weighting.md) (uses) — the propensity-score subclasses/strata that the RR1983 procedure conditions within.
- [src-li-2024-sta640-ch03-3-observational-stratification-matching](src-li-2024-sta640-ch03-3-observational-stratification-matching.md) — the matched sample that Rosenbaum's bounds (and the $`\Gamma`$ randomization-inference procedure) start from.
- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) — the confounding the entire deck guards against; negative-control and DiD connections tie to the *What If* treatment.

Forward-references in prose:

- Chapter 6.1 (instrumental variables) is the alternative route when unconfoundedness is implausible *and* a valid instrument exists; the lagged-outcome / negative-control material connects to difference-in-differences (Chapter 8) and proximal causal inference.

## Common confusions

Per CLAUDE.md § Disambiguation Dictionary (Tier 1 Q4):

- **Confounding vs selection bias** — the sensitivity analyses here target **confounding** by an *unmeasured* common cause $`U`$ (a backdoor path through $`U`$), distinct from selection/collider bias (which conditioning *creates*).
- **Identification vs estimation** — sensitivity analysis asks whether the *identifying assumption* (unconfoundedness) can fail enough to overturn the conclusion. The double-negative-control design is the one place that allows point identification despite unmeasured confounding.

Deck-internal distinctions worth flagging:

- **Testable vs untestable** — **overlap** is a property of the observed data (testable); **unconfoundedness** is about unobserved potential outcomes (untestable). Falsification tests check *implications*, not the assumption itself; the multiple-control-group test needs a further untestable extension (slide 7).
- **Bounding factor vs E-value** — the **BF** uses two chosen sensitivity parameters $`(\mathrm{RR}_{ZU}, \mathrm{RR}_{UY})`$ to bound the causal RR; the **E-value** inverts this to report the *single* minimum association (setting the two equal in the high-threshold inequality) needed to explain the effect away — no parameters chosen (slides 32, 44–45).
- **Negative control outcome vs exposure** — an **NCO** is an outcome the treatment cannot cause; an **NCE** is an exposure that cannot cause the outcome; their **combination** (double negative control) allows nonparametric identification of the ATE (slides 10–11).
- **Sensitivity analysis vs hypothesis testing** — SA is not a test of unconfoundedness (which is non-testable); it is an "insurance" robustness check that maps assumed violations to bias (slide 12).

## Quotes

> "Sensitivity is different from testing – unconfoundedness is intrinsically non-testable, more of a 'insurance' check." (slide 12)

> "The observed risk ratio of (put your point estimate here) could be explained away by an unmeasured confounder that was associated with both the treatment and the outcome by a risk ratio of (put your E-value here)-fold each, above and beyond the measured confounders, but weaker confounding could not do so." (slide 46, the E-value reporting template)

> "To explain away larger effects, we need larger bounding factors." / "To explain away larger effects, we need stronger confounding." (slide 51, two bullets on Bradford Hill's strength criterion)

## Open Questions

- **Sensitivity-parameter notation: $`\mathrm{RR}_{ZU}`$ vs $`\mathrm{RR}_{EU}`$.** The deck uses $`\mathrm{RR}_{ZU}`$ (treatment $`Z`$ – confounder $`U`$) and $`\mathrm{RR}_{UY}`$ (confounder $`U`$ – outcome $`Y`$) **consistently** across slides 28–31 (slide 28 only notes in prose that "exposure" and "treatment" are used interchangeably — the *symbol* stays $`\mathrm{RR}_{ZU}`$); the only deviation is the **slide-42 contour-plot axes/legend**, which label the axes $`\mathrm{RR}_{EU}`$ / $`\mathrm{RR}_{UD}`$ while the slide title uses $`\mathrm{RR}_{ZU}`$ / $`\mathrm{RR}_{UY}`$. This page standardizes on $`\mathrm{RR}_{ZU}`$ / $`\mathrm{RR}_{UY}`$, matching the main-result and example slides.
- **Estimand field set to `ATE`.** The deck assesses sensitivity of the **causal effect** on the **risk-ratio scale** ($`\mathrm{RR}^{\text{true}}_{ZY}`$, the causal RR); the underlying estimand is the ATE (no "causal RR" value exists in the schema `estimand` enum). `estimand: ATE` is retained, with the RR-scale focus noted; the bounding factor / E-value are explicitly RR-scale tools (with OR/HR conversions, slide 50).
- **Cornfield smoking RR locator.** The "$`\mathrm{RR} \geq \mathrm{RR}^{\text{obs}} \approx 9`$" figure is the *original* Cornfield (1959) smoking/lung-cancer illustration (slide 13); the later worked example (slide 41) uses the **Hammond and Horn (1958)** study with $`\mathrm{RR}^{\text{obs}} = 10.73`$ — two distinct smoking datasets, kept separate above.
- **Double-negative-control author name (Wang Miao).** The deck's slide-11 in-text shorthand "Wang et al. 2018" and reference list (slide 55) refer to **Wang Miao, Zhi Geng and Eric J. Tchetgen Tchetgen (2018, *Biometrika* 105:987–993)** — a Chinese name printed given-name-first, so the **surname is Miao** (given name Wang). The correct author-year is therefore **Miao, Geng and Tchetgen (2018)**, used throughout this page; an earlier draft mis-parsed "Wang" as a surname and listed a phantom second citation "Wang, Geng and Tchetgen (2018)" — collapsed here to the single correct entry. (The deck's separate confounding-bridge paper Miao, Shi and Tchetgen, 2018, arXiv:1808.04945, is a distinct work.)
- **In-text vs reference-list year discrepancies (deck-internal).** The deck is internally inconsistent on two years; this page follows the **reference-list** (and correct real-world) year: **Franks et al.** — slide-25 in-text says 2018, the reflist (slide 56) and the published *JASA* paper say **2020**; **Wang and Krieger** — slide-22 in-text says 2005, slide-52 in-text and the reflist say **2006**. Both reflist years are used above.
- **In-text reference completeness.** The deck's four reference slides (54–57) are extensive and the in-text citations (Cornfield 1959, Rosenbaum–Rubin 1983, Rosenbaum 1987/2004, Crump 2008, Sofer 2016, Shi 2020, Miao–Geng–Tchetgen 2018, Wang–Krieger 2006, Lin 1998, Imbens 2003, Cinelli–Hazlett 2020, Ichino 2008, Dorie 2016, Franks 2020, Ding–VanderWeele 2014/2016, VanderWeele–Ding 2017, Hammond–Horn 1958, Hill 1965) resolve to the reference list. **Rosenbaum (2002)** is cited in-text (the slide-14 "incomplete review" map and the Rosenbaum's-bounds slides 23–24) but has **no reference-list entry** — the reflist carries Rosenbaum 1987 and 2004 only. **Bross (1966, 1967)** and **Schlesselman (1978)** likewise appear in the slide-14 map and the Cornfield-conditions discussion but are not in the reference list; transcribed as given.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

