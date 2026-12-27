---
title: "What If — Chapter 15: Outcome regression and propensity scores"
type: source
tags: [textbook-chapter, hernan-robins, what-if, causal-inference, outcome-regression, propensity-score, matching, stratification, standardization, ATE, ATT, confounding, IPW]
created: 2026-06-01
last_updated: 2026-12-24
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-09
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-6)
cross_model_verified_on: 2026-12-24
sources: [hernan2020causalinferencewhat]
citation_key: hernan2020causalinferencewhat
study_design: textbook-chapter
paradigm: hybrid
estimand: ATE
url: https://miguelhernan.org/whatifbook
chapter_pages: "199-208"
chapter_pdf_pages: "1-10"
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-24 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://miguelhernan.org/whatifbook)

# What If — Chapter 15: Outcome regression and propensity scores

## TL;DR

Chapter 15 introduces **outcome regression** and **propensity score methods** (stratification, standardization, and matching) as the most commonly used parametric approaches for causal inference with time-fixed treatments, applied again to the NHEFS smoking-cessation/weight-gain example. Unlike the g-methods of Chapters 12-14, these methods "do not work in general": they "work fine in simpler settings", but "are not designed to handle the complexities associated with causal inference with time-varying treatments" (p. 199). Outcome regression estimates the parameters of the structural model `E[Y^{a,c=0} | L] = beta_0 + beta_1 a + beta_2 aL + beta_3 L` by ordinary least squares, yielding `beta_hat_1 = 2.6` and `beta_hat_2 = 0.05` (with only one product term, between `A` and smoking intensity; p. 200), and **3.5 kg (95% CI: 2.6, 4.3)** without product terms (p. 201). The **propensity score** `pi(L) = Pr[A=1|L]` balances the covariates between the treated and the untreated of the super-population: `A _||_ L | pi(L)` (p. 201). Rosenbaum and Rubin (1983) derived that if `L` is sufficient to adjust for confounding and selection bias, then `pi(L)` is sufficient too (p. 202, margin). Propensity stratification (an outcome regression with indicators for the deciles and no product terms) gave **3.5 kg (95% CI: 2.6, 4.4)**; propensity-score outcome regression (continuous) gave **3.6 (95% CI: 2.7, 4.5)**; propensity standardization gave **3.6 (95% CI: 2.7, 4.6)** (p. 203). The chapter closes (Section 15.5) by contrasting **propensity models** (nuisance parameters for `Pr[A|L]`), **structural models** (causal parameters for counterfactual contrasts), and **predictive models** (association-only, no causal target), warning that predictive variable-selection procedures applied to causal models may inflate variance or amplify bias (p. 205-207).

## Background

Part II of *What If* repeatedly estimates the average causal effect of smoking cessation (`A`) on weight gain (`Y`) using NHEFS data on cigarette smokers aged 25-74: **1629** individuals in the study population, of whom **1566** had their weight measured at follow-up and are therefore uncensored (`C=0`) (Chapter 13, p. 175; [Chapter 12](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md), p. 172-173), with conditional exchangeability assumed given `L` (sex, age, race, education, intensity and duration of smoking, physical activity in daily life, recreational exercise, weight). Chapters 12 (Section 12.1) and 14 introduce the data as the 1566. Chapters 12-14 presented the three **g-methods**: IP weighting, standardization / the parametric g-formula, and g-estimation of structural nested models. Chapter 15 turns to "the most commonly used parametric methods for causal inference" (p. 199): outcome regression and propensity score analyses.

The authors acknowledge the unusual ordering: "Presenting the most commonly used methods after the least commonly used ones seems an odd choice on our part. Why didn't we start with the simpler and widely used methods based on outcome regression and propensity scores? Because these methods do not work in general" (p. 199). These simpler methods "work fine in simpler settings, but these methods are not designed to handle the complexities associated with causal inference with time-varying treatments" (p. 199). In Part III the book will return to g-methods for time-varying treatments but "will say less about conventional outcome regression and propensity score methods" (p. 199). The chapter is thus "devoted to causal methods that are commonly used but have limited applicability for complex longitudinal data" (p. 199).

## Methods

The chapter covers four methods in five sections, all applied to the NHEFS smoking-cessation example under the same identifying conditions as Chapters 12-14.

**(1) Outcome regression (Section 15.1, p. 199-201).** The starting point is the structural model

```math
\mathrm{E}[Y^{a,c=0} \mid L] = \beta_0 + \beta_1 a + \beta_2 aL + \beta_3 L
```

