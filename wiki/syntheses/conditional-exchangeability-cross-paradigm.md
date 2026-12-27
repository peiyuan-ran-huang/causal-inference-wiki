---
title: "Conditional exchangeability: cross-paradigm overview from Hernán-Robins source pages"
type: synthesis
tags: [synthesis, conditional-exchangeability, identification, no-unmeasured-confounding, sequential-exchangeability, hybrid]
created: 2026-05-08
last_updated: 2026-06-26
status: archived
superseded_by: wiki/assumptions/conditional-exchangeability
audit_scope: facts-only
audited_on: 2026-06-10
audited_by: fable5-reverify-v1
sources: [hernan2020causalinferencewhat, hernan2022targettrialemulation]
---
> **Status: archived.** This page was drafted by an AI model and is archived: it has been superseded by [conditional-exchangeability](../assumptions/conditional-exchangeability.md) and is kept for reference only. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

# Conditional exchangeability: cross-paradigm overview from Hernán-Robins source pages

## TL;DR

The wiki defines conditional exchangeability as the conditional independence statement `Y^a ⫫ A | L` (potential outcomes are independent of treatment given measured covariates `L`), holding for both treatment levels `a = 0, 1`. Per vault `CLAUDE.md` § Disambiguation Dictionary Row 1, it is operationally equivalent to Rubin's "no unmeasured confounding" under the potential-outcomes framework, with `[[wiki/assumptions/conditional-exchangeability]]` as the canonical landing page (forward-looking — not yet authored). Ch 22 extends the assumption to time-varying treatments via **sequential exchangeability**.

## Background

The assumption is the central identifying condition for observational causal inference under the Hernán-Robins / Rubin paradigms — formally weaker than full randomisation but strong enough to license the standard causal-effect identification proofs. `[[wiki/sources/src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models]]` (audit-passed — substantive layer reviewed; mental-model layer pending user review) Identification (p.164) states the three-condition identifiability set (conditional exchangeability + positivity + consistency) under which IP weighting is licensed; `[[wiki/sources/src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula]]` Identification cites *What If* Technical Point 2.3 (located in Ch 2; cited from Ch 13 p.176 side margin) for the **standardization** proof that, under the same three conditions, the standardized mean equals the counterfactual mean `E[Y^{a,c=0}]`. The assumption is **empirically untestable** because it is a statement about counterfactual quantities (Ch 13 §13.5, p.182-183).

The wiki currently surfaces the assumption only through source-page Identification sections — no dedicated `wiki/assumptions/` page yet exists (this synthesis exists precisely to bridge that gap until the assumption page lands).

## Definitions across the source pages

### Standard form (binary point-treatment) — Ch 12

`[[wiki/sources/src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models]]` (audit-passed — substantive layer reviewed; mental-model layer pending user review) Identification (p.164–165; the symbol `Y^a ⫫ A | L` appears at the top of p.165, the covariate list at the foot of p.164):

The assumption is written `Y^a ⫫ A | L` for both `a = 0, 1`, where `L` is the 9 measured baseline covariates of the NHEFS smoking-cessation example (sex, age, race, education, smoking intensity, smoking duration, physical activity, recreational exercise, and weight in kg — the chapter counts intensity and duration of smoking as two separate covariates to total 9). The chapter's verbal gloss: the 9 measured baseline covariates are sufficient to adjust for confounding.

### Form with censoring extension — Ch 13

`[[wiki/sources/src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula]]` Identification (Ch 13 §13.5, p.182; the joint-independence form is introduced for censoring in Ch 12 §12.6, p.173):

When the estimand is `E[Y^{a, c=0}]` (counterfactual outcome had the unit been treated and uncensored), the assumption extends to joint independence: `Y^{a,c=0} ⫫ (A,C) | L`. The verbal gloss: quitters and non-quitters are exchangeable conditional on the 9 measured covariates `L`; the chapter notes Fine Point 14.2 as a forward reference for technical details.

Per Ch 13 §13.5 (p.181-183), the assumption sits at the head of three classes of validity threat (identifiability conditions, measurement, model misspecification) — the chapter explicitly emphasises that the conditions are not empirically testable and require expert judgment to defend.

