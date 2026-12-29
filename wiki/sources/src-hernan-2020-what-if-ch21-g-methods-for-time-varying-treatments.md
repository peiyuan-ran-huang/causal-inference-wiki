---
title: "What If — Chapter 21: G-methods for time-varying treatments"
type: source
tags: [textbook-chapter, hernan-robins, what-if, causal-inference, g-methods, g-formula, IPW, g-estimation, structural-nested-models, doubly-robust, TMLE, time-varying-treatment, marginal-structural-models, ATE, censoring, SNMM]
created: 2026-06-01
last_updated: 2026-12-29
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-09
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(GPT-6)
cross_model_verified_on: 2026-12-24
sources: [hernan2020causalinferencewhat]
citation_key: hernan2020causalinferencewhat
study_design: textbook-chapter
paradigm: Robins
estimand: ATE
url: https://miguelhernan.org/whatifbook
chapter_pages: "277-304"
chapter_pdf_pages: "1-28"
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-24 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://miguelhernan.org/whatifbook)

# What If — Chapter 21: G-methods for time-varying treatments

## TL;DR

Chapter 21 extends the three g-methods of Part II -- the g-formula (Ch 13), IP weighting of marginal structural models (Ch 12), and g-estimation of structural nested models (Ch 14) -- from time-fixed to **time-varying treatments** in the presence of **treatment-confounder feedback**. Using the same sequentially randomized experiment from Chapter 20 (Table 21.1; 32,000 individuals, two time points, true causal effect of zero), the chapter shows that all three g-methods yield the correct null estimate of 0 where traditional adjustment methods failed. Each method generalizes its time-fixed counterpart: the g-formula becomes a weighted average in which every factor is conditional on past treatment and covariate *history*; nonstabilized IP weights become products over time of the inverse conditional treatment probabilities; and structural nested mean models specify one blip function per time point, estimated via sequential g-estimation. The chapter also introduces **doubly robust** and **multiply robust** estimators (including TMLE) that combine treatment and outcome models for greater resilience to misspecification, discusses censoring as a time-varying treatment (with joint IP weights `W^A x W^C`), and closes with the **big g-formula**, the g-formula based on all variables, measured and unmeasured, to which DAG-based identifying formulas such as the front door formula are mathematically linked.

## Background

Chapter 20 introduced a dataset from a sequentially randomized experiment with a time-varying treatment `A = (A_0, A_1)` and treatment-confounder feedback (time-varying confounder `L_1` affected by prior treatment `A_0` and itself affecting `A_1`). It showed that traditional methods for confounding adjustment -- stratification, regression adjustment -- fail in this setting: even though the true causal effect of the time-varying treatment on the outcome was **zero**, traditional methods yielded effect estimates different from the null (p. 277).

This chapter describes the solution: the use of g-methods -- the g-formula, IP weighting, g-estimation, and their doubly robust generalizations (p. 277). For time-fixed treatments, these methods were described in Chapter 13 (g-formula), Chapter 12 (IP weighting of marginal structural models), and Chapter 15 [sic; g-estimation of structural nested models is Chapter 14 -- the source text on p. 277 appears to contain a numbering erratum] (g-estimation of structural nested models). Here they are introduced for the comparison of static treatment strategies under the identifiability conditions of Chapter 19: sequential exchangeability, positivity, and consistency (p. 277).

The dataset (Table 21.1, reproduced from Table 20.1) describes **32,000** individuals with a dichotomous treatment at two time points (`A_0`, `A_1`), a time-varying confounder `L_1`, and an outcome `Y` reported as a stratum mean (p. 277). The data are organized into 8 rows defined by the joint strata `(A_0, L_1, A_1)`, each with a known mean `Y`:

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

## Methods

The chapter presents the g-formula, IP weighting, a doubly robust estimator, g-estimation, censoring, and finally the big g-formula.

### 21.1 The g-formula for time-varying treatments (pp. 277-281)

For a time-fixed treatment `A_1`, the g-formula under the identifiability conditions is the weighted average `sum_{l_1} E[Y|A_1=a_1, L_1=l_1] f(l_1)`, the mean outcome standardized to the distribution of confounders in the study population (p. 277). But in the sequentially randomized experiment of Table 21.1, the treatment `A = (A_0, A_1)` is time-varying and there is treatment-confounder feedback, so traditional methods cannot be relied on to unbiasedly estimate the causal effect of time-varying treatment `A` (p. 277-278).

The generalized g-formula for `E[Y^{a_0,a_1}]` under (static) sequential exchangeability is (p. 278):

```math
\sum_{l_1} \mathrm{E}[Y | A_0 = a_0, A_1 = a_1, L_1 = l_1] \, f(l_1 | a_0)
```

where `f(l_1|a_0) = Pr[L_1 = l_1 | A_0 = a_0]`. This conditioning on prior treatment and covariate history is the key generalization: the weights are the distribution of `L_1` given the past treatment value corresponding to the intervention (p. 278). The g-formula for time-varying treatments was first described by Robins (1986, 1987) (p. 278, side margin).

**Worked example.** The g-formula estimate for `E[Y^{a_0=0, a_1=0}]` is `84 x 0.25 + 52 x 0.75 = 60`. The estimate for `E[Y^{a_0=1, a_1=1}]` is `76 x 0.50 + 44 x 0.50 = 60`. The causal effect `E[Y^{a_0=1,a_1=1}] - E[Y^{a_0=0,a_1=0}]` is **0**, as expected (p. 278). The g-formula succeeds where traditional methods failed.

The g-formula can also be understood as a **simulation**: under sequential exchangeability for `Y` and `L` jointly, it simulates the counterfactual outcome `Y^a` and covariate history `L^a` that would have been observed if everybody had followed treatment strategy `a` (pp. 278-279). The causally interpreted structured tree graphs in Figures 21.1 and 21.2 illustrate this simulation interpretation (pp. 278-279). Even when the g-formula has a causal interpretation, each of its components may lack one (p. 279).

**Generalization to K+1 time points.** The general g-formula is (p. 280):

```math
\sum_{\bar{l}} \mathrm{E}[Y | \bar{A} = \bar{a}, \bar{L} = \bar{l}] \prod_{k=0}^{K} f(l_k | \bar{a}_{k-1}, \bar{l}_{k-1})
```

where the sum is over all possible covariate histories (the subscript `k-1` marks the history through time `k-1`). Fine Point 21.1 presents a more nuanced definition of the term "history" -- the causally relevant "history" at time `k` should be understood as the set of treatments and confounders needed to achieve conditional exchangeability for treatment `A_k`, which in most cases corresponds to the chronological history (p. 280).

In practice, when data are high-dimensional, the components `E[Y|A=a, L=l]` and `f(l_k|a_{k-1}, l_{k-1})` must be estimated (e.g., by linear regression for the outcome, logistic regression for discrete confounders at each time after baseline; the distribution of the baseline confounders can be estimated without models, as in Section 13.3). This yields the **plug-in g-formula**, called the **parametric g-formula** when the estimates are based on parametric models (p. 280). The same formula can be written as iterated conditional expectations (ICE) or as IP weighting; these forms are nonparametrically equivalent but lead to different estimators (Fine Point 21.2, p. 291). The `gfoRmula` R package (Lin et al. 2019) and the `GFORMULA` SAS macro are publicly available (p. 281, side margin).

