---
title: "Average treatment effect (ATE)"
type: estimand
tags: [ATE, ATT, ATC, CATE, PATE, SATE, estimand, target-population, effect-modification, potential-outcomes, observational, RCT]
created: 2026-12-22
last_updated: 2026-12-23
status: audit-passed
audit_scope: facts-only
audited_on: 2026-12-23
audited_by: CI-wiki-audit-v0.25
sources: [hernan2020causalinferencewhat, li2024sta640causalinference]
paradigm: Rubin
estimand: ATE
drafted_by: claude(claude-opus-5-6)
---
> **Status: audit-passed.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model. It has not yet passed the cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

# Average treatment effect (ATE)

## TL;DR

The **average treatment effect (ATE)** is the difference between the mean outcome if everybody in a population were treated and the mean outcome if nobody were, $`\mathbb{E}[Y(1) - Y(0)]`$ (STA640 Ch 1, slides 18 and 24). *What If* speaks of the **average causal effect** and writes the same contrast with $`Y^{a=1}`$ and $`Y^{a=0}`$ (*What If* Ch 1 source page, § Methods and § Common confusions). The number belongs to a population as much as to a treatment: if the effect differs between kinds of people, it changes with their mix (*What If* Ch 4, §4.3). It averages the conditional effects (CATE) over the covariates, and it is in general not the effect in the treated (ATT). Randomization with one and the same probability for everybody identifies it by design if everybody takes the treatment assigned; in observational data the usual route needs unconfoundedness and overlap. Both rest on SUTVA (no interference between persons, no different versions of the treatment). Which of ATE, ATT and the effect in the overlap population to choose is the subject of [ate-vs-att-vs-ato](../comparisons/ate-vs-att-vs-ato.md).

This page is about a treatment with two levels given at one time. For a treatment that varies over time, the average causal effect is a contrast between two treatment strategies and is not uniquely defined until they are named (*What If* Ch 19, §19.1, p. 256; [g-methods](../methods/g-methods.md)). *What If* Ch N and STA640 Ch N refer to Hernán & Robins 2020 and to Fan Li's course slides, as recorded on the vault's chapter pages.

## Definition

Each person has two potential outcomes, $`Y(1)`$ under treatment and $`Y(0)`$ under control, of which at most one is observed (STA640 Ch 1, slides 18-19). The ATE is the individual effect $`Y(1) - Y(0)`$ averaged over a target population:

```math
\tau^{\text{ATE}} = \mathbb{E}[Y(1) - Y(0)].
```

**Effect measures.** For a binary outcome let $`\mu_1 = \Pr(Y(1)=1)`$ and $`\mu_0 = \Pr(Y(0)=1)`$, the causal risks. The same two numbers give three effect measures: the risk difference $`\mu_1 - \mu_0`$, which is the ATE, the risk ratio $`\mu_1/\mu_0`$, and the odds ratio $`\frac{\mu_1/(1-\mu_1)}{\mu_0/(1-\mu_0)}`$ (STA640 Ch 1, slide 26).

- **The null is common to all three.** No average causal effect means a risk difference of 0, a risk ratio of 1 and an odds ratio of 1 (*What If* Ch 1 source page, § Methods). It does not mean that nobody is affected (§ An average depends on who is averaged).
- **The difference is an average of individual effects; the ratio in general is not.** The ratio $`\mathbb{E}[Y(1)]/\mathbb{E}[Y(0)]`$ is "not an average of individual causal effect unless the effect is homogeneous" (STA640 Ch 1, slide 25).
- **These are contrasts of potential outcomes.** The measures computed from the observed treated and untreated groups differ from them when there is confounding (STA640 Ch 1 source page, § Common confusions).

## Which population: sample, population and mixed versions

