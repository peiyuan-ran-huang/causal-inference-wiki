---
title: "Changes in fish consumption in midlife and the risk of coronary heart disease in men and women"
type: source
tags:
  - parametric-g-formula
  - g-methods
  - hypothetical-interventions
  - threshold-interventions
  - isocaloric-substitution
  - time-varying-confounding
  - coronary-heart-disease
  - diet
  - fish
  - HPFS
  - NHS
  - cohort
  - observational
created: 2026-10-07
last_updated: 2026-12-29
status: cross-verified
audit_scope: facts-only
audited_on: 2026-10-14
audited_by: CI-wiki-audit-v0.21
cross_model_verified_by: codex(gpt-6.1-sol)
cross_model_verified_on: 2026-10-15
sources:
  - lajous2013changesfishconsumption
citation_key: lajous2013changesfishconsumption
study_design: observational
doi: 10.1093/aje/kws478
paradigm: Robins
drafted_by: claude(claude-opus-5-5)
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-10-15 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1093/aje/kws478](https://doi.org/10.1093/aje/kws478)

# Changes in fish consumption in midlife and the risk of coronary heart disease in men and women

Lajous M, Willett WC, Robins J, Young JG, Rimm E, Mozaffarian D, Hernán MA. *American Journal of Epidemiology* 2013;178(3):382–391 (initially submitted 5 July 2012, accepted 3 December 2012; Advance Access 27 June 2013). Locators are the printed page numbers (pp. 382–391; PDF page = printed page − 381). The Web Appendix, Web Figures 1–3 and Web Tables 1–2 are not in `raw/`; they are cited only where the main text reports their content.

## TL;DR

Using two US cohorts, 25,797 men in the Health Professionals Follow-Up Study (1990–2008) and 53,772 women in the Nurses' Health Study (1986–2008), the authors apply the parametric g-formula to estimate the 18-year (men) and 22-year (women) risk of total, nonfatal and fatal coronary heart disease (CHD) under hypothetical threshold interventions on fish intake started in midlife (0, ≥1, ≥2, ≥3 or ≥5 servings/week) and under "isocaloric" interventions replacing red meat with fish. The risk ratios comparing at least 2 servings of fish per week with no fish "were 1.03 (95% confidence interval: 0.90, 1.15) for men and 0.87 (95% confidence interval: 0.76, 0.98) for women" (abstract, p. 382); the authors conclude that increasing fish consumption "to at least 2 servings per week in mid- or later life may lower CHD risk in women but not in men" (abstract, p. 382).

## Background

Fish consumption is associated with lower CHD risk in observational studies (refs 3, 4), and in a meta-analysis of 13 randomized trials in high-risk individuals fish oil supplements "were associated with 9% lower CHD mortality (95% confidence interval (CI): 2, 15)" (p. 382, ref 2). Without randomized trials of long-term fish intake for primary prevention in the general population, the effects "need to be inferred from observational studies" (p. 382), but observational associations "may reflect the effects of lifelong dietary habits. A different question is the potential effect of altering fish consumption later in life (during middle age or later)" (p. 382). The authors therefore apply the parametric g-formula (refs 5, 6), which "can naturally estimate the effect of longitudinal interventions while appropriately adjusting for measured time-varying confounders under the assumptions of no unmeasured confounding, no measurement error, and no model misspecification" (p. 382).

## Methods

**Populations (pp. 382–383; Figure 1).** Health Professionals Follow-Up Study: 51,529 US male health professionals aged 40–75 at enrollment in 1986; exclusions for CHD, stroke, diabetes, cancer, missing diet, implausible energy intake (<500 or >3,500 kcal daily) in 1986–1990, and missing risk factors in 1986–1990. To adjust for baseline diet, men were followed from the return of the second dietary questionnaire in 1990 until CHD, death, "censoring by first skipped questionnaire", or June 2008. Nurses' Health Study: 121,701 female registered nurses aged 30–55 in 1976; exclusions for CHD, diabetes, cancer, missing diet or implausible energy intake in 1984–1986, and missing risk factors in 1982–1986; women were followed from the return of the 1986 dietary questionnaire until CHD, death, first skipped questionnaire, or December 2008.

**Exposure and covariates (pp. 383–384).** Diet from a validated 127-item semiquantitative food frequency questionnaire every 4 years (HPFS from 1986; NHS 1984 and 1986). Fish = canned tuna, dark-meat fish and other fish, plus breaded fish from 1994; red meat = processed meat, bacon, hot dog, hamburger, beef, pork and salami; fish and meat above the 99th percentile set to it. Biennial lifestyle factors, medications and diagnoses; physical activity as weekly metabolic equivalents.

**Outcome (p. 384).** CHD = CHD deaths and nonfatal myocardial infarctions from baseline to 2008, confirmed by blinded medical-record review (WHO criteria, supplemented after 1998 by troponin-based guidelines) or, for deaths, by autopsy findings or medical records meeting criteria for definite fatal myocardial infarction, or by CHD listed as a cause of death in persons with confirmed CHD and no other plausible cause (cause of death classified from medical records, death certificates and autopsies); deaths with CHD as underlying cause without records and sudden deaths with no other plausible cause were included.

**Hypothetical interventions (p. 384).** Risk of total, nonfatal and fatal CHD "had everyone's fish intake throughout the follow-up been changed to" 1) 0 servings/week, 2) at least 1, 3) at least 2, 4) at least 3, or 5) at least 5 servings/week; and "isocaloric" interventions in which red meat was replaced by fish to attain 6) at least 1, 7) at least 2, 8) at least 3, or 9) at least 5 servings/week. These "are 'threshold interventions'" (p. 384, ref 16): at each 4-year interval fish intake is raised to the threshold in those below it and not changed in those who meet or exceed it; under intervention 7, someone eating 1.5 servings/week is raised to 2 and their red meat reduced by 0.5 servings/week; fish is not raised in those who reported neither fish nor red meat. "By using these interventions, we effectively assume that different types of fish and red meat, as well as cooking methods, will produce similar effects" (p. 384, refs 17, 18).