where `beta_1` and `beta_2` are the causal parameters of interest and `beta_0`, `beta_3` are **nuisance parameters** (Fine Point 15.1, p. 200). The textbook notes that `beta_3` "may not have an interpretation as the causal effect of `L` (there may be confounding for `L`)" and "simply quantifies how the mean of the counterfactual `Y^{a=0,c=0}` varies as a function of `L`" (p. 199). Under conditional exchangeability, positivity, and well-defined interventions, the counterfactual conditional means equal observed conditional means: `E[Y^{a=1,c=0} | L=l] = E[Y | A=1, C=0, L=l]`, so the structural model's parameters can be estimated by fitting the **outcome regression model** `E[Y | A, C=0, L] = alpha_0 + alpha_1 A + alpha_2 AL + alpha_3 L` via ordinary least squares (p. 200). "Like stratification in Chapter 3, outcome regression adjusts for confounding by estimating the causal effect of treatment in each stratum of `L`" (p. 200; the number is the book's, but stratification as a form of adjustment is Section 4.4, in Chapter 4).

The chapter notes that outcome regression was already introduced in Chapter 13 as an intermediate step toward standardization; here it is "the end of the procedure. Rather than standardizing the estimates of the conditional means to estimate a marginal mean, we just compare the conditional mean estimates" (p. 200).

In Chapter 12 this model was called a **faux marginal structural model** because "it has the form of a marginal structural model but IP weighting is not required to estimate its parameters. The stabilized IP weights `SW^A(L)` are all equal to 1 because the model is conditional on the entire vector `L` rather than on a subset `V` of `L`" (p. 199, margin).

**Fine Point 15.1** (p. 200) compares the nuisance-parameter structure of outcome regression vs g-estimation: in outcome regression the nuisance parameters are `beta_0` and `beta_3` (the dependence of the mean of `Y^{a=0,c=0}` on `L`), and consistency in general requires correct specification of this relationship; in g-estimation the nuisance parameters are the treatment-model parameters (the `L`-`A` association). "For fixed treatments that do not vary over time, deciding what method to use boils down to deciding which nuisance parameters—those in the outcome model or in the treatment model—we believe can be more accurately estimated. When possible, a better alternative is to use doubly robust methods (see Fine Point 13.2)" (p. 200).

**(2) Propensity scores (Section 15.2, p. 201-202).** The **propensity score** `pi(L) = Pr[A=1 | L]` "measures the propensity of individuals to receive treatment given the information available in the covariates `L`" (p. 201). In an ideal randomized trial in which half of the individuals are assigned to treatment, `pi(L) = 0.5` for all individuals; in observational studies it must be estimated. The propensity score **balances** the covariates: among individuals of the super-population sharing the same `pi(L)`, "the distribution of `L` will be the same in the treated and the untreated, that is, `A _||_ L | pi(L)`" (p. 201). In the study population the true score balances them "only approximately", and an estimated score from a correct model in general better (p. 201, margin). Rosenbaum and Rubin (1983) proved that "exchangeability and positivity based on the variables `L` implies exchangeability and positivity based on a balancing score `b(L)`", and the propensity score `pi(L)` is one (Technical Point 15.1, p. 202). That is, conditional exchangeability `Y^a _||_ A | L` implies `Y^a _||_ A | pi(L)` (p. 202). The propensity score only balances **measured** covariates `L`; "[r]andomization balances both the measured and the unmeasured covariates" (p. 201).

**Technical Point 15.1** (p. 202) defines a **balancing score** as any function `b(L)` such that `A _||_ L | b(L)`, with the propensity score as the simplest example. It also introduces the **prognostic score** `s(L)` such that `Y^{a=0} _||_ L | s(L)`, noting that adjustment methods for prognostic scores "require stronger assumptions and cannot be readily extended to time-varying treatments"; for a discussion of prognostic scores it refers to Hansen (2008) and Abadie et al. (2013).

Figure 15.2 (p. 202) depicts the propensity score as a DAG: `L → pi(L) → A → Y` with a direct arrow `L → Y`, viewing `pi(L)` as "an intermediate node between `L` and `A` with a deterministic arrow from `L` to `pi(L)`. By noting that `pi(L)` blocks all backdoor paths from `A` to `L` we have given a proof of the sufficiency of adjusting for `pi(L)`" (Technical Point 15.1, p. 202).

