---
title: "What If — Chapter 14: G-estimation of structural nested models"
type: source
tags: [textbook-chapter, hernan-robins, what-if, causal-inference, g-estimation, structural-nested-models, g-methods, rank-preservation, sensitivity-analysis, SNMM]
created: 2026-06-01
last_updated: 2026-12-24
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-09
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(GPT-6)
cross_model_verified_on: 2026-12-23
sources: [hernan2020causalinferencewhat]
citation_key: hernan2020causalinferencewhat
study_design: textbook-chapter
paradigm: Robins
estimand: ATE
url: https://miguelhernan.org/whatifbook
chapter_pages: "187-198"
chapter_pdf_pages: "1-12"
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-23 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-24, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://miguelhernan.org/whatifbook)

# What If — Chapter 14: G-estimation of structural nested models

## TL;DR

Chapter 14 introduces **g-estimation** — the third g-method of Part II, after IP weighting (Ch 12) and standardization / the parametric g-formula (Ch 13) — applied to the same NHEFS smoking-cessation/weight-gain example. G-estimation estimates the parameters of a **structural nested mean model** `E[Y^a − Y^{a=0} | A=a, L] = β₁a + β₂aL`, which models the conditional average causal effect within levels of `L` while leaving the intercept and main effect of `L` unspecified (hence *semiparametric*). The estimation trick exploits conditional exchangeability in a new form: because the counterfactual `Y^{a=0}` does not predict treatment `A` within levels of `L`, in the single-parameter model (no effect modification by `L`, so no `β₂aL` term), the coefficient `α₁` of a candidate `H(ψ†) = Y − ψ†A` in a correctly specified logistic model `logit Pr[A=1 | H(ψ†), L] = α₀ + α₁H(ψ†) + α₂L` equals zero **exactly when** `ψ† = ψ₁` (the true causal parameter). One searches over `ψ†` until `α₁ = 0`. Headline NHEFS estimate: smoking cessation raises weight by **3.4 kg (95% CI: 2.5, 4.5)**; with effect modification by baseline smoking intensity `V`, the two-parameter g-estimates were `β̂₁ = 2.86, β̂₂ = 0.03`. Structural nested models were first described by Robins (1994). The chapter also uses g-estimation's reliance on `α₁ = 0` to build a sensitivity analysis for unmeasured confounding (Fine Point 14.2).

## Background

Part II of *What If* answers one causal question — the average causal effect of smoking cessation (`A`) on weight gain (`Y`) — three times, with a different g-method each chapter. Ch 12 used **IP weighting** (model the treatment), Ch 13 used **standardization / the parametric g-formula** (model the outcome), and Ch 14 uses **g-estimation** (model a structural contrast). All three rest on the same NHEFS data: **1566** cigarette smokers aged 25–74 classified as treated `A = 1` (quit smoking) or untreated `A = 0`, with conditional exchangeability assumed given the `L` variables (sex, age, race, education, intensity and duration of smoking, physical activity in daily life, recreational exercise, weight) (p. 187).

The three methods are often collectively called **g-methods** because they were designed for **generalized treatment contrasts involving treatments that vary over time** (Part III); applying them to a time-fixed treatment in Part II "may then be overkill since there are alternative, simpler approaches", but the time-fixed setting lets the book "focus on their main features while avoiding the more complex issues described in Part III" (p. 187).

G-estimation is held until Part II — unlike IP weighting and standardization, which appeared nonparametrically in Part I — because "describing g-estimation is facilitated by the specification of a structural model, even if the model is saturated. Models whose parameters are estimated via g-estimation are known as **structural nested models**" (p. 187). The side margin attributes the class to **Robins (1994)** and notes the models are "'nested' when the treatment is time-varying. See Part III for an explanation" (p. 189).

