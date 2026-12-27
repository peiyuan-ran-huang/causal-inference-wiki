---
title: "Controlled direct effect (CDE)"
type: estimand
tags: [CDE, NDE, NIE, mediation, direct-effect, counterfactual, FFRCISTG, observational]
created: 2026-07-02
last_updated: 2026-12-27
status: cross-verified
audit_scope: facts-only
audited_on: 2026-07-02
audited_by: opus-confirming-ci-audit-wf-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-07-02
sources: [hernan2020causalinferencewhat]
paradigm: hybrid
estimand: CDE
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-07-02 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

# Controlled direct effect (CDE)

## TL;DR

The **controlled direct effect (CDE)** of a treatment $`A`$ on an outcome $`Y`$ is the effect of $`A`$ that remains when the mediator $`M`$ is held, by intervention, at one fixed level $`m`$ for the whole population: $`\text{CDE}(m) = E[Y^{a=1,\,m}] - E[Y^{a=0,\,m}]`$ (Hernán & Robins 2020, Ch 22 Technical Point 22.1; Ch 23). It is one of the **direct-effect estimands** of causal mediation, and its defining contrast with the **pure / natural direct effect (NDE)** is *how the mediator is handled*: the CDE fixes $`M`$ at the same constant $`m`$ for everyone, whereas the NDE (a cross-world quantity) lets $`M`$ take the value it would have taken under a reference treatment level, $`M^{a=0}`$. Because it involves no cross-world counterfactual, the CDE is **identifiable from a sequentially randomized experiment under the FFRCISTG model**, while the NDE in general additionally requires a cross-world independence assumed only under an NPSEM-IE (Ch 22, Technical Points 22.1–22.2; Ch 23 §23.1). Identifying *any* direct effect, the CDE included, requires no unmeasured common cause of $`M`$ and $`Y`$ (Ch 23). There is a CDE for each level $`m`$; that these controlled direct effects coincide across $`m`$ only in the absence of $`A \times M`$ interaction on $`Y`$ is a standard mediation result flagged here as beyond the immediate Ch 22–23 grounding (see Open Questions).

## Definition

For a binary treatment $`A`$ and a mediator $`M`$, the controlled direct effect at mediator level $`m`$ is the population contrast

```math
\text{CDE}(m) = E[Y^{a=1,\,m}] - E[Y^{a=0,\,m}],
```

where $`Y^{a,\,m}`$ is the counterfactual outcome under a joint intervention that sets treatment to $`a`$ **and** the mediator to the constant $`m`$ for every individual (Ch 23, § Common confusions; introduced in Ch 22, Technical Point 22.1). Fixing $`M`$ at the same $`m`$ for the whole population removes every pathway through $`M`$, so the contrast isolates the effect of $`A`$ on $`Y`$ that does *not* pass through the mediator. Two features follow directly:

- **It is indexed by $`m`$.** Setting $`M`$ to a different constant defines a different controlled direct effect. That $`\text{CDE}(m)`$ then differs across levels of $`m`$ precisely when treatment and mediator interact on the outcome — so that a single controlled direct effect common to all $`m`$ obtains only in the absence of $`A \times M`$ interaction — is a standard mediation result that goes beyond the Ch 22–23 grounding cited on this page (flagged in Open Questions).
- **It is a "controlled" mediator quantity** (the mediator is set by intervention), not a "natural" one (the mediator left to assume its own counterfactual value). This is the source of both its weaker identification requirements and its more prescriptive interpretation — an effect under a hypothetical mediator-fixing intervention.

## Identification

The CDE is *identified by assumptions*, and — once identified — *estimated* by standard adjustment methods (e.g. standardization / the g-formula, or IP weighting, adjusting for the relevant confounders); the two must not be conflated (Disambiguation row 13, Identification vs Estimation). Among the assumptions the sources make explicit are:

- **No unmeasured common cause of $`M`$ and $`Y`$.** If an unmeasured common cause of the mediator and the outcome is present, no direct effect — controlled or natural — is identified, nor is the total indirect effect (Ch 23, p. 324).
- **Confounding control for both relationships.** Valid direct-effect estimation from observational data requires adjusting for the confounders of the treatment–outcome relationship *and* of the mediator–outcome relationship (Ch 23, p. 331).
- **No cross-world independence needed.** Unlike the pure / natural direct effect, the CDE is identifiable from a **sequentially randomized experiment** (treatment, then mediator, randomized) under the **FFRCISTG** model; the NDE in general additionally requires the cross-world independence $`Y^{a=1,m} \perp\!\!\!\perp M^{a=0}`$ assumed only under an **NPSEM-IE** (Ch 22, Technical Points 22.1–22.2; Ch 23 §23.1, whose margin on p. 324 names an exception, a crossover trial in some very unusual situations).
- **Well-defined interventions on $`M`$.** The CDE presupposes that intervening to set $`M = m`$ is meaningful. When interventions on $`M`$ are not well defined, $`M`$ is a *surrogate* for an unknown true mediator $`H`$, and controlled direct effects based on $`M`$ (like the pure direct effect) no longer exist (Ch 23, Fine Point 23.2, p. 330).

## Relation to the other direct- and indirect-effect estimands

Causal mediation decomposes the **total effect** $`E[Y^{a=1}] - E[Y^{a=0}]`$ into a direct part and an indirect part. The standard (cross-world) decomposition uses the **pure / natural direct effect (NDE)** $`E[Y^{a=1,\,M^{a=0}}] - E[Y^{a=0,\,M^{a=0}}]`$ and the **total indirect effect (NIE)** $`E[Y^{a=1,\,M^{a=1}}] - E[Y^{a=1,\,M^{a=0}}]`$, which sum to the total effect by consistency (Ch 23, §23.1). The CDE is a **third, distinct** notion, obtained by fixing $`M`$ rather than letting it take a natural counterfactual value.

| Effect | Contrast | How the mediator $`M`$ is handled | Cross-world quantity? |
|---|---|---|---|
| Controlled direct effect (CDE) | $`E[Y^{a=1,\,m}] - E[Y^{a=0,\,m}]`$ | Set by intervention to the same level $`m`$ for everyone; there is a CDE for each $`m`$ | No; identifiable, in principle, from an experiment that randomizes the treatment and then the mediator, under the FFRCISTG model |
| Pure (natural) direct effect (NDE) | $`E[Y^{a=1,\,M^{a=0}}] - E[Y^{a=0,\,M^{a=0}}]`$ | Takes, for each individual, the value it would have had under the reference treatment, $`M^{a=0}`$ | Yes; in general needs a cross-world independence that is assumed under an NPSEM-IE only, or the separable-effects framework |
| Total (natural) indirect effect (NIE) | $`E[Y^{a=1,\,M^{a=1}}] - E[Y^{a=1,\,M^{a=0}}]`$ | As the contrast shows: $`M^{a=1}`$ in the first term, $`M^{a=0}`$ in the second | Yes; its second term, $`E[Y^{a=1,\,M^{a=0}}]`$, is the cross-world term that the NDE has too |

**How to read the table.** Compare the third column: the effects differ in what is done with the mediator. The NDE and the NIE add up, by consistency, to the total effect; the CDE is a third, distinct notion outside that sum. None of the three is identified when the mediator and the outcome have an unmeasured common cause (Hernán & Robins 2020, Ch 22, Technical Points 22.1 and 22.2; Ch 23, §23.1).

The interventionist (separable-effects) framework of Ch 23 supplies a bridge. Decomposing $`A`$ into separable components $`N`$ and $`O`$ under the no-direct-effect assumptions, the **separable direct effect of $`N`$**, $`E[Y^{n=1,\,o=1}] - E[Y^{n=0,\,o=1}]`$, is itself a controlled direct effect for the component $`N`$, and under those assumptions equals the total indirect effect (Ch 23, §23.2, p. 327). The controlled-direct-effect idea thus reappears — for an intervenable *component* of treatment — inside the interventionist reinterpretation of the indirect effect.

## Paradigm note

