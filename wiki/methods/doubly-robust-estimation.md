---
title: "Doubly robust estimation"
type: method
tags: [doubly-robust, AIPW, propensity-score, outcome-regression, IPW, TMLE, machine-learning, cross-fitting, ATE, ATT, g-methods, model-misspecification, observational]
created: 2026-12-22
last_updated: 2026-12-23
status: draft
sources: [hernan2020causalinferencewhat, li2024sta640causalinference, moccia2024machinelearningcausal, diaz2023nonparametriccausaleffects]
paradigm: hybrid
estimand: ATE
drafted_by: claude(claude-opus-5-6)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

# Doubly robust estimation

## TL;DR

**Doubly robust estimation** combines two models in one estimator: a model for treatment given the measured covariates (the [propensity score](propensity-score.md)) and a model for the outcome given treatment and covariates. Under the usual identifiability conditions the estimator is consistent for the average treatment effect if either model is correct; both need not be (*What If* Ch 13, Fine Point 13.2, p. 182; STA640 Ch 3.5, slide 12), and one need not know which of the two it is (*What If* Ch 21, p. 286). IP weighting alone needs the first model to be correct, the parametric g-formula alone the second (*What If* Ch 21, p. 286). The property concerns the consistency of the estimate in large samples; efficiency can be achieved only if both models are correct (Moccia et al. 2024, § Methods of the source page). And it is about models only: it does not deal with unmeasured confounding (Moccia et al. 2024, § Limitations of the source page). With poor overlap and untrimmed weights a doubly robust estimator is usually worse than the outcome model by itself (STA640 Ch 3.5, slide 13), and when both models are wrong it can be more biased than a single misspecified maximum likelihood model (Moccia et al. 2024, same section). Machine learning can be used for both models, but in high-dimensional settings valid 95% Wald confidence intervals then need sample splitting and cross-fitting, and both models estimated well enough that the product of their errors is small (*What If* Ch 18, pp. 247-249). For problems in which both IP weighting and the parametric g-formula can be used, *What If* advises to use both and, "whenever possible, use doubly robust methods that combine models for treatment and for outcome in the same estimator" (*What If* Ch 13, p. 181).

*What If* is Hernán & Robins 2020, and STA640 is the lecture course by Fan Li; both are cited by chapter through the vault's source pages.

## Notation

Treatment $`Z`$ is 0 or 1, $`X`$ are the measured pre-treatment covariates, $`Y`$ is the outcome. The two models are

- the treatment model, with fitted values $`\hat e(X)`$ for $`e(X) = \Pr(Z=1 \mid X)`$;
- the outcome model, with fitted values $`\hat m_z(X)`$ for $`m_z(X) = \mathbb{E}[Y \mid Z=z, X]`$.

*What If* writes $`A`$ for treatment, $`L`$ for the covariates ($`X`$ in Ch 18) and $`b(\cdot)`$ for the outcome model. Models of this kind, needed on the way to the effect and not of interest themselves, are called nuisance models (Moccia et al. 2024, § Methods of the source page).

## The augmented IP weighted estimator

The form that STA640 Ch 3.5 starts from is the **augmented IP weighted (AIPW)** estimator. For the mean outcome under treatment it is

```math
\hat\mu_1 = \frac{1}{N}\sum_i \left[\hat m_1(X_i) + \frac{Z_i\{Y_i - \hat m_1(X_i)\}}{\hat e(X_i)}\right],
```

for the mean outcome without treatment

```math
\hat\mu_0 = \frac{1}{N}\sum_i \left[\hat m_0(X_i) + \frac{(1-Z_i)\{Y_i - \hat m_0(X_i)\}}{1-\hat e(X_i)}\right],
```