**Parametric g-formula (pp. 384–385).** The standardized risk is a weighted average of risks conditional on the specified exposure history and observed confounder history, weighted by the densities of the time-varying confounders, approximated by Monte Carlo simulation; the estimator "adjusts for informative censoring and takes into account the presence of competing risks by non-CHD deaths" (p. 384, ref 22). Pooled logistic and linear regressions modelled dichotomous and continuous variables, including time-varying smoking, physical activity, BMI, alcohol, aspirin, newly diagnosed hypertension, hypercholesterolemia, diabetes, angina, stroke and CABG, and meat, fish, energy, trans-fat and cereal-fibre intakes (women additionally menopausal status, hormone therapy, vitamin E and multivitamins); history = the most recent (men) or 2 most recent (women) measurements, except that a time-varying covariate not assessed in all 2-year periods (e.g., dietary variables) entered through its baseline and most recent measurements plus a product term between the most recent measurement and the time since that measurement (p. 385); plus baseline age, period, parental history of MI before 60, smoking and baseline values of all time-varying covariates. Monte Carlo simulation of 10,000 individuals; simulated continuous values truncated to the observed range. Estimates: CHD risk, the population risk ratio vs no intervention, and the risk ratio vs no fish intake. 95% CIs from a nonparametric percentile bootstrap with 500 samples. Extrapolation was assessed through the proportion of individuals who would need to change their fish intake at some point and the average proportion who would need to change it in a single 2-year period after having been above the threshold in previous periods; model misspecification by comparing observed and predicted means under no intervention (Web Figure 2); conventional pooled logistic models were fit for comparison (Web Tables 1 and 2).

## Identification

"If the assumptions of no unmeasured confounding, no model misspecification, and no measurement error nearly hold, our estimates can be interpreted as arising from a randomized experiment in which participants were randomly assigned and adhered to the above interventions" (p. 385). In the Discussion: "No randomized trial has directly evaluated the effect of fish intake on the primary prevention of CHD risk in a relatively healthy population over a long period. We emulated such a trial by using observational data" (p. 387). The paper does not use the term target trial and does not lay out a trial protocol (eligibility, strategies, assignment, follow-up, outcome, contrast, analysis plan) as a specification; the interventions are defined in the Methods as hypothetical interventions for the g-formula.

