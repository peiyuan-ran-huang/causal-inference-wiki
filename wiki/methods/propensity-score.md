---
title: "Propensity score"
type: method
tags: [propensity-score, balancing-score, covariate-balance, overlap, matching, stratification, weighting, IPW, GPS, variable-selection, confounding, observational]
created: 2026-12-22
last_updated: 2026-12-23
status: audit-passed
audit_scope: facts-only
audited_on: 2026-12-23
audited_by: CI-wiki-audit-v0.25
sources: [hernan2020causalinferencewhat, li2024sta640causalinference]
paradigm: Rubin
drafted_by: claude(claude-opus-5-6)
---
> **Status: audit-passed.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model. It has not yet passed the cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

# Propensity score

## TL;DR

The **propensity score** is the probability of receiving treatment given the measured pre-treatment covariates, $`e(X) = \Pr(Z=1 \mid X)`$ (STA640 Ch 3.2, slide 2; *What If* Ch 15, p. 201). The definition goes back to Rosenbaum and Rubin (1983) (STA640 Ch 3.2, slide 2). Two results make it useful. Among people with the same score, the measured covariates have the same distribution in the treated and the untreated; and if the covariates are enough to control confounding, the score alone is enough. Adjustment for many covariates can therefore be replaced by adjustment for one number. The score is not an effect estimate. It is typically a first step, followed by stratification, matching, weighting, regression or standardization. It balances only what was measured and put into it, and confounding by unmeasured factors can remain. In most observational studies it is unknown and has to be estimated, and the main aim of the model is covariate balance and overlap, not good prediction of treatment (STA640 Ch 3.2, slides 6 and 8). Matching against weighting is the subject of [psm-vs-ipw](../comparisons/psm-vs-ipw.md); the weights themselves are on [ip-weighting](ip-weighting.md).

*What If* Ch N and STA640 Ch N refer to Hernán & Robins 2020 and to Fan Li's course slides, as recorded on the vault's chapter pages. *What If* writes $`\pi(L) = \Pr[A=1 \mid L]`$ for the same probability; this page uses the notation of the slides. Unless stated otherwise the treatment has two levels and is given at one time.

## What the score is and what it does

**Definition.** $`e(X) = \Pr(Z=1 \mid X)`$, where $`X`$ are pre-treatment covariates. In an ideal randomized trial in which half of the people are assigned to treatment it is 0.5 for everybody (*What If* Ch 15, p. 201). In most observational studies it is unknown (STA640 Ch 3.2, slide 6).

**Property 1: balance.** Within levels of the score, treatment is independent of the covariates that went into it:

```math
Z \perp\!\!\!\perp X \mid e(X)
```

(STA640 Ch 3.2, slide 3; *What If* Ch 15, p. 201). This is a statement about the distribution of $`X`$ in the super-population; in the study population the true score balances the covariates "only approximately" (*What If* Ch 15, p. 201, margin). It says nothing about potential outcomes (STA640 Ch 3.2, slide 4), so it holds whether or not there is unmeasured confounding.

**Property 2: one number is enough.** If treatment is unconfounded given $`X`$, it is unconfounded given $`e(X)`$:

```math
\{Y(1), Y(0)\} \perp\!\!\!\perp Z \mid X \;\Longrightarrow\; \{Y(1), Y(0)\} \perp\!\!\!\perp Z \mid e(X)
```

(STA640 Ch 3.2, slide 5). *What If* states for each potential outcome separately that $`Y^a \perp\!\!\!\perp A \mid L`$ implies $`Y^a \perp\!\!\!\perp A \mid \pi(L)`$ (Ch 15, p. 202). Positivity carries over in both directions: it holds within levels of the score if and only if it holds within levels of the covariates (*What If* Ch 15, p. 202). In the causal diagram of *What If*, the score is a node between the covariates and treatment that is fully determined by the covariates. It blocks all backdoor paths between treatment and the covariates, which is a graphical proof that adjusting for it is sufficient (*What If* Ch 15, Figure 15.2 and Technical Point 15.1, p. 202).