and the effect is estimated by $`\hat\mu_1 - \hat\mu_0`$ (STA640 Ch 3.5, slide 6). In words: predict both outcomes for everybody from the outcome model, then correct each average by the weighted residuals of the people who received the treatment in question. Rearranged, the same expression is an IP weighted mean corrected by a term that contains the outcome model; the two readings are mathematically equivalent (STA640 Ch 3.5, slide 6; *What If* Ch 13, Technical Point 13.2, p. 184).

### Why one correct model is enough

In large samples $`\hat\mu_1`$ approaches $`\mathbb{E}[Y(1)]`$ plus

```math
\mathbb{E}\!\left[\frac{e_{\text{true}}(X) - e(X)}{e(X)}\,\{m_{1,\text{true}}(X) - m_1(X)\}\right]
```

where $`e`$ and $`m_1`$ are the postulated models. The term averages a product over the covariates. It is zero if the treatment model is correct, because the first factor vanishes, and it is zero if the outcome model is correct, because the second does (STA640 Ch 3.5, slides 8-11). *What If* calls the consequence **second-order bias**: the bias depends on the product of the errors of the two models, not on either error alone (*What If* Ch 13, Technical Point 13.2, p. 184; Ch 18, p. 248).

### Precision

The comparison depends on what is correct and on what one compares with:

- If both models are correct, the estimator has a smaller large-sample variance than the IP weighted estimator (STA640 Ch 3.5, slides 12 and 17). Within the class of inverse-probability weighted estimators it is then the one with the smallest asymptotic variance (locally semiparametric efficient), a result the deck credits to Robins, Rotnitzky and Zhao (1994) (STA640 Ch 3.5, slide 20).
- If the outcome model is correct, the estimator has a larger large-sample variance than direct outcome regression. That is the price of protection in case it is not (STA640 Ch 3.5, slide 12). Moccia et al. state the same more generally: doubly robust estimators are generally less efficient than maximum likelihood estimates from correctly specified parametric models (Moccia et al. 2024, § Limitations of the source page).

**Standard errors.** A simple formula treats the two fitted models as known. It works well in simulations with large samples and may be biased in small ones. One can use the bootstrap instead, or a sandwich variance, which is more accurate because it takes the estimation of both models into account (STA640 Ch 3.5, slides 21-23).

## Other forms

The form is not unique. Besides the estimator above, STA640 Ch 3.5 names regression with an added covariate, weighted regression and calibrated weighting: the same behaviour in large samples, but different finite-sample performance (slide 25). The last two rows of the table are not part of that statement.

| Form | How the two models are combined | Source |
|---|---|---|
| **Plug-in estimator with an added covariate** | The outcome regression, a generalized linear model with canonical link, gets one more covariate built from the treatment model: the inverse probability of the treatment received, with a minus sign for the untreated. The effect is the difference of the standardized means. Described for a setting without censoring. Bang and Robins (2005) | *What If* Ch 13, Fine Point 13.2, p. 182 |
| **The same, arm by arm** | A separate outcome model in each treatment group, with $`1/\hat e(X)`$ added in the treated and $`1/\{1-\hat e(X)\}`$ in the untreated | STA640 Ch 3.5, slides 26-27; *What If* Ch 21, p. 287 |
| **Weighted regression** | The outcome model is fitted with inverse-probability weights, then used for prediction. Robins et al. (2007) | STA640 Ch 3.5, slide 28 |
| **Targeted maximum likelihood estimation (TMLE)** | A first outcome model is updated with the help of the treatment model: [tmle](tmle.md) | Moccia et al. 2024, § Results of the source page |
| **Doubly robust g-estimation** | An outcome-side model is added to the estimating equation of [g-estimation](g-estimation.md). The estimate is consistent if either that model is correct, or both the model for treatment and the model for censoring are. The structural nested model itself has to be correct in every case: leaving out effect modification generally leads to bias. That model is about the effect within levels of the covariates; the average effect in the population can be calculated from it | *What If* Ch 14, Technical Point 14.2, p. 198, and pp. 196-197 |