"However, as in all observational studies, the validity of our estimates relies on the assumption of no unmeasured confounding, requires that the exposures and important confounders are correctly measured, and requires that all models are correctly specified" (p. 389). The g-formula analysis "estimates the effects of dietary changes in adults in mid- and later life, while appropriately adjusting for measured time-dependent confounders" (p. 389, ref 31).

Well-defined interventions: the threshold and isocaloric interventions assume that different types of fish and red meat and cooking methods "will produce similar effects" (p. 384), citing compound treatments and multiple versions of treatment (refs 17, 18).

## Results

**Men (pp. 385–387; Table 2).** At baseline mean age 56.5 (SD 9.3) years, 7% smokers, physical activity 7.3 h/week, alcohol 10.1 g/day, fish 2.4 servings/week. Of 25,797 men, 1,865 had total CHD, 1,011 nonfatal and 928 fatal CHD; 3,536 were lost to follow-up and 3,456 died of other causes. Observed 18-year risks 7.7% (total), 4.1% (nonfatal) and 3.9% (fatal); the text gives the estimated risks under no intervention as 7.9%, 4.3% and 4.1%. "Overall, CHD risk did not decrease with increasing fish consumption" (p. 385); risk ratios above 1 for more than 2 servings/week, "in particular for nonfatal CHD" (pp. 385, 387). Estimates did not materially change for meat-to-fish replacement or after stratification by baseline fish intake (data not shown).

**Table 2, men, total CHD (p. 386; render checked).** Risk ratio and 95% CI vs 0 fish servings/week.

| Intervention | 18-year risk, % | Population risk ratio | Risk ratio | 95% CI |
|---|---|---|---|---|
| No intervention | 8.0 | 1 | | |
| 0 fish servings/week | 7.9 | 0.99 | 1 | |
| ≥1 fish serving/week | 8.0 | 1.01 | 1.02 | 0.92, 1.12 |
| ≥2 fish servings/week | 8.1 | 1.01 | 1.03 | 0.90, 1.15 |
| ≥3 fish servings/week | 8.4 | 1.05 | 1.06 | 0.92, 1.21 |
| ≥5 fish servings/week | 8.5 | 1.07 | 1.08 | 0.86, 1.29 |
| Meat replaced with fish to attain ≥1 serving/week | 7.9 | 1.00 | 1.01 | 0.92, 1.12 |
| Meat replaced with fish to attain ≥2 servings/week | 8.0 | 1.01 | 1.02 | 0.90, 1.14 |
| Meat replaced with fish to attain ≥3 servings/week | 8.3 | 1.04 | 1.05 | 0.91, 1.20 |
| Meat replaced with fish to attain ≥5 servings/week | 8.3 | 1.05 | 1.06 | 0.84, 1.27 |

Men, nonfatal CHD (Table 2): no intervention 4.3%, 0 fish 4.1%; risk ratio vs no fish for ≥2 servings/week 1.09 (0.90, 1.29), ≥5 servings/week 1.16 (0.83, 1.52). Fatal CHD: no intervention 4.1%, 0 fish 4.1%; ≥2 servings/week 0.99 (0.83, 1.17), ≥5 servings/week 1.07 (0.78, 1.40). Footnotes: observed risk 7.7% among 1,865 cases (203,225 years of person-time), 4.1% among 1,011 cases (203,228), 3.9% among 928 cases (207,145).

**Women (pp. 387–388; Table 3).** At baseline mean age 52.1 (SD 7.1) years, 21% smokers, physical activity 1.9 h/week, alcohol 6.4 g/day, fish 2.1 servings/week; 55% postmenopausal and 17% using hormone therapy. Among 53,772 women there were 1,891 total, 1,145 nonfatal and 823 fatal CHD cases; 5,101 lost to follow-up and 6,110 deaths from other causes. Observed 22-year risks 3.7%, 2.2% and 1.6%; estimated risks under no fish intervention 3.9%, 2.3% and 1.7%. "In contrast to men, women had decreased risk estimates with greater fish consumption" (p. 387). Compared with no fish, at least 2 servings/week gave 0.87 (95% CI: 0.76, 0.98) for total, 0.88 (0.74, 1.07) for nonfatal and 0.80 (0.65, 0.97) for fatal CHD; for fatal CHD, at least 3 servings/week gave 0.73 (0.57, 0.94). Stratified by baseline intake, the ≥2 servings/week risk ratio was 0.81 (95% CI: 0.67, 0.96) in women eating less than 2 servings/week in 1984 and 1.03 (0.81, 1.29) in those eating at least 2 (P for heterogeneity = 0.12). Estimates did not materially change for joint interventions on fish and aspirin (data not shown) or for meat-to-fish replacement.

