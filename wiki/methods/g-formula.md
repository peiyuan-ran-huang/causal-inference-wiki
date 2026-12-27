---
title: "g-formula (standardization and the parametric g-formula)"
type: method
tags: [g-formula, g-methods, standardization, parametric-g-formula, g-computation, extended-g-formula, time-varying-treatment, treatment-confounder-feedback, g-null-paradox, observational]
created: 2026-12-22
last_updated: 2026-12-24
status: draft
sources: [hernan2020causalinferencewhat, mcgrath2020gformulapackageestimating, young2014identificationestimationapproximation]
paradigm: Robins
drafted_by: claude(claude-opus-5-6)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

# g-formula (standardization and the parametric g-formula)

## TL;DR

The **g-formula** expresses the mean outcome that would have been observed under a treatment strategy as a function of the distribution of the observed data. For a treatment given at one time it is the standardized mean, $`\sum_l E[Y \mid A=a, L=l]\Pr[L=l]`$ (Hernán & Robins 2020, Ch 2, §2.3; Ch 21, §21.1); for a treatment that varies over time it averages over the covariate history, with each covariate distribution taken conditional on past treatment and past covariates (Ch 21, §21.1). It equals the counterfactual mean under exchangeability (sequential exchangeability for a treatment that varies over time), positivity and consistency. With a qualifier, the same word names an **estimator**: the *plug-in g-formula* replaces the components by estimates, and it is called the *parametric g-formula* when the estimates come from parametric models (Ch 13, p. 181). The parametric g-formula based on joint density modelling is one of several estimators: IP weighting, iterative conditional expectation and doubly robust estimators estimate the same formula, are equivalent to it nonparametrically, and may differ from it when models are misspecified (McGrath et al. 2020 source page, § Limitations and § Common confusions). In the NHEFS example of *What If*, the parametric g-formula gave a weight gain from quitting smoking of 3.5 kg (95% CI 2.6, 4.5) (Ch 13, §13.3, p. 179). Two cautions are the number of models it needs for time-varying treatments and the g-null paradox. Which of the three g-methods to use is the subject of [ipw-vs-g-formula-vs-g-estimation](../comparisons/ipw-vs-g-formula-vs-g-estimation.md); what they share is on [g-methods](g-methods.md).

Chapter, section and page numbers without another name refer to Hernán & Robins 2020, *What If*, as recorded on the vault's chapter pages.

## What the names cover

| Name | What it denotes | Where it is defined |
|---|---|---|
| g-formula (g-computation algorithm formula) | The identifying formula. The long name is the one given to Robins's generalization of standardization to time-varying treatments and confounders | Ch 13, p. 181, side margin |
| Standardized mean | The formula for a treatment given at one time | Ch 2, §2.3, p. 20; Ch 21, §21.1, p. 277 |
| Plug-in g-formula estimator | An estimator: the conditional mean outcome in the formula is replaced by its estimate | Ch 13, p. 181 |
| Parametric g-formula | The plug-in estimator when the estimates come from parametric models | Ch 13, p. 181 |
| Extended g-formula | A formula for interventions that depend on the natural value of treatment | Young et al. 2014 source page, § Methods |

*What If* uses "g-formula" and avoids "g-computation", because the latter is "frequently confused with g-estimation" (Ch 13, p. 181, side margin), a different method ([g-estimation](g-estimation.md)). The formula itself is not tied to a model for the outcome: "Both IP weighting and standardization are estimators of the g-formula, a general method for causal inference first described in 1986" (Ch 13, p. 181). When this page says *the parametric g-formula*, it means the estimator and, for time-varying treatments, the one based on joint density modelling (McGrath et al. 2020 source page, § Limitations).

## The formula

**Treatment at one time.** Under conditional exchangeability given $`L`$, positivity and consistency,

```math
E[Y^a] = \sum_l E[Y \mid A=a, L=l]\,\Pr[L=l]
```

(Ch 2, §2.3 and Technical Point 2.3; Ch 13, §13.1). With continuous variables in $`L`$ the sum becomes an integral (Ch 13, pp. 176-177). With censoring, $`A=a`$ is replaced by $`(A=a, C=0)`$ and the target becomes $`E[Y^{a,c=0}]`$, the mean had everybody been treated at level $`a`$ and remained uncensored (Ch 13, §13.1, pp. 175-176). This rests on joint exchangeability for treatment and censoring given $`L`$, which does not generally hold when components of $`L`$ are themselves affected by $`A`$ (Ch 12, §12.6, p. 173).