### Time-varying extension (sequential exchangeability) — Ch 22

`[[wiki/sources/src-hernan-2020-what-if-ch22-target-trial-emulation]]` (audit-passed — substantive layer reviewed; mental-model layer pending user review) Identification (p.317–318):

For sustained treatment strategies (per-protocol estimand under dynamic regimes), Ch 22 describes — verbally, "exchangeability conditional on the measured covariates" — the generalisation to **sequential exchangeability**. In the standard g-methods notation introduced earlier in Part III (Ch 19–21), this is:

```
A_k ⫫ Y^{ḡ} | Ā_{k−1}, L̄_k
```

— at each time `k`, treatment is independent of counterfactual outcome under strategy `ḡ` given the history of past treatments `Ā_{k−1}` and time-varying covariates `L̄_k`. (Ch 22 itself states the condition in words rather than this symbolic form, which belongs to the formal g-methods treatment of Part III.) This is the structural condition that licenses g-methods (g-formula, IP weighting of marginal structural models, g-estimation) for time-varying treatment / time-varying confounding settings; standard regression adjustment fails when confounders are themselves affected by prior treatment.

Ch 22 (p.318) makes the structural claim: time-varying confounding in observational data has the same structure as nonrandom non-compliance in randomised trials — this homology is what justifies a unified analytic approach across RCTs and observational studies under the target-trial-emulation framework.

### Treatment-paradigm-implicit form — JAMA 2022

`[[wiki/sources/src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data]]` (audit-passed — substantive layer reviewed; mental-model layer pending user review) Identification (p.2446):

The article itself **never explicitly names** the assumption: it speaks only of "adjustment for baseline confounders in an attempt to emulate random treatment assignment" and of "confounding from noncomparable treatment groups" (p.2446). It is the **wiki source page** for the article that *surfaces* the verbal-equivalent form "Conditional exchangeability (no unmeasured confounding given measured baseline covariates)" — done explicitly as a Tier 2 Q12 default-assumption disclosure (the page records that the paper "treats them implicitly as Hernán-Robins defaults"), not as a quotation of the article. The source page's cross-reference to vault `CLAUDE.md` § Disambiguation Dictionary for the Hernán-Robins ↔ Rubin terminology equivalence is likewise editorial annotation, not the article's own text. The article does not formalise any conditional-independence statement in symbol form — the level of mathematical formality is calibrated to a JAMA Guide-to-Statistics-and-Methods readership.

## Cross-paradigm equivalence

Per vault `CLAUDE.md` § Disambiguation Dictionary Row 1:

| Paradigm | Canonical name | Form |
|---|---|---|
| Hernán-Robins | Conditional exchangeability | `Y^a ⫫ A \| L` |
| Rubin | No unmeasured confounding | (operationally equivalent under potential outcomes) |

The Dictionary's distinguishing rule states the two are "operationally equivalent under potential outcomes; alias to one canonical page (`wiki/assumptions/conditional-exchangeability.md`); other paradigm names redirect via `## Common confusions`."

(The Pearl do-calculus / backdoor-admissibility formulation is widely known but is **not currently grounded in any vault source page** — `[[wiki/sources/src-hernan-2020-what-if-ch1-a-definition-of-causal-effect]]` (audit-passed — substantive layer reviewed; mental-model layer pending user review) explicitly notes Ch 1 does not introduce do-calculus / DAGs. Pearl-paradigm cross-walk is flagged in Open Questions for future ingest.)

## Companion identifying assumptions

Conditional exchangeability never identifies a causal effect alone — it works in concert with further assumptions. The Hernán-Robins textbook presentation (Ch 12 / Ch 13 Identification sections) enumerates **two**: positivity and consistency. The **wiki source page** for the JAMA 2022 article (`[[wiki/sources/src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data]]` Identification section) *surfaces* **three** companion assumptions — separately listing **no interference** — as a Tier 2 Q12 default-assumption disclosure (the 2-page Guide article does not itself enumerate identifying assumptions; the page makes the implicit Hernán-Robins defaults explicit). This decomposition follows the Hernán-Robins convention of separating consistency from no-interference, rather than bundling them under Rubin's SUTVA umbrella; the Hernán-Robins paradigm typically presents them as separate assumptions to keep the consistency requirement explicit.

