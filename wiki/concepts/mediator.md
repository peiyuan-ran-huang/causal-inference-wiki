---
title: "Mediator"
type: concept
tags: [mediator, mediation, direct-effect, indirect-effect, DAG, overadjustment, collider, observational]
created: 2026-07-02
last_updated: 2026-12-29
status: cross-verified
audit_scope: facts-only
audited_on: 2026-07-02
audited_by: opus-confirming-ci-audit-wf-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-07-02
sources: [hernan2020causalinferencewhat, lipsky2022causaldirectedacyclic]
paradigm: hybrid
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-07-02 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

# Mediator

## TL;DR

A **mediator** is a variable $`M`$ that lies on a **directed (causal) path** from an exposure/treatment $`A`$ to an outcome $`Y`$ — i.e. $`A \rightarrow M \rightarrow Y`$ — so that it transmits part of $`A`$'s effect on $`Y`$ (Lipsky & Greenland 2022; Hernán & Robins 2020, Ch 23). It is the object whose "how" a mediation analysis studies: the pathway *through* the mediator carries the **indirect effect**, the remaining pathways carry the **direct effect**. A mediator is *not* a confounder (a common cause of $`A`$ and $`Y`$) and *not*, in itself, a collider (a common effect); mistaking one for another drives two opposite analytic errors. Conditioning on a mediator to "block" the indirect pathway **removes part of the effect of interest** (overadjustment) and can additionally **open a biasing path** if the mediator is also a collider on some other path (Lipsky & Greenland 2022). In the causal-diagram theory of *What If*, treating $`M`$ as a mediator further presumes that **intervening to set $`M`$ is well defined**; when it is not, $`M`$ is only a *surrogate* for an unknown true mediator (Ch 23, Fine Point 23.2).

## Definition and graphical characterization

On a causal DAG, a mediator is an intermediate variable on a **directed path** from cause to effect: paths that follow the arrows from $`A`$ to $`Y`$, such as $`A \rightarrow M \rightarrow Y`$, are directed paths, and $`M`$ is the intermediate (mediating) variable on such a path (Lipsky & Greenland 2022, §Methods). This places the mediator in contrast with the other roles a third variable can play on a DAG:

- a **confounder** sits on a *nondirected* backdoor path as a common cause ($`A \leftarrow C \rightarrow Y`$);
- a **collider** is a common effect where two arrowheads meet ($`A \rightarrow S \leftarrow Y`$);
- a **mediator** sits on the *directed* path itself ($`A \rightarrow M \rightarrow Y`$), downstream of the exposure and upstream of the outcome.

The mediator carries the part of $`A`$'s effect that is *transmitted through* $`M`$ (the indirect effect); the effect that reaches $`Y`$ without passing through $`M`$ is the direct effect (Ch 23, §23.1, p. 323).

## Conditioning on a mediator

Because a mediator lies on the causal path, statistically controlling for it is consequential in a way that controlling for a confounder is not:

- **It removes part of the effect of interest.** Conditioning on $`M`$ blocks the $`A \rightarrow M \rightarrow Y`$ pathway, so the resulting association reflects only the effect of $`A`$ on $`Y`$ *not* mediated by $`M`$. A researcher may want exactly this (to isolate a direct effect), but if the target is the *total* effect of $`A`$, adjusting for a mediator is an error — the removed indirect portion is part of what was being estimated (Lipsky & Greenland 2022, §Methods). This is the mechanism of **overadjustment** for a mediator.
- **It can open a biasing path.** Conditioning on a mediator can itself introduce bias if the mediator is *also* a collider on another path — conditioning on a collider opens that path (Lipsky & Greenland 2022, §Methods; see [collider](collider.md) and [collider-stratification-bias](../pitfalls/collider-stratification-bias.md)).

Estimating the effect of $`A`$ *not* mediated through $`M`$ therefore cannot, in general, be done by simply adjusting for $`M`$; it is the province of the direct-effect estimands and mediation methods (the controlled and natural direct effects; see [controlled-direct-effect](../estimands/controlled-direct-effect.md)), and these are not identified if $`M`$ and $`Y`$ have unmeasured common causes (Ch 23, p. 324).

## Well-defined interventions and surrogate mediators

