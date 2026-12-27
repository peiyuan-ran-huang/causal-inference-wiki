---
title: "Marginal structural models"
type: method
tags: [MSM, IPW, IPTW, g-methods, stabilized-weights, time-varying-treatment, treatment-confounder-feedback, survival-analysis, effect-modification, model-misspecification, observational]
created: 2026-12-22
last_updated: 2026-12-23
status: audit-passed
audit_scope: facts-only
audited_on: 2026-12-23
audited_by: CI-wiki-audit-v0.25
sources: [hernan2020causalinferencewhat, li2024sta640causalinference, keogh2023causalinferencesurvival, young2018inverseprobabilityweighted, imai2015robustestimationinverse, kallus2021optimalbalancingtimedependent]
paradigm: Robins
drafted_by: claude(claude-opus-5-6)
---
> **Status: audit-passed.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model. It has not yet passed the cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

# Marginal structural models

## TL;DR

A **marginal structural model** (MSM) is a model for a counterfactual outcome under each level or course of treatment, for example $`E[Y^a] = \beta_0 + \beta_1 a`$ for the mean. It is a model of what would happen under treatment $`a`$, not of what is observed among people who received $`a`$ (STA640 Ch 9, slides 31-42). Its parameters can be estimated by fitting the corresponding model for the observed outcome with inverse probability weights, which under exchangeability, positivity and consistency, and with correct models, turns the observed association into the causal one (*What If* Ch 12, §12.4; [ip-weighting](ip-weighting.md)). With treatments that vary over time the model also simplifies: the possible treatment courses are too many to describe one by one, and the model summarizes them in a few parameters (STA640 Ch 9, slides 31-42). Weighting then copes with confounders that are themselves affected by earlier treatment. An MSM can be wrong in two separate places. The models behind the weights may be misspecified, and so may the MSM itself, for instance if it assumes that only cumulative treatment matters (*What If* Ch 21, pp. 284-285). In the smoking example of *What If*, the estimated effect of quitting, compared with not quitting, was a weight gain of 3.5 kg (95% CI 2.5, 4.5) after weighting for confounding and censoring (*What If* Ch 12, §12.6, p. 174).

*What If* is the textbook by Hernán & Robins, and STA640 is the lecture course by Fan Li; both are cited by chapter through the vault's source pages.

## What the name says

**Structural** means that the model is about counterfactual outcomes. The model $`E[Y^a] = \beta_0 + \beta_1 a`$ and the model $`E[Y \mid A=a] = \theta_0 + \theta_1 a`$ look the same, but the second describes an association. STA640 Ch 9 stresses that with time-varying confounding the two differ, so that fitting the second one directly is biased (slide 33).

**Marginal** refers to what the model averages over. An MSM without covariates describes the mean in the whole population. An MSM may also contain baseline covariates $`V`$, and then it describes the mean within levels of $`V`$: "Marginal structural models that do not condition on `V` estimate the average causal effect in the population, whereas those that condition on `V` estimate the average causal effect within levels of `V`." (*What If* Ch 14, §14.6, p. 196). In either form it averages over the confounders measured after baseline, so it cannot be used to study how the effect of treatment varies with them (STA640 Ch 9 source page, § Limitations).

## Forms of the model

| Situation | Model | Remark |
|---|---|---|
| Treatment with two levels | $`E[Y^a] = \beta_0 + \beta_1 a`$ | Saturated: two parameters for two means. $`\beta_1`$ is the average causal effect (*What If* Ch 12, §12.4) |
| Continuous treatment | $`E[Y^a] = \beta_0 + \beta_1 a + \beta_2 a^2`$ | Not saturated: the shape of the curve is assumed (*What If* Ch 12, §12.4) |
| Dichotomous outcome | A logistic model for $`\Pr[Y^a=1]`$ | The exponentiated treatment parameter is a causal odds ratio (*What If* Ch 12, §12.4, p. 171) |
| Effect modification by a baseline variable $`V`$ | $`E[Y^a \mid V] = \beta_0 + \beta_1 a + \beta_2 V a + \beta_3 V`$ | $`\beta_2`$ says how the effect varies with $`V`$ (*What If* Ch 12, §12.5, pp. 171-172) |
| Treatment over time | $`E[Y^{\bar a}] = \beta_0 + \beta_1 \, cum(\bar a)`$, with $`cum(\bar a) = \sum_k a_k`$ | Assumes that only the total amount of treatment matters and that the mean changes linearly with it (*What If* Ch 21, §21.2, pp. 284-285) |
| Time to event | A model for the counterfactual hazard, logistic by time interval, Cox or additive | § Time to event |
| Continuous treatment kept within a range over time | A model for the counterfactual hazard if treatment is kept within the range | § Keeping a continuous treatment within a range |

