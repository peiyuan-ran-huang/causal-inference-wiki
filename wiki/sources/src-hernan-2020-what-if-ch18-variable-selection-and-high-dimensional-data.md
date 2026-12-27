---
title: "What If — Chapter 18: Variable selection and high-dimensional data"
type: source
tags: [textbook-chapter, hernan-robins, what-if, causal-inference, variable-selection, confounding, collider, selection-bias, mediator, bias-amplification, machine-learning, doubly-robust-estimation, AIPW, cross-fitting, high-dimensional-data, DAG, IPW]
created: 2026-06-01
last_updated: 2026-12-24
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-10
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(GPT-6)
cross_model_verified_on: 2026-12-24
sources: [hernan2020causalinferencewhat]
citation_key: hernan2020causalinferencewhat
study_design: textbook-chapter
paradigm: hybrid
estimand: ATE
url: https://miguelhernan.org/whatifbook
chapter_pages: "241-252"
chapter_pdf_pages: "1-12"
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-24 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://miguelhernan.org/whatifbook)

# What If — Chapter 18: Variable selection and high-dimensional data

## TL;DR

Chapter 18 warns that variable selection for causal inference differs from variable selection for prediction, and that indiscriminate adjustment for all measured covariates can introduce or amplify bias. Section 18.2 goes through types of bias-inducing variables using causal diagrams (Figures 18.1-18.4, 18.6-18.7), plus one correct-adjustment counterexample (Figure 18.5): colliders and their descendants, mediators, post-treatment noncollider descendants of treatment, pre-treatment colliders (M-bias), and instruments whose adjustment can amplify unmeasured confounding. Because these problematic variables cannot be identified from data alone, expert knowledge is needed (p. 246). Section 18.3-18.4 then addresses the complementary problem: when the variables `X` include all confounders and none that induces or amplifies bias, but are high-dimensional, parametric models with far fewer parameters than the sample size are certain to be misspecified, and the chapter introduces **doubly robust machine learning estimators** that combine sample splitting and cross-fitting with flexible ML algorithms (lasso, random forests, deep neural nets) to produce, under certain conditions, valid 95% Wald confidence intervals for `E[Y^{a=1}]`, the part of the ATE on which the chapter focuses "for simplicity" (p. 246). Section 18.5 cautions that even these methods face residual challenges: incomplete subject-matter knowledge, computational cost in time-varying settings, and variance inflation from near-positivity violations.

## Background

The chapter opens by recalling that all the adjustment methods covered in previous chapters (stratification, outcome regression, standardization/parametric g-formula, IP weighting, g-estimation) share one requirement: "the set of adjustment variables `L` must include sufficient information to achieve conditional exchangeability between the treated `A = 1` and the untreated `A = 0`—or, equivalently, to block all backdoor paths between `A` and `Y` without opening other biasing paths" (p. 241). The practical question, then, is how to select the variables `L` for adjustment.

The chapter distinguishes two goals of data analysis that require different variable selection strategies (p. 241-242):

- **Prediction**: the goal is to predict the outcome `Y` as accurately as possible; "the concept of confounding does not even apply" because "there is no treatment variable whose effect can be confounded" (p. 241). Variable selection procedures for prediction (forward selection, backward elimination, lasso, ridge regression: Fine Point 18.1, p. 243; deep neural nets: p. 242) optimize predictive accuracy and may use any variable regardless of its causal role. The distinction between predictive/associational models and causal models was discussed in Section 15.5 (p. 241).
- **Causal inference**: the goal is to estimate the causal effect of `A` on `Y`; "a thoughtful selection of confounders is needed if one is to believe the treatment effect estimates have a causal interpretation" (p. 242). Automatic variable selection procedures "may work for prediction, but not generally for causal inference" because they "may select variables for adjustment that introduce bias in the effect estimate" (p. 242).

The remainder of the chapter develops this theme in two parts: why some variables should be excluded from adjustment (Section 18.2), and how to handle high-dimensional covariate sets when confounders are correctly identified (Sections 18.3-18.4).

## Methods

This is not a TTE paper, so the 7-component target-trial protocol does not apply. The methodological structure is organized as follows.

