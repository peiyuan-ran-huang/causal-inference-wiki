---
title: "Selection mechanisms and their consequences: understanding and addressing selection bias"
type: source
tags: [selection-bias, collider-bias, generalizability, missing-data, DAG, IPW]
created: 2026-11-22
last_updated: 2026-11-22
status: draft
sources: [smith2020selectionmechanismstheir]
citation_key: smith2020selectionmechanismstheir
study_design: methods-paper
doi: 10.1007/s40471-020-00241-6
drafted_by: codex(unreported)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1007/s40471-020-00241-6](https://doi.org/10.1007/s40471-020-00241-6)

# Selection mechanisms and their consequences: understanding and addressing selection bias

## TL;DR

Smith's review uses directed acyclic graphs (DAGs) to distinguish selection that changes the population over which an effect is averaged from selection that opens a noncausal path and threatens inference even in the selected population. The graph, target quantity, and available data determine whether study design, covariate adjustment, weighting, or sensitivity analysis is appropriate (pp. 179–186).

## Background

Louisa H. Smith. *Current Epidemiology Reports*. 2020;7(4):179–189. [Publisher record](https://doi.org/10.1007/s40471-020-00241-6).

The review describes two steps: using a sample to estimate a valid causal effect in the population it represents, then generalizing that effect to the target population. The paper calls these internal and external validity, respectively. It uses a hypothetical selected population that shares the joint distribution of the study sample, with the sample either covering that population or viewed as a simple random sample from it. Selection may arise at recruitment, from incomplete records, or during follow-up (pp. 179–180).

## Methods

The review illustrates selection with graphs that use $`A`$ for exposure, $`Y`$ for outcome, $`V`$ for other variables, and $`S=1`$ for selection. The box around $`S`$ indicates that analysis is conditional on selection. The examples cover selection by exposure alone, failure to generalize, collider conditioning, and selection when the quantity of interest is the distribution of $`Y`$ (pp. 180–184, Figs. 1–3).

## Identification

- Smith takes other causal identification assumptions as satisfied in the preliminary setup, apart from the selection under study. In Fig. 1b–d, conditioning on $`S`$ opens no new $`A`$–$`Y`$ path in the stated graphs. In Fig. 1b and c, adjustment for $`V`$ addresses confounding. For each $`v`$ the outcome regression given $`A,V`$ is shared across the selected and target populations in these examples. For an additive average effect, the corresponding stratum contrasts are averaged over $`\Pr(V=v\mid S=1)`$ for the selected population and over $`\Pr(V=v)`$ for the target (pp. 180–181).
- Generalization by standardization in those examples requires external information on the target distribution of $`V`$ and representation of every target level of $`V`$ in the selected population. If the populations differ in their distribution of $`V`$ and effects vary across $`V`$ on the scale of interest, their average effects can differ. Smith's null case is the absence of an effect for every individual (p. 181, Failure to Generalize).
- In Fig. 2, $`S`$ is a collider or is affected by one. Conditioning on it can open a noncausal path. Measuring a variable on that path can permit adjustment in some structures. In Fig. 2e, $`A`$ and $`Y`$ both directly affect $`S`$. Smith states that covariate adjustment cannot correct selection in this example and describes recovery of a causal effect using selection probabilities for each exposure–outcome combination (pp. 181–183, Conditioning on a Collider).
- For the marginal distribution of $`Y`$, Fig. 3a depicts independence from $`S`$. Fig. 3b depicts selection and $`Y`$ sharing a cause $`V`$, for which the review describes standardization with external data on $`V`$. Fig. 3c depicts direct outcome-dependent selection, for which the review says simple standardization is insufficient (pp. 183–184, Descriptive Measures of Frequency).

## Results

- Preferential follow-up by randomized treatment arm illustrates a sample imbalance in $`A`$ with internal and external validity for the causal contrast in the example. Follow-up within each arm is random (p. 180, Fig. 1a).
- Examples of collider structures include survival to dementia ascertainment, restriction to current or never drug users, selection on an index disease, restriction to a group with coronary artery disease yielding an M-shaped path, and selection related to both exposure and outcome in case-control settings (pp. 181–184, Fig. 2). In the index-event example, interpreting the contrast as a direct effect requires addressing common causes of the mediator and outcome (p. 183, Fig. 2c).
- Design options in the review include following up nonrespondents, measuring common causes of selection and outcome, sampling controls that represent the source population, using a new-user design, and aligning a study to a target trial. For survival selection, the review also discusses a composite outcome and an effect among people who would survive under either exposure. These options change which effect is being asked about (pp. 184–185).
- The review discusses when outcome regression on measured covariates can support a complete-case analysis, when multiple imputation may be useful, and how inverse probability of selection weighting uses predictors measured in both selected and nonselected participants. With sequential selection, stage-specific inverse probabilities are multiplied. The paper describes a doubly robust approach combining the weight and outcome models, with validity under its other assumptions if either model is correctly specified (p. 185).
- When relevant selection predictors are unknown or unmeasured, the review discusses specifying plausible selection probabilities, varying components of the selection model, and using bounds for specific study structures. It treats these analyses as assessments of sensitivity to assumptions about selection (pp. 185–186).

## Figures

The descriptions below summarize the journal captions. Page headings give journal pagination.

### Fig. 1 (page 181)

![Fig. 1](../source-figures/smith-2020-selection-mechanisms/raw/fig-05-page-3.png)

*Four selection structures contrasting exposure-only selection with threats to generalization. [via page-adjacency heuristic, verified against the PDF] Source: Smith (2020), Selection Mechanisms and Their Consequences: Understanding and Addressing Selection Bias, p. 181.*

*Figure from Smith (2020), [original source](https://doi.org/10.1007/s40471-020-00241-6). © its authors or publisher; not covered by this repository's licence.*

### Fig. 2 (page 182)

![Fig. 2](../source-figures/smith-2020-selection-mechanisms/raw/fig-07-page-4.png)

*Six structures in which conditioning on selection can induce bias within the selected population. Source: Smith (2020), Selection Mechanisms and Their Consequences: Understanding and Addressing Selection Bias, p. 182.*

*Figure from Smith (2020), [original source](https://doi.org/10.1007/s40471-020-00241-6). © its authors or publisher; not covered by this repository's licence.*

### Fig. 3 (page 183)

![Fig. 3](../source-figures/smith-2020-selection-mechanisms/raw/fig-09-page-5.png)

*Three selection structures for inference about the distribution of the outcome. Source: Smith (2020), Selection Mechanisms and Their Consequences: Understanding and Addressing Selection Bias, p. 183.*

*Figure from Smith (2020), [original source](https://doi.org/10.1007/s40471-020-00241-6). © its authors or publisher; not covered by this repository's licence.*

## Limitations

Smith focuses on simple exposure–outcome relationships and on selection that threatens internal validity. The paper treats generalization briefly and explicitly leaves transportability to a target population of which the sample is not a subset outside the review's detailed scope (p. 180, footnote 1; pp. 184 and 186, Addressing Selection Bias and Conclusions). It cautions that bias direction and magnitude can be difficult to predict, and that balancing measured predictors with weights cannot balance unmeasured causes of censoring (pp. 181 and 185). In the survival example, adjustment has an interpretation involving an intervention that prevents early deaths. Whether that contrast is meaningful is part of choosing an estimand (pp. 182 and 184).

## Connections

- [selection-bias](../concepts/selection-bias.md) and [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) cover the structural selection mechanism used in the review.
- [collider-stratification-bias](../pitfalls/collider-stratification-bias.md) and [collider](../concepts/collider.md) connect the restriction, stratification, and regression examples in Fig. 2.
- [censoring](../concepts/censoring.md) relates to selection during follow-up, including the weighting example on p. 185.

## Common confusions

- **Lack of generalizability and collider-stratification bias.** The former can arise because the distribution over which the effect is averaged changes. The latter can arise within the selected population because conditioning creates an open noncausal path (pp. 180–183, Figs. 1–2).
- **Confounding and collider conditioning.** A common cause can create an open noncausal path in the original graph. Conditioning on a common effect can open a previously blocked path. The adjustment decision depends on the variable's role on that path (pp. 180–183).
- **Selection of a sample and selection of an estimand.** An analysis restricted to survivors and a contrast that intervenes to prevent early death pose different questions. A composite outcome and a survivor average causal effect give two further alternatives considered in the review (pp. 182 and 184).

## Quotes

> "The direction and magnitude of that association can be difficult to predict" (p. 181, on the association induced by conditioning on a collider).

## Open Questions

- In a survival-selected study, which alternative contrast in the review would best match the scientific question, and which data would its identification require?
- When only selected participants have recorded outcomes, which selection predictors and external distributions could be collected for the graph under study?

## Personal Notes

<!--
## __ingest_review
Q1 Source-grounding: yes. The numbered examples, identification conditions, and analytic options are located in the cited review.
Q2 Out-of-source: yes. Connections point to related wiki pages. Claims about the review use its contents.
Q3 Term-drift: yes. The page uses the source's target and selected populations, with collider conditioning described as a structural mechanism.
Q4 Common confusions: yes. The page distinguishes population generalization, collider conditioning, confounding, and survival contrasts.
Q5 Quantitative fidelity: yes. Page and figure labels and the components of the standardization example are checked against the source. The review is presented without an empirical effect estimate.
Q6 Negation and qualification fidelity: yes. Adjustment, standardization, model validity, and survival interpretations retain their conditions.
Q7 Causal vs associational language: yes. The page distinguishes causal effects, descriptive frequencies, and noncausal associations induced by conditioning.
Q8 Absence of cross-page conflict: yes. The index contained no canonical rows at ingest.
-->