**Balancing scores.** Any function $`b(X)`$ of the covariates with $`Z \perp\!\!\!\perp X \mid b(X)`$ is a balancing score, and exchangeability and positivity carry over from the covariates to it (*What If* Ch 15, Technical Point 15.1, p. 202). The propensity score is the coarsest one (STA640 Ch 3.2, slide 3): it is a function of every balancing score. The slide states this relation the other way round, with every balancing score a function of $`e(X)`$. The definition shows which direction is right: the full covariate vector is itself a balancing score, and it cannot in general be recovered from $`e(X)`$ (wiki inference).

**A prognostic score is something else.** It summarizes the relation of the covariates to the outcome under no treatment, $`Y^{a=0} \perp\!\!\!\perp L \mid s(L)`$, in the notation of *What If*. Methods based on it need stronger assumptions and cannot be readily extended to time-varying treatments (*What If* Ch 15, Technical Point 15.1, p. 202).

## Building the score

The analysis typically has two stages: estimate the score, then estimate the effect with it (STA640 Ch 3.2, slide 7). The first stage is a loop (STA640 Ch 3.2, slides 8-9 and 13):

1. Fit an initial model, most commonly a logistic regression of treatment on the covariates.
2. Compare the distribution of the estimated score between the groups. If the range without overlap is large, discard the people in it.
3. Check the balance of the covariates in the way that fits the second stage (§ Checking balance).
4. If covariates are seriously unbalanced, add higher-order terms, splines or interactions and fit again, until most are balanced.

According to the deck the loop may run several times "without data snooping problem"; in its flowchart the outcomes are compared only once balance has been reached (STA640 Ch 3.2, slide 13). Discarding people in step 2 changes the group to which the result refers: in the deck on weighting, trimming by the score is a target population of its own (STA640 Ch 3.4, slide 21).

**The aim is balance, not prediction.** The main purpose of the model is overlap and balance, "instead of 'finding a perfect fit' or 'prediction' of propensity score" (STA640 Ch 3.2, slide 8). *What If* agrees: propensity models "do not need to predict treatment very well. They just need to include the variables L that guarantee exchangeability" (*What If* Ch 15, p. 207). So a model that predicts treatment better is not necessarily a better one.

**How flexible should the model be?** Effect estimates can be sensitive to a misspecified score (STA640 Ch 3.2, slide 12). The options named are splines, tree-based methods, boosting and super learners. In low dimensions the deck sees no advantage in them; the lecturer's experience is that logistic regression with some interactions is usually good enough (STA640 Ch 3.2, slide 12). In high dimensions it points to double machine learning, which models both the outcome and the score (same slide). *What If* Ch 18 gives the reason for combining the two: in high-dimensional settings predictive machine learning alone does not suffice to adjust for confounding and has to be used with doubly robust estimators, sample splitting and cross-fitting if the 95% Wald confidence intervals are to be valid (p. 247), and an estimator that rests on inverse-probability weights alone, or on the outcome model alone, cannot in general give a valid Wald confidence interval there (p. 248). As long as the important covariates are balanced, overfitting is usually not a concern (STA640 Ch 3.2, slide 8). R packages named by the decks are `twang` for boosted models (STA640 Ch 3.2, slide 12), `Matching` and `MatchIt` for matching (STA640 Ch 3.3, slides 12-15) and `PSweight` for weighting (STA640 Ch 3.4 and Ch 3.6 source pages, § Methods).

### Which covariates to include

STA640 Ch 3.2 admits only pre-treatment covariates, because conditioning on post-treatment variables induces bias (slide 14). *What If* Ch 18 is less strict about time order: a variable that comes after treatment but is not affected by it can be used to block a backdoor path; in its example the association adjusted for that variable is unbiased and the unadjusted one is biased (Figure 18.5, p. 245). The deck sorts the pre-treatment covariates into three kinds (slide 14):

| Kind | Predicts | Advice of the deck |
|---|---|---|
| Confounders | Treatment and outcome | Include, to remove confounding |
| Prognostic covariates | Outcome only | Include, to gain precision |
| Instruments | Treatment only | Exclude: they lead to bias and loss of efficiency |

The cited pages do not put the case against instruments equally strongly:

- STA640 Ch 3.2 says that including them leads to bias, and calls them bias amplifiers (slide 14).
- *What If* Ch 15 says that including them "may amplify bias due to unmeasured variables", and that covariates strongly associated with treatment but not needed for exchangeability can give estimates with very large variances, or even amplify bias that is already present (p. 207).
- *What If* Ch 18 says that amplification is "not guaranteed": adjusting for an instrument could also reduce the bias from an unmeasured confounder, and in general one cannot know which will happen. It is guaranteed if all equations of the underlying structural model are linear. The chapter still lists instruments among the variables that may introduce or amplify bias and that ideally stay out of the adjustment set (p. 246).

Two further cautions concern the choice itself (see also [collider-bias](../pitfalls/collider-bias.md)). A covariate can be measured before treatment and still be a collider on a path from treatment to outcome, and adjusting for it then introduces bias (*What If* Ch 18, p. 245). And no statistical procedure can tell a collider from a confounder: "there is no way to distinguish a collider from a confounder by using data only" (*What If* Ch 18, p. 245). Automatic selection of covariates for prediction, by stepwise procedures or machine learning, "may result in inflated variances and greater bias" when it is applied to causal models (*What If* Ch 15, p. 207); STA640 Ch 3.2, by contrast, names stepwise selection as one way to obtain the initial fit (slide 9). Using the data to drop covariates that are associated with treatment but not so much with the outcome also means that the 95% confidence interval can no longer be guaranteed to be valid (*What If* Ch 18, p. 251). The choice therefore rests on subject-matter knowledge, which may itself be insufficient (*What If* Ch 18, pp. 246 and 250).

### Checking balance

Where to look depends on the second stage: within each stratum for stratification, in the matched sample for matching, and in the weighted groups for weighting (STA640 Ch 3.2, slide 10). The deck names the absolute standardized difference (ASD) as a measure and a histogram or density of the estimated score by group as a picture (same slide); it gives no cut-off for acceptable balance. The deck on randomized experiments names a common threshold of 0.1, which it calls ad hoc, for the standardized difference that does not depend on the sample size (STA640 Ch 2.2, slides 3-4, citing Austin 2011).

Good balance has limits as evidence:

- **It covers only what was specified.** The balancing methods of the deck are designed to balance the functions of the covariates that the analyst specifies. An interaction that matters for the outcome and is left out may stay severely unbalanced, and the result is then still biased (STA640 Ch 3.4, slides 48-49).
- **It does not prove that the model is right.** With a logistic model fitted by maximum likelihood, overlap weights balance the means of the included covariates exactly, even if the model is wrong (STA640 Ch 3.4, slides 27-30).
- **It says nothing about unmeasured covariates.** Randomization balances both kinds; the score balances only the measured ones (*What If* Ch 15, pp. 201-202).

## What the score is used for

The NHEFS column gives the estimates of *What If* Ch 15 for quitting smoking and weight gain, in kg (p. 203). All come from the uncensored people and refer to the weight gain if nobody had been censored.

