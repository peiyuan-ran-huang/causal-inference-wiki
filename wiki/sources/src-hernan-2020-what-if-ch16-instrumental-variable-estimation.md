---
title: "What If — Chapter 16: Instrumental variable estimation"
type: source
tags: [textbook-chapter, hernan-robins, what-if, causal-inference, IV, instrumental-variable, LATE, ATE, mendelian-randomization, compliance, monotonicity, homogeneity, two-stage-least-squares, structural-mean-model, weak-instrument, exclusion-restriction, CACE]
created: 2026-06-01
last_updated: 2026-12-27
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-10
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-6)
cross_model_verified_on: 2026-12-27
sources: [hernan2020causalinferencewhat]
citation_key: hernan2020causalinferencewhat
study_design: textbook-chapter
paradigm: hybrid
estimand: LATE
url: https://miguelhernan.org/whatifbook
chapter_pages: "209-226"
chapter_pdf_pages: "1-18"
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-27 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://miguelhernan.org/whatifbook)

# What If — Chapter 16: Instrumental variable estimation

## TL;DR

Chapter 16 introduces **instrumental variable (IV) estimation**, a method that can estimate causal effects even when unmeasured confounding exists, with the help of an instrument `Z`, a variable that meets three conditions: (i) `Z` is associated with treatment `A` (relevance), (ii) `Z` does not affect the outcome `Y` except through `A` (exclusion restriction), and (iii) `Z` and `Y` do not share causes (exchangeability). The **usual IV estimand** is the ratio `[E[Y|Z=1] - E[Y|Z=0]] / [E[A|Z=1] - E[A|Z=0]]` for a dichotomous instrument; two-stage least squares (2SLS) always gives the same estimate as the ratio of the sample estimates. A fourth condition is needed to interpret this ratio as an average causal effect of `A` on `Y`: under **effect homogeneity** (iv) on the additive scale, the IV estimand equals the population **ATE**; under **monotonicity** (iv, no defiers) and with a dichotomous causal instrument, it equals the **local average treatment effect (LATE)** in the subpopulation of compliers. The NHEFS worked example uses cigarette price as a proposed instrument for the effect of smoking cessation on weight gain, yielding an IV estimate of **2.4 kg (95% CI: -36.5, 41.3)** with an F-statistic of **0.8**, illustrating the severe imprecision of weak instruments. The chapter also covers partial identification (bounds), structural mean models for IV estimation via g-estimation (Robins 1994), the four compliance types (always-takers, never-takers, compliers, defiers), criticisms of the LATE, violations of the three instrumental conditions, and regression discontinuity designs.

## Background

All causal inference methods discussed in *What If* up to this point (IP weighting, standardization, g-estimation, outcome regression, propensity scores) rely on "a key untestable assumption: all variables needed to adjust for confounding and selection bias have been identified and correctly measured" (p. 209). If this assumption fails, residual bias remains. IV estimation is fundamentally different: it can "validly estimate causal effects under an alternative set of assumptions that do not require measuring all adjustment factors" (p. 209).

The chapter motivates IV estimation through a **double-blind placebo-controlled randomized trial** setting (Figure 16.1): `Z` is the randomization assignment indicator, `A` is the indicator for actually receiving treatment (since not all participants adhere), `Y` is the outcome, and `U` represents all factors (some unmeasured) affecting both the outcome and adherence (p. 209). IP weighting, standardization, g-estimation, stratification, or matching would all "result in biased effect estimates" if some of the necessary variables blocking the backdoor path `A <- U -> Y` are "unmeasured, imperfectly measured, or misspecified in the model" (p. 209). IV methods may be used to attempt to identify the effect without measuring those variables, by exploiting the instrument `Z`.

The chapter distinguishes **causal instruments** (Figure 16.1), where `Z` has a causal effect on `A`, from **surrogate instruments** (Figure 16.2), where `Z` is associated with `A` through an unmeasured causal instrument `U_Z`. Figure 16.3 depicts an unusual surrogate instrument in a selected population where the `Z`-`A` association arises from conditioning on a common effect `S` of `U_Z` and `Z` (p. 210).

The observational-study running example uses the **price of cigarettes** as a proposed instrument for smoking cessation (`A`) on weight change (`Y`): `Z = 1` if the average price per pack in the individual's birth state exceeds $1.50, `Z = 0` otherwise. The probability of quitting smoking is **25.8%** among those with `Z = 1` and **19.5%** among those with `Z = 0`; the risk difference `Pr[A=1|Z=1] - Pr[A=1|Z=0]` is therefore **6%**, making this a **weak instrument** (p. 210-211).