The plug-in estimator is itself a targeted minimum loss-based estimator (*What If* Ch 13, Technical Point 13.3, p. 185). With one added covariate for both groups, the guarantee is stated for the effect; with two, one per group, each of the two mean outcomes has a doubly robust plug-in estimator as well (*What If* Ch 13, Technical Point 13.3, p. 185).

STA640 Ch 3.5 also lists combinations outside weighting, such as bias-corrected matching and regression with the score as an additional covariate; their double robustness is not exact and often weaker (slide 38).

## Effects in other populations

**The treated.** STA640 Ch 3.5 gives a doubly robust estimator for the ATT:

```math
\hat\tau^{\text{ATT}} = \frac{1}{N_1}\sum_i \left[Y_iZ_i - \frac{Y_i(1-Z_i)\hat e(X_i) + \hat m_0(X_i)\{Z_i - \hat e(X_i)\}}{1-\hat e(X_i)}\right],
```

with $`N_1`$ the number of treated. It needs an outcome model for the untreated only, because the mean of $`Y(1)`$ in the treated is observed (slide 32). Lab 2 of the same course, in contrast, calls only its augmented estimator for the ATE doubly robust and the augmented versions for the treated and for the overlap population singly robust (STA640 Lab 2, § Methods of the source page).

**The overlap population.** There is no doubly robust estimator with overlap weights, because the estimand itself contains the score and becomes problematic if the score is misspecified. Adding an outcome model can still improve efficiency (STA640 Ch 3.5, slide 33). The score has to be correct: the augmented estimator then stays consistent for the effect in the overlap population when the outcome model is wrong, which the deck calls singly robust (slide 36). The deck also reports that overlap weighting is less sensitive to a misspecified score than inverse-probability weights and the weights for the treated (slide 37).

Which question each population answers is the subject of [ate-vs-att-vs-ato](../comparisons/ate-vs-att-vs-ato.md).

## With machine learning

With high-dimensional covariates, traditional parametric models, with far fewer parameters than the sample has people, are certain to be misspecified, according to *What If* Ch 18 (p. 246). Flexible algorithms can take their place in both models. A valid 95% Wald confidence interval, however, requires a bias much smaller than $`1/\sqrt{n}`$ (*What If* Ch 18, p. 247). Two devices serve that end.

1. **Two models instead of one.** The bias of an estimator that uses only the treatment model or only the outcome model can be as large as the error of that model (in IP weighting, the error of the inverse of the score), and with high-dimensional covariates this error exceeds $`1/\sqrt{n}`$ (*What If* Ch 18, p. 248). In a doubly robust estimator it is the product of the two errors that counts. The bias stays below $`1/\sqrt{n}`$ if both errors are substantially smaller than $`n^{-1/4}`$, a condition that machine learning can meet under the assumption that the functions to be estimated are smooth or sparse (Moccia et al. 2024, § Methods of the source page). One of them may be larger if the other is small enough, but the conditions given for a valid interval include that both models are estimated consistently (*What If* Ch 18, Technical Point 18.2, p. 250).
2. **Separate data for the models and for the effect.** With **sample splitting**, the two models are fitted in a random half of the sample and the effect is estimated in the other. The estimation half is then statistically independent of the fitted models, but only half of the data serve the estimate. **Cross-fitting** wins back the lost efficiency: the halves swap roles and the two estimates are averaged. More than two parts can be used (*What If* Ch 18, pp. 248-249 and Technical Point 18.1).

**Double (debiased) machine learning** uses machine learning twice, with sample splitting and cross-fitting (STA640 Ch 4.2, slide 15). In the version described by Moccia et al., algorithms predict outcome and treatment from the covariates separately, and the residuals of the outcome are then regressed on the residuals of treatment (Moccia et al. 2024, § Results of the source page). STA640 Ch 4.2 gives these steps under a causal partial linear model, in which treatment has a single coefficient (slides 13 and 16). The model thus takes the effect not to vary with the covariates, and it is under this assumption that the deck reads the coefficient as the ATE (slides 13 and 16). For an effect that varies with the covariates, the deck replaces the coefficient by a function of them (slide 17). It also cautions that overlap, balance and unconfoundedness remain the key issues with machine learning and require more care (slide 61).

