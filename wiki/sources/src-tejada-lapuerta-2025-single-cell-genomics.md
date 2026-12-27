---
title: "Causal machine learning for single-cell genomics"
type: source
tags: [causal-machine-learning, single-cell-genomics, structural-causal-model]
created: 2026-11-23
last_updated: 2026-12-27
status: draft
sources: [tejada-lapuerta2025causalmachinelearning]
citation_key: tejada-lapuerta2025causalmachinelearning
study_design: methods-paper
doi: "10.1038/s41588-025-02124-2"
pmid: "40164735"
drafted_by: codex(unreported)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1038/s41588-025-02124-2](https://doi.org/10.1038/s41588-025-02124-2) · [PubMed 40164735](https://pubmed.ncbi.nlm.nih.gov/40164735/)

# Causal machine learning for single-cell genomics

## TL;DR

This Nature Genetics Perspective links prediction under new single-cell experimental conditions to a model of cellular mechanisms and a separate model of how perturbations change them. It organizes the research agenda around generalization, biological interpretability and temporal dynamics (pp. 797–799, 806).

## Background

Single-cell profiling can expose variation obscured by bulk measurements, including cell-type-specific responses, while introducing technical noise and dropout (p. 799). The authors distinguish biochemical mechanisms from statistical dependencies that persist across conditions. They call the combination of cell-population characteristics and experimental conditions, including protocol and perturbation, an *environment* (Box 1 and p. 799).

## Methods

- **Default cell SCM.** The graph represents expression levels and parent-to-child dependencies. Box 1 gives an acyclic structural model with jointly independent noise terms. The graph-based model generates a distribution within an environment, and the interventional model describes how a perturbation modifies the graph-based model (pp. 798–800).
- **Intervention model.** The perfect-intervention example fixes the target variable and removes dependence on its parents. The Perspective also describes imperfect intervention models that retain some dependence, change multiple mechanisms or represent uncertain targets (pp. 799–801, Fig. 2a–c).
- **Extensions.** A latent variable can summarize a process such as the state of a bistable switch. In a causal kinetic model the parent variables govern rates of change through ordinary or stochastic differential equations, allowing feedback and branching trajectories to be represented explicitly (pp. 804–805, Figs. 3–4).

## Identification

- **Scope of generalization.** The argument relies on mechanisms that remain stable under the relevant change of environment. The authors allow mechanisms or graph structure to change in a new cell type or under substantially different conditions (pp. 797, 799–801). Held-out conditions check predictive performance over the chosen test environments (p. 801). Mechanistic interpretation still calls for separate biological validation (p. 806).
- **Scope of assumptions.** Jointly independent noise and acyclicity belong to the default SCM in Box 1. The authors discuss hidden confounding, violations of SUTVA and measurement or functional misspecification as risks (pp. 798–799). They present the assumptions as model-dependent and discuss different specifications for imperfect interventions and dynamical systems.
- **Measurement.** RNA abundance and chromatin accessibility are proxy measurements for different aspects of the underlying process. Destructive sequencing provides a snapshot from each cell. Pseudotime and mapping cells between sampled populations rely on inferred ordering or matching (pp. 802, 805).

## Results

The paper presents three methodological challenges and illustrative models (pp. 800–806).

| Challenge | Proposed direction and constraint |
| --- | --- |
| Generalization to novel conditions | Use diverse perturbational environments and evaluate on held-out experimental conditions. Few cells per perturbation, technical variation and batch effects limit the strength of the evidence (pp. 800–803). |
| Biological interpretability | Use prior biological knowledge and sparse dependencies where justified. Latent variables can summarize unmeasured processes, but their biological meaning requires evidence and database priors can be biased (pp. 803–804). |
| Temporal dynamics | Model trajectories and feedback with kinetic models. Pseudotime quality depends on the trajectory. The number of sampling times needed is an empirical question and may vary with the dynamics (pp. 804–805). |

Box 2 gives an order-of-magnitude illustration of about $`10^8`$ possible pairwise proteomic interactions under the simplifying assumption of roughly 20,000 unique proteins (p. 802). The displayed expression reads $`N/2`$, which gives 10,000 for that input. Counting unordered pairs as $`N(N-1)/2`$ supports the stated order of magnitude. That calculation is a wiki check of the illustration.

## Figures

- **Fig. 1 (p. 800, PDF p. 4).** Cellular perturbations and environments, modeled interventions, and the schematic contrast between prediction within and beyond the training conditions.
- **Fig. 2 (p. 801, PDF p. 5).** Default acyclic cell SCM, perfect and imperfect intervention models, and a schematic of extrapolation over the experimental space.
- **Fig. 3 (p. 804, PDF p. 8).** Latent-variable examples for a cell's spatial environment and the state of a bistable switch.
- **Fig. 4 (p. 805, PDF p. 9).** Time-dependent causal variables, branching development, feedback across time and expression profiles ordered by sampling time or pseudotime.

### Figure 1 (p. 800)
![Figure 1](../source-figures/tejada-lapuerta-2025-single-cell-genomics/curated/fig-01-page-4.png)

*Figure 1. Causal modeling of the cell.*

*Figure from Tejada-Lapuerta et al. (2025), [original source](https://doi.org/10.1038/s41588-025-02124-2). © its authors or publisher; not covered by this repository's licence.*

### Figure 2 (p. 801)
![Figure 2](../source-figures/tejada-lapuerta-2025-single-cell-genomics/curated/fig-02-page-5.png)

*Figure 2. Overview of the default SCM model and strategies for learning generalizable causal models of cells.*

*Figure from Tejada-Lapuerta et al. (2025), [original source](https://doi.org/10.1038/s41588-025-02124-2). © its authors or publisher; not covered by this repository's licence.*

### Figure 3 (p. 804)
![Figure 3](../source-figures/tejada-lapuerta-2025-single-cell-genomics/curated/fig-03-page-8.png)

*Figure 3. Latent causal variables help to model complex processes.*

*Figure from Tejada-Lapuerta et al. (2025), [original source](https://doi.org/10.1038/s41588-025-02124-2). © its authors or publisher; not covered by this repository's licence.*

### Figure 4 (p. 805)
![Figure 4](../source-figures/tejada-lapuerta-2025-single-cell-genomics/curated/fig-04-page-9.png)

*Figure 4. Modeling of a cell through causal kinetic models.*

*Figure from Tejada-Lapuerta et al. (2025), [original source](https://doi.org/10.1038/s41588-025-02124-2). © its authors or publisher; not covered by this repository's licence.*

## Limitations

*Paraphrased from the Perspective.* The default expression-level SCM omits time and excludes feedback loops. Expression profiling only partially observes the biological system. Incorrect priors can bias discovery, and a latent representation may lack a clear interpretation. Predictive uncertainty may remain misleading under misspecification, especially across substantially different conditions. The authors identify a need for better interventional data, experimental replicates, protocol standardization and method scaling (pp. 799, 802–806).

## Connections

- [dag](../concepts/dag.md) — graphical acyclicity is a restriction of the default static SCM. Fig. 4c depicts dependencies across time to represent feedback.
- [src-dickerman-2020-counterfactual-prediction](src-dickerman-2020-counterfactual-prediction.md) — both sources examine prediction when the target conditions differ from the observed ones. This Perspective frames the change through cellular mechanisms and experimental environments.
- [src-correia-2026-ecology-causality](src-correia-2026-ecology-causality.md) — related distinction between learning a causal structure and addressing a specified intervention question, illustrated in different scientific domains.

## Common confusions

- **Perturbation and intervention.** The perturbation is the biological alteration. The intervention is the model operation that represents its effects (Box 1 and pp. 799–801).
- **Causal environment and extracellular environment.** The former includes cell-population and experimental-protocol characteristics. The latter is the physical neighborhood of a cell (pp. 798–799, Fig. 3a).
- **Causal latent variable and technical latent variable.** The former participates in mechanisms modeled as stable across environments. The latter can represent features of the measurement process (pp. 803–804).
- **Pseudotime and elapsed time.** Pseudotime orders inferred cellular states. Elapsed time is recorded by the experimental protocol (p. 805, Fig. 4d).

## Quotes

> “the difficulty of learning cell dynamics” (p. 797)

## Open Questions

- Which mechanisms remain stable over the environments where predictions will be used, and how can those invariances be tested (pp. 797, 800–803)?
- How can a learned latent variable be anchored to a measurable biological process (pp. 803–804)?
- What temporal coverage is needed to recover a specific kinetic mechanism from destructive snapshots (pp. 805–806)?

## Personal Notes

<details>
<summary>AI ingest self-check</summary>

Q1 Source-grounding: yes. The default model, intervention assumptions, three challenges, and figure and box locators were checked against the journal PDF.
Q2 Out-of-source material: yes. Wiki links and open questions are editorial. The unordered-pair calculation is marked as a wiki check.
Q3 Term drift: yes. Environment, intervention, causal latent variable and causal kinetic model retain their article-specific meanings.
Q4 Common confusions: yes. The draft separates the model from the biological perturbation, the two senses of environment, technical from causal latent variables, and pseudotime from elapsed time.
Q5 Quantitative fidelity: yes. Box 2 numbers and the displayed expression were checked against the rendered page. The stated order and the displayed expression are reported separately.
Q6 Negation and qualifications: yes. Acyclicity and independent noise refer to the default SCM. Generalization depends on the scope of mechanism stability and predictive validation.
Q7 Causal and associational wording: yes. Held-out prediction and biological validation serve distinct evidentiary purposes. Figure schematics and Box 2 are illustrations.
Q8 Canonical conflict check: yes. The acyclicity discussion aligns with the DAG concept page and scopes the feedback example to a dynamical model. The Box 2 discrepancy is internal to the article.

</details>