Fine Point 16.1 reviews three categories of candidate instruments in observational studies (p. 211):
- **Genetic factors**: a genetic variant `Z` associated with treatment `A` and (supposedly) related with the outcome `Y` only through `A` (e.g., an ALDH2 polymorphism in Asian populations, for alcohol intake and coronary heart disease). IV estimation with genetic variants is part of the framework known as **Mendelian randomization** (Katan 1986, Davey Smith and Ebrahim 2004, Didelez and Sheehan 2007, VanderWeele et al. 2014).
- **Preference**: a measure of the physician's (or a care provider's) preference for one treatment over the other (e.g., "last prescription issued by the physician before current prescription" as a surrogate instrument; Korn and Baumrind 1998, Earle et al. 2001, Brookhart and Schneeweiss 2007).
- **Access**: a measure of access to treatment (e.g., physical distance to a facility; McClellan et al. 1994, Card 1995, Baiocchi et al. 2010; or calendar period, for a treatment whose accessibility varies over time; Hoover et al. 1994, Detels et al. 1998).

## Methods

Sections 16.2-16.5 develop IV estimation through four methodological layers: the usual IV estimand (Section 16.2), the homogeneity condition (Section 16.3), the monotonicity/LATE framework (Section 16.4), and revisiting the three instrumental conditions (Section 16.5).

**(1) The three instrumental conditions (Section 16.1, p. 209-212).** A variable `Z` is an instrument if it meets:

- **(i) Relevance**: `Z` is associated with `A` (i.e., `Z` is not independent of `A`; empirically verifiable).
- **(ii) Exclusion restriction**: `Z` does not affect `Y` except through its potential effect on `A`. Formally (Technical Point 16.1, p. 210): at the individual level, `Y_i^{z,a} = Y_i^{z',a} = Y_i^a` for all `z, z'`, all `a`, all individuals `i`. At the population level, `E[Y^{z,a}] = E[Y^{z',a}]`.
- **(iii) Exchangeability**: `Z` and `Y` do not share causes (for a surrogate instrument, "except for `U_Z`", p. 210). Formally: marginal exchangeability `Y^{a,z} \perp\!\!\!\perp Z` for all `a, z` (Technical Point 16.1). A stronger version is joint exchangeability `{Y^{z,a}; a \in [0,1], z \in [0,1]} \perp\!\!\!\perp Z`, for dichotomous treatment and instrument (intervals as printed; the values 0 and 1 are meant).

Of these, only condition (i) is empirically verifiable (p. 210); conditions (ii) and (iii) "cannot be empirically verified": "We can only assume that conditions (ii) and (iii) hold" (p. 211). Falsification tests exist but "only reject the conditions for a small subset of violations" (Balke and Pearl 1997, Bonet 2001, Glymour et al. 2012) (p. 211 margin).

An instrument alone, without further assumptions, "does not allow us to identify the average causal effect of smoking cessation `A` on weight change `Y`, but only identifies certain upper and lower bounds" (p. 212). These bounds are typically very wide (p. 212); for a dichotomous outcome, the so-called natural bounds use condition (ii) at the population level and marginal exchangeability (Technical Point 16.2, p. 212; Robins 1989, Manski 1990). Sometimes narrower, so-called sharp bounds can be achieved when marginal exchangeability is replaced by joint exchangeability (Balke and Pearl 1997; Richardson and Robins 2014).

**(2) The usual IV estimand (Section 16.2, p. 212-214).** When the three instrumental conditions hold plus a fourth condition (Section 16.3), the average causal effect `E[Y^{a=1}] - E[Y^{a=0}]` on the additive scale is identified and equals:

```math
\frac{E[Y|Z=1] - E[Y|Z=0]}{E[A|Z=1] - E[A|Z=0]},
```

