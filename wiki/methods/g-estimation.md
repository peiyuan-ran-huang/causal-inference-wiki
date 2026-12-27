---
title: "g-estimation of structural nested models"
type: method
tags: [g-estimation, g-methods, structural-nested-models, SNMM, structural-mean-models, SNCFTM, AFT, semiparametric, doubly-robust, sensitivity-analysis, IV, MR, time-varying-treatment, observational]
created: 2026-12-22
last_updated: 2026-12-24
status: draft
sources: [hernan2020causalinferencewhat, shi2021instrumentalvariableestimation, shi2021mendelianrandomizationrepeated]
paradigm: Robins
drafted_by: claude(claude-opus-5-6)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

# g-estimation of structural nested models

## TL;DR

**g-estimation** estimates the parameters of a **structural nested model**, a model for a causal contrast within levels of the measured covariates (Hernán & Robins 2020, Ch 14, p. 187 and §14.3). It uses conditional exchangeability in a particular form: within levels of $`L`$, the counterfactual outcome under no treatment does not predict treatment. For each candidate value of the causal parameter one computes a candidate for the untreated outcome, adds it to a model for treatment, and takes as the estimate the value for which its coefficient is zero (Ch 14, §14.2 and §14.5). The assumption is used, not tested: "G-estimation does not test whether conditional exchangeability holds; it assumes that conditional exchangeability holds" (Ch 14, p. 194, side margin). In the NHEFS example of *What If* the g-estimate of the average causal effect of smoking cessation on weight gain was 3.4 kg (95% CI 2.5, 4.5) (Ch 14, §14.5, pp. 194-195). For time-varying treatments there is one model equation per time point (Ch 21, §21.4), and with an instrumental variable g-estimation can be used without assuming that all confounders are measured, provided that the instrumental conditions and a modelling assumption such as homogeneity hold: for structural mean models (Ch 16, Technical Points 16.3 and 16.6; Shi et al. 2021, repeated measures) and, if the event is also rare, for cumulative failure time models (Shi et al. 2021, SNCFTM). For a time-varying exposure the instrumental conditions and homogeneity may still be insufficient; additional unverifiable conditions are generally needed (Shi et al. 2021, repeated measures, p. 85). According to *What If*, structural nested models have rarely been used in practice (Ch 17, p. 240). When to prefer g-estimation to the other two g-methods is the subject of [ipw-vs-g-formula-vs-g-estimation](../comparisons/ipw-vs-g-formula-vs-g-estimation.md); what the three share is on [g-methods](g-methods.md).

Chapter, section and page numbers without another name refer to Hernán & Robins 2020, *What If*, as recorded on the vault's chapter pages.

## The idea: exchangeability as a statement about treatment

For a dichotomous treatment, conditional exchangeability $`Y^a \perp\!\!\!\perp A \mid L`$ implies

```math
\Pr[A=1 \mid Y^{a=0}, L] = \Pr[A=1 \mid L]
```

(Ch 14, §14.2, p. 188). In the logistic model $`\text{logit}\Pr[A=1 \mid Y^{a=0}, L] = \alpha_0 + \alpha_1 Y^{a=0} + \alpha_2 L`$, the coefficient $`\alpha_1`$ is therefore zero if the model is correctly specified (Ch 14, §14.2, pp. 188-189). The model cannot be fitted as it stands, because $`Y^{a=0}`$ is not observed for the treated. A structural model closes the gap: it says how to get from the observed outcome to $`Y^{a=0}`$, up to an unknown parameter, and the search is for the parameter value that makes $`\alpha_1`$ zero.

## Structural nested models

### The structural nested mean model

For a dichotomous treatment given at one time the model is

```math
E[Y^a - Y^{a=0} \mid A=a, L] = \beta_1 a + \beta_2 a L
```

(Ch 14, §14.3, p. 189). For a continuous treatment the model needs to specify the dose-response function for the effect of treatment on the mean outcome (Ch 14, §14.3, p. 191). Three properties matter:

- **It models a contrast within levels of $`L`$.** $`\beta_2`$ expresses effect modification by $`L`$. Without effect modification the model reduces to $`\beta_1 a`$ (Ch 14, §14.3).
- **It is semiparametric.** The intercept and the main effect of $`L`$ are left unspecified, since they cancel in the difference. As a result, structural nested models "make fewer assumptions and can be more robust to model misspecification than the parametric g-formula" (Ch 14, §14.3, p. 189).
- **A product term left out is an assumption.** If the effect varies with a component of $`L`$ and the model has no term for it, the model is misspecified and the estimate will generally be biased (Ch 14, §14.6, p. 196).