- **Positivity** — `Pr[A=a | L=l] > 0` for every `l` with `Pr[L=l] > 0`. Ch 12 Fine Point 12.2 (p.169) distinguishes structural from random violations: structural zeros preclude population-level inference; random zeros may be smoothed by parametric extrapolation under the implicit assumption of random nonpositivity. Ch 13 Fine Point 13.1 (p.176) elaborates the differential impact on IP weighting vs standardization.
- **Consistency** — the version of treatment received determines the observed outcome. Ch 13 (p.182) explicitly notes the "multiple versions of treatment" caveat — quitting can be progressive vs abrupt, not-quitting can be intensity-changing — which weakens the analysis to a "somewhat vague hypothetical intervention" that randomly assigns versions with their actual study-population frequencies.
- **No interference (between units)** — each unit's potential outcomes are unaffected by other units' treatment assignments (per JAMA 2022 source, Identification section). The Hernán-Robins paradigm decomposes them so the consistency caveat (multiple versions of treatment) is independently surfaced rather than bundled under Rubin's SUTVA umbrella.

For the censoring extension (Ch 12 §12.6), positivity becomes the joint condition `Pr[A=a, C=0 | L=l] > 0` for all `l` with `Pr[L=l] > 0` (Ch 13 source-page form, decomposable as `Pr[A=a|L=l] · Pr[C=0|L=l, A=a]`).

## Common confusions

Per vault `CLAUDE.md` § Disambiguation Dictionary (Tier 1 Q4 mandatory cross-reference):

- **Row 1 (Conditional exchangeability ↔ No unmeasured confounding)** — operationally equivalent under potential outcomes; canonical landing in Hernán-Robins naming, Rubin name redirects via `## Common confusions` on the assumption page (when authored).
- **Row 7 (Confounding vs Selection bias)** — both can break exchangeability, but via different mechanisms. Confounding arises from a shared cause of treatment and outcome (open backdoor path); selection bias arises from conditioning on a collider (analytic restriction, censoring, sample selection). The Ch 12 censoring extension treats them as a joint problem requiring `W^{A,C}` weights (Ch 12 §12.6).

Confusions raised by source-page Identification sections that do not yet have Disambiguation rows:

- **Conditional exchangeability vs Sequential exchangeability** — Ch 22's extension to time-varying treatments is structurally distinct from baseline conditional exchangeability and requires history-conditioning at every time point; standard regression fails when `L_k` is affected by `A_{k-1}`. Candidate row for future Disambiguation Dictionary expansion.
- **Conditional exchangeability vs Joint exchangeability for censoring** — Ch 12 §12.6 introduce `Y^{a,c=0} ⫫ (A,C) | L` as a JOINT independence statement covering both treatment and censoring; this is distinct from the stand-alone treatment exchangeability `Y^a ⫫ A | L`.

## Open Questions

- **Pearl-paradigm cross-walk**: vault currently has no Pearl-source page; the do-calculus / backdoor-admissibility formulation of conditional exchangeability is widely cited in the methodological literature but is not source-grounded in this vault. When `wiki/sources/src-pearl-2009-causality` (or equivalent Pearl primary source) is ingested, this synthesis should be revisited and a Pearl row added to the cross-paradigm equivalence table.
- **Empirical testability sensitivity analyses**: Ch 13 §13.5 (p.183) lists several alternative-assumption analyses (negative outcome controls, g-estimation under alternative assumptions, IV under different assumptions, proximal causal inference, front-door criterion). When `[[wiki/methods/sensitivity-analysis]]` lands, this synthesis should cross-link the procedures.
- **Operational verification of the 9-covariate sufficiency claim** in the Ch 12 / Ch 13 NHEFS example — the chapters assert sufficiency by domain expert judgment; subsequent target-trial-emulation literature (Hernán & Robins 2016 AJE, ingest pending) may be relevant here — framing to be determined on ingest.
- **`[[wiki/assumptions/conditional-exchangeability]]` page authoring**: this synthesis is a forward-fill until the canonical assumption page is authored. When that page lands, this synthesis should be migrated to `archived` status with `superseded_by` pointing to the assumption page; the cross-paradigm overview content can be inlined into the assumption page's `## Common confusions` section.

