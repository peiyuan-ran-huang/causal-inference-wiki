---
title: "Causality — Chapter 6: Simpson's paradox, confounding, and collapsibility"
type: source
tags: [causal-inference, DAG, confounding, collapsibility, adjustment]
created: 2026-11-24
last_updated: 2026-11-24
status: draft
sources: [pearl2009causalitymodelsreasoning]
citation_key: pearl2009causalitymodelsreasoning
study_design: textbook-chapter
paradigm: Pearl
drafted_by: codex(unreported)
doi: 10.1017/CBO9780511803161.008
chapter: 6
book_pages: [173, 200]
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1017/CBO9780511803161.008](https://doi.org/10.1017/CBO9780511803161.008)

# Causality — Chapter 6: Simpson's paradox, confounding, and collapsibility

## TL;DR

Identical stratified and pooled recovery rates can warrant different treatment decisions under different causal graphs. Pearl separates confounding in a given model from stability across models and derives a one-sided test that can rule out stable no-confounding with a causally eligible covariate.

## Background

Chapter 6 of Judea Pearl's *Causality* (2nd ed., 2009) applies Chapter 3's intervention and adjustment machinery to Simpson's reversal and to statistical screening rules for confounding. It also compares structural models with the Greenland–Robins treatment-group exchangeability formulation (§6.5.3). Page references use the book's printed numbers. The [Cambridge Core chapter record](https://www.cambridge.org/core/books/abs/causality/simpsons-paradox-confounding-and-collapsibility/034402052E7C35736C06AA13DF709B59) gives pp. 173–200 and an online publication date of 5 March 2013.

## Methods

- **One observed table, three causal explanations (§6.1).** Let $`C`$ denote treatment, $`E`$ recovery, and $`F`$ the stratifying variable. In Figure 6.2(a), gender $`F`$ affects both $`C`$ and $`E`$. In (b), $`F`$ is posttreatment blood pressure on a causal path from $`C`$ to $`E`$. In (c), $`F`$ is a common effect of separate causes associated with treatment and recovery. The chapter uses the last graph to show why the time order of $`F`$ and $`C`$ alone cannot settle adjustment.
- **Two definitions (§6.2).** For the effect of $`X`$ on $`Y`$, Definition 6.2.1 compares $`P(y\mid do(x))`$ with $`P(y\mid x)`$ for every $`x,y`$ in the model. Definition 6.2.2 instead screens variables $`Z`$ unaffected by $`X`$ using $`U_1`$, $`Z\perp X`$, and $`U_2`$, $`Z\perp Y\mid X`$. The rule requires at least one independence for each eligible $`Z`$.
- **Stability as a property of a model class (§6.4).** Definition 6.4.1 requires the causal equality in every model satisfying the chosen assumptions. Definition 6.4.2 holds graph topology fixed while varying the structural functions and background distributions.
- **Marginalization and exchangeability (§6.5).** Definition 6.5.1 defines collapsibility as equality of $`g[P(x,y)]`$ and $`E_Z g[P(x,y\mid Z)]`$ for the chosen association functional $`g`$. In Pearl's account of the Greenland–Robins comparison, group $`A`$ is treated and group $`B`$ untreated. For an outcome distribution parameter $`m`$, the observed pair $`(m_{A1},m_{B0})`$ is compared with $`(m_{B1},m_{A0})`$ under a hypothetical swap. Equality $`m_{A0}=m_{B0}`$ makes the observed contrast $`m_{A1}-m_{B0}`$ recover the treated group's contrast $`m_{A1}-m_{A0}`$ (p. 197).

## Identification

- **Sure-Thing Principle (Theorem 6.1.1, pp. 181–182).** When the actions preserve the distribution of $`F`$, the intervention probabilities are averages of their stratum-specific counterparts with the same weights. A common direction across strata then carries to the whole population. The condition concerns relative subpopulation sizes and permits changes in individual membership (p. 181, note 7).
- **Which table estimates the total effect?** Under Figure 6.2(a), standardize the gender-specific comparisons over the target gender distribution if gender accounts for the confounding. In (b), the pooled comparison retains the mediated path and is valid under the depicted exogenous treatment mechanism. In (c), the unadjusted graph blocks the back-door path at the common effect $`F`$, so the pooled comparison again applies (pp. 175, 178–179, 182).
- **Back-door adjustment (§6.2.2, p. 184).** If $`S`$ satisfies the back-door criterion and the relevant cells satisfy $`P(x,s)>0`$, the intervention distribution is $`\sum_s P(y\mid x,s)P(s)`$. An unmeasured $`S`$ can satisfy the graph criterion while leaving the adjustment inputs unavailable.
- **Common-Cause Principle (Theorem 6.4.3, pp. 191–192).** In the unadjusted case with an acyclic graph, structurally stable no-confounding is equivalent to absence of a common ancestor of $`X`$ and $`Y`$ under note 19's convention. Count latent common causes such as those represented by correlated disturbances. Exclude ancestors whose only route to $`Y`$ goes through $`X`$.
- **Operational screen (Theorem 6.4.4 and Corollary 6.5.2, pp. 192–194).** In an acyclic model, one $`Z`$ unaffected by $`X`$ and eligible as a cause of $`Y`$ suffices to disqualify stable no-confounding if both $`U_1`$ and $`U_2`$ fail. The theorem says $`Z`$ may possibly affect $`Y`$. Note 20 relates that qualification to a directed path from $`Z`$ to $`Y`$ in the diagram. For the chapter's linear functionals of the conditional response probabilities, noncollapsibility over such a $`Z`$ implies failure of both independences. These implications leave room for incidental equality in the actual model.

## Results

**Figure 6.1 (p. 175).** The rates below are the observed comparisons in the hypothetical example.

| Population | Treated recoveries / total | Treated rate | Untreated recoveries / total | Untreated rate |
|---|---:|---:|---:|---:|
| Combined | 20/40 | 50% | 16/40 | 40% |
| Males | 18/30 | 60% | 7/10 | 70% |
| Females | 2/10 | 20% | 9/30 | 30% |

**Why the original associational rule fails (§6.3).**

- Two independent fair coins determine $`X`$ by agreement and $`Y`$ by disagreement. Each coin leaves the probability of either event at $`1/2`$. Together they determine the perfectly negatively associated outcomes without an effect of either on the other (pp. 185–186). Screening each variable can miss their joint contribution. Screening a measured subset also leaves open confounding from omitted causes.
- In Figure 6.3, car type $`Z`$ is a proxy for education and age. Its associations with exposure and disease can violate both screens. With the back-door path already blocked at $`Z`$, conditioning on this collider generally introduces bias (pp. 186–187). The chapter's risk difference is generally noncollapsible over $`Z`$ in this graph even though the unadjusted effect is structurally unconfounded (p. 193).
- In the standardized linear model in Figure 6.4, the causal mean slope is $`\beta`$ and the unadjusted regression slope is $`\beta+r+\alpha\gamma`$. The slopes coincide at $`r=-\alpha\gamma`$ even though both screens can fail. Changing the coefficients can break the cancellation (pp. 188–190).
- In Figure 6.5, the conditional association of $`Z`$ and $`Y`$ may cancel even when $`Z`$ is in every sufficient set. The chapter treats $`\{A,Z\}`$ and $`\{E,Z\}`$ as sufficient nontrivial sets. The joint association screen tests nontriviality of the set. The proof on p. 195 takes the case where $`X`$ has no effect on $`Y`$ and invokes intersection, which is guaranteed for strictly positive distributions (pp. 194–196).

## Figures

> The figures of this book are not shown in this public edition, out of respect for the copyright of its authors and publisher. The captions are kept, and the figures can be seen in [the book itself](https://doi.org/10.1017/CBO9780511803161.008).

### Figure 6.1 (printed p. 175, PDF p. 3)
*Recovery rates under treatment ($`C`$) and control ($`\neg C`$) for males, females, and combined. Source: Judea Pearl (2009), Causality, Chapter 6, p. 175.* (figure not shown)

### Figure 6.2 (printed p. 178, PDF p. 6)
*Three causal models capable of generating the data in Figure 6.1. Model (a) dictates use of the gender-specific tables, whereas (b) and (c) dictate use of the combined table. Source: Judea Pearl (2009), Causality, Chapter 6, p. 178.* (figure not shown)

### Figure 6.3 (printed p. 186, PDF p. 14)
*$`X`$ and $`Y`$ are not confounded, though $`Z`$ is associated with both. Source: Judea Pearl (2009), Causality, Chapter 6, p. 186.* (figure not shown)

### Figure 6.4 (printed p. 188, PDF p. 16)
*$`Z`$ is associated with both $`X`$ and $`Y`$, yet the effect of $`X`$ on $`Y`$ is not confounded (when $`r=-\alpha\gamma`$). Source: Judea Pearl (2009), Causality, Chapter 6, p. 188.* (figure not shown)

### Figure 6.5 (printed p. 195, PDF p. 23)
*$`Z`$ may be unassociated with both $`X`$ and $`Y`$ and still be a confounder (i.e., a member of every sufficient set). Source: Judea Pearl (2009), Causality, Chapter 6, p. 195.* (figure not shown)

The displayed captions were checked against the printed source. Figures 6.1 and 6.4 contain caption transcription errors in the extraction manifest. The manifest and image files preserve the extraction record.

## Limitations

- The qualitative assumptions in the graph determine the stability result. In the altered Figure 6.3 example, allowing a possible $`Z\to Y`$ arrow can justify extra adjustment for stability even when the link is absent in the particular study (p. 190).
- The operational test needs causal eligibility information about $`Z`$. Passing a screen for a measured covariate cannot rule out confounding by unmeasured variables. A difference between crude and standardized associations is sensitive to the variables and functional used (§§6.3.2, 6.4.3, 6.5.1–6.5.2).
- **Correction to Eq. (6.10).** The local Cambridge PDF (printed p. 184, PDF p. 12) still includes the reverse-direction alternative $`P(x\mid do(y))=P(x\mid y)`$. The [author's July 2020 errata](https://bayes.cs.ucla.edu/BOOK-09/causality2-errata-updated-july2020.pdf#page=18) (PDF p. 18) removes that clause and retains $`P(y\mid do(x))=P(y\mid x)`$. This draft uses the corrected, directional definition.

## Connections

- [src-pearl-2009-causality-ch3-causal-diagrams-identification](src-pearl-2009-causality-ch3-causal-diagrams-identification.md) — the adjustment criterion and intervention distribution used in this chapter.
- [src-pearl-2009-causality-ch5-structural-models-social-science-economics](src-pearl-2009-causality-ch5-structural-models-social-science-economics.md) — linear structural models and the relation between causal path coefficients and regression.
- [confounding](../concepts/confounding.md) and [d-separation](../concepts/d-separation.md) — the confounding and collider mechanisms illustrated by Figures 6.3–6.5.
- [src-hernan-2020-what-if-ch4-effect-modification](src-hernan-2020-what-if-ch4-effect-modification.md) — a related discussion of marginal and conditional causal effect measures.

## Common confusions

- **Observation and intervention.** Figure 6.1 compares recipients and nonrecipients across strata. Its interpretation for an intervention depends on the causal role of $`F`$, as the three Figure 6.2 graphs show.
- **Collapsibility and confounding.** Here collapsibility is about an associational functional under marginalization. Confounding concerns a discrepancy between observed and intervention distributions in the model. The risk-difference example in Figure 6.3 concerns adjustment for a collider, which can change an association even when the crude association recovers the causal effect.
- **Causal and associational uses of exchangeability.** Section 6.1.3 discusses permutation invariance and the choice of a reference group for prediction. Section 6.5.3 compares hypothetical treatment responses in the treated and untreated groups.
- **Confounding and confounder selection.** An open back-door path supplies a structural reason for potential bias. Conditioning on a common effect can open a previously blocked path. A variable's two observed associations alone cannot distinguish these roles.

## Quotes

> "provided that the action does not change the distribution of the subpopulations." (p. 181, Theorem 6.1.1)

## Open Questions

- Example 6.3.3 verifies cancellation for the linear regression slope and describes it as no-confounding under Eq. (6.10). Which further disturbance assumptions would make that cancellation hold for the full conditional distributions?
- For Theorem 6.4.4, check the exact scope of the 'may possibly affect' condition against note 20's directed-path wording when using the screen with a partially specified causal model.

## Personal Notes

<!--
## __ingest_review
- Q1 yes. Checked the claims against Chapter 6, Definitions 6.2.1–6.2.2 and 6.4.1–6.4.2, Theorems 6.1.1 and 6.4.3–6.4.4, and Corollary 6.5.2.
- Q2 yes. The numerical and graph examples come from the chapter. The correction to Eq. (6.10) is explicitly attributed to the author's errata.
- Q3 yes. Preserves the distinction between causal effects and associations, confounding and collider bias, and marginal and conditional quantities.
- Q4 yes. Distinguishes observation from intervention, collapsibility from confounding, and graphical roles from associational screening.
- Q5 yes. Checked the six recovery counts, denominators, rates, probability 1/2, and cancellation coefficient against source pages.
- Q6 yes. Preserves common weights, statistical support, acyclicity, covariate eligibility, the direction of the operational test, note 19's common-ancestor qualification, and the strict-positivity qualification.
- Q7 yes. Labels Figure 6.1 as observed and conditions causal interpretations on the Figure 6.2 models.
- Q8 yes. No conflict found in the canonical-status rows in the live index.
-->
