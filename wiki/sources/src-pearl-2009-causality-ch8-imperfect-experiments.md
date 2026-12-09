---
title: "Causality — Chapter 8: Imperfect experiments, bounding effects and counterfactuals"
type: source
tags: [IV, noncompliance, partial-identification, counterfactual, bayesian-inference]
created: 2026-11-25
last_updated: 2026-11-25
status: draft
sources: [pearl2009causalitymodelsreasoning]
citation_key: pearl2009causalitymodelsreasoning
study_design: textbook-chapter
paradigm: Pearl
doi: 10.1017/CBO9780511803161.010
edition: 2
chapter: 8
book_pages: [259, 282]
drafted_by: codex(unreported)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1017/CBO9780511803161.010](https://doi.org/10.1017/CBO9780511803161.010)

Judea Pearl, *Causality: Models, Reasoning, and Inference*, 2nd ed. (2009), Chapter 8. [Cambridge Core chapter](https://doi.org/10.1017/CBO9780511803161.010) lists pp. 259–282 and the online publication date of 5 March 2013. The local 24-page PDF has chapter content through printed p. 281, followed by a DOI-footer-only page. The [author's July 2020 errata](https://bayes.cs.ucla.edu/BOOK-09/causality2-errata-updated-july2020.pdf), PDF pp. 25–30, were compared against the local chapter.

## TL;DR

Randomized encouragement can bound the population effect of received treatment under noncompliance. Pearl converts the binary instrumental-variable model into 16 compliance-response classes, then uses linear programming to bound average effects and probabilities of benefit or harm for people with specified factual histories. The chapter also uses a Gibbs sampler to show how sample size and prior beliefs affect inference.

## Background

In an indirect experiment, assignment $`Z`$ changes the incentive to take treatment $`X`$, and individuals choose what they receive. Section 8.1 distinguishes the effect of assignment on outcome $`Y`$ from the population effect of setting $`X`$. It also discusses the IV-scaled effect among people whose treatment choice responds to assignment and the implications of changing incentives between a trial and a target policy (pp. 259–262).

## Methods

- **Population contrast.** Equation (8.4) defines $`\mathrm{ACE}(X\to Y)=P(y_1\mid do(x_1))-P(y_1\mid do(x_0))`$, the risk difference under two uniform treatment interventions. Equation (8.18) defines the effect of treatment on the treated (ETT), $`P(Y_{x_1}=y_1\mid x_1)-P(Y_{x_0}=y_1\mid x_1)`$ (pp. 263, 269).
- **Finite response types.** Index the pair of treatment values under $`z_0,z_1`$ by $`R_x=0,1,2,3`$, with pairs $`(0,0),(0,1),(1,0),(1,1)`$, respectively. These are never-takers, compliers, defiers and always-takers. Use the same order for the outcome pair under $`x_0,x_1`$, indexed by $`R_y`$ for never-recover, helped, hurt and always-recover. The pairs in Eqs. (8.6)–(8.7) define these classes. Write $`q_{jk}=P(R_x=j,R_y=k)`$ for the 16 joint weights (pp. 264–266).
- **Linear program.** Form the eight constraints $`p_{yx.z}=P(Y=y,X=x\mid Z=z)`$ by summing the $`q_{jk}`$ that yield each observed cell. Optimize $`\sum_j(q_{j1}-q_{j2})`$ over the resulting simplex slice, with nonnegative weights summing to one. The minimum and maximum give the sharp limits in Eqs. (8.14a–b). For the two intervention risks, optimize the corresponding sums over $`R_y`$ in Eqs. (8.8)–(8.9) separately (pp. 265–268).
- **Finite-sample analysis.** Given latent class proportions $`\boldsymbol v_R`$, the model treats subjects' classes as conditionally independent. With counts in eight observed cells and a 16-parameter Dirichlet prior, Gibbs sampling approximates the posterior of the treatment contrast or a counterfactual function of those weights (pp. 275–281).

## Identification

- **Assignment and exclusion.** The binary model has $`Z\to X\to Y`$, with $`U`$ a common cause of $`X`$ and $`Y`$. Random assignment gives $`Z\perp U`$ and the exclusion restriction confines the effect of assignment on $`Y`$ to the path through $`X`$. The setup assumes independent responses across subjects and allows dependent compliance and outcome types within subjects (pp. 261–265).
- **Natural bounds.** Let $`\Delta_Z=P(y_1\mid z_1)-P(y_1\mid z_0)`$. Equation (8.17) gives

```math
\Delta_Z-p_{10.1}-p_{01.0}\le \mathrm{ACE}(X\to Y)
\le \Delta_Z+p_{00.1}+p_{11.0}.
```

Their width is $`P(x_1\mid z_0)+P(x_0\mid z_1)`$. The sharp bounds can be narrower. The chapter gives the absence of defiers as a condition under which the natural bounds are optimal (pp. 267–269).
- **One-sided uptake.** Under the same IV model, with $`P(x_1\mid z_0)=0`$ and positive uptake in the encouraged arm, Eq. (8.20) identifies ETT as $`\Delta_Z/P(x_1\mid z_1)`$ (pp. 269–270).
- **Model compatibility.** Section 8.4 gives the instrumental inequality $`\max_x\sum_y\max_zP(y,x\mid z)\le 1`$ for discrete variables. A population violation refutes compatibility with the stated model. Monotone treatment choice further implies $`P(y,x_1\mid z_1)\ge P(y,x_1\mid z_0)`$ and $`P(y,x_0\mid z_0)\ge P(y,x_0\mid z_1)`$ for each $`y`$ (Eqs. (8.21)–(8.24), pp. 274–275).

## Results

- **Cholestyramine (337 subjects, pp. 270–271).** The rounded binary cells give an as-treated risk difference of $`0.662`$, an assignment risk difference of $`0.465`$, and natural population ACE bounds of $`[0.392,0.780]`$ for the chapter's 28-unit cholesterol-reduction threshold. With no uptake in the control arm, p. 271 prints ETT $`0.762`$ using denominator $`0.610`$. The two displayed uptake cells sum to $`0.612`$, which with the displayed numerator gives approximately $`0.760`$. ETT is a net risk difference among treated subjects. Interpreting it as the proportion helped requires a separate outcome-response assumption.
- **PeptAid (fictional example, pp. 271–273).** Observed ulcer risk is $`0.50`$ among consumers and $`0.26`$ among non-consumers. The population ACE is bounded by $`[-0.23,-0.15]`$. Among those who received a sample, consumed it and developed ulcers, the two separate counterfactual probabilities of remaining ulcer-free without assignment or without consumption each lie in $`[0.93,1.00]`$. The conditioning events are factual in both calculations.
- **Prior sensitivity (pp. 277–280).** Table 8.1 yields point identification at ACE $`0.55`$. The posterior concentrates around $`0.55`$ as simulated sample size rises under both priors. For the Lipid data, both posteriors concentrate within the rounded large-sample bounds $`[0.39,0.78]`$. For the vitamin A data, with death coded $`y_0`$ in the chapter, the survival ACE bounds are $`[-0.19,0.01]`$ and the posterior varies materially with the prior.
- **Joe's counterfactual (pp. 280–281).** For a control assignee who took the placebo and did not improve, the question is $`P(Y_{x_1}=y_1\mid z_0,x_0,y_0)`$. Applying Eqs. (8.6)–(8.7) to these facts restricts eligibility to $`(R_x,R_y)=(0,0),(0,1),(1,0),(1,1)`$. The numerator is $`v_{01}+v_{11}`$. These four classes imply the denominator $`v_{00}+v_{01}+v_{10}+v_{11}`$, whereas p. 280 prints $`v_{01}+v_{02}+v_{11}+v_{12}`$. The chapter's reported large-sample bounds are $`[0.51,0.86]`$. Optimizing over the Table 8.2 cells for the eligibility classes above reproduces those bounds to two decimal places.

### Observed inputs to the finite-sample examples

Tables 8.1 (p. 278) and 8.2 (p. 279), grouped by joint values of assignment, receipt and response. The first data column is a joint probability and the last two are counts.

| $`z`$ | $`x`$ | $`y`$ | Table 8.1 $`P(x,y,z)`$ | Table 8.2 Lipid | Table 8.2 vitamin A |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0.275 | 158 | 74 |
| 0 | 0 | 1 | 0.0 | 14 | 11,514 |
| 0 | 1 | 0 | 0.225 | 0 | 0 |
| 0 | 1 | 1 | 0.0 | 0 | 0 |
| 1 | 0 | 0 | 0.225 | 52 | 34 |
| 1 | 0 | 1 | 0.0 | 12 | 2,385 |
| 1 | 1 | 0 | 0.0 | 23 | 12 |
| 1 | 1 | 1 | 0.275 | 78 | 9,663 |

## Figures

Figure labels and captions were checked against the publisher PDF and are paraphrased here. Docling assigned Table 8.2 to the combined crop of that table and Figure 8.7 by page adjacency. The publisher label identifies the histogram in that crop. Both tables are transcribed in Results.

### Figure 8.1 (printed p. 262, PDF p. 4)

*[Figure omitted from the reader edition; see the original source.]* Figure 8.1

Causal graph of randomized assignment, received treatment and response under partial compliance. Source: Pearl (2009), p. 262.

### Figure 8.2 (printed p. 264, PDF p. 6)

*[Figure omitted from the reader edition; see the original source.]* Figure 8.2

Four equivalence classes of the latent factors, one for each binary response mapping. Source: Pearl (2009), p. 264.

### Figure 8.3 (printed p. 266, PDF p. 8)

*[Figure omitted from the reader edition; see the original source.]* Figure 8.3

Equivalent graph using the finite-state response variables. Source: Pearl (2009), p. 266.

### Figure 8.4 (printed p. 276, PDF p. 18)

*[Figure omitted from the reader edition; see the original source.]* Figure 8.4

Bayesian graph linking the shared class proportions, individual records and population treatment effect. Source: Pearl (2009), p. 276.

### Figure 8.5 (printed p. 277, PDF p. 19)

*[Figure omitted from the reader edition; see the original source.]* Figure 8.5

Induced prior distributions of ACE under the flat and skewed class-weight priors. Source: Pearl (2009), p. 277.

### Figure 8.6 (printed p. 278, PDF p. 20)

*[Figure omitted from the reader edition; see the original source.]* Figure 8.6

ACE posteriors for 10, 100, 1,000 and 10,000 subjects under the flat prior (a–d) and skewed prior (e–h). Source: Pearl (2009), p. 278.

### Figure 8.7 (printed p. 279, PDF p. 21)

*[Figure omitted from the reader edition; see the original source.]* Figure 8.7

Lipid-study posteriors under the flat (a) and skewed (b) priors. This raw crop includes Table 8.2 above the plot. Source: Pearl (2009), p. 279.

### Figure 8.8 (printed p. 279, PDF p. 21)

*[Figure omitted from the reader edition; see the original source.]* Figure 8.8

Vitamin A posteriors under the flat (a) and skewed (b) priors. Source: Pearl (2009), p. 279.

### Figure 8.9 (printed p. 280, PDF p. 22)

*[Figure omitted from the reader edition; see the original source.]* Figure 8.9

Prior (a–b) and posterior (c–d) distributions for Joe's counterfactual query. The flat prior is on the left. Source: Pearl (2009), p. 280.

## Limitations

- The width of an identified set can persist with an arbitrarily large sample. The bounds use the population $`P(y,x\mid z)`$, with finite-sample uncertainty requiring its own analysis (pp. 259, 263 n. 2, 270 n. 5).
- Compatibility tests can rule out a proposed instrument in this model. Passing them leaves the identifying assumptions to substantive justification. The monotonicity restriction on $`R_x`$ is additional to the model used to derive the unrestricted bounds (pp. 268 n. 4, 274–275).
- The finite-sample illustrations depend on the prior over joint class weights. The displayed Gibbs output is summarized at the level of the chapter's stated contrasts and bounds (pp. 275–281).
- The local PDF incorporates the errata's $`p_{11.0}+p_{00.0}`$ term in Eq. (8.14b), $`1-p_{01.1}`$ as the second candidate upper bound in Eq. (8.16), lowercase $`z_1`$ on p. 269 and the ACE labels on pp. 271–272. The response-type formula on p. 280 and the ETT arithmetic on p. 271 are addressed explicitly above.

## Connections

- [src-pearl-2009-causality-ch3-causal-diagrams-identification](src-pearl-2009-causality-ch3-causal-diagrams-identification.md) provides the nonidentification example and truncated factorization used in Section 8.2.
- [src-pearl-2009-causality-ch7-structure-based-counterfactuals](src-pearl-2009-causality-ch7-structure-based-counterfactuals.md) supplies the structural counterfactual notation and instrument definition used here.
- [instrumental-variable-estimation](../methods/instrumental-variable-estimation.md) discusses the IV-scaled contrast related to Section 8.1.2.
- [ate-vs-att-vs-ato](../comparisons/ate-vs-att-vs-ato.md) distinguishes the populations underlying the ACE and ETT contrasts.

## Common confusions

- **Assignment, treatment and receipt.** ITT compares outcomes by randomized $`Z`$. ACE evaluates interventions on $`X`$. An as-treated contrast groups observed outcomes by $`X`$ and can reflect selection into treatment.
- **ETT and the complier effect.** ETT averages over the factually treated. A complier effect averages over a response type defined by two potential receipt values. Under the chapter's one-sided uptake setting, treated subjects come from the complier class.
- **Treatment effect and counterfactual attribution.** Population ACE averages over the study population. The PeptAid counterfactuals condition on users with an observed ulcer who received the sample.
- **Identification and posterior precision.** Sharp bounds reflect model compatibility with population observables. A posterior also uses a prior and the finite data.

## Quotes

> "The width of the sharp bounds in (8.14ab) can be substantially narrower, though." — p. 269

## Personal Notes

## Open Questions

- The author errata entries on pp. 267–272 concern the sign, index, assignment symbol and ACE labels. The p. 271 ratio also uses $`0.610`$ while the displayed uptake cells sum to $`0.612`$. Confirm the intended reporting precision if using the ETT numerically. The Table 8.2 counts give $`0.758`$ when used directly in Eq. (8.20).
- Check how the denominator discrepancy on p. 280 relates to the implementation behind Figure 8.9. The printed class list, the recomputed large-sample bounds and the ratio implied by those classes agree. The sampler code underlying the figure was not inspected.

<details>
<summary>AI ingest self-check</summary>

- Q1 yes. Chapter statements have page, equation, figure or table locators.
- Q2 yes. Calculations from the displayed cells and class mappings are marked as derived.
- Q3 yes. Assignment, treatment, receipt, estimand and identification terms follow the vault distinctions.
- Q4 yes. The page distinguishes the assignment effect, as-treated association, ACE, ETT and complier contrast.
- Q5 yes. Printed values and the two table transcriptions were checked, with numerical discrepancies identified and the derived checks distinguished from the printed values.
- Q6 yes. The model restrictions and one-sided uptake condition accompany their respective conclusions.
- Q7 yes. Descriptive comparisons and causal contrasts preserve their respective interpretation.
- Q8 yes. The live index lists no canonical pages.

</details>
