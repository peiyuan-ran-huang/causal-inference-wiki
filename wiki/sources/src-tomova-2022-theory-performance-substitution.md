---
title: "Theory and performance of substitution models for estimating relative causal effects in nutritional epidemiology"
type: source
tags:
  - nutrition
  - substitution-model
  - leave-one-out-model
  - energy-partition-model
  - all-components-model
  - relative-causal-effect
  - estimand
  - compositional-data
  - collider
  - composite-variable-bias
  - DAG
  - simulation
  - causal-inference
created: 2026-06-16
last_updated: 2026-12-29
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-16
audited_by: opus-confirming-ci-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources:
  - tomova2022theoryperformancesubstitution
citation_key: tomova2022theoryperformancesubstitution
study_design: methods-paper
doi: 10.1093/ajcn/nqac188
paradigm: Pearl
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1093/ajcn/nqac188](https://doi.org/10.1093/ajcn/nqac188)

# Theory and performance of substitution models for estimating relative causal effects in nutritional epidemiology

**Tomova GD, Gilthorpe MS, Tennant PWG.** *American Journal of Clinical Nutrition.* 2022;116(5):1379-1388. doi:10.1093/ajcn/nqac188 (Open Access, CC-BY)

## TL;DR

The companion to Tomova et al. 2022a, focused on **substitution ("relative causal") effects** — the staple of dietary-guideline advice ("replace saturated with unsaturated fat", "refined with whole grains"). Using **Monte Carlo simulations** (parametric DAGs), it dissects the two common substitution models — the **leave-one-out model** (adjust for total energy + all components except those being substituted with the exposure) and the **energy partition model** (include all energy components as covariates and subtract β-coefficients) — across **9 estimands and 24 models** spanning macronutrients (kcal), foods (kcal), and foods (g). Findings: the two models perform **equally well for a single-exposure-for-single-component substitution** (provided same units); both **can produce biased estimates once the substitution involves ≥2 components** (composite variable bias), a problem that is mitigated where the model includes all components; and **"mixed-unit" leave-one-out models** (foods measured in grams while adjusting for total energy in kcal) evaluate **obscure estimands that can be sign-discordant** from the proper isocaloric and equal-mass effects. The recommendation: substitution models must be built from an explicitly stated estimand, ideally via DAGs.

## Background

Dietary guidelines routinely recommend substitutions (e.g., the UK SACN's saturated-→-unsaturated-fat advice to keep saturated fat < 10% of total energy). Experimentally these are **isocaloric interventions**; observationally they are estimated with two common statistical models: the **leave-one-out model** (a variant of the "standard model" for energy adjustment, conceived to emulate isocaloric interventions) and the **energy partition model**. Despite extensive prior discussion, "there are concerns that they are not well understood." A substitution in **compositional data** (≥2 "part" variables summing to a "whole") targets a **relative causal effect**: the joint effect of increasing the exposure while decreasing ≥1 substituting components to hold the total fixed.

## Methods

### The two models (+ all-components)
- **Leave-one-out model**: adjusts for total energy intake — and because total energy is a **collider** for all energy sources, conditioning on it "introduces a dependency (i.e., substituting effect) between all sources of energy intake that are not controlled in addition." Adjusting only for exposure + total energy estimates the **average relative causal effect** (substitution vs all other components); adjusting additionally for specific components removes them from the substitution set; leaving a single component unadjusted estimates the relative effect of $`X_1`$ instead of $`X_2`$ (hence "leave-one-out").
- **Energy partition model**: includes all energy components as covariates; the relative effect of $`X_1`$ instead of $`X_2`$ is the **difference of their β-coefficients**. Including a summary "remaining energy intake" term gives the average relative causal effect. Retaining all components and explicitly comparing weighted coefficients is the **all-components model** (a form of energy partition, named in Tomova 2022a).
- **Units**: leave-one-out and energy partition both estimate isocaloric substitutions when all components are in **calories** and sum to total energy; **equal-mass** substitutions need mass variables in **grams/portions** and, for the leave-one-out model, adjustment for total food intake in the same unit. **"Mixed-unit"** models (foods in grams while adjusting for total *energy*) break compositionality and yield obscure estimands.

### Simulation
Parametric DAG data-generating process simulated with `dagitty` (0.3-1): total energy intake fully determined by 7 macronutrient energies; total food intake fully determined by 9 food groups; each macronutrient given a unique effect on fasting plasma glucose (FPG); means/SDs informed by the UK National Diet and Nutrition Survey. **100,000 simulated datasets × 1000 observations each**; median + 2.5th/97.5th centiles (95% **simulation interval, SI**). Effects in mg/dL per 100 kcal and per 100 g. Running exposures: nonmilk extrinsic sugars (macronutrient, kcal) and meat (food, kcal and g); outcome FPG.

### Nine estimands × three unit scenarios
Three estimand *types*, each in macronutrient (kcal), food (kcal), and food (g) scenarios: (1) **direct** substitution of exposure for a single component; (2) **"inadvertent"** substitution for several components (as from adjusting for total energy + a few "important confounders" without a target estimand); (3) **average** relative causal effect (exposure vs all other components). Each evaluated with a "same-unit" leave-one-out model, a comprehensive energy-partition (all-components) model, and where relevant a simple energy-partition and a "mixed-unit" leave-one-out model.

## Identification

A graphical-identification (Pearl-paradigm) analysis. The substitution estimand is **jointly determined by the exposure AND the components chosen for (non-)substitution**: "[t]here is hence no single 'relative causal effect' but an array of potential estimands [...]". Conditioning on the **total** (a collider) establishes a relative effect against *all components absent from the model* — so which components are omitted (purposefully or inadvertently) defines the estimand. Compositionality (parts measured in the same unit summing to the conditioned-on total) is the identification requirement for a *meaningful* isocaloric or equal-mass substitution; "mixed-unit" models violate it. Confounding is explicitly **out of scope** here (treated in Tomova 2022a); both models are equally robust to confounding for a single-component substitution, with residual confounding possible when ≥2 components are unadjusted.

*(Paradigm `Pearl`, five-question mantra: the apparatus is graphical — parametric DAGs (Arnold et al. 2020, ref 13), collider reasoning, compositional-data DAGs, `dagitty` (ref 22), Tennant DAG group — with no g-formula/IPW/potential-outcomes machinery → high confidence, Pearl. Consistent with the companion paper Tomova 2022a.)*

## Results

Selected estimands (true/derived value vs estimate [95% SI], mg/dL per 100 kcal or per 100 g):

| # | Estimand (substitution) | True/derived | Leave-one-out (same-unit) | All-components | Mixed-unit LOO (adjust total energy) |
|---|---|---|---|---|---|
| R1 | sugars vs protein (kcal) | 3.20 | 3.20 (2.52, 3.88) | 3.20 (2.52, 3.88) | — |
| R2 | sugars vs protein+fat+fiber (kcal, inadvertent) | 2.50 | **2.39** (1.92, 2.85) biased | 2.50 (2.02, 2.98) | — |
| R3 | average relative, sugars (kcal) | 1.75 | **2.05** (1.57, 2.52) biased | 1.75 (1.29, 2.21) | — |
| R4 | meat vs fish (kcal) | 0.16 | 0.20 (−0.21, 0.61) | 0.20 (−0.21, 0.61) | — |
| R6 | average relative, meat (kcal) | −0.78 | **−0.42** (−0.59, −0.25) | **−0.47** (−0.63, −0.30) | — |
| R7 | meat vs fish (g) | 5.15 | 4.81 (3.23, 6.32) [adj total food] | 4.81 (3.23, 6.32) | **−0.94** (−1.58, −0.31) — **opposite sign** |
| R9 | average relative, meat (g) | 6.48 | 8.14 (6.55, 9.80) [adj total food] | 6.06 (5.12, 7.05) | **−1.17** (−1.70, −0.66) — **opposite sign** |

Patterns (Discussion): (1) leave-one-out ≈ energy-partition for **single-component, same-unit** substitutions, both ≈ true (R1, R4, R7); (2) **≥2-component** substitutions bias both leave-one-out and simple energy-partition (composite variable bias) — the all-components model is closer to truth (R2, R3, R6, but not R5 or R8, where it was further from the derived value than leave-one-out) but still imperfect for *foods* because each food is itself a composite of macronutrients with distinct effects (R9: 6.06 vs true 6.48); (3) **"mixed-unit"** leave-one-out models (foods in grams + adjust total *energy*) returned values of **opposite sign** to the proper equal-mass (and, on one occasion, isocaloric) estimands (R7.2 = −0.94 vs +4.81; R9.2 = −1.17 vs +6.06/+8.14) — "an obscure estimand that may be extremely misleading."

## Figures

The text layer labels one figure (Figure 1, page 3); Docling extracted it with a tier-1 caption (3 page-1 journal-mark fragments in `raw/` omitted here). Table 1 (9 estimands × 24 models) is transcribed selectively above; Supplemental Tables 1-2 hold the simulation parameters; the Supplemental Methods give further details of the estimands and models.

### Figure 1 (page 3) — parametric DAG of the simulated data-generating process
![Figure 1](../source-figures/tomova-2022-theory-performance-substitution/raw/fig-04-page-3.png)

*Shows the standardized path coefficients; uses the Arnold et al. (2020) deterministic-node notation (double-outlined rectangles / double-lined arrows): total energy intake is fully determined by 7 macronutrient energies, which are in turn fully determined by 45 component variables; total food intake fully determined by 9 food groups.*

*Figure from Tomova et al. (2022), [original source](https://doi.org/10.1093/ajcn/nqac188). Reproduced under CC BY.*

## Limitations

Author-stated (Limitations and caveats), plus disclosure:

1. **Simulation oversimplifies** — multivariate-normal variables, no measurement error, no interactions; SDs reduced to aid convergence, and some negative/biologically-implausible values occurred. Effects are illustrative, not real.
2. **Measurement error not examined** — acknowledged important but distinct.
3. **Confounding not simulated** — relevance to substitution modeling is no different from Tomova 2022a; both models equally robust for single-component substitutions, residual confounding possible with ≥2 unadjusted components.
4. **All-components imperfection for foods** (Analysis and explanation, p. 1386) — even the all-components model does not return the exact derived weighted-average for foods, because every food is itself a composite of macronutrients with distinct effects.
5. **Disclosed conflict of interest**: authors PWGT and MSG are directors of Causal Insights Ltd (sells causal-inference research/training), and "may therefore benefit from any study that demonstrates the value of causal inference methods" — recorded here for fidelity; the simulation code is openly available (github.com/georgiatomova/nutrition-substitution).

## Connections

- [src-tomova-2022-adjustment-energy-intake](src-tomova-2022-adjustment-energy-intake.md) — the **companion paper** (paper #7, same group): establishes total energy as a collider, composite variable bias, and the all-components model; this paper extends those to substitution/relative-effect estimation
- [src-munafo-2017-collider-scope](src-munafo-2017-collider-scope.md) — collider bias; conditioning on the total-energy collider is the structural engine of substitution-effect estimation
- [src-krieger-2016-tale-wagged-by-the-dag](src-krieger-2016-tale-wagged-by-the-dag.md) — DAG-based causal reasoning in epidemiology
- [src-chiu-2021-estimating-effect-nutritional-interventions](src-chiu-2021-estimating-effect-nutritional-interventions.md) — contrast: a Robins-paradigm TTE/g-formula approach to well-defined dietary *interventions* (vs the regression-based substitution estimands dissected here)
- [src-westreich-2013-table-2-fallacy](src-westreich-2013-table-2-fallacy.md) — coefficient (mis)interpretation; substitution coefficients carry estimand-specific, easily-misread meanings
- Concept: [collider](../concepts/collider.md) — total energy / total food as colliders
- Concept (page not yet created): compositional-data — the data structure; "mixed-unit" models break compositionality
- Related source (not yet ingested): Arnold KF et al. (2020) "A causal inference perspective on the analysis of compositional data" *IJE* (ref 13); Ibsen DB et al. (2021) "Food substitution models for nutritional epidemiology" *AJCN* (ref 10)

## Common confusions

Per CLAUDE.md Disambiguation Dictionary (Tier 1 Q4 mandatory):

- **Estimand vs Estimator vs Estimate** — the paper's core point for substitution: the *same* estimator (leave-one-out or energy partition) targets *different* substitution *estimands* depending on which components are (left) adjusted and on the unit (kcal vs g); "[t]here is hence no single 'relative causal effect' but an array of potential estimands [...]". An estimate is interpretable only against its (often implicit) estimand.
- **d-separation vs Statistical independence** — total energy (and total food) is a **collider** for its components; conditioning on it (the leave-one-out adjustment) *opens* a path and induces the substitution dependency among unconditioned components — the collider d-separation rule, not a marginal independence.
- **Confounding vs Selection bias** — the bias when ≥2 components are substituted is **composite variable bias** (an information-loss structural bias, present even absent confounding), distinct from residual confounding (which this paper leaves out of scope); both differ from the *unit-mismatch* "obscure estimand" pathology of mixed-unit models.

## Quotes

> "Because the leave-one-out model adjusts for total energy intake, and total energy intake is a collider for all sources of energy intake, it introduces a dependency (i.e., substituting effect) between all sources of energy intake that are not controlled in addition." (p. 1380)

> "'Mixed unit' leave-one-out models that examine foods in mass while adjusting for total energy intake evaluate obscure estimands that may be sign discordant from both the isocaloric and equal-mass estimands." (p. 1386, Principal findings)

> "There is hence no single 'relative causal effect' but an array of potential estimands that may be considered, each requiring appropriate modeling and interpretation." (p. 1386)

> "Regardless of the approach, substitution models need to be constructed from clearly defined causal effect estimands." (p. 1379, Abstract / Conclusion)

> "Where estimates from different estimands have been combined, the results may be misleading or meaningless." (pp. 1386-1387)

## Open Questions

1. The "mixed-unit" sign-flip (R7.2, R9.2) is the most alarming result for applied work — how prevalent are grams-while-adjusting-total-energy models in the published substitution literature, and can their (mis)estimands be reverse-engineered post hoc?
2. Even the all-components model is biased for *foods* because foods are macronutrient composites — does a fully macronutrient-level all-components model recover the food-level substitution effect, and at what precision cost?
3. How do these estimand pathologies interact with the well-defined-intervention / TTE framing (chiu2021, paper #6) — i.e., does specifying a target trial of dietary *substitution* dissolve the obscure-estimand problem by forcing a unit and a comparator?
4. Given the disclosed COI and the simulation-only evidence, what real-data demonstration (with a known benchmark) would most convincingly establish the practical magnitude of substitution-model estimand mismatch?

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- _Audit history before this log (reconstructed from frontmatter):_ ingested via `/ingest` → AI confirming substantive + CI audit (`audit-passed`, `audited_by: opus-confirming-ci-audit-v1`) → cross-model check-triage-fix converged → `ai-verified` (`cross_model_verified_by: codex(gpt-5.5)`). Dates per frontmatter `created` / `audited_on` / `cross_model_verified_on`.
- 2026-06-21 [hardening-sweep]: full-80 leg ADR-0009 3-finder Opus sweep (Batch 6 FINAL; red-line 2 main-agent independent re-verification vs source extract). **Swept clean — 0 confirmed findings** (all R-row point estimates confirmed [R7.1=R7.3=4.81, R7 true 5.15, R7.2 −0.94, R9.4 6.06, R9 true 6.48, R9.1=R9.3 8.14, R9.2 −1.17]; 9 estimands/24 models; COI "Causal Insights Ltd" verbatim; the dense 9×24 Table 1 verified at headline + Discussion-prose level, not cell-by-cell, owing to extraction displacement — residual-a). No change; stays `ai-verified`. Report `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch6.md`.
- 2026-06-23 [wiki-log-harmonization]: this `## Wiki Log` section created (H2, ADR 0010) — back-filling the pre-existing audit trail. Audit-infra write (ADR 0009 Q-ops 9 — no stale-reverify); no content change.

</details>
