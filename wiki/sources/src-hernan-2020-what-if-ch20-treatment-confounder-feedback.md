---
title: "What If — Chapter 20: Treatment-confounder feedback"
type: source
tags: [textbook-chapter, hernan-robins, what-if, causal-inference, time-varying-treatment, treatment-confounder-feedback, g-methods, collider-bias, selection-bias, confounding, DAG, sequential-exchangeability, stratification, outcome-regression]
created: 2026-06-01
last_updated: 2026-12-23
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-10
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(GPT-6)
cross_model_verified_on: 2026-12-23
sources: [hernan2020causalinferencewhat]
citation_key: hernan2020causalinferencewhat
study_design: textbook-chapter
paradigm: hybrid
estimand: ATE
url: https://miguelhernan.org/whatifbook
chapter_pages: "267-275"
chapter_pdf_pages: "1-9"
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-23 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://miguelhernan.org/whatifbook)

# What If — Chapter 20: Treatment-confounder feedback

## TL;DR

Chapter 20 introduces **treatment-confounder feedback**, "a key problem in causal inference about time-varying treatments" (p. 267): when a time-varying confounder `L_k` both (i) affects subsequent treatment `A_k` and (ii) is itself affected by prior treatment `A_{k-1}` (or shares an unmeasured cause with it, p. 269, p. 272), traditional adjustment methods (stratification, outcome regression, matching) generally cannot validly estimate causal effects of time-varying treatment strategies, even when all confounders are measured and sequential exchangeability holds. Using a hypothetical sequentially randomized trial of **32,000** individuals with HIV with two time points, the chapter demonstrates that both unadjusted analysis (yielding a spurious `−13.3` difference) and stratification on `L_1` (yielding `−8` in every stratum) give non-null effect estimates when the true effect is zero. Stratification fails through **collider bias**: conditioning on `L_1` (caused by `A_0` and `U_1`) opens the noncausal path `A_0 → L_1 ← U_1 → Y`, inducing a spurious association between past treatment and the outcome (p. 271). The chapter concludes that g-methods are needed to appropriately adjust for time-varying confounders in the presence of treatment-confounder feedback (p. 274).

## Background

Part III of *What If* addresses causal inference for **time-varying treatments**. Chapter 19 introduced sequential exchangeability as a key identification condition; Chapter 20 now asks what happens when we try to *adjust* for time-varying confounders using traditional methods. The answer: treatment-confounder feedback means that "using traditional adjustment methods may introduce bias in the effect estimates" and that "we would be generally unable to" validly estimate causal effects using such methods (p. 267).

The motivating example is a sequentially randomized trial of individuals with HIV. For every person, data are available on treatment `A_k` (1: treated, 0: untreated) and covariates `L_k` (CD4 cell count) at each month of follow-up `k = 0, 1, 2, ..., K`, and on an outcome `Y` measuring health status at month `K + 1` (p. 267). The causal diagram in Figure 20.1, equal to Figure 19.2, represents the first two months. The time-varying covariates `L_k` are time-varying confounders: there is an arrow from `L_k` to `A_k` (CD4 count influences treatment decisions) *and* an arrow from `A_{k-1}` to `L_k` (treatment increases future CD4 count). "[T]he confounder affects the treatment and the treatment affects the confounder. There is treatment-confounder feedback" (p. 267).

The chapter contrasts this with **time-varying confounding without treatment-confounder feedback** (Figure 20.2), where the arrows from `A_{k-1}` to future `L_k` and `U_k` are deleted. In that simpler setting, `L_k` is still a time-varying confounder but is not affected by prior treatment (p. 267).

Fine Point 20.1 explains how an *acyclic* graph can represent a feedback loop by elaborating the cycle in time: `A_{k-1} → L_k → A_k → L_{k+1}` and so on. This also requires treating time as discrete, with intervals `[k, k+1)` for `k = 0, 1, ..., K`. "This discretization of time is not a limitation in practice: the length of the intervals can be chosen to be as short as the granularity of the data requires" (p. 268).

## Methods

This is a conceptual/methodological textbook chapter rather than an empirical study, so the 7-component TTE protocol does not apply. The methodological structure is organized around a **worked numerical example** that demonstrates the failure of traditional methods.