*What If* credits Robins (1994) with the first description of the class (Ch 14, p. 189, side margin).

### Time-varying treatments: blip functions

The models are called *nested* because of the time-varying case. There is one equation per time point; the equation for time $`k`$ gives the effect of a last *blip* of treatment at $`k`$, followed by no treatment, as the size $`a_k`$ of the blip times a function $`\gamma_k(\bar a_{k-1}, \bar l_k, \beta)`$ of past treatment and covariates (Ch 21, §21.4, pp. 289-295). In the book's example with two time points, the first equation models the effect of $`a_0`$ when later treatment is set to zero, and the second the effect of $`a_1`$ within levels of $`A_0`$ and $`L_1`$. The simplest unsaturated model takes the blip to be the same at all times and for all histories (Ch 21, §21.4, pp. 294-295).

**Relation to marginal structural models.** A structural nested mean model is a semiparametric marginal structural mean model if and only if its blip function does not depend on the covariate history, that is, if past covariates do not modify the effect. A marginal structural model is agnostic about effect modification by time-varying covariates. If the restriction holds, g-estimation can be more efficient; if it does not, g-estimation under it is biased while IP weighting of a correct marginal structural model is not (Ch 21, Technical Point 21.7, p. 294, and § Limitations of the chapter page). For a treatment at one time, a marginal structural mean model conditional on all of $`L`$, with intercept and main effects left unspecified, is, under conditional exchangeability, the structural nested mean model above (Ch 14, Fine Point 14.1, p. 190).

### Survival outcomes

For a time to event, survivals or hazards cannot be estimated from a structural nested model itself (Ch 17, §17.6, p. 237). *What If* names three classes, each a model for a ratio (Ch 17, §17.6 and Technical Point 17.2, pp. 237-238):

| Class | What is modelled | Restriction or difficulty |
|---|---|---|
| Cumulative failure time (CFT) | Ratio of counterfactual risks | Needs a rare-failure assumption; in contrast to accelerated failure time models, needs no artificial censoring (Shi et al. 2021, SNCFTM source page, § Background) |
| Cumulative survival time (CST) | Ratio of counterfactual survival probabilities | Best used when survival is rare |
| Accelerated failure time (AFT) | Ratio of counterfactual survival times, $`T^a / T^{a=0} = \exp(-\psi_1 a)`$ if the effect is the same for every individual | Avoids both restrictions, but needs search algorithms that are not guaranteed to find a unique solution, a problem that is worse with two or more parameters (p. 240) |

Cumulative risks can still be reached by a further step. For a cumulative failure time model, Shi et al. compute them under static strategies from the estimated parameter ("blipping down" and "blipping up"); the step to a strategy of always treating assumes that time-varying covariates do not modify the effect on the multiplicative scale (Shi et al. 2021, SNCFTM source page, § Methods).

For a survival analysis with a competing event, such as death preventing stroke, *What If* finds none of the strategies it describes satisfactory: if the competing event is treated as censoring, the estimate is hard to interpret and may not correspond to a meaningful estimand, and the censoring may introduce selection bias under the null; if it is not, the estimate is also hard to interpret; and a composite event "fundamentally changes the causal question" (Ch 17, Fine Point 17.1, p. 228). See [censoring-vs-competing-events](../comparisons/censoring-vs-competing-events.md).

### Structural mean models with an instrument

The same kind of model connects instrumental variables to g-estimation (Ch 16, § Methods). In the additive structural mean model $`E[Y^{a=1} - Y^{a=0} \mid A=1, Z] = \beta_0 + \beta_1 Z`$, the parameter $`\beta_0`$ equals the usual instrumental-variable estimand if $`Z`$ does not modify the effect on the additive scale, $`\beta_1 = 0`$ (Ch 16, Technical Point 16.3, p. 215). It is then the effect in the treated; the average effect in the population needs the further assumption that the effect is the same in the treated and the untreated (Ch 16, § Common confusions of the chapter page, p. 215). A multiplicative model combined with the assumption that $`Z`$ does not modify the effect on the ratio scale, in the treated and in the untreated, yields a different instrumental-variable estimand from the usual one; which of the two assumptions holds, if either, cannot be determined even with an infinite sample (Ch 16, Technical Point 16.4, p. 216). The conditions on the instrument are on [instrumental-variable-estimation](instrumental-variable-estimation.md).

