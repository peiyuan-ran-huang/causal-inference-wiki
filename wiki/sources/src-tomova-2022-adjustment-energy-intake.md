---
title: "Adjustment for energy intake in nutritional research: a causal inference perspective"
type: source
tags:
  - nutrition
  - estimand
  - DAG
  - collider
  - collider-bias
  - compositional-data
  - composite-variable-bias
  - confounding
  - substitution-effect
  - total-causal-effect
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
  - tomova2022adjustmentenergyintake
citation_key: tomova2022adjustmentenergyintake
study_design: methods-paper
doi: 10.1093/ajcn/nqab266
paradigm: Pearl
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1093/ajcn/nqab266](https://doi.org/10.1093/ajcn/nqab266)

# Adjustment for energy intake in nutritional research: a causal inference perspective

**Tomova GD, Arnold KF, Gilthorpe MS, Tennant PWG.** *American Journal of Clinical Nutrition.* 2022;115(1):189-198. doi:10.1093/ajcn/nqab266 (Open Access, CC-BY)

## TL;DR

Uses **semiparametric directed acyclic graphs (DAGs)** and **Monte Carlo simulations** to show that the four energy-adjustment models routinely used in nutritional epidemiology — the **standard model** (adjust for total energy), the **energy partition model** (adjust for remaining energy), the **nutrient density model** (exposure as a proportion of total energy), and the **residual model** (regress exposure on total energy, use the residual) — each **target a different causal estimand** and **none fully remove confounding by common dietary causes**. The crucial insight: because total energy is *completely determined* by its constituent nutrients, it is a **collider**, so conditioning on it opens dependencies among components and yields a **"substitution" (average relative causal) effect** plus **"composite variable bias."** The standard and residual models are **mathematically identical**; both target the average relative causal effect but are biased *even without confounding*. Only the **energy partition model** targets the total causal effect (unbiased only absent confounding or when all other nutrients have equal effects). The authors propose an **"all-components model"** (adjust for every individual dietary component separately) that recovers **both** the total and average relative causal effects accurately, even under dietary confounding. Implication: pooling studies that targeted different estimands "may therefore render many meta-analyses meaningless."

## Background

Estimating the causal effect of an individual dietary component is central to nutrition research but is dominated by observational data, where the core challenge is **separating one nutrient's effect from the effect of the overall diet** — people who eat more of any component eat more overall and differ systematically (body size/composition). **Total energy intake** is routinely used and is often the best available **proxy** for unobserved determinants of dietary intake/composition. Four adjustment strategies are common (standard, energy partition, nutrient density, residual), with long debate about which is most appropriate. The paper's premise: each was developed *outside* a formal causal framework, so their **target estimand** and **estimating performance** must be inferred from theory — which the paper does using DAGs + simulation, with the running example of **nonmilk extrinsic sugars → fasting plasma glucose**.

## Methods

### Compositional data as a semiparametric DAG (the collider insight)
Total energy and its constituent nutrient energies are **compositional data**: a "whole" (total energy) divided into "parts" (component energies) that sum to it — the same variable at different aggregation levels. Following Arnold et al. (2020), this is depicted with a **semiparametric DAG** distinguishing probabilistic vs *deterministic* nodes/arcs (total energy is *fully determined* by its components, shown with double outlines). Because total energy is completely determined by its components, it is a **collider**: "conditioning on the collider (i.e., holding its value fixed) creates a dependency between all the constituent components, such that any change in the value of 1 component must be accompanied by an equal but opposite average change in all other (unconditioned) components." Hence adjusting for total energy evaluates a **substitution** effect (exchanging the exposure with other components), not the exposure's standalone effect.

### Two estimands
- **Total causal effect** (the "additive" effect): increasing energy from the exposure *while keeping all other sources constant*. Because total energy is a collider between exposure and outcome, this **cannot** be obtained by adjusting for total energy; only the energy partition model targets it.
- **Average relative causal effect** (a.k.a. weighted-average compositional effect; the "substitution" effect): increasing exposure energy *while decreasing other sources to keep total energy constant* — the exposure's effect relative to the weighted-average effect of all other energy sources, commonly estimated by adjusting for total energy.

The paper also introduces **composite variable bias**: even absent confounding, models adjusting for a *summary/composite* variable (such as total energy) will likely be biased because the effect of the composite rarely equals the weighted-average effect of its components — distinct from residual confounding, stemming from information loss when ≥2 distinct-effect variables are combined.

### Simulation
Standardized data simulated via the **`dagitty` (0.2-3)** R package: total energy fully determined by 7 macronutrient energies (sugars, carbohydrates, fiber, saturated fat, unsaturated fat, protein, alcohol); each macronutrient given a unique effect on fasting plasma glucose; path coefficients chosen to represent plausible causal effects, and mean ± SD values informed by the National Diet and Nutrition Survey. Runs both without and with a single common cause **U** of all macronutrient intakes (dietary confounding). **1000 observations × 100,000 iterations**; reported as median + 2.5th/97.5th centiles (95% **simulation interval, SI**). Effects in mg/dL per 100 kcal. Simulated **true total causal effect = 5.0 mg/dL/100 kcal**; **true average relative causal effect = 2.0 mg/dL/100 kcal** (= 0.4 mg/dL per 1% of total energy). Assumes each macronutrient has a linear, additive, mutually-independent effect.

### The six models
0. **Unadjusted** ($`\widehat{GLUC}=\hat a_0+\hat a_1 NMES`$) — targets total causal effect.
1. **Energy partition** (+ remaining energy RE) — targets total causal effect.
2. **Standard** (+ total energy TE) — targets average relative causal effect.
3. **Nutrient density** (exposure/TE; 3b adds TE) — obscure estimand.
4. **Residual** (regress NMES on TE, use residual NMES′) — **mathematically identical** to the standard model; targets average relative causal effect.
5. **All-components** (+ all 6 competing components separately) — recovers the total causal effect ($`\hat f_1`$) and, via $`\hat g_1=\hat f_1-\sum_2^n w_i\hat f_i`$, the average relative causal effect.

## Identification

This is a graphical-identification (Pearl-paradigm) analysis, not an applied-data identification. The identification logic:
- **Confounding by common dietary causes** is represented by an unobserved $`U`$ causing all components; total energy is often the best available *proxy*.
- **Total energy is a collider** (fully determined by components), so adjusting for it does NOT block confounding cleanly — it opens component-to-component dependencies and changes the estimand to the substitution effect.
- The **energy partition model** (adjust for remaining energy) targets the total causal effect but leaves **residual confounding** when remaining components have distinct effects (remaining energy is only their average).
- The **all-components model** adjusts for each component separately, avoiding both collider-induced estimand-shift and composite-variable bias, so it identifies the total causal effect (and, by reweighting, the average relative causal effect) **regardless** of dietary confounding — under the stated assumptions (linear/additive/independent component effects, no measurement error, no standard confounding acting directly on the outcome independent of diet, no time-varying confounding).

*(Paradigm classification — `paradigm: Pearl`, five-question mantra: candidates Pearl/Robins/hybrid → authority = the paper's apparatus (semiparametric DAGs per Arnold et al. 2020; collider reasoning; compositional-data DAGs; `dagitty`; Pearl-Glymour-Jewell primer ref 15; Geiger-Verma-Pearl ref 16) + the Leeds/Tennant-Gilthorpe DAG group → cheap check = the methods are graphical, with no g-formula/IPW/MSM/potential-outcomes machinery → confidence: high → Pearl.)*

## Results

Simulated effects: true total causal effect 5.0, true average relative causal effect 2.0 mg/dL/100 kcal (the nutrient density "true" is 0.40 mg/dL/1%). From Table 1 (median [95% SI]):

| Model | Estimand | No confounding | With confounding |
|---|---|---|---|
| 0 Unadjusted | total causal | 5.0 (3.80, 6.21) | **8.22** (7.09, 9.35) — severely biased |
| 1 Energy partition | total causal | 5.0 (3.95, 6.06) | **5.49** (4.53, 6.45) — more accurate but still biased |
| 2 Standard | avg relative causal | 1.94 (0.83, 3.04) — slightly biased | 2.28 (1.22, 3.34) |
| 3a Nutrient density | obscure (≈ rel., per %) | 0.14 (−0.11, 0.40) — severely biased | 0.47 (0.16, 0.75) — biased; close to 0.40 because of the direction of confounding |
| 3b Multivariable nutrient density | obscure | 0.35 (0.14, 0.56) | 0.39 (0.18, 0.58) — biased; close to 0.40 because of the direction of confounding (Table 1, footnote 5) |
| 4 Residual | avg relative causal | 1.94 (0.83, 3.04) — identical to standard | 2.28 (1.22, 3.34) |
| 5 All-components | total causal ($`f_1`$) | **5.0** (3.95, 6.05) | **5.0** (3.95, 6.05) — unbiased |
| 5 All-components | avg relative causal ($`g_1`$) | **2.0** (0.87, 3.13) | **2.0** (0.88, 3.11) — unbiased |

(Table 1 values, with one exception. Model 3a without confounding: Table 1 prints the lower SI bound as 0.11, the Results text as −0.11, which is used here. With confounding, the upper bound is 0.75 in Table 1 and 0.76 in the text.)

Key findings: (1) **only the all-components model** is unbiased for both estimands, even under confounding; (2) the standard and residual models are **biased even without confounding** (composite variable bias) and target the *relative* not the total effect; (3) the energy partition model targets the total effect but is unbiased only absent confounding (or with equal component effects); (4) the nutrient density model's coefficient is an **obscure quantity** conflating the exposure effect and the reciprocal of total energy.

## Figures

The text layer labels three figures (Figure 1-3, pages 3-5); all three were extracted by Docling with tier-1 captions (1 page-1 journal-mark fragment in `raw/` omitted here). Supplemental Figure 1 (data-generating DAG) + Supplemental Table 1 (path coefficients) hold the simulation detail.

### Figure 1 (page 3) — semiparametric DAG of compositional nutritional data
![Figure 1](../source-figures/tomova-2022-adjustment-energy-intake/raw/fig-02-page-3.png)

*Total energy (the "whole") fully determined (double-lined deterministic arcs) by 7 constituent macronutrient energies (the "parts"); the exposure (nonmilk extrinsic sugars) and 6 competing sources all cause the outcome (fasting plasma glucose) and share the unobserved determinants-of-diet common cause. The absence of an independent total-energy→glucose arc encodes that any apparent total-energy effect is the average combined effect of all components.*

*Figure from Tomova et al. (2022), [original source](https://doi.org/10.1093/ajcn/nqab266). Reproduced under CC BY.*

### Figure 2 (page 4) — reducing confounding for the total causal effect
![Figure 2](../source-figures/tomova-2022-adjustment-energy-intake/raw/fig-03-page-4.png)

*(A) conditioning on remaining energy (energy partition) vs (B) conditioning on each competing component directly (all-components); (B) removes confounding the average (A) cannot.*

*Figure from Tomova et al. (2022), [original source](https://doi.org/10.1093/ajcn/nqab266). Reproduced under CC BY.*

### Figure 3 (page 5) — adjusting for total energy opens collider paths
![Figure 3](../source-figures/tomova-2022-adjustment-energy-intake/raw/fig-04-page-5.png)

*Conditioning on total energy opens conditional dependencies between the exposure and all competing sources, so the total causal effect is now in competition with the average effect of competitors — i.e., the average relative (substitution) causal effect.*

*Figure from Tomova et al. (2022), [original source](https://doi.org/10.1093/ajcn/nqab266). Reproduced under CC BY.*

## Limitations

Author-stated (Strengths and weaknesses; item 5: Implications):

1. **Simulation is an oversimplification** — variables multivariate normal, no measurement error, no interactions; effects assumed linear, additive, and mutually independent. The specific values were chosen to illustrate, not to be interpreted nutritionally.
2. **Interactions / nonlinearity** — if the exposure's effect depends on other diet elements, *no* common energy-adjustment approach gives accurate estimates; more complex parameterizations are needed.
3. **Units** — using grams/servings rather than calories could worsen estimand confusion and composite variable bias.
4. **Scope of confounding** — only confounding by *common dietary causes* was studied; standard confounding acting directly on the outcome still needs a carefully justified adjustment set (the all-components model is not sufficient for it); **time-varying confounding** was not considered.
5. **All-components trade-off** — adjusting for many components trades bias reduction against precision loss (many parameters); latent dietary profiles may be more parsimonious but carry their own accuracy trade-off.

## Connections

- [src-munafo-2017-collider-scope](src-munafo-2017-collider-scope.md) — collider bias / conditioning on a collider, the structural mechanism by which adjusting for total energy distorts the estimand
- [src-krieger-2016-tale-wagged-by-the-dag](src-krieger-2016-tale-wagged-by-the-dag.md) — DAG-based reasoning in epidemiology (the graphical-causal-inference lens this paper applies)
- [src-westreich-2013-table-2-fallacy](src-westreich-2013-table-2-fallacy.md) — interpreting individual coefficients of an adjusted model; relatedly, the energy-adjustment coefficients here have estimand-specific meanings often misread
- [src-chiu-2021-estimating-effect-nutritional-interventions](src-chiu-2021-estimating-effect-nutritional-interventions.md) — nutrition causal inference (TTE/g-formula approach); contrast its well-defined dietary *interventions* with the estimand ambiguity of regression-based energy adjustment
- [src-tomova-2022-theory-performance-substitution](src-tomova-2022-theory-performance-substitution.md) — the companion paper (paper #8, same group) on substitution models for relative causal effects in nutritional epidemiology
- [ip-weighting](../methods/ip-weighting.md) — (contrast) a Robins-paradigm adjustment method; this paper is graphical/regression-based
- Concept: [collider](../concepts/collider.md) — total energy as a collider is the paper's core device
- Concept (page not yet created): compositional-data — the data structure driving the collider behaviour
- Related source (not yet ingested): Arnold KF, Berrie L, Tennant PWG, Gilthorpe MS (2020) "A causal inference perspective on the analysis of compositional data" *IJE* (ref 14) — the semiparametric-DAG basis
- Related source (not yet ingested): Tennant PWG et al. (2021) "Use of directed acyclic graphs (DAGs) to identify confounders in applied health research: review and recommendations" *IJE* (ref 24)

## Common confusions

Per CLAUDE.md Disambiguation Dictionary (Tier 1 Q4 mandatory):

- **Estimand vs Estimator vs Estimate** — the paper's central thesis: the four adjustment *models* (estimators) target *different estimands* (total causal effect vs average relative/substitution effect vs an obscure ratio quantity), producing different *estimates* — so comparing or pooling them as if estimating the same thing is a category error. "The inappropriate synthesis of estimates from different estimands may therefore render many meta-analyses meaningless."
- **d-separation vs Statistical independence** — total energy is a **collider** on the path between its components; the components are marginally (statistically) associated through their common causes, but the key move is that *conditioning* on the collider (total energy) **opens** a path and induces a new dependency among components — the d-separation rule for colliders (conditioning on a collider unblocks, rather than blocks, the path).
- **Confounding vs Selection bias** — the paper distinguishes **residual confounding** (common dietary causes not fully removed by an average-summary adjustment) from **composite variable bias** (an information-loss phenomenon present *even without confounding*).

## Quotes

> "It remains underappreciated that each approach evaluates a different estimand and only partially accounts for confounding by common dietary causes." (p. 189, Abstract)

> "Where the collider is completely determined by its individual components, as in the case of total energy, conditioning on the collider (i.e., holding its value fixed) creates a dependency between all the constituent components, such that any change in the value of 1 component must be accompanied by an equal but opposite average change in all other (unconditioned) components." (p. 190)

> "This phenomenon—which stems from the loss of information when ≥2 variables are combined—may be considered a form of "composite variable bias" and is distinct from residual confounding." (p. 191)

> "The inappropriate synthesis of estimates from different estimands may therefore render many meta-analyses meaningless." (p. 196)

> "A single model that includes all individual components of the diet may provide the simplest and most accurate approach to estimating both the total causal effect and any relative causal effect of interest." (p. 197, Recommendations)

## Open Questions

1. How does the all-components model's bias-vs-precision trade-off play out at realistic dietary-component counts and sample sizes, and when do latent dietary profiles (the suggested parsimonious alternative) preserve estimand interpretability?
2. The analysis assumes linear, additive, independent component effects — how badly do interactions/nonlinearity (acknowledged as realistic) degrade *each* model, and is there a graphical diagnostic for when the substitution-effect interpretation breaks down?
3. The paper studies only confounding by common dietary causes — how does the all-components model compose with adjustment for *non-dietary* confounders and with **time-varying** confounding (deferred here) that the Robins-paradigm g-methods handle (cf. chiu2021, paper #6)?
4. Given the "many meta-analyses may be meaningless" claim, what is the practical prevalence of estimand-mismatched pooling in published nutritional meta-analyses, and can the implied estimand be reliably reverse-engineered from reported methods?

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- _Audit history before this log (reconstructed from frontmatter):_ ingested via `/ingest` → AI confirming substantive + CI audit (`audit-passed`, `audited_by: opus-confirming-ci-audit-v1`) → cross-model check-triage-fix converged → `ai-verified` (`cross_model_verified_by: codex(gpt-5.5)`). Dates per frontmatter `created` / `audited_on` / `cross_model_verified_on`.
- 2026-06-21 [hardening-sweep]: full-80 leg ADR-0009 3-finder Opus sweep (Batch 6 FINAL; red-line 2 main-agent independent re-verification vs source extract). **Swept clean — 0 confirmed findings** (Table 1 headline values reconcile; simulation params 5.0/2.0/0.4, dagitty 0.2–3, 7 macronutrients, 1000×100,000 verbatim; figure locators PDF-page-consistent with Docling filenames). No change; stays `ai-verified`. Report `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch6.md`.
- 2026-06-23 [wiki-log-harmonization]: this `## Wiki Log` section created (H2, ADR 0010) — back-filling the pre-existing audit trail. Audit-infra write (ADR 0009 Q-ops 9 — no stale-reverify); no content change.

</details>