**(1) Causal diagrams as the guide for variable selection (Section 18.2, p. 242-246).** The chapter presents seven causal diagrams (Figures 18.1-18.7), all but Figure 18.5 to illustrate types of variables whose inclusion in the adjustment set can introduce or amplify bias, even in an idealized setting with unlimited computational power and a quasi-infinite sample size (p. 242). The key point: "In summary, even if we had no computational constraints and a quasi-infinite sample size, it is not advisable to adjust for all available variables `X`. Ideally, the adjustment set would not include any variables that may introduce or amplify bias. Because these bias-inducing variables cannot be empirically identified by purely statistical algorithms, expert knowledge is needed to guide variable selection" (p. 246).

The bias-inducing variables, in the wiki's grouping, and one counterexample (Figure 18.5):

- **Collider** (Figure 18.1, same as Figure 7.7): `L` is a collider on a non-causal path `A → L ← U → Y`. The average causal effect `E[Y^{a=1}] - E[Y^{a=0}] = 0` is unbiasedly estimated by `E[Y|A=1] - E[Y|A=0]` since there is no confounding by `L`. Adjusting for `L` via the g-formula produces a biased contrast because `L` is both conditionally associated with `Y` given `A` and marginally associated with `A`, so `Pr(L=l) ≠ Pr(L=l|A)` -- this is **selection bias under the null** (p. 243). The same bias is expected when adjusting for a descendant of a collider, as in Figure 18.2 (p. 243-244).
- **Mediator** (Figure 18.4): `L` lies on a causal path `A → L → Y`. Adjusting for `L` "blocks the path `A → L → Y` but not the path `A → Y`", so the adjusted association is "a biased estimator of the total effect of `A` on `Y` but an unbiased estimator of the direct effect of `A` on `Y` that is not mediated through `L`" -- this is **overadjustment for mediators** (p. 245).
- **Post-treatment noncollider descendant of `A`** (Figure 18.3): `L` is a descendant of treatment on a path `A → Y → L`. Selection bias from adjusting for `L` arises "only when `A` has a non-null causal effect on `Y`" -- **selection bias under the alternative** or off the null (see Section 6.5) (p. 244).
- **Post-treatment variable blocking the backdoor** (Figure 18.5): `L` is a post-treatment variable through which a backdoor path `A ← U → L → Y` passes. The A-Y association adjusted for `L` is unbiased, whereas the unadjusted A-Y association is biased. The chapter notes that "causal graphs do not care about temporal order" and that "when `A` does not affect `L`, the correct analysis must be the same whether `L` is temporally before or temporally after `A`" (p. 245). However, "whether to adjust for `L` cannot be determined via any automated procedures that rely exclusively on statistical associations"; for example, "there is no way to distinguish a collider from a confounder by using data only" (p. 245).
- **Pre-treatment collider / M-bias** (Figure 18.6, same as Figure 7.4): `L` is a pre-treatment collider on `U₁ → L ← U₂` with `U₁ → Y` and `U₂ → A`. Adjusting for `L` introduces selection bias (M-bias, Chapter 7). "[I]t is also possible that `L` is both a confounder and a collider—if there were an arrow from `L` to `A` in Figure 18.6—which implies that the average causal effect cannot be identified, regardless of whether we do or do not adjust for `L`" (p. 245).
- **Instrument / bias amplification** (Figure 18.7, same as Figure 16.1): `Z` is an instrument (`Z → A → Y`, confounded by `U`). Adjusting for `Z` does not eliminate confounding ("`Z` is not on any backdoor path from the treatment `A` to the outcome `Y`") and may amplify confounding bias due to `U`. This is **bias amplification** or **Z-bias** (p. 246). Yet "[b]ias amplification, however, is not guaranteed: adjustment for `Z` could also reduce the bias due to confounding by the unmeasured variable `U`. Generally, it is not possible to know whether adjustment for an instrument will amplify or reduce bias" (p. 246). "Bias amplification is guaranteed if all the equations in the structural equation model corresponding to the causal diagram are linear (Wooldridge 2010, Pearl 2011), but may also occur in more realistic settings (Ding et al. 2017)" (p. 246 margin).

**(2) Machine learning for high-dimensional nuisance estimation (Section 18.3, p. 246-247).** Once the correct confounders `L` are identified (no bias-inducing variables in `X`), the problem becomes estimating `E[Y^{a=1}]` in practice when `X` is very high-dimensional or includes multiple continuous variables (p. 246). The chapter defines `b(X) = E[Y|X, A=1]` (outcome model for standardization) and `π(X) = E[A|X]` (propensity score for IP weighting) (p. 246, p. 248). With high-dimensional `X`, fitting richly parameterized generalized linear models with linear predictor `θ^T s(X)` (where `s(X)` is a high-dimensional vector of transformations, generally flexible ones such as cubic splines and cross-variable products) may fail to converge because the dimension of `s(X)` may exceed the sample size `n` (p. 247). Alternatives include lasso/ridge penalization (Fine Point 18.1), stepwise selection, tree-based algorithms (random forests), and neural networks (p. 247).