The chapter distinguishes the **conditional** effect `E[Y^{a=1} | L] − E[Y^{a=0} | L]` that g-estimation targets within strata of `L` from the **marginal** (population) effect `E[Y^{a=1}] − E[Y^{a=0}]` (p. 187–188; the book also gives these two contrasts the superscript `c=0`, for no censoring. It leaves the superscript out in §14.2 and at the start of §14.3, uses it again where it discusses censoring on p. 190–191, and says on p. 191 that it omits it from there on). Estimating an effect in a subset of the population can be done via marginal structural models with product terms (Ch 12) or standardization restricted to that subset (Ch 13); g-estimation natively targets the within-`L` conditional contrast.

## Methods

G-estimation is built from two ingredients articulated in §14.2–14.3 and assembled in §14.5.

**(1) Exchangeability re-expressed as a treatment model (§14.2, p. 188).** Conditional exchangeability `Y^a ⫫ A | L` for a dichotomous treatment is equivalent to the statement that, within levels of `L`, the counterfactual `Y^{a=0}` does not predict treatment:

```math
\Pr[A=1 \mid Y^{a=0}, L] = \Pr[A=1 \mid L].
```

Equivalently, in the logistic model `logit Pr[A=1 | Y^{a=0}, L] = α₀ + α₁Y^{a=0} + α₂L`, the coefficient `α₁ = 0` under conditional exchangeability and a correctly specified model, "because `Y^{a=0}` does not predict `A` conditional on `L`" (p. 189). The catch is that `Y^{a=0}` is unobserved for the treated, so this model cannot be fit directly — yet it is the linchpin of the method.

**(2) The structural nested mean model (§14.3, p. 189).** The target is the conditional effect `E[Y^a − Y^{a=0} | L]`. Allowing effect modification by `L` and invoking conditional exchangeability (so the conditional effect is the same in treated and untreated), the model is written

```math
\mathrm{E}[Y^a - Y^{a=0} \mid A=a, L] = \beta_1 a + \beta_2 a L,
```

a **structural nested mean model**. It is **semiparametric**: it specifies neither an intercept `β₀` nor a main effect `β₃L`, because those terms cancel when differencing the two counterfactual means. Because they leave these terms unspecified, structural nested models "make fewer assumptions and can be more robust to model misspecification than the parametric g-formula" (p. 189). In the absence of effect modification the model collapses to the single-parameter form `E[Y^a − Y^{a=0} | A=a, L] = β₁a`.

**(3) Rank preservation as a pedagogical device (§14.4, p. 191–193).** To make g-estimation easy to derive, the chapter temporarily assumes an **(additive, conditional) rank-preserving structural model** `Y^a_i − Y^{a=0}_i = ψ₁a + ψ₂aL_i` that holds for every individual `i`, not just on average. Under this stronger assumption the individual causal effect for an individual with `L = l` is the constant `ψ₁ + ψ₂l`, and the structural parameters `ψ₁`, `ψ₂` coincide with the mean-model parameters `β₁`, `β₂` (so `ψ₁ = β₁`). The chapter says that for most treatments and outcomes rank preservation is "scientifically implausible" and that "none of the methods we consider in this book require rank preservation" (p. 192–193) — it is a scaffold for intuition, removed in §14.5's closing paragraphs.

**(4) The g-estimation algorithm (§14.5, p. 193–194).** Take the single-parameter rank-preserving model `Y^a − Y^{a=0} = ψ₁a`, rearranged as `Y^{a=0} = Y^a − ψ₁a`. By **consistency** the observed outcome `Y = Y^A`, so

```math
Y^{a=0} = Y - \psi_1 A.
```

For a candidate value `ψ†`, define the variable `H(ψ†) = Y − ψ†A`. Then `H(ψ†) = Y^{a=0}` if `ψ† = ψ₁`. Because (by ingredient 1) the true `Y^{a=0}` has coefficient `α₁ = 0` in `logit Pr[A=1 | H(ψ†), L] = α₀ + α₁H(ψ†) + α₂L`, one fits this logistic model across a grid of candidate `ψ†` and selects the `ψ†` whose fit gives an estimate of `α₁` closest to 0. The margin states the foundational caveat: **"G-estimation does not test whether conditional exchangeability holds; it assumes that conditional exchangeability holds"** (p. 194). Rosenbaum (1987) is credited with a version of this procedure for non-time-varying treatments (p. 194). The procedure is implemented in Program 14.2; the rank example in Program 14.1.