**Treatment at two times.** With treatment $`A_0`$, then a covariate $`L_1`$, then treatment $`A_1`$, the formula for $`E[Y^{a_0,a_1}]`$ is

```math
\sum_{l_1} E[Y \mid A_0=a_0, A_1=a_1, L_1=l_1]\, f(l_1 \mid a_0)
```

(Ch 21, §21.1, p. 278). The weight is the distribution of $`L_1`$ given the past treatment value $`a_0`$ that the strategy sets. This conditioning on the past is what the formula adds to the standardized mean, and the chapter introduces it for data in which the covariate is itself affected by earlier treatment (Ch 21, §21.1, pp. 277-278; [treatment-confounder-feedback](../concepts/treatment-confounder-feedback.md)).

**General form.** For treatment times $`0, \ldots, K`$,

```math
\sum_{\bar l} E[Y \mid \bar A=\bar a, \bar L=\bar l] \prod_{k=0}^{K} f(l_k \mid \bar a_{k-1}, \bar l_{k-1})
```

(Ch 21, §21.1, p. 280). A more general expression includes the density with which the strategy assigns treatment at each time, and so covers random strategies as well as deterministic ones; for a deterministic strategy that density is 1 for the mandated value and 0 otherwise (Ch 21, §21.1, p. 281). With censoring, the outcome mean and the covariate distributions are taken among those uncensored up to that time; if the identifiability conditions hold for treatment and censoring jointly, the formula gives the mean under the strategy and no censoring (Ch 21, §21.5, p. 298).

**Survival outcomes.** For a treatment given at one time, and under the same three conditions, the counterfactual survival at each time is the conditional survival given $`L`$ and $`A=a`$, standardized to the distribution of $`L`$ (Ch 17, §17.5, p. 236); from §17.4 on, the chapter writes all expressions as if all individuals had a common administrative censoring time (p. 234). For time-varying treatments the risk under the strategy and no censoring is identified if sequential exchangeability, positivity and consistency hold, and a plug-in estimate of it is obtained from models for the discrete-time hazards and for the confounders (Ch 21, Technical Point 21.10, p. 299).

## Estimation

### Treatment at one time

The plug-in procedure of *What If* has four steps (Ch 13, §13.3, pp. 178-179):

1. **Expand the dataset** into three blocks: the original data, a copy with $`A`$ set to 0 and the outcome deleted, and a copy with $`A`$ set to 1 and the outcome deleted.
2. **Fit the outcome model** for $`E[Y \mid A, C=0, L]`$. Only the first block contributes, because the other two have no outcome.
3. **Predict** the outcome for every row of the second and third blocks.
4. **Average** the predictions within each of these two blocks. The two averages are the standardized means under no treatment and under treatment.

No model for the distribution of $`L`$ is needed here, where $`L`$ is a vector of baseline covariates unaffected by treatment (Ch 13, p. 177, side margin): the average runs over all individuals in the study, so that their own covariate values do the weighting (Ch 13, §13.3, p. 178). The chapter obtains the confidence interval by a nonparametric bootstrap, with 1000 samples in its example (Ch 13, Technical Point 13.1, p. 180).

### Treatment that varies over time

Here the formula contains the covariate distributions given the past. With high-dimensional data both the outcome mean and the densities $`f(l_k \mid \bar a_{k-1}, \bar l_{k-1})`$ for $`k \geq 1`$ have to be estimated, for example with parametric regression models (Ch 21, §21.1, p. 280). The sum is then approximated by simulation. The algorithm of the `gfoRmula` package (McGrath et al. 2020 source page, § Methods) is:

1. Fit models for the density of each time-varying covariate, treatment included, at times $`k \geq 1`$ given history and for the outcome; for survival outcomes the latter is a pooled logistic model for the discrete-time hazard, with a further model for the hazard of a competing event when such events are not treated as censoring. The choice changes the question: treated as censoring, competing events are taken to be eliminated and the contrast is a particular direct effect; otherwise it is a particular total effect (same page, § Methods; [censoring-vs-competing-events](../comparisons/censoring-vs-competing-events.md)). According to *What If* neither choice is satisfactory: both estimates are hard to interpret, and the censoring may introduce selection bias under the null (Ch 17, Fine Point 17.1, p. 228).
2. Simulate a large number of histories (at least 10,000): start from the observed values at $`k = 0`$, draw the covariates at times $`k \geq 1`$ from the fitted models, replace the observed (at $`k = 0`$) or simulated treatment by the value the strategy prescribes, and compute the risk or mean. Confidence intervals come from a bootstrap (McGrath et al. 2020 source page, § TL;DR).

**The natural course.** By default the package always computes, as the default reference intervention (`ref_int = 0`), the *natural course*, in which treatment is not changed and its observed (at $`k = 0`$) or simulated value is assigned at each follow-up time (McGrath et al. 2020, pp. 4-5; for $`k = 0`$, McGrath et al. 2020 source page, § Methods), and reports a nonparametric estimate beside it (McGrath et al. 2020 source page, § Methods). When there are censoring events in the data, this nonparametric estimate of the risk is completely unadjusted: it relies on marginal exchangeability for censoring (same page, § Methods). The comparison is only an informal check on gross model misspecification: close estimates do not guarantee the absence of such misspecification (same page, § Methods, § Results and § Limitations).

**Software named by the cited pages.** For time-varying treatments these are the R package `gfoRmula`, the GFORMULA SAS macro (Ch 21, p. 281, side margin; McGrath et al. 2020 source page, § TL;DR) and the Stata command `gformula` (McGrath et al. 2020 source page, § TL;DR). As described at publication in 2020 (version 0.3.1 in the main text), `gfoRmula` handles survival outcomes, with or without competing events, and binary or continuous outcomes at the end of follow-up, for which death, if present, must be treated as a censoring event (same page, § Methods); static, dynamic, deterministic and random strategies and strategies that depend on the natural value of treatment; and joint interventions on several treatments (same page, § TL;DR). For treatment at one time, the chapter page names the book's code for the outcome model (Program 13.1; Ch 13, p. 177).

### Other estimators of the same formula

Simulation from models of the joint density is one of several ways to estimate the g-formula; McGrath et al. name iterative conditional expectation, IP weighting and doubly robust estimators as others. "All these approaches are nonparametrically equivalent, but they may give different estimates in realistic settings with some degree of model misspecification" (McGrath et al. 2020 source page, § Quotes, p. 10); according to the same paper the performance of the parametric g-formula relative to the others has not been thoroughly studied (same page, § Limitations). For a treatment with finitely many values and under positivity, the equality of standardization and [IP weighting](ip-weighting.md) is proved in Ch 2, Technical Point 2.3; the expression used there for IP weighting does not carry over to a continuous treatment (Ch 2, end of Technical Point 2.3). The equality of the two nonparametric estimates says nothing about a causal interpretation (Ch 21, §21.2, p. 283).

The doubly robust plug-in estimator of Ch 13, given there for a dichotomous treatment, uses both a treatment model and an outcome model. Without censoring and under the usual identifying assumptions, it is a consistent estimator if either the treatment model or the outcome model is correct (Ch 13, Fine Point 13.2, p. 182); with censoring, IP weighting uses a weight for treatment multiplied by a weight for censoring (Ch 12, §12.6, pp. 172-174). For time-varying treatments, Ch 21 describes a doubly robust plug-in estimator for the strategy of always treating, which fits an outcome model at each time, starting from the last (Ch 21, §21.3, pp. 287-288). Under the identifiability conditions, it is asymptotically unbiased if the outcome models or the treatment models are correct at all times, and also if the treatment models are correct up to some time and the outcome models after it (pp. 287-288). This estimator, which the chapter calls multiply robust, can only be used for static strategies (pp. 288-289); Technical Point 21.6 describes one for any strategy, static, dynamic or random (pp. 289-290). The implementation of multiply robust estimators has historically been hampered by computational constraints and a lack of user-friendly software, especially for hazards-based survival analysis (p. 289); the chapter anticipates that, in the near future, software will become available (p. 289). On software see [doubly-robust-estimation](doubly-robust-estimation.md) and [tmle](tmle.md), the latter also on confidence intervals when one of the models is wrong.

## Worked examples

