---
title: "Causality — Chapter 7: The logic of structure-based counterfactuals"
type: source
tags: [counterfactual, structural-models, intervention, identification, front-door, exogeneity, IV]
created: 2026-11-24
last_updated: 2026-11-24
status: draft
sources: [pearl2009causalitymodelsreasoning]
citation_key: pearl2009causalitymodelsreasoning
study_design: textbook-chapter
paradigm: Pearl
doi: 10.1017/CBO9780511803161.009
edition: 2
chapter: 7
book_pages: [201, 258]
drafted_by: codex(unreported)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1017/CBO9780511803161.009](https://doi.org/10.1017/CBO9780511803161.009)

# Causality — Chapter 7: The logic of structure-based counterfactuals

## TL;DR

Pearl defines the response to setting $`X=x`$ as the solution of a structural model after replacing the mechanisms for $`X`$ with that setting. The same background state $`u`$ indexes the factual and modified models. When a query contains factual evidence, first update $`P(u)`$ using that evidence, then modify the mechanisms and evaluate the outcome under the resulting submodel. The chapter uses this semantics to derive counterfactual axioms and rederive the front-door identification formula.

## Background

This chapter of the second edition (2009) develops the structural semantics introduced in Chapters 1 and 3. Cambridge Core lists pp. 201–258 and an online publication date of 5 March 2013. In the local PDF, printed pp. 201–257 contain chapter text and the final PDF page contains only the DOI footer. Page references below use printed pages unless marked as PDF pages. The separate author errata (updated 27 July 2020) provide the comparison for the corrected readings noted below.

## Methods

- **Model and intervention (§7.1.1, Definitions 7.1.1–7.1.6).** $`M=\langle U,V,F\rangle`$ specifies background variables $`U`$, endogenous variables $`V`$, and mechanisms $`v_i=f_i(pa_i,u_i)`$. The chapter's structural model has a unique solution $`V(u)`$. The submodel $`M_x`$ replaces the mechanisms of $`X`$ with the constants $`X=x`$ while retaining the other mechanisms. $`Y_x(u)`$ is the solution for $`Y`$ in $`M_x`$, and $`Y_x(u)=y`$ interprets the corresponding counterfactual at $`u`$. A distribution $`P(u)`$ induces the factual and counterfactual distributions. A joint event such as $`(Y_x=y,Y_{x'}=y')`$ integrates over the common $`U`$ even when its two responses cannot be observed together (§7.1.1, Eq. (7.5)).
- **Abduction, action and prediction (§7.1.1, Theorem 7.1.7).** With evidence $`e`$, obtain $`P(u\mid e)`$ from $`M`$, form $`M_x`$, and evaluate $`P(Y_x=y\mid e)`$ by averaging the response in $`M_x`$ over $`P(u\mid e)`$. The evidence and the intervention occupy separate steps. The antecedent $`X=x`$ changes the structural equations.
- **Twin networks (§7.1.4).** Build a factual and a hypothetical copy of the endogenous variables with shared background variables. Apply the intervention in the hypothetical copy and condition on evidence in the factual copy. In Figure 7.3, with independent disturbances and the chain $`X\to Z\to Y`$, the factual mediator $`Z`$ is a collider between $`X`$ and $`U_Z`$. Conditioning on $`Z`$ opens a path from $`X`$ to $`Y_x`$ through the shared disturbance and can induce dependence. The twin graph separates $`X`$ and $`Y_x`$ marginally.
- **Axioms (§7.3.1).** Composition gives $`W_x(u)=w\Rightarrow Y_{xw}(u)=Y_x(u)`$. Taking the initial action to be null gives consistency, $`X(u)=x\Rightarrow Y(u)=Y_x(u)`$ (Corollary 7.3.2). Effectiveness gives $`X_{xw}(u)=x`$. Reversibility gives $`Y_{xw}(u)=y,\ W_{xy}(u)=w\Rightarrow Y_x(u)=y`$. Theorem 7.3.3 states soundness in the chapter's structural semantics. Theorems 7.3.5–7.3.6 state completeness with recursiveness or with reversibility, respectively, in the model classes discussed there. Existence and uniqueness appear as Properties 4–5. Note 15 distinguishes the original recursive result with a given ordering from the result using the acyclicity condition (7.24).

