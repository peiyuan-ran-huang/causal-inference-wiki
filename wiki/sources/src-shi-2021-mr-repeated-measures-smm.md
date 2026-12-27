---
title: "Mendelian randomization with repeated measures of a time-varying exposure: an application of structural mean models"
type: source
tags:
  - MR
  - IV
  - time-varying
  - structural-mean-models
  - g-estimation
  - SNMM
  - lifetime-effect
  - CDE
  - causal-inference
  - observational
created: 2026-06-16
last_updated: 2026-12-27
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-16
audited_by: opus-confirming-ci-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources:
  - shi2021mendelianrandomizationrepeated
citation_key: shi2021mendelianrandomizationrepeated
study_design: methods-paper
doi: 10.1097/ede.0000000000001417
paradigm: Robins
estimand: [ATE, CDE]
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1097/ede.0000000000001417](https://doi.org/10.1097/ede.0000000000001417)

# Mendelian randomization with repeated measures of a time-varying exposure: an application of structural mean models

**Shi J, Swanson SA, Kraft P, Rosner B, De Vivo I, Hernán MA.** *Epidemiology* 2022;33(1):84–94. doi:10.1097/EDE.0000000000001417. (Harvard T.H. Chan School of Public Health / The CAUSALab.) Keywords: Mendelian randomization analysis; g-estimation; instrumental variable; structural mean models.

> **Notes on classification.** `paradigm: Robins` — the paper's methodological core is **structural mean models (SMMs) estimated by g-estimation** (Robins's g-methods; refs 24–26, 39), applied to the MR/IV setting; counterfactuals (Y^{a}) and a DAG (Fig. 1) appear, but the signature framework is Robins's SMM/g-estimation. `estimand: [ATE, CDE]` — the paper centrally distinguishes **multiple distinct causal estimands** for a time-varying exposure (Table 1, "Possible Causal Estimands"): the **point / period / lifetime** effects are population-average causal effects of (sustained) exposure strategies on the additive scale, that is, **average causal effects (ATE)**, for which the paper asks for a condition of homogeneity besides the three instrumental conditions and notes that these four may still be insufficient (p. 85); and with multiple exposure measurements the SMM can identify, under the further conditions in § Identification, the **controlled direct effect (CDE)** of an individual exposure time point (e.g., E[Y^{a₁,a₂,a₃}] − E[Y^{a₁′,a₂,a₃}]). These are genuinely different counterfactual contrasts. The paper names point, period and lifetime effects as its three types of causal effects (p. 85) and adds the CDEs for the case of multiple measurements (p. 87); treating both as co-primary, hence the array, is this page's classification.

## TL;DR

MR is often used to estimate effects of **time-varying** exposures (e.g., alcohol, blood lipids), but MR studies typically use a **single** exposure measurement and **conventional IV methods built for time-fixed exposures**, so the estimates are often **biased** and their causal interpretation is **unclear**. The structural problem: in the paper's diagram for a time-varying exposure (Fig. 1B), the genetic instrument Z affects the outcome through the exposure at **other** time points too, so **instrumental condition 2 is violated** for a single measurement A_m; neither scenario in which it would hold is likely (p. 85). The paper (1) lays out the **instrumental conditions for a time-varying exposure** and the additional conditions needed to interpret an MR estimate as a **point effect** (single time point), a **period effect** (over an interval), or a **lifetime effect** (period from conception to the recording of the outcome — a special case of the period effect); and (2) proposes estimating these via **g-estimation of structural mean models (SMMs)**, which (with enough instruments) accommodate **multiple** exposure measurements and make the counterfactual contrasts explicit. Point effects need strong and in general biologically implausible assumptions; period effects need a **weaker exclusion restriction** plus, with one measurement, an instrument–exposure association that is constant on the additive scale over the period (**homogeneity**), and what this identifies is only the effect of shifting the whole exposure trajectory by one unit; more measurements can relax the homogeneity assumption. Illustrated in the **Framingham Heart Study** (alcohol/HDL/LDL → CRP/GGT/ABI), where the choice of SMM had little impact on the (imprecise) estimates.