A **saturated** model has as many parameters as there are means to describe, so it restricts nothing. All others encode an assumption about the shape of the dose response or about how the past matters. The model for cumulative treatment has two parameters for a number of treatment courses that grows exponentially with the number of time points (*What If* Ch 21, §21.2, p. 284).

For treatment at one time, if the MSM contains all covariates $`L`$ that are needed for exchangeability, the numerator of the stabilized weights can be conditional on $`L`$ too. These weights, $`SW^A(L)`$, equal 1 and weighting is unnecessary: under conditional exchangeability the model is then an ordinary outcome regression. *What If* calls it, "in a slightly humorous vein", a **faux marginal structural model** (Ch 12, §12.5, p. 172). It is the model of outcome regression in Ch 15 (*What If* Ch 15, p. 199, side margin).

## Estimation by weighting

The mechanics of the weights, with their numerical examples, are on [ip-weighting](ip-weighting.md). What matters for the model is the following.

### Treatment at one time

1. Model treatment given the confounders and compute the weights $`W^A = 1/f(A \mid L)`$, or stabilized ones, $`SW^A = f(A)/f(A \mid L)`$.
2. Fit the model for the observed outcome in the weighted data, for example $`E[Y \mid A] = \theta_0 + \theta_1 A`$ by weighted least squares.
3. Under the identifying assumptions and with a correct treatment model, $`\hat\theta_1`$ estimates $`\beta_1`$ of the MSM (*What If* Ch 12, §12.2 to §12.4).

The two kinds of weights give the same estimate if the outcome model is saturated. If it is not, stabilized weights typically give narrower confidence intervals (*What If* Ch 12, §12.3, pp. 167-168). When the MSM contains $`V`$, the numerator can be made conditional on $`V`$ too, $`SW^A(V) = f(A \mid V)/f(A \mid L)`$, which typically narrows the intervals further (*What If* Ch 12, §12.5). More covariates in the model also raise the risk that it is misspecified (Young et al. 2018 source page, § Common confusions).

For the confidence interval *What If* uses the robust variance and names the bootstrap as an alternative (Ch 12, §12.2, p. 166). The robust interval is conservative if the treatment model is correct, but may cover too seldom if it is not (*What If* Ch 12 source page, § Limitations).

### Treatment that varies over time

The weight is now a product over the time points. In the stabilized form

```math
SW^{\bar A} = \prod_{k=0}^{K} \frac{f(A_k \mid \bar A_{k-1})}{f(A_k \mid \bar A_{k-1}, \bar L_k)}
```

(*What If* Ch 21, §21.2, p. 283). The denominator uses the confounders up to time $`k`$, whether or not earlier treatment has affected them. Those measured after baseline enter the weights and not the outcome model. This is how the approach avoids the problem of [treatment-confounder feedback](../concepts/treatment-confounder-feedback.md): conditioning on such a variable in the outcome model "blocks some of the effect of the treatment and, in addition, conditioning on a consequence of treatment risks inducing collider-stratification bias" (STA640 Ch 9, slide 6), while leaving it out altogether leaves confounding (STA640 Ch 9, slides 7-12 and 40).

STA640 Ch 9 gives the steps (slides 31-42): specify the MSM and a treatment model for each time, check overlap at each time and trim where there is none, compute the stabilized weights, fit the weighted regression.

**Dynamic strategies.** Stabilized weights $`SW^{\bar A}`$ cannot be used for strategies in which treatment depends on the evolving covariates, because their numerator depends on treatment. With nonstabilized weights, the weighted mean of those who follow the strategy equals the g-formula (*What If* Ch 21, Technical Point 21.2, p. 284).

