---
title: "Moving Beyond the Hazard Ratio in Quantifying the Between-Group Difference in Survival Analysis"
type: source
tags: [survival-analysis, hazard-ratio, proportional-hazards, RMST, oncology]
created: 2026-11-24
last_updated: 2026-12-27
status: draft
sources: [uno2014movinghazardratio]
citation_key: uno2014movinghazardratio
doi: 10.1200/JCO.2014.55.2208
pmid: "24982461"
study_design: methods-paper
drafted_by: codex(unreported)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1200/JCO.2014.55.2208](https://doi.org/10.1200/JCO.2014.55.2208) · [PubMed 24982461](https://pubmed.ncbi.nlm.nih.gov/24982461/)

# Moving Beyond the Hazard Ratio in Quantifying the Between-Group Difference in Survival Analysis

## TL;DR

A Cox hazard ratio can be hard to interpret when the hazard ratio changes over time, and its summary value can depend on the study's follow-up. Uno et al. illustrate alternatives with three oncology trials. They recommend prespecifying a clinically meaningful survival contrast when the shape of the treatment difference is uncertain at design. Restricted mean survival time (RMST) summarizes average survival accrued through a chosen horizon. Fixed-time survival and survival percentiles address different questions (pp. 2380–2384).

## Background

A Kaplan–Meier curve describes survival probability by time. The hazard describes the instantaneous event rate among people still at risk. Even under proportional hazards (PH), a relative hazard needs absolute context to describe the magnitude of patient benefit. With time-varying hazards, the coefficient from a constant-HR Cox model can depend on the study-specific follow-up and need not represent a simple average of the time-specific HRs. With few events, a wide HR interval can coexist with a precise contrast on a clinically chosen absolute scale (pp. 2380–2381, 2384).

This Statistics in Oncology methods article uses overall survival from three trials to illustrate the choice of summary. Its second and third examples reconstruct individual survival times from published Kaplan–Meier information using the algorithm of Guyot et al. (reference 16). In the lung cancer example, the authors used DigitizeIt to extract the curves and combined them with the numbers at risk (p. 2382).

## Methods

| Contrast | Clinical question | Kaplan–Meier estimate |
|---|---|---|
| Difference or ratio of survival probabilities at time t | How much does the probability of being alive at a specified time differ? | Evaluate both curves at t and compare their heights. |
| Difference or ratio of a specified event-time percentile | How much earlier or later is a given fraction of the population expected to experience the event? | Find the time at which each estimated cumulative event probability reaches the specified fraction. A lower percentile may be estimable when follow-up is insufficient for the median. |
| Difference or ratio of RMST through time τ | How much survival time is accrued on average through τ? | Integrate each Kaplan–Meier curve from 0 through τ. |
| Difference or ratio of restricted mean time lost (RMTL) through τ | How much time within the window is lost to the event on average? | Integrate the area above each curve from 0 through τ. Each arm's RMTL equals τ minus its RMST. |

The population RMST through τ is the mean of the event time truncated at τ. For a contrast between arms, the authors compare both arms through the same clinically relevant, feasible horizon. They advise prespecifying the horizon or a rule for choosing it. Analytical or resampling methods can be used to construct CIs for the chosen contrast (pp. 2383–2384). The paper identifies the R package `surv2sampleComp` as its implementation resource (p. 2381).

## Identification

The paper defines contrasts of the two arm-specific survival distributions. Its term *model-free* refers to defining those contrasts without specifying a parametric survival shape or a constant HR. The unadjusted Kaplan–Meier estimates still require independent censoring within arm and adequate follow-up support for the time point, percentile, or integration horizon.

For causal interpretation of the assignment contrast in these randomized settings, randomization supplies baseline exchangeability for assignment. Identification still depends on consistency, positivity, and an adequate treatment of censoring. The article illustrates the choice of summary measure. The reconstruction of two trials approximates their published curves and adds a data limitation to those examples. See [What If, Chapter 17](src-hernan-2020-what-if-ch17-causal-survival-analysis.md) for the causal survival framework.

## Results

- **Multiple myeloma, ECOG E4A03.** Of 445 participants, 222 were assigned low-dose and 223 high-dose dexamethasone. The estimated low- versus high-dose HR crossed 1 over follow-up (Figure 1B). The constant-HR estimate was 0.87 (95% CI 0.60 to 1.27, P = .47). PH lack-of-fit tests based on Schoenfeld and cumulative martingale residuals yielded P = .002 and P = .001, respectively. The survival ratio was 1.13 (95% CI 1.03 to 1.23) at 24 months and 0.95 (95% CI 0.82 to 1.10) at 40 months. Arm-specific 40-month RMST estimates were 35.4 and 33.3 months, respectively (pp. 2381–2383).
- **Advanced non–small-cell lung cancer, Zukin et al.** The original trial enrolled 205 eligible participants. Its reported HR for carboplatin plus pemetrexed (CP) versus single-agent pemetrexed (P) was 0.62 (95% CI 0.46 to 0.83, P = .001). The reconstructed-data HR was 0.63 (95% CI 0.47 to 0.84). The estimated HR varied over time, with early values favoring CP, and the Schoenfeld-residual test gave P = .43. Through 35 months, the reconstructed RMST was 11.8 months for CP and 7.9 months for P, a difference of 3.9 months (95% CI 1.5 to 6.3, P = .001) (pp. 2382, 2384).
- **Stage II–III colon cancer, Allegra et al.** The trial included 2,678 participants and had median follow-up of 4.9 years. The published HR for modified FOLFOX6 (mFF6) plus bevacizumab versus mFF6 alone was 0.95 (95% CI 0.79 to 1.13, P = .56). The reconstructed arm-specific 60-month RMSTs were 55.2 and 54.9 months, respectively. The authors use the RMST interval to illustrate the precision of a contrast in months when events are sparse (pp. 2382–2384).

**Table 1 (p. 2384).** Estimates and 95% CIs are transcribed below. Contrast directions are low versus high dose, CP versus P, and mFF6 plus bevacizumab versus mFF6. The NSCLC and colon cancer entries in the HR row are the original trial estimates shown by Uno et al. The other contrasts for those two studies use the reconstructed data.

| Contrast | Myeloma estimate (95% CI) | NSCLC estimate (95% CI) | Colon cancer estimate (95% CI) |
|---|---|---|---|
| Hazard ratio (PH model) | 0.87 (0.60 to 1.27) | 0.62 (0.46 to 0.83) | 0.95 (0.79 to 1.13) |
| Fixed-time survival horizon | Month 40 | Month 24 | Month 60 |
| Survival difference | −0.04 (−0.15 to 0.06) | 0.11 (0.02 to 0.21) | 0.02 (−0.02 to 0.05) |
| Survival ratio | 0.95 (0.82 to 1.10) | 2.74 (1.09 to 6.93) | 1.02 (0.98 to 1.06) |
| Event-time percentile | 10th | 50th | 10th |
| Percentile difference (months) | 10.9 (2.6 to 19.1) | 3.7 (1.3 to 6.0) | 1.5 (−3.9 to 7.0) |
| Percentile ratio | 2.15 (1.17 to 3.96) | 1.66 (1.21 to 2.27) | 1.04 (0.90 to 1.21) |
| RMST horizon | Month 40 | Month 35 | Month 60 |
| RMST difference (months) | 2.2 (0.1 to 4.2) | 3.9 (1.5 to 6.3) | 0.3 (−0.7 to 1.3) |
| RMST ratio | 1.06 (1.00 to 1.13) | 1.49 (1.17 to 1.91) | 1.00 (0.99 to 1.02) |
| RMTL ratio | 0.68 (0.47 to 0.98) | 0.86 (0.77 to 0.94) | 0.95 (0.78 to 1.16) |

**Source discrepancy.** For the colon cancer RMST difference of 0.3 months, the text gives 95% CI −0.7 to 1.2 and P = .61. Table 1 gives 95% CI −0.7 to 1.3. Both appear on p. 2384.

## Figures

- **Figure 1 (p. 2381).** ECOG E4A03 Kaplan–Meier curves, the time-specific HR with a 95% pointwise confidence band, and the areas for low-dose RMST and RMTL through 40 months.
- **Figure 2 (p. 2382).** Reconstructed NSCLC survival curves and the time-specific HR for CP versus P with a 95% pointwise confidence band.
- **Figure 3 (p. 2383).** Reconstructed colon cancer survival curves and the time-specific HR for mFF6 plus bevacizumab versus mFF6 with a 95% pointwise confidence band.

### Figure 1 (p. 2381)
![Figure 1](../source-figures/uno-2014-moving-beyond-hazard-ratio/curated/fig-01-page-2.png)

*Figure 1. Estimated survival curves, hazard ratio, and restricted mean survival times with data from the Eastern Cooperative Oncology Group E4A03 study.*

*Figure from Uno et al. (2014), [original source](https://doi.org/10.1200/JCO.2014.55.2208). © its authors or publisher; not covered by this repository's licence.*

### Figure 2 (p. 2382)
![Figure 2](../source-figures/uno-2014-moving-beyond-hazard-ratio/curated/fig-02-page-3.png)

*Figure 2. Estimated survival curves and the hazard ratio with reconstructed data for comparing single-agent pemetrexed (P) with carboplatin plus pemetrexed (CP) in patients with advanced non-small-cell lung cancer.*

*Figure from Uno et al. (2014), [original source](https://doi.org/10.1200/JCO.2014.55.2208). © its authors or publisher; not covered by this repository's licence.*

### Figure 3 (p. 2383)
![Figure 3](../source-figures/uno-2014-moving-beyond-hazard-ratio/curated/fig-03-page-4.png)

*Figure 3. Estimated survival curves and the hazard ratio with reconstructed data for comparing modified FOLFOX6 (mFF6) plus bevacizumab (Bev) with mFF6 in patients with stage II to III colon cancer.*

*Figure from Uno et al. (2014), [original source](https://doi.org/10.1200/JCO.2014.55.2208). © its authors or publisher; not covered by this repository's licence.*

## Limitations

- A single contrast compresses the time course. A fixed-time effect can change direction with the time point. An RMST contrast depends on τ and can conceal early and late differences that offset each other. Read the curve alongside the summary (pp. 2381, 2383–2384).
- PH diagnostics have limited power with few events and can detect minor departures with many events. A large diagnostic P value alone provides insufficient evidence of meaningful proportionality (p. 2382).
- The second and third examples use reconstructed rather than original individual records. Their reported examples are illustrations. A narrow CI in the colon cancer example describes precision for the chosen RMST contrast, and a formal equivalence conclusion would also require a clinical margin (pp. 2382–2384).

## Connections

- [Stensrud and Hernán on PH methods](src-stensrud-2025-why-proportional-hazards.md) — related discussion of why PH is usually implausible and why absolute risks or survival probabilities matter for decisions.
- [What If, Chapter 17](src-hernan-2020-what-if-ch17-causal-survival-analysis.md) — causal interpretation of survival curves and handling of censoring.
- [Bühler et al. on multistate utility estimands](src-buhler-2025-multistate-utility-estimands.md) — related use of integrated state occupancy to summarize follow-up.

## Common confusions

- **Time-specific HR and Cox summary HR.** The time-specific ratio compares instantaneous rates among those still at risk. A constant-HR model fitted under non-PH returns a single follow-up-dependent summary (pp. 2380–2382).
- **RMST and fixed-time survival.** RMST uses the area under the survival curve and is measured in units of time. Fixed-time survival is the height of the curve at a specified time and is a probability (p. 2383).
- **Log-rank test and clinical effect size.** The log-rank test assesses equality of survival distributions and can have limited power against some non-PH patterns. The estimate and CI for a prespecified contrast describe magnitude and precision (p. 2384).

## Quotes

> “the choice of such a primary parameter should match the aim of the study” (p. 2384, Discussion).

## Open Questions

- For a trial that expects delayed benefit or early harm, what clinically justified horizon and complementary curve summary should the protocol prespecify?
- How sensitive are the examples based on reconstructed data to digitization error or different follow-up support at the tail?

## Personal Notes


<!--
Q1 yes: all required base headings for this step, with Figures deferred to Step 11.
Q2 yes: prespecification and adequacy conditions are stated.
Q3 yes: the estimand, Kaplan–Meier estimator and observed estimates are distinguished.
Q4 yes: risk-set HR, fixed-time survival and restricted mean time are distinguished.
Q5 yes: the Table 1 cells and example directions match the PDF; both printed colon cancer CI upper limits are retained.
Q6 yes: conditions on PH, censoring, clinical margins and reconstruction are preserved.
Q7 yes: survival distribution summaries are separated from conditions for causal interpretation.
Q8 yes: no cross-page conflict found on the linked topics.
-->