**(5) Two or more parameters (§14.6, p. 196–197).** Structural nested models, like marginal structural models, preserve the null: when the null hypothesis of no average causal effect is true, the model is never misspecified. The parametric g-formula has this property for time-fixed treatments and loses it in the time-varying setting (p. 196). With effect modification by a baseline covariate `V` (smoking intensity), the model `E[Y^a − Y^{a=0} | A=a, L] = β₁a + β₂aV` has `β† = (β†₁, β†₂)` and `H(β†) = Y − β†₁A − β†₂AV`. One can fit, for example, `logit Pr[A=1 | H(β†), L] = α₀ + α₁H(β†) + α₂H(β†)V + α₃L` and searches the two-dimensional grid for the combination making **both** `α₁ = 0` and `α₂ = 0` (the NHEFS two-parameter fit, with effect modification by smoking intensity, is Program 14.3). For linear mean models the estimator has a closed form (no grid search needed); for nonlinear models no closed form exists, but standard derivative-based techniques such as Newton-Raphson can be used; certain survival models (Ch 17) require a search because the estimating equation is non-differentiable. Technical Point 14.2 (p. 198) gives the estimating equation `Σ I[Cᵢ=0] W^C_i H_i(β†)(A_i − E[A|L_i]) q(L_i) = 0` and notes a **doubly robust** variant (consistent if either (i) the model for `E[H(β†)|L]` is correct, or (ii) both the models for `E[A|L]` and `Pr[C=1|A,L]` are correct): for the closed form of this estimator for the linear structural nested mean model with time-varying treatments the text points to Technical Point 21.6 and Robins (2000), while the structural-nested-mean-model class and the confidence-interval-minimizing `q(L)` function are due to Robins (1994).

This is not a TTE paper, so the 7-component target-trial protocol does not apply; the methodological structure above replaces it.

## Identification

G-estimation shares the standard identification conditions with the other g-methods (Ch 21, p. 277, names them for all three), but its relationship to **conditional exchangeability** is distinctive:

- **Conditional exchangeability** `Y^a ⫫ A | L` (p. 188) — the load-bearing assumption. G-estimation *operationalizes* it as `α₁ = 0` and then *assumes* it; it does not test it (p. 194). If exchangeability fails (unmeasured confounding), the true `α₁ ≠ 0` — a fact the chapter turns into a sensitivity analysis (Fine Point 14.2).
- **Positivity** — not named in this chapter. [Editorial note: Ch 21 lists it among the conditions under which it describes the three g-methods (p. 277) and adds that fitting an unsaturated structural nested mean model by g-estimation does not require it (p. 292, side margin).]
- **Consistency** — used directly in the algorithm to replace `Y^A` by the observed `Y` (p. 193); [Editorial note: the "multiple versions of treatment" caveat discussed in Ch 3 and Ch 13 applies implicitly — not stated in Ch 14.].
- **No selection bias / censoring adjustment.** In the presence of censoring the causal effect of interest is `E[Y^{a=1,c=0} − Y^{a=0,c=0} | A,L]`. G-estimation by itself adjusts for confounding but **not** for selection bias due to censoring; the chapter first builds a pseudo-population with nonstabilized censoring IP weights `W^C = 1/Pr[C=0|L,A]` (estimated in Ch 12), then applies g-estimation to the uncensored under the assumption that censored and uncensored are exchangeable given `L` (p. 190–191; margin note on p. 190 for the time-fixed exception). "Technically, IP weighting is not necessary to adjust for selection bias when using g-estimation with a time-fixed (as opposed to a time-varying) treatment that does not affect any variable in `L`, and an outcome measured at a single time point" (p. 190 margin). That is, if `Y^a ⫫ (A, C) | L`, as the chapter has been assuming, g-estimation can be applied to the uncensored without IP weights (same margin note).