**Censoring.** Censoring can be handled like a further treatment that varies over time, with weights of its own; the total weight is the product of the two (*What If* Ch 21, §21.5, p. 298). The model is then about the outcome under treatment $`\bar a`$ and no censoring, and the identifying conditions have to hold for treatment and censoring jointly. For treatment at one time, joint exchangeability will generally not hold if treatment affects some of the covariates; the book gives alternative exchangeability conditions for this case in its Part III (*What If* Ch 12, §12.6, p. 173).

**A doubly robust version** adds a sequence of outcome models. According to STA640 Ch 9 it converges to the true value if either all treatment models or all outcome models are correct, and it is semiparametric efficient if both are (slides 44-52, after Bang and Robins 2005). See [doubly-robust-estimation](doubly-robust-estimation.md).

## Time to event

For survival outcomes the MSM can describe the hazard under each treatment course. From the hazards one computes survival curves and risks. *What If* prefers these to the hazard ratio, which generally changes over time and has a built-in selection bias when treatment affects survival (*What If* Ch 17, p. 229 and Fine Point 17.2, p. 231). If a competing event such as death from another cause can prevent the outcome, the estimate is hard to interpret, whether that event is treated as censoring or not (*What If* Ch 17, Fine Point 17.1, p. 228).

- **Pooled logistic model.** The data are arranged by person and time interval, and a logistic model with the IP weights is fitted for the event in each interval (*What If* Ch 17, §17.4, pp. 234-235). Both the treatment model and the hazard model have to be correct (p. 235). For treatment that varies over time the weights vary over time as well (*What If* Ch 21, Technical Point 21.10, p. 299). The logistic model approximates the log hazard ratio if the hazard in each interval is small, as a rule of thumb below 0.1 (*What If* Ch 17, Technical Point 17.1, p. 233).
- **Cox or additive hazards model.** Keogh et al. write the MSM in both forms (Keogh et al. 2023 source page, § Methods). Parameters of the additive model are collapsible, hazard ratios are not. The Cox MSM fitted by treatment weights and the Cox MSM of the sequential trials approach (below), which condition on different covariates, therefore cannot in general both be correct; two additive models can (same section). According to the paper, hazard ratios, and generally also hazard differences, have no straightforward causal interpretation; its estimand is therefore a risk difference (same page, § Results, p. 2193).

