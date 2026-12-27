---
title: "Estimating and discovering heterogeneous treatment effects using machine learning in epidemiological studies: a practical guide"
type: source
tags: [HTE, CATE, machine-learning, effect-measure-modification, causal-forest]
created: 2026-11-21
last_updated: 2026-11-21
status: draft
sources: [komura2026estimatingdiscoveringheterogeneous]
citation_key: komura2026estimatingdiscoveringheterogeneous
doi: 10.1093/ije/dyag092
pmid: "42287695"
study_design: methods-paper
estimand: CATE
drafted_by: codex(unreported)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1093/ije/dyag092](https://doi.org/10.1093/ije/dyag092) · [PubMed 42287695](https://pubmed.ncbi.nlm.nih.gov/42287695/)

# Estimating and discovering heterogeneous treatment effects using machine learning in epidemiological studies: a practical guide

## TL;DR

Komura, Bargagli-Stoffi, Arah and Inoue (2026) give a workflow for estimating the conditional average treatment effect (CATE), checking model calibration, and describing patterns of treatment-effect heterogeneity (HTE). A matched observational example from the Health and Retirement Study (HRS) illustrates how to summarize a granular CATE model using quintile-specific estimates and covariate profiles.

## Background

The motivating question determines which heterogeneity matters. Table 1 (p. 2) lists five uses: targeting resources, investigating mechanisms, generating hypotheses, assessing health equity, and judging generalizability or transportability. The tutorial distinguishes stratification by baseline outcome risk from effect modeling across multiple covariates. It presents flexible effect modeling as useful for exploratory discovery when candidate subgroup rules are uncertain (pp. 2–3).

## Methods

- **Estimand.** For binary treatment $`A`$ and a covariate profile $`X=x`$, the article defines an additive CATE, $`\tau(x)=E[Y^{A=1}-Y^{A=0}\mid X=x]`$. Variation in $`\tau(x)`$ across profiles is HTE on this scale. A group average treatment effect (GATE) summarizes the effect over a more broadly defined subgroup (p. 3).
- **Meta-learners.** The S-learner fits one outcome model with treatment as a predictor and contrasts its predictions under treatment and control. The T-learner fits separate outcome models by arm. The X-learner forms arm-specific imputed contrasts and combines the effect models with propensity-score weights. The DR-learner regresses a pseudo-outcome built from outcome predictions and the propensity score, with potentially unstable estimates at extreme propensity scores. The R-learner residualizes the outcome and treatment before fitting the effect function (Table 2, Figure 1, Supplementary Methods S1).
- **Forests.** The causal tree splits on treatment-effect heterogeneity and balances the gain from separating effects against the variance of leaf estimates. Honesty separates split selection from leaf estimation. A causal forest pools estimates over multiple trees. The distinct cross-fitting step predicts each held-out fold using a forest fitted on the other folds. The Bayesian causal forest described in Table 2 and Supplementary Methods S1 models prognosis and the treatment effect as separate tree ensembles and reports credible intervals.
- **Calibration and discovery.** The best linear predictor (BLP) coefficients for the mean forest and differential forest describe calibration of the average and heterogeneous effects, respectively, with 1 as the calibration benchmark. A ranking check compares subgroup ATEs across groups ordered by predicted CATE. The tutorial discusses subgroup profiles, variable importance and SHAP as descriptive tools for exploring what drives the predictions (pp. 6–7, Figure 3, Supplementary Methods S2).
- **HRS example.** Starting with the 2008 HRS wave, the authors sequentially matched US adults aged ≥50 whose spouses reported a new stroke and survived to the index wave. Each exposed participant could be matched to up to five participants whose spouses had yet to report a stroke as of the same wave (2010–2020). The match used age, gender, race and education, without replacement. Depressive symptoms were measured at the matched index wave using the 0–8 CES-D8 score. The forest used 35 prior-wave characteristics and 10-fold cross-fitting. The authors used `missRanger` for missing data and augmented inverse probability weighting to estimate ATEs and 95% CIs across predicted-CATE quintiles (pp. 7–8, Supplementary Methods S3, Table S1 and Figure S1).

The publisher supplement contains Methods S1–S3, Tables S1–S3 and Figures S1–S3. Local supplement PDF. The main text points to R simulation examples (p. 7). [Authors' R code](https://github.com/Toshi934/HTE_simulation/blob/main/Simulation.Rmd).

## Identification

The authors give conditional exchangeability, consistency and positivity as identifying assumptions for a causal CATE. They state that these conditions must hold within the causal tree's terminal nodes for a causal interpretation and recommend including candidate confounders and effect modifiers in the analysis (p. 3). In the HRS example, candidate adjustment variables came from the prior survey wave to reduce the risk of conditioning on mediators. The application is presented as an exploration of heterogeneous associations following spousal stroke (p. 7 and Supplementary Methods S3).

## Results

- **Sample.** The HRS analysis included 1,835 participants, 342 exposed and 1,493 unexposed (Supplementary Table S2 and Figure S1).
- **Calibration.** The fitted forest's BLP coefficients were 1.05 (95% CI 0.04–2.06) for the mean forest and 0.81 (95% CI 0.33–1.29) for the differential forest. The authors describe the fit as reasonable. The AIPW point estimates increased monotonically across the CATE quintiles (p. 8 and Supplementary Figure S2).
- **Highest versus lowest predicted CATE.** In Supplementary Figure S2, the Q5 annotation reports a CES-D8 score increase of 2.32 points (95% CI 1.13–3.51). The same plot labels its vertical axis `ATE (PP)` and defines `PP` as percentage points in the caption. The number above follows the annotation and the score outcome defined in Supplementary Methods S3. The plot's axis unit is unresolved. Table S3 reports a mean age of 68.8 in Q1 versus 75.0 in Q5 and health insurance coverage of 92% versus 18%. The main text reports mean household wealth of $792,350 versus $324,120. Health insurance, household wealth and age were the top three variables by split importance (p. 8, Supplementary Table S3 and Figure S3).

## Figures

The main PDF contains three numbered figures. This extraction contains Figures 1–2, two publisher front-matter graphics and five small elements from Figure 3. Read the complete three-step workflow on p. 8. The supplement's Figures S1–S3 remain in the separate PDF on pp. 17–19. The main-text Table 2 spans pp. 4–5.

### Unlabeled figure 0 (page 1)
*International Epidemiological Association logo. Source: publisher front matter of Komura, Bargagli-Stoffi, Arah and Inoue (2026), p. 1.* (logo, banner or icon, not shown)

### Unlabeled figure 1 (page 1)
*ORCID icon. Source: publisher front matter of Komura, Bargagli-Stoffi, Arah and Inoue (2026), p. 1.* (logo, banner or icon, not shown)

### Figure 1 (page 6)
![Figure 1](../source-figures/komura-2026-machine-learning-hte/raw/fig-03-page-6.png)

*Illustration of meta-learner algorithms (also called meta-algorithms). Source: Komura, Bargagli-Stoffi, Arah and Inoue (2026), Estimating and discovering heterogeneous treatment effects using machine learning in epidemiological studies, p. 6.*

*Figure from Komura et al. (2026), [original source](https://doi.org/10.1093/ije/dyag092). Reproduced under CC BY-NC 4.0.*

### Figure 2 (page 7)
![Figure 2](../source-figures/komura-2026-machine-learning-hte/raw/fig-04-page-7.png)

*Illustration of causal tree (A), honesty (B), and cross-fitting (C). Source: Komura, Bargagli-Stoffi, Arah and Inoue (2026), Estimating and discovering heterogeneous treatment effects using machine learning in epidemiological studies, p. 7.*

*Figure from Komura et al. (2026), [original source](https://doi.org/10.1093/ije/dyag092). Reproduced under CC BY-NC 4.0.*

### Figure 3 (page 8, arrow fragment)
![Figure 3 arrow](../source-figures/komura-2026-machine-learning-hte/raw/fig-05-page-8.png)

*Workflow arrow [caption matched via page-adjacency heuristic]. Source: Komura, Bargagli-Stoffi, Arah and Inoue (2026), Figure 3, p. 8.*

*Figure from Komura et al. (2026), [original source](https://doi.org/10.1093/ije/dyag092). Reproduced under CC BY-NC 4.0.*

### Figure 3 (page 8, second arrow fragment)
![Figure 3 second arrow](../source-figures/komura-2026-machine-learning-hte/raw/fig-06-page-8.png)

*Workflow arrow [caption matched via page-adjacency heuristic]. Source: Komura, Bargagli-Stoffi, Arah and Inoue (2026), Figure 3, p. 8.*

*Figure from Komura et al. (2026), [original source](https://doi.org/10.1093/ije/dyag092). Reproduced under CC BY-NC 4.0.*

### Figure 3 (page 8, estimation graphic)
![Figure 3 estimation graphic](../source-figures/komura-2026-machine-learning-hte/raw/fig-07-page-8.png)

*Graphic for step 1, CATE estimation. Source: Komura, Bargagli-Stoffi, Arah and Inoue (2026), Figure 3, p. 8.*

*Figure from Komura et al. (2026), [original source](https://doi.org/10.1093/ije/dyag092). Reproduced under CC BY-NC 4.0.*

### Figure 3 (page 8, calibration graphic)
![Figure 3 calibration graphic](../source-figures/komura-2026-machine-learning-hte/raw/fig-08-page-8.png)

*Graphic for step 2, calibration [caption matched via page-adjacency heuristic]. Source: Komura, Bargagli-Stoffi, Arah and Inoue (2026), Figure 3, p. 8.*

*Figure from Komura et al. (2026), [original source](https://doi.org/10.1093/ije/dyag092). Reproduced under CC BY-NC 4.0.*

### Figure 3 (page 8, discovery graphic)
![Figure 3 discovery graphic](../source-figures/komura-2026-machine-learning-hte/raw/fig-09-page-8.png)

*Graphic for step 3, discovery of HTE insights [caption matched via page-adjacency heuristic]. Source: Komura, Bargagli-Stoffi, Arah and Inoue (2026), Figure 3, p. 8.*

*Figure from Komura et al. (2026), [original source](https://doi.org/10.1093/ije/dyag092). Reproduced under CC BY-NC 4.0.*

## Limitations

- **Precision and interpretation.** The authors note that highly granular CATE estimates can have wide intervals. Group averages may provide more stable contrasts. Simpler summaries may also help when the prediction depends on combinations of covariates that are difficult to interpret (pp. 3, 8–9).
- **Scale and reference.** With baseline mortality risks of 10% and 5%, the paper's hypothetical 2% absolute mortality reduction gives risk ratios of 0.80 and 0.60. A uniform risk ratio of 0.50 would give risk differences of −5% and −2.5%. Resource prioritization can involve comparison with other candidate recipients. The direction of the effect matters when investigating harm (p. 8).
- **Selection in the example.** The matched sample was drawn from survey respondents with participating spouses and excluded strokes followed by death before the index wave. The descriptive Q1–Q5 comparisons concern these matched participants (Supplementary Methods S3 and Figure S1).

## Connections

- [conditional-exchangeability](../assumptions/conditional-exchangeability.md), [consistency](../assumptions/consistency.md), and [positivity](../assumptions/positivity.md) for the identifying conditions listed on p. 3.
- [src-kent-2020-path-statement](src-kent-2020-path-statement.md) for the distinction between risk and effect modeling cited in the introduction.
- [src-li-2024-sta640-ch04-2-machine-learning](src-li-2024-sta640-ch04-2-machine-learning.md) for a related treatment-effect machine learning overview.

## Common confusions

- **Granular CATE and individual treatment effect.** The prediction at $`X=x_i`$ indexes a conditional mean by a person's measured covariates. The literal within-person contrast is $`Y_i^{A=1}-Y_i^{A=0}`$ (p. 3).
- **Predictive importance and causal interaction.** A covariate can help characterize differences in CATE. The authors use BMI to illustrate why changing a predictive characteristic may leave the treatment effect unchanged. The causal forest's split importance describes how the model used a variable (p. 8, Supplementary Methods S2 and Figure S3).
- **Calibration and identification.** BLP coefficients and ranked group estimates assess the fitted predictions in the analysis. A causal interpretation additionally depends on the assumptions listed in the Identification section (p. 3 and Supplementary Methods S2).

## Quotes

> "Moreover, HTE is an inherently relative concept, and hence, defining a reference of comparison deserves careful consideration."

— p. 8, Heterogeneity of HTE.

## Open Questions

- What outcome unit was intended for the vertical axis of Supplementary Figure S2, given the score-point annotation and the percentage-point label?
- How well would the quintile ordering and covariate profiles replicate in another cohort or under a different definition of the index-wave exposure?

## Personal Notes

<!--
## __ingest_review
Q1 Source grounding: yes. Main-text and supplement locators accompany definitions, methods, and selected results.
Q2 Out-of-source material: yes. Interpretations are scoped to the tutorial and its worked example.
Q3 Term drift: yes. The additive CATE follows the paper's potential-outcome definition.
Q4 Common confusions: yes. Granular CATE, individual effects, predictive importance and causal interaction are distinguished.
Q5 Quantitative fidelity: yes. The Q5 annotation and conflicting axis label are both recorded. No scale conversion was inferred.
Q6 Negation and qualifications: yes. The matching restrictions, estimation conditions and exploratory purpose are preserved.
Q7 Causal versus associational language: yes. The HRS application is described as exploratory and observational.
Q8 Cross-page conflict: yes. No canonical-status conflict surfaced in the index check.
-->
