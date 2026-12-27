---
title: "Overadjustment"
type: pitfall
tags: [overadjustment, mediator, instrument, bias-amplification, Z-bias, variable-selection, direct-effect, collider, confounding, observational]
created: 2026-07-02
last_updated: 2026-12-27
status: cross-verified
audit_scope: facts-only
audited_on: 2026-07-02
audited_by: opus-confirming-ci-audit-wf-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-07-02
sources: [hernan2020causalinferencewhat, lipsky2022causaldirectedacyclic]
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-07-02 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

# Overadjustment

## TL;DR

**Overadjustment** is the error of including in the adjustment set a variable whose adjustment *introduces or amplifies* bias rather than removing confounding. *What If* Ch 18, §18.2 catalogues several bias-inducing variable types; two of them (set apart from the collider family) define the *overadjustment* pitfall as this page uses the word (the chapter uses it for mediators only): a **mediator** on the causal path $`A \to L \to Y`$, and an **instrument** $`Z \to A \to Y`$. Adjusting for a **mediator** blocks the mediated path $`A \to L \to Y`$ but not the direct path $`A \to Y`$, so the adjusted association becomes a biased estimator of the *total* effect (though, in Figure 18.4, an unbiased estimator of the *direct* effect not mediated through $`L`$) — overadjustment for mediators (Ch 18, §18.2, Figure 18.4, p. 245). Adjusting for an **instrument** does not remove confounding — the instrument is not on any backdoor path — and can *amplify* the bias from an unmeasured confounder ($`U`$): **bias amplification**, or **Z-bias** (Ch 18, §18.2, Figure 18.7, p. 246), though the direction is not guaranteed. Both are structurally distinct from **collider bias**, which Ch 18 files separately (Figures 18.1/18.2/18.6): a collider is a *common effect* whose adjustment *opens* a previously-blocked spurious path, whereas overadjustment for a mediator *blocks/removes* a genuine causal path and instrument-adjustment *can amplify* an existing confounding bias (see [collider-bias](collider-bias.md)). The general lesson is that adjusting for every available covariate is unsafe — "it is not advisable to adjust for all available variables" and "expert knowledge is needed to guide variable selection" (Ch 18, §18.2, p. 246); a valid confounder-adjustment set consists of **measured non-descendants of $`A`$** that block the backdoor paths (Ch 7, §7.2), which excludes mediators (descendants on the causal path) and gives no reason to include an instrument (it lies on no backdoor path, so it cannot block confounding).

## The pitfall

Overadjustment is the failure of the reflex that "adjusting for more covariates is adjusting better". *What If* Ch 18, §18.2 shows that even with no computational constraints and a quasi-infinite sample size, adjusting for the wrong variables may introduce or amplify bias; the two types that this page groups as overadjustment are a **mediator** and an **instrument** (Ch 18, §18.2, Figures 18.4, 18.7). The root distinction is between a variable that lies on the causal path, or that causes treatment without lying on any backdoor path, and a genuine confounder on an open backdoor path.

Ch 7 makes the confounder-adjustment criterion precise: "We say that a set L of measured non-descendants of A is a sufficient set for confounding adjustment when conditioning on L blocks all backdoor paths—that is, the treated and the untreated are exchangeable within levels of L." (Ch 7, §7.2). A **mediator** is a *descendant* of $`A`$ (it lies downstream on the causal path $`A \to L \to Y`$), so it is excluded from any sufficient confounder-adjustment set by construction. An **instrument**, though a non-descendant of $`A`$, lies on *no* backdoor path between $`A`$ and $`Y`$, so adjusting for it cannot block confounding — and may make it worse. Because a collider, a mediator, and an instrument "cannot be empirically identified by purely statistical algorithms," their roles must come from subject-matter knowledge about the causal structure, not be inferred from associations or change-in-estimate (Ch 18, §18.2, p. 246).

## Two routes to overadjustment

### Route 1 — adjusting for a mediator (blocking a causal path)

