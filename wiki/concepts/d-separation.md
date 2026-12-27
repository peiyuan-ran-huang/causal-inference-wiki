---
title: "d-separation"
type: concept
tags: [d-separation, DAG, causal-markov-assumption, faithfulness, collider, backdoor-path, conditional-independence, blocking, confounding, selection-bias]
created: 2026-07-02
last_updated: 2026-12-27
status: cross-verified
audit_scope: facts-only
audited_on: 2026-07-02
audited_by: opus-confirming-ci-audit-wf-v1
cross_model_verified_by: codex(gpt-6-sol)
cross_model_verified_on: 2026-09-24
sources: [hernan2020causalinferencewhat]
paradigm: Pearl
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-09-24 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

# d-separation

## TL;DR

**d-separation** is the graphical criterion that reads **conditional-independence** relations off a causal DAG — it decides, from the graph's topology alone, whether two variables are forced to be independent given a set of conditioned-on variables. Relative to a conditioning set, a **path** between two variables is **blocked** when it contains either (i) a **non-collider that has been conditioned on**, or (ii) a **collider that has *not* been conditioned on and none of whose descendants have been conditioned on**; otherwise the path is **open**. Two variables are **d-separated** (given the conditioning set) when *every* path between them is blocked, and **d-connected** when at least one path is open (Hernán & Robins 2020, Ch 6, §6.3, Fine Point 6.1, per the textbook's attribution to Pearl 1995). The criterion earns its central role through Pearl's theorem, stated in the textbook as: "Pearl (1988) proved the following fundamental theorem: The causal Markov assumption implies that, given any three disjoint sets $`A`$, $`B`$, $`C`$ of variables, if $`A`$ is d-separated from $`B`$ conditional on $`C`$, then $`A`$ is statistically independent of $`B`$ given $`C`$." (Hernán & Robins 2020, Ch 6, Fine Point 6.1, p. 82). The **converse** — statistical independence implying d-separation — is a *separate* assumption, **faithfulness** (Ch 6, Fine Point 6.2). d-separation is the machinery behind the vault's two structural bias diagnoses: an open **backdoor path** (a d-connection through a common cause) is the signature of confounding, and **conditioning on a collider** (a d-connection created by conditioning) is the signature of selection bias.

## Definition (reading conditional independence off a DAG)