With an instrument, the condition that estimation uses is about $`Z`$ and not about $`A`$: the mean of $`Y^{a=0}`$ is the same at both levels of $`Z`$, given pre-instrument covariates $`V`$ (Ch 16, Technical Point 16.6, p. 218). For the additive model with one parameter the estimator has a closed form (Shi et al. 2021, repeated-measures source page, § Methods).

## Estimation

### One parameter, treatment at one time

This is the version for a dichotomous treatment, without an instrument.

1. For a candidate value $`\psi^\dagger`$ compute $`H(\psi^\dagger) = Y - \psi^\dagger A`$ for everybody. By consistency, $`H(\psi_1) = Y^{a=0}`$ at the true value of a model in which the effect is the same for all.
2. Fit $`\text{logit}\Pr[A=1 \mid H(\psi^\dagger), L] = \alpha_0 + \alpha_1 H(\psi^\dagger) + \alpha_2 L`$.
3. Repeat over a grid of candidates. The estimate is the candidate for which $`\hat\alpha_1`$ is zero, on a grid the one for which it is closest to zero (Ch 14, §14.5, pp. 193-194).

The 95% confidence interval is the set of candidates for which the test of $`\alpha_1 = 0`$ has a P-value above 0.05. In the chapter's example a robust variance estimator is used because of the censoring weights, which makes the interval conservative in large samples; in large samples, the bootstrap would give an interval that is not conservative and thus possibly narrower (Ch 14, § Results of the chapter page, pp. 194-195).

**Rank preservation is not needed.** *What If* derives the algorithm under the assumption that treatment shifts the outcome of all individuals with the same $`L`$ by the same amount. It uses this assumption only as a teaching device: for the mean model it is enough that $`H(\beta_1)`$ and $`Y^{a=0}`$ have the same conditional mean given $`L`$ (Ch 14, §14.4 and §14.5, pp. 192-196). The accelerated failure time model of Ch 17 is also written in rank-preserving form, and there too the book warns that "one should not generally use methods for causal inference that rely on it" (Ch 17, § Connections of the chapter page, p. 239). Ch 14 adds to the same warning: "In fact none of the methods we consider in this book require rank preservation." (Ch 14, § Quotes of the chapter page, p. 193).

### More parameters, and the closed form

With effect modification by $`V`$, the treatment model contains both $`H(\beta^\dagger)`$ and $`H(\beta^\dagger)V`$, and the search is for the pair of values that makes both coefficients zero (Ch 14, §14.6, pp. 196-197). For linear mean models no search is necessary, because the estimator has a closed form (Ch 14, §14.6), also with time-varying treatment (Ch 21, Technical Point 21.8, p. 296).

### Time-varying treatments

The treatment model is pooled over time: at each time $`k`$, treatment is regressed on the candidate counterfactual $`H_k(\psi^\dagger)`$, the covariates up to that time and past treatment (Ch 21, §21.4, pp. 292-295). The model parameters are not yet the mean outcome under a strategy. For a dynamic strategy, that mean is obtained afterwards by a Monte Carlo procedure that simulates the covariates (Ch 21, §21.4, p. 296; Technical Point 21.9, p. 297). This step also needs a correct model for the covariates given past treatment and covariates, except under the null (Ch 21, p. 296; Technical Point 21.9, p. 297). The model can also be defined relative to an arbitrary strategy instead of no treatment, and a version for optimal regimes (opt-SNMM) can be used to estimate the optimal treatment strategy under positivity and sequential exchangeability (Robins 2004, as cited in Ch 21, Technical Point 21.13, p. 303).

### Censoring

With censoring, the effect of interest is the one if everybody had remained uncensored (Ch 14, p. 190). g-estimation by itself adjusts for confounding and not for selection bias due to censoring. The chapter therefore first weights the uncensored by the inverse probability of remaining uncensored given $`L`$ and $`A`$ and applies g-estimation in the weighted data; this assumes that the censored and the uncensored are exchangeable given $`L`$. It names an exception: the weights are not necessary for a treatment at one time that affects no variable in $`L`$, with an outcome measured at a single time, if treatment and censoring are jointly exchangeable given $`L`$ (Ch 14, pp. 190-191). With a treatment that varies over time, censoring is modelled as an indicator that varies over time too, and the weight for censoring is a product over the times: at each, the inverse of the probability of remaining uncensored given past treatment and covariates (Ch 21, §21.5, p. 298). See [ip-weighting](ip-weighting.md) and [marginal-structural-models](marginal-structural-models.md) for the weights.