<details>
<summary>Maintenance history</summary>

- 2026-06-26 — **Archived and absorbed** into [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (`status: audit-passed → archived`; `superseded_by` set). The What If-derived content of this synthesis — the three-form exchangeability hierarchy (standard `Y^a ⫫ A | L`, the Ch 12 §12.6 joint censoring form `Y^{a,c=0} ⫫ (A,C) | L`, and the sequential-exchangeability time-varying generalisation), the nine NHEFS covariates, the Technical Point 2.3 standardization↔IP-weighting equivalence reference, the Ch 22 p.318 time-varying-confounding ≅ nonrandom-noncompliance homology, the three-condition identifiability set, and the Row 1 / Row 7 Common-confusions — is inlined into the anchor page (a superset, additionally carrying Disambiguation Row 14 and the marginal-vs-conditional / counterfactual-vs-observed confusions). **Retained here, NOT absorbed** (the anchor's `sources:` is `hernan2020causalinferencewhat` only): the JAMA-2022 (`hernan2022targettrialemulation`) material — the "Treatment-paradigm-implicit form — JAMA 2022" observation that the Guide article never explicitly names the assumption (§ Definitions across the source pages) and the no-interference third-companion note (§ Companion identifying assumptions) — which is out of the anchor's single-source scope. So `superseded_by → anchor` means the anchor is the canonical landing page for conditional exchangeability; it does NOT mean the anchor reproduces this synthesis's JAMA-2022-specific content. The six `ai-verified` What If source pages (Ch 2, 3, 6, 14, 19, 20) that link this synthesis in their Connections are intentionally left unedited — their links resolve to this archived tombstone, which redirects via `superseded_by` (repointing them would trigger six stale-reverify requeues for zero lint benefit, per the v2.4 ai-verified-edit rule). Authored under the user-authorized `/auto-run` task; not committed/pushed (awaits user review).

- 2026-06-10 — Fresh re-audit (Fable 5, vs the four source PDFs incl. the JAMA 2022 article read in full); supersedes the 2026-05-10 CI-wiki-audit-v0.1 audit. 9 findings fixed: (F3/F4, the key one) the JAMA 2022 Guide does NOT itself name "conditional exchangeability" or enumerate companion assumptions — re-attributed those to the **source page's** Tier 2 Q12 default-assumption *surfacing* (the article speaks only of "adjustment for baseline confounders"); (F2/F8) "Ch 13 §13.6" does not exist (Ch 13 is §13.1–13.5) → corrected to Ch 12 §12.6; (F1) the joint censoring-independence form `Y^{a,c=0} ⫫ (A,C)|L` is introduced in Ch 12 §12.6 p.173 (was mis-cited to Ch 13 p.175) → corrected; (F5) the symbolic sequential-exchangeability form is the Part III (Ch 19–21) g-methods notation — Ch 22 states it verbally, now qualified; (F6) `Y^a ⫫ A|L` symbol is on p.165, covariate list on p.164 → "p.164–165"; (F7) NHEFS covariates corrected to the source's 9 (smoking intensity and duration are two separate covariates); (F9) "baseline weight" → "weight (in kg)". All fixes verified against the textbook PDFs (pdftotext + the JAMA article read visually). Substantive layer re-certified; `status` stays `audit-passed`; `audited_on`/`audited_by` refreshed to 2026-06-10 / fable5-reverify-v1; `last_updated` 2026-06-04 → 2026-06-10.
- 2026-06-04 — Lint hygiene: de-bracketed the not-yet-ingested Pearl forward-reference in `## Open Questions` — removed the double-bracket wikilink syntax around the `wiki/sources/src-pearl-2009-causality` code-span path so it is no longer a token a strict lint scan reads as a dead link; re-add the brackets to make it a live wikilink again once a Pearl primary source is ingested. Non-substantive (no claims/facts/citations changed) — `status` stays `audit-passed` and the `audit_scope` / `audited_on` / `audited_by` fields are preserved per § Status flow. `last_updated` bumped 2026-05-10 → 2026-06-04.

</details>