the **usual IV estimand** for a dichotomous instrument (p. 213). For a continuous instrument, the IV estimand is `Cov(Y,Z)/Cov(A,Z)` (p. 213 margin). In the randomized trial, the numerator is the **intention-to-treat (ITT) effect** of `Z` on `Y`; the denominator is the effect of `Z` on `A` (a measure of adherence/compliance). When adherence is perfect, the denominator equals 1 and the effect of `A` on `Y` equals the effect of `Z` on `Y`. As adherence worsens, the denominator approaches zero and "the effect of `A` on `Y` becomes greater than the effect of `Z` on `Y`" (p. 213; in the wiki's reading, greater in size, whatever the sign). The standard IV estimator, the ratio of the estimates of the numerator and the denominator, is also known as the **Wald estimator** (Wald 1940; p. 213 margin).

The **two-stage-least-squares (2SLS) estimator** provides an equivalent computation (p. 213): first fit `E[A|Z] = alpha_0 + alpha_1 Z` to generate predicted values; second fit `E[Y|Z] = beta_0 + beta_1 E_hat[A|Z]`. The estimate `beta_hat_1` is always numerically equivalent to the standard IV estimate.

**(3) Structural mean models for IV estimation (Technical Points 16.3-16.4, p. 215-216).** An additive structural mean model `E[Y^{a=1} - Y^{a=0} | A=1, Z] = beta_0 + beta_1 Z` connects IV estimation to g-estimation, by which its parameters can be estimated (p. 214; code: Program 16.3, p. 214 margin). Under the assumption of no additive effect modification by `Z` (`beta_1 = 0`), the parameter `beta_0` is exactly the usual IV estimand (Robins 1994; Technical Point 16.3, p. 215). The more general structural mean model (Technical Point 16.6, p. 218) allows continuous/multivariate treatments, instruments, and pre-instrument covariates `V`, with parameters that can be identified via g-estimation under `E[Y^{a=0}|Z=1, V] = E[Y^{a=0}|Z=0, V]`.

A multiplicative (log-linear) structural mean model version (Technical Point 16.4, p. 216) yields a different IV estimand from the usual one: under no multiplicative effect modification by `Z` in the treated and in the untreated, the causal risk ratio is `exp(beta_0)` (for a dichotomous `Y`) and the ATE on the additive scale involves a more complex expression. "[I]t is not possible to determine which, if either, assumption is true even if we had an infinite sample size" (Robins 1994), because saturated structural mean models have more unknown parameters than equations to estimate them with (p. 216).

**(4) Four principal strata (Section 16.4, p. 217-220).** For a dichotomous instrument `Z` and treatment `A`, each individual could be classified, if both values were known, by their counterfactual treatment values `(A^{z=1}, A^{z=0})` into four compliance types (p. 217):

| Compliance type | `A^{z=1}` | `A^{z=0}` |
|---|---|---|
| Always-takers | 1 | 1 |
| Never-takers | 0 | 0 |
| Compliers | 1 | 0 |
| Defiers | 0 | 1 |

These subpopulations are "not generally identified" from observed data (p. 217).

This is not a TTE paper, so the 7-component target-trial protocol does not apply; the methodological structure above replaces it.

## Identification

IV estimation rests on a fundamentally different identification strategy from IP weighting and standardization:

- **Three instrumental conditions** (i)-(iii) as described above (relevance, exclusion restriction, exchangeability). These alone yield only **partial identification** (bounds on the causal effect) (p. 212; Technical Point 16.2).
- **Fourth condition (iv)** — one of several alternatives is needed for **point identification**:
  - **(a) Constant effect** (strongest homogeneity): every individual has the same treatment effect. "[E]quivalent to additive rank preservation which ... is scientifically implausible for most treatments and outcomes—and impossible for dichotomous outcomes, except under the sharp null or universal harm (or benefit)" (p. 214). "Yet additive rank preservation was implicitly assumed in many early IV analyses using the two-stage-least-squares estimator" (p. 214 margin).
  - **(b) Additive homogeneity**, for dichotomous `Z` and `A`: `E[Y^{a=1} - Y^{a=0} | Z=1, A=a] = E[Y^{a=1} - Y^{a=0} | Z=0, A=a]` for `a = 0,1` (p. 214). Used in the proof of Technical Point 16.3.
  - **(c) No effect modification by unmeasured confounders `U`**: `E[Y^{a=1}|U] - E[Y^{a=0}|U] = E[Y^{a=1}] - E[Y^{a=0}]` (p. 215). "[O]ften implausible because some unmeasured confounders may also be effect modifiers" (p. 215).
  - **(d) Constant `Z`-`A` association across `U`**: `E[A|Z=1, U] - E[A|Z=0, U] = E[A|Z=1] - E[A|Z=0]` (p. 215). A special case of the general condition (Wang and Tchetgen Tchetgen 2018, Hartwig et al. 2023; p. 215 margin).
  - **(e) General zero-covariance condition**: `Cov[e(U), t(U)] = 0` where `e(U) = E[Y^{a=1} - Y^{a=0} | U]` and `t(U) = E[A|Z=1, U] - E[A|Z=0, U]` (p. 215-216; proof in Technical Point 16.5, p. 217). Conditions (c) and (d) are special cases.
  - **(f) Monotonicity** (`A^{z=1} >= A^{z=0}` for all individuals, i.e., no defiers): under monotonicity, for a dichotomous causal instrument that is randomly assigned, the usual IV estimand equals the **LATE** `E[Y^{a=1} - Y^{a=0} | A^{z=1}=1, A^{z=0}=0]`, the average causal effect in the compliers (Imbens and Angrist 1994; Technical Point 16.7, p. 224).

Under homogeneity conditions (a)-(e), the IV estimand equals the population **ATE**. Under monotonicity (f), for a dichotomous causal instrument, the IV estimand equals the **LATE** (effect in the compliers, in general not the population ATE).

The chapter also notes that conditions (ii) and (iii) "can sometimes be empirically falsified" but "falsification tests only reject the conditions for a small subset of violations" (p. 211 margin; Balke and Pearl 1997, Bonet 2001, Glymour et al. 2012).

## Results

Worked NHEFS example (smoking cessation `A` on weight gain `Y`, using cigarette price as proposed instrument `Z`):

- **IV estimate (standard/2SLS)**: numerator `E_hat[Y|Z=1] - E_hat[Y|Z=0] = 2.686 - 2.536 = 0.1503` (as printed; the two means as printed differ by 0.150); denominator `E_hat[A|Z=1] - E_hat[A|Z=0] = 0.2578 - 0.1951 = 0.0627`; ratio `0.1503 / 0.0627 =` **2.4 kg** (p. 213). The 2SLS estimate was "again 2.4 kg."
- **95% confidence interval**: **-36.5 to 41.3** (p. 213). Extremely wide, reflecting the weak instrument.
- **First-stage F-statistic**: **0.8** (p. 214), well below the rule-of-thumb threshold of 10.
- **Z-A risk difference**: **6%** (p. 211; 0.2578 - 0.1951 = 0.0627, p. 213). Any bias in the numerator would be "multiplied by approximately 15.9 (1/0.0627)" (p. 221).
- **Sensitivity to instrument definition** (Program 16.4, p. 221): if `Z` had been defined as price higher than $1.60, $1.70, $1.80, or $1.90, the IV estimates would have been **41.3, -40.9, -21.1, or -12.8 kg**, respectively, with "huge" 95% CIs in each case.
- **Proportion of compliers**: **6%** (p. 219) in the absence of defiers and for a dichotomous causal instrument (denominator of IV estimand = risk difference = 0.0627, p. 213).
- **IV estimation with covariates** (Program 16.5, p. 222): including pre-instrument covariates `V` in the 2SLS models "reduced the size of the effect estimate and increased its 95% confidence interval."

## Figures

> The figures of this book are not shown in this public edition, out of respect for the copyright of its authors and publisher. The captions are kept, and the figures can be seen in [the book itself](https://miguelhernan.org/whatifbook).

> **Caption provenance** — The source figures in *What If* carry only a bare label (e.g., "Figure 16.1"), with no descriptive caption. The chapter PDF used here prints neither the book's year (2020, as in the citation key) nor the web address in the frontmatter. Where the italicized text under a figure below goes beyond that label, it is an **editorial description** composed from the diagram and the surrounding body text to aid understanding — not a verbatim source caption. The "Source:" line records where the figure is located in the book.

### Figure 16.1 (page 1)
*Causal diagram for a randomized trial with noncompliance: `Z` (randomization assignment) causes `A` (treatment received), which causes `Y` (outcome); `U` (factors, some unmeasured) affects both `A` and `Y` via the backdoor path `A <- U -> Y`. This is a causal instrument setting. Source: Hernán & Robins (2020), What If, Ch 16, p. 209.* (figure not shown)

### Figure 16.2 (page 1)
*Causal diagram for a surrogate instrument: `Z` is associated with `A` through the unmeasured causal instrument `U_Z` (shared cause of `Z` and `A`), rather than having a causal effect on `A`; `U` confounds `A -> Y`. Condition (iii) is modified as "`Z` and `Y` do not share causes except for `U_Z`". Source: Hernán & Robins (2020), What If, Ch 16, p. 209 (text: p. 210).* (figure not shown)

### Figure 16.3 (page 2)
*Causal diagram for an unusual surrogate instrument in a selected population: the `Z`-`A` association arises from conditioning on a common effect `S` of the unmeasured causal instrument `U_Z` and the surrogate instrument `Z`; `U` confounds `A -> Y`. Source: Hernán & Robins (2020), What If, Ch 16, p. 210.* (figure not shown)

### Figure 16.4 (page 9)
*Always-takers: individuals who receive treatment (`A^z = 1`) regardless of the instrument value (`z = 0` or `z = 1`). The horizontal line at `A^z = 1` shows that assignment `Z` does not change treatment `A` for this compliance type. Source: Hernán & Robins (2020), What If, Ch 16, p. 217.* (figure not shown)

### Figure 16.5 (page 9)
*Never-takers: individuals who do not receive treatment (`A^z = 0`) regardless of the instrument value (`z = 0` or `z = 1`). The horizontal line at `A^z = 0` shows that assignment `Z` does not change treatment `A` for this compliance type. Source: Hernán & Robins (2020), What If, Ch 16, p. 217.* (figure not shown)

### Figure 16.6 (page 10)
*Compliers: individuals who take treatment when assigned to treatment and do not take treatment when assigned to no treatment (`A^{z=0} = 0`, `A^{z=1} = 1`). The line rises from 0 to 1, showing that assignment `Z` increases treatment `A`. Under monotonicity, for a dichotomous causal instrument, the IV estimand equals the average causal effect in this subpopulation (the LATE). Source: Hernán & Robins (2020), What If, Ch 16, p. 218.* (figure not shown)

### Figure 16.7 (page 10)
*Defiers (contrarians): individuals who take no treatment when assigned to treatment and treatment when assigned to no treatment (`A^{z=0} = 1`, `A^{z=1} = 0`). The line falls from 1 to 0, showing that assignment `Z` decreases treatment `A`. Under monotonicity, this compliance type does not exist by assumption. Source: Hernán & Robins (2020), What If, Ch 16, p. 218.* (figure not shown)

### Figure 16.8 (page 13)
*Violation of instrumental condition (ii): a direct arrow from `Z` to `Y` represents a direct effect of the instrument on the outcome not mediated through treatment `A`; `U` confounds `A -> Y`. This direct effect contributes to the numerator of the IV estimator and is incorrectly inflated by the denominator. Source: Hernán & Robins (2020), What If, Ch 16, p. 221.* (figure not shown)

### Figure 16.9 (page 14)
*Violation of condition (ii) through treatment coarsening: even if condition (ii) holds for the original treatment `A`, the path `Z -> A -> Y` represents a direct effect of `Z` not mediated through the coarsened (dichotomized) version `A*`. Source: Hernán & Robins (2020), What If, Ch 16, p. 222.* (figure not shown)

### Figure 16.10 (page 14)
*Violation of instrumental condition (iii): confounding for the effect of the proposed instrument `Z` on `Y` due to common causes `U_1` (which also causes `A`) and `U_2` (which does not cause `A`). Both sources of confounding contribute to the numerator of the IV estimator and are incorrectly inflated. Source: Hernán & Robins (2020), What If, Ch 16, p. 222.* (figure not shown)

## Limitations

Stated and structural caveats, drawn from the chapter:

1. **The three instrumental conditions are largely untestable** (p. 211, 222). Only condition (i) (relevance, `Z`-`A` association) is empirically verifiable (p. 210). Conditions (ii) (exclusion restriction) and (iii) (exchangeability) "cannot be empirically verified" (p. 211). Falsification tests "only reject the conditions for a small subset of violations" (Balke and Pearl 1997, Bonet 2001, Glymour et al. 2012; p. 211 margin).

2. **Weak instruments cause severe problems** (Section 16.5, p. 220-221; Fine Point 16.2, p. 221). Three problems arise: (a) wide confidence intervals; (b) amplification of bias from violations of conditions (ii) and (iii), because a small denominator inflates any numerator bias (e.g., bias amplification factor of approximately 15.9 in the NHEFS example); (c) finite-sample bias even with a valid instrument, because a near-zero denominator causes incorrect inflation. The F-statistic rule of thumb is less than 10 (p. 214). "[A] strong proposed instrument that slightly violates conditions (ii) and (iii) may be preferable to a less invalid, but weaker, proposed instrument" (p. 221). In the NHEFS example the proposed instrument "behaves like a randomly generated variable", and the IV estimates change with the price threshold ($1.50-$1.90) (p. 221).

3. **Homogeneity conditions are often implausible** (p. 214-216). Constant treatment effect is "scientifically implausible for most treatments and outcomes" (p. 214). The less extreme condition of no additive effect modification by `U` is also "often implausible because some unmeasured confounders may also be effect modifiers" (p. 215).

4. **Monotonicity criticisms** (Section 16.4, p. 219-220). The chapter's criticisms: (a) the **relevance of the LATE is questionable** because the complier subpopulation is unidentified, the proportion of compliers varies by instrument and by study, and causal inferences about its effect are "difficult to use by decision makers" (Deaton 2010 quoted: "This goes beyond the old story of looking for an object where the light is strong enough to see; rather, we have control over the light, but choose to let it fall where it may and then proclaim that whatever it illuminates is what we were looking for all along"; p. 219 margin); (b) **monotonicity is not always plausible** in observational studies (Swanson and Hernán 2014 physician-preference counterexample: a patient who is both physically active and diabetic would be a defier under both physicians' preferences; p. 219); (c) for dichotomous **surrogate instruments** with a continuous causal instrument `U_Z`, the IV estimand "is not the effect in a particular subpopulation of compliers" but rather a "particular weighted average of the effect in all individuals in the population, which makes it difficult to interpret" (p. 219-220; Technical Point 16.7); (d) the **principal strata partitioning may not be justifiable** in realistic settings (a stable partitioning requires deterministic counterfactuals and no interference, and a complier in one setting, or for a particular instrument, may not be a complier in another setting; p. 220).

5. **Coarsening of treatment may violate condition (ii)** (p. 221-222). If a continuous treatment `A` is replaced by a dichotomized version `A*`, the path `Z -> A -> Y` represents a direct effect of `Z` not mediated through `A*` (Figure 16.9). "Coarsening of treatment is problematic for IV estimation, but not necessarily for the methods discussed in previous chapters" (p. 222).

6. **Selection bias from excluding treatment levels** (p. 222). Excluding individuals with certain values of `A` (e.g., restricting to `A=1` or `A=2` when `A` also takes value 0) can introduce selection bias violating condition (iii) and may yield a non-null IV estimate even if the true causal effect is null (Swanson et al. 2015c).

7. **Multiple proposed instruments** (p. 222). Using multiple proposed instruments simultaneously exacerbates the problems related to conditions (i)-(iii): "the larger the number of proposed instruments, the more likely that some of them will violate one of the instrumental conditions."

8. **IV estimation is more sensitive to assumption violations than IP weighting and standardization** (Section 16.6, p. 223). "[R]elatively minor violations of conditions (i)-(iv) for IV estimation may result in large biases" because "the denominator blows up the numerator." An IV estimate "may sometimes be more biased than an unadjusted estimate" (p. 223). In contrast, IP weighting and standardization "tend to result in slightly biased estimates when their identifiability conditions are only slightly violated" (p. 223).

9. **Restrictive ideal applicability domain** (Section 16.6, p. 223). "[S]tandard IV estimation is better reserved for settings with lots of unmeasured confounding, a truly dichotomous and time-fixed treatment `A`, and a strong (and causal) proposed instrument `Z`" in which either effect homogeneity or, "if one is genuinely interested in the effect in the compliers", monotonicity is expected to hold. "A consequence of these restrictions is that IV estimation is generally used to answer causal questions about point interventions. For this reason, IV estimation will not be a prominent method in Part III of this book, which is devoted to time-varying treatments and the contrast of complex treatment strategies that are sustained over time" (p. 223).

## Connections

Wikilinks to related vault pages (typed-verb syntax per Convention 3 where the starter set fits; bare wikilinks otherwise; of the pages below that are no sister chapters, only `instrumental-variable-estimation`, `g-estimation`, `positivity` and `consistency` existed on 2026-12-23):

Sister chapters (Part II methods + directly cross-referenced chapters):

- [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) — IP weighting & marginal structural models; Ch 16 contrasts IV estimation with IP weighting's assumption of conditional exchangeability
- [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md) — standardization & parametric g-formula; Ch 16 notes that IP weighting and standardization "tend to result in slightly biased estimates" under slight violations, unlike IV estimation
- [src-hernan-2020-what-if-ch14-g-estimation-of-structural-nested-models](src-hernan-2020-what-if-ch14-g-estimation-of-structural-nested-models.md) — g-estimation of structural nested models; structural mean models for IV estimation (Technical Points 16.3, 16.6) can be estimated via g-estimation (Robins 1994); "the trade-offs involved in the choice between two-stage-least-squares linear models and structural mean models can be similar to those involved in the choice between outcome regression and structural nested models for non-IV estimation" when measured common causes of the instrument and the outcome must be adjusted for (p. 214)
- [src-hernan-2020-what-if-ch1-a-definition-of-causal-effect](src-hernan-2020-what-if-ch1-a-definition-of-causal-effect.md) — counterfactual foundations; principal strata are defined via counterfactual treatment values `A^{z=1}` and `A^{z=0}`
- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) — confounding; IV methods bypass the standard confounding-adjustment paradigm by using an alternative identification strategy
- [src-hernan-2020-what-if-ch2-randomized-experiments](src-hernan-2020-what-if-ch2-randomized-experiments.md) — randomized experiments; the double-blind RCT is the motivating setting for IV estimation (randomization indicator as instrument)
- [src-hernan-2020-what-if-ch4-effect-modification](src-hernan-2020-what-if-ch4-effect-modification.md) — effect modification; some of the homogeneity conditions (iv) are framed in terms of effect modification by `U` or `Z`
- [src-hernan-2020-what-if-ch10-random-variability](src-hernan-2020-what-if-ch10-random-variability.md) — random variability (a link of the wiki, the chapter does not name Ch 10); Fine Point 16.2 separates the bias that remains "even if we had an infinite sample" from the bias in finite samples