However, "predictive machine learning algorithms do not by themselves suffice to adequately adjust for confounding in high-dimensional settings" -- for valid 95% Wald confidence intervals they must be combined with doubly robust estimators plus sample splitting and cross-fitting (p. 247).

**(3) Doubly robust machine learning estimators with sample splitting and cross-fitting (Section 18.4, p. 247-250).** Valid 95% Wald intervals for `ψ = E[Y^{a=1}]` require the estimator's bias to be much less than its standard error, which for most estimators scales as `1/√n` (p. 247). The IP weighted and plug-in g-formula estimators can have bias as large as the errors `1/π(x) - 1/π̂(x)` and `b(x) - b̂(x)`, respectively; if so, with high-dimensional `X`, "neither the IP weighted estimator nor the plug-in g-formula estimator of `E[Y^{a=1}]` can generally center a valid Wald confidence interval" because the error of any possible estimator `π̂(x)` or `b̂(x)` of `π(x)` or `b(x)` must exceed `1/√n` (p. 248). This property of doubly robust estimators having a bias that depends on the product of the errors is called **second-order bias** (Technical Point 13.2) (p. 248). The bias is below `1/√n` if both errors are much smaller than `1/n^{1/4}`, which machine learning estimators can often achieve if the functions `π(x)` and `b(x)` are either quite smooth (many derivatives) or very sparse (dependent on only few components of `X`, even if it is unknown how many and which) (pp. 247-248).

**Sample splitting** (p. 248): randomly divide the `n` study subjects into two halves -- an estimation sample of size `n/2` and a training sample. Apply ML algorithms to the training sample to estimate `b̂(x)` and `π̂(x)`. Compute the doubly robust estimator of the average causal effect in the estimation sample (so printed; the formula in Technical Point 18.1 is for `E[Y^{a=1}]` alone). The estimation sample is statistically independent of the training-sample-derived `b̂(x)` and `π̂(x)`, which under weak conditions gives asymptotic normality and, if the product bias is less than `1/√n`, valid Wald intervals (p. 248; conditions in Technical Point 18.2, p. 250).

**Cross-fitting** (p. 248-249): to recover the statistical efficiency lost by sample splitting (which uses only `n/2` for estimation), swap the roles of the two halves and average the two doubly robust estimates. The result is the **doubly robust cross-fit estimator** `ψ̂_cross-fit = (ψ̂ + ψ̂̄)/2` (p. 249), where the barred term is `ψ̂` with the training and estimation samples swapped. A 95% confidence interval can be constructed by bootstrapping (p. 249). An `M`-fold generalization divides the sample into `M > 2` equal-sized random samples (Technical Point 18.1, p. 249). Procedures "to detect whether the bias of doubly robust split-sample estimators is the order of or larger than the standard error and, if so, to obtain estimates with smaller bias" are "[a]n active area of research" (p. 249).

Technical Point 18.1 gives the split-sample AIPW estimator formula:

```math
\hat{\psi} = \frac{1}{q} \sum_{i=1}^{q} \left[ \hat{b}(X_i) + \frac{A_i}{\hat{\pi}(X_i)} \{Y_i - \hat{b}(X_i)\} \right]
```

