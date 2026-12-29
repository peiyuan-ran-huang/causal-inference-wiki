---
title: "Negative-control exposures: adjusting for unmeasured and measured confounders with bounds for remaining bias"
type: source
tags:
  - negative-control-exposure
  - unmeasured-confounding
  - residual-confounding
  - SWIG
  - bias-bounds
  - standardization
  - variational-distance
  - observational
  - causal-inference
created: 2026-06-16
last_updated: 2026-12-29
status: cross-verified
sources:
  - flanders2023negativecontrolexposuresadjusting
  - lipsitch2010negativecontrolstool
citation_key: flanders2023negativecontrolexposuresadjusting
study_design: methods-paper
doi: 10.1097/EDE.0000000000001650
paradigm: hybrid
estimand: ATT
audit_scope: facts-only
audited_on: 2026-06-16
audited_by: opus-confirming-ci-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1097/EDE.0000000000001650](https://doi.org/10.1097/EDE.0000000000001650)

# Negative-control exposures: adjusting for unmeasured and measured confounders with bounds for remaining bias

## TL;DR

A methods **Brief Report** (*Epidemiology* 2023;34(6):850–853) by W. Dana Flanders that extends the Flanders et al. (2022) negative-control "balancing" method. That method uses a negative-control exposure **N** to select an *analytic subcohort* — defined by the exposure (E) and N — in which, within strata of measured confounders X, the distribution of the **unmeasured** confounders U among the exposed is similar to that among the unexposed. This paper (1) shows conventional methods (generalized linear models) can adjust for **measured** confounders X jointly with the balancing method's control of **unmeasured** U; (2) defines a **standardized** causal effect summarizing stratum-specific effects, and an estimator of it; and (3) derives an expression for the **residual bias** that remains after adjustment, bounding it by a "balancing" parameter εₓ and a summary **variational distance** Δ between the exposed and unexposed U-distributions. A key consequence: approximate consistency requires only that a *weighted average* of the stratum-specific distributional differences be small — differences can **cancel across strata** of X.

## Background

Negative controls (Lipsitch et al. 2010, [src-lipsitch-2010-negative-controls](src-lipsitch-2010-negative-controls.md)) can be used to detect — and sometimes adjust for — confounding that remains after controlling measured confounders. Flanders et al. (2022) recently described a **"balancing" method**: select a subcohort (the "analytic subcohort"), determined by the exposure E and a negative-control exposure N, such that within the subcohort the U-distribution among the exposed is similar to that among the unexposed. This Brief Report extends that work by (a) integrating conventional adjustment for measured confounders, (b) defining a standardized summary effect and estimator, and (c) deriving and **bounding** the bias that remains.

## Methods

**Setup.** The goal is to estimate the effect of exposure **E** on outcome **Y**, adjusting for known/measured confounders **X** and unmeasured confounders **U**, in a cohort study. **N** is a categorical negative-control exposure. Conditional risks are written $`R_{enx} = P(Y=1\mid E=e, N=n, X=x)`$, with counterfactual versions for $`Y(e)`$. The paper supplies a notation **Table** (key variables, parameters, symbols) and a **Figure**.

**Causal model (SWIG).** The assumed relationships are summarized on a **single-world intervention template** (a SWIG; Richardson & Robins 2013), consistent with assumptions A1–A4:

- **A1** — $`N \perp Y(e) \mid E, X, U`$ and $`Y(e,n) = Y(e)`$: N is conditionally independent of the counterfactual outcome, N has no effect on Y, i.e., N is a negative-control exposure.
- **A2** — $`E \perp Y(e) \mid U, X`$ and $`E \perp Y(e) \mid U, N, X`$: **conditional exchangeability** (given the *unmeasured* as well as measured confounders).
- **A3** — conditional on E, N **should be** associated with any unmeasured confounders U.
- **A4** — counterfactual-model consistency.

An additional effect N→E or E→N can be added to the graph without violating A1–A4.

**Balancing / analytic subcohort.** To adjust for U, select the analytic subcohort so that, within stratum X = x, the U-distribution in the exposed selected by one N-value ($`n_x`$) is approximately equal to that in the unexposed selected by another N-value ($`n_x'`$):
```math
P(U=u\mid E=0, N=n_x', X=x) \approx P(U=u\mid E=1, N=n_x, X=x).
```
Several negative controls can be combined into one categorical N (e.g., N defined from combinations of two binary controls N₁, N₂).

## Identification

**Stratum-specific bias.** Define $`\varepsilon_x`$ as a weighted measure of the residual difference between the exposed and unexposed U-distributions in stratum x. For the stratum-specific estimator $`R_{1n_x x}/R_{0n_x' x}`$ of the causal effect $`CE_{1n_x x}`$, the ratio-scale bias is
```math
B = \frac{R_{1n_x x}/R_{0n_x' x}}{CE_{1n_x x}} = 1 + \frac{\varepsilon_x}{R_{0n_x' x}}, \qquad \Big(1 - \tfrac{|\varepsilon_x|}{R_{0n_x' x}}\Big) \le B \le \Big(1 + \tfrac{|\varepsilon_x|}{R_{0n_x' x}}\Big)\ \text{for each } x.
```
So $`|\varepsilon_x|`$ bounds the stratum-specific residual confounding bias.

**Standardized effect + cancellation across strata.** A summary **standardized causal effect** $`sCE_{1n\cdot}`$ (the ratio of the weighted risks under exposure and under no exposure across strata x, with $`w_x`$ the proportion with X = x among the exposed in the analytic subcohort) is the **standardized causal effect among the exposed subjects in the analytic subcohort** (hence the `estimand: ATT` tag — an effect on the treated, here restricted to the analytic subcohort). Its estimator has little bias, in large samples, if a *weighted average* of the εₓ is small: $`|\sum_x w_x \varepsilon_x| / \sum_x w_x R_{0n_x' x}`$ small. Crucially, stratum-specific distributional differences can **cancel** across strata, so approximate consistency requires only the weighted average — not every individual εₓ — to be small.

**Variational-distance bound.** The summary weighted **variational distance** $`\Delta = \sum_x w_x \sum_u |P(U=u\mid E=1, N=n_x, X=x) - P(U=u\mid E=0, N=n_x', X=x)|`$ satisfies $`\Delta \ge |\sum_x w_x \varepsilon_x|`$, so the bias obeys $`1 - \Delta/\sum_x w_x \hat{R}_{0n_x' x} \le B \le 1 + \Delta/\sum_x w_x \hat{R}_{0n_x' x}`$ (the hat marks the model-fitted risk — this summary bound is stated for the GLM-standardized estimator). Δ can be estimated from a validation study measuring X, U, N₁, N₂.

**Measured-confounder control.** Rather than full stratification, a generalized linear model (assumption A5: $`P(Y=1\mid E=e, X=x) = g^{-1}(\alpha_0 + \alpha_1 e + \alpha_2 x)`$) fit *within the subcohort*, with model-based standardization, adjusts for measured confounders X — so conventional and negative-control adjustment combine in one analysis.

## Results

- **Simulations** (12 scenarios; R code in eAppendix 4): the standardized estimator $`\widetilde{sCE}_{1n\cdot}`$ was in general, under the circumstances considered, **less biased** than the naïve estimator controlling only for measured confounders — though "this advantage need not always hold." Root mean square error was also smaller, "though not universally."
- **Comparison to proximal / double-negative-control methods** (Miao et al.; Cui et al.): those require **both** negative-control exposures **and** outcomes (proxies), with as many categories as U, solving matrix equations contingent on invertibility. The method here requires only **one** negative control (possibly with fewer categories than U), used to select a subcohort in which exposure and U are weakly or un-associated.

## Figures

Causal diagram + notation table. The table is recorded by caption (Convention 11).

### Figure (p.851) — single-world intervention template
![Figure](../source-figures/flanders-2023-negative-control-bounds/curated/fig-page-2.png)

*Single-world intervention template summarizing the assumed causal relationships between exposure E, outcome Y, measured confounders X, unmeasured confounders U, and negative control exposures N₁ and N₂. Additional arrows representing effects between N and E are allowed without violating assumptions A1–A4. N and Y are expected to be associated, with or without conditioning on E.* Source: Flanders (2023), p.851.

*Figure from Flanders (2023), [original source](https://doi.org/10.1097/EDE.0000000000001650). © its authors or publisher; not covered by this repository's licence.*

**Table (p.851) — key variables, parameters, symbols**
Notation glossary: *Key Variables, Parameters, Symbols, and Meanings* — defines Y (outcome), E (exposure), X (measured confounders), U (unmeasured confounders), N (categorical negative-control exposure), $`Y(e)`$ (counterfactual outcome), $`R_{enx}`$ (conditional risk), $`CE_{1n_x x}`$ (causal effect), $`sCE_{1n\cdot}`$ (standardized causal effect), $`w_x`$ (stratum weight), $`\varepsilon_x`$ (x-specific weighted U-distribution difference), and Δ (summary variational distance). Source: Flanders (2023), p.851.

## Limitations

- A short methods **Brief Report**. In applications the residual-bias bound needs an estimate of Δ from a validation study (or, if Y is also measured there, a direct estimate of $`|\sum_x w_x \varepsilon_x|`$). "Absent a validation study or similar information from the literature, the accuracy of the approximation must be based on subject matter expertise, a priori information, and judgment."
- Standardized estimators "can be unstable or nonestimable" if the subcohort is not reasonably large relative to the number of strata.
- The balancing method's validity rests on assumptions A1–A4 (notably A2 conditional exchangeability given U and X, and A3 that N should be associated with U conditional on E).
- Disclosure: W.D.F. owns Epidemiologic Research & Methods, LLC (consulting); the paper states none of the present work was related to that consulting.

## Connections

- [src-lipsitch-2010-negative-controls](src-lipsitch-2010-negative-controls.md) — the foundational negative-controls paper (its ref 1); the negative-control-exposure concept this method builds on.
- [src-flanders-2022-negative-control-identifiability](src-flanders-2022-negative-control-identifiability.md) (*Epidemiology* 33:832–839, the paper's ref 7) — the "balancing" method this Brief Report extends. Referenced in prose (no page yet): **Flanders, Klein, Strickland et al. 2011** (*Epidemiology* 22:59–67) and **Flanders, Strickland & Klein 2017** (*Am J Epidemiol* 185:941–949) (refs 2–3, earlier methods for the detection and the partial correction of residual confounding; the 2011 paper is also cited by [src-weisskopf-2016-imperfect-negative-control-exposures](src-weisskopf-2016-imperfect-negative-control-exposures.md), which lists its author line ending "Klein, Darrow"); the proximal / double-negative-control inference line — **Miao et al.** (refs 4, 11), **Shi et al.** (refs 5–6), **Cui et al. 2023** (ref 12); **Richardson & Robins 2013** SWIGs (ref 8).
- Sibling negative-control method papers in this vault: [src-weisskopf-2016-imperfect-negative-control-exposures](src-weisskopf-2016-imperfect-negative-control-exposures.md) (imperfect negative controls), [src-smith-2012-negative-control-exposures](src-smith-2012-negative-control-exposures.md) / [src-lipsitch-2012-negative-control-exposures](src-lipsitch-2012-negative-control-exposures.md) (paternal-exposure example).

## Common confusions

Per CLAUDE.md Disambiguation Dictionary (Tier 1 Q4):

- **Negative control to *detect* confounding vs to *adjust/reduce* confounding** — much negative-control work (e.g., [src-lipsitch-2010-negative-controls](src-lipsitch-2010-negative-controls.md)) uses N to *detect* residual confounding (a non-null negative-control association flags bias). This paper and the Flanders 2022 method it extends go further: they use N to *reduce/adjust for* unmeasured confounding by selecting an analytic subcohort that is meant to be balanced; this paper then **bounds** the bias that still remains. The deliverable is a bias bound, not a hypothesis test.
- **Conditional exchangeability vs no unmeasured confounding** (cf. Disambiguation "Conditional exchangeability vs No unmeasured confounding") — the method does **not** assume the E–Y relationship is unconfounded by U. Assumption A2 is conditional exchangeability *given U and X*; the whole point of the negative control N is to construct a subcohort in which the unmeasured-confounder distributions are approximately *balanced* across exposure (so that the remaining confounding can be small, and is bounded), because conditional exchangeability given measured X alone may not hold.

## Quotes

> "Negative-control exposures can be used to detect and even adjust for confounding that remains after control of measured confounders."

> "In particular, approximate consistency requires only that a weighted average of the stratum-specific distributional differences be small"

## Open Questions

- The math notation is reconstructed from the pdftotext-layout extract, whose glyph layer degrades subscripts and the prime distinction: the paper distinguishes $`n_x`$ (the N-value selecting the **exposed** into the subcohort) from $`n_x'`$ (the N-value selecting the **unexposed**), and uses subscripted conditional risks $`R_{1n_x x}`$ / $`R_{0n_x' x}`$. These are rendered here in clean form and cross-checked against the surrounding prose; the full proof (Equations 1–5 and steps a–g) is not reproduced.
- `estimand: ATT` is tagged because the standardized effect is defined *among the exposed* — but it is the effect among the exposed **in the analytic subcohort** (a local/conditional effect-on-the-treated), not a whole-population ATT.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-21 — [hardening-sweep] (full-80 batch3, audit-only — status stays ai-verified): clean. 3 blind finders returned 0 candidates; main-agent ch7-lesson spot-check found 0 multi-year citations and no section cross-ref anomaly. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch3.md`.

</details>
