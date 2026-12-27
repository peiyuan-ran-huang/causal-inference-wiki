---
title: "Harnessing causal forests for epidemiologic research: key considerations"
type: source
tags: [HTE, CATE, causal-forests, calibration, treatment-prioritization]
created: 2026-11-21
last_updated: 2026-11-21
status: draft
sources: [shiba2024harnessingcausalforests]
citation_key: shiba2024harnessingcausalforests
doi: "10.1093/aje/kwae003"
pmid: "38319713"
study_design: commentary
estimand: CATE
drafted_by: codex(unreported)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1093/aje/kwae003](https://doi.org/10.1093/aje/kwae003) · [PubMed 38319713](https://pubmed.ncbi.nlm.nih.gov/38319713/)

# Harnessing causal forests for epidemiologic research: key considerations

## TL;DR

Shiba and Inoue distinguish two forms of sample splitting in causal forests and explain what conditional average treatment effects (CATEs) can tell us about subgroups. They use one simulated randomized trial scenario to illustrate calibration, exploration of effect heterogeneity and evaluation of treatment prioritization rules (pp. 813–817).

## Background

The commentary extends Jawadekar et al.'s practical guide to honest causal forests (reference 1). It discusses using a forest to generate hypotheses about modifiers, explore nonlinear or joint patterns across covariates, and examine how treatment benefits are distributed. The authors note that a near-null average treatment effect can coexist with estimated effects on both sides of the null, and that the distribution of benefits across groups matters for health disparities (pp. 813–815).

## Methods

- **Honesty, out-of-bag prediction and fold-based splitting (pp. 813–814, Figure 1).** Within each tree's training subsample, honesty separates the observations that determine the tree structure from those that estimate effects in the leaves. An out-of-bag prediction for an observation uses trees trained without that observation. In the fold-based approach, a forest fitted on the other $`K-1`$ folds predicts CATEs for observations in the held-out fold. Two observations in that fold have predictions from a forest trained without either one. The two forms of splitting in Figure 1 can be used together.
- **Calibration (p. 815).** The authors describe a heuristic that compares estimated average treatment effects (ATEs) above and below the median predicted CATE. They also describe a best linear fit using the mean forest prediction and the centered out-of-bag CATE prediction, each multiplied by residualized treatment. A mean coefficient near 1 supports the calibration of the mean prediction. A positive differential coefficient near 1 supports calibration of the heterogeneity signal captured by measured covariates. The differential coefficient's test can serve as an omnibus test for heterogeneity. The authors recommend considering the estimate itself alongside its $`P`$ value. Group-specific ATEs plotted across predicted CATE ranks provide a graphical check.
- **Characterizing and ranking effects (pp. 815–817).** The commentary illustrates a CATE scatterplot against a continuous covariate, a heat map for combinations of covariates and a targeting operator characteristic (TOC) curve. For each treated fraction, the illustrated TOC compares the average effect in the highest-ranked fraction with the overall ATE. A rank-weighted average treatment effect (RATE) summarizes the TOC for a rule. Page 817 describes the area-under-the-curve summary for this illustration.

## Identification

On p. 814 the authors contrast variation in $`E[Y_a-Y_{a^*}\mid L=l]`$ with variation in $`E[Y_{a,l}]-E[Y_{a^*,l}]`$ across levels of $`L`$. The first conditions on the observed covariate and the second refers to joint interventions on treatment and the covariate. In this comparison the authors distinguish exchangeability for treatment from the stronger condition for identifying causal interaction, which additionally requires no confounding for the covariate. They recommend using covariates associated with estimated CATEs to characterize subgroups, and reserve an intervention claim about the covariate for research designed to identify causal interaction. They also flag possible positivity violations when conditioning on many covariates (p. 817).

## Results

- **Simulation (p. 815).** The authors selected a randomized trial scenario from Jawadekar et al. with low covariate correlation and large CATE differences. It used a binary treatment, a binary outcome and 20 covariates (10 binary and 10 continuous), including categorical modifier $`B`$ and continuous modifier $`N`$. Both coefficients in the authors' best linear fit were reported as 1.00 ($`P`$ <.001 for each).
- **Calibration by rank (p. 815, Figure 2).** ATEs estimated by augmented inverse probability weighting (AIPW) and ordinary least squares (OLS) generally rise across CATE quintiles, with 95% confidence intervals plotted. The text calls the increase monotonic. Both plotted series show a small decrease from Q3 to Q4.
- **Pattern of heterogeneity (p. 816, Figures 3–4).** The simulated effect is constant for $`n<41`$ and decreases beyond the threshold. Figure 3 displays the nonlinear pattern in estimated CATEs. Figure 4 groups the estimates by $`B`$ and the indicator for $`N\geq41`$.

| $`B`$ | $`N\geq41`$ indicator | Mean estimated CATE | SD |
| --- | --- | --- | --- |
| 1 | 0 | 0.0819 | 0.0174 |
| 1 | 1 | −0.0759 | 0.0394 |
| 0 | 0 | 0.0702 | 0.0186 |
| 0 | 1 | −0.0654 | 0.0368 |

- **Prioritization (p. 817, Figure 5).** The TOC point estimates are positive for plotted fractions below 1, and the curve reaches zero when the fraction treated is 1 by construction. The dashed curves show 95% confidence intervals. The paper links the [simulation R code](https://github.com/Koinoue/GRF-calibration/blob/main/AJEsimulation.r) in its Data availability statement.

## Figures

Docling extracted 10 image segments from five numbered figures and the front matter. See the complete Figure 1 on journal p. 814 for the closing text clipped from both panels. The Docling version probe timed out.

### Unlabeled figure 1 (PDF page 1)
*Oxford logo. Source: Shiba and Inoue (2024), Harnessing causal forests for epidemiologic research: key considerations, p. 813.* (logo, banner or icon, not shown)

### Unlabeled figure 2 (PDF page 1)
*Johns Hopkins Bloomberg School of Public Health logo. Source: Shiba and Inoue (2024), Harnessing causal forests for epidemiologic research: key considerations, p. 813.* (logo, banner or icon, not shown)

### Unlabeled figure 3 (PDF page 1)
*Inoue's byline icon and affiliation markers. Source: Shiba and Inoue (2024), Harnessing causal forests for epidemiologic research: key considerations, p. 813.* (logo, banner or icon, not shown)

### Unlabeled figure 4 (PDF page 1)
*Shiba's byline icon and affiliation marker. Source: Shiba and Inoue (2024), Harnessing causal forests for epidemiologic research: key considerations, p. 813.* (logo, banner or icon, not shown)

### Figure 1A (PDF page 2)
![Figure 1A, honesty](../source-figures/shiba-2024-causal-forests/raw/fig-05-page-2.png)

*Illustration of the 2 sample-splitting procedures involved in causal forest: honesty (A) and fold-based sample-splitting (B). CATE, conditional average treatment effect. This crop shows panel A. Source: Shiba and Inoue (2024), Harnessing causal forests for epidemiologic research: key considerations, p. 814.*

*Figure from Shiba and Inoue (2024), [original source](https://doi.org/10.1093/aje/kwae003). © its authors or publisher; not covered by this repository's licence.*

### Figure 1B (PDF page 2)
![Figure 1B, fold-based sample splitting](../source-figures/shiba-2024-causal-forests/raw/fig-06-page-2.png)

*Fold-based sample-splitting (B). [via page-adjacency heuristic] This crop shows panel B. Source: Shiba and Inoue (2024), Harnessing causal forests for epidemiologic research: key considerations, p. 814.*

*Figure from Shiba and Inoue (2024), [original source](https://doi.org/10.1093/aje/kwae003). © its authors or publisher; not covered by this repository's licence.*

### Figure 2 (PDF page 3)
![Figure 2, ATEs by CATE quintile](../source-figures/shiba-2024-causal-forests/raw/fig-07-page-3.png)

*Plot of the group-specific average treatment effect (ATE) according to the ranking of the estimated conditional average treatment effect (CATE) based on the causal forest model. Bars show 95% CIs. AIPW, augmented inverse probability weighting; OLS, ordinary least squares; Q, quintile. Source: Shiba and Inoue (2024), Harnessing causal forests for epidemiologic research: key considerations, p. 815.*

*Figure from Shiba and Inoue (2024), [original source](https://doi.org/10.1093/aje/kwae003). © its authors or publisher; not covered by this repository's licence.*

### Figure 3 (PDF page 4)
![Figure 3, estimated CATEs against N](../source-figures/shiba-2024-causal-forests/raw/fig-08-page-4.png)

*Scatterplot of estimated conditional average treatment effects (CATEs) with N, demonstrating the nonlinear trend in effect heterogeneity. Source: Shiba and Inoue (2024), Harnessing causal forests for epidemiologic research: key considerations, p. 816.*

*Figure from Shiba and Inoue (2024), [original source](https://doi.org/10.1093/aje/kwae003). © its authors or publisher; not covered by this repository's licence.*

### Figure 4 (PDF page 4)
![Figure 4, CATE heat map by B and the indicator for N at least 41](../source-figures/shiba-2024-causal-forests/raw/fig-09-page-4.png)

*Heat map for assessment of high-dimensional effect heterogeneity. CATE, conditional average treatment effect. Source: Shiba and Inoue (2024), Harnessing causal forests for epidemiologic research: key considerations, p. 816.*

*Figure from Shiba and Inoue (2024), [original source](https://doi.org/10.1093/aje/kwae003). © its authors or publisher; not covered by this repository's licence.*

### Figure 5 (PDF page 5)
![Figure 5, targeting operator characteristic curve](../source-figures/shiba-2024-causal-forests/raw/fig-10-page-5.png)

*Targeting operator characteristics according to the estimated conditional average treatment effects (CATEs). The y-axis shows the difference in treatment effects for a situation where individuals from the top X% of the estimated CATE distribution were treated as compared with a situation where all patients were treated. Dashed lines show the 95% CIs. Source: Shiba and Inoue (2024), Harnessing causal forests for epidemiologic research: key considerations, p. 817.*

*Figure from Shiba and Inoue (2024), [original source](https://doi.org/10.1093/aje/kwae003). © its authors or publisher; not covered by this repository's licence.*

## Limitations

- The calibration fit uses a statistical estimand on held-out data. The authors emphasize that it does not check predictions directly against true causal effects, and that heterogeneity due to unmeasured variables cannot be captured by the fitted forest (p. 815).
- The chosen $`B`$ and $`N`$ patterns were known in the simulation. The authors describe identifying informative combinations of covariates in applications as an open challenge that calls for subject-matter knowledge (p. 817).
- Wide CATE intervals can make individual treatment prioritization uncertain even when point estimates are positive. The authors cite another simulation in which a tree-based model underestimated uncertainty in nonoverlap regions and recommend comparing causal forests with alternative methods (p. 817).

## Connections

- [src-komura-2026-machine-learning-hte](src-komura-2026-machine-learning-hte.md) provides a complementary workflow for detecting, characterizing and visualizing CATEs.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) and [positivity](../assumptions/positivity.md) are relevant to the interpretation of fitted CATEs and the limits discussed on pp. 814 and 817.

## Common confusions

- **Honesty versus fold-based splitting.** Honesty separates tree construction from estimation within a tree. Fold-based splitting separates fitting the forest from predicting CATEs for a held-out group (pp. 813–814).
- **Effect modification versus causal interaction.** CATE variation can describe where the treatment effect differs. Causal interaction asks whether intervening on the covariate would change that effect (p. 814).
- **Calibration versus prioritization.** The calibration fit assesses the mean and differential predictions. The TOC evaluates the ordering implied by a prioritization score by comparing average effects at different treated fractions (pp. 815, 817).

## Quotes

> "descriptively pinpoint subgroups for which the treatment exhibits greater or lesser impacts"

— p. 814, on using covariates associated with CATEs.

## Open Questions

- How stable are the estimated subgroup patterns and the prioritization ranking when informative combinations of covariates are unknown and treatment overlap is limited? (p. 817)

## Personal Notes

<!--
## __ingest_review

Q1 Source-grounding: yes. The commentary and simulated scenario have printed page and figure locators.
Q2 Out-of-source: yes. Links lead to related topics or the authors' linked code. The open question is marked as a question.
Q3 Term-drift: yes. CATEs, group ATEs and contrasts under joint interventions are distinct.
Q4 Common confusions: yes. The draft distinguishes the two kinds of splitting, effect modification from causal interaction, and calibration from prioritization.
Q5 Quantitative fidelity: yes. Checked the reported coefficients on p. 815 and the four means and SDs in Figure 4. The overall rise and Q3-to-Q4 decrease in Figure 2 are described separately.
Q6 Negation and qualification: yes. Preserved the treatment-versus-joint exchangeability distinction, limits of calibration and uncertainty under weak overlap.
Q7 Causal versus associational language: yes. The simulation and the treatment-effect contrasts retain their causal target. Covariates associated with CATEs describe subgroups.
Q8 Cross-page conflict: yes. No conflict identified in the relevant indexed entries. The Figure 2 discrepancy is internal to this source.
-->
