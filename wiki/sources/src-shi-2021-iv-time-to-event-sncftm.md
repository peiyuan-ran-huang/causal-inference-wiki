---
title: "Instrumental variable estimation for a time-varying treatment and a time-to-event outcome via structural nested cumulative failure time models"
type: source
tags:
  - MR
  - IV
  - time-varying
  - time-to-event
  - SNCFTM
  - g-estimation
  - structural-nested-models
  - target-trial-emulation
  - per-protocol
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
  - shi2021instrumentalvariableestimation
citation_key: shi2021instrumentalvariableestimation
study_design: methods-paper
doi: 10.1186/s12874-021-01449-w
paradigm: Robins
estimand: per-protocol
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1186/s12874-021-01449-w](https://doi.org/10.1186/s12874-021-01449-w)

# Instrumental variable estimation for a time-varying treatment and a time-to-event outcome via structural nested cumulative failure time models

**Shi J, Swanson SA, Kraft P, Rosner B, De Vivo I, Hernán MA.** *BMC Medical Research Methodology* 2021;21:258. doi:10.1186/s12874-021-01449-w (Open Access, CC BY 4.0). (Harvard T.H. Chan School of Public Health / The CAUSALab.) Keywords: Mendelian randomization, instrumental variable, structural nested models, g-estimation.

> **Notes on classification.** `paradigm: Robins` — the method is **g-estimation of structural nested cumulative failure time models (SNCFTMs)** (Robins's g-methods; SNCFTMs from Picciotto, Hernán, Page, Young & Robins 2012, ref 10; Hernán & Robins *What If*, ref 11), adapted to IV estimation. `estimand: per-protocol` — the applied MR estimand is explicitly framed within a **target-trial emulation** as the **per-protocol effect** (the effect that would be observed under full adherence to the assigned strategy; the SNCFTM compares the *static* strategies "never drink" and "always ½ drink per day"), computed as marginal cumulative-risk contrasts; the **intention-to-treat** analogue is discussed but dismissed for this emulation ("of little interest because of the low adherence to the assigned strategies"), so this is scalar, not co-primaried. The simulation compares the marginal risks under the strategies "never treat" and "always treat"; mapping such a contrast to **ATE** is this page's reading.

## TL;DR

Many IV / MR studies have **time-varying treatments** (alcohol, lipids, smoking) and **time-to-event (failure-time) outcomes**, but conventional IV methods are built for time-fixed treatments and IV methods for failure-time outcomes are less commonly used in practice. This paper adapts **g-estimation of structural nested cumulative failure time models (SNCFTMs)** — previously used under sequential exchangeability ("all time-varying confounders have been measured") — to the **IV** setting, replacing sequential exchangeability with the **three IV conditions + a homogeneity assumption**, under a **rare-failure** assumption. A SNCFTM models the **ratio of two conditional mean counterfactual cumulative risks** at time *k* under two treatment strategies that differ only at an earlier time *m*, via a **blip function** γ_k(Ā_m; ψ); under IV the blip cannot depend on the instrument (homogeneity ⇒ no Z×A product term). The g-estimate ψ̂ (the equation can be solved by Newton–Raphson; bootstrap CIs) is converted to **marginal cumulative risks** under static strategies by "blipping down" and "blipping up" (the latter assuming no effect modification by time-varying covariates on the multiplicative scale), and the method extends to **inverse-probability-of-censoring (IPC) weighting** and **case-control** data (with unknown sampling fractions). Validated in simulations of simplified scenarios (IV estimates of ψ ≈ confounding-adjusted, larger variance; marginal risk differences and ratios ≈ g-formula when the outcome is rare) and illustrated by a **target-trial emulation** (using MR / IV estimation) of alcohol intake → endometrial cancer in the **Nurses' Health Study** — which gave very wide CIs and non-convergence in some of the bootstrap samples; according to the authors, the large variability of the estimate shows that informative MR of this kind needs much larger samples and/or stronger instruments.

## Background

IVs provide an approach to consistently estimate an average causal effect under unmeasured confounding; in many randomized trial designs, randomization-as-IV allows estimation of the **per-protocol** effect, and in observational studies MR uses genetic variants as proposed IVs. But IV treatments (lipids, smoking, alcohol) are often **time-varying** and outcomes are often **failure times**, while conventional IV methods handle time-fixed treatments and IV methods for failure-time outcomes are less commonly used — a goal/method mismatch. The authors' prior work extended **g-estimation of structural *mean* models** to time-varying MR (ref 5, the sibling paper); others used **structural nested accelerated failure time** models (which need *artificial censoring* — statistically inefficient, and numerically difficult because the estimating equations are not differentiable) and **structural nested cumulative survival** models (which compare only *static* strategies). **SNCFTMs** (ref 10) overcome both limitations; this paper adapts SNCFTM g-estimation — previously used under **sequential exchangeability** (all time-varying confounders measured) and a **rare-failure** assumption — to instead use **IV-type assumptions**.

## Methods

### Notation and identifying assumptions

Time intervals *k* = 0,…,K+1; time-fixed instrument *Z* (e.g., germline variants); treatment A_k (history Ā_k) and outcome indicator Y_k; counterfactual Y_k^g under treatment strategy *g*. The **three IV conditions** (formal): (1) instrument–treatment association (independence of *Z* and A_k does not hold for any *k*); (2) the instrument affects the outcome **only through the treatment**; (3) **no shared causes** (or other sources of lack of exchangeability) of instrument and outcome — (2)+(3) together imply exchangeability between the instrument and the counterfactual outcome. The three conditions are generally **insufficient for a point estimate**, so a **fourth homogeneity assumption** can be made, one version of which is that *Z* does not modify the effect of A_k on Y_{k+1} on the **multiplicative scale** (this precludes a product term between Z and the treatment in the model).

### SNCFTM and g-estimation with an IV

A SNCFTM models the **ratio of two conditional mean counterfactual cumulative risks** at time *k* under the strategies (Ā_m, **0**) and (Ā_{m−1}, **0**) — differing only at time *m* — among individuals free of the outcome through *m* with the same treatment history and the same *Z*, via a **blip function** γ_k(Ā_m, Z; ψ), so called because the model describes "the conditional effect of a 'blip' of treatment at time *m* on outcome at time *k*" (p. 3). Because the homogeneity assumption forbids Z in the blip, γ_k(Ā_m, Z; ψ) = γ_k(Ā_m; ψ). The paper uses the blip function

exp(γ_k(Ā_m; ψ)) = 1 + (exp(ψ A_m) − 1)/(k − m),

where ψ = 0 is no effect, ψ < 0 a protective effect, ψ > 0 a harmful effect, and the effect of A_m is allowed to diminish as time since *m* increases. ψ is **g-estimated** by solving E[U(ψ†; Z)] = 0 (which can be done by Newton–Raphson), with **bootstrap** CIs. The g-estimate ψ̂ is mapped to **marginal cumulative risks** under static strategies: "**blipping down**" recovers the never-treat risk E[Y_k^0]; "**blipping up**" gives the always-treat risk (assuming no effect-measure modification of treatment by time-varying covariates on the multiplicative scale). Extensions: **inverse-probability-of-censoring weights** for selection bias from loss to follow-up; **case-control** data (only cases contribute to the estimating-equation sum, so ψ is estimable even with **unknown sampling fractions**, and with treatment and outcome data on the full cohort the marginal risks as well, provided all or a random sample of the cases are included and E[Z | Y_m = 0] is correctly estimated in the full cohort or in randomly selected controls that are representative of the at-risk population that gave rise to the cases, p. 4).

## Identification

Given, for blipping up, no effect-measure modification of the treatment by time-varying covariates on the multiplicative scale, the SNCFTM identifies the marginal cumulative-risk contrast of static treatment strategies when, besides consistency (p. 2): (1)–(3) the three IV conditions hold for the instrument; (4) the **homogeneity** assumption holds (Z does not modify the treatment effect on the multiplicative scale, so the blip excludes Z); and (5) the **rare-failure** assumption holds (failure is rare under all possible treatment values, p. 2) — the expected conditional counterfactual risks must lie in [0,1], but the blip function leaves the one under the strategy (Ā_{m−1}, **0**) unspecified and so cannot bound it (p. 10), so SNCFTMs "should only be used with rare outcomes" (a limitation). Weaker variants are possible by including instrument–outcome confounders/effect-modifiers in the "covariate history" (a weaker variation of the instrumental conditions or of the homogeneity assumption).

## Results

### Simulation

25,000 individuals (also 10,000 / 50,000), three causal-diagram scenarios (Fig. 1: (i) time-fixed treatment + outcome; (ii) time-fixed treatment + time-varying outcome; (iii) time-varying treatment + outcome), with a causal instrument *Z*; binary variables; instrument–exposure strength α_ZA = 0.25 (also 0.10, 0.45); baseline constant hazards λ = 5/10/25%. Three g-estimation approaches were compared: (1) adjusting for confounder *L*; (2) using the IV *Z*; (3) neither. Findings in these simplified scenarios (an effect constant over time and across covariate levels, only the most recent blip of treatment affecting the next outcome), with λ = 5% (Table 1): **IV estimates were similar to the confounding-adjusted estimates**, but with **larger variance** (and a further efficiency loss in the nested case-control sample); the **unadjusted** estimates were **very biased** (bias 0.23–0.27 in the text, +0.17 to +0.25 in Table 1). In the same scenarios with λ = 5%, marginal risk differences/ratios were similar between the SNCFTM and **g-formula** approaches; as the baseline hazard increased, the SNCFTM **overestimated** risk differences/ratios relative to the g-formula (consistent with the rare-failure requirement).

### Application — alcohol intake and endometrial cancer (Nurses' Health Study)

An MR **target-trial emulation** comparing the static strategies "**never drink**" vs "**always ½ drink per day**" (standard drink = 14 g ethanol) on incident endometrial cancer, age 45 to 72, using NHS observational data. Eligibility: women 45–48 y, no cancer history (except non-melanoma skin), no history of alcoholism, intact uterus; the emulation also required a measurement of alcohol intake at baseline and, for the g-estimation, genotyping data used in any of 14 case-control studies nested in the NHS (p. 8). Instrument: a **weighted allele score of 23 SNPs** genome-wide-significant for alcohol intake (and without such an association with age of initiation of regular smoking, ever smoking, cigarettes per day or cessation), treated as randomly assigned. **33,426 eligible women**; genetic data available for **6,462** (the Discussion states 6,492; 219 developed endometrial cancer). The allele-score–alcohol correlation was ≈ **0.06** across age groups; per-SD odds ratios for endometrial cancer ranged **0.82–1.24** over follow-up. The model **converged in only 831 of 1,000 bootstrap samples**; ψ̂ = **0.039** (95% CI −0.450, 5.902), estimated among the eligible women with genetic data. The estimated marginal cumulative risk of endometrial cancer in all 33,426 eligible women (age 45–72; the Discussion writes "age 45 to 75" — a second minor internal inconsistency) was **4.0%** under "never drink" vs **4.3%** under "always ½ drink per day" — risk difference **0.3 percentage points** (95% CI −2.7, 97.8) and risk ratio **1.06** (95% CI 0.31, 44.5). The very wide CIs and non-convergence preclude "any substantive conclusions"; the large variability of the estimate shows, according to the authors, that informative MR of this kind needs much larger samples and/or stronger instruments. (A prior NHS Cox analysis reported an adjusted rate ratio of **0.88**, 95% CI 0.71–1.09, for moderate drinkers [5.0–14.9 g/day] vs non-drinkers.)

## Figures

### Figure 1 (p.5) — causal diagrams
![Figure 1](../source-figures/shi-2021-iv-time-to-event-sncftm/curated/fig-01-page-5.png)

*Causal diagrams depicting the relationship between a time-fixed instrument and (i) a time-fixed exposure and outcome; (ii) a time-fixed exposure and a time-varying outcome; (iii) a time-varying exposure and outcome.* Source: Shi et al. (2021), p.5.

*Figure from Shi et al. (2021), [original source](https://doi.org/10.1186/s12874-021-01449-w). Reproduced under CC BY 4.0.*

### Figure 2 (p.6) — simulation ψ̂ distributions
![Figure 2](../source-figures/shi-2021-iv-time-to-event-sncftm/curated/fig-02-page-6.png)

*Distributions of psi estimates across 1000 iterations using different g-estimation approaches under different data-generating mechanisms with λ = 5%.* (Box plots: hinges = 25th/75th percentile; whiskers to the most extreme values within 1.5×IQR of the hinge; median line; mean = diamond.) Source: Shi et al. (2021), p.6.

*Figure from Shi et al. (2021), [original source](https://doi.org/10.1186/s12874-021-01449-w). Reproduced under CC BY 4.0.*

### Figure 3 (p.9) — application estimating equation + cumulative risks
![Figure 3](../source-figures/shi-2021-iv-time-to-event-sncftm/curated/fig-03-page-9.png)

*Plots of (A) the quadratic form of the estimating equation against possible ψ values and (B) the observed marginal cumulative risks and the marginal cumulative risks under the "never drink" and the "always ½ drink per day" strategies.* Source: Shi et al. (2021), p.9.

*Figure from Shi et al. (2021), [original source](https://doi.org/10.1186/s12874-021-01449-w). Reproduced under CC BY 4.0.*

**Table 1 (p.7)**
*Mean, standard deviation (SD), bias and mean squared error (MSE) of psi estimates using different g-estimation approaches under different data-generating mechanisms* (confounding-adjusted vs IV vs IV-nested-case-control vs unadjusted, by scenario and under/not-under the null).

(Supplementary: S1 time-varying-instrument extension; Supplementary Figures 1–4; Supplementary Tables 1–4.)

## Limitations

Author-stated limitations:

1. **Rare-outcome restriction** — SNCFTMs should only be used with **rare** failures, because the expected conditional counterfactual risks must lie in [0,1] but the blip function leaves the one under the strategy (Ā_{m−1}, **0**) unspecified and so cannot impose bounds on it; if the rare-failure assumption fails, estimates may be invalid. The simulations "suffice to show" this limitation despite their simplified scenarios (§ Results). Estimates of the marginal risks (4.2% in the application) can be used to support the assumption.
2. **Imprecision / non-convergence** — the application's CIs were very wide and the model failed to converge in some bootstrap samples, precluding substantive conclusions; informative MR of this design needs samples much larger than 6,492 women (the number given in the Discussion; 219 cancers) and/or stronger instruments.
3. **Three analytic simplifications** — (a) assumed IV condition (2) held in the presence of selection over follow-up and into the analytical sample; (b) only **one-dimensional parameter** models (multi-dimensional models with L₀×treatment or L_m×treatment product terms — to allow for weaker homogeneity or to compare dynamic strategies — were not used; dynamic-strategy blipping-up for time-varying covariates is undeveloped); (c) assumed **marginal** exchangeability for Z rather than conditional exchangeability.
4. **Static-strategy only** — the SNCFTM compares **static** strategies ("always ½ drink per day, regardless of contraindications for moderate alcohol consumption"), whereas the target trial's per-protocol effect involves a **dynamic** strategy ("unless an absolute contraindication for moderate alcohol consumption arises"); the analysis implicitly assumes contraindication incidence is low enough not to alter the estimate materially.

## Connections

- [src-shi-2021-mr-repeated-measures-smm](src-shi-2021-mr-repeated-measures-smm.md) — the **sibling paper** (ref 5): same authors, the **continuous/additive** analogue using structural *mean* models + g-estimation; this paper is the **failure-time / cumulative-risk** counterpart using SNCFTMs.
- [src-hernan-2020-what-if-ch14-g-estimation-of-structural-nested-models](src-hernan-2020-what-if-ch14-g-estimation-of-structural-nested-models.md) — g-estimation of structural nested models is the estimation machinery; SNCFTMs are the cumulative-failure-time member of that family.
- [src-hernan-2020-what-if-ch17-causal-survival-analysis](src-hernan-2020-what-if-ch17-causal-survival-analysis.md) — causal (failure-time) survival analysis; SNCFTMs target cumulative failure risk under sustained strategies.
- [src-hernan-2020-what-if-ch16-instrumental-variable-estimation](src-hernan-2020-what-if-ch16-instrumental-variable-estimation.md) — the IV-estimation foundation (three IV conditions + homogeneity) extended here to time-varying treatments and failure-time outcomes.
- [src-hernan-2020-what-if-ch22-target-trial-emulation](src-hernan-2020-what-if-ch22-target-trial-emulation.md) — the application is an explicit **target-trial emulation** (ITT vs per-protocol; static strategies) of alcohol → endometrial cancer.
- [src-sanderson-2022-mendelian-randomization-primer](src-sanderson-2022-mendelian-randomization-primer.md) — the MR primer; this paper concerns sustained treatment strategies for failure-time outcomes.
- Referenced in prose (no page yet): **Picciotto, Hernán, Page, Young & Robins 2012** (SNCFTMs, ref 10); **Hernán & Robins 2006** "epidemiologist's dream" (ref 1); ***What If*** as a book (ref 11; chapter pages are linked above); **Swanson et al. 2017** "Nature as a Trialist?" (ref 2); **Robins 1993** structural nested AFT (ref 6); **Tchetgen Tchetgen et al. 2015** / **Martinussen et al. 2017** / **Ying & Tchetgen Tchetgen 2021** structural nested cumulative survival models (refs 7–9); **Swanson 2019** selection-bias-in-IV (ref 18). R code: github.com/joy-shi1/sncftms.

## Common confusions

Per CLAUDE.md Disambiguation Dictionary (Tier 1 Q4 mandatory):

- **ITT vs Per-protocol** — the paper's target-trial emulation defines both contrasts: the **intention-to-treat** analogue (effect of being *assigned* to a strategy, women with low and high values of a dichotomized genetic score being assumed to have been assigned to "never drink" and "always ½ drink per day, unless an absolute contraindication for moderate alcohol consumption arises", respectively) would be "of little interest" here because adherence to the assigned strategies is low (26.8% and 2.9%, respectively); most MR studies therefore estimate an observational analogue of the **per-protocol** effect (effect under *full adherence* to the assigned strategy), which the SNCFTM marginal-risk computation targets for static strategies.
- **Identification vs Estimation** — the IV, homogeneity and rare-failure conditions, with consistency and, for blipping up, no effect-measure modification by time-varying covariates on the multiplicative scale, govern *identification* of the marginal cumulative-risk contrast; **g-estimation of the SNCFTM** (an estimating equation that can be solved by Newton–Raphson, bootstrap CIs), followed by blipping down/up, is the *estimation* layer.
- **Conditional vs Marginal effect measure** — the exponential of the blip function, indexed by ψ, is a *conditional* multiplicative effect (within levels of treatment history and instrument, among those still free of the outcome), which is then converted by blipping down/up (up under the no-modification assumption just named) into *marginal* cumulative risks under each static strategy, which have a "natural interpretation for causal inference" (p. 3), and then into their difference and ratio.

## Quotes

> "A SNCFTM models the ratio of two conditional mean counterfactual outcomes at time k under two treatment strategies which differ only at an earlier time m." (Abstract — Methods)

> "Here we describe an adaptation of this use of SNCFTMs that, under the same rare failure assumption, replaces the sequential exchangeability assumption with IV-type assumptions." (Introduction)

> "SNCFTMs with an instrument are necessarily non-saturated because the fourth condition of homogeneity (i.e., the effect of A_m on Y_k is constant across levels of Z among both the treated and the untreated) implies the absence of product terms between the instrument Z and the treatment A_m." (Methods — G-estimation)

> "This is the reason why most MR studies estimate an observational analogue of the per-protocol effect rather than an observational analogue of the intention-to-treat effect." (Methods — Target trial emulation)

> "The large variability of our estimate shows that informative MR analyses will ultimately require sample sizes much larger than ours—6492 women with genetic data, of whom only 219 developed endometrial cancer over follow-up—and/or stronger instruments." (Discussion)

## Open Questions

1. The method requires a **rare-failure** assumption (counterfactual risks in [0,1], not enforced by the blip) and breaks for common outcomes; the SNCFTM overestimated risk contrasts vs the g-formula as the baseline hazard rose. For which exposure–outcome questions is "rare" rare enough, and can a bound-respecting blip parameterization extend SNCFTM-IV to non-rare failure-time outcomes?
2. The applied MR converged in only 831/1,000 bootstraps with enormous CIs (RR 1.06, 95% CI 0.31–44.5). Beyond "larger samples / stronger instruments", what diagnostics distinguish genuine null-ish effects from estimating-equation pathology (multiple/absent roots) in SNCFTM-IV?
3. The SNCFTM compares only **static** strategies, but the target trial's per-protocol effect is **dynamic** ("unless an absolute contraindication for moderate alcohol consumption arises"). What is the magnitude of bias from approximating a dynamic per-protocol strategy by a static one, and when must the (undeveloped) dynamic-strategy blipping-up be implemented?
4. The Results report 6,462 women with genetic data while the Discussion states 6,492 — a minor internal inconsistency in the source; which is correct, and does it affect the 219-case count or the reported estimates? (Transcribed both here; flagged for the reader.)

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-21 — [hardening-sweep] (full-80 batch5, audit-only — status stays ai-verified): 1 nomenclature-fidelity fix. §Figures supplementary-contents note "eFigures 1–4; eTables 1–4" → "Supplementary Figures 1–4; Supplementary Tables 1–4" — the BMC source consistently names these "Supplementary Figure/Table" throughout (in-text citations + the Additional file 1 description), never the JAMA-family "e" prefix. Beyond-cosmetic (label terms) → page appended to `cross-verify-queue.md` (stale-reverify); GPT /cross-verify deferred to the end-of-run phase. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch5.md`.

</details>