Fix a causal DAG and a set of variables that the analysis conditions on (in the textbook's notation, a **square box** is drawn around each conditioned variable; Hernán & Robins 2020, Ch 6, §6.3). A **path** between two variables is a route connecting them through a sequence of edges that visits no variable more than once; a path is **causal** when all its edges point in the same direction and **noncausal** otherwise (Ch 6, §6.2). On a given path, a variable is a **collider** when two arrowheads meet at it ($`\cdots \to V \leftarrow \cdots`$) and a **non-collider** otherwise — a chain ($`\cdots \to V \to \cdots`$) or a fork/common cause ($`\cdots \leftarrow V \to \cdots`$). Because "collider" is defined relative to a path, the same variable can be a collider on one path and a non-collider on another (see [collider](collider.md)).

The **d-separation rules** (Hernán & Robins 2020, Ch 6, Fine Point 6.1, per the textbook's attribution to Pearl 1995) decide whether each path is blocked:

1. If no variable is conditioned on, a path is blocked **if and only if** two arrowheads collide at some variable on it — i.e., an unconditioned collider blocks its path.
2. A path containing a **non-collider that has been conditioned on** is blocked.
3. A **collider that has been conditioned on** does *not* block a path — conditioning on it opens the path.
4. A collider that has a **descendant that has been conditioned on** does *not* block a path either (Figure 6.8: conditioning on a descendant $`C`$ of the collider $`L`$ opens the previously-blocked $`A \to L \leftarrow Y`$ path).

Equivalently, a path is **blocked** iff it contains a non-collider that has been conditioned on, **or** a collider that has not been conditioned on and has no conditioned-on descendant; otherwise the path is **open**. Two variables are **d-separated** given the conditioning set when all paths between them are blocked, and **d-connected** when at least one path is open (Ch 6, §6.3).

| Path between $`A`$ and $`Y`$ | Nothing conditioned on | Middle variable conditioned on | What an open path of this kind is |
|---|---|---|---|
| $`A \to M \to Y`$ (chain) | Open | Blocked | One variable causes the other |
| $`A \leftarrow L \to Y`$ (fork) | Open | Blocked | A shared common cause; the structural form of confounding |
| $`A \to L \leftarrow Y`$ (collider) | Blocked | Open, also when only a descendant of $`L`$ is conditioned on | Conditioning on a common effect or its descendant; the structural form of selection bias |

**How to read the table.** Compare the two middle columns: conditioning blocks the chain and the fork but opens the collider. Each row is a path with one middle variable; a longer path is blocked as soon as one variable on it blocks it, and $`A`$ and $`Y`$ are d-separated only when every path between them is blocked. The table is about the graph; that an open path shows up as an association rests on faithfulness as well (Hernán & Robins 2020, Ch 6, §6.2–§6.3 and §6.5, Fine Points 6.1 and 6.2).

## The three structural reasons two variables are associated

d-separation codifies the three structural ways association can flow between two variables on a causal DAG — the textbook states the marginal case as an *iff* and enumerates these as **the** structural sources of association (Hernán & Robins 2020, Ch 6, §6.2–§6.3). The textbook's guiding image is that "A heuristic that captures the causation-association correspondence in causal diagrams is the visualization of the paths between two variables as pipes or wires through which association flows." (Ch 6, §6.2, p. 78); association is **symmetric** and, once present, flows regardless of the arrows' direction.

1. **One causes the other** — a directed path $`A \to Y`$ (or $`A \to M \to Y`$) is open and transmits association.
2. **A shared common cause** — the fork $`A \leftarrow L \to Y`$ is open unless $`L`$ is conditioned on; this open **backdoor path** is the structural form of confounding.
3. **Conditioning on a common effect (or its descendant)** — the collider $`A \to L \leftarrow Y`$ is blocked while unconditioned, but conditioning on $`L`$ (or a descendant of $`L`$) opens it, inducing association between two otherwise-independent causes: "[T]wo causes of a given effect generally become associated once we stratify on the common effect." (Ch 6, §6.3, p. 81). This is the structural form of selection bias.

The collider is thus the pivot of the whole criterion: conditioning **blocks** a non-collider path but **opens** a collider path — the source of the asymmetry between confounding-adjustment (condition to close a backdoor path) and selection bias (conditioning creates the bias).

## From d-separation to statistical independence — and the faithfulness converse

d-separation is a statement about the **graph**; statistical independence is a statement about the **joint distribution**. Two assumptions bridge them, in opposite directions:

- **Causal Markov assumption ⇒ (d-separation ⇒ independence).** Under the causal Markov assumption (a variable is independent of its non-descendants given its parents), Pearl's (1988) theorem guarantees that d-separation implies the corresponding conditional independence (Ch 6, Fine Point 6.1, p. 82). This direction needs the Markov assumption *alone*.
- **Faithfulness ⇒ (independence ⇒ d-separation).** The converse — that an observed independence reflects a genuine d-separation, and hence that an *open* (d-connected) path will actually show up as non-zero association — is the separate **faithfulness** assumption (Ch 6, Fine Point 6.2). Faithfulness can fail through perfect cancellation of equal-and-opposite effects (the [Chapter 4](../sources/src-hernan-2020-what-if-ch4-effect-modification.md) men-women effect-modification example), through **matching** (Figure 6.9), or through deterministic relations between variables. The textbook treats perfect cancellation as rare, so in practice a lack of d-separation can almost always be equated with non-zero association (Ch 6, Fine Point 6.2), but the assumption is logically distinct and is what licenses inferring an association from an open path.

Keeping the two directions separate matters: when an *unconditioned collider* blocks the only path between two variables (as in $`A \to L \leftarrow Y`$), the resulting d-separation yields independence under the Markov assumption alone, whereas the association that a *conditioned-on collider* induces is a faithfulness-mediated consequence of the opened path.

## Application: the backdoor criterion and the SWIG reading

d-separation's principal identification use is the **backdoor criterion**: a set $`L`$ of measured non-descendants of $`A`$ that blocks all **backdoor paths** from $`A`$ to $`Y`$ delivers conditional exchangeability $`Y^a \perp\!\!\!\perp A \mid L`$ and, with positivity and consistency, identifies the effect (Hernán & Robins 2020, Ch 7, §7.2–§7.3; see [backdoor-path](backdoor-path.md)). The **Single-World Intervention Graph (SWIG)** makes the correspondence exact and graphical: on the SWIG, $`Y^a \perp\!\!\!\perp A \mid L`$ holds iff $`L`$ d-separates the counterfactual $`Y^a`$ from $`A`$ (Ch 7, §7.5, per the textbook's attribution to Richardson and Robins 2013) — a direct proof that the topological blocking criterion and the counterfactual-independence condition coincide (under faithfulness and an FFRCISTG model).

## Paradigm note

This page records `paradigm: Pearl` because d-separation — a rule for reading (in)dependence off a graph's topology — belongs to the graphical (causal-diagram / DAG) apparatus that Hernán & Robins repeatedly attribute to Pearl (1988, 1995, 2009) and Spirtes, Glymour and Scheines (2000) (Hernán & Robins 2020, Ch 6, Fine Point 6.1, §6.1 margin). The classification is a judgment rather than a first-party self-description, and the surrounding treatment is genuinely blended: the d-separation machinery is Pearl-school, while the underlying counterfactual model in *What If* is Robins-school (the FFRCISTG / NPSEM scaffolding of Technical Points 6.2–6.3), and the grounding chapter page itself carries `paradigm: hybrid`. Per the five-question mantra hard gate (CLAUDE.md § Workflow rules), because the paradigm tag is a judgment, `confidence_in_my_understanding` is capped at `low`.

## Connections

- [src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects](../sources/src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects.md) (defines) — the path/collider/non-collider vocabulary, the d-separation rules (Fine Point 6.1), the Pearl (1988) d-separation⇒independence theorem, the faithfulness converse (Fine Point 6.2), and the three structural reasons for association (§6.2–§6.3).
- [src-hernan-2020-what-if-ch7-confounding](../sources/src-hernan-2020-what-if-ch7-confounding.md) — the backdoor criterion as d-separation's identification application, and the SWIG reading ($`Y^a \perp\!\!\!\perp A \mid L`$ iff $`L`$ d-separates $`Y^a`$ from $`A`$).
- [collider](collider.md) — the structural element whose conditioning status flips a path between blocked and open; the pivot of rules 1, 3, and 4.
- [backdoor-path](backdoor-path.md) — an open backdoor path is precisely a d-connection between $`A`$ and $`Y`$ along a path with an arrowhead into $`A`$.
- [confounding](confounding.md) — diagnosed structurally as an open (d-connected) backdoor path through a common cause.
- [selection-bias](selection-bias.md) — diagnosed structurally as a collider path opened by conditioning (rules 3–4).
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (grounds) — the backdoor criterion (d-separation restricted to the backdoor paths) is the graphical form of conditional exchangeability $`Y^a \perp\!\!\!\perp A \mid L`$.

Forward-references in prose (target pages not yet authored; no wikilinks until they exist): a **faithfulness** concept page (the converse assumption this page relies on, a dangling target from the Chapter 7 source page, the only wiki page linking it as of 2026-09-24) and a **backdoor-criterion** concept page (the adjustment-set rule that applies d-separation to the backdoor paths, a distinct dangling target from Chapter 7).

## Common confusions

Per vault `CLAUDE.md` § Disambiguation Dictionary (Tier 1 Q4 mandatory cross-reference):

- **d-separation vs Statistical independence ([Disambiguation row 9](../../_meta/constitution/disambiguation-dictionary.md#row-9)).** d-separation is a purely **topological** property of the graph; statistical independence is a property of the **joint distribution**. They coincide only through two distinct assumptions running in opposite directions: d-separation ⇒ independence needs the **causal Markov assumption** (Pearl's 1988 theorem), whereas independence ⇒ d-separation (and the practical "open path ⇒ observed association") needs the separate **faithfulness** assumption (Ch 6, Fine Point 6.1–6.2). Conflating the two — e.g., reading an *open* path as a guarantee of observed association without invoking faithfulness — drops a required assumption.
- **Faithfulness (assumption) vs Faithfulness (explanation metric) ([Disambiguation row 37](../../_meta/constitution/disambiguation-dictionary.md#row-37)).** The faithfulness named just above is an **assumption about the world** — the converse direction of d-separation ⇒ independence, without which structure cannot be read off observed independencies. The identically-named **XAI metric**, as glossed by Disambiguation row 37 rather than by this page's `sources:`, asks how closely an explanation tracks the computation a model actually performed; it is a claim about an explanation's relation to a model, carries no causal content, and can be high for a model whose causal structure is wrong. The two share a name and nothing else.
- **Blocked vs open, and the collider's role reversal.** For a **non-collider**, conditioning *blocks* the path (rule 2); for a **collider**, conditioning *opens* it (rules 3–4). "Blocked" is therefore not synonymous with "conditioned on" — an unconditioned collider is already blocking, and conditioning on it is exactly what unblocks it. This reversal is why blanket adjustment ("control for everything") is unsafe.
- **d-separation vs the backdoor criterion.** d-separation is the general graphical independence criterion over *all* paths; the backdoor criterion is its restriction to the *backdoor* paths from $`A`$ to $`Y`$ (plus the no-descendant-of-$`A`$ condition), used specifically for confounding adjustment (Ch 7, §7.2–§7.3). The backdoor criterion is a special application of d-separation, not a different rule.

## Open Questions

Wiki questions and observations prompted by the grounding source pages; these do not establish what the cited chapters or wider literature leave unresolved:

- **Detecting faithfulness violations.** The matching example (Figure 6.9) is a *design*-induced violation and the effect-modification cancellation (Chapter 4) is an *in-data* one. What empirical tests or model-free diagnostics could detect an unfaithful distribution beyond known design mechanisms? This is a wiki question prompted by the grounding source pages, not a claim that such tests or diagnostics are absent from the cited chapters or wider literature.
- **d-separation is silent on magnitude.** The rules decide only *whether* a path is open, not *how much* association it transmits; a d-connected but weak path may induce negligible association, and several open paths may partly cancel (Ch 7, §7.2 on residual confounding not being "all or nothing"). Signing and sizing bias requires more than a standard DAG.
- **Reading d-separation from an unknown graph.** Applying the criterion presupposes the true causal DAG, but causal discovery is often impossible even under faithfulness because many diagrams imply the same independencies (Ch 6, Fine Point 6.3). How should this wiki apply d-separation when the graph is uncertain? This is a question for the wiki, not a claim that the cited chapters or wider literature leave it unanswered.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md § Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-07-02 — Page created (AI-authored under the user-authorized definitional-anchor batch; resolves the forward-referenced dangling target `[[wiki/concepts/d-separation]]`, referenced by What If ch7/ch8/ch9 and coupled with the [backdoor-path](backdoor-path.md) anchor authored alongside it). All claims grounded in the single `sources:` entry `hernan2020causalinferencewhat` via its **ai-verified** source pages (What If Ch 6 primary; Ch 7 for the backdoor / SWIG application); every verbatim quote copied from those pages' `## Quotes` blocks; source-page-vs-paper-object citations follow the non-source quote-provenance convention. `status: draft` pending fresh-spawn confirming CI-audit + cross-model verification before promotion.
- 2026-07-02 — Promoted `draft → audit-passed → ai-verified` via the non-source two-gate method. **Gate 1** (dual-blind cold-opus confirming audit, fidelity + coherence lenses, workflow `wf_f32796f8-637`): 0 Critical / 0 Major / 0 Minor — clean on both lenses. **Gate 2** (codex(gpt-5.5) source-truth-bundle cross-model gate, grounding = ai-verified What If Ch 6 + Ch 7): converged over 2 rounds; r1 fixed 3 precision items ("backdoor / d-separation criterion" scoped to the backdoor criterion; unsourced "directional separation" gloss dropped; "and only three" softened to the source's "the structural sources" + marginal *iff*); r2 residual 1 MISMATCH adjudicated benign (sibling-page `paradigm: hybrid` frontmatter cross-reference — true but frontmatter-stripped from the bundle). Audit triple + cross_model pair written; `index.md` + `log.md` synced; NOT queued in `cross-verify-queue.md` (grounding sources already ai-verified). Report: `_meta/audit-reports/2026-07-02-d-separation-backdoor-path-concept-gate.md`. Verification ladder: non-source two-gate.

</details>
