---
title: "Interrupted Time Series Analysis for Policy Evaluation"
type: source
tags: [interrupted-time-series, quasi-experimental, policy-evaluation, negative-controls]
created: 2026-11-23
last_updated: 2026-12-29
status: draft
sources: [schaffer2026interruptedtimeseries]
citation_key: schaffer2026interruptedtimeseries
doi: "10.1001/jamainternmed.2026.0827"
pmid: "42008247"
study_design: methods-paper
drafted_by: codex(unreported)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1001/jamainternmed.2026.0827](https://doi.org/10.1001/jamainternmed.2026.0827) · [PubMed 42008247](https://pubmed.ncbi.nlm.nih.gov/42008247/)

# Interrupted Time Series Analysis for Policy Evaluation

## TL;DR

Interrupted time series (ITS) estimates a policy-associated change by comparing a postintervention outcome series with the continuation of its preintervention trajectory. The difference can reflect a change in level, slope or both. Schaffer and colleagues use a citywide doxycycline postexposure prophylaxis (doxyPEP) guideline to illustrate the design and the difficulty of separating its effects from other changes around the intervention date.

## Background

Schaffer, Curtis and Speed, *JAMA Internal Medicine* 186(6), 764–765 (June 2026), published online 20 April 2026. This Guide to Statistics and Methods discusses the empirical analysis by Sankaran et al. [Guide](https://doi.org/10.1001/jamainternmed.2026.0827) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/42008247/)

In October 2022, the San Francisco Department of Public Health disseminated doxyPEP guidelines for men who have sex with men and transgender women with a history of STIs or multiple sex partners. The example asks how STI counts changed among men who have sex with men and transgender women after the guideline was introduced. The citywide policy setting offers no contemporaneous untreated group within that target population (p. 764).

## Methods

- **Series and interruption.** Measure the outcome at evenly spaced times before and after a specified intervention date. The example uses monthly STI case counts from July 2021 through November 2023, with November 2022 onward defined as postimplementation (pp. 764–765).
- **Impact model.** Prespecify how the series may depart from the preintervention trend, including a sudden level shift, a slope change, or both, and whether a delayed response is plausible. Sankaran et al. considered delayed effects because clinicians could take time to implement the guideline (p. 764).
- **Regression and diagnostics.** Select a model suited to the outcome and account for seasonality and autocorrelation. Schaffer et al. describe ARIMA as one way to model autocorrelation and report its use in the example. Check the impact model and residual dependence to limit misleading precision and inference (pp. 764–765).

## Identification

The projected preintervention trend supplies the no-policy counterfactual. A causal interpretation requires a credible projection over the postintervention period and assessment of contemporaneous events or changes in outcome measurement that could explain the departure. A clearly timed intervention and a short delay before an observable effect make the interruption easier to interpret (pp. 764–765).

The example uses chlamydia cases among cisgender women, who were outside the guideline's target population, as a negative control. The lack of a decline in that series supports specificity. Alternative explanations specific to the target population, including changes in testing or behavior, can still produce a break in the target series (p. 765).

## Results

The Guide reports these results from Sankaran et al. (p. 765). The percentage changes at month 13 compare the fitted postimplementation series with the projected preimplementation trajectory.

| Outcome | Reported change around the interruption | Month 13 change vs projected trajectory |
|---|---|---|
| Chlamydia | Small immediate increase, followed by −6.58% per month (95% CI, −7.99% to −5.16%) | −49.64% (95% CI, −59.05% to −38.06%) |
| Syphilis | Immediate reduction, followed by −2.68% per month (95% CI, −3.75% to −1.60%) | −51.39% (95% CI, −58.21% to −43.46%) |
| Gonorrhea | Previously decreasing, then stabilized | — |

The Guide describes chlamydia and syphilis case counts as roughly halved by November 2023. It also flags that doxyPEP alone could not account for the large immediate reduction in syphilis. The printed syphilis interval has a stray minus sign before the CI label. The table uses the usual 95% CI label and retains both printed bounds.

## Figures

### Figure (p. 764)
![Figure](../source-figures/schaffer-2026-its-policy-evaluation/curated/fig-page-1.png)

*Figure. Dot Plot of an Interrupted Time Series Analysis*

*Figure from Schaffer et al. (2026), [original source](https://doi.org/10.1001/jamainternmed.2026.0827). © its authors or publisher; not covered by this repository's licence.*

**Figure (p. 764, PDF p. 1).** The schematic shows dots for observations, solid segments for fitted values and a dashed extension for the projected no-intervention trajectory. It illustrates a downward level shift and a change from an increasing to a decreasing slope. The figure serves as a schematic for interpreting the design. The empirical estimates are described separately on p. 765.

## Limitations

- ITS is an ecological design here. The aggregate series reflects guideline implementation and uptake in the population and cannot resolve an individual's effect of taking doxyPEP or explain the pathogen-specific pattern without person-level data (pp. 764–765).
- Changes in testing or recording can affect the observed case series. Simultaneous changes in awareness or behavior can also change incidence. The single-series counterfactual cannot isolate drug use from all concurrent influences (p. 765).
- Short series and misspecified nonlinear trends, seasonal structure, autocorrelation or intervention response can make estimates and confidence intervals unreliable (pp. 764–765).

## Connections

- [intervention-effect](../concepts/intervention-effect.md) provides a frame for distinguishing a guideline-level intervention from taking doxyPEP.
- [src-nunez-2025-detection-bias-negative-control-outcomes](src-nunez-2025-detection-bias-negative-control-outcomes.md) discusses detection bias and negative controls, which help frame the sensitivity of diagnosed case counts to changes in testing.

## Common confusions

- **Level and slope.** A level change is a break in the fitted series at the interruption. A slope change alters how the fitted trajectory evolves afterward.
- **Observed counts and projected counts.** The month-13 contrast uses the modeled no-policy trajectory as its reference. It differs from subtracting an observed preintervention count from an observed postintervention count.
- **Policy implementation and individual efficacy.** The policy-associated series reflects rollout, uptake, and potentially concurrent changes. An individual treatment effect asks a different causal question.

## Quotes

*No direct quotations recorded.*

## Open Questions

- Which changes in testing volume or reporting by group would be large enough to explain the observed case-count patterns?
- How sensitive are the estimated level and slope changes to a prespecified range of implementation lags or to a comparison series exposed to the same citywide testing changes?

## Personal Notes


<!--
Q1 Source-grounding: yes. Both journal pages and the figure ground the account.
Q2 Out-of-source material: yes. Wiki connections and open questions are editorial.
Q3 Term drift: yes. Level, slope, counterfactual and negative control retain their roles in the Guide.
Q4 Common confusions: yes. These distinguish level from slope, observed from projected counts, and programme association from individual efficacy.
Q5 Quantitative fidelity: yes. Checked the rollout window, both monthly changes and the two month-13 percentages with their bounds. Disclosed normalization of the syphilis CI label.
Q6 Negation and qualifications: yes. Scoped the control, contemporaneous influences and absence of person-level data to this example.
Q7 Causal and associational wording: yes. The results are presented as policy-associated changes, with causal conditions stated separately.
Q8 Canonical conflict check: yes. The scoped intervention and detection-bias links align with the linked pages' concepts.
-->