## Identification

- A model can specify $`P(Y_x=y\mid e)`$ even when observations cannot identify it. The chapter distinguishes causal effects obtainable from the graph and an observed distribution in suitable cases from unit-specific queries that can require functional information (§§7.1.2–7.1.4, 7.2.3).
- **Front-door example (§7.3.2, Figure 7.5).** In the example, smoking $`X`$ affects cancer $`Y`$ through tar $`Z`$. The background variable $`U_1`$ is common to $`X`$ and $`Y`$, and $`U_2`$, the disturbance for $`Z`$, is independent of $`U_1`$. Under the specified mechanisms, the exclusion restriction gives $`Y_{zx}(u)=Y_z(u)`$, and the disturbance restriction gives $`Z_x\perp (Y_z,X)`$ (Eqs. (7.29)–(7.30)). These restrictions and composition yield $`P(Z_x=z)=P(z\mid x)`$ and $`P(Y_z=y)=\sum_{x'}P(y\mid z,x')P(x')`$. In Eq. (7.35), $`Y_x(u)=Y_{x z_x}(u)=Y_{z_x}(u)`$, where $`z_x=Z_x(u)`$. Consequently, Eq. (7.37) is

```math
P(Y_x=y)=\sum_z P(z\mid x)\sum_{x'}P(y\mid z,x')P(x').
```

This is the observational functional for the interventional distribution in this model, also obtained by do-calculus in §3.4.3. The structural assumptions are part of the example.
- **Exogeneity (§7.4.5, pp. 246–247).** The empirical criterion is $`P(Y_x=y)=P(y\mid x)`$, equivalently $`P(Y=y\mid do(x))=P(y\mid x)`$ (Eqs. (7.45)–(7.46)). The corrected text gives $`Y_x\perp X`$ as sufficient for that equality and qualifies the converse. Pearl's graphical criterion implies the error-based criterion, which implies empirical exogeneity. The error-based criterion concerns error terms influencing $`Y`$ when $`X`$ is held constant. The graphical criterion concerns blocked back-door paths, with the common-ancestor qualification in note 28.
- **Instruments (§7.4.5, Definition 7.4.1).** For a covariate stratum $`S=s`$ unaffected by $`X`$, the counterfactual version combines $`Z\perp Y_x\mid S=s`$ with $`Z\not\perp X\mid S=s`$. The graphical version requires separation of $`Z`$ from $`Y`$ given $`S`$ in $`G_{\underline X}`$ and lack of separation from $`X`$ given $`S`$ in $`G`$. The first graph deletes arrows emanating from $`X`$. Figure 7.8(c) illustrates the chapter's dependence-based relevance criterion in a model without a causal effect of $`Z`$ on $`X`$ (note 29). This is a definition relative to a total effect, with no general point-identification claim for nonlinear models.

## Results

