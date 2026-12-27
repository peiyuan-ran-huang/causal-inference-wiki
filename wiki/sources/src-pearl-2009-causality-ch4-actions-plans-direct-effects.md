---
title: "Causality — Chapter 4: Actions, plans, and direct effects"
type: source
tags: [causal-inference, interventions, dynamic-regimes, mediation, DAG]
created: 2026-11-24
last_updated: 2026-12-27
status: draft
sources: [pearl2009causalitymodelsreasoning]
citation_key: pearl2009causalitymodelsreasoning
study_design: textbook-chapter
paradigm: Pearl
drafted_by: codex(unreported)
doi: 10.1017/CBO9780511803161.006
chapter: 4
book_pages: [107, 132]
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1017/CBO9780511803161.006](https://doi.org/10.1017/CBO9780511803161.006)

# Causality — Chapter 4: Actions, plans, and direct effects

## TL;DR

Pearl extends single-variable interventions to policies and sequential plans. The sequential back-door criterion identifies a class of plans by testing d-separation at each action and averaging outcome predictions over the covariate distributions under the plan. The chapter uses joint interventions to define controlled direct effects and nested counterfactuals to define natural direct and indirect effects.

## Background

Judea Pearl, *Causality: Models, Reasoning, and Inference*, second edition (2009), Chapter 4, pp. 107–132. The Cambridge Core publication is dated 5 March 2013. Page references below use the printed book pagination. [Cambridge Core chapter record](https://www.cambridge.org/core/books/abs/causality/actions-plans-and-direct-effects/9D4F90FD63E9B44DE827E58265332DE5)

Section 4.1 distinguishes an observed act, which can provide evidence about what led to it, from an action under deliberation, whose consequences are evaluated by changing the relevant mechanism. A causal model can evaluate new combinations of interventions through the mechanisms it already represents (pp. 108–113).

## Methods

- **Conditional and stochastic policies (§4.2, pp. 113–114).** For policy inputs $`Z`$ that are nondescendants of $`X`$, write $`P_x(y\mid z)=P(y\mid do(X=x),Z=z)`$. A rule $`X=g(Z)`$ gives $`\sum_z P_{g(z)}(y\mid z)P(z)`$. A stochastic policy with externally specified assignment kernel $`P^*(x\mid z)`$ gives $`\sum_{z,x}P_x(y\mid z)P^*(x\mid z)P(z)`$. The intervention leaves the marginal law of these policy inputs $`P(z)`$ intact. Identifying the conditional responses supplies the ingredients for evaluating the class of such policies.
- **Sequential plans (§4.4, pp. 118–126).** Order controls $`X_1,\ldots,X_n`$ so that earlier controls are nondescendants of later ones in the DAG. An unconditional plan fixes their levels in advance. A conditional plan sets each control by a rule with inputs that are nondescendants of that control. Theorem 4.4.1 directly addresses the unconditional plan. Section 4.4.1 separately illustrates a rule for the second action with $`U_1`$ absent on p. 120.
- **Controlled direct effects (§§4.5.1–4.5.2, pp. 126–128).** Definition 4.5.1 uses the response distribution under $`do(X=x,S_{XY}=s)`$, where $`S_{XY}`$ contains the other endogenous variables apart from $`Y`$. Corollary 4.5.2 reduces this control to the other parents of $`Y`$. Varying $`x`$ at fixed levels of those parents gives a controlled contrast. In a nonlinear model its magnitude can depend on the fixed levels (p. 130).
- **Natural direct and indirect effects (§§4.5.4–4.5.5, pp. 130–132).** Let $`Z`$ contain the other parents of $`Y`$ in the chapter's setup. For a transition $`x\to x'`$, Eqs. (4.11) and (4.14) define

```math
DE_{x,x'}(Y)=E[Y(x',Z(x))]-E[Y(x)],\qquad
IE_{x,x'}(Y)=E[Y(x,Z(x'))]-E[Y(x)].
```

The direct effect keeps each unit's mediator value at its value under the reference exposure $`x`$. The indirect effect switches that mediator value while keeping the outcome's exposure input at $`x`$. In the chapter's orientation, $`E[Y(x')-Y(x)]=DE_{x,x'}(Y)-IE_{x',x}(Y)`$ (4.15). Equation (4.16) gives the same-direction additive form for linear systems.

## Identification

**Single action.** For singleton $`X`$ and $`Y`$ in a semi-Markovian graph, Theorem 4.3.1 (pp. 114–116) gives sufficient conditions for $`P_x(y)`$. The first two cases use the absence of a back-door path or the absence of a directed path. The third uses a back-door blocking set $`B`$ whose distribution $`P_x(b)`$ is identifiable, allowing $`\sum_b P(y\mid x,b)P_x(b)`$. The fourth uses a set intersecting all directed paths and additional d-separation conditions for a generalized front-door reduction. Theorem 4.3.2, which asserted necessity of the four conditions, is explicitly retracted on p. 116.

**Sequential back-door criterion (Theorem 4.4.1, Eqs. 4.4–4.6).** For each $`k`$, choose a set $`Z_k`$ of measured nondescendants of $`\{X_k,\ldots,X_n\}`$. Delete outgoing arrows at $`X_k`$ and incoming arrows at future controls $`X_{k+1},\ldots,X_n`$. In this modified graph, require $`Y`$ and $`X_k`$ to be d-separated given $`X_1,\ldots,X_{k-1}, Z_1,\ldots,Z_k`$. With $`\bar z_{k-1}`$ and $`\bar x_{k-1}`$ denoting the histories through stage $`k-1`$, the response is
```math
P(y\mid do(\bar X_n=\bar x_n))
=\sum_{\bar z_n} P(y\mid \bar z_n,\bar x_n)
  \prod_{k=1}^n P(z_k\mid\bar z_{k-1},\bar x_{k-1}).
```
The proof uses Rule 3 to drop current and future interventions from each covariate factor and Rule 2 to exchange each action for an observation in the corresponding outcome factor (p. 123). Definition 4.4.2 calls a query identified this way $`G`$-identifiable. Corollary 4.4.5 permits choosing any inclusion-minimal admissible $`Z_k`$ at each step. Theorem 4.4.6 uses, at each step, the eligible measured ancestors of $`Y`$ or $`X_k`$ in the modified graph. Both procedures use the specified ordering (pp. 124–126).

**Direct effects.** If the plan that sets all parents of $`Y`$ satisfies the sequential criterion in an admissible ordering, Theorem 4.5.3 identifies the controlled response for changes in any one parent with the others fixed (p. 128). For natural effects, the nested responses require extra identification assumptions. Under assumptions warranting marginal averaging in Eq. (4.12), the NDE averages the controlled mean contrasts over $`P(z\mid do(x))`$. Footnote 9 gives a cross-world independence condition, $`Z(x)\perp\!\!\!\perp Y(x',z)\mid W`$, for measured $`W`$. For the observational expression (4.13), p. 131 specifies a Markovian model and a set $`W`$ meeting the back-door criterion for $`X\to Z`$ and for the joint intervention on $`(X,Z)`$ with outcome $`Y`$:
```math
\sum_{z,w}
\big[E(Y\mid x',z,w)-E(Y\mid x,z,w)\big]P(z\mid x,w)P(w).
```
In the chapter's unconfounded case, setting $`W`$ empty yields the NDE in (4.17). Equation (4.18) gives the NIE in this case by averaging $`E(Y\mid x,z)`$ against the difference $`P(z\mid x')-P(z\mid x)`$ (p. 132).

## Results

- **Two actions (Fig. 4.4, pp. 118–122).** The example identifies the joint response from observations on $`X_1,Z,X_2,Y`$ using $`Z_1=\varnothing`$ and $`Z_2=\{Z\}`$. Equation (4.7) is $`\sum_z P(y\mid z,x_1,x_2)P(z\mid x_1)`$. $`Z`$ is downstream of $`X_1`$, so it enters the second-stage history. Its distribution is averaged at the first treatment level. Figure 4.8 illustrates that changing the order of controls can change whether the sequential test succeeds even when both orders respect the graph (p. 126).
- **Admissions (Fig. 4.9 and Eq. 4.10, pp. 128–129).** Under Pearl's proposed DAG, the controlled response uses $`\sum_z P(y\mid z,x_1,x_2)P(z\mid x_1)`$, where $`X_1`$ is the applicant's gender, $`X_2`$ is department choice, and $`Z`$ is career objective. The distribution of career objectives in this formula is specific to $`x_1`$. Equation (4.9) computes a department-weighted average of observed within-department admission rates.
- **Table 4.1 (p. 130).** Counts and rates as reported for the chapter's hypothetical college.

  | Row | Males admitted | Males applied | Females admitted | Females applied | Total admitted | Total applied |
  | --- | ---: | ---: | ---: | ---: | ---: | ---: |
  | Dept. A | 50 | 50 | 0 | 0 | 50 | 50 |
  | Dept. B | 0 | 50 | 50 | 100 | 50 | 150 |

  | Reported rate | Males | Females | Total |
  | --- | ---: | ---: | ---: |
  | Unadjusted | 50% | 50% | 50% |
  | Adjusted | 25% | 37.5% | |

  Department A has zero female applicants. Its female-specific observed admission rate is undefined, so Eq. (4.9) cannot recover the reported female adjusted rate directly from these counts. The 37.5% is retained as the printed value.

## Figures

> The figures of this book are not shown in this public edition, out of respect for the copyright of its authors and publisher. The captions are kept, and the figures can be seen in [the book itself](https://doi.org/10.1017/CBO9780511803161.006).

<!-- Figure locations checked on the publisher PDF. -->

| Figure | Book page | Content |
| --- | ---: | --- |
| 4.1 | 115 | Back-door blocking sets with identifiable postintervention distributions |
| 4.2 | 116 | Graphs satisfying condition 4 of Theorem 4.3.1 |
| 4.3 | 117 | Alternative factorization orders for a joint response |
| 4.4 | 119 | Two treatment stages with observed and latent predictors |
| 4.5 | 122 | Modified graphs for the two sequential tests |
| 4.6 | 124 | An admissible first set that prevents extending the sequence |
| 4.7 | 125 | Distinct inclusion-minimal first sets |
| 4.8 | 126 | Sensitivity of the sequential test to the ordering of controls |
| 4.9 | 129 | Proposed causal structure for the admissions example |

### Figure 4.1 (printed p. 115, PDF p. 9)
*Source: Pearl (2009), Causality, Ch. 4, printed p. 115.* (figure not shown)

### Figure 4.2 (printed p. 116, PDF p. 10)
*Source: Pearl (2009), Causality, Ch. 4, printed p. 116.* (figure not shown)

### Figure 4.3 (printed p. 117, PDF p. 11)
*Source: Pearl (2009), Causality, Ch. 4, printed p. 117.* (figure not shown)

### Figure 4.4 (printed p. 119, PDF p. 13)
*Source: Pearl (2009), Causality, Ch. 4, printed p. 119.* (figure not shown)

### Figure 4.5 (printed p. 122, PDF p. 16)
*Source: Pearl (2009), Causality, Ch. 4, printed p. 122.* (figure not shown)

### Figure 4.6 (printed p. 124, PDF p. 18)
*Source: Pearl (2009), Causality, Ch. 4, printed p. 124.* (figure not shown)

### Figure 4.7 (printed p. 125, PDF p. 19)
*Source: Pearl (2009), Causality, Ch. 4, printed p. 125.* (figure not shown)

### Figure 4.8 (printed p. 126, PDF p. 20)
*Source: Pearl (2009), Causality, Ch. 4, printed p. 126.* (figure not shown)

### Figure 4.9 (printed p. 129, PDF p. 23)
*Source: Pearl (2009), Causality, Ch. 4, printed p. 129.* (figure not shown)

## Limitations

- The four sufficient conditions in §4.3 and the sequential test in §4.4 cover particular classes of graphs. A failed sequential test in one order only establishes failure of that test in that order. Even failure in every admissible order leaves open broader identification routes, such as a front-door reduction (pp. 124–126).
- Conditioning on an intermediate can create a spurious association via a common cause of the intermediate and outcome (illustrated on p. 127). The admissions example depends on the graph and the available covariates. Pearl explicitly limits the hypothetical calculation's bearing on the actual Berkeley study (p. 130).
- Randomization of the exposure does not generally identify a nested natural direct effect (p. 131). The observational mediation formulas also require support for the conditional means and mediator probabilities in their sums.
- **Source version.** The July 2020 author errata PDF covers printed pp. 116, 120, 123, 131 and 132 on PDF pp. 10–14. The local chapter displays the retraction on p. 116 and the cross-reference to Eq. (3.62*) on p. 123. It retains the $`U_1=\{0\}`$ qualifier on p. 120, which the green erratum marks for removal. The local p. 131 includes the revised adjustment expression (4.13). The local p. 132 uses $`Y(x')-Y(x)`$ in (4.15), the orientation used above. The necessity claim in the introductory text on p. 114 and the reference to Theorem 4.3.2 on p. 118 should be read in light of the explicit retraction. [Author errata](https://bayes.cs.ucla.edu/BOOK-09/causality2-errata-updated-july2020.pdf)

## Connections

- [src-pearl-2009-causality-ch3-causal-diagrams-identification](src-pearl-2009-causality-ch3-causal-diagrams-identification.md) develops the graph surgery, do-calculus and single-action criteria used here.
- [d-separation](../concepts/d-separation.md) defines the graph test used at each stage of a plan.
- [src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments](src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments.md) treats the longitudinal g-formula in the Hernán–Robins notation.
- [controlled-direct-effect](../estimands/controlled-direct-effect.md) gives the controlled mean contrast corresponding to fixed mediator levels. [collider-bias](../pitfalls/collider-bias.md) explains the path opening that can occur when conditioning on a common effect.
- [positivity](../assumptions/positivity.md) explains the support requirement relevant to Table 4.1.

## Common confusions

- **Observing a treatment and assigning it.** An observed treatment can carry information about its causes. An intervention on the treatment replaces its assignment mechanism.
- **A plan and its stage-specific conditions.** For a later action, its eligible history can include a consequence of an earlier action. The plan formula averages over that consequence under the earlier action.
- **Controlled, natural and total effects.** A controlled contrast fixes the intermediate at a specified level. The natural direct effect uses the unit's reference-exposure intermediate. The total contrast allows the intermediate to respond to exposure at both levels.
- **$`G`$-identifiability and general identifiability.** The former refers to the existence of an admissible sequence under the sequential back-door test. General identification allows other reductions.

## Quotes

> "The ability to predict the effect of interventions without enumerating those interventions in advance" (p. 112)

## Open Questions

- For the hypothetical Table 4.1, what additional assumption about admissions for women applying to department A would recover the printed 37.5% under (4.9)?

## Personal Notes

<!--
## __ingest_review
- Q1 yes. Substantive claims and formulas have chapter locators, with the separate author errata identified.
- Q2 yes. The support issue follows directly from the cells in Table 4.1 and is distinguished from the source's reported rate.
- Q3 yes. Policy, intervention, identification and mediation terms follow the chapter and vault terminology.
- Q4 yes. The page distinguishes the causal targets and the scope of the sequential test.
- Q5 yes. The table counts, reported percentages, locators and equations were checked against the publisher PDF.
- Q6 yes. The retraction, the graph restrictions, the separate conditional-plan qualifier and the assumptions for natural effects are recorded.
- Q7 yes. Intervention distributions and observed conditional distributions retain their different roles in the identifying formulas.
- Q8 yes. No contradiction with a canonical page was found in the current vault.
-->