Relation to marginal structural models (Fine Point 14.1, p. 190): a faux **semiparametric marginal structural mean model** `E[Y^a − Y^{a=0} | L] = β₁a + β₂aL` within levels of *all* confounders `L` (so the IP weights `SW^A(V)` equal 1) *is*, under conditional exchangeability, the structural nested mean model used in this chapter — linking the MSM (Ch 12) and SNM frameworks. If only the effects conditional on `V` are of interest, semiparametric marginal structural models are more robust than parametric ones when `V` is continuous or high-dimensional: a misspecified `β₀ + β₃V` may bias the estimates of the treatment effect even when `β₁a + β₂aV` is correct (p. 190).

## Results

Worked NHEFS example (smoking cessation `A` on weight gain `Y`):

- **Single-parameter model `E[Y^a − Y^{a=0} | A=a, L] = β₁a`** (no effect modification by `L`): the grid search fit **31 logistic models** for candidate values `ψ†` between **2.0 and 5.0 by increments of 0.1** (candidates `H(2.0), H(2.1), …, H(5.0)`), each adding `H(ψ†)` to the Ch-12 treatment model. The estimated `α̂₁` was closest to zero for `H(3.4)` and `H(3.5)`; a finer search located the minimum `α̂₁` (essentially zero) at `H(3.446)`. Thus the **g-estimate `ψ̂₁` of `ψ₁ = β₁` is 3.4 kg** (p. 194).
- **95% confidence interval: (2.5, 4.5)** (p. 194–195). It is obtained by **inverting the test** of `α₁ = 0`: the set of `ψ†` whose Wald-test P-value exceeds 0.05. The P-value was 1 (actually 0.998) at `ψ† = 3.446`, and was greater than 0.05 for `ψ†` between approximately 2.5 and 4.5. Because a robust variance estimator is used (owing to IP weighting for censoring), this interval is **conservative in large samples** (covers the truth *at least* 95% of the time); bootstrapping is offered as an alternative that, in large samples, gives a non-conservative and thus possibly narrower interval.
- **Two-parameter model `E[Y^a − Y^{a=0} | A=a, L] = β₁a + β₂aV`** (effect modification by baseline smoking intensity `V`): the g-estimates were **`β̂₁ = 2.86` and `β̂₂ = 0.03`** (p. 197). For the general model `E[Y^a − Y^{a=0} | A=a, L] = β₁a + a Σⱼ β₂ⱼLⱼ` (with `p+1` parameters; the book prints the left side as `E[Y^a − Y^{a=0}]`, without the condition), the average causal effect in the study population is `β₁ + (1/n) Σᵢ Σⱼ β₂ⱼL_{ij}` (p. 197).
- **Comparison anchor.** The companion MSM estimate (Ch 12) of the average causal effect was **3.5 kg (95% CI: 2.5, 4.5)** (p. 193); the chapter notes this average effect "is agnostic as to whether rank preservation of individual causal effects holds."
- **Rank illustration** (p. 191): ranking individuals by observed `Y`, subject **23522** is ranked first (weight gain **48.5 kg**), individual **6928** second (**47.5 kg**), and individual **23321** last (**−41.3 kg**).

**Sensitivity analysis for unmeasured confounding** (Fine Point 14.2, p. 195): because g-estimation rests on `α₁ = 0` *if* conditional exchangeability holds, one can instead posit a *known nonzero* magnitude of nonexchangeability — e.g., test whether `α₁ = 0.1` rather than `α₁ = 0` — and re-run g-estimation under a range of `α₁` values, plotting the effect estimate against assumed confounding. One practical problem is how to quantify the unmeasured confounding on the `α₁` scale; Robins, Rotnitzky, and Scharfstein (1999) give technical details.

## Figures