**Setup of the numerical example (§20.2, p. 269).** A hypothetical sequentially randomized trial with **32,000** individuals with HIV and two time points `k = 0` and `k = 1`:

- Treatment `A_0 = 1` is randomly assigned at baseline with probability **0.5**.
- Treatment `A_1` is randomly assigned in month 1 with a probability that depends only on CD4 cell count `L_1`: **0.4 if `L_1 = 0`** (high CD4), **0.8 if `L_1 = 1`** (low CD4) (p. 269).
- The outcome `Y` is measured at the end of follow-up, with higher values signifying better health (p. 269).
- The identifiability conditions (sequential exchangeability, positivity, consistency) hold (p. 269).
- The sharp null hypothesis holds: treatment has no causal effect on any individual's `Y` (Figure 20.3) (p. 268).

Table 20.1 shows the data from this trial, one row per combination of values of `A_0`, `L_1` and `A_1` (p. 269):

| N | A_0 | L_1 | A_1 | Mean Y |
|---|-----|-----|-----|--------|
| 2400 | 0 | 0 | 0 | 84 |
| 1600 | 0 | 0 | 1 | 84 |
| 2400 | 0 | 1 | 0 | 52 |
| 9600 | 0 | 1 | 1 | 52 |
| 4800 | 1 | 0 | 0 | 76 |
| 3200 | 1 | 0 | 1 | 76 |
| 1600 | 1 | 1 | 0 | 44 |
| 6400 | 1 | 1 | 1 | 44 |

**Simplifications for Figure 20.3 (§20.1, p. 267-268):** Four simplifications reduce the full Figure 20.1 to the minimal Figure 20.3 that illustrates the problem: (i) no `L_0` node (treatment `A_0` is marginally randomized); (ii) no `U_0`; (iii) no arrow from `A_0` to `A_1` (treatment assigned using `L_1` only); (iv) no arrows from `A_0`, `L_1`, or `A_1` to `Y` (sharp null holds) (p. 268). "None of these simplifications affect the arguments below" (p. 268).

**Two analyses under the null (§20.2, p. 269-271):**

1. **Unadjusted analysis** (no adjustment for `L_1`): compare "always treat" `(A_0=1, A_1=1)` vs "never treat" `(A_0=0, A_1=0)`. `E[Y|A_0=1, A_1=1] = (3200/9600)×76 + (6400/9600)×44 = 54.7`; `E[Y|A_0=0, A_1=0] = (2400/4800)×84 + (2400/4800)×52 = 68.0`. The difference is `54.7 − 68.0 = −13.3`, an incorrect non-null estimate (p. 270-271).

2. **Stratified analysis** (adjust for `L_1`): within `L_1 = 0`, `E[Y|A_0=1, L_1=0, A_1=1] − E[Y|A_0=0, L_1=0, A_1=0] = 76 − 84 = −8`. Within `L_1 = 1`, the same difference is `44 − 52 = −8` (p. 271). Both strata yield `−8`, not `0`. "[B]ecause the effect is −8 in both strata of `L_1`, it is not possible that a weighted average of the stratum-specific effects will yield the correct value 0" (p. 271, margin).

**Why stratification fails (§20.3, p. 271-272).** The problem is not missing data but the wrong adjustment method. Stratification on `L_1` — a variable caused by prior treatment `A_0` and by unmeasured immunosuppression `U_1` — conditions on a **collider**. This opens the noncausal path `A_0 → L_1 ← U_1 → Y` (Figure 20.5), inducing a spurious association between `A_0` and `Y` within levels of `L_1`: "Among those with low CD4 count (`L_1 = 1`), being on treatment (`A_0 = 1`) becomes a marker for severe immunosuppression (high value of `U_1`); among those with a high level of CD4 (`L_1 = 0`), being off treatment (`A_0 = 0`) becomes a marker for milder immunosuppression" (p. 271-272). Stratification eliminates confounding for `A_1` at the cost of introducing selection bias for `A_0` (p. 272).

The bias also occurs in observational studies (Figure 20.6) where `L_1` and `A_0` share an unmeasured cause `W_0`: conditioning on the collider `L_1` opens `A_0 ← W_0 → L_1 ← U_1 → Y` (p. 272). Both Figures 20.3/20.4 (and 19.2/19.4) are examples of treatment-confounder feedback (p. 269).