The chapter notes that propensity score methods other than IP weighting, g-estimation, and related doubly robust estimators "are difficult to generalize to non-dichotomous treatments" (p. 201, margin).

**(3) Propensity stratification and standardization (Section 15.3, p. 202-203).** One can estimate the causal effect by creating strata with "similar, but not identical, values" of `pi(L)`, such as the deciles of the estimated propensity score, or by fitting an outcome regression on the continuous estimated `pi(L)` with or without product terms; standardizing the conditional means over the distribution of `pi(L)` (the same procedure as Chapter 13 but replacing `L` with the estimated `pi(L)`) gives the effect in the entire study population (p. 202-203). The 3.5 kg estimate for the deciles comes from an outcome regression on treatment and 9 indicators for the deciles, without product terms between them, that is, assuming no effect modification by `pi(L)` (p. 203).

The chapter warns that stratification on deciles raises a potential problem: "in general the distribution of the continuous `pi(L)` will differ between the treated and the untreated within some strata", potentially violating within-stratum exchangeability; this does not arise with IP weighting and g-estimation, which use the numerical propensity score rather than a categorical transformation (p. 203). When `pi(L)` is used as a continuous covariate the problem does not arise either; the validity then depends on correct specification of the `pi(L)`-outcome relationship, which the chapter's estimate assumes to be linear and whose misspecification is easy to guard against (`pi(L)` is one-dimensional) by "fitting flexible models cubic splines [sic] rather than a single linear term for the propensity score" (p. 203). If the parametric assumptions are correct and exchangeability and positivity hold, this model "estimates the average causal effects within all levels" of the propensity score, not yet the effect in the entire study population (p. 203).

**(4) Propensity matching (Section 15.4, p. 204-205).** Propensity matching has many forms; one pairs each treated individual with one or more untreated individuals having a close value of `pi(L)` (e.g., within +/- 0.05). The matched population has the `pi(L)` distribution "of the treated, of the untreated, or any other arbitrary distribution" (p. 204, margin). Matching entails a **bias-variance tradeoff**: criteria that are too loose match individuals with relatively different values of `pi(L)`, so that exchangeability will not hold in the matched population; criteria that are too tight and exclude many individuals may widen the confidence intervals (p. 204). Matching "does not distinguish between random and structural nonpositivity" (p. 204). When matching each treated individual to one or more untreated individuals and excluding the unmatched untreated, "one is estimating the effect in the treated" (ATT; p. 204, which refers to Fine Point 15.2). The chapter warns that propensity matching "may yield an effect estimate in a hard-to-describe subset of the study population" (p. 204): "individuals do not come with a propensity score tattooed on their forehead" and the matched population's composition depends on the closeness definition; when positivity concerns arise, "restriction based on real-world variables (e.g., age, number of cigarettes) leads to a more natural characterization of the causal effect" (p. 205).

**(5) Propensity models, structural models, predictive models (Section 15.5, p. 205-207).** The chapter closes by contrasting three model types: **propensity models** (for `Pr[A|L]`; nuisance parameters "without a causal interpretation"), **structural models** (for some component of the counterfactual outcome distribution, causal treatment parameters), and **predictive models** (association-only, variable selection for prediction, no treatment/confounder distinction). The key warning concerns predictive variable-selection procedures (forward selection, backward elimination, stepwise, machine learning): "the application of predictive algorithms to causal inference models may result in inflated variances and greater bias" (p. 207). Propensity models "do not need to predict treatment very well. They just need to include the variables `L` that guarantee exchangeability" (p. 207). Including covariates strongly associated with treatment but unnecessary for exchangeability "can result in estimates with very large variances, or even amplify existing bias" (p. 207); the hospital Aceso/Panacea thought experiment illustrates the variances. The "inclusion of colliders as covariates may result in systematic bias", and "the inclusion of instruments (see next chapter) may amplify bias due to unmeasured variables" (p. 207).

This is not a TTE paper, so the 7-component target-trial protocol does not apply; the methodological structure above replaces it.

## Identification

The chapter names three identifying conditions, exchangeability, positivity, and consistency, which its methods share with "all methods for causal inference that we have discussed" (p. 202; it also names the third "well-defined interventions", p. 200):

