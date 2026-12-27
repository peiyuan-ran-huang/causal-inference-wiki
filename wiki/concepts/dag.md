---
title: "Directed acyclic graph (DAG)"
type: concept
tags: [DAG, causal-diagrams, causal-markov-assumption, d-separation]
created: 2026-09-21
last_updated: 2026-09-28
status: cross-verified
sources: [hernan2020causalinferencewhat]
audit_scope: facts-only
audited_on: 2026-09-27
audited_by: CI-wiki-audit-v0.14
cross_model_verified_by: codex(gpt-6-sol)
cross_model_verified_on: 2026-09-28
drafted_by: Codex
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-09-28 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. This page records Codex as its drafting tool; Codex normally runs an OpenAI model, so the check by a different model family is the Claude audit. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

# Directed acyclic graph (DAG)

## TL;DR

A directed acyclic graph (DAG) contains nodes and directed edges, with no directed cycles. Giving those arrows a causal interpretation requires additional assumptions. In the causal DAGs described by Hernán and Robins, arrows represent direct causal effects relative to the variables included in the graph; under the causal Markov assumption, d-separation implies statistical independence. A graph does not encode whether an effect is harmful or protective. ([src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects](../sources/src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects.md), Hernán & Robins 2020 source page, §Methods and §Limitations.)

## Graph structure and causal interpretation

The chapter represents variables as nodes and direct causal effects as arrows. A direct effect here is one not mediated through another variable on the graph. An arrow means there is a direct causal effect for at least one individual; a missing arrow asserts no direct effect for any individual, relative to the other variables on the graph. Thus, an omitted arrow is part of the causal assumptions. ([src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects](../sources/src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects.md), Hernán & Robins 2020 source page, §Methods, discussion of §6.1.)

The chapter's definition of a causal DAG additionally requires that all common causes of any pair of variables on the graph, including unmeasured common causes, are included, and that each variable is a cause of its descendants. These are the chapter's causal interpretation conditions, beyond the requirement that the graph has no directed cycles. ([src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects](../sources/src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects.md), Hernán & Robins 2020 source page, §Methods, account of Technical Point 6.1.)

## What the graph implies under assumptions

The causal Markov assumption states that a variable is independent of its non-descendants conditional on its parents. Under this assumption, if two disjoint sets of variables are d-separated given a third disjoint set, they are statistically independent given that set. The converse requires the separate faithfulness assumption. The detailed path-blocking rules are collected in [d-separation](d-separation.md). ([src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects](../sources/src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects.md), Hernán & Robins 2020 source page, §Methods, accounts of Technical Point 6.1 and Fine Point 6.1.)

A path connects variables through edges without visiting a variable more than once; it need not follow every arrow's direction. A causal path has all arrows pointing in the same direction, whereas a noncausal path does not. A [collider](collider.md) is defined on a path by two arrowheads meeting at that variable. These distinctions matter when reading conditional-independence implications from a graph. ([src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects](../sources/src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects.md), Hernán & Robins 2020 source page, §Methods, discussions of §6.2 and §6.3.)

## Limits of the representation

- A standard causal DAG does not distinguish harmful from protective effects, or specify how multiple parents interact. (Hernán & Robins 2020 source page, §Methods, discussion of §6.1.)
- The same graph can be compatible with different qualitative patterns of effect modification. (Hernán & Robins 2020 source page, §Limitations, discussion of §6.6.)
- Graphs do not generally encode positivity violations; the chapter represents a special deterministic case with a bold arrow. (Hernán & Robins 2020 source page, §Limitations, discussion of §6.4.)
- Treatment nodes require sufficiently well-defined interventions. Drawing a treatment node does not dispense with this condition. (Hernán & Robins 2020 source page, §Identification and §Limitations, discussion of §6.4.)

All four points are grounded in [src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects](../sources/src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects.md).

## Common confusions

- **d-separation vs statistical independence** (Disambiguation Dictionary row 9): the former is a property of the graph, the latter of a distribution. Causal Markov supplies the implication from d-separation to independence; faithfulness supplies the converse. See [d-separation](d-separation.md) and [disambiguation-dictionary](../../_meta/constitution/disambiguation-dictionary.md). (Hernán & Robins 2020 source page, [src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects](../sources/src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects.md), §Common confusions.)
- **An arrow's direction vs an effect's sign**: the arrow represents the direction of a direct causal effect, not whether the effect is harmful or protective. (Hernán & Robins 2020 source page, [src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects](../sources/src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects.md), §Methods and §Limitations.)

## Connections

- [src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects](../sources/src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects.md) — the source page supporting this concept page.
- [d-separation](d-separation.md) — the graphical separation criterion discussed above.
- [collider](collider.md) — the path-specific role introduced above.

## Open Questions

- Which variables and missing arrows would be defensible for the user's particular causal question? This page specifies no application-specific DAG.
