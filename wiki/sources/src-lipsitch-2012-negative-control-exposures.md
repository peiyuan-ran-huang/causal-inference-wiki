---
title: "Negative control exposures in epidemiologic studies (the authors respond)"
type: source
tags:
  - negative-control-exposure
  - paternal-negative-control
  - confounding
  - DAG
  - conditioning
  - intrauterine-exposure
  - observational
  - causal-inference
created: 2026-06-16
last_updated: 2026-12-29
status: cross-verified
sources:
  - lipsitch2012negativecontrolexposures
  - lipsitch2010negativecontrolstool
  - smith2012negativecontrolexposures
citation_key: lipsitch2012negativecontrolexposures
study_design: commentary
doi: 10.1097/EDE.0b013e3182460c23
paradigm: hybrid
audit_scope: facts-only
audited_on: 2026-06-16
audited_by: opus-confirming-ci-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1097/EDE.0b013e3182460c23](https://doi.org/10.1097/EDE.0b013e3182460c23)

# Negative control exposures in epidemiologic studies (the authors respond)

## TL;DR

Lipsitch, Tchetgen Tchetgen & Cohen's reply (*Epidemiology* 2012;23(2):351–352) to George Davey Smith's letter ([src-smith-2012-negative-control-exposures](src-smith-2012-negative-control-exposures.md)). They **agree** that the lack of association of paternal smoking with birth weight strengthens the causal interpretation of the maternal association, and use the example to make three methodological points: (1) a negative control exposure **B** should be evaluated in a model that **includes the exposure of interest A** — conditioning on A closes the path B ← U → A → Y, so that a residual B–Y association can be evidence of a U → Y arrow; (2) **subject-matter knowledge** is essential — paternal smoking *causes* maternal passive smoking, so a paternal–birth-weight association would not by itself invalidate the in-utero interpretation (the observed *lack* of such association is reassuring); (3) the later-life **BMI** outcome is possibly more complicated, with three non-mutually-exclusive explanations for a paternal-smoking association after adjusting for maternal smoking.

## Background

Davey Smith's letter ([src-smith-2012-negative-control-exposures](src-smith-2012-negative-control-exposures.md)) drew attention to paternal exposures as negative control exposures and to his prior use of the design. Lipsitch et al.'s original review ([src-lipsitch-2010-negative-controls](src-lipsitch-2010-negative-controls.md)) had defined the ideal negative control exposure B (their Figure 3); the reply reproduces a **simplified** version of that diagram as the letter's Figure and applies it to Davey Smith's smoking example.

## Methods

The reply reasons on a **causal diagram** for an ideal negative control exposure **B**, the exposure of interest **A**, the outcome **Y**, measured confounders **L**, and possible unmeasured confounders **U** (simplified from Figure 3 of their 2010 paper). Davey Smith's paternal smoking is **B** (negative control exposure), maternal smoking is **A**, and offspring birth weight is **Y**.

## Identification

The central identification point: a negative control exposure **B** should be evaluated **in a model that includes the exposure of interest A**. Even if there is no U → Y arrow, B will still be associated with Y under the alternative hypothesis (A → Y) through the path **B ← U → A → Y**; **conditioning on A** (by including it in the model) **closes this path**, so that a *remaining* B–Y association can be evidence of a causal arrow from the unobserved confounders **U** to the outcome **Y** (i.e., evidence of confounding of the A–Y association), unless B itself affects Y (see the caveat below). In Davey Smith's data, paternal smoking has a univariate association with low birth weight that **disappears** in a model including maternal smoking — the pattern expected when there is no U → Y confounding of the maternal effect.

A **validity caveat** requiring subject-matter knowledge: paternal smoking *causes* maternal passive smoking, so paternal smoking might be associated with the outcome **causally** (not merely as a negative control); observing such an association would therefore not invalidate the in-utero interpretation. Here the **lack** of a paternal-smoking association on birth weight is reassuring.

## Results

For the later-life **BMI** outcome, the authors note it is possibly more complicated because postnatal outcomes could be associated with both in-utero and postnatal exposures. A finding of an association with paternal smoking during pregnancy (**B**) after adjustment for in-utero maternal smoking (**A**) could reflect any combination of three non-mutually-exclusive possibilities:

1. **(i)** uncontrolled confounding of the A → Y association;
2. **(ii)** an additional causal link B → Y via in-utero exposure to passive smoke;
3. **(iii)** that some or all of the A–Y and B–Y associations are due to effects of **postnatal** exposure to smoke from either parent.

That is, the observed association between parental smoking during pregnancy and adiposity may reflect a causal relationship between **postnatal** parental smoking and adiposity, combined with a tendency of parents who smoke during pregnancy to continue smoking after the baby is born.

## Figures

Causal diagram (DAG).

### Figure (p.351) — ideal negative control exposure B
![Figure](../source-figures/lipsitch-2012-negative-control-exposures/curated/fig-page-2.png)

*Causal diagram showing an ideal negative control exposure B for use in evaluating studies of the causal relationship between exposure A and outcome Y, with measured confounders L and possible unmeasured confounders U. This figure is simplified from Figure 3 of Reference 2.* (Reference 2 = Lipsitch et al. 2010, [src-lipsitch-2010-negative-controls](src-lipsitch-2010-negative-controls.md).) Source: Lipsitch et al. (2012), p.351.

*Figure from Lipsitch et al. (2012), [original source](https://doi.org/10.1097/EDE.0b013e3182460c23). © its authors or publisher; not covered by this repository's licence.*

## Limitations

- A short **reply / commentary**, not a primary analysis.
- The later-life BMI interpretation is left **underdetermined** — three non-mutually-exclusive explanations are offered for a paternal-smoking association after adjustment, so the negative control does not, on its own, identify which mechanism operates (consistent with the parent paper's "sensitive but blunt tool" caveat).
- The supplied PDF covers pp.350–351; the reply's own formal reference list (its refs 1–2) would appear on p.352 and is not in the provided extract — the in-text citations are unambiguous (ref 1 = Davey Smith's commentary; ref 2 = Lipsitch et al. 2010).

## Connections

- [src-smith-2012-negative-control-exposures](src-smith-2012-negative-control-exposures.md) — the letter this reply responds to (paired exchange in the same *Epidemiology* issue; their ref 1).
- [src-lipsitch-2010-negative-controls](src-lipsitch-2010-negative-controls.md) — the authors' own original negative-controls review (their ref 2); this reply reproduces a simplified form of its Figure 3 and clarifies the conditioning-on-A requirement for a negative control exposure.
- Concept lineage (no page yet): the **conditioning to close a confounding path** (B ← U → A → Y) is the same confounding-path reasoning developed in [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md).

## Common confusions

Per CLAUDE.md Disambiguation Dictionary (Tier 1 Q4):

- **Why a negative control exposure should be evaluated conditional on the exposure of interest (A)** — if A affects Y, an unconditioned B–Y association is *expected even with no U → Y confounding*, because B is associated with A (and hence Y) through B ← U → A → Y. An unconditioned B–Y association is therefore not by itself evidence of confounding; the B–Y association **after conditioning on A** is the one to look at for a U → Y arrow.
- **A "valid" negative control vs one with its own causal route to Y** — paternal smoking is a *candidate* negative control, but it is not guaranteed valid: it can affect Y causally (paternal smoking → maternal passive smoking → outcome), so a non-null B–Y association need not indicate confounding of the maternal effect. Distinguishing a confounding-only control from one with an independent causal path requires subject-matter knowledge — the same "assumption-dependence" caveat as the parent paper ([src-lipsitch-2010-negative-controls](src-lipsitch-2010-negative-controls.md)).

## Quotes

> "The negative control is used to see whether there is evidence for a causal arrow from unobserved confounders (U) to the outcome (Y). Even if no U→Y arrow exists, B will be associated with Y under the alternative hypothesis (A→Y) through the path B←U→A→Y. Conditioning on (A) by including it in the model will close this path."

> "A potential problem with paternal smoking as a negative control for maternal smoking is that paternal smoking causes maternal passive smoking; therefore, paternal smoking might be associated with the outcome causally. Observing an association of paternal smoking with birth weight would thus not invalidate in utero effects interpretation of the maternal smoking-birth weight association in this study. Nonetheless, the lack of association with paternal smoking in the birth weight case is reassuring."

## Open Questions

- The arrow glyphs in the path expressions (U→Y, A→Y, B←U→A→Y) are reconstructed from the source's typeset arrows (the pdftotext layer renders "→"/"←" as stray digits); the reconstruction is verified against the surrounding prose, which names each arrow.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-21 — [hardening-sweep] (full-80 batch5, audit-only — status stays ai-verified): clean. 1 finder candidate triaged → refuted: §TL;DR attributes the reply to "Lipsitch, Tchetgen Tchetgen & Cohen" while the response letter's formal signatory is Marc Lipsitch alone — but the reply uses "we" / "our paper" on behalf of the three original-paper authors, and the prior 2026-06-16 GPT cross-verify already adjudicated this 3-author attribution in-favour (EXTRACTION-SUSPECT p.352-gap, resolved via the "authors respond" identity). Collective-authorship shorthand; no change. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch5.md`.

</details>