- **Conditional exchangeability** `Y^a _||_ A | L` (p. 199, margin; p. 200; p. 202). The key result for propensity scores: conditional exchangeability within levels of `L` implies exchangeability within levels of `pi(L)`, i.e., `Y^a _||_ A | pi(L)` (p. 202; Rosenbaum and Rubin 1983). The propensity score only balances measured `L`; unmeasured confounding remains a threat (p. 201).
- **Positivity** within levels of `L` (or equivalently within levels of `pi(L)`, since "positivity within levels of the propensity score `pi(L)` ... holds if and only if positivity within levels of the covariates `L`") (p. 202). Propensity matching raises particular positivity issues: only 2 treated individuals ("0.01% of the study population" [sic]; for a study population of 1629 two individuals are about 0.1%) had estimated `pi(L)` values exceeding any untreated individual (p. 204). The chapter's outcome regression on the estimated `pi(L)` effectively assumed random nonpositivity; most propensity matched analyses would exclude those 2 individuals, and matching does not distinguish between random and structural nonpositivity (p. 204).
- **Consistency / well-defined interventions** (p. 200) -- "well-defined interventions" is also the wording of Chapter 3; together with exchangeability and positivity, the condition equates counterfactual `E[Y^{a,c=0} | L]` and observed `E[Y | A, C=0, L]`.
- **Correct model specification.** This is a condition on the models, which the chapter names beside the identifying conditions (p. 207), and it is method-specific. In general, outcome regression requires correct specification of the outcome model `E[Y | A, C=0, L]` (Fine Point 15.1, p. 200) and propensity-score methods require correct specification of the treatment model `Pr[A=1 | L]` (p. 207). For doubly robust methods it is enough that at least one of the two models is correct (Fine Point 13.2, p. 182).
- **No selection bias / censoring** is handled by fitting the outcome model among the uncensored (`C=0`) and by taking `L` to be sufficient to adjust for selection bias as well as confounding (p. 200). If `L` is sufficient to adjust for confounding and selection bias, then `pi(L)` is sufficient too (p. 202, margin).

## Results

Worked NHEFS example (smoking cessation `A` on weight gain `Y`), with the outcome models fitted among the uncensored (`C=0`):

**Outcome regression (Section 15.1):**

| Model | Parameter | Estimate | 95% CI | Reference |
|---|---|---|---|---|
| With effect modification by smoking intensity | `beta_hat_1` | 2.6 | -- | p. 200 |
| With effect modification by smoking intensity | `beta_hat_2` | 0.05 | -- | p. 200 |
| With effect modification, effect at 5 cig/day | -- | 2.8 kg | (1.5, 4.1) | p. 200 |
| With effect modification, effect at 40 cig/day | -- | 4.4 kg | (2.8, 6.1) | p. 200 |
| Without product terms (no effect modification) | `beta_hat_1` | 3.5 kg | (2.6, 4.3) | p. 201 |

**Propensity score methods (Sections 15.2-15.4):**

- Individual **22941** had the lowest estimated propensity score (**0.053**); individual **24949** the highest (**0.793**) (p. 201).
- Mean estimated propensity score in quitters (`A=1`): **0.312**; in non-quitters (`A=0`): **0.245** (p. 201).
- "[O]nly individual 22005 had an estimated `pi(L)` of 0.6563" (p. 202) [sic: p. 204 gives the same value for individual 1089, see below].

| Method | Effect estimate (kg) | 95% CI | Reference |
|---|---|---|---|
| Propensity stratification (deciles, no product terms) | 3.5 | (2.6, 4.4) | p. 203 |
| Propensity stratification (effect within each decile) | range 0.0 to 6.6 across deciles | wide CIs | p. 203 |
| Outcome regression on continuous `pi(L)` | 3.6 | (2.7, 4.5) | p. 203 |
| Propensity standardization | 3.6 | (2.7, 4.6) | p. 203 |

- Each propensity-score decile contained approximately **162** individuals (p. 203; about a tenth of the 1629 individuals in the study population, censored individuals included).
- Only **2** treated individuals (**0.01%** of the study population [sic: for a study population of 1629 two individuals are about 0.1%]) had estimated `pi(L)` values greater than those of any untreated individual (p. 204).
- Propensity matching example: treated individual **1089** (estimated `pi(L)` of **0.6563**) might be matched with untreated individual **1088** (estimated `pi(L)` of **0.6579**) (p. 204).
- The two treated individuals with estimated `pi(L) > 0.67` "were the only ones in the study who were over age 50 and had smoked for less than 10 years" (p. 205).

**Cross-method consistency:** the Ch 15 effect estimates cluster around 3.5-3.6 kg across methods (outcome regression 3.5 kg, propensity stratification 3.5 kg, propensity-score outcome regression 3.6 kg, propensity standardization 3.6 kg), with overlapping 95% CIs.