## Background

IV methods estimate a causal effect of an exposure on an outcome from observational data; MR is the application where **genetic variants are the proposed IVs**. Many MR exposures are **time-varying** (alcohol, lipids), yet MR studies typically use a single measurement and time-fixed IV methods, so "the validity and interpretation of MR effect estimates are unclear." Some authors interpret a single-measurement MR estimate as the effect of a **life-long intervention starting at conception**, but that requires strong, unverifiable conditions. Even if longitudinal exposure data were available, conventional IV methods could not appropriately use them. The paper explores alternatives that incorporate longitudinal data on time-varying exposures.

## Methods

### Instrumental conditions for a time-varying exposure

Informally, an instrument Z must satisfy three conditions: (1) Z is associated with the exposure; (2) Z does not affect the outcome except through its possible effect on the exposure; (3) Z and the outcome share no causes. Conditions (2) and (3) are **not empirically verifiable**. To identify the **average causal effect** in the population, a **fourth condition of homogeneity** is required. For a time-varying exposure these four may still be insufficient; additional unverifiable conditions are generally needed (p. 85). For a **time-fixed** exposure a possible set of relationships is that of the canonical IV DAG (Fig. 1A). For a **time-varying** exposure (Fig. 1B), Z is associated with the exposure A_m at **multiple** time points between conception (m = 0) and outcome measurement — so in this diagram **instrumental condition (2) is violated** for a single measurement A_m (Z has direct effects on Y through exposure at time points other than m). It would hold if every other component of the exposure were unaffected by Z or had no effect on the outcome; neither is likely (p. 85).

### Three estimands (Table 1)

- **Point effect** — difference in mean counterfactual outcomes had everyone received exposure level a vs a′ **at a single age m**: E[Y^{a_m}] − E[Y^{a′_m}]. Conventional IV identification requires Z be an instrument for A_m; for instrumental condition (2) to hold, every other component of the time-varying exposure must be unaffected by Z **or** have no effect on the outcome — **unlikely** (genetic variants often have long-term effects; many outcomes are chronic, with long critical windows).
- **Period effect** — difference in mean counterfactual outcomes under two exposure **trajectories** over [m−p, …, m]. Requires the three instrumental conditions for the exposure **as a whole** over the period, with a **weaker exclusion restriction** (components outside the period unaffected by Z, or affecting Y only through subsequent in-period exposure). Which period effect is then identified depends on the measurements (p. 87). With one measurement it is only the effect of shifting the whole trajectory by one unit, and only if the instrument–exposure association is constant on the additive scale over the period (**homogeneity**); more measurements can relax this assumption.
- **Lifetime effect** — the special case of a period effect with the period running **from conception to the recording of the outcome**.

With multiple measurements, the SMM can also identify **controlled direct effects (CDE)** of individual exposure time points (holding the others fixed), e.g., E[Y^{a₁,a₂,a₃}] − E[Y^{a₁′,a₂,a₃}] — but **only under further conditions**. For the CDE of each time point these are: all relevant time points of the period are measured and the exposures at different time points do not interact (p. 87), there are at least as many instruments as measured time points (p. 89), and the instrument–exposure (Z–A_t) association **varies** between time points for at least one instrument, which is what disentangles the effects (p. 87; Table 1). If only some of the relevant time points are measured, some period effects are still identified, provided that the association at each unmeasured time point is the same as at a measured one (pp. 87-88). These can include a CDE: with three relevant time points, the first and third measured, and the same association at the second and third, the CDE of the first (p. 87). With a Z–A_t association that is constant over the whole period one can identify the effect of **shifting the whole trajectory** by one unit but not the per-time-point CDEs.

### Structural mean models + g-estimation

An additive SMM models the expected difference in counterfactual outcomes under two exposure strategies. For the point effect at age m:

E[Y^{a_m} − Y^0 | A_m = a_m, Z] = ψ_{m,1} a_m