- **Policy example (§7.2.1, Eqs. (7.13), (7.14), (7.17)).** With household demand $`Q`$, price $`P`$, income $`I=i`$, wage $`W=w`$ and demand disturbance $`U_1`$, holding price at $`p_0`$ gives $`b_1p_0+d_1i+E(U_1\mid i)`$. Predicting from an observed $`p_0,i,w`$ gives $`b_1p_0+d_1i+E(U_1\mid p_0,i,w)`$. Setting price to $`p_1`$ for the scenario with observed $`p_0,i,w`$ gives $`b_1p_1+d_1i+E(U_1\mid p_0,i,w)`$. The last two answers share the posterior disturbance mean. The intervention changes the structural price term. The publisher PDF has $`q`$ on the left of Eq. (7.11), consistent with the demand mechanism in Eq. (7.9). The page reproduced in the errata (PDF p. 20) has $`p`$ in that position.
- **Causal ordering and relevance (§§7.2.5, 7.3.3).** Given the background/endogenous partition, Simon's ordering can assign a distinct output to each symmetric mechanism when the equation-to-variable matching is unique. Simultaneous blocks can retain mutual ordering ambiguity, as with price and demand in Figure 7.4. Definition 7.3.7 tests causal irrelevance across background states and further fixed-variable submodels. In Figure 7.6, $`W=X`$ in the unmodified equations, so changing $`X`$ alone leaves $`Y=U_2`$. Holding $`W`$ fixed can expose the dependence of $`Y`$ on $`X`$.
- **Alternative semantics (§§7.4.1–7.4.4).** Lewis's closest-world evaluation selects worlds by a similarity ordering. Pearl gives a structural interpretation of proximity via local changes to mechanisms and compares the axiom systems for recursive models. Section 7.4.3 describes imaging as a statewise transfer that preserves mixtures, whereas ordinary conditioning rescales the mass of surviving states. Section 7.4.4 relates structural and potential-outcome statements by their semantics and expressiveness in the recursive setting, while distinguishing the ways each formulation represents assumptions. The discussion of nonrecursive models requires care about reversibility and the available language.
- **Structural versus probabilistic causality (§7.5).** Pearl critiques deriving causal direction from probability raising and temporal precedence, with attention to the causal judgments used to select a background context, the role of unmeasured variables, and the difference between a population effect and an explanation for a particular event (§§7.5.1–7.5.5).

## Figures