Fine Point 20.2 clarifies that the collider-bias problem can arise even when the confounder is **not** on a causal pathway from treatment to outcome (no such pathway exists in Figures 20.5 and 20.6). In Figure 20.7, where `L_1` *is* on a causal pathway `A_0 → L_1 → Y`, stratification would give unbiased direct effects of `A_0` not through `L_1` if `U_1` were not a common cause of `L_1` and `Y`, "but still would not be an unbiased estimate of the overall effect of `A̅` on `Y`" (p. 272). The characterization that "variables on a causal pathway between treatment and outcome cannot be considered as confounders" is "inaccurate for time-varying treatments" (p. 272). Whether adjustment for confounders on a causal pathway induces bias for the effect of a treatment strategy "depends on the choice of adjustment method. Stratification will indeed induce bias; g-methods will not" (p. 272).

**Why traditional methods cannot be fixed (§20.4, p. 273-274).** Outcome regression is no better than stratification because "regression is a conventional stratification-based method itself" (p. 273). The chapter demonstrates this with a linear regression `E[Y|A̅, L_1] = θ_0 + θ_1 cum(A̅) + θ_2 L_1`, where `cum(A̅) = A_0 + A_1`. The associational difference `θ_1 × 2` is non-zero even when the true causal effect is zero and the regression model is correct, because conditioning on `L_1` induces the same collider bias (p. 274). "A similar argument can be applied to matching. G-methods are needed to appropriately adjust for time-varying confounders in the presence of treatment-confounder feedback" (p. 274).

**Adjusting for past treatment (§20.5, p. 274-275).** Adding an arrow from `A_0` to `A_1` (Figures 20.8, 20.9) creates additional biasing paths: conditioning on `L_1` opens `A_1 ← A_0 → L_1 ← U_1 → Y` (Figure 20.8) or `A_1 ← A_0 ← W_0 → L_1 ← U_1 → Y` (Figure 20.9) (p. 274). Sequential exchangeability at time `k` generally requires conditioning on treatment history `A̅_{k-1}` before `k`, not only on covariates `L` (p. 274). This motivates **new-user designs** for time-fixed treatments: "restrict the analysis to individuals who had not used treatment in the past" (p. 275). The section also warns that **mismeasurement of past treatment** (using `A_0^*` instead of `A_0`) may cause bias under the null, "contrary to a widespread belief" that independent non-differential measurement error does not cause bias under the null (p. 275). Furthermore, under the alternative, the imperfect adjustment "may result in an exaggerated estimate of the effect" (p. 275). "Robins (1987) showed that randomly mismeasured treatment may lead to bias away from the null" (p. 275, margin).

## Identification

The identification framework for Chapter 20 is the **sequential exchangeability** condition established in Chapter 19 (p. 267), combined with positivity and consistency (p. 269). The chapter's main contribution is not new identification theory but the demonstration that identification alone is insufficient — the *adjustment method* matters.

- **Sequential exchangeability** `Y^g ⫫ A_k | A̅_{k-1} = g(A̅_{k-2}, L̅_{k-1}), L̅_k` for all strategies `g` and all `k` (general form as attributed to Chapter 19; Chapter 20 prints only the two-time-point version under the sharp null, Technical Point 20.1, p. 270, so check the general form against Chapter 19 before relying on it) — the load-bearing assumption. The hypothetical trial in Table 20.1 satisfies this by design: `A_0` is marginally randomized and `A_1` is conditionally randomized given `L_1` (p. 269). The chapter's key insight is that sequential exchangeability, with positivity and consistency, makes the causal effect *identifiable* from the observed data, but *not* that any method will correctly recover it — traditional methods "would not generally provide a valid estimate of the causal effect" even when all identifiability conditions hold (p. 269).
- **Positivity** — satisfied by inspection of Table 20.1 (all eight rows have nonzero `N`) (p. 269).
- **Consistency** — explicitly listed as one of the three identifiability conditions (p. 269); the counterfactual notation `Y^{a_0, a_1}` maps to the observed `Y` under the observed treatment values.
- The chapter does not introduce new assumptions but rather shows the *consequences* of conditioning on a collider (a structural feature, not an assumption): even when all three conditions hold, stratification/regression/matching on a confounder affected by prior treatment can create selection bias that cannot be eliminated without g-methods.