| Example | Quantity | Estimate |
|---|---|---|
| Quitting smoking and weight change from baseline (1971-75) to the 1982 follow-up, NHEFS, 1629 smokers of whom 1566 uncensored; outcome model with nine baseline covariates (Ch 12, §12.1, p. 163; Ch 13, §13.1 to §13.3, pp. 175-179) | Standardized mean weight gain | 5.18 kg if all had quit, 1.66 kg if none had |
| Same | Difference | 3.5 kg (95% CI 2.6, 4.5; bootstrap) |
| Quitting smoking and death, NHEFS, 1629 smokers alive through 1982, followed for 120 months from January 1, 1983 (Ch 17, §17.1, pp. 227-228; §17.5, p. 237) | Survival at 120 months | 80.4% under quitting, 80.6% under not quitting; difference printed as 0.2% (95% CI -4.6% to 4.1%), with the lower estimate under quitting |
| Teaching data of a sequentially randomized experiment, 32,000 individuals, true effect zero (Ch 21, §21.1, pp. 277-278) | Mean outcome under never treat and under always treat | $`84 \times 0.25 + 52 \times 0.75 = 60`$ and $`76 \times 0.50 + 44 \times 0.50 = 60`$; difference 0 |
| Antiretroviral therapy and death, simulated data for 5,000 individuals followed for up to 60 months (McGrath et al. 2020 source page, § Results) | 5-year risk under never treat and under always treat | 0.0888 and 0.0452 with `gfoRmula`; 0.0878 and 0.0444 with the SAS macro |

- The lower confidence limit in the first example is 2.6 in §13.3 (p. 179) and 2.5 where §13.5 (p. 181) repeats the result; the chapter page records both.
- In the weight-gain example, treatment is having reported quitting smoking before the 1982 follow-up (baseline 1971-75; Ch 12, §12.1, p. 163). Because different individuals quit smoking at different times, it is actually a time-varying treatment, which the book ignores throughout Part II (Ch 12, Fine Point 12.1, p. 164). The book handles it as a treatment given at one time: Parts I and II restrict attention to such treatments (Ch 19, § Background of the chapter page).
- The weight-gain estimate may carry selection bias: individuals were selected on an event after the start of treatment, responding to the 1982 survey. The book ignores this for "didactic convenience", which "would not be a good excuse to avoid dealing with this bias in real life" (Ch 12, Fine Point 12.1, p. 164).
- The individuals in the mortality example were likewise selected on an event after the start of treatment, being alive through 1982 (Ch 17, §17.1, pp. 227-228; Ch 12, Fine Point 12.1, p. 164); the chapter ignores this problem for simplicity (Ch 17, p. 228, side margin).
- IP weighting gave the same 3.5 kg after rounding, although it models the treatment and not the outcome (Ch 13, §13.4, p. 180). A large difference between the two, larger than sampling variability can reasonably explain (Ch 21, §21.2, p. 284), signals serious misspecification of at least one of the models; a small one is reassuring but does not guarantee its absence (Ch 13, §13.4, p. 180). More on this is on [ipw-vs-g-formula-vs-g-estimation](../comparisons/ipw-vs-g-formula-vs-g-estimation.md).
- In the third example, traditional adjustment methods gave estimates different from zero, although the true effect is zero (Ch 21, p. 277).
- The last example is a benchmark of the R package against the SAS macro, two implementations of the same method; the source page gives no true risk to compare with. The R package was slower than the macro: 3.01 against 0.62 minutes without bootstrap, both run without parallelization or multithreading, on the machine the authors describe (McGrath et al. 2020 source page, § Results).

## Interventions that depend on the natural value of treatment

The **natural value of treatment** at time $`k`$ is the value that treatment would take at $`k`$ if the intervention were discontinued right before $`k`$. A threshold intervention uses it: if a person's natural exercise by the end of a day is below 30 minutes, set it to 30 minutes; otherwise do not intervene (Young et al. 2014 source page, § TL;DR and § Methods).

The **extended g-formula** of Robins et al. (2004, as cited by Young et al. 2014) covers such interventions. It adds to the g-formula the density of natural treatment given the past, and replaces the intervention density by one that may depend on the natural value (same page, § Methods). Young et al. show three things about it:

- It equals the ordinary g-formula of a particular random dynamic strategy, one that does not depend on the natural value (same page, § Methods).
- The positivity condition for that random strategy is therefore sufficient for the extended formula to be well defined. It is not necessary to observe people who literally follow the threshold rule (same page, § Identification). Practical violations of positivity may influence the performance of the estimators (same page, § Limitations).
- Semiparametric estimators such as IP weighting become available, provided that the implied random strategy is used in the numerator of the weights. The parametric algorithm needs no such step, since it has the natural value at every time anyway, observed at baseline and simulated later (same page, § Methods).

Identification needs more here. The condition of Richardson and Robins (2013, as cited by Young et al. 2014), informally that the natural value of treatment is not a confounder and has no effect on the outcome except through future treatment, is generally more stringent than the exchangeability needed for the implied random strategy (same page, § Identification and § Limitations). The interventions themselves are generally not plausible in practice: once somebody has exercised 20 minutes by the end of the day, that day can no longer be changed (same page, § Limitations, and § Quotes, Section 1 of the paper). The paper offers an approximation based on the treatment a person intends at the start of the day, which is exact under an untestable assumption; given also that intention has no direct effect on the outcome except through future treatment, the risks under this approximation and under the intervention that it approximates coincide (same page, § Results and § Limitations). For simplicity the paper assumes no loss to follow-up, no competing risks and perfect measurement (same page, § Methods).

## Identifying assumptions

That the formula equals the counterfactual mean rests on the three identifiability conditions of *What If*, which keeps no interference as a separate stipulation (Ch 1, as given in Dictionary row 34; § Common confusions):

1. **Exchangeability** ([conditional-exchangeability](../assumptions/conditional-exchangeability.md)): conditional on $`L`$ for a treatment at one time (Ch 13, §13.1); for time-varying treatments, sequential exchangeability at each time given the treatment and covariate history, understood as the set of treatments and confounders needed to achieve exchangeability for the treatment at that time, which in most cases corresponds to the chronological history (Ch 21, pp. 277 and 280). It has to hold for the strategy in question: the condition can hold for static strategies and fail for dynamic ones, which are then not identified (Ch 19, p. 264). With censoring, the condition is joint for treatment and remaining uncensored, in both settings (Ch 12, §12.6, p. 173; McGrath et al. 2020 source page, § Identification). It is not empirically testable (Ch 13, §13.5, p. 183; McGrath et al. 2020 source page, § Identification).
2. **Positivity** ([positivity](../assumptions/positivity.md)): the treatment values of the strategy occur in every covariate stratum that occurs or, for time-varying treatments, in every history that occurs under the strategy (Ch 13, §13.5; Ch 21, §21.1, p. 278); with censoring, they occur there together with remaining uncensored (Ch 13, § Identification of the chapter page; McGrath et al. 2020 source page, § Identification).
3. **Consistency** ([consistency](../assumptions/consistency.md)): the observed outcome of a person whose treatment agrees with the strategy, and who remains uncensored, is the counterfactual outcome under it, and the observed covariate history the counterfactual one (McGrath et al. 2020 source page, § Identification). In the NHEFS example there are several versions of quitting and of not quitting, so that the estimate refers to a "somewhat vague hypothetical intervention" that randomly assigns these versions with their actual frequencies in the study population, and the numerical estimate depends on the exact intervention (Ch 13, §13.5, p. 182; [vague-intervention](../pitfalls/vague-intervention.md)).

The parametric g-formula also needs correct models: the outcome model for a treatment at one time (Ch 13, §13.5), and both the outcome model and the covariate models for time-varying treatments (Ch 21, §21.1, p. 280; Technical Point 21.3, p. 286). If an intervention depends on the natural value of treatment, the model for that value has to be correct too (Young et al. 2014 source page, § Methods and § Limitations); where the hazard of a competing event is modelled, that model has to be correct as well (McGrath et al. 2020 source page, § Methods and § Limitations). Treatment, outcome and covariates also have to be measured correctly (Ch 13, §13.5, p. 182).

## Limitations and cautions

