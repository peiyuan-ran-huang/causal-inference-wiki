---
title: "Causality — Chapter 11: Reflections, elaborations, and discussions with readers"
type: source
tags: [confounding, counterfactuals, identification, mediation, propensity-scores, SEM]
created: 2026-11-25
last_updated: 2026-11-25
status: draft
sources: [pearl2009causalitymodelsreasoning]
citation_key: pearl2009causalitymodelsreasoning
study_design: textbook-chapter
paradigm: Pearl
doi: 10.1017/CBO9780511803161.013
isbn: "9780521895606"
url: https://doi.org/10.1017/CBO9780511803161.013
book_edition: 2
chapter: 11
book_pages: [331, 400]
drafted_by: codex(unreported)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1017/CBO9780511803161.013](https://doi.org/10.1017/CBO9780511803161.013)

# Causality — Chapter 11: Reflections, elaborations, and discussions with readers

## TL;DR

Pearl uses reader exchanges and worked examples to spell out the causal information behind adjustment, policy evaluation, structural coefficients, decisions, and counterfactual predictions. Several discussions pair the same observed distribution with models that give different responses to an intervention. The corrected longitudinal example in §11.3.7 turns on conditioning on a specified value of the previous action.

## Background

This chapter revisits earlier parts of the second edition through author replies, reader objections, derivations, and examples. The Cambridge Core record cites pp. 331–400. The local 70-page PDF has printed pages 331–399 and a final page carrying the publisher footer only. Page references below use the printed pagination.

In §11.1.1 Pearl separates quantities defined by a joint distribution from quantities that require assumptions about a change to the system or an alternative history. His reply to two anonymous reviewers in §11.6.4 returns to this distinction for confounding, randomization, and instrumental variables (pp. 331–335, 387–389). The chapter's SEM and decision-tree dialogues likewise ask what information licenses the move from observed associations to an intervention prediction.

## Methods

- **Graphical vocabulary and statistical time (§§11.1.2–11.2).** A conditioning set blocks a path through a conditioned noncollider. A collider permits an otherwise open path through it when it or one of its descendants is conditioned on. Figures 11.1–11.3 illustrate these rules. In reply to Keith Markus, Pearl uses a linear change of coordinates to show how the direction indicated by conditional residual correlations can reverse while the underlying physical process stays the same (pp. 335–338, Eqs. 11.1–11.3).
- **Point-treatment adjustment (§§11.3.1–11.3.6).** Pearl traces the contribution of the directed paths and back-door paths to the observed association. Conditioning on the mediator's descendant in Figure 11.5 can both interfere with the causal signal and open a path through the mediator. Figure 11.7 sketches an SCM representation of the disturbances that generate the intervention-specific outcomes. The alternative back-door proof starts from adjustment for the parents of $`X`$, then gives two conditional independences that permit substituting another set. The subsequent discussion defines $`c`$-equivalence by equality of adjustment functionals and uses rival graphs to illustrate what distributional checks and auxiliary data can test. Section 11.3.6 interprets removal of outgoing arrows as suppressing the directed paths of interest in a graphical test (pp. 338–352).
- **Longitudinal effects and policies (§§11.3.7, 11.4.1).** Pearl compares the counterfactual condition (3.62) with his graphical proposal (3.62*) for use of the g-formula. In a separate reply with Ilya Shpitser, the policy assigned at each stage uses that stage's available observations and preceding actions. Earlier actions may change those observations. The derivation averages outcome probabilities over histories using the interventional distributions induced by the policy's history-specific actions (pp. 352–355).
- **Mediation and interventions (§§11.4.2–11.4.7).** In Figure 11.13 the outcome equation holds $`X`$ fixed while $`Z`$ is changed from its reference value to the value it would take under a one-unit increase in $`X`$. In the additive linear example this yields $`ab`$. The nested counterfactual gives the meaning of the contrast and Chapter 4 supplies its identification conditions. In replies to readers and to Cartwright, Pearl distinguishes a fixed-value intervention, a shift or instrument intervention, and a physical experiment with changes to other mechanisms. His examples use an explicit modification of the equations to define the hypothetical operation. He presents the admissions-discrimination example as a question about a selected pathway in a specified model (pp. 355–365).
- **Linear structural models and decisions (§§11.5–11.6).** The discussions of SEM treat a coefficient as the response in the specified structural equation, with its other inputs held fixed. The scripted exchange with an examiner uses the homework model to show how an exclusion and an exogeneity restriction can identify a coefficient even when rival models fit the same covariance data. Pearl's exchanges with Heckman and Vytlacil concern the roles of external variation and equation replacement. The decision-tree replies to Megiddo and Lindley explain that the probabilities needed at chance nodes depend on the intervention and its effects on the variables in the tree (pp. 366–389).
- **Counterfactual means, networks, and bounds (§§11.7–11.9).** The chapter derives a linear counterfactual-mean formula, discusses how factual evidence informs retrospective and prospective queries, and extends the twin-network idea to multiple hypothetical worlds with shared disturbances. Pearl then revisits linear-programming bounds under noncompliance and bounds on probabilities of causation from experimental and observational information (pp. 389–399).

## Identification

- **Adjustment and support.** With a valid adjustment set $`Z`$ and support for the treatment levels within its strata, the target is $`\sum_z P(y\mid x,z)P(z)`$ (Eqs. 11.5–11.7). For the counterfactual outcome distribution among the treated, $`P(Y_{x'}=y\mid X=x)`$, the back-door derivation on p. 344 instead weights by $`P(z\mid x)`$. This is the missing outcome distribution for the treated under the alternative treatment. A treatment-effect contrast would also use their outcome under the factual treatment.
- **Policy distribution.** For the policy with actions $`\mathbf x_{\mathbf z}`$ implied by the observed history $`\mathbf z`$, the reply obtains $`\sum_{\mathbf z} P(y\mid do(\mathbf x_{\mathbf z}),\mathbf z)P(\mathbf z\mid do(\mathbf x_{\mathbf z}))`$. An observation used to set an action is taken before that action. The requisite joint interventional distributions must be available or identifiable for the histories needed by the plan (pp. 354–355).
- **Direct path coefficient.** In Lemma 11.5.1, remove the target edge $`X\to Y`$ to obtain $`G_c`$. Choose $`Z`$ among nondescendants of $`Y`$ such that $`Z`$ d-separates $`W`$ from $`Y`$ in $`G_c`$ and $`W`$ is d-connected to $`X`$ given $`Z`$ in $`G_c`$. Here $`W`$ may equal $`X`$. The linear estimand is $`\operatorname{cov}(Y,W\mid Z)/\operatorname{cov}(X,W\mid Z)`$ when the denominator is nonzero (p. 366).
- **A counterfactual mean in a linear causal model.** Equation (11.28) gives $`E(Y_x\mid e)=E(Y\mid e)+T[x-E(X\mid e)]`$, with $`T`$ the total effect coefficient of $`X`$ on $`Y`$. The derivation substitutes the linear reduced form for $`Y`$ and retains the other inputs in the same context. With factual conditional means available and $`T`$ identified, the expression identifies this conditional mean. In Example 11.7.1, factual $`X=x'`$ and $`Y=y'`$ give $`y'+T(x-x')`$ (pp. 389–390).
- **Counterfactual graph.** Figure 11.18 duplicates the endogenous model for different interventions and shares its exogenous variables. In Figure 11.19 the reply with Shpitser uses $`W_{x^*}=W`$ because $`W`$ is a nondescendant of $`X`$. Identifying these two nodes lets the graph express the required separation of $`Y_{xz}`$ and $`Z_{x^*}`$ given $`W`$ (pp. 394–395).

## Results

- **Propensity score.** For $`L(S)=P(X=1\mid S)`$, the population score balances $`S`$: $`X\perp S\mid L(S)`$. Equations (11.9)–(11.11) show equality of the score and covariate adjustment functionals where the terms are defined. The score carries over the original set's admissibility or bias. In the Figure 11.8 example, two sets can be $`c`$-equivalent without satisfying either simple sufficient test C1 or C2 (pp. 345–352).
- **Examples for the g-formula.** In Figure 11.10 conditioning on the observed collider $`Z`$ opens a path, while the empty set works. In Figure 11.11, including the nondescendant $`S`$ works in the given graph even though $`S`$ is measured after $`X_1`$. The corrected Example 11.3.3 and Figure 11.12 say both conditions hold there. The relevant counterfactual independence conditions on a specified earlier treatment value, $`X_0=x_0`$ in this example (pp. 352–354).
- **Decision-tree illustration.** Figure 11.16(a) favors $`\neg C`$ within both sex strata. Figure 11.16(c) gives $`0.5`$ versus $`0.4`$ for $`C`$ versus $`\neg C`$ in the different causal story where the action can change high blood pressure. Figure 11.17(c) uses a third graph to show that knowing which event occurs earlier and the observed conditional dependencies leaves the stratum-specific action probabilities unresolved even though the marginal action probabilities are available (pp. 380–383). The calculation below uses the branch probabilities in Figure 11.16(b).
- **Imperfect compliance.** Pearl describes the Balke–Pearl bounds as a linear program over a 16-dimensional response-type partition. He contrasts their sharpness with the Manski bounds for the setting discussed, noting that the latter are already tight in some cases, including no contrarians (p. 395).
- **Probability of causation.** Section 11.9.1 revisits the illustrative $`PN=1`$ in Eq. (9.53) using population probabilities and the stipulated conditioning information. For binary $`X`$ and $`P(x)>0`$, total probability and consistency give $`P(y_{x'}\mid x)=[P(y_{x'})-P(y,x')]/P(x)`$. The counterfactual marginal is obtained from the corresponding intervention in the target population and the other terms from observational data. Section 11.9.2 gives sharp bounds for PNS, PN, and PS using both kinds of information. For example, Eq. (11.42) bounds $`PN`$ below by $`\max\{0,[P(y)-P(y_{x'})]/P(x,y)\}`$ and above by $`\min\{1,[P(y'_{x'})-P(x',y')]/P(x,y)\}`$ for $`P(x,y)>0`$ (pp. 396–398).

## Figures

> The figures of this book are not shown in this public edition, out of respect for the copyright of its authors and publisher. The captions are kept, and the figures can be seen in [the book itself](https://doi.org/10.1017/CBO9780511803161.013).

Labels and panels were matched to the publisher PDF. Descriptions below are editorial paraphrases. One raw image combines Figures 11.10 and 11.11. The raw images and the extractor manifest retain the original output, including missing or incorrect automated captions for Figures 11.4, 11.5, 11.14, and 11.16(a). The Docling CLI version probe timed out.

### Figure 11.1 (printed p. 335, PDF p. 5)
*An unconditioned path with a collider at $`t`$. Source: Pearl (2009), Causality, Ch. 11, printed p. 335.* (figure not shown)

### Figure 11.2 (printed p. 336, PDF p. 6)
*Conditioning on the circled noncolliders blocks the corresponding path segments. Source: Pearl (2009), Causality, Ch. 11, printed p. 336.* (figure not shown)

### Figure 11.3 (printed p. 336, PDF p. 6)
*Conditioning on $`p`$ opens the collider at $`t`$ on the path from $`s`$ to $`y`$. Source: Pearl (2009), Causality, Ch. 11, printed p. 336.* (figure not shown)

### Figure 11.4 (printed p. 339, PDF p. 9)
*A directed chain with the disturbances shown explicitly. Source: Pearl (2009), Causality, Ch. 11, printed p. 339.* (figure not shown)

### Figure 11.5 (printed p. 339, PDF p. 9)
*The chain with a measured descendant $`Z`$ of the intermediate node $`S_1`$. Source: Pearl (2009), Causality, Ch. 11, printed p. 339.* (figure not shown)

### Figure 11.6 (printed p. 341, PDF p. 11)
*A common cause $`C`$ and a downstream variable $`F`$ in the effect-estimation graph. Source: Pearl (2009), Causality, Ch. 11, printed p. 341.* (figure not shown)

### Figure 11.7 (printed p. 343, PDF p. 13)
*Two sketches of variables representing the treatment-specific outcomes for the separation argument. Source: Pearl (2009), Causality, Ch. 11, printed p. 343.* (figure not shown)

### Figure 11.8 (printed p. 345, PDF p. 15)
*One graph with two admissible sets and another with no admissible subset of the given covariates. Source: Pearl (2009), Causality, Ch. 11, printed p. 345.* (figure not shown)

### Figure 11.9 (printed p. 347, PDF p. 17)
*A competing model with an additional independence implication and different admissible sets. Source: Pearl (2009), Causality, Ch. 11, printed p. 347.* (figure not shown)

### Figures 11.10 and 11.11 (printed p. 353, PDF p. 23)
*The combined image shows the collider example above and the nondescendant $`S`$ example below. Source: Pearl (2009), Causality, Ch. 11, printed p. 353.* (figure not shown)

### Figure 11.12 (printed p. 354, PDF p. 24)
*The graph for the corrected Example 11.3.3. Source: Pearl (2009), Causality, Ch. 11, printed p. 354.* (figure not shown)

### Figure 11.13 (printed p. 356, PDF p. 26)
*The direct path $`c`$ and the mediated path with coefficients $`a`$ and $`b`$. Source: Pearl (2009), Causality, Ch. 11, printed p. 356.* (figure not shown)

### Figure 11.14 (printed p. 369, PDF p. 39)
*The homework model with a disturbance association on each adjacent pair. Source: Pearl (2009), Causality, Ch. 11, printed p. 369.* (figure not shown)

### Figure 11.15 (printed p. 372, PDF p. 42)
*Alternative linear diagrams for the covariance-fit discussion. Source: Pearl (2009), Causality, Ch. 11, printed p. 372.* (figure not shown)

### Figure 11.16(a) (printed p. 381, PDF p. 51)
*The tree when gender is known before the decision. Source: Pearl (2009), Causality, Ch. 11, printed p. 381.* (figure not shown)

### Figure 11.16(b) (printed p. 381, PDF p. 51)
*The tree for the blood-pressure story, with the original leaf labels. Source: Pearl (2009), Causality, Ch. 11, printed p. 381.* (figure not shown)

### Figure 11.16(c) (printed p. 381, PDF p. 51)
*The compressed tree for the blood-pressure story. Source: Pearl (2009), Causality, Ch. 11, printed p. 381.* (figure not shown)

### Figure 11.17 (printed p. 383, PDF p. 53)
*Different causal graphs for the decision and the variable $`F`$. Source: Pearl (2009), Causality, Ch. 11, printed p. 383.* (figure not shown)

### Figure 11.18 (printed p. 394, PDF p. 64)
*Three hypothetical worlds share exogenous variables. Source: Pearl (2009), Causality, Ch. 11, printed p. 394.* (figure not shown)

### Figure 11.19 (printed p. 394, PDF p. 64)
_The graph used to justify the counterfactual separation with $`W_{x^*}=W`$. Source: Pearl (2009), Causality, Ch. 11, printed p. 394._ (figure not shown)

## Limitations

- **Version and attribution.** The accompanying [July 2020 author errata](https://bayes.cs.ucla.edu/BOOK-09/causality2-errata-updated-july2020.pdf) gives Chapter 11 locators on errata PDF pp. 34–45. The local Cambridge file incorporates the virtual-collider wording (p. 339), the mediator-descendant footnote (p. 341), the Pearl–Paz sentence (p. 346), the Sjölander citation updates (pp. 351, 395), the revised longitudinal text and caption (pp. 352–354), the hiring example's locator to p. 131 (p. 357), and the additional citation in footnote 17 (p. 387). The final marks on errata p. 45 concern acknowledgments on p. 399. These comparisons establish local wording. The exact printing remains unconfirmed. The chapter presents Pearl's replies and assessments alongside distinct reader positions.
- **Sequential criterion and example reference.** The conclusion of the amended Example 11.3.3 on p. 353 points back to Figure 11.11, although the example begins with Figure 11.12 and its amended caption on p. 354 explicitly says both conditions hold. [Richardson and Robins (2013), working paper 128, §§4.2.1–4.2.4 and Appendix D.4](https://csss.uw.edu/research/working-papers/single-world-intervention-graphs-swigs-unification-counterfactual-and) analyze the Figure 11.12 graph and give a separate counterexample to the general graphical condition (3.62*) as stated. The draft uses the examples to explain conditioning and leaves the scope of any repaired general criterion to Chapter 4's separate conditions.
- **Strong ignorability.** Equation (11.4) displays the joint conditional independence. [Rosenbaum and Rubin's original definition (1983), §1.3](https://doi.org/10.1093/biomet/70.1.41), also requires $`0<P(X=1\mid Z)<1`$. The comparison in this draft distinguishes the printed independence claim from the support condition needed for adjustment.
- **Decision tree.** In Figure 11.16(a), use the caption's stratum-specific comparison. Several printed interior edge labels read $`0.6`$ even when the associated leaf values differ. In panel (b), the $`C,\neg HBP,E`$ leaf reads $`0.4`$. Multiplying its branch probabilities gives $`0.75\times 0.6=0.45`$. With the other success leaf $`0.25\times0.2=0.05`$, the total is $`0.5`$, matching panel (c).
- **Second equality on p. 397.** The Cambridge PDF and the July 2020 errata PDF p. 44 print $`P(y\mid x)`$ as the subtracted term in the expanded numerator. The first fraction on the line is consistent with the derivation. For the expanded form, $`P(y,x')=P(y\mid x')P(x')`$ and $`P(x')=1-P(x)`$ give $`P(y\mid x')+[P(y_{x'})-P(y\mid x')]/P(x)`$.
- **Scope of the bounds.** The numerical examples and sharpness statements are expressed in terms of population distributions. The experimental and observational inputs must describe the same target probabilities for the combination in Eqs. (11.41)–(11.43). Finite-sample inference and additional individual information are separate issues in Pearl's discussion (pp. 396–398).

## Connections

- [src-pearl-2009-causality-ch1-probabilities-graphs-causal-models](src-pearl-2009-causality-ch1-probabilities-graphs-causal-models.md) and [src-pearl-2009-causality-ch2-inferred-causation](src-pearl-2009-causality-ch2-inferred-causation.md) give the d-separation definitions and the statistical-time example revisited in §§11.1–11.2.
- [src-pearl-2009-causality-ch3-causal-diagrams-identification](src-pearl-2009-causality-ch3-causal-diagrams-identification.md) and [src-pearl-2009-causality-ch4-actions-plans-direct-effects](src-pearl-2009-causality-ch4-actions-plans-direct-effects.md) give the underlying adjustment, policy, and mediation formulas.
- [src-pearl-2009-causality-ch5-structural-models-social-science-economics](src-pearl-2009-causality-ch5-structural-models-social-science-economics.md), [src-pearl-2009-causality-ch6-simpsons-paradox-confounding](src-pearl-2009-causality-ch6-simpsons-paradox-confounding.md), and [src-pearl-2009-causality-ch7-structure-based-counterfactuals](src-pearl-2009-causality-ch7-structure-based-counterfactuals.md) develop the structural coefficient, decision, and counterfactual machinery.
- [src-pearl-2009-causality-ch8-imperfect-experiments](src-pearl-2009-causality-ch8-imperfect-experiments.md) and [src-pearl-2009-causality-ch9-probability-of-causation](src-pearl-2009-causality-ch9-probability-of-causation.md) contain the bounds and synthetic examples revisited in §§11.8–11.9.

## Common confusions

- A propensity-score balance result concerns $`X`$ and the measured $`S`$. Admissibility concerns equality of an adjustment functional and the target intervention distribution.
- A post-treatment measurement can be a nondescendant. Figure 11.11 distinguishes graph ancestry from measurement order.
- A decision tree with intervention-specific branch probabilities and a tree built from observation-only conditional probabilities can recommend different actions.
- For a linear SEM, equal fit can coexist with different intervention predictions. An effect in a particular graph depends on the stated exclusion and error restrictions.
- A probability such as $`P(Y_{x'}=y\mid X=x)`$ concerns the alternative outcome among the treated. PN additionally conditions on the factual outcome event.

## Quotes

> "The two conditions are compared in the following examples." (p. 352)

## Open Questions

- Which steps in the policy derivation still work when the interventional histories are only partially observed?
- Which additional restriction or measurement would distinguish the rival homework SEMs with the least experimental burden?
- In an application of Eq. (11.42), what evidence would justify treating the observed and experimental probabilities as referring to a common population?

## Personal Notes


<!--

- Q1 yes. Substantive claims follow the publisher chapter and the author errata, with named primary-source checks at the two attribution points in Limitations.
- Q2 yes. The algebra and tree arithmetic are labeled as derivations from the printed material. The wider sequential-criterion dispute is attributed to the source cited by Pearl in the revised example.
- Q3 yes. The terminology keeps identification, estimation, conditional independence, and the different counterfactual and interventional queries distinct.
- Q4 yes. Common confusions separates balancing, admissibility, timing, and causal relationships.
- Q5 yes. Checked Eqs. (11.28), (11.41)–(11.43), the 16 response types, decision-tree arithmetic, and p. 397's two expressions. The two arithmetic or algebraic discrepancies are located explicitly.
- Q6 yes. The scope of sequential and linear results, the support in adjustment formulas, and the population bounds are qualified.
- Q7 yes. Observational, interventional, and counterfactual quantities are distinguished, including in the material attributed to readers.
- Q8 yes. The live index check found no canonical status rows and did find draft rows using the same status-column pattern.
-->