*What If* Ch 18 says that doubly robust machine learning does not solve all problems, for at least three reasons (p. 250): subject-matter knowledge may be insufficient to identify all important confounders or to rule out variables that induce or amplify bias, so "there is no guarantee that doubly robust machine learning estimators will have a small bias" (p. 250); with high-dimensional data and treatments that vary over time, the methods have been difficult to implement and computationally expensive, although they are becoming routine in some fields (p. 250); and if covariates are strongly associated with treatment, the variance can be very large (p. 251). If the data are used to discard covariates that are associated with treatment, but not so much with the outcome, the 95% confidence interval is no longer guaranteed to be valid (p. 251).

## Treatments that vary over time

The identifying conditions change here: exchangeability and positivity have to hold at each time (*What If* Ch 21, pp. 277-278). Under these conditions and consistency, *What If* Ch 21 extends the plug-in estimator for the mean outcome under the strategy "always treated"; the extended estimator applies only to static strategies (p. 289). The treatment model gives a weight for each time to those treated through that time. In them, one outcome model is then fitted per time point, from the last to the first; each contains the weight as a covariate and, except the last, has the predictions of the next model as its outcome (pp. 287-288).

The estimator is consistent if all outcome models are correct or all treatment models are. It is also consistent if the treatment models are correct up to some time and the outcome models after it. With times $`0`$ to $`K`$, this makes $`K+2`$ ways of being right, hence **$`K+2`$ robust** or, in general, **multiply robust** (p. 288). There is an augmented IP weighted version with the same property, and for two time points a version that is quadruply instead of triply robust (Technical Point 21.4, p. 288). Another multiply robust estimator covers the mean outcome under any strategy (Technical Point 21.6, pp. 289-290). For linear structural nested mean models a version of g-estimation needs, at each time, only one of the two models to be correct (Technical Point 21.8, p. 296), besides the structural model itself.

Díaz et al. (2023) make the same distinction for modified treatment policies, where the treatment level is a function of the value it would naturally have taken and of the history. The next two results are for the mean outcome under policies that do not depend on the unknown distribution of the data and, if the exposure is continuous, are piecewise smooth and invertible. Their targeted estimator is consistent under $`\tau+1`$ combinations, with $`\tau`$ the number of time points. A sequentially doubly robust estimator is consistent if, at each time point, either the outcome regression or the treatment mechanism is consistently estimated. In their simulations only the second seemed consistent when only this weaker condition held; its estimate can, however, fall outside the range that the parameter can take, especially near violations of positivity. Neither gives multiply robust confidence intervals or p-values (Díaz et al. 2023, § Methods, § Results and § Limitations of the source page).

*What If* Ch 21 adds that the use of multiply robust estimators has been held back by computation and by a lack of user-friendly software, especially for survival analysis based on hazards (p. 289). The methods of Díaz et al. are implemented in the open-source R package `lmtp` (Díaz et al. 2023, § TL;DR of the source page).

## Identifying assumptions

The guarantee is stated under identifying conditions:

1. **Exchangeability** given the measured covariates ([conditional-exchangeability](../assumptions/conditional-exchangeability.md)) (*What If* Ch 13, § Identification of the source page). For treatments that vary over time it has to hold at each time, given the treatment and covariate history (*What If* Ch 21, pp. 277 and 280); Díaz et al. state a standard and a stronger version, and use the stronger one for policies that set treatment from the value it would naturally have taken (§ Methods and § Identification of the source page).
2. **Positivity** ([positivity](../assumptions/positivity.md)) (*What If* Ch 13, § Identification of the source page), also at each time if treatment varies over time (*What If* Ch 21, p. 278). Without it, a doubly robust method can still be used if the outcome model is right beyond the data (*What If* Ch 13, p. 182, margin), and fitting an unsaturated structural nested mean model by g-estimation does not need it (*What If* Ch 21, p. 292, margin). Smoothing over a structurally empty stratum ($`\Pr[A=a \mid L=l]=0`$) with the outcome model introduces bias, so that nominal 95% confidence intervals "will cover the true effect less than 95% of the time" (*What If* Ch 13, Fine Point 13.1, p. 176, on standardization).
3. **Consistency** ([consistency](../assumptions/consistency.md)) (Moccia et al. 2024, § Identification of the source page). If the treatment has several versions, as quitting smoking has, the estimate corresponds to a somewhat vague hypothetical intervention (*What If* Ch 13, p. 182).
4. **No interference** between persons (Moccia et al. 2024, § Identification of the source page).

*What If* also requires that all variables are correctly measured (Ch 13, p. 182). In addition, at least one of the two models has to be correct. If people are lost to follow-up, the conditions have to hold for treatment and censoring jointly (*What If* Ch 21, p. 298), and in doubly robust g-estimation the treatment side then needs a correct model for censoring too (Ch 14, Technical Point 14.2, p. 198). The plug-in form is described for a setting without censoring (Ch 13, p. 182).

## Limitations and cautions

- **It does not help against unmeasured confounding.** The combination addresses the bias from estimation, not the bias from an inadequate causal model (Moccia et al. 2024, § Limitations of the source page; STA640 Ch 3.5 source page, § Common confusions). See also *What If* Ch 18, p. 250, quoted above.
- **Poor overlap.** The estimator inherits the extreme weights of IP weighting and amplifies the residuals of the outcome model. STA640 Ch 3.5 calls this "double jeopardy" and recommends trimmed weights, or overlap weights without an outcome model (slide 13). Both remedies change the target: trimming by the score has a target population of its own (STA640 Ch 3.4, slide 21), and overlap weights estimate the effect in the overlap population, not the ATE (STA640 Lab 2, § Limitations of the source page). In the simulations that the deck shows, where the effect was the same for everybody, the untrimmed estimator did worse under poor overlap than the outcome model and than overlap weighting, even when both models were correct (slide 15). The outcome model by itself can also be sensitive when overlap is weak (slide 3).
- **Two moderately wrong models.** STA640 Ch 3.5 calls this a very likely scenario in practice and cites an example by Kang and Schafer (2007) in which it led to large bias and variance (slide 24).
- **A wrong outcome model.** STA640 Ch 3.5 says, on empirical evidence that includes the lecturer's own experience, that it causes much larger bias than a wrong treatment model: a misspecified outcome model usually leads to notable bias even if the treatment model is correct, and the extra protection from the score is somewhat limited (slide 24). In the simulation that the deck shows, a correct treatment model did little to correct this bias under poor overlap (slide 16). On simulations in general, the deck cautions that conclusions from arbitrary ones are difficult to generalize and that the comparative performance of different methods might differ greatly between data sets (slide 40).
- **AIPW and TMLE differ in finite samples.** AIPW estimates are more variable, and AIPW does worse than TMLE when both models are wrong and positivity is nearly violated; AIPW can be relatively easier to implement (Moccia et al. 2024, § Results of the source page). With a binary outcome, an augmented estimate of a mean outcome can also fall outside the range from 0 to 1, which a plug-in form with logistic models does not (*What If* Ch 21, Technical Points 21.4 and 21.5, pp. 288-289). See [tmle](tmle.md).
- **A large-sample property.** Behaviour in finite samples can be poor (STA640 Ch 3.5 source page, § Limitations).

## In practice

STA640 Ch 3.5 gives a short guide (slide 39): check overlap and balance first; in general, a combination of a nonparametric propensity score method (weighting, matching or stratification) and an outcome model is better than either alone; the outcome model is always the key, and flexible models are preferable to simple linear regression; and there is "no panacea" among the doubly robust methods.