When $`L`$ lies on the causal path $`A \to L \to Y`$ (with a direct path $`A \to Y`$ also present), conditioning on $`L`$ blocks the mediated path $`A \to L \to Y`$ but not the direct path $`A \to Y`$. In Figure 18.4, where $`L`$ and $`Y`$ share no other cause, the adjusted $`A`$–$`Y`$ association is therefore a **biased estimator of the total effect** of $`A`$ on $`Y`$, but an **unbiased estimator of the direct effect** not mediated through $`L`$ (Ch 18, §18.2, p. 245). This is overadjustment for mediators: when the target is the *total* effect of $`A`$, adjusting for the mediator blocks the component of the effect that goes through it, which was to be part of the estimate. Isolating the direct effect *properly* is the province of the direct-effect estimands and mediation methods, not naive adjustment for the mediator — see [mediator](../concepts/mediator.md) and [controlled-direct-effect](../estimands/controlled-direct-effect.md).

### Route 2 — adjusting for an instrument (bias amplification / Z-bias)

When $`Z`$ is an instrument ($`Z \to A \to Y`$, with $`A`$ and $`Y`$ confounded by an unmeasured $`U`$), $`Z`$ is not on any backdoor path from $`A`$ to $`Y`$, so adjusting for $`Z`$ does not remove the confounding by $`U`$ — and it may **amplify** it: the $`A`$–$`Y`$ association adjusted for $`Z`$ can be further from the true effect than the association not adjusted for $`Z`$ (Ch 18, §18.2, Figure 18.7, p. 246). This is **bias amplification**, or **Z-bias**. The direction is not guaranteed — adjustment for an instrument may amplify *or* reduce the confounding bias, and in general one cannot know which (Ch 18, §18.2, p. 246). The chapter names one case in which amplification is guaranteed, the linear one: "Bias amplification is guaranteed if all the equations in the structural equation model corresponding to the causal diagram are linear (Wooldridge 2010, Pearl 2011), but may also occur in more realistic settings (Ding et al. 2017)." (Ch 18, §18.2 margin, p. 246).

### Partial overlap with the collider family

Ch 18 files collider-conditioning under the *separate* [collider-bias](collider-bias.md) pitfall (Figures 18.1/18.2/18.6), distinct from the overadjustment routes (Figures 18.4/18.7). Collider and mediator are structurally opposite in a precise sense, and the instrument differs from both:

- adjusting for a **collider** (a common effect) *opens* a previously-blocked noncausal path, **adding** a spurious association;
- adjusting for a **mediator** *blocks* a genuine causal path, **removing** part of the real (total) effect;
- adjusting for an **instrument** *can amplify* (or reduce) a confounding bias that is **already present**.

The overlap is only partial. Ch 18 notes a single variable can be simultaneously a confounder and a collider (Figure 18.6 with an added arrow from $`L`$ to $`A`$, p. 245), in which case the average causal effect cannot be identified, whether or not one adjusts for $`L`$. Separately (and beyond Ch 18 and Ch 7), a mediator can *itself* be a collider on some other path, so conditioning on it can both overadjust (block the mediated effect) and open a collider path; that overlap is grounded on [mediator](../concepts/mediator.md) ([Lipsky & Greenland 2022](../sources/src-lipsky-2022-causal-directed-acyclic-graphs.md) source page, § Methods), not in Ch 18. But these overlaps aside, the canonical overadjustment mechanisms — blocking a causal path, or amplifying an existing bias — are *not* collider-opening. This page does not restate the collider treatment; [collider-bias](collider-bias.md) owns it, and the two pages are written to be mutually consistent.

## Consequences

1. **A biased total effect (mediator route).** The adjusted estimate silently answers a *different* causal question — in Figure 18.4, the direct effect not through $`L`$ — rather than the total effect that was intended (Ch 18, §18.2, p. 245).
2. **Amplified confounding (instrument route).** Adjustment can move the estimate *further* from the truth, and the direction of the change is generally not knowable in advance (Ch 18, §18.2, p. 246).
3. **Not fixable by data alone.** Mediators and instruments (like colliders) cannot be flagged by purely statistical variable-selection algorithms; their roles are properties of the causal diagram, so expert knowledge, not a data-driven search, must guide the adjustment set (Ch 18, §18.2, p. 246).

## Detection and remediation