> The figures of this book are not shown in this public edition, out of respect for the copyright of its authors and publisher. The captions are kept, and the figures can be seen in [the book itself](https://miguelhernan.org/whatifbook).

> **Caption provenance** — The source figures in *What If* carry only a bare label (e.g., "Figure 16.1"), with no descriptive caption. Where the italicized text under a figure below goes beyond that label, it is an **editorial description** composed from the diagram and the surrounding body text to aid understanding — not a verbatim source caption. The "Source:" line records where the figure is located in the book.

### Figure 14.1 (page 6)
*Additive rank preservation within a stratum `L = l`: the distributions of the counterfactual outcomes `Y^{a=0}` (left curve) and `Y^{a=1}` (right curve); the upper/lower dot-pairs show individuals `i` and `j` each shifting rightward by the same amount `ψ₁ + ψ₂l`, so their rank order is preserved. [Caption matched via page-adjacency heuristic and verified against the source.] Source: Hernán & Robins (2020), What If, Ch 14, p. 192.* (figure not shown)

### Figure 14.2 (page 6)
*Additive rank preservation within a different stratum `L = l′` (individuals `p` and `q`); the counterfactual distributions differ from those in Figure 14.1 — the mean of `Y^{a=0}` lies further right — so on average individuals in stratum `l` gain less weight under no cessation than those in stratum `l′`, while the within-stratum shift `ψ₁ + ψ₂l′` is still common to all. Source: Hernán & Robins (2020), What If, Ch 14, p. 192.* (figure not shown)

### Figure 14.3 (page 6)
*What reality may look like, without rank preservation: the shift from `Y^{a=0}` to `Y^{a=1}` varies across individuals `i` and `j` who share the same covariate values `L`, and ranks are not preserved (the outcome for `i` is less than for `j` when `a = 0` but not when `a = 1`). Source: Hernán & Robins (2020), What If, Ch 14, p. 192.* (figure not shown)

## Limitations

Stated and structural caveats from the chapter:

1. **Rank preservation is implausible for most treatments and outcomes** (p. 192–193). Additive conditional rank preservation requires the treatment effect to be identical for every individual with the same `L` — "scientifically implausible" because susceptibility to smoking cessation varies "genetically or otherwise" even within covariate strata. The chapter stresses that g-estimation of the *mean* model does **not** require rank preservation; it is used only as a derivation aid. The g-estimation algorithm "only requires that `H(β₁)` and `Y^{a=0}` have the same conditional mean given `L`" (p. 195–196).
2. **Misspecification under unmodeled effect modification** (§14.6, p. 196). A single-parameter structural nested model with no product term `β₂aL` assumes the effect is constant across strata of `L`; if there is effect modification by some component `V` of `L` and the product term is omitted, the structural model is misspecified and the causal inferences will be wrong. Unlike the saturated marginal structural model `E[Y^a] = β₀ + β₁a`, structural nested models estimate the effect *within* levels of `L`, so "[o]mitting product terms in structural nested models when there is effect modification will generally lead to bias due to model misspecification."
3. **Requires a correctly specified treatment model.** The logistic model for `Pr[A=1 | H(ψ†), L]` must be correct for the `α₁ = 0` selection rule to identify `ψ₁`; this is the same modeling burden as IP weighting's denominator model (the models are "exactly like the one used to estimate the denominator of the IP weights in Chapter 12," apart from the added `H(ψ†)`, p. 194). The doubly robust estimating-equation variant (Technical Point 14.2) relaxes this single-model requirement: consistency holds if either (i) the outcome model `E[H(β†)|L]` is correct, or (ii) both the treatment model `E[A|L]` and the censoring model `Pr[C=1|A,L]` are correct (the precise two-condition structure stated in §Methods).
4. **Conditional exchangeability is assumed, not tested** (p. 194). With unmeasured confounding `α₁` is not zero and g-estimation as described in the main text cannot be applied; Fine Point 14.2 (p. 195) uses this for a sensitivity analysis.
5. **Outcome-type restrictions on the multiplicative/logistic variants** (Technical Point 14.1, p. 191): structural nested logistic models are non-collapsible and do not generalize easily to time-varying treatments; for a binary outcome, the multiplicative structural nested mean model shown there could originally be used only when the probability of `Y=1` was small in all strata of `L`; Richardson, Robins and Wang (2017) overcame this restriction, and Wang et al. (2022) generalized the models for rare binary outcomes to time-varying treatments.

## Connections

Wikilinks to related vault pages (typed-verb syntax per Convention 3 where the starter set fits; bare wikilinks otherwise; several targets are forward-looking and not yet authored):

Sister chapters (Part II g-methods triad):

- [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) — IP weighting & marginal structural models; g-estimation reuses Ch 12's treatment-model machinery, and Fine Point 14.1 shows that, under conditional exchangeability, a within-all-`L` semiparametric MSM *is* the structural nested mean model of this chapter
- [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md) — another g-method of Part II; the chapter contrasts the **semiparametric** structural nested model (agnostic about intercept/main-effect of `L`) with the **parametric** g-formula (fully specified outcome model)
- [src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores](src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores.md) — forward reference; Ch 14 closes by turning to "two methods that are arguably the most commonly used approaches to adjust for confounding: outcome regression and propensity scores"
- [src-hernan-2020-what-if-ch17-causal-survival-analysis](src-hernan-2020-what-if-ch17-causal-survival-analysis.md) — forward reference; certain structural nested models for survival outcomes require a search because the estimating equation is non-differentiable (§14.6)
- [src-hernan-2020-what-if-ch1-a-definition-of-causal-effect](src-hernan-2020-what-if-ch1-a-definition-of-causal-effect.md) — sharp null hypothesis (a special case of additive rank preservation, §14.4) and counterfactual foundations

Methods (forward-looking page stubs):

- [g-estimation](../methods/g-estimation.md) (uses) — primary method this chapter operationalizes
- [g-estimation](../methods/g-estimation.md) (uses) — the model class whose parameters g-estimation estimates (Robins 1994)
- [ip-weighting](../methods/ip-weighting.md) — used here to build the censoring pseudo-population before g-estimation
- [doubly-robust-estimation](../methods/doubly-robust-estimation.md) (uses) — Technical Point 14.2 doubly robust estimating equation

Identifying assumptions:

- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — re-expressed as `Pr[A=1 | Y^{a=0}, L] = Pr[A=1 | L]` (i.e., `α₁ = 0`), the operational core of g-estimation
- [positivity](../assumptions/positivity.md) (assumes) — not named in this chapter; see § Identification
- [consistency](../assumptions/consistency.md) (assumes) — used to substitute `Y` for `Y^A` in `H(ψ†) = Y − ψ†A`

Concepts / pitfalls:

- rank-preservation — additive, conditional-additive, and individual rank preservation (§14.4); the sharp null as a special case
- semiparametric-model — why structural nested models leave `β₀` and the main effect of `L` unspecified
- [model-misspecification](../pitfalls/model-misspecification.md) — omitting product terms under effect modification (§14.6)
- [conditional-exchangeability-cross-paradigm](../syntheses/conditional-exchangeability-cross-paradigm.md) — the cross-paradigm synthesis page; this chapter contributes the g-estimation operationalization `α₁ = 0`

## Common confusions

Three Disambiguation Dictionary rows apply directly, plus one confusion the chapter foregrounds that has no Dictionary row yet:

**Existing rows applied:**

- **Conditional effect measure vs Marginal effect measure** — the central framing of this chapter. Structural nested models (and g-estimation) estimate the **conditional** effect *within levels of `L`* (`E[Y^a − Y^{a=0} | L]`), whereas marginal structural models that do not condition on `V` estimate the **marginal/population** effect (those that condition on `V` estimate the effect within levels of `V`); §14.6 (p. 196) states it explicitly: "Marginal structural models that do not condition on `V` estimate the average causal effect in the population, whereas those that condition on `V` estimate the average causal effect within levels of `V`." The two coincide absent effect modification (and, on non-collapsible scales, can differ even then — Fine Point 4.3 / Technical Point 14.1).
- **Conditional exchangeability (Hernán-Robins) vs No unmeasured confounding (Rubin)** — §14.2 re-expresses conditional exchangeability `Y^a ⫫ A | L` as `Pr[A=1 | Y^{a=0}, L] = Pr[A=1 | L]`; this is the same identifying assumption as the other g-methods, operationally equivalent to Rubin's "no unmeasured confounding" (Disambiguation Dictionary synthesis — not stated in Ch 14 itself). Canonical page: [conditional-exchangeability](../assumptions/conditional-exchangeability.md).
- **Estimand vs Estimator vs Estimate** — the chapter cleanly separates the three: the **estimand** is `β₁` (the average causal effect parameter of the structural nested mean model), the **estimator** is the g-estimation grid-search/estimating-equation procedure, and the **estimate** is `3.4 kg` in this NHEFS sample. Reading "our g-estimate `ψ̂₁`" keeps the hat on the estimate, distinct from the parameter `ψ₁ = β₁`.

**Confusion surfaced by Ch 14, not yet a Dictionary row** (candidate for future expansion):

- **g-estimation vs g-formula vs g-computation** — Ch 13's margin (p. 181) warned that "g-computation" is "frequently confused with g-estimation"; Ch 14 is where the contrast becomes concrete. The **g-formula / g-computation** (Ch 13) models the *outcome* and standardizes; **g-estimation** (Ch 14) models a *structural contrast* and exploits the treatment model. They are different g-methods with different modelling assumptions — not synonyms. Strong candidate for a Disambiguation Dictionary row (would require a `vN` changelog entry per Convention 5). [Carried forward from the Ch 13 page's Open Questions.]