| Version | Definition | What the decks say about it |
|---|---|---|
| Population ATE (PATE) | $`\mathbb{E}[Y(1) - Y(0)]`$ in a super-population from which the study sample was drawn | The version that STA640 Ch 2.1 calls simply "ATE" once it has introduced both (slides 21-23). In Bayesian inference it is a population parameter that does not depend on how $`Y(1)`$ and $`Y(0)`$ are associated (STA640 Ch 10, slides 10-13) |
| Sample ATE (SATE) | $`\frac{1}{N}\sum_i \{Y_i(1) - Y_i(0)\}`$, the effect among the people studied | Often of interest in trials, rarely in observational studies (STA640 Ch 2.1, slides 21-23). In Bayesian inference the missing outcomes have to be imputed, and the result depends on the association between $`Y(1)`$ and $`Y(0)`$ (STA640 Ch 10, slides 10-15) |
| Mixed ATE (MATE) | $`\frac{1}{N}\sum_i \tau(X_i)`$, the CATE averaged over the covariates of the people studied | A convenient approximation to the PATE (STA640 Ch 10, slides 10-13) |

The two decks weigh the distinction differently. Ch 2.1 says that the theoretical difference between PATE and SATE matters little in practice (slides 22-23). Ch 10, which is about Bayesian inference, treats them as versions of the ATE with different uncertainty: the SATE has less uncertainty and a shorter credible interval than the PATE and the MATE, because its uncertainty comes only from imputing outcomes (STA640 Ch 10, slide 17).

*What If* adds a caution about the population version. In most studies nobody is sampled at random from a nearly infinite population; the super-population "is generally a fiction", kept because it leads to simple statistical methods and supports generalization, and confidence intervals computed under it are best read as what-if statements (*What If* Ch 10, §10.3).

## An average depends on who is averaged

A variable is an **effect modifier** if the average effect of treatment varies across its levels; whether it does can depend on the effect measure, and the book considers only variables that are not affected by the treatment (*What If* Ch 4, §4.1). With effect modification the average effect depends on the distribution of the modifiers in the population (*What If* Ch 4, §4.3). For the ATE it is modification of the risk difference that counts: in another example of the book the risk difference is 0.1 in both strata while the risk ratios are 1.1 and 2 (§4.1), so the ATE is 0.1 whatever the mix of the two strata, as long as the risks within them stay the same (wiki inference). In the book's teaching example with 20 people, a heart transplant raises the risk of death in the ten women from 0.4 to 0.6 and lowers it in the ten men from 0.6 to 0.4. The risk difference in the whole group is 0, although it is 0.2 in women and -0.2 in men; a population with more women than men would show a harmful average effect (*What If* Ch 4, §4.1 and §4.3). So:

- an ATE should come with the population to which it refers: the book speaks of the average causal effect "in a population with a particular mix of causal effect modifiers" (*What If* Ch 4, §4.3, p. 51);
- carrying an ATE over to another population may be justified if the two populations are similar in the distribution of effect modifiers, in the definition of the treatment and in the pattern of interference (*What If* Ch 4, Fine Point 4.2, p. 54). This is "an unverifiable assumption that relies heavily on subject-matter knowledge" (*What If* Ch 4, §4.3, p. 52);
- the average can hide opposite effects in subgroups. As a general rule, the book finds it more informative to report the two counterfactual risks in every level of a modifier than only their ratio or difference (*What If* Ch 4, §4.3, p. 53).

## Relation to CATE, ATT and ATC