> The figures of this book are not shown in this public edition, out of respect for the copyright of its authors and publisher. The captions are kept, and the figures can be seen in [the book itself](https://doi.org/10.1017/CBO9780511803161.009).

Eight figure crops were checked against the publisher PDF. Display labels and captions follow the printed pages. The Figure 7.7 caption is paraphrased.

### Figure 7.1 (printed p. 207, PDF p. 7)

Causal relationships in the example of the two-man firing squad. (figure not shown)

### Figure 7.2 (printed p. 213, PDF p. 13)

Twin network representation of the firing squad. (figure not shown)

### Figure 7.3 (printed p. 214, PDF p. 14)

Twin network representation of the counterfactual $`Y_x`$ in the model $`X\to Z\to Y`$. (figure not shown)

### Figure 7.4 (printed p. 215, PDF p. 15)

Causal diagram illustrating the relationship between price ($`P`$) and demand ($`Q`$). (figure not shown)

### Figure 7.5 (printed p. 232, PDF p. 32)

Causal diagram illustrating the effect of smoking on lung cancer. (figure not shown)

### Figure 7.6 (printed p. 236, PDF p. 36)

Example of a causal model that requires the examination of submodels to determine causal relevance. (figure not shown)

### Figure 7.7 (printed p. 239, PDF p. 39)

Graphical representation of Lewis's closest-world semantics. Each circular region corresponds to a set of worlds that are equally similar to $`w`$. The shaded region represents the set of closest $`A`$-worlds. In those worlds $`B`$ holds, so the counterfactual is true in $`w`$. (figure not shown)

### Figure 7.8 (printed p. 248, PDF p. 48)

$`Z`$ is a proper instrumental variable in the models of (a), (b), and (c), since it satisfies $`Z\perp U_Y`$. It is not an instrument in (d) because it is correlated with $`W`$, which influences $`Y`$. (figure not shown)

## Limitations

- The main semantics use local replacements by constants and a uniquely solved submodel. Conditional actions are referenced in §4.2, and disjunctive actions are set aside in §7.1.1. For models with feedback or multiple solutions, the scope of the statements in §§7.3–7.4 depends on their model class and counterfactual language.
- A predictive reading of a counterfactual relies on retaining the relevant mechanisms and factual boundary conditions. A repeat of the action in a new background state can answer a different question (§7.2.2).
- Local edition check against author errata PDF pp. 19–24. The Cambridge chapter already uses the structural model heading, $`q`$ in (7.11), effectiveness and composition in the closing sentence on p. 231, lowercase $`x`$ in (7.35), and the corrected direction and terminology of the exogeneity criteria on pp. 246–247. The exact printing of this chapter PDF is unassigned.

## Connections

- [src-pearl-2009-causality-ch3-causal-diagrams-identification](src-pearl-2009-causality-ch3-causal-diagrams-identification.md) presents the graphical derivation of the front-door formula repeated here with counterfactual syntax.
- [src-pearl-2009-causality-ch5-structural-models-social-science-economics](src-pearl-2009-causality-ch5-structural-models-social-science-economics.md) develops the structural economics setting and the error-based exogeneity discussion extended here.
- [src-pearl-2009-causality-ch6-simpsons-paradox-confounding](src-pearl-2009-causality-ch6-simpsons-paradox-confounding.md) distinguishes stable graphical conditions from distribution-specific no-confounding. Section 7.4.5 uses its Figure 6.4 in discussing the exogeneity hierarchy.
- [consistency](../assumptions/consistency.md) connects Corollary 7.3.2 with the factual-outcome linkage in potential-outcome notation.
- [instrumental-variable-estimation](../methods/instrumental-variable-estimation.md) provides the adjacent estimation topic. Section 7.4.5 of this chapter compares criteria for an instrument.

## Common confusions

- **Conditioning, intervening and conditioning a counterfactual.** An observation updates beliefs about the factual model. An intervention changes specified mechanisms. A conditional counterfactual uses the factual evidence to update the background distribution and evaluates the hypothetical response under that distribution.
- **Model semantics and identification.** A shared $`U`$ gives a model-level joint distribution for incompatible responses. Identification asks whether the available distributions and assumptions determine a unique value.
- **Outcome consistency and exchangeability.** Consistency links the actual outcome to the potential outcome under the actual setting. Independence between the potential response and the observed exposure can supply the empirical exogeneity equality.
- **Instrument definition and effect estimation.** Definition 7.4.1 states the chapter's criteria for an instrument. An estimand and identifying restrictions for its value require their own specification.

## Quotes

> "A causal world is a pair $`(M,u)`$, where $`M`$ is a causal model and $`u`$ is a particular realization of the background variables $`U`$." (Definition 7.1.8, p. 207)

## Open Questions

- On p. 236 the prose immediately below Figure 7.6 says that $`Y`$ follows $`X`$ while giving $`Y_{x=0}(u)=Y_{x=1}(u)=u_2`$. The displayed equations and p. 237 support the cancellation reading above. Check the prose and the use of $`Z`$ in this paragraph when auditing.
- Check the precise axiom and language scope of the completeness claims in Theorems 7.3.5–7.3.6 and the comparison with closest-world semantics in §7.4.2. Keep these distinct from the question of whether a particular finite derivation succeeds.

## Personal Notes

<!--
## __ingest_review
- Q1 yes. Definitions and assertions have local chapter, equation or author errata locators.
- Q2 yes. The policy and smoking examples retain their textbook premises. Open questions label source discrepancies.
- Q3 yes. Counterfactual versus interventional, identification versus estimation, and instrument versus exposure checked.
- Q4 yes. Consistency, exchangeability, intervention, evidence and identification are distinguished.
- Q5 yes. Verified section numbers, printed and PDF page locators, front-door functional and policy terms.
- Q6 yes. Retained the unique-solution scope, stratum conditions and the corrected exogeneity implication.
- Q7 yes. The observational prediction and the two intervention-dependent price queries retain their separate meanings.
- Q8 yes. The current index search found no canonical-status rows.
-->