Technical Point 18.2 (p. 250) states that, under its conditions (i) and (ii), `n^{1/2} ŝe(ψ̂_cross-fit)` is semiparametrically efficient with standard error `{var{b(X) + A/π(X)[Y - b(X)]}}^{1/2}` (so printed; in the wiki's reading, the efficient quantity is the estimator `ψ̂_cross-fit`, and the expression is `n^{1/2}` times its standard error), and that the bias conditional on the training data is `o(n^{-1/2})` if `α + ε > 1/2` where `n^{-α}` and `n^{-ε}` are the convergence rates of `1/π̂(x) - 1/π(x)` (inverse propensity score error) and `b(x) - b̂(x)` (outcome model error), respectively (p. 250).

## Identification

The two layers below are the wiki's arrangement of the chapter:

**Layer 1 -- Variable selection (Sections 18.1-18.2):** the chapter sets out what can go wrong when the adjustment set `L` is chosen incorrectly:

- **Conditional exchangeability** `Y^a ⫫ A | L` -- requires that `L` includes sufficient information to block all backdoor paths between `A` and `Y` without opening other biasing paths (p. 241). Apart from this, the chapter advises against adjusting for instruments, which can amplify bias, and for mediators when the total effect is of interest (p. 245-246).
- **Positivity** -- assumed to hold (p. 246), but Section 18.5 notes the practical concern that when some covariates in `X` are strongly associated with treatment `A`, the probability of treatment `π(X)` may be near 0 or near 1, yielding "a very large variance and thus a very wide (but often correct) 95% confidence interval" (p. 251).
- **Consistency** -- implicit; standard.

The chapter emphasizes that "whether to adjust for `L` cannot be determined via any automated procedures that rely exclusively on statistical associations" (p. 245) and that "expert knowledge is needed to guide variable selection" (p. 246).

**Layer 2 -- High-dimensional estimation (Sections 18.3-18.4):** given that the correct adjustment set has been identified, the chapter's valid Wald intervals from doubly robust ML estimators rest on:

- **Double robustness** -- valid inference if `b̂(x)` and `π̂(x)` converge at sufficiently fast rates (product bias less than `1/√n`, p. 248); the conditions of Technical Point 18.2 (p. 250) are that both are consistent in mean square and that the bias conditional on the training data, divided by the standard error, converges to 0 in probability, not that a parametric model is correctly specified.
- **Sample splitting** -- ensures statistical independence between nuisance estimators and the estimation sample (p. 248).
- **Cross-fitting** -- recovers full-sample efficiency (p. 248; Technical Point 18.2, p. 250).

## Results

This chapter is primarily methodological/conceptual and does not present new empirical results from the NHEFS example. The key analytical results are:

**Bias-induction examples (§18.2):**

- Figure 18.1 (collider): true `E[Y^{a=1}] - E[Y^{a=0}] = 0`, estimated unbiasedly by `E[Y|A=1] - E[Y|A=0]`; the g-formula adjusting for collider `L` gives `Σ_l E[Y|A=1,L=l]Pr(L=l) - Σ_l E[Y|A=0,L=l]Pr(L=l)`, which "differs from `E[Y|A=1] - E[Y|A=0]`" and is biased (p. 243).
- Figure 18.3 (post-treatment descendant): selection bias under the alternative -- bias arises "only when `A` has a non-null causal effect on `Y`" (p. 244).
- Figure 18.7 (instrument/bias amplification): "the A-Y association adjusted for `Z` may be further from the effect of `A` on `Y` than the A-Y association not adjusted for `Z`" (p. 246). However, bias amplification is not guaranteed -- adjustment for `Z` could also reduce the bias, and "[g]enerally, it is not possible to know whether adjustment for an instrument will amplify or reduce bias" (p. 246).

**Doubly robust ML estimator properties (§18.4, Technical Points 18.1-18.2):**

- The split-sample AIPW estimator `ψ̂` has standard error proportional to `n^{-1/2}` and is asymptotically normal conditional on the training data `T_r` (p. 250).
- The cross-fit estimator `ψ̂_cross-fit = (ψ̂ + ψ̂̄)/2` (p. 249) is semiparametrically efficient under conditions (i) and (ii) (p. 250).
- Bias conditional on the training data is `o(n^{-1/2})` if the rates of convergence of `1/π̂(x) - 1/π(x)` (inverse propensity score error) and `b(x) - b̂(x)` (outcome model error) satisfy `α + ε > 1/2` (p. 250).
- The `M`-fold cross-fit estimator `ψ̂_cross-fit = (1/M) Σ_{m=1}^{M} ψ̂^{(m)}` generalizes the 2-fold version (Technical Point 18.1, p. 249).

## Figures

> The figures of this book are not shown in this public edition, out of respect for the copyright of its authors and publisher. The captions are kept, and the figures can be seen in [the book itself](https://miguelhernan.org/whatifbook).

> **Caption provenance** — The source figures in *What If* carry only a bare label (e.g., "Figure 18.1"), with no descriptive caption. The chapter PDF used here prints none of the book's title, its authors, its year (2020, as in the citation key) or the web address in the frontmatter. Where the italicized text under a figure below goes beyond that label, it is an **editorial description** composed from the diagram and the surrounding body text to aid understanding — not a verbatim source caption. The "Source:" line records where the figure is located in the book.

### Figure 18.1 (page 2)
*Causal diagram with treatment `A`, collider `L`, outcome `Y`, and unmeasured common cause `U` (same as Figure 7.7). Adjusting for the collider `L` opens a non-causal path `A → L ← U → Y`, inducing selection bias under the null. Source: Hernán & Robins (2020), What If, Ch 18, p. 242.* (figure not shown)

### Figure 18.2 (page 4)
*Causal diagram in which `L` is a descendant of collider `B` on the path `A → B → L`, with `B` also a collider on `A → B ← U → Y`. Adjusting for `L` opens the same collider path because `L` is a descendant of `B` (see Chapter 8). Source: Hernán & Robins (2020), What If, Ch 18, p. 244.* (figure not shown)

### Figure 18.3 (page 4)
*Causal diagram where `L` is a post-treatment descendant of `Y` on the path `A → Y → L`. Adjusting for `L` introduces selection bias under the alternative (bias arises only when `A` has a non-null causal effect on `Y`). Source: Hernán & Robins (2020), What If, Ch 18, p. 244.* (figure not shown)

### Figure 18.4 (page 5)
*Causal diagram with mediator `L` on the path `A → L → Y`, with a direct path `A → Y` also present. Adjusting for `L` blocks the mediated path and yields an estimate of the direct effect only, not the total effect -- overadjustment for mediators. Source: Hernán & Robins (2020), What If, Ch 18, p. 245.* (figure not shown)

### Figure 18.5 (page 5)
*Causal diagram where `L` is a post-treatment variable on a backdoor path `A ← U → L → Y`, but `A` does not affect `L`. Adjusting for `L` is correct (blocks the backdoor path), even though `L` is temporally after `A`, because causal graphs do not depend on temporal order. Source: Hernán & Robins (2020), What If, Ch 18, p. 245.* (figure not shown)

### Figure 18.6 (page 5)
*Causal diagram with pre-treatment collider `L` on the path `U₁ → L ← U₂`, where `U₁ → Y` and `U₂ → A` (same as Figure 7.4). Adjusting for `L` introduces M-bias (selection bias). If an arrow from `L` to `A` were also present, `L` would be both a confounder and a collider, and the average causal effect would be unidentifiable regardless of adjustment. Source: Hernán & Robins (2020), What If, Ch 18, p. 245.* (figure not shown)

### Figure 18.7 (page 6)
*Causal diagram with instrument `Z` (`Z → A → Y`), unmeasured confounder `U` (`U → A`, `U → Y`) (same as Figure 16.1). Adjusting for `Z` does not eliminate confounding by `U` and may amplify the bias (bias amplification / Z-bias). Source: Hernán & Robins (2020), What If, Ch 18, p. 246.* (figure not shown)

## Limitations

Stated and structural caveats from the chapter. Items 1 to 3 are the "at least three reasons (in addition to that described in the previous section)" why doubly robust machine learning does not solve all problems (p. 250):

1. **Subject-matter knowledge may be insufficient** (p. 250). "[I]n many applications, the available subject-matter knowledge may be insufficient to identify all important confounders or to rule out variables that induce or amplify bias. Thus there is no guarantee that doubly robust machine learning estimators will have a small bias" (p. 250).
2. **Computational cost in time-varying settings** (p. 250). "[T]he implementation of doubly robust estimators has been difficult—and computationally expensive when combined with machine learning—in high-dimensional settings with time-varying treatments. This is especially true for causal survival analysis" (p. 250). Most published examples of causal inference from complex longitudinal data use single (non-doubly) robust estimators (Part III methods). "However, the methods outlined in this chapter are quickly becoming routine in some fields" (p. 250).
3. **The variance may be too large to be useful** (p. 250-251). Even with small product bias, "if some of the covariates in `X` are strongly associated with the treatment `A`", then `π(X)` may be near 0 or near 1 for some values of `X`, yielding "a very large variance and thus a very wide (but often correct) 95% confidence interval" (p. 251). The tension between including all potential confounders (to eliminate bias) and excluding some variables (to reduce variance) "is hard to resolve" (p. 251).
4. **Discarding covariates because they make the variance large removes the guarantee of coverage** (p. 251). "Using the data to discard covariates in `X` that are associated with treatment, but not so much with the outcome, makes it no longer possible to guarantee that the 95% confidence interval around the effect estimate is valid" (p. 251).
5. **General guidelines may not be possible** (p. 251). "[D]eveloping a clear set of general guidelines for variable selection may not be possible. In fact, so much methodological research is ongoing around these issues that this chapter cannot possibly be prescriptive" (p. 251). The chapter says that the best advice "may be" to implement several analytic methods and inspect whether the effect estimates are compatible (per Section 13.5) (p. 251).
6. **Collapsibility caveat** (p. 243 margin). "When adjusting for covariates using stratification, remember that the adjusted association measure may differ from the unadjusted association measure, even when no confounding exists. See Fine Point 4.3" (p. 243 margin).

## Connections

Wikilinks to related vault pages (typed-verb syntax per Convention 3 where the starter set fits; bare wikilinks otherwise; `variable-selection` and `bias-amplification` had no page yet on 2026-12-23):

Sister chapters:

- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) — confounding (Chapter 7); Ch 18 Figure 18.1 is "same as Figure 7.7" (collider bias); Figure 18.6 is "same as Figure 7.4" (M-bias)
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) — selection bias (Chapter 8); collider structures and descendants of colliders (Figure 18.2); "You may want to review Chapter 8 for more examples of causal structures with colliders and their descendants" (p. 244)
- [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md) — parametric g-formula / standardization; Technical Point 13.2 (AIPW); Section 13.5 (sensitivity analyses by multiple methods)
- [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) — IP weighting; Ch 18 discusses the limitations of IP weighted estimators with high-dimensional `X` (p. 248)
- [src-hernan-2020-what-if-ch14-g-estimation-of-structural-nested-models](src-hernan-2020-what-if-ch14-g-estimation-of-structural-nested-models.md) — g-estimation; mentioned alongside IP weighting and standardization as adjustment methods in Ch 18's opening paragraph (p. 241)
- [src-hernan-2020-what-if-ch10-random-variability](src-hernan-2020-what-if-ch10-random-variability.md) — random variability; cited for Wald intervals not centered on an unbiased estimator (p. 247 margin)
- [src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects](src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects.md) — graphical representation of causal effects (DAGs); the chapter's Figures 18.1-18.7 use the DAG vocabulary of Ch 6
- [src-hernan-2020-what-if-ch4-effect-modification](src-hernan-2020-what-if-ch4-effect-modification.md) — effect modification; Fine Point 4.3 (collapsibility) referenced in the margin (p. 243)
- [src-hernan-2020-what-if-ch11-why-model](src-hernan-2020-what-if-ch11-why-model.md) — why model
- [src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores](src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores.md) — Section 15.5 (predictive vs causal models) cited (p. 241); Fine Point 15.1 (nuisance parameters) cited (p. 248)
- [src-hernan-2020-what-if-ch16-instrumental-variable-estimation](src-hernan-2020-what-if-ch16-instrumental-variable-estimation.md) — Chapter 16 (instrumental variable estimation); Figure 18.7 is "same as Figure 16.1" (p. 246)

