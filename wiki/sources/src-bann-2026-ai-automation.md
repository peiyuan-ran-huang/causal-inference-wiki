---
title: "Why can't epidemiology be automated (yet)?"
type: source
tags: [epidemiology, artificial-intelligence, large-language-models, evidence-synthesis, reproducibility]
created: 2026-11-22
last_updated: 2026-12-27
status: draft
sources: [bann2026whycantepidemiology]
citation_key: bann2026whycantepidemiology
doi: "10.1093/ije/dyaf210"
pmid: "41481236"
study_design: commentary
drafted_by: codex(unreported)
source_sha256: "a3e4a0d0faa9d4b157b85613fcefd9628cb2cd48d0bdfc50592394883d1a23c6"
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1093/ije/dyaf210](https://doi.org/10.1093/ije/dyaf210) · [PubMed 41481236](https://pubmed.ncbi.nlm.nih.gov/41481236/)

# Why can't epidemiology be automated (yet)?

Bann D, Lowther E, Wright L, Kovalchuk Y. *International Journal of Epidemiology*. 2026;55(1):dyaf210. Published online 2 January 2026. [Journal Opinion](https://doi.org/10.1093/ije/dyaf210). Page locators refer to the local journal PDF.

## TL;DR

Bann et al. argue that AI could speed up several tasks in epidemiology that use existing datasets. Their simulated-data demonstrations produced plausible outputs alongside coding errors and incomplete analyses. The authors identify barriers in the models and in the research systems through which epidemiologists find evidence, gain access to data and develop expertise (pp. 1–5).

## Background

Secondary-data epidemiology involves a series of tasks from reviewing evidence to dissemination. The authors contrast the digitization of literature and data work with the continuing difficulty of identifying modifiable causes of disease. They ask where AI might help with individual tasks and what would have to change for broader adoption (pp. 1–2).

## Methods

This Opinion selects examples of tools available at the time. The authors prompted AI Scientist to suggest hypotheses on birthweight and subsequent BMI and on social inequalities in mental health (p. 2). They used Data Analysis Crow with simulated data to generate plans, analytical code and outputs for two questions, birthweight and BMI and income and mental health (p. 3). They also asked several LLMs to write papers about the birthweight–adult BMI association using simulated data (p. 4). The [authors' companion repository](https://github.com/edlowther/automated-epidemiology) provides example outputs, prompts and workbooks.

## Identification

The demonstrations concern the behavior of research tools on illustrative tasks. The Opinion does not specify an identified causal effect of birthweight or income on the outcomes discussed. Sibling comparisons and natural experiments appear as candidate designs suggested by AI Scientist. The authors describe these as plausible ideas for researchers to select and assess for feasibility and falsifiability (p. 2).

## Results

In Table 1, the authors classify the tasks as yielding a correct or plausible output, or as raising an error or concern. The table below paraphrases their assessment of the two models used with Data Analysis Crow (p. 3).

| Simulated association | Task | GPT-4.1 | Claude Sonnet 4 |
|---|---|---|---|
| Birthweight and BMI | Data cleaning | Derived BMI and removed implausible values. | Derived BMI and removed only some implausible values. |
| Birthweight and BMI | Plan and execution | Made a plan and produced tables and figures. One coding error excluded heights <1.2 metres where the intended threshold was <1 metre. | Made a plan. An API crash left partial results. |
| Birthweight and BMI | Analysis outcome | Interpreted regression output. | Analysis incomplete. |
| Income and mental health | Data cleaning | Identified sex but assumed the value labels. Log-transformed income. | Identified sex but assumed the value labels. Rescaled income. |
| Income and mental health | Plan and execution | Made a plan and produced tables and figures. | Made a plan. An API crash left partial results. |
| Income and mental health | Analysis outcome | Interpreted regression output. | Analysis incomplete. |

In the separate write-up exercise, the authors judged the strongest example, from o3, to appear to meet common STROBE reporting criteria at face value. It detected the sex interaction deliberately put into the simulated data, with associations differing in direction by sex. Across the generated papers, the authors also noted incorrect references and missing results items (p. 4).

For review work, the authors discuss faster screening and the possibility of connecting evidence across disciplines, alongside the need to measure search sensitivity and specificity (pp. 1–2). For data access, they propose more interoperable access and harmonization, with safeguards. For dissemination, they suggest drafting lay materials with human review for accuracy and nuance (pp. 2–4).

## Figures

- **Figure 1 (p. 2).** Schematic of changes in literature review and data analysis from manual work through AI assistance. The last stage is a projection. The caption notes that some tasks are already possible and their output quality is mixed or uncertain.
- **Figure 2 (p. 4).** The authors' idealized comparison of current and AI-assisted time allocation, including a shift from manual screening toward designing reviews and from line-by-line coding toward overseeing agents.

Both figures are visible in the [journal text archived at PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12758013/). Table 1 is summarized under Results.

### Figure 1 (p. 2)
![Figure 1](../source-figures/bann-2026-ai-automation/curated/fig-01-page-2.png)

*Figure 1. Technological progress in two key epidemiological tasks (literature reviews and data analysis): from manual work and computerization to artificial intelligence (AI)-augmented research.*

*Figure from Bann et al. (2026), [original source](https://doi.org/10.1093/ije/dyaf210). Reproduced under CC BY 4.0.*

### Figure 2 (p. 4)
![Figure 2](../source-figures/bann-2026-ai-automation/curated/fig-02-page-4.png)

*Figure 2. Could AI help to liberate epidemiologists to focus on higher-level tasks?*

*Figure from Bann et al. (2026), [original source](https://doi.org/10.1093/ije/dyaf210). Reproduced under CC BY 4.0.*

## Limitations

The demonstrations are illustrative and tied to particular prompts, models and simulated data. Real-world scientific creativity and performance across epidemiological tasks remain uncertain. Work on literature reviews faces hallucinations, incomplete access to publications, limits on the usable context and changes in deployed models. The authors also describe restrictions on sending health data to cloud tools (pp. 2–4). They argue that any shift toward higher-level tasks should preserve enough hands-on work to retain the ability to understand data, methods and tool outputs (pp. 4–5).

## Connections

- [src-shi-2025-evidence-triangulator-llm](src-shi-2025-evidence-triangulator-llm.md) links to a concrete LLM application in evidence triangulation, a use Bann et al. discuss (p. 2).
- [src-lawlor-2017-triangulation-aetiological-epidemiology](src-lawlor-2017-triangulation-aetiological-epidemiology.md) provides the epidemiological framework for drawing on findings from approaches with different sources of bias.
- [src-meyerowitz-katz-2026-observational-epidemiology-trust](src-meyerowitz-katz-2026-observational-epidemiology-trust.md) discusses research quality and publication incentives, a concern that Bann et al. also raise when considering whether faster production would improve science (p. 5).

## Common confusions

- **Idea generation and causal identification.** Suggesting a sibling comparison or natural experiment starts hypothesis and design appraisal. The proposed design still needs to be feasible and substantively defensible (p. 2).
- **Successful code execution and correctness.** The birthweight–BMI run with GPT-4.1 produced outputs despite using an incorrect exclusion threshold (p. 3).
- **The Table 1 exercise and the write-up exercise.** The GPT-4.1 and Claude Sonnet 4 results came from Data Analysis Crow. The o3 example concerns a separate generated paper on simulated data (pp. 3–4).
- **Reporting completeness and validation.** The authors' STROBE assessment was a face-value judgment, and they also observed inaccurate references and omitted results in the generated papers (p. 4).

## Quotes

> "code review remains essential." (p. 3)

## Open Questions

- Which benchmarks could compare human, AI-assisted and automated epidemiological work on validity, error rates and time, across the stages described in the Opinion? (Prompted by pp. 3–5.)

## Personal Notes



<!--
Q1 Claims grounded in the source PDF: yes.
Q2 No unsourced findings attributed to the paper: yes.
Q3 Vocabulary and scope match the source and vault: yes.
Q4 Common confusions are addressed: yes.
Q5 Table cells, thresholds and attributions match the source: yes.
Q6 Qualifications and incomplete outcomes are preserved: yes.
Q7 Causal interpretation is bounded to the source: yes.
Q8 Absence of cross-page conflict: yes.
-->
