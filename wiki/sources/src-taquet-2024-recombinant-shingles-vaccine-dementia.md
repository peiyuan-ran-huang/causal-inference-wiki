---
title: "The recombinant shingles vaccine is associated with lower risk of dementia"
type: source
tags:
  - vaccine
  - dementia
  - natural-experiment
  - propensity-score
  - matching
  - negative-control-outcome
  - healthy-user-bias
  - survival-analysis
  - RMTL
  - EHR
  - observational
created: 2026-10-06
last_updated: 2026-11-17
status: cross-verified
audit_scope: facts-only
audited_on: 2026-11-17
audited_by: CI-wiki-audit-v0.25
cross_model_verified_by: codex(gpt-6.1-sol)
cross_model_verified_on: 2026-11-17
sources:
  - taquet2024recombinantshinglesvaccine
citation_key: taquet2024recombinantshinglesvaccine
study_design: observational
doi: 10.1038/s41591-024-03201-5
drafted_by: claude(claude-opus-5-5)
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-11-17 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1038/s41591-024-03201-5](https://doi.org/10.1038/s41591-024-03201-5)

# The recombinant shingles vaccine is associated with lower risk of dementia

Taquet M, Dercon Q, Todd JA, Harrison PJ. *Nat Med* 2024;30:2777–2781 (received 7 June 2024; accepted 17 July 2024; published online 25 July 2024). Brief Communication; open access, CC BY. This page uses the main article (printed pp. 2777–2781), the unpaginated Methods (PDF pp. 6–8) and Extended Data Figs. 1–5 (PDF pp. 9–13), and the Supplementary Information (Supplementary Notes 1–3, Supplementary Tables 1–14; cited by its printed page, "Suppl. p. N"). The Nature Portfolio Reporting Summary bound into the PDF (pp. 14–16) was not used.

## TL;DR

Using US electronic health records (EHRs) from the TriNetX network, the authors exploit what they call "a natural experiment opportunity" (p. 2777): in October 2017 US shingles vaccination switched almost entirely from the live to the recombinant vaccine. People aged 65 or older who received their first shingles vaccine dose between November 2017 and October 2020 (95% recombinant) were propensity-score matched 1:1 on 60 covariates to people vaccinated between October 2014 and September 2017 (98% live), n = 103,837 per cohort. Over 3 months to 6 years after vaccination the later cohort had a lower risk of a dementia diagnosis: restricted mean time lost (RMTL) ratio 0.83, 164 additional diagnosis-free days among those affected (Table 1; the text and Table 1 print different CIs, see Results). All-cause mortality and a composite negative control outcome did not differ; in the authors' words the effect "was robust across multiple secondary analyses, and was present in both men and women but was greater in women" (p. 2777), and both shingles vaccines were associated with lower dementia risk than the influenza and Tdap vaccines. The authors state: "This study is observational, and causality cannot be demonstrated" (p. 2780).

## Background

Recent studies have raised interest in the potential protective effect of shingles vaccination against dementia (refs 2–7), but "most have compared vaccinated with unvaccinated cohorts, a design prone to selection bias, including healthy-vaccinee bias, meaning that individuals who decide to get vaccinated are generally healthier than those who choose not to" (p. 2777; ref 8, Jackson et al. 2006). The one exception was a natural experiment comparing people just above and just below an eligibility-age cut-off (ref 3, Eyting et al., medRxiv 2023; located in Wales on p. 2780), which provided evidence that the live vaccine might protect against dementia; that effect was present only in women and concerned only the live vaccine, "which is now discontinued in the United States and is being withdrawn in many other countries, in favor of a recombinant vaccine" (p. 2777). Whether the recombinant vaccine protects against dementia "remains unknown" (p. 2777).

## Methods

**Data source (Methods, PDF p. 6; Supplementary Note 1).** TriNetX US Collaborative Network: 62 healthcare organizations (hospitals, primary care and specialist providers), data from >100 million patients; demographics, diagnoses and medications; de-identified under the HIPAA Privacy Rule §164.514(b)(1). TriNetX is a live platform continuously refreshed by the contributing organizations, so counts change over time. The study follows STROBE. Supplementary Note 1 describes TriNetX data quality checks and limitations of EHR data in general.

**Cohorts and exposures (Methods, PDF p. 6).** All patients who received their first shingles vaccine dose at age 65 or older between 1 November 2017 and 31 October 2020 (primary cohort) or between 1 October 2014 and 30 September 2017 (comparator cohort). People vaccinated in October 2017 were excluded, as that month "marked the transition from the live vaccine to the recombinant vaccine". Patients were excluded if, before or up to one month after vaccination, they had vascular dementia (F01), dementia in other diseases (F02), unspecified dementia (F03), Parkinson's disease (G20) or other degenerative diseases of the nervous system (G30–G32); excluding diagnoses made in the first month "limits the impact of reverse causation owing to pre-existing (but undiagnosed) illness". The exposure contrast is the vaccination period: 95% of the after-October-2017 cohort received the recombinant vaccine and 98% of the before cohort the live vaccine (p. 2779).

**Covariates (Methods, PDF p. 6; Supplementary Table 1).** 60 covariates: all available sociodemographic factors (age, sex as recorded in the EHR, ethnicity, race, marital status; age matched in 2-year bins up to 95); all broad ICD-10 comorbidity categories, with neoplasms and endocrine/metabolic disorders (deemed too heterogeneous) and cardiovascular and psychiatric disorders (given their strong link with dementia) broken into their most prevalent constituents; prior herpes simplex and herpes zoster infection; factors affecting health and healthcare use (Z00–Z99) where they differed between unmatched cohorts (SMD > 0.15) with prevalence of at least 1 in 30 in either cohort; and history of influenza vaccination, as a proxy for vaccine hesitancy. Missing sex, race and ethnicity were their own matched category; an event not recorded in the EHR was taken as absent (PDF p. 7).

**Outcomes (Methods, PDF p. 6; Supplementary Note 2).** Primary: first dementia diagnosis (F01, F02, F03, G30, G31.0, G31.83) from 3 months ("to exclude delayed diagnosis of pre-existing dementia") to 6 years after vaccination, as time to event. Secondary: all-cause mortality ("to assess whether vaccines were associated with overall differences in health"), the composite of dementia or death ("to assess for survivorship bias"), each dementia subcategory, herpes zoster infection (B02), and a composite negative control outcome. Supplementary Note 2 explains that dementia makes negative control outcomes hard to choose, because cognitive impairment might lower or raise the chance that benign conditions are recorded; the authors therefore looked for conditions "not typically associated with dementia and that almost invariably require medical attention" (Suppl. p. 3). From an NHS list of 20 painful conditions they removed chronic or recurrent conditions, sex- or scenario-specific ones, those mostly affecting younger people and those associated with dementia, and added cholecystitis, giving acute pancreatitis, appendicitis (K35), acute cholecystitis, adhesive capsulitis of the shoulder (M75.0) and trigeminal neuralgia (G50.0); the outcome is a first diagnosis of any of them (Suppl. p. 3).

**Statistical analysis (Methods, PDF pp. 6–7).** 1:1 propensity-score matching with a caliper of 0.1; SMD < 0.1 counted as well matched. The propensity score came from logistic regression (scikit-learn, Python 3.7) on all covariates; record order was randomized before matching, which was performed with numpy 1.21.5. Kaplan–Meier incidences. The proportional-hazards assumption was tested (cox.zph, survival 3.2.3) and "found to be violated in the primary analysis (P < 0.0001)", so the Cox model was not used and the RMTL (survRM2 1.0.4) was used instead; the RMTL ratio represents "how much more time, on average, an individual has lived without the outcome during the follow-up period". CIs were parametric unless stated. Additional diagnosis-free days among those affected were "calculated as the difference in RMTL divided by the cumulative incidence in the comparator cohort" (PDF p. 7). Time-varying HRs were estimated with natural cubic splines on the log-cumulative hazard (rstpm2 1.5.1; 1–3 degrees of freedom, chosen by AIC). Moderation by sex was tested by a 1,000-permutation test of the difference in RMTL ratios between randomly re-allocated groups of the women's and men's sizes. Two-sided P < 0.05; R 4.2.1.

**Secondary analyses (Methods, PDF p. 7; Supplementary Note 3).** Repeated (1) by sex; (2) restricted to those known to have received the predominant vaccine in each window; (3) with exposure windows limited to 6 months either side of October 2017; (4) within those cohorts, with follow-up limited to 18 months so that it "occurred entirely before the COVID-19 pandemic and is not subject to any effect that the pandemic might have had on diagnostic trends" (PDF p. 7); (5) excluding those who received both vaccines; (6) adjusting for socioeconomic deprivation (Z59). Coarsened exact matching (CEM) on four core covariates, age in 3-year bins from 65–67 to 74–76, sex, race (white vs non-white) and neurological comorbidity (any G00–G99) (Suppl. p. 4), with parametric and bootstrap (1,000 resamples of matched pairs) variance "to assess the effect of respecting the paired nature of the data on variance estimates". Follow-up alignment, because the later cohort had shorter follow-up: one member of each pair is censored at the other's last follow-up, at the level of matched pairs in CEM and, because TriNetX does not release which individual is matched with which, by randomly formed pairs at the cohort level in the primary analysis (Suppl. p. 4). Both shingles vaccines were also compared with Tdap and influenza vaccines given in the same exposure windows, "to control for non-specific effects of vaccination" (PDF p. 7).

## Identification

The design argument is that comparing people vaccinated "just after versus just before this step change" lets the authors "accurately estimate the association between exposure to the recombinant vaccine and subsequent incidence of dementia diagnosis", with propensity-score matching "to further control for drifts in the characteristics of the vaccinated population" (pp. 2777–2779). Unlike the vaccinated-versus-unvaccinated designs the authors criticise (p. 2777), both cohorts here are vaccinated; the authors describe the switch as offering "a window of opportunity to estimate associations with dementia without the main sources of selection bias" (p. 2780). The 6-month-window analysis is presented as arguing "strongly against the possibility that drifts in population characteristics could explain the main findings" (p. 2780).

Checks against residual confounding, per the authors (p. 2780): similar all-cause mortality between cohorts, no association with the composite negative control outcome, and robustness across secondary analyses "support the absence of obvious residual confounding". Supplementary Note 1, however, lists as a limitation that "there may well be residual confounding, particularly related to social and economic factors which are not well captured in EHR networks and which might influence outcomes post-vaccination as well as choice of zoster vaccine" (Suppl. p. 2). The vaccine-versus-vaccine comparisons (influenza, Tdap) are framed as controlling for non-specific effects of vaccination; the paper does not call them negative controls.

Estimands, as the authors state them (Methods, PDF pp. 6–7):

- Primary analysis: "Because most individuals vaccinated before October 2017 were matched to individuals vaccinated after October 2017 (but not vice versa), the estimand of the primary analysis is best interpreted as the average treatment effect in the controls." (Supplementary Table 1: 386,023 after-October-2017 and 103,958 before-October-2017 individuals before matching, 103,837 in each after matching; Suppl. p. 5.)
- Comparisons with influenza and Tdap vaccines: "The estimands are best interpreted as conditional average treatment effects (conditional on being in the subpopulation for which covariates overlap between cohorts), because only subgroups within each cohort were successfully matched to each other."

The paper uses "effect", "estimand" and "protective effect" language alongside "associated with"; neither the main text nor the Supplementary Information draws a DAG. Among its limitations the paper states that if diagnostic delays are assumed similar between cohorts, differences in disease-free time will follow differences in diagnosis-free time (p. 2780).

## Results

**Primary analysis (p. 2779; Table 1; Fig. 1).** Median (IQR) follow-up 4.15 (3.16–4.99) years in the after-October-2017 cohort and 6.0 (5.2–6.0) years in the before cohort. The text reports the dementia RMTL ratio as "0.83; 95% confidence interval (CI), 0.80–0.87; P < 0.0001", "17% more time lived diagnosis-free, or 164 (95% CI 124–202) additional diagnosis-free days among those affected"; Table 1 prints 0.83 (0.79–0.87), P = 2.9 × 10⁻¹⁵, 164 (124–205). Both are as printed. The time-varying HR became significantly lower than 1 within the first year and then progressively approached (in some but not all robustness analyses, exceeded) 1 towards the end of the 6-year follow-up (p. 2779; Fig. 1c, Extended Data Fig. 5).

**Table 1, transcribed from the page render (p. 2779).** n is individuals per cohort; P from the SurvRM2 z-test except the two bootstrap rows; two-sided, not corrected for multiple comparisons.

| Analysis | n | RMTL ratio (95% CI) | P | Additional days diagnosis-free among affected (95% CI) |
|---|---|---|---|---|
| *Propensity-score matched* | | | | |
| Primary analysis | 103,837 | 0.83 (0.79–0.87) | 2.9 × 10⁻¹⁵ | 164 (124–205) |
| Aligned follow-up horizons (cohort-wise) | 103,837 | 0.83 (0.79–0.87) | 4.3 × 10⁻¹⁵ | 165 (121–209) |
| Predominant vaccine | 100,532 | 0.82 (0.79–0.86) | 7.5 × 10⁻¹⁶ | 173 (131–214) |
| Adjusted for social deprivation | 110,062 | 0.84 (0.80–0.88) | 1.4 × 10⁻¹⁴ | 157 (117–196) |
| Excluding those who received both vaccines | 66,998 | 0.79 (0.74–0.83) | 1.5 × 10⁻¹⁷ | 214 (165–263) |
| Restricted exposure window (6 months) | 20,243 | 0.83 (0.76–0.92) | 0.00025 | 160 (74–246) |
| Females | 54,846 | 0.78 (0.73–0.83) | 2.3 × 10⁻¹⁵ | 222 (168–276) |
| Males | 43,990 | 0.87 (0.81–0.94) | 0.00028 | 122 (56–187) |
| *Other outcomes* | | | | |
| Mortality | 103,837 | 0.98 (0.95–1.01) | 0.22 | 18 (−11–47) |
| Composite endpoint of dementia or mortality | 103,837 | 0.93 (0.91–0.96) | 3.8 × 10⁻⁷ | 64 (39–89) |
| Negative control outcome | 103,837 | 0.97 (0.91–1.03) | 0.29 | 32 (−27–90) |
| Herpes zoster infection | 103,837 | 0.65 (0.61–0.69) | 4.3 × 10⁻⁴¹ | 381 (326–435) |
| Herpes zoster infection (females) | 54,846 | 0.64 (0.59–0.69) | 1.4 × 10⁻²⁶ | 393 (322–463) |
| Herpes zoster infection (males) | 43,990 | 0.65 (0.58–0.72) | 4.8 × 10⁻¹⁵ | 387 (293–482) |
| *Coarsened exact matched* | | | | |
| Parametric estimates of variance | 82,102 | 0.82 (0.77–0.87) | 1.6 × 10⁻¹¹ | 192 (137–248) |
| Bootstrap estimates of variance | 82,102 | 0.82 (0.79–0.86) | <0.001 | 192 (151–235) |
| Aligned follow-up horizons (pairwise) | 82,102 | 0.85 (0.81–0.89) | <0.001 | 157 (111–203) |

Table 1's footnote explains that the social-deprivation analysis has a slightly larger sample because it was run later on the live network.

**Dementia subcategories (Supplementary Table 4, Suppl. p. 9).** RMTL ratios: Alzheimer's 0.84 (0.78–0.90); vascular 0.79 (0.71–0.87); dementia in diseases classified elsewhere 0.90 (0.84–0.96); unspecified 0.80 (0.76–0.85); frontotemporal 1.22 (0.93–1.61), P = 0.15; Lewy body 0.91 (0.71–1.16), P = 0.44. The text summarises this as consistent "except for frontotemporal and Lewy body dementia" (p. 2779).

**Pre-pandemic follow-up (p. 2779; design in Methods, PDF p. 7).** With follow-up confined to 18 months before COVID-19 within the 6-month-window cohorts (secondary analysis 4), HR 0.74 (95% CI 0.62–0.90), log-rank P = 0.0019, with no evidence of proportional-hazards violation (P = 0.56). This analysis is not in Table 1.

**Sex (p. 2779).** The association was found among both women and men, and "the effect was greater in women than in men (22% versus 13% more time lived diagnosis-free; permutation test: P = 0.017)"; for herpes zoster infection there was no moderation by sex (36% vs 35%; P = 0.87). In the Discussion the authors add that the protective effect was 9% greater in women than in men, which "cannot be explained by better protection against shingles in women than men", a finding they say merits further investigation (p. 2780).

**Other vaccines (p. 2779; Supplementary Table 10, Suppl. p. 19; Extended Data Fig. 4).** RMTL ratios for dementia: recombinant vs influenza 0.77 (0.75–0.79), n = 209,031; recombinant vs Tdap 0.73 (0.70–0.76), n = 98,353; live vs influenza 0.86 (0.81–0.91), n = 41,466; live vs Tdap 0.86 (0.82–0.90), n = 64,035; all P < 0.0001.

**Discussion (p. 2780).** The authors call 17% more time without a dementia diagnosis "clinically meaningful and a particularly large effect size given that the live shingles vaccine is itself associated with a lower risk of dementia". Candidate mechanisms: protection against herpes infection, which they describe as itself causing dementia (refs 9, 10), a hypothesis they note "remains debated" (ref 13), and the recombinant vaccine's immunostimulants (ref 14). A late time-varying HR above 1 "could imply that the vaccine delays, rather than prevents, dementia onset", but this "was not robustly observed across analyses" and "requires replication". They see the results as a rationale for a randomized controlled trial.

## Figures

### Fig. 1 (page 2)
![Fig. 1](../source-figures/taquet-2024-recombinant-shingles-vaccine-dementia/raw/fig-04-page-2.png)

*Fig. 1 | Association between recombinant shingles vaccine and risk of dementia within 6 years of vaccination. a, Proportion (in %) of each vaccine being received, showing the step change that occurred in October 2017. The exposure windows used in the primary analysis are shown in gray, and the restricted exposure windows that were used in a robustness analysis are shown in dark gray. b, Curves representing the Kaplan–Meier estimates of the cumulative incidence of dementia diagnosis in the 3 months to 6 years after shingles vaccination in the primary analysis (n = 103,837 in each cohort). c, Curve representing the time-varying hazard ratio (HR) for the risk of dementia in the primary analysis (HR < 1 indicates a lower risk of dementia in those who received the vaccine after October 2017); n = 103,837 in each cohort. d, Curves representing the Kaplan–Meier estimates of the cumulative incidence for herpes zoster infection (n = 103,837 in each cohort). e,f, Curves representing the Kaplan–Meier estimates of the cumulative incidence of dementia among women (e) and men (f) (n = 54,846 in each cohort for females, and n = 43,990 for males). The RMTL ratio, the P value (obtained using the z-test defined in the SurvRM2 package in R, two-sided and not corrected for multiple comparisons) for the association and the additional time that affected people lived diagnosis-free are reported above each figure. The exact P values are 2.9 × 10⁻¹⁵ (b), 4.3 × 10⁻⁴¹ (d) and 2.3 × 10⁻¹⁵ (e). Shaded areas in b–f represent 95% CIs of the cumulative incidences (b,d–f) or the time-varying HR (c). Source: Taquet, Dercon, Todd & Harrison (2024), Nat Med 30:2777–2781, doi:10.1038/s41591-024-03201-5, p. 2778.*

*Figure from Taquet et al. (2024), [original source](https://doi.org/10.1038/s41591-024-03201-5). Reproduced under CC BY.*

### Extended Data Fig. 1 (page 9)
![Extended Data Fig. 1a](../source-figures/taquet-2024-recombinant-shingles-vaccine-dementia/raw/fig-05-page-9.png)
![Extended Data Fig. 1b](../source-figures/taquet-2024-recombinant-shingles-vaccine-dementia/raw/fig-06-page-9.png)

*Extended Data Fig. 1 | Kaplan-Meier curves for secondary outcomes in the 3 months-6 years after shingles vaccination in the primary analysis. The curves represent the Kaplan-Meier estimates of the cumulative incidence of death (a) and the composite outcome of death or dementia (b). Shaded areas around curves represent 95% confidence intervals. n = 103,837 in each cohort. P-values were obtained using the z-test defined in the SurvRM2 package in R, two-sided and not corrected for multiple comparisons. The exact p-values for (B) is 3.8×10⁻⁷. Source: Taquet, Dercon, Todd & Harrison (2024), Nat Med 30:2777–2781, doi:10.1038/s41591-024-03201-5, Extended Data (PDF p. 9).*

*Figure from Taquet et al. (2024), [original source](https://doi.org/10.1038/s41591-024-03201-5). Reproduced under CC BY.*

### Extended Data Fig. 2 (page 10)
![Extended Data Fig. 2a](../source-figures/taquet-2024-recombinant-shingles-vaccine-dementia/raw/fig-07-page-10.png)
![Extended Data Fig. 2b](../source-figures/taquet-2024-recombinant-shingles-vaccine-dementia/raw/fig-08-page-10.png)

*Extended Data Fig. 2 | Results for the negative control outcome. (a) Curves representing the Kaplan-Meier estimates of the cumulative incidence of the negative control outcome in the 3 months-6 years after shingles vaccination. n = 103,837 in each cohort. The p-value was obtained using the z-test defined in the SurvRM2 package in R, two-sided and not corrected for multiple comparisons. (b) Curve representing the time-varying hazard ratio for the negative control outcome (n = 103,837 in each cohort). Shaded areas in A and B represent 95% confidence intervals. Source: Taquet, Dercon, Todd & Harrison (2024), Nat Med 30:2777–2781, doi:10.1038/s41591-024-03201-5, Extended Data (PDF p. 10).*

*Figure from Taquet et al. (2024), [original source](https://doi.org/10.1038/s41591-024-03201-5). Reproduced under CC BY.*

### Extended Data Fig. 3 (page 11)
![Extended Data Fig. 3](../source-figures/taquet-2024-recombinant-shingles-vaccine-dementia/raw/fig-09-page-11.png)

*Extended Data Fig. 3 | Kaplan-Meier curves showing the cumulative incidence of outcomes in the 3 months-6 years after shingles vaccination. (a-h) Results for dementia in the different robustness analyses. In (A), the results correspond to the coarsened exact matching with pairwise alignment of follow-up horizons. (i) Results for the incidence of herpes zoster infection. The ratio of restricted mean time lost (RMTL), the p-value for the association, and the additional time lived diagnosis-free among affected people are reported above each figure. Curves in all panels represent the Kaplan-Meier estimates of the cumulative incidence of the corresponding outcome. Shaded areas in all panels represent 95% confidence intervals. See Supplementary Tables 5–9 for baseline characteristics. The number of individuals in each cohort was respectively (A) 82102, (B) 100532, (C) 110062, (D) 66998, (E) 82102, (F) 20243, (G) 54846, (H) 43990, (I) 103837. P-values were obtained using the z-test defined in the SurvRM2 package in R (except for (A) where it was obtained using bootstrap with 1000 repetitions and is reported as <0.001 because all bootstrap replicates of the ratio of RMTL were below 1), two-sided and not corrected for multiple comparisons. The exact p-values are (B) 7.5×10⁻¹⁶, (C) 1.4×10⁻¹⁴, (D) 1.5×10⁻¹⁷, (E) 1.6×10⁻¹¹, (G) 2.3×10⁻¹⁵, and (I) 4.3×10⁻⁴¹. Source: Taquet, Dercon, Todd & Harrison (2024), Nat Med 30:2777–2781, doi:10.1038/s41591-024-03201-5, Extended Data (PDF p. 11).*

*Figure from Taquet et al. (2024), [original source](https://doi.org/10.1038/s41591-024-03201-5). Reproduced under CC BY.*

### Extended Data Fig. 4 (page 12)
![Extended Data Fig. 4a](../source-figures/taquet-2024-recombinant-shingles-vaccine-dementia/raw/fig-10-page-12.png)
![Extended Data Fig. 4b](../source-figures/taquet-2024-recombinant-shingles-vaccine-dementia/raw/fig-12-page-12.png)
![Extended Data Fig. 4c](../source-figures/taquet-2024-recombinant-shingles-vaccine-dementia/raw/fig-11-page-12.png)
![Extended Data Fig. 4d](../source-figures/taquet-2024-recombinant-shingles-vaccine-dementia/raw/fig-13-page-12.png)

*Extended Data Fig. 4 | Kaplan-Meier curves for the comparisons between shingles vaccines and two other vaccines: influenza and Tdap. (a-b) Comparison with the recombinant shingles vaccine. (c-d) Comparison with live shingles vaccine. The ratio of restricted mean time lost (RMTL), the number of patients in each cohort, the bootstrap p-value for the association, and the additional time lived diagnosis-free among people affected are reported above each figure. Curves in all panels represent the Kaplan-Meier estimates of the cumulative incidence of the corresponding outcome. Shaded areas in all panels represent 95% confidence intervals. Baseline characteristics for these comparisons are provided in Supplementary Tables 11–14. The number of individuals in each cohort was respectively (A) 209031, (B) 98353, (C) 41466, and (D) 64035. P-values were obtained using the z-test defined in the SurvRM2 package in R, two-sided and not corrected for multiple comparisons. The exact p-values are (A) 1.4×10⁻⁶⁷, (B) 2.6×10⁻⁵³, (C) 1.2×10⁻⁶, and (D) 2.1×10⁻⁹. Source: Taquet, Dercon, Todd & Harrison (2024), Nat Med 30:2777–2781, doi:10.1038/s41591-024-03201-5, Extended Data (PDF p. 12).*

*Figure from Taquet et al. (2024), [original source](https://doi.org/10.1038/s41591-024-03201-5). Reproduced under CC BY.*

### Extended Data Fig. 5 (page 13)
![Extended Data Fig. 5](../source-figures/taquet-2024-recombinant-shingles-vaccine-dementia/raw/fig-14-page-13.png)

*Extended Data Fig. 5 | Time-varying hazard ratios (HR). Each curve represents the value of the HR from 3 months to 6 years post-vaccination. In (A), the results correspond to the coarsened exact matching with pairwise alignment of follow-up horizons. A HR < 1 indicates the risk is lower in those vaccinated predominantly with the recombinant vaccine. The shaded areas around the curves represent 95% CI. The number of individuals in each cohort was respectively (A) 82102, (B) 100532, (C) 110062, (D) 66998, (E) 82102, (F) 20243, (G) 54846, (H) 43990, (I) 103837. Source: Taquet, Dercon, Todd & Harrison (2024), Nat Med 30:2777–2781, doi:10.1038/s41591-024-03201-5, Extended Data (PDF p. 13).*

*Figure from Taquet et al. (2024), [original source](https://doi.org/10.1038/s41591-024-03201-5). Reproduced under CC BY.*

<!-- Page numbering: each heading's "(page N)" is the manifest page_no, i.e. the PDF page index. Nature prints page numbers only on PDF pp. 1-5 (2777-2781), so captions and body locators use the printed page there ("p. 2778") and the PDF index elsewhere (Methods PDF pp. 6-8, Extended Data PDF pp. 9-13). Supplementary Information locators are its own printed page numbers (printed page = supplement PDF index minus 1). Docling ground truth (raw/) holds 14 crops: 11 figure crops covering Fig. 1 and Extended Data Figs. 1-5, plus 3 page-1 items of page furniture, preserved in raw/ and excluded from this view: fig-01 the Open-access badge, fig-02 the author superscript "1,2" with the e-mail envelope glyph, fig-03 the Crossmark "Check for updates" badge. Fig. 1 is one crop (fig-04), with no Docling caption. Extended Data Figs. 1 and 2 are each split into panels a/b (fig-05/06, fig-07/08); Extended Data Fig. 4 is split into four crops in the order fig-10 = A, fig-11 = C, fig-12 = B, fig-13 = D (identified from the PDF p. 12 render; the fig-10 to fig-13 crops omit the panel titles); Extended Data Figs. 3 and 5 are one crop each. The manifest's Tier-3 page-adjacency labels drop the "Extended Data" prefix: fig-05/06 carry "Fig. 1", fig-09 "Fig. 3" and fig-10 to fig-13 "Fig. 4", colliding with main-text numbering, while fig-07/08 and fig-14 have no label; the manifest is left unedited (Convention 11). Fig. 1's caption is checked against the PDF p. 2 render and Extended Data Fig. 4's against the PDF p. 12 render; the other Extended Data captions are from the PDF text layer (PDF pp. 9, 10, 11, 13 not rendered), with panel-letter case transcribed as printed. Table 1 was extracted by Docling as a table (not copied to the manifest) and is transcribed in ## Results from the p. 2779 render. Figure-label inventory: 6 figure labels (Fig. 1, Extended Data Figs. 1-5) and 1 table label (Table 1) in the text layer; all 6 figures extracted. -->

## Limitations

As stated by the authors (p. 2780; Supplementary Note 1):

- Limitations inherent to EHR data: no validation of diagnoses, sparse information on socioeconomic and lifestyle factors; unknown care setting of diagnoses; care at organizations outside the network may be missing; possible mis-recording; historical data from before the start of EHRs (or an organization's joining the network) "may well be incomplete" (p. 2780; Suppl. p. 2).
- "[T]here may well be residual confounding, particularly related to social and economic factors which are not well captured in EHR networks and which might influence outcomes post-vaccination as well as choice of zoster vaccine" (Suppl. p. 2), alongside the main text's statement, "This study is observational, and causality cannot be demonstrated" (p. 2780), and its view that mortality, the negative control outcome and robustness analyses "support the absence of obvious residual confounding" (p. 2780).
- Being diagnosis-free does not imply being disease-free; if diagnostic delays are similar between cohorts, differences in disease-free time would follow differences in diagnosis-free time.
- The impact of multiple vaccine doses was not investigated.
- The number of people receiving a shingles vaccine rose after the recombinant vaccine's introduction, "justifying the need for additional control of covariates"; the 6-month-window result "argues strongly against the possibility that drifts in population characteristics could explain the main findings" (p. 2780).
- The paired nature of the data was not accounted for in the primary analysis CIs, an approach recommended by some authors (ref 15, Austin 2014) but not others (ref 16, Stuart 2010); in the CEM analysis that accounted for it, "little difference was observed in the estimated confidence intervals".

Source-internal inconsistencies, recorded as printed and not reconciled: the primary result's CIs differ between the text (RMTL ratio CI 0.80–0.87; 164 days, CI 124–202; p. 2779) and Table 1 (0.79–0.87; 124–205). Extended Data panel labels differ from Table 1: mortality P = 0.19 (Extended Data Fig. 1a) vs 0.22; the pairwise-aligned CEM analysis +159 days (Extended Data Fig. 3A) vs 157; the 6-month window P = 0.00016, +166 days (Extended Data Fig. 3F) vs 0.00025, 160. Fig. 1f and Extended Data Fig. 3H print P = 2 × 10⁻⁴ for males, Table 1 0.00028. Extended Data Fig. 4's caption describes "the bootstrap p-value" and then says its P-values came from the SurvRM2 z-test. Supplementary Note 2 gives the same ICD-10 code, K81.0, for acute pancreatitis and acute cholecystitis (Suppl. p. 3). Supplementary Table 2 labels the cohorts "Before Nov 17" and "After Nov 17", where the text splits at October 2017.

## Connections

- [src-lipsitch-2010-negative-controls](src-lipsitch-2010-negative-controls.md): the vault's negative-control framework page; it discusses the influenza-vaccine example of Jackson et al. 2006 (Lipsitch's ref 7, Int J Epidemiol. 2006;35:337–344; Lipsitch PDF p. 6, printed p. 388; wiki/sources/src-lipsitch-2010-negative-controls.md:L57) as confounding detected by negative control outcomes. Not cited by this paper.
- [src-nunez-2025-detection-bias-negative-control-outcomes](src-nunez-2025-detection-bias-negative-control-outcomes.md): on choosing negative control outcomes that share the outcome's determinants of ascertainment. Not cited by this paper.
- [src-craig-2025-natural-experiments-evaluation-framework](src-craig-2025-natural-experiments-evaluation-framework.md): vault page on natural-experiment evaluation. Not cited by this paper.
- [src-acton-2023-core-concepts-pharmacoepidemiology-biases](src-acton-2023-core-concepts-pharmacoepidemiology-biases.md): healthy user bias as a sub-form of confounding by indication (wiki/sources/src-acton-2023-core-concepts-pharmacoepidemiology-biases.md:L67). Not cited by this paper.
- [ate-vs-att-vs-ato](../comparisons/ate-vs-att-vs-ato.md): the ATE vs ATT vs ATO comparison: three estimands, one per target population (wiki/comparisons/ate-vs-att-vs-ato.md:L2, L22).
- [psm-vs-ipw](../comparisons/psm-vs-ipw.md): propensity-score matching, the primary adjustment method here.
- [src-li-2024-sta640-ch11-causal-survival](src-li-2024-sta640-ch11-causal-survival.md): restricted mean survival time; the paper describes the RMTL as its counterpart (PDF p. 6).
- [confounding](../concepts/confounding.md) / [selection-bias](../concepts/selection-bias.md): the paper names healthy-vaccinee bias as a selection bias and residual confounding as a limitation (Suppl. p. 2).

## Common confusions

- **Healthy-vaccinee bias as "selection bias" vs confounding**: the paper calls healthy-vaccinee bias a "selection bias" (p. 2777, citing ref 8, Jackson et al. 2006, "Functional status is a confounder of the association of influenza vaccine and risk of all cause mortality in seniors", Int. J. Epidemiol. 35, 345–352, p. 2780); the vault's Lipsitch 2010 page classes the Jackson example of Lipsitch's ref 7 (Int J Epidemiol. 2006;35:337–344; Lipsitch PDF p. 6, printed p. 388; wiki/sources/src-lipsitch-2010-negative-controls.md:L57) as confounding. The page keeps the paper's term as the paper's.
- **"[A]verage treatment effect in the controls" vs ATT**: the primary estimand "is best interpreted as" (Methods, PDF p. 6) the effect in the controls, the before-October-2017 (predominantly live-vaccine) cohort, because most of them "were matched to individuals vaccinated after October 2017 (but not vice versa)" (Methods, PDF p. 6) (103,837 of 103,958; Suppl. p. 5).
- **The paper's "conditional average treatment effects"**: for the influenza and Tdap comparisons the estimands "are best interpreted as" (Methods, PDF p. 7) the effects in the matched subpopulation where covariates overlap, not an effect conditional on a chosen covariate profile.
- **Vaccination period vs vaccine received**: the primary contrast is after vs before October 2017; 95% and 98% received the predominant vaccine, and a secondary analysis restricts to those known to have received it.
- **RMTL ratio vs hazard ratio**: the main measure is the RMTL ratio; the HR appears only as a time-varying curve and in the pre-pandemic analysis.
- **RMTL ratio vs restricted mean survival time**: the measure is the "restricted mean time lost (RMTL) ratio, 0.83" (p. 2779), and the paper calls the RMTL "the counterpart of restricted mean survival time" (Methods, PDF p. 6); the "17% more time lived diagnosis-free" equals 1 − 0.83, one minus the RMTL ratio (both figures p. 2779).
- **Diagnosis-free vs disease-free**: the outcome is time without a recorded dementia diagnosis.
- **Negative control outcome vs comparisons with Tdap and influenza vaccines**: the negative control outcome checks for bias; both shingles vaccines were "compared with Tdap and influenza vaccines to control for non-specific effects of vaccination" (PDF p. 7).

## Quotes

> Here we used a natural experiment opportunity created by the rapid transition from the use of live to the use of recombinant vaccines to compare the risk of dementia between vaccine types. (p. 2777)

> Because most individuals vaccinated before October 2017 were matched to individuals vaccinated after October 2017 (but not vice versa), the estimand of the primary analysis is best interpreted as the average treatment effect in the controls. (Methods, PDF p. 6)

> This study is observational, and causality cannot be demonstrated. (p. 2780)

> The observation that all-cause mortality was very similar between cohorts, the lack of association with a composite negative control outcome and the robustness of the findings across several secondary analyses support the absence of obvious residual confounding. (p. 2780)

> Despite the matching and use of various comparison cohorts, there may well be residual confounding, particularly related to social and economic factors which are not well captured in EHR networks and which might influence outcomes post-vaccination as well as choice of zoster vaccine. (Supplementary Note 1, Suppl. p. 2)

> We reasoned that outcomes that are less likely to be affected by such covariation are those that are not typically associated with dementia and that almost invariably require medical attention. (Supplementary Note 2, Suppl. p. 3)

## Open Questions

- The primary contrast is defined by vaccination period rather than vaccine received; how should the 2–5% who received the non-predominant vaccine affect reading the result as a recombinant-vs-live comparison, beyond the predominant-vaccine analysis?
- The text and Table 1 print different CIs for the primary RMTL ratio and the 164-day figure, and four Extended Data panels differ from Table 1; which set comes from the final analysis run?
- The negative control outcome was chosen as one the authors reasoned is "less likely to be affected by" dementia-related differences in recording (Suppl. p. 3); is it also driven by the social and economic factors that Supplementary Note 1 names as possible residual confounders of vaccine choice?

## Personal Notes

<!-- User's reflection zone. AI does not read or write this section (Convention 7). -->

<!--
## __ingest_review

Tier 1 light review (2026-10-06, drafted_by claude(claude-opus-5-5), ingest-only session):

1. Source-grounding: yes. Claims cite the main article (printed pages), Methods / Extended Data (PDF pages) or a Supplementary Note / Table (Suppl. printed pages); sources: holds the one citation_key.
2. Out-of-source: yes. Connections entries the paper does not cite (Lipsitch 2010, Nunez 2025, Craig 2025, Acton 2023, STA640 ch11, vault comparison/concept pages) are labelled as vault links. Eyting 2023 (ref 3) and Jackson 2006 (ref 8) have no vault page and are named in prose only.
3. Term-drift: yes. Checked against the Disambiguation row "Confounding vs Selection bias": the paper calls healthy-vaccinee bias a selection bias where the vault's Lipsitch page classes the Jackson example as confounding; the paper's term is kept and the divergence is in ## Common confusions. Also checked "ATE vs ATT" (the primary estimand is the ATC, stated as the paper's) and, as forward context for batch_10 P4/P5, the paper's overlap-subpopulation use of "conditional average treatment effect" against "Individual treatment effect (ITE) vs Conditional average treatment effect (CATE)"; recorded as the paper's usage, not adjudicated.
4. Common confusions: yes. Section present; row citations not required on source pages (v2.23).
5. Quantitative fidelity: yes. Table 1 transcribed from the p. 2779 render (the pdftotext layer shifts every Table 1 value up one row). Main-text numbers checked against renders of PDF pp. 1-4, 6-7; Extended Data panel values against the fig-05 to fig-14 crops and the PDF p. 12 render; Supplementary Note 2 and Supplementary Tables 1 (Number and Age rows) and 4 against supplement renders (printed pp. 2, 3, 5, 9). Supplementary Table 10 and Note 3 numbers from the pdftotext layer only. Source-internal inconsistencies recorded as printed in ## Limitations, not reconciled.
6. Negation & qualification fidelity: yes. Kept: "causality cannot be demonstrated", "absence of obvious residual confounding" alongside Supplementary Note 1's "there may well be residual confounding", "delays, rather than prevents" with "was not robustly observed across analyses", "except for frontotemporal and Lewy body dementia", "(but not vice versa)", diagnosis-free not disease-free, multiple doses not investigated.
7. Causal vs associational language: yes. The paper's "is associated with" headline is kept; its "protective effect", "estimand" and "average treatment effect" wording appears as the paper's own, quoted or attributed.
8. Cross-page conflict: no conflict with an existing canonical page; the Lipsitch classification difference is a terminology divergence, not a factual contradiction; no ## Knowledge Conflict block.

Frontmatter: study_design observational (the paper: "This study is observational"; the natural-experiment wording is the authors' framing and the enum has no such value). No paradigm field (OPTIONAL for observational; no paradigm claim, no DAG). No estimand field: the paper states the primary estimand is "the average treatment effect in the controls" (ATC, not in the enum; writing ATT would misstate it) and the influenza/Tdap estimands "conditional average treatment effects" in its own overlap-subpopulation sense; both claims are recorded verbatim in ## Identification for the audit session.
-->