The g-formula under deterministic strategies simplifies because `f^{int}(a_k|a_{k-1}, l_k) = 1` for mandated treatment values and 0 otherwise. The general expression accommodates both deterministic and random (intervention) strategies (p. 281). It can be used for densities, not just means: for a deterministic strategy `g`, when sequential exchangeability for `Y^g` and positivity hold for the chosen ordering of the variables, the g-formula density for `Y` equals the density that would have been observed if everybody had followed `g` (p. 280; Technical Point 21.1, p. 281).

### 21.2 IP weighting for time-varying treatments (pp. 282-286)

For a time-fixed treatment `A_1`, IP weights are `W^{A_1} = 1/f(A_1|L_1)` (nonstabilized) or `SW^{A_1} = f(A_1)/f(A_1|L_1)` (stabilized). For a time-varying treatment `A = (A_0, A_1)` at two time points, the nonstabilized IP weights are (p. 282):

```math
W^{\bar{A}} = \frac{1}{f(A_0|L_0)} \times \frac{1}{f(A_1|A_0, L_0, L_1)} = \prod_{k=0}^{1} \frac{1}{f(A_k|\bar{A}_{k-1}, \bar{L}_k)}
```

and the stabilized IP weights are (p. 282):

```math
SW^{\bar{A}} = \frac{f(A_0)}{f(A_0|L_0)} \times \frac{f(A_1|A_0)}{f(A_1|A_0, L_0, L_1)} = \prod_{k=0}^{1} \frac{f(A_k|\bar{A}_{k-1})}{f(A_k|\bar{A}_{k-1}, \bar{L}_k)}
```

**Worked example.** For the data of Table 21.1, the pseudo-population has size **128,000** individuals (original 32,000 multiplied by 4, the number of static strategies). From the tree in Figure 21.3, the IP weighted estimate of `E[Y^{a_0=0,a_1=0}]` is `84 x (8000/32000) + 52 x (24000/32000) = 60`. Similarly, the IP weighted estimate of `E[Y^{a_0=1,a_1=1}]` is also **60**. The causal effect estimate is **0**, as expected (p. 282). The same estimate of 0 is obtained when using stabilized weights (p. 283, side margin).

**General form for K+1 time points** (p. 283):

```math
W^{\bar{A}} = \prod_{k=0}^{K} \frac{1}{f(A_k|\bar{A}_{k-1}, \bar{L}_k)}, \quad SW^{\bar{A}} = \prod_{k=0}^{K} \frac{f(A_k|\bar{A}_{k-1})}{f(A_k|\bar{A}_{k-1}, \bar{L}_k)}
```

The **marginal structural mean model** for the average causal effect of cumulative treatment is (p. 284):

```math
\mathrm{E}[Y^{\bar{a}}] = \beta_0 + \beta_1 \, cum(\bar{a})
```

where `cum(a) = sum_{k=0}^{K} a_k`. The parameter `beta_1` measures the average causal effect of the time-varying treatment, and the average causal effect `E[Y^{\bar{a}}] - E[Y^{\bar{a}=\bar{0}}]` equals `beta_1 x cum(\bar{a})` (p. 284). This unsaturated model has only 2 unknown parameters (`beta_0, beta_1`) on the right-hand side but `2^K` different unknown quantities on the left-hand side (p. 284).

The model can be elaborated to include misspecification tests (e.g., adding `cum_{-5}(A)` and `cum(A)^2` terms) and effect modification by baseline variables `V` (p. 285).

**Technical Point 21.2** describes IP weighting for dynamic treatment strategies: stabilized weights `SW^A` cannot be used with dynamic strategies because the numerator of `SW^A` depends on `A`; with the nonstabilized weights `W^A`, the weighted mean of those who follow a deterministic dynamic strategy equals the g-formula (p. 284; for a random dynamic strategy the weights are also multiplied by the treatment probabilities under that strategy).

**Technical Point 21.3 (The g-null paradox):** When using the parametric g-formula, model misspecification will result in biased estimates of `E[Y^a]` even if the identifiability conditions hold. If there is treatment-confounder feedback and the sharp null is true, standard non-saturated parametric models with distinct parameters, used to estimate the g-formula components, cannot all be correctly specified when `L_k` has any discrete components (Robins and Wasserman 1997; for discussion, Cox and Wermuth 1999; McGrath et al. 2022): the value of the g-formula is then the same for any strategy, whereas its estimate will generally depend on the strategy. Inference based on the estimated g-formula might therefore theoretically result in the sharp null being falsely rejected, even in a sequentially randomized experiment. Neither IP weighting of marginal structural mean models nor g-estimation of structural nested mean models suffer from the g-null paradox: these models are correctly specified under the sharp null, whatever functional form is chosen for treatment (p. 286).

### 21.3 A doubly robust estimator for time-varying treatments (pp. 286-290)

Part II briefly mentioned doubly robust methods combining IP weighting and the g-formula. IP weighting requires a correct treatment model; the g-formula requires a correct outcome model. Doubly robust methods require a correct model for *either* treatment *A* or outcome *Y*; if at least one of the two models is correct (and one need not know which of the two models is correct), a doubly robust estimator consistently estimates the causal effect under the identifiability conditions (p. 286).

For a time-fixed binary treatment `A` on a binary outcome `Y`, the chapter describes a three-step doubly robust plug-in estimator (p. 287):
1. Compute predicted values `f_hat(a|L) = Pr_hat[A=a|L]` from the treatment model.
2. Compute predicted outcome values `E_hat[Y|A=a, L] = b(a, L; theta_hat)` from the maximum likelihood fit, *restricted to* individuals with `A=a`, of a linear logistic model including `W^a = 1/f_hat(a|L)` as a covariate.
3. Estimate `E[Y^{a=1}]` and `E[Y^{a=0}]` as standardized means `E_hat[b(1, L; theta_hat)]` and `E_hat[b(0, L; theta_hat)]` over all individuals.

This doubly robust estimator is due to Bang and Robins (2005) and is closely related to an earlier estimator by Robins (2000). The estimator is a **targeted minimum loss-based estimator (TMLE)**, also known as a targeted maximum likelihood estimator, in the nomenclature later introduced by van der Laan and Rubin (2006) and van der Laan and Gruber (2012) (p. 287, side margin).

**Extension to time-varying treatments.** To estimate `E[Y^a]` under the treatment strategy "always treated" (`a = 1`), the procedure generalizes: Step 1 fits a pooled treatment model, to which an individual contributes at time `k` only if treated through `k-1`, and computes time-varying IP weights `W^{1_m}` for individuals treated through time `m`; Step 2 fits a separate outcome model `b_m(L_m; beta_m)` to the individuals treated through each time `m`, starting from the last time `K` and ending at `m = 0`, where each model includes `W_hat^{1_m}` as a covariate and uses predicted outcomes from the `m+1` model (for `m = K`, the outcome `Y`) as the dependent variable; Step 3 averages the predicted outcomes from the `m = 0` model over all individuals (p. 287-288).