**Administrative censoring in AFT models** is a separate problem. Here the candidate counterfactual is a survival time, $`H(\psi^\dagger) = T\exp(\psi^\dagger A)`$, and a negative $`\psi_1`$ means that treatment lengthens survival (Ch 17, §17.6, pp. 237-239). $`H(\psi^\dagger)`$ cannot be computed for people whose survival time is unknown, and restricting to those whose death was observed introduces selection bias when treatment has an effect on survival time. The solution in *What If* is artificial censoring: an indicator of being included replaces $`H`$ in the estimating equation, at the price of excluding some people whose survival time is known (Ch 17, §17.6 and Technical Point 17.3, pp. 239-240). Shi et al. describe artificial censoring as statistically inefficient, and as making estimation numerically difficult because the estimating equations are not differentiable (Shi et al. 2021, SNCFTM source page, § Background).

### Doubly robust versions

For a treatment at one time, a doubly robust estimating equation is consistent if either the model for $`E[H(\beta) \mid L]`$ is correct, or both the treatment model and the censoring model are correct (Ch 14, Technical Point 14.2, p. 198). For linear models and time-varying treatment, the corresponding estimator is consistent if, at each time, either the model for $`E[H_k(\beta) \mid \bar L_k, \bar A_{k-1}]`$ or the treatment model is correct, which *What If* calls $`2^{K+1}`$ multiply robust, for times $`0`$ to $`K`$ (Ch 21, Technical Point 21.8, p. 296). In every case the structural model itself has to be correct (Ch 14, §14.6, p. 196; Ch 21, § Identification of the chapter page). These are statements about consistency; on confidence intervals of doubly robust estimators when only one model is correct, see [tmle](tmle.md).

## Worked examples

| Example | Model | Estimate |
|---|---|---|
| Quitting smoking and weight gain between the baseline (1971-75) and follow-up (1982) visits, NHEFS, 1566 smokers, weighted for censoring (Ch 12, §12.1, p. 163; Ch 14, §14.1, p. 187; §14.5, pp. 194-195) | One parameter, no effect modification | 3.4 kg (95% CI 2.5, 4.5); 31 candidates between 2.0 and 5.0, then a finer search with its minimum at 3.446 |
| Same data (Ch 14, §14.6, pp. 196-197) | Two parameters, $`\beta_1 a + \beta_2 a V`$, effect modification by baseline smoking intensity $`V`$ (cigarettes per day) | $`\hat\beta_1 = 2.86`$, $`\hat\beta_2 = 0.03`$; the chapter page gives no interval. $`\hat\beta_1`$ is not the average effect in the study population (§ Common confusions, row 11) |
| Quitting smoking and time to death, NHEFS, 1629 individuals who were alive through 1982, followed for up to 120 months (Ch 17, §17.1, pp. 227-228; §17.6, p. 240) | Rank-preserving AFT model, one parameter | $`\hat\psi = -0.047`$ (95% CI -0.223 to 0.333), a survival time ratio of 1.05; read by the chapter as little effect |
| Teaching data of a sequentially randomized experiment, 32,000 individuals, true effect zero (Ch 21, pp. 277 and 282; §21.4 and Fine Point 21.3, pp. 292-293) | Saturated, two time points | All parameters zero; the mean outcome is 60 under every strategy |

For comparison, IP weighting of a marginal structural model gave 3.5 kg (95% CI 2.5, 4.5) in the first example (Ch 14, § Results of the chapter page, p. 193).

The NHEFS estimates may carry selection bias, which the book ignores for simplicity: individuals were selected on an event after the start of treatment, responding to the 1982 survey in the weight-gain example (Ch 12, Fine Point 12.1, p. 164) and being alive through 1982 in the survival example (Ch 17, §17.1, pp. 227-228). Because different individuals quit smoking at different times, quitting is also actually a time-varying treatment, which the book ignores throughout Part II (Ch 12, Fine Point 12.1, p. 164).

## Applications with an instrument

Two papers by Shi et al. use g-estimation in Mendelian randomisation with an exposure that varies over time.