## Quotes

> "Models whose parameters are estimated via g-estimation are known as structural nested models. The three g-methods are based on different modeling assumptions." (p. 187)

> "Robins (1994) first described the class of structural nested models. These models are 'nested' when the treatment is time-varying. See Part III for an explanation." (p. 189, side margin)

> "Important: G-estimation does not test whether conditional exchangeability holds; it assumes that conditional exchangeability holds." (p. 194, side margin)

> "Because of the implausibility of rank preservation, one should not generally use methods for causal inference that rely on it. In fact none of the methods we consider in this book require rank preservation." (p. 193)

> "In our smoking cessation example, we first computed each individual's value of the 31 candidates `H(2.0), H(2.1), H(2.2), …H(4.9), and H(5.0)` … The parameter estimate `α̂₁` for `H(ψ†)` was closest to zero for values `H(3.4)` and `H(3.5)`. A finer search found that the minimum value of `α̂₁` (which was essentially zero) was for `H(3.446)`. Thus, our g-estimate `ψ̂₁` of the average causal effect `ψ₁ = β₁` of smoking cessation on weight gain is 3.4 kg." (p. 194)

> "As a result of leaving these parameters unspecified, structural nested models make fewer assumptions and can be more robust to model misspecification than the parametric g-formula." (p. 189)