| Use | What is done | What to watch | NHEFS |
|---|---|---|---|
| **Stratification** | Divide people by quantiles of the score, compare the groups within strata, average over the strata by their size (STA640 Ch 3.3, slides 4-6). The average is for differences; it is not generally applicable to a non-linear contrast such as a ratio (slide 3) | In general the distribution of the score still differs between the groups within some strata, so some confounding can remain (*What If* Ch 15, p. 203). The estimator is asymptotically biased and less efficient than weighting or matching (STA640 Ch 3.3, slide 6) | 3.5 (95% CI 2.6, 4.4) in a model with deciles and no product terms, that is, assuming no effect modification by the score; estimated in each decile, the effect ranged from 0.0 to 6.6, with wide intervals; apparent effect modification by the score might be explained by residual confounding that differs between the strata (*What If* Ch 15, Fine Point 15.2, p. 206). This is the analysis of *What If*, not the size-weighted average of the deck |
| **Regression on the score** | Put the score into an outcome model as a continuous covariate (*What If* Ch 15, p. 203) | The relation between score and outcome has to be modelled correctly; flexible models such as cubic splines help (same page). Keeping everybody in the analysis, as *What If* does here, treats the lack of untreated people with high scores as due to chance, that is, as random nonpositivity (*What If* Ch 15, p. 204) | 3.6 (95% CI 2.7, 4.5), from a model that, if its parametric assumptions (including a linear relation) are correct and exchangeability and positivity hold, estimates the average causal effects within all levels of the score (*What If* Ch 15, p. 203) |
| **Standardization** | Standardize over the distribution of the score instead of the covariates (*What If* Ch 15, p. 203); the procedure is on [g-formula](g-formula.md) | As for regression, since it starts from the outcome model given the score | 3.6 (95% CI 2.7, 4.6), the effect in the entire study population |
| **Matching** | Pair people from the two groups with close scores (*What If* Ch 15, p. 204); see [psm-vs-ipw](../comparisons/psm-vs-ipw.md) | People without a match are left out, so the result may refer to a part of the study population that is hard to describe (*What If* Ch 15, pp. 204-205). If the criteria for closeness are too loose, exchangeability does not hold in the matched population (p. 204). If they are too tight and many people are excluded, the 95% confidence interval of the effect estimate may be wider (p. 204). In matching with replacement, some people, especially those with extreme scores, can be matched many times and so heavily influence the estimate, similar to extreme weights in weighting (STA640 Ch 3.3, slide 14). For nearest-neighbour matching in general, with replacement and a fixed number of matches, the deck calls the estimator generally biased, with an asymptotic bias that shrinks more slowly the more continuous covariates are matched on (STA640 Ch 3.3, slide 8); matching on the score alone keeps that number at one (wiki inference) | no estimate on the chapter page |
| **Weighting** | Weight by functions of the score, chosen for the target population (STA640 Ch 3.4, slides 17-22); see [ip-weighting](ip-weighting.md) | Inverse-probability weights become extreme where the score is near 0 or 1 (STA640 Ch 3.4, slides 11-16), and they are more sensitive to a misspecified score (slide 8) | on the page of the method |

Some points that belong to the score rather than to one method:

- **The use decides the population.** Weights can be chosen for the whole population, the treated, the controls or the overlap population (STA640 Ch 3.4, slide 21), and matching each treated person while leaving out the unmatched untreated gives the effect in the treated (*What If* Ch 15, §15.4 and Fine Point 15.2). Naming the method is not enough, because different ways of matching can give different target populations (STA640 Ch 3.3, slides 12-15). Which population to want is discussed on [ate-vs-att-vs-ato](../comparisons/ate-vs-att-vs-ato.md).
- **How many strata?** Cochran (1968) showed for a continuous covariate that five or more classes remove about 90% of the bias across a large class of models; the lecturer finds five blocks usually not enough and suggests a higher number such as ten (STA640 Ch 3.3, slides 4-6).
- **The simple regression has an unexpected target.** In a least-squares regression of the outcome on treatment and the score, fitted in the population, the coefficient of treatment equals the effect in the overlap population, where each person counts in proportion to $`e(X)(1-e(X))`$, most at a score of 0.5 (STA640 Ch 3.4, slides 21 and 25), if treatment is unconfounded given the covariates and the model for the score is correct, whatever the form of the true outcome model, and also if the score is 0 or 1 for some people (STA640 Ch 3.4, slides 50-51, citing Ding 2024). Estimated from a sample, the coefficient is consistent for the ATE if, in addition to a correct score, the outcome is linear in treatment and score (slide 50). The linear form is sufficient, not necessary: with an effect that is the same for everybody, the effect in the overlap population is the ATE, whatever the form of the outcome model (wiki inference). The usual standard error is wrong, because it ignores that the score was estimated; the deck names the bootstrap instead (STA640 Ch 3.4, slide 52).
- **Standard errors.** For weighting, the deck names a sandwich estimator that accounts for the estimation of the score, or a bootstrap that estimates the score again in every resample (STA640 Ch 3.4, slides 7-8). For nearest-neighbour matching with replacement and a fixed number of matches, the bootstrap standard error is itself generally biased (STA640 Ch 3.3, slide 9).
- **Estimated can be better than known.** With inverse-probability weights for the ATE, using the estimated score is asymptotically more efficient than using the true one. This does not extend to the effect in the treated or in the overlap population (STA640 Ch 3.4, slides 7-8).
- **Combination with an outcome model.** *What If* calls doubly robust methods, when possible, "a better alternative" than choosing between a model for the treatment and one for the outcome (*What If* Ch 15, Fine Point 15.1, p. 200). With poor overlap and untrimmed inverse-probability weights such an estimator is usually worse than the outcome model alone (STA640 Ch 3.5, slide 13). See [doubly-robust-estimation](doubly-robust-estimation.md).
- **A use without a causal claim.** Because the balancing property does not involve potential outcomes, the score can also serve to compare groups such as patients of different race at equal covariates. The result is descriptive, not causal, and still needs overlap (STA640 Ch 3.4, slides 56-59, a part of the deck that was not covered in lectures).