The resulting estimator `E_hat[Y^{a=1}]` is **doubly robust**: it is (asymptotically) unbiased for `E[Y^{a=1}]` if (i) the outcome models `b_m` are correctly specified for all `m`, or (ii) the treatment models `pi_k(L_k; alpha)` are correctly specified for all `m`. It is actually **multiply robust** since it is also (asymptotically) unbiased if, for any `m in {0, 1, ..., K-1}`, the treatment model is correct for times 0 to `m` and the outcome model is correct for times `m+1` to `K`. The chapter refers to this property as `K+2` robustness (p. 288). The estimator can only be used for the counterfactual mean under a static treatment strategy (p. 289).

**Technical Point 21.4** describes the augmented IP weighted estimator `psi_hat_TR` that Robins et al. (1994) derived for `psi`, the g-formula (here for the mean outcome under "always treated"), and shows it is **triply robust** (i.e., `K+2` robust for `K=1`). It also constructs a **quadruply robust** estimator `psi_QR` by replacing `b_hat_0(L_0)` with a doubly robust version `b_tilde_0(L_0)` (Tchetgen Tchetgen 2009) (p. 288).

**Technical Point 21.5** describes a **plug-in K+2 robust estimator** that avoids the problem that `psi_hat_TR` could lie outside `[0,1]` for binary `Y` (p. 289). This estimator uses parametric or nonparametric logistic regression models; it is also triply robust (`K=1`) if the sample averages of the two weighted residual terms are guaranteed to be zero in every sample.

**Technical Point 21.6** describes a **multiply robust estimator** `psi_hat_{dr,plug}` of `E[Y^g]` for any treatment strategy `g` (static, dynamic deterministic, or random dynamic), based on one proposed by Rotnitzky et al. (2017), which is closely related to estimators by Robins (2000), Bang and Robins (2005), van der Laan and Gruber (2012), and Petersen et al. (2014). This estimator is sometimes referred to as a TMLE (p. 289-290). The implementation of multiply robust estimators has been historically hampered by computational constraints and lack of user-friendly software, especially for hazards-based survival analysis (p. 289).

### 21.4 G-estimation for time-varying treatments (pp. 289-297)

For a time-fixed treatment, structural nested mean models had a single equation (Chapter 14). The extension to time-varying treatments specifies **as many equations as time points**. For `A = (A_0, A_1)` at two time points, a (saturated) additive structural nested mean model has two equations (p. 289-290):

- For time `k=0`: `E[Y^{a_0,a_1=0} - Y^{a_0=0,a_1=0} | A_0 = a_0] = beta_0 a_0`
- For time `k=1`: `E[Y^{a_0,a_1} - Y^{a_0,a_1=0} | L_1^{a_0} = l_1, A_0 = a_0, A_1^{a_0} = a_1] = a_1(beta_11 + beta_12 l_1 + beta_13 a_0 + beta_14 a_0 l_1)`

The two equations are the reason the model is called *nested*: the first equation models the effect of treatment at time 0 when treatment at time 1 is set to zero; the second models the effect of treatment at time 1 within each joint stratum of `(A_0, L_1)`. The second equation is **saturated** because its 4 `beta_1` parameters parameterize the effect of `a_1` on `Y` within each of the 4 possible treatment-and-covariate histories `(A_0, L_1)` (p. 291).

The g-estimation algorithm for time-varying treatments is the generalization of the Chapter 14 procedure (pp. 292, 295). For each candidate `psi^dagger`:
1. Link the structural nested model to observed data via consistency.
2. Compute candidate counterfactuals `H_1(psi^dagger)` and `H_0(psi^dagger)`; in general, `H_k(psi^dagger) = Y - sum_{j=k}^{K} A_j gamma_j(\bar{A}_{j-1}, \bar{L}_j, psi^dagger)` (p. 294).
3. For each value of `psi^dagger`, fit a pooled (over time) logistic regression model (p. 295; shown for a structural model with one parameter):

```math
\mathrm{logit} \, \Pr[A_k = 1 | H_k(\psi^\dagger), \bar{L}_k, \bar{A}_{k-1}] = \alpha_0 + \alpha_1 H_k(\psi^\dagger) + \alpha_2 W_k
```

and find the `psi^dagger` for which the estimate of `alpha_1` is closest to 0.

**Worked example with saturated model (Fine Point 21.3).** Sequential exchangeability at `k=1` implies that within each joint stratum of `(A_0, L_1)`, the means of `H_1(psi^dagger)` among individuals with `A_1 = 1` and `A_1 = 0` must be equal when `psi^dagger = psi`. From the 8 data rows (Table 21.2), equating the means stratum by stratum yields: `psi_11 = 0`, `psi_12 = 0`, `psi_13 = 0`, `psi_14 = 0` -- all parameters are zero (p. 293). To estimate `psi_0`, the `H_0(psi)` values (Table 21.3) are computed and sequential exchangeability `Y^{0,0} _||_ A_0` at time `k=0` is used: `84 x 0.25 + 52 x 0.75 = 60` among individuals with `A_0 = 0`, and `(76 - psi_0) x 0.5 + (44 - psi_0) x 0.5 = 60 - psi_0` among individuals with `A_0 = 1`. Hence `psi_0 = 0`. All counterfactual means `E[Y^g]` under any static or dynamic strategy `g` are equal to 60 (p. 292).

| A_0 | L_1 | A_1 | Mean H_1(psi) |
|-----|-----|-----|---------------|
| 0 | 0 | 0 | 84 |
| 0 | 0 | 1 | 84 - psi_11 |
| 0 | 1 | 0 | 52 |
| 0 | 1 | 1 | 52 - psi_11 - psi_12 |
| 1 | 0 | 0 | 76 |
| 1 | 0 | 1 | 76 - psi_11 - psi_13 |
| 1 | 1 | 0 | 44 |
| 1 | 1 | 1 | 44 - psi_11 - psi_12 - psi_13 - psi_14 |

**General nonsaturated models** use the blip function `gamma_k(a_{k-1}, l_k, beta)`, where `a_k gamma_k` is the effect on the mean of `Y` of a last blip of treatment of magnitude `a_k` at time `k`, as a function of past treatment and covariate history (p. 293). The simplest unsaturated model is `gamma_k(a_{k-1}, l_k, beta) = beta_1`, assuming the effect is constant across times and histories. More complex options include `beta_1 + beta_2 k`, or `beta_1 + beta_2 k + beta_3 a_{k-1} + beta_4 l_k + beta_5 l_k a_{k-1}` (p. 294).

**Technical Point 21.7 (Marginal structural models and structural nested models):** A structural nested mean model is a semiparametric marginal structural mean model if and only if, for all `(a_{k-1}, l_k, beta)`, `gamma_k(a_{k-1}, l_k, beta) = gamma_k(a_{k-1}, beta)` -- i.e., the blip function does not depend on `l_k`. This imposes the additional strong assumption that effect modification by past covariate history is absent. A marginal structural model is agnostic about effect modification by time-varying covariates, so, given the marginal structural model, g-estimation can increase efficiency if `gamma_k(a_{k-1}, l_k, beta) = gamma_k(a_{k-1}, beta)` (i.e., the blip function does not depend on `l_k`), but introduces bias otherwise -- a classic variance-bias trade off (p. 294).