An MSM that is conditional on baseline covariates gives conditional hazards. A marginal risk is then obtained by predicting the survival of each person under each strategy and averaging over the population of interest (in the paper's application, people eligible in 2018), which Keogh et al. call empirical standardization; it can be done with two copies of each of these people, one always and one never treated (Keogh et al. 2023 source page, § Methods). The paper warns against extrapolating beyond the observed covariate distribution (same page, § Common confusions, p. 2208).

### Sequential trials as a particular MSM

Keogh et al. show that the sequential trials approach can estimate the parameters of a particular MSM, namely one for the hazard conditional on the covariate history at the start of each trial. Both approaches can therefore target the same marginal risk difference between "always treat" and "never treat" (Keogh et al. 2023 source page, § Methods and § Results). They use the data differently: to make use of people who switch treatment, the MSM fitted by treatment weights makes modelling assumptions that borrow information across treatment regimes, while sequential trials borrow information across populations (p. 2208). An MSM that conditions on the covariate history at time 0 is more susceptible to misspecification than one for a marginal hazard (same page, § Common confusions, p. 2207). As described in the paper, sequential trials address only these two strategies, although they can be extended, while the MSM fitted by treatment weights handles any course of treatment (Keogh et al. 2023 source page, § Limitations).

Neither was more efficient throughout. In their simulations (5,000 people, up to five visits, three scenarios), sequential trials were more efficient at the earlier follow-up times, and the MSM fitted by treatment weights was more efficient later on in two of the three scenarios. In the scenario in which few people started treatment, sequential trials were more efficient at all times, and the MSM estimate was slightly biased after time 3, in favour of "always treat". The authors attribute this to large weights combined with bias from a small number of treated people (Keogh et al. 2023 source page, § Results). In the scenario with strong dependence of treatment on a covariate, both were slightly biased after time 1, which the authors say may be due to near violations of positivity. The data were generated under an additive hazards model, and the early advantage of sequential trials rests on the assumption that the effect on the hazard is the same in all trials.

The comparison between sequential trials and cloning is on [sequential-trials-vs-clone-censor-weight](../comparisons/sequential-trials-vs-clone-censor-weight.md).

## Keeping a continuous treatment within a range

With a continuous treatment, weights need a conditional density, which is generally hard to estimate. *What If* calls weighting for such treatments often dangerous (Ch 12, §12.4, p. 170) and warns that estimates "may be exquisitely sensitive to the choice of the model or algorithm used to estimate the conditional density" (Ch 12, §12.4, p. 171). Young et al. study a question that avoids the density: what would happen if everybody kept the treatment within a range, for example at least 30 minutes of exercise a day? Within the range, each person receives a value drawn at random from those observed in people who were in the range and had the history that this person has under the intervention. For such a **representative intervention** the weights need only the probability of being within the range, given the past, and the computation is the one for a static strategy on a treatment with two levels (Young et al. 2018 source page, § Methods).

People who are in the range already receive a new value too; an intervention that leaves them alone needs a stronger exchangeability assumption (Young et al. 2018 source page, § Identification). Two further points limit what the answer means. The intervention is defined by the treatment distribution in the study at hand, so the estimand belongs to that study (Young et al. 2018 source page, § Limitations). And it is random and may depend on the past. Young et al. nevertheless use stabilized weights here, whose numerator is a model for being within the range (§ Methods). This does not contradict the rule on dynamic strategies above (wiki inference): what is weighted is the indicator of being within the range, which is held at one fixed value as in a static strategy, and not the treatment itself.

## Relation to other models and methods

- **Structural nested models.** They model the effect of a last dose of treatment within levels of past treatment and covariates. A structural nested mean model is a semiparametric marginal structural mean model if and only if that effect does not depend on past covariates. An MSM makes no statement on this point. If the restriction holds, g-estimation can be more efficient; if it does not, g-estimation under it is biased while the weighted estimate of a correct MSM is not (*What If* Ch 21, Technical Point 21.7, p. 294). For treatment at one time, a semiparametric MSM conditional on all of $`L`$ is, under conditional exchangeability, the structural nested mean model (*What If* Ch 14, Fine Point 14.1, p. 190). See [g-estimation](g-estimation.md).
- **The g-formula.** [g-formula](g-formula.md) estimates the same marginal means by models for the outcome and, with treatment over time, usually also for the confounders. IP weighting of an MSM needs a model for treatment instead, and it is not subject to the g-null paradox (*What If* Ch 21, Technical Point 21.3, p. 286). If the parametric estimates of the two methods differ by more than sampling variability can explain, at least one of the models is misspecified; if they are similar, both may still be biased in the same direction (*What If* Ch 21, p. 284). With treatment-confounder feedback, the usual non-saturated models of the parametric g-formula, with distinct parameters, cannot all be correct under a true sharp null if a confounder has discrete components, so its estimates are biased. *What If* adds that this has not prevented null estimates in practice, presumably because the bias is small compared with random variability (Ch 21, Technical Point 21.3, p. 286).
- **Which method when** is the subject of [ipw-vs-g-formula-vs-g-estimation](../comparisons/ipw-vs-g-formula-vs-g-estimation.md).

## Worked examples

| Example | Model | Estimate |
|---|---|---|
| Quitting smoking and weight gain, NHEFS, 1,566 smokers (*What If* Ch 12, §12.1 to §12.4 and §12.6) | Saturated, two treatment levels | 3.4 kg (95% CI 2.4, 4.5); weighted for censoring too, 3.5 kg (95% CI 2.5, 4.5). Without adjustment: 2.5 kg (95% CI 1.7, 3.4) |
| Change in smoking intensity and weight gain, same data, 1,162 people who smoked up to 25 cigarettes a day at baseline (*What If* Ch 12, §12.4, pp. 170-171) | Quadratic in $`a`$; density of treatment assumed normal with constant variance | Mean gain 2.0 kg (95% CI 1.4, 2.6) without a change and 0.9 kg (95% CI -1.7, 3.5) with 20 cigarettes a day more: a difference of -1.1 kg, for which the chapter page has no interval |
| Quitting smoking and death by 1992, same data (*What If* Ch 12, §12.4, p. 171) | Logistic | Odds ratio 1.0 (95% CI 0.8, 1.4) |
| Quitting smoking and survival over 120 months from January 1983, same cohort, 1,629 smokers alive through 1982 (*What If* Ch 17, p. 227 and §17.4, p. 235) | Pooled logistic for the hazard | Survival at 120 months 80.7% with quitting against 80.5% without: a difference of 0.2% (95% CI -4.1, 3.7); for most of the follow-up survival was lower with quitting |
| Teaching data with two time points, 32,000 people, true effect zero (*What If* Ch 21, §21.2, pp. 282-283) | Weighted means for each strategy | 60 under "never treat" and under "always treat": effect 0 |
| Lifestyle and coronary heart disease over 28 years, 78,743 nurses (Young et al. 2018 source page, § Results and Table 2) | Hazard, representative interventions | Risk 5.0% (95% CI 4.8, 5.2) under the natural course (no intervention on lifestyle) and 3.9% (95% CI 3.0, 4.8) under four interventions jointly (on smoking, exercise, diet and alcohol): risk ratio 0.8 (95% CI 0.6, 0.9) |

Some cautions belong to these numbers. The analyses of *What If* Ch 12 leave a possible selection bias unaddressed, for simplicity: only people who took part in the 1982 survey were included, which is after the start of treatment (*What If* Ch 12, Fine Point 12.1, p. 164). The survival analysis of Ch 17, of people alive through 1982, ignores the problem too, also for simplicity (p. 228, margin). In the study of nurses, values that were not measured in an interval were carried forward, which may leave unmeasured confounding. For exposures not measured in all intervals, the estimates concern interventions at the times of measurement, not sustained ones. The parametric g-formula gave a lower risk for the joint intervention, 3.0%; the authors attribute the greater differences between the two methods for this intervention to heavier reliance on extrapolation (Young et al. 2018 source page, § Limitations and Table 4). In that study 14% died of a competing risk (§ Results of the source page), so the caution on competing events in § Time to event applies.

## Identifying assumptions

1. **Exchangeability** ([conditional-exchangeability](../assumptions/conditional-exchangeability.md)): given $`L`$ for treatment at one time, or at each time given past treatment and covariates (*What If* Ch 12, § Identification of the source page; Ch 21, pp. 277 and 280). STA640 calls the condition at each time sequential ignorability (Ch 9, slides 13-15). It cannot be tested in an observational study (Young et al. 2018 source page, § Identification).
2. **Positivity** ([positivity](../assumptions/positivity.md)), which STA640 also calls overlap (Ch 9, slides 13-15): also at each time (*What If* Ch 21, p. 278). Weights from a parametric model smooth over cells of the data in which nobody received the treatment, and so assume that these are empty by chance; if treatment is impossible there, no causal inference for the whole population is possible by weighting (*What If* Ch 12, Fine Point 12.2, p. 169). Positivity is less likely with many time points or more than two treatment levels. With many time points few people follow any given course (STA640 Ch 9, slides 14 and 31).
3. **Consistency** ([consistency](../assumptions/consistency.md)), and no interference between people, which Keogh et al. state separately (§ Identification of the source page). In the smoking examples there are several versions of quitting and of not quitting, so the estimate refers to a rather vague hypothetical intervention, which assigns these versions at random with the frequencies they have in the study population (*What If* Ch 13, p. 182).

Estimation by weighting needs, in addition, correct models for treatment (for the denominator of the weights) and, where used, for censoring, and a correct MSM. *What If* names one more condition for its estimates by weighting and by standardization: treatment, outcome and confounders have to be measured correctly, and some mismeasurement of most variables is unavoidable in practice (*What If* Ch 13, p. 182).

## Limitations and cautions

- **The weights can be wrong.** If the treatment model for the denominator of the weights is misspecified, the estimate is biased; a wrong model for the numerator of the stabilized weights does not bias it (*What If* Ch 21, p. 284). With repeated treatment the error can carry over from one time to the next, because the weight is a product; Imai and Ratkovic report from earlier studies that MSMs can be highly sensitive to a wrong treatment model even with a moderate number of time points (Imai and Ratkovic 2015 source page, § Quotes, p. 1013). In their simulations with three time points and a wrong functional form, the root mean squared error of the weighted estimates from logistic regression grew with the sample size (§ Results). The weights that the authors propose, which build in covariate balance (CBPS), gave estimates with much smaller errors there; when only the dependence on earlier treatment and covariates was misspecified, all methods were noticeably biased and CBPS gained little. Such methods are compared on [stable-ip-weight-estimation-2015-2021](../syntheses/stable-ip-weight-estimation-2015-2021.md).
- **The model itself can be wrong.** Correct weights do not help if the outcome depends on treatment history in another way than the MSM says (*What If* Ch 21, p. 285). One can test the form: *What If* describes adding a term for recent treatment, $`cum_{-5}(\bar A)`$, and the square of cumulative treatment to the model and using a Wald test (Ch 21, p. 285). Trying several forms is another check. In the study of nurses four forms gave risks between 3.9% and 4.6% under the joint intervention, and between 4.0% and 4.2% under never smoking (Young et al. 2018 source page, Table 4). More on both kinds of error: [model-misspecification](../pitfalls/model-misspecification.md).
- **Extreme weights.** With many time points few people may follow a given course for long, and overlap at every time is hard to achieve. According to STA640 Ch 9, stabilized weights can help, though not much, and trimming or truncation is sensitive to the cutoff and leaves the target population ambiguous (slide 55). In the study of nurses the largest stabilized weight before truncation was 9 × 10⁴ for never smoking and 3.0 × 10⁴ for the joint intervention, for which between 0% and 6% of the survivors in an interval had behaviour within the ranges. With weights truncated at the 99th percentile the estimates were 4.2% for never smoking and 3.9% for the joint intervention. Two other ways of truncation left the first at 4.2% and gave 3.5% and 4.1% for the second (Young et al. 2018 source page, § Limitations and Tables 1 to 3).
- **Regular visits.** Keogh et al. assume that treatment and confounders are recorded at regular visits, and name irregular times as future work (Keogh et al. 2023 source page, § Limitations).
- **History-adjusted MSMs** are named by Keogh et al. as closely related to sequential trials (§ Background of the source page).

## Paradigm note

`paradigm: Robins`. The cited source pages carry this value, except *What If* Ch 15, which is `hybrid`. Several of them tell the origin, with different references, which are named here as the pages name them and have no source page in the vault. Imai and Ratkovic credit the introduction of MSMs to Robins (1999) and their spread in epidemiology to Robins, Hernán and Brumback (2000) (§ Background). STA640 Ch 9 cites Robins, Hernán and Brumback (2000) for the framework and gives as a case study Hernán, Brumback and Robins (2000), the application to zidovudine and survival with a marginal structural Cox model (slides 31-42 and 71). Kallus and Santacatterina cite Robins (2000) and Robins et al. (2000) (§ Background). Keogh et al. name Robins et al. for MSMs and Hernán et al. for the extension to survival, without years (§ Background).

`estimand` is omitted, because the model can serve several: an average effect in the population (*What If* Ch 12), a per-protocol effect of sustained strategies (Keogh et al. 2023), or the risk under a representative intervention (Young et al. 2018).

## Connections

- [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](../sources/src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) (grounds): the model, its forms for treatment at one time, effect modification, censoring.
- [src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments](../sources/src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments.md) (grounds): treatment over time, dynamic strategies, misspecification of the model itself.
- [src-hernan-2020-what-if-ch17-causal-survival-analysis](../sources/src-hernan-2020-what-if-ch17-causal-survival-analysis.md) (grounds): survival outcomes.
- [src-li-2024-sta640-ch09-longitudinal-time-varying](../sources/src-li-2024-sta640-ch09-longitudinal-time-varying.md) (grounds): structural against associational models, steps, limits, the doubly robust version.
- [src-keogh-2023-sequential-trials-and-msm](../sources/src-keogh-2023-sequential-trials-and-msm.md) (grounds): hazard models and the link with sequential trials.
- [src-young-2018-ipw-representative-interventions](../sources/src-young-2018-ipw-representative-interventions.md) (grounds): representative interventions.
- [src-hernan-2020-what-if-ch14-g-estimation-of-structural-nested-models](../sources/src-hernan-2020-what-if-ch14-g-estimation-of-structural-nested-models.md), [src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores](../sources/src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores.md): the links with structural nested models and with outcome regression.
- [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](../sources/src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md): the versions of quitting and of not quitting in the smoking examples, and correct measurement as a condition.
- [src-imai-2015-robust-estimation-of-inverse-probability-weights](../sources/src-imai-2015-robust-estimation-of-inverse-probability-weights.md), [src-kallus-2021-optimal-balancing-of-time-dependent-confounders](../sources/src-kallus-2021-optimal-balancing-of-time-dependent-confounders.md): weights that balance covariates over time.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes), [positivity](../assumptions/positivity.md) (assumes), [consistency](../assumptions/consistency.md) (assumes): the identifying conditions.
- [ip-weighting](ip-weighting.md) (uses): the way of estimating the parameters that this page describes.
- [g-methods](g-methods.md), [g-formula](g-formula.md), [g-estimation](g-estimation.md), [ipw-vs-g-formula-vs-g-estimation](../comparisons/ipw-vs-g-formula-vs-g-estimation.md): the family, and the choice within it.
- [doubly-robust-estimation](doubly-robust-estimation.md): adding outcome models.
- [treatment-confounder-feedback](../concepts/treatment-confounder-feedback.md): the problem that the approach addresses.
- [model-misspecification](../pitfalls/model-misspecification.md): wrong weights and wrong models.
- [sequential-trials-vs-clone-censor-weight](../comparisons/sequential-trials-vs-clone-censor-weight.md): sequential trials and cloning.

