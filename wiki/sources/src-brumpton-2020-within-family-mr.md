---
title: "Avoiding dynastic, assortative mating, and population stratification biases in Mendelian randomization through within-family analyses"
type: source
tags: [MR, IV, confounding, within-family]
created: 2026-11-24
last_updated: 2026-12-27
status: draft
sources: [brumpton2020avoidingdynasticassortative]
citation_key: brumpton2020avoidingdynasticassortative
doi: "10.1038/s41467-020-17117-4"
pmid: "32665587"
study_design: MR
drafted_by: codex(unreported)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1038/s41467-020-17117-4](https://doi.org/10.1038/s41467-020-17117-4) · [PubMed 32665587](https://pubmed.ncbi.nlm.nih.gov/32665587/)

# Avoiding dynastic, assortative mating, and population stratification biases in Mendelian randomization through within-family analyses

## TL;DR

Within-family Mendelian randomization (MR) uses variation in allele transmission within a family to reduce bias from shared ancestry and parental pathways. In HUNT and UK Biobank, family fixed effects left the positive control BMI estimates for diabetes and high blood pressure broadly similar, with wider intervals. Height and BMI estimates for educational attainment attenuated toward zero, a pattern also seen in 23andMe.

## Background

Brumpton et al. (2020), *Nature Communications* 11, 3519, illustrate three ways that genetic instruments can be associated with an outcome through a confounding path (Introduction, Fig. 1 and Supplementary Note 1).

- Population stratification associates allele frequencies with ancestry or geography and environments that affect outcomes. Fine structure can persist after adjustment for ancestry principal components.
- Dynastic effects arise when parental traits influence offspring outcomes. An inherited allele may then index both the offspring's exposure and an outcome-relevant parental environment.
- Cross-trait assortative mating can correlate one parent's exposure-related genotype with the other parent's outcome-related genotype and open a confounding path for the offspring instrument.

The main text is the version of record. The publisher's Supplementary Information contains three notes, six figures and two tables.

## Methods

- The simulation compares standard MR in unrelated individuals with sibling and parent–offspring trio designs across sample sizes and strengths of the parental effect. The empirical analysis uses sibling data from HUNT and UK Biobank and replicates the summary-data analysis in 23andMe.
- The paper describes SNP associations estimated by sibling first differences, sibling family fixed effects, or adjustment for both parental genotypes in trios. First differences and family fixed effects are equivalent with exactly two siblings per family in the paper's linear model (Methods, pp. 7–8 and Supplementary Note 2).
- HUNT and UK Biobank analyses compare covariate-adjusted phenotypic associations, individual participant data MR with a polygenic score (IPD MR-PRS), and IVW MR using within-family SNP–exposure and SNP–outcome associations. The IPD MR-PRS models with and without family fixed effects include a comparison on the same sibling sample. A split-sample IVW analysis estimates the two SNP associations in non-overlapping samples (Methods, pp. 9–10; Fig. 3).
- The outcome contrasts are absolute risk differences for diabetes and high blood pressure per 1 kg/m² higher BMI, and mean differences in educational attainment per 10 cm taller height or 1 kg/m² higher BMI. These MR contrasts target individual-level effects in the paper's model.

## Identification

The instrument must predict exposure within the family, be independent of the factors that confound the instrument–outcome association conditional on the family, and affect the outcome solely through the exposure. The paper uses the random transmission of parental alleles to motivate conditional independence. Family fixed effects absorb shared, time-invariant family factors, and differences between siblings remove the same term in the two-sibling case. Adjustment for both parental genotypes addresses the analogous paths in a trio design (Introduction and Methods, pp. 7–8).

Family contrasts still require instrument relevance and exclusion. The sibling design also assumes away sibling-to-sibling effects that could affect the contrast, such as imitation or contrast in response to a sibling's genotype. Supplementary Fig. 3 shows that parental mechanisms mediated entirely through the offspring exposure need not open a path from the instrument to the outcome outside the exposure in the depicted DAGs.

## Results

**Simulation.** With a nonzero parental effect, MR in unrelated samples could give false positives when the individual-level effect was simulated as zero. Sibling and trio designs substantially reduced this bias, with lower power. Small within-family samples still showed some weak-instrument bias (Results, pp. 3–4 and Fig. 2).

**HUNT and UK Biobank.** The introduction and the two flowcharts give 28,777 HUNT siblings and 32,231 UK Biobank siblings, for 61,008 overall, as in the abstract. The UK Biobank descriptive paragraph separately reports 33,642 siblings with the listed complete data and then describes the England-born restriction (PDF p. 8 and Supplementary Figs. 4–5).

Selected IPD MR-PRS estimates from the Results text (PDF pp. 4–5; Fig. 3 displays rounded estimates). Estimates are shown with 95% CIs and reported P values.

| Exposure → outcome | Unit of outcome contrast | Unrelated individuals | Siblings with family fixed effects |
| --- | --- | --- | --- |
| BMI → diabetes | Percentage points per 1 kg/m² | 0.82 (0.71 to 0.93), P = 3.3 × 10⁻⁵⁰ | 1.01 (0.58 to 1.44), P = 3.3 × 10⁻⁶ |
| BMI → high blood pressure | Percentage points per 1 kg/m² | 1.59 (1.34 to 1.83), P = 1.3 × 10⁻³⁶ | 1.13 (0.04 to 2.21), P = 0.04 |
| Height → education | Years per 10 cm | 0.17 (0.14 to 0.20), P = 8.5 × 10⁻²⁶ | 0.002 (−0.13 to 0.13), P = 0.98 |
| BMI → education | Years per 1 kg/m² | −0.03 (−0.04 to −0.02), P = 2.6 × 10⁻⁶ | 0.00 (−0.04 to 0.05), P = 0.89 |

In split-sample within-family IVW, the estimated differences in education were 0.009 years per 10 cm taller height (95% CI −0.11 to 0.13, P = 0.87) and −0.01 years per 1 kg/m² higher BMI (95% CI −0.05 to 0.03, P = 0.59). The Results text reports tests against the unrelated estimates of P = 0.008 for height and P = 0.002 for BMI (PDF p. 5).

**23andMe replication.** The Results text estimates increases of 0.69 (95% CI 0.37 to 1.00) and 1.26 (95% CI 0.90 to 1.63) cases per 100 people per 1 kg/m² higher BMI for diabetes and high blood pressure. The estimated changes in education were 0.00 years per 10 cm taller height (95% CI −0.01 to 0.02) and 0.00 years per 1 kg/m² higher BMI (95% CI −0.02 to 0.02). The abstract, introduction and Supplementary Fig. 6 give 222,368 individuals. The Results and Methods and Supplementary Fig. 2 give 223,368 individuals in 111,684 families or pairs. The publication gives both counts without reconciling them (PDF pp. 1–2, 6, 9; Supplementary Figs. 2 and 6).

**Supplementary Tables 1–2.** In seemingly unrelated regressions, the ratios of within-family to unadjusted SNP–phenotype associations were 0.432 for education (95% CI 0.356 to 0.508) and 0.888 for diabetes (95% CI 0.789 to 0.987), the extremes among the five phenotypes shown. In Table 2, ratios of standard errors for sibling MR-PRS with family fixed effects versus sibling MR-PRS without them ranged from 1.45 to 1.71 across the four contrasts.

## Figures

- Figure 1 (journal PDF p. 3). DAGs for population structure, dynastic effects and cross-trait assortative mating.
- Figure 2 (journal PDF p. 4). Simulated power and bias for unrelated, sibling and trio MR.
- Figure 3 (journal PDF p. 5). Phenotypic and MR estimates for the four exposure–outcome contrasts.
- Supplementary Figures 1–2 (Supplementary Information DOCX). Pleiotropy-sensitive analyses and the 23andMe replication.
- Supplementary Figure 3 (Supplementary Information DOCX). DAGs for familial pathways with no effect on offspring outcomes outside the offspring exposure.
- Supplementary Figures 4–6 (Supplementary Information DOCX). Participant flow for HUNT, UK Biobank and 23andMe.

### Figure 1 (p. 3)
![Figure 1](../source-figures/brumpton-2020-within-family-mr/curated/fig-01-page-3.png)

*Figure 1. Directed acyclic graphs illustrating how population structure and familial effects can cause confound MR studies.*

*Figure from Brumpton et al. (2020), [original source](https://doi.org/10.1038/s41467-020-17117-4). Reproduced under CC BY 4.0.*

### Figure 2 (p. 4)
![Figure 2](../source-figures/brumpton-2020-within-family-mr/curated/fig-02-page-4.png)

*Figure 2. Results of simulations comparing different Mendelian randomization study designs for power and bias.*

*Figure from Brumpton et al. (2020), [original source](https://doi.org/10.1038/s41467-020-17117-4). Reproduced under CC BY 4.0.*

### Figure 3 (p. 5)
![Figure 3](../source-figures/brumpton-2020-within-family-mr/curated/fig-03-page-5.png)

*Figure 3. Estimates of the effect of BMI on self-reported diabetes and high blood pressure and height and BMI on educational attainment using ordinary least squares, Mendelian randomization in unrelated individuals and samples of siblings, point estimates and 95% confidence intervals reported.*

*Figure from Brumpton et al. (2020), [original source](https://doi.org/10.1038/s41467-020-17117-4). Reproduced under CC BY 4.0.*

## Limitations

- Within-family estimates trade precision for control of shared familial pathways. Weak instruments at small sample sizes can still distort estimates. Horizontal pleiotropy and sibling interactions remain possible. The weighted median, weighted mode and MR-Egger sensitivity analyses apply their own assumptions (Discussion; Supplementary Figs. 1–2).
- Attenuation after family adjustment is consistent with familial confounding of the unrelated estimates. These comparisons do not estimate the separate contributions of dynastic effects, assortative mating and population stratification.
- The estimates pertain to the studied cohorts, phenotypes and genetic instruments. The source's discrepant replication counts limit exact sample-size attribution.

## Connections

- [src-davey-smith-2003-mendelian-randomization](src-davey-smith-2003-mendelian-randomization.md) provides the original MR framing for the bias addressed here.
- [src-sanderson-2022-mendelian-randomization-primer](src-sanderson-2022-mendelian-randomization-primer.md) provides a broader account of MR assumptions and study design.

## Common confusions

- A population comparison between genetically different unrelated individuals and a within-family comparison between siblings condition on different sources of variation. Fig. 3 includes both an unrelated comparison and a sibling-only comparison with the same sample before and after adding fixed effects.
- The familial pathways here concern instrument independence. Horizontal pleiotropy concerns exclusion. Family adjustment tackles the former, and pleiotropy-sensitive estimators require additional assumptions for the latter.
- A within-family confidence interval spanning zero constrains the range of effects consistent with the estimate. Its width matters when evaluating how much attenuation the data support.

## Quotes

## Open Questions

- Which 23andMe count corresponds to the exact analytic sample for Supplementary Fig. 2?
- How much do the available data bound violations from effects of one sibling on another?

## Personal Notes


<!--
1. Source-grounded claims: yes
2. Inferences distinguished from source claims: yes
3. Terminology stable: yes
4. Common confusions addressed: yes
5. Numbers and units checked: yes
6. Qualifications and limitations preserved: yes
7. Causal and associational language distinguished: yes
8. No conflict with the linked wiki pages identified: yes
-->