**Technical Point 21.8** gives the **closed-form estimator** for linear structural nested mean models where `gamma_k(a_{k-1}, l_k, beta) = beta^T R_k` with `R_k = r_k(\bar{L}_k, \bar{A}_{k-1})` a vector of known functions of the covariate and treatment history. A `2^{K+1}` multiply robust estimator `beta_tilde` of `beta` can be obtained by specifying a working model `varsigma^T D_k` for `E[H_k(beta)|\bar{L}_k, \bar{A}_{k-1}]` (p. 296). The estimator `beta_tilde` is consistent and asymptotically normal if, for each `k`, either the model `varsigma^T D_k` or the model `logit Pr[A_k = 1 | \bar{L}_k, \bar{A}_{k-1}]` is correct (p. 296).

**Technical Point 21.9** describes the Monte Carlo algorithm for estimating `E[Y^g]` after g-estimation of a structural nested mean model under a dynamic strategy `g`, involving simulation of the `L_k` distribution from a parametric model fitted to it (p. 297). The same simulation is needed when the structural model depends on `L_k`; without effect modification by past covariates, the mean under a static strategy needs none (p. 296). Given a doubly robust g-estimate and the identifiability conditions, the simulated estimate is consistent when the model for the covariates `f(l_k|a_{k-1}, l_{k-1})`, the structural nested mean model, and either the treatment model or the outcome model are correctly specified (p. 297). Under the null the covariate model may then be incorrect: the null is preserved if the identifiability conditions hold and, for each `k`, either the treatment probabilities are known (as in a sequentially randomized experiment) or the treatment model or the outcome model is correct (p. 297).

### 21.5 Censoring is a time-varying treatment (pp. 297-299)

Throughout the chapter, the example has no censoring. In practice, some individuals are lost to follow-up. Censoring is modeled as a monotonic time-varying indicator `C_1, C_2, ..., C_{K+1}` where `C_m = 0` means uncensored at time `m` (pp. 297-298). Conditioning on being uncensored (`C = 0`) induces selection bias under the null when `C` is either a collider on a pathway between treatment `A` and the outcome `Y`, or the descendant of one such collider (p. 298, side margin).

The g-formula adjusted for censoring is (p. 298):

```math
\sum_{\bar{l}} \mathrm{E}[Y | \bar{C} = \bar{0}, \bar{A} = \bar{a}, \bar{L} = \bar{l}] \prod_{k=0}^{K} f(l_k | c_k = 0, \bar{a}_{k-1}, \bar{l}_{k-1})
```

If the identifiability conditions hold for treatment and censoring jointly, the counterfactual mean outcome estimated is `E[Y^{a, c=0}]`, the mean outcome under treatment strategy `a` *and* no censoring (p. 298). The IP weights for censoring are (p. 298):

```math
W^C = \prod_{k=1}^{K+1} \frac{1}{\Pr(C_k = 0 | C_{k-1} = 0, \bar{A}_{k-1}, \bar{L}_{k-1})}
```

and the stabilized version replaces the numerator with `Pr(C_k = 0 | C_{k-1} = 0, \bar{A}_{k-1})` (p. 298). The total IP weight combining treatment and censoring is `W^A x W^C` (or `SW^A x SW^C`). With g-estimation of structural nested models, selection bias due to censoring first has to be adjusted for by IP weighting: the nonstabilized weights `W^C` create a pseudo-population in which nobody is censored, and g-estimation is then applied to it (p. 299). Figure 21.4 depicts the causal diagram for this setting with a time-varying treatment, time-varying confounders, outcome indicators, and unmeasured common causes; censoring indicators are omitted for simplicity (p. 299).

**Technical Point 21.10** extends these methods to **survival analysis with time-varying treatments**, combining the methods of this chapter with those of Chapter 17. The counterfactual risk `Pr[D^{a,c=0}_{k+1} = 1]` under strategy `a` is identified, if sequential exchangeability, positivity, and consistency hold, by 1 minus the g-formula for the counterfactual survival probability. A plug-in g-formula estimate can be obtained by fitting models for the hazards and the conditional density of confounders. An alternative uses time-varying IP weights `W^A_k x W^C_k` with a pooled logistic model for the marginal structural hazard (Robins 1998a; Hernán et al. 2001). Wen et al. (2022) review multiply robust estimators for survival analysis with time-varying treatments (p. 299).

### 21.6 The big g-formula (pp. 300-303)

The preceding sections used sequential exchangeability given measured time-varying covariates `L` and identification by the g-formula based on `L`. But regardless of substantive plausibility, different identifying conditions and their formulas are mathematically linked to sequential exchangeability and the g-formula based on *all* variables -- both measured and unmeasured (p. 300).

For any causal DAG, combining measured and unmeasured variables `X = (L, U)` ensures (joint) sequential exchangeability. If every variable on a causal diagram were measured and positivity held, the g-formula based on `X` would identify the counterfactual mean `E[Y^g]` under any treatment strategy `g`. The g-formula with `L` replaced by `X` is called the **big g-formula** because it is not based solely on the observed data (p. 300).

The big g-formula is the right formula to identify the counterfactual density under any treatment strategy, but it cannot be used in practice because it includes unmeasured variables. An interesting mathematical question is: can the big g-formula be reduced to a functional of the observed-data distribution `(A_bar, L_bar, Y)`? If yes, the result is a formula that (i) reproduces the results of the big g-formula and (ii) is written in terms of observed variables only (p. 300).

Under the identifying conditions (the **front door criterion**), the big g-formula for `E[Y^a]` reduces to the **front door formula** (see Technical Point 21.11 for the proof; p. 300-301). More generally, the chapter asks whether one can always determine if the big g-formula can be rewritten in terms of the observed variables only, with no assumptions beyond the d-separation relations implied by the DAG, and whether one can then display the formula; both are answered in the affirmative (p. 300); the answers have causal meaning only if the DAG is a causal DAG (pp. 300-301). These questions were completely settled by the work of Tian and Pearl (2002), Shpitser and Pearl (2006), and Huang and Valtorta (2006) (p. 300, side margin).

**Technical Point 21.11** provides a big g-formula proof of the front door formula using d-separation relations characterized by the DAG (p. 301).

**Technical Point 21.12** provides yet another proof of the front door formula using **d-separation of treatment nodes on SWIGs** (single-world intervention graphs), based on a SWIG property from Shpitser et al. (2022) (p. 302).

**Technical Point 21.13** gives a formal definition of a general structural nested mean model (SNMM) using blip functions relative to an arbitrary strategy `g`, not just the "never treat" strategy `0` (Robins 2004). The opt-SNMM can be used to estimate the optimal treatment strategy `g_opt = arg max_g E[Y_g]` under positivity and sequential exchangeability (Robins 2004). The section also discusses identification under alternative assumptions: Zahn et al. (2022) show identification of the blip functions under time-varying parallel trends, and Shahn et al. (2022) show that adding an assumption of no additive effect modification by unmeasured confounders `U`, conditional on past treatment and measured covariates, identifies `E[Y^{g'}]` for all strategies `g'` and enables estimation of `g_opt` (p. 303).

