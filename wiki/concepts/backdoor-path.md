---
title: "Backdoor path"
type: concept
tags: [backdoor-path, DAG, confounding, backdoor-criterion, d-separation, common-cause, conditioning, collider, conditional-exchangeability, ATE]
created: 2026-07-02
last_updated: 2026-12-27
status: cross-verified
audit_scope: facts-only
audited_on: 2026-07-02
audited_by: opus-confirming-ci-audit-wf-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-07-02
sources: [hernan2020causalinferencewhat, lipsky2022causaldirectedacyclic]
paradigm: Pearl
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-07-02 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

# Backdoor path

## TL;DR

A **backdoor path** is a **noncausal** path between treatment $`A`$ and outcome $`Y`$ that has an arrowhead pointing *into* $`A`$ — equivalently, a path that survives after deleting every arrow pointing *out of* $`A`$. The textbook's definition: "In a causal DAG, a backdoor path is a noncausal path between treatment and outcome that remains even if all arrows pointing from treatment to other variables (the descendants of treatment) are removed. That is, the path has an arrow pointing into treatment." (Hernán & Robins 2020, Ch 7, §7.1 margin). An **open** backdoor path that runs through a common cause is the structural signature of **confounding**: it transmits a *noncausal* association between $`A`$ and $`Y`$ (flowing along $`A \leftarrow \cdots \to Y`$) that is not produced by any causal effect of $`A`$ on $`Y`$, so it generally biases the $`A`$–$`Y`$ association as a measure of that effect whether or not $`A`$ in fact affects $`Y`$. Lipsky & Greenland (2022) give the compact clinical statement: "A nondirected path, such as E ← C → O that exits the exposure against the direction of an arrow, is called a backdoor path. Associations transmitted by backdoor paths produce the bias known as confounding" (p. 1083). The **backdoor criterion** (per the textbook's attribution to Pearl 1995, 2009) turns the picture into an identification rule: a set $`L`$ of measured non-descendants of $`A`$ that **blocks all backdoor paths** from $`A`$ to $`Y`$ delivers conditional exchangeability $`Y^a \perp\!\!\!\perp A \mid L`$ (this direction holds even without faithfulness; the converse, from exchangeability to the criterion, needs faithfulness and an FFRCISTG model, Technical Point 7.1) and, together with positivity and consistency, identifies the effect by standardization (Hernán & Robins 2020, Ch 7, §7.2–§7.3). "Blocking" here is exactly [d-separation](d-separation.md) restricted to the backdoor paths, so this concept rests on that criterion.

## Definition

A backdoor path is characterised by two features, both structural:

- **Noncausal.** It is not a directed (causal) path from $`A`$ to $`Y`$; the causal path $`A \to Y`$ (and a mediated causal path $`A \to M \to Y`$) is *not* a backdoor path. Backdoor paths are the routes by which $`A`$ and $`Y`$ can be associated *without* $`A`$ causing $`Y`$.
- **Arrowhead into $`A`$.** It leaves $`A`$ "against the direction of an arrow" (Lipsky & Greenland 2022, p. 1083) — equivalently, it remains after all arrows out of $`A`$ (to $`A`$'s descendants) are removed (Hernán & Robins 2020, Ch 7, §7.1 margin).

The prototypical backdoor path is the common-cause fork $`A \leftarrow L \to Y`$ (a shared cause $`L`$ of treatment and outcome); more generally the shared cause may be unmeasured, $`A \leftarrow U \to Y`$, or the path may run through several intermediate nodes. A backdoor path is **open** (able to transmit association) or **blocked** (transmitting none) according to the d-separation rules: the common-cause fork is open while $`L`$ is unconditioned and is blocked once $`L`$ is conditioned on (Ch 6, §6.3, Figure 6.6).

## An open backdoor path through a common cause is confounding

The vault defines **confounding** structurally as the bias due to common causes of $`A`$ and $`Y`$, which result in an *open* backdoor path (Hernán & Robins 2020, Ch 7, §7.1; see [confounding](confounding.md)). The bias from a backdoor path that is opened by conditioning on a common effect is called selection bias instead; the chapter gives the wider definition, bias due to any open backdoor path, as an alternative (Ch 7, p. 97). The two grounding sources agree on the mechanism and on its remedy: conditioning on the confounder $`L`$ on the fork $`A \leftarrow L \to Y`$ **closes** the backdoor path and removes the bias (Ch 6, §6.3, Figure 6.6; Lipsky & Greenland 2022, p. 1083). When the common cause is unmeasured ($`U`$) but has a measured child on the same path ($`A \leftarrow L \leftarrow U \to Y`$), conditioning on the measured $`L`$ can still close the path even though the path contains the unknown $`U`$ (Lipsky & Greenland 2022, p. 1084).

## The backdoor criterion (identification, not estimation)

The backdoor criterion is the identification rule built on the backdoor-path picture (per the textbook's attribution to Pearl 1995, 2009). A set $`L`$ of measured non-descendants of $`A`$ satisfies it when (i) conditioning on $`L`$ blocks all backdoor paths between $`A`$ and $`Y`$, and (ii) $`L`$ contains no descendant of $`A`$. Under faithfulness and an FFRCISTG causal model, satisfying the backdoor criterion is *equivalent* to conditional exchangeability $`Y^a \perp\!\!\!\perp A \mid L`$ (Hernán & Robins 2020, Ch 7, §7.2–§7.3, Technical Point 7.1) — the textbook states the sufficient-set version directly: "We say that a set L of measured non-descendants of A is a sufficient set for confounding adjustment when conditioning on L blocks all backdoor paths—that is, the treated and the untreated are exchangeable within levels of L." (Ch 7, §7.2). Given positivity and consistency — the other identification assumptions the chapter assumes throughout (Ch 7, §7.1) — the criterion then identifies the counterfactual risk by standardization:

```math
\Pr[Y^a = y] = \sum_l \Pr[Y = y \mid A = a, L = l]\,\Pr[L = l].
```

Crucially, the backdoor criterion **identifies** the effect — it certifies that the effect is a function of the observed-data distribution given the assumptions — but it does **not** estimate it. Estimation under a satisfied backdoor set is carried out by standardization, [IP weighting](../methods/ip-weighting.md), or the other g-methods (Ch 7, §7.6). Saying "the backdoor criterion (or a particular method) *identifies* the effect" and "method X *estimates* it" are distinct claims that should not be merged (Disambiguation row 13, identification vs estimation).

## Conditioning asymmetry: close a backdoor path, but never open a collider path

Not every variable on a noncausal path should be conditioned on — the correct action depends on the variable's structural role, and the two roles pull in opposite directions:

- **Non-collider (such as a confounder) on a backdoor path** → conditioning **closes** the path (removes the bias it carries).
- **Collider on a path** → conditioning **opens** the path at that collider (and can create bias when nothing else on the path blocks it). "conditioning on a collider (or one of its effects) actually opens the path at that collider; not conditioning on the collider leaves the path closed and avoids bias" (Lipsky & Greenland 2022, p. 1083).

Hence "adjust for everything" is unsafe. Conditioning on a **collider** can *introduce* selection bias where there was none — the M-bias structure of Figure 7.4 and the collider configuration of Figure 7.7, where conditioning on $`L`$ opens a collider path rather than closing a backdoor path (Hernán & Robins 2020, Ch 7, §7.4). Conditioning on a **descendant of $`A`$** fails for a *distinct* reason: even a descendant that happens to block all backdoor paths still fails to identify the ATE, because, in Figure 7.11, conditioning on it blocks the causal pathway from $`A`$ to $`Y`$; conditional exchangeability cannot be read off the SWIG (Ch 7, Fine Point 7.4, Figures 7.11 and 7.12) — an identification failure, not selection bias, because no collider path is opened there. A valid backdoor-blocking set is therefore defined by two conditions — (i) conditioning on it blocks every backdoor path from $`A`$ to $`Y`$, and (ii) it contains no descendant of $`A`$; conditioning on a collider is hazardous precisely because it can *open* a path and thereby defeat condition (i), not because "no colliders" is a separate clause of the criterion (see [collider](collider.md)).

## Caveats and boundary cases

- **Confounders can be in the future of $`A`$ but must not be descendants of $`A`$.** What disqualifies a variable from a backdoor-blocking set is being a *descendant of* $`A`$ on the diagram, not being *temporally posterior* to $`A`$ (Hernán & Robins 2020, Ch 7, Fine Point 7.4, per its attribution to Rosenbaum 1984 and Robins 1986).
- **Surrogate confounders give at most partial blockage.** Adjusting for a measured proxy $`L`$ of an unmeasured common cause $`U`$ may adjust for some of the confounding that $`U`$ causes. When $`L`$ is a binary, nondifferentially misclassified version of $`U`$, adjusting for it partially blocks the path $`A \leftarrow U \to Y`$ under some weak conditions. It cannot fully close the path unless $`L`$ is perfectly correlated with $`U`$ (Ch 7, Fine Point 7.3).
- **Residual confounding is not all-or-nothing.** An unblocked backdoor path may be weak (small effects of $`L`$ on $`A`$ or $`Y`$) and induce negligible bias, and several strong open paths may bias in opposite directions and partly cancel (Ch 7, §7.2).
- **When the backdoor set is unmeasured, other criteria may still identify the effect** — the front-door criterion via a fully-mediating $`M`$ (Ch 7, Technical Point 7.4), instrumental variables ([Ch 16](../sources/src-hernan-2020-what-if-ch16-instrumental-variable-estimation.md)), difference-in-differences with a negative outcome control (for the effect in the treated), and proximal causal inference (Ch 7, Technical Point 7.3) — each substituting a *different* unverifiable assumption for conditional exchangeability rather than dispensing with assumptions.

## Paradigm note

This page records `paradigm: Pearl` because the backdoor path — a path property read off a DAG's topology — and the backdoor criterion built on it belong to the graphical identification apparatus that Hernán & Robins attribute to Pearl (1995, 2009) (Hernán & Robins 2020, Ch 7, §7.2–§7.3). The classification is a judgment rather than a first-party self-description, and the treatment is genuinely blended: the backdoor criterion is Pearl-school, but the default counterfactual model in *What If* is Robins-school (FFRCISTG), and for the single-world intervention graphs with which the chapter explains the criterion it refers to Richardson and Robins (2013) (p. 101); both grounding source pages (What If Ch 7, `paradigm: hybrid`; Lipsky & Greenland 2022, `paradigm: Pearl` with a noted Greenland-tradition hedge) reflect this. Per the five-question mantra hard gate (CLAUDE.md § Workflow rules), because the paradigm tag is a judgment, `confidence_in_my_understanding` is capped at `low`.

## Connections

- [src-hernan-2020-what-if-ch7-confounding](../sources/src-hernan-2020-what-if-ch7-confounding.md) (defines) — the backdoor-path definition (§7.1 margin), the sufficient-set / backdoor criterion (§7.2–§7.3), the FFRCISTG-vs-NPSEM-IE bidirectionality caveat (Technical Point 7.1), and the descendant-vs-future-of-$`A`$ rule (Fine Point 7.4).
- [src-lipsky-2022-causal-directed-acyclic-graphs](../sources/src-lipsky-2022-causal-directed-acyclic-graphs.md) (grounds) — the applied JAMA primer: backdoor path as a nondirected path exiting $`A`$ against an arrow, confounding as the bias that the associations it transmits produce, and closing the path by conditioning on the confounder.
- [src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects](../sources/src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects.md) — the DAG / path vocabulary and the d-separation blocking rules that decide when a backdoor path is open (§6.2–§6.3, Figure 6.6).
- [confounding](confounding.md) — the bias that an open backdoor path through a common cause produces; this page is its graphical characterisation.
- [d-separation](d-separation.md) — "blocking all backdoor paths" is d-separation restricted to the backdoor paths.
- [collider](collider.md) — the structural role that must *not* be conditioned on when blocking a backdoor path, because the path opens at that collider, unless the path is blocked elsewhere, for example by another variable in the set (Ch 7, Figure 7.6, p. 97).
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (grounds) — a satisfied backdoor criterion is the graphical form of $`Y^a \perp\!\!\!\perp A \mid L`$.
- [ip-weighting](../methods/ip-weighting.md) — one of the estimation methods used *after* a backdoor set has been identified.

Forward-references in prose (target pages not yet authored; no wikilinks until they exist): a dedicated **backdoor-criterion** concept page (a distinct dangling target from Chapter 7, whose identification rule this page describes) and a **faithfulness** concept page (required for the bidirectional backdoor ⇔ exchangeability equivalence).

## Common confusions

Per vault `CLAUDE.md` § Disambiguation Dictionary (Tier 1 Q4 mandatory cross-reference):

- **Confounding vs Selection bias ([Disambiguation row 7](../../_meta/constitution/disambiguation-dictionary.md#row-7)).** Both are failures of exchangeability, but the structural signatures are opposite: confounding comes from an *open backdoor path through a common cause* ($`A \leftarrow L \to Y`$), removed by *conditioning* on $`L`$; selection bias comes from *conditioning on a common effect* ($`A \to C \leftarrow Y`$), *created* by conditioning on $`C`$. The remediation directions therefore point opposite ways — control the confounder, do not control the collider (Lipsky & Greenland 2022; Hernán & Robins 2020, Ch 7 and [Ch 8](../sources/src-hernan-2020-what-if-ch8-selection-bias.md)).
- **Backdoor path vs causal (directed) path.** A backdoor path leaves $`A`$ with an *arrowhead into* $`A`$ and is noncausal; the causal path $`A \to Y`$ (and the mediated $`A \to M \to Y`$) points *out of* $`A`$ and carries the effect of interest. Blocking backdoor paths removes confounding; blocking a *causal* path (e.g., conditioning on the mediator $`M`$) instead removes part or all of the effect you are trying to estimate.
- **Identification vs Estimation ([Disambiguation row 13](../../_meta/constitution/disambiguation-dictionary.md#row-13)).** The backdoor criterion is a statement about *identifiability* — that the effect is a function of the observed-data distribution *given* the assumptions. It does not, by itself, produce an estimate; standardization / IP weighting / g-methods do the estimation. Writing "only method X identifies the effect" conflates the two: the effect is *identified by the assumptions* (a satisfied backdoor set, positivity and consistency), and method X merely *estimates* it correctly.
- **Backdoor criterion vs front-door criterion.** The backdoor criterion blocks common-cause paths using a *measured* adjustment set $`L`$; the front-door criterion identifies $`\Pr[Y^a = 1]`$ through a variable $`M`$ that fully mediates the effect of $`A`$ on $`Y`$ *and shares no unmeasured cause with either $`A`$ or* $`Y`$ — usable even *when the backdoor adjustment set is unmeasured* (Hernán & Robins 2020, Ch 7, Technical Point 7.4). They are complementary identification strategies, not variants of one rule.

## Open Questions

Synthesis-gaps — what the surveyed sources leave open for this definitional anchor:

- **M-bias collider vs surrogate confounder in practice.** A measured $`L`$ that is associated with both $`A`$ and $`Y`$ can be an M-bias collider (adjustment *harms*; Figure 7.4) or a surrogate confounder (adjustment *helps*; Fine Point 7.3); the two are distinguished only by the full DAG, which is rarely known with certainty. The sources give no model-free rule for the prudent default when subject-matter knowledge cannot tell them apart.
- **Sizing the bias of an unblocked path.** The backdoor-path picture is qualitative — it says *whether* a path is open, not *how much* bias an open path induces. Signed diagrams (Fine Point 7.1) give direction but not magnitude, and standard DAGs are silent on it; a unified sensitivity framework across the backdoor / front-door / IV routes is not developed in the surveyed sources.
- **Choosing a backdoor set under an unknown graph.** Applying the criterion presupposes the true causal DAG. When the graph is uncertain, the "close all backdoor paths" instruction is under-determined, and the sources defer robust set-selection under structural uncertainty (Ch 7, §7.4 on the absence of any guarantee the researcher's DAG is correct).

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md § Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-07-02 — Page created (AI-authored under the user-authorized definitional-anchor batch; resolves the forward-referenced dangling target `[[wiki/concepts/backdoor-path]]`, referenced by Lipsky & Greenland 2022; authored alongside the coupled [d-separation](d-separation.md) anchor because the backdoor criterion is defined via d-separation). All claims grounded in the two `sources:` entries `hernan2020causalinferencewhat` and `lipsky2022causaldirectedacyclic` via their **ai-verified** source pages (What If Ch 7 primary for the backdoor definition + criterion; Ch 6 for the d-separation blocking rules; Lipsky & Greenland 2022 for the applied primer); every verbatim quote copied from those pages' `## Quotes` blocks; source-page-vs-paper-object citations follow the non-source quote-provenance convention. `status: draft` pending fresh-spawn confirming CI-audit + cross-model verification before promotion.
- 2026-07-02 — Promoted `draft → audit-passed → ai-verified` via the non-source two-gate method. **Gate 1** (dual-blind cold-opus confirming audit, fidelity + coherence lenses, workflow `wf_f32796f8-637`): 0 Critical / 0 Major; 2 Minor fixed — dropped the "(Ch 7, Open Question Q1)" locator that cited the What If Ch 7 source page's own `## Open Questions` synthesis apparatus as though it were a book object; and separated "descendant of $`A`$" from the collider selection-bias mode (it is a *distinct* identification failure per Fine Point 7.4 / Figure 7.11, not selection bias). **Gate 2** (codex(gpt-5.5) source-truth-bundle, grounding = ai-verified What If Ch 7 + Ch 6 + lipsky-2022): converged over 3 rounds; r1 fixed 3 items (confounding-signature phrasing → noncausal association biasing the effect estimate whether or not $`A`$ affects $`Y`$; backdoor-blocking set stated as the (i)+(ii) criterion with "no collider" *not* a separate clause; DID "negative controls" → "a negative outcome control") + r2 fixed 2 (standardization identification also requires positivity + consistency — TL;DR + body; front-door $`M`$ "shares no unmeasured cause with either $`A`$ or $`Y`$" condition added); r3 residual 2 MISMATCH adjudicated false-positive (front-door "either A or Y" is source-exact per Technical Point 7.4; Lipsky `A ← L ← U → Y` is a vault-notation paraphrase of `E ← C ← U → O`, no quote marks, structurally exact). Audit triple + cross_model pair written; `index.md` + `log.md` synced; NOT queued in `cross-verify-queue.md` (grounding sources already ai-verified). Report: `_meta/audit-reports/2026-07-02-d-separation-backdoor-path-concept-gate.md`. Verification ladder: non-source two-gate.

</details>
