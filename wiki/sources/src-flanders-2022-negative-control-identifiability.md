---
title: "Negative control exposures: causal effect identifiability and use in probabilistic-bias and Bayesian analyses with unmeasured confounders"
type: source
tags:
  - negative-control-exposure
  - unmeasured-confounding
  - residual-confounding
  - identifiability
  - probabilistic-bias-analysis
  - bayesian
  - SWIT
  - bias-parameter
  - observational
  - causal-inference
created: 2026-06-16
last_updated: 2026-12-29
status: cross-verified
sources:
  - flanders2022negativecontrolexposures
  - lipsitch2010negativecontrolstool
citation_key: flanders2022negativecontrolexposures
study_design: methods-paper
doi: 10.1097/EDE.0000000000001528
paradigm: hybrid
estimand: ATT
audit_scope: facts-only
audited_on: 2026-06-16
audited_by: opus-confirming-ci-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1097/EDE.0000000000001528](https://doi.org/10.1097/EDE.0000000000001528)

# Negative control exposures: causal effect identifiability and use in probabilistic-bias and Bayesian analyses with unmeasured confounders

## TL;DR

An *Epidemiology* 2022 methods paper (Flanders, Waller, Zhang, Getahun, Silverberg, Goodman) that gives **identifiability conditions** under which a single **dichotomous negative-control exposure N** lets you identify certain causal effects of an exposure E on outcome Y when a confounder **U is unmeasured**, and then shows how to **relax** those (strong) conditions with **bias parameters** inside a **probabilistic bias analysis (PBA)** and a fully **Bayesian** analysis. Working in a potential-outcome framework with a Single World Intervention Template (SWIT), the key result (Claim 1): under assumptions A1–A4 plus **either** A5a (`p(E=1|U=u) = p(N=1|U=u)` for all u) **or** A5b (`p(U=u|E=1,N=0) = p(U=u|E=0,N=1)` for all u), the conditional causal effect **CE₁₀** (the effect of exposure among the exposed, in the N=0 stratum) is identified by the ratio of observable risks **R₁₀/R₀₁**. Because A5a/A5b are strong and unverifiable with U unmeasured, a bias parameter ε₁ (Bayesian analogue κ₁) is introduced to model deviations; a worked example studies gender-affirming hormone therapy and suicide attempts in transgender people, using prior TdaP vaccination as the negative control for possible healthcare-utilization confounding.

## Background

Residual confounding often threatens valid effect estimation, especially absent randomization; in a potential-outcome framework, confounding implies **nonexchangeability** (an association of the exposure with the potential outcomes). Negative controls (Lipsitch et al. 2010, [src-lipsitch-2010-negative-controls](src-lipsitch-2010-negative-controls.md)) are one tool to *detect* residual confounding — a **negative-control exposure** is a variable that does not cause the outcome but is associated with the unmeasured confounder. The paper recounts Yerushalmy's early use of paternal smoking as a negative control for the maternal-smoking → birthweight association, and the authors' own prior air-pollution work using next-day pollutant levels as a negative control. Much subsequent work goes *beyond detection* to **adjust for** residual confounding: the authors' earlier "partial correction" method (Flanders, Strickland & Klein 2017), outcome-calibration under rank preservation, and Miao et al.'s **double-negative-control** identification using two proxies for U. This paper's contribution is a set of conditions under which **one** dichotomous negative-control exposure identifies causal effects, plus PBA and Bayesian methods that use the negative control to *partially* correct for confounding while allowing for deviations from the key condition.

## Methods

**Framework + notation.** Potential outcomes; measured confounders X assumed categorical or adequately approximated as categorical, with all results conditional on X (the dependence is suppressed in notation). Key quantities (Table 1):
- `M_en` — number at risk at baseline in the cohort with E=e, N=n.
- `R_en = p(Y=1 | E=e, N=n)` — conditional risk during follow-up.
- `R_enu` — risk among those with E=e, N=n, U=u.
- `R_en(e′)` — counterfactual risk among those with E=e, N=n if E were set to e′.
- `CE_en = R_en(1)/R_en(0)` — causal effect (risk ratio) of E among those with E=e, N=n.
- `PACE = R(1)/R(0)` — population average causal effect.

**Causal model (SWIT).** Figure 1 is a **Single World Intervention Template (SWIT)** (Richardson & Robins 2013, the paper's ref 18) showing E, measured confounders X, unmeasured confounders U, negative control N, and potential outcome Y(e). The assumed relationships are consistent with assumptions A1–A4:

- **A1** — `N ⊥ E, Y(e) | U, X` and `Y(n,e) = Y(e)`: conditional independence between N and (E, Y); N has no effect on Y.
- **A2** — `E ⊥ Y(e) | U, X`: **conditional exchangeability** (given the *unmeasured* U as well as measured X).
- **A3** — conditional on E, X, the negative control is **expected to be associated** with Y and with the unmeasured confounders U.
- **A4** — `R_en(e′) = R_en` and `R_en,u(e′) = R_en,u` if e′ = e: counterfactual-model consistency.

**Ideal vs non-ideal negative controls.** "Ideal" or "U-comparable" negative-control exposures (Lipsitch et al. 2010) should satisfy A1–A4; but variables that are *not* ideal/U-comparable can still satisfy A1–A4, serve as indicators of residual confounding, and be used in the PBA/Bayesian analyses described here.

## Identification

**The strong identifying assumption (Claim 1).** Building on A1–A4, the authors state two assumptions, **either** of which suffices to identify `CE₁₀`:
- **A5a** — `p(E=1 | U=u) = p(N=1 | U=u)` for all u (equality of the conditional distributions of E and N given U); **or**
- **A5b** — `p(U=u | E=1, N=0) = p(U=u | E=0, N=1)` for all u (the U-distribution is the same in the two contrasted groups).

**Claim 1:** under A1–A4 and (A5a or A5b): (i) `R₁₀(0) = R₀₁`; and (ii) `CE₁₀` is identified by the ratio of **observable** risks `R₁₀ / R₀₁`. Intuitively, the distortion from U's association with exposure is compensated by U's association with the negative control; under A5b the distribution of U is the same in the groups being compared. The authors note A5a/A5b differ from Sofer et al.'s equidistributional-confounding assumption (which concerns a negative-control *outcome*) and from Miao et al.'s "confounding bridge" assumption.

**Relaxing A5 with bias parameters.** Because A5a/A5b are strong and, with U unmeasured, **unverifiable**, a bias parameter ε₁ is introduced (A5c) on the odds scale:
```math
\text{A5c:}\quad \frac{R_{10}(0)}{1-R_{10}(0)} = \varepsilon_1\,\frac{R_{01}}{1-R_{01}}.
```
Using risk *odds* keeps `0 < R₁₀(0) < 1` for `ε₁ ∈ (0, ∞)`. Substituting `R₁₀(0) = ε₁R₀₁/(1 − R₀₁ + ε₁R₀₁)` into `CE₁₀ = R₁₀/R₁₀(0)` gives a bias-adjusted estimator (Equation 5). The bias parameter ε₁ equals the ratio of the unadjusted estimator `R₁₀/R₀₁` to the causal effect (a **confounding risk ratio**) times `(1 − R₀₁(1 − ε₁))`; for rare outcomes that factor ≈ 1, so ε₁ ≈ the confounding risk ratio. A symmetric parameter ε₂ (A5d, Equation 6) handles `CE₀₁`; under A1–A4 and A5a/A5b, `CE₀₁ = CE₁₀`, also identified as `R₁₀/R₀₁`.

**Other effects (A6, A7).** `CE₁₁`, `CE₀₀` and PACE are not generally identified as `R₁₀/R₀₁` under A1–A4/A5b; they become identifiable under an additional **multiplicative homogeneity** assumption (A6: `R_enu(e′) = e^{β₁·e′} R_0nu`), which makes all `CE_en` and PACE equal `e^{β₁}`. Supplementary bias parameters ε₃, ε₄ (A7: `CE₁₁ = (1/ε₃)CE₁₀`, `CE₀₀ = (1/ε₄)CE₁₀`) allow PBA for these effects, but rely on the strong multiplicative assumption and are viewed as secondary.

**Probabilistic bias analysis + Bayesian.** A Monte-Carlo PBA samples ε₁ from a specified prior, applies the bias model to get `R₁₀(0)`, accounts for random error by sampling risks from binomial distributions, applies Equation 5, and builds a simulation interval. A fully **Bayesian** formulation (Appendix) places priors on `R₁₀`, `R₀₁` and parameters κ₁, κ₂ (the Bayesian analogues of ε₁, ε₂), using log-normal priors for κ and beta priors for the risks; the posterior for the analysis of `CE₁₀` is a product of two beta distributions and a log-normal, sampled directly.

## Results

Worked example: the possible effect of **gender-affirming hormone therapy** on risk of **suicide attempts** in transgender people, using data from two California health plans (people ≤20 years old on 31 December 2015 with a transgender-specific diagnosis by age 20). Exposure E = receiving gender-affirming hormones or puberty-suppression therapy at/before age 20; outcome Y = ≥1 episode of self-inflicted injury or poisoning, or any hospitalization/ER visit for a mental-health problem, during a 1-year follow-up from age 20; negative control N = recorded receipt of **TdaP vaccine** at/before age 20 (chosen because of possible confounding by healthcare utilization).

- Crude risk ratio **cRR = 0.88**; Mantel–Haenszel risk ratio adjusted for the negative control **mRR = 0.88 (95% CI 0.56, 1.4)** (Table 3). The abstract reports the hormone-therapy association as RR = 0.9.
- The negative control was associated with risk — among the exposed **RR₁ = 1.7 (95% CI 0.76, 3.8)** and among the unexposed **1.7 (95% CI 1.1, 2.6)** (the abstract gives RR = 1.7), suggesting residual confounding.
- Observed risks `R₁₀ = 0.087`, `R₀₁ = 0.17` (Table 3).
- **PBA**: with a log-normal prior for ε₁ (median 1; ratio of 10th percentile to median = 0.5, so 10th and 90th percentiles 0.50 and 2.0, i.e., ε₁ in this range with 80% prior probability), the 95% **simulation interval** for the confounding-adjusted effect was **0.17 to 1.6, median 0.52** (the abstract rounds the median to 0.5).
- **Bayesian**: with a log-normal prior for κ₁ (median 1; ratio of median to 10th percentile 0.5) and uninformative priors elsewhere, the 95% **credibility interval** was **(0.19, 1.7), median 0.54**; a sensitivity analysis doubling the prior variance widened it to **(0.16, 2.1)** — "but not … substantially so," suggesting some robustness.

The PBA simulation interval and the Bayesian credibility interval were similar, as expected.

## Figures

Tables: fidelity owned by the visual confirming audit; recorded here by caption (Convention 11).

### Figure 1 (p.833) — Single World Intervention Template
![Figure 1](../source-figures/flanders-2022-negative-control-identifiability/curated/fig-01-page-2.png)

*Single World Intervention Template showing assumed causal relationships. E represents exposure, X measured confounder(s), U unmeasured confounder(s), N a negative control, and Y(e) the potential outcome if E were set to e.* Source: Flanders et al. (2022), p.833 (ref 18 = Richardson & Robins 2013 SWIGs).

*Figure from Flanders et al. (2022), [original source](https://doi.org/10.1097/EDE.0000000000001528). © its authors or publisher; not covered by this repository's licence.*

### Figure 2 (p.837) — probabilistic-bias-analysis histogram
![Figure 2](../source-figures/flanders-2022-negative-control-identifiability/curated/fig-02-page-6.png)

*Histogram showing the distribution of confounding-adjusted causal effect estimates from probabilistic bias analysis. CE₁,₀ is the causal effect of exposure among the exposed with N = 0. Figure is available in color online.* Source: Flanders et al. (2022), p.837.

*Figure from Flanders et al. (2022), [original source](https://doi.org/10.1097/EDE.0000000000001528). © its authors or publisher; not covered by this repository's licence.*

**Table 1 (p.834) — parameter definitions**
*Summary of Parameter Definitions and Relationship to Causal Effects* — defines `M_en`, `R_en`, `R_enu`, `R_e.`, `RR_e.`, `Y(e)`, `R_en(e′)`, `R_enu(e′)`, `CE_en`, and the bias parameters ε₁ (κ₁), ε₂ (κ₂), ε₃, ε₄. Source: Flanders et al. (2022), p.834.

**Table 2 (p.836) — example data**
*Distribution of Self-harm Episodes (Y), Hormone Use (E), Prior Vaccination (N)* — counts by (Y, E, N): E=Yes/N=Yes → 10 (Y=1+) / 58 (Y=0); E=No/N=Yes → 30 / 152; E=Yes/N=No → 11 / 116; E=No/N=No → 42 / 380. Source: Flanders et al. (2022), p.836.

**Table 3 (p.837) — estimated parameters**
*Summary of Estimated Values of Selected, Identifiable Parameters in the Example* — cRR 0.88, mRR 0.88, RR₁ 1.7, RR₀ 1.7, R₁₀ 0.087, R₀₁ 0.17. Source: Flanders et al. (2022), p.837.

## Limitations

- The key identifying assumption (A5a or A5b) is **strong** and, with U unmeasured, **unverifiable** — hence the bias-parameter relaxation. PBA/Bayesian results depend on the researcher-supplied prior distribution for the bias parameter (ε₁/ε₂ or κ₁/κ₂), informed "to the extent possible" by subject-matter knowledge.
- An association between a negative control and the outcome can reflect biases **other than** nonexchangeability (e.g., misclassification, model misspecification); the analyses are not designed to correct for those.
- The paper identifies `CE₁₁`, `CE₀₀` and the population average effect (PACE) under the additional, strong **multiplicative-effect** assumption (A6); the authors view those extensions as **secondary**.
- Absent assumptions like A5b, the bias parameters κ₁/κ₂ (or ε₁/ε₂) are **not identifiable**, though "indirect learning" about them is possible via the identifiable parameters.

## Connections

- [src-lipsitch-2010-negative-controls](src-lipsitch-2010-negative-controls.md) — the foundational negative-controls paper (this paper's ref 8); the source of the "ideal / U-comparable negative control" concept; such controls should satisfy A1–A4, but others can too.
- [src-flanders-2023-negative-control-bounds](src-flanders-2023-negative-control-bounds.md) — the **successor** Brief Report by the same lead author: it abstracts this paper's balancing idea into an explicit "analytic subcohort" selection and adds **residual-bias bounds** (it cites this 2022 paper as its ref 7, the "balancing" method it extends).
- [src-weisskopf-2016-imperfect-negative-control-exposures](src-weisskopf-2016-imperfect-negative-control-exposures.md) — sibling NC-method paper on **imperfect** negative controls; complementary treatment of non-ideal NCs (this paper likewise allows non-U-comparable controls to be used for bias analysis).
- [src-smith-2012-negative-control-exposures](src-smith-2012-negative-control-exposures.md) / [src-lipsitch-2012-negative-control-exposures](src-lipsitch-2012-negative-control-exposures.md) — the paternal-exposure NC exchange; this paper invokes the same Yerushalmy paternal-smoking exemplar (its refs 3–4).
- Referenced in prose (no page yet): the authors' precursor methods — **Flanders, Strickland & Klein 2017** (*Am J Epidemiol* 185:941–949, ref 10, "partial correction"), **Flanders, Klein, Darrow et al. 2011** (*Epidemiology* 22:823–826, ref 5, spatial residual-confounding detection) and **Flanders, Klein, Strickland et al. 2009** (*Epidemiology* 20:S44–S45, ref 6); the proximal / double-negative-control line — **Miao, Geng & Tchetgen Tchetgen 2018** (*Biometrika* 105:987–993, ref 14), **Miao, Shi & Tchetgen Tchetgen 2018** ("confounding bridge," ref 20), **Shi et al. 2020** (ref 15), **Kuroki & Pearl 2014** (ref 16); **Sofer et al. 2016** (equidistributional confounding / negative-outcome control, ref 19); **Richardson & Robins 2013** SWIGs (ref 18).

## Common confusions

Per CLAUDE.md Disambiguation Dictionary (Tier 1 Q4):

- **Identification vs estimation** (cf. Disambiguation "Identification vs Estimation") — the paper's core contribution is an **identification** result: stating the assumptions (A1–A4 + A5a/A5b) under which the causal estimand `CE₁₀` is a function of the observed-data distribution (specifically `R₁₀/R₀₁`). The estimation step — plugging in sample risks, or running the PBA/Bayesian Monte-Carlo — is downstream and comparatively routine. The bias parameters relax the *identifying* assumption, and the estimate is then bias-adjusted (Equation 5).
- **Identifiability vs identifying assumption** (cf. Disambiguation "Identifiability vs Identifying assumption") — A5a/A5b are *identifying assumptions* (untestable inputs the analyst must defend); *identifiability* is the resulting property that `CE₁₀` can be recovered from observables. The paper is explicit that the identifying assumption is "strong and, with U unmeasured, unverifiable", which is why the authors relax it with a bias parameter.
- **Conditional exchangeability vs no unmeasured confounding** (cf. Disambiguation "Conditional exchangeability vs No unmeasured confounding") — A2 is conditional exchangeability *given U and X*; the method is meant for the case in which plain exchangeability given measured X alone does **not** hold (residual confounding by the unmeasured U). The negative control is used as a reflection of the exposure's associations with U; it does not generally replace conditioning on U.

## Quotes

> "Numerous approaches can adjust or account for measured confounders, including restriction, control, or adjustment by stratification or modeling in the analysis, difference in difference and regression discontinuity analyses, and use of instrumental variables."

> "Absent assumptions (such as A5b), parameters κ1 and κ2 or bias parameters ε1 and ε2 are not identifiable; however, 'indirect learning' is possible"

## Open Questions

- The algebra (Equations 1–6, A5c/A5d/A6/A7, and the Appendix posterior) is reconstructed from the pdftotext-layout extract, whose glyph layer badly degrades subscripts, the prime distinction (`R_en` vs `R_en(e′)`), Greek letters (ε, κ, β) and fraction bars. The load-bearing results — Claim 1, the A5a/A5b conditions, the odds-form bias model A5c, and the identification `CE₁₀ = R₁₀/R₀₁` — are rendered here in clean canonical form and cross-checked against the surrounding prose; the full derivations are not reproduced.
- `estimand: ATT` is tagged because the primary identified effect `CE₁₀` is the **effect of exposure among the exposed** (specifically the E=1, N=0 stratum) — an effect-on-the-treated, restricted to the no-negative-control subgroup, with its symmetric partner `CE₀₁` being the effect among the unexposed. The **population average causal effect (PACE / ATE)** and `CE₁₁`, `CE₀₀` are identified only *secondarily*, under the additional multiplicative-effect assumption A6 — so they are noted in prose rather than co-tagged as a primary estimand.
- The example's `R₁₀ = 0.087` / `R₀₁ = 0.17` and the two NC risk ratios (1.7 among exposed and unexposed) are transcribed from Table 3; the paper labels the unexposed NC risk ratio inconsistently (text "RR₂", Table 3 "RR₀").

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-21 — [hardening-sweep] (full-80 batch3, audit-only — status stays ai-verified): 1 cosmetic glyph fix (not queued) — §Quotes verbatim blockquote used a Latin small-letter epsilon (ɛ, U+025B) for the first bias parameter and Greek ε (U+03B5) for the second; normalized "ɛ1"→"ε1" (Greek) to match the second parameter and the page's own body convention (ε₁/ε₂). Pure codepoint normalization, no visible/semantic change → cosmetic, no stale-reverify queue line (per the cosmetic boundary). Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch3.md`.

</details>