## Identification

The three g-methods for time-varying treatments share the same identification conditions, stated in Chapter 19 (except that fitting an unsaturated structural nested mean model by g-estimation does not require positivity; p. 292, side margin):

- **Sequential exchangeability** `Y^a _||_ A_k | A_{k-1} = a_{k-1}, L_k` for each time `k` (p. 277; the form is that of Chapter 19, §19.5, p. 263; see also Technical Point 19.3, p. 262; on the history that is required, Fine Point 21.1, p. 280). This is the time-varying generalization of conditional exchangeability: at each time point, treatment is as if randomly assigned given the measured treatment and covariate history. All three g-methods -- the g-formula, IP weighting, and g-estimation -- assume it holds.
- **Positivity** -- the g-formula is only computable if, for any value `l_1` such that `f(l_1|a_0) != 0`, there are individuals with `(A_0 = a_0, A_1 = a_1, L_1 = l_1)` in the population (p. 278). This is equivalent to the definition in Technical Point 19.2 and a generalization of Technical Point 3.1 (p. 278).
- **Consistency** -- the counterfactual outcome `Y^{a_0,a_1}` equals the observed `Y` for individuals with `(A_0 = a_0, A_1 = a_1)` (used in linking structural nested models to observed data, p. 292; and in the g-formula, implicitly throughout).
- **No model misspecification** (additional for practical estimation) -- for the parametric g-formula: both the outcome model `E[Y|A=a, L=l]` and the confounder distribution models `f(l_k|a_{k-1}, l_{k-1})` must be correctly specified (the models, p. 280; bias if they are misspecified, Technical Point 21.3, p. 286). For IP weighting: the treatment model `f(A_k|A_{k-1}, L_k)` must be correctly specified (pp. 283-284). For g-estimation: the estimator is consistent if, besides sequential exchangeability, the structural nested mean model and the treatment model are correctly specified, with `H_k(psi^dagger)` entering the treatment model linearly (p. 295), or, in the doubly robust variant, if the structural nested mean model and, at each time `k`, either the treatment model or the outcome model are correct (Technical Point 21.8, p. 296); to estimate `E[Y^g]` under a dynamic strategy, or from a structural model that depends on `L_k`, the consistency result also takes the model for the covariates to be correct, which is not needed under the null (p. 296; Technical Point 21.9, p. 297). The **g-null paradox** (Technical Point 21.3) means that, with treatment-confounder feedback and a true sharp null, standard non-saturated parametric models with distinct parameters cannot all be correct when `L_k` has any discrete components, because the parametric g-formula estimate will generally depend on the strategy although the true value does not; IP weighting of marginal structural mean models and g-estimation of structural nested mean models do not suffer from this paradox (p. 286).

## Results

The chapter uses a didactic sequentially randomized experiment with **known** true causal effect of **zero** to demonstrate that all three g-methods recover the correct answer:

- **G-formula:** `E[Y^{a_0=0,a_1=0}] = 84 x 0.25 + 52 x 0.75 = 60`; `E[Y^{a_0=1,a_1=1}] = 76 x 0.50 + 44 x 0.50 = 60`. Causal effect estimate = **0** (p. 278).
- **IP weighting (nonstabilized):** From the pseudo-population tree (Figure 21.3), `E[Y^{a_0=0,a_1=0}] = 84 x (8000/32000) + 52 x (24000/32000) = 60`; `E[Y^{a_0=1,a_1=1}] = 60`. Causal effect estimate = **0** (p. 282). The same estimate is obtained with stabilized weights (p. 283, side margin).
- **G-estimation (saturated structural nested model):** Sequential equating of `H_1(psi)` means within the 4 strata `(A_0, L_1)` yields `psi_11 = psi_12 = psi_13 = psi_14 = 0`. Sequential exchangeability `Y^{0,0} _||_ A_0` at `k=0` yields `psi_0 = 0`. All counterfactual means `E[Y^g] = 60` under any strategy `g` (p. 292; Fine Point 21.3, p. 293).

The chapter shows that all three g-methods yield the correct (null) effect estimate where traditional adjustment methods failed because of treatment-confounder feedback.

The nonparametric estimates from the g-formula and IP weighting are **precisely equal** to each other, and this equality has nothing to do with causal inference -- it holds even if the identifiability conditions do not, in which case neither the g-formula nor the IP weighting estimates have a causal interpretation (p. 283). The equality is stated under positivity (Fine Point 21.2, p. 291). This can be used as a diagnostic: if the two parametric estimates differ by more than sampling variability can reasonably explain, at least one of the parametric models must be misspecified; the sampling variability of the difference can be quantified by bootstrapping (p. 284).

## Figures