## Figures

> The figures of this book are not shown in this public edition, out of respect for the copyright of its authors and publisher. The captions are kept, and the figures can be seen in [the book itself](https://miguelhernan.org/whatifbook).

> **Caption provenance** — The source figures in *What If* carry only a bare label (e.g., "Figure 15.1"), with no descriptive caption. The chapter PDF used here prints neither the book's year (2020, as in the citation key) nor the web address in the frontmatter. Where the italicized text under a figure below goes beyond that label, it is an **editorial description** composed from the diagram and the surrounding body text to aid understanding — not a verbatim source caption. The "Source:" line records where the figure is located in the book.

### Figure 15.1 (page 3)
*Distribution of the estimated propensity score `pi(L)` in non-quitters `A=0` (top, white bars) and quitters `A=1` (bottom, dark bars) in the NHEFS. The x-axis shows the estimated propensity score from 0.05 to 0.8; the y-axis shows the number of subjects. As expected, quitters have on average a greater estimated probability of quitting (mean 0.312) than non-quitters (mean 0.245). The distributions overlap throughout most of the range, with only 2 treated individuals having values greater than any untreated individual. Source: Hernán & Robins (2020), What If, Ch 15, p. 201.* (figure not shown)

### Figure 15.2 (page 4)
*Causal diagram depicting the propensity score `pi(L)` as an intermediate node between the confounders `L` and treatment `A`, with arrows `L → pi(L) → A → Y` and `L → Y`. The arrow from `L` to `pi(L)` is deterministic. That `pi(L)` blocks all backdoor paths from `A` to `L` is the book's proof of the sufficiency of adjusting for `pi(L)` (Technical Point 15.1). Source: Hernán & Robins (2020), What If, Ch 15, p. 202.* (figure not shown)

## Limitations

Stated and structural caveats from the chapter:

1. **Limited applicability to time-varying treatments** (p. 199). The chapter's central caveat: outcome regression and propensity score methods "do not work in general" for time-varying treatments, unlike g-methods. "In Part III we will again discuss g-methods but will say less about conventional outcome regression and propensity score methods" (p. 199). Propensity score methods beyond IP weighting/g-estimation/doubly-robust estimators "are difficult to generalize to non-dichotomous treatments" (p. 201, margin).
2. **Outcome model misspecification** (Fine Point 15.1, p. 200). Outcome regression in general requires correct specification of the `L`-`Y` relationship (nuisance parameters `beta_0` and `beta_3`). If, e.g., a covariate should be modeled with a quadratic term but is given only a linear term, bias results. Structural nested models (Ch 14) are "not subject to misspecification of an outcome regression model because the `L`-`Y` relation is not specified in the structural model" (p. 200).
3. **Propensity model misspecification**. Conversely, propensity-based methods in general require correct specification of `Pr[A=1 | L]` (p. 207); outcome regression is "not subject to misspecification of a treatment model" (p. 200).
4. **Residual confounding within propensity strata** (p. 203). Stratification on deciles or other functions of `pi(L)` does not guarantee exchangeability within strata because "in general the distribution of the continuous `pi(L)` will differ between the treated and the untreated within some strata" (p. 203). Using the continuous propensity score avoids this but introduces functional-form dependence. Estimates that differ between strata need the same caution: "apparent effect modification might be explained by differences in residual confounding across propensity strata" (Fine Point 15.2, p. 206).
5. **Propensity matching may yield hard-to-describe populations** (p. 204-205). Matching excludes individuals without successful matches; "the effect estimate corresponds to a subset of the population that is defined by the values of the estimated propensity score that have successful matches" (p. 205). This population is "not well characterized" because "individuals do not come with a propensity score tattooed on their forehead" (p. 205); transportability assessment is difficult.
6. **Matching does not distinguish random from structural nonpositivity** (p. 204). Most propensity matched analyses would exclude the 2 treated individuals whose estimated `pi(L)` exceeds that of any untreated individual, whether the nonpositivity is random or structural; the chapter's outcome regression on the estimated `pi(L)` effectively assumed random nonpositivity.
7. **Predictive variable selection may harm causal inference** (p. 207). Forward selection, backward elimination, stepwise, and machine learning variable-selection procedures "may result in inflated variances and greater bias" when applied to causal models. Including covariates strongly associated with treatment but unnecessary for exchangeability can inflate variance; including colliders may introduce bias; including instruments may amplify bias due to unmeasured variables (p. 207; expanded in Ch 18).

## Connections

Wikilinks to related vault pages (typed-verb syntax per Convention 3 where the starter set fits; bare wikilinks otherwise; `outcome-regression` and `nuisance-parameter` had no page yet on 2026-12-23):

Sister chapters (Part II methods):

- [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) -- IP weighting & MSMs; Ch 15 outcome regression estimates the "faux marginal structural model" whose stabilized IP weights `SW^A(L)` equal 1 (p. 199 margin); for a dichotomous treatment, the IP weight denominator is not the propensity score but a function of it: `pi(L)` for the treated, `1 - pi(L)` for the untreated (p. 203 margin)
- [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md) -- standardization / parametric g-formula; Ch 15 outcome regression was "an intermediate step" in Ch 13 (p. 200); propensity standardization (Section 15.3) is "the same one described in Chapter 13 for continuous variables, except that we replace the variables `L` by the estimated `pi(L)`" (p. 203); Fine Point 15.1 cross-references Fine Point 13.2 on doubly robust methods
- [src-hernan-2020-what-if-ch14-g-estimation-of-structural-nested-models](src-hernan-2020-what-if-ch14-g-estimation-of-structural-nested-models.md) -- g-estimation / structural nested models; Fine Point 15.1 directly compares the nuisance-parameter structure (outcome model vs treatment model); Ch 15 Section 15.5 compares propensity models with structural models, among them structural nested models (p. 205-206)
- [src-hernan-2020-what-if-ch3-observational-studies](src-hernan-2020-what-if-ch3-observational-studies.md) -- "[l]ike stratification in Chapter 3, outcome regression adjusts for confounding by estimating the causal effect of treatment in each stratum of `L`" (p. 200, as the book prints it; stratification as a form of adjustment is in Ch 4, Section 4.4)
- [src-hernan-2020-what-if-ch4-effect-modification](src-hernan-2020-what-if-ch4-effect-modification.md) -- effect modification; stratification (Section 4.4); matching (Ch 15, p. 204, refers to Ch 4 for it); the effect in the treated via IP weighting and standardization (Technical Point 4.1, to which Fine Point 15.2 points, p. 206)
- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) -- Figure 15.2 "depicts the propensity score for the setting represented in Figure 7.1" (Technical Point 15.1, p. 202); Section 15.5 references Figures 7.1, 7.2, 7.3
- [src-hernan-2020-what-if-ch11-why-model](src-hernan-2020-what-if-ch11-why-model.md) -- "motivates the need for models in data analysis" (Ch 11, p. 153); a link of the wiki, Ch 15 itself does not point to Ch 11