Methods:

- [doubly-robust-estimation](../methods/doubly-robust-estimation.md) (uses) — the chapter's approach for high-dimensional causal inference; split-sample AIPW + cross-fitting
- [ip-weighting](../methods/ip-weighting.md) — uses one of the nuisance models (`π(X)`) of the doubly robust framework
- variable-selection — the chapter's primary topic; expert-knowledge-guided confounder selection for causal inference

Identifying assumptions:

- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — the chapter assumes conditional exchangeability holds once the correct adjustment set is identified (p. 246)
- [positivity](../assumptions/positivity.md) (assumes) — assumed to hold (p. 246); practical near-violations discussed in Section 18.5
- [consistency](../assumptions/consistency.md) (assumes) — implicit throughout

Concepts / pitfalls:

- [collider-bias](../pitfalls/collider-bias.md) — Figures 18.1, 18.2, 18.6 illustrate collider-induced bias (selection bias under the null, M-bias)
- [overadjustment](../pitfalls/overadjustment.md) — Figure 18.4 (mediator)
- [model-misspecification](../pitfalls/model-misspecification.md) — with high-dimensional `X`, parametric models with far fewer parameters than the sample size "are certain to be misspecified" (p. 246); motivates doubly robust ML estimators
- bias-amplification — Figure 18.7; adjustment for instruments can amplify or reduce confounding bias (direction indeterminate in general; amplification guaranteed if all structural equations of the diagram are linear -- Wooldridge 2010, Pearl 2011 -- and possible in more realistic settings -- Ding et al. 2017)

