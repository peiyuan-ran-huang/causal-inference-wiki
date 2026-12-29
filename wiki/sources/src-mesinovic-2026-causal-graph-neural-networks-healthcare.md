---
title: "Causal graph neural networks for healthcare"
type: source
tags:
  - causal-GNN
  - GNN
  - graph-neural-network
  - machine-learning
  - causal-hierarchy
  - do-operator
  - SCM
  - do-calculus
  - counterfactual
  - causal-discovery
  - invariant-learning
  - causal-fairness
  - distribution-shift
  - digital-twin
  - causal-sufficiency
  - faithfulness
  - E-value
  - triangulation
  - multi-omics
  - EHR
  - brain-networks
  - drug-recommendation
  - methods-paper
created: 2026-08-29
last_updated: 2026-12-27
status: cross-verified
sources:
  - mesinovic2026causalgraphneural
citation_key: mesinovic2026causalgraphneural
study_design: methods-paper
doi: 10.1038/s41551-026-01742-3
pmid: 42567948
paradigm: Pearl
audit_scope: facts-only
audited_on: 2026-09-20
audited_by: CI-wiki-audit-v0.10
cross_model_verified_by: codex(gpt-6)
cross_model_verified_on: 2026-12-10
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-10 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1038/s41551-026-01742-3](https://doi.org/10.1038/s41551-026-01742-3) · [PubMed 42567948](https://pubmed.ncbi.nlm.nih.gov/42567948/)

# Causal graph neural networks for healthcare

Mesinovic M, Buhlan M, Zhu T. Causal graph neural networks for healthcare. *Nat Biomed Eng*. 2026;10(8):1536-1556. doi:10.1038/s41551-026-01742-3. PMID 42567948.

> **Page locators.** This is a 21-page Nature Biomedical Engineering **Perspective** carrying continuous journal pagination **1536-1556**, and every `p. N` below is that printed journal number. **The copy ingested is an interlibrary-loan delivery (ExLibris RapidILL), whose cover sheet is PDF p. 1 and is not part of the article**, so *journal page = PDF page + 1534* and the article runs PDF pp. 2-22. An auditor handed the same copy needs that offset or every locator check fails against a plausible-looking neighbouring page rather than a missing one. The offset was fixed by reading the printed folio at four spanning points (PDF 2 → 1536, 3 → 1537, 12 → 1546, 22 → 1556), and the ingest record reports it as corroborated against Crossref's page range; one false folio, `1533` on PDF p. 20, belongs to a cited page range inside the reference list rather than to a running footer. The issue number (8) in the citation line comes from the publisher/Crossref record, and the PMID from the PubMed record; neither is printed in the article. Received 12 November 2025, accepted 12 June 2026, published online 7 August 2026. Three authors; corresponding author Munib Mesinovic (University of Oxford). The article has **no supplement**, and that is an assessment rather than a guess: six supplementary-material terms return zero across the whole extracted text, a claim scoped to the article's own testimony and not to what the publisher hosts. Reference markers (`refs 1-151`) are the paper's own numbered list (pp. 1552-1556), reproduced as the paper's citations rather than asserted independently.
>
> **Frontmatter note on the classification fields**, each a five-question-mantra trigger category:
>
> - **`paradigm: Pearl`, and here the negative half is unusually clean.** The article is organised end-to-end around Pearl's apparatus: the causal hierarchy and its three levels, the do-operator, the three rules of do-calculus set out in full in Box 1, graph surgery, d-separation, front-door and back-door adjustment, abduction/action/prediction for counterfactuals, and identifiability as the governing question. Against that, **the Rubin idiom does no work in this paper** — `potential outcome`, `Rubin`, `SUTVA`, `propensity score`, `ignorab*` and `unconfoundedness` each occur **zero** times in the body (PDF pp. 2-18). **The Robins idiom likewise does no work**: `Robins`, `g-formula`, `g-computation`, `g-estimation`, `marginal structural`, `inverse probability`, `target trial` and `sequential exchangeab*` are all **zero in the body**; ref 22 is *Causal Inference: What If* and ref 136 the 2016 target-trial paper. (Ref 22 is given as **CRC Press, 2023**, which is the article's own citation and is kept as printed; the vault's own What If pages are the 2020 edition, and nothing here should be read as claiming they are the same printing.) So `hybrid` — the tag [the companion causal-ML Perspective](src-feuerriegel-2024-causal-machine-learning-treatment-outcomes.md) carries — would misdescribe this paper, and the discriminator that produced `hybrid` there (both idioms doing work) resolves the opposite way here. **Instrument scope, stated because the zeros are load-bearing**: these counts read the repaired **text layer** of PDF pp. 2-18 only. Rasters are present in this PDF, so a zero means "absent from the text layer", never "absent from the article"; the ingest scan was checked in both polarities in the same run and returned 487 for `causal` and 0 for a token constructed to be absent.
> - **`estimand` is deliberately omitted**, not overlooked. The Perspective estimates nothing and names no estimand of its own: `ATE`, `CATE`, `ITT` and `LATE` occur **zero** times in the article's text layer, searched raw and de-hyphenated in the body under a word-boundary, case-sensitive scan, and the phrase "average treatment effect" occurs in exactly two sentences, neither of them the paper's own target — once describing what randomized trials address (p. 1537) and once inside a reporting recommendation that authors "specify which causal quantities they are estimating, whether average treatment effects, conditional average treatment effects or something else" (p. 1551). Under Convention 2 the key is therefore dropped rather than written empty. **A prior loose scan is recorded here as refuted rather than quietly dropped**: a case-insensitive ingest-time run without word boundaries returned `ATE` 269 and `LATE` 47, which are substring collisions inside *estimate*, *related*, *validated* and *translate*. Neither number describes this paper.
> - **`study_design: methods-paper`, not `commentary`.** The discriminator taken is the one the companion page used: whether the piece delivers reusable methodological apparatus or position-taking prose. It delivers apparatus — Box 1's formal foundations (SCM definition, do-operator, the message-passing update, all three do-calculus rules, the abduction/action/prediction recipe), Table 1 mapping five method classes to their assumptions and evidentiary tier, Table 2 mapping methods to clinical capability, Table 3 mapping capability to application to digital-twin role, Box 2's complexity strategies, Box 3's worked evidence-triangulation computation with explicit weights, Box 4's step-by-step recommendation workflow, and the three-tier evidentiary standard itself. It also takes positions, notably on causal-washing, but those sit inside the apparatus rather than in place of it.

## TL;DR

Healthcare AI often degrades when deployed across institutions, in part because it learns statistical associations rather than causal mechanisms; causal graph neural networks (causal GNNs) are offered as one route towards addressing this, combining graph representations of biomedical data with causal inference so that models capture invariant mechanisms. The Perspective reviews structural causal models, disentangled causal representation learning, and interventional and counterfactual reasoning on graphs; surveys applications in psychiatric diagnosis, brain-network analysis, multi-omics cancer subtyping, physiological monitoring and drug recommendation; and assembles them into a prospective vision of patient-specific **causal digital twins** for in silico clinical experimentation.

What makes it worth reading against its own genre is that it argues against itself in two places. It reports a large empirical result (ref 131) in which causal predictors did **not** generalize better than unrestricted ones, and it names **causal-washing** — adopting causal vocabulary without the evidentiary standard causal claims require — as a live risk to the field's credibility. Its constructive answer is a **three-tier evidentiary framework**: tier 1 *causally inspired* (causal concepts, no causal claim), tier 2 *causally structured* (causal quantities under stated assumptions), tier 3 *causally validated* (claims corroborated by triangulation, replication, experiments or prospective intervention studies, and sensitivity analysis). Every method class Table 1 grades sits at tiers 1 and 2 or at tier 2 alone; **Table 1 assigns tier 3 to nothing**.

## Background

The opening case is allocation: a widely deployed risk-prediction algorithm "underestimated the health needs for black patients by relying on healthcare costs as a proxy" (p. 1536, ref 1 = Obermeyer et al. 2019). Alongside it sits a diabetic-retinopathy screening system that failed in community clinics on "a kind of" distribution shift, and a pneumonia model that learned to score asthmatic patients as lower-risk because they had received more aggressive treatment in the training hospitals. From these the paper names a "triple crisis" (p. 1536): models can degrade under distribution shift, perpetuate discriminatory patterns in historical data, and struggle to provide reliable mechanistic insight.

The diagnosis is a mismatch between what machine learning optimizes and what healthcare often requires. The COVID-19 pandemic is offered as the two-sided illustration (p. 1537): models built for COVID-19 diagnosis and prognosis generalized poorly, while a pre-existing deployed sepsis-alerting model "had to be deactivated when pandemic-driven changes in patient demographics disrupted the statistical relationships on which they relied" (ref 14).

The organising frame is **Pearl's causal hierarchy** (p. 1537, refs 21-22): level 1 (association) answers "what is?" through `P(Y|X)`; level 2 (intervention) answers "what if we do?" through `P(Y|do(X))`; level 3 (counterfactual) answers "what would have been?". Healthcare would benefit from levels 2 and 3; standard models operate at level 1. The load-bearing statement is the causal hierarchy theorem — information at higher levels cannot be derived from lower ones without additional causal assumptions — which the paper says "partially explains why" no amount of architectural sophistication or training scale lets an associational model reliably answer the interventional and counterfactual questions.

The graph half of the argument is that biomedical systems already are networks — brain connectivity, disease comorbidity graphs — making graph representations "a helpful framework for encoding biological relationships", and GNNs learn over them by iterative message passing. But standard GNNs "inherit the limitations of supervised learning" and "treat all network edges equally regardless of the underlying causal structure" (p. 1537).

## Methods

This is a review; there is no study design, no cohort and no analysis of data. What stands in for methods is the apparatus by which it organizes the field, and that apparatus is worth separating from the survey.

**The five capabilities.** Methodological advances are organized by the clinical capabilities they enable (p. 1541): disentangling causal signal from confounding; predicting interventional effects without experimental data; generating counterfactuals for personalized medicine; achieving robustness across heterogeneous settings; and ensuring causal fairness. Each capability is paired with the assumption burden it carries — disentanglement assumes observed graphs decompose into causal and non-causal parts; structural causal methods require graph specification and causal sufficiency; invariant learning assumes causal relationships hold across environments while spurious ones shift; causal fairness requires a correctly specified graph relating sensitive attributes to outcomes.

**The tier framework**, introduced at p. 1541 and defined in full at p. 1550, is the paper's own contribution and the thing the rest of the argument leans on:

| Tier | Name | What it claims | What it must show |
|---|---|---|---|
| 1 | causally inspired | causal concepts in architectural design, no explicit causal claim | the assumptions of Table 1 are not required |
| 2 | causally structured | learns causal structure or estimates causal effects | assumptions plausible and supported by domain knowledge; validated by consistency with external knowledge rather than by novel discovery |
| 3 | causally validated | discovery of previously unknown causal relationships | triangulation of biological plausibility with the proposed mechanism, replication across two or more independent cohorts, validation through experiments or prospective intervention studies, and sensitivity analysis demonstrating robustness, using E-values for strong claims; also empirical validation that the assumptions hold in the specific application context |

*(The table above is a wiki-side rendering of definitions given as running prose on p. 1550 and named in the Table 1 footnote; the article prints no such table.)*

**Table 1** (p. 1542) maps five method classes to their assumptions, causal claim and tier: disentanglement and invariant learning (DisC, CI-GNN, IGCL-GNN, DIR) at tiers 1 and 2; interventional prediction (Zečević et al., RC-Explainer, CAL, PDGrapher, CXGNN) at tiers 1 and 2; counterfactual generation (CLEAR, Huang et al.) at tiers 1 and 2; causal discovery (CiGNN, CautionGCN) at tiers 1 and 2; fairness constraints (Plecko et al., Zhang et al., path-specific methods) at tier 2. **No row reaches tier 3.** A footnote marks methods developed outside clinical settings, and states that "Assumptions are stated at the method-class level; individual methods may impose stronger or weaker versions."

**Table 2** (p. 1543) is the comparative method table, one row per clinical task — diagnostic subtyping, cancer classification, seizure prediction, complication prediction, drug recommendation, combination therapy, blood-pressure monitoring, spatiotemporal imputation, cognitive decline — each with its key innovation and potential clinical impact. **Table 3** (p. 1547) is the synthesis table, mapping each of the five capabilities to a clinical application and to the role it would play inside a digital twin.

**Node resolution is treated as a modelling choice with causal consequences**. Nodes "may represent entities at vastly different levels of abstraction, such as individual genes versus pathways, single neurons versus brain regions and specific metabolites versus metabolic modules", and this granularity "determines the content of the causal relationships described and the interventions the graph implies" (p. 1538). The paper says the authors "tried to note the resolution at which different" methods operate, and returns to the point at p. 1550 as a validation problem: an aggregate node such as "prefrontal cortex" or "inflammation" makes experimental validation ambiguous, because interventions on sub-components need not test the aggregate claim. There the point is framed in interventionist terms, "causal relationships are defined relative to interventions that could, in principle, be performed", and the paper proposes "[e]xplicit specification of node semantics in causal graph reporting, analogous to intervention definitions in clinical trial protocols" (p. 1550).

**Different biological networks are graded by how much causal weight they carry** (p. 1538). Gene regulatory networks inferred from observational expression data risk conflating correlation with causation; ODE-based systems-biology models for metabolic and signalling dynamics "sit on a different footing as they encode mechanistic hypotheses grounded in biochemical knowledge", although the same sentence qualifies that upgrade, "parameters fitted to observational data may still capture environment-specific rather than invariant relationships"; protein-protein interaction networks "mix direct physical interactions with indirect associations mediated through protein complexes, making their causal interpretation uncertain". The conclusion drawn is a proposal, and the page marks it as the paper's own voice: physiological or biological networks "are better treated as candidate causal structures that require validation through interventional evidence" (the sentence straddles the page break, pp. 1538-1539).

## Identification

Identification is where this paper is most explicit, and Box 1 (p. 1540) carries the formal statements.

**The structural causal model.** An SCM $`\mathcal{M} := \langle U, V, F, P(U)\rangle`$ has exogenous variables $`U`$ representing unmodelled background factors, endogenous variables $`V`$ defined by structural equations $`V_i = f_i(pa(V_i), U_i)`$, and $`P(U)`$ governing exogenous randomness (ref 21). The induced causal graph $`\mathcal{G}(\mathcal{M})`$ contains a directed edge $`V_j \to V_i`$ for each $`V_j \in pa(V_i)`$. Box 1's SCM subsection stops there; the Markov factorization $`P(V_1, \dots, V_m) = \prod_i P(V_i | pa(V_i))`$ is stated in the body section on the causal graph framework instead (p. 1538, ref 21).

**Intervention.** $`do(X = x)`$ replaces the structural equation for $`X`$ with $`X := x`$ and removes incoming edges in the graph; $`P(Y|do(X = x))`$ differs from $`P(Y|X = x)`$ "whenever confounding exists". In the body this is called "graph surgery", explicitly "adapted from Pearl's mini-surgery term" (p. 1538).

**Identifiability and do-calculus.** $`P(Y|do(X))`$ is identifiable if it can be expressed in terms of the observational distribution $`P(V)`$ given the causal graph. Box 1 states all three do-calculus rules with their d-separation side conditions, and glosses them: rule 1 permits ignoring observations on variables that do not affect the outcome through paths independent of the intervention; rule 2 allows converting interventions to observations when the appropriate conditional independence holds; rule 3 enables removing interventions when they do not influence the outcome through certain graph paths.

**Counterfactuals.** For unit $`u`$ and intervention $`X = x`$, $`Y_x(u)`$ is computed by abduction (infer $`U = u`$ from observed data), action (modify the SCM to $`\mathcal{M}_x`$ with $`X := x`$), and prediction (evaluate $`Y`$ under $`\mathcal{M}_x`$ with $`U = u`$), citing ref 51. Box 1 notes this "enables patient-specific predictions unavailable from population-level interventional distributions".

**The assumptions that actually bind.** The paper's own list of "the assumptions on which causal methods depend" is "faithfulness, causal sufficiency and positivity" (p. 1551). It ties **faithfulness** to causal discovery, whose methods "typically operate under assumptions of causal sufficiency and faithfulness" (p. 1546; Table 1, p. 1542), and **causal sufficiency** more widely, including to structural causal methods (p. 1541), and it says healthcare data often violate causal sufficiency. Automated causal structure learning "requires the assumption of 'causal sufficiency' that there are no unmeasured common causes and no selection bias, but healthcare data often violate this condition" (p. 1549); when treatment decisions depend on unmeasured clinical judgement, patient preferences or institutional practices, "even sophisticated causal GNN architectures risk learning spurious relationships that appear causally valid under their structural assumptions but are driven by residual confounding" (pp. 1549-1550 — this sentence also straddles the page break). Violations of the Table 1 assumptions, "especially causal sufficiency in the presence of unmeasured confounding, invalidates the causal interpretation of model outputs regardless of predictive performance" (p. 1550).

**The bridge claim to GNNs**, which is the paper's theoretical hinge, is attributed to ref 52 (Zečević et al.): GNNs can represent SCMs' structural mechanisms, capturing the associational and interventional levels (p. 1542), and for a defined model class (the interventional variational graph autoencoder) "causal effect identifiability is equivalent to standard graph identifiability" (p. 1540). The paper says that this model class "can, in principle, distinguish causal from associational structure", and adds that "practical validation has been limited to synthetic settings".

**Fairness is stated interventionally.** Interventional fairness requires $`P(\hat{Y} = y|do(A = a)) = P(\hat{Y} = y|do(A = a'))`$ for all outcomes and attribute values (p. 1545, ref 18). In the standard fairness model, with sensitive attribute $`A`$, confounders $`Z`$, mediators $`W`$ and outcome $`Y`$, the total variation decomposes into counterfactual direct, indirect and spurious effects, each along a distinct pathway (ref 18); a causally S-fair predictor constrains a chosen set $`S`$ of pathways to transmit no discriminatory signal while preserving the causal structure along the pathways outside $`S`$ (ref 43). The paper argues that some clinical deployment decisions require at least level 2 reasoning, and gives the ground plainly: "A model can satisfy statistical parity while leaving the discriminatory causal mechanisms in the data-generating process intact."

## Results

The Perspective reports no data analysis of its own. What follows are the empirical claims it transcribes from the reviewed literature, kept as its citations rather than asserted independently; where a number is the paper's own arithmetic it is marked as such.

**The disconfirming result, which the paper foregrounds rather than buries** (p. 1549, ref 131 = Nastl & Hardt 2024). Across 16 prediction tasks in healthcare, employment, education and social policy, each with multiple deployment environments, predictors using **all** available features regardless of causality achieved superior accuracy both in-domain and out-of-domain relative to predictors restricted to causal features. Even the absolute accuracy drop from training to deployment was no better for causal predictors than for models exploiting all correlational patterns. Causal ML methods designed for domain generalization did not improve on standard predictors trained on arguably causal features, with their performance typically falling between models trained on conservative and inclusive causal feature selections. Causal discovery algorithms "either failed to execute on real-world datasets or selected variables, offering no advantage over expert-curated selections". Complementary synthetic experiments confirmed that a *substantial* distributional shift is required for causal features to achieve superior out-of-domain accuracy, suggesting that when shifts are modest "the predictive information lost by discarding non-causal features may outweigh the robustness gained".

**Benchmark evidence** (refs 57, 132). CausalBench, on large-scale single-cell perturbation data, found that poor scalability limits the performance of current network-inference methods, and that established **interventional** methods did not outperform observational-only approaches in the initial evaluation; methods from a subsequent community challenge did achieve substantially higher performance, but required designs "that avoided common assumptions such as acyclicity and causal sufficiency" (p. 1550). BrainGB showed BrainGNN could exhaust memory on large datasets, and although GNNs "outperformed shallow baselines even on some small datasets", performance gains were "inconsistent and dataset-dependent" (p. 1549).

**The one hard latency number**, given in Box 2 (p. 1549): CI-GNN performs causal subgraph identification on **116-node** brain networks at **32.8 ms per instance** at inference (ref 64), which the paper reads as suggesting GNN-based causal reasoning "could meet latency requirements on moderately sized graphs". Box 2's scaling premise is that the number of possible DAGs grows super-exponentially in the number of variables, with human cells framed as roughly **20,000** protein-coding genes (ref 37) for context.

**Applications, with their reported findings.** CI-GNN on REST-meta-MDD gave far sparser cerebellar connectivity than standard GNN explainers had found, and in **leave-one-site-out cross-validation across 17 ABIDE sites** exceeded a comparison method's accuracy at most sites (p. 1542). CRec improved recommendation accuracy on **MIMIC-III and MIMIC-IV** over methods that do not account for the confounding it addresses; CausalMed achieved the highest recommendation accuracy on the same two datasets with drug-drug interaction rates comparable to safety-focused baselines (pp. 1545-1546). PDGrapher ranked ground-truth therapeutic targets higher than the next best method across cancer cell lines using chemical perturbation data, and across **nine** cell lines with chemical perturbations identified effective perturbagens in a greater proportion of test samples than competing methods, with competitive performance on **ten** genetic perturbation datasets (pp. 1543, 1546). Feng et al. modelled inter-organ coupling in sepsis on **10,181** ICU patients with external validation on a further **6,208**, finding three phenotypes that predicted in-hospital mortality more accurately than SOFA or APACHE II alone (p. 1547, ref 104).

**The fairness results read differently under decomposition** (p. 1545, ref 86). Plecko et al. compared Indigenous versus non-Indigenous patients in Australia and African-American versus white patients in the USA: the mortality disparity "pointed in opposite directions in the two cohorts", yet the causal decomposition revealed consistent mechanisms across both — along the indirect pathway minority patients faced higher mortality driven by worse chronic health, greater illness severity and a higher proportion of urgent admissions, while the direct effect of minority status was *protective*, attributed to a selection effect whereby poorer primary-care access brings less severe, potentially preventable conditions to the ICU. Zhang et al. found women and Black patients less likely to receive coronary artery bypass grafting (ref 87). The paper's own reading: "standard observational metrics can mask allocation disparities, or even reverse their apparent direction, that become visible only through causal decomposition."

**The one quantified debiasing result** is Obermeyer et al.'s (p. 1545, ref 1): replacing a cost-based prediction label with a combined health cost index "reduced racial bias by 84% without altering the model architecture or its input features".

**Box 3 (p. 1551) is an explicitly hypothetical worked example**, and the page marks it so because its numbers look like findings and are not. Taking a causal GNN edge from amyloid-beta deposition to cognitive decline in Alzheimer's disease, it scores five evidence strands — biological plausibility $`S_{bio} = +1`$, replication $`S_{rep} = +1`$, experiments $`S_{quasi} = -1`$, prospective validation $`S_{prosp} = -1`$, sensitivity analysis $`S_{sens} = 0`$ with a stated E-value of 1.8 — and aggregates them with fixed weights to $`AES = 0.20(+1) + 0.25(+1) + 0.30(-1) + 0.15(-1) + 0.10(0) = 0.00`$. The negation fidelity matters here, and it turns on two stipulating verbs the box itself supplies: it says "suppose that Mendelian randomization studies using genetic variants affecting amyloid production demonstrated no causal effect on cognitive decline" and "assume that multiple phase III clinical trials of amyloid-reducing therapies show minimal cognitive benefit despite substantial plaque reduction". These are stipulations inside an illustration, not reported trial results, and the weights are asserted without derivation.

**Box 4 (p. 1552) is likewise an imagined workflow**, headed as such: a 68-year-old with type 2 diabetes, hypertension and early-stage chronic kidney disease on metformin and lisinopril, for whom the model compares amlodipine (12% cardiovascular risk reduction, neutral eGFR), chlorthalidone (18%, -8% annual eGFR decline) and spironolactone (22%, +4% eGFR preservation) and recommends spironolactone. **These are invented illustrative outputs, not measured effects.** The box's own validation note is careful in a way worth preserving: the FIDELIO-DKD trial supports mineralocorticoid receptor antagonism in diabetic kidney disease "albeit with finerenone rather than spironolactone" (ref 151), so the support is class-level and "drug-specific validation would require further evidence".

## Figures

> **Extraction provenance.** The Docling sidecar (wrapper v0.7) returned **six** crops, of which **four show the article's three figures** and two show no figure of the article. `raw/fig-01-page-1.png` is the **ExLibris RapidILL vendor logo from the interlibrary-loan cover sheet** — it belongs to the delivery wrapper, not to the article, and its presence is a direct consequence of the cover sheet occupying PDF p. 1; `raw/fig-02-page-2.png` is an 898-byte badge on the article's first page, the "Check for updates" Crossmark mark. Each was opened and inspected rather than inferred from filename or size. Both carry `fig_label: null`, `caption: null`, `caption_tier: null` and `caption_quality: low-needs-review` in the manifest, and neither is given a per-figure block below. **One figure is split: Docling cut Fig. 2 into two crops**, `fig-04-page-7.png` (panel **a** alone, captioned at tier 1) and `fig-05-page-7.png` (panel **b** alone, with no caption at all) — so the manifest's six entries correspond to three figures, one of which is halved, and a count of manifest rows is not a count of figures here. Fig. 1's caption was captured only at **tier 3** (page-adjacency) and is truncated at "…solutions using", so the caption below is transcribed from the text layer and confirmed against the rendered page image. Both transcribed captions omit the article's in-caption superscript reference markers (149 on Fig. 1; 63 and 52 on Fig. 3) per normalization 2, and the article's trailing BioRender credit lines (Fig. 1: "Panel a part (3) created in BioRender; Buhlan, M. https://biorender.com/4l5yet5 (2026)."; Fig. 3: "Figure created in BioRender; Buhlan, M. https://biorender.com/a9nupk1 (2026)."), which no declared normalization covers. The manifest's `docling_version` is unrecorded (`TimeoutExpired` on the `docling --version` probe) — a gap in extraction-tool provenance, not an extraction failure. The wrapper's `attribution` strings are single-author (`Mesinovic (2026)`) where Convention 11 asks for all co-authors, so the captions below name all three; the `manifest.json` fields are left **unedited** because the same convention makes the extraction output ground truth that is never hand-edited, and the manifest's own caveat records the gap. **The two clauses are in genuine tension and this page does not resolve it** — the unedited field is not claimed as compliant, only as unaltered.
>
> **Every figure-internal claim below was read off a rendered page image, not off the text extract**, and that is a hard gate rather than a nicety on this PDF: rasters are present, so the text layer reports "absent" and "unreachable" identically. Fig. 1's internal strings *do* partly reach the text layer and Fig. 2b's annotation does too, which is precisely why neither "figure text is reachable" nor "figure text is unreachable" is safe as a blanket assumption here — it was checked per figure.

### Fig. 1 (p. 1539)
![Fig. 1](../source-figures/mesinovic-2026-causal-graph-neural-networks-healthcare/raw/fig-03-page-5.png)

*Fig. 1 | Limitations of traditional machine learning and solutions using causal GNNs. a, Clinical failure modes illustrate limitations of correlation-based models in healthcare deployment. (1) Vulnerability to distribution shift: a screening system achieves 94% accuracy at the training institution (hospital A), but performance collapses to 73% at deployment sites (hospital B), for example, owing to spurious correlations with site-specific protocols and patient demographics rather than causal disease mechanisms. Feature distributions show that spurious features (red, site-specific) undergo a distributional shift, while causal features (blue, disease markers) remain invariant across environments. (2) Lack of mechanistic insight: traditional models operate as black boxes, learning associations between age, treatment and comorbidity without identifying the underlying causal pathways. Question marks indicate uncertain causal relationships that cannot be disentangled from observational data alone. (3) Counterfactual blindness: associational models trained on observational data (treatment A, 87% 5-year survival) cannot simulate alternative treatment scenarios (treatments B and C) marked with prohibition symbols, as they lack the structural causal knowledge required for personalized interventional reasoning. b, Causal GNNs offer some solutions through causal inference. (1) Causal invariance learning: multi-environment optimization finds stable causal relationships (blue nodes) while suppressing environment-specific spurious correlations (orange nodes), ensuring robust generalization under distribution shift through invariant risk minimization. (2) Causal digital twin for counterfactual generation: integration of multimodal patient data (shown as concentric rings) constructs patient-specific SCMs of disease mechanisms. Do-operator helps simulate unobserved treatment scenarios and generate counterfactual predictions (treatment B, 73%; treatment C, 95% 5-year survival) through interventional inference without requiring empirical observations. BCS, breast-conserving surgery; HR-, hormone receptor-negative. This figure shows a subset of treatment options and does not represent the entire range of possible interventions. [...] Source: Mesinovic M, Buhlan M, Zhu T (2026), Nature Biomedical Engineering 10:1536-1556, p. 1539.*

*Figure from Mesinovic et al. (2026), [original source](https://doi.org/10.1038/s41551-026-01742-3). © its authors or publisher; not covered by this repository's licence.*

Panel content beyond the caption, read from the rendered page image. **a(1)** — two stacked density plots, `Hospital A: training distribution` above `Hospital B: deployment distribution`, each with `Density` (0 to 0.5) against `Feature value` (-4 to 8); a red ✗ sits on the arrow between them, and the lower panel carries the label `Distribution shift`. The legend defines `Causal features (disease markers)` in blue and `Spurious features (site-specific)` in orange, which the caption calls red. **The caption's 94% and 73% accuracy figures appear nowhere in the panel** — the plots show densities only, so those two numbers are caption-borne assertions rather than anything the figure displays. **a(2)** — a small graph with three labelled nodes, `Age`, `Treatment` and `Comorbidity`, connected through unlabelled grey nodes, with `?` marks on the edges. **a(3)** — `UICC–AJCC Stage II breast cancer, HER2+, HR-` feeding three arms, each ending in `5-year survival ?` above an empty grey bar (the prohibition symbols that the caption gives to treatments B and C are not in the panel): Treatment A is `Neoadjuvant chemotherapy + trastuzumab`; Treatment B adds `BCS + radiation`; Treatment C adds `Neoadjuvant chemotherapy + trastuzumab + pertuzumab`. **b(1)** — a `Causal feature` (blue) and a `Spurious feature` (orange, dashed) with `Unstable shifts`, and an arrow labelled `Causal invariance learning identifies stable mechanism`. **b(2)** — concentric rings labelled `Imaging`, `EHR`, `Genomics`; `Learn causal graph` pointing to a four-node graph of `Outcome`, `Disease mechanism`, `Treatment` (dashed) and `Patient state`; three filled orange bars, `Treatment A 5-year survival 87%` marked `Observed`, `Treatment B 5-year survival 73%` and `Treatment C 5-year survival 95%` both marked `*Alternative`. Note that **73% does double duty** in this figure — it is the deployment-site accuracy in the caption's a(1) and treatment B's survival in b(2) — which is a coincidence of the illustration, not a relationship.

### Fig. 2 (p. 1541)
*One figure, two crops: Docling segmented panel a and panel b separately, so both are shown here under the single heading the article's own numbering warrants.*

![Fig. 2, panel a](../source-figures/mesinovic-2026-causal-graph-neural-networks-healthcare/raw/fig-04-page-7.png)
![Fig. 2, panel b](../source-figures/mesinovic-2026-causal-graph-neural-networks-healthcare/raw/fig-05-page-7.png)

*Fig. 2 | Conceptual framework of theoretical advantages of causal over associational inference across Pearl's causal hierarchy. a, Difference between associational and interventional performance predicted by causal hierarchy theory. The 'causal gap' quantifies expected performance loss when models trained on observational data are applied to interventional queries, and associational patterns may not hold under intervention. b, Robustness to simulated unmeasured confounding. Conceptual curves show the theoretical expectation that traditional methods degrade more steeply as unmeasured confounder strength increases, while causal architectures that model confounding structure are expected to maintain robustness. Confounding strength parameterized as the maximum risk ratio for unmeasured confounder associations with treatment and outcome. The shaded regions represent idealized uncertainty bands with expected variance patterns. Causally inspired GNN (tier 1) denotes architectures using causal concepts, such as invariance regularization to improve robustness without explicit causal claims. Causally validated GNN (tier 3) denotes methods whose causal claims are corroborated through multimodal evidence triangulation. See the section 'The validation crisis' for definitions. Source: Mesinovic M, Buhlan M, Zhu T (2026), Nature Biomedical Engineering 10:1536-1556, p. 1541.*

*Figure from Mesinovic et al. (2026), [original source](https://doi.org/10.1038/s41551-026-01742-3). © its authors or publisher; not covered by this repository's licence.*

Panel content read from the rendered page image, and **panel b contradicts its own caption**. **2a** — `Association performance (level 1)` on the x-axis (0.65 to 0.95) against `Intervention performance (level 2)` on the y-axis (0.50 to 0.95); the legend is `Traditional GNNs` (orange circles), `Causal GNNs` (blue squares) and `Perfect generalization` (dashed diagonal); a shaded orange wedge below the diagonal is annotated `Causal gap`. Most of the blue squares sit near the diagonal and most of the orange circles well below it, which is the direction the caption describes. Note the axis reads `Intervention performance`, where panel b's reads `Interventional performance` — a small internal inconsistency in the paper's own labelling.

**2b** — `Confounding strength` on the x-axis (0 to 1.0) against `Interventional performance` on the y-axis (0.3 to 1.0). The legend reads `Traditional (level 1)` for the **solid blue** line and `Causal (level 2)` for the **orange dashed** line. Both start near 0.85 at zero confounding. The **blue `Traditional` line declines shallowly**, ending near 0.73 at confounding strength 1.0. The **orange dashed `Causal` line collapses**, ending near 0.46. A callout box reading `Traditional methods degrade rapidly` has a leader line whose terminating dot sits at approximately (0.75, 0.59) — **on the orange dashed `Causal (level 2)` curve**, not on the blue one it names. So the panel's legend, its annotation and the caption's "theoretical expectation that traditional methods degrade more steeply as unmeasured confounder strength increases, while causal architectures that model confounding structure are expected to maintain robustness" cannot all three be right: as printed, the curve labelled *Causal* is the one that degrades rapidly. This is surfaced and **deliberately not repaired** — it is the source's defect, not a transcription one, and it was confirmed on three independent renders (the whole page, a 4.5x magnified crop, and Docling's own panel-b crop) before being written here.

A second, independent caption-panel mismatch sits on the same figure: the caption's closing sentences define `Causally inspired GNN (tier 1)` and `Causally validated GNN (tier 3)` as though they were legend entries, but **neither string appears in either panel** — panel a's legend is Traditional/Causal GNNs and panel b's is Traditional/Causal by *level*.

### Fig. 3 (p. 1544)
![Fig. 3](../source-figures/mesinovic-2026-causal-graph-neural-networks-healthcare/raw/fig-06-page-10.png)

*Fig. 3 | Causal GNN principles illustrated for conceptual brain connectivity analysis. Their application to functional neuroimaging is demonstrated to show their translational potential for clinical contexts. a, Adapted from DisC (debiasing via disentangled causal substructure) framework achieving causal disentanglement through a parameterized edge mask generator that partitions input graphs into causal and spurious subgraphs, each processed by a dedicated GNN encoder. The loss has two components: L_CE, a weighted cross-entropy loss applied to the causal encoder that upweights samples that the bias encoder misclassifies, directing the causal encoder towards features that predict outcomes independently of environmental shortcuts; and L_GCE, a generalized cross-entropy loss that upweights the gradient of the standard cross-entropy loss for the samples with a high confidence, directing the bias encoder towards environment-specific shortcuts. Causal features (Z_C.1-Z_C.4) are decorrelated from spurious features (Z_S.1-Z_S.3) through counterfactual augmentation, in which bias representations are randomly permuted across training graphs. b, Conceptual illustration of interventional reasoning on brain graphs, grounded in the framework of Zečević et al. The figure depicts how such an architecture could map functional brain connectivity to a causal latent space and then apply Pearl's do-operator, $`P(\mathbf{D}|do(\mathbf{X} = x))`$, to predict downstream effects of intervening on a specific brain region. Applied to brain networks, this could distinguish neural communication pathways from correlations induced by global arousal or shared confounders. MRI, magnetic resonance imaging. [...] Source: Mesinovic M, Buhlan M, Zhu T (2026), Nature Biomedical Engineering 10:1536-1556, p. 1544.*

*Figure from Mesinovic et al. (2026), [original source](https://doi.org/10.1038/s41551-026-01742-3). © its authors or publisher; not covered by this repository's licence.*

Panel content beyond the caption, read from the rendered page image. **3a** — a stack of brain slices labelled `For example, cortical functional MRI datasets of n_x patients` feeds an `Edge mask generator`, which splits into a `Causal edge mask` and a `Spurious edge mask`; `Loss enforces independence` sits below the generator with `L_CE` and `L_GCE`. The causal branch yields `Causal features` with four latent nodes `Z_C.1` to `Z_C.4` and terminates at `Prediction (stable across environments)`; the spurious branch yields `Spurious features` with three nodes `Z_S.1` to `Z_S.3` and terminates at `Discarded (environment-specific)`. **The four-and-three node counts in the panel match the caption exactly**, which is worth stating given that the companion figure's caption does not match its panel. **3b** — the same brain-slice input feeds an `Interventional encoder with do-layers`, then `Latent space Z (causal)`; a highlighted box `Intervention do(X = x)` feeds an `Interventional decoder with do-layers` containing $`do(\mathbf{X})`$, with output $`P(\mathbf{D}|do(\mathbf{X}))`$. One small difference to note: the panel prints the output as $`P(\mathbf{D}|do(\mathbf{X}))`$ while the caption writes it as $`P(\mathbf{D}|do(\mathbf{X} = x))`$. Transcription note: the subscript separator in `Z_C.1`-`Z_C.4` and `Z_S.1`-`Z_S.3` follows the text layer's period, because a period and a comma cannot be told apart at render resolution; the conditioning bar in both `P(D|...)` forms is normalized to ASCII `|`.

## Limitations

The paper has no "Limitations" heading; its self-criticism is distributed mainly through the `Challenges and path forward` section and the conclusion, and is quoted where it occurs above. This section collects **(i)** the limits the paper acknowledges and **(ii)** source-internal defects, surfaced and deliberately not repaired. Bullet headings and connecting prose are this page's wiki voice; everything in quotation marks is the paper's.

**Limits the paper acknowledges.**

- **Causal features may simply not generalize better.** Ref 131's 16-task evaluation is the strongest counter to the paper's own thesis, and the paper reproduces it at length rather than in a footnote. Its own conclusion from this and the other empirical limitations of the section — that methods are most justified when failure modes are "clinically relevant and sufficiently severe to justify the additional computational overhead", and that otherwise "correlation-based approaches remain appropriate and more practical" (p. 1550) — is a genuine scope restriction on the whole Perspective.
- **Unobserved confounding "remains a limitation that architectural innovation struggles to overcome".** Automated causal structure learning "requires the assumption of 'causal sufficiency'", and healthcare data "often violate this condition" (p. 1549).
- **The validation problem.** "Ground truth causal structures remain unknown for most biomedical systems; thus, direct validation of learnt causal graphs is extremely difficult" (p. 1550), and standard metrics "measure association rather than causation".
- **Sample size.** Brain connectivity graphs of hundreds to thousands of nodes against small cohorts pose "a substantial risk of overfitting", and "regularization strategies developed for standard GNNs do not necessarily transfer to causal architectures with additional structural constraints" (p. 1549).
- **Computation.** Box 2's premise is that exhaustive causal discovery is intractable beyond modest sizes; the conclusion concedes that costs "restrict causal discovery and multi-environment optimization to offline research settings, far from the real-time demands of clinical deployment" (p. 1552).
- **Resolution mismatch.** Aggregate nodes make experimental validation ambiguous, and interventions on sub-components "may not test the aggregate causal claim, whereas aggregate-level interventions may be infeasible or imprecise" (p. 1550).
- **The digital twin is explicitly aspirational.** The paper says so itself at p. 1538, marking `Towards causal digital twins` as articulating "an aspirational framework ... whose full realization remains prospective", and at p. 1548 that no current methodological work "yet delivers a complete causal digital twin". The page preserves that separation because the abstract's language ("could support in silico clinical experimentation") is easy to read more strongly than the body supports.
- **Out of scope by the paper's own statement** (p. 1551): small neuroimaging cohorts, inter-site heterogeneity and harmonization, **time-varying confounding**, which "standard cross-sectional causal graphs cannot accommodate", and missing data in EHRs, which "remains widespread yet is poorly handled in existing causal GNN models", where "no single imputation strategy dominates across missingness scenarios" and where "integrating principled missing data methods into graph-based causal frameworks is largely unexplored". Of the inter-site heterogeneity the paper adds that the invariant learning approaches it discusses "do not fully resolve these domain adaptation challenges".
- **Translation and regulation, the paper's own closing barriers** — recorded here because this page reports the interpretability problem as a defect of *traditional* models — the Fig. 1 caption transcribed in § Figures reads "traditional models operate as black boxes", and § Background names the same failure inside the triple crisis ("struggle to provide reliable mechanistic insight", said there of models generally rather than of traditional ones), and the paper's closing section states that the graph side does **not** escape it: "[t]he representations that these networks learn can be difficult to map onto clinical concepts directly, and bridging that disconnect requires dedicated translation frameworks" (p. 1550). The clinician-in-the-loop remedy it proposes is explicitly unfinished — iterative refinement, whereby data-driven discovery is tested against expert knowledge, is "important for building clinical trust, although formalizing it within deployment pipelines **remains an open problem**" (p. 1551) — and the institutional half is stated just as plainly: "[o]n the regulatory side, existing frameworks **have not kept pace**" (p. 1551). These are limitations of the paper's own programme, the graph methods included, which is why they sit here rather than in the method-by-method grading above.
- **A reporting standard for causal claims, proposed.** Where published causal claims leave their assumptions unstated, the paper proposes a reporting remedy: "[s]tandardized reporting could help", with "analogous guidelines for causal claims" on the model of CONSORT for randomized trials and STROBE for observational studies (p. 1551). That p. 1551 passage is the antecedent of the "None of this will happen through methodology alone" quotation in `## Quotes`.
- **Further limits stated along the way.** Knowledge-guided methods "inherit the epistemic status of their knowledge sources, which may conflate correlation with causation" (p. 1541). Causal GNNs "might depend on well-specified graph topologies and fare poorly with the kind of unstructured, free text information that LLMs handle with ease" (p. 1548). "Integrating multimodal biomedical data is a separate and substantial challenge" (p. 1548), and "[t]emporal alignment is also difficult" (p. 1549). Extending regulatory frameworks to patient-specific treatment optimization "requires new guidance", and "[q]uestions of liability when predictions are wrong, intellectual property over patient-specific models and equitable access to computationally intensive tools all need policy attention" (p. 1549). Box 2 closes its empirical reference point with "[t]he challenge is reaching larger-scale networks at comparable speed" (p. 1549). The CausalBench community-challenge result is read as "suggesting that standard causal discovery frameworks may need substantial adaptation for gene regulatory network inference from single-cell data" (p. 1550). And the paper draws from its empirical limitations that "causal GNNs should be deployed with appropriate epistemic humility" (p. 1550).

**Source-internal defects, recorded and not reconciled.**

- **Box 2 mis-cites PDGrapher as ref 61.** In the strategies table, the `Structural priors` row gives its example as `PDGrapher61`. Reference 61 is Goh & Wong, *Protein complex-based analysis is resistant to the obfuscating consequences of batch effects—a case study in clinical proteomics*, BMC Genomics 18, 142 (2017) — a batch-effects paper cited for that purpose at p. 1539. PDGrapher is **ref 58** (Gonzalez et al., *Nat Biomed Eng* 10, 1008-1025, 2025) everywhere else in the article, including Tables 1, 2 and 3 and four separate body passages.
- **Box 2 also mis-cites AVICI as ref 134.** Reference 134 is Alaa & Van Der Schaar, *Validating causal inference models via influence functions* (ICML 2019). The amortized-inference method the row describes is ref **130** (Lorch et al., *Amortized inference for causal structure learning*, NeurIPS 35), which the body cites for exactly that claim on the same page, in the 'Computational reality' paragraph, which itself points to Box 2. Two mis-numbered citations in one two-row table.
- **Fig. 2b contradicts its caption**, as set out in `## Figures`: the curve the legend labels `Causal (level 2)` is the one that collapses, and the `Traditional methods degrade rapidly` annotation points at it.
- **Fig. 2's caption defines two tier names that appear in neither panel** (`Causally inspired GNN (tier 1)`, `Causally validated GNN (tier 3)`).
- **Axis-label inconsistency within Fig. 2**: `Intervention performance` in panel a, `Interventional performance` in panel b.
- **Dropped words at p. 1536**, in the pneumonia example: "a confounding pattern that could have led to dangerous triage decisions had the ployed clinically" — the text between "the" and "ployed" is missing in the printed text, and the intended reading is evidently *had the model been deployed clinically* — that reconstruction is this page's, set in italics rather than quotation marks precisely because it is not what the article prints. Recorded as a printed-text defect rather than an extraction artefact, because it reproduces identically on the rendered page.
- **A tier to which Table 1 assigns no method.** The framework's tier 3 is defined at p. 1550 and named in Fig. 2's caption, but Table 1 assigns no method to it. This is arguably the paper's point rather than an error, and it is listed here because the two readings are not distinguishable from the text: the article never says in as many words that no reviewed method is causally validated.
- **A self-citation not marked as one.** Ref 118 (Mesinovic, Watkinson & Zhu, *Explainability in the age of large language models for healthcare*) shares this Perspective's first and last authors; it is cited twice on p. 1548 in the ordinary way, with no self-citation note. Normal practice, recorded only because a reader tracing the LLM claims should know.

## Connections

- [src-feuerriegel-2024-causal-machine-learning-treatment-outcomes](src-feuerriegel-2024-causal-machine-learning-treatment-outcomes.md) (extends) — the companion causal-ML Perspective, and the relationship is explicit rather than thematic: Feuerriegel et al. 2024 is this paper's **ref 133**, cited for validation standards and triangulation (p. 1550). Feuerriegel works mainly in the potential-outcomes idiom; Mesinovic works in the Pearl idiom over graphs.
- [src-fan-2026-tte-bias-statistical-vs-deep-learning](src-fan-2026-tte-bias-statistical-vs-deep-learning.md) (contradicts) — partially, and the tension is worth keeping. Fan et al. evaluate four adjustment strategies, one of them deep learning, inside a target-trial emulation and find that no method reproduces the RCT benchmarks; Mesinovic argues architecture can encode causal structure. Neither refutes the other, but a reader who takes only one will over-read it.
- [src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects](src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects.md) (grounds) — the DAG and d-separation machinery Box 1 states formally.
- [d-separation](../concepts/d-separation.md) (depends-on) — the side conditions on all three do-calculus rules are d-separation statements in manipulated graphs.
- [backdoor-path](../concepts/backdoor-path.md) (uses) — CAL's back-door adjustment to block the shortcut path (p. 1542); the paper also invokes front-door adjustment for Casper (p. 1547).
- [confounding](../concepts/confounding.md) (assumes) and [selection-bias](../concepts/selection-bias.md) (assumes) — causal sufficiency is stated as "no unmeasured common causes and no selection bias" (p. 1549) — a conjunction, so both are inside the one assumption.
- [positivity](../assumptions/positivity.md) (assumes) — named in the causal-washing passage as one of the three assumptions whose omission makes it difficult to assess whether the claimed inferences are valid (p. 1551).
- [intervention-effect](../concepts/intervention-effect.md) — the paper formalizes intervention by the do-operator (Box 1, p. 1540). Linked for that reason and not for membership: Dictionary Row 28 separates the two by **reference condition**, and `do(X = x)`, which replaces the structural equation for $`X`$ (Box 1), falls on this page's reading on the exposure-effect side, whereas that page's subject is the natural-course-anchored estimand reporting burden averted. The paper names no natural course and no intervention effect in Row 28's sense anywhere.
- [src-haneuse-2019-e-value-unmeasured-confounding](src-haneuse-2019-e-value-unmeasured-confounding.md) (uses) — the E-value is the sensitivity instrument tier 3 names "for strong claims" (p. 1550) and supplies Box 3's stated value of 1.8.
- [src-lawlor-2017-triangulation-aetiological-epidemiology](src-lawlor-2017-triangulation-aetiological-epidemiology.md) (grounds) — ref 137, cited with ref 133 for the multimodal evidence triangulation (p. 1550) that tier 3 requires.
- [src-shapland-2024-quantitative-evidence-triangulation](src-shapland-2024-quantitative-evidence-triangulation.md) and [src-gutierrez-2025-evidence-triangulation](src-gutierrez-2025-evidence-triangulation.md) — two other triangulation pages of the vault, for comparison with Box 3's weighted aggregate score, which is a fixed-weight sum of +1/-1/0 strand scores (p. 1551) rather than a pooling of effect estimates, though the paper does not cite either.
- [src-moccia-2024-machine-learning-causal-inference](src-moccia-2024-machine-learning-causal-inference.md) (extends) — machine learning inside causal inference for epidemiology, the non-graph counterpart.
- [src-li-2024-sta640-ch05-sensitivity-analysis](src-li-2024-sta640-ch05-sensitivity-analysis.md) (grounds) — sensitivity analysis to unmeasured confounding, which p. 1550 cites via E-values and omitted-variable-bias frameworks.
- [src-krieger-2016-tale-wagged-by-the-dag](src-krieger-2016-tale-wagged-by-the-dag.md) — a standing caution against treating the DAG as the whole of causal explanation.
- [vague-intervention](../pitfalls/vague-intervention.md) — the vault's potential-outcomes name for the problem the paper states in interventionist terms at p. 1550, where an aggregate node's interventions "may be infeasible or imprecise" and specifying node semantics, like intervention definitions in trial protocols, "would help clarify" what experiments could validate the claims. The mapping is the vault's, not the paper's.

## Common confusions

- **Prognostic (factual) prediction vs Counterfactual prediction** — the Disambiguation Dictionary row this paper sits squarely on. Its thesis is that standard models operate at level 1, which suffices for many pattern-recognition tasks, while clinical decision-making often requires interventional reasoning (pp. 1537, 1540). In the row's terms, the first is outcome risk under whatever care the data recorded, and the second needs an estimand containing a "what if". The paper reaches that boundary from the graph side. A term caution: the row's "what if", risk under a specified hypothetical intervention, is in this paper's terms an interventional, level-2 query, "what happens if we administer treatment T?", which "requires estimating" $`P(Y|do(T))`$ (p. 1540), whereas "counterfactual" in § Background and § Identification is Pearl's level 3, the unit-level $`Y_x(u)`$ whose patient-specific predictions Box 1 calls "unavailable from population-level interventional distributions" (p. 1540). The Fig. 1 caption brings the two words together in "counterfactual predictions … through interventional inference" (p. 1539); Dictionary Row *Rung-2 interventional query vs Rung-3 counterfactual query* separates the two.
- **Identification vs Estimation** — Box 1's *Causal identifiability* subsection, with its do-calculus rules, is about identification (is $`P(Y|do(X))`$ a function of the observational distribution given the graph?), and the paper is careful that good predictive performance is insufficient evidence for a causal claim: "A model can achieve excellent predictive performance while encoding spurious correlations" (p. 1550). Its statement that violation of the Table 1 assumptions "invalidates the causal interpretation of model outputs regardless of predictive performance" (p. 1550) is the identification-side claim.
- **d-separation vs Statistical independence** — the paper writes the do-calculus side conditions as d-separation in manipulated graphs, and separately names **faithfulness** as an assumption its causal-discovery methods typically carry (Table 1, p. 1542; p. 1546). Those two facts are the dictionary row: d-separation implies independence under the causal Markov assumption, and the converse is faithfulness, a *separate* assumption. The paper lists faithfulness correctly but never connects it to the do-calculus statements, so a reader can miss that the graph-to-distribution bridge runs in only one direction for free.
- **Senses of "identifiability"** (adjacent to Dictionary Row *Identifiability vs Identifying assumption*) — worth flagging because the paper uses "identifiability" in at least three distinct senses: the standard sense of whether an interventional quantity is a function of the observational distribution given the causal graph (p. 1540), ref 52's "neurally identifiable" sense, which is relative to one model class and which the paper states as equivalent to identifiability from the graph and the observational data (p. 1543), and the identifiability "of the learnt graph structure" that causal-discovery assumptions constrain (p. 1546; cf. Table 1, p. 1542). Because the paper states the second as an equivalence, it adds no identification of its own: an effect that the graph and the data do not identify does not become identified through the architecture.
- **Confounding vs Selection bias** — the paper's usage is not uniform. On p. 1540 "confounding may pervade observational healthcare data through indication bias, selection effects and unmeasured factors"; on p. 1549 observational studies are "commonly affected by confounding and selection bias", named as two things, and causal sufficiency is the conjunction "no unmeasured common causes and no selection bias". The dictionary keeps them apart, and the distinction matters here because the protective direct effect on p. 1545 is attributed to a *selection* effect (poorer primary-care access changing who reaches the ICU), which is not a confounding story.
- **Individual treatment effect (ITE) vs Conditional average treatment effect (CATE)** — the paper's patient-level vocabulary sits on this row: "individualized treatment effects" (p. 1540), "generating patient-specific counterfactuals" (p. 1541) and "counterfactual reasoning at the individual patient level" (p. 1548). Box 1's abduction recipe targets a unit-level quantity, $`Y_x(u)`$ (p. 1540). For each other patient-level output (a digital-twin prediction, Box 4's "counterfactual comparison", p. 1552), whether it is a unit-level effect or an average conditional on the patient's covariates is the row's question, to be asked of that output rather than assumed.

## Quotes

> "Healthcare artificial intelligence systems often degrade in performance when deployed across institutions, with documented performance drops and perpetuation of discriminatory patterns embedded in data. This brittleness comes, in part, from learning statistical associations rather than causal mechanisms." (Abstract, p. 1536)

> "The causal hierarchy theorem shows that these levels form a strict hierarchy where information at higher levels cannot be derived from lower levels without additional causal assumptions" (p. 1537 — reference markers 21,23 omitted from the quotation)

> "This partially explains why purely associational machine learning models, regardless of architectural sophistication or the scale of training data, are unable to reliably answer interventional and counterfactual questions needed for more robust clinical decision-making." (p. 1537)

> "We propose that physiological or biological networks are better treated as candidate causal structures that require validation through interventional evidence." (pp. 1538-1539 — the sentence straddles the page break after "better treated")

> "Neither method delivers causal inference in the formal sense, but both push GNNs towards learning a structure that generalizes instead of one that merely fits statistically well." (p. 1540)

> "predictors using all available features, regardless of causality, achieved superior accuracy in-domain and out-of-domain compared with predictors restricted to causal features. Even the absolute accuracy drop from training to deployment domains was not better for causal predictors than for models exploiting all correlational patterns." (p. 1549)

> "Automated causal structure learning itself requires the assumption of 'causal sufficiency' that there are no unmeasured common causes and no selection bias, but healthcare data often violate this condition." (p. 1549)

> "Standard machine learning evaluation metrics, including accuracy, area under the curve and calibration, measure association rather than causation." (p. 1550)

> "Ground truth causal structures remain unknown for most biomedical systems; thus, direct validation of learnt causal graphs is extremely difficult." (p. 1550)

> "These results show how standard observational metrics can mask allocation disparities, or even reverse their apparent direction, that become visible only through causal decomposition." (p. 1545)

> "There is also a risk of 'causal-washing', whereby methods adopt causal terminology without meeting the evidentiary standards that causal claims actually require." (p. 1551)

> "Omission of the assumptions on which causal methods depend, faithfulness, causal sufficiency and positivity, makes it difficult to assess whether the claimed inferences are valid" (p. 1551 — reference markers 35,135 omitted from the quotation)

> "None of this will happen through methodology alone. Funding agencies would need to value validation work over the next novel method, and peer reviewers would need to push back on non-validated causal claims." (p. 1551)

> "Compelling observational evidence is not sufficient to justify causal claims when interventional data disagree." (Box 3, p. 1551)

> "The goal is not to discover absolute causal truth in biological systems of extraordinary complexity but to construct causal approximations that improve the status quo." (p. 1552)

## Open Questions

- **Does the tier framework have a tier 3 occupant anywhere?** Table 1 assigns none, and the paper never states that as a finding. Whether the framework was designed with an empty top tier as its argument, or whether the omission is an oversight in the table, is not decidable from the text.
- **What is Box 3's weight vector derived from?** The aggregate evidence score uses fixed weights (0.20 plausibility, 0.25 replication, 0.30 experiments, 0.15 prospective, 0.10 sensitivity) with no derivation, no citation and no sensitivity analysis of its own. Given that the box's whole point is that weighting evidence strands changes the conclusion, the weights are the load-bearing quantity and they are asserted.
- **Is the Fig. 2b inversion a legend error or a curve error?** Either the two legend entries are swapped or the two curves are, and the caption plus the annotation are consistent with each other and inconsistent with the legend. From the printed figure alone the two repairs are indistinguishable.
- **How would tier 2's "validated by consistency with external knowledge rather than by novel discovery" be operationalized?** The criterion rules out exactly the case where causal discovery would be most valuable, and the paper does not say how a method that recovers a *known* pathway plus a novel one should be graded.
- **Does the paper's own vocabulary survive its causal-washing test?** It uses "causal GNN" as a category label throughout while its own Table 1 places every member at tier 1 or 2. The paper does not turn its test on its own framing, and whether it should is a fair question to put to it.

## Personal Notes

<!-- __ingest_review — HTML-comment-wrapped per /ingest Step 7; transient, removed on "ingest review cleared"

## __ingest_review

TIER 1 LIGHT REVIEW (8 questions) — 8 answered, 2 blocking `no` (Q6, Q7), 2 `unsure (reason)`

Q1 source-grounding — yes. Every claim traces to mesinovic2026causalgraphneural. Cross-page claims in
   `## Connections` are marked as this page's reading, not the source's.
Q2 out-of-source — yes (no LLM filler). Two boundaries were held explicitly: reference identities are
   given as the paper's own numbered list, and the two Box 2 mis-citations are established by reading
   the article's OWN reference list, not by external lookup.
Q3 term-drift — yes. Vault terms used as the Disambiguation Dictionary defines them. Where the paper's
   usage differs from the vault's (its "neurally identifiable"), the divergence is stated rather than
   silently harmonized.
Q4 common confusions — yes. Five dictionary rows cited: Prognostic (factual) vs Counterfactual
   prediction; Identification vs Estimation; d-separation vs Statistical independence; Identifiability
   vs Identifying assumption; Confounding vs Selection bias.
Q5 quantitative fidelity — yes. Every number re-read against the source. Numbers carried: 32.8 ms /
   116 nodes / ~20,000 genes (Box 2, p. 1549); 16 tasks (p. 1549); 17 ABIDE sites, 9 cell lines, 10
   genetic perturbation datasets; 10,181 + 6,208 sepsis patients (p. 1547); 84% bias reduction
   (p. 1545); Box 3's five scores, E-value 1.8, weights and AES = 0.00; Box 4's 12/18/22% and
   -8%/+4% eGFR; Fig. 1's 94/73/87/73/95%. Box 3 and Box 4 numbers are marked in the body as
   stipulated illustration, not findings.
Q6 negation & qualification fidelity — no. This was the highest-risk axis on this page and it did
   not hold throughout. Preserved with original force: Box 3's "suppose that" and "assume that";
   ref 131's "no advantage over expert-curated selections"; CausalBench's (ref 57) "did NOT
   outperform"; "practical validation has been limited to synthetic settings"; "albeit with
   finerenone rather than spironolactone"; the paper's own labelling of the digital twin as
   aspirational and prospective. NOT preserved, in the page's own asserting voice: **none as of 2026-09-19**. This list named L66
   ("unable to reliably answer" → "gets") and L197 ("difficult to assess" → "unassessable"); audit-3's
   M2 found BOTH already stale — live L66 contains no "gets", and "unassessable" occurs nowhere on the
   page — the "difficult to assess" wording survives only where the source itself uses it. **Anchored
   by content, not by line number, deliberately**: the first version of this sentence cited L197 and was
   falsified inside its own commit, because the § Limitations bullet added in the same pass shifted every
   line below it by one. A census that names line numbers re-breaks on every edit beneath it. L62 and L169 carried the same defect and were repaired at `37c520d`. The
   census is now empty rather than short, and is dated so a later reader can tell which it is.
Q7 causal vs associational language — no. The paper's hedge "could" is preserved rather than upgraded
   at six places in the body, and **no** hedge→absolute conversion now stands in the page's own asserting voice.
   This line read "two … at L66 and L197" until 2026-09-19; both were stale (see Q6 above), so the
   count was a closed enumeration that had outlived its members — the defect class this census exists
   to catch, committed by the census itself.
Q8 cross-page conflict — no. No contradiction with a canonical page. The Fan 2026 tension is a
   difference of emphasis recorded in `## Connections` with its bound stated. **Status note, 2026-09-19**:
   that line described "two `draft` pages"; `src-fan-2026-tte-bias-statistical-vs-deep-learning` has since
   reached `cross-verified`, so only this page is still `draft` and the symmetry the phrasing implied is gone; it is not a Q8 conflict and no `## Knowledge Conflict` block is written.

UNSURE (2, non-blocking):
u1 — whether tier 3's emptiness in Table 1 is the paper's argument or a table oversight. Both readings
     fit the text; recorded in `## Limitations` and `## Open Questions` rather than resolved.
u2 — whether Fig. 2b's defect is a swapped legend or swapped curves. Undecidable from the printed
     figure; recorded as the contradiction it is, without asserting which half is wrong.

FIVE-QUESTION MANTRA — 3 classification claims gated, 0 hedged-and-downgraded

m1 `paradigm: Pearl`. candidates: Pearl / Rubin / Robins / hybrid. authority: the article's own body
   text plus its reference list. cheap check: case-insensitive token counts over the repaired
   reading-order extract, split body (PDF pp. 2-18) vs references (pp. 19-22). independence: reads the
   paper's words, not the staging note's provisional call, which said Pearl and said explicitly it must
   not be inherited. confidence: high. Positive evidence in body — do-operator 8, do-calculus 5, `do(`
   18, causal hierarchy 6, SCM/SCMs 15, structural causal model 2, identifiab* 10, causal sufficiency 6,
   faithfulness 4, back-door 3, front-door 2, d-separat* 2, graph surgery 1, Pearl 9. Negative evidence
   in body — potential outcome 0, Rubin 0, SUTVA 0, propensity score 0, ignorab* 0, unconfoundedness 0,
   Robins 0, g-formula 0, g-computation 0, g-estimation 0, marginal structural 0, inverse probability 0,
   target trial 0, sequential exchangeab* 0, Hernán 0. Robins/Hernán name-tokens are zero in the body.
   INSTRUMENT SCOPE: text layer of PDF pp. 2-18 only. Rasters ARE present in this PDF, so a zero means
   "absent from the text layer", never "absent from the article" — the counter reports both identically.
   Both polarities were controlled in the same run: `causal` returned 487, a token built to be absent
   returned 0. Figure-internal readings were taken from rendered page images instead.

m2 `estimand` OMITTED. candidates: ATE / [ATE, CATE] / path-specific decomposition / omit. authority:
   the article. cheap check: word-boundary case-sensitive scan of the body — ATE 0, CATE 0, ITT 0,
   LATE 0; "average treatment effect" occurs in 2 sentences, both read in full context and neither the
   paper's own target (p. 1537 describes what RCTs address; p. 1551 is a reporting recommendation).
   independence: the phrase scan is a different query shape from the acronym scan and was read with
   surrounding context rather than counted. confidence: high. A loose scan without word boundaries
   returns ATE 269 / LATE 47 and is REFUTED as substring collision (estimate, related, validated,
   translate) — recorded so the wrong instrument is not re-run. Per Convention 2 the key is dropped.

m3 `study_design: methods-paper`. candidates: methods-paper / commentary. authority: the article's
   structure. cheap check: enumerate the reusable apparatus it delivers (4 boxes, 3 tables, the tier
   framework, the five-capability organization) against the position-taking prose. independence: reads
   the article, and applies the discriminator the Feuerriegel page recorded rather than inventing one.
   confidence: high.

NEGATIVE ASSERTIONS made on this page, each with its scope stated at the point of use:
  - "no supplement" — scoped to zero hits for six supplementary-material terms across the whole
    extracted text; scoped to the article's own testimony, NOT to what the publisher hosts.
  - "Rubin/Robins idiom does no work in the body" — scoped to the text layer of PDF pp. 2-18, with
    both-polarity controls, as in m1.
  - "94% and 73% appear nowhere in Fig. 1's panel" — scoped to a rendered page image, which is the
    instrument that CAN see figure-internal text; the text extract could not have supported this.
  - "no method is assigned tier 3 in Table 1" — read off the rendered table, all five rows.

PAGE LOCATORS — journal page = PDF page + 1534 (PDF p. 1 is an ExLibris RapidILL cover sheet).
Fixed by reading the printed folio at PDF 2/3/12/22 and corroborated against Crossref's page range.
House style follows src-feuerriegel-2024, which states its own offset the same way.

EXTRACT PROVENANCE — the raw `pdftotext -enc UTF-8` output FAILS strict UTF-8 (CESU-8 surrogate
halves from astral math glyphs, first offence byte 19634). All work above used the repaired
`m_raw_fixed.txt` / `m_layout_fixed.txt` (20 surrogate pairs combined, 0 lone surrogates, both
re-verified strict-UTF8 clean). Any cross-model dispatch must use the repaired files.

LOCATOR HAZARD ON THIS PAPER — the sentence opener "None of this will happen" occurs TWICE, two
pages apart: "...without collaboration between developers of causal inference methods" (p. 1549)
and "...through methodology alone" (p. 1551). A locator resolved by first occurrence lands on the
wrong one, and both sentences read plausibly in either place. The page quotes the p. 1551 one.

TRANSCRIPTION NORMALIZATIONS applied to quoted spans, each meaning-preserving:
  1. Curly quotes -> straight ASCII (Convention 14). The source prints ' ' " ".
  2. Superscript reference markers dropped where they fell inside a quotation; each such quote says so.
  3. Soft hyphens and line-break hyphenation from the two-column layout rejoined.
  4. Astral math-italic glyphs rendered as ordinary LaTeX in body prose.
  5. Subscripts written inline (L_CE, Z_C.1, S_bio) since frontmatter-free body LaTeX is used only
     where the source sets display math.
A byte-fidelity cross-model brief MUST carry these, or every normalized span returns as a
false MISMATCH. They are NOT exhaustive — further undeclared normalizations remain in the
transcribed captions, and this page does not resolve the gap.

FIGURE INSTRUMENT SCOPE — 6 manifest rows correspond to 3 figures (two rows are non-article crops,
two more are the split halves of one figure), so a count of manifest rows is not a count of figures
on this page. Every figure-internal claim was read off a rendered page image; the text extract
cannot see raster content and reports "absent" and "unreachable" identically.

-->
