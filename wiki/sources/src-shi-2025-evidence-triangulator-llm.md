---
title: "Evidence triangulator: using large language models to extract and synthesize causal evidence across study designs"
type: source
tags:
  - LLM
  - NLP
  - NER
  - F1
  - GPT
  - MR
  - RCT
  - COE
  - LOC
  - evidence-triangulation
  - causal-inference
  - text-mining
  - meta-research
  - natural-language-processing
  - information-extraction
  - study-design
  - social-determinants-of-health
created: 2026-06-21
last_updated: 2026-12-27
status: cross-verified
sources:
  - shi2025evidencetriangulatorusing
citation_key: shi2025evidencetriangulatorusing
doi: 10.1038/s41467-025-62783-x
study_design: methods-paper
audit_scope: facts-only
audited_on: 2026-06-21
audited_by: opus-confirming-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-23
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-23 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1038/s41467-025-62783-x](https://doi.org/10.1038/s41467-025-62783-x)

# Evidence triangulator: using large language models to extract and synthesize causal evidence across study designs

## TL;DR

Shi et al. develop an LLM-based pipeline for automated evidence triangulation across study designs (RCTs, MR, observational studies). A two-step extraction approach (entity recognition first, then relation extraction) outperforms one-step extraction, particularly for direction of effect (F1 = 0.86 in the abstract; 0.82, for deepseek-chat in validation dataset #1, in the results, p. 3) and statistical significance (F1 = 0.96). Applied to salt intake and blood pressure, the pipeline identifies 942 studies with a strong excitatory Convergency of Evidence (CoE = 0.688, strong LoC), and 124 studies (by 2014) for salt and cardiovascular diseases/mortality with CoE = 0.237 (weak LoC), in the paper's words "suggesting a weaker excitatory effect at that time" (p. 5).

## Background

Evidence-based health strategies require synthesizing findings across diverse study designs, each with different strengths and inherent biases. Meta-analysis, introduced in the 1970s, is an effective method for quantitatively synthesizing research conclusions, but it typically focuses on consistency within a single study design (e.g., pooling RCTs). Evidence triangulation, introduced into the scientific community to measure convergency of conclusions derived from different study designs, remains largely qualitative. Existing NLP methods for extracting evidence from clinical literature are predominantly based on the framework of evidence-based medicine, which emphasizes concepts related to Population-Intervention-Comparator-Outcome (PICO), and several extract from RCT reports; extracting research design information from various sources of evidence, which triangulation needs, remains a subject for ongoing research (p. 2). The rule-based SemRep system extracts Subject-Predicate-Object semantic triples from biomedical text (p. 5); the accuracy and recall of the concepts and relations in SemMedDB, a knowledge base of such triples, are relatively low (p. 2). The paper aims to fill this gap by developing an automated, LLM-based approach that extracts and standardizes evidence related to social determinants of health across study designs into a format ready for quantitative triangulation.

## Methods

### LLM-based extraction pipeline

The pipeline extracts both methodological information (study design: RCT, MR, or OS) and ontological information (intervention/exposure, primary outcome, direction of relation, statistical significance, population, participant number, comparator) from titles and abstracts retrieved via PubMed.

**Two extraction approaches compared:**

- **One-step extraction**: simultaneously identifies entities (exposures, outcomes) and their relations from the text.
- **Two-step extraction**: first uses a named entity recognition (NER) prompt to extract entities, then uses a relation extraction (RE) prompt to determine relations among extracted entities. This sequential approach allows more precise entity recognition before relation extraction.

**Models evaluated:** deepseek-chat, glm-4-airx, qwen-plus, and GPT-4o-mini (so named in the results, p. 3; the methods, p. 8, print "GPT-4-mini"). These medium-tier LLMs were selected as a compromise balancing extraction performance and economic accessibility (cost per token).

### Evaluation methodology

**Validation dataset #1**: 100 randomly selected studies from 4268 PubMed articles retrieved using MeSH terms "cardiovascular diseases" and "Diet, Food, and Nutrition", plus MR-specific title/abstract searches. Entities and relations were manually annotated by 4 domain experts and clinicians.

**Validation dataset #2**: 291 human-extracted relations between dietary factors and coronary heart disease from the Nurses' Health Study (Milanlouei et al. 2020, ref 54).

**Evaluation metric**: BERTScore (precision, recall, F1-score) for semantic similarity between predicted and reference text sequences, with a threshold of 0.8 for valid matches. For matched pairs, direction and statistical significance were further evaluated via precision, recall, and F1-score.

**Cost-Effective Ratio (CER)**: mean F1 of all extraction fields divided by cost per million tokens.

### Convergency of Evidence (CoE) and Level of Convergency (LoC)

Adapted from ResearchMap's Cumulative Evidence Index (CEI) for neurobiological studies (Matiasz et al. 2018, 2021, 2024; refs 43-45). The framework quantifies the greatest likelihood among three possible relations (excitatory, no change, inhibitory) from six study-design-by-direction combinations (SD1-SD6: RCT/MR/OS crossed with increasing/decreasing exposure).

- Relation counts are weighted by participant numbers (restricted to 5th-95th percentile for RCT and OS; MR participant counts excluded as MR relies on genetic variants rather than traditional enrollment, p. 9; the definition of the weight says instead that for MR studies the "[o]riginal number of participants is retained (unchanged)", p. 10).
- Laplace smoothing ($`\alpha = 0.1`$) prevents zero-probability relations.
- $`\text{CoE} = \frac{\max(P(E), P(N), P(J)) - \frac{1}{3}}{1 - \frac{1}{3}}`$
- The LoC value ranges from 0 (no convergency toward any relation) to 1 (complete convergence on a single relation, p. 10); as Figure 3 uses it, this value is the CoE score of the equation above.
- **LoC thresholds**: Weak (0 ≤ LoC ≤ 0.3), Moderate (0.3 < LoC ≤ 0.6), Strong (0.6 < LoC ≤ 1.0). These are heuristic partitions that broadly parallel ResearchMap, which "does not dictate specific numeric cutoffs" (p. 11), intended as pragmatic starting points that can be domain-adjusted.
- No design-specific weighting is applied when computing CoE/LoC: all study designs are treated equally, prioritizing identification of alignment or conflict rather than assessing relative strength. Each probability is an average over the six combinations SD1-SD6 with the factor 1/6 (p. 10, equations 2-5), so each combination counts equally, however many relations it holds.

### Case studies

**Case 1**: Effect of salt on blood pressure. Compared with Cochrane Database of Systematic Reviews (CDSR) 2002-2020 (5 versions, refs 25-29). Of 101 primary studies in CDSR targeting hypertensive populations, the automated pipeline identified 80 (79.2%) as containing salt-blood pressure relations in the broader pool, and 67 (66.3%) when strictly matching hypertensive populations.

**Case 2**: Effect of salt on cardiovascular diseases or mortality. Compared with a manually curated dataset of 82 publications (14 systematic reviews, 68 primary studies) published in 2014 (Fu et al. 2024, ref 30; Trinquart et al. 2016, ref 31).

## Identification

This paper does not itself employ causal identification assumptions in the sense of exchangeability, positivity, or consistency. Rather, it operates at a meta-level: it extracts and synthesizes the direction-of-effect claims made by individual studies that themselves employ various causal designs (RCTs, MR, observational studies). The CoE/LoC framework formalizes the reasoning that if conclusions regarding the same cause-and-effect question derived from study designs with different and independent potential sources of bias (ref 7, Lawlor et al. 2016) are consistent, the reliability of causality is stronger (p. 2). The paper explicitly states: "At this point, correlation is moving towards causality" (citing Pearl & Mackenzie 2018, ref 10). The framework synthesizes the direction of effects rather than effect sizes, and treats all study designs equally rather than imposing a hierarchy, on the rationale that triangulation is a strategy for integrating evidence from diverse approaches (p. 7) and that the method asks whether lines of evidence align or conflict rather than how strong each is (p. 11).

## Results

### Model performance (validation dataset #1)

**One-step one-shot extraction:** GPT-4o-mini achieved the highest F1 scores for exposure (0.86) and outcome (0.82). For significance extraction, deepseek-chat and GPT-4o-mini exhibited high F1 scores (0.86 and 0.87). All models showed moderate performance in direction extraction.

**Two-step extraction (generally outperformed one-step):** Deepseek-chat was the most reliable model with F1 = 0.82 for direction and F1 = 0.96 for significance. The two-step method particularly improved handling of complex indicators like direction and significance.

### Model performance (validation dataset #2)

**One-step:** deepseek-chat F1 = 0.76 (exposure), 0.88 (outcome), 0.67 (association). Glm-4-airx F1 = 0.77, 0.82, 0.79. Qwen-plus F1 = 0.76, 0.84, 0.72.

**Two-step:** deepseek-chat F1 = 0.78 (exposure), 0.88 (outcome), 0.75 (association). Glm-4-airx F1 = 0.76, 0.85, 0.86. Qwen-plus F1 = 0.74, 0.88, 0.77. Deepseek-chat and glm-4-airx emerged as the most reliable models across both extraction methods. Deepseek achieved the best performance with the lowest cost, and was selected for the case studies.

SemRep achieved notably lower F1 scores than any of the LLMs tested.

### Case 1: salt and blood pressure

- 1,954 extracted relations from 942 studies identified by February 2025.
- Restricting to studies published up to 2018: 1,505 extracted relations from 719 studies.
- CDSR coverage: of 101 primary studies in CDSR targeting hypertensive populations, the pipeline identified 80 (79.2%) in the broader evidence pool and 67 (66.3%) when strictly matching hypertensive populations.
- Among 202 CDSR relations, 49.0% (99/202) were supportive.
- In the triangulation dataset (up to 2018), 62.8% (945/1505) of evidence is supportive, compared to 49% in the CDSR.
- CoE by 2018: 0.441 (moderate convergency), stable from 2000.
- CoE by February 2025: 0.688 (strong LoC), boosted by studies added after 2018, particularly four supportive MR analyses (p. 5).
- Evidence matrix (Fig. 3): $`P(E) = 0.792`$, $`P(N) = 0.142`$, $`P(J) = 0.066`$.

### Case 2: salt and cardiovascular diseases/mortality

- 124 studies with 201 relations identified by 2014.
- Among the 50 primary studies included in 14 systematic reviews, 21 (42%) were supportive. 53.7% (101/188) of primary study directions aligned with reviews' conclusions; 46.3% (87/188) did not.
- Considering studies with only one type of relation, 49.0% (55/113) are supportive (as printed; 55/113 is 48.7%).
- CoE by 2014: 0.237 (weak convergency, within the Weak LoC band, 0 ≤ LoC ≤ 0.3), in the paper's words "suggesting a weaker excitatory effect at that time" (p. 5). (The last paragraph of the paper's Results, p. 5, says that the protective effects of salt reduction against cardiovascular disease and all-cause mortality are still debated, "manifesting as moderate CoE", which does not fit the value 0.237.)
- Since 2005, the direction and strength of evidence steadily converged on an excitatory relationship.

## Figures

### Figure 1 (p. 3)
![Figure 1](../source-figures/shi-2025-evidence-triangulator-llm/curated/fig-01-page-3.png)

*Overall workflow of automatic evidence triangulation using LLM.* (a) Pipeline of using LLM to extract study designs, entities, and relations from textual titles and abstracts. (b) Framework of evidence triangulation showing CoE integration algorithm and LoC scaled classification in three levels: weak (one star), moderate (two stars), and strong (three stars).

*Figure from Shi et al. (2025), [original source](https://doi.org/10.1038/s41467-025-62783-x). Reproduced under CC BY-NC-ND 4.0.*

### Figure 2 (p. 4)
![Figure 2](../source-figures/shi-2025-evidence-triangulator-llm/curated/fig-02-page-4.png)

*Model performance and cost-effective ratios in validation dataset 1&2.* (a) Model performance in part 1 dataset. (b) Model performance in part 2 dataset. (c) Cost-effective ratio in both datasets. Pricing recorded on 07/31/2024.

*Figure from Shi et al. (2025), [original source](https://doi.org/10.1038/s41467-025-62783-x). Reproduced under CC BY-NC-ND 4.0.*

### Figure 3 (p. 6)
![Figure 3](../source-figures/shi-2025-evidence-triangulator-llm/curated/fig-03-page-6.png)

*Triangulation result for Case 1: the effect of salt on blood pressure.* Evidence matrices integrating multiple study designs (RCTs, MRs, and OSs) and detailed evidence triangulation algorithms, including related studies published through February 2025. Shows $`P(E) = 0.792`$, $`P(N) = 0.142`$, $`P(J) = 0.066`$; direction = Excitatory; CoE score = 0.688 (strong LoC).

*Figure from Shi et al. (2025), [original source](https://doi.org/10.1038/s41467-025-62783-x). Reproduced under CC BY-NC-ND 4.0.*

### Figure 4 (p. 6)
![Figure 4](../source-figures/shi-2025-evidence-triangulator-llm/curated/fig-04-page-6.png)

*Convergency of Evidence (CoE) for the cumulative body of related studies assessing the effect of salt on blood pressure, shown by publication year.* Blue dashed line at 2018 indicates CDSR cutoff year. Green lines = excitatory, yellow = no change, red = inhibitory.

*Figure from Shi et al. (2025), [original source](https://doi.org/10.1038/s41467-025-62783-x). Reproduced under CC BY-NC-ND 4.0.*

### Figure 5 (p. 7)
![Figure 5](../source-figures/shi-2025-evidence-triangulator-llm/curated/fig-05-page-7.png)

*Convergency of Evidence (CoE) for the cumulative body of related studies assessing the effect of salt on cardiovascular diseases or mortality (Case 2), shown by publication year.* Data up to 2014 shown for comparison with existing systematic reviews.

*Figure from Shi et al. (2025), [original source](https://doi.org/10.1038/s41467-025-62783-x). Reproduced under CC BY-NC-ND 4.0.*

### Figure 6 (p. 9)
![Figure 6](../source-figures/shi-2025-evidence-triangulator-llm/curated/fig-06-page-9.png)

*A flowchart describing the overall logic of using LLM to extract medical evidence in structured format.* Gray boxes represent each part of the prompt; circled numbers (1-9) represent the extracted fields.

*Figure from Shi et al. (2025), [original source](https://doi.org/10.1038/s41467-025-62783-x). Reproduced under CC BY-NC-ND 4.0.*

### Figure 7 (p. 10)
![Figure 7](../source-figures/shi-2025-evidence-triangulator-llm/curated/fig-07-page-10.png)

*An illustration of LLM prompts in one-step and two-step NER and RE from study results.* Left: one-step extraction (entities and relations simultaneously). Right: two-step extraction (entities first, then relations).

*Figure from Shi et al. (2025), [original source](https://doi.org/10.1038/s41467-025-62783-x). Reproduced under CC BY-NC-ND 4.0.*

**Table 1 (p. 2)**
*Strengths and inherent causal biases of different study designs.* Covers RCTs, Observational Studies (OS), and Mendelian Randomization (MR) with key strengths, main potential biases, and implications for causal inference.

## Limitations

The paper states the following limitations:

- Difficulties in accurately classifying study designs and interpreting associations due to data inconsistencies.
- Extracted entities were not mapped to standard biomedical vocabularies like SNOMED CT or UMLS, leading to potential misalignment and incorrect relation pairing, which could affect the final LoC.
- Not all relevant study designs were included, limiting comprehensiveness.
- Reliance on expert annotations introduced subjective bias, potentially affecting generalizability.
- The two-step extraction approach, while improved, requires further refinement to handle the complexity and variability of biomedical data.
- The pipeline relies on titles and abstracts, not full text; the authors see this as the likely reason why some CDSR studies were missed, since these may specify hypertension only in the full text (Case 1, p. 4).
- Future work should focus on continuous model fine-tuning, more objective evaluation methods, standardizing study populations and cause-and-effect entities across study designs, and introducing biomedical ontologies for hierarchical concept mapping.

## Connections

- [src-lawlor-2017-triangulation-aetiological-epidemiology](src-lawlor-2017-triangulation-aetiological-epidemiology.md) (uses) -- this paper builds on evidence triangulation, for which it cites Lawlor, Tilling & Davey Smith (2016, ref 7 in the paper) together with refs 4 and 8, and it cites ref 7 alone for study designs that have different and independent potential sources of bias (p. 2)
- [src-gutierrez-2025-evidence-triangulation](src-gutierrez-2025-evidence-triangulation.md) -- (the wiki's link; not in this paper's reference list) this paper shares the evidence triangulation paradigm; both address how to synthesize causal evidence across study designs
- [src-shapland-2024-quantitative-evidence-triangulation](src-shapland-2024-quantitative-evidence-triangulation.md) -- (the wiki's link; not in this paper's reference list) this paper shares the goal of quantitative evidence triangulation; Shapland et al. provide a statistical framework while Shi et al. provide an automated NLP-based extraction and synthesis pipeline

## Common confusions

**Evidence triangulation vs meta-analysis.** This is the central conceptual distinction the paper draws. Meta-analysis assesses **consistency** of results within a single study design (e.g., pooling RCT effect sizes); evidence triangulation assesses **convergency** of conclusions across diverse study designs with different and independent potential sources of bias. The paper explicitly states: "The key difference between meta-analysis and triangulation analysis lies in their focus: while meta-analysis assesses consistency within a single study design, triangulation analysis examines the convergency of conclusions across diverse study designs." Triangulation synthesizes the direction of effects rather than effect sizes, and the paper argues that its own approach, which "combines structure instead of value", minimizes the bias introduced by integrating results from different study designs; it cites refs 48 and 49 for the advice not to combine observational studies and RCTs in the same meta-analysis and for caution where they are combined (p. 7). This distinction is directly relevant to the vault's existing triangulation pages.

**Statistical significance vs direction of effect.** The paper's extraction pipeline separately identifies these two properties: direction of effect (increase, decrease or no effect found, p. 8; excitatory, no change and inhibitory are the relations of the CoE framework, pp. 8-9) and statistical significance (significant/not significant/not found). The CoE/LoC framework operates on direction of effect, but statistical significance enters through the class "no change", which is defined as "findings that indicate the exposure or intervention does not lead to a statistically significant change in the outcome" (p. 3, legend of Fig. 1; p. 9). Relations where significance was "not found" are excluded from the triangulation-ready dataset to ensure only empirical findings are included.

**Convergency vs consistency.** The paper distinguishes these two evidence-synthesis concepts (citing Munafò & Davey Smith 2018, ref 4): consistency concerns results from the same study design or the replicability of studies, while convergency reflects the extent to which a hypothesis is supported by different study designs. CoE and LoC measure convergency specifically.

The standard Disambiguation Dictionary rows (e.g., ATE vs ATT, Identification vs Estimation) have limited direct applicability to this NLP methods paper, which operates at a meta-research level above the individual-study causal inference framework. The most relevant distinction from the Dictionary is **Identification vs Estimation**: this paper does not perform causal identification or estimation itself, but rather extracts and synthesizes the direction-of-effect findings of studies of different designs (RCT, MR, OS).

## Quotes

> "The key difference between meta-analysis and triangulation analysis lies in their focus: while meta-analysis assesses consistency within a single study design, triangulation analysis examines the convergency of conclusions across diverse study designs." (pp. 6-7)

> "In fact, triangulation synthesizes the direction of effects, rather than the effect size reported in individual studies." (p. 7)

> "At this point, correlation is moving towards causality." (p. 2, citing Pearl & Mackenzie 2018)

> "In contrast, our approach combines structure instead of value, providing a solution that minimizes the bias introduced by integrating results from different study designs." (p. 7)

> "While lacking the rigor of full-text scrutiny inherent to systematic reviews/meta-analyses, our pipeline provides efficient preliminary assessments to determine when a systematic review and meta-analysis is warranted." (p. 5)

## Personal Notes

_(user reflection space -- not AI-written)_

## Open Questions

- How robust is the CoE/LoC framework to misclassification of study designs by the LLM? The paper notes difficulties in accurately classifying study designs as a limitation.
- The LoC thresholds (0.3, 0.6) are described as heuristic and domain-adjustable. Has any empirical calibration been performed, or are these purely pragmatic?
- Could the pipeline be extended to extract full effect sizes (not just direction) to enable quantitative triangulation in the sense of Shapland et al. (2024)?
- The exclusion of participant counts from MR studies in the weighting scheme is justified by the argument that MR relies on genetic variants rather than traditional enrollment. But MR sample sizes do vary substantially and affect power -- is this exclusion always appropriate?
- How does the pipeline handle studies that report multiple exposure-outcome associations within a single abstract?

## Wiki Log

- _Audit history before this log (reconstructed):_ ingested via `/ingest` (final close-out batch, vault 80→92) → AI confirming substantive audit (`audit-passed`, `audited_by: opus-confirming-audit-v1`) → original cross-model check-triage-fix converged → `ai-verified` (verifier codex(gpt-5.5); report `_meta/audit-reports/2026-06-21-xmodel-shi-2025-evidence-triangulator-llm.md`). Dates per frontmatter `created` / `audited_on` / `cross_model_verified_on`.
- 2026-06-23 [hardening-sweep + stale-reverify]: H1 inward-hardening ADR-0009 3-finder sweep (red-line 2 main-agent independent re-verification vs raw PDF extract). 1 finder fix (§Methods multi-year-cite "Matiasz et al. 2018" → "2018, 2021, 2024") + 5 GPT cross-verify fixes (§Methods LoC strict-inequality thresholds; §Background "published in 2014"; §Results LoC-band annotation sync; §Figures Figure-1 caption numeric→star LoC correction; §Quotes restored "In contrast," to quote 4). Re-converged round 3 (0 main-agent-confirmed; residual codex over-flags on GPT-4o-mini source-typo + source-stated "2002-2020" both verified page-faithful). Reports `_meta/audit-reports/2026-06-23-hardening-sweep-shi-2025-evidence-triangulator-llm.md` + `2026-06-23-xmodel-shi-2025-evidence-triangulator-llm.md`. `cross_model_verified_on` → 2026-06-23. Stays `ai-verified`.