## Common confusions

Four Disambiguation Dictionary rows apply directly, plus one confusion the chapter foregrounds that has no Dictionary row yet:

**Existing rows applied:**

- **Confounding vs Selection bias** -- in the wiki's reading, the main axis of Section 18.2, which distinguishes variables whose adjustment removes confounding (true confounders on backdoor paths, e.g., Figure 18.5) from variables whose adjustment *introduces* selection bias (colliders, e.g., Figures 18.1-18.2, 18.6) or blocks causal paths (mediators, Figure 18.4). The chapter states explicitly: "there is no way to distinguish a collider from a confounder by using data only" (p. 245), making the distinction a matter of subject-matter knowledge encoded in causal diagrams, not statistical testing.
- **Conditional effect measure vs Marginal effect measure** -- the collapsibility caveat in the margin (p. 243) reminds that "the adjusted association measure may differ from the unadjusted association measure, even when no confounding exists. See Fine Point 4.3." This is the non-collapsibility phenomenon: on non-collapsible scales (the odds ratio; Ch 4, Fine Point 4.3), conditional and marginal measures can differ even absent confounding.
- **Estimand vs Estimator vs Estimate** -- in the wiki's reading, the chapter keeps apart the causal estimand `ψ = E[Y^{a=1}]` (p. 247) from the doubly robust split-sample AIPW *estimator* `ψ̂` (Technical Point 18.1) and the cross-fit *estimator* `ψ̂_cross-fit` (p. 249). The bias analysis in Technical Point 18.2 concerns the *estimator's* properties (bias, variance, asymptotic normality), not the *estimand's* identification.
- **Identification vs Estimation** -- the chapter does not use these two words for its parts, but its structure follows the distinction. Sections 18.1-18.2 address **identification**: choosing the correct adjustment set so the causal effect is identified (which variables to include/exclude, using DAGs and subject-matter knowledge). Section 18.3 marks the transition: "we will assume that we have somehow succeeded at ensuring that X includes no variables that may induce or amplify bias... Our next problem is to estimate this effect... in practice when X is very high-dimensional or includes multiple continuous variables" (p. 246). Sections 18.3-18.4 then address **estimation**: given correctly identified confounders, how to recover the identified estimand from a finite sample using doubly robust ML estimators with sample splitting and cross-fitting.