Technical Point 20.1 formalizes the **g-null test** (Robins 1986): under the sharp null (`Y^g = Y` for all `g`), in a study with two time points sequential exchangeability implies `Y ⫫ A_0 | L_0` and `Y ⫫ A_1 | A_0, L_0, L_1`, so testing these conditional independencies is a test of the sharp null (p. 270). More generally, "under sequential randomization for all `g`, the above two independencies hold if and only if the distribution of `Y^g` and therefore the mean `E[Y^g]` is the same for all `g`, and also equal to the distribution and mean of the observed `Y`" (p. 270).

## Results

The chapter's results are conceptual demonstrations, not empirical estimates. The numbers of the worked example come from the hypothetical sequentially randomized trial (Table 20.1, p. 269).

**Verification that the average causal effects of each time-fixed treatment are null (p. 269-270):**

- Effect of `A_1` within `(A_0=0, L_1=0)`: `E[Y|A_0=0, L_1=0, A_1=1] − E[Y|A_0=0, L_1=0, A_1=0] = 84 − 84 = 0`.
- Effect of `A_1` within `(A_0=0, L_1=1)`: `52 − 52 = 0`.
- Effect of `A_1` within `(A_0=1, L_1=0)`: `76 − 76 = 0`.
- Effect of `A_1` within `(A_0=1, L_1=1)`: `44 − 44 = 0`.
- Effect of `A_0` (marginal): `E[Y|A_0=0] = (2400/16000)×84 + (1600/16000)×84 + (2400/16000)×52 + (9600/16000)×52 = 60` (weighted average computed from rows 1-4 of Table 20.1). `E[Y|A_0=1]`, computed analogously from rows 5-8, is also 60 (p. 270). Therefore the average causal effect of `A_0` is zero.

**Bias of traditional methods when comparing "always treat" vs "never treat" (p. 270-271):**

- **Unadjusted**: `E[Y|A_0=1, A_1=1] = 54.7`, `E[Y|A_0=0, A_1=0] = 68.0`. Associational difference = **−13.3** (biased; confounding by `L_1` not addressed) (p. 270-271).
- **Stratified on `L_1`**: within `L_1 = 0`, difference = `76 − 84 = −8`; within `L_1 = 1`, difference = `44 − 52 = −8` (p. 271). Both strata give **−8** (biased; collider bias introduced). True effect = **0**.

**Outcome regression (§20.4, p. 273-274):**

- Regression model `E[Y|A̅, L_1] = θ_0 + θ_1 cum(A̅) + θ_2 L_1` yields `θ_1 × 2 ≠ 0` even when the true causal effect is zero and the regression model is correctly specified, because conditioning on `L_1` induces collider bias (p. 273-274).

**High-dimensional scaling (§20.4, p. 273):** When treatment occurs at `K + 1` time points, there are `2^{K+1}` static treatment strategies. "If, as is not infrequent in practice, `K` is of the order of 100, then there are `2^{100}` static treatment strategies `a̅`, a staggering number that far exceeds the sample size of any study" (p. 273).

## Figures