Methods:

- [instrumental-variable-estimation](../methods/instrumental-variable-estimation.md) (uses) — primary method this chapter operationalizes
- two-stage-least-squares (uses) — an alternative method to calculate the standard IV (Wald) estimator, numerically equivalent to the ratio (p. 213)
- [g-estimation](../methods/g-estimation.md) (uses) — additive and multiplicative structural mean models for IV estimation via g-estimation (Robins 1994; Technical Points 16.3, 16.4, 16.6)
- [g-estimation](../methods/g-estimation.md) (uses) — g-estimation used to estimate parameters of structural mean models in the IV context
- mendelian-randomization — IV estimation using genetic variants as instruments (Fine Point 16.1)

Identifying assumptions:

- exclusion-restriction (assumes) — instrumental condition (ii), "no direct effect of `Z` on `Y`"
- [positivity](../assumptions/positivity.md) — named in this chapter only for the regression discontinuity design (Fine Point 16.3); for a dichotomous instrument and treatment, a nonzero denominator of the IV estimand is instrumental condition (i), not positivity
- [consistency](../assumptions/consistency.md) (assumes) — used in the proof of Technical Point 16.7 to link counterfactual and observed outcomes

Concepts / estimands / pitfalls:

- compliance-types — always-takers, never-takers, compliers, defiers (principal strata; Section 16.4)
- monotonicity — alternative condition (iv): no defiers exist; `A^{z=1} >= A^{z=0}` for all individuals
- local-average-treatment-effect — the LATE / CACE; under monotonicity, for a dichotomous causal instrument, equals the usual IV estimand
- weak-instrument — the three problems of weak instruments (Section 16.5; Fine Point 16.2)
- bias-amplification — weak instruments amplify bias from violations of conditions (ii) and (iii)
- partial-identification — bounds on causal effects under conditions (i)-(iii) alone (Technical Point 16.2)
- regression-discontinuity-design — sharp and fuzzy regression discontinuity designs (Fine Point 16.3)