- **Draw the DAG and select non-descendant backdoor-blockers.** Adjust only for measured non-descendants of $`A`$ that block the backdoor paths (Ch 7, §7.2), which by construction excludes mediators (descendants on the causal path) and provides no reason to include instruments.
- **Do not equate predictive variable selection with causal variable selection.** Automatic, prediction-oriented selection procedures can pick mediators or instruments, because the criteria for prediction differ from those for causal inference (Ch 18, §18.1–§18.2).
- **If the direct (not-through-$`M`$) effect is genuinely the target, use the right tool.** Estimate a direct-effect estimand via mediation methods rather than reading the total-effect regression's mediator-adjusted coefficient as if it were the total effect (see [controlled-direct-effect](../estimands/controlled-direct-effect.md), [mediator](../concepts/mediator.md)).
- **Carry out multiple sensitivity analyses, but do not read a variable's role from them.** *What If* says that the best advice may be to implement several analytic methods and inspect whether the effect estimates are compatible (Ch 18, §18.5, p. 251). Whether a variable is a mediator or an instrument cannot be decided from the data; that needs expert knowledge (§18.2, p. 246).

## Connections

- [src-hernan-2020-what-if-ch18-variable-selection-and-high-dimensional-data](../sources/src-hernan-2020-what-if-ch18-variable-selection-and-high-dimensional-data.md) (grounds) — §18.2 catalogues the bias-inducing variable types; Figure 18.4 (overadjustment for a mediator) and Figure 18.7 (instrument / bias amplification) are the two routes of this page, filed distinctly from the collider figures.
- [src-hernan-2020-what-if-ch7-confounding](../sources/src-hernan-2020-what-if-ch7-confounding.md) (grounds) — §7.2 the sufficient-adjustment-set criterion (measured non-descendants of $`A`$ blocking all backdoor paths), which excludes mediators and gives no reason to include instruments.
- [collider-bias](collider-bias.md) — the sibling pitfall covering the *common-effect* route (adjustment *opens* a spurious path); structurally opposite to overadjustment for a mediator, and this page is written to be consistent with its "collider bias vs over-adjustment" framing.
- [mediator](../concepts/mediator.md) — the variable adjusted for in Route 1; adjusting for it removes the mediated portion of the effect.
- [controlled-direct-effect](../estimands/controlled-direct-effect.md) — the estimand to target if the direct (not-through-$`M`$) effect is genuinely wanted, instead of naive mediator adjustment.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — overadjustment is a failure to choose an adjustment set that achieves conditional exchangeability *without* blocking causal paths or opening/amplifying biasing ones.