## More than two treatments, doses and repeated treatment

**Several unordered treatments.** The **generalized propensity score** is one probability per treatment, $`e_j(x) = \Pr(Z=j \mid X=x)`$, and the $`J`$ probabilities of a person add up to 1 (STA640 Ch 3.6, slides 8-10). For each treatment $`j`$ taken alone the two properties hold again, the second under **weak unconfoundedness**, $`Y(j) \perp\!\!\!\perp \mathbf{1}\{Z=j\} \mid X`$. In general there is no single number given which all potential outcomes are jointly independent of treatment, which, according to the deck, suggests that the advantages of the propensity score do not carry over to several treatments (same slides). Overlap is also much harder to satisfy (STA640 Ch 3.6, slides 6-7).

**Ordered treatments.** Under strong unconfoundedness (all potential outcomes jointly) and a correct proportional-odds model for the treatment, the linear predictor is a single balancing score, and one can stratify, weight or match on it (STA640 Ch 3.6, slides 39-43).

**Continuous treatments.** The score becomes a conditional density of the dose given the covariates, evaluated at the dose received (STA640 Ch 3.6, slides 44-59). A full dose-response curve requires that everybody could have received any dose, which the deck calls "practically impossible". It also reports, from simulations by Zhao et al. (2020), that all estimators of the curve based on the score are "generally biased", and the lecturer advises grouping the dose into ordered categories (STA640 Ch 3.6, slides 55-59). *What If* says that methods based on the score, other than IP weighting, g-estimation and related doubly robust estimators, "are difficult to generalize to non-dichotomous treatments" (*What If* Ch 15, p. 201, margin).

**Treatment that varies over time.** *What If* Ch 15 says that the simpler methods of outcome regression and propensity scores "do not work in general", because they are not designed for treatments that vary over time (p. 199). Part III of the book returns to [g-methods](g-methods.md), two of which, IP weighting and g-estimation, themselves use the estimated probability of treatment (p. 203). STA640 Ch 9 defines a **longitudinal propensity score**, the probability of treatment at time $`t`$ given the covariate history up to $`t`$ and the treatment history up to $`t-1`$. If treatment at each time is unconfounded given the evolving history (STA640 Ch 9 source page, § Common confusions), it is enough to adjust for the history of this score and of treatment instead of the full covariate history; the deck uses it in two ways, in the weights of marginal structural models and in a regression on the score history (slides 27-28). That regression takes more than an outcome model: as in the g-formula, the distributions of the later scores given the history have to be modelled too (slides 57-58). Positivity is needed at every time, and it becomes harder to satisfy as the number of time points grows (STA640 Ch 9, slides 13-15, and § Limitations of the source page). The reason why ordinary adjustment fails is on [treatment-confounder-feedback](../concepts/treatment-confounder-feedback.md).

## Identifying assumptions

The score adds no identifying power. The same three conditions are needed as for the methods of the earlier chapters (*What If* Ch 15, p. 202); in the first two the score can take the place of $`X`$:

1. **Conditional exchangeability** given the covariates in the score ([conditional-exchangeability](../assumptions/conditional-exchangeability.md)). It is assumed, not delivered by the score (STA640 Ch 3.2 source page, § Limitations).
2. **Overlap/positivity** (STA640 Ch 3.2 source page, § Connections; [positivity](../assumptions/positivity.md)). The plot of the score by group shows where it is in danger (STA640 Ch 3.2, slide 10). How much of it is needed depends on the target population ([ate-vs-att-vs-ato](../comparisons/ate-vs-att-vs-ato.md)). Matching on the score leaves out people without a counterpart (*What If* Ch 15, p. 204).
3. **Consistency** ([consistency](../assumptions/consistency.md)): well-defined interventions link the potential to the observed outcomes (*What If* Ch 15 source page, § Identification). The decks name SUTVA, which also includes no interference between persons (STA640 Ch 3.4, slide 58; Ch 3.6, slide 6).