Forward references:

- [src-hernan-2020-what-if-ch16-instrumental-variable-estimation](src-hernan-2020-what-if-ch16-instrumental-variable-estimation.md) -- forward reference; Ch 15 closes by noting the "next chapter we describe a very different type of causal inference method that does not require exchangeability of treatment" (p. 207); variable-selection warning about instruments amplified in Ch 18
- [src-hernan-2020-what-if-ch18-variable-selection-and-high-dimensional-data](src-hernan-2020-what-if-ch18-variable-selection-and-high-dimensional-data.md) -- forward reference; "We will return to these issues in Chapter 18" regarding colliders, instruments, and variable selection (p. 207)

Methods:

- outcome-regression (uses) -- primary method of Section 15.1
- [propensity-score](../methods/propensity-score.md) (uses) -- primary method of Sections 15.2-15.4 (Rosenbaum and Rubin 1983)
- [psm-vs-ipw](../comparisons/psm-vs-ipw.md) -- Section 15.4 (matching); Fine Point 15.2 names IP weighting as an alternative for the effect in the treated
- [ip-weighting](../methods/ip-weighting.md) -- the IP weight denominators for a dichotomous treatment are a function of the propensity score (p. 203 margin); discussed as an alternative use of `pi(L)`
- [doubly-robust-estimation](../methods/doubly-robust-estimation.md) -- Fine Point 15.1 recommends doubly robust methods, when possible, as "a better alternative" to choosing between outcome and treatment model (cross-referencing Fine Point 13.2)

Identifying assumptions:

- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) -- `Y^a _||_ A | L` implies `Y^a _||_ A | pi(L)` (Rosenbaum and Rubin 1983 result; p. 202)
- [positivity](../assumptions/positivity.md) (assumes) -- positivity within levels of `pi(L)` iff positivity within levels of `L` (p. 202)
- [consistency](../assumptions/consistency.md) (assumes) -- "well-defined interventions", one of the three conditions under which counterfactual and observed means are equal (p. 200)