**Table 3, women, total CHD (p. 388; render checked).** Risk ratio and 95% CI vs 0 fish servings/week.

| Intervention | 22-year risk, % | Population risk ratio | Risk ratio | 95% CI |
|---|---|---|---|---|
| No intervention | 3.9 | 1 | | |
| 0 fish servings/week | 4.1 | 1.08 | 1 | |
| ≥1 fish serving/week | 3.8 | 0.98 | 0.91 | 0.83, 1.00 |
| ≥2 fish servings/week | 3.6 | 0.94 | 0.87 | 0.76, 0.98 |
| ≥3 fish servings/week | 3.4 | 0.88 | 0.82 | 0.67, 0.95 |
| ≥5 fish servings/week | 3.4 | 0.88 | 0.82 | 0.61, 1.07 |
| Meat replaced with fish to attain ≥1 serving/week | 3.8 | 0.98 | 0.91 | 0.83, 1.01 |
| Meat replaced with fish to attain ≥2 servings/week | 3.6 | 0.92 | 0.86 | 0.75, 0.97 |
| Meat replaced with fish to attain ≥3 servings/week | 3.4 | 0.88 | 0.81 | 0.68, 0.95 |
| Meat replaced with fish to attain ≥5 servings/week | 3.4 | 0.88 | 0.81 | 0.62, 1.05 |

Women, fatal CHD (Table 3): no intervention 1.7%, 0 fish 1.9%; ≥5 servings/week risk 1.3%, risk ratio 0.66 (0.36, 0.98); meat replaced with fish to attain ≥5 servings/week 0.68 (0.37, 0.99). Nonfatal CHD: ≥5 servings/week 0.93 (0.64, 1.30). Footnotes: observed risk 3.7% among 1,865 cases (528,425 years of person-time), 2.2% among 1,145 cases (541,751), 1.6% among 830 cases (546,230).

**Table 4, proportion intervened on (p. 389; render checked).** Percentage of persons who received each intervention / average percentage per period in which an intervention was necessary.

| Intervention | HPFS, % | HPFS per period, mean % | NHS, % | NHS per period, mean % |
|---|---|---|---|---|
| No intervention | 0 | 0 | 0 | 0 |
| 0 fish servings/week | 100 | 84 | 100 | 80 |
| ≥1 fish serving/week | 57 | 20 | 75 | 26 |
| ≥2 fish servings/week | 90 | 46 | 94 | 46 |
| ≥3 fish servings/week | 97 | 64 | 99 | 65 |
| ≥5 fish servings/week | 100 | 77 | 100 | 86 |
| Meat replaced with fish to attain ≥1 serving/week | 57 | 19 | 75 | 26 |
| Meat replaced with fish to attain ≥2 servings/week | 90 | 46 | 94 | 46 |
| Meat replaced with fish to attain ≥3 servings/week | 98 | 64 | 99 | 65 |
| Meat replaced with fish to attain ≥5 servings/week | 100 | 77 | 100 | 86 |

**Model checks and sensitivity analyses (p. 387).** Predicted means under no intervention were similar to the observed means for all time-varying variables (Web Figures 2 and 3). Estimates did not materially change with restricted cubic splines for diet, a 2-stage model for fish intake (women) or continuous fish (men), adjustment for a baseline healthy-behaviour score, or a different modelling order. Fish intake was missing in 8% (HPFS) and 4.8% (NHS) of eligible periods and carried forward; censoring at first missing intake gave similar estimates (data not shown). Conventional pooled logistic estimates were "qualitatively similar to ours, though conventional estimates for men were further from the null" (p. 387).

