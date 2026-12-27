---
title: "Targeted maximum likelihood estimation (TMLE)"
type: method
tags: [TMLE, targeted-learning, doubly-robust, clever-covariate, SuperLearner, machine-learning, propensity-score, outcome-regression, LMTP, time-varying-treatment, observational]
created: 2026-12-22
last_updated: 2026-12-23
status: audit-passed
audit_scope: facts-only
audited_on: 2026-12-23
audited_by: CI-wiki-audit-v0.25
sources: [hernan2020causalinferencewhat, moccia2024machinelearningcausal, li2024sta640causalinference, diaz2023nonparametriccausaleffects, aris2021separatingalgorithmsquestions, nance2024causalroadmapsimulations, chiu2025identificationestimationaverage, petersen2010diagnosingrespondingviolations]
paradigm: hybrid
drafted_by: claude(claude-opus-5-6)
---
> **Status: audit-passed.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model. It has not yet passed the cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

# Targeted maximum likelihood estimation (TMLE)

## TL;DR

**Targeted maximum likelihood estimation (TMLE)**, also called targeted minimum loss-based estimation, is a [doubly robust](doubly-robust-estimation.md) method that ends in a plug-in estimate. It starts from a model for the outcome, updates that model with information from a model for treatment, and then averages the difference between the two updated predictions of each person. The update, the *targeting* step, aims at the best estimate of the effect and not of the outcome (Moccia et al. 2024, § Results of the source page). The estimate is consistent if either the outcome model or the treatment model is correct (Moccia et al. 2024, § Methods of the source page). On inference, Moccia et al. state that efficiency and inference at the usual parametric rate can be achieved only if both are (same section); Chiu & Wen (2025) derive that, under standard regularity conditions, their estimator is also asymptotically normal if either is correctly specified (§ Results of the source page). Both models can be fitted with machine learning; valid confidence intervals then need sample splitting and cross-fitting, and the bias is small enough if both models are estimated well enough (Moccia et al. 2024, § Methods of the source page). According to the review by Moccia et al., the asymptotic properties are similar to those of the augmented IP weighted (AIPW) estimator and the finite-sample estimates less variable; AIPW can be relatively easier to implement (§ Results of the source page). TMLE addresses how to estimate an effect. Whether the effect is identified is a separate question: overlap and unconfoundedness are untouched by machine learning and need more care, not less (STA640 Ch 4.2, § Limitations of the source page).

*What If* is the textbook by Hernán & Robins, and STA640 is the lecture course by Fan Li; both are cited by chapter through the vault's source pages.

## Why a targeting step

An outcome model can be used by itself: predict both outcomes for everybody and average the difference. If the model comes from machine learning, two problems remain. It was tuned to predict the outcome and not to estimate the effect. And a plug-in estimate from nonparametric models typically has a bias larger than $`1/\sqrt{n}`$ and converges more slowly than with parametric methods (Moccia et al. 2024, § Methods of the source page). TMLE keeps the first model and corrects it in the direction that matters for the effect, so that the trade-off between bias and variance is made for the effect (Moccia et al. 2024, § Results of the source page).

## The algorithm for a treatment at one time

Treatment $`Z`$ is 0 or 1, $`X`$ are the measured covariates, $`Y`$ is the outcome. For the average treatment effect (Moccia et al. 2024, § Results of the source page; STA640 Ch 4.2, slides 22-23):

1. **Initial outcome model.** Estimate $`\mathbb{E}[Y \mid Z, X]`$, for example with SuperLearner, and predict every person's outcome with and without treatment.
2. **Treatment model.** Estimate the [propensity score](propensity-score.md) $`\hat e(X)`$, and form the **clever covariate**

```math
H = \frac{Z}{\hat e(X)} - \frac{1-Z}{1-\hat e(X)},
```

   that is, $`1/\hat e(X)`$ for the treated and $`-1/\{1-\hat e(X)\}`$ for the untreated.
3. **Fluctuation.** Regress $`Y`$ on $`H`$ alone in a generalized linear model, with the initial prediction, on the scale of the link function, as a fixed offset. The coefficient $`\hat\varepsilon`$ is the **fluctuation parameter**.
4. **Update.** Correct both predictions of every person by $`\hat\varepsilon`$ times the value that $`H`$ would take under that treatment, on the same scale, and transform the result back.
5. **Plug in.** Average the difference between the two updated predictions.

