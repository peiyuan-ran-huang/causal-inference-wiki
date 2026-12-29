---
title: "Changes in opioid prescribing during the COVID-19 pandemic in England: an interrupted time-series analysis in the OpenSAFELY-TPP cohort"
type: source
tags: [ITS, observational, opioid-prescribing]
created: 2026-11-23
last_updated: 2026-12-29
status: draft
sources: [schaffer2024changesopioidprescribing]
citation_key: schaffer2024changesopioidprescribing
study_design: observational
doi: "10.1016/S2468-2667(24)00100-2"
pmid: "38942555"
drafted_by: codex(unreported)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1016/S2468-2667(24)00100-2](https://doi.org/10.1016/S2468-2667%2824%2900100-2) · [PubMed 38942555](https://pubmed.ncbi.nlm.nih.gov/38942555/)

# Changes in opioid prescribing during the COVID-19 pandemic in England: an interrupted time-series analysis in the OpenSAFELY-TPP cohort

## TL;DR

Schaffer et al. used interrupted time series (ITS) to compare monthly opioid prescribing in English primary care across pre-pandemic, lockdown and recovery periods. In the full adult population, the lockdown onset was associated with a downward shift in new prescribing and a flattening of its prior decline. Any opioid prescribing changed little apart from short pulses, while parenteral prescribing rose sharply in care homes in April 2020. The data measure prescribing and support a temporal association with the pandemic period.

## Background

Pandemic-related disruption to primary care, elective procedures and non-pharmacological care could alter opioid prescribing. Person-level records let the authors distinguish any prescribing from new prescribing and examine whether changes differed by demographic subgroup or care-home residence (pp. e432–e434). This draft uses the corrected journal version and its peer-reviewed appendix.

## Methods

- **Population and period.** OpenSAFELY-TPP primary-care records in England linked to national mortality data, January 2018 to June 2022. Adults aged 18 years or older who were alive and registered with a TPP practice on the first of the month contributed to that month's denominator. Care-home residence was identified through coded events and address matching (pp. e433–e434).
- **Outcomes and denominators.** Monthly prevalent prescribing counted people with any included opioid prescription, new or repeat, per 1000 registered adults. New prescribing counted people with an opioid prescription and no opioid prescription in the previous year, per 1000 registered people without an opioid prescription in that look-back. The authors also modeled parenteral and high-dose long-acting prescribing. Opioids for opioid use disorder were excluded (pp. e434–e435 and Figs. 1–2).
- **Segmented model.** The first interruption was March 2020, when UK restrictions began. The second was April 2021, at the start of gradual reopening of non-essential services. Negative binomial log-linear regression modeled monthly counts with the log of the population at risk as offset and terms for baseline trend, level shifts and slope changes. Calendar-month indicators addressed seasonality and Newey–West standard errors addressed residual autocorrelation. March–May 2020 pulse terms were retained where they improved fit. High-dose long-acting prescribing in care homes used Poisson regression based on model fit and dispersion (pp. e434–e435).
- **Subgroups and sensitivity analysis.** The authors fit separate models by demographic variable. They retained subgroup-specific level changes and used common trends and slope changes within each model after slope-change interactions did not improve fit. They repeated the any- and new-prescribing analyses excluding people with a cancer diagnosis in the prior 5 years (p. e435 and appendix pp. 3–4).

## Identification

The lockdown contrast uses predicted prescribing if the pre-COVID-19 trend had continued. The recovery contrast uses predicted prescribing if the fitted lockdown trajectory had continued, so it uses a different reference trajectory. The pulse terms capture temporary departures in specific early months separately from a sustained segment change (pp. e434–e435 and Table 2).

These reference trajectories come from the model fitted to the series. The authors discuss simultaneous changes in service use, operative activity, primary-care contacts and treatment needs as possible explanations (pp. e438–e440). A change at either breakpoint cannot by itself isolate the contribution of a specific restriction or care pathway.

## Results

- **Late-study denominator.** Table 1 reports 20,476,680 registered adults and 1,445,122 people prescribed an opioid in April–June 2022, or 70.6 per 1000 registered adults (pp. e435–e436).
- **Any prescribing, full adult population.** The March 2020 temporary pulse was +7.0% (95% CI 3.3 to 10.9) and the May pulse was −4.7% (−7.7 to −1.6). The sustained lockdown level change was −0.6% (−3.4 to 2.5) and the recovery level change was −0.6% (−3.0 to 1.9) (Table 2, p. e437).
- **New prescribing, full adult population.** The pre-pandemic monthly slope was −0.6% (95% CI −0.7 to −0.5). The lockdown level shifted by −9.8% (−14.5 to −6.5), and the change in monthly slope was +0.6% (0.2 to 1.1). The recovery level shift relative to the lockdown trajectory was +4.1% (−0.9 to 9.4) (Table 2, p. e437).
- **Care homes.** In April 2020, the estimated parenteral prescribing pulse was +186.3% (95% CI 153.1 to 223.9) and the new prescribing pulse was +112.5% (92.2 to 134.9). These were the April pulse estimates for their respective outcomes (Table 2, p. e437). The temporal coincidence with higher mortality suggested end-of-life prescribing to the authors, but the records could not establish the indication (p. e440).
- **Subgroups.** The fitted lockdown level shift in new prescribing differed most visibly by age. Point estimates were negative in each age group below 80 years. The appendix also reports uncertainty for the older groups and for the 50–59-year group, whose interval spans zero. Recovery point estimates rose in ages 60–69 and 70–79 compared with their fitted lockdown trajectories (Fig. 3 and appendix pp. 9–10).
- **Cancer-exclusion sensitivity analysis.** The adjusted lockdown level shift in new prescribing was −10.2% (95% CI −13.3 to −7.1), close to the full-population estimate (appendix p. 4).

## Figures

- Journal Fig. 1 (p. e437, PDF p. 6) and Fig. 2 (p. e438, PDF p. 7) show observed and fitted monthly rates for any, high-dose long-acting, new, and parenteral prescribing in the full adult population and in care homes, respectively. The new-prescribing panels use the opioid-naive denominator.
- Journal Fig. 3 (p. e439, PDF p. 8) plots subgroup level shifts for any and new prescribing. Table 1 (pp. e435–e436, PDF pp. 4–5) gives late-study prescribing and population counts. Table 2 (p. e437, PDF p. 6) gives the main ITS estimates.
- Appendix Supplementary Figs. 1–5 (printed pp. 2, 3, 5, 6 and 11) show denominator trends, cancer-exclusion analyses, demographic trends for any and new prescribing, and externally sourced mortality trends, respectively. The appendix cover sheet adds one to the PDF page number. Supplementary Table 1 on printed p. 4 is the cancer-exclusion analysis. The second table titled Supplementary Table 1 (pp. 7–8) and Supplementary Table 2 (pp. 9–10) give demographic estimates.

### Figure 1 (p. e437)
![Figure 1](../source-figures/schaffer-2024-opioid-prescribing-its/curated/fig-01-page-6.png)

*Figure 1. Number of people prescribed opioids per 1000 population per month (Jan 1, 2018, to June 30, 2022) among all registered adult patients*

*Figure from Schaffer et al. (2024), [original source](https://doi.org/10.1016/S2468-2667%2824%2900100-2). Reproduced under CC BY 4.0.*

### Figure 2 (p. e438)
![Figure 2](../source-figures/schaffer-2024-opioid-prescribing-its/curated/fig-02-page-7.png)

*Figure 2. Number of people prescribed opioids per 1000 population per month (Jan 1, 2018 to June 30, 2022) among all registered adult patients living in care homes*

*Figure from Schaffer et al. (2024), [original source](https://doi.org/10.1016/S2468-2667%2824%2900100-2). Reproduced under CC BY 4.0.*

### Figure 3 (p. e439)
![Figure 3](../source-figures/schaffer-2024-opioid-prescribing-its/curated/fig-03-page-8.png)

*Figure 3. Level shift changes in number of people prescribed opioids during the lockdown and recovery periods by demographics*

*Figure from Schaffer et al. (2024), [original source](https://doi.org/10.1016/S2468-2667%2824%2900100-2). Reproduced under CC BY 4.0.*

### Supplementary Figure 1 (supplement, PDF p. 3)
![Supplementary Figure 1](../source-figures/schaffer-2024-opioid-prescribing-its/curated/suppl-fig-01-suppl-page-3.png)

*Supplementary Figure 1. Number of registered adult patients by month during the study period.*

*Figure from Schaffer et al. (2024), [original source](https://doi.org/10.1016/S2468-2667%2824%2900100-2). Reproduced under CC BY 4.0.*

### Supplementary Figure 2 (supplement, PDF p. 4)
![Supplementary Figure 2](../source-figures/schaffer-2024-opioid-prescribing-its/curated/suppl-fig-02-suppl-page-4.png)

*Supplementary Figure 2. Number of people prescribed opioids per month (Jan 1, 2018 to June 30, 2022) among all registered adult patients without a history of cancer.*

*Figure from Schaffer et al. (2024), [original source](https://doi.org/10.1016/S2468-2667%2824%2900100-2). Reproduced under CC BY 4.0.*

### Supplementary Figure 3 (supplement, PDF p. 6)
![Supplementary Figure 3](../source-figures/schaffer-2024-opioid-prescribing-its/curated/suppl-fig-03-suppl-page-6.png)

*Supplementary Figure 3. Number of people prescribed opioids per month (Jan 1, 2018 to Jun 30, 2022) among all registered adult patients, by: a. age category; b. sex; c. IMD decile; d. ethnicity; e. region.*

*Figure from Schaffer et al. (2024), [original source](https://doi.org/10.1016/S2468-2667%2824%2900100-2). Reproduced under CC BY 4.0.*

### Supplementary Figure 4 (supplement, PDF p. 7)
![Supplementary Figure 4](../source-figures/schaffer-2024-opioid-prescribing-its/curated/suppl-fig-04-suppl-page-7.png)

*Supplementary Figure 4. Number of people newly prescribed opioids per month (Jan 1, 2018 to Jun 30, 2022), among all registered adult patients, by: a. age category; b. sex; c. IMD decile; d. ethnicity; e. region.*

*Figure from Schaffer et al. (2024), [original source](https://doi.org/10.1016/S2468-2667%2824%2900100-2). Reproduced under CC BY 4.0.*

### Supplementary Figure 5 (supplement, PDF p. 12)
![Supplementary Figure 5](../source-figures/schaffer-2024-opioid-prescribing-its/curated/suppl-fig-05-suppl-page-12.png)

*Supplementary Figure 5. All-cause mortality by age group and care home status, from Schultze et al. Mortality among Care Home Residents in England during the first and second waves of the COVID-19 pandemic: an observational study of 4.3 million adults over the age of 65. Lancet Reg Health Eur. 2022 Mar; 14: 100295. doi: 10.1016/j.lanepe.2021.100295*

*Figure from Schaffer et al. (2024), [original source](https://doi.org/10.1016/S2468-2667%2824%2900100-2). Reproduced under CC BY 4.0.*

## Limitations

- The records capture primary-care prescriptions. They lack indication, prescribed dose and duration, and omit secondary-care prescribing. The authors also note potential care-home ascertainment error, limitations from coding and linkage, and regional differences in representation (p. e440).
- The appendix's Supplementary Figure 1 caption defines opioid-naive patients as having a prescription in the past year (appendix p. 2). The main Methods define them as having no opioid prescription in the prior year (pp. e434–e435). The Methods definition is used above. Other source locator discrepancies include two distinct tables numbered Supplementary Table 1 (appendix pp. 4 and 7–8), an April 2, 2021 recovery marker in the Supplementary Figure 3 caption (p. 5) versus April 1 in the main figure captions, and the youngest category described as 18–39 years in the Methods age list (p. e434) versus separate 18–29 and 30–39 groups in Table 1 and Figure 3.

## Connections

- [src-schaffer-2026-its-policy-evaluation](src-schaffer-2026-its-policy-evaluation.md) is the related ITS methods guide.

## Common confusions

- **Prevalent versus new prescribing.** The numerator and the denominator differ. New prescribing is defined by a one-year look-back, which permits a previous episode before that window.
- **Pulse, level shift and slope change.** An April peak is a temporary deviation in the fitted model. A level shift changes the baseline of a segment, and a slope change changes its month-to-month trend (Table 2).
- **Relative percent change versus an absolute rate change.** Table 2 expresses rate ratios as percent changes. The plots show monthly rates per 1000 people in the corresponding denominators.

## Quotes

> "This approach estimates changes accounting for pre-existing trends." — Statistical analysis, p. e434.

## Open Questions

- Which specific changes in service delivery or patient needs account for the shift in new prescribing?
- Did changes in prescribing among patients awaiting elective procedures diverge from the aggregate pattern?

## Personal Notes


<!--
Q1 Source-grounding: yes. Main PDF and linked appendix ground the design, estimates and interpretation.
Q2 Out-of-source: yes. The related wiki page is a navigation link. The interpretation is scoped to the fitted contrasts.
Q3 Term-drift: yes. Prevalence, new prescribing, pulse, level and slope are defined in their source-specific sense.
Q4 Common confusions: yes. Outcome denominators, coefficient types and relative versus absolute rates are distinguished.
Q5 Quantitative fidelity: yes. Main Table 2 and appendix p. 4 values checked in PDF renders; Table 1 and subgroup context checked against their source locations.
Q6 Negation and qualification: yes. Appendix caption and main Methods differ on the opioid-naive definition; the discrepancy is explicit.
Q7 Causal language: yes. Estimated temporal differences and the authors' suggested care-home mechanism retain their respective qualifications.
Q8 Cross-page conflict: yes. No substantive conflict found with the related ITS guide.
-->
