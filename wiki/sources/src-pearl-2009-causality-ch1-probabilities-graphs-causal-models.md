---
title: "Causality — Chapter 1: Introduction to probabilities, graphs, and causal models"
type: source
tags: [textbook, DAG, probability, bayesian-networks, causal-models, counterfactuals]
created: 2026-11-24
last_updated: 2026-12-27
status: draft
sources: [pearl2009causalitymodelsreasoning]
citation_key: pearl2009causalitymodelsreasoning
study_design: textbook-chapter
doi: 10.1017/CBO9780511803161.003
paradigm: Pearl
drafted_by: codex(unreported)
chapter: 1
book_pages: [1, 40]
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1017/CBO9780511803161.003](https://doi.org/10.1017/CBO9780511803161.003)

# Causality — Chapter 1: Introduction to probabilities, graphs, and causal models

## TL;DR

Pearl introduces three tasks with increasing information requirements. A joint distribution supports prediction. A causal Bayesian network with autonomous mechanisms supports interventions through truncated factorization. A functional causal model can use factual evidence about the same unit to answer counterfactual queries (§§1.2–1.4).

## Background

Chapter 1 of Judea Pearl's *Causality: Models, Reasoning, and Inference* (2nd ed., 2009) starts from uncertainty and the exceptions that accompany ordinary causal statements. It develops a probability and graph language for the distinction between observing an event and producing it (§1.1.1, pp. 1–2, and §1.3.1, pp. 22–24).

**Source and errata.** The [Cambridge Core chapter](https://doi.org/10.1017/CBO9780511803161.003) spans book pp. 1–40, which coincide with pages 1–40 of the local chapter PDF. The [author's July 2020 errata](https://bayes.cs.ucla.edu/BOOK-09/causality2-errata-updated-july2020.pdf) reproduces book pp. 10, 11, 24, and 27 on PDF pp. 3–6. The Cambridge PDF uses the empty-set symbol in Definition 1.3.1 on p. 24, and its p. 27 includes the corrected explanation of why solution-preserving algebraic operations can change a structural equation's meaning.

## Methods

- **Probability and relevance (§1.1, pp. 1–12).** The chapter reviews Bayesian updating, combining predictive and diagnostic evidence, random variables and expectations, and conditional independence. Definition 1.1.2, Eq. (1.26), defines independence of $`X`$ and $`Y`$ given $`Z`$ by $`P(x\mid y,z)=P(x\mid z)`$ where $`P(y,z)>0`$. The graphoid discussion gives symmetry, decomposition, weak union, and contraction, and gives intersection under strict positivity (p. 11).
- **Graphical factorization (§1.2, pp. 12–21).** A DAG represents a distribution $`P`$ when $`P`$ factors into one conditional distribution per node given its parents, $`P(x_1,\ldots,x_n)=\prod_i P(x_i\mid pa_i)`$ (Definition 1.2.2 and Eq. (1.33), p. 16). Conditioning on an intermediate noncollider blocks a chain or fork. A collider blocks a path when both the collider and its descendants are outside the conditioning set. A set d-separates two disjoint node sets when it blocks every path between them (Definition 1.2.3, pp. 16–17). The chapter also describes how join trees and cut-set conditioning support probabilistic inference (§1.2.4).
- **Causal Bayesian networks (§1.3, pp. 21–26).** Definition 1.3.1 adds assumptions about what happens when mechanisms are changed. Setting a node to a value replaces that node's usual conditional distribution with a fixed assignment and removes its incoming arrows. The factors for the remaining nodes retain their form.
- **Functional causal models (§1.4, pp. 26–38).** Each equation $`x_i=f_i(pa_i,u_i)`$ describes an autonomous mechanism assigning the value of $`X_i`$ from its parents and omitted factors $`U_i`$ (Eq. (1.40), p. 27). The price–demand system illustrates simultaneous equations with feedback (Fig. 1.5, pp. 27–28). For a counterfactual with evidence $`e`$, first update $`P(u)`$ to $`P(u\mid e)`$ (abduction). Then replace the equations for the intervened variables by the stipulated assignments (action) and compute the outcome distribution in the modified model with the updated distribution of $`U`$ (prediction). This calculation uses a model that yields a unique outcome for each relevant $`u`$ (§1.4.4, pp. 36–37).

## Identification

- **Graph-to-distribution implication.** Theorem 1.2.4 (p. 18) says that d-separation implies conditional independence in every distribution compatible with the DAG. An open path leaves dependence possible: at least one compatible distribution exhibits it. Theorem 1.4.1 (p. 30) connects an acyclic functional model with jointly independent disturbances to the parental Markov condition for its induced distribution.
- **Interventional distribution.** Definition 1.3.1 (pp. 23–24) requires each intervention distribution to be Markov relative to $`G`$, the intervened variables to take the assigned values, and the parent-conditioned mechanisms of nonintervened variables to remain invariant for parent configurations consistent with the assignment. For a complete assignment $`v`$ consistent with setting $`X`$ to $`x`$, Eq. (1.37) then gives

```math
P_x(v)=\prod_{\{i:\,V_i\notin X\}} P(v_i\mid pa_i).
```

The formula uses the causal network and its conditional probability factors. Chapter 3 takes up the identification of effects from observed quantities.
- **Counterfactual probability.** A specified functional model provides the shared disturbances needed to connect factual evidence to the counterfactual outcome. The two models in §1.4.4 show that population intervention distributions can agree even when a counterfactual probability conditional on the observed exposure and outcome differs (pp. 35–37).

## Results

- **Observational equivalence.** Two DAGs represent the same set of compatible distributions exactly when their skeletons and sets of v-structures agree (Theorem 1.2.8, p. 19).
- **Seeing and doing.** In the sprinkler example, observing that the sprinkler is on can inform beliefs about the season and rain. Turning it on by intervention removes the season-to-sprinkler arrow and keeps the distribution of season and the rain mechanism intact (Figs. 1.2 and 1.4, Eqs. (1.34) and (1.36), pp. 15–16 and 23).
- **Same trial distribution, different counterfactual.** With binary treatment $`X`$ and death indicator $`Y`$, both example models give $`P(y,x)=0.25`$ for every pair and $`P(y\mid x)=1/2`$ for both treatment assignments. For a person who died while treated, the probability of recovery under no treatment is **0** in Model 1 and **1** in Model 2 (Eqs. (1.46)–(1.48), Figs. 1.6–1.7, pp. 33–37). Model 1 gives each person the same outcome under either assignment. In Model 2, treatment harms one latent subgroup and benefits the other, with the effects cancelling in the population comparison.

## Figures

> The figures of this book are not shown in this public edition, out of respect for the copyright of its authors and publisher. The captions are kept, and the figures can be seen in [the book itself](https://doi.org/10.1017/CBO9780511803161.003).

The publisher PDF contains Figs. 1.1–1.7 on printed pp. 13, 15, 18, 23, 28, 35, and 36, respectively. Figs. 1.2 and 1.4 show the sprinkler network before and after intervention. Figs. 1.6 and 1.7 show the two counterfactual models and their contingency tables.

### Figure 1.1 (printed p. 13, PDF p. 13)
*Source: Pearl (2009), Causality, Ch. 1, printed p. 13.* (figure not shown)

### Figure 1.2 (printed p. 15, PDF p. 15)
*Source: Pearl (2009), Causality, Ch. 1, printed p. 15.* (figure not shown)

### Figure 1.3 (printed p. 18, PDF p. 18)
*Source: Pearl (2009), Causality, Ch. 1, printed p. 18.* (figure not shown)

### Figure 1.4 (printed p. 23, PDF p. 23)
*Source: Pearl (2009), Causality, Ch. 1, printed p. 23.* (figure not shown)

### Figure 1.5 (printed p. 28, PDF p. 28)
*Source: Pearl (2009), Causality, Ch. 1, printed p. 28.* (figure not shown)

### Figure 1.6 (printed p. 35, PDF p. 35)
*Source: Pearl (2009), Causality, Ch. 1, printed p. 35.* (figure not shown)

### Figure 1.7 (printed p. 36, PDF p. 36)
*Source: Pearl (2009), Causality, Ch. 1, printed p. 36.* (figure not shown)

## Limitations

- The opening scope is chiefly finite sets of discrete variables. The chapter outlines extensions to continuous variables without treating them in full generality (§1.1.2, p. 2).
- The intervention calculation relies on autonomy of the mechanisms left in place. The price-control example explains why a change in consumer behavior under the policy would require explicit modeling (§1.4.1, p. 28).
- The chapter distinguishes computing a counterfactual in a specified functional model from recovering that counterfactual from data. For more limited information about the functions and disturbances, it points to bounds and additional identifying conditions in Chapters 8–9 (§1.4.4, p. 38).

## Connections

- [d-separation](../concepts/d-separation.md) and [dag](../concepts/dag.md) cover the graphical concepts used in §1.2.
- [collider-bias](../pitfalls/collider-bias.md) connects to the rain–sprinkler example in which observing a common effect or its descendant can induce dependence (§1.2.3, p. 17).
- [intervention-effect](../concepts/intervention-effect.md) connects to the distinction between observing and setting $`X`$ (§1.3.1, p. 23).

## Common confusions

- **D-separation and conditional independence.** D-separation is a property of paths in a graph. Conditional independence is a property of a distribution. Markov compatibility supplies the implication from the former to the latter. Inferring graph separation from an independence in a particular distribution needs a further assumption, called faithfulness in the vault's [disambiguation dictionary](../../_meta/constitution/disambiguation-dictionary.md) (§1.2.3, pp. 17–19).
- **Conditioning, intervention, and counterfactuals.** Conditioning reweights events in a fixed joint distribution. An intervention changes the equation or factor generating the assigned variable. A counterfactual given factual evidence uses that evidence to update the disturbances before evaluating the modified model (§§1.3.1 and 1.4.4).
- **Statistical and causal parameters.** Pearl distinguishes quantities defined by the observed joint distribution, such as $`E(Y\mid x)`$, from quantities that call for a causal model, such as the expected value of $`Y`$ when $`X`$ is set to zero (§1.5, pp. 38–40).

## Quotes

> "Prediction is the simplest of the three, requiring only a specification of a joint distribution function." (p. 38)

## Open Questions

- Which features of the causal graph suffice to identify an intervention distribution from observed variables? See Chapter 3.
- When only some properties of the functional mechanisms are known, which probabilities of causation can be identified or bounded? See Chapters 8–9.

## Personal Notes

<!--
## __ingest_review
- Q1 yes. Chapter locators ground each substantive claim. Version notes are grounded in the publisher PDF and the author's errata.
- Q2 yes. Terminology follows the chapter. The vault's faithfulness distinction is attributed to the dictionary.
- Q3 yes. Checked the terms for d-separation, conditional independence, interventions, and counterfactuals.
- Q4 yes. The draft distinguishes graph separation from distributional independence and observation from intervention.
- Q5 yes. Checked printed pp. 33–37 for 0.25, 1/2, and the counterfactual probabilities 0 and 1.
- Q6 yes. Preserved strict positivity for intersection, Markov compatibility for d-separation, and the assignment-consistent domain of Eq. (1.37).
- Q7 yes. Population effects and the factual-evidence counterfactual retain their different targets.
- Q8 yes. The canonical-status scan returned no pages. The relevant cross-verified links are consistent with the chapter summary.
-->