**The sign.** The covariate for the difference between treated and untreated has a minus for the untreated. Moccia et al. give it so, and *What If* writes it as $`\{I(A=1) - I(A=0)\}/\hat f(A \mid L)`$ (Ch 13, Technical Point 13.3, p. 185). Slide 22 of STA640 Ch 4.2 prints a plus in its place. The slide also prints the correction of step 4 outside the inverse link, which the source page takes for a typing error.

**Inference.** STA640 Ch 4.2 bases it on the efficient influence curve and says that the estimator reaches the semiparametric efficiency bound (slide 23). This presupposes that both models are good: the bias is below $`1/\sqrt{n}`$ if the errors of both are substantially smaller than $`n^{-1/4}`$, a condition that machine learning can meet under the assumption that the functions to be estimated are smooth or sparse (Moccia et al. 2024, § Methods of the source page). If only one model is right, a consistent estimate does not by itself bring a valid interval. Díaz et al. say that their estimators do not allow multiply robust confidence intervals (see § Treatments that vary over time). Chiu & Wen derive that, under standard regularity conditions, their estimator is asymptotically normal if either model is correctly specified; with machine learning, the two models have to converge fast enough together (see § Evidence from simulations). Other or additional ways are a bootstrap in Aris et al. (2021), and a choice between influence curve and bootstrap by simulation in Nance et al. (2024).

## Relation to other doubly robust estimators

**The plug-in estimator with an added covariate.** *What If* describes, for a setting without censoring, two estimators in which the outcome regression contains a covariate from the treatment model from the start; it credits both to Bang and Robins (2005). In Ch 13 one regression for everybody (a generalized linear model with a canonical link) contains the clever covariate; this is a TMLE in the nomenclature introduced later by van der Laan and Rubin (2006) (Fine Point 13.2 and Technical Point 13.3, pp. 182 and 185). In Ch 21 a regression is fitted in each treatment group, with $`1/\hat f(a \mid L)`$ as the covariate; this is a TMLE in the nomenclature of van der Laan and Rubin (2006) and of van der Laan and Gruber (2012) (p. 287). The name thus covers more than the five steps above. With two clever covariates, one per group, each of the two mean outcomes also has a doubly robust plug-in estimator of its own (Ch 13, Technical Point 13.3, p. 185).

**AIPW.** Both rest on the efficient influence function. The comparison is that of a review, not of a benchmark study (Moccia et al. 2024, § Results and § Limitations of the source page):

| | AIPW | TMLE |
|---|---|---|
| Construction | Solves an estimating equation | Also uses maximum likelihood |
| Large samples | Similar asymptotic properties | Similar asymptotic properties |
| Finite samples | More variable estimates | Less variable estimates |
| Both models wrong and positivity nearly violated | Worse | Better |
| Range of the outcome | Not enforced | A plug-in form can keep to it, for example with logistic models for a binary outcome (*What If* Ch 21, Technical Point 21.5, p. 289) |
| Implementation | Can be relatively easier, no iterative updating of models | Updating of the outcome model |

Which estimator is best in a given data set is a different matter: see § Choosing the implementation.

## Machine learning for the two models

TMLE does not prescribe how the two models are fitted. The cited applications use **SuperLearner**, which combines a library of candidate algorithms by cross-validation and performs asymptotically at least as well as the best weighted combination of the candidates (Moccia et al. 2024, § Methods of the source page), or the highly adaptive lasso (Chiu & Wen 2025, § Results of the source page). Splitting the sample tends to widen the confidence intervals; cross-fitting regains some of the efficiency (Moccia et al. 2024, § Limitations of the source page). The reasons for sample splitting and cross-fitting, and what machine learning does not solve, are on [doubly-robust-estimation](doubly-robust-estimation.md).

## Treatments that vary over time

*What If* Ch 21 describes a doubly robust estimator of the mean outcome under the strategy "always treated". It fits one outcome model per time point, from the last to the first, in those treated through that time, each with an IP weight as a covariate, and it is consistent under $`K+2`$ combinations of correct models for times $`0`$ to $`K`$: all outcome models, all treatment models, or the treatment models up to some time and the outcome models after it (pp. 287-288). A related multiply robust estimator for any strategy, static, dynamic or random, is sometimes called a TMLE as well (Technical Point 21.6, pp. 289-290).