## Common confusions

Per vault `CLAUDE.md` § Disambiguation Dictionary:

- **Marginal structural model vs IP weighting** (no Dictionary row). The first is a model, the second a way to estimate it. The faux MSM needs no weights, and weights can be used without a model by comparing weighted means (*What If* Ch 12, §12.5; Ch 21, §21.2).
- **Marginal in the name vs Marginal effect measure (row 11).** An MSM that contains baseline covariates describes effects within their levels, although it is still called marginal (*What If* Ch 12, §12.5, p. 171; Ch 14, §14.6, p. 196). The row's marginal effect is what an MSM without covariates gives directly, and what one with covariates gives after averaging the predicted risks (Keogh et al. 2023 source page, § Common confusions).
- **Estimand vs Estimator vs Estimate (row 12).** The target is a counterfactual mean or risk, or a contrast of them. The MSM is a model for it, the weighted regression the estimator.
- **Identification vs Estimation (row 13).** Exchangeability, positivity and consistency identify the counterfactual means or risks. Wrong models for the weights and a wrong MSM are problems of estimation.
- **Censoring vs Competing event (row 15).** Treating death from another cause as censoring targets a population in which that death is removed, which is often not a well-defined intervention (row 15). Whether such a death is treated as censoring or not, the estimate is hard to interpret (§ Time to event).
- **Exposure effect vs Intervention effect (row 28).** The study of nurses compares an intervention with the natural course, the examples on quitting smoking compare everybody quitting with nobody quitting (§ Worked examples).
- **Static vs Threshold intervention (row 41).** A static intervention assigns treatment without regard to covariate history or to the value a person would otherwise have; a threshold intervention leaves people alone who are past the threshold already (row 41). A representative intervention gives people who are in the range already a new value too (§ Keeping a continuous treatment within a range).
- **Artificial censoring vs Censoring by loss to follow-up (row 43).** The first is made by the analysis, for example when a person later departs from the treatment held at the start of a sequential trial. The second is in the data. In Keogh et al. each has weights of its own (Keogh et al. 2023 source page, § Methods).
- **Cloning vs Copying for prediction (row 49).** The two copies of each person in empirical standardization (§ Time to event) are made after the model has been fitted, to predict. They are not the clones of clone-censor-weight.
- **Sequential trials vs an MSM fitted by treatment weights** (no Dictionary row; row 30 is about sequential trials and cloning). In Keogh et al. the first adjusts for confounding by regression on covariates at the start of each trial and uses weights for artificial censoring, the second uses weights for confounding (Keogh et al. 2023 source page, § Methods). Weights for loss to follow-up may be needed in both.
- **Confounding vs Selection bias (row 7).** Treatment weights deal with the first, censoring weights with selection bias due to censoring (*What If* Ch 12, §12.6).
- **Time-varying confounding vs Treatment-confounder feedback (row 40).** An MSM fitted by weighting handles both. The second is the reason why the time-varying confounders go into the weights and not into the outcome model.
- **Static vs Dynamic strategy (row 42).** The formulas above are for static strategies, sustained ones such as "always treat" included. For dynamic ones see § Treatment that varies over time.
- **Conditional exchangeability vs No unmeasured confounding (row 1).** Two names for assumption 1. Weighting does not supply it.

## Personal Notes