**As a diagnostic.** The deck, citing Robins and Rotnitzky (2001), compares the doubly robust estimate with the two single-model estimates from the same data (slide 31):

| The doubly robust estimate is | Reading |
|---|---|
| close to IP weighting, not to outcome regression | the outcome model is likely wrong |
| close to outcome regression, not to IP weighting | the treatment model is likely wrong |
| far from both | change the models, try more flexible ones |

Of the comparison of IP weighting with standardization, *What If* says that small differences "do not guarantee absence of serious model misspecification, but will be reassuring" (Ch 13, pp. 179-180). With parametric models it concludes that at least one is wrong if the two estimates differ by more than sampling variability can reasonably explain (Ch 21, p. 284).

**Example.** A study of the effect of owning a debit card on monthly household spending in Italy (Mercatanti and Li 2014), shown in the deck, estimated the effect in the treated with four methods in three periods, two of which are given here, in thousands of lira with standard errors in parentheses. For 1993-95 outcome regression gave 90.2 (41.8), IP weighting 102.3 (47.1), bias-corrected matching 100.6 (50.4) and the doubly robust estimator 97.2 (42.7). For 1995-98 the same methods gave 199.1 (87.6), 160.7 (73.4), 208.7 (69.8) and 202.2 (93.2) (STA640 Ch 3.5, slides 41-42).

**Software.** For R, Moccia et al. list the packages `AIPW`, `DoubleML` and `tmle` (Moccia et al. 2024, Table 1), and STA640 Lab 2 uses `PSweight` for augmented weighting.

## Paradigm note

`paradigm: hybrid`. The STA640 Ch 3.5 page carries this value, because the deck joins potential outcomes and the propensity score with the semiparametric theory of Robins and co-authors; the *What If* Ch 18 page carries it too. The pages of *What If* Ch 13, Ch 14 and Ch 21 and of Moccia et al. are `Robins`; Díaz et al. and STA640 Ch 4.2 are `hybrid`, and STA640 Ch 3.4 and Lab 2 are `Rubin`.

The cited pages name several origins. STA640 Ch 3.5 credits the estimator to Robins, Rotnitzky and Zhao (1994), who proposed it for missing data (slide 20), and the first statement of the double robustness property in causal inference to Scharfstein et al. (1999) (slide 29); estimators of this type existed earlier in survey sampling, where the sampling probabilities are usually known (slides 29-30). *What If* credits the plug-in form to Bang and Robins (2005) (Ch 13, p. 182). None of these papers has a source page in the vault; they are named here as the cited pages name them.

## Connections