where ψ_{m,1} is the point effect at m and **equals the usual IV estimand**, making a **homogeneity** assumption of no additive effect modification of the exposure on the outcome by the instrument within levels of exposure. (For a dichotomous exposure and instrument, the saturated parameterization γ(Z, a_m; ψ_m) = ψ_{m,1}a_m + ψ_{m,2}a_m Z is **not** IV-identifiable, so the SMM cannot be a function of Z.) Parameters are estimated by **g-estimation**; under the instrumental conditions the closed-form point estimator is

ψ̂_{m,1} = Σᵢ Yᵢ(Zᵢ − E[Z]) ⁄ Σᵢ A_{m,i}(Zᵢ − E[Z]).

For p+1 exposure measurements over a period, the SMM expands to a **structural nested mean model** with up to p+1 ψ parameters (each the CDE of its time point; the model as printed has no product terms between exposures at different time points, p. 88). Identification of these CDEs needs **at least as many instruments as measured exposure time points** (p. 89), all relevant time points measured, no interaction between the exposure at different time points, and a Z–A_t association that varies between time points (p. 87; for a subset of the time points see § Identification). CIs can be estimated via **bootstrapping** (p. 89). The paper calls the MR estimates from additive SMMs and from conventional IV estimators (e.g., ratio of coefficients, 2SLS) **numerically equivalent** (p. 92). Of multivariable MR, which relies on 2SLS for individual-level data and which recent studies have used to separate periods of life, it says that for additive effects on continuous outcomes g-estimation of SMMs and 2SLS yield **very similar** estimates (p. 93). SMMs, however, are **semiparametric** (avoiding some of 2SLS's parametric assumptions; more robust to misspecification for binary outcomes) and extend to binary/failure-time outcomes, multiplicative scales, surrogate instruments (the violations of the instrumental conditions then need to be redefined, p. 92), and IPW for selection bias due to loss to follow-up (p. 92).

## Identification

Which estimand is identifiable depends on the number of exposure measurements and on the instrument–exposure association over time (Table 1):
- **Point effect**: instrumental conditions hold for A_m specifically (every other component of the exposure unaffected by Z or with no effect on Y) — strong, **biologically implausible** in most MR settings.
- **Period effect**: instrumental conditions for the exposure **as a whole** over the period (weaker exclusion restriction, plausible only if the period studied very closely matches the critical period, p. 87). What is then identified depends on the measurements. *One measurement*: the effect of shifting the whole trajectory by one unit, if the Z–A_t association is constant on the additive scale over the period (**homogeneity**); for the difference between two arbitrary trajectories Table 1 names no realistic assumptions. *Some of the relevant time points*: the shift effect, if the association at each unmeasured time point is the same as at a measured one (Table 1). *All relevant time points, with enough instruments*: for the shift effect Table 1 asks for no additional assumption, whereas the text names no interaction between the exposure at different time points as the assumption for the overall period effect too (p. 87); for two arbitrary trajectories the association must also vary between time points for at least one instrument (Table 1). Lifetime effect = period from conception to the recording of the outcome.
- **CDE of a time point**: identifying that of each time point requires that all relevant time points of the period are measured and that there is no interaction between the exposure at different time points (p. 87), with at least as many instruments as measured time points (p. 89) and a Z–A_t association that **varies** across time points (so the per-time-point effects can be disentangled). If only some of the relevant time points are measured, some period effects are still identified, which can include a CDE (example on p. 87), provided that the association at each unmeasured time point is the same as at a measured one (pp. 87-88). A Z–A_t association that is constant over the whole period identifies only the whole-trajectory shift, not the individual CDEs.

The overarching message: **interpreting a single-measurement MR estimate as a point effect requires strong assumptions that are unlikely to hold in most settings; the exclusion restriction of a period effect is more plausible (p. 92), and SMMs make the counterfactual contrasts explicit.**

## Results

**Application** — period effects of **alcohol intake, HDL cholesterol, LDL cholesterol** on intermediate CHD outcomes (**CRP, GGT, ankle-brachial index [ABI]**) in the **Framingham Heart Study** Third Generation Cohort (two examinations, 6 years apart). Analytical samples: **n = 2,938** (alcohol-related) and **n = 2,920** (lipids-related). Instruments: genome-wide-significant SNPs (**P < 5 × 10⁻⁸**) — **26** alcohol SNPs (after excluding 130 also significant for smoking traits), **50/60** HDL SNPs and **25/30** LDL SNPs (after excluding cross-lipid/triglyceride hits); a further 1 alcohol, 2 HDL and 2 LDL variants excluded for violating the **instrumental inequalities**. Four SMMs were compared (exam-1 only; exam-2 only; average of the two; both time points), each estimating the period effect of a one-unit shift (1 drink/day; 10 mg/dL HDL; 10 mg/dL LDL). Analyses in **R 3.5.2**; **1,000** bootstrap samples for 95% CIs.

Findings: the **choice of model had little impact** on both the point estimate and its 95% CI (exposure levels at the two exams were highly correlated, which the authors say may explain the similar estimates, p. 93). The point estimates of the effect on CRP were **close to the null** for all three exposures; those on GGT were close to the null for HDL and LDL and around a **1.3-fold increase for alcohol**; those on ABI were "consistent with harm" for all three but with **wide** 95% CIs. Estimates were **imprecise** owing to the small sample and short follow-up.

## Figures

### Figure 1 (p.85) — causal diagrams for IV analyses
![Figure 1](../source-figures/shi-2021-mr-repeated-measures-smm/curated/fig-01-page-2.png)

*Causal diagram for instrumental variable analyses with a causal instruments [sic]. Panel (A) represents a scenario with a time-fixed exposure; panel (B) represents a scenario with a time-varying exposure.* (Panel B shows Z associated with A_m at multiple time points, illustrating the violation of instrumental condition 2 for a single measurement.) Source: Shi et al. (2022), p.85.

*Figure from Shi et al. (2021), [original source](https://doi.org/10.1097/ede.0000000000001417). © its authors or publisher; not covered by this repository's licence.*

### Figure 2 (p.90) — participant flow
![Figure 2](../source-figures/shi-2021-mr-repeated-measures-smm/curated/fig-02-page-7.png)

*Inclusion and exclusion of study participants from the Framingham Heart Study (FHS) Third Generation (Gen III).* (6,553 eligible → 4,095 enrolled → 3,166 available → 2,938 alcohol / 2,920 lipids analytical samples.) Source: Shi et al. (2022), p.90.

*Figure from Shi et al. (2021), [original source](https://doi.org/10.1097/ede.0000000000001417). © its authors or publisher; not covered by this repository's licence.*

### Figure 3 (p.92) — comparison of analytical approaches
![Figure 3](../source-figures/shi-2021-mr-repeated-measures-smm/curated/fig-03-page-9.png)

*Comparison of different analytical approaches to obtain multiplicative (for c-reactive protein [CRP] and gamma-glutamyl transferase [GGT]) and additive (for ankle-brachial index [ABI]) period effects and 95% confidence intervals corresponding to one standardized increase in alcohol intake per day, high-density lipoprotein cholesterol (HDL), and low-density lipoprotein cholesterol (LDL). MR, Mendelian randomization.* Source: Shi et al. (2022), p.92.

*Figure from Shi et al. (2021), [original source](https://doi.org/10.1097/ede.0000000000001417). © its authors or publisher; not covered by this repository's licence.*

**Tables**
- **Table 1** (p.86) — *Possible Causal Estimands in Mendelian Randomization Studies of time-varying Exposures and Their Identifiability Assumptions* (point effect, and period effect in its generalized form and as a shift in the exposure trajectory × single vs multiple exposure measurements).
- **Table 2** (p.91) — *Baseline Characteristics of Study Participants* (Third Generation Cohort n = 3,150; mean age at exam 1 = 40.3 ± 8.7 years; the range, 19–72, is given in the text).

## Limitations

Author-stated limitations and caveats:

1. **Imprecise estimates** — small sample size and short (6-year) follow-up produced wide CIs; larger datasets are warranted.
2. **Defining the period of interest** — available data may not match the target research question (insufficient measurements; IV conditions violated for the period). Here the period was the time under follow-up, but the instrument likely affects exposure outside this period and prior exposure likely affects the outcome directly; interpreting the estimates as **lifetime** effects is also problematic because two measurements 6 years apart are unlikely to capture a lifetime of exposure change.
3. **Choice of time scale** — under the MR-as-randomized-trial analogy, "randomization" occurs at conception so **age** is the natural time scale; the study was limited to **time since enrollment**, adding the assumption that the period effect is homogeneous across age.
4. **Homogeneity assumptions** — identifying a period effect from one measurement (the shift of the whole trajectory by one unit) requires homogeneity of the Z–A_t association over time on the additive scale, which the paper notes (citing prior genetic-association work) is known **not** to hold for variants of BMI, LDL cholesterol and blood pressure when the period is long; the application itself showed important variation in the variant–exposure relationship over age. More measurements can relax the assumption. The CDEs of single time points need no interaction between the exposure at different time points; in the paper's simulations with all relevant time points measured, the estimates were unbiased except when there was such an interaction (p. 87).
5. **Point effects** — reading an MR estimate as a point effect requires strong assumptions that are unlikely to hold in most settings (p. 87); in general, the assumptions behind the second instrumental condition are then biologically implausible (p. 92).
6. **Survivor / selection bias** — SMMs with IPW can address selection bias from loss to follow-up but generally **cannot** address bias from conditioning on survival up to study entry.

## Connections

- [src-hernan-2020-what-if-ch16-instrumental-variable-estimation](src-hernan-2020-what-if-ch16-instrumental-variable-estimation.md) — the IV-estimation foundation (IV conditions, homogeneity → ATE, the IV estimand) that this paper extends to time-varying exposures.
- [src-hernan-2020-what-if-ch14-g-estimation-of-structural-nested-models](src-hernan-2020-what-if-ch14-g-estimation-of-structural-nested-models.md) — **g-estimation of structural nested/mean models** is the estimation machinery the paper applies to MR; the multiple-measurement SMM is a structural nested mean model.
- [src-hernan-2020-what-if-ch19-time-varying-treatments](src-hernan-2020-what-if-ch19-time-varying-treatments.md) — the time-varying-treatment / sustained-strategy framework underlying point vs period vs lifetime effects.
- [src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments](src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments.md) — g-methods for time-varying treatments; SMM/g-estimation is one such method.
- [src-sanderson-2022-mendelian-randomization-primer](src-sanderson-2022-mendelian-randomization-primer.md) — the MR primer, whose source page (§ Limitations) says that MR estimates the lifetime effect; this paper says that such an interpretation of estimates based on a single exposure measurement requires strong unverifiable conditions (p. 84). This paper also contrasts SMMs with **multivariable MR**, which recent MR studies have used to separate the effects of an exposure across different periods of life (refs 42–43; ref 44 for its 2SLS estimator, p. 93).
- [src-shi-2021-iv-time-to-event-sncftm](src-shi-2021-iv-time-to-event-sncftm.md) — the sibling paper on a structural nested cumulative failure time model (IV for a time-varying treatment and a time-to-event outcome).
- Referenced in prose: **Hernán & Robins, *Causal Inference: What If*** (ref 1; chapter pages are linked above); without a page of their own: **Hernán & Robins 2006** "Instruments for causal inference: an epidemiologist's dream?" (ref 24); **Robins 1989/1994** (cited for the additive SMM and its g-estimator, refs 25–26); **Swanson, Tiemeier, Ikram & Hernán 2017** "Nature as a trialist?" (ref 5); **Labrecque & Swanson 2019** (time-varying MR bias, ref 9); **VanderWeele, Tchetgen Tchetgen, Cornelis & Kraft 2014** (ref 10); **Vansteelandt & Joffe 2014** (SMMs & g-estimation, ref 39); **Burgess & Thompson 2015** (multivariable MR, ref 44).

## Common confusions

Per CLAUDE.md Disambiguation Dictionary (Tier 1 Q4 mandatory):

- **NDE vs CDE** — the multiple-measurement SMM can identify, under the conditions in § Identification, **controlled direct effects (CDE)** of individual exposure time points (the effect of exposure at time h holding the other time points fixed at set values, e.g., E[Y^{a₁,a₂,a₃}] − E[Y^{a₁′,a₂,a₃}]) — *controlled* (a fixed reference for the other time points), not a *natural* direct effect (which would set the others to their natural values under a reference exposure).
- **Identification vs Estimation** — the first part of the paper is about **identification** (which estimand — point/period/lifetime/CDE — is a function of the observed data under which instrumental + homogeneity conditions), separate from **estimation** (g-estimation of the SMM; numerically equivalent to conventional IV estimators for additive SMMs, p. 92, and, for additive effects on continuous outcomes, very similar to 2SLS in the comparison with multivariable MR, p. 93). That a single-measurement MR estimate can be *computed* does not show that these conditions hold; whether it *identifies* a meaningful effect is the real question.
- **Point vs period vs lifetime effect** *(in-paper estimand distinction, not a Disambiguation Dictionary row)* — these are three different counterfactual contrasts for a time-varying exposure (single age; an interval; conception to the recording of the outcome). In general, the longer the period, the weaker the exclusion restriction, but more exposure measurements may be needed to minimize the additional homogeneity assumptions (p. 88). The conditions for identifying them depend on which is targeted (p. 92).

## Quotes

> "As such, MR effect estimates for time-varying exposures are often biased, and interpretations are unclear." (Abstract)

> "instrumental condition (2) is violated with respect to the effect of A_m on Y because Z has direct effects on the outcome Y through the exposure at time points other than m." (The Instrumental Conditions for Time-varying Exposures, on the diagram of Figure 1B)

> "interpreting MR estimates for time-varying exposures as point effects require strong assumptions that are unlikely to hold in most settings, even when only a single exposure measurement is considered." (The Effect of a Point Exposure)

> "ψ_{m,1} represents the point effect at m and equals the usual IV estimand and thus makes a homogeneity assumption of no additive effect modification of the exposure on the outcome by the instrument within levels of exposure." (Structural Models for Point, Period, and Lifetime Effects)

> "Although the MR estimates from additive SMMs and conventional IV estimators (e.g., ratio of coefficients and two-stage least squares) are numerically equivalent, SMMs make explicit the counterfactual contrasts of interest and can be extended in several ways." (Discussion)

## Open Questions

1. The period effect needs the Z–A_t association to be **constant over the period** (single measurement) or to **vary** across time points (to separate CDEs) — two opposing requirements. In practice, how does one diagnose which regime applies for a given exposure/instrument, given that the Z–A_t association is itself only estimable at measured time points?
2. The application defined the period as "time under follow-up" but conceded the instrument likely affects exposure outside it and prior exposure affects the outcome — so neither a clean period nor a lifetime interpretation strictly holds. What is the minimal longitudinal design (number/spacing of measurements) that would make a *defensible* period-effect claim for a chronic outcome with decade-long critical windows?
3. SMM/g-estimation and 2SLS coincide for additive continuous effects, but the paper argues SMMs are more robust for binary/failure-time outcomes. For the time-to-event MR setting (cf. the sibling structural-nested-cumulative-failure-time-model paper), how much does the SMM's semiparametric robustness change substantive conclusions versus a 2SLS-style estimator?
4. The choice of time scale (age vs time-since-enrollment) adds a homogeneity-across-age assumption when age is unavailable as the scale. When variant–exposure associations are strongly age-varying, can age be recovered as the analysis time scale via cohort-sequential designs, and how sensitive are period-effect estimates to this choice?

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-22 [stale-reverify / cross-verify]: full-range cross-verify (re-verify C; verifier codex(gpt-5.5); converged round 2). 1 fidelity fix: §Figures Figure 1 caption "with a causal instrument." → "with a causal instruments [sic]." — the source Figure 1 caption prints "a causal instruments" (a number-agreement typo); [sic] preserves the source rather than silently correcting it. Report: `_meta/audit-reports/2026-06-22-reverify-c-full-range.md`. Stays ai-verified.

</details>
