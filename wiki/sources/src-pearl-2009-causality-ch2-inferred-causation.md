---
title: "Causality — Chapter 2: A theory of inferred causation"
type: source
tags: [textbook, DAG, causal-discovery, faithfulness, Markov-equivalence, latent-variables]
created: 2026-11-24
last_updated: 2026-12-27
status: draft
sources: [pearl2009causalitymodelsreasoning]
citation_key: pearl2009causalitymodelsreasoning
study_design: textbook-chapter
doi: "10.1017/CBO9780511803161.004"
paradigm: Pearl
drafted_by: codex(unreported)
chapter: 2
book_pages: [41, 64]
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1017/CBO9780511803161.004](https://doi.org/10.1017/CBO9780511803161.004)

# Causality — Chapter 2: A theory of inferred causation

## TL;DR

Pearl asks which features of a causal graph can be recovered from the conditional independencies of an observational distribution. With an acyclic model, full observability and faithfulness, Inductive Causation (IC) recovers a pattern representing the DAG's Markov equivalence class. With latent variables allowed, IC* recovers some causal information under the chapter's stability assumption. Its marked arrows assert directed paths. Other edge types encode weaker or unresolved relationships (§§2.4–2.6, pp. 48–54).

## Background

- **Source.** Judea Pearl, *Causality: Models, Reasoning, and Inference*, 2nd ed., Cambridge University Press, 2009, Chapter 2, printed pp. 41–64. The Cambridge Core PDF begins at printed p. 41. The author’s July 2020 errata supplied with the book has no correction page for pp. 41–64.
- **Setting.** The discovery problem supplies the joint probability distribution over a subset of variables in an unknown acyclic causal system. Its basic inputs are population independence statements. The chapter introduces the Verma–Pearl approach and describes related developments from the Carnegie Mellon and Bayesian approaches in the preface (pp. 41–42) and §2.9.1 (pp. 63–64).
- **Model.** The full graph represents functional mechanisms, one per variable, with mutually independent disturbances. A shared unobserved cause can be represented by a latent node in the full graph even when the observed variables alone fail to satisfy the Markov property of an observed-only DAG (§2.2, pp. 43–45, and §2.6, pp. 51–52).

## Methods

- **IC with all variables observed.** Join two variables exactly when no subset of the remaining variables separates them in the probability distribution. For nonadjacent endpoints with a common neighbor, orient both edges into the neighbor if it is absent from their separating set. Complete the partial orientation wherever the alternative would introduce a new unshielded collider (the chapter's “y-structure”) or a directed cycle. Remaining undirected edges express orientation ambiguity (§2.5, pp. 49–51).
- **IC\* with latent variables.** Start with the same skeleton and initial arrowheads. Then propagate arrowheads and mark edges using the two rules in §2.6. The rules act on edge endpoints, allowing bidirected edges. Pearl uses a projection with parentless latent variables, each with exactly two nonadjacent observed children, to represent the relevant independence information (§2.6, pp. 51–54, Definition 2.6.1 and Theorem 2.6.2).
- **Local criteria.** The chapter uses a third variable as a possible source of information about direction. In the criterion for genuine influence, a potential cause of X is associated with Y in a context, and adding X to the context removes that association, subject to the other conditions of Definition 2.7.2. The chapter describes this observational role as a virtual control and separately gives criteria that use known temporal precedence (§2.7, pp. 54–57).

## Identification

- **Minimality.** Preference is based on the sets of observable distributions that candidate structures can generate. A candidate loses minimality if a candidate in the considered class is strictly more restrictive and fits the observed distribution. Inferred influence from C to E means that every minimal latent structure consistent with the distribution contains a directed path from C to E (§2.3, pp. 45–48, Definitions 2.3.3–2.3.6).
- **Stability (faithfulness).** The full model's DAG implies independencies under causal Markov. Stability requires that the distribution's independencies also be implied by the graph. In the chapter's formulation, an independence that disappears under changes to the model parameters with the graph fixed is an extraneous independence. Equation (2.2) illustrates dependence along two paths that cancels at a special parameter setting (§2.4, pp. 48–49).
- **DAG equivalence.** With all variables observed and the distribution faithful to the underlying DAG, the skeleton and unshielded colliders characterize the Markov equivalence class. IC's directed edges agree across the class. An undirected edge admits both orientations across class members (§2.5, pp. 49–51).
- **IC\* edge meanings.** A marked arrow implies a directed path from its tail to its head. An unmarked arrow allows either such a path or a latent common cause. A bidirected edge indicates a latent common cause. An undirected edge leaves the direction or the latent-common-cause explanation open. Pearl's guarantee for a marked arrow requires stability relative to the underlying causal model (§2.6, p. 52, and §2.9, p. 60).

## Results

- **Minimality example.** Cold and hay fever are marginally independent. Conditionally on sneezing, wiping one's nose is independent of the pair. With no additional independencies beyond those implied by these statements, Pearl uses the models in Figure 2.1 to argue for a directed influence from sneezing to wiping. Some alternatives fit only by admitting a broader set of distributions, and one alternative imposes a marginal independence absent from the example (§2.3, pp. 47–48).
- **Sprinkler example.** IC* adds arrowheads into d from b and c, then uses rule R1 to mark the arrow from d to e. The direction of a's adjacent edges and whether the incoming arrows into d represent a causal path or a latent common cause remain ambiguous. Figure 2.4 illustrates alternative latent structures that share the observed independence information (§2.6, pp. 53–54).
- **Statistical time.** A distribution's statistical times are the variable orderings compatible with at least one minimal consistent causal structure. Pearl contrasts the ambiguity of a scalar Markov chain with the direction recovered in his coupled-chain example. Agreement of physical time with a statistical time in most natural phenomena is a conjecture, and the example's direction can change under a change of coordinates (§2.8, pp. 57–59, Definition 2.8.1 and Conjecture 2.8.2).

## Figures

> The figures of this book are not shown in this public edition, out of respect for the copyright of its authors and publisher. The captions are kept, and the figures can be seen in [the book itself](https://doi.org/10.1017/CBO9780511803161.004).

| Figure | Printed page | Role |
|---|---:|---|
| 2.1 | 47 | Candidate structures for the sneezing example illustrate minimality and consistency. |
| 2.2 | 53 | Shows how IC* rule R2 uses an existing path of marked links to add an arrowhead to an adjacent edge. |
| 2.3 | 53 | Traces the sprinkler graph from its underlying structure through IC*'s intermediate graphs to the marked pattern. |
| 2.4 | 54 | Gives latent alternatives to the sprinkler structure. |
| 2.5 | 56 | Illustrates the role of temporal information in inferring influence and spurious association. |
| 2.6 | 62 | Pairs an interactive fork with a latent structure that can emulate it. |

### Figure 2.1 (printed p. 47, PDF p. 7)
*Source: Pearl (2009), Causality, Ch. 2, printed p. 47.* (figure not shown)

### Figure 2.2 (printed p. 53, PDF p. 13)
*Source: Pearl (2009), Causality, Ch. 2, printed p. 53.* (figure not shown)

### Figure 2.3 (printed p. 53, PDF p. 13)
*Source: Pearl (2009), Causality, Ch. 2, printed p. 53.* (figure not shown)

### Figure 2.4 (printed p. 54, PDF p. 14)
*Source: Pearl (2009), Causality, Ch. 2, printed p. 54.* (figure not shown)

### Figure 2.5 (printed p. 56, PDF p. 16)
*Source: Pearl (2009), Causality, Ch. 2, printed p. 56.* (figure not shown)

### Figure 2.6 (printed p. 62, PDF p. 22)
*Source: Pearl (2009), Causality, Ch. 2, printed p. 62.* (figure not shown)

## Limitations

- The discovery task assumes access to the population distribution. Sampling variation and near-cancellation complicate the classification of independencies in finite data. The stability discussion distinguishes genuine mechanism constraints from equalities that disappear when mechanisms vary (§2.2, p. 45 n. 2, and §2.9.1, pp. 62–63).
- The model class uses acyclic mechanisms and assumes that the observed variables are present in the underlying model. The chapter flags feedback induced by aggregating variables as outside its setup. With latent variables, matching observed conditional independencies can leave other distributional constraints unresolved (§2.2, p. 45 n. 2, §2.6, p. 51, and the second-edition postscript, p. 64).
- Even exact observation of the distribution can leave many compatible causal structures. Determining the interventional response requires a separate argument about what the candidate structures imply for the intervention (§2.9, pp. 60–61).

## Connections

- [src-pearl-2009-causality-ch1-probabilities-graphs-causal-models](src-pearl-2009-causality-ch1-probabilities-graphs-causal-models.md) develops the d-separation and DAG equivalence results on which IC relies.
- [dag](../concepts/dag.md) and [d-separation](../concepts/d-separation.md) explain the graph-to-distribution implication used here. Faithfulness supplies the reverse implication.
- [collider](../concepts/collider.md) explains the configuration that gives IC its initial arrowheads when the endpoints are nonadjacent and their common neighbor is absent from the separating set.

## Common confusions

- **Consistency and minimality.** Consistency asks whether a structure can reproduce the target distribution. Minimality asks whether a strictly more restrictive consistent structure is available in the comparison class. The comparison in Definition 2.3.3 uses sets of observable distributions and can require more than counting edges or parameters (§2.3, pp. 45–47).
- **Minimality and faithfulness.** Minimality compares candidate structures. Faithfulness asks whether the observed independencies follow from the topology of the underlying structure. Cancellation can create an extra independence while the graph continues to satisfy the Markov condition (§2.4, pp. 48–49).
- **Ancestry and direct effect.** An IC* marked edge can represent a path with intervening variables in the underlying graph. The mark gives causal direction without giving the path length or estimating the size of the causal effect (§2.6, p. 52).

## Quotes

When the parameters vary with the graph fixed, the stability condition says that “no independence in P can be destroyed” (p. 48, §2.4).

## Open Questions

- For later comparison with Chapter 3, when is an interventional query invariant across members of an observational Markov equivalence class?
- Which latent structures in the sprinkler example remain equivalent if the observed distribution is also checked for the non-independence constraints discussed in the second-edition postscript?

## Personal Notes

<!--
## __ingest_review
- Q1 yes. Grounded IC and IC* in §§2.5–2.6, with the local and statistical-time qualifications in §§2.7–2.8.
- Q2 yes. The examples each illustrate a distinct issue in the discovery argument.
- Q3 yes. Used the chapter's distinction between causal Markov, stability, minimality and consistency.
- Q4 yes. Disambiguated structure comparison, faithfulness and what an IC* mark represents.
- Q5 yes. Checked print pagination, chapter number, definition numbers, DOI and all six figure locators against the Cambridge PDF.
- Q6 yes. Scoped the guarantees to the chapter's model class and population distribution and labeled statistical time agreement as a conjecture.
- Q7 yes. Distinguished the implications of independence patterns from the implications of a causal mechanism.
- Q8 yes. No conflict found with the linked Chapter 1, DAG, d-separation or collider explanations. No canonical-status page was found in the wiki.
-->
