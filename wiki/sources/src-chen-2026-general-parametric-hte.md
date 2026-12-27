---
title: "Comparing methods to assess treatment effect heterogeneity in general parametric regression models"
type: source
tags: [HTE, effect-modification, regression, simulation, survival-analysis]
created: 2026-11-21
last_updated: 2026-11-21
status: draft
sources: [chen2026comparingmethodsassess]
citation_key: chen2026comparingmethodsassess
doi: 10.1002/sim.70381
pmid: "41569617"
study_design: methods-paper
drafted_by: codex(unreported)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1002/sim.70381](https://doi.org/10.1002/sim.70381) · [PubMed 41569617](https://pubmed.ncbi.nlm.nih.gov/41569617/)

# Comparing methods to assess treatment effect heterogeneity in general parametric regression models

## TL;DR
Chen et al. compare global tests and variable-importance methods for exploratory treatment effect heterogeneity (TEH) on the effect scale of a prespecified regression model. Their score-residual approach fits a common treatment effect, then uses the treatment coefficient's patient-level score contributions to test for variation with baseline covariates and rank candidate modifiers. In the simulations, residual methods performed well across outcome types, with meaningful differences across scenarios and comparators.

## Background
Yao Chen, Sophie Sun, Konstantinos Sechidis, Cong Zhang, Torsten Hothorn, and Björn Bornkamp. *Statistics in Medicine* 45(1–2), e70381 (2026). [Journal article and supporting information](https://doi.org/10.1002/sim.70381).

The paper implements two parts of the exploratory WATCH workflow: step 3a assesses overall evidence against homogeneity and step 3b ranks possible effect modifiers. Step 3c uses descriptive plots to show the pattern of variation. The authors recommend choosing candidate modifiers from external evidence before analysis and interpreting the rankings and plots alongside the global evidence (Section 1.1).

## Methods
- **Model-defined treatment effect (Sections 2.1–2.2).** Fit a main-effects model with treatment and the prespecified potential modifiers as prognostic terms. The overall treatment parameter is the treatment coefficient $`\delta_m`$ in model $`m`$. The model determines the scale, such as log odds for logistic regression or log hazard for Cox regression. For generalized linear models the paper describes a pseudo-true target that can depend on which covariates enter and how they are modeled, including when the fit omits treatment interactions.
- **Global test from scores (Section 2.4).** Take each observation's score for the fitted treatment coefficient. For the unit-variance normal likelihood, Equation (3) expresses the score as $`r_i z_i`$, where $`r_i`$ is the fitted least-squares residual. With $`z_i`$ coded 0 for control, control observations have zero score in that example. Centering to $`\tilde z_i=z_i-E[Z_i\mid X_i]`$ lets both arms contribute. The analysis tests dependence of the scores on the baseline covariates. The permutation framework uses a maximum or quadratic statistic from standardized covariate–score associations.
- **Prognostic modeling and variable ranking (Sections 2.4 and 3.3, Appendix A).** The two residual approaches use either the union of covariates selected by arm-specific LASSO fits or a pooled ridge-derived risk score. A conditional random forest predicts the treatment scores from candidate covariates, and permutation importance ranks the candidates. This forest can accommodate higher-order covariate structure in the score prediction.
- **Comparators (Sections 2.3 and 3.3).** The likelihood-ratio tests compare the common-effect fit with a model adding the specified treatment-by-covariate terms. The paper compares reference and parametric-bootstrap critical values. Goeman's global test uses a zero random-interaction variance null. The model-based partitioning (MOB) variants use orthogonalized treatment scores and per-covariate fluctuation tests at the root, with Bonferroni adjustment. In the simulation the oracle uses the true prognostic and predictive forms.
- **Materials.** The Version of Record includes Appendix A. The two locally expanded scripts from Wiley Data S1 were read as text. 'illustration_score_resid.R' illustrates score behavior with four fitted specifications, while Figure 2 presents six. 'illustration_trt_effect.R' illustrates conditional versus marginal treatment coefficients in logistic regressions. The article's data availability statement also points to the [WATCH repository](https://github.com/Novartis/WATCH/).

## Identification
The setting is exploratory analysis in randomized trials, where the assignment probability used in the centering definition is known. The global test concerns homogeneity on the specified model scale over the supplied baseline covariates. It relies on the score construction under that model and on calibration of the chosen test. The authors demonstrate that omitting a prognostic covariate can distort the score-based assessment in their uncentered normal-model example. For the time-to-event illustration the reference model is proportional hazards, and the authors report using Schoenfeld residual tests for the treatment terms. The paper's model-based target and test calibration are separate from identifying a causal effect of changing a candidate modifier.

## Results
**Effect scale (Table 1, pp. 2–3).** The subgroup has the larger absolute response difference and the complement has the larger response ratio. Both odds ratios are 8.

| Group | New drug response | Control response | Difference | Ratio | Odds ratio |
| --- | ---: | ---: | ---: | ---: | ---: |
| Subgroup | 0.8 | 0.333 | 0.467 | 2.4 | 8 |
| Complement | 0.25 | 0.04 | 0.21 | 6.25 | 8 |

With 50% in each stratum in this illustration, the pseudo-true log odds ratio is approximately 1.57 without the subgroup main effect and approximately 2.08 with it (Section 2.2).

**Score illustration (Section 2.4.1, Figure 2).** In the no-TEH dataset, omitting the prognostic covariate in the uncentered fit M5 yields Kendall correlation 0.49 and global $`p<0.001`$. Its centered counterpart M2 yields correlation 0 and $`p=0.21`$. With that covariate included, the centered M1 and uncentered M4 correlations are 0.04 and 0.03 under homogeneity and 0.64 and 0.42 in the heterogeneous dataset.

**Benchmark (Section 3, Table 2, Figures 3–5).** The two-arm simulations use $`n=500`$, 30 baseline covariates, four data-generating structures, and 500 replicates per scenario. Outcomes are continuous, binary, count, and time-to-event. The likelihood-ratio test using the asymptotic reference for non-continuous outcomes gives p-values that are too small under homogeneity. MOB is somewhat conservative. The score-residual tests showed broadly similar performance with LASSO and ridge risk adjustment, and Goeman's test was competitive in some scenarios. For identifying the top modifier, the comparative advantage of Goeman's test and the residual methods varied by scenario, and the likelihood-based ranking was generally weaker. The authors link the maximum statistic's advantage in Appendix A to heterogeneity driven by one or two variables.

**Synthetic cardiovascular example (Section 4, Figures 6–7).** A simulated trial mimics time to major adverse cardiovascular events, with 3,344 placebo and 2,263 treated participants and 19 prespecified candidate modifiers. The overall Cox comparison gives $`p=0.036`$. Global heterogeneity tests on the log hazard ratio give $`p=0.88`$ with all covariates (V1) and $`p=0.89`$ with the ridge risk score (V2). The corresponding MOB p-values are 0.87 and 0.70. The authors report weak evidence against homogeneity and little separation in the permutation importance rankings.

**Synthetic dose example (Appendix A, Equation A1, Figures A6–A8).** A model linear in centered square-root dose is fitted to the log-transformed hs-CRP change outcome. The authors find stronger evidence against homogeneity in this illustration and emphasize checking the practical magnitude of the differences across doses and covariates.

## Figures

Docling extracted 19 image segments, including four front-matter graphics and all 15 numbered figures. The appendix labels (A1–A8) were matched to the printed PDF captions. Tables 1, 2, and A1 are on pp. 2, 7, and 18. Table 1 is transcribed above.

### Unlabeled figure 1 (page 1)
_Author identifier icon in the front matter. Source: Yao Chen, Sophie Sun, Konstantinos Sechidis, Cong Zhang, Torsten Hothorn, and Björn Bornkamp (2026), *Comparing methods to assess treatment effect heterogeneity in general parametric regression models*, p. 1._ (logo, banner or icon, not shown)

### Unlabeled figure 2 (page 1)
_Author identifier icon in the front matter. Source: Yao Chen, Sophie Sun, Konstantinos Sechidis, Cong Zhang, Torsten Hothorn, and Björn Bornkamp (2026), *Comparing methods to assess treatment effect heterogeneity in general parametric regression models*, p. 1._ (logo, banner or icon, not shown)

### Unlabeled figure 3 (page 1)
_Publisher's update indicator in the front matter. Source: Yao Chen, Sophie Sun, Konstantinos Sechidis, Cong Zhang, Torsten Hothorn, and Björn Bornkamp (2026), *Comparing methods to assess treatment effect heterogeneity in general parametric regression models*, p. 1._ (logo, banner or icon, not shown)

### Unlabeled figure 4 (page 1)
_Publisher and journal logos in the front matter. Source: Yao Chen, Sophie Sun, Konstantinos Sechidis, Cong Zhang, Torsten Hothorn, and Björn Bornkamp (2026), *Comparing methods to assess treatment effect heterogeneity in general parametric regression models*, p. 1._ (logo, banner or icon, not shown)

### Figure 1 (page 2)
![Figure 1](../source-figures/chen-2026-general-parametric-hte/raw/fig-05-page-2.png)

_The four WATCH steps and the three components of TEH exploration. Source: Yao Chen, Sophie Sun, Konstantinos Sechidis, Cong Zhang, Torsten Hothorn, and Björn Bornkamp (2026), *Comparing methods to assess treatment effect heterogeneity in general parametric regression models*, p. 2._

*Figure from Chen et al. (2026), [original source](https://doi.org/10.1002/sim.70381). © its authors or publisher; not covered by this repository's licence.*

### Figure 2 (page 6)
![Figure 2](../source-figures/chen-2026-general-parametric-hte/raw/fig-06-page-6.png)

_Treatment score residuals against the prognostic covariate in the homogeneous and heterogeneous datasets (fits M1–M6). Source: Yao Chen, Sophie Sun, Konstantinos Sechidis, Cong Zhang, Torsten Hothorn, and Björn Bornkamp (2026), *Comparing methods to assess treatment effect heterogeneity in general parametric regression models*, p. 6._

*Figure from Chen et al. (2026), [original source](https://doi.org/10.1002/sim.70381). © its authors or publisher; not covered by this repository's licence.*

### Figure 3 (page 9)
![Figure 3](../source-figures/chen-2026-general-parametric-hte/raw/fig-07-page-9.png)

_Empirical cumulative distributions of global-test p-values under treatment effect homogeneity. Source: Yao Chen, Sophie Sun, Konstantinos Sechidis, Cong Zhang, Torsten Hothorn, and Björn Bornkamp (2026), *Comparing methods to assess treatment effect heterogeneity in general parametric regression models*, p. 9._

*Figure from Chen et al. (2026), [original source](https://doi.org/10.1002/sim.70381). © its authors or publisher; not covered by this repository's licence.*

### Figure 4 (page 10)
![Figure 4](../source-figures/chen-2026-general-parametric-hte/raw/fig-08-page-10.png)

_Median surprise values across strengths of treatment effect heterogeneity and outcome types. Source: Yao Chen, Sophie Sun, Konstantinos Sechidis, Cong Zhang, Torsten Hothorn, and Björn Bornkamp (2026), *Comparing methods to assess treatment effect heterogeneity in general parametric regression models*, p. 10._

*Figure from Chen et al. (2026), [original source](https://doi.org/10.1002/sim.70381). © its authors or publisher; not covered by this repository's licence.*

### Figure 5 (page 11)
![Figure 5](../source-figures/chen-2026-general-parametric-hte/raw/fig-09-page-11.png)

_Probability that the top-ranked covariate is a true modifier in the simulated heterogeneous scenarios. Source: Yao Chen, Sophie Sun, Konstantinos Sechidis, Cong Zhang, Torsten Hothorn, and Björn Bornkamp (2026), *Comparing methods to assess treatment effect heterogeneity in general parametric regression models*, p. 11._

*Figure from Chen et al. (2026), [original source](https://doi.org/10.1002/sim.70381). © its authors or publisher; not covered by this repository's licence.*

### Figure 6 (page 11)
![Figure 6](../source-figures/chen-2026-general-parametric-hte/raw/fig-10-page-11.png)

_Kaplan–Meier event-free survival in the synthetic time-to-event example. Source: Yao Chen, Sophie Sun, Konstantinos Sechidis, Cong Zhang, Torsten Hothorn, and Björn Bornkamp (2026), *Comparing methods to assess treatment effect heterogeneity in general parametric regression models*, p. 11._

*Figure from Chen et al. (2026), [original source](https://doi.org/10.1002/sim.70381). © its authors or publisher; not covered by this repository's licence.*

### Figure 7 (page 12)
![Figure 7](../source-figures/chen-2026-general-parametric-hte/raw/fig-11-page-12.png)

_Conditional forest permutation importance for baseline covariates in the two Cox model variants. Source: Yao Chen, Sophie Sun, Konstantinos Sechidis, Cong Zhang, Torsten Hothorn, and Björn Bornkamp (2026), *Comparing methods to assess treatment effect heterogeneity in general parametric regression models*, p. 12._

*Figure from Chen et al. (2026), [original source](https://doi.org/10.1002/sim.70381). © its authors or publisher; not covered by this repository's licence.*

### Figure A1 (page 15)
![Figure A1](../source-figures/chen-2026-general-parametric-hte/raw/fig-12-page-15.png)

_Simulated censoring-time distribution for 1,000 observations. Source: Yao Chen, Sophie Sun, Konstantinos Sechidis, Cong Zhang, Torsten Hothorn, and Björn Bornkamp (2026), *Comparing methods to assess treatment effect heterogeneity in general parametric regression models*, p. 15._

*Figure from Chen et al. (2026), [original source](https://doi.org/10.1002/sim.70381). © its authors or publisher; not covered by this repository's licence.*

### Figure A2 (page 15)
![Figure A2](../source-figures/chen-2026-general-parametric-hte/raw/fig-13-page-15.png)

_Frequency with which covariates rank first under homogeneity. The dashed line marks 1/30. Source: Yao Chen, Sophie Sun, Konstantinos Sechidis, Cong Zhang, Torsten Hothorn, and Björn Bornkamp (2026), *Comparing methods to assess treatment effect heterogeneity in general parametric regression models*, p. 15._

*Figure from Chen et al. (2026), [original source](https://doi.org/10.1002/sim.70381). © its authors or publisher; not covered by this repository's licence.*

### Figure A3 (page 16)
![Figure A3](../source-figures/chen-2026-general-parametric-hte/raw/fig-14-page-16.png)

_Null p-value distributions by prognostic modeling option, treatment coding and test statistic. Source: Yao Chen, Sophie Sun, Konstantinos Sechidis, Cong Zhang, Torsten Hothorn, and Björn Bornkamp (2026), *Comparing methods to assess treatment effect heterogeneity in general parametric regression models*, p. 16._

*Figure from Chen et al. (2026), [original source](https://doi.org/10.1002/sim.70381). © its authors or publisher; not covered by this repository's licence.*

### Figure A4 (page 16)
![Figure A4](../source-figures/chen-2026-general-parametric-hte/raw/fig-15-page-16.png)

_P-value distributions with heterogeneity under the centered treatment coding. Source: Yao Chen, Sophie Sun, Konstantinos Sechidis, Cong Zhang, Torsten Hothorn, and Björn Bornkamp (2026), *Comparing methods to assess treatment effect heterogeneity in general parametric regression models*, p. 16._

*Figure from Chen et al. (2026), [original source](https://doi.org/10.1002/sim.70381). © its authors or publisher; not covered by this repository's licence.*

### Figure A5 (page 17)
![Figure A5](../source-figures/chen-2026-general-parametric-hte/raw/fig-16-page-17.png)

_Survival curves and log hazard ratios by ethnicity and baseline sitting diastolic blood pressure in the synthetic example. Source: Yao Chen, Sophie Sun, Konstantinos Sechidis, Cong Zhang, Torsten Hothorn, and Björn Bornkamp (2026), *Comparing methods to assess treatment effect heterogeneity in general parametric regression models*, p. 17._

*Figure from Chen et al. (2026), [original source](https://doi.org/10.1002/sim.70381). © its authors or publisher; not covered by this repository's licence.*

### Figure A6 (page 18)
![Figure A6](../source-figures/chen-2026-general-parametric-hte/raw/fig-17-page-18.png)

_Log-transformed hs-CRP change across doses, showing observations and dose-specific means. Source: Yao Chen, Sophie Sun, Konstantinos Sechidis, Cong Zhang, Torsten Hothorn, and Björn Bornkamp (2026), *Comparing methods to assess treatment effect heterogeneity in general parametric regression models*, p. 18._

*Figure from Chen et al. (2026), [original source](https://doi.org/10.1002/sim.70381). © its authors or publisher; not covered by this repository's licence.*

### Figure A7 (page 19)
![Figure A7](../source-figures/chen-2026-general-parametric-hte/raw/fig-18-page-19.png)

_Conditional forest permutation importance for two prognostic adjustment options in the synthetic dose example. Source: Yao Chen, Sophie Sun, Konstantinos Sechidis, Cong Zhang, Torsten Hothorn, and Björn Bornkamp (2026), *Comparing methods to assess treatment effect heterogeneity in general parametric regression models*, p. 19._

*Figure from Chen et al. (2026), [original source](https://doi.org/10.1002/sim.70381). © its authors or publisher; not covered by this repository's licence.*

### Figure A8 (page 19)
![Figure A8](../source-figures/chen-2026-general-parametric-hte/raw/fig-19-page-19.png)

_Fitted outcomes and treatment contrasts across screening BMI and baseline log hs-CRP in the synthetic dose example. Source: Yao Chen, Sophie Sun, Konstantinos Sechidis, Cong Zhang, Torsten Hothorn, and Björn Bornkamp (2026), *Comparing methods to assess treatment effect heterogeneity in general parametric regression models*, p. 19._

*Figure from Chen et al. (2026), [original source](https://doi.org/10.1002/sim.70381). © its authors or publisher; not covered by this repository's licence.*

## Limitations
- **Authors' caveats, paraphrased.** WATCH is exploratory and modifiers require external support for interpretation. The benchmark has two prognostic variables in each data-generating structure and one or two variables driving heterogeneity. The relative performance of prognostic adjustment and test statistics can depend on that structure. The authors note possible instability of cross-validated LASSO results across folds and distinguish strong statistical evidence from clinically meaningful heterogeneity in the dose example.
- **Source wording.** The abstract describes a clinical-trial illustration. Sections 4–5 and Appendix A describe simulated data mimicking a trial, and the summary here follows those sections. Section 3.3.1 describes the ridge-based variant, labeled "Residual Risk" in the figures. The Data S1 score script's four specifications are an illustration of the same mechanism, with its uncentered fits corresponding by formula to the published M4 and M5. No computational reproduction was part of this ingest.

## Connections
- [src-lipkovich-2024-treatment-effect-heterogeneity](src-lipkovich-2024-treatment-effect-heterogeneity.md) covers effect scales and the broader range of exploratory HTE methods. Chen et al. cite it as reference 4.
- [src-komura-2026-machine-learning-hte](src-komura-2026-machine-learning-hte.md) covers estimation and exploration of a covariate-conditional mean contrast. Chen et al. start from the treatment parameter and scale of a selected regression model.

## Common confusions
- **Model coefficient and CATE.** The CATE discussed in Section 1 is a difference of conditional outcome expectations. Here the main effect scale can be a log odds or log hazard ratio. A common effect on one scale can coexist with heterogeneity on another (Table 1).
- **Scores and individual effects.** A score is an observed contribution to the likelihood derivative, interpreted as a directional clue about departure from a common treatment effect. Ranking variables by their ability to predict the scores addresses a distinct question from estimating a person's potential-outcome contrast.
- **Overall treatment effect and TEH.** Section 4 tests the treatment coefficient and separately tests homogeneity across the candidate covariates. Weak evidence against homogeneity makes the rankings exploratory even when the overall treatment comparison yields a small p-value.

## Quotes
> "the targeted estimand depends on the analysis model" (p. 3, Section 2.2)

## Open Questions
- How do the maximum and quadratic score tests compare when heterogeneity is spread over many weak modifiers?
- Which effect scale is most interpretable for a given trial decision, and how would its choice change the interpretation of the global test and rankings?

## Personal Notes

<!--
## __ingest_review
1. yes — Paper sections, tables, and figures ground the prose. Data S1 was inspected for the limited claims about the two illustrations.
2. yes — The dose and survival examples follow the source's synthetic-data description. The open questions are framed as questions.
3. yes — Separates model-scale effects, conditional mean contrasts, and individual likelihood scores.
4. yes — Covers the distinction between the overall treatment comparison and the global homogeneity test, as well as scores versus individual effects.
5. yes — Table 1, Figure 2 and Section 4 values checked against the Version of Record.
6. yes — Simulation performance, prognostic-model dependence and exploratory interpretation retain their scope.
7. yes — Modifier rankings are described as exploratory. No causal role is assigned to a ranked covariate.
8. yes — No conflict identified in the relevant indexed entries.
-->