Díaz et al. (2023) develop a TMLE for **longitudinal modified treatment policies**, in which the treatment level is a function of the value it would naturally have taken and of the history. It generalizes the estimator of van der Laan and Gruber (2012). For policies that do not depend on the unknown distribution of the data and, if the treatment is continuous, are piecewise smooth and invertible, it is consistent under $`\tau+1`$ combinations, with $`\tau`$ the number of time points. If, in addition, both sets of models are estimated well enough and the ratios of the treatment density under the policy to the observed one and their estimates are bounded, it is asymptotically normal and efficient, so Wald intervals can be used. Limits that the paper states or shows (§ Results and § Limitations of the source page):

- The efficiency theory requires that the policy does not depend on the unknown distribution of the data. For random policies that do, multiple robustness is not generally possible either.
- A sequentially doubly robust estimator needs less for consistency: at each time point, one of the two models. In simulations with four time points, it alone seemed consistent when only this weaker condition held. Its estimate can, however, fall outside the range that the parameter can take, especially near violations of positivity.
- Neither of the two gives multiply robust confidence intervals or p-values.
- For the threshold rule of the paper's first example, setting exercise to 30 minutes a day in those below 30 and leaving the others unchanged, the effect has no $`\sqrt{n}`$-consistent estimator, TMLE included.
- In the same simulations, standard errors from the influence function seemed too small, and coverage was slightly below nominal even with correct models; in the three settings with some or all models intercept-only instead of fitted with the highly adaptive lasso, a type of inconsistency that the authors call unlikely in practice (Díaz et al. 2023, suppl. p. 2), it went to zero as the samples grew, for both estimators.

## Evidence from simulations

- **One wrong model.** Chiu & Wen (2025) simulated a food substitution strategy (1000 data sets of 5000 people). With all models correct, the outcome regression, the IP weighted and the TMLE estimators were all nearly unbiased. With either the outcome model or the exposure model misspecified, all of them parametric, TMLE remained nearly unbiased and kept near-nominal coverage, while the other two estimators were not all unbiased. Outcome regression had the smallest standard error (§ Results of the source page). The authors also derive that their estimator is consistent and asymptotically normal under standard regularity conditions if either model is correctly specified (same section). With machine learning, the two models have to converge fast enough together (§ Limitations of the source page).
- **Machine learning for both models.** In a second simulation by Chiu & Wen, with the highly adaptive lasso, the 95% interval of TMLE for one of the two parameters of a marginal structural model covered the true (least false) value in 91.2%, 93.2% and 94.2% of the samples of 1000, 5000 and 10000 people, in this order, and its bias was smaller than that of the other two estimators at each sample size (Chiu & Wen 2025, Table 1), albeit with a larger standard error than outcome regression (§ Results of the source page).
- **Two mildly wrong models, positivity nearly violated.** In a simulation by Luque-Fernandez et al. (2018), reported by Moccia et al. (2024, § Results of the source page), the true average treatment effect on 1-year mortality of one therapy versus two in cancer patients was 19.3%. AIPW overestimated it by 7% and TMLE with logistic models by 3%; the bias of TMLE with SuperLearner was 0%. For the marginal odds ratio, 2.5 in truth, AIPW and TMLE with logistic models were too high by 20%, and even with the most diverse SuperLearner library a bias of 12% remained. In a second simulation, with a correct propensity score and a wrong outcome model (true values 22.4% and 2.6), AIPW and TMLE with logistic models both overestimated the risk difference by 1%, and the bias of TMLE with SuperLearner was 0%; for the odds ratio, AIPW and TMLE without the most diverse library were too high by 7%, and TMLE with it by 4%. The source page gives one version of AIPW and names SuperLearner for TMLE only, so these results do not show how the two compare when both use machine learning.

In all of these the authors chose the structure of the data. STA640 Ch 3.5 names no best doubly robust method ("no panacea", slide 39) and holds simulations based on the real data to be usually more relevant for a specific application than arbitrary ones (slide 40). Nance et al. (2024) build a procedure on simulations of that kind (next section). The selection in this section is not complete: further source pages of the vault report results for TMLE, among them one against trial benchmarks, which is listed in § Connections and not summarized here. For one under violations of positivity, see § Limitations and cautions.

## Choosing the implementation

