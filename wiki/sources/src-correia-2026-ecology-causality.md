---
title: Best practices for moving from correlation to causation in ecological research
type: source
tags: [causal-discovery, causal-inference, research-design, ecology]
created: 2026-11-22
last_updated: 2026-12-29
status: draft
sources: [correia2026bestpracticesmoving]
citation_key: correia2026bestpracticesmoving
doi: "10.1038/s41467-026-69878-z"
pmid: "41730909"
study_design: methods-paper
drafted_by: codex(unreported)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1038/s41467-026-69878-z](https://doi.org/10.1038/s41467-026-69878-z) · [PubMed 41730909](https://pubmed.ncbi.nlm.nih.gov/41730909/)

# Best practices for moving from correlation to causation in ecological research

## TL;DR

Correia and colleagues propose an ecology workflow that starts with a causal question and domain knowledge, then chooses a task, a framework and a design or algorithm. The paper uses *causal discovery* for learning which causal relationships could exist and *causal inference* for quantifying a specified effect. Both require assumptions whose plausibility should be assessed when interpreting the results (main article, pp. 2, 4–8, Fig. 3).

## Background

Hannah E. Correia and colleagues, *Nature Communications* 17, article 1981, published 23 February 2026. The publisher classifies the article as a Perspective. It synthesizes methodological traditions for ecological research and uses ecological systems to illustrate its guidance (pp. 1–2). For epidemiology, the transferable contribution is the sequence from question and design to identification assumptions and interpretation. The ecological illustrations supply no estimates for a human population.

The authors define causality in terms of a perturbation in one variable changing another. Their common-cause illustration shows why statistical dependence can support several explanations. X may cause Y, Y may cause X, or a common cause may influence both. Those possibilities can coexist, and zero linear correlation alone does not establish statistical independence (pp. 1–3, Figs. 1–2).

## Methods

1. **Define the causal question and summarize prior knowledge.** Specify the outcome, the candidate cause or causes, and relevant competing explanations. The authors recommend recording domain theory and evidence before examining the data. A causal DAG or a hypothetical ideal randomized trial can clarify assumptions and expose possible confounders (pp. 4, 6–7 and Supplementary Note 3).
2. **Choose the causal task.** The proposed workflow routes questions with enough prior knowledge to specify and defend an effect analysis toward causal inference. It presents discovery as a way to generate candidate relationships when prior knowledge is more limited. Box 2 illustrates the contrast with an intertidal ecologist asking about flood effects on bivalves and a tiger ecologist asking which factors could explain tiger occupancy (pp. 5–7).
3. **Choose a formal framework.** The article emphasizes potential outcomes and structural causal models (SCMs) for inference, and SCMs and dynamical systems causality for discovery. These frameworks give researchers different ways to express assumptions. The dynamical systems branch is oriented to time-series data. Prior knowledge can constrain candidate diagrams in either discovery framework (pp. 7–8 and Supplementary Notes 4–5).
4. **Select a design or algorithm, collect data, estimate and interpret.** Match the design or algorithm to the question, data structure and assumptions. Revisit the substantive assumptions after estimation. The feedback loop in Fig. 3 depicts that reassessment, including sensitivity analysis and uncertainty quantification (pp. 5, 8–10 and Box 3).

## Identification

Box 1 introduces causal sufficiency, the causal Markov condition and faithfulness through a simplified common-cause example. Sufficiency concerns whether the relevant common causes are accounted for in that setting. The Markov condition connects the assumed graph to independences in the distribution, and faithfulness rules out additional independences that the graph does not imply. In the paper's pesticide example, conditioning on the sole common cause can remove the beetle–aphid dependence induced by that cause. A remaining dependence leaves a causal relationship possible under the example's premises, without establishing it or identifying its direction (pp. 2–4 and Supplementary Note 4).

Identification conditions depend on the contrast and design. Randomization addresses confounding through assignment. Observational approaches may use measured covariates or replace a no-unmeasured-confounding requirement with other assumptions, such as those needed to use an instrument or a cutoff. Each approach still needs justification for the particular contrast, population and data at hand (pp. 4, 7–9 and Table 1). Supplementary Box S1 discusses potential-outcomes conditions including exchangeability, treatment support and interference. Supplementary Box S2 discusses discovery assumptions under SCMs and dynamical systems causality.

## Results

The main deliverable is the workflow and its comparison of designs and algorithms. The Perspective presents no new empirical effect estimate. Box 2 walks through proposed analyses, and Box 3 recommends stating the assumptions, describing the most plausible violations and reporting how conclusions respond to those violations (pp. 5–6, 10).

| Source locator | Categories and representative examples |
| --- | --- |
| Table 1, p. 9 | Experimental designs include randomized, factorial and crossover trials. Observational approaches in the measured-confounder category include regression adjustment, matching and marginal structural modeling. The unmeasured-confounder category includes instruments, regression discontinuity and interrupted time series. These are the authors' categories, with design-specific conditions. |
| Table 2, p. 10 | Constraint-based (PC, FCI and PCMCI), score-based (e.g., GES), functional model-based (e.g., LiNGAM or additive noise models), and dynamical systems methods (e.g., convergent cross-mapping). The families use different information and premises, such as conditional independence, a graph score, restrictions on functions and noise, or time-series dynamics. |

The 61-page Supplementary Information provides methodological background, references, examples and software pointers. Notes 1–3 distinguish statistical and causal assumptions, define the research task and formalize prior knowledge. Notes 4–5 translate assumptions across frameworks. Note 6 and Tables S6–S7 extend the design and algorithm tables. Note 7 and Table S8 introduce advanced methods, including causal machine learning, while retaining the need to justify the assumptions for the intended task.

## Figures

- **Fig. 1 (p. 2).** Three graph patterns illustrate alternative sources of statistical dependence.
- **Fig. 2 (p. 3).** The pesticide example shows solid arrows from pesticide use to three abundance measures and from beetles to aphids. The dashed links to earthworms represent dependence without a direct causal relationship.
- **Fig. 3 (p. 5).** The parallel discovery and inference paths join at interpretation, with a feedback loop for revisiting assumptions and prior knowledge.
- **Fig. S1 (Supplementary Information, p. 5).** Decision tree distinguishes causal analysis from predictive, descriptive, associational and simulation goals. Its causal-analysis box points to Figure 4, while the figure caption points to Fig. 3, the workflow in the journal article.

### Figure 1 (p. 2)
![Figure 1](../source-figures/correia-2026-ecology-causality/curated/fig-01-page-2.png)

*Figure 1. Statistical dependence implies three possible causal relationships: X causes Y (left panel), Y causes X (middle panel), or X and Y are caused by a common variable C (right panel).*

*Figure from Correia et al. (2026), [original source](https://doi.org/10.1038/s41467-026-69878-z). Reproduced under CC BY-NC-ND 4.0.*

### Figure 2 (p. 3)
![Figure 2](../source-figures/correia-2026-ecology-causality/curated/fig-02-page-3.png)

*Figure 2. Illustration of the common cause principle in an ecological system.*

*Figure from Correia et al. (2026), [original source](https://doi.org/10.1038/s41467-026-69878-z). Reproduced under CC BY-NC-ND 4.0.*

### Figure 3 (p. 5)
![Figure 3](../source-figures/correia-2026-ecology-causality/curated/fig-03-page-5.png)

*Figure 3. A best-practice workflow that outlines the key steps and decisions for answering causal questions in ecological research.*

*Figure from Correia et al. (2026), [original source](https://doi.org/10.1038/s41467-026-69878-z). Reproduced under CC BY-NC-ND 4.0.*

### Figure S1 (supplement, PDF p. 5)
![Figure S1](../source-figures/correia-2026-ecology-causality/curated/fig-s1-suppl-page-5.png)

*Figure S1. Decision tree for determining the type of analysis most appropriate for the research goal.*

*Figure from Correia et al. (2026), [original source](https://doi.org/10.1038/s41467-026-69878-z). Reproduced under CC BY-NC-ND 4.0.*

## Limitations

- A model can fit or predict well while its causal interpretation remains doubtful. Statistical implications can help challenge a proposed model, but the underlying causal assumptions generally cannot be verified from the observed distribution (pp. 2, 4, 10 and Supplementary Note 1).
- Multiple causal diagrams can imply the same statistical dependencies. Discovery can narrow possibilities under its assumptions, with further evidence required to justify particular relationships (pp. 7–8, 10).
- The low-to-high knowledge continuum in Fig. 3 guides a choice of task. The article supplies no numerical cut point or general rule that identifies an effect once enough prior evidence is available. The ecological applications in Box 2 illustrate the sequence of decisions without evaluating the workflow against competing approaches.

## Connections

- [dag](../concepts/dag.md) and [confounding](../concepts/confounding.md) supply the vault's graphical vocabulary for the common-cause example. A graph can help select an adjustment set for a specified contrast.
- [target-trial-emulation](../methods/target-trial-emulation.md) develops the hypothetical-trial idea for epidemiology. Supplementary Note 3 cites target trials as one way to make the causal question and prior assumptions more explicit.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md), [positivity](../assumptions/positivity.md) and [consistency](../assumptions/consistency.md) cover the vault's terminology for the potential-outcomes conditions. Use those definitions when interpreting the supplement's framework-by-framework terminology.

## Common confusions

- **Causal discovery vs causal effect estimation.** A set of candidate structures can guide the next study. A numerical intervention effect requires an identified contrast under its own assumptions (pp. 7–8).
- **Good statistical fit vs credible identification.** Fit bears on agreement with observed data. A working identification argument also depends on the design, substantive knowledge and assumptions (pp. 2, 4).
- **Positivity vs equal assignment probabilities.** Supplementary Box S1 uses equal likelihood language on p. 12 and describes a nonzero chance of each exposure level on p. 14. The latter agrees with the vault's [standard formulation](../assumptions/positivity.md) for a discrete treatment, which permits unequal probabilities within relevant covariate strata.
- **Statistical consistency vs causal consistency.** Box S1 uses the former for convergence of a graph estimator and also discusses the potential-outcomes condition. These uses refer to different claims.

## Quotes

> “Data never speak by themselves.” (p. 2, “Using assumptions to move from correlation to causation”)

## Open Questions

- Which minimal information about the intervention, target population and confounders should an epidemiology protocol record before choosing an analysis along this workflow?
- When different plausible diagrams yield different adjustment sets, which external evidence or sensitivity analyses could help decide whether to report an effect estimate?

## Personal Notes

<!--
## __ingest_review

Q1 Source-grounding: yes. Main and supplement locators cover the workflow, assumptions, tables and examples.
Q2 Out-of-source material: yes. The human-epidemiology transfer is marked as applicability and wikilinks. Open questions are editorial questions.
Q3 Term drift: yes. The article's discovery and inference labels, framework names and author categories are retained. Statistical and causal consistency are separated.
Q4 Common confusions: yes. Candidate relationships, causal effect estimation, statistical fit and identification are distinguished.
Q5 Quantitative fidelity: yes. Publisher and PubMed identify article 1981. PDF page counts, figure and table locators and the Fig. S1 callout were checked. No effect estimate was transcribed.
Q6 Negation and qualifications: yes. Remaining dependence is scoped to the common-cause example. Design claims are conditional on their assumptions.
Q7 Causal and associational wording: yes. The pesticide example and Box 2 scenarios are presented as illustrations. Statistical patterns alone are not described as effect estimates.
Q8 Canonical conflict check: yes. The draft distinguishes the supplement's two formulations and agrees with the vault's positivity definition. DOI, key and title were checked for duplicates.
-->