## Common confusions

Five Disambiguation Dictionary rows apply directly, plus two confusions the chapter foregrounds:

**Existing rows applied:**

- **ATE vs ATT** — The chapter distinguishes: under homogeneity on the additive scale, the IV estimand equals the **ATE** `E[Y^{a=1}] - E[Y^{a=0}]` (p. 213-215). Under monotonicity, for a dichotomous causal instrument, the IV estimand equals the **LATE** (effect in compliers), which is neither the ATE nor the ATT in general. Technical Point 16.3 shows the IV estimand first identifies `beta_0 = E[Y^{a=1} - Y^{a=0} | A=1]` (effect in the treated, i.e., ATT) under `beta_1 = 0`; to reach the ATE requires the further assumption that the treatment effect is the same in treated and untreated (p. 215). This gives a three-way distinction (ATE / ATT / LATE).
- **Estimand vs Estimator vs Estimate** — The chapter separates: the usual IV **estimand** is the ratio of population contrasts (equal to the ATE under homogeneity on the additive scale, to the LATE under monotonicity for a dichotomous causal instrument); the **estimator** is the ratio of their estimates or the 2SLS procedure; the **estimate** is the numerical value 2.4 kg. The distinction matters because the same IV ratio has a different causal interpretation (ATE or LATE) under different identifying conditions.
- **Exclusion restriction (IV) vs No horizontal pleiotropy (MR)** — Fine Point 16.1 describes IV estimation using genetic variants as part of the framework known as Mendelian randomization. The exclusion restriction (condition ii) is the general IV assumption ("Z does not affect Y except through its potential effect on A"), while "no horizontal pleiotropy" is its MR-specific instantiation (genetic variant affects outcome only through the exposure pathway); that term is the Dictionary's, the chapter does not use it.
- **ITT vs Per-protocol** — In the randomized trial, the numerator of the IV estimand is identified as the "intention-to-treat effect" (p. 213), the "average causal effect of assignment `Z` on `Y`". The Dictionary row scopes both terms to the TTE context; Chapter 16 never uses "per-protocol" terminology. The conceptual parallel, in the wiki's reading, is that IV estimation, like per-protocol analysis, aims to recover the effect of treatment received (`A`) rather than assignment (`Z`), but the chapter's own framing is that the IV estimand "bypasses the need to adjust for the confounders by inflating the effect of assignment (the numerator)" through the ratio structure (p. 213), not through per-protocol language.
- **Identification vs Estimation** — Fine Point 16.2 (p. 221) gives two definitions of "weak instrument", which the wiki reads as an instance of this boundary: (1) *substantively* weak = the true value of the `Z`-`A` association is "small" (an identification-level concern: the amplification of biases in the numerator persists "even if we had an infinite sample"); (2) *statistically* weak = the F-statistic is "small" (an estimation-level concern where "the IV estimator can be biased in finite samples"). In that reading, the two definitions correspond to the Dictionary row's distinction between identification (model + assumptions, not sample-dependent) and estimation (finite-sample recovery).

