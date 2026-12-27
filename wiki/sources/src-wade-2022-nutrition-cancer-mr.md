---
title: "Applying Mendelian randomization to appraise causality in relationships between nutrition and cancer"
type: source
tags: [MR, IV, nutrition, cancer, triangulation, selection-bias]
created: 2026-11-24
last_updated: 2026-12-27
status: draft
sources: [wade2022applyingmendelianrandomization]
citation_key: wade2022applyingmendelianrandomization
study_design: methods-paper
doi: 10.1007/s10552-022-01562-1
pmid: "35274198"
pmcid: PMC9010389
drafted_by: codex(unreported)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1007/s10552-022-01562-1](https://doi.org/10.1007/s10552-022-01562-1) · [PubMed 35274198](https://pubmed.ncbi.nlm.nih.gov/35274198/)

# Applying Mendelian randomization to appraise causality in relationships between nutrition and cancer

## TL;DR

Wade et al. review how Mendelian randomization (MR) can prioritize nutrition and cancer hypotheses for intervention trials. Their examples show how the biological interpretation of an instrument, the outcome being studied, and agreement across designs shape what can be inferred.

## Background

Observational diet–cancer associations can reflect confounding, exposure misclassification, or reverse causation. Geographical variation and changing incidence motivate the search for modifiable causes. The review updates an earlier methodological review and discusses nutritional intake, circulating biomarkers, behaviour, and related traits such as adiposity (pp. 631–634).

**Source.** Wade KH, Yarmolinsky J, Giovannucci E, et al. *Cancer Causes & Control*. 2022;33(5):631–652. [Publisher version](https://doi.org/10.1007/s10552-022-01562-1) and [PubMed](https://pubmed.ncbi.nlm.nih.gov/35274198/).

## Methods

- **Published methods review.** The paper explains MR designs, compares selected studies, and discusses applications to cancer incidence, progression, and intervention development. The estimates below come from the studies discussed in the review.
- **Instrument choice.** Box 2 groups examples by the underlying trait: intake (such as alcohol or milk), circulating biomarkers (such as iron or calcium), biologically relevant genes, and nutrition-related traits such as BMI. The biological pathway matters. The authors discuss how an ALDH2 variant affects both alcohol consumption and acetaldehyde metabolism, complicating a simple interpretation of genotype contrasts as the effect of consumption alone (pp. 634, 637).
- **Sensitivity analyses.** Table 1 compares MR-Egger regression and its intercept test (InSIDE and NOME), weighted median (at least half the information from valid IVs), weighted mode (the zero modal pleiotropy assumption), MR-CAUSE (a shared-factor model), and multivariable MR (MVMR). It also covers outlier detection, colocalization, and Steiger filtering or reverse-direction MR. These methods address different threats and have distinct assumptions, which motivate comparing findings across analyses (pp. 637–640).
- **Extensions.** The review discusses tissue-specific expression instruments, hypothesis generation with MR-PheWAS, two-step MR for mediation, MVMR for correlated traits and age-specific effects, factorial MR for joint effects and interactions, and nonlinear MR based on stratifying by the instrument-free exposure. Two-step MR uses distinct instruments for the exposure-to-intermediate and intermediate-to-outcome steps. MVMR estimates direct effects conditional on the other modelled exposures and requires adequate instrument strength for each exposure conditional on those others (pp. 640–645).
- **Translation to trials.** The proposed two-stage approach starts with an intervention's effect on an intermediate biomarker in a feasibility trial. It then uses MR to assess how the biomarker affects a later clinical outcome. The review emphasizes the need for both samples to represent the same underlying population and illustrates the approach with dietary lycopene, circulating metabolites, and prostate cancer (pp. 645–646).

## Identification

- **Core IV conditions.** Relevance links the genetic instrument to the exposure. Independence rules out common causes of the instrument and outcome. Exclusion restriction limits the instrument's effect on the outcome to paths through the exposure. The review also highlights gene–environment equivalence, meaning that changes in the exposure produce the same downstream physiological effects whether induced genetically or through other means (p. 633, Fig. 1).
- **Causal null and effect magnitude.** The review distinguishes testing a causal null from quantifying an effect. With time-varying effects, the core IV conditions may support a test of the null that altering the exposure at any time affects no individual's outcome. The additional assumptions discussed for effect estimation include homogeneity or a no-effect-modification condition for an average effect, and monotonicity for a local average effect (pp. 633–634).
- **Relevance and bias.** The review cites an F-statistic of ≥10 as a conventional rule of thumb. It describes weak-instrument bias toward the confounded regression estimate in one-sample MR and toward the null in two-sample MR when the samples do not overlap. Population structure, assortative mating, and dynastic effects threaten independence. Within-family designs can help address these threats (pp. 639–640).

## Results

### Selenium and prostate cancer (p. 634)

SELECT randomized 35,533 men in a 2 × 2 factorial design. The review describes early stopping and little indication of preventive efficacy from selenium. The MR study used 11 SNPs and scaled its estimates to a blood selenium difference of 114 μg/L to mimic the trial's supplementation contrast.

| Outcome | MR OR (95% CI) |
|---|---|
| Prostate cancer | 1.01 (0.89, 1.13) |
| Advanced prostate cancer | 1.21 (0.98, 1.49) |
| Type 2 diabetes | 1.18 (0.97, 1.43) |

The review interprets the combination of trial and MR evidence as indicating that selenium supplementation is unlikely to prevent prostate cancer, with weak evidence from MR for the two possible harms.

### Adiposity and site-specific cancer (p. 635)

The review reports the following RRs for a 5 kg/m² increment in BMI, comparing MR using 714 independent germline variants with pooled observational analyses. It discusses regression dilution from a single BMI measurement and cancer-related weight loss as possible explanations for the smaller observational estimates.

| Cancer site | MR RR (95% CI) | Observational RR (95% CI) |
|---|---|---|
| Kidney | 1.59 (1.45, 1.74) | 1.30 (1.25, 1.35) |
| Endometrium | 2.06 (1.89, 2.21) | 1.50 (1.42, 1.59) |
| Pancreas | 1.47 (1.31, 1.66) | 1.10 (1.07, 1.14) |
| Colorectum | 1.44 (1.22, 1.70) | 1.05 (1.03, 1.07) |

For prognosis, a separate study of 36,210 individuals with 2,475 breast cancer deaths reported an HR per unit of a BMI-related genetic risk score of 1.11 (95% CI 1.01, 1.22) for ER-positive disease and 1.00 (95% CI 0.89, 1.13) for ER-negative disease. The review discusses case selection as a potential bias in prognosis analyses.

### Vitamin D and cancer incidence and mortality (pp. 635–636)

The review describes little evidence from MR that higher circulating 25-hydroxyvitamin D reduces cancer incidence and reports agreement with two supplementation trials. For cancer mortality, it reports discordant MR findings.

| MR analysis | Participants (cancer deaths) | OR (95% CI) per 20 nmol/L higher plasma 25-hydroxyvitamin D |
|---|---|---|
| Danish cohorts, 4 SNPs | 95,766 (2,839) | 0.70 (0.50, 0.98) |
| UK Biobank, 5 SNPs | 438,870 (6,998) | 0.97 (0.84, 1.11) |

The review also reports a meta-analysis of five supplementation trials with 1,591 deaths and an RR for total cancer mortality of 0.88 (95% CI 0.78, 0.98). The UK Biobank analysis using two of the Danish instruments gave an OR of 0.88 (95% CI 0.71–1.11). The review raises instrument construction and horizontal pleiotropy as possible explanations for discordance and notes limited ability to apply sensitivity analyses with so few SNPs.

## Figures

- **Fig. 1** (p. 633, PDF p. 3). IV assumptions in an MR analysis.
- **Fig. 2** (p. 642, PDF p. 12). MVMR for correlated nutritional exposures.
- **Fig. 3** (p. 643, PDF p. 13). Restricting to colorectal cancer cases can open a path from BMI to survival through smoking.
- **Table 1** (pp. 637–639, PDF pp. 7–9). Sensitivity methods, assumptions, strengths, and limitations.

### Figure 1 (p. 633)
![Figure 1](../source-figures/wade-2022-nutrition-cancer-mr/curated/fig-01-page-3.png)

*Figure 1. Framework and assumptions of Mendelian randomization (MR) analyses.*

*Figure from Wade et al. (2022), [original source](https://doi.org/10.1007/s10552-022-01562-1). Reproduced under CC BY 4.0.*

### Figure 2 (p. 642)
![Figure 2](../source-figures/wade-2022-nutrition-cancer-mr/curated/fig-02-page-12.png)

*Figure 2. Multivariable MR for correlated nutritional factors.*

*Figure from Wade et al. (2022), [original source](https://doi.org/10.1007/s10552-022-01562-1). Reproduced under CC BY 4.0.*

### Figure 3 (p. 643)
![Figure 3](../source-figures/wade-2022-nutrition-cancer-mr/curated/fig-03-page-13.png)

*Figure 3. Directed acyclic graph illustrating selection bias in a Mendelian randomization analysis of cancer prognosis.*

*Figure from Wade et al. (2022), [original source](https://doi.org/10.1007/s10552-022-01562-1). Reproduced under CC BY 4.0.*

## Limitations

- **Exposure definition and power.** Many dietary measures have few reliable genetic instruments. Variants associated with a reported intake can operate through behaviour or socioeconomic factors. A circulating biomarker may poorly reflect the relevant tissue or physiological pathway, and conditional instrument strength may be low in MVMR of highly correlated traits (pp. 636–637, 640–642).
- **Selection.** Cases-only analyses condition on incidence, which can associate otherwise independent causes of incidence and bias associations with prognosis. Survival to recruitment and study participation can also induce selection bias (pp. 643–644).
- **Transfer to intervention studies.** A genetically induced exposure trajectory can differ from a defined intervention in duration, timing, and population. The authors discuss how age-varying SNP–exposure associations affect the interpretation of MR estimates. Differences across populations in genetic architecture, culture, exposure, and disease patterns also matter when choosing instruments and transporting findings (pp. 642–646).

## Connections

- [instrumental-variable-estimation](../methods/instrumental-variable-estimation.md) and [src-sanderson-2022-mendelian-randomization-primer](src-sanderson-2022-mendelian-randomization-primer.md) for MR designs and IV assumptions.
- [src-davey-smith-2026-gene-environment-equivalence](src-davey-smith-2026-gene-environment-equivalence.md) for the interpretation of genetic proxies.
- [selection-bias](../concepts/selection-bias.md) for the mechanism illustrated in Fig. 3.
- [src-lawlor-2017-triangulation-aetiological-epidemiology](src-lawlor-2017-triangulation-aetiological-epidemiology.md) for comparing evidence across designs with different biases.

## Common confusions

- **Biomarker, intake, and intervention.** An instrument for a biomarker identifies an effect only under the assumptions for the exposure it proxies. Applying that estimate to a change in intake or a supplementation regimen also requires a defensible link to the intervention's biological action, timing, and target population.
- **Cancer incidence and cancer mortality.** The vitamin D example reports evidence separately for developing cancer and dying from cancer. Prognosis conditional on diagnosis raises a further selection question, illustrated by the colorectal cancer example in Fig. 3.
- **MVMR and factorial MR.** In this review, MVMR addresses direct effects conditional on correlated exposures. Factorial MR addresses joint effects and possible interactions.

## Quotes

> "gene-environment equivalence" (p. 633)

> "instrument-free exposure" (p. 644)

## Open Questions

- Can larger vitamin D GWASs provide enough biologically credible instruments to investigate the discordance in cancer mortality and test sensitivity to horizontal pleiotropy?
- Which nutritional exposures have instruments with sufficiently different age-specific associations to inform the timing of interventions?
- When does the combination of a feasibility trial and MR approximate the intended population and long-term contrast closely enough to prioritize a full trial?

## Personal Notes


<!--
1. Source-grounded claims: yes
2. Inferences distinguished from source claims: yes
3. Terminology stable: yes
4. Common confusions addressed: yes
5. Numbers and units checked: yes
6. Qualifications and limitations preserved: yes
7. Causal and associational language distinguished: yes
8. No conflict with the checked wiki topics identified: yes
-->
