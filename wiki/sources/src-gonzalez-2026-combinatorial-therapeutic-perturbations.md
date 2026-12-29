---
title: "Combinatorial prediction of therapeutic perturbations using causally inspired neural networks"
type: source
tags: [causal-machine-learning, perturbation-prediction, drug-discovery, graph-neural-network]
created: 2026-11-23
last_updated: 2026-12-29
status: draft
sources: [gonzalez2025combinatorialpredictiontherapeutic]
citation_key: gonzalez2025combinatorialpredictiontherapeutic
doi: "10.1038/s41551-025-01481-x"
pmid: "40925962"
study_design: methods-paper
drafted_by: codex(unreported)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1038/s41551-025-01481-x](https://doi.org/10.1038/s41551-025-01481-x) · [PubMed 40925962](https://pubmed.ncbi.nlm.nih.gov/40925962/)

# Combinatorial prediction of therapeutic perturbations using causally inspired neural networks

## TL;DR

PDGrapher learns the inverse of the perturbation-response prediction task. Given a diseased expression profile and a desired profile, it ranks genes to target jointly. A second module predicts the expression response to the proposed set and supplies a training signal. Benchmark results measure recovery of reference target labels and reconstruction of treated expression in cell lines. The structural causal model motivates the architecture, while the empirical model uses a noisy proxy graph.

## Background

Gonzalez, Lin, Herath, Veselkov, Bronstein and Zitnik, *Nature Biomedical Engineering* 10(5), 1008–1025 (May 2026), published online 9 September 2025. The Better BibTeX citation key reflects the online year. [Publisher article](https://doi.org/10.1038/s41551-025-01481-x) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/40925962/)

Phenotype-driven discovery starts from a desired cellular response. A forward model can score candidate perturbagens by predicting their expression profiles and comparing them with that target state. Searching a library of candidate responses becomes costly as the number of candidate sets grows. The authors instead learn a mapping from the paired profiles to candidate target genes (pp. 1008–1011, Figs. 1–2).

## Methods

**Inputs and target labels.** Training uses LINCS expression profiles. Treatment-intervention triplets pair diseased expression, intervention targets and treated expression. Disease-intervention triplets, where available, pair healthy expression, disease-associated perturbation labels and diseased expression. The genetic benchmarks use single-gene knockouts, while the chemical benchmarks use compounds with targets mapped from DrugBank. The Results enumerate nine chemical and ten genetic intervention–cell-line combinations, each represented with a protein–protein interaction (PPI) network and a gene regulatory network (GRN). This accounts for the 19 combinations referenced in the introduction and 38 graph-specific datasets in the Results, spanning 11 cancer types (pp. 1009–1010, Supplementary Note 3 and Tables S9–S12).

**Two modules.** The perturbagen discovery module takes the initial and desired expression profiles on a proxy gene graph and assigns per-gene target scores. The response module takes an initial profile and a perturbation indicator, changes the graph used for message passing at the targeted nodes, and predicts the resulting expression profile. The response module learns from known interventions. The discovery module uses label supervision and a cycle loss that measures how well its predicted targets reconstruct the desired expression through the response module, whose parameters are held fixed for that loss (Fig. 1, pp. 1019–1021, equations 6–7 and Table S13).

**Benchmark.** The within-cell-line split holds out perturbation–response samples. Leave-cell-out applies a model trained with one cell line to samples from other cell lines. A held-out sample can involve a previously seen perturbagen. Supplementary Tables S1–S4 give seen and unseen counts. Fivefold cross-validation is used, with a validation split for early stopping. For the forward-model comparators, candidate responses are ranked by their match to the desired expression. When a chemical comparator yields drug ranks, these are mapped to target genes using DrugBank and missing genes are appended in shuffled order (Fig. 2, pp. 1021–1022).

## Identification

In the idealized SCM, the objective is the intervention set that maximizes the probability of a desired state. The authors use no unobserved confounding and the causal Markov condition to express that probability as a product of node-level conditional terms on the graph altered by intervention. In the predictive implementation, a fixed PPI network or a cell-line-specific GRN provides a proxy for the relevant relationships and GNNs approximate the mappings (pp. 1009–1010, 1018–1021, equations 1–7).

Wiki interpretation. The experimental prediction task is conditional on an initial and a desired profile. Its performance estimates concern held-out samples, target labels and expression reconstruction under the stated benchmark. They supply evidence for prioritizing candidates. Identifying the effect of a particular joint intervention would require a well-defined intervention and evidence for the corresponding response in the system of interest. The undirected PPI network supplies biological adjacency and should be read as a proxy for the directed relations posited in the SCM.

## Results

| Evaluation | Reported result and scope |
| --- | --- |
| Chemical, within cell line | For chemical-PPI-breast-MDAMB231, the proportion of accurately predicted samples was 20.43% for PDGrapher and 7.05% for the second-best model (Fig. 3a). An accurate sample has at least one known target among the top $`N`$ predicted genes, with $`N`$ equal to the number of known targets for the perturbagen (p. 1013). |
| Genetic, within cell line | On the genetic PPI datasets, absolute recovery was modest. PDGrapher did well on top-target measures and ranked second overall behind scGen, which had the strongest nDCG in this comparison (p. 1013, Extended Data Fig. 2). |
| Chemical, leave-cell-out | Fig. 4a reports 12.81% versus 4.13% accurately predicted samples for the example labelled chemical-PPI-prostate-PC3. The text reports higher nDCG than competing methods in eight of nine cell lines (pp. 1013–1014). The GRN comparisons used random splitting because those networks were built separately by cell line (p. 1013, Supplementary Figs. 4–5). |
| Network proximity | Chemical experiments compare shortest-path distances from predicted genes to reference targets with distances for random genes. In the within-cell-line lung-A549 example both medians are 3.0, while the authors report a shift between the distributions (Fig. 3e, p. 1013 and Supplementary Table S6). Leave-cell-out comparisons use Supplementary Table S7. |
| Training and sensitivity | In the chemical ablation, supervision alone ranked targets well and reconstructed treated profiles less well. Cycle loss alone recovered few labelled targets. The combined loss balanced recovery and reconstruction. Graph sparsification and simulated expression noise test performance under specified changes to the proxy graph and expression inputs (Figs. 5b–d and Extended Data Figs. 3–6, 9, pp. 1016–1018). |
| External evidence for prioritization | The authors compared high-ranked candidates with targets of antineoplastic drugs absent from training and with Open Targets evidence. In lung-A549, 8 of the 10 top candidates had an Open Targets score meeting the reported 0.5 cutoff, compared with 2 of 10 randomly selected genes (p. 1015, Fig. 5a, Fig. 6 and Extended Data Fig. 7). The database score summarizes supporting evidence for a target–disease association. Supplementary Note 2 describes the weighted rank aggregation and the separate Table S8 workbook lists evidence sources and weights. |

**Metric distinctions.** nDCG evaluates ranked recovery, while recall@1, recall@10 and recall@100 measure the fraction of known targets present at those cutoffs. The response module is evaluated with expression-based $`R^2`$ scores (p. 1022). Each metric answers a different question about the model's outputs.

## Figures

- Fig. 1 (p. 1010, PDF p. 3). Discovery and response modules, cycle and supervision losses, and proxy-graph message passing.
- Fig. 2 (p. 1011, PDF p. 4). Direct and library-based prediction and the two holdout designs.
- Fig. 3 (p. 1012, PDF p. 5). Within-cell-line chemical PPI results, including recovery and shortest-path comparisons.
- Fig. 4 (p. 1014, PDF p. 7). Leave-cell-out chemical PPI results.
- Fig. 5 (p. 1015, PDF p. 8). Recovery of targets from unseen drugs, PPI confidence cutoffs and training ablations.
- Fig. 6 (p. 1017, PDF p. 10). Open Targets support by candidate, evidence type and rank. Read bubble size and shading from the legends. The legends assign size to source count and shading to evidence strength, whereas the caption lists the encodings in the opposite order.
- Extended Data Figs. 1–9 (PDF pp. 19–27). Response prediction, genetic PPI benchmarks, sensitivity, external target comparisons and training ablations.

Supplementary Information PDF: `raw/papers/Gonzalez - 2026 - combinatorial prediction of therapeutic perturbations - Suppl (Information).pdf`. Note 2 is p. S4 (PDF p. 5), Table S8 is referenced on p. S19 (PDF p. 20), and Table S13 is p. S23 (PDF p. 24). Separate workbook: `raw/papers/Gonzalez - 2026 - combinatorial prediction of therapeutic perturbations - Suppl (Table 8).xlsx`, sheet `TableS8_Scoring_system`.

### Figure 1 (p. 1010)
![Figure 1](../source-figures/gonzalez-2026-combinatorial-therapeutic-perturbations/curated/fig-01-page-3.png)

*Figure 1. Overview of PDGrapher.*

*Figure from Gonzalez et al. (2025), [original source](https://doi.org/10.1038/s41551-025-01481-x). Reproduced under CC BY-NC-ND 4.0.*

### Figure 2 (p. 1011)
![Figure 2](../source-figures/gonzalez-2026-combinatorial-therapeutic-perturbations/curated/fig-02-page-4.png)

*Figure 2. Overview of evaluation settings and data splits.*

*Figure from Gonzalez et al. (2025), [original source](https://doi.org/10.1038/s41551-025-01481-x). Reproduced under CC BY-NC-ND 4.0.*

### Figure 3 (p. 1012)
![Figure 3](../source-figures/gonzalez-2026-combinatorial-therapeutic-perturbations/curated/fig-03-page-5.png)

*Figure 3. PDGrapher efficiently predicts chemical perturbagens to shift cells from diseased to treated states in held-out folds containing new samples.*

*Figure from Gonzalez et al. (2025), [original source](https://doi.org/10.1038/s41551-025-01481-x). Reproduced under CC BY-NC-ND 4.0.*

### Figure 4 (p. 1014)
![Figure 4](../source-figures/gonzalez-2026-combinatorial-therapeutic-perturbations/curated/fig-04-page-7.png)

*Figure 4. PDGrapher generalizes to new (previously unseen) cell lines and learns optimal chemical perturbagens in held-out folds that contain both new cell lines and new samples.*

*Figure from Gonzalez et al. (2025), [original source](https://doi.org/10.1038/s41551-025-01481-x). Reproduced under CC BY-NC-ND 4.0.*

### Figure 5 (p. 1015)
![Figure 5](../source-figures/gonzalez-2026-combinatorial-therapeutic-perturbations/curated/fig-05-page-8.png)

*Figure 5. PDGrapher shows robust performance across training strategies, PPI networks and data availability settings.*

*Figure from Gonzalez et al. (2025), [original source](https://doi.org/10.1038/s41551-025-01481-x). Reproduced under CC BY-NC-ND 4.0.*

### Figure 6 (p. 1017)
![Figure 6](../source-figures/gonzalez-2026-combinatorial-therapeutic-perturbations/curated/fig-06-page-10.png)

*Figure 6. PDGrapher's prioritization of lung cancer targets is supported by Open Targets evidence.*

*Figure from Gonzalez et al. (2025), [original source](https://doi.org/10.1038/s41551-025-01481-x). Reproduced under CC BY-NC-ND 4.0.*

### Extended Data Figure 1 (PDF p. 19)
![Extended Data Figure 1](../source-figures/gonzalez-2026-combinatorial-therapeutic-perturbations/curated/ed-fig-01-page-19.png)

*Extended Data Figure 1. The performance of response prediction within nine cell lines under chemical perturbation.*

*Figure from Gonzalez et al. (2025), [original source](https://doi.org/10.1038/s41551-025-01481-x). Reproduced under CC BY-NC-ND 4.0.*

### Extended Data Figure 2 (PDF p. 20)
![Extended Data Figure 2](../source-figures/gonzalez-2026-combinatorial-therapeutic-perturbations/curated/ed-fig-02-page-20.png)

*Extended Data Figure 2. PDGrapher efficiently predicts genetic perturbagens to shift cells from diseased to treated states in a random splitting setting within ten cell lines.*

*Figure from Gonzalez et al. (2025), [original source](https://doi.org/10.1038/s41551-025-01481-x). Reproduced under CC BY-NC-ND 4.0.*

### Extended Data Figure 3 (PDF p. 21)
![Extended Data Figure 3](../source-figures/gonzalez-2026-combinatorial-therapeutic-perturbations/curated/ed-fig-03-page-21.png)

*Extended Data Figure 3. Sensitivity analysis of the PPI used for training PDGrapher.*

*Figure from Gonzalez et al. (2025), [original source](https://doi.org/10.1038/s41551-025-01481-x). Reproduced under CC BY-NC-ND 4.0.*

### Extended Data Figure 4 (PDF p. 22)
![Extended Data Figure 4](../source-figures/gonzalez-2026-combinatorial-therapeutic-perturbations/curated/ed-fig-04-page-22.png)

*Extended Data Figure 4. PDGrapher has stable performance on the synthetic datasets with various intensities of confounders added on the gene expression.*

*Figure from Gonzalez et al. (2025), [original source](https://doi.org/10.1038/s41551-025-01481-x). Reproduced under CC BY-NC-ND 4.0.*

### Extended Data Figure 5 (PDF p. 23)
![Extended Data Figure 5](../source-figures/gonzalez-2026-combinatorial-therapeutic-perturbations/curated/ed-fig-05-page-23.png)

*Extended Data Figure 5. PDGrapher has stable performance on the synthetic datasets with various fractions of bridge edges removed.*

*Figure from Gonzalez et al. (2025), [original source](https://doi.org/10.1038/s41551-025-01481-x). Reproduced under CC BY-NC-ND 4.0.*

### Extended Data Figure 6 (PDF p. 24)
![Extended Data Figure 6](../source-figures/gonzalez-2026-combinatorial-therapeutic-perturbations/curated/ed-fig-06-page-24.png)

*Extended Data Figure 6. PDGrapher's performance is influenced by network incompleteness.*

*Figure from Gonzalez et al. (2025), [original source](https://doi.org/10.1038/s41551-025-01481-x). Reproduced under CC BY-NC-ND 4.0.*

### Extended Data Figure 7 (PDF p. 25)
![Extended Data Figure 7](../source-figures/gonzalez-2026-combinatorial-therapeutic-perturbations/curated/ed-fig-07-page-25.png)

*Extended Data Figure 7. Comparison of predicted targets from PDGrapher and a random model for lung cancer.*

*Figure from Gonzalez et al. (2025), [original source](https://doi.org/10.1038/s41551-025-01481-x). Reproduced under CC BY-NC-ND 4.0.*

### Extended Data Figure 8 (PDF p. 26)
![Extended Data Figure 8](../source-figures/gonzalez-2026-combinatorial-therapeutic-perturbations/curated/ed-fig-08-page-26.png)

*Extended Data Figure 8. Unique and common targets predicted by PDGrapher among three cancer types.*

*Figure from Gonzalez et al. (2025), [original source](https://doi.org/10.1038/s41551-025-01481-x). Reproduced under CC BY-NC-ND 4.0.*

### Extended Data Figure 9 (PDF p. 27)
![Extended Data Figure 9](../source-figures/gonzalez-2026-combinatorial-therapeutic-perturbations/curated/ed-fig-09-page-27.png)

*Extended Data Figure 9. Ablation studies for loss functions of PDGrapher evaluated by the evidence from Open Targets.*

*Figure from Gonzalez et al. (2025), [original source](https://doi.org/10.1038/s41551-025-01481-x). Reproduced under CC BY-NC-ND 4.0.*

## Limitations

- The paper assumes no unobserved confounding and uses incomplete, noisy graph proxies. Stability under the particular edge removals and simulated noise supports benchmark sensitivity claims within those designs (pp. 1017–1018, 1022–1023).
- One or more matching genes can count as a successful sample. DrugBank membership labels annotate compound targets and leave the contribution of any specific target combination to be established. The single-gene genetic benchmarks evaluate recovery of individual interventions.
- Random splitting samples does not hold out every perturbagen. Fig. 3 treats drug replicates as separate inputs, and Supplementary Tables S1–S4 show why new-sample, new-cell-line and new-perturbagen evaluations answer different questions.
- The phenotype model uses transcriptomic profiles from cell lines. Clinical efficacy, safety and joint treatment effects require further evidence. An Open Targets association score and a short path on a PPI network can help prioritize follow-up (pp. 1015–1019).

## Connections

- [src-tejada-lapuerta-2025-single-cell-genomics](src-tejada-lapuerta-2025-single-cell-genomics.md) surveys causal learning for cellular perturbation response. PDGrapher gives a concrete inverse prediction task based on intervention data and a proxy network.
- [dag](../concepts/dag.md) sets out the directed graph semantics underlying the SCM motivation. PDGrapher's undirected PPI implementation is a biological prior for prediction.
- [intervention-effect](../concepts/intervention-effect.md) gives the ingredients needed to ask an effect question for a specific intervention. Here target ranking precedes definition and evaluation of such an intervention.

## Common confusions

- **Perturbagen discovery and response prediction.** Discovery starts with two profiles and outputs a target ranking. Response prediction starts with an initial profile and specified intervention and outputs a profile.
- **Target recovery and set recovery.** The percentage of accurately predicted samples credits partial overlap. Joint recovery and the effect of applying the recovered combination are separate outcomes.
- **Experimental and clinical generalization.** Holding out a cell line tests prediction in other experimental contexts. Transport to patient outcomes requires a defined population, intervention and outcome, with supporting evidence.

## Quotes

*No direct quotations recorded.*

## Open Questions

- How would a split grouped by compound and target set change the estimates of performance for novel combinations?
- How could a prospective perturbation experiment compare top-ranked sets with their individual components while specifying dose, timing and the desired response?

## Personal Notes


<!--
Q1 Source-grounding: yes. Main text, Figs. 1–6, Supplementary Note 2 and Tables S1–S4, S8 and S13 anchor the account.
Q2 Out-of-source material: yes. Wiki interpretation, links and open questions are presented as editorial material.
Q3 Term drift: yes. Perturbagen, causal graph and reference target retain their specified meanings in each setting.
Q4 Common confusions: yes. The page separates target ranking from response prediction, partial overlap from set recovery, and held-out performance from clinical generalization.
Q5 Quantitative fidelity: yes. Checked dataset counts, target overlap definition, chemical example percentages and the Open Targets comparison.
Q6 Negation and qualifications: yes. The no-unobserved-confounding assumption is scoped to the causal formulation, and leave-cell-out testing is scoped to the reported benchmarks.
Q7 Causal and associational wording: yes. The page treats expression recovery, target proximity and database association as distinct evidence for prioritization.
Q8 Canonical conflict check: yes. The scoped links align with their definitions. The bubble-encoding issue is internal to the article.
-->