## Open Questions

1. The **g-estimation vs g-formula vs g-computation** clarification (carried from the Ch 13 page and made concrete here) is the second textbook-canonical disambiguation surfaced across the Part II g-method chapters without a vault Disambiguation Dictionary row. Strong candidate for an addition at the next constitution amendment cycle (with a `vN` changelog entry per Convention 5).
2. The **doubly robust** structural-nested-mean-model estimator (Technical Point 14.2; Robins 1994, 2000) is stated as an estimating equation with a closed form for linear `γ(L;β)`, and connects to the AIPW/TMLE material introduced on the Ch 13 page. An authored `[[wiki/methods/doubly-robust-estimation]]` synthesis should unify the Ch 13 (plug-in / AIPW / TMLE) and Ch 14 (g-estimation estimating-equation) doubly-robust constructions, and foreground the shared "either model correct" guarantee.
3. The **sensitivity analysis for unmeasured confounding** (Fine Point 14.2) is one of the cleaner uses of an identifying-assumption-relaxation in *What If*; quantifying the `α₁` scale (Robins, Rotnitzky, Scharfstein 1999) is flagged as an open practical problem. Worth a `[[wiki/pitfalls/unmeasured-confounding]]` cross-reference and a methods page on sensitivity analysis.
4. **Multiplicative and logistic structural nested mean models** (Technical Point 14.1) are noted only briefly; their outcome-type restrictions (non-collapsibility of the logistic form; rare-binary requirement of the early multiplicative form, lifted by Richardson, Robins and Wang 2017; Wang et al. 2022) deserve their own page when the wiki's coverage of binary-outcome causal contrasts deepens.
5. The relationship between the **structural nested mean model** and the **semiparametric marginal structural mean model** (Fine Point 14.1) — that a within-all-`L` faux semiparametric MSM *is* the SNM of this chapter — is a unifying observation that a future `[[wiki/syntheses/]]` page tying Ch 12 and Ch 14 could develop.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-09: Figure-fidelity fixes from the vault-wide confirming audit (AI-side figure QC) — added a caption-provenance disclosure note (source figures are bare-label; the italic descriptions are editorial, not verbatim source captions). Substantive layer unchanged → status `audit-passed` preserved. Verification ladder: L3.
- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 5 fixes applied: (1) doubly robust variant now correctly states the two-condition structure (either E[H|L] correct, or both E[A|L] and Pr[C=1|A,L] correct); (2) "multiple versions of treatment" parenthetical replaced with editorial-note tag (not stated in Ch 14); (3) locator corrected from "p. 190 margin" to "p. 190–191; margin note for exception"; (4) Rubin equivalence in Common confusions marked as Disambiguation Dictionary synthesis; (5) restored dropped "that" in verbatim quote. 1 fix skipped (manifest attribution accent — no fix needed per vault convention). status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-10 — [residual-review]: confirming-audit cosmetic residual CH14-CONFIRM-R1 (single vs double quotes around "nested" in the second Quotes blockquote; PDF p. 189 margin uses double quotes) reviewed and ACCEPTED AS-IS — downgrading inner double quotes to single quotes inside a double-quoted blockquote is the established typographic nesting convention on this page (cf. the same phrase in `## Background`) and vault-wide (same convention explicitly accepted by the tobias-2021 confirming audit). No body change; `status` unchanged (`audit-passed`).
- 2026-06-12 — Cross-model check-triage-fix gate (`/cross-verify`, v2.4 `audit-passed → ai-verified`; verifier codex(gpt-5.5), single call, 3 rounds to converge — the cap). 4 genuine fidelity errors caught + fixed: (R1) §Limitations bullet 3 doubly-robust gloss "either the treatment model or the outcome model correct" dropped the censoring model — corrected to the precise two-condition structure (either `E[H(β†)|L]`, or both `E[A|L]` and `Pr[C=1|A,L]`; source p.198), matching the page's own §Methods; (R2) §Methods (3) rank preservation mislabelled `ψ₁` as "the individual effect" — the two-parameter rank-preserving model's individual effect is `ψ₁+ψ₂l` (source p.192: "ψ1 + ψ2l is the constant causal effect for all individuals with covariate values L = l"); rewrote to state `ψ₁+ψ₂l` and the `ψ=β` parameter coincidence; (R2) Quote 5 (p.194) restored two verbatim errors — dropped "estimate" ("The parameter estimate α̂₁") and the misplaced "= β₁" ("our g-estimate ψ̂₁ of the average causal effect ψ₁ = β₁ of smoking cessation"). Round 3 full re-run: VERDICT=CLEAN, all four fixes held; 0 confirmed → converged → promoted ai-verified. Quote 2 'nested' single-quote re-confirmed resolved-in-favour (nesting convention, per the 2026-06-10 entry above). Report: `_meta/audit-reports/2026-06-12-xmodel-hernan-2020-what-if-ch14-g-estimation-of-structural-nested-models.md`. Verification ladder: cross-model gate.
- 2026-06-21 [hardening-sweep]: clean (0 confirmed fidelity findings; F1/F2/F3 finders clean + main-agent multi-year-cite spot-check held — "Robins 1994, 2000" verified complete). (report _meta/audit-reports/2026-06-21-hardening-sweep-ch14-g-estimation.md)

</details>