- **Many models.** With time-varying treatments the parametric g-formula relies on the correct specification of more models than competing estimators do. On the other hand, it may more naturally accommodate complex treatment strategies and, unlike the other estimators, can incorporate knowledge of confounder distributions when available (McGrath et al. 2020 source page, § Limitations).
- **The g-null paradox.** Suppose that there is treatment-confounder feedback and that treatment has no effect on anyone. Standard non-saturated parametric models for the components, with distinct parameters, then cannot all be correct when the time-varying confounder has any discrete component, and this misspecification biases the estimate even if the identifying assumptions hold. The estimate will then generally depend on the strategy although the true value does not, so that the sharp null of no treatment effect might theoretically be falsely rejected, even in a sequentially randomized experiment (Ch 21, Technical Point 21.3, p. 286). IP weighting of marginal structural mean models and g-estimation of structural nested mean models are not affected: these models are correctly specified under the sharp null whatever functional form is chosen for treatment (same Technical Point). The chapter adds that the paradox has not prevented null estimates in practice, presumably because the bias is small compared with typical random variability (Ch 21, p. 286). For a treatment given at one time the parametric g-formula preserves the null (Ch 14, p. 196, side margin). On large samples see [model-misspecification](../pitfalls/model-misspecification.md), § The g-null paradox.
- **Extrapolation where positivity fails.** The standardized mean is undefined if a covariate stratum that occurs in the population contains nobody at the treatment level of interest (Ch 3, Technical Point 3.1). A parametric outcome model still returns a number, by smoothing over the empty stratum; one can rely on this extrapolation under the assumption that the outcome model is correctly specified to extrapolate beyond the data (Ch 13, p. 182, side margin). When the violation is structural, that is, when the probability of the treatment level is zero in that stratum, Fine Point 13.1 says that this smoothing introduces bias, so that nominal 95% confidence intervals cover the true effect less than 95% of the time. IP weighting is no way out: with structural violations it does not identify the average effect in the entire population either (Ch 13, Fine Point 13.1, p. 176; Ch 12, Fine Point 12.2, p. 169). Under violations or near-violations of positivity the standard error is generally smaller than with IP weighting, but "the difference in the biases may swamp the differences in standard errors" (Ch 13, Fine Point 13.1, p. 176). A stratum in which the treatment level is missing only by chance is a different case: such random zeroes can be smoothed over with a parametric model, which then assumes random nonpositivity (Ch 12, Fine Point 12.2, p. 169, where the models are those for IP weights).
- **Meaning of the simulated covariates.** *What If* notes that the formula can also be understood as a simulation of both the counterfactual outcome and the counterfactual covariate history under a strategy, given sequential exchangeability for the outcome and the covariates jointly (Ch 21, §21.1, pp. 278-279). That is more than the identifying condition listed on the chapter page, which is written for the counterfactual outcome $`Y^{\bar a}`$ (Ch 21, § Identification of the chapter page, p. 277).
- **Computation.** Applications can be computationally expensive, especially with a large number of bootstrap samples (McGrath et al. 2020 source page, § Limitations).
- **Hazard ratios from the output.** For survival outcomes the package can report hazard ratios, but its authors generally discourage reporting them as causal effect measures, because even counterfactual contrasts of them generally lack a causal interpretation (McGrath et al. 2020 source page, § Methods and § Quotes).

## Paradigm note

`paradigm: Robins`. *What If* names the method as first described in 1986 and credits Robins (1986) (Ch 13, p. 181, and § TL;DR of the chapter page), and for time-varying treatments Robins (1986, 1987) (Ch 21, p. 278, side margin). The chapter pages for Ch 12, Ch 13, Ch 14, Ch 17, Ch 19 and Ch 21 and both papers cited here carry the same value; the Ch 2, Ch 3 and Ch 20 pages are `hybrid`. Robins's papers have no source page in the vault and are named here as the cited pages name them.

`estimand` is omitted. Under the identifying assumptions the formula gives a counterfactual mean or risk under whatever strategy is specified; which contrast of such means is the estimand depends on the question, as does whether it refers to "the entire population or a subset of it" (Ch 13, §13.4, p. 181).

## Connections