**Confusion surfaced by Ch 16, not yet a Dictionary row** (candidates for future expansion):

- **ATE vs LATE** — The chapter foregrounds the critical distinction that IV methods estimate different quantities under different conditions: the population ATE under homogeneity on the additive scale, the LATE (effect in compliers) under monotonicity for a dichotomous causal instrument. The complier subpopulation "is not identified"; the proportion of compliers, which can be calculated, "varies from instrument to instrument and from study to study" (p. 219). Strong candidate for a Disambiguation Dictionary row (Concept A: ATE; Concept B: LATE; distinguishing rule: different target populations, different identifying conditions; LATE is instrument-dependent).
- **Causal instrument vs Surrogate instrument** — Figures 16.1 vs 16.2/16.3 distinguish a causal instrument (direct `Z -> A` arrow) from a surrogate instrument (association through unmeasured `U_Z`). The LATE interpretation under monotonicity is valid for dichotomous causal instruments but "questionable when the proposed dichotomous instrument is not causal" (p. 220). Potential Dictionary row candidate.

## Quotes

> "The causal inference methods described so far in this book rely on a key untestable assumption: all variables needed to adjust for confounding and selection bias have been identified and correctly measured. If this assumption is incorrect—and it will always be to a certain extent—there will be residual bias in our causal estimates." (p. 209)