**Confusion surfaced by Ch 18, not yet a Dictionary row** (candidate for future expansion):

- **Variable selection for prediction vs Variable selection for causal inference** -- the chapter's opening section (18.1) is built around this distinction: prediction seeks covariates that improve predictive accuracy regardless of causal role; causal inference requires covariates that block backdoor paths without opening biasing paths. "Because the variable selection criteria for causal inference are not the same as for prediction, widespread procedures for variable selection in predictive analyses may not be directly transferable to causal analyses" (p. 241). This is a strong candidate for a Disambiguation Dictionary row (would require a `vN` changelog entry per Convention 5).

## Quotes

> "In practice, a common question is how to select the variables `L` for adjustment. This chapter offers some guidelines for variable selection when the goal of the data analysis is causal inference. Because the variable selection criteria for causal inference are not the same as for prediction, widespread procedures for variable selection in predictive analyses may not be directly transferable to causal analyses." (p. 241)

> "In predictive models, we do not try to endow any parameter estimates with a causal interpretation and therefore we do not try to adjust for confounding because the concept of confounding does not even apply." (p. 241)

> "In summary, even if we had no computational constraints and a quasi-infinite sample size, it is not advisable to adjust for all available variables `X`. Ideally, the adjustment set would not include any variables that may introduce or amplify bias. Because these bias-inducing variables cannot be empirically identified by purely statistical algorithms, expert knowledge is needed to guide variable selection." (p. 246)

> "However, predictive machine learning algorithms do not by themselves suffice to adequately adjust for confounding in high-dimensional settings. In the next section we explain that these algorithms must be used in conjunction with doubly robust estimators with two modifications: sample splitting and cross-fitting." (p. 247)

> "As discussed in Section 13.5, the best scientific advice for causal inference may be to carry out multiple sensitivity analyses: implement several analytic methods and inspect the resulting effect estimates. If the various effect estimates are compatible, we will be more confident in the results. If the various effect estimates are not compatible, our job as researchers is to try to understand why." (p. 251)

> "Bias amplification is guaranteed if all the equations in the structural equation model corresponding to the causal diagram are linear (Wooldridge 2010, Pearl 2011), but may also occur in more realistic settings (Ding et al. 2017)." (p. 246, side margin)

