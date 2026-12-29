---
title: "Sibling comparisons to account for confounding in observational studies"
type: source
tags:
  - sibling-comparison
  - familial-confounding
  - unmeasured-confounding
  - confounding
  - carryover-effect
  - perinatal-pharmacoepidemiology
  - triangulation
  - observational
  - causal-inference
created: 2026-06-16
last_updated: 2026-12-29
status: cross-verified
sources:
  - ahlqvist2026siblingcomparisonsaccount
citation_key: ahlqvist2026siblingcomparisonsaccount
study_design: commentary
doi: 10.1001/jama.2025.22234
paradigm: hybrid
audit_scope: facts-only
audited_on: 2026-06-16
audited_by: opus-confirming-ci-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1001/jama.2025.22234](https://doi.org/10.1001/jama.2025.22234)

# Sibling comparisons to account for confounding in observational studies

## TL;DR

A *JAMA Guide to Statistics and Methods* (Ahlqvist, Lee, Chiu) explaining **sibling comparison** (sibling analysis) — a design that addresses confounding by factors **shared within families** (genetics, early-life environment, socioeconomic background), even when those factors are **unmeasured or unknown**, by comparing exposed vs unexposed individuals *within* sets of two or more siblings (e.g., conditional logistic regression for binary outcomes, stratified Cox regression for time-to-event outcomes). It accompanies Hong et al.'s JAMA study of prenatal acid-suppressant exposure and offspring neuropsychiatric disorders: in a large South Korean pregnancy cohort including 321,738 siblings, adjusting for measured confounders gave an adjusted hazard ratio (aHR) of 1.15 for severe neuropsychiatric disorders, but the **sibling analysis** found no increased risk (aHR 1.00; 95% CI 0.97–1.03 any disorder; aHR 1.00, 95% CI 0.93–1.08 severe) — suggesting the small standard-analysis association may be explained by familial confounders. The Guide catalogs five limitations (non-shared/time-varying confounders, sample-size/power, carryover effects between siblings, amplified exposure-measurement error, limited generalizability to single-child families) and recommends triangulating sibling analyses with designs carrying orthogonal biases, such as negative and positive controls.

## Background

Observational studies estimating an exposure's effect on a patient outcome are vulnerable to **confounding** — factors that influence both the likelihood of receiving the treatment and the patient's prognosis (e.g., if a more aggressive strategy is more likely to be used in patients with poorer prognosis, a simple comparison underestimates its benefit). Conventional adjustment — matching or regression on prognostic characteristics — can only account for **observed/measured** factors; many potential confounders (from genetic predispositions to environmental factors) remain unobserved or unknown. Sibling comparison leverages the assumption that **related individuals are more similar in shared confounders than two unrelated individuals**, so within-family contrasts are unlikely to be explained by factors shared within the family. The method is valuable when substantial familial confounding (genetic, socioeconomic, parental-health) is expected but may not be sufficiently measured.

## Methods

**What the method is.** In a sibling analysis, exposed-vs-unexposed comparisons are made **within sets of two or more siblings**, using models that compare within sibling clusters, such as **conditional logistic regression** for binary outcomes or **stratified Cox regression** for time-to-event outcomes. Because the comparison is made within the sibling set, exposed and unexposed siblings are expected to be similar with respect to many potential confounders, including unmeasured ones; differences in overall outcomes between exposed and unexposed siblings are therefore unlikely to be explained by factors shared within families.

**How it was applied (Hong et al.).** Hong et al. examined whether prenatal exposure to commonly used acid-suppressive medications was associated with increased risk of neuropsychiatric disorders in children, leveraging South Korea's national health-care insurance system. Statistical power in such designs comes primarily from sibling pairs **discordant on both exposure and outcome**.

## Identification

The identifying logic: conditioning on the sibling set holds **shared** familial confounders fixed, so within a family the residual exposure contrast approximates exchangeability **with respect to those shared confounders** — even unmeasured ones. This is *not* unconditional no-unmeasured-confounding: it buys control of **shared** confounding at the cost of three requirements that follow from the limitations the Guide lists — (1) **non-shared (including time-varying) confounders must still be adjusted** (sibling sets do not balance age, birth order, calendar year of birth, or baseline health); (2) **no carryover effects** between siblings (one sibling's exposure/outcome must not affect another's); and (3) enough sibling pairs **discordant on both exposure and outcome** for power. Violations of (1) or (2) (e.g., an unadjusted non-shared confounder, or a carryover path) can re-open bias despite the family-fixed design.

## Results

In Hong et al. (as summarized in this Guide), a large pregnancy cohort included **321,738 siblings (151,737 exposure-discordant pairs)**. Analyzing the full cohort with adjustment for measured confounders, acid suppressants were associated with a small increased risk (**aHR 1.15** for severe neuropsychiatric disorders). Using stratified Cox regression to compare children born to the same mother — the sibling analysis — prenatal acid-suppressant exposure did **not** appear to increase the risk of any neuropsychiatric disorder (**aHR 1.00; 95% CI 0.97–1.03**) or severe neuropsychiatric disorders (**aHR 1.00; 95% CI 0.93–1.08**). A child exposed to maternal acid-suppressive medication was thus no more likely to be diagnosed with a neuropsychiatric disorder than their unexposed sibling — suggesting the small risk from standard analyses may be explained by familial confounders (neuropsychiatric illness is highly heritable, and gastroesophageal–neuropsychiatric co-occurrence is documented). The Guide also reasons about *Helicobacter pylori* infection as a potential **non-shared** unmeasured confounder (it could raise acid-suppressant use and offspring neuropsychiatric risk, biasing the sibling analysis upward); the still-null sibling result without adjusting for it suggests the null is not due to lack of *H. pylori* adjustment.

## Figures

### Figure (p.626) — how a sibling analysis addresses confounding
![Figure](../source-figures/ahlqvist-2026-sibling-comparisons/curated/fig-page-1.png)

*How a Sibling Analysis Addresses Confounding.* A schematic contrasting confounders **unique** to each sibling (nonshared genetics, time-varying health status, varying drug indication) — which affect both the likelihood of exposure and the outcome — against confounders **shared** between siblings (shared genetics, household environment, parental health). Differences in outcomes between siblings may be explained by unique confounders but **not** by shared confounders; a sibling analysis strives to separate the exposure's effect from the effects of confounding factors shared within families (even if unidentified or unmeasured) and from other measured confounding factors. Source: Ahlqvist et al. (2026), p.626.

*Figure from Ahlqvist et al. (2026), [original source](https://doi.org/10.1001/jama.2025.22234). © its authors or publisher; not covered by this repository's licence.*

## Limitations

The Guide lists five limitations (their impact depends on the study question and context; some may be quantified through sensitivity analyses or case-by-case qualitative judgment):

1. **Non-shared confounders unaddressed** — sibling comparisons do not control factors that are *not* shared (age, birth order, calendar year of birth, baseline health — i.e., any time-varying confounder); they must be performed with appropriate adjustment for unshared confounders.
2. **Sample size / power** — assembling sufficiently large samples is typically challenging; power comes mainly from sibling pairs discordant on *both* exposure and outcome, which may be infrequent.
3. **Carryover effects** — sibling comparisons generally assume one sibling's exposure and outcome do not affect another's (no carryover), which may not hold. Example: if maternal BMI affects both acid-suppressant use during pregnancy and offspring neurodevelopment, and first-pregnancy use alters subsequent BMI, the first sibling's exposure can influence the second sibling's exposure and outcome through BMI — a time-varying confounder affected by prior exposure — so the sibling estimate may be biased even after BMI adjustment.
4. **Amplified measurement error** — because the analysis largely focuses on exposure-discordant siblings, the influence of exposure-measurement error can become more pronounced than in analyses of unrelated individuals.
5. **Generalizability** — families with multiple children may differ from single-child families, so generalizability from sibling comparisons to single-child households may be limited.

## Connections

- [src-dahabreh-2024-causal-inference-effects-of-interventions-observational-studies-medical-journals](src-dahabreh-2024-causal-inference-effects-of-interventions-observational-studies-medical-journals.md) — this Guide's ref 1 (Dahabreh & Bibbins-Domingo 2024, *JAMA* 331(21):1845–1853), cited for the general problem of causal inference from observational studies.
- The triangulation pages — [src-lawlor-2017-triangulation-aetiological-epidemiology](src-lawlor-2017-triangulation-aetiological-epidemiology.md), [src-gutierrez-2025-evidence-triangulation](src-gutierrez-2025-evidence-triangulation.md), [src-shapland-2024-quantitative-evidence-triangulation](src-shapland-2024-quantitative-evidence-triangulation.md) — the Guide's closing recommendation is to triangulate sibling analyses with designs carrying *orthogonal* biases.
- The negative-control cluster — [src-lipsitch-2010-negative-controls](src-lipsitch-2010-negative-controls.md) and the Flanders/Lipsitch/Weisskopf NC pages — negative and positive controls are the Guide's examples of designs with orthogonal sources of bias to add to sibling comparisons.
- Perinatal-pharmacoepidemiology siblings — [src-hernandez-diaz-2022-emulating-target-trial-pregnancy](src-hernandez-diaz-2022-emulating-target-trial-pregnancy.md), [src-chiodo-2023-tte-perinatal-pharmacoepidemiology](src-chiodo-2023-tte-perinatal-pharmacoepidemiology.md) — the Guide highlights perinatal pharmacoepidemiology as "one of the best settings" for sibling comparisons (often strong genetic/familial confounding).
- Author overlap: co-author **Yu-Han Chiu** also authored [src-chiu-2020-intergenerational-exposure-interventions](src-chiu-2020-intergenerational-exposure-interventions.md) / [src-chiu-2021-estimating-effect-nutritional-interventions](src-chiu-2021-estimating-effect-nutritional-interventions.md) (and the Batch-2 dietary-substitution methods paper, Chiu & Wen 2025).
- Referenced in prose (no page yet): the sibling-comparison methods literature — **Sjölander, Frisell & Öberg 2022** (*Annu Rev Stat Appl* 9(1):71–94, ref 3), **Sjölander et al. 2016** (carryover effects, *Epidemiology* 27(6):852–858, ref 4), **Frisell et al. 2012** (*Epidemiology* 23(5):713–720, ref 6), **Gustavson et al. 2024** (familial confounding vs measurement error, *Eur J Epidemiol* 39(6):587–603, ref 7); **Robins 1986** (sustained-exposure causal inference / healthy-worker survivor effect, *Math Model* 7(9–12):1393–1512, ref 5); **Hong et al. 2026** (the companion JAMA article, ref 2).

## Common confusions

Per CLAUDE.md Disambiguation Dictionary (Tier 1 Q4):

- **Conditional exchangeability vs no unmeasured confounding** (cf. Disambiguation "Conditional exchangeability vs No unmeasured confounding") — a sibling comparison does **not** deliver unconditional no-unmeasured-confounding. It achieves conditional exchangeability *given the sibling set* with respect to **shared** confounders only; **non-shared** confounders (age, birth order, baseline health — and any time-varying confounder) still violate exchangeability and must be adjusted separately. A null sibling result does not show that all confounding is removed: the Guide notes that unmeasured factors unique to a sibling cannot be empirically assessed.
- **Confounding vs selection bias** (cf. Disambiguation "Confounding vs Selection bias") — the design targets familial *confounding*, but the reliance of power on discordant sibling pairs, and the multiple-vs-single-child generalizability gap, are issues a confounding-control method does not fix; the Guide flags them as distinct limitations rather than confounding that the sibling contrast removes.

## Quotes

> "Sibling comparisons or analyses are used to address confounding factors that are shared within families—such as genetics, early-life environment, and socioeconomic background—even when these factors are unmeasured or unknown."

> "While sibling comparisons offer a valuable way to triangulate findings and address unmeasured confounding in observational studies, incorporating additional designs with orthogonal sources of bias, such as negative and positive controls, is always advisable."

## Open Questions

- This is a short *JAMA Guide to Statistics and Methods* (2 pages, pp.626–627), expository rather than method-developing — hence `study_design: commentary`. `paradigm: hybrid` reflects its blend of a causal-diagram Figure (graphical), counterfactual confounding language, and a Robins-style time-varying-confounding / carryover analysis (it cites Robins 1986); the piece does not itself commit to a named paradigm, so the tag is an inference, hedged.
- `estimand` is intentionally **omitted**: a sibling comparison targets a *within-family conditional* exposure effect, restricted to exposure-discordant siblings in multi-child families (the Guide's generalizability limitation), and the piece reports the applied study's hazard ratios without formally defining a single estimand. It is closest to a conditional/within-stratum effect (CATE-like) but is not named as such in the source.
- The example's numbers (321,738 siblings; 151,737 exposure-discordant pairs; aHR 1.15 full-cohort; aHR 1.00 [0.97–1.03] / 1.00 [0.93–1.08] sibling) are reported **by this Guide as a summary of Hong et al. 2026** (ref 2), not measured in the Guide itself; they are transcribed as the Guide states them.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-21 — [hardening-sweep] (full-80 batch2, audit-only — status stays ai-verified): clean. 3 blind finders (visual / structural / ref-provenance) returned 0 candidates; main-agent ch7-lesson spot-check found 0 multi-year citations and no section/figure cross-ref anomaly (the transcribed Hong et al. 2026 sibling-cohort numbers were source-grounded at ingest and are out of this sweep's scope). Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch2.md`.

</details>