- [src-li-2024-sta640-ch03-5-observational-doubly-robust](../sources/src-li-2024-sta640-ch03-5-observational-doubly-robust.md) (grounds): the estimator, its proof, precision, limits, the ATT version, practice.
- [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](../sources/src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md) (grounds): the plug-in and augmented forms and how they relate.
- [src-hernan-2020-what-if-ch18-variable-selection-and-high-dimensional-data](../sources/src-hernan-2020-what-if-ch18-variable-selection-and-high-dimensional-data.md) (grounds): machine learning, sample splitting, cross-fitting.
- [src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments](../sources/src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments.md) (grounds): time-varying treatments and multiple robustness.
- [src-hernan-2020-what-if-ch14-g-estimation-of-structural-nested-models](../sources/src-hernan-2020-what-if-ch14-g-estimation-of-structural-nested-models.md): the doubly robust version of g-estimation.
- [src-moccia-2024-machine-learning-causal-inference](../sources/src-moccia-2024-machine-learning-causal-inference.md) (grounds): AIPW, double machine learning and TMLE compared.
- [src-diaz-2023-longitudinal-modified-treatment-policies](../sources/src-diaz-2023-longitudinal-modified-treatment-policies.md): multiple against sequential double robustness.
- [src-li-2024-sta640-lab-2-ps-binary](../sources/src-li-2024-sta640-lab-2-ps-binary.md): augmented weighting in software.
- [src-li-2024-sta640-ch03-4-observational-ps-weighting](../sources/src-li-2024-sta640-ch03-4-observational-ps-weighting.md): trimming and its target population.
- [src-li-2024-sta640-ch04-2-machine-learning](../sources/src-li-2024-sta640-ch04-2-machine-learning.md): double machine learning; its doubly robust approach to conditional effects is not used above.
- [src-petersen-2010-positivity-assumption-violations](../sources/src-petersen-2010-positivity-assumption-violations.md): doubly robust estimators under violations of positivity; not used above.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes), [positivity](../assumptions/positivity.md) (assumes), [consistency](../assumptions/consistency.md) (assumes): the identifying conditions.
- [ate](../estimands/ate.md): the main target.
- [propensity-score](propensity-score.md) (uses): the treatment model.
- [ip-weighting](ip-weighting.md) (extends), [g-formula](g-formula.md) (extends): the two methods that each rest on one of the models.
- [g-estimation](g-estimation.md): the third g-method, with doubly robust versions of its own.
- [tmle](tmle.md): the targeted version, with its algorithm.
- [g-methods](g-methods.md), [ipw-vs-g-formula-vs-g-estimation](../comparisons/ipw-vs-g-formula-vs-g-estimation.md): the family, and the choice within it.
- [ate-vs-att-vs-ato](../comparisons/ate-vs-att-vs-ato.md), [psm-vs-ipw](../comparisons/psm-vs-ipw.md): target populations; matching and weighting.
- [collider-bias](../pitfalls/collider-bias.md), [overadjustment](../pitfalls/overadjustment.md): bias from variables that a purely statistical algorithm cannot recognize (*What If* Ch 18, p. 246).

## Common confusions

Per vault `CLAUDE.md` § Disambiguation Dictionary:

- **Doubly robust vs augmented** (no Dictionary row). STA640 Ch 3.5 notes that the augmented estimator is usually called the doubly robust estimator (slide 6). *What If* uses doubly robust for the whole class and AIPW for one member (Ch 13, Technical Point 13.2, p. 184). An augmented estimator need not be doubly robust: with overlap weights it is not (STA640 Ch 3.5, slides 33 and 36).
- **Doubly robust vs robust to confounding** (no Dictionary row). The word refers to two chances with the models, not to confounders that were not measured (§ Limitations and cautions).
- **Identification vs Estimation (row 13).** Double robustness belongs to estimation (STA640 Ch 3.5 source page, § Common confusions).
- **Estimand vs Estimator vs Estimate (row 12).** AIPW and TMLE are different estimators of the same estimand.
- **Static strategy vs Dynamic strategy (row 42).** A static strategy fixes the treatment course whatever happens to the individual; a dynamic one makes treatment depend on how the individual's covariates evolve. The plug-in estimator extended to treatments that vary over time applies only to static strategies (*What If* Ch 21, p. 289).
- **ATE vs ATT (row 2).** The formulas differ: the version for the treated needs one outcome model, that for the whole population two (STA640 Ch 3.5, slide 32).
- **Conditional effect measure vs Marginal effect measure (row 11).** AIPW as given above estimates a marginal effect. G-estimation, also in its doubly robust version, estimates effects within levels of the covariates (*What If* Ch 14, p. 196 and Technical Point 14.2, p. 198).
- **PSM vs IPW (row 5).** The row is about two uses of the score. A doubly robust estimator is no third use: it combines the score with an outcome model (STA640 Ch 3.5 source page, § Common confusions).
- **Conditional exchangeability vs No unmeasured confounding (row 1).** Two names for the condition that double robustness cannot replace.
- **Consistency (identifying assumption) vs Consistency (property of an estimator) (row 48).** Double robustness is about the second. The first is assumption 3 above, and a correct model does not supply it.

## Personal Notes