"TMLE" alone does not specify an analysis. Nance et al. (2024) list what remains open: with SuperLearner, the candidate algorithms, the cross-validation scheme and the loss function; truncation of the propensity score when positivity is nearly violated; and the variance estimator. They propose to choose among candidate versions, all for the same estimand, by simulations that resemble the real data, after data collection and before any effect is estimated, so that the analyst stays blinded to the true effect, with the rule of choice fixed in advance (§ TL;DR and § Methods of the source page). They do not discuss how to assess the quality of such an emulation, and simulated data too close to the truth can raise fears of data snooping, which prespecification and sharing of code can help to alleviate (§ Limitations of the source page). Two examples (§ Results of the source page):

- **Observational, longitudinal.** For the effect of continuous use of SGLT2 inhibitors on renal disease in diabetes, the simulations led to longitudinal TMLE with SuperLearner and prescreening, without truncation, with a variance from the influence curve.
- **Cluster randomized trial with missing outcomes, 28 clinics.** They led to a two-stage TMLE: one TMLE with SuperLearner for the outcome of each cluster, another for the effect of the intervention. The trial, of a multicomponent intervention in people aged 15-24 with HIV in rural Kenya and Uganda, reported a risk ratio of 1.10 for viral suppression (95% CI 1.03, 1.16).

## Applications

| Study | Question | TMLE result | Other estimators |
|---|---|---|---|
| Aris et al. 2021, Project Viva, analysis sample of 649 children, 500 for fat mass index | Physical activity, screen time (television only) and sugar-sweetened drinks drawn at random as in children without, against as in children with, early rebound of body mass index, given baseline covariates and earlier exposures; fat mass index in early adolescence | −1.39 units (95% CI −1.63, −0.72) with SuperLearner; −1.41 (−1.86, −0.94) with parametric models. The four other outcomes: weak or null | Parametric g-computation and IP weighting similar with parametric models or with SuperLearner, about −1.2 to −1.45 |
| Díaz et al. 2023, 10,044 intubated intensive care patients | Raising the ratio of arterial oxygen pressure to the inspired oxygen fraction by 50 units at each of 14 time points in patients with a ratio below 300, against no intervention; 14-day survival | Difference 0.009 (95% CI −0.006, 0.024) | Sequentially doubly robust 0.015 (−0.001, 0.030); g-computation (substitution) 0.014; IP weighting 0.223, put down to highly variable weights |
| Chiu & Wen 2025, Nurses' Health Study, 33,621 participants | Replacing all processed red meat with chicken, with the total of chicken capped at 7 servings a week and other foods as intended; 2-year mortality | Risk 1.97% without and 1.68% with substitution, difference 0.29% (95% CI 0.06%, 0.52%), with the highly adaptive lasso | TMLE with parametric models similar |

Moccia et al. (2024, § Results of the source page) report further comparisons: TMLE and IP weighting gave similar estimates in two studies (exercise in pregnancy and infant size, feeding in paediatric intensive care) and different estimates in a third (duration of breastfeeding and gastrointestinal infections: for 3-6 against 1-2 months, −0.021 with IP weighting and −0.039 with TMLE with SuperLearner; for 9+ against 3-6 months, −0.013 and −0.024).

Each result rests on the identifying assumptions of its study, some of them strong: in Aris et al. an untestable assumption that links the proxy to the unmeasured exposures, in Chiu & Wen the assumption that planned and actual intake are equal without intervention (§ Limitations of each source page).

## Identifying assumptions

Moccia et al. (2024, § Identification of the source page) list four conditions for the ATE:

1. **Exchangeability** given the covariates ([conditional-exchangeability](../assumptions/conditional-exchangeability.md)).
2. **Positivity** ([positivity](../assumptions/positivity.md)).
3. **Consistency** ([consistency](../assumptions/consistency.md)): it needs that there are no multiple versions of the treatment, or that they do not affect the outcome (Aris et al. 2021, § Identification of the source page).
4. **No interference** between persons.

*What If* also requires that all variables are correctly measured (Ch 13, p. 182). For treatments that vary over time, the first two conditions have to hold at each time, exchangeability given the treatment and covariate history (*What If* Ch 21, pp. 277-278 and 280). For the effect of the modified treatment policy itself, Díaz et al. need more, which is met if the common causes of the treatment at one time and of later treatments are measured too (§ Identification of the source page). Their positivity condition asks only that the level set by the policy can occur with the same history, and the definition of the policy may ensure it if enough is known about the possible levels (same section).