Concepts / pitfalls:

- [propensity-score](../methods/propensity-score.md) -- the one-dimensional balancing score `pi(L) = Pr[A=1|L]` (Rosenbaum and Rubin 1983)
- nuisance-parameter -- outcome regression `beta_0, beta_3` vs treatment model parameters (Fine Point 15.1)
- [model-misspecification](../pitfalls/model-misspecification.md) -- outcome model vs treatment model misspecification tradeoff (Fine Point 15.1)
- [collider-bias](../pitfalls/collider-bias.md) -- including colliders as covariates may introduce systematic bias (Section 15.5, p. 207)

## Common confusions

Five Disambiguation Dictionary rows apply directly, plus one confusion the chapter foregrounds:

**Existing rows applied:**

- **Conditional effect measure vs Marginal effect measure** -- outcome regression without product terms, which assumes no effect modification by `L`, estimates both "the conditional and marginal average causal effects of treatment" (p. 200-201); with product terms, it estimates the conditional effect within strata of `L`. Propensity stratification estimates conditional effects within propensity strata, provided that the treated and the untreated are exchangeable within them (p. 203); propensity standardization averages the conditional means `E[Y | A, C=0, pi(L)]` over the distribution of the propensity score to estimate the effect in the entire study population (p. 203). The chapter notes that propensity matching may estimate the effect in the treated (ATT) rather than the population effect (ATE) depending on the matching scheme (p. 204; Fine Point 15.2, p. 206).
- **ATE vs ATT** -- propensity matching "when matching each treated individual with one or more untreated individuals and excluding the unmatched untreated, one is estimating the effect in the treated" (p. 204). That is the theory; in practice some treated individuals may have no match and are excluded too (p. 204-205). Outcome regression without product terms and propensity standardization target the ATE here. Effect modification is one reason why matched and unmatched estimates may differ (Fine Point 15.2, p. 206).
- **Conditional exchangeability (Hernán-Robins) vs No unmeasured confounding (Rubin)** -- the pairing is the Dictionary's, not the chapter's; the chapter's propensity score result (`Y^a _||_ A | L` implies `Y^a _||_ A | pi(L)`) is derived under conditional exchangeability (Rosenbaum and Rubin 1983); the propensity score "only balances the measured covariates `L`, which does not prevent residual confounding by unmeasured factors" (p. 201).
- **Estimand vs Estimator vs Estimate** -- in the wiki's reading, the chapter has structural model parameters (estimands `beta_1, beta_2`), estimation procedures (outcome regression, propensity stratification, standardization, matching), and point estimates (3.5 kg, 3.6 kg, etc.). Fine Point 15.1 frames the choice between methods as a choice about which **nuisance parameters** can be more accurately estimated.
- **PSM vs IPW** -- Chapter 15 devotes Section 15.4 to propensity matching and contrasts propensity stratification with IP weighting in Section 15.3. Propensity stratification on deciles uses "a categorical transformation like deciles" of the estimated propensity score, whereas IP weighting and g-estimation use "the numerical value of the estimated probability" (p. 203). Matching can pair each treated individual with untreated individuals having close `pi(L)` values and discards unmatched individuals (p. 204); Fine Point 15.2 sets it against "methods that use data from the entire population" (p. 206). Matching "does not distinguish between random and structural nonpositivity" (p. 204). When matching each treated individual to one or more untreated individuals and excluding the unmatched untreated, "one is estimating the effect in the treated" (ATT; p. 204); IP weighting and standardization can target that effect too (p. 206, pointing to Technical Point 4.1).

**Confusion surfaced by Ch 15, not yet a Dictionary row** (candidate for future expansion):

- **Propensity model vs Structural model vs Predictive model** -- Section 15.5 compares propensity and structural models and warns against mixing up causal inference and prediction. Propensity models estimate `Pr[A|L]` (nuisance parameters "without a causal interpretation"). Structural models describe how treatment relates to some component of the counterfactual outcome distribution (causal treatment parameters). Predictive models optimize association-based prediction (no treatment/confounder distinction). "The dual use of outcome regression in both causal inference method and in prediction has led to many misunderstandings" (p. 206-207), particularly the misapplication of predictive variable-selection to causal inference. This three-way distinction is a strong candidate for a Disambiguation Dictionary row.

## Quotes