- **CATE.** The conditional effect is $`\tau(x) = \mathbb{E}[Y(1) - Y(0) \mid X=x]`$, and the ATE is its mean over the covariate distribution, $`\mathbb{E}_x[\tau(x)]`$ (STA640 Ch 1, slide 24). For the risk ratio the population value is also a weighted average of the values within strata, with other weights (*What If* Ch 4, Technical Point 4.3). For the odds ratio this fails: the population value can lie outside the range of the stratum values even when treated and untreated are exchangeable (*What If* Ch 4, Fine Point 4.3).
- **ATT and ATC.** These average the individual effect over the treated and over the controls, and $`\tau^{\text{ATE}} = \Pr(Z=1)\,\tau^{\text{ATT}} + \Pr(Z=0)\,\tau^{\text{ATC}}`$, where $`Z`$ is the treatment. The relation holds for differences, not for ratios (STA640 Ch 3.1, slides 6-7).
- **When they agree.** In a randomized experiment in which everybody has the same probability of treatment the three are equal, because the groups are comparable in expectation; in observational studies the ATE usually differs from the other two (STA640 Ch 3.1, slides 6-7). A constant individual effect is a second case in which they agree (STA640 Ch 1 source page, § Common confusions). The weaker condition is on [ate-vs-att-vs-ato](../comparisons/ate-vs-att-vs-ato.md).

## Identification

**In a randomized experiment** with the same probability of treatment for everybody, assignment does not depend on the potential outcomes, so the ATE equals the difference of the observed group means, $`\mathbb{E}[Y \mid Z=1] - \mathbb{E}[Y \mid Z=0]`$, without a model and without conditioning on covariates. SUTVA (below) is still required (STA640 Ch 2.1, slides 2-3 and § Identification of the source page; Ch 1, slides 18 and 21). If people do not all take the treatment assigned, the contrast by assignment is the intention-to-treat effect, not the effect of the treatment (*What If* Ch 16, p. 213). If the probability differs between levels of a covariate (a conditionally randomized experiment), the analysis has to adjust for that covariate, for example by standardization or IP weighting (*What If* Ch 4, §4.2).

**In observational data** the deck names two conditions, together called strong ignorability (STA640 Ch 3.1, slides 8-11):

1. **Unconfoundedness** given the pre-treatment covariates $`X`$ (STA640 Ch 1, slide 31), $`\{Y(0), Y(1)\} \perp\!\!\!\perp Z \mid X`$ ([conditional-exchangeability](../assumptions/conditional-exchangeability.md)). It is untestable in most observational studies, but it can sometimes be tested indirectly, and the sensitivity of the result to it can be checked.
2. **Overlap**, $`0 < \Pr(Z=1 \mid X) < 1`$ for all $`X`$ ([positivity](../assumptions/positivity.md)). It can be checked in the data, and it is harder to satisfy the more covariates there are (STA640 Ch 3.1, slides 9-10). For the ATE it has to hold at every level of the covariates, whereas the effect in one stratum needs it in that stratum only (*What If* Ch 4, §4.6).

Behind both stands **SUTVA**: no interference between persons and no different versions of the treatment, so that the observed outcome is the potential outcome under the treatment received; STA640 calls these very strong assumptions, although they seem trivial (STA640 Ch 1, slide 21; [consistency](../assumptions/consistency.md)). Then two formulae, with $`\mu_z(X) = \mathbb{E}[Y \mid Z=z, X]`$ and the propensity score $`e(X) = \Pr(Z=1 \mid X)`$ ([propensity-score](../methods/propensity-score.md)), give the same quantity (STA640 Ch 3.1, slide 11):

```math
\tau^{\text{ATE}} = \mathbb{E}\{\mu_1(X) - \mu_0(X)\} = \mathbb{E}\left\{\frac{ZY}{e(X)} - \frac{(1-Z)Y}{1-e(X)}\right\}.
```

All of this presumes that there is no selection bias and no measurement bias, two systematic biases that *What If* names beside confounding (Ch 10 source page, § Background). Selection bias can arise in randomized trials too (STA640 Ch 1, slide 7). The effect in the treated asks for less: exchangeability is needed for the outcome under no treatment only (*What If* Ch 4, Technical Point 4.1).

## Method pages that estimate it