If outcomes are missing because of censoring, exchangeability, positivity and consistency are needed for the censoring as well (Aris et al. 2021, § Identification of the source page). The treatment side of the double robustness then has two parts: the estimate is consistent if either the outcome model is correct, or both the treatment model, in their study a model for the proxy, and the censoring model are (Aris et al. 2021, § Methods of the source page).

## Limitations and cautions

- **Estimation bias only.** Better estimation does not repair an inadequate causal model (Moccia et al. 2024, § Limitations of the source page).
- **One wrong model.** Double robustness is a property of large samples. STA640 Ch 3.5 cautions, for the augmented estimator, that a wrong outcome model usually leads to notable bias even if the propensity score model is correct, and that, empirically, the extra protection from the propensity score is somewhat limited (slides 12 and 24).
- **Both models wrong.** Doubly robust estimators can then be more biased than a single misspecified maximum likelihood model, and they are generally less efficient than maximum likelihood estimates from correctly specified parametric models (Moccia et al. 2024, § Limitations of the source page). STA640 Ch 3.5 cites an example by Kang and Schafer (2007) in which moderate misspecification of both models, which it calls very likely in practice, leads to large bias and variance of a doubly robust estimator (slide 24).
- **Positivity.** AIPW shares the weakness of IP weighting and is unstable if scores are near 0. TMLE does better near violations when both models are wrong, which is a relative advantage (Moccia et al. 2024, § Results and § Limitations of the source page). TMLE is exposed too, in its estimate and in its standard error. In a simulation by Petersen et al. (2010) with practical violations of positivity and a true effect of 1, its bias was 0.251 with both models correct and the estimated treatment probabilities left unbounded, and 0.016 once they were bounded at 0.025 and 0.975 (Table 2, p. 44). In their HIV example, for a mutation present in 1% of the treatment change episodes, the standard error of the unbounded version was 0.14 from the influence curve and 2.77 from the nonparametric bootstrap (§ Results of the source page; pp. 47-48 of the paper). Without positivity, methods based on outcome regression, doubly robust ones included, can still be used if the outcome model is right beyond the data (*What If* Ch 13, p. 182). For the augmented estimator, STA640 Ch 3.5 says that with poor overlap and untrimmed weights it is usually worse than the outcome model by itself (slide 13). Nance et al. say that practical violations can be particularly fraught for exposures that vary over time (§ Identification of the source page).
- **Computation.** *What If* reports that multiply robust estimators have been held back by computation and by a lack of user-friendly software, especially for survival analysis based on hazards, and expects that software will become available (Ch 21, p. 289). For the estimators of Díaz et al. there is a package (§ Software).
- **Use.** Moccia et al. describe TMLE as "becoming the most widely used doubly-robust approach" (§ Results of the source page). That is a statement about use, not about performance.

## Software

In R, the package `tmle` covers a binary treatment at one time, for the ATE and for the effects in the treated and in the untreated (Moccia et al. 2024, Table 1); Aris et al. used it together with `SuperLearner`. The package `lmtp` implements the TMLE and the sequentially doubly robust estimator of Díaz et al. for longitudinal modified treatment policies.

## Paradigm note

`paradigm: hybrid`. The pages of STA640 Ch 3.5 and Ch 4.2, Díaz et al., Nance et al. and Petersen et al. carry this value; those of Moccia et al., *What If* Ch 13 and Ch 21, Aris et al. and Chiu & Wen are `Robins`. The name of an author of van der Laan and Rubin (2006) is no reason to classify the method under the paradigm `Rubin`. That paper and Bang and Robins (2005) have no source page in the vault; they are named here as the cited pages name them.

`estimand` is omitted, because the cited pages use TMLE for different targets: the ATE in a population, contrasts of strategies over time, modified treatment policies.

## Connections