- **Mean outcomes** (Shi et al. 2021, repeated-measures source page; the journal version is dated 2022, the vault's key 2021). The structural mean model is semiparametric and extends to several exposure measurements. That needs at least as many instruments as measured time points. Any period effect requires the three instrumental conditions for the exposure as a whole over the period, and the exclusion restriction among them is plausible only if the period studied very closely matches the critical period (§ Identification; p. 87 of the paper). The controlled direct effect of each time point also requires that all relevant time points of the period are measured, that there is no interaction between the exposure at different time points, and that the association between instrument and exposure varies between time points for at least one instrument. If only some of the relevant time points are measured, some period effects are still identified, which can include a controlled direct effect, provided that the association at each unmeasured time point is the same as at a measured one (§ Methods and § Identification). With one measurement, the effect of shifting the whole exposure trajectory over a period by one unit needs an association between instrument and exposure that is constant on the additive scale over the period, a requirement that is relaxed as more measurements are added; the additive structural mean model itself also assumes that the instrument does not modify the effect on the additive scale within levels of exposure (§ Identification and § Methods). If all relevant time points are measured, with enough instruments, the paper's Table 1 asks for no additional assumption for the effect of shifting the trajectory, whereas its text assumes for the overall period effect, as for the controlled direct effects, that there is no interaction between the exposure at different time points (§ Identification; p. 87 of the paper). In the paper's simulations with all relevant time points measured, the estimates were unbiased except when there was such an interaction (§ Limitations; p. 87 of the paper). The paper notes that for long periods a constant association is known not to hold for variants of body mass index, LDL cholesterol and blood pressure. Reading an estimate as the effect of exposure at a single age needs an exclusion restriction that is biologically implausible in most Mendelian randomisation settings (§ Identification and § Limitations). In the Framingham Heart Study, with two examinations 6 years apart, the time under follow-up as the period, and samples of 2,938 (alcohol) and 2,920 (lipids), the choice among four structural mean models had little impact on the estimated period effects of a one-unit shift in exposure (1 drink/day; 10 mg/dL of HDL or LDL cholesterol), multiplicative for C-reactive protein and gamma-glutamyl transferase and additive for the ankle-brachial index (§ Results and § Figures, Figure 3). The exposure levels at the two examinations were highly correlated, and the estimates were imprecise (§ Results). The authors also note that the instrument probably affects exposure outside the follow-up period, that earlier exposure probably affects the outcome directly, and that the association between variants and exposure varied with age in these data; because time was counted from enrolment and not as age, the analysis also assumed that the period effect is the same across ages (§ Limitations). Weighting can address selection bias from loss to follow-up, but generally not the bias from conditioning on survival up to study entry (§ Limitations).
- **Time to event** (Shi et al. 2021, SNCFTM source page). A structural nested cumulative failure time model gives the ratio of two conditional cumulative risks, among people with the same history who are still free of the outcome, under two strategies that differ at one earlier time; marginal risks are computed from it afterwards (§ Methods). With an instrument, the instrumental conditions and homogeneity on the multiplicative scale take the place of sequential exchangeability; the assumption that the event is rare under all treatment values is needed with or without an instrument (§ Background, § Methods and § Identification). In simulations, as the baseline hazard increased, the model overestimated risk differences and ratios relative to the g-formula (§ Results). For alcohol and endometrial cancer in the eligible women of the Nurses' Health Study, aged 45 to 48 at baseline, the estimated risk between ages 45 and 72 was 4.0% under "never drink" and 4.3% under "always ½ drink per day", a risk difference of 0.3 percentage points (95% CI -2.7, 97.8). The model converged in 831 of 1,000 bootstrap samples, and the authors draw no substantive conclusion (§ Results). They also used models with one parameter only, assumed that the second instrumental condition held despite selection into the sample and over follow-up, and assumed exchangeability for the instrument without conditioning on covariates (§ Limitations).

## Sensitivity analysis for unmeasured confounding

Because the estimate rests on $`\alpha_1 = 0`$, it can be recomputed under a value other than zero, such as $`\alpha_1 = 0.1`$, which stands for a given departure from exchangeability; the effect estimate is then plotted against the assumed departure. How to quantify the unmeasured confounding that a given $`\alpha_1`$ represents is a practical problem of this approach (Ch 14, Fine Point 14.2, p. 195).

## Identifying assumptions

Without an instrument, g-estimation rests on the same conditions as the other g-methods, with an exception for positivity named below:

1. **Exchangeability** ([conditional-exchangeability](../assumptions/conditional-exchangeability.md)): conditional on $`L`$ (Ch 14, §14.2), or sequentially at each time given past treatment and covariates (Ch 21, pp. 277 and 280).
2. **Positivity** ([positivity](../assumptions/positivity.md)): listed among the conditions in Ch 21, p. 277. The book adds that positivity for treatment is not required to fit an unsaturated structural nested mean model by g-estimation (Ch 21, p. 292, side margin).
3. **Consistency** ([consistency](../assumptions/consistency.md)): used to replace $`Y^A`$ by the observed $`Y`$ in $`H(\psi^\dagger)`$ (Ch 14, §14.5, p. 193). It also needs well-defined versions of treatment. Ch 13 notes "multiple versions" of both quitting and not quitting smoking in the NHEFS example, so that its analysis estimates an effect under a "somewhat vague hypothetical intervention", which assigns the versions at random with the frequencies they have in the study population (Ch 13, § Identification of the chapter page, p. 182). The caveat applies implicitly to the Ch 14 estimates for quitting smoking, although Ch 14 does not state it (Ch 14, § Identification of the chapter page). See [vague-intervention](../pitfalls/vague-intervention.md).

Estimation also needs a correct structural nested model and, unless a doubly robust version is used, a correct treatment model (Ch 21, § Identification of the chapter page). For a structural nested mean model, $`H(\psi^\dagger)`$ also has to enter the treatment model linearly, not squared or as any other non-linear function (Ch 21, §21.4, p. 295; Ch 14, Technical Point 14.2, p. 198). Where weights for censoring are used, the model for censoring has to be correct too, unless a doubly robust version is used and its model for $`E[H(\beta) \mid L]`$ is correct (Ch 14, Technical Point 14.2, p. 198). As with the book's other methods that adjust for measured variables, all variables needed to adjust for confounding and selection bias have to be identified and correctly measured (Ch 16, § Background of the chapter page, p. 209); Ch 13 asks that treatment and outcome be correctly measured too (§13.5, p. 182).

With an instrument, the assumptions that take the place of the first condition are stated in § Structural mean models with an instrument and § Applications with an instrument.

## Limitations and cautions

- **Two models can be wrong.** The treatment model is of the kind used for the denominator of IP weights (Ch 14, p. 194), and the structural model has its own misspecification (§ Structural nested models; [model-misspecification](../pitfalls/model-misspecification.md)). The doubly robust versions relax the requirement on the treatment model (Ch 14, § Limitations of the chapter page). The g-null paradox of the parametric g-formula does not affect g-estimation of structural nested mean models: under the sharp null of no effect on anybody they are correctly specified whatever functional form is chosen for treatment (Ch 21, Technical Point 21.3, p. 286).
- **The instrumental route has its own demands.** Of the three instrumental conditions only the association between instrument and treatment can be verified; homogeneity conditions are often implausible; and relatively minor violations of the conditions may result in large biases, so that an instrumental estimate may sometimes be more biased than an unadjusted one (Ch 16, § Limitations of the chapter page, pp. 211, 214-216 and 223). A weak instrument gives wide confidence intervals, amplifies the bias from violations of the other two instrumental conditions, and introduces bias in the standard instrumental-variable estimator in finite samples even when the instrument is valid (Ch 16, § Limitations of the chapter page and §16.5, pp. 220-221). The more proposed instruments are used together, the more likely it is that some of them violate an instrumental condition (Ch 16, § Limitations of the chapter page, p. 222). The book holds that standard instrumental-variable estimation is better reserved for settings with, among other features, a truly dichotomous and time-fixed treatment, and that instrumental-variable estimation is generally used for causal questions about point interventions (Ch 16, § Limitations of the chapter page, p. 223). See [instrumental-variable-estimation](instrumental-variable-estimation.md).
- **Little used, for two reasons.** Ch 17 names a practical obstacle, the lack of user-friendly software, and for survival analysis a more serious one, the search algorithms of structural AFT models, which may not find a unique solution. The few published applications therefore tend to use simple AFT models in which the effect does not vary across covariates. The chapter calls this unfortunate, because subject-matter knowledge is easier to translate into the parameters of AFT models than into those of structural hazards models (Ch 17, p. 240).
- **Software.** The cited pages name no general package for g-estimation. *What If* gives code for its Ch 14 examples (Programs 14.1 to 14.3), for a structural mean model with an instrument (Program 16.3; Ch 16, p. 214, margin) and for the structural AFT model (Program 17.5; Ch 17, p. 240, margin), and Shi et al. give R code for cumulative failure time models (Shi et al. 2021, SNCFTM source page, § Connections).
- **Dichotomous outcomes.** Structural nested logistic models are non-collapsible and do not generalize easily to time-varying treatments. A multiplicative structural nested mean model can also be fitted by g-estimation; originally it could be used for a binary outcome only if the outcome was rare in all strata of $`L`$, a restriction that Richardson, Robins and Wang (2017, as cited there) overcame (Ch 14, Technical Point 14.1, p. 191).
- **Rare outcomes for cumulative failure time models.** Nothing in the model keeps the implied risks between 0 and 1, so Shi et al. hold that it should be used only with rare outcomes (Shi et al. 2021, SNCFTM source page, § Identification and § Limitations).

## Paradigm note

`paradigm: Robins`. *What If* credits Robins (1994) with the class of structural nested models (Ch 14, p. 189, side margin), and it credits Rosenbaum (1987) with a version of the g-estimation procedure for treatments that do not vary over time (Ch 14, p. 194). The chapter pages for Ch 13, Ch 14, Ch 17 and Ch 21 and both Shi et al. pages carry the same value; the Ch 16 and Ch 20 pages are `hybrid`. The papers by Robins and by Rosenbaum have no source page in the vault and are named here as the chapters name them.

`estimand` is omitted. The method estimates a contrast within levels of the covariates or, with an instrument that does not modify the effect, in the treated; it equals a population average effect only under further conditions, or after averaging over the covariates (Ch 14, §14.6, pp. 196-197; Ch 16, Technical Point 16.3, p. 215).

## Connections

- [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](../sources/src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md): the warning about the names g-computation and g-estimation.
- [src-hernan-2020-what-if-ch14-g-estimation-of-structural-nested-models](../sources/src-hernan-2020-what-if-ch14-g-estimation-of-structural-nested-models.md) (grounds): the idea, the mean model, the algorithm, the NHEFS estimate, the sensitivity analysis.
- [src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments](../sources/src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments.md) (grounds): blip functions, the closed form, the multiply robust version, the relation to marginal structural models.
- [src-hernan-2020-what-if-ch17-causal-survival-analysis](../sources/src-hernan-2020-what-if-ch17-causal-survival-analysis.md) (grounds): models for survival, artificial censoring, obstacles to use.
- [src-hernan-2020-what-if-ch16-instrumental-variable-estimation](../sources/src-hernan-2020-what-if-ch16-instrumental-variable-estimation.md) (grounds): structural mean models with an instrument.
- [src-hernan-2020-what-if-ch20-treatment-confounder-feedback](../sources/src-hernan-2020-what-if-ch20-treatment-confounder-feedback.md): the two forms of treatment-confounder feedback.
- [src-shi-2021-mr-repeated-measures-smm](../sources/src-shi-2021-mr-repeated-measures-smm.md) (grounds), [src-shi-2021-iv-time-to-event-sncftm](../sources/src-shi-2021-iv-time-to-event-sncftm.md) (grounds): applications in Mendelian randomisation.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes), [positivity](../assumptions/positivity.md) (assumes), [consistency](../assumptions/consistency.md) (assumes): the identifying conditions without an instrument.
- [g-methods](g-methods.md): the family to which the method belongs.
- [g-formula](g-formula.md), [ip-weighting](ip-weighting.md): the other two g-methods.
- [marginal-structural-models](marginal-structural-models.md), [doubly-robust-estimation](doubly-robust-estimation.md), [propensity-score](propensity-score.md): the models for marginal means; two models in one estimator; the treatment model.
- [ipw-vs-g-formula-vs-g-estimation](../comparisons/ipw-vs-g-formula-vs-g-estimation.md): which of the three to use when.
- [instrumental-variable-estimation](instrumental-variable-estimation.md): the instrumental conditions and other estimators.
- [treatment-confounder-feedback](../concepts/treatment-confounder-feedback.md): the setting for which the time-varying form is needed.
- [censoring](../concepts/censoring.md): censoring and the weights for it.

