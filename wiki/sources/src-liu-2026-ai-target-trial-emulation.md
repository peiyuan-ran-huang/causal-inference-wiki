---
title: "Artificial intelligence and target trial emulation: toward scalable and credible real-world evidence"
type: source
tags: [TTE, artificial-intelligence, real-world-evidence]
created: 2026-11-23
last_updated: 2026-11-23
status: draft
sources: [liu2026artificialintelligencetarget]
citation_key: liu2026artificialintelligencetarget
study_design: commentary
doi: 10.1016/j.jclinepi.2026.112501
pmid: 42716449
drafted_by: codex(unreported)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1016/j.jclinepi.2026.112501](https://doi.org/10.1016/j.jclinepi.2026.112501) · [PubMed 42716449](https://pubmed.ncbi.nlm.nih.gov/42716449/)

# Artificial intelligence and target trial emulation: toward scalable and credible real-world evidence

## TL;DR

Liu and Wang map potential uses of AI to the stages of target trial emulation (TTE), from formulating a causal question through evaluating reproducibility. They argue for task-specific validation and expert oversight, especially when an AI output changes who enters the cohort, when follow-up starts, what is measured, or which treatment effect is estimated.

## Background

The authors use TTE to organize AI applications around the protocol of a hypothetical randomized trial. They treat AI as a family of approaches, from machine learning on structured records to natural language processing and large language models (LLMs) for clinical text. The commentary asks how those approaches can support the design and analysis of studies using real-world data (RWD). (pp. 1–3, Sections 1–3)

## Methods

The authors start with seven protocol components covering eligibility criteria, treatment strategies, assignment procedures, follow-up, outcomes, causal contrasts and the analysis plan. They add problem formulation and validation and reproducibility assessment. They describe an iterative process in which data feasibility can lead investigators to revisit the protocol and observational design. Table 1 pairs each task with approaches and example inputs and outputs. (pp. 3–5, Section 3, Table 1)

## Identification

The article discusses threats to causal validity in an emulated trial. Eligibility, assignment and the start of follow-up must align at time zero. For estimand specification, investigators must choose the strategies and contrast and decide how to handle events such as discontinuation, switching and rescue therapy. The authors recommend inspecting AI-assisted protocols, cohorts and variables before estimating effects. Table 2 gives examples of safeguards for data quality, causal time ordering, covariate adjustment and overlap. (pp. 5–6, Section 4, Table 2)

## Results

The commentary presents two conceptual mappings. Its data availability statement says that the authors used no research data. (pp. 4–7)

### Table 1. Mapping representative AI applications across target trial emulation components (pp. 4–5)

All task rows are retained below. Component labels repeat for readability, and wording is condensed. PICO stands for population, intervention, comparator and outcome. The numbered references are those in the paper.

| Component | Representative task | AI approach and examples | Input → output |
| --- | --- | --- | --- |
| Problem formulation | Formulate candidate causal questions from the literature [26,27] | Retrieval-augmented generation with foundation LLMs (GPT, Claude, Gemini) | Clinical literature → candidate PICO and causal question |
| Problem formulation | Extract PICO from trial reports [28,29] | Biomedical NLP transformers (BioLinkBERT, SciBERT) | Trial free text → structured PICO fields |
| Problem formulation | Assess target trial feasibility in RWD [30] | NLP eligibility modeling (BiLSTM-CRF) | Eligibility criteria and RWD → assessment of eligibility criteria feasibility |
| Eligibility criteria | Phenotype eligible patients [31] | Supervised phenotyping (random forests, XGBoost, deep neural networks) | Structured electronic health record (EHR) diagnoses, labs and prescriptions → eligibility phenotype labels |
| Eligibility criteria | Extract criteria from protocols [32,33] | Transformer-based named entity recognition (PubMedBERT, SciBERT, RoBERTa) | Trial protocol free text → structured eligibility criteria |
| Treatment strategies | Identify longitudinal treatment trajectories [34,35] | Unsupervised trajectory clustering (longitudinal k-means, LSTM-VAE clustering) | Longitudinal medication records → treatment trajectory clusters |
| Assignment procedures | Estimate propensity scores [36,37] | ML propensity score models (random forests, boosted trees, deep neural networks) | Baseline covariates → estimated probability of assignment |
| Assignment procedures | Identify potential confounders in high-dimensional data [38,39] | High-dimensional covariate selection (group lasso, GBCEE) | High-dimensional EHR covariates → candidate confounders and proxy variables |
| Follow-up period | Reconstruct patient event timelines [40,41] | LLM temporal relation extraction (Llama, Gemma, Mistral) | Clinical reports → structured patient timelines |
| Outcomes | Phenotype clinical outcomes [42] | Supervised phenotyping (random forests, support vector machines, deep neural networks) | Structured EHR diagnoses, procedures and labs → outcome phenotype labels |
| Outcomes | Extract clinical outcome information [43] | Clinical NLP transformers (BioClinicalBERT, RoBERTa) | Clinical notes → structured outcome variables |
| Causal contrasts of interest (estimand) | Formalize a causal question to inform the estimand [44] | LLM-based causal copilots (GPT) | Research question and context → candidate causal specification |
| Causal contrasts of interest (estimand) | Assess causal structure to support estimand specification [45,46] | Causal discovery (NOTEARS, DAG-GNN) | Observational variables → candidate causal graphs |
| Analysis plan | Estimate average and heterogeneous treatment effects [47,48] | Causal ML (causal forests, T-/X-learners, Super Learner for TMLE) | Covariates, treatment and outcomes → average and heterogeneous effect estimates |
| Analysis plan | Model time-to-event outcomes [49] | ML survival models (random survival forests, DeepSurv) | Covariates, event/censoring times and event indicators → predicted hazards or survival probabilities |
| Validation and reproducibility assessment | Assess pipeline reproducibility [50] | LLM coding and analysis agents (GPT, Claude, Gemini) | Analysis scripts and workflow metadata → reproducibility assessment |
| Validation and reproducibility assessment | Replicate protocols across databases and assess transportability [51] | LLM-assisted study specification and code generation (GPT, Claude, Gemini) | TTE protocol and RWD specifications → adapted executable analyses |
| Validation and reproducibility assessment | Benchmark observational results against RCT evidence [52] | AI-assisted trial retrieval and evidence matching (GPT, MedCPT) | Observational study specifications and RCT literature → concordance assessment |

### Table 2. Mapping failure mechanisms to causal distortions in AI-enabled target trial emulation (p. 6)

The authors describe these categories and safeguards as illustrative and specific to the study and application. The table below preserves each category in condensed form.

| Category | Example mechanisms | Consequences | Potential safeguards |
| --- | --- | --- | --- |
| Data-generation distortion | Measurement error, exposure or outcome misclassification, informative missingness, leakage, coding inconsistencies, linkage errors, harmonization or ontology mapping errors, rare-event instability | Distortion of observed data before estimation | Data-quality audits, phenotype validation against reference standards, missingness diagnostics, leakage checks, linkage validation, sensitivity analyses |
| Temporal-structural misalignment | Incorrect time zero, immortal time and look-ahead bias, misaligned eligibility and assignment, inappropriate exposure episodes, mishandled time-varying confounding | Violation of the time ordering needed for valid treatment contrasts | Prespecified temporal definitions, alignment checks, validation of exposure episodes, assessment of time-varying confounding, emulation review |
| Estimation and structural bias | Misspecification, residual or unmeasured confounding, adjustment for colliders or mediators, positivity violations or limited support, selection and tuning bias | Biased or unstable treatment effect estimates | DAG-informed covariate selection, positivity and overlap diagnostics, prespecified analysis, alternative specifications, sensitivity and quantitative bias analyses |
| AI-system and representation risks | Distorted embeddings, generative errors in phenotypes or rules, nondeterministic outputs, differences between training and deployment, sensitivity to inputs or prompts | AI-derived data representations can change undetected even when causal assumptions appear to hold | Human checks against reference standards, model and prompt versioning, repeatability testing, external validation, reproducible pipelines and audit trails |
| Validation, transparency, and governance failure | Inadequate robustness testing or validation, post hoc optimization, selective reporting, opaque governance, lack of reference-trial benchmarking | Lower credibility, reproducibility and regulatory confidence | Prespecified validation criteria, independent replication, transparent reporting, provenance and version documentation, reference-evidence benchmarking |

<!-- no figures extracted; this source is text-only or figure-extract was skipped -->
## Limitations

The examples span tools explored in other health research settings and potential applications to TTE at different stages of development. The authors recommend evaluating each tool for its intended task and data, with simpler and more interpretable options preferred where appropriate. They envisage LLMs embedded in task-specific, grounded workflows. The commentary proposes future comparisons with manual workflows and relevant RCT evidence to assess estimate consistency, reproducibility and computational efficiency. (pp. 3, 5–7, Sections 3–5)

## Connections

- [target-trial-emulation](../methods/target-trial-emulation.md) — the target trial protocol structures the tasks in Table 1.
- [immortal-time-bias](../pitfalls/immortal-time-bias.md) — an incorrectly defined time zero is one of the risks in Section 4.
- [src-fu-2026-time-zero-alignment-target-trial](src-fu-2026-time-zero-alignment-target-trial.md) — related treatment of eligibility and assignment at time zero.

## Common confusions

- **Estimand specification and estimation.** Candidate contrasts and graphs are inputs to investigator decisions. Fitting an effect model is a separate task in the analysis plan. (pp. 4–5, Table 1, Section 4)
- **Task performance and causal validity.** A useful phenotype or timeline must still be checked for measurement errors, leakage and temporal misalignment before it supports a causal comparison. (pp. 5–6, Section 4, Table 2)
- **Causal effect estimation and prediction.** Table 1 lists effect estimates and predicted hazards or survival probabilities as outputs of distinct tasks. (p. 4, Table 1)

## Quotes

> Time-zero alignment and estimand specification, in particular, require substantive and methodological judgment. (p. 5)

## Open Questions

- In applications with relevant randomized evidence, how do AI-assisted and manually conducted emulations compare in estimate consistency, reproducibility and computational efficiency? (p. 6, Section 5)
- Which trial specifications, phenotype definitions and analytical components can be reused across settings, and how should they be validated and governed? (pp. 6–7, Section 5)

## Personal Notes


<!--
Q1 Source-grounding: yes. The prose and the two table mappings resolve to the journal commentary.
Q2 Out-of-source: yes. Study examples and safeguards are attributed to the authors, and related wiki pages are navigation links.
Q3 Term-drift: yes. Treatment effect, estimand, propensity score and outcome prediction retain distinct meanings.
Q4 Common confusions: yes. The draft distinguishes specification, estimation, prediction and causal validity.
Q5 Quantitative fidelity: yes. Protocol component counts and article identifiers are checked, and the results mapping contains no empirical estimates.
Q6 Negation and qualification: yes. Model examples remain illustrative, and benchmarking is proposed.
Q7 Causal vs associational language: yes. The draft describes causal design and threats without claiming an intervention effect.
Q8 Cross-page consistency: yes. The linked TTE and time-zero material shows no substantive conflict within the overlap reviewed.
-->