> The figures of this book are not shown in this public edition, out of respect for the copyright of its authors and publisher. The captions are kept, and the figures can be seen in [the book itself](https://miguelhernan.org/whatifbook).

> **Caption provenance** — The source figures and tables in *What If* carry only a bare label (e.g., "Figure 16.1", "Table 21.1"), with no descriptive caption. Where the italicized text under a figure or table below goes beyond that label, it is an **editorial description** composed from the diagram or table and the surrounding body text to aid understanding — not a verbatim source caption. The "Source:" line records where the figure or table is located in the book. The year 2020 is that of the book's citation key; the chapter PDF used here prints no year.

### Figure 21.1 (page 2)
*Causally interpreted structured tree graph representing the data in Table 21.1. The tree shows the sequential randomization experiment with 32,000 individuals: at time 0, individuals are assigned to `A_0 = 0` or `A_0 = 1` (16,000 each); within each `A_0` group, `L_1` takes values 0 or 1 with probabilities depending on `A_0`; within each `(A_0, L_1)` group, `A_1` is assigned with group-specific probabilities. Terminal nodes show sample sizes `N`, mean outcomes `E[Y|A, L_1]`, and the same 8 rows of Table 21.1. Source: Hernán & Robins (2020), What If, Ch 21, p. 278.* (figure not shown)

### Figure 21.2 (page 3)
*Causally interpreted structured tree graph showing the counterfactual population under the "always treat" strategy `(a_0 = 1, a_1 = 1)`. All 32,000 individuals follow this strategy; `L_1` still varies (50/50 split given `A_0 = 1`), and only terminal nodes with `a_1 = 1` hold individuals. The expected outcomes `E[Y^a | L_1]` at the terminal nodes are 76 (when `L_1 = 0`) and 44 (when `L_1 = 1`), so `E[Y^{a_0=1,a_1=1}] = 76 x 0.50 + 44 x 0.50 = 60`. The top subtree (`a_0 = 0`) holds no individuals. Source: Hernán & Robins (2020), What If, Ch 21, p. 279.* (figure not shown)

### Figure 21.3 (page 7)
*Causally interpreted structured tree graph for the IP-weighted pseudo-population (nonstabilized weights `W^A`), with additional columns for `N`, `E[Y|A, L_1]`, `W^A`, the pseudo-population size `N_W`, `SW^A`, and the stabilized pseudo-population size `N_{SW}`. The pseudo-population has 128,000 individuals (original 32,000 x 4 static strategies). Each terminal node lists `W^A` as the product of inverse conditional treatment probabilities. Source: Hernán & Robins (2020), What If, Ch 21, p. 283.* (figure not shown)

### Figure 21.4 (page 23)
*Causal diagram depicting the setting with a time-varying treatment `A`, time-varying confounders `L`, outcome indicators `D`, and unmeasured common causes `U`. Arrows from `L_0` to `A_0`, `A_0` to `D_1`, `L_1` to `A_1`, `A_1` to `D_2`, and the unmeasured `U_0` and `U_1` affecting both `L` and `D`. The diagram omits the arrows from each indicator `D_k` into all future variables to reduce clutter; the time-varying censoring indicators are also omitted for simplicity. Source: Hernán & Robins (2020), What If, Ch 21, p. 299.* (figure not shown)

### Table 21.1 (page 1)
*Table 21.1. The data from the sequentially randomized experiment (reproduced from Table 20.1), summarizing 32,000 individuals in 8 rows defined by the joint strata `(A_0, L_1, A_1)`. Columns: `N` (stratum size), `A_0`, `L_1`, `A_1`, and `Mean Y`. This is the worked dataset used throughout the chapter to show that all three g-methods recover the true null effect. Source: Hernán & Robins (2020), What If, Ch 21, p. 277.* (figure not shown)

### Table 21.2 (page 17)
*Table 21.2. The stratum-specific mean of `H_1(psi)` for each of the 8 treatment-and-covariate histories `(A_0, L_1, A_1)`, used in the worked g-estimation example (Fine Point 21.3). Columns: `A_0`, `L_1`, `A_1`, `Mean H_1(psi)`. Equating these means within each `(A_0, L_1)` stratum across `A_1 = 0` versus `A_1 = 1` yields `psi_11 = psi_12 = psi_13 = psi_14 = 0`. Source: Hernán & Robins (2020), What If, Ch 21, p. 293.* (figure not shown)

### Table 21.3 (page 17)
*Table 21.3. The stratum-specific mean of `H_0(psi)` for each of the 8 histories `(A_0, L_1, A_1)`, obtained by subtracting `psi_0 A_0` from the mean of `H_1(psi)` (Table 21.2) once `psi_11` to `psi_14` are set to their estimate 0. Columns: `A_0`, `L_1`, `A_1`, `Mean H_0(psi)`. Sequential exchangeability `Y^{0,0} _||_ A_0` at `k = 0` then yields `psi_0 = 0`. Source: Hernán & Robins (2020), What If, Ch 21, p. 293.* (figure not shown)

## Limitations

Stated and structural caveats from the chapter:

1. **Treatment-confounder feedback is the setting in which the chapter offers g-methods as the solution to the bias of traditional methods** (p. 277). Traditional adjustment methods (stratification, regression adjustment) cannot be relied on in the presence of treatment-confounder feedback (p. 277; Ch 20 gives the reason). G-methods are the solution, but in high-dimensional observational data their components have to be estimated, usually with models that must then be correct (pp. 280, 283-284). Exceptions include: with treatment probabilities known by design, nonstabilized IP weighting needs no treatment model (p. 283), a doubly robust estimator needs only one of the treatment and outcome models to be correct (p. 286), and a misspecified model for the numerator of the stabilized weights leaves the estimates unbiased (p. 284; item 3 below).
2. **The g-null paradox** (Technical Point 21.3, p. 286). When using the parametric g-formula, model misspecification will result in biased estimates even if the identifiability conditions hold. With treatment-confounder feedback and a true sharp null, standard non-saturated parametric models with distinct parameters for the g-formula components cannot all be correct when confounders have any discrete components (Robins and Wasserman 1997). The estimate will then generally depend on the strategy although the true value does not, so that the sharp null might theoretically be falsely rejected, even in a sequentially randomized experiment. IP weighting of marginal structural mean models and g-estimation of structural nested mean models do not suffer from this paradox. Fortunately, the g-null paradox has not prevented null parametric g-formula effect estimates in practice, presumably because the bias induced by the paradox is small compared with typical random variability (p. 286).
3. **Model misspecification for IP weighting** (pp. 283-284). In observational studies, the quantities `f(A_k|A_{k-1}, L_k)` must be estimated, and if the estimates are based on a misspecified logistic model, the resulting pseudo-population estimates of `E[Y^a]` and `E[Y^a] - E[Y^{a'}]` will be biased. This concerns the denominator of the weights: if only the model for the numerator of the stabilized weights is misspecified, the estimates remain unbiased (p. 284). There is no logical guarantee of no model misspecification even when estimates from both parametric approaches (g-formula and IP weighting) are similar, as they may both be biased in the same direction (p. 284, side margin).
4. **Model misspecification for marginal structural mean models** (p. 285). If the marginal structural mean model is misspecified (i.e., the mean counterfactual outcome depends on the treatment strategy through a function other than cumulative treatment, or depends nonlinearly on `cum(a)`), the estimates will be incorrect. Misspecification tests (e.g., Wald test adding `cum_{-5}(A)` and `cum(A)^2` terms) are available; this test will generally have good power against these particular directions of misspecification, especially with the stabilized weights and the bootstrap for the variance (p. 285).
5. **Stabilized weights cannot be used for dynamic strategies** (Technical Point 21.2, p. 284). The numerator of `SW^A` depends on `A`.
6. **Multiply robust estimators have been hard to implement** (p. 289). The implementation of multiply robust estimators has been historically hampered by computational constraints and lack of user-friendly software, especially for hazards-based survival analysis. The chapter anticipates that, in the near future, software will become available and that these multiply robust estimators (fit using machine learning and sample splitting) will become more common when studying the effect of complex treatment strategies on failure time outcomes.
7. **Structural nested mean models with incorrect blip specification** (Technical Point 21.7, p. 294). If the marginal structural model is correct but the structural nested mean model is incorrect (i.e., `gamma_k(a_{k-1}, l_k, beta) != gamma_k(a_{k-1}, beta)`), the g-estimates of `beta` will be biased while the IP weighted estimates remain unbiased -- a classic variance-bias trade off. Conversely, given the marginal structural model, g-estimation can increase efficiency if `gamma_k(a_{k-1}, l_k, beta) = gamma_k(a_{k-1}, beta)`, but introduces bias otherwise (p. 294).

## Connections

Wikilinks to related vault pages (typed-verb syntax per Convention 3 where the starter set fits; bare wikilinks otherwise; several targets are forward-looking and not yet authored):

Sister chapters (Part III time-varying treatment series):

- [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) -- Part II IP weighting for time-fixed treatments; this chapter extends the same machinery to time-varying treatments with product IP weights
- [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md) -- Part II parametric g-formula for time-fixed treatments; this chapter extends it to time-varying treatments, introducing the plug-in and parametric g-formula generalizations
- [src-hernan-2020-what-if-ch14-g-estimation-of-structural-nested-models](src-hernan-2020-what-if-ch14-g-estimation-of-structural-nested-models.md) -- Part II g-estimation for time-fixed treatments; this chapter extends structural nested models to multiple time-point blip functions and sequential g-estimation
- [src-hernan-2020-what-if-ch22-target-trial-emulation](src-hernan-2020-what-if-ch22-target-trial-emulation.md) -- forward reference; target trial emulation applies the g-methods of this chapter to observational data

Predecessor chapters:

- [src-hernan-2020-what-if-ch1-a-definition-of-causal-effect](src-hernan-2020-what-if-ch1-a-definition-of-causal-effect.md) -- counterfactual foundations (`Y^a` notation)
- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) -- confounding and DAGs
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) -- selection bias and censoring as a collider; §21.5 extends the censoring adjustment