Methods that rest on a score from a model in general also need that model to be correct, as outcome regression in general needs a correct model for the outcome (*What If* Ch 15, Fine Point 15.1, p. 200, and §15.5, p. 207). Doubly robust methods need only one of the two to be correct, and that is a large-sample property (STA640 Ch 3.5, slide 12). According to the deck the extra protection from the score is, empirically, somewhat limited: a misspecified outcome model usually leads to notable bias even if the score model is correct, and moderate misspecification of both can lead to large bias and variance (STA640 Ch 3.5, slide 24).

## Limitations

- **Measured covariates only.** Residual confounding by unmeasured factors remains possible (*What If* Ch 15, pp. 201-202).
- **Sensitive to the model.** Estimates of the effect can be sensitive to a misspecified score (STA640 Ch 3.2, slide 12).
- **Poor overlap hurts most uses.** Outcome regression becomes more sensitive to its model, matching leaves out more people, strata stay unbalanced within, and inverse-probability weights become extreme. Trimming and truncation of extreme scores are ad hoc repairs (STA640 Ch 3.4, slides 11-16). Overlap weights stay bounded, but they answer a question about the overlap population, not about everybody (STA640 Ch 3.4, slides 31 and 33), and a misspecified score also affects which population that is (STA640 Ch 3.5, slide 33).
- **A group defined by a score is hard to picture.** "[I]ndividuals do not come with a propensity score tattooed on their forehead", so it is hard to judge to whom a matched result applies; restriction on real-world variables such as age is easier to describe (*What If* Ch 15, p. 205).
- **One choice among several.** There is a trade-off between bias and variance in modelling the score instead of the outcome (STA640 Ch 3.2, slide 6). *What If* puts the question for a treatment given at one time as which nuisance parameters, those of the outcome model or those of the treatment model, we believe can be estimated more accurately (*What If* Ch 15, Fine Point 15.1, p. 200).

## Paradigm note

`paradigm: Rubin`. STA640 Ch 3.2 credits the definition to Rosenbaum and Rubin (1983) and *What If* Ch 15 the second property, and the pages of STA640 Ch 2.2, 3.2, 3.3, 3.4 and 3.6 carry this value. *What If* Ch 15 and Ch 18 and STA640 Ch 3.5 are `hybrid`; Ch 15 embeds the score in a causal diagram. STA640 Ch 9 is `Robins`; it is used here only for the longitudinal score. Rosenbaum and Rubin (1983) has no source page in the vault and is named as the cited pages name it.

`estimand` is omitted. The score is not tied to one estimand; the second stage, and any discarding of people before it, decides whether the result refers to everybody, the treated, the controls, the overlap population or a part of them.

## Connections

- [src-li-2024-sta640-ch03-2-observational-propensity-score](../sources/src-li-2024-sta640-ch03-2-observational-propensity-score.md) (grounds): definition, the two properties, building the score, covariate choice.
- [src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores](../sources/src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores.md) (grounds): balancing scores, the graphical proof, the uses with NHEFS estimates, limits.
- [src-li-2024-sta640-ch03-3-observational-stratification-matching](../sources/src-li-2024-sta640-ch03-3-observational-stratification-matching.md) (grounds): stratification and its bias.
- [src-li-2024-sta640-ch02-2-rct-covariate-adjustment](../sources/src-li-2024-sta640-ch02-2-rct-covariate-adjustment.md): the common threshold for the standardized difference.
- [src-li-2024-sta640-ch03-4-observational-ps-weighting](../sources/src-li-2024-sta640-ch03-4-observational-ps-weighting.md) (grounds): weights by target population, limits of balance checks, regression on the score.
- [src-li-2024-sta640-ch03-5-observational-doubly-robust](../sources/src-li-2024-sta640-ch03-5-observational-doubly-robust.md): doubly robust estimators under poor overlap.
- [src-li-2024-sta640-ch03-6-observational-non-binary-treatment](../sources/src-li-2024-sta640-ch03-6-observational-non-binary-treatment.md) (grounds): the generalized score.
- [src-li-2024-sta640-ch09-longitudinal-time-varying](../sources/src-li-2024-sta640-ch09-longitudinal-time-varying.md): the longitudinal score.
- [src-hernan-2020-what-if-ch18-variable-selection-and-high-dimensional-data](../sources/src-hernan-2020-what-if-ch18-variable-selection-and-high-dimensional-data.md) (grounds): colliders, instruments and automatic selection.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes), [positivity](../assumptions/positivity.md) (assumes), [consistency](../assumptions/consistency.md) (assumes): the identifying conditions.
- [psm-vs-ipw](../comparisons/psm-vs-ipw.md): matching against weighting.
- [ate-vs-att-vs-ato](../comparisons/ate-vs-att-vs-ato.md): the populations that the weights can target.
- [ate](../estimands/ate.md): the effect in the whole population; one of its two identification formulae contains the score.
- [ip-weighting](ip-weighting.md): weights built from the score.
- [g-formula](g-formula.md): standardization.
- [g-estimation](g-estimation.md): another method that models treatment given the covariates.
- [g-methods](g-methods.md): methods for treatments that vary over time.
- [stable-ip-weight-estimation-2015-2021](../syntheses/stable-ip-weight-estimation-2015-2021.md): methods that aim at balance directly when the weights are estimated.
- [confounding](../concepts/confounding.md), [treatment-confounder-feedback](../concepts/treatment-confounder-feedback.md): what the score is meant to remove, and where adjusting for it as usual fails.

