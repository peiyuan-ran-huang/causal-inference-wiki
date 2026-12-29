---
title: "Causality — Chapter 9: Probability of causation, interpretation and identification"
type: source
tags: [counterfactuals, attribution, identification, monotonicity, confounding]
created: 2026-11-25
last_updated: 2026-12-29
status: draft
sources: [pearl2009causalitymodelsreasoning]
citation_key: pearl2009causalitymodelsreasoning
study_design: textbook-chapter
paradigm: Pearl
doi: 10.1017/CBO9780511803161.011
isbn: "9780521895606"
url: https://doi.org/10.1017/CBO9780511803161.011
book_edition: 2
chapter: 9
book_pages: [283, 308]
drafted_by: codex(unreported)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1017/CBO9780511803161.011](https://doi.org/10.1017/CBO9780511803161.011)

# Causality — Chapter 9: Probability of causation, interpretation and identification

## TL;DR

Pearl defines three probabilities of causation for binary exposure and outcome. PN concerns a factual exposed case, PS a factual unexposed noncase, and PNS the prevalence of the response type for which exposure changes the outcome from absent to present. Unit-level monotonicity gives point identification when the requisite intervention risks are available. With confounded exposure, PN and PS also use factual outcome and exposure frequencies in the target population. Without monotonicity, joint-response bounds can still be informative, including when intervention and observational data can be combined (§§9.2–9.3).

## Background

Judea Pearl, *Causality: Models, Reasoning, and Inference*, second edition (Cambridge University Press, 2009), Chapter 9, pp. 283–308. The [Cambridge Core record](https://www.cambridge.org/core/books/abs/causality/probability-of-causation-interpretation-and-identification/F1E6BA6F1148AA111FD3340BD2A9447E) dates online publication to 5 March 2013. The chapter draws on Chapter 7's structural counterfactual semantics and Chapter 8's distinction between population effects and retrospective queries. Its epidemiologic attribution examples concern occurrence within a specified period (§9.1, p. 284, n. 2).

The local Cambridge PDF is read alongside the [author's second-edition errata](https://bayes.cs.ucla.edu/BOOK-09/causality2-errata-updated-july2020.pdf), PDF pp. 31–33, corresponding to printed pp. 299, 304 and 308. The local p. 299 uses the revised question heading, p. 304 uses the ratio in Eq. (9.22), and p. 308 prints approximation symbols for the match and oxygen probabilities. These checks establish the local reading at those points. The exact printing is unconfirmed.

## Methods

Write $`Y_1,Y_0`$ for the binary outcomes under setting $`X=1,0`$. Write $`r_a=P(Y_a=1)`$ and $`o_a=P(Y=1\mid X=a)`$. Under consistency, the realized outcome equals $`Y_X`$.

| Quantity | Counterfactual target | Factual reference group |
| --- | --- | --- |
| PN | $`P(Y_0=0\mid X=1,Y=1)`$ | Exposed cases |
| PS | $`P(Y_1=1\mid X=0,Y=0)`$ | Unexposed noncases |
| PNS | $`P(Y_1=1,Y_0=0)`$ | Target population |

Definitions 9.2.1–9.2.3 and Eqs. (9.1)–(9.3), p. 286. PN and PS require positive probabilities for their respective conditioning events. Consistency partitions the $`(Y_0,Y_1)=(0,1)`$ response type by actual exposure, giving $`\mathrm{PNS}=P(X=1,Y=1)\mathrm{PN}+P(X=0,Y=0)\mathrm{PS}`$ (Lemma 9.2.6, Eq. (9.5)). Lemmas 9.2.7–9.2.8 use the stated joint independence conditions to establish invariance of PN to an added downstream inhibitor and of PS to an added alternative cause.

## Identification

- **Exogeneity and bounds (pp. 289–291).** Definition 9.2.9 uses joint exogeneity $`(Y_0,Y_1)\perp X`$. For bounds on PNS, identifying the two intervention margins suffices. Theorem 9.2.10 applies the intersection bounds to obtain $`\max(0,r_1-r_0)\leq\mathrm{PNS}\leq\min(r_1,1-r_0)`$. When $`r_a=o_a`$ these are Eq. (9.9). Joint exogeneity additionally gives $`\mathrm{PN}=\mathrm{PNS}/o_1`$ and $`\mathrm{PS}=\mathrm{PNS}/(1-o_0)`$, Eqs. (9.11)–(9.12). The corresponding within-experiment PN range is sharp, Eq. (9.14).
- **Exogeneity and monotonicity (pp. 291–293).** In Definition 9.2.13, $`Y_1\geq Y_0`$ for every background state excludes the $`(1,0)`$ response type, in the order $`(Y_0,Y_1)`$. With exogeneity, Theorem 9.2.14 identifies $`\mathrm{PNS}=o_1-o_0`$, $`\mathrm{PN}=1-o_0/o_1`$ (the excess risk ratio, ERR), and $`\mathrm{PS}=(o_1-o_0)/(1-o_0)`$. The two marginal counterfactual independences suffice here under monotonicity (p. 291, n. 7).
- **Monotonicity with potentially confounded exposure (pp. 293–296).** Theorem 9.2.15 combines target factual frequencies with identified target intervention risks:

```math
\mathrm{PNS}=r_1-r_0,\qquad
\mathrm{PN}=\frac{P(Y=1)-r_0}{P(X=1,Y=1)},\qquad
\mathrm{PS}=\frac{r_1-P(Y=1)}{P(X=0,Y=0)}.
```

Equation (9.31) rewrites PN as $`\mathrm{ERR}+(o_0-r_0)/P(X=1,Y=1)`$ whenever the ERR is defined. Covariate adjustment in a suitable graph or external experimental risks for the same target may supply $`r_a`$. Without monotonicity the three expressions in Eqs. (9.28)–(9.30) are lower bounds, which can be tightened in combination with other constraints.
- **Compatibility (p. 294).** Under monotonicity, $`r_1\geq P(Y=1)\geq r_0`$ (Eq. (9.32)). Consistency also entails $`r_0\geq P(X=0,Y=1)`$ and $`1-r_1\geq P(X=1,Y=0)`$ (Eq. (9.33)). An incompatibility flags the assumptions jointly when trial risks and target observational frequencies are combined. The formulas use same-population probabilities, so disagreement can also reflect different populations or sampling variability (§9.3.4).
- **Known mechanisms and local invertibility (pp. 304–307).** In a Markovian model with known structural functions and unobserved background variables, group the local background states by their induced parent-to-child response function. The conditional probabilities yield $`\mathbf p=R\mathbf q`$ with one column per response function. Local invertibility requires a unique probability vector $`\mathbf q`$ in each family given the conditional distributions and $`\sum_s q(s)=1`$. Theorem 9.4.2 identifies every counterfactual probability in that model when this condition holds. A homogeneous noisy OR or noisy AND family is an example in the chapter. The mixed AND/OR example remains rank deficient even though it is monotonic. The following parity example illustrates how a nonmonotonic mechanism can be locally invertible.

## Results

- **Fair coin (§9.3.1).** When a win requires a correct guess, PN and PS are 1 and PNS is $`0.5`$. A payoff rule that ignores the bet and follows the coin can match the observed and interventional risks, all $`0.5`$, with all three probabilities of causation equal to zero. The two models disagree on the joint counterfactual response while agreeing on the available risks.
- **Two-path example (§9.3.2).** The fully specified mechanism gives PN $`=0`$, PS $`=1`$ and PNS $`=1/2`$ for the exposure labeled $`x`$. The alternative causal path precludes necessity in the observed exposed outcome stratum. Formula (9.39) assigns the $`(0,1)`$ response to $`U=\mathrm{false}`$, which also follows from Eqs. (9.37)–(9.38). The sentence immediately before (9.39) instead says $`U=\mathrm{true}`$.
- **Radiation and leukemia (§9.3.3).** Under exogeneity and no prevention, the book reports PNS $`=0.0001625`$, PN $`=0.37462`$, and PS $`=0.0001625`$ (Eqs. (9.45)–(9.47)). Direct substitution of the printed counts gives about $`0.00016270976`$, $`0.37510023831`$, and $`0.00016275388`$, respectively. The table is an illustration reconstructed from person-year data with a ten-year observation period (p. 299, n. 10). The adjusted model in Fig. 9.2 uses the standardized intervention risks in Eq. (9.48) when $`W`$ suffices to control confounding. In the disjunctive model in Eq. (9.44), PS refers to susceptibility among unexposed noncases. With $`X`$ jointly independent of the enabling factor $`Q`$ and other causes $`U`$, PS equals $`P(Q=1\mid U=0)`$. Equality to marginal $`P(Q=1)`$ requires an additional restriction, such as independence of $`Q`$ and $`U`$.

**Table 9.1 (p. 299).** Counts supplied in the chapter illustration.

| Outcome | High exposure | Low exposure |
| --- | ---: | ---: |
| Deaths | 30 | 16 |
| Survivals | 69,130 | 59,010 |

- **Hypothetical drug attribution (§9.3.4).** The trial gives $`r_1=0.016`$, $`r_0=0.014`$. The observational sample gives $`P(Y=1)=0.015`$ and $`P(X=1,Y=1)=0.001`$. Treated as compatible same-population probabilities, they imply PN $`\geq 1.00`$, so the bound collapses to 1 without assuming monotonicity (Eq. (9.53)). The experimental ERR is $`0.125`$ (Eq. (9.54)), a different quantity. The example treats the numbers as exact for illustration.

**Table 9.2 (p. 302).** Hypothetical experimental and nonexperimental counts.

| Outcome | Experimental exposed | Experimental unexposed | Nonexperimental exposed | Nonexperimental unexposed |
| --- | ---: | ---: | ---: | ---: |
| Deaths | 16 | 14 | 2 | 28 |
| Survivals | 984 | 986 | 998 | 972 |

**Table 9.3 (p. 304).** PN for a nonexperimental event by assumptions and available data. The data-column dash denotes a vacuous $`[0,1]`$ bound in the chapter's summary.

| Exogeneity | Monotonicity | Additional condition | Experimental | Observational | Combined |
| --- | --- | --- | --- | --- | --- |
| Yes | Yes | | ERR | ERR | ERR |
| Yes | No | | Bounds | Bounds | Bounds |
| No | Yes | Covariate control | — | Corrected ERR | Corrected ERR |
| No | Yes | — | — | — | Corrected ERR |
| No | No | — | — | — | Bounds |

ERR here is $`1-P(Y=1\mid X=0)/P(Y=1\mid X=1)`$, as in Eq. (9.22) and the local table note. Corrected ERR is Eq. (9.31).

## Figures

> The figures of this book are not shown in this public edition, out of respect for the copyright of its authors and publisher. The captions are kept, and the figures can be seen in [the book itself](https://doi.org/10.1017/CBO9780511803161.011).

Both raw crops were checked against the Cambridge PDF. All three tables are transcribed in Results.

### Figure 9.1 (printed p. 298, PDF p. 16)

*The two-path structural example used to distinguish necessity from sufficiency. Source: Pearl (2009), Causality, Chapter 9, p. 298.* (figure not shown)

### Figure 9.2 (printed p. 301, PDF p. 19)

*Structural model of radiation and leukemia with enabling factors, other causes and the common factors W. Source: Pearl (2009), Causality, Chapter 9, p. 301.* (figure not shown)

## Limitations

- Randomization identifies intervention margins under the trial assumptions. The coin example shows why those margins and the exposure–outcome distribution can still leave the probabilities of causation unidentified. Unit-level no prevention is a substantive constraint on the whole response to exposure. Marginal risk ordering alone leaves the joint response underdetermined.
- Table 9.3 summarizes identification and bounds at the population level. The combined-data example does not quantify uncertainty from estimating risks or transporting trial effects. Satisfying the compatibility inequalities leaves open whether the underlying model is monotonic.
- In the mixed AND/OR example on p. 306, the text counts six response functions. Enumerating the displayed formula gives five: constant false, AND, each parent alone, and OR. All give zero at the all-zero input. The augmented matrix has rank four, so the displayed mechanism still illustrates noninvertibility. The parity display on the same page omits operands appearing in the following piecewise formula. The summary above follows the piecewise parity description.

## Connections

- [src-pearl-2009-causality-ch7-structure-based-counterfactuals](src-pearl-2009-causality-ch7-structure-based-counterfactuals.md) (extends) the structural interpretation of counterfactuals by defining probabilities conditional on observed exposure and outcome.
- [src-pearl-2009-causality-ch8-imperfect-experiments](src-pearl-2009-causality-ch8-imperfect-experiments.md) (extends) the distinction between average effects and retrospective queries, and reuses the response-function representation.
- [src-pearl-2009-causality-ch3-causal-diagrams-identification](src-pearl-2009-causality-ch3-causal-diagrams-identification.md) (uses) identification of intervention probabilities as inputs to the monotonicity results.

## Common confusions

- PN and PS apply to different factual groups. PNS measures the same exposure-responsive type across the target population, where its prevalence equals the intervention risk difference under no prevention.
- The observed ERR is a function of two conditional risks. Its identification with PN requires the assumptions of Theorem 9.2.14. In the confounded case, the separate correction term in Eq. (9.31) can change the answer.
- Joint exogeneity concerns the pair $`(Y_0,Y_1)`$ and actual exposure. Identification of mean intervention risks can use separate marginal independences. Under no prevention the margins also determine the joint distribution of the pair.
- Chapter 9's outcome monotonicity compares $`Y_1`$ with $`Y_0`$ under interventions on exposure. The assignment-to-uptake relation in the preceding chapter concerns a different response.

## Quotes

> the weaker relationship of (9.5) prevails in the general, nonexogenous case.

Pearl (2009), p. 293, on the consistency identity relating PN, PS and PNS.

## Open Questions

- At the first audit, verify the printed-versus-recalculated results in Eqs. (9.45)–(9.47), the state label preceding Eq. (9.39), the conditioning in the susceptibility interpretation on p. 300, and the response-function count and parity displays on p. 306.

## Personal Notes

<details>
<summary>AI ingest self-check</summary>

- Q1 yes. Definitions, assumptions, example inputs, and source discrepancies have printed-page or section locators.
- Q2 yes. Arithmetic and enumeration are marked as deductions from the displayed data or formulas.
- Q3 yes. Factual conditioning, interventional risks, and identification versus estimation are distinguished.
- Q4 yes. The page distinguishes PN, PS, PNS, ERR, response monotonicity, and joint exogeneity.
- Q5 yes. Preserved the three table transcriptions and the chapter's reported results, with divergent recalculations labeled.
- Q6 yes. Retained the reference populations, positivity, joint versus marginal exogeneity, and qualification for combining data.
- Q7 yes. The observational ERR is labeled separately from the counterfactual target.
- Q8 yes. No canonical row was found in the current index.

</details>