Methods (forward-looking page stubs):

- [g-formula](../methods/g-formula.md) (uses) -- the g-formula (standardization) is the first g-method, generalized here to time-varying treatments
- [ip-weighting](../methods/ip-weighting.md) (uses) -- IP weighting of marginal structural models, generalized here with product weights over time
- [g-estimation](../methods/g-estimation.md) (uses) -- g-estimation of structural nested mean models, generalized here with sequential blip functions
- [doubly-robust-estimation](../methods/doubly-robust-estimation.md) (uses) -- doubly robust / multiply robust / TMLE estimators combining treatment and outcome models (§21.3)
- [g-estimation](../methods/g-estimation.md) (uses) -- the model class parameterized by blip functions `gamma_k(a_{k-1}, l_k, beta)` (Robins 1994)

Identifying assumptions:

- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) -- sequential exchangeability `Y^a _||_ A_k | A_{k-1} = a_{k-1}, L_k` at each time `k` is the load-bearing assumption for all three g-methods
- [positivity](../assumptions/positivity.md) (assumes) -- required for the g-formula to be computable (p. 278); the IP weighted mean is defined without it, because its denominator is the probability of the treatment actually received, but it is then a biased estimate of the counterfactual mean even under exchangeability (Ch 3, Technical Point 3.1, p. 34)
- [consistency](../assumptions/consistency.md) (assumes) -- used to link counterfactual outcomes to observed data in both the g-formula and g-estimation

Concepts / pitfalls:

- [treatment-confounder-feedback](../concepts/treatment-confounder-feedback.md) -- the feature of time-varying treatment settings in which traditional adjustment methods cannot be relied on
- semiparametric-model -- structural nested mean models leave parts of the data-generating process unspecified
- [model-misspecification](../pitfalls/model-misspecification.md) -- the g-null paradox (Technical Point 21.3); misspecification risks for each g-method

## Common confusions

Four Disambiguation Dictionary rows apply directly, plus one confusion the chapter foregrounds:

**Existing rows applied:**