## Common confusions

Per vault `CLAUDE.md` § Disambiguation Dictionary:

- **PSM vs IPW (row 5).** Two uses of the same score. They can keep different people and answer questions about different populations; the full comparison is on [psm-vs-ipw](../comparisons/psm-vs-ipw.md).
- **Propensity model vs structural model vs predictive model** (no Dictionary row). A structural model describes counterfactual outcomes, and its parameters for treatment are causal, while the others need not be (*What If* Ch 15, pp. 199 and 205-206). A predictive model is about association only (*What If* Ch 15, §15.5). The parameters of a propensity model have no causal interpretation; it is a means to an end. It is judged by the exchangeability it supports, not by how well it predicts (*What If* Ch 15, §15.5, pp. 205-207).
- **Balancing score vs propensity score** (no Dictionary row). The propensity score is one balancing score, not the only one (STA640 Ch 3.2, slide 3).
- **Conditional exchangeability vs No unmeasured confounding (row 1).** Two names for the assumption that Property 2 carries over from the covariates to the score.
- **SUTVA vs Consistency and no interference (row 34).** SUTVA, the term of the decks, bundles the two; consistency alone is the weaker commitment.
- **Consistency as an assumption vs Consistency of an estimator (row 48).** Under § Identifying assumptions the word links potential to observed outcomes. Where § What the score is used for calls a coefficient consistent for the ATE, the word means that the estimate gets closer to the target as the sample grows.
- **Estimand vs Estimator and Estimate (row 12).** The estimand is the fixed parameter of interest, the estimator is the rule that turns the data of any sample into a number for it, and the estimate is that number (row 12).
- **Confounding vs Selection bias (row 7).** The score addresses confounding by measured covariates. If it contains a shared effect (collider) on a path from treatment to outcome, adjusting for it introduces selection bias (*What If* Ch 18, p. 245).
- **Collider vs Confounder (row 18).** The role depends on the causal structure, and the data alone do not show it (*What If* Ch 18, p. 245).
- **ATE vs ATT (row 2).** The score fixes neither; the use does (§ What the score is used for).
- **Conditional vs Marginal effect measure (row 11).** Effects within strata of the score are conditional on it; standardization over the score gives a marginal effect (*What If* Ch 15 source page, § Common confusions). For the odds ratio the two can differ even without effect modification (row 11).
- **Identification vs Estimation (row 13).** The two properties concern identification with the true score; balance checks concern estimation with an estimated one. Trimming by the score also changes the population and with it the estimand (STA640 Ch 3.4, slide 21).
- **Time-varying confounding vs Treatment-confounder feedback (row 40).** Feedback where a confounder is itself affected by earlier treatment is a case in which ordinary adjustment fails and the longitudinal score is used in weights or in a regression on its history (STA640 Ch 9, slides 2 and 27-28).

## Personal Notes
