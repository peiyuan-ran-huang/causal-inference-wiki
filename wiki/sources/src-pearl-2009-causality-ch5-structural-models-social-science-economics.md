---
title: "Causality — Chapter 5: Causality and structural models in social science and economics"
type: source
tags: [causal-inference, SEM, DAG, identification, IV, exogeneity]
created: 2026-11-24
last_updated: 2026-12-27
status: draft
sources: [pearl2009causalitymodelsreasoning]
citation_key: pearl2009causalitymodelsreasoning
study_design: textbook-chapter
paradigm: Pearl
drafted_by: codex(unreported)
doi: 10.1017/CBO9780511803161.007
chapter: 5
book_pages: [133, 172]
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1017/CBO9780511803161.007](https://doi.org/10.1017/CBO9780511803161.007)

# Causality — Chapter 5: Causality and structural models in social science and economics

## TL;DR

Pearl gives structural equations an operational meaning through interventions that replace selected mechanisms. Graphs expose the covariance restrictions available for observational testing and the assumptions under which regressions or combinations of regressions identify a particular causal effect. Models with the same observational covariance structure can predict different effects of intervention.

## Background

Judea Pearl, *Causality: Models, Reasoning, and Inference*, second edition (2009), Chapter 5, pp. 133–172. Cambridge Core dates the online publication to 5 March 2013. Page references below use the printed book pagination. [Cambridge Core chapter record](https://www.cambridge.org/core/books/abs/causality/causality-and-structural-models-in-social-science-and-economics/6D6037917855D82C7134570F985353FB)

The chapter connects model testing, parameter identification and policy interpretation. Pearl traces the causal reading of path analysis and structural equation modeling (SEM) to Wright and Haavelmo. He uses covariate selection in Simpson's reversal to show why a change in the regression coefficient can be interpreted only relative to a causal graph and a target effect (§5.1, pp. 134–140).

## Methods

- **Structural equations and their graph.** Each equation $`X_i=f_i(pa_i,\varepsilon_i)`$ specifies how the immediate causes and omitted factors determine $`X_i`$. The chapter calls acyclic models with mutually independent errors *Markovian* and acyclic models with dependent errors *semi-Markovian*. Directed edges record direct causal inputs and bidirected edges represent error dependence. In the linear setting, an omitted directed edge encodes absence of a direct effect with the outcome's parents fixed by intervention, and an omitted bidirected edge encodes an error covariance restriction (§5.2.1, pp. 140–142 and §5.4.1, pp. 160–163).
- **Testing observational implications.** In Markovian models, graphical d-separation implies conditional independence. In linear models the graphical test yields zero partial correlations, including for models with cycles or bidirected arcs under Theorem 5.2.3. For a linear Markovian DAG, the parent-screening construction supplies one zero partial correlation per nonadjacent pair. Theorem 5.2.5 allows smaller separating sets that satisfy its ordering condition. Pearl advocates testing these restrictions locally, which can isolate a mismatch without first identifying or fitting every structural coefficient (pp. 141–145).
- **Interpreting a structural coefficient.** Definition 5.4.1 gives $`Y=\beta X+\varepsilon`$ the meaning that, under ideal control of $`X=x`$ and any other variables apart from $`X`$ and $`Y`$, the outcome is $`\beta x+\varepsilon`$, with the same disturbance for the unit across settings. In the centered linear example, $`\beta=\partial E[Y\mid do(x)]/\partial x`$ and $`\varepsilon=y-E[Y\mid do(x)]`$. A model intervention replaces the equation for the controlled variable and solves the modified system (§5.3.3 and §5.4.1, pp. 157–163).
- **Defining total and direct effects.** Definition 5.4.2 uses $`P(y\mid do(x))`$ with the other variables free to respond. Definition 5.4.3 uses $`P(y\mid do(x),do(s_{XY}))`$ with all other observed variables held at $`s_{XY}`$. Figure 5.10 illustrates why regressing on the intermediates need not reproduce this controlled direct effect. Section 5.4.2 uses nested counterfactuals for the individual-level intervention on mediators underlying natural indirect effects and points back to §4.5 for the formal definitions (pp. 163–165).

## Identification

- **Single-door criterion for a direct linear coefficient (Theorem 5.3.1).** To identify the coefficient of $`X\to Y`$ by regression, remove that arrow. Choose a measured set $`Z`$ with no descendant of $`Y`$ that d-separates $`X`$ and $`Y`$ in the resulting graph. The coefficient equals $`r_{YX\cdot Z}`$, the coefficient of $`X`$ in the regression of $`Y`$ on $`X`$ and $`Z`$. The chapter gives a generic converse for this regression representation, with exceptions on parameter sets of measure zero (pp. 149–151).
- **Back-door criterion for a total effect (Theorem 5.3.2).** Delete the outgoing arrows from $`X`$. An adjustment set $`Z`$ that contains no descendant of $`X`$ and d-separates $`X`$ from $`Y`$ in that subgraph identifies the total effect. In a linear model the effect per unit change equals $`r_{YX\cdot Z}`$. The graphical conditions also apply beyond linear models, where the identified intervention distribution is recovered by the adjustment formula in Chapter 3 (pp. 151–152).
- **Combining identified effects.** Figure 5.9 yields $`\alpha=r_{YZ}/r_{XZ}`$ with a nonzero denominator, using the effects of the instrument $`Z`$ on $`Y`$ and $`X`$. Figure 5.11 shows that two identified path sums can identify $`\beta`$ and $`\delta`$ jointly when $`\alpha\gamma'-\alpha'\gamma\ne0`$. Solving one unknown at a time is therefore incomplete (§5.3.1, pp. 152–154). The second-edition postscript describes identification in semi-Markovian linear models without bow arcs and extensions of instrumental-variable patterns (§5.6.2, pp. 171–172).
- **Nonparametric identification.** Figure 5.12 has observed $`X\to Z\to Y`$ and a latent common cause $`U`$ of $`X`$ and $`Y`$. The chapter uses this example to distinguish identifying a policy query from identifying the individual functions. The intervention distribution can be identified from the graph and observed distribution by the method in §3.3.2 while multiple sets of functions can generate the same data (§5.3.2–5.3.3, pp. 154–159).
- **Exogeneity is relative to the target and model class.** In Definition 5.4.4, $`X`$ is exogenous relative to $`(Y,\lambda,T)`$ when agreement on $`P(y\mid x)`$ across models in $`T`$ implies agreement on the target features $`\lambda`$ of $`P(y\mid do(x))`$. If $`\lambda`$ specifies the whole intervention distribution and $`T`$ permits a matching model with $`P(y\mid do(x))=P(y\mid x)`$ for each conditional, the definition reduces to that equality. Definition 5.4.5 extends $`\lambda`$ to other features, including statistical parameters recoverable from the conditional alone. The comparison to invariance under changes to the process for $`X`$ is qualified to local changes to the functions with their parent sets fixed (pp. 165–170).

## Results

- **Covariance equivalence (Theorem 5.2.6, p. 145).** Two Markovian linear-normal models are covariance equivalent exactly when they imply the same zero partial correlations, or equivalently, have the same skeleton and the same unshielded colliders. In semi-Markovian models, matching zero partial correlations can leave different covariance inequality constraints (§5.2.3, pp. 145–148).
- **Testability and identification can diverge.** Figure 5.2 implies $`\rho_{XZ\cdot Y}=0`$ even with a free covariance between $`\varepsilon_1`$ and $`\varepsilon_2`$, which leaves the structural coefficient $`\alpha`$ unidentified (p. 144). Figure 5.5 illustrates the other direction. Given its saturated graph, the printed standardized coefficients are $`.65`$ for affect and $`.23`$ for cognition on behavior. The bidirected affect–cognition arc is labeled $`.83`$. Pearl reports at least 27 semi-Markovian equivalent models for this example (p. 149).
- **Direct and total effects can differ in identifiability.** In Figure 5.8, conditioning on $`Z_1`$ closes the mediated path and opens the path through $`Z_1\leftrightarrow Y`$. Without that conditioning, the mediated path remains open. The single-door regression approach fails for $`\alpha`$, while adjustment for $`Z_2`$ gives $`\alpha+\beta\gamma=r_{YX\cdot Z_2}`$ (pp. 151–152).
- **Equal covariance fit can coexist with different policy predictions.** In the paired linear example, the author matches the observational covariances for $`M`$ and $`M'`$ under the parameter mapping described on p. 157. With $`X`$ set to $`x`$, $`M`$ predicts $`E[Y\mid do(x)]=\beta\alpha x`$ and $`M'`$ predicts $`(\beta'\alpha'+\delta)x`$ (Eqs. 5.15–5.18). In the feedback example $`Y=\beta X+\varepsilon`$, $`X=\alpha Y+\delta`$, setting $`X=x`$ yields a total effect per unit change of $`\beta`$ (p. 164).
- **Robustness of an individual claim.** The postscript calls a parameter $`k`$-identified when distinct assumption sets yield $`k`$ distinct estimands for it. Their agreement imposes $`k-1`$ covariance restrictions in the linear example. This concerns the robustness of a parameter or claim and is distinct from the degrees of freedom of the full model (§5.6.3, p. 172).

## Figures

> The figures of this book are not shown in this public edition, out of respect for the copyright of its authors and publisher. The captions are kept, and the figures can be seen in [the book itself](https://doi.org/10.1017/CBO9780511803161.007).

Location and subject checked in the Cambridge Core chapter PDF. The entries link the figure numbers to the printed pages.

| Figure | Printed page | Subject |
| --- | --- | --- |
| 5.1 | 143 | Zero partial correlation bases for a DAG |
| 5.2 | 144 | Testable model with an unidentified path coefficient |
| 5.3 | 145 | Local restriction distinguishing the two graphs |
| 5.4 | 147 | Arrow reversal examples with correlated errors |
| 5.5 | 149 | Standardized paths in the affect, cognition and behavior example |
| 5.6 | 150 | Graph test for an unadjusted regression coefficient |
| 5.7 | 151 | Single-door identification with adjustment for $`Z`$ |
| 5.8 | 151 | Back-door identification of a total effect with adjustment for $`Z_2`$ |
| 5.9 | 153 | Identification using one instrument |
| 5.10 | 153 | Identification of selected effects and path coefficients |
| 5.11 | 154 | Joint identification of two coefficients using two instruments |
| 5.12 | 155 | Structural model with a latent common cause |
| 5.13 | 156 | Alternative model $`M'`$ with a direct $`X\to Y`$ path |

### Figure 5.1 (printed p. 143, PDF p. 11)
*Source: Pearl (2009), Causality, Ch. 5, printed p. 143.* (figure not shown)

### Figure 5.2 (printed p. 144, PDF p. 12)
*Source: Pearl (2009), Causality, Ch. 5, printed p. 144.* (figure not shown)

### Figure 5.3 (printed p. 145, PDF p. 13)
*Source: Pearl (2009), Causality, Ch. 5, printed p. 145.* (figure not shown)

### Figure 5.4 (printed p. 147, PDF p. 15)
*Source: Pearl (2009), Causality, Ch. 5, printed p. 147.* (figure not shown)

### Figure 5.5 (printed p. 149, PDF p. 17)
*Source: Pearl (2009), Causality, Ch. 5, printed p. 149.* (figure not shown)

### Figure 5.6 (printed p. 150, PDF p. 18)
*Source: Pearl (2009), Causality, Ch. 5, printed p. 150.* (figure not shown)

### Figure 5.7 (printed p. 151, PDF p. 19)
*Source: Pearl (2009), Causality, Ch. 5, printed p. 151.* (figure not shown)

### Figure 5.8 (printed p. 151, PDF p. 19)
*Source: Pearl (2009), Causality, Ch. 5, printed p. 151.* (figure not shown)

### Figure 5.9 (printed p. 153, PDF p. 21)
*Source: Pearl (2009), Causality, Ch. 5, printed p. 153.* (figure not shown)

### Figure 5.10 (printed p. 153, PDF p. 21)
*Source: Pearl (2009), Causality, Ch. 5, printed p. 153.* (figure not shown)

### Figure 5.11 (printed p. 154, PDF p. 22)
*Source: Pearl (2009), Causality, Ch. 5, printed p. 154.* (figure not shown)

### Figure 5.12 (printed p. 155, PDF p. 23)
*Source: Pearl (2009), Causality, Ch. 5, printed p. 155.* (figure not shown)

### Figure 5.13 (printed p. 156, PDF p. 24)
*Source: Pearl (2009), Causality, Ch. 5, printed p. 156.* (figure not shown)

## Limitations

- Observational fit addresses the testable restrictions of a model or an equivalence class. Causal direction and interpretation still depend on substantive justification of the graph. Pearl highlights the need to justify omitted bidirected arcs, including the possibility that selection makes disturbances correlated (pp. 145–149, 161–163).
- Single-door and back-door adjustment refer to different outcomes of intervention and use different graph operations. The identification procedures of §5.3.1 find specific representations. The restrictions for a given representation and the assumptions in the chosen linear model govern its use (pp. 150–155).
- The local chapter reflects the marked corrections for this chapter in the author's July 2020 errata, PDF pp. 15–17. On printed p. 157 the $`M'`$ terms in Eqs. (5.15)–(5.16) use lowercase $`\delta`$, and the matching statement gives $`\delta=\gamma`$. On p. 158 the observational slope uses lowercase $`\gamma`$. On p. 170 footnote 26 includes both wording changes to the author's comment on random assignment, including the qualification about what the researcher knows of the disturbances. [Author's errata](https://bayes.cs.ucla.edu/BOOK-09/causality2-errata-updated-july2020.pdf#page=15)

## Connections

- [src-pearl-2009-causality-ch1-probabilities-graphs-causal-models](src-pearl-2009-causality-ch1-probabilities-graphs-causal-models.md) introduces structural equations, d-separation and observational equivalence.
- [src-pearl-2009-causality-ch3-causal-diagrams-identification](src-pearl-2009-causality-ch3-causal-diagrams-identification.md) develops the back-door and front-door results used in §5.3.
- [src-pearl-2009-causality-ch4-actions-plans-direct-effects](src-pearl-2009-causality-ch4-actions-plans-direct-effects.md) distinguishes interventional and observational queries and gives the mediation definitions used in §5.4.2.
- [d-separation](../concepts/d-separation.md) and [intervention-effect](../concepts/intervention-effect.md) give entry points to the graphical criterion and the intervention target.

## Common confusions

- **Identifiable parameter and testable model.** Parameter identification asks whether compatible models agree about the target. Model testing asks whether the observed distribution obeys restrictions implied by the graph (Figures 5.2 and 5.5).
- **Structural coefficient and regression coefficient.** The structural coefficient describes the response to intervention under the model. The regression coefficient describes the observational projection. The single-door criterion specifies when they agree for a direct linear effect (pp. 149–151, 160–162).
- **Fixing a mediator and conditioning on it.** Fixing a mediator replaces its equation. Conditioning selects observations at specified mediator values and can open a collider path (Figure 5.10 and §5.4.2, p. 164).

## Quotes

> The challenge of SEM is to extract the maximum information concerning what we wish to observe from the little we actually can observe. (p. 160)

## Open Questions

- For the covariance-equivalent example, what disturbance scaling is implicit when Eq. (5.11) equates the residual observational slope to the structural coefficient $`\gamma`$ on the latent $`U`$? Verify the parameterization in Eqs. (5.7)–(5.14) before using that equality outside the example (pp. 155–157).

## Personal Notes

<!--
## __ingest_review
- Q1 yes. The graph tests, identification claims, examples and definitions have printed page or section locators.
- Q2 yes. The disturbance-scaling question is distinguished from the chapter's stated result.
- Q3 yes. The regression and correlation notation and the interventional and observational queries are distinguished.
- Q4 yes. The page separates testability, identification, regression and intervention.
- Q5 yes. The figure locators, example coefficients, determinant and corrected symbols were checked against the publisher PDF.
- Q6 yes. The graph conditions, equivalence scope, generic converse and exogeneity qualifications are retained.
- Q7 yes. The causal targets are described under intervention with covariance fit described as observational evidence.
- Q8 yes. The live wiki index lists no canonical page that conflicts with this draft.
-->