> "Outcome regression and various versions of propensity score analyses are the most commonly used parametric methods for causal inference. ... Why didn't we start with the simpler and widely used methods based on outcome regression and propensity scores? Because these methods do not work in general." (p. 199)

> "For fixed treatments that do not vary over time, deciding what method to use boils down to deciding which nuisance parameters—those in the outcome model or in the treatment model—we believe can be more accurately estimated. When possible, a better alternative is to use doubly robust methods (see Fine Point 13.2)." (p. 200, Fine Point 15.1)

> "We say the propensity score balances the covariates between the treated and the untreated."
>
> "Of course, the propensity score only balances the measured covariates L, which does not prevent residual confounding by unmeasured factors." (p. 201)

> "Propensity models do not need to predict treatment very well. They just need to include the variables L that guarantee exchangeability. Covariates that are strongly associated with treatment, but are not necessary to guarantee exchangeability, do not help reduce bias." (p. 207)

> "Because the matched population is not well characterized, it is hard to assess the transportability of the effect estimate to other populations." (p. 205)

> "The automatic positivity ensured by propensity matching needs to be weighed against the difficulty of assessing transportability when restriction is solely based on the value of the estimated propensity scores." (p. 205)

## Open Questions

1. The **propensity model vs structural model vs predictive model** three-way distinction (Section 15.5) is a strong candidate for a Disambiguation Dictionary row. The confusion between predictive and causal variable selection is one of the most impactful methodological misunderstandings in applied epidemiology, and this chapter provides the canonical textbook treatment.
2. The **prognostic score** `s(L)` (Technical Point 15.1; Hansen 2008; Abadie et al. 2013) is introduced briefly as an alternative to balancing scores but not developed. A future `[[wiki/concepts/prognostic-score]]` page could compare prognostic and balancing scores, noting the stronger assumptions and limited generalizability of prognostic scores to time-varying settings.
3. The chapter's warning about **including instruments in propensity/outcome models** (Section 15.5, p. 207) amplifying bias is only previewed here and deferred to Chapter 18. A `[[wiki/pitfalls/instrument-inclusion-bias]]` page connecting Ch 15 Section 15.5 and Ch 18 would capture this cross-chapter thread.
4. The **hospital Aceso/Panacea thought experiment** (Section 15.5, p. 207) illustrating variance inflation from including a strong treatment predictor that is unnecessary for exchangeability is a vivid pedagogical device. Worth connecting to a future `[[wiki/pitfalls/variance-inflation-from-near-instruments]]` page.
5. The relationship between **propensity matching** and the **ATT estimand** (Fine Point 15.2) deserves deeper treatment. The chapter acknowledges that matched populations may estimate the ATT rather than the ATE, and that effect modification across propensity strata may complicate interpretation. This connects to the ATE vs ATT Disambiguation Dictionary row and to a future synthesis of estimand-method alignment across Part II.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-09: Figure-fidelity fixes from the vault-wide confirming audit (AI-side figure QC) — added a caption-provenance disclosure note (source figures are bare-label; the italic descriptions are editorial, not verbatim source captions). Substantive layer unchanged → status `audit-passed` preserved. Verification ladder: L3.
- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 5 fixes applied: added wikilink to Ch 2 for out-of-source sample-size provenance (D3-01); restored "in daily life" qualifier for physical activity covariate (D3-02); corrected TL;DR page ref from p. 200-201 to p. 201 for the 3.5 kg estimate (D6-01); split merged two-paragraph quote into separate block quotes (D2-01); restored "for the propensity score" trailing qualifier in Methods Section 15.3 (D4-01). status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-21 — [hardening-sweep] (full-80 batch2, audit-only — status stays ai-verified): clean. 3 blind finders (visual / structural / ref-provenance) returned 0 candidates; main-agent ch7-lesson spot-check found 0 multi-year citations and no section/page cross-ref anomaly. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch2.md`.
- 2026-06-22 [stale-reverify / cross-verify]: full-range cross-verify (re-verify C; verifier codex(gpt-5.5); converged round 2). 1 fidelity fix: §Figures Figure 15.2 editorial caption "conditioning on `pi(L)` blocks all backdoor paths from `A` to `Y` through `L`" → "…from `A` to `L`" (Technical Point 15.1, p.202: "blocks all backdoor paths from A to L"). The §Methods inline Technical-Point quote already read "A to L" correctly — only the figure caption carried the inserted "to Y through". Report: `_meta/audit-reports/2026-06-22-reverify-c-full-range.md`. Stays ai-verified.

</details>