| Page | Route to the ATE | One condition to keep in mind (not a full list) |
|---|---|---|
| [g-formula](../methods/g-formula.md) | The first formula: predict both outcomes for everybody from an outcome model, then average (STA640 Ch 3.1, slides 11-14) | In observational data the estimator with a linear outcome model does not converge to the ATE as the sample grows if that model is misspecified (STA640 Ch 3.1, slide 14) |
| [ip-weighting](../methods/ip-weighting.md) | The second formula: weight by the inverse probability of the treatment received (STA640 Ch 3.1, slides 11-12) | With little overlap, large bias and variance (STA640 Ch 3.1, slide 10) |
| [g-estimation](../methods/g-estimation.md) | A model for the effect within levels of the covariates; the average effect in the study population follows by averaging over the covariates of its members (*What If* Ch 14, §14.6, p. 197) | Leaving existing effect modification out of the model generally leads to bias (*What If* Ch 14, §14.6, p. 196) |
| [instrumental-variable-estimation](../methods/instrumental-variable-estimation.md) | The usual instrumental-variable estimand equals the ATE under the three instrumental conditions and a homogeneity condition on the additive scale (*What If* Ch 16, §16.3), which is often implausible (pp. 214-216) | Under monotonicity instead, and with a dichotomous instrument that itself causes the treatment, the same expression is the effect in the compliers (LATE), not the ATE. Monotonicity is not always plausible in observational studies either. The instrumental conditions alone give only bounds (*What If* Ch 16, pp. 212, 219-220 and 224), and only one of the three, the association of the instrument with the treatment, is empirically verifiable (p. 211) |

A [doubly robust estimator](../methods/doubly-robust-estimation.md) combines the first two routes (STA640 Ch 3.1, slide 12). Standardization and IP weighting are not tied to the ATE: both can also target conditional effects (*What If* Ch 4, §4.6), and both have a version for the treated (*What If* Ch 4, Technical Point 4.1). The umbrella page for the first three rows is [g-methods](../methods/g-methods.md); matching, and weights for other populations, are on [psm-vs-ipw](../comparisons/psm-vs-ipw.md). Regression by itself does not take a lack of overlap into account: where overlap is poor, model-based results lean on extrapolation (STA640 Ch 3.1, slides 17-18 and 20).

## Paradigm note

`paradigm: Rubin`. The estimand is written in potential outcomes, and the pages for *What If* Ch 1 and for the four STA640 decks cited here carry this value. The other *What If* chapters cited here carry `hybrid` or `Robins`; they are not used for the definition above. The label classifies the grounding pages and is no claim about who first defined the quantity.

## Connections

- [src-hernan-2020-what-if-ch1-a-definition-of-causal-effect](../sources/src-hernan-2020-what-if-ch1-a-definition-of-causal-effect.md) (grounds): the average causal effect and the causal null.
- [src-hernan-2020-what-if-ch4-effect-modification](../sources/src-hernan-2020-what-if-ch4-effect-modification.md) (grounds): dependence on effect modifiers, transportability, collapsibility, effect in the treated.
- [src-hernan-2020-what-if-ch10-random-variability](../sources/src-hernan-2020-what-if-ch10-random-variability.md): the super-population as a fiction.
- [src-hernan-2020-what-if-ch14-g-estimation-of-structural-nested-models](../sources/src-hernan-2020-what-if-ch14-g-estimation-of-structural-nested-models.md): from effects within levels of the covariates to the population average.
- [src-hernan-2020-what-if-ch16-instrumental-variable-estimation](../sources/src-hernan-2020-what-if-ch16-instrumental-variable-estimation.md): homogeneity for the ATE, monotonicity for the LATE.
- [src-hernan-2020-what-if-ch19-time-varying-treatments](../sources/src-hernan-2020-what-if-ch19-time-varying-treatments.md): the average causal effect of a treatment that varies over time.
- [src-li-2024-sta640-ch01-introduction](../sources/src-li-2024-sta640-ch01-introduction.md) (grounds): the estimands, the effect measures, SUTVA.
- [src-li-2024-sta640-ch02-1-rct-fisher-neyman](../sources/src-li-2024-sta640-ch02-1-rct-fisher-neyman.md) (grounds): population and sample ATE; identification by randomization.
- [src-li-2024-sta640-ch03-1-observational-outcome-regression](../sources/src-li-2024-sta640-ch03-1-observational-outcome-regression.md) (grounds): strong ignorability, the two formulae, the relation to ATT and ATC.
- [src-li-2024-sta640-ch10-bayesian-causal](../sources/src-li-2024-sta640-ch10-bayesian-causal.md) (grounds): the three versions, the mixed one included.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes), [positivity](../assumptions/positivity.md) (assumes), [consistency](../assumptions/consistency.md) (assumes): the conditions for identification in observational data.
- [doubly-robust-estimation](../methods/doubly-robust-estimation.md), [tmle](../methods/tmle.md)
- [ate-vs-att-vs-ato](../comparisons/ate-vs-att-vs-ato.md): which target population to choose.
- [intention-to-treat](intention-to-treat.md), [per-protocol](per-protocol.md): effects of being assigned to a strategy and of adhering to one.
- [controlled-direct-effect](controlled-direct-effect.md): an effect with a mediator held fixed.

