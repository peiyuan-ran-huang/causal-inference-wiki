---
title: "Hypothetical midlife interventions in women and risk of type 2 diabetes"
type: source
tags:
  - parametric-g-formula
  - g-methods
  - hypothetical-interventions
  - threshold-interventions
  - time-varying-confounding
  - type-2-diabetes
  - diet
  - physical-activity
  - weight-loss
  - smoking
  - NHS
  - cohort
  - observational
created: 2026-10-07
last_updated: 2026-12-29
status: cross-verified
audit_scope: facts-only
audited_on: 2026-10-12
audited_by: CI-wiki-audit-v0.21
cross_model_verified_by: codex(gpt-6.1-sol)
cross_model_verified_on: 2026-10-15
sources:
  - danaei2013hypotheticalmidlifeinterventions
citation_key: danaei2013hypotheticalmidlifeinterventions
study_design: observational
doi: 10.1097/ede.0b013e318276c98a
paradigm: Robins
drafted_by: claude(claude-opus-5-5)
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-10-15 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1097/ede.0b013e318276c98a](https://doi.org/10.1097/ede.0b013e318276c98a)

# Hypothetical midlife interventions in women and risk of type 2 diabetes

Danaei G, Pan A, Hu FB, Hernán MA. *Epidemiology* 2013;24(1):122–128 (submitted 9 February 2012, accepted 28 September 2012). Locators are the printed page numbers (pp. 122–128; PDF page = printed page − 121). The supplemental digital content (eText, eTables 1–2, eFigures 1–9) is in `raw/` as a separate supplement PDF; it is cited only where the main text reports its content, except for the eText's g-formula expression (§ Methods).

## TL;DR

Using the Nurses' Health Study (76,402 women followed 1984–2008, mean age 49.9 at baseline), the authors apply the parametric g-formula to estimate the 24-year risk of type 2 diabetes under eight hypothetical lifestyle interventions started at baseline in 1984 and continued to the end of follow-up (quitting smoking, losing 5% of BMI every 2 years if overweight or obese, exercising at least 30 min/d, at most three servings/wk of red meat, at least two servings/d of whole grain, at least two cups/d of coffee, at least 5 g/d of alcohol, at most one serving/wk of soda), alone and combined, compared with no intervention. The 24-year risk was 9.6% under no intervention and 4.3% (3.6 to 5.1%) under all eight interventions, a population risk ratio of 0.45 (0.37 to 0.53), i.e. "55% lower risk [95% confidence interval = 47 to 63%]" (abstract, p. 122). Weight loss (24% lower risk), exercise (19%) and moderate alcohol use (19%) were the most effective single interventions; overweight or obese women "would benefit the most, with 10.8 percentage point reduction in 24-year risk of diabetes" (abstract, p. 122).

## Background

Randomized trials of physical activity, smoking cessation and healthy diet examined type 2 diabetes "in high-risk participants over relatively short periods of about 3 years" (p. 122, refs 7–15) and reported "about 50% reduction in the incidence of type 2 diabetes after intensive lifestyle modifications" (p. 122, refs 16–18). Prospective observational studies mostly examined the long-term association between lifestyle and diabetes in relatively healthy populations, "but these studies did not specify the corresponding interventions or the time of their initiation" (p. 122, refs 19–22). "Devising an informed policy for diabetes prevention requires estimating the effect of lifestyle interventions initiated in midlife or later (as randomized trials did) over long periods and in relatively healthy populations (as observational studies did)" (p. 122), so the authors apply the parametric g-formula to the Nurses' Health Study.

## Methods

**Population (pp. 122–123).** The Nurses' Health Study enrolled 121,700 U.S. female nurses aged 30–55 in 1976, with biennial questionnaires. Baseline 1984, the year the detailed 131-item food frequency questionnaire (FFQ) was distributed. Exclusions: diabetes before 1984 or no information on diagnosis date; >70 FFQ items blank; energy intake <500 or >3500 kcal/day; no baseline information on date of birth, weight and height, smoking, physical activity or diet; cancer or cardiovascular disease at baseline (participant flowchart in eFigure 1). 76,402 women were analysed, followed until type 2 diabetes, death, incomplete follow-up ("ie, not returning a questionnaire") or June 2008, whichever came first.

**Measurements (p. 123).** Diet from the semiquantitative FFQ in 1984, 1986 and every 4 years; 1980 diet used to adjust for pre-baseline diet. Physical activity reported in 1980, 1982, 1986, 1988 and every 4 years, summed as duration of moderate or vigorous activity (≥3 METs, including brisk walking). Weight self-reported biennially, height in 1976. Dietary factors, BMI and physical activity truncated at the 99th percentile in each period; alternative truncation rules "did not change the results materially".

**Outcome (p. 123).** Type 2 diabetes confirmed by supplementary questionnaire using National Diabetes Data Group criteria (symptoms plus elevated glucose, at least two elevated plasma glucose concentrations on different occasions in the absence of symptoms, or treatment with insulin or oral hypoglycemic agents); from June 1998 the American Diabetes Association fasting threshold of 7.0 rather than 7.8 mmol/l was used. Only confirmed cases were included; gestational and secondary diabetes excluded. Deaths from next of kin, postal authorities or the National Death Index (at least 98% identified).

**Hypothetical interventions (p. 123).** Eight interventions and their combinations: quitting smoking; losing 5% of BMI every 2 years if overweight or obese (BMI ≥25 kg/m²); exercising at least 30 min/d (moderate or vigorous); eating at least two servings/d of whole grain; drinking at least two cups/d of coffee; drinking at least 5 g/d of alcohol; eating at most three servings/wk of red meat (unprocessed and processed); drinking at most one serving/wk of soda. "All interventions started at baseline in 1984 and continued until the end of follow-up" (p. 123). Except for the weight-loss intervention, "which imposed a gradual decline in body weight, all other interventions imposed a minimum or maximum threshold on the level of a risk factor. For these interventions, values beyond the threshold were set to the threshold level" (p. 123). Intensities were chosen to match public health guidelines or to reflect feasible public health interventions; more intensive weight-loss and physical-activity interventions were examined in sensitivity analyses.

**Parametric g-formula (pp. 123–124).** "[A] generalization of standardization for time-varying exposures and confounders" (p. 123, ref 36), previously applied to multiple lifestyle interventions and coronary heart disease (ref 37, Taubman et al. 2009). A Kaplan-Meier estimator incorporating censoring by death and loss to follow-up (ref 38, Gooley et al. 1999, on estimating failure probabilities in the presence of competing risks; exact formula in the eText). In the eText's g-formula expression (supplement p. 1), loss to follow-up enters only as conditioning on no censoring, while each period's diabetes risk is multiplied by the probability of not dying (Pr[N(k + 1) = 0 | …] and Pr[N(j) = 0 | …]); read this way, death is handled as a competing event (the cumulative incidence of diabetes when death is not prevented), not as censoring to be removed, although the text calls it "censoring by death". The process: fit regression models for all potential confounders and the outcome; then (1) take the observed baseline covariate distribution; (2) estimate the joint distribution of time-varying covariates at the next time point from the models; (3) "intervene" by setting covariates to the values the intervention determines; (4) estimate the predicted outcome probability; (5) repeat 2–4 over follow-up (pp. 123–124, refs 37, 39). The standardized cumulative risk is a weighted average of covariate-history-specific risks, weighted by the parametric densities of the time-varying confounders, approximated by Monte Carlo simulation of 10,000 individuals. The models included calendar year for each period and baseline confounders: age, family history of diabetes, smoking and oral contraceptive use before 1980, marital status, education, husband's education, employment, stress, and pre-baseline values of the eight intervention variables, which "enabled us to estimate the effect of changes in lifestyle in middle-aged women as opposed to the lifelong effect of a healthy lifestyle" (p. 124). 20 time-varying covariates were modelled (eTable 1). Population risk ratio and risk difference vs no intervention; population attributable risk = 1 − risk ratio; 95% CIs from nonparametric bootstrapping with 500 samples (ref 40). The proportion of women intervened on in any period and the average proportion intervened on per 2-year period (among those following the intervention up until the previous period) were also reported. Effect modification by baseline age, BMI and family history of diabetes; SAS 9.2; the SAS macro and its documentation are available at the URL the paper gives (p. 124).

## Identification

"If all time-varying confounders have been correctly measured and modeled at all time-points, the g-formula can be used to consistently estimate the standardized risk of type 2 diabetes under hypothetical interventions" (p. 123). The g-formula is chosen to estimate effects of interventions starting in middle age or later "while (1) appropriately adjusting for time-varying confounders affected by prior exposure, (2) generating adjusted estimates of absolute risk and population attributable risk, and (3) estimating effects of interventions individually and in various combinations" (p. 126, refs 37, 43).

"Like other analyses of observational data, the validity of our results relies on the key assumptions of no residual confounding, no measurement error, and no model misspecification" (p. 126); residual confounding "cannot be logically excluded despite adjustment for many potential confounders" (p. 126). Model fit: the models "closely replicated the mean of the risk factors under no intervention" and the simulated 24-year risk equalled the observed 9.6% (p. 125; eFigures 2–9). Predictions under the interventions "cannot be directly evaluated (0% of women followed all interventions during the entire follow-up)", while accurate predictions under no intervention are "a necessary condition for no model misspecification" (p. 127).

Well-defined interventions: the authors tried to simplify interpretation by "comparing interventions with well-defined start times and exposure values", by using food items rather than dietary scores, and by including total caloric intake so that the dietary interventions "imply replacing the selected food item with other foods that are usually taken as a substitute in the study population" (p. 127); "However, the interpretation of our estimates for weight loss and exercise is complicated because there are multiple versions of the interventions" (p. 127, ref 46, Hernán and VanderWeele 2011).

The paper does not use the term target trial.

## Results

**Population (pp. 124–125).** 76,402 women: mean age 49.9 years, mean BMI 24.4 kg/m², 25% current smokers, 19% with a family history of diabetes. Over 24 years (1.4 million person-years) there were 6044 cases of type 2 diabetes and 8260 deaths; 17,690 participants did not reach the end of follow-up. The mean difference between observed and simulated cigarettes per day was <0.4, and the ratio of observed to simulated mean BMI was never below 0.99 or above 1.00.

**Table 2 (p. 125; render checked).** 24-year risk of diabetes under hypothetical interventions.

| No. | Intervention | 24-year risk, % (95% CI) | Population risk ratio (95% CI) | Population risk difference, % (95% CI) | Cumulative % intervened on | Average % intervened on |
|---|---|---|---|---|---|---|
| 0 | Natural course, no intervention | 9.6 (9.0 to 10.2) | 1.00 | 0 | 0 | 0 |
| 1 | Quit smoking | 9.6 (9.0 to 10.1) | 1.00 (0.98 to 1.01) | 0.01 (−0.1 to 0.2) | 28 | 3 |
| 2 | Exercise at least 30 minutes/day | 7.8 (6.7 to 9.1) | 0.81 (0.70 to 0.94) | 1.8 (0.6 to 2.8) | 100 | 71 |
| 3 | Lose 5% of BMI if BMI >25 kg/m² | 7.3 (6.8 to 7.8) | 0.76 (0.74 to 0.78) | 2.3 (2.1 to 2.5) | 75 | 57 |
| 4 | Eat at most three servings/week red or processed meat | 8.8 (8.2 to 9.4) | 0.92 (0.89 to 0.95) | 0.8 (0.5 to 1.0) | 98 | 56 |
| 5 | Drink at least two cups/day coffee | 9.3 (8.7 to 9.8) | 0.97 (0.94 to 1.00) | 0.3 (0.0 to 0.6) | 96 | 51 |
| 6 | Eat at least two servings/day whole grain | 9.6 (8.9 to 10.2) | 0.99 (0.96 to 1.04) | 0.05 (−0.3 to 0.4) | 99 | 59 |
| 7 | Drink at most one serving/week soda | 9.5 (8.7 to 10.0) | 0.98 (0.94 to 1.02) | 0.2 (−0.2 to 0.6) | 95 | 55 |
| 8 | Drink at least 5 grams/day of alcohol | 7.8 (7.2 to 8.6) | 0.81 (0.77 to 0.88) | 1.8 (1.2 to 2.3) | 90 | 47 |
| 9 | All lifestyle interventions (numbers 1–3) | 5.9 (4.9 to 6.9) | 0.61 (0.53 to 0.71) | 3.7 (2.8 to 4.6) | 100 | 81 |
| 10 | All dietary interventions (numbers 4–8) | 6.9 (6.1 to 7.7) | 0.71 (0.65 to 0.79) | 2.8 (2.0 to 3.4) | 100 | 97 |
| 11 | All interventions (numbers 1–8) | 4.3 (3.6 to 5.1) | 0.45 (0.37 to 0.53) | 5.3 (4.4 to 6.1) | 100 | 91 |

Footnote: 6044 cases among 76,402 women after 1,391,216 person-years; observed risk 9.6%. In the text, weight loss was estimated to reduce risk by 24% (95% CI = 22 to 26%), exercise by 19% (6 to 30%), quitting smoking by 0% (–1 to 2%), at least 5 g/d of alcohol by 19% (12 to 23%), less red meat by 8% (5 to 11%) and coffee by 3% (0 to 6%); the three nondietary interventions by 39% (29 to 47%), the five dietary by 29% (21 to 35%) and all eight by 55% (47 to 63%) (p. 125). Mean alcohol intake under the alcohol intervention ranged from 9.2 to 11.7 g/d, "which is equivalent to one drink a day" (p. 125). Of all participants, 25% maintained a BMI of 25 kg/m², fewer than 11% followed each dietary intervention, and 0% followed all eight for the whole of follow-up (9% at some point) (p. 125).

**Table 3, weight-loss interventions (p. 126; render checked).**

| No. | Intervention | 24-year risk, % (95% CI) | Population risk ratio (95% CI) | Population risk difference, % (95% CI) | Cumulative % intervened on | Average % intervened on |
|---|---|---|---|---|---|---|
| 0 | Natural course, no intervention | 9.6 (9.0 to 10.2) | 1.00 | 0 | 0 | 0 |
| 1 | Maintain BMI <25 kg/m² | 6.7 (6.3 to 7.2) | 0.70 (0.68 to 0.72) | 2.9 (2.6 to 3.1) | 75 | 52 |
| 2 | Lose 5% of BMI if BMI >25 kg/m² | 7.3 (6.8 to 7.8) | 0.76 (0.74 to 0.78) | 2.3 (2.1 to 2.5) | 75 | 57 |
| 3 | Lose 5% of BMI if BMI >23 kg/m² | 4.5 (4.1 to 4.8) | 0.47 (0.44 to 0.49) | 5.1 (4.7 to 5.5) | 91 | 64 |
| 4 | Lose 10% of BMI if BMI >23 kg/m² | 3.8 (3.5 to 4.2) | 0.40 (0.37 to 0.43) | 5.8 (5.3 to 6.2) | 91 | 58 |

In the text, reducing BMI at 5% per period down to 23 kg/m² was estimated to reduce risk by 53% (51 to 56%) and at 10% per period by 60% (57 to 63%); combining the latter with the seven other interventions "would reduce the risk of type 2 diabetes by 72%" (p. 125). The estimated risk reduction was 16% (8 to 22%) for exercising 30 min/d if BMI <25 and 1 h/d if BMI ≥25, and 15% (7 to 22%) for at least 1 h/d regardless of BMI (p. 125). Sensitivity analyses (variable ordering, estimated censoring for incomplete follow-up, alcohol 5–10 g/d, carrying forward values for women missing one or two questionnaires): relative risks and risk differences "did not change materially" (p. 125).

**Table 4, subgroups (p. 127; render checked).** Joint interventions by baseline BMI, age and family history.

| Subgroup (no-intervention 24-year risk, % (95% CI)) | Nondietary: risk ratio | Dietary: risk ratio | All: risk ratio | Nondietary: risk difference | Dietary: risk difference | All: risk difference |
|---|---|---|---|---|---|---|
| BMI <25 (4.4, 3.5 to 5.2) | 0.76 (0.60 to 0.99) | 0.70 (0.60 to 0.83) | 0.56 (0.43 to 0.71) | 1.1 (0.1 to 1.7) | 1.3 (0.7 to 1.9) | 1.9 (1.2 to 2.6) |
| BMI ≥25 (18.3, 17.0 to 19.2) | 0.56 (0.46 to 0.68) | 0.71 (0.62 to 0.80) | 0.41 (0.32 to 0.52) | 8.1 (5.6 to 9.9) | 5.3 (3.6 to 6.8) | 10.8 (8.8 to 12.4) |
| Age <50 (8.9, 8.2 to 11.5) | 0.49 (0.40 to 0.66) | 0.65 (0.56 to 0.78) | 0.33 (0.26 to 0.50) | 4.6 (3.4 to 5.8) | 3.1 (2.1 to 4.1) | 5.9 (4.9 to 7.0) |
| Age ≥50 (10.0, 9.1 to 11.6) | 0.74 (0.58 to 0.91) | 0.77 (0.67 to 0.87) | 0.57 (0.43 to 0.73) | 2.6 (0.8 to 4.0) | 2.3 (1.3 to 3.2) | 4.3 (2.6 to 5.6) |
| No family history (8.1, 7.4 to 8.6) | 0.56 (0.46 to 0.68) | 0.69 (0.62 to 0.79) | 0.41 (0.32 to 0.51) | 3.5 (2.5 to 4.4) | 2.5 (1.7 to 3.0) | 4.8 (3.9 to 5.4) |
| Family history (16.6, 15.3 to 18.0) | 0.70 (0.55 to 0.89) | 0.76 (0.66 to 0.92) | 0.53 (0.41 to 0.72) | 4.9 (1.8 to 7.5) | 4.0 (1.4 to 5.8) | 7.3 (4.7 to 9.9) |

Tests for heterogeneity, risk ratio (nondietary, dietary, all): BMI P = 0.06, 0.90, 0.08; age P = 0.02, 0.10, 0.01; family history P = 0.16, 0.36, 0.17. Risk difference: BMI P < 0.001 for all three; age P = 0.06, 0.27, 0.07; family history P = 0.36, 0.19, 0.07. "Nondietary" is the table's row "Quit smoking, lose weight if BMI≥25, exercise ≥30 minutes/day". The text: effects "were stronger in younger women (<50 years old) and those who were overweight or obese at baseline, in both the risk ratio and risk difference scales" (p. 126).

**Discussion (p. 126).** "Our results suggest that, in this cohort of U.S. women, 55% of cases of type 2 diabetes could have been prevented by a combination of dietary and nondietary lifestyle modifications" (p. 126). The Diabetes Prevention Program and the Diabetes Prevention Study found a 58% risk reduction from combined diet and physical activity in overweight participants with impaired glucose tolerance, with control-group risks of 29% at 3 years and 23% at 4 years, "much higher than our 9.6% risk at 24 years" (p. 126). No reduction was estimated for quitting smoking, but only 25% of women smoked; comparing everyone "forced" to smoke 20 cigarettes a day with everyone quitting gave a population risk ratio of 1.1 (data not shown) (p. 126). In a previous NHS analysis classifying women as low-risk on five criteria (1986–1996), women in the low-risk group had an average 2-year relative risk of diabetes of 0.09 (95% CI = 0.05 to 0.17) compared with the rest of the cohort, and its authors estimated that "some hypothetical intervention (different from the ones we considered here)" could have prevented 91% of cases (p. 126).

<!-- no figures extracted; this source is text-only or figure-extract was skipped. Figure-label inventory (pdftotext -layout): 0 article figure labels (eFigures 1-9 are online supplementary content) and 4 table labels; Docling skipped, Tables 2-4 transcribed inline in ## Results and checked against the PDF pp. 4-6 renders (printed pp. 125-127). Table 1 (p. 124) is cited only through the values the text states. -->
## Limitations

As stated by the authors (pp. 126–127):

- Validity relies on no residual confounding, no measurement error and no model misspecification; residual confounding cannot be logically excluded.
- "A certain degree of measurement error is expected for lifestyle variables and may have contributed to bias"; weight and height were self-reported (correlation 0.96 with measured weight in a validation sample, ref 44).
- Predictions under the interventions cannot be directly evaluated because no woman followed all interventions throughout.
- Estimates "may not be generalizable to other populations with different distributions of risk factors, as the g-formula standardizes the risk to the distribution of risk factors in the particular population under study" (p. 126).
- "[T]he magnitude of our estimates is specific to the set of interventions that was considered" (p. 126); the results are "generally consistent with previous analyses of prospective studies", and differences exist because those did not specify the time of initiation and considered more extreme weight loss.
- Weight loss and exercise have multiple versions (caloric restriction or weight-loss medication; frequency or duration of different activities), complicating interpretation.

Source-internal differences, recorded as printed and not reconciled: the abstract states the red-meat and soda interventions as "less than three servings a week" and "less than one serving of soda a week", while Methods and Table 2 state "at most three servings" and "at most one serving" (Table 4's footnote c again says "less than"); the BMI threshold is "BMI ≥25 kg/m2" in Methods and "BMI >25 kg/m2" in Tables 2–3; Methods says 20 time-varying covariates were modelled, while the table footnotes say "In addition to the eight intervention variables, we modeled 13 other covariates" and list 12 names, including calendar year; Table 2 row 9, which the text calls "the three nondietary interventions", is labelled "All lifestyle interventions (numbers 1–3)".

## Connections

- [g-methods](../methods/g-methods.md) (uses) / [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md): the parametric g-formula.
- [src-jain-2020-hypothetical-lifestyle-strategies-stroke-risk](src-jain-2020-hypothetical-lifestyle-strategies-stroke-risk.md): the same group's later NHS application of threshold lifestyle strategies to stroke, which cites this paper (its ref 33); not cited by this paper.
- [src-dickerman-2018-guideline-physical-activity-prostate-cancer-survival](src-dickerman-2018-guideline-physical-activity-prostate-cancer-survival.md): g-formula threshold lifestyle interventions with a natural-course reference, with Hernán as co-author; not cited by this paper.
- [src-danaei-2013-observational-emulation-statin-trials-chd](src-danaei-2013-observational-emulation-statin-trials-chd.md): a different 2013 Danaei and Hernán paper (emulation of statin trials); not cited by this paper.
- [treatment-confounder-feedback](../concepts/treatment-confounder-feedback.md): time-varying confounders affected by prior exposure motivate the g-formula.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md): no residual confounding.
- [positivity](../assumptions/positivity.md): no woman followed all eight interventions throughout, so the joint estimate relies on the models.
- [consistency](../assumptions/consistency.md): multiple versions of weight loss and exercise (ref 46).

## Common confusions

- **Natural course vs observed risk**: the reference is the g-formula estimate under no intervention (9.6%), which here equals the observed 9.6%.
- **Threshold interventions vs fixed levels**: values beyond the threshold are set to the threshold level (p. 123), so women whose values already meet the threshold are not changed.
- **Population attributable risk vs individual risk reduction**: the 55% is one minus a population risk ratio, standardized to this cohort's risk-factor distribution; quitting smoking shows no population effect partly because only 25% smoked.
- **Change in midlife vs lifelong lifestyle**: adjustment for pre-baseline values targets changes made in middle age, not the effect of a lifelong healthy lifestyle.

## Quotes

> We estimated the long-term effects of hypothetical lifestyle interventions on diabetes in a prospective study of healthy women, using the parametric g-formula. (Abstract, p. 122)

> The validity of these estimates relies on the absence of unmeasured confounding, measurement error, and model misspecification. (Abstract, p. 122)

> If all time-varying confounders have been correctly measured and modeled at all time-points, the g-formula can be used to consistently estimate the standardized risk of type 2 diabetes under hypothetical interventions. (p. 123)

> These latter adjustments enabled us to estimate the effect of changes in lifestyle in middle-aged women as opposed to the lifelong effect of a healthy lifestyle. (p. 124)

> However, the interpretation of our estimates for weight loss and exercise is complicated because there are multiple versions of the interventions. (p. 127)

## Open Questions

- How much of the joint 55% reduction rests on model extrapolation, given that 0% followed all eight interventions throughout?
- Is the 20 vs "13 other covariates" difference a counting convention (e.g. calendar year, coronary heart disease, angina or CABG) or a different model?
- Would a dietary substitution specified explicitly (rather than implied by caloric adjustment) change the dietary estimates?
- **Death: censoring or competing event? (Gate-1 report 0055, R3-N1; eText consulted 2026-10-14.)** The Methods say "We used a Kaplan-Meier estimator that incorporates censoring by death and loss to follow-up", citing ref 38 (Gooley TA, Leisenring W, Crowley J, Storer BE. Estimation of failure probabilities in the presence of competing risks: new representations of old estimators. *Stat Med* 1999;18(6):695–706. PMID 10204198, doi:10.1002/(sici)1097-0258(19990330)18:6<695::aid-sim60>3.0.co;2-o), a paper on competing risks. The supplementary eText (Supplemental Digital Content, http://links.lww.com/EDE/A631; local copy `raw/papers/Danaei - 2013 - hypothetical midlife interventions and type 2 diabetes risk - Suppl.pdf`, p. 1) defines separate indicators for death, N(j), and for "censoring due to loss to follow-up", C(j). Its g-formula conditions on no loss to follow-up throughout, but keeps death in the product through the factors Pr[N(k+1) = 0 | …] and Pr[N(j) = 0 | …] instead of conditioning it away. Read as a formula, this is the structure that treats death as a competing event and only loss to follow-up as censoring, which fits ref 38. This is a reading of the formula's structure: the eText itself does not use the words "competing event", and the Methods wording "censoring by death" is left as the authors wrote it. Open: whether the page's own description of the estimator should be sharpened to the eText (an above-the-cut change, for a later cross-verify cycle). See the Disambiguation Dictionary row *Censoring vs Competing event*.

## Personal Notes

<!-- User's reflection zone. AI does not read or write this section (Convention 7). -->

<!--
## __ingest_review

Tier 1 light review (2026-10-07, drafted_by claude(claude-opus-5-5), ingest-only session):

1. Source-grounding: yes. Claims cite printed pages and Tables 2-4; supplementary content cited only as the main text reports it; sources: holds the one citation_key.
2. Out-of-source: yes. Connections not cited by the paper are labelled (Jain 2020, Dickerman 2018, Danaei 2013 statins); ref 46 and ref 37 are named as refs.
3. Term-drift: yes. Checked against "Exposure effect vs Intervention effect" (risks under specified interventions), "SUTVA (the compound) vs Consistency + no-interference" (multiple versions of weight loss and exercise), "Conditional vs Marginal effect measure" (population risk ratios). The paper's "effect" and "associations" kept where used.
4. Common confusions: yes. Section present; row citations not required on source pages (v2.23).
5. Quantitative fidelity: yes. Abstract and text numbers checked against pdftotext -enc UTF-8 output; Tables 2-4 checked against the PDF pp. 4-6 renders. Table 1 values only as stated in the text. Source-internal differences recorded as printed in ## Limitations.
6. Negation & qualification fidelity: yes. Kept: "did not specify", "did not change the results materially", "cannot be logically excluded", "cannot be directly evaluated", "a necessary condition", "may not be generalizable", "0% followed", "data not shown", "some hypothetical intervention (different from the ones we considered here)".
7. Causal vs associational language: yes. "estimated to reduce", "could have been prevented" (the g-formula estimates) and the observational studies' "association" kept as worded.
8. Cross-page conflict: no conflict with an existing canonical page; no ## Knowledge Conflict block.

Frontmatter (mantra):
- study_design observational: cohort analysis with the parametric g-formula under hypothetical interventions; the paper does not use the term target trial (0 hits in the text layer) and specifies no trial protocol, so TTE is not assigned, matching batch item 5 (Jain 2020) and unlike item 4 (Dickerman 2018, explicit target trial); TTE is the alternative if the audit reads hypothetical sustained interventions as an implicit emulation.
- paradigm Robins: OPTIONAL for observational; the estimator is Robins' parametric g-formula (ref 36 Robins and Hernán 2009, ref 43 Robins 1986); no DAG or potential-outcome notation; hybrid not indicated.
- estimand omitted: the contrast is the population (standardized) 24-year risk under sustained hypothetical interventions vs no intervention; no enum value is named or fits.
-->