- **Conditional exchangeability (Hernán-Robins) vs No unmeasured confounding (Rubin)** -- the chapter relies on *sequential* conditional exchangeability `Y^a _||_ A_k | A_{k-1} = a_{k-1}, L_k` at each time point `k`, the time-varying generalization of the conditional exchangeability assumption used in Part II (p. 277). The identifiability conditions are stated as "sequential exchangeability, positivity, and consistency" (p. 277). The Rubin-school equivalent, in this vault's words and not in the chapter's, is no unmeasured confounding at each time point given the measured treatment and covariate history. Canonical page: [conditional-exchangeability](../assumptions/conditional-exchangeability.md).
- **Confounding vs Selection bias** -- the central insight motivating g-methods is that traditional adjustment for a time-varying confounder `L_1` that is itself affected by prior treatment `A_0` may introduce *selection bias* (Ch 20; compare Fine Point 21.1, p. 280 -- "adjusting for some variables in the temporal past of treatment may introduce selection bias (referred to as M-bias)"). Section 21.5 further describes censoring-induced selection bias: "Conditioning on being uncensored (C = 0) induces selection bias under the null when C is either a collider on a pathway between treatment A and the outcome Y, or the descendant of one such collider" (p. 298, side margin). The chapter thus concretely illustrates both mechanisms from Dictionary row 7 -- confounding from shared causes and selection bias from conditioning on colliders.
- **Estimand vs Estimator vs Estimate** -- in this vault's words: the **estimand** is `E[Y^a]` or `E[Y^a] - E[Y^{a'}]` (the counterfactual mean or average causal effect under a treatment strategy); the **estimators** are the plug-in g-formula, IP weighting, and g-estimation procedures (each using different models); the **estimates** are the numerical values (here all equal to 60 for each counterfactual mean, and 0 for the causal effect).
- **Conditional effect measure vs Marginal effect measure** -- structural nested mean models target the **conditional** effect within levels of treatment and covariate history (the blip function `gamma_k(a_{k-1}, l_k, beta)`), while marginal structural mean models target the **marginal/population** effect. Technical Point 21.7 (p. 294) gives the precise condition under which a structural nested mean model reduces to a semiparametric marginal structural mean model: the blip function must not depend on `l_k`. Given the marginal structural model, g-estimation can be more efficient than IP weighting when the blip function does not depend on `l_k`; otherwise a model that leaves `l_k` out introduces bias.

**Confusion surfaced by Ch 21, candidates for Dictionary expansion:**

- **g-formula vs g-computation vs g-estimation** -- this chapter makes concrete that the g-formula/g-computation (Ch 13, Ch 21 §21.1) and g-estimation (Ch 14, Ch 21 §21.4) are different g-methods with different modelling assumptions: the parametric g-formula models the outcome and, in the joint-density representation for time-varying treatments, also the confounder distributions over time (p. 280; Fine Point 21.2, p. 291), whereas for a time-fixed treatment the confounder distribution needs no model (Ch 13, p. 181); g-estimation models a structural contrast (blip function) and exploits the treatment model. They share the "g-" prefix because they were both designed for generalized treatment contrasts involving time-varying treatments (Ch 14, p. 187). Carried forward from the Ch 13/Ch 14 page's Open Questions as a strong candidate for a Disambiguation Dictionary row.

## Quotes

> "Even though the time-varying treatment had a zero causal effect on the outcome, traditional adjustment methods yielded effect estimates that were different from the null." (p. 277)

> "This chapter describes the solution to the bias of traditional methods in the presence of treatment-confounder feedback: the use of g-methods—the g-formula, IP weighting, g-estimation, and their doubly robust generalizations." (p. 277)

> "There is no logical guarantee of no model misspecification even when the estimates from both parametric approaches are similar, as they may both be biased in the same direction." (p. 284, side margin)

> "Doubly robust estimators give us two chances to get it right when, as in most observational studies, there are many confounders and non-saturated models are required." (p. 286, side margin)

> "In contrast, as described in Chapters 12 and 14, neither IP weighting of marginal structural mean models nor g-estimation of structural nested mean models suffer from the null paradox." (p. 286)

> "The big g-formula is the right formula to identify the counterfactual density under any treatment strategy, but the big g-formula cannot be used in practice because it includes unmeasured variables." (p. 300)

## Open Questions

1. The **g-formula vs g-computation vs g-estimation** clarification (carried from the Ch 13 and Ch 14 pages and deepened here) remains a strong candidate for a Disambiguation Dictionary row. This chapter cements the distinction by presenting all three g-methods side by side for the same didactic dataset, making the terminological confusion especially concrete.
2. The **multiply robust / K+2 robust** estimator framework (Technical Points 21.4-21.6) deserves its own methods page (`[[wiki/methods/multiply-robust-estimation]]`) once the wiki's coverage of doubly robust methods matures. The relationship between the plug-in estimator, the augmented IPW estimator, the TMLE, and the quadruply robust estimator is subtle and worth a synthesis.
3. The **big g-formula** (§21.6) and its connection to DAG-based identification (front door formula, SWIG-based proofs) is a deep unifying concept connecting the Robins g-formula tradition with Pearl's do-calculus / graphical identification tradition. A future synthesis page could develop this bridge, referencing Tian and Pearl (2002), Shpitser and Pearl (2006), and Huang and Valtorta (2006).
4. The **g-null paradox** (Technical Point 21.3) is a subtle but important limitation of the parametric g-formula that has no analog in IP weighting or g-estimation. A dedicated `[[wiki/pitfalls/g-null-paradox]]` page could cross-reference Cox and Wermuth (1999), Robins and Wasserman (1997), and McGrath et al. (2022).
5. The **optimal treatment strategy estimation** via opt-SNMM (Technical Point 21.13; Robins 2004) and the alternative identification under time-varying parallel trends (Zahn et al. 2022; Shahn et al. 2022) opens a connection to the dynamic treatment regime / precision medicine literature that the wiki does not yet cover.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-09: Figure-fidelity fixes from the vault-wide confirming audit (AI-side figure QC) — added a caption-provenance disclosure note (source figures are bare-label; the italic descriptions are editorial, not verbatim source captions). Substantive layer unchanged → status `audit-passed` preserved. Verification ladder: L3.
- 2026-06-10: [table-backfill] Backfilled the 3 Docling-detected-but-not-copied tables deferred from the 2026-06-09 Item 3 pass (ch21's `.docling-raw/` was empty, so bboxes had to be re-derived). Re-ran Docling on a 2-page mini-PDF (pages 1 + 17) to recover BOTTOMLEFT bboxes, then rendered Tables 21.1 (p.277), 21.2 and 21.3 (both p.293) via PyMuPDF (zoom 4) to `curated/table-21-{1,2,3}-page-{1,17,17}.png`; added their `## Figures` entries and 3 new `manifest.json` `figures[]` entries per Convention 11 v2.3 Case 2 (dropped-table backfill → new manifest entry). Caption-provenance note extended to name tables. Each table cell cross-checked ≥2× (render-read + PyMuPDF get_text + poppler pdftotext) + 1 independent image-correspondence subagent; one subagent false-negative on Table 21.2 ("84"→"81" misread) disproven 5 ways. Substantive layer unchanged → status `audit-passed` preserved. Verification ladder: L3.
- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 4 fixes applied: verbatim quote corrected "g-null paradox" to "null paradox" (p. 286 quote); bar notation restored in big g-formula observed-data distribution `(A_bar, L_bar, Y)`; Figure 21.4 body-text description corrected to note censoring indicators omitted (not depicted); Technical Point 21.7 paraphrase replaced with precise mathematical condition for blip-function l_k independence. 1 cosmetic finding (Table 21.2 comma notation) accepted as defensible normalization. status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-12 — Cross-model check-triage-fix gate (`/cross-verify`, v2.4 `audit-passed → ai-verified`; verifier codex(gpt-5.5), 128k extract → 2 chunks, 2 rounds). 2 genuine fidelity errors caught + fixed, both residuals the 2026-06-09 Fable audit's bar-restoration / Figure-21.4 fixes missed: (1) Technical Point 21.8 `R_k = r_k(L_k, A_{k-1})` dropped the history overbars → `r_k(\bar{L}_k, \bar{A}_{k-1})` (source p.296: "Rk = rk(L̄k, Ā_{k−1})"; R_k is a function of the covariate/treatment history); (2) Figure 21.4 caption depicted-elements list wrongly included "censoring indicators `C`" while the figure omits them (source p.299: "we also omitted the time-varying indicators for censoring"; the caption's own closing clause + body text L176 already said so) → removed C from the list. Round 2 (full both-chunk re-run): both fixes held, chunk2 VERDICT=CLEAN; chunk1's new flags refuted/resolved (`2^K` LHS quantities matches source verbatim; Technical Point 21.5/21.12 refs both correct — verifier conflated heading vs internal cross-ref; em-dash ASCII-normalized); 0 confirmed → converged → promoted ai-verified. Report: `_meta/audit-reports/2026-06-12-xmodel-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments.md`. Verification ladder: cross-model gate.
- 2026-06-21 — [hardening-sweep] (full-80 batch2, audit-only — status stays ai-verified; beyond-cosmetic edits → queued for stale-reverify): 2 confirmed g-methods notation fixes, both PDF-confirmed (Technical Point 21.8, book p.296): restored the dropped history-vector overbars in the two conditioning expressions — `E[H_k(beta)|L_k, A_{k-1}]`→`E[H_k(beta)|\bar{L}_k, \bar{A}_{k-1}]` and `logit Pr[A_k = 1 | L_k, A_{k-1}]`→`logit Pr[A_k = 1 | \bar{L}_k, \bar{A}_{k-1}]` (source conditions on the covariate/treatment history `L̄_k, Ā_{k-1}`; matches the page's already-barred `R_k = r_k(\bar{L}_k, \bar{A}_{k-1})` from the 2026-06-12 cross-verify). Second chapter after ch6 to show dropped g-methods overbars → VISUAL-NOVEL recurring class (report §4). Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch2.md`.
- 2026-06-22 — [cross-verify] Stale-reverify GPT /cross-verify gate (verifier codex(gpt-5.5), 4 chunks, 2 rounds) re-verifying the 2026-06-21 hardening-sweep overbar fixes. CONVERGED round 2 after 2 beyond-sweep fixes (each independently re-verified vs the source page-headers): (1) §Results IP-weighted worked-example locator `(p. 283)` → `(p. 282)` — the 128,000 pseudo-population and the `84 × (8000/32000) + 52 × (24000/32000) = 60` calc sit on book p.282 (extract's page-282 running-header precedes them, the page-283 header follows); (2) §Quotes restored the source's full sentence — `"Neither IP weighting … null paradox."` → `"In contrast, as described in Chapters 12 and 14, neither IP weighting … null paradox."` (p.286). Round 2 0 confirmed: the recurring "Ch 14 vs Chapter 15" flag is a codex false-positive (the wiki correctly uses Ch 14 and explicitly flags the source's p.277 "Chapter 15" numbering erratum); the em-dash and the Identification/DR-section inline-shorthand overbars (`f(A_k|A_{k-1}, L_k)`, `b_m(L_m)`, `pi_k(L_k)`) REFUTED — the wiki uses a consistent two-register convention (display `$$…$$` formulas L82/86/92/141 carry the full `\bar{}` history notation; the inline-code register is uniformly bar-less and the prose names it "covariate history"), and the 2026-06-21 sweep deliberately scoped its overbar restoration to the rigorous Methods formulas. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch2.md` §8 (stale-reverify outcome). Stays ai-verified.

</details>