> "IV estimation, like all methods we have studied so far, is based on untestable assumptions." (p. 211)

> "In randomized experiments, the IV estimand is the ratio of two effects of Z: the effect of Z on Y and the effect of Z on A. Each of these effects can be consistently estimated without adjustment because Z is randomly assigned." (p. 213, margin)

> "The 2.4 point estimate has a very large 95% confidence interval: -36.5 to 41.3. This is expected for our proposed instrument because the Z-A association is weak and there is much uncertainty in the first-stage model." (p. 213)

> "Because of the perceived implausibility of the homogeneity conditions in many settings, the possibility that IV methods can validly estimate the average causal effect of treatment seems questionable." (p. 216)

> "This goes beyond the old story of looking for an object where the light is strong enough to see; rather, we have control over the light, but choose to let it fall where it may and then proclaim that whatever it illuminates is what we were looking for all along." (p. 219, margin; Deaton 2010 on the CACE)

> "Second, relatively minor violations of conditions (i)-(iv) for IV estimation may result in large biases. The foundation of IV estimation is that the denominator blows up the numerator." (p. 223)

## Open Questions

1. The **ATE vs LATE** distinction under IV estimation is the sharpest estimand ambiguity in the book: the same estimator targets fundamentally different quantities depending on the fourth condition. This is a strong candidate for a Disambiguation Dictionary row (would require a `vN` changelog entry per Convention 5).
2. The **structural mean model** formulation for IV estimation (Technical Points 16.3, 16.4, 16.6) connects Ch 16 to Ch 14's g-estimation framework. A future `[[wiki/methods/structural-mean-models]]` page could unify the non-IV (Ch 14 structural nested models) and IV (Ch 16 structural mean models) uses of g-estimation, clarifying how the two classes differ (nested = effect of own treatment; mean models for IV = effect in the treated under instrument-conditioned models).
3. The chapter's treatment of **Mendelian randomization** is brief (Fine Point 16.1 only). A future synthesis page could map the full MR framework onto the three instrumental conditions + monotonicity/homogeneity, and explicitly connect the exclusion restriction / no horizontal pleiotropy pair from the Disambiguation Dictionary.
4. **Regression discontinuity design** (Fine Point 16.3, p. 225) is introduced as a separate identification strategy (not a standard IV method) that relies on continuity rather than the three instrumental conditions. A future `[[wiki/concepts/regression-discontinuity-design]]` page could formalize the sharp vs fuzzy distinction and the connection to IV methods under monotonicity.
5. The chapter points to Baiocchi et al. (2014) for a review of approaches to quantify how sensitive IV estimates are to violations of key assumptions. Sensitivity analysis approaches for IV assumptions remain an active methodological area not fully developed here.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-09: Figure-fidelity fixes from the vault-wide confirming audit (AI-side figure QC) — added a caption-provenance disclosure note (source figures are bare-label; the italic descriptions are editorial, not verbatim source captions). Substantive layer unchanged → status `audit-passed` preserved. Verification ladder: L3.
- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 4 fixes applied: (D5-01) Background "fail to remove confounding bias" corrected to verbatim "result in biased effect estimates" + restored "some" qualifier; (D4-01) condition (c) restored dropped "some" before "unmeasured confounders"; (D6-01) Imbens & Angrist citation locator consolidated to Technical Point 16.7 p. 224; (D3-01) Methods opening reframed from "The chapter presents" to "Sections 16.2-16.5 develop". 1 cosmetic fix applied to manifest.json: attribution page numbers converted from PDF-relative to book pagination. status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-10 — Residual fixes from confirming re-audit: (CH16-C1-01) restored dropped discourse marker "Second," in Quote 7 blockquote; (CH16-C1-02) restored dropped qualifier "some" before "unmeasured confounders" in Limitations item 3 (same D4-01 class fix missed in this second occurrence). audited_on/audited_by refreshed.
- 2026-06-21 — [hardening-sweep] (full-80 batch2, audit-only — status stays ai-verified): clean (net). 2 structural finder candidates triaged → both refuted: (struct-1) the Imbens–Angrist LATE-proof cross-ref to Technical Point 16.7 is correct — the source's own "Technical Point 16.6" is a book numbering slip the page already corrected (prior fix CH16-D6-01); (struct-2) the single-year "Richardson and Robins 2014" cite for the sharp-bounds claim matches the source ("(2010, 2014)" attaches only to the conditions-derivation sentence, which the page renders correctly). No fix. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch2.md`.

</details>