**Discussion (pp. 387–389).** The authors "estimated a 15% reduction in CHD risk among women, but not men, for a change in midlife to sustained consumption of 2 or more servings of fish per week compared with no fish consumption over a 22-year period" (p. 387). Prior NHS and HPFS analyses comparing >5 servings/week with <1 serving/month gave hazard ratios of 0.69 (95% CI: 0.52, 0.93) and 1.14 (0.86, 1.51) (refs 29, 30), and a meta-analysis of 13 cohorts gave a CHD-mortality hazard ratio of 0.62 (0.46, 0.82) for 5 servings/week versus <1 serving/month and "found no differences by sex" (ref 4), but "None of these observational analyses attempted to estimate the effects of fish interventions starting in middle age or later" (p. 389). The sex difference "could be consistent with a lack of beneficial effect of fish intake in men"; alternatively, men may have made "heart healthy" dietary changes in response to slightly elevated risk factors, imperfectly captured, "which would result in upward biased estimates due to residual confounding" (p. 389).

## Figures

### Figure 1 (page 2)
![Figure 1](../source-figures/lajous-2013-changes-fish-consumption-midlife-chd/raw/fig-02-page-2.png)

*Figure 1. Flowchart for selection of study participants from the Health Professionals Follow-Up Study, 1990–2008, and the Nurses' Health Study, 1986–2008. CVD, cardiovascular disease; MI, myocardial infarction. Source: Lajous, Willett, Robins, Young, Rimm, Mozaffarian & Hernán (2013), American Journal of Epidemiology 178(3):382–391, doi:10.1093/aje/kws478, p. 383.*

