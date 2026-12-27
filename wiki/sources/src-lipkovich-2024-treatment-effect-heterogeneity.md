---
title: Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data
type: source
tags: [HTE, CATE, ITR, subgroup identification, machine learning]
created: 2026-11-21
last_updated: 2026-11-21
status: draft
sources: [lipkovich2024modernapproachesevaluating]
citation_key: lipkovich2024modernapproachesevaluating
doi: 10.1002/sim.10167
pmid: "39054669"
study_design: methods-paper
paradigm: Rubin
estimand: CATE
drafted_by: codex(unreported)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1002/sim.10167](https://doi.org/10.1002/sim.10167) · [PubMed 39054669](https://pubmed.ncbi.nlm.nih.gov/39054669/)

# Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data

## TL;DR

Lipkovich, Svensson, Ratitch, and Dmitrienko (2024) review data-driven estimation of treatment effect heterogeneity (HTE), learning individualized treatment regimens (ITRs), and finding interpretable subgroups. In their synthetic schizophrenia case study, exploratory plots and subgroup searches suggest patterns, but the reported inferential analyses give little support for using those patterns to choose treatment.

## Background

- The tutorial focuses on data-driven discovery in trials and observational studies (pp. 4388–4390). It treats drawing conclusions about newly discovered subgroups as a problem in causal inference, machine learning, and post-selection inference.
- The authors propose assessing uncertainty and false positives across the entire search, controlling model complexity, checking subgroup reproducibility, and obtaining honest effect estimates (Section 3, pp. 4392–4393). A search can be data-driven while its analysis procedure is prespecified.

## Methods

**Method families (Section 4 and Figure 1).** Several procedures combine steps from different families.

| Family | Target | Examples discussed |
| --- | --- | --- |
| Global outcome modeling | Fit treatment-specific response surfaces and contrast them | Virtual Twins, S-, T- and X-learners |
| Direct CATE modeling | Fit a conditional treatment contrast | Causal forest, modified-loss A- and W-learning, residualized R-learning |
| Direct ITR modeling | Learn a rule that assigns a treatment given baseline covariates | Outcome-weighted learning, policy learning with constraints |
| Direct subgroup identification | Search for a simple covariate rule defining an enhanced-effect subgroup | SIDES, sequential-BATTing, CAPITAL |

For global outcome modeling, the tutorial warns that tuning each prediction model separately may perform poorly for the contrast of interest. Its discussion of modified loss and R-learning describes strategies that separate estimation of prognostic or assignment functions from estimation of treatment effect modification. Table A1 (p. 4435) organizes methods by modeling type, application, covariate dimension, outputs, inferential support, and software. Table A2 (p. 4436) inventories stand-alone tools for inference.

**Questions for inference (Section 6).** The authors distinguish testing global HTE, quantifying uncertainty for a CATE or an individual contrast, evaluating a learned regimen, and estimating effects or defining uncertainty about membership after subgroup selection. A sorted group analysis forms groups using out-of-sample predicted CATE and compares group average effects. The best linear predictor approach tests for signal through a coefficient of zero and assesses calibration against a coefficient of one. The policy examples compare the value of a learned rule against a random rule with the same treated proportion. In the subgroup section, the tutorial distinguishes confidence about subgroup membership from confidence about an estimated effect within a selected subgroup.

**Examples (Sections 5 and 7).** The tutorial uses a synthetic dataset based on a Phase III schizophrenia trial and compares selected methods in separate simulation experiments with known CATE. The publisher's Data S1 bundle includes a README, a case-study R script, and the synthetic CSV. The README and script header identify `y.panss42` as the baseline-to-Day-42 change and code the high-dose arm as `trt=1` and placebo as `trt=0`.

## Identification

Section 2 (pp. 4390–4392) defines the individual contrast as $`Y_i(1)-Y_i(0)`$ and CATE as $`\Delta(x)=E[Y(1)-Y(0)\mid X=x]`$. The potential-outcome framing and the paper's explicit reference to strong treatment ignorability motivate the Rubin classification. CATE is the central conditional contrast. Subgroup effects and policy value are additional targets discussed by the tutorial.

- The tutorial assumes consistency, $`Y_i=Y_i(T_i)`$, and presents it as implied by SUTVA. It describes randomization as ensuring treatment ignorability in trials. For observational data it assumes $`T\perp\{Y(1),Y(0)\}\mid X`$ and states that the propensity is bounded away from 0 and 1.
- Section 3 (p. 4392) distinguishes candidate effect modifiers from variables needed for confounding control. When the modifier set alone is insufficient for exchangeability, the paper describes adjusting for additional confounders and marginalizing over them to target effects indexed by the modifiers.
- Outcome orientation matters. Negative changes in PANSS favor active treatment in the case study. The regimen evaluation flips the change score to express improvement as positive. The simulations use a separately defined outcome for which larger values indicate benefit.

## Results

**Synthetic schizophrenia case study (pp. 4405–4409).** The example contrasts antipsychotic medication ($`n=149`$) and placebo ($`n=152`$) on change from baseline to Day 42 in total PANSS score. The mean changes were −13.75 and −14.64, respectively (two-sided $`p=0.615`$). Time since diagnosis and age had the highest causal-forest variable importance. The authors describe exploratory CATE patterns favoring younger and more recently diagnosed patients. Base SIDES gave unadjusted one-sided $`p`$-values of 0.007, 0.008, 0.014, and 0.015 for its top four subgroups, with all four permutation-adjusted values greater than 0.5. Adaptive SIDEScreen found no variable crossing its displayed threshold.

**CAPITAL and sequential-BATTing (p. 4410).** Table 2 reports the terminal nodes in tree order (Figure 7). Effects use the original change score. The RF row averages contrasts from a random-forest T-learner.

| Table 2 row | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Subgroup size | 14 | 47 | 4 | 63 | 77 | 18 | 14 | 64 |
| Naïve estimate | −10.63 | 3.40 | 24.33 | −6.94 | 8.71 | −17.05 | −7.67 | 7.16 |
| RF estimate | −4.50 | 2.19 | 5.30 | −3.94 | 2.82 | −2.94 | −1.53 | 3.07 |

Sequential-BATTing selected `pansspos > 20` (91.4% of the sample). The naïve means were −14.9 and −14.4 for treatment and control. The cross-validation-adjusted means were −13.5 and −16.0, respectively, reversing the direction.

**Formal analyses (Sections 6.1 and 6.3).** The sorted-group test gave $`p=0.927`$ and `grf`'s omnibus calibration test gave $`p=0.949`$. For the learned regimen with no budget constraint, the estimated population average prescriptive effect (PAPE) was −0.29 (SE 2.2, $`p=0.89`$). At the budget $`p=0.49`$ the estimate was −1.1 (SE 1.5, $`p=0.46`$). The illustrative rule had little evidence of improving on random assignment at the same treated proportion.

**Simulations (Section 7, pp. 4419–4424).** Each dataset had $`N=1000`$, with 100 runs per scenario. S1 and S2 were randomized, and S2 added five prognostic variables. S3 generated treatment from the prognostic component, and S4 from the true CATE, with poor overlap in the latter. Performance criteria included CATE correlation, Jaccard agreement of the discovered subgroup with the true subgroup, bias of the estimated effect within the selected subgroup, and utility. In S1, Bayesian causal forest had CATE correlation 0.90 and utility 0.205. In S3, default causal forest found no positive-CATE subgroup, whereas the variant supplied with an improved propensity estimate is reported separately. In S4, unaugmented A-learning had correlation 0.90, while its estimated and true effects in the subgroup it selected were 74.19 and 0.74, respectively (Table 3, p. 4424). This illustrates that ranking or sign recovery can coexist with poor effect calibration.

## Figures

This section displays 43 image segments from automated extraction. The source contains 15 numbered figures. The labels below include nine direct matches and seven page-adjacency assignments. The latter can repeat or refer to tables, and Figures 10–15 have no matching labels in the manifest. Page numbers below refer to the PDF.

### Unlabeled figure 0 (page 1)
*[no caption extracted]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.1.* (logo, banner or icon, not shown)

### Unlabeled figure 1 (page 1)
*[no caption extracted]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.1.* (logo, banner or icon, not shown)

### Unlabeled figure 2 (page 5)
*[no caption extracted]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.5.* (logo, banner or icon, not shown)

### FIGURE 1 (page 7)
*FIGURE 1 Typology of HTE evaluation methods. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.7.* (logo, banner or icon, not shown)

### FIGURE 1 (page 7)
![FIGURE 1](../source-figures/lipkovich-2024-treatment-effect-heterogeneity/raw/fig-05-page-7.png)

*[adjacency-matched page 7, reused]: FIGURE 1 Typology of HTE evaluation methods. [via page-adjacency heuristic; verify]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.7.*

*Figure from Lipkovich et al. (2024), [original source](https://doi.org/10.1002/sim.10167). © its authors or publisher; not covered by this repository's licence.*

### Unlabeled figure 5 (page 11)
*[no caption extracted]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.11.* (logo, banner or icon, not shown)

### Unlabeled figure 6 (page 17)
*[no caption extracted]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.17.* (logo, banner or icon, not shown)

### TABLE 1 (page 19)
*[adjacency-matched page 19]: TABLE 1 Baseline covariates in the schizophrenia case study. [via page-adjacency heuristic; verify]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.19.* (logo, banner or icon, not shown)

### FIGURE 2 (page 20)
*FIGURE 2 Ranking of the baseline covariates in the schizophrenia case study based on variable importance scores from Causal Forest with 10 000 trees. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.20.* (logo, banner or icon, not shown)

### FIGURE 2 (page 20)
![FIGURE 2](../source-figures/lipkovich-2024-treatment-effect-heterogeneity/raw/fig-10-page-20.png)

*[adjacency-matched page 20, reused]: FIGURE 2 Ranking of the baseline covariates in the schizophrenia case study based on variable importance scores from Causal Forest with 10 000 trees. [via page-adjacency heuristic; verify]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.20.*

*Figure from Lipkovich et al. (2024), [original source](https://doi.org/10.1002/sim.10167). © its authors or publisher; not covered by this repository's licence.*

### FIGURE 3 (page 20)
![FIGURE 3](../source-figures/lipkovich-2024-treatment-effect-heterogeneity/raw/fig-11-page-20.png)

*FIGURE 3 Estimated CATE for changes in PANSS total from baseline to Day 42 against the time since diagnosis (diagyears, in the first row) and patient's age (age, in the second row) for the selected approaches in the schizophrenia case study. Larger negative values of CATE indicates superiority of the experimental treatment over control. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.20.*

*Figure from Lipkovich et al. (2024), [original source](https://doi.org/10.1002/sim.10167). © its authors or publisher; not covered by this repository's licence.*

### FIGURE 4 (page 21)
*FIGURE 4 Estimated coefficients from OWL in the schizophrenia case study. See Figure 5 for the resulting probability of assignment to the active treatment. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.21.* (logo, banner or icon, not shown)

### FIGURE 5 (page 21)
![FIGURE 5](../source-figures/lipkovich-2024-treatment-effect-heterogeneity/raw/fig-13-page-21.png)

*[adjacency-matched page 21]: FIGURE 5 Estimated probability of assignment to the recommended active treatment as estimated by OWL in the schizophrenia trial. [via page-adjacency heuristic; verify]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.21.*

*Figure from Lipkovich et al. (2024), [original source](https://doi.org/10.1002/sim.10167). © its authors or publisher; not covered by this repository's licence.*

### FIGURE 5 (page 21)
![FIGURE 5](../source-figures/lipkovich-2024-treatment-effect-heterogeneity/raw/fig-14-page-21.png)

*FIGURE 5 Estimated probability of assignment to the recommended active treatment as estimated by OWL in the schizophrenia trial. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.21.*

*Figure from Lipkovich et al. (2024), [original source](https://doi.org/10.1002/sim.10167). © its authors or publisher; not covered by this repository's licence.*

### FIGURE 6 (page 22)
*FIGURE 6 Variable importance plot for the application of the Adaptive SIDEScreen to the case study. The dotted vertical line indicates the threshold for maximal VI score = E 0 (VI max )+ 1S0(VI max ) computed from 1000 reference data sets. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.22.* (logo, banner or icon, not shown)

### FIGURE 7 (page 22)
![FIGURE 7](../source-figures/lipkovich-2024-treatment-effect-heterogeneity/raw/fig-16-page-22.png)

*[adjacency-matched page 22]: FIGURE 7 Subgroups identified using the CAPITAL method in the schizophrenia trial. [via page-adjacency heuristic; verify]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.22.*

*Figure from Lipkovich et al. (2024), [original source](https://doi.org/10.1002/sim.10167). © its authors or publisher; not covered by this repository's licence.*

### FIGURE 7 (page 22)
![FIGURE 7](../source-figures/lipkovich-2024-treatment-effect-heterogeneity/raw/fig-17-page-22.png)

*FIGURE 7 Subgroups identified using the CAPITAL method in the schizophrenia trial. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.22.*

*Figure from Lipkovich et al. (2024), [original source](https://doi.org/10.1002/sim.10167). © its authors or publisher; not covered by this repository's licence.*

### Unlabeled figure 17 (page 23)
*[no caption extracted]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.23.* (logo, banner or icon, not shown)

### Unlabeled figure 18 (page 25)
*[no caption extracted]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.25.* (logo, banner or icon, not shown)

### Unlabeled figure 19 (page 27)
*[no caption extracted]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.27.* (logo, banner or icon, not shown)

### FIGURE 8 (page 29)
*FIGURE 8 The plot of PAPE(p) (Population Average Prescriptive Effect) as a function of budget constraint p (maximum proportion treated) for the clinical trial example obtained by Causal Forest with 10-fold cross-validation. The vertical axis reflects the reduction in the PANSS total score from baseline at Day 42 (positive values indicating clinical improvement). The red curve represents the value of the ITR under a given budget p, and the black line represents the value of a random regimen assigning the proportion of p patients to the experimental treatment. The dashed vertical line corresponds to the proportion treated under the optimal rule I(Δ( X ̂ ( X) > 0) with no budget constraint. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.29.* (logo, banner or icon, not shown)

### Unlabeled figure 21 (page 29)
![Unlabeled figure 21](../source-figures/lipkovich-2024-treatment-effect-heterogeneity/raw/fig-22-page-29.png)

*[no caption extracted]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.29.*

*Figure from Lipkovich et al. (2024), [original source](https://doi.org/10.1002/sim.10167). © its authors or publisher; not covered by this repository's licence.*

### FIGURE 9 (page 32)
*FIGURE 9 Application of the bias correction method of Guo and He 186 to selecting the best subgroup from 20 candidate subgroups in the clinical trial example. The filled circle and triangle indicate the naïve point estimates of treatment difference and the lower 95% confidence limit, respectively for the best identified subgroup (gender = 'female'). The open circles and triangles indicate the bias-corrected estimates for tuning parameter (r) varying from 0.05 to 0.5. The value of 0.5 corresponds to the bootstrap estimate without modification. The cross-validation suggested selecting r = 0 . 05. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.32.* (logo, banner or icon, not shown)

### Unlabeled figure 23 (page 32)
![Unlabeled figure 23](../source-figures/lipkovich-2024-treatment-effect-heterogeneity/raw/fig-24-page-32.png)

*[no caption extracted]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.32.*

*Figure from Lipkovich et al. (2024), [original source](https://doi.org/10.1002/sim.10167). © its authors or publisher; not covered by this repository's licence.*

### Unlabeled figure 24 (page 33)
*[no caption extracted]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.33.* (logo, banner or icon, not shown)

### Unlabeled figure 25 (page 33)
![Unlabeled figure 25](../source-figures/lipkovich-2024-treatment-effect-heterogeneity/raw/fig-26-page-33.png)

*[no caption extracted]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.33.*

*Figure from Lipkovich et al. (2024), [original source](https://doi.org/10.1002/sim.10167). © its authors or publisher; not covered by this repository's licence.*

### Unlabeled figure 26 (page 34)
![Unlabeled figure 26](../source-figures/lipkovich-2024-treatment-effect-heterogeneity/raw/fig-27-page-34.png)

*[no caption extracted]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.34.*

*Figure from Lipkovich et al. (2024), [original source](https://doi.org/10.1002/sim.10167). © its authors or publisher; not covered by this repository's licence.*

### Table 3 (page 35)
*[adjacency-matched page 35]: Table 3 summarizes results that are visualized in Figures 13–15 . [via page-adjacency heuristic; verify]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.35.* (logo, banner or icon, not shown)

### Unlabeled figure 28 (page 36)
*[no caption extracted]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.36.* (logo, banner or icon, not shown)

### Unlabeled figure 29 (page 36)
![Unlabeled figure 29](../source-figures/lipkovich-2024-treatment-effect-heterogeneity/raw/fig-30-page-36.png)

*[no caption extracted]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.36.*

*Figure from Lipkovich et al. (2024), [original source](https://doi.org/10.1002/sim.10167). © its authors or publisher; not covered by this repository's licence.*

### TABLE 3 (page 37)
*[adjacency-matched page 37]: TABLE 3 Performance of simulation scenarios, 100 runs per scenario. [via page-adjacency heuristic; verify]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.37.* (logo, banner or icon, not shown)

### Unlabeled figure 31 (page 38)
*[no caption extracted]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.38.* (logo, banner or icon, not shown)

### Unlabeled figure 32 (page 38)
![Unlabeled figure 32](../source-figures/lipkovich-2024-treatment-effect-heterogeneity/raw/fig-33-page-38.png)

*[no caption extracted]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.38.*

*Figure from Lipkovich et al. (2024), [original source](https://doi.org/10.1002/sim.10167). © its authors or publisher; not covered by this repository's licence.*

### Unlabeled figure 33 (page 39)
*[no caption extracted]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.39.* (logo, banner or icon, not shown)

### Unlabeled figure 34 (page 39)
![Unlabeled figure 34](../source-figures/lipkovich-2024-treatment-effect-heterogeneity/raw/fig-35-page-39.png)

*[no caption extracted]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.39.*

*Figure from Lipkovich et al. (2024), [original source](https://doi.org/10.1002/sim.10167). © its authors or publisher; not covered by this repository's licence.*

### Unlabeled figure 35 (page 40)
*[no caption extracted]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.40.* (logo, banner or icon, not shown)

### Unlabeled figure 36 (page 40)
![Unlabeled figure 36](../source-figures/lipkovich-2024-treatment-effect-heterogeneity/raw/fig-37-page-40.png)

*[no caption extracted]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.40.*

*Figure from Lipkovich et al. (2024), [original source](https://doi.org/10.1002/sim.10167). © its authors or publisher; not covered by this repository's licence.*

### Unlabeled figure 37 (page 41)
*[no caption extracted]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.41.* (logo, banner or icon, not shown)

### Unlabeled figure 38 (page 43)
*[no caption extracted]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.43.* (logo, banner or icon, not shown)

### Unlabeled figure 39 (page 45)
*[no caption extracted]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.45.* (logo, banner or icon, not shown)

### Unlabeled figure 40 (page 47)
*[no caption extracted]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.47.* (logo, banner or icon, not shown)

### Unlabeled figure 41 (page 48)
*[no caption extracted]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.48.* (logo, banner or icon, not shown)

### Unlabeled figure 42 (page 49)
*[no caption extracted]. Source: Lipkovich, Svensson, Ratitch, and Dmitrienko (2024), Modern approaches for evaluating treatment effect heterogeneity from clinical trials and observational data, p.49.* (logo, banner or icon, not shown)

## Limitations

- The worked clinical example uses synthetic data modeled on a historical trial. The simulation comparisons are tied to the specified data-generating mechanisms, case mix, and overlap. They illustrate performance under those settings.
- Section 8 leaves several topics for other work, including longitudinal and time-to-event outcomes, continuous treatments, transfer between trial and observational populations, and sensitivity to unmeasured confounding or omitted effect modifiers.
- In Section 6.1, the sentence reporting $`p=0.927`$ calls the null "heterogeneity." The preceding null equation sets the group means equal, and the results sentence interprets the large $`p`$-value as giving no evidence of heterogeneity. The description above follows the equation and interpretation.
- Figure 8's line for the unconstrained rule uses the maximum treated proportion over cross-validation folds (0.58). Section 6.3 separately gives the overall cross-validated estimate (0.43). These two quantities use different summaries.

## Connections

- [src-kent-2020-path-statement](src-kent-2020-path-statement.md) and [src-kent-2020-path-explanation-elaboration](src-kent-2020-path-explanation-elaboration.md) cover related goals for effect heterogeneity and treatment decisions.
- [src-li-2024-sta640-ch04-1-subgroup-analysis](src-li-2024-sta640-ch04-1-subgroup-analysis.md) and [src-li-2024-sta640-ch04-2-machine-learning](src-li-2024-sta640-ch04-2-machine-learning.md) provide related teaching material on subgroup effects and CATE.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) and [positivity](../assumptions/positivity.md) give the identification conditions for the observational setting.

## Common confusions

- **ITE and CATE.** A CATE averages contrasts at a covariate profile. A person's own contrast refers to their two potential outcomes. Section 2 distinguishes estimating a general CATE function from imputing a missing outcome for a specified subject.
- **Prognostic and predictive variables.** The paper uses predictive to mean a predictor of the treatment contrast. A predictor of outcome under standard care serves a different role.
- **Exploration and inference.** A subgroup selected for a high estimated benefit can have an optimistic estimate when fit and evaluated on the same observations. The case study illustrates how permutation adjustment and cross-validation change interpretation.

## Quotes

> Uncertainty of the entire subgroup search strategy needs to be accounted for. (p. 4392)

## Open Questions

- How sensitive are comparisons between the discussed methods to overlap, the chosen base learners, and the metric used to evaluate subgroup discovery?
- How should the treatment policy balance a treatment budget with the added requirement that the rule be interpretable?

## Personal Notes


<!--
Q1 Source-grounding: yes. The source PDF, Data S1 README and R header support the stated methods and examples.
Q2 Out-of-source: yes. The connections point to related pages and supply no new paper results.
Q3 Term-drift: yes. ITE, CATE, confounders and effect modifiers are distinguished.
Q4 Common confusions: yes. The page covers contrast definition and the boundary between exploratory output and inference.
Q5 Quantitative fidelity: yes. Case-study and simulation values were read from the cited text or Tables 2 and 3 on rendered pages.
Q6 Negation and qualification: yes. Scope, data origin, overlap, power of inference, and benchmark definitions are preserved.
Q7 Causal and associational language: yes. Causal contrasts retain their identification conditions and the worked findings are synthetic.
Q8 Cross-page conflict: yes. Pass on the conflict check. No conflict found in the related indexed concepts and linked sources.
-->
