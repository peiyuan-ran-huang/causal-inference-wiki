---
title: "Well-defined interventions for nutritional studies: from target trials to nutritional modeling"
type: source
tags:
  - TTE
  - nutrition
  - well-defined-intervention
  - consistency
  - observational
  - causal-language
  - energy-partition-model
  - isocaloric
  - dietary-substitution
created: 2026-06-21
last_updated: 2026-12-29
status: cross-verified
sources:
  - chiu2022welldefinedinterventionsnutritional
citation_key: chiu2022welldefinedinterventionsnutritional
study_design: commentary
doi: 10.1093/ajcn/nqab343
paradigm: Robins
audit_scope: facts-only
audited_on: 2026-06-21
audited_by: opus-confirming-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1093/ajcn/nqab343](https://doi.org/10.1093/ajcn/nqab343)

# Well-defined interventions for nutritional studies: from target trials to nutritional modeling

## TL;DR

This editorial by Yu-Han Chiu uses a simulated nutritional example from Tomova et al. (ref 1) to show how different dietary causal questions (total effect of sugar, total effect of alcohol, relative/substitution effect of sugar vs. alcohol) map to distinct target trials with well-defined interventions, and how biased estimates from models that omit dietary components can be understood as a consequence of ill-defined interventions (refs 4, 5).

## Background

Tomova et al. (ref 1) discuss the implications of different modeling approaches (all-components model, standard multivariate model, residual model) for estimating total and average relative causal effects of dietary components on an outcome. This editorial expands on that discussion in the context of the target trial approach (refs 2, 3), linking each causal effect of a dietary strategy to a specific hypothetical randomized trial and then to statistical modeling. The editorial draws on the framework of compound treatments and multiple versions of treatment (refs 4, 5) and the call for well-defined hypothetical interventions (refs 6, 7).

## Methods

The source does not present original methods. It uses Tomova et al.'s (ref 1) simulated example, in which 7 dietary components (sugar, carbohydrates, fiber, saturated fat, unsaturated fat, protein, and alcohol) are expressed in calorie units (1 unit = 100 calories). The editorial assumes no measurement errors, no loss to follow-up, and complete adherence. It describes 3 target trials:

- **Trial 1** (total effect of sugar): Arm 1 assigns 100 calories/day of sugar (~25 grams/day) and no alcohol; Arm 2 assigns no sugar and no alcohol. In both arms, the other 5 dietary components are assigned to levels based on baseline intake values. Follow-up: 12 weeks. Outcome: fasting glucose.

- **Trial 2** (total effect of alcohol): Arm 1 assigns 100 calories/day of alcohol (~250 ml/day of beer) and no sugar; Arm 2 assigns no alcohol and no sugar. Other components at baseline levels. Follow-up: 12 weeks.

- **Trial 3** (relative effect of sugar compared with alcohol, i.e., isocaloric substitution): Arm 1 assigns 100 calories/day of sugar and no alcohol; Arm 2 assigns 100 calories/day of alcohol and no sugar. Other components at baseline levels. Follow-up: 12 weeks. Because both arms have the same total energy, the mean difference estimates the effect of substituting sugar for alcohol, independent of total energy intake.

The editorial then links these target trials to statistical models:

- **All-components model** (energy partition model, Equation 1): `Glucose = f0 + f1*sugar + f2*carbohydrates + f3*fiber + f4*saturated_fat + f5*unsaturated_fat + f6*protein + f7*alcohol`. Under this model, `f1` estimates the total effect of sugar (trial 1), `f7` estimates the total effect of alcohol (trial 2), and `f1 - f7` estimates the relative effect (trial 3).

- **Simple model** (Equation 2): `Glucose = a0 + a1*sugar`. This model corresponds to an ill-defined nutritional exposure that specifies sugar only (ref 10), and in observational studies with unmeasured common causes between dietary components, it can result in biased estimates.

## Identification

The editorial does not formally derive identification conditions but relies on several assumptions within the simulated example: no unmeasured common causes between dietary components and outcomes, linear outcome model, no interactions among diets, and the key assumption that "different types of food within each of the 7 dietary components will produce the same effect on fasting glucose concentrations" (p. 3). This last assumption is what makes the specification of the 7 dietary components "sufficiently well defined" for fasting glucose (refs 6, 7); in the wiki's terms, the consistency assumption holds at the level of these 7 components.

The editorial notes that under the simplified conditions (no unmeasured confounding, linear model), "the estimated coefficients of the conditional outcome model can be used to estimate the average causal effects" (ref 9).

## Results

From Tomova et al.'s (ref 1) simulation data (Table 1):

| Target trial | Causal effect | True estimate (mg/dL) | Model estimate (95% CI) in the presence of unmeasured common causes between dietary components |
|---|---|---|---|
| Trial 1 | Total effect of sugar | 5.00 | 5.00 (4.01--5.99) |
| Trial 2 | Total effect of alcohol | 4.50 | 4.49 (2.03--6.96) |
| Trial 3 | Relative effect of sugar vs. alcohol | 0.50 | 0.50 (--2.31 to 3.29) |

Table 1 footnotes: 100 calories of sugar correspond to ~25 grams of sugar; 100 calories of alcohol corresponds ~250 ml of beer; all strategies are followed for 12 weeks; units are mg/dL for fasting glucose concentrations; simulation data were based on the data analysis provided by Tomova et al. (ref 1); the estimates were based on the all-components model.

The relative effect (trial 3) equals the total effect of sugar (trial 1) minus the total effect of alcohol (trial 2): the model gives f1 = 5.0, f7 = 4.49 and f1 - f7 = 0.50 (p. 4; Table 1).

The editorial states that because the energy partition model can be rewritten as the standard multivariate model and residual model, the total and relative effects can also be estimated by those models "with an appropriate calculation of the estimates" (R code in Supplemental Materials).

<!-- no figures extracted; this source is text-only (Table 1 is a table, not a figure; no figure-extraction phase performed) -->
## Limitations

The editorial acknowledges explicitly:

1. The simulated example relies on a key assumption that different types of food within each of the 7 dietary components produce the same effect on fasting glucose. "In practical applications, this assumption may not hold if, for example, carbohydrates from whole grains and those from refined grains produce different effects on the outcome. If this is the case, all models will produce biased estimates and we will need to redefine our dietary strategy" (p. 4).

2. "To what extent a dietary strategy is sufficiently well defined with respect to the outcome of interest remains a substantial challenge in nutrition science and requires domain knowledge from the field" (ref 6) (p. 4).

3. As a short editorial using a simulated example, the piece does not address real-world measurement errors, loss to follow-up, or non-adherence — these are explicitly assumed away.

## Connections

- [src-chiu-2021-estimating-effect-nutritional-interventions](src-chiu-2021-estimating-effect-nutritional-interventions.md) (uses) — Chiu et al. 2021 AJCN, an empirical nutritional TTE by the same first author (ref 3 in the source)
- [src-chiu-2025-dietary-substitution](src-chiu-2025-dietary-substitution.md) — later Chiu work on dietary substitution effects
- [src-chiu-2020-intergenerational-exposure-interventions](src-chiu-2020-intergenerational-exposure-interventions.md) — earlier Chiu work on intergenerational TTE
- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) (depends-on) — Hernán & Robins 2016 AJE target trial emulation framework (ref 2)
- [src-hernan-2016-does-water-kill](src-hernan-2016-does-water-kill.md) — Hernán 2016 "Does water kill?" on well-defined interventions (ref 6)
- [src-vanderweele-2009-concerning-the-consistency-assumption](src-vanderweele-2009-concerning-the-consistency-assumption.md) — VanderWeele on consistency / multiple versions of treatment
- [consistency](../assumptions/consistency.md) (assumes) — the consistency assumption (well-defined intervention; the editorial does not use the term)
- [vague-intervention](../pitfalls/vague-intervention.md) — the editorial argues that omitting dietary components amounts to an ill-defined (vague) intervention
- [src-hernan-2020-what-if-ch22-target-trial-emulation](src-hernan-2020-what-if-ch22-target-trial-emulation.md) — What If Ch 22 on target trial emulation