In the causal-diagram theory of *What If* (§9.5), the arrow from $`M`$ to $`Y`$ is causally interpretable only when interventions on $`M`$ are **well defined**. When they are not, $`M`$ is not a true mediator but a **surrogate** for an unknown variable $`H`$ for which well-defined interventions exist; in that case the mediator-based direct effects (pure/natural and controlled) do not exist. The interventionist theory of mediation, which intervenes on separable components of *treatment* rather than on $`M`$, still applies as long as such components are substantively meaningful and can be intervened on (Ch 23, §23.4 and Fine Point 23.2, p. 330). A mediator, in the fullest causal sense, is thus not merely "a variable on the causal path" but one on which an intervention can be coherently defined.

## Paradigm note

`paradigm: hybrid`. The core definition — a variable on a directed path from exposure to outcome — is a **graphical / DAG** notion, squarely in the Pearl-school causal-diagram tradition (the grounding primer, Lipsky & Greenland 2022, is `paradigm: Pearl`). The refinements that matter for *causal* mediation — well-defined interventions on the mediator and the surrogate-mediator distinction — come from *What If* Ch 23 (`paradigm: Robins`). Because the concept as used here straddles the graphical definition and this refinement, the page tags `paradigm: hybrid`; `confidence_in_my_understanding: low` records that this is a calibrated cross-paradigm judgment (five-question-mantra hard gate), not a single first-party statement.

## Connections

- [src-lipsky-2022-causal-directed-acyclic-graphs](../sources/src-lipsky-2022-causal-directed-acyclic-graphs.md) (grounds) — the graphical definition (mediator = intermediate on a directed path) and the conditioning-on-a-mediator consequences (removes part of the effect; may open a collider path).
- [src-hernan-2020-what-if-ch23-causal-mediation](../sources/src-hernan-2020-what-if-ch23-causal-mediation.md) (grounds) — the interventionist theory of mediation; well-defined interventions on $`M`$, surrogate mediators, and the direct/indirect-effect decomposition.
- [controlled-direct-effect](../estimands/controlled-direct-effect.md) — the direct-effect estimand obtained by fixing the mediator $`M`$ at a constant level.
- [collider](collider.md), [collider-stratification-bias](../pitfalls/collider-stratification-bias.md) — conditioning on a mediator that is also a collider opens a biasing path.
- [confounding](confounding.md) — a mediator (a variable *on* the causal path) is not a confounder (a common cause *off* it); the two call for opposite handling.
- [overadjustment](../pitfalls/overadjustment.md) — adjusting for a mediator as a bias mechanism (the total-effect failure mode).

Forward-references in prose (target pages not yet authored; no wikilinks until they exist): a **mediation-analysis** / **separable-effects** method page, and **natural-direct-effect** / **direct-effect** estimand pages.

## Common confusions

Per vault `CLAUDE.md` § Disambiguation Dictionary (Tier 1 Q4 mandatory cross-reference):