## Common confusions

Per vault `CLAUDE.md` § Disambiguation Dictionary:

- **ATE vs ATT (row 2).** The same individual effects averaged over everybody or over the treated. The row's examples of methods are examples: standardization can also give the effect in the treated (*What If* Ch 4, Technical Point 4.1).
- **Causal vs Surrogate effect modifier (row 8).** The ATE can differ by a variable that is only a marker. In the book's example nationality is a surrogate effect modifier and quality of care the causal one (*What If* Ch 4, §4.2, p. 50).
- **Confounding vs Selection bias (row 7).** Unconfoundedness rules out unobserved confounders (STA640 Ch 3.1, slide 8); that there is no selection bias is a separate condition (§ Identification).
- **ATE vs LATE** (no Dictionary row). Under monotonicity, and with a dichotomous causal instrument, an instrumental-variable estimate refers to the compliers, a group that cannot in general be identified in the data (*What If* Ch 16, pp. 217, 219 and 224). For a surrogate instrument, one that is only associated with the treatment through an unmeasured causal instrument, this reading is questionable (*What If* Ch 16, pp. 210 and 220).
- **Conditional vs Marginal effect measure (row 11).** The CATE is conditional, the ATE marginal. For the risk difference and the risk ratio the two coincide when there is no effect modification on that scale; for the odds ratio they can differ even then (row 11; *What If* Ch 4, Fine Point 4.3).
- **ITE vs CATE (row 33).** The ATE averages both, but they are different estimands that are "often conflated in the literature" (STA640 Ch 1, slide 24).
- **Estimand vs Estimator vs Estimate (row 12).** The ATE is the target. The difference in means is one estimator of it, and an unbiased one in a completely randomized experiment, over the possible assignments and the random sampling of the participants from the population (STA640 Ch 2.1, slides 22 and 24).
- **Identification vs Estimation (row 13).** The two formulae above say that the ATE is a function of the observed distribution under the assumptions; the method table lists ways to estimate it from a sample.
- **SUTVA vs Consistency and no interference (row 34).** STA640 bundles the two conditions; *What If* states no interference separately (*What If* Ch 1, Fine Point 1.1).
- **Conditional exchangeability vs No unmeasured confounding (row 1).** Names for the first condition above. STA640 Ch 1 also calls it ignorability (slide 33); *strong* ignorability includes overlap (STA640 Ch 3.1, slide 9).
- **ITT effect** (no row of its own against the ATE; row 4 sets it against the per-protocol effect). The intention-to-treat effect is an average causal effect too, but of assignment, not of the treatment taken (*What If* Ch 16, p. 213). An average effect reported from a trial should therefore say which of the two it is (wiki inference).

## Personal Notes