## Common confusions

- **Estimand vs Estimator vs Estimate** (Disambiguation Dictionary): In the wiki's terms, not the editorial's, one can distinguish the causal estimand (e.g., the total effect of sugar, the relative effect of sugar vs. alcohol) from the estimator (e.g., the all-components model coefficient f1, or the difference f1 - f7) and the numerical estimate (e.g., 5.00, 0.50). Different modeling approaches (all-components, standard multivariate, residual) are different estimators that can target the same estimand when the intervention is well defined.

- **Identification vs Estimation** (Disambiguation Dictionary): The editorial implicitly separates identification (the well-defined intervention + no unmeasured confounding assumptions that make the causal effect a function of observed data) from estimation (the regression model that recovers it from a finite sample).

- **Well-defined intervention vs ill-defined (vague) intervention**: The editorial argues that biased estimates from models omitting dietary components can be viewed as "a consequence of an ill-defined intervention" (refs 4, 5). A well-defined intervention specifies all dietary components sufficiently to satisfy the consistency assumption (the wiki's term) for the outcome of interest; an ill-defined intervention (e.g., specifying sugar alone, Equation 2) conflates multiple versions of treatment (varying levels of other dietary components), which in observational studies can result in bias when there are unmeasured common causes between sugar and other dietary components; the editorial calls this structurally similar to confounding bias from ignoring multiple versions of treatment (refs 6, 7).

## Quotes

> "the biased estimates from some modeling approaches can be viewed as a consequence of an ill-defined intervention" (p. 3)

> "different types of food within each of the 7 dietary components will produce the same effect on fasting glucose concentrations" (p. 3)

> "To what extent a dietary strategy is sufficiently well defined with respect to the outcome of interest remains a substantial challenge in nutrition science and requires domain knowledge from the field" (p. 4)

> "When dietary interventions are well specified, the all-components models are the most intuitive modeling approach, though other approaches might also be used to obtain robust estimates when done with caution." (p. 4--5)

> "Model Equation 2 corresponds to an ill-defined nutritional exposure that specifies sugar only" (p. 4)

> "Structurally, this problem is similar to confounding bias arising from ignoring multiple versions of treatment" (p. 4)

## Personal Notes

_(user reflection space -- not AI-written)_

## Open Questions

1. How should researchers determine when the 7-component specification is "sufficiently well defined" for a given outcome in practice? The editorial defers this to "domain knowledge from the field" (ref 6) without providing a formal test.

2. What happens under non-linear models or when there are interactions among dietary components? The editorial's simplified example assumes linearity and additivity; relaxing these would complicate the mapping between target trials and statistical models.

3. The editorial assumes complete adherence. How would non-adherence (realistic in a dietary trial) affect the interpretation of total vs. relative effects, and what methods (e.g., per-protocol estimation via g-methods) would be needed?

## Wiki Log

- _Audit history before this log (reconstructed):_ ingested via `/ingest` (final close-out batch, vault 80→92) → AI confirming substantive audit (`audit-passed`, `audited_by: opus-confirming-audit-v1`) → original cross-model check-triage-fix converged → `ai-verified` (verifier codex(gpt-5.5); report `_meta/audit-reports/2026-06-21-xmodel-chiu-2022-well-defined-interventions-nutritional.md`). Dates per frontmatter `created` / `audited_on` / `cross_model_verified_on`.
- 2026-06-23 [hardening-sweep]: H1 inward-hardening ADR-0009 3-finder sweep (red-line 2 main-agent independent re-verification vs raw PDF extract). **0 finder candidates → swept clean**; no change, no stale-reverify. Consolidated report `_meta/audit-reports/2026-06-23-hardening-sweep-h1-consolidated-clean.md`. Stays `ai-verified`.
