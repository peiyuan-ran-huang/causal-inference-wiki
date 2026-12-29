---
title: "On the use of imperfect negative control exposures in epidemiologic studies"
type: source
tags:
  - negative-control-exposure
  - imperfect-negative-control
  - U-comparability
  - faithfulness
  - confounding
  - DAG
  - observational
  - causal-inference
created: 2026-06-16
last_updated: 2026-12-29
status: cross-verified
sources:
  - weisskopf2016commentaryuseimperfect
  - lipsitch2010negativecontrolstool
citation_key: weisskopf2016commentaryuseimperfect
study_design: commentary
doi: 10.1097/EDE.0000000000000454
paradigm: hybrid
audit_scope: facts-only
audited_on: 2026-06-16
audited_by: opus-confirming-ci-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1097/EDE.0000000000000454](https://doi.org/10.1097/EDE.0000000000000454)

# On the use of imperfect negative control exposures in epidemiologic studies

## TL;DR

A *Commentary* (*Epidemiology* 2016;27(3):365–367) by Weisskopf, Tchetgen Tchetgen & Raz that extends the Lipsitch et al. (2010, [src-lipsitch-2010-negative-controls](src-lipsitch-2010-negative-controls.md)) negative-control-exposure framework from **ideal** negative control exposures — a variable **B** that is "U-comparable" with the exposure (A)–outcome (Y) relationship and that **does not cause Y** — to **imperfect** ones (**B′**), whose causal effect on Y is *uncertain* (a dashed B′→Y arrow). Their central point: although a *non-null* B′–Y association (in a model that includes A) is uninterpretable (it could be residual confounding **or** a true B′→Y effect), a *null* B′–Y association in such a model would still imply **both** no causal B′→Y effect **and** no residual confounding of the A–Y association — provided B′ is U-comparable with A and a **faithfulness** assumption rules out an exact cancellation of an equal-and-opposite confounding path against a true causal path. Hence negative control exposures whose causal status is uncertain can still be useful, depending on the results obtained; a negative control exposure may be most useful when one has a strong prior on the direction of the confounding bias.

## Background

Lipsitch, Tchetgen Tchetgen & Cohen (2010, [src-lipsitch-2010-negative-controls](src-lipsitch-2010-negative-controls.md)) described the use of negative controls to detect suspected and unsuspected confounding in observational studies. For a negative control **exposure**, the principle relies on a variable **B** that is **"U-comparable"** with the A–Y relationship of interest: the unobserved common causes of B and Y are the same as the unobserved common causes of A and Y (on a DAG, B has the same incoming arrows from uncontrolled variables as A). An **ideal** negative control exposure additionally requires that **B does not cause Y** (and Y does not cause B). In that ideal case, a B–Y association — when A is in a regression of Y on A and measured covariates — implies residual confounding, whereas a null B–Y association implies no empirical evidence of residual confounding.

The commentary's motivating question: what if one does **not** know whether a candidate variable (**B′**) is causally associated with the outcome Y? Can such a variable still serve as a negative control exposure?

## Methods

The argument is developed on two causal diagrams (the paper's single Figure, panels A and B):

- **Panel A — ideal negative control exposure B**: B is U-comparable with A (same incoming arrows from the unobserved common causes U) and does not cause Y. B need not share the *controlled* common causes (L, boxed) of A–Y, "but in practice they often do."
- **Panel B — imperfect negative control exposure B′**: B′ is U-comparable with A, but whether B′ causally affects Y is **uncertain** (drawn as a dashed B′→Y arrow).

**U-comparability** is the shared-unmeasured-confounding condition: the unobserved common causes of (B, Y) are identical to those of (A, Y). It is a structural statement about the uncontrolled part of the DAG, not about the controlled covariates L.

## Identification

**Ideal case (B).** A B–Y association in a model that includes A and measured covariates ⇒ residual confounding of A–Y; a null B–Y association ⇒ no empirical evidence of residual confounding.

**Imperfect case (B′).** A *non-null* B′–Y association (in a model with A) is **uninterpretable** — one cannot tell residual confounding from a true B′→Y causal relation. But a *null* B′–Y association (in a model with A), when B′ is U-comparable with A, implies **both** no causal B′→Y association **and** no residual confounding of A–Y — under the **faithfulness** assumption (so that an equal-and-opposite confounding path and true causal path do not exactly cancel). The authors note the null is an estimate subject to uncertainty, but the same uncertainty attends a null association for an *ideal* B and its implication of no residual confounding.

**The one additional assumption** (beyond those for negative control exposures generally), needed when the B′–Y causal relation is uncertain: there is **no** residual confounding bias between B′ and Y of **equal magnitude but opposite direction** to the true B′–Y causal association — otherwise the estimated B′ effect would appear null despite a true B′–Y causal association. Such "pathological" situations can be ruled out on the basis of faithfulness arguments, "which will often be reasonable in health-related applications."

**Strong prior on bias direction.** A negative control exposure "may be most useful when one has a strong prior as to the direction of possible confounding bias": if the confounding bias were directed *away from the null* causal association, then a null B′–Y association would imply no residual confounding of A–Y.

**Measurement error.** If B′ is measured less accurately than A, a B′–Y association could look null while A–Y does not, despite similar causal effects on Y; this would "presumably be less of an issue" if B′ is measured at least as accurately as A. The authors stress this is **not an extra assumption** of imperfect negative controls — the same concern holds for an ideal B (a poorly measured ideal B can yield a spurious null).

**B′→A caveat.** If B′ causes A (an arrow not drawn in Panel B), then conditioning on A opens the path **B′→A←U→Y**; if its magnitude equals and opposes the direct effect B′→Y, a null B′–Y association would not necessarily reflect a lack of residual confounding of A→Y. Again held to be rare by faithfulness; the analogous concern (B→A) applies to ideal negative control exposures too — though not, for example, to ozone on a day *after* the day of interest.

## Results

The argument is illustrated with worked examples:

- **Ideal — future air pollution.** Ozone on day +1 (the day *after* asthma emergency-room visits are assessed on day 0) can serve as an ideal negative control exposure for the day −1 ozone → asthma association: day +1 ozone cannot have caused a day-0 attack, so any day +1 ozone–asthma association (in a model with both day −1 and day +1) indicates residual confounding (Flanders et al. 2011; extended to spatial analyses by the same authors).
- **Imperfect — paternal smoking.** For maternal smoking (A) → offspring birth weight (Y), **paternal smoking** is used as the negative control exposure (B′) — it could in theory affect birth weight. Modeled alone, paternal smoking was associated with birth weight; in mutually adjusted models the paternal–birth-weight association was null while the maternal association (lower birth weight) persisted (Davey Smith 2008, 2012 — [src-smith-2012-negative-control-exposures](src-smith-2012-negative-control-exposures.md)). The null paternal association *could* arise if residual confounding (B′←U→Y) were equal and opposite to a true causal effect (B′→Y), but the authors "believe such a pathological scenario to be rare as dictated by faithfulness," so the more probable reading is no true paternal→birth-weight effect and hence no residual confounding of the maternal association (assuming U-comparability).
- **Imperfect — particulate matter and autism.** Two studies examined maternal particulate-matter (PM) exposure across pregnancy trimesters and offspring autism spectrum disorder (ASD); modeling trimesters simultaneously, only third-trimester PM was associated (higher ASD odds), with null associations for other trimesters (Kalkbrenner et al. 2015; Raz et al. 2015). The authors argue that faithfulness would rule out the alternative that confounding exactly negates a true first-trimester effect. PM on one day can include PM from the day before (a B′→A arrow), but this weakens with time and "after a 3-month interval would be completely gone," so expert knowledge on the exposures allows the authors to rule out the concern that conditioning on A could mask a true B′→Y effect.

Conclusion: greater use of negative controls could bring great strength to many studies; while negative control exposures that absolutely could not cause the outcome are ideal, this is **not** an absolute requirement, and variables with a more uncertain causal influence "should still be considered" — their utility depending more heavily on the results obtained, but in some scenarios serving as "a powerful tool for causal inference."

## Figures

Causal diagram (single Figure, two panels A & B).

### Figure (panels A & B, p.366) — ideal vs imperfect negative control exposure
![Figure](../source-figures/weisskopf-2016-imperfect-negative-control-exposures/curated/fig-page-2.png)

*A, Causal diagram showing an ideal negative control exposure B for use in evaluating studies of the causal relationship between exposure A and outcome Y. B should ideally have the same incoming arrows as A. To the extent this criterion is met, B is called U-comparable with A. In theory, an ideal negative control exposure B does not need to share incoming arrows with controlled variables (represented as L with the box around it), but in practice an ideal B usually will. B, Causal diagram showing an imperfect negative control exposure B′, for which the association with the outcome Y is uncertain (represented as the dashed arrow between B′ and Y).* Source: Weisskopf et al. (2016), p.366.

*Figure from Weisskopf et al. (2016), [original source](https://doi.org/10.1097/EDE.0000000000000454). © its authors or publisher; not covered by this repository's licence.*

## Limitations

- A short **Commentary**, not a primary analysis: it argues a methodological extension and re-interprets others' published examples rather than reporting new data.
- The central guarantee for imperfect negative controls rests on a **faithfulness** assumption: a null B′–Y association is informative only if an equal-and-opposite confounding-vs-causal cancellation (where B′→A, also one through the B′→A←U→Y path) can be excluded. The authors believe such scenarios "to be rare as dictated by faithfulness", but this is a judgement, not a testable guarantee.
- Interpreting a *null* requires the usual caveat that a null is an estimate subject to some uncertainty; a B′ measured less accurately than A could also look null because of measurement error. Both concerns hold for an ideal B too.

## Connections

- [src-lipsitch-2010-negative-controls](src-lipsitch-2010-negative-controls.md) — the negative-controls paper this commentary **extends** (its ref 1); Weisskopf et al. carry the U-comparability + ideal-negative-control-exposure machinery from Lipsitch et al. to the imperfect-B′ case.
- [src-smith-2012-negative-control-exposures](src-smith-2012-negative-control-exposures.md) — Davey Smith's paternal-smoking negative-control-exposure example (Weisskopf's refs 7–8), reused here as the worked imperfect-negative-control illustration; see also the paired reply [src-lipsitch-2012-negative-control-exposures](src-lipsitch-2012-negative-control-exposures.md) (the conditioning-on-A subtlety the B′→A caveat echoes).
- Referenced in prose (no page): **Flanders, Klein, Darrow et al. 2011** (*Epidemiology* 22:59–67 and 22:823–826, refs 2–3 — the future-air-pollution negative-control-exposure method; **distinct** from the later sole/lead-author W. Dana Flanders papers); faithfulness sources **Spirtes, Glymour & Scheines 2001**, **Pearl 2000**, **Hernán & Robins 2015** (refs 4–6); the autism examples **Kalkbrenner et al. 2015** and **Raz et al. 2015** (refs 9–10).

## Common confusions

Per CLAUDE.md Disambiguation Dictionary (Tier 1 Q4):

- **Ideal vs imperfect negative control exposure** — an *ideal* negative control exposure B is U-comparable with A **and** definitely does not cause Y, so any B–Y association (in a model that includes A) signals residual confounding; an *imperfect* one (B′) is U-comparable but of uncertain causal effect on Y, so only a *null* B′–Y association is informative (a non-null one cannot separate confounding from a true B′→Y effect). The commentary's argument for the imperfect case relies on faithfulness.
- **U-comparability vs conditional exchangeability / no unmeasured confounding** (cf. Disambiguation "Conditional exchangeability vs No unmeasured confounding") — U-comparability is **not** an assumption that A–Y is unconfounded; it is the weaker, *relative* condition that B (or B′) shares the **same** unobserved common causes with Y as A does. A negative control exploits that shared structure precisely *to test for* the residual (unmeasured) confounding that would violate conditional exchangeability — it does not assume that confounding away.

## Quotes

> "By U-comparable, it is meant that the unobserved common causes of B and Y are the same as the unobserved common causes of A and Y."

> "If such a variable (B′ in Fig. B) is still U-comparable with the exposure of interest (A), then a finding of no B′–Y association (in a model with A) would imply both no causal association between B′ and Y and no residual confounding of the A–Y association (under the faithfulness assumption, discussed further below)."

## Open Questions

- The arrow glyphs in the path expressions (B′←U→Y, B′→Y, B′→A←U→Y, B→A←U→Y, B←U→Y) are taken from the source's typeset arrows; they are preserved as printed and cross-checked against the surrounding prose, which names each path.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-22 [stale-reverify / cross-verify]: full-range cross-verify (re-verify C; verifier codex(gpt-5.5); converged round 3). 2 fidelity fixes: (i) §Background U-comparability gloss "(on a DAG, B and Y have the same incoming arrows from uncontrolled variables)" → "(on a DAG, B has the same incoming arrows from uncontrolled variables as A)" — source p.366: "B should ideally have the same incoming arrows as A"; U-comparability is between B and the exposure A, not between B and Y; (ii) §TL;DR removed false scare-quotes around "especially" — the source says "may be most useful when one has a strong prior…", not "especially", so the quotation marks falsely implied a source word. Report: `_meta/audit-reports/2026-06-22-reverify-c-full-range.md`. Stays ai-verified.

</details>