`paradigm: hybrid`. The controlled direct effect belongs to the **direct-effects family of causal-mediation estimands**, formalized in the graphical / counterfactual mediation literature (the *natural* direct and indirect effects are Pearl's 2001 terminology for Robins & Greenland's 1992 pure direct and total indirect effects; Ch 23, p. 323–324). *What If* — a Robins-school text — introduces the controlled direct effect in Ch 22 (Technical Point 22.1) and emphasizes its **FFRCISTG** identifiability from a sequentially randomized experiment (Ch 22; Ch 23 §23.1). Because the estimand is a mediation-framework construct shared across the Pearl and Robins traditions while its treatment in the grounding source is Robins-flavored, the page tags `paradigm: hybrid` rather than committing to a single school; `confidence_in_my_understanding: low` records that this paradigm attribution is a calibrated judgment (per the five-question-mantra hard gate), not a single first-party statement. The sources do **not** attribute the *controlled* direct effect specifically to any one author, so no such attribution is asserted here.

## Connections

- [src-hernan-2020-what-if-ch23-causal-mediation](../sources/src-hernan-2020-what-if-ch23-causal-mediation.md) (grounds) — causal mediation; the CDE-vs-NDE distinction, the no-unmeasured-$`M`$-$`Y`$-common-cause requirement, the separable-direct-effect reinterpretation, and the surrogate-mediator caveat.
- [src-hernan-2020-what-if-ch22-target-trial-emulation](../sources/src-hernan-2020-what-if-ch22-target-trial-emulation.md) (grounds) — introduces the controlled direct effect (Technical Point 22.1) and its FFRCISTG identifiability from a sequentially randomized experiment (Technical Points 22.1–22.2).
- [mediator](../concepts/mediator.md) — the variable $`M`$ that the CDE holds fixed; a controlled direct effect exists only when interventions on $`M`$ are well defined.
- [treatment-confounder-feedback](../concepts/treatment-confounder-feedback.md) — the same sequential-randomization / FFRCISTG machinery underlies both the CDE's identification and time-varying-treatment g-methods.
- [consistency](../assumptions/consistency.md) (assumes), [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — used in the identification of the mediation estimands (Ch 23, Technical Point 23.1).

Forward-references in prose (target pages not yet authored; no wikilinks until they exist): **natural-direct-effect (NDE)** and **natural-indirect-effect (NIE)** estimand pages, a **separable-effects** / **mediation-analysis** method page, and **cross-world-counterfactual** / **NPSEM-IE** / **FFRCISTG** concept pages.

## Common confusions

Per vault `CLAUDE.md` § Disambiguation Dictionary (Tier 1 Q4 mandatory cross-reference):

- **NDE vs CDE ([Disambiguation row 6](../../_meta/constitution/disambiguation-dictionary.md#row-6)).** Both are *direct* effects — the effect of $`A`$ on $`Y`$ not through $`M`$ — but they handle the mediator differently. The **controlled** direct effect fixes $`M`$ at a constant $`m`$ for everyone ($`E[Y^{a=1,m}] - E[Y^{a=0,m}]`$); the **natural / pure** direct effect lets $`M`$ take each unit's counterfactual value under the reference treatment, $`M^{a=0}`$ ($`E[Y^{a=1,M^{a=0}}] - E[Y^{a=0,M^{a=0}}]`$). The NDE is a **cross-world** quantity — it "involves a counterfactual outcome indexed by two treatment values … that cannot occur simultaneously for the same individual in the same world" (Ch 23, p. 324) — and in general needs the NPSEM-IE cross-world independence (or the separable-effects framework); the CDE needs neither and is identifiable from a sequentially randomized experiment under FFRCISTG (Ch 22; Ch 23 §23.1).
- **Estimand vs Estimator vs Estimate ([Disambiguation row 12](../../_meta/constitution/disambiguation-dictionary.md#row-12)).** "Controlled direct effect" names an **estimand** — a target parameter, $`E[Y^{a=1,m}] - E[Y^{a=0,m}]`$. It is distinct from the *estimator* used to recover it (e.g. standardization / the g-formula adjusting for $`M`$–$`Y`$ confounders) and from the *estimate* (a number in a given sample). The estimand is defined by the causal question; whether it is *identified* depends on the assumed counterfactual model (Ch 23).
- **Total causal effect (TCE) vs Direct effect ([Disambiguation row 25](../../_meta/constitution/disambiguation-dictionary.md#row-25)).** A **total** causal effect runs along all directed paths from $`A`$ to $`Y`$; a **direct** effect — the CDE among them — is what remains once the mediated paths through $`M`$ are blocked. Adjusting for a mediator therefore does not merely tidy a total-effect estimate, it *changes the estimand*: a coefficient from a mutually-adjusted model is at best a direct effect *with respect to the other covariates in that model*, and is a **controlled** direct effect only if the further mediation assumptions this page sets out (well-defined interventions on $`M`$, no unmeasured $`M`$–$`Y`$ confounding, FFRCISTG identifiability) are also made. An unqualified *direct effect* in a source should therefore not be read as a CDE/NDE, and `estimand: TCE` is the correct tag for a source that argues about mediator adjustment without invoking that machinery (Hernán-Robins 2020 [Ch 18](../sources/src-hernan-2020-what-if-ch18-variable-selection-and-high-dimensional-data.md) §18.2, Figure 18.4; the CDE machinery here is Ch 22–23).

## Open Questions

- **A dedicated NDE / NIE pair.** This page defines the CDE largely by contrast with the natural direct/indirect effects; authoring `natural-direct-effect` and `natural-indirect-effect` estimand pages would let the three direct/indirect notions be compared side by side rather than through this page's CDE-centric lens.
- **When CDE and NDE coincide, and when $`\text{CDE}(m)`$ varies across $`m`$.** The sources establish that CDE and NDE are distinct and carry different identification requirements, but the precise structural conditions under which a controlled and a natural direct effect coincide — and the closely related condition (absence of $`A \times M`$ interaction on $`Y`$) under which the controlled direct effects at different $`m`$ coincide — are standard mediation results not developed in the Ch 22–23 grounding here; a future NDE page or a mediation synthesis could make them precise.
- **Estimation in practice.** Ch 23 is explicitly theoretical (no NHEFS worked example); how a CDE is actually estimated — and how sensitive it is to misspecification of the $`M`$–$`Y`$ confounder adjustment — is left for a mediation-analysis method page.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md § Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-07-02 — Page created (AI-authored under the user-authorized definitional-anchor batch; the vault's first `wiki/estimands/` page; resolves the forward-referenced dangling target `[[wiki/estimands/controlled-direct-effect]]`, referenced by the huybrechts source page). Taxonomy: `estimand` (`CDE` enum; user-confirmed via `/days`), the canonical home over the divergent `[[wiki/concepts/controlled-direct-effect]]` link on the What If Ch 22 source page, which is scheduled for retarget in the post-batch re-scan. Grounded in the ai-verified What If Ch 23 (causal mediation) + Ch 22 (target trial emulation; CDE introduced in TP 22.1) source pages; the one verbatim quote copied from Ch 23's `## Quotes` block, all other source content paraphrased; `paradigm: hybrid` recorded as a calibrated judgment per the five-question-mantra hard gate (`confidence_in_my_understanding: low`). `status: draft` pending fresh-spawn confirming CI-audit + cross-model verification before promotion.
- 2026-07-02 — Promoted `draft → audit-passed → ai-verified` via the non-source two-gate method. **Gate 1** (dual-blind cold-opus confirming audit, workflow `wf_1c3ff2ae-57b`; fidelity + coherence lenses): 2 Minor adjudicated CONFIRMED and fixed — (a) the $`A \times M`$-interaction / CDE-varies-across-$`m`$ claim, absent from the Ch 22–23 grounding, hedged as a standard mediation result beyond the cited chapters (TL;DR, Definition, and the Open Questions caveat reconciled); (b) the misdirecting "§ Common confusions" pointer on the Identification-vs-Estimation cross-reference dropped, keeping the correct row-13 number. **Gate 2** (codex gpt-5.5 source-truth-bundle cross-model gate): converged round 1 — `VERIFIED=48 MISMATCH=0 NOT-IN-SOURCE=9`, all 9 NOT-IN-SOURCE adjudicated benign first-party (the just-hedged beyond-grounding claims; faithful general-estimation synthesis; paradigm-note calibrated judgments). Not queued in `cross-verify-queue.md` (freshly-authored non-source page; both grounding source pages already ai-verified).

</details>