- [src-moccia-2024-machine-learning-causal-inference](../sources/src-moccia-2024-machine-learning-causal-inference.md) (grounds): the steps, the comparison with AIPW, the simulations by Luque-Fernandez et al.
- [src-li-2024-sta640-ch04-2-machine-learning](../sources/src-li-2024-sta640-ch04-2-machine-learning.md) (grounds): the algorithm, the influence curve and the efficiency bound.
- [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](../sources/src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md) (grounds), [src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments](../sources/src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments.md) (grounds): the plug-in estimator that is a TMLE, for one time and for several.
- [src-diaz-2023-longitudinal-modified-treatment-policies](../sources/src-diaz-2023-longitudinal-modified-treatment-policies.md) (grounds): the longitudinal version and its limits.
- [src-nance-2024-roadmap-simulations](../sources/src-nance-2024-roadmap-simulations.md) (grounds): choice of the version by simulation.
- [src-aris-2021-separating-algorithms-questions](../sources/src-aris-2021-separating-algorithms-questions.md), [src-chiu-2025-dietary-substitution](../sources/src-chiu-2025-dietary-substitution.md): applications.
- [src-li-2024-sta640-ch03-5-observational-doubly-robust](../sources/src-li-2024-sta640-ch03-5-observational-doubly-robust.md): the cautions on one wrong model, on poor overlap and on simulations.
- [src-fan-2026-tte-bias-statistical-vs-deep-learning](../sources/src-fan-2026-tte-bias-statistical-vs-deep-learning.md): further results for TMLE, not summarized above.
- [src-petersen-2010-positivity-assumption-violations](../sources/src-petersen-2010-positivity-assumption-violations.md): TMLE under violations of positivity.
- [doubly-robust-estimation](doubly-robust-estimation.md) (extends): the general property, its proof and its limits.
- [propensity-score](propensity-score.md) (uses): the treatment model.
- [g-formula](g-formula.md): the plug-in estimator that TMLE updates.
- [ip-weighting](ip-weighting.md): the weights inside the clever covariate.
- [g-methods](g-methods.md): methods for treatments that vary over time.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes), [positivity](../assumptions/positivity.md) (assumes), [consistency](../assumptions/consistency.md) (assumes): the identifying conditions.
- [ate](../estimands/ate.md): the target of the five steps above.
- [model-misspecification](../pitfalls/model-misspecification.md): with a wrong outcome model or a wrong treatment model TMLE is still consistent, a property of large samples; if both are wrong, this is not assured.
- [vague-intervention](../pitfalls/vague-intervention.md): early rebound of body mass index as an exposure that is not well defined; Aris et al. ask about modifiable exposures instead.

## Common confusions

Per vault `CLAUDE.md` § Disambiguation Dictionary:

- **TMLE vs AIPW** (no Dictionary row). Both are doubly robust; one updates an outcome model and plugs it in, the other adds a correction term to an average. They are not synonyms (*What If* Ch 13 source page, § Common confusions).
- **TMLE vs machine learning** (no Dictionary row). TMLE is an estimator, SuperLearner a way to fit its models. Aris et al. ran TMLE with parametric models as well.
- **Static strategy vs Dynamic strategy (row 42).** "Always treated" is a static strategy: treatment is fixed whatever happens to the person. A dynamic strategy makes it depend on how the person does. Of the two estimators of *What If* Ch 21 for treatments that vary over time, the first can be used for static strategies only (p. 289), the one of Technical Point 21.6 for strategies of either kind.
- **Time-varying confounding vs Treatment-confounder feedback (row 40).** A confounder can vary over time without feedback. There is feedback ([treatment-confounder-feedback](../concepts/treatment-confounder-feedback.md)) if the confounder is itself affected by earlier treatment or shares an unmeasured cause with it. Adjusting for it by stratification or in a regression can then condition on a collider ([collider-stratification-bias](../pitfalls/collider-stratification-bias.md)) and is generally biased, even when every confounder is measured. The doubly robust estimators of *What If* Ch 21 belong to the chapter's solution to this bias (p. 277).
- **Estimand vs Estimator vs Estimate (row 12).** Díaz et al. define one statistical estimand and compare four estimators of it, whose estimates differ (§ Common confusions of the source page). Aris et al. make the separation of the causal question from the algorithm their main message.
- **Identification vs Estimation (row 13).** TMLE belongs to estimation. Doubly robust means two chances with the models, not protection against unmeasured confounding.
- **Conditional exchangeability vs No unmeasured confounding (row 1).** Two names for the first identifying assumption.
- **Static intervention vs Threshold intervention (row 41).** The threshold rule of Díaz et al. above depends on what each person would otherwise have done. Setting everybody to 30 minutes a day would be a static intervention.
- **Consistency (identifying assumption) vs Consistency (property of an estimator) (row 48).** The third condition above links the observed outcome to the counterfactual one. That the estimate is consistent if one of the two models is correct is a statement about the estimator, and a correct model does not supply the condition.

## Personal Notes
