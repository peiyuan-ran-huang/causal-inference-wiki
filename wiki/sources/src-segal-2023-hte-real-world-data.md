---
title: Assessing heterogeneity of treatment effect in real-world data
type: source
tags: [HTE, RWD, CATE, observational, confounding, subgroup-analysis]
created: 2026-11-21
last_updated: 2026-11-21
status: draft
sources: [segal2023assessingheterogeneitytreatment]
citation_key: segal2023assessingheterogeneitytreatment
study_design: methods-paper
doi: 10.7326/M22-1510
pmid: "36940440"
drafted_by: codex(unreported)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.7326/M22-1510](https://doi.org/10.7326/M22-1510) · [PubMed 36940440](https://pubmed.ncbi.nlm.nih.gov/36940440/)

# Assessing heterogeneity of treatment effect in real-world data

## TL;DR

Segal et al. distinguish four goals for heterogeneity of treatment effect (HTE) analyses in observational real-world data: confirm prespecified subgroup heterogeneity, describe its magnitude, discover candidate subgroups, and predict conditional average effects from a person's measured characteristics. The goal determines the estimand, the analysis, and the strength of interpretation. The paper calls for a credible overall-effect analysis before studying HTE, even when the overall contrast is small or imprecise (author manuscript pp. 3–4).

## Background

Real-world data can include patients and practice settings underrepresented in trials. In this setting, confounding by indication can make an observed treatment-response pattern reflect who receives treatment. The authors build on trial guidance from PATH and ICEMAN and discuss potential sources of HTE at several levels: biology, environment, adherence, delivery and access, concomitant therapies, clinicians, and health systems. They frame clinical decisions in terms of net benefit because both benefits and harms can vary (pp. 2–4).

The working source is the corrected PMC author accepted manuscript, with locators to its printed pages. The title-page note records an authorship correction on 25 April 2023 ([published correction](https://doi.org/10.7326/L23-0162)). Nicholas C. Henderson appears in both the local and PMC bylines and in Better BibTeX. The glossary is embedded on pp. 11–12. The PMC supplementary listing contains the published correction PDF.

## Methods

| Objective | Analysis and interpretation in Segal et al. | Manuscript |
| --- | --- | --- |
| Confirm subgroup HTE | Specify the subgroup effect and the comparison to the overall effect. Prespecify subgroup definitions and the analysis plan, give a biological rationale and prior evidence, plan power, and control family-wise type I error. The confirmatory criteria the authors cite also include a significant overall effect. | pp. 4–5 |
| Describe the magnitude and nature of HTE | Report estimates and uncertainty in prespecified subgroups. A forest plot can start the description one covariate at a time. A hierarchical Bayesian analysis can partially pool subgroup estimates, with the degree of pooling depending on within-subgroup precision and between-subgroup variation. Prognostic risk or the propensity to receive treatment can also define strata for description. | pp. 5–7 |
| Discover candidate subgroups | Prespecify the search method, candidate variables, categorization, other analytical choices, and how multiplicity and selection bias will be addressed. Methods discussed include recursive partitioning, modified covariate regression, and Bayesian approaches. Treat discoveries as candidates for follow-up studies. | p. 8 |
| Predict individualized effects | Use a person's covariates to predict a conditional average treatment effect (CATE) under the model. The review discusses meta-learners using outcome predictions, methods that target CATE directly such as causal forests, and a Bayesian approach developed for trials that might extend to real-world data. It recommends TRIPOD reporting for the prediction models. | pp. 8–9 |

For a binary outcome, the authors distinguish a ratio from a difference and argue that absolute effects are often easier to interpret for clinical decisions. Baseline risk and the time horizon matter when translating a relative effect into an absolute one. They distinguish the scale used for statistical modeling from the scale used to communicate results (p. 4).

## Identification

- The authors start with eligibility and time zero, an exposure and comparator, subsequent outcomes, and a credible analysis of the overall effect. They call for attention to missing data, selection and measurement bias, and the adequacy of measured confounders (pp. 3–4).
- For prespecified subgroup comparisons, they recommend matching or inverse probability weighting based on a propensity score estimated within each subgroup and emphasize adequate subgroup size and balance within subgroups. This addresses measured covariate imbalance. The text's categorical wording about a population-wide propensity score is recorded in Limitations (p. 5).
- For Bayesian partial pooling, the suggested inputs are already-unconfounded subgroup effects and their variances. For time-varying modifiers affected by prior treatment, the authors caution that conventional regression or propensity score stratification that conditions on such modifiers can be biased. They discuss g-estimation, structural nested mean models, and history-adjusted marginal structural models as possible approaches (pp. 7–8).
- Under objective 4, the authors distinguish model-based contrasts conditional on measured characteristics from a person's two potential responses. CATE is used here for that objective. The review covers multiple objectives and comparisons, so a single article-wide estimand and paradigm were left unset.

## Results

**Examples drawn from cited studies and one hypothetical illustration.** The article organizes published examples by purpose. Manuscript p. 5 describes an Ontario cohort in which SGLT2 inhibitors were associated with a higher risk of genital infections relative to DPP4 inhibitors, with little difference by sex in the authors' account. Segal et al. qualify the example by questioning the analysis methods. The descriptive examples include carotid endarterectomy versus carotid artery stenting across frailty strata (p. 6) and the two tables below. The subgroup-discovery example is lower response to anti-PD1 therapies among patients with tumors expressing CD155 in two observational studies. The authors call for confirmation (p. 8). Figure 2 shows a decision-support tool for second-line therapy after metformin using a sample patient (pp. 9, 17).

**Table 1, CKD by D:A:D baseline risk stratum and tenofovir disoproxil fumarate (TDF) exposure.** Odds ratios and 95% CIs use the low-risk, no-TDF group as reference. Table body from Hsu et al., as reproduced on p. 18 (reference 38).

| TDF exposure | Baseline risk stratum | Unadjusted OR (95% CI) | Adjusted OR (95% CI) |
| --- | --- | --- | --- |
| No | Low | 1.00 (Ref) | 1.00 (Ref) |
| No | Medium | 4.69 (1.70–12.96) | 2.32 (0.72–7.52) |
| No | High | 37.56 (17.20–82.02) | 19.55 (7.35–52.00) |
| Yes | Low | 0.42 (0.16–1.11) | 0.55 (0.19–1.54) |
| Yes | Medium | 5.37 (2.40–12.01) | 3.96 (1.38–11.39) |
| Yes | High | 18.30 (8.42–39.78) | 12.84 (4.57–36.07) |

Segal et al. use the table to illustrate a marked outcome gradient across baseline risk strata and describe little heterogeneity by TDF exposure. Each cell is indexed to the common reference. The table does not give a separate within-stratum TDF contrast and CI for each risk stratum.

**Table 2, mortality by percentile of propensity for tissue plasminogen activator.** Selected rows from the registry example (total $`n=6{,}269`$), reproduced from Kurth et al. on p. 19 (reference 40). The OR is the empirical treatment–mortality OR within the propensity stratum. The table prints no CI for those ORs.

| Propensity percentile | Treated deaths / total (%) | Untreated deaths / total (%) | Empirical OR |
| --- | --- | --- | --- |
| 99 to 100 | 3 / 36 (8.3) | 7 / 26 (26.9) | 0.25 |
| 95 to <99 | 13 / 73 (17.8) | 27 / 178 (15.2) | 1.21 |
| 90 to <95 | 8 / 55 (14.6) | 19 / 258 (7.4) | 2.14 |
| 75 to <90 | 3 / 31 (9.7) | 82 / 910 (9.0) | 1.08 |
| 10 to <25 | 1 / 2 (50.0) | 36 / 940 (3.8) | 25.11 |
| Overall | 34 / 212 (16.0) | 327 / 6057 (5.4) | 3.35 |

Figure 1 uses a hypothetical lipid-lowering example. In the top panel's caption, the same 40% relative risk reduction yields absolute reductions of 20% and 10% at baseline risks of 50% and 25%, respectively (p. 16). See Limitations for the lower panel's conflicting label.

## Figures

Docling emitted three image segments. Page 1 is a cover logo, Figure 1 includes both plots, and the Figure 2 segment contains the input panel only. For Figure 2's predicted outcomes, see the full image on manuscript p. 17.

### Unlabeled figure 0 (page 1)
*HHS Public Access cover logo. Source: author manuscript, p. 1.* (logo, banner or icon, not shown)

### Figure 1 (page 16)
![Figure 1](../source-figures/segal-2023-hte-real-world-data/raw/fig-02-page-16.png)

*Hypothetical effects of lipid-lowering on myocardial infarction risk across two baseline risk levels. See Limitations for the lower panel label. Source: Jodi B. Segal, Ravi Varadhan, Rolf H.H. Groenwold, Nicholas C. Henderson, Xiaojuan Li, Kaori Nomura, Sigal Kaplan, Shirin Ardeshirrouhanifard, James Heyward, Fredrik Nyberg, and Mehmet Burcu (2023), p. 16.*

*Figure from Segal et al. (2023), [original source](https://doi.org/10.7326/M22-1510). © its authors or publisher; not covered by this repository's licence.*

### Figure 2 (page 17)
![Figure 2 input panel](../source-figures/segal-2023-hte-real-world-data/raw/fig-03-page-17.png)

*Input panel of the second-line diabetes therapy decision tool for the example patient. The manifest assigns this crop to Figure 2 by page adjacency. The assignment was checked against the full page. Source: Caroline E. El Sanadi, Kevin M. Pantalone, Xinge Ji, and Michael W. Kattan (2021), reproduced in Jodi B. Segal, Ravi Varadhan, Rolf H.H. Groenwold, Nicholas C. Henderson, Xiaojuan Li, Kaori Nomura, Sigal Kaplan, Shirin Ardeshirrouhanifard, James Heyward, Fredrik Nyberg, and Mehmet Burcu (2023), p. 17.*

*Figure from Segal et al. (2023), [original source](https://doi.org/10.7326/M22-1510). © its authors or publisher; not covered by this repository's licence.*

## Limitations

- Objective 1 repeats the confirmatory criteria of reference 13, including a significant overall effect. The general guidance on pp. 3–4 still calls for investigating HTE when the overall treatment contrast is small or statistically non-significant. The two statements have different scopes.
- The text on p. 5 says a propensity score estimated in the whole population cannot be used to estimate subgroup effects. This draft records that statement in the article's confirmatory context. It does not extend it into a general prohibition covering specifications that achieve subgroup balance. Table 2 uses percentiles of a population-wide propensity score for a different purpose, describing empirical treatment–mortality associations across those percentiles (p. 19).
- The Table 2 footnote describes an inverse OR gradient with treatment propensity. The printed ORs are not monotone across all adjacent strata. In the lowest three percentile bands the treated count is zero and the empirical OR cells are blank (p. 19). Sparse strata and differences in patient selection constrain interpretation.
- The lower plot in Figure 1 labels the constant absolute risk reduction as 40%, while its caption describes 15% (p. 16). The draft retains both as printed.
- The authors identify open problems in judging the credibility and actionability of exploratory findings, communicating effect scales, extending trial evidence to poorly represented groups, and quantifying how clinicians and health systems contribute to HTE (pp. 9–10).

## Connections

- [src-kent-2020-path-statement](src-kent-2020-path-statement.md) — the trial-focused risk-modeling and effect-modeling guidance the paper cites as reference 3.
- [src-hernan-2020-what-if-ch4-effect-modification](src-hernan-2020-what-if-ch4-effect-modification.md) and [src-hernan-2020-what-if-ch5-interaction](src-hernan-2020-what-if-ch5-interaction.md) — complementary treatments of the distinction made in the manuscript's glossary.
- [src-lipkovich-2024-treatment-effect-heterogeneity](src-lipkovich-2024-treatment-effect-heterogeneity.md) — complementary methods tutorial with separate discussions of trial and nonrandomized settings.

## Common confusions

- **Individual treatment effect and CATE.** The first contrasts the same person's two potential responses. CATE averages the contrast over people with the same modeled covariates. Segal et al. use *individualized* for the model-based conditional prediction (p. 8 and Appendix Table).
- **Prognostic risk and propensity to be treated.** One orders people by baseline outcome risk, the other by probability of receiving treatment. Tables 1 and 2 use these scores for different stratifications (pp. 7, 18–19).
- **Effect modification and interaction.** The glossary distinguishes variation of a treatment effect across a covariate from a causal interaction involving two manipulable variables. It describes a treatment-by-covariate product term as a way to assess effect modification on the modeled scale (p. 11).
- **Relative and absolute HTE.** A constant relative effect with differing baseline risks can yield different absolute benefits. A constant absolute effect can yield different relative effects (pp. 4, 16).

## Quotes

> "We strongly encourage investigators to specify the goal in a protocol or study plan."

Page 4, "What Are the Different Objectives of Conducting HTE Analyses?"

## Open Questions

- Which design and balance checks best support a prespecified subgroup contrast when the subgroup is poorly represented in trials and has limited overlap in real-world data?
- What external evidence would make a newly discovered subgroup actionable for a specific clinical decision?

## Personal Notes

<!--
## __ingest_review
Q1 source-grounding: yes
Q2 out-of-source: yes
Q3 term-drift: yes
Q4 common confusions: yes
Q5 quantitative fidelity: yes
Q6 negation and qualification fidelity: yes
Q7 causal and associational language: yes
Q8 cross-page conflict: yes (pass on the conflict check). No conflict requiring a Knowledge Conflict block was identified. The source-internal caveats are recorded in Limitations.
-->
