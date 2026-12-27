---
title: Vexed causal inferences in nutritional epidemiology—call for genetic help
type: source
tags: [MR, nutrition, mediation, triangulation]
created: 2026-11-24
last_updated: 2026-12-27
status: draft
sources: [ohukainen2021vexedcausalinferences]
citation_key: ohukainen2021vexedcausalinferences
study_design: commentary
pmid: "34387668"
doi: 10.1093/ije/dyab152
drafted_by: codex(unreported)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1093/ije/dyab152](https://doi.org/10.1093/ije/dyab152) · [PubMed 34387668](https://pubmed.ncbi.nlm.nih.gov/34387668/)

# Vexed causal inferences in nutritional epidemiology—call for genetic help

## TL;DR

Ohukainen, Virtanen and Ala-Korpela argue that investigators should examine whether proposed biomarkers plausibly mediate dietary effects before giving observational diet–disease associations a causal interpretation. They discuss how Mendelian randomization (MR) and trials can address different parts of a proposed pathway. Weak or pleiotropic instruments make direct analyses of dietary behaviours difficult (pp. 6–8, 12–13). The Opinion was published online on 13 August 2021 and appeared in the February 2022 issue.

## Background

Observational nutrition studies can retain confounding from socioeconomic and behavioural factors, even after adjustment for measured covariates. Dietary trials must contend with correlated components of diet, long follow-up, adherence, blinding and the difficulty of obtaining a zero-intake control for many nutrients (p. 6).

## Methods

- **Evidence examples.** The Opinion uses published examples to illustrate what observational data, MR and trials contribute to causal appraisals. Table 1 places selected evidence from the three designs alongside the authors' interpretation (pp. 8–11).
- **Mediation.** The authors discuss multivariable MR for a dietary factor and potential physiological or molecular mediators. In the schematic example, univariable MR targets the total effect of an exposure, whereas multivariable MR targets the direct effect of each exposure conditional on the other exposures in the model (pp. 8–9, Figure 2).
- **Trial followed by MR.** A short feasibility trial can identify how a supplement changes a biomarker, followed by an MR study of the biomarker–disease relation. The cited lycopene example pairs a short trial of supplementation with MR for circulating pyruvate and prostate cancer. Applying the chain to long-term supplementation depends on whether the short-term change in pyruvate would persist (p. 9).

## Identification

Figure 1 describes three conditions for univariable MR. The variants must predict the exposure, be independent of known and unknown exposure–outcome confounders, and affect the outcome only through the exposure. The authors distinguish horizontal pleiotropy through independent pathways from vertical pleiotropy within the same pathway. They also distinguish the association discovered in a GWAS from the potential causal effect addressed by MR under those conditions (pp. 7–8).

In a two-sample analysis the SNP–exposure and SNP–outcome associations are estimated in separate datasets. For dietary traits, instruments may reflect correlated behaviours or the consequences of disease. Bidirectional MR can be used to examine direction, as illustrated by vitamin D and several disease phenotypes (pp. 7–8, 11–12).

## Results

These are examples the Opinion discusses from other studies.

- **Food preferences.** The Cole et al. GWAS considered 85 food intakes and related dietary patterns and identified over 800 associated genetic loci. The Opinion discusses a wholemeal-versus-white-bread pattern as an example where the MR findings were interpreted as suggesting a disease-to-diet pathway, possibly through post-diagnosis changes in food choice (p. 7).
- **Blood pressure and cardiovascular disease.** The authors cite MR and trial evidence in support of a causal role for systolic blood pressure in cardiovascular disease and use it as an example of a diet-responsive biomarker with evidence relevant to mediation (pp. 8, 11, Table 1).
- **Vitamin D.** In the bidirectional example, the cited analysis found no robust evidence of vitamin D effects on BMI and multiple disease phenotypes after attention to pleiotropy. The authors discuss evidence of effects in the reverse direction for some phenotypes. They also describe challenges for supplementation trials, including dose, trial duration, baseline vitamin D status and non-supplement sources of vitamin D (pp. 11–12).

## Figures

- **Figure 1, p. 7 (PDF p. 2).** Schematic of the instrumental variable conditions for univariable MR.
- **Figure 2, p. 9 (PDF p. 4).** Schematic of dietary exposures, mediators and the direct and indirect pathways under discussion. The authors explicitly describe both figures as schematics.
- **Table 1, pp. 10–11 (PDF pp. 5–6).** Selected diet-related biomarker–outcome pairs and the observational, MR and trial evidence considered by the authors.

### Figure 1 (p. 7)
![Figure 1](../source-figures/ohukainen-2021-nutritional-epidemiology-genetic-help/curated/fig-01-page-2.png)

*Figure 1. The fundamental principles and prerequisites for univariable Mendelian randomization analysis to estimate causal relationships.*

*Figure from Ohukainen et al. (2021), [original source](https://doi.org/10.1093/ije/dyab152). Reproduced under CC BY 4.0.*

### Figure 2 (p. 9)
![Figure 2](../source-figures/ohukainen-2021-nutritional-epidemiology-genetic-help/curated/fig-02-page-4.png)

*Figure 2. A general schematic illustration of multivariable Mendelian randomization analysis in a mediation scenario to assess direct causal effects of lifestyle-related dietary factors and their indirect causal effects as mediated by physiological and molecular exposures.*

*Figure from Ohukainen et al. (2021), [original source](https://doi.org/10.1093/ije/dyab152). Reproduced under CC BY 4.0.*

## Limitations

Associations with dietary behaviours can be weak and reflect broader diet, lifestyle or social determinants. Pleiotropy and reverse causation complicate interpretation. A biomarker may have several upstream drivers and may capture only part of the physiological response to diet. The authors give serum saturated fatty acids as an example of a poor proxy for dietary saturated fat intake (pp. 7–8, 11–13).

## Connections

- [instrumental-variable-estimation](../methods/instrumental-variable-estimation.md) describes the general IV assumptions illustrated in Figure 1.
- [src-sanderson-2022-mendelian-randomization-primer](src-sanderson-2022-mendelian-randomization-primer.md) explains MR design and interpretation.
- [src-wade-2022-nutrition-cancer-mr](src-wade-2022-nutrition-cancer-mr.md) also considers which aspects of nutrition genetic proxies represent.
- [src-carnegie-2020-nutritional-psychiatry-mr](src-carnegie-2020-nutritional-psychiatry-mr.md) discusses using nutritional MR evidence to prioritise interventions for testing.

## Common confusions

- **GWAS association versus an MR estimate.** A genetic association can help nominate an instrument. Causal interpretation of the MR estimate depends on the instrument's validity (p. 7).
- **Biomarker effect versus intervention effect.** A study of lifelong genetic differences in pyruvate addresses a different contrast from assigning a lycopene supplement. The interpretation linking them depends in part on the persistence of the supplement-induced change (p. 9).
- **Total versus direct effect.** Figure 2 distinguishes the total effect of a dietary exposure from its direct effect when the mediating exposures are included (p. 9).

## Quotes

> "Overall, we highlight the importance of appraising known causal biomarkers before any causal interpretations of observational dietary data." (p. 13)

## Open Questions

- Which dietary behaviours have instruments that remain interpretable after accounting for correlated behaviours and reverse causation?
- When a trial changes a biomarker, what evidence would support carrying the short-term change into a long-term intervention contrast?

## Personal Notes

<!--
## __ingest_review
- Q1 yes. Claims and selected examples are linked to the Opinion by printed page, figure or table.
- Q2 yes. The worked examples are attributed to studies discussed by the Opinion. The open questions are prospective.
- Q3 yes. The terminology distinguishes genetic associations, instruments, exposure effects and intervention effects.
- Q4 yes. The page distinguishes GWAS and MR, direct and total effects, and biomarker and intervention effects.
- Q5 yes. The trait and locus counts, dates and source locators were checked against the journal PDF and the publisher record.
- Q6 yes. The long-term supplementation interpretation retains its persistence condition. No robust evidence in the cited vitamin D analysis is stated with that qualification.
- Q7 yes. Observational findings and the causal interpretations under MR assumptions are kept distinct. The food preference example retains the authors' cautious interpretation.
- Q8 yes. The IV conditions and the interpretation of nutritional proxies are compatible with the linked IV and MR pages.
-->