- [src-hernan-2020-what-if-ch2-randomized-experiments](../sources/src-hernan-2020-what-if-ch2-randomized-experiments.md) (grounds): the standardized mean as an identifying formula; its equality with IP weighting.
- [src-hernan-2020-what-if-ch3-observational-studies](../sources/src-hernan-2020-what-if-ch3-observational-studies.md) (grounds): the standardized mean is undefined where positivity fails.
- [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](../sources/src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md): structural and random violations of positivity; selection bias in the NHEFS example.
- [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](../sources/src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md) (grounds): the names, the four-step procedure, the NHEFS estimate, the doubly robust plug-in estimator.
- [src-hernan-2020-what-if-ch14-g-estimation-of-structural-nested-models](../sources/src-hernan-2020-what-if-ch14-g-estimation-of-structural-nested-models.md): g-estimation, the method that the name g-computation is confused with.
- [src-hernan-2020-what-if-ch17-causal-survival-analysis](../sources/src-hernan-2020-what-if-ch17-causal-survival-analysis.md) (grounds): standardized survival curves.
- [src-hernan-2020-what-if-ch19-time-varying-treatments](../sources/src-hernan-2020-what-if-ch19-time-varying-treatments.md): static and dynamic strategies, and when only the static ones are identified.
- [src-hernan-2020-what-if-ch20-treatment-confounder-feedback](../sources/src-hernan-2020-what-if-ch20-treatment-confounder-feedback.md): the two forms of treatment-confounder feedback.
- [src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments](../sources/src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments.md) (grounds): the formula for time-varying treatments, censoring, the g-null paradox.
- [src-mcgrath-2020-gformula-r-package-parametric-g-formula](../sources/src-mcgrath-2020-gformula-r-package-parametric-g-formula.md) (grounds): the simulation algorithm, software.
- [src-young-2014-natural-value-of-treatment-interventions](../sources/src-young-2014-natural-value-of-treatment-interventions.md) (grounds): the extended g-formula.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes), [positivity](../assumptions/positivity.md) (assumes), [consistency](../assumptions/consistency.md) (assumes): the identifying conditions.
- [g-methods](g-methods.md): the family to which the method belongs.
- [ip-weighting](ip-weighting.md): the other common estimator of the same formula, which models the treatment.
- [g-estimation](g-estimation.md): the third g-method, which models a causal contrast.
- [doubly-robust-estimation](doubly-robust-estimation.md), [tmle](tmle.md): estimators that combine the outcome model with a model for treatment.
- [marginal-structural-models](marginal-structural-models.md): models for the same counterfactual means, estimated by weighting.
- [model-misspecification](../pitfalls/model-misspecification.md): what a wrong model does and how it shows.
- [ipw-vs-g-formula-vs-g-estimation](../comparisons/ipw-vs-g-formula-vs-g-estimation.md): which of the three to use when.
- [treatment-confounder-feedback](../concepts/treatment-confounder-feedback.md): the setting in which traditional methods cannot correctly adjust for a time-varying confounder and a g-method, such as the time-varying formula, is needed.
- [censoring](../concepts/censoring.md): censoring as part of the strategy.
- [per-protocol](../estimands/per-protocol.md): effects of adhering to a sustained strategy.

## Common confusions

Per vault `CLAUDE.md` § Disambiguation Dictionary:

- **g-formula vs g-computation vs g-estimation** (no Dictionary row). The first two name the same method, which *What If* prefers to call the g-formula; g-estimation is a different g-method, which estimates the parameters of a structural nested model (Ch 13, p. 181, side margin; Ch 14, p. 187; [g-estimation](g-estimation.md)).
- **Estimand vs Estimator vs Estimate (row 12).** The counterfactual contrast is the estimand, the g-formula the function of the observed data that identifies each mean in it, the parametric g-formula an estimator, and 3.5 kg an estimate.
- **Identification vs Estimation (row 13).** Whether the formula equals the counterfactual mean depends on exchangeability, positivity and consistency, not on the estimator; the g-null paradox and model misspecification are problems of estimation (Young et al. 2014 source page, § Common confusions and § Limitations).
- **Conditional vs Marginal effect measure (row 11).** The outcome model is conditional on $`L`$; averaging its predictions over the individuals gives a marginal mean, and averaging the survival worked out from them a marginal survival (Ch 17, § Common confusions of the chapter page, for survival; McGrath et al. 2020 source page, § Common confusions).
- **ATE vs ATT (row 2).** The NHEFS example targets the ATE, the contrast of everybody quitting with nobody quitting in the full study population (Ch 13, § Common confusions of the chapter page). The ATT, which is restricted to the treated, is a different estimand (Dictionary row 2); for a treatment at one time, standardization can estimate it too, with $`\Pr[L=l]`$ replaced by $`\Pr[L=l \mid A=1]`$ (Ch 13, p. 176, side margin).
- **Consistency of the outcome vs Consistency of an estimator (row 48).** The third identifying condition links the observed outcome to the counterfactual one. That the doubly robust estimator is consistent (§ Estimation) is a statement about an estimator, and a different matter.
- **SUTVA vs Consistency and no interference (row 34).** The third identifying condition is consistency. It is a weaker assumption than SUTVA, which also contains no interference: the counterfactual outcome of one individual does not depend on the treatment values of other individuals. The list in § Identifying assumptions states consistency, not SUTVA, and so says nothing about spillover between individuals (Dictionary row 34; [consistency](../assumptions/consistency.md)).
- **Cloning for assignment vs Copying for prediction (row 49).** The second and third blocks of the four-step procedure are copies used only to predict the outcome. They are not clones that are assigned to strategies, followed and censored, as in [clone-censor-weight](clone-censor-weight.md).
- **Static vs Threshold intervention (row 41).** Setting exercise to 30 minutes every day is static; raising it to 30 minutes on days when it would fall short depends on the natural value of treatment, and calls for the extended g-formula and its generally stronger condition (Young et al. 2014 source page, § Methods and § Identification).
- **Static vs Dynamic strategy (row 42).** A strategy that depends on the covariate history is dynamic, whether or not it is sustained. The general form shown above is for a fixed treatment history; the more general expression, which includes the density with which the strategy assigns treatment, covers rules that depend on the history (Ch 21, §21.1, p. 281), with a causal interpretation provided that exchangeability holds for the dynamic strategy (§ Identifying assumptions).
- **ITT vs Per-protocol (row 4).** Applied to sustained strategies such as always or never treating, the formula targets the effects of these strategies, which the source page reads as a per-protocol-type effect, not an intention-to-treat effect (McGrath et al. 2020 source page, § Common confusions).
- **Per-protocol effect vs Effect of the treatment strategy itself (row 45).** A sustained treatment strategy is a hypothetical intervention on a time-varying treatment (McGrath et al. 2020 source page, § Background). Per the row, the per-protocol effect in a randomized trial is a contrast under joint intervention on assignment and treatment, whereas the effect of the treatment strategy intervenes on treatment only. The two are guaranteed to be equal when assignment affects the outcome only through treatment; without that guarantee they are generally distinct, even though their values may coincide in a particular population (Dictionary row 45).
- **Time-varying confounding vs Treatment-confounder feedback (row 40).** Feedback, an additional structure without which time-varying confounding can exist (Ch 20, §20.1, p. 267; Dictionary row 40) and in which earlier treatment affects the later confounder or shares an unmeasured cause with it (Ch 20, §20.1, p. 269, and §20.3, p. 272), is the case in which traditional adjustment cannot be relied on to be unbiased; the book's solution is a g-method, for example the time-varying formula (Ch 21, p. 277).
- **Confounding vs Selection bias (row 7).** Per the row, confounding arises from a shared cause of exposure and outcome, and selection bias from conditioning on a shared effect, induced by sample selection, censoring or analytic restrictions. Unmeasured confounding or selection bias breaks exchangeability (Ch 13, § Limitations of the chapter page); with censoring, the condition given $`L`$ is joint for treatment and censoring (Ch 13, § Identification of the chapter page).
- **Informative vs Non-informative censoring (row 16).** Per the row, censoring biases the effect estimate only when it is informative, that is, when it is a common effect of treatment (or its causes) and the outcome (or its causes); if it is independent of the outcome given the measured $`A`$ and $`L`$, adjusting for $`L`$ removes any bias. A common administrative censoring time, as in the NHEFS survival example, needs no separate adjustment (Ch 17, § Identification of the chapter page).
- **Censoring vs Competing event (row 15).** Whether a competing event is treated as censoring decides which effect the simulation estimates (§ Estimation). Per the row, the two differ in whether a well-defined intervention that removes the event exists. Treating a competing event as censoring targets a hypothetical population in which the event is removed, by an intervention that is often not well defined; where it is not, consistency is violated.
- **Conditional exchangeability vs No unmeasured confounding (row 1).** Two names for the first identifying assumption; Young et al. use both (Young et al. 2014 source page, § Common confusions).

## Personal Notes