Forward-references in prose (target pages not yet authored; no wikilinks until they exist): an **instrument** / **bias-amplification (Z-bias)** page (the Route-2 mechanism; Ch 18 links a `bias-amplification` target that does not yet exist), a **variable-selection** method page (the chapter's primary topic), and a **mediation-analysis** / **direct-effect** method page.

## Common confusions

Per vault `CLAUDE.md` § Disambiguation Dictionary (Tier 1 Q4 mandatory cross-reference):

- **Overadjustment vs Collider bias ([Disambiguation row 17](../../_meta/constitution/disambiguation-dictionary.md#row-17)).** Both are failure modes of adjusting for the "wrong" variable, but collider and mediator are structurally opposite. A **collider** is a common effect ($`A \to C \leftarrow Y`$). The path through it is *blocked* until you condition on it or on a descendant of it, so adjustment *opens* a noncausal path and *adds* a spurious association. A **mediator** lies *on* the causal path ($`A \to M \to Y`$); adjusting for it *blocks* part of the real effect, *removing* the mediated portion of the total effect. Adjusting for a collider opens a noncausal path; overadjustment for a mediator blocks a causal one (and instrument-adjustment can amplify an existing bias) (Ch 18, §18.2).
- **Mediator vs confounder ([Disambiguation row 22](../../_meta/constitution/disambiguation-dictionary.md#row-22)).** A **confounder** is a variable that, given the variables already adjusted for, is needed to block an open backdoor path (such as $`A \leftarrow U \to Y`$), a *non-descendant* of $`A`$; a **mediator** is a *descendant* of $`A`$ on the causal path ($`A \to M \to Y`$) that must *not* be adjusted for when the target is the total effect. Ch 7's sufficient-set criterion (measured non-descendants of $`A`$; §7.2) formalises the exclusion — treating a mediator as if it were a confounder is the mediator route to overadjustment (Ch 7, §7.2; Ch 18, §18.2).

## Open Questions

- **A dedicated bias-amplification / instrument page.** Ch 18 links a `bias-amplification` target that is not yet authored. The Route-2 mechanism (adjusting for an instrument amplifies unmeasured confounding, with direction indeterminate in general but guaranteed under linearity) — and its relationship to instrumental-variable estimation (Ch 16, where the same $`Z`$ is used *constructively*) — warrants its own page.
- **Signing the instrument-adjustment bias in practice.** The grounding source establishes that bias amplification is guaranteed only under a linear structural equation model and that the direction is otherwise generally unknowable (Ch 18, §18.2, p. 246); a practical rule for when adjusting for a near-instrument is safe (or when it reduces rather than amplifies bias) is left open.
- **Distinguishing a mediator from a confounder without the true DAG.** The mediator/confounder split turns on causal ordering (descendant of $`A`$ vs non-descendant common cause), which is a subject-matter judgment, not a data-readable one (Ch 7, §7.2; Ch 18, §18.2); a model-free diagnostic is not provided by the grounding source.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md § Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-07-02 — Page created (AI-authored under the user-authorized definitional-anchor batch; `wiki/pitfalls/` anchor resolving the forward-referenced dangling target `[[wiki/pitfalls/overadjustment]]`, referenced by the What If Ch 18 source page, which maps it to Figure 18.4 (mediator) + Figure 18.7 (instrument / bias amplification)). Taxonomy: `pitfall` (user-confirmed via `/days`); covers **both** the mediator route (blocks a causal path) and the instrument / Z-bias route (amplifies existing confounding), per the Ch 18 §18.2 grouping. Grounded in the ai-verified What If Ch 18 (variable selection, primary) + Ch 7 (the sufficient-adjustment-set / non-descendant criterion) source pages; the three verbatim quotes are copied from those pages' `## Quotes` blocks (Ch 7 §7.2 sufficient-set; Ch 18 p. 246 "not advisable to adjust for all available variables" + "expert knowledge is needed"; Ch 18 p. 246 margin bias-amplification-under-linearity), with the mediator-overadjustment "biased total / unbiased direct" mechanism paraphrased from Ch 18 §18.2 body prose per the non-source quote-provenance convention. The § "Partial overlap with the collider family" was written mutually coherent with the already-ai-verified [collider-bias](collider-bias.md) (which frames the same distinction from the collider side), per `ref_internal_coherence_audit_axis`; it does not contradict that page, and the instrument route is presented without asserting a `bias-amplification` page that does not yet exist. `status: draft` pending fresh-spawn confirming CI-audit + cross-model verification before promotion.
- 2026-07-02 — Promoted `draft → audit-passed → ai-verified` via the non-source two-gate method. **Gate 1** (dual-blind cold-opus confirming audit, workflow `wf_894b73f0-44f`): fidelity lens 2 Minor, both fixed — (a) the TL;DR term "overadjustment for mediators" was double-quoted but is Ch 18 body prose, not a `## Quotes`-block fragment → de-quoted (the page already used it unquoted elsewhere); (b) the "a mediator can itself be a collider on another path" overlap claim was out-of-source vs the Ch 18 / Ch 7 grounding → reframed as an explicit cross-page aside grounded on [mediator](../concepts/mediator.md) (Lipsky & Greenland 2022), not Ch 18; coherence lens raised nothing against this page. **Gate 2** (codex gpt-5.5 source-truth-bundle; 2 grounding sources Ch 18 / Ch 7): converged to `MISMATCH=0` (VERIFIED=62; 14 NOT-IN-SOURCE all benign — synthesis / apparatus / frontmatter). Round 1 corrected "§18.2 catalogues two such variable types alongside colliders" (the source lists **five** bias-inducing categories) → "catalogues several … two of which define the overadjustment pitfall". Round 2 scoped "gains nothing from instruments" to backdoor-blocking (the source notes instrument-adjustment can also reduce bias) and softened "a confounder … must be adjusted for" → "whose open backdoor path must be blocked by adjustment". Not queued in `cross-verify-queue.md` (freshly-authored non-source page; grounding source pages Ch 18 / Ch 7 already ai-verified). Audit report: `_meta/audit-reports/2026-07-02-censoring-overadjustment-gate.md`.

</details>