> The figures of this book are not shown in this public edition, out of respect for the copyright of its authors and publisher. The captions are kept, and the figures can be seen in [the book itself](https://miguelhernan.org/whatifbook).

> **Caption provenance** — The source figures in *What If* carry only a bare label (e.g., "Figure 16.1"), with no descriptive caption. Where the italicized text under a figure below goes beyond that label, it is an **editorial description** composed from the diagram and the surrounding body text to aid understanding — not a verbatim source caption. The "Source:" line records where the figure is located in the book.

### Figure 20.1 (page 1)
*Causal diagram for a sequentially randomized trial with treatment-confounder feedback (equal to Figure 19.2). Nodes: `L_0`, `A_0`, `L_1`, `A_1`, `Y`, `U_0`, `U_1`. Arrows from `L_k` to `A_k` (confounding), from `A_{k-1}` to `L_k` (treatment affects future confounder), from `U_k` to `L_k` and `Y` (unmeasured common causes). This is the full diagram before simplification. Source: Hernán & Robins (2020), What If, Ch 20, p. 267.* (figure not shown)

### Figure 20.2 (page 1)
*Causal diagram for time-varying confounding WITHOUT treatment-confounder feedback. Same as Figure 20.1 but with the arrows from `A_{k-1}` to future `L_k` and `U_k` deleted. The time-varying covariates `L_k` are confounders but are not affected by prior treatment. Source: Hernán & Robins (2020), What If, Ch 20, p. 267.* (figure not shown)

### Figure 20.3 (page 2)
*Simplified causal diagram (subset of Figure 20.1) for a sequentially randomized trial with treatment-confounder feedback under the sharp null. Nodes: `A_0`, `L_1`, `A_1`, `Y`, `U_1`. No arrows from `A_0`, `L_1`, or `A_1` to `Y` (treatment has no causal effect). The smallest diagram that illustrates the problem. Source: Hernán & Robins (2020), What If, Ch 20, p. 268.* (figure not shown)

### Figure 20.4 (page 2)
*Causal diagram for an observational study with treatment-confounder feedback. Same structure as Figure 20.3, except that the arrow `A_0 → L_1` is replaced by an unmeasured common cause `W_0` of `A_0` and `L_1` (`A_0 ← W_0 → L_1`). Subset of Figure 19.4; represents settings where "the time-varying confounders share causes W with prior treatment" (p. 269). Source: Hernán & Robins (2020), What If, Ch 20, p. 268.* (figure not shown)

### Table 20.1 (page 3)
*Table 20.1: Data from the hypothetical sequentially randomized trial with 32,000 individuals. Eight rows show all combinations of `A_0`, `L_1`, `A_1` with sample sizes `N` and mean outcome `Y`. Transcribed verbatim in the Methods section above. Source: Hernán & Robins (2020), What If, Ch 20, p. 269.* (figure not shown)

### Figure 20.5 (page 5)
*Causal diagram showing why stratification on `L_1` fails. Conditioning on the collider `L_1` (boxed) opens the noncausal path `A_0 → L_1 ← U_1 → Y`, creating a spurious association between `A_0` and `Y` within levels of `L_1`. This is the key explanatory figure of the chapter. Source: Hernán & Robins (2020), What If, Ch 20, p. 271.* (figure not shown)

### Figure 20.6 (page 6)
*Causal diagram for an observational study where conditioning on the collider `L_1` opens `A_0 ← W_0 → L_1 ← U_1 → Y`. Nodes: `A_0`, `L_1`, `A_1`, `Y`, `W_0`, `U_1`. Demonstrates that the bias of traditional methods also arises when confounders share an unmeasured cause `W_0` with prior treatment (not only when confounders are directly affected by prior treatment). Source: Hernán & Robins (2020), What If, Ch 20, p. 272.* (figure not shown)

### Figure 20.7 (page 6)
*Causal diagram where the confounder `L_1` lies on a causal pathway from `A_0` to `Y` (i.e., `A_0 → L_1 → Y`). Nodes: `A_0`, `L_1`, `A_1`, `Y`, `U_1`. Fine Point 20.2 discusses: if `U_1` were not a common cause of `L_1` and `Y`, stratification here would give unbiased direct effects not through `L_1`, but not the overall effect of the treatment strategy. Source: Hernán & Robins (2020), What If, Ch 20, p. 272.* (figure not shown)

### Figure 20.8 (page 8)
*Causal diagram extending Figure 20.3 with a direct arrow from `A_0` to `A_1` (past treatment affects subsequent treatment). Conditioning on `L_1` opens `A_1 ← A_0 → L_1 ← U_1 → Y`. Nodes: `A_0`, `L_1`, `A_1`, `Y`, `U_1`. Source: Hernán & Robins (2020), What If, Ch 20, p. 274.* (figure not shown)

### Figure 20.9 (page 8)
*Causal diagram extending Figure 20.4 with a direct arrow from `A_0` to `A_1`. Conditioning on `L_1` opens `A_1 ← A_0 ← W_0 → L_1 ← U_1 → Y`. Observational-study variant with `W_0`. Nodes: `A_0`, `L_1`, `A_1`, `Y`, `W_0`, `U_1`. Source: Hernán & Robins (2020), What If, Ch 20, p. 274.* (figure not shown)

### Figure 20.10 (page 8)
*Causal diagram where past treatment `A_0` has a direct causal effect on outcome `Y` (arrow from `A_0` to `Y`), making `A_0` a confounder of the effect of `A_1`. Also includes arrow from `A_0` to `A_1`. Under this diagram, conditioning on past treatment history is always required. Nodes: `A_0`, `L_1`, `A_1`, `Y`, `U_1`. Source: Hernán & Robins (2020), What If, Ch 20, p. 274.* (figure not shown)

## Limitations

Stated and structural caveats from the chapter:

1. **Simplified causal diagrams only** (p. 268, 272). The chapter uses diagrams with only two time points and a limited number of nodes. "A more complicated causal diagram would not add any conceptual insights to the discussion in this chapter; it would just be harder to read" (p. 268). The bias of traditional methods "will also arise from high-dimensional data with multiple time points and variables. In fact, the presence of time-varying confounders affected by previous treatment at multiple times increases the possibility of a large bias" (p. 272).

2. **Only the sharp null is worked through numerically** (p. 268). The hypothetical trial assumes treatment has no causal effect on any individual's `Y` (Figure 20.3). However, the chapter notes that conditioning on a confounder in the presence of treatment-confounder feedback "also induces bias when treatment has a non-null effect, as in Figure 20.7" (p. 272). No non-null numerical example is provided.

3. **No g-method implementation in this chapter** (p. 267, 274). The chapter motivates g-methods but does not implement them; it implicitly points forward to the rest of Part III for operational details [editorial: per the book structure, the g-formula, IP weighting and g-estimation for time-varying treatments all appear in Chapter 21]. The reader is told that g-methods work but must wait for the implementations.

4. **Censoring excluded from the example** (p. 267). "As in the previous chapter, we are using this example without censoring so that we can focus on confounding" — a stated pedagogical simplification that limits the generality of the worked example relative to longitudinal studies with censoring.

5. **Model misspecification as an additional threat** (§20.4, p. 273). "The price paid for modeling is yet another threat to the validity of our estimates due to possible model misspecification of the dose-response function", and "paying this price does not buy any protection against the failure of traditional methods" (p. 273).

## Connections

Wikilinks to related vault pages (typed-verb syntax per Convention 3 where the starter set fits; forward-looking stubs accepted):

Sibling chapters (Part III context):

- [src-hernan-2020-what-if-ch22-target-trial-emulation](src-hernan-2020-what-if-ch22-target-trial-emulation.md) — forward reference; target trial emulation as the applied framework that requires g-methods when treatment-confounder feedback exists
- [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) — Part II g-method; the IP weighting machinery is extended to time-varying treatments in Ch 21 (which this chapter motivates)
- [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md) — Part II g-method; the parametric g-formula is extended to time-varying treatments in Ch 21
- [src-hernan-2020-what-if-ch14-g-estimation-of-structural-nested-models](src-hernan-2020-what-if-ch14-g-estimation-of-structural-nested-models.md) — Part II g-method; g-estimation is extended to time-varying treatments via structural nested models in Part III
- [src-hernan-2020-what-if-ch1-a-definition-of-causal-effect](src-hernan-2020-what-if-ch1-a-definition-of-causal-effect.md) — counterfactual foundations; the sharp null hypothesis used in this chapter's worked example
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) — the general collider-bias mechanism that this chapter instantiates in the time-varying setting
- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) — time-fixed confounding; this chapter shows that the time-varying extension introduces qualitatively new problems
- [src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams](src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams.md) — §20.5 connects mismeasurement of past treatment to bias under the null (extending Ch 9's framework)
- [src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects](src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects.md) — causal diagrams used throughout; d-separation reasoning underpins the collider-bias argument
- [src-hernan-2020-what-if-ch11-why-model](src-hernan-2020-what-if-ch11-why-model.md) — §20.4 connects to the modeling necessity argument (2^100 strategies)

Identifying assumptions:

- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — re-expressed as sequential exchangeability `Y^g ⫫ A_k | A̅_{k-1} = g(A̅_{k-2}, L̅_{k-1}), L̅_k` for the time-varying setting (general form attributed to Chapter 19, not printed in this chapter); the chapter assumes it holds and shows traditional methods still fail
- [positivity](../assumptions/positivity.md) (assumes)
- [consistency](../assumptions/consistency.md) (assumes)

Concepts / pitfalls:

- [treatment-confounder-feedback](../concepts/treatment-confounder-feedback.md) — the central concept introduced in this chapter
- [collider-stratification-bias](../pitfalls/collider-stratification-bias.md) — the mechanism by which stratification on `L_1` creates selection bias
- time-varying-confounding-traditional-adjustment — the pitfall that traditional methods (stratification, regression, matching) cannot handle treatment-confounder feedback
- [g-methods](../methods/g-methods.md) — the class of methods (IP weighting, parametric g-formula, g-estimation) that can handle the problem
- sequential-exchangeability — the time-varying extension of conditional exchangeability
- [conditional-exchangeability-cross-paradigm](../syntheses/conditional-exchangeability-cross-paradigm.md) — the cross-paradigm synthesis; this chapter contributes the sequential-exchangeability operationalization

## Common confusions

Three Disambiguation Dictionary rows apply directly, plus one confusion the chapter foregrounds:

**Existing rows applied:**

- **Confounding vs Selection bias** — the central confusion this chapter resolves. Treatment-confounder feedback creates a setting where adjusting for confounding (via stratification on `L_1`) *simultaneously introduces selection bias* (by conditioning on the collider `L_1`). Removing the one can create the other: "stratification eliminates confounding for `A_1` at the cost of introducing selection bias for `A_0`" (p. 272). The net bias "depends on the relative magnitude of the confounding that is eliminated and the selection bias that is created" (p. 272). Canonical page: [confounding](../concepts/confounding.md) / [selection-bias](../concepts/selection-bias.md).

- **Conditional exchangeability (Hernán-Robins) vs No unmeasured confounding (Rubin)** — this chapter uses the sequential form of conditional exchangeability from Chapter 19, `Y^g ⫫ A_k | A̅_{k-1} = g(A̅_{k-2}, L̅_{k-1}), L̅_k` (general form not printed in Chapter 20; see § Identification), and demonstrates that even when this condition holds (all confounders measured), the *method* of adjustment matters. The distinction between the identifying condition being satisfied and the adjustment method being valid is a key conceptual contribution.

- **Identification vs Estimation** — the chapter cleanly separates the two: the causal effect of "always treat" vs "never treat" is *identified* (sequential exchangeability, positivity, consistency all hold), but traditional *estimation* methods (stratification, regression) give biased answers. Identification is necessary but not sufficient; the estimation method must match the data structure.

**Confusion surfaced by Ch 20** (now Disambiguation row 40):

- **Time-varying confounding vs Treatment-confounder feedback** — the chapter explicitly distinguishes these (§20.1, p. 267, Figure 20.2 vs Figure 20.1). Time-varying confounding can exist *without* treatment-confounder feedback (Figure 20.2). Treatment-confounder feedback is the additional structure where the confounder is itself affected by past treatment, or shares an unmeasured cause with it (p. 269, p. 272), creating the collider-bias problem that breaks traditional methods.

## Quotes

> "...the confounder affects the treatment and the treatment affects the confounder. There is treatment-confounder feedback (see also Fine Point 20.1)." (p. 267)

> "When treatment-confounder feedback exists, using traditional adjustment methods may introduce bias in the effect estimates. That is, even if we had all the information required to validly estimate the average causal effect of any treatment strategy, we would be generally unable to do so." (p. 267)

> "In other words, stratification eliminates confounding for A₁ at the cost of introducing selection bias for A₀." (p. 272)

> "In the presence of treatment-confounder feedback, regression modeling cannot possibly remove the bias of conventional stratification-based methods because regression is a conventional stratification-based method itself." (p. 273)

> "G-methods are needed to appropriately adjust for time-varying confounders in the presence of treatment-confounder feedback." (p. 274)

> "Therefore, when treatment is time-varying, we find that, contrary to a widespread belief, mismeasurement of treatment—even if the measurement error is independent and non-differential—may cause bias under the null." (p. 275)

## Open Questions

1. The chapter motivates g-methods as the solution to treatment-confounder feedback but defers all implementations to Ch 21. A `[[wiki/syntheses/]]` page connecting this chapter's problem statement to the Part III g-method solutions could formalize the "problem → solution" arc.

2. The **g-null test** (Technical Point 20.1, Robins 1986) — testing sequential independence as a test of the sharp null — is a diagnostic tool mentioned but not developed. It deserves its own methods page as a complement to the sensitivity-analysis approaches in Ch 14 (Fine Point 14.2).

3. The **new-user design** motivation (§20.5, p. 275) connects treatment-confounder feedback to a practical study design principle widely used in pharmacoepidemiology. When the TTE chapters (Ch 22, and related external literature) are ingested, the connection between treatment-confounder feedback as the theoretical motivation and new-user designs as the practical solution should be surfaced.

4. The **mismeasurement of past treatment** result (§20.5, p. 275, Robins 1987) — that non-differential measurement error in a time-varying treatment can cause bias under the null — is a surprising and important result that goes beyond standard measurement-error theory (Ch 9). A future `[[wiki/pitfalls/measurement-error-time-varying-treatment]]` page could formalize this.

5. The distinction between **time-varying confounding without treatment-confounder feedback** (Figure 20.2) and **with treatment-confounder feedback** (Figure 20.1) raises the question: in the former case, can traditional methods succeed? The chapter implies yes (the bias argument depends on the collider structure), but does not work through a numerical example for the non-feedback case.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-09: Figure-fidelity fixes from the vault-wide confirming audit (AI-side figure QC) — the Table 20.1 image was a wrong page-4 body-text fragment (Docling mis-extraction; the real table is on PDF page 3); re-rendered the true Table 20.1 from the PDF page-3 bbox into curated/ and repointed the page; added a caption-provenance disclosure note (source figures are bare-label; the italic descriptions are editorial, not verbatim source captions). Substantive layer unchanged → status `audit-passed` preserved. Verification ladder: L3.
- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 4 fixes applied: TL;DR page locator corrected p.269→p.274 and out-of-source parenthetical enumeration of g-method subtypes removed (CH20-D6-01/D3-02); Limitations item 3 out-of-source chapter cross-refs tagged as editorial (CH20-D3-01); Quotes section quote 1 ellipsis added for silent mid-sentence truncation (CH20-D2-01). Status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-10 — Spot-audit (false-negative guard, fresh Opus auditor vs raw PDF): 1 critical + 1 minor fixed. CRITICAL — Figure 20.8 and Figure 20.10 images were swapped: the page embedded `fig-11-page-8.png` (the diagram carrying the `A_0 → Y` arc = Figure 20.10) under "Figure 20.8", and `fig-09-page-8.png` (printed-label "Figure 20.8", no `A_0 → Y` = Figure 20.8) under "Figure 20.10"; the editorial descriptions were correct but the displayed images were wrong. Verified against PDF p.274 (top diagram = 20.8, no `A_0 → Y`; bottom = 20.10, with `A_0 → Y`) and the manifest bbox y-ordering; swapped both image refs AND the `manifest.json` `fig_label`/`caption` for idx 8 (→ Figure 20.8) and idx 10 (→ Figure 20.10). MINOR — Quotes quote 1 had an inserted terminal period; extended to the source's "…feedback (see also Fine Point 20.1)." status unchanged (audit-passed); last_updated/audited_on → 2026-06-10.
- 2026-06-21 — [hardening-sweep] (full-80 batch2, audit-only — status stays ai-verified): clean. 3 blind finders (visual / structural / ref-provenance) returned 0 candidates; main-agent ch7-lesson spot-check found 0 multi-year citations and no section/figure cross-ref anomaly. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch2.md`.
- 2026-07-01 — [link-normalize / stale-reverify] `## Connections` dead wikilink `[[wiki/concepts/collider-bias]]` (a page that never existed — only `[[wiki/concepts/collider]]` does) normalized to the newly-created `[[wiki/pitfalls/collider-stratification-bias]]`, whose descriptive text ("the mechanism by which stratification on `L_1` creates selection bias") is precisely this chapter's collider-stratification instance. Beyond-cosmetic edit on an `ai-verified` page → page **stays ai-verified** (staleness is flagged, not demoted per v2.4 `ai-verified` edit-accountability rule); appended to `_meta/ingest-pipeline/cross-verify-queue.md` (stale-reverify class). No substantive content changed; `last_updated` → 2026-07-01.

</details>