- **Mediator vs confounder ([Disambiguation row 22](../../_meta/constitution/disambiguation-dictionary.md#row-22)).** Both are third variables related to $`A`$ and $`Y`$, but a **confounder** is a *common cause* ($`A \leftarrow C \rightarrow Y`$) whose backdoor path must be **closed** by conditioning, whereas a **mediator** is *on the causal path* ($`A \rightarrow M \rightarrow Y`$) and conditioning on it **removes** part of the effect of interest. Adjust for the confounder; do not adjust for the mediator when the target is the total effect (Lipsky & Greenland 2022). The full three-role decision framework (confounder / mediator / collider — one blocking rule, three conditioning verdicts, compound cases) is laid out head-to-head in [confounder-vs-mediator-vs-collider](../comparisons/confounder-vs-mediator-vs-collider.md).
- **Mediator vs collider ([Disambiguation row 21](../../_meta/constitution/disambiguation-dictionary.md#row-21)).** A **collider** is a *common effect* where two arrowheads meet ($`A \rightarrow S \leftarrow Y`$); conditioning on it **opens** a path (selection / collider bias). A mediator sits on a directed path and conditioning **removes** the mediated portion. The two coincide only when a single variable is simultaneously a mediator on one path and a collider on another — exactly the case Lipsky & Greenland flag, where adjusting for the mediator to remove the indirect effect can *also* open a collider path (see [collider](collider.md)).
- **Surrogate mediator vs True mediator ([Disambiguation row 23](../../_meta/constitution/disambiguation-dictionary.md#row-23)).** In the causal-diagram theory of *What If* (§9.5), a **true** mediator is one on which intervening to set $`M`$ is *well defined*; when no such well-defined intervention exists, $`M`$ is only a **surrogate** for an unknown variable $`H`$ for which interventions are well defined, and the mediator-based direct effects (pure/natural and controlled) do not exist. Separable effects, which concern interventions on components of *treatment* rather than on $`M`$, can still exist if such components are substantively meaningful and can be intervened on. Interventions on a putative mediator are often not well defined (Hernán & Robins 2020, Ch 23, §23.4 and Fine Point 23.2, p. 330).

## Open Questions

- **Overadjustment as a broader pitfall.** The "conditioning on a mediator removes part of the effect" mechanism is one canonical route to overadjustment (another, in the broader variable-selection literature and beyond this page's Ch 23 / Lipsky grounding, being adjustment for an instrument / Z-bias); the dedicated [overadjustment](../pitfalls/overadjustment.md) pitfall page now carries both routes.
- **Mediator vs confounder / collider as Dictionary rows.** Both distinctions here were adopted as Disambiguation rows on 2026-07-06 (W6) — Mediator vs Confounder (row 22) and Mediator vs Collider (row 21) — formalizing the "same third variable, opposite handling" logic; the Surrogate vs True mediator distinction was adopted alongside them (row 23).
- **Surrogate vs true mediator in practice.** Ch 23's surrogate-mediator distinction (Fine Point 23.2) turns on whether an intervention on $`M`$ is well defined — a judgment that is often unclear in applied work; how to decide it in practice is left open by the theoretical grounding.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md § Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-07-02 — Page created (AI-authored under the user-authorized definitional-anchor batch; resolves the forward-referenced dangling target `[[wiki/concepts/mediator]]`, referenced by the lipsky-2022 source page and cross-referenced from What If Ch 23). Taxonomy: `concept` (user-confirmed via `/days`). Grounded in the ai-verified lipsky-2022 (causal DAGs primer — graphical definition) + What If Ch 23 (causal mediation — interventionist treatment) source pages; lipsky mediator content paraphrased from its §Methods body (no quote marks, as it is not in a `## Quotes` block); `paradigm: hybrid` recorded as a calibrated cross-paradigm judgment per the five-question-mantra hard gate (`confidence_in_my_understanding: low`). `status: draft` pending fresh-spawn confirming CI-audit + cross-model verification before promotion.
- 2026-07-02 — Promoted `draft → audit-passed → ai-verified` via the non-source two-gate method. **Gate 1** (dual-blind cold-opus confirming audit, workflow `wf_1c3ff2ae-57b`): fidelity lens **pass** (0 findings); coherence lens raised nothing against this page. **Gate 2** (codex gpt-5.5 source-truth-bundle cross-model gate): round 1 `VERIFIED=34 MISMATCH=2 NOT-IN-SOURCE=13` — both MISMATCH adjudicated **false-positive** first-party (the surrogate-mediator conditional is correctly scoped to "interventions on $`M`$ not well defined" per Ch 23 Fine Point 23.2 p. 330; the "pure/natural" gloss uses the book's own §23.1 synonym for the pure direct effect), and one Open-Questions NOT-IN-SOURCE lightly hedged (the instrument / Z-bias overadjustment route flagged as beyond this page's Ch 23 / Lipsky grounding). Round 2 after the hedge: converged — `VERIFIED=54 MISMATCH=0 NOT-IN-SOURCE=5`, all benign. Not queued in `cross-verify-queue.md` (freshly-authored non-source page; both grounding source pages already ai-verified).
- 2026-07-07 — Backlink edit (vault-apparatus only): the `## Common confusions` row-22 bullet gained a pointer to the new sibling comparison page [confounder-vs-mediator-vs-collider](../comparisons/confounder-vs-mediator-vs-collider.md) (cross-verified 2026-07-07). No claim/quote/number/attribution change; stale-reverify row queued and resolved same-day per the W4-pilot link-integrity precedent; page stays `cross-verified` per 'staleness is flagged, not demoted'.

</details>
