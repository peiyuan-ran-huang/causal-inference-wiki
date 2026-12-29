---
title: "Causality — Chapter 3: Causal diagrams and the identification of causal effects"
type: source
tags: [DAG, identification, confounding, intervention, do-calculus]
created: 2026-11-24
last_updated: 2026-12-29
status: draft
sources: [pearl2009causalitymodelsreasoning]
citation_key: pearl2009causalitymodelsreasoning
doi: 10.1017/CBO9780511803161.005
study_design: textbook-chapter
paradigm: Pearl
chapter: 3
book_pages: [65, 106]
drafted_by: codex(unreported)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1017/CBO9780511803161.005](https://doi.org/10.1017/CBO9780511803161.005)

# Causality — Chapter 3: Causal diagrams and the identification of causal effects

## TL;DR

A causal graph supplies assumptions about which mechanisms stay in place when treatment is set. Pearl uses those assumptions to express postintervention distributions in terms of observational probabilities. The chapter gives back-door and front-door adjustment criteria, then develops do-calculus for cases that require multiple steps or a different identification strategy.

## Background

- Judea Pearl, *Causality: Models, Reasoning, and Inference*, 2nd ed. (Cambridge University Press, 2009), Chapter 3, pp. 65–106. [Cambridge Core chapter](https://www.cambridge.org/core/books/abs/causality/causal-diagrams-and-the-identification-of-causal-effects/5353E736C46B19565AAEE8C871E6F3C1).
- Chapter 2 asks what graphical structure can be learned from data. Chapter 3 starts with a causal diagram and asks whether that diagram, together with the joint distribution of its observed variables, determines a causal quantity (pp. 65–66, 77).
- Figure 3.1 illustrates the question with soil fumigation and oat yields. Last year's eelworm population is unmeasured and influences treatment selection. The diagram specifies which measured variables can still recover the total effect of fumigation on yield (§3.1, pp. 66–68).

## Methods

- **Atomic interventions.** To set $`X=x`$, replace the structural equation for $`X`$ by that assignment and retain the other equations and the disturbance distribution. In the graph this deletes arrows into $`X`$. The hat in $`P(y\mid\hat x)`$ denotes the action $`do(X=x)`$ (Definition 3.2.1, p. 70).
- **Truncated factorization.** For the Markovian DAG factorization, omit the factors for variables set by the intervention and evaluate the remaining factors at the assigned values. The postintervention joint mass is zero on assignments incompatible with those settings. Marginalizing gives the desired outcome distribution (Eqs. 3.10, 3.14, pp. 72–74). Replacing a treatment mechanism with a new conditional assignment law also allows stochastic policies (Eqs. 3.15–3.18, pp. 74–76).
- **Do-calculus.** For disjoint sets $`X,Y,Z,W`$, write $`G_{\bar X}`$ for deletion of arrows into $`X`$ and $`G_{\underline Z}`$ for deletion of arrows out of $`Z`$. Each rule below requires $`Y`$ and $`Z`$ to be d-separated given $`X,W`$ in the specified graph (Theorem 3.4.1, Eqs. 3.31–3.33, pp. 85–86).

  | Rule | Transformation | Graph |
  |---|---|---|
  | 1. Observations | $`P(y\mid\hat x,z,w)=P(y\mid\hat x,w)`$ | $`G_{\bar X}`$ |
  | 2. Actions and observations | $`P(y\mid\hat x,\hat z,w)=P(y\mid\hat x,z,w)`$ | $`G_{\bar X,\underline Z}`$ |
  | 3. Actions | $`P(y\mid\hat x,\hat z,w)=P(y\mid\hat x,w)`$ | $`G_{\bar X,\overline{Z(W)}}`$, where $`Z(W)`$ contains the nodes in $`Z`$ that are nonancestors of $`W`$ in $`G_{\bar X}`$ |

## Identification

- **Agreement across models.** Within the chapter's class of models sharing a graph and inducing positive observed distributions, $`P(y\mid do(x))`$ is identified when models with the same observed joint distribution agree on that quantity (Definitions 3.2.3–3.2.4, pp. 77–78). When the treatment, outcome and all treatment parents are measured in a Markovian model, adjustment for those parents suffices (Theorems 3.2.2 and 3.2.5, pp. 73, 78).
- **Back-door adjustment.** For a single treatment, a sufficient set $`Z`$ contains only nondescendants of $`X`$ and blocks every path from $`X`$ to $`Y`$ that enters $`X`$ through an incoming arrow. The formula is $`P(y\mid do(x))=\sum_z P(y\mid x,z)P(z)`$ (Definition 3.3.1, Theorem 3.3.2, Eq. 3.19, pp. 79–80).
- **Front-door adjustment.** The set $`Z`$ intercepts every directed path from $`X`$ to $`Y`$, the back-door paths from $`X`$ to $`Z`$ are all blocked without conditioning, and $`X`$ blocks all back-door paths from $`Z`$ to $`Y`$. With $`P(x,z)>0`$, the identifying formula is $`P(y\mid do(x))=\sum_z P(z\mid x)\sum_{x'}P(y\mid x',z)P(x')`$ (Definition 3.3.3, Theorem 3.3.4, Eq. 3.29, pp. 82–83). The inner sum adjusts the effect of $`Z`$ on $`Y`$ for $`X`$, and the outer sum averages over the distribution of $`Z`$ under the intervention on $`X`$.
- **Surrogate experiments.** An intervention on $`Z`$ can supply further information if $`X`$ intercepts all directed paths from $`Z`$ to $`Y`$ and the effect of $`X`$ on $`Y`$ is identifiable in $`G_{\bar Z}`$. In Figure 3.9(e) this gives $`P(y\mid do(x))=P(y\mid x,do(z))`$, which can be recovered from a study that controls $`Z`$ (Eq. 3.45, p. 89).
- **Beyond adjustment.** A reduction to observed probabilities by do-calculus establishes identification (Corollary 3.4.2, p. 86). The second-edition postscript reports completeness for conditional interventional distributions of the form $`P(y\mid do(x),z)`$ in the semi-Markovian setting (p. 105). Theorem 3.6.1 supplies a sufficient test for a single treatment $`X`$: every child of $`X`$ must be unreachable from $`X`$ along a path made entirely of bidirected arcs. The postscript gives necessity as well for the joint target containing all variables other than $`X`$, and footnote 15 allows pruning nonancestors of the outcome before applying the test.

## Results

- **Fumigation and yield.** Under Figure 3.1, Equation 3.1 identifies $`P(y\mid do(x))`$ from the distribution of $`X,Z_1,Z_2,Z_3,Y`$ (pp. 67–68). Section 3.4.3 demonstrates symbolic reduction for Figure 3.5, recovering the front-door formula in Equation 3.42 (pp. 86–88).
- **Smoking example with hypothetical data.** Table 3.1 (p. 84) illustrates how the front-door result depends on the graph and the observed distribution. $`X=1`$ represents smoking, $`Z=1`$ high tar deposition and $`Y=1`$ lung cancer. Every entry below comes from the illustrative table.

  | $`X`$ | $`Z`$ | Group size (% of population) | Cancer cases (% within group) |
  |---|---|---:|---:|
  | 0 | 0 | 47.5 | 10 |
  | 1 | 0 | 2.5 | 90 |
  | 0 | 1 | 2.5 | 5 |
  | 1 | 1 | 47.5 | 85 |

  Equation 3.30 gives $`.4525`$ under $`do(X=1)`$ and $`.4975`$ under $`do(X=0)`$. These are probabilities in a deliberately constructed example supporting the genotype explanation. The identifying graph requires tar to mediate all effects of smoking on lung cancer and to satisfy the two front-door confounding conditions.
- **Identifying and nonidentifying graphs.** Figure 3.8(e) gives an identifiable total effect despite a back-door path that no observed nondescendant can block. In Figure 3.7(a), a directed edge and a confounding arc join the same pair, forming a bow, and the effect is nonidentifiable. Figure 3.7(c) shows a separate failure: identification of $`P(z_1\mid do(x))`$ and $`P(z_2\mid do(x))`$ leaves their joint distribution under the intervention undetermined (pp. 89–94).
- **Sequential interventions.** Under the stage-specific potential-outcome independence condition in Eq. 3.62, Robins's g-computation formula in Eq. 3.63 averages an outcome law over the covariate histories induced by a fixed treatment sequence. It gives standard adjustment in the single-treatment case and reduces to Eq. 3.18 in the dynamic process example (pp. 102–104). The chapter's §3.6.4 discusses the graphical assumptions behind this identification.
- **Structural interpretation of potential outcomes.** At a fixed background state $`u`$, $`Y(x,u)`$ is the solution for $`Y`$ in the modified model $`M_x`$. The chapter uses this representation to express consistency and to translate some graphical restrictions into counterfactual independencies (§3.6.3, pp. 98–102).

## Figures

> The figures of this book are not shown in this public edition, out of respect for the copyright of its authors and publisher. The captions are kept, and the figures can be seen in [the book itself](https://doi.org/10.1017/CBO9780511803161.005).

Printed page locators in the Cambridge Core PDF. The descriptions summarize the diagrams.

| Figure | Page | Content |
|---|---:|---|
| 3.1 | 67 | Fumigation, eelworm measurements, predators and crop yield |
| 3.2 | 71 | Intervention indicator in an augmented graph |
| 3.3 | 75 | Sequential controls, states and outcome |
| 3.4 | 80 | Which observed sets satisfy the back-door criterion |
| 3.5 | 81 | Front-door structure with a latent common cause of treatment and outcome |
| 3.6 | 87 | Graphs modified for a do-calculus derivation |
| 3.7 | 90 | Bow, instrumental-variable and bowless nonidentifying graphs |
| 3.8 | 92 | Identifying graphs |
| 3.9 | 94 | Nonidentifying graphs |

### Figure 3.1 (printed p. 67, PDF p. 3)
*Source: Pearl (2009), Causality, Ch. 3, printed p. 67.* (figure not shown)

### Figure 3.2 (printed p. 71, PDF p. 7)
*Source: Pearl (2009), Causality, Ch. 3, printed p. 71.* (figure not shown)

### Figure 3.3 (printed p. 75, PDF p. 11)
*Source: Pearl (2009), Causality, Ch. 3, printed p. 75.* (figure not shown)

### Figure 3.4 (printed p. 80, PDF p. 16)
*Source: Pearl (2009), Causality, Ch. 3, printed p. 80.* (figure not shown)

### Figure 3.5 (printed p. 81, PDF p. 17)
*Source: Pearl (2009), Causality, Ch. 3, printed p. 81.* (figure not shown)

### Figure 3.6 (printed p. 87, PDF p. 23)
*Source: Pearl (2009), Causality, Ch. 3, printed p. 87.* (figure not shown)

### Figure 3.7 (printed p. 90, PDF p. 26)
*Source: Pearl (2009), Causality, Ch. 3, printed p. 90.* (figure not shown)

### Figure 3.8 (printed p. 92, PDF p. 28)
*Source: Pearl (2009), Causality, Ch. 3, printed p. 92.* (figure not shown)

### Figure 3.9 (printed p. 94, PDF p. 30)
*Source: Pearl (2009), Causality, Ch. 3, printed p. 94.* (figure not shown)

## Limitations

- The inferences depend on the graph's causal assumptions. Some graphs imply testable independencies or inequalities. Many omitted causal edges still require substantive knowledge or external experiments (§3.6.1, pp. 94–95).
- Positivity supports the relevant conditional probabilities. Section 3.2.4 treats positive observed distributions and notes that special treatment is needed for nonpositive distributions. Section 3.6.1 separates the population identification formula from sampling uncertainty and the choice of an estimator (pp. 77–78, 95).
- The [author's July 2020 errata](https://bayes.cs.ucla.edu/BOOK-09/causality2-errata-updated-july2020.pdf) covers printed pp. 95, 103 and 105 (errata PDF pp. 7–9). The local chapter names inverse probability weighting on p. 95 and includes the added references after the completeness result on p. 105. On p. 103 it includes the Robins (1995) attribution marked as planned in green, and follows the red replacement paragraph on the one-way implication from the stated graph restriction to Eq. 3.62. That paragraph replaces the longer sequential back-door exposition visible on the errata base page.

## Connections

- [src-pearl-2009-causality-ch1-probabilities-graphs-causal-models](src-pearl-2009-causality-ch1-probabilities-graphs-causal-models.md) introduces the intervention semantics extended in Chapter 3.
- [src-pearl-2009-causality-ch2-inferred-causation](src-pearl-2009-causality-ch2-inferred-causation.md) treats learning graph structure from observed data and structural assumptions.
- [d-separation](../concepts/d-separation.md) gives the graphical test used on each modified graph in do-calculus. [backdoor-path](../concepts/backdoor-path.md) explains the paths considered in the back-door criterion.
- [positivity](../assumptions/positivity.md) expands on treatment support. [ipw-vs-g-formula-vs-g-estimation](../comparisons/ipw-vs-g-formula-vs-g-estimation.md) distinguishes estimators that can be compared with the identification formulas in §§3.2.3 and 3.6.4.

## Common confusions

- **Setting versus observing.** Setting $`X`$ replaces its assignment mechanism. Conditioning on $`X=x`$ selects observations produced under that mechanism. Rule 2 gives a graph-dependent condition under which those operations agree for a particular query.
- **Back-door versus front-door.** The back-door formula standardizes over eligible nondescendants of treatment. The front-door formula uses a measured mediator set and separate conditions for the treatment-to-mediator and mediator-to-outcome relations. A mediator's role alone leaves those conditions open.
- **Identification versus estimation.** Identification gives a unique functional of the population distribution under the model assumptions. Estimation recovers a value from finite data, with sampling uncertainty. Section 3.6.1 discusses this distinction separately from the choice to use parametric estimation.
- **Graph separation versus distributional independence.** D-separation in the graph specified by a do-calculus rule licenses an independence under the corresponding causal model. Each rule specifies which arrows to remove before applying the test.

## Quotes

> "the bulk of those assumptions must be substantiated from domain knowledge" (p. 95, §3.6.1).

## Open Questions

- For the two graphs in Figures 3.9(e) and 3.9(h), which measurements and interventions are sufficient to use the surrogate-experiment argument in §3.4.4?
- How does the sequential back-door criterion in Chapter 4 replace the stage-specific condition stated on p. 103 for the graphs the book considers?

## Personal Notes

<!--
## __ingest_review
- Q1 yes. Traced the graphical criteria, intervention semantics and results to their definitions, equations and figures.
- Q2 yes. Kept the chapter's worked examples and delimited the postscript's model class and query type.
- Q3 yes. Distinguished d-separation from distributional independence and identification from estimation.
- Q4 yes. Distinguished setting from observation and the roles of sets in the two adjustment formulas.
- Q5 yes. Checked Table 3.1, Eq. 3.30, all nine figure locators and the errata page mapping against the PDFs.
- Q6 yes. Preserved the support conditions, the Rule 3 nonancestor restriction and the scope of Theorem 3.6.1.
- Q7 yes. Kept conditional and interventional probabilities distinct and labeled the smoking example hypothetical.
- Q8 yes. No conflict with a canonical page surfaced in the indexed wiki.
-->
