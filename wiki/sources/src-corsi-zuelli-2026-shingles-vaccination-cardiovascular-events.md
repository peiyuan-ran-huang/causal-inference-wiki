---
title: "Recombinant shingles vaccination and the risk of cardiovascular events"
type: source
tags: [IV, ITT, natural-experiment, propensity-score-matching, vaccination, cardiovascular-outcomes, competing-risks]
created: 2026-11-22
last_updated: 2026-12-27
status: draft
sources: [corsi-zuelli2026recombinantshinglesvaccination]
citation_key: corsi-zuelli2026recombinantshinglesvaccination
doi: "10.1038/s41591-026-04606-0"
pmid: "42649256"
study_design: observational
estimand: ITT
drafted_by: codex(unreported)
source_sha256: "be12487846b82f1745370e219522de62a056b132c39f764d88eb1be7835208d2"
supplement_sha256: "21886f2e256821341c6ca93b4bec29085a73b96f2e1bcbdecab0b299a1e3ebf9"
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1038/s41591-026-04606-0](https://doi.org/10.1038/s41591-026-04606-0) · [PubMed 42649256](https://pubmed.ncbi.nlm.nih.gov/42649256/)

# Recombinant shingles vaccination and the risk of cardiovascular events

Corsi-Zuelli F, Li F, Upthegrove R, Todd JA, Raman B, Harrison PJ, and Taquet M. *Nature Medicine*. 2026;32(10):3612–3616. [Journal article](https://doi.org/10.1038/s41591-026-04606-0) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/42649256/) · [Supplementary Information](https://pmc.ncbi.nlm.nih.gov/articles/PMC13668725/).

## TL;DR

The shift from live attenuated to recombinant shingles vaccination in the United States created two cohorts in which different formulations predominated. Among 36,460 matched first-dose recipients aged 60 or older in each period, the 2018 cohort had a lower seven-year restricted mean time lost (RMTL) for the cardiovascular composite than the 2017 cohort (ratio 0.91, 95% CI 0.88–0.95, P = 3.2 × 10⁻⁷). This is the contrast between vaccination periods in the matched population. The authors frame it as an intention-to-treat (ITT) comparison and discuss what would be required for a causal interpretation.

## Background

The authors point out that comparisons between vaccinated and unvaccinated people are vulnerable to healthy-vaccinee bias. To reduce that source of bias, they compare people who all received a shingles vaccine, using the rapid change in formulation after October 2017. Earlier work used a similar transition to study dementia (ref. 6).

## Methods

- **Setting and eligibility** — TriNetX US Collaborative Network electronic health records. Cohorts comprised people who received their first shingles vaccine dose at age ≥60 during 1 April to 30 September 2018 or the same months in 2017. The authors excluded people with recorded hematological malignancy or immune deficiency on or before vaccination or selected immune-affecting treatments in the preceding year.
- **Exposure and follow-up** — Exposure was the calendar period of vaccination. Of the matched 2018 group, 93.5% received the recombinant vaccine. Of the matched 2017 group, 98.6% received the live vaccine. Follow-up for the primary endpoint ran from day 1 through year 7 after vaccination.
- **Outcome** — First recorded occurrence of ischemic heart disease, ischemic stroke or heart failure. The authors also analyzed the components separately and considered other cardiovascular outcomes, the composite or death, shingles as a positive control, and acute painful conditions as a negative-control composite.
- **Matching and outcome analysis** — The authors matched 1:1 on logistic-regression propensity scores (calliper 0.1) using 83 measured covariates. Supplementary Table 1 reports cohort sizes and balance before and after matching. They estimated cumulative incidence with Kaplan–Meier curves, integrated time lost up to seven years, and took the 2018-to-2017 RMTL ratio. They also compared cumulative incidence curves and estimated piecewise hazard ratios for the two 3.5-year intervals of follow-up. Unknown sex, race and ethnicity were handled as separate categories for matching.
- **Competing risks and sensitivity analyses** — The authors integrated Aalen–Johansen cumulative incidence curves to estimate the competing-risk RMTL ratio and fitted Fine–Gray models for the composite. Other checks included sex-specific rematching, a pre-pandemic horizon, matching with narrower covariate windows, aligning follow-up, and examining pre-vaccination clinical and preventive-care trajectories and preventive care during follow-up. A comparison of the same two calendar windows among TDaP recipients probed secular trends. The article links [analysis code and aggregate outputs](https://osf.io/f25w6).

## Identification

The Methods describe vaccination timing as an instrument for vaccine formulation. They interpret the matched contrast as an average effect in the overlap population under an ITT approach. The reported primary analysis compares outcomes by period after matching. It preserves the calendar-period assignment and leaves the contrast on the RMTL ratio scale.

1. **Relevance** — Vaccine formulation changed sharply across the two windows, with some vaccine-type overlap. The authors describe the implications of imperfect compliance using ITT reasoning.
2. **Conditional exchangeability** — All measured covariates had standardized mean differences ≤0.1 after matching, as described in Methods and Supplementary Table 1. Similar pre-vaccination cardiovascular and preventive-care indicators support comparability on the measured dimensions. Unmeasured socioeconomic and lifestyle characteristics, and changes in who presents for vaccination, could still differ by period.
3. **Exclusion restriction** — A vaccine-type interpretation requires that the time period influence the endpoint only through formulation. The unchanged TDaP comparison, acute-condition negative control, preventive-care comparisons and pre-pandemic restriction probe particular alternative pathways. Updated vaccination recommendations or a time-varying factor specific to shingles recipients could still affect the comparison.
4. **Monotonicity** — The authors argue that consistent preferences for the live vaccine are more plausible than preferences that reverse direction with the policy change. Individual counterfactual uptake remains unobserved.
5. **Stable unit treatment value** — The authors argue for negligible interference on these cardiovascular outcomes and well-defined formulations during the study windows.

## Results

Selected entries from Table 1 (journal p. 3614). The table's N is **per matched cohort**. All P values are two-sided. Sex-specific cohorts were matched separately, and the pooled analysis includes people with unknown sex.

| Outcome or analysis | N per cohort | RMTL ratio (95% CI) | P |
| --- | ---: | --- | ---: |
| Cardiovascular composite | 36,460 | 0.91 (0.88–0.95) | 3.2 × 10⁻⁷ |
| Composite, females | 20,056 | 0.90 (0.86–0.95) | 0.00012 |
| Composite, males | 16,300 | 0.92 (0.88–0.97) | 3.2 × 10⁻⁴ |
| Ischemic heart disease | 36,460 | 0.90 (0.87–0.94) | 6.0 × 10⁻⁷ |
| Heart failure | 36,460 | 0.88 (0.83–0.93) | 7.4 × 10⁻⁶ |
| Ischemic stroke, pooled | 36,460 | 0.95 (0.87–1.03) | 0.18 |
| Ischemic stroke, males | 16,300 | 0.88 (0.78–0.98) | 0.02 |
| Atrial fibrillation | 36,460 | 0.93 (0.88–0.98) | 0.0072 |
| Composite or death | 36,460 | 0.92 (0.89–0.95) | 9.5 × 10⁻⁷ |
| Shingles positive control | 36,460 | 0.73 (0.65–0.82) | 5.2 × 10⁻⁸ |
| Acute-condition negative control | 36,460 | 1.07 (0.97–1.17) | 0.16 |
| Composite, aligned follow-up | 36,460 | 0.92 (0.89–0.96) | 1.9 × 10⁻⁵ |
| Composite, pre-pandemic follow-up | 36,460 | 0.89 (0.82–0.97) | 0.0068 |
| Composite, secular trend among TDaP vaccine recipients | 360,753 | 1.01 (0.99–1.03) | 0.48 |
| Composite, Aalen–Johansen integration | 36,460 | 0.90 (0.87–0.93) | 8.4 × 10⁻⁹ |
| Non-cardiovascular death, Aalen–Johansen integration | 36,460 | 1.00 (0.91–1.14) | 0.86 |

- **Timing and subgroup evidence** — Fig. 1c shows that separation for ischemic heart disease and heart failure accumulated mainly during the first 3.5 years. The composite permutation test for moderation by sex yielded P = 0.53; the corresponding test for ischemic stroke yielded P = 0.58 (Supplementary Table 2). Table 1 and Extended Data Fig. 1b give the same male composite ratio and confidence interval but different P values (3.2 × 10⁻⁴ and 7.0 × 10⁻⁴, respectively).
- **Additional sensitivity results** — Alternative covariate ascertainment windows yielded composite ratios of 0.94 (Table 1). The authors report an E-value of 1.42 using the relative-risk formula as an approximation for an RMTL ratio. Supplementary Table 3 describes time-segmented Fine–Gray results, Table 4 the 518-day pre-pandemic analysis, and Table 5 the follow-up denominators, events and censorings before and after alignment.
- **Preventive-care diagnostics** — Supplementary Table 6 reports a pre-vaccination cardiovascular composite ratio of 0.99 (95% CI 0.92–1.06, P = 0.72) and similar preventive-care measures. The text and Supplementary Table 7 caption describe a comparison during follow-up. The first-column header of Table 7 instead says "Outcome in the year before vaccination", so the period label is internally inconsistent.
- **Other vaccine comparators** — The conventional matched comparisons with influenza and TDaP in 2018 yielded composite ratios of 0.75 (0.74–0.77, P = 6.1 × 10⁻¹⁹⁰, N = 94,923 per cohort) and 0.82 (0.80–0.85, P = 7.4 × 10⁻³⁴, N = 39,087 per cohort), respectively (Extended Data Fig. 5 and Supplementary Table 8). The authors consider these comparisons more susceptible to bias. The reported influenza comparison for ischemic heart disease contains an internally inconsistent entry, 0.78 (0.76–0.759).

## Figures

- Fig. 1 is on PDF p. 2 (journal p. 3613). Table 1 is on PDF p. 3 (journal p. 3614).
- Extended Data Figs. 1 and 2 are on PDF pp. 10 and 11. Extended Data Fig. 3 is on PDF p. 12, with its caption on p. 13. Extended Data Figs. 4 and 5 are on PDF pp. 14 and 15.
- Supplementary Tables 1–8 are in the companion Supplementary Information PDF.

### Figure 1 (p. 3613)
![Figure 1](../source-figures/corsi-zuelli-2026-shingles-vaccination-cardiovascular-events/curated/fig-01-page-2.png)

*Figure 1. Association between recombinant shingles vaccine and risk of cardiovascular outcomes within 7 years of vaccination.*

*Figure from Corsi-Zuelli et al. (2026), [original source](https://doi.org/10.1038/s41591-026-04606-0). Reproduced under CC BY 4.0.*

### Extended Data Figure 1 (PDF p. 10)
![Extended Data Figure 1](../source-figures/corsi-zuelli-2026-shingles-vaccination-cardiovascular-events/curated/ed-fig-01-page-10.png)

*Extended Data Figure 1. Association between the recombinant shingles vaccine and risk of cardiovascular events within 7 years of vaccination, stratified by sex.*

*Figure from Corsi-Zuelli et al. (2026), [original source](https://doi.org/10.1038/s41591-026-04606-0). Reproduced under CC BY 4.0.*

### Extended Data Figure 2 (PDF p. 11)
![Extended Data Figure 2](../source-figures/corsi-zuelli-2026-shingles-vaccination-cardiovascular-events/curated/ed-fig-02-page-11.png)

*Extended Data Figure 2. Association between the recombinant shingles vaccine and risks of the individual components of the cardiovascular endpoint within 7 years of vaccination.*

*Figure from Corsi-Zuelli et al. (2026), [original source](https://doi.org/10.1038/s41591-026-04606-0). Reproduced under CC BY 4.0.*

### Extended Data Figure 3 (PDF p. 12)
![Extended Data Figure 3](../source-figures/corsi-zuelli-2026-shingles-vaccination-cardiovascular-events/curated/ed-fig-03-page-12.png)

*Extended Data Figure 3. Association between the recombinant shingles vaccine and risks of secondary outcomes within 7 years of vaccination.*

*Figure from Corsi-Zuelli et al. (2026), [original source](https://doi.org/10.1038/s41591-026-04606-0). Reproduced under CC BY 4.0.*

### Extended Data Figure 4 (PDF p. 14)
![Extended Data Figure 4](../source-figures/corsi-zuelli-2026-shingles-vaccination-cardiovascular-events/curated/ed-fig-04-page-14.png)

*Extended Data Figure 4. Association between the recombinant shingles vaccine and risks of the positive and negative control outcomes within 7 years of vaccination.*

*Figure from Corsi-Zuelli et al. (2026), [original source](https://doi.org/10.1038/s41591-026-04606-0). Reproduced under CC BY 4.0.*

### Extended Data Figure 5 (PDF p. 15)
![Extended Data Figure 5](../source-figures/corsi-zuelli-2026-shingles-vaccination-cardiovascular-events/curated/ed-fig-05-page-15.png)

*Extended Data Figure 5. Kaplan–Meier curves comparing the recombinant shingles vaccine with the influenza and Tdap vaccines.*

*Figure from Corsi-Zuelli et al. (2026), [original source](https://doi.org/10.1038/s41591-026-04606-0). Reproduced under CC BY 4.0.*

## Limitations

- The vaccine transition followed revised recommendations and might have changed which people were vaccinated. Matching adjusts for measured differences. The checks address specific sources of bias and leave residual confounding possible.
- Recorded diagnoses miss undocumented events. The EHR has incomplete information on socioeconomic and lifestyle variables and on some out-of-hospital deaths. Supplementary Table 5 shows greater loss to follow-up in 2018 late in the primary analysis.
- The primary contrast is between periods among first-dose recipients who could be matched. The design leaves effects of additional doses and the contrast with no vaccination unresolved. The authors' interpretation relative to no vaccination depends on the cardiovascular effect of the live vaccine.
- The mechanism is unresolved. The authors discuss protection against shingles and possible immune or endothelial effects as hypotheses for separate study.

## Connections

- [src-taquet-2024-recombinant-shingles-vaccine-dementia](src-taquet-2024-recombinant-shingles-vaccine-dementia.md) — The prior study cited as ref. 6 uses the same formulation transition to study a different endpoint.
- [instrumental-variable-estimation](../methods/instrumental-variable-estimation.md) — Calendar period is the proposed instrument. The reported RMTL ratio uses the outcome contrast by instrument level.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) — The study uses covariate balance and pre-vaccination comparisons as evidence about the matched cohorts.
- [src-lipsitch-2010-negative-controls](src-lipsitch-2010-negative-controls.md) — The acute-condition outcome and the TDaP comparison probe healthcare contact and secular trends through different comparisons.
- [censoring-vs-competing-events](../comparisons/censoring-vs-competing-events.md) — The Kaplan–Meier and Aalen–Johansen analyses use different treatments of death before the cardiovascular endpoint.

## Common confusions

- **Reduced form and the vaccine-type effect** — The reported ratio contrasts the vaccination periods directly. An IV-scaled vaccine-type estimand would need a separately specified estimator, effect scale and target population. The 2017 and 2018 proportions establish relevance for formulation.
- **Overlap-population target and treatment assignment** — Matching describes whom the paper's ITT-type contrast represents. Calendar period describes how participants are grouped. The RMTL ratio describes the outcome scale.
- **RMTL ratio and diagnosis-free time** — RMTL integrates cumulative incidence over the follow-up window. The ratio 0.91 describes a relative difference in mean time lost to the endpoint. Quantifying a relative gain in diagnosis-free time would require a ratio of restricted mean event-free times.
- **Subgroup estimates and moderation** — The male and female subgroup results describe their respective matched comparisons. The permutation test assesses evidence that the ratios differ by sex.

## Quotes

> "it does not imply that associations are causal." (Discussion, p. 3615)

> "the estimand is best interpreted as the average treatment effect in the overlap population" (Methods, Outcomes, PDF p. 7)

## Open Questions

- How sensitive is the matched period contrast to changes in the vaccinated populations that were specific to shingles vaccination after the recommendations changed?
- Can the authors clarify the period label in Supplementary Table 7 and the influenza–ischemic-heart-disease confidence interval in Supplementary Table 8, and reconcile the male composite P values in Table 1 and Extended Data Fig. 1b?

## Personal Notes

<!--
Q1 Source-grounding: yes. Journal text, Methods, Table 1 and Supplementary Tables 1–8 support the source summary.
Q2 Out-of-source: yes. Methodological distinctions are tied to the reported period contrast and outcome scale. Mechanisms are presented as hypotheses.
Q3 Term-drift: yes. Calendar period, actual formulation, matched population and RMTL occupy distinct roles.
Q4 Common confusions: yes. Checked the reduced-form versus IV-scaled distinction against the vault dictionary.
Q5 Quantitative fidelity: yes. Verified Table 1, sex moderation and the supplement entries used here against the local source. The conflicting table header, anomalous confidence interval and male composite P-value discrepancy are flagged.
Q6 Negation and qualification: yes. Preserved residual confounding, approximate E-value interpretation, and source limitations.
Q7 Causal versus associational language: yes. The primary result is described as a matched period association. The authors' causal framework and target are attributed.
Q8 Absence of cross-page conflict: yes. The directly linked material is consistent with the cohort comparison, assumptions and endpoints described here.
-->