## Common confusions

Per vault `CLAUDE.md` § Disambiguation Dictionary:

- **g-estimation vs g-formula vs g-computation** (no Dictionary row). g-computation is another name for the g-formula, whose plug-in estimator models the outcome and standardizes; g-estimation models a contrast and uses a treatment model (Ch 13, p. 181, side margin; Ch 14, § Common confusions of the chapter page; [g-formula](g-formula.md)).
- **Conditional vs Marginal effect measure (row 11).** The parameters of a structural nested mean model describe effects within levels of $`L`$; a marginal structural model that does not condition on covariates describes the population. In a model with one product term $`\beta_{2j}aL_j`$ for each covariate, the average effect is obtained by averaging over the $`n`$ individuals, $`\beta_1 + \frac{1}{n}\sum_i\sum_j \beta_{2j}L_{ij}`$ (Ch 14, §14.6, p. 197).
- **ATE vs ATT (row 2).** With an instrument that does not modify the effect on the additive scale, the parameter of the additive structural mean model is the effect in the treated; it equals the average effect in the population only if the effect is the same in the treated and the untreated (Ch 16, Technical Point 16.3 and § Common confusions of the chapter page, p. 215).
- **Confounding vs Selection bias (row 7).** g-estimation adjusts for the first; selection bias due to censoring needs weights as well, apart from the exception named in § Censoring (Ch 14, pp. 190-191).
- **Static vs Dynamic strategy (row 42).** After g-estimation of a structural nested mean model, the mean under a dynamic strategy needs a further Monte Carlo step; the mean under a static strategy needs it only if the blip function depends on past covariates (Ch 21, §21.4, p. 296; Technical Point 21.9, p. 297). The cumulative failure time analysis of Shi et al. compares static strategies only, although the per-protocol effect of the authors' target trial involves a dynamic one, in which the half drink per day applies unless an absolute contraindication arises (Shi et al. 2021, SNCFTM source page, § Limitations).
- **Exclusion restriction vs No horizontal pleiotropy (row 3).** The exclusion restriction is the condition for any instrument, that it affects the outcome only through the treatment; no horizontal pleiotropy is its form for a genetic variant (Ch 16, § Common confusions of the chapter page). With an exposure that varies over time and is measured once, the condition is unlikely to hold for that single measurement, because the variant probably also acts through the exposure at other times (Shi et al. 2021, repeated-measures source page, § Methods).
- **NDE vs CDE (row 6).** The effects of single exposure times in the multiple-measurement structural mean model of the repeated-measures paper are controlled direct effects under the conditions given in § Applications with an instrument: exposure at the other times is held at set values, not at the values it would naturally take (Shi et al. 2021, repeated-measures source page, § Common confusions).
- **Artificial censoring (row 43, which excludes this use).** Row 43 is about censoring people when they depart from an assigned strategy. In § Censoring the term has another meaning: people are excluded so that administrative censoring does not break exchangeability in an AFT model (Ch 17, Technical Point 17.3, p. 240).
- **Consistency of the outcome vs Consistency of an estimator (row 48).** The third identifying condition links the observed outcome to the counterfactual one. That a doubly robust estimating equation is consistent (§ Doubly robust versions) is a statement about an estimator, and a different matter.
- **SUTVA (the compound) vs Consistency + no-interference (the components) (row 34).** The third identifying condition is consistency alone. No interference is not part of it: *What If* keeps it as a separate stipulation (Ch 1, as given in Dictionary row 34), and a statement of consistency says nothing about spillover between individuals (Dictionary row 34).
- **Estimand vs Estimator vs Estimate (row 12).** In the one-parameter example $`\beta_1`$ is the estimand, the search for $`\hat\alpha_1 = 0`$ the estimator, and 3.4 kg the estimate (Ch 14, § Common confusions of the chapter page).
- **Identification vs Estimation (row 13).** The effect is identified by the assumptions; g-estimation estimates it (Shi et al. 2021, SNCFTM source page, § Common confusions).
- **Conditional exchangeability vs No unmeasured confounding (row 1).** Two names for the first assumption. g-estimation restates it as a model for treatment; it is the same assumption that the other g-methods make (Ch 14, § Common confusions of the chapter page).
- **Time-varying confounding vs Treatment-confounder feedback (row 40).** Feedback, an additional structure on top of time-varying confounding (Ch 20, §20.1, p. 267), in which earlier treatment affects the later confounder or shares an unmeasured cause with it (Ch 20, §20.1, p. 269, and §20.3, p. 272), is the case in which traditional adjustment cannot be relied on to be unbiased and g-methods are the solution that the book offers (Ch 21, p. 277).

## Personal Notes