## Open Questions

1. The **variable selection for prediction vs causal inference** distinction (Section 18.1) is a strong candidate for a Disambiguation Dictionary row. The chapter's emphasis on this as the root confusion motivating the entire chapter, together with the concrete taxonomy of bias-inducing variable types (Figures 18.1-18.7), makes it a natural pair for formalization. Would require a `vN` changelog entry per Convention 5.
2. The **doubly robust machine learning estimator** framework (sample splitting + cross-fitting + AIPW) connects to the Ch 13 Technical Point 13.2 (AIPW) material. A future `[[wiki/methods/doubly-robust-estimation]]` page should unify the Ch 13 (plug-in AIPW) and Ch 18 (split-sample/cross-fit AIPW) treatments, and foreground the role of the product-bias condition `α + ε > 1/2` (Technical Point 18.2).
3. The chapter mentions that **Lin et al. (2020)** constructed estimators based on higher-order influence functions that achieve smaller bias than doubly robust cross-fit estimators without significantly increasing variance (p. 249 margin). This represents an active frontier in semiparametric efficiency theory worth tracking.
4. The **tension between bias elimination and variance control** (Section 18.5, p. 251) -- including all confounders eliminates bias but may yield near-positivity violations with extreme propensity scores -- is flagged as fundamentally unresolvable by the chapter. A `[[wiki/pitfalls/positivity-violations]]` page could develop this trade-off.
5. The chapter's position that **data-adaptive variable exclusion invalidates confidence interval coverage** (p. 251) creates a paradox for applied researchers: if you use data to decide which variables to exclude (to reduce variance), your CIs are no longer valid; if you include everything, your CIs may be too wide to be useful. This tension deserves explicit treatment in a synthesis page on the bias-variance trade-off in causal inference.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-09: Figure-fidelity fixes from the vault-wide confirming audit (AI-side figure QC) — added a caption-provenance disclosure note (source figures are bare-label; the italic descriptions are editorial, not verbatim source captions). Substantive layer unchanged → status `audit-passed` preserved. Verification ladder: L3.
- 2026-06-10 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 6 fixes applied: (1) CH18-D2-01 restored verbatim opening clause in Quotes block 3; (2) CH18-D6-01 corrected Section 18.2 page range p.243→p.242; (3) CH18-D2-02 restored "As discussed in Section 13.5," in Quotes block 5; (4) CH18-D6-02 narrowed Figure 18.3 citation p.244-245→p.244; (5) CH18-D3-01 restored verbatim wording in inline quote; (6) CH18-D9-01 disambiguated TL;DR figure range to exclude Figure 18.5 counterexample; (7) NEW-1 corrected M-bias bullet page citation p.246→p.245. Status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-12 — Cross-model check-triage-fix gate (`/cross-verify`, v2.4 `audit-passed → ai-verified`; verifier codex(gpt-5.5), single call, 2 rounds). Round 1 caught 3 page-locator errors, all fixed: (1) §Background "concept of confounding does not even apply" cited p.242 → p.241 (passage precedes the source's "242" running-header marker; chapter opens on p.241); (2) §Quotes Quote 2 same passage p.242 → p.241; (3) §Results Figure 18.3 selection-bias-under-alternative cited "p.244-245" → "p.244" (passage ends before the source's "245" marker; matches §Methods L50 and the prior CH18-D6-02 narrowing that missed this instance). Round 2 (full re-run): locator fixes held; 0 confirmed → converged → promoted ai-verified. Quote-1/Quote-3 backticks around `L`/`X` resolved-in-favour (markdown rendering of source variables, content identical, ch13 precedent). Report: `_meta/audit-reports/2026-06-12-xmodel-hernan-2020-what-if-ch18-variable-selection-and-high-dimensional-data.md`. Verification ladder: cross-model gate.
- 2026-06-21 — [hardening-sweep] (full-80 batch2, audit-only — status stays ai-verified; beyond-cosmetic edits → queued for stale-reverify): 2 confirmed fixes, both PDF-confirmed (book p.241): (1) §Background verbatim quote restored the em-dash flattened to a comma — "…the untreated `A = 0`, or, equivalently…" → "…`A = 0`—or, equivalently…" (source p.241 reads "A = 0—or, equivalently"); (2) §Background cross-ref locator "discussed in Section 15.5 (p. 242)" → "(p. 241)" (the recap sentence sits on the chapter-opening page 241). Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch2.md`.

</details>