*Figure from Lajous et al. (2013), [original source](https://doi.org/10.1093/aje/kws478). © its authors or publisher; not covered by this repository's licence.*

<!-- Page numbering: the heading's "(page N)" is the manifest page_no, i.e. the PDF page index; captions and body locators use the printed page (printed = PDF index + 381). Docling ground truth (raw/) holds 2 crops: fig-01 (page 1) is the journal's AJE logo, publisher furniture with no caption, excluded here; fig-02 is Figure 1 (Tier-1 caption). Flowchart, from the crop: HPFS 51,529 men enrolled in 1986; 14,470 did not respond to 1986 or 1990 dietary assessment and 15 did not report birth year or height; 37,046 men; 779 died before 1990; 36,267 men alive in 1990; 432 had MI before 1990; 36,835 men alive and free of MI in 1990 (as printed); 6,300 had CVD, diabetes or cancer before 1990; 30,523; 4,726 had missing data or implausible energy intake; 25,797 eligible men. NHS 121,701 women enrolled in 1976; 55,009 did not respond to 1984 or 1986 dietary assessment and 319 did not report birth year or height; 66,373; 92 died before 1986; 66,281; 6 had MI before 1986; 66,275; 9,653 had CVD, diabetes or cancer before 1986; 56,622; 2,850 missing data or implausible energy intake; 53,772 eligible women. Tables 2-4 checked against the PDF pp. 5, 7, 8 renders; Table 4's text layer is column-scrambled and was transcribed from the render only. Figure-label inventory: 1 article figure label (Figure 1) plus Web Figures 1-3 (online only) and 4 table labels; 1 article figure extracted, no shortfall. -->

## Limitations

As stated by the authors (p. 389):

- Validity relies on no unmeasured confounding, correct measurement of exposures and important confounders, and correct model specification.
- "Measurement bias may be of concern in these analyses because the true between-person variation of dietary change may be less than the within-person variation because of measurement error" (p. 389); dietary change is affected by measurement error at both time points, although the questionnaire detected changes in fish and red meat intake after cardiometabolic diagnoses (ref 32).
- Robustness to modelling decisions and close reproduction of observed data suggest "the absence of gross model misspecification under no intervention" (p. 389).
- Residual confounding by "heart healthy" behaviours in men could bias the men's estimates upward.
- The interventions assume that different fish and red meat types and cooking methods have similar effects (p. 384, refs 17, 18).

Source-internal differences, recorded as printed and not reconciled: the text gives the men's estimated no-intervention risks as 7.9%, 4.3% and 4.1%, while Table 2's "No intervention" rows give 8.0, 4.3 and 4.1 (7.9 is the 0-fish row for total CHD); the text gives the women's fatal-CHD risk ratio for at least 5 servings/week as "0.66 (95% CI: 0.37, 0.09)", while Table 3 gives 0.66 (0.36, 0.98); the text counts 1,891 total and 823 fatal CHD cases in women, while Table 3's footnotes give "1,865 cases" for total CHD (the men's count) and "830 cases" for fatal CHD; the Discussion's "15% reduction in CHD risk among women" sits beside a risk ratio of 0.87 for at least 2 servings/week vs no fish; in the Figure 1 crop, the HPFS box after "36,267 men alive in 1990" and "432 had MI before 1990" reads "36,835 men alive and free of MI in 1990"; in the same arm, 51,529 − 14,470 − 15 = 37,044 against the printed "37,046 men", and 36,835 − 6,300 = 30,535 against the printed "30,523 men alive and free of MI, cancer, and CVD in 1990"; ref 20 cites Danaei et al. 2013 as "Hypothetical lifestyle interventions in middle-aged or elderly women and risk of type 2 diabetes: a 24-year prospective study. Epidemiology. 2013;40(1):122–128", whose published title and volume, as recorded on [src-danaei-2013-hypothetical-midlife-interventions-type-2-diabetes](src-danaei-2013-hypothetical-midlife-interventions-type-2-diabetes.md) (not checkable against this paper), are "Hypothetical midlife interventions in women and risk of type 2 diabetes" and volume 24.

## Connections

- [g-methods](../methods/g-methods.md) (uses) / [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md): the parametric g-formula.
- [src-danaei-2013-hypothetical-midlife-interventions-type-2-diabetes](src-danaei-2013-hypothetical-midlife-interventions-type-2-diabetes.md): ref 20 (cited with a different title and volume 40; see ## Limitations), a g-formula analysis of lifestyle interventions and diabetes in the NHS.
- [src-vanderweele-2013-causal-inference-under-multiple-versions-of-treatment](src-vanderweele-2013-causal-inference-under-multiple-versions-of-treatment.md): ref 18 (cited as in press), with ref 17 (Hernán and VanderWeele 2011), for the assumption that different fish types and cooking methods have similar effects.
- [src-jain-2020-hypothetical-lifestyle-strategies-stroke-risk](src-jain-2020-hypothetical-lifestyle-strategies-stroke-risk.md): cites this paper (its ref 28); not cited by this paper.
- [src-chiu-2025-dietary-substitution](src-chiu-2025-dietary-substitution.md): dietary substitution interventions in the vault; not cited by this paper.
- [treatment-confounder-feedback](../concepts/treatment-confounder-feedback.md): measured time-dependent confounders motivate the g-formula; the paper calls them "time-varying" (p. 382) and "time-dependent" (p. 389) and does not say whether they are affected by prior fish intake.
- [censoring-vs-competing-events](../comparisons/censoring-vs-competing-events.md): the estimator adjusts for informative censoring and treats non-CHD deaths as competing risks.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md): no unmeasured confounding; possible residual confounding by heart-healthy behaviours in men.
- [positivity](../assumptions/positivity.md): Table 4's intervened-on proportions are reported "To assess the possibility of model extrapolation".
- [consistency](../assumptions/consistency.md): different fish types and cooking methods assumed to have similar effects.

## Common confusions

- **Two reference points**: the population risk ratio compares each intervention with no intervention (the natural course), while the risk ratio compares it with no fish intake; the headline 0.87 and 1.03 use no fish as the reference.
- **Threshold interventions**: the paper labels all nine interventions "threshold interventions" (p. 384, ref 16); an at-least-N-servings intervention raises only those below N and leaves the rest unchanged.
- **Fish added vs fish replacing red meat**: interventions 6–9 replace red meat with fish ("isocaloric"), while 2–5 raise fish alone.
- **Emulation wording vs target trial specification**: the paper says it "emulated such a trial" and that "If the assumptions of no unmeasured confounding, no model misspecification, and no measurement error nearly hold, our estimates can be interpreted as arising from a randomized experiment" (p. 385), without specifying a target trial protocol.

## Quotes

> Without data from randomized trials, the long-term effects of fish consumption on coronary heart disease (CHD) need to be inferred from observational studies. (Abstract, p. 382)

> By using these interventions, we effectively assume that different types of fish and red meat, as well as cooking methods, will produce similar effects (p. 384)

> If the assumptions of no unmeasured confounding, no model misspecification, and no measurement error nearly hold, our estimates can be interpreted as arising from a randomized experiment in which participants were randomly assigned and adhered to the above interventions. (p. 385)

> No randomized trial has directly evaluated the effect of fish intake on the primary prevention of CHD risk in a relatively healthy population over a long period. We emulated such a trial by using observational data (p. 387)

> The parametric g-formula allowed us to explicitly specify hypothetical interventions to evaluate the effectiveness of dietary changes over long periods. (p. 389)

## Open Questions

- Does the women's benefit concentrate among those eating fewer than 2 servings/week in 1984 (0.81 vs 1.03, P for heterogeneity = 0.12), as a change-in-midlife reading would predict?
- Which of the source-internal differences (7.9 vs 8.0, the fatal-CHD CI, 1,865 vs 1,891 and 823 vs 830 cases) reflect the analysis actually run?
- Would an explicit target trial specification change any analytic choice here (e.g. the start of follow-up after the second dietary questionnaire)?

## Personal Notes

<!-- User's reflection zone. AI does not read or write this section (Convention 7). -->

<!--
## __ingest_review

Tier 1 light review (2026-10-07, drafted_by claude(claude-opus-5-5), ingest-only session):

1. Source-grounding: yes. Claims cite printed pages, Tables 2-4 and Figure 1; Web material cited only as the text reports it; sources: holds the one citation_key.
2. Out-of-source: yes. Connections not cited by the paper are labelled (Jain 2020, Chiu 2025); refs 18 and 20 are vault pages and are named as refs.
3. Term-drift: yes. Checked against "Exposure effect vs Intervention effect" (risks under specified interventions), "SUTVA (the compound) vs Consistency + no-interference" (different fish types and cooking methods), "Censoring vs Competing event" (non-CHD deaths as competing risks), "Conditional vs Marginal effect measure" (population risk ratios). The paper's "effect" and "associated" kept where used.
4. Common confusions: yes. Section present; row citations not required on source pages (v2.23).
5. Quantitative fidelity: yes. Abstract and text numbers checked against pdftotext -enc UTF-8 output; Tables 2-4 checked against the PDF pp. 5, 7, 8 renders (Table 4 transcribed from the render only); flowchart from the crop. Source-internal differences recorded as printed in ## Limitations.
6. Negation & qualification fidelity: yes. Kept: "may lower CHD risk in women but not in men", "did not decrease", "did not materially change", "nearly hold", "None of these observational analyses attempted", "may be of concern", "could be consistent with", "the absence of gross model misspecification under no intervention", "data not shown".
7. Causal vs associational language: yes. "may lower", "estimated a 15% reduction", "reduces the risk of CHD in women but not in men" (summary) and the observational studies' "associated" kept as worded.
8. Cross-page conflict: no conflict with an existing canonical page; no ## Knowledge Conflict block.

Frontmatter (mantra):
- study_design observational: the paper does not use the term target trial (0 hits in the text layer) and lays out no trial protocol, so TTE is not assigned, matching batch items 5 and 6. Unlike items 5 and 6, it has explicit emulation wording: "We emulated such a trial by using observational data" (p. 387) and "our estimates can be interpreted as arising from a randomized experiment in which participants were randomly assigned and adhered to the above interventions" (p. 385). TTE is therefore a stronger alternative here than for items 5 and 6 and is left to the audit.
- paradigm Robins: OPTIONAL for observational; the estimator is Robins' parametric g-formula (refs 5, 6 Taubman 2009 and Robins and Hernán 2009); Robins is a co-author; no DAG or potential-outcome notation; hybrid not indicated.
- estimand omitted: the contrasts are population risks under sustained threshold interventions vs no intervention and vs no fish; no enum value is named or fits.
-->
