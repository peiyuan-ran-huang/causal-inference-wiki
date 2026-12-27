---
title: "Guideline-based physical activity and survival among US men with nonmetastatic prostate cancer"
type: source
tags:
  - TTE
  - target-trial-emulation
  - parametric-g-formula
  - g-methods
  - dynamic-strategies
  - threshold-interventions
  - hypothetical-interventions
  - time-varying-confounding
  - negative-control-outcome
  - physical-activity
  - prostate-cancer
  - survival-analysis
  - HPFS
  - cohort
created: 2026-10-06
last_updated: 2026-10-15
status: cross-verified
audit_scope: facts-only
audited_on: 2026-10-12
audited_by: CI-wiki-audit-v0.21
cross_model_verified_by: codex(gpt-6.1-sol)
cross_model_verified_on: 2026-10-15
sources:
  - dickerman2018guidelinebasedphysicalactivity
citation_key: dickerman2018guidelinebasedphysicalactivity
study_design: TTE
doi: 10.1093/aje/kwy261
paradigm: Robins
drafted_by: claude(claude-opus-5-5)
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-10-15 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1093/aje/kwy261](https://doi.org/10.1093/aje/kwy261)

# Guideline-based physical activity and survival among US men with nonmetastatic prostate cancer

Dickerman BA, Giovannucci E, Pernar CH, Mucci LA, Hernán MA. *Am J Epidemiol* 2019;188(3):579–586 (Practice of Epidemiology; submitted 14 August 2018, accepted 27 November 2018, Advance Access 29 November 2018). The page slug and `citation_key` carry 2018, the year in `references.bib` (the Advance Access date); the print issue and the raw file name carry 2019. Locators are the printed page numbers (pp. 579–586; PDF page = printed page − 578). The Web Appendices and Web Tables 1–12 are online-only and not in `raw/`; they are cited only where the main text reports their content.

## TL;DR

The authors emulate a target trial of guideline-based physical activity interventions after diagnosis among 2,299 men with nonmetastatic prostate cancer in the Health Professionals Follow-up Study (diagnosed 1998–2010), using the parametric g-formula to estimate 10-year all-cause mortality under dynamic threshold strategies that begin at baseline (first postdiagnostic questionnaire) and end when conditions limiting physical ability develop. Against the observed 15.4% mortality risk (abstract; the natural-course referent in Table 2 also prints 15.4%), estimated 10-year risks were 13.0% (95% CI: 10.9, 15.4) and 11.1% (95% CI: 8.7, 14.1) for ≥1.25 and ≥2.5 hours/week of vigorous activity, and 13.9% (95% CI: 12.0, 16.0) and 12.6% (95% CI: 10.6, 14.7) for ≥2.5 and ≥5 hours/week of moderate activity. The authors conclude these men "would have experienced clinically meaningful reductions in mortality had they followed current physical activity recommendations until the development of conditions limiting physical ability" (abstract, p. 579).

## Background

Observational studies suggest that physical activity after prostate cancer diagnosis may decrease the risk of progression and mortality (refs 1–5); short-term trials show physical activity interventions are feasible and improve body composition, cardiovascular biomarkers and quality of life (refs 6–8), but "randomized trials have not reported on survival outcomes" (p. 579). A trial of physical activity and survival is limited by the long follow-up this slowly progressing disease would require, so the effect "needs to be estimated from observational studies" (p. 579, ref 10). Previous observational studies that did not adjust for prediagnosis activity "have reported associations that may partially reflect the effect of lifelong physical activity habits rather than postdiagnosis changes in physical activity", and did not report adjusted absolute mortality or population attributable risks under realistic strategies (p. 579).

## Methods

**Target trial (p. 580; Web Table 1):**

- *Eligibility criteria.* Diagnosis of nonmetastatic prostate cancer (T1–4/N0–1/M0) between 1998 and 2010; age ≤80 years; no history of metastasis since diagnosis, recent cardiovascular event (myocardial infarction or stroke), congestive heart failure, amyotrophic lateral sclerosis, or functional impairment (difficulty climbing a flight of stairs or walking 8 blocks due to a physical impairment), "under the assumption that a physical activity intervention would not be feasible among these men" (p. 580).
- *Outcome and follow-up.* All-cause mortality within 10 years of diagnosis (as the protocol states it); follow-up from baseline to death, incomplete follow-up, 10 years after baseline, or the administrative end in June 2014.
- *Physical activity strategies.* Random assignment to dynamic strategies of vigorous activity of at least (1) 1.25, (2) 2.50 or (3) 3.75 hours/week, or moderate activity of at least (4) 2.5, (5) 5.0 or (6) 7.5 hours/week, initiated at baseline and continued until conditions that may limit physical ability develop (functional impairment, metastasis, myocardial infarction, stroke, congestive heart failure, amyotrophic lateral sclerosis). These are threshold interventions imposing a minimum (ref 13): under strategy 1, anyone below 1.25 hours/week of vigorous activity must increase to ≥1.25, and anyone at or above it need not change. Strategies 1 or 4 match the guideline minimum and 2 or 5 the level "for additional health benefits" (refs 6, 14); 3 and 6 explore higher levels. Activity is in hours/week rather than MET-hours/week, and the authors "assume that all types of activity resulting in the recommended intensity and duration will produce similar effects" (p. 580, refs 15, 16).
- *Causal contrast.* The 10-year risk had all eligible men followed each strategy, compared with the risk under observed activity ("no intervention" or "natural course"), as a risk ratio and risk difference; the population attributable risk is 1 minus the risk ratio (p. 582).

**Emulation (p. 580).** HPFS: 51,529 US male health professionals aged 40–75 at enrolment in 1986, with biennial questionnaires. Diagnoses verified from medical records and pathology reports (ICD-9 code 185), with stage, Gleason grade, PSA and initial treatment abstracted; metastasis from prostate-cancer-specific biennial questionnaires. Men lacking physical activity, BMI, smoking, primary treatment, stage, Gleason grade or PSA at diagnosis were excluded, leaving 2,299 men (Figure 1). Baseline is the return date of the first postdiagnostic questionnaire; incomplete follow-up is questionnaire nonresponse; deaths by repeated mailings, telephone calls and National Death Index searches. Physical activity from a validated biennial questionnaire (ref 19): vigorous ≥6.0 METs, moderate 3.0–5.9 METs; average hours/week in the prior year; questionnaire-vs-diary correlation 0.58 for vigorous activity; values truncated at the 99th percentile.

**Statistical analysis (pp. 580–582).** The parametric g-formula (ref 20), "a generalization of standardization to time-varying exposures and confounders", which "appropriately handles treatment-confounder feedback ... and, under the assumptions of no unmeasured confounding and no model misspecification, validly estimates the risk had all eligible individuals adhered to the specified strategies" (pp. 580–581, ref 21). Baseline covariates: age, parental history of MI before age 60, primary treatment, clinical stage, Gleason grade, PSA at diagnosis, and prebaseline BMI, smoking history and vigorous and moderate activity. Time-varying covariates: vigorous and moderate activity, BMI, and development of the baseline-excluded conditions. Models included period indicators, baseline covariates and time-varying covariates from the previous questionnaire (Web Appendices 1–2). Percentile-based 95% CIs from 500 bootstrap samples; adjusted survival curves; survival time gained and time invested in activity over 10 years. SAS 9.3 with the SAS GFORMULA macro.

**Sensitivity analyses for unmeasured confounding (p. 582).** The main analysis already excuses men from the strategies after functional impairment, metastasis or a serious condition, which the authors present as "a natural way to partly address" confounding by severe disease, by estimating risk under interventions "that are only applied at time t to persons who are sufficiently healthy at time t". Sensitivity analyses: (a) an expanded list of excusing conditions (angina pectoris, pulmonary embolism, heart rhythm disturbance, diabetes, chronic renal failure, rheumatoid arthritis, gout, ulcerative colitis/Crohn disease, emphysema, Parkinson disease, multiple sclerosis); (b) physical activity and covariates lagged by 2 years (ref 23); (c) a negative outcome control, questionnaire nonresponse, "an alternative outcome not directly affected by physical activity but for which the effect of physical activity would be similarly confounded (i.e., by disease severity)" (ref 28, Lipsitch et al. 2010).

**Other sensitivity analyses (p. 582).** Covariate order in the joint model; covariate functional forms; a baseline healthy-behaviour score; holding total time in vigorous plus moderate activity constant (replacing one with the other); removing the cardiovascular baseline exclusions and intervening on men who developed these conditions; assuming the excusing conditions occurred 2 years before the questionnaire reporting them.

## Identification

The g-formula estimates are valid "under the assumptions of no unmeasured confounding and no model misspecification" (p. 581); the Discussion adds measurement error: "the validity of our estimates relies on assumptions of no unmeasured confounding, measurement error, or model misspecification" (p. 584). The authors name "potential confounding by cancer severity or chronic disease if these conditions are severe enough to affect both physical activity and risk of death" as "[a] key threat" (p. 582). Excusing men who develop limiting conditions partly addresses this threat, but "the validity of this approach relies critically on the assumption that the available data contain sufficient information to identify persons who are not healthy enough to maintain the recommended physical activity levels" (p. 582, ref 23), which motivates the lag and negative-control analyses.

Consistency-related assumption (the wiki's label; the paper does not name this assumption "consistency"): the strategies are defined by duration and intensity, assuming all activity types at the recommended intensity and duration "will produce similar effects" (p. 580, refs 15, 16: Hernán 2016 "Does water kill?" and Hernán & VanderWeele 2011 on compound treatments).

## Results

**Population (pp. 582–583; Table 1; Figure 1).** 2,299 eligible men: mean (SD) age 68.9 (6.3) years, BMI 26.0 (3.2), vigorous activity 1.8 (2.7) and moderate activity 7.1 (7.5) hours/week; most had clinically localized (T1/T2) and low-grade tumours (Table 1: T1 72%, T2 27%; Gleason <7 64%; radical prostatectomy 50%, radiation 40%). 250 died within 10 years and 147 did not complete follow-up; 8,972 person-years (Table 2 footnote).

**Table 2, transcribed from the page render (p. 583).** Estimated 10-year risk of all-cause mortality under strategies that excuse men after functional impairment, metastasis, myocardial infarction, stroke, congestive heart failure or amyotrophic lateral sclerosis (parametric g-formula).

| Strategy (hours/week) | 10-year risk, % (95% CI) | Risk ratio (95% CI) | Risk difference, % (95% CI) |
|---|---|---|---|
| No intervention | 15.4 (13.7, 17.4) | 1.00 (referent) | 0 (referent) |
| Vigorous ≥1.25 | 13.0 (10.9, 15.4) | 0.84 (0.75, 0.94) | −2.4 (−3.9, −0.9) |
| Vigorous ≥2.50 | 11.1 (8.7, 14.1) | 0.72 (0.58, 0.88) | −4.3 (−6.6, −1.8) |
| Vigorous ≥3.75 | 10.5 (8.0, 13.5) | 0.68 (0.53, 0.85) | −5.0 (−7.3, −2.3) |
| Moderate ≥2.50 | 13.9 (12.0, 16.0) | 0.90 (0.84, 0.94) | −1.6 (−2.4, −0.9) |
| Moderate ≥5.00 | 12.6 (10.6, 14.7) | 0.81 (0.73, 0.88) | −2.9 (−4.2, −1.8) |
| Moderate ≥7.50 | 12.2 (10.3, 14.4) | 0.79 (0.71, 0.86) | −3.2 (−4.5, −2.1) |

Footnote c: "The observed risk was 15.4%. There were 250 observed deaths among 2,299 men over 8,972 person-years of follow-up. Risk under no intervention (i.e., the natural course) was the referent."

**Survival time (p. 583; Web Table 6).** Average survival 1.3, 2.4, 0.9 and 1.7 months longer for ≥1.25 and ≥2.5 hours/week vigorous and ≥2.5 and ≥5 hours/week moderate activity vs no intervention, "in the context that most men did not die during follow-up"; an additional 0.7, 1.5, 0.5 and 1.2 months of physical activity invested over 10 years.

**Table 3, transcribed from the page render (p. 585): expanded excusing conditions (sensitivity analysis).**

| Strategy (hours/week) | 10-year risk, % (95% CI) | Risk ratio (95% CI) | Risk difference, % (95% CI) |
|---|---|---|---|
| No intervention | 15.5 (13.8, 17.4) | 1.00 (referent) | 0 (referent) |
| Vigorous ≥1.25 | 14.2 (12.4, 16.2) | 0.92 (0.85, 0.97) | −1.3 (−2.3, −0.5) |
| Vigorous ≥2.50 | 13.1 (11.2, 15.3) | 0.84 (0.75, 0.93) | −2.4 (−3.9, −1.0) |
| Vigorous ≥3.75 | 12.8 (10.9, 14.9) | 0.83 (0.72, 0.92) | −2.7 (−4.4, −1.2) |
| Moderate ≥2.50 | 14.3 (12.7, 16.4) | 0.93 (0.89, 0.96) | −1.1 (−1.6, −0.6) |
| Moderate ≥5.00 | 13.7 (11.9, 15.6) | 0.89 (0.83, 0.92) | −1.8 (−2.7, −1.2) |
| Moderate ≥7.50 | 13.4 (11.8, 15.5) | 0.87 (0.81, 0.91) | −2.1 (−2.9, −1.3) |

Its footnote c repeats "The observed risk was 15.4%", while the no-intervention row prints 15.5%; both as printed. Expanding the excusing conditions "attenuated the differences across interventions, although risk was still lower with increasing duration and intensity of physical activity" (p. 583).

**Other sensitivity analyses (p. 583).** The risk ratio for questionnaire nonresponse (negative outcome control) "was close to null" (Web Table 7). Estimates were similar with altered covariate order, other functional forms, the healthy-behaviour score, and inclusion of men with a recent cardiovascular event or congestive heart failure (data not shown), and when limiting conditions were assumed to start 2 years earlier (Web Table 8). Risk ratios were attenuated when total activity time was held constant and with a 2-year lag (Web Tables 9, 10): for 1.25 hours/week vigorous, 0.87 and 0.85 vs 0.84 in Table 2; for 2.5 hours/week moderate, 0.93 and 0.95 vs 0.90.

**Discussion (pp. 583–584).** "Our results suggest that 13%–16% of deaths in our population would have been prevented over a 10-year period had all men performed ≥1.25 hours/week of vigorous activity and 5%–10% of deaths would have been prevented had they performed ≥2.5 hours/week of moderate activity until the development of metastasis or conditions limiting physical ability"; survival benefits "appeared to increase for double these durations but plateaued for durations beyond that"; estimates reflect benefits within the 10-year period only. The survival curves suggest "it may take 2–4 years for differences to emerge across strategies". Comparison: Friedenreich et al. (ref 4) reported HR 0.65 (95% CI: 0.46, 0.92) for >3.5 hours/week of vigorous activity vs none; a previous HPFS analysis (Richman et al., ref 1) reported HR 0.51 (95% CI: 0.36, 0.72) for ≥3 vs <1 hour/week of vigorous activity, "similar to our point estimate from conventional pooled logistic models (Web Table 11) but more protective than our g-formula estimate (risk ratio = 0.66)" for realistic strategies (Web Table 12) (p. 584).

## Figures

### Figure 1 (page 3)
![Figure 1](../source-figures/dickerman-2018-guideline-physical-activity-prostate-cancer-survival/raw/fig-02-page-3.png)

*Figure 1. Selection of participants for a study of physical activity and survival among men with nonmetastatic prostate cancer, Health Professionals Follow-up Study, 2000–2014. Baseline refers to the return date of the first questionnaire after prostate cancer diagnosis. ALS, amyotrophic lateral sclerosis; CHF, congestive heart failure; MI, myocardial infarction. Source: Dickerman, Giovannucci, Pernar, Mucci & Hernán (2019), Am J Epidemiol 188(3):579–586, doi:10.1093/aje/kwy261, p. 581.*

*Figure from Dickerman et al. (2018), [original source](https://doi.org/10.1093/aje/kwy261). © its authors or publisher; not covered by this repository's licence.*

### Figure 2 (page 6)
![Figure 2](../source-figures/dickerman-2018-guideline-physical-activity-prostate-cancer-survival/raw/fig-03-page-6.png)

*Figure 2. Estimated survival curves under hypothetical physical activity strategies among men with nonmetastatic prostate cancer, Health Professionals Follow-up Study, 2000–2014. All strategies excused men from following the recommended physical activity levels after development of functional impairment, metastasis, myocardial infarction, stroke, congestive heart failure, or amyotrophic lateral sclerosis. A) ≥1.25 hours/week of vigorous activity or ≥2.5 hours/week of moderate activity; B) ≥2.5 hours/week of vigorous activity or ≥5 hours/week of moderate activity. Source: Dickerman, Giovannucci, Pernar, Mucci & Hernán (2019), Am J Epidemiol 188(3):579–586, doi:10.1093/aje/kwy261, p. 584.*

*Figure from Dickerman et al. (2018), [original source](https://doi.org/10.1093/aje/kwy261). © its authors or publisher; not covered by this repository's licence.*

<!-- Page numbering: each heading's "(page N)" is the manifest page_no, i.e. the PDF page index; captions and body locators use the printed page (printed = PDF index + 578). Docling ground truth (raw/) holds 3 crops: fig-02 is Figure 1, fig-03 is Figure 2, and fig-01 is the page-1 AJE journal logo, preserved in raw/ and excluded from this view. Captions from the manifest (Tier 1), checked against the PDF text layer. Figure 1's boxes read "Men Aged 50–80 Years" after excluding 327 men aged >80, while the protocol text states the criterion as "being 80 years of age or younger" (p. 580); both as printed. Tables 2 and 3 transcribed from the PDF p. 5 and p. 7 renders. Figure-label inventory: 2 figure labels (Figures 1-2) and 3 table labels (Tables 1-3) plus Web Table references in the text layer; both figures extracted. -->

## Limitations

As stated by the authors (p. 584):

- Validity "relies on assumptions of no unmeasured confounding, measurement error, or model misspecification"; "the possibility of unmeasured or residual confounding by disease severity cannot be excluded", although "evidence for a protective effect of physical activity was robust to sensitivity analyses for reverse causation".
- Self-reported information is subject to measurement error, although HPFS validation studies show self-reported and measured weight correlate highly (Pearson's r = 0.97) and the activity questionnaire is reproducible (refs 17, 19).
- "[O]ur estimates may not be generalizable to other populations with different distributions of physical activity, risk factors, or effect modifiers."
- Estimates cover the 10-year study period, "but not potential future benefits beyond it" (p. 584).

## Connections

- [target-trial-emulation](../methods/target-trial-emulation.md) (uses): target trial specification and emulation (Web Table 1).
- [g-methods](../methods/g-methods.md) (uses) / [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md): the parametric g-formula.
- [src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments](src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments.md): the parametric g-formula for time-varying exposures and confounders, the form this paper uses (pp. 580–581).
- [src-young-2014-natural-value-of-treatment-interventions](src-young-2014-natural-value-of-treatment-interventions.md): ref 13, cited for threshold interventions.
- [src-hernan-2016-does-water-kill](src-hernan-2016-does-water-kill.md): ref 15, cited for the assumption that all activity types at the recommended intensity and duration have similar effects.
- [src-lipsitch-2010-negative-controls](src-lipsitch-2010-negative-controls.md): ref 28, the negative outcome control (questionnaire nonresponse).
- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md): ref 11.
- [treatment-confounder-feedback](../concepts/treatment-confounder-feedback.md): the g-formula is chosen because it handles treatment-confounder feedback.
- [consistency](../assumptions/consistency.md): the compound-treatment assumption about activity types.
- [ipw-vs-g-formula-vs-g-estimation](../comparisons/ipw-vs-g-formula-vs-g-estimation.md): the g-formula is the estimator here, contrasted with conventional pooled logistic models in the Discussion.

## Common confusions

- **Natural course vs no physical activity**: the reference is the risk under observed activity levels ("no intervention" or "natural course"), not a strategy of no activity.
- **Threshold interventions vs fixed levels**: each strategy sets a minimum; the proportion of men intervened on under each strategy is reported in Web Table 3 (p. 583).
- **Dynamic strategies with excusing conditions vs static strategies**: men are excused once functional impairment, metastasis or a serious condition develops; the sensitivity analysis widens the excusing list.
- **Risk ratio from the g-formula vs hazard ratios from earlier studies**: the Discussion calls Friedenreich's hazard ratio (0.65) consistent with its findings for a similar contrast, and calls Richman's hazard ratio (0.51) similar to its own conventional pooled logistic estimate but more protective than its g-formula risk ratio (0.66) (p. 584).

## Quotes

> The survival impact of adhering to current physical activity guidelines after prostate cancer diagnosis is unknown. (Abstract, p. 579)

> These are examples of threshold interventions that impose a minimum threshold on activity. (p. 580)

> However, the validity of this approach relies critically on the assumption that the available data contain sufficient information to identify persons who are not healthy enough to maintain the recommended physical activity levels. (p. 582)

> Though we adjusted for many common causes of physical activity and death, the possibility of unmeasured or residual confounding by disease severity cannot be excluded. (p. 584)

> These findings may help guide clinical recommendations for prostate cancer patients and the design of future randomized trials. (p. 585)

## Open Questions

- The negative outcome control (questionnaire nonresponse) was close to null; how sensitive is nonresponse to the disease-severity confounding it is meant to share with death?
- Holding total activity time constant and lagging by 2 years both attenuated the risk ratios; which of these better reflects a realistic trial arm?
- Web Tables 1–12 are online only; the target trial protocol table (Web Table 1) and the model details (Web Appendices 1–2) were not available for this ingest.

## Personal Notes

<!-- User's reflection zone. AI does not read or write this section (Convention 7). -->

<!--
## __ingest_review

Tier 1 light review (2026-10-06, drafted_by claude(claude-opus-5-5), ingest-only session):

1. Source-grounding: yes. Claims cite printed pages, tables and figures; Web Tables named only as the main text reports them; sources: holds the one citation_key.
2. Out-of-source: yes. Connections are refs of the paper (11, 13, 15, 28) or vault method/concept/comparison pages; What If ch13 is a vault link, not cited by the paper.
3. Term-drift: yes. Checked against "Exposure effect vs Intervention effect" (the paper estimates effects of specified threshold interventions on activity, not of an exposure level), "SUTVA (the compound) vs Consistency + no-interference" (the compound-treatment assumption sits under consistency), "Conditional vs Marginal effect measure" (the g-formula risks are marginal, standardized), "Confounding vs Selection bias" (disease severity treated as confounding / reverse causation).
4. Common confusions: yes. Section present; row citations not required on source pages (v2.23).
5. Quantitative fidelity: yes. Abstract and text numbers checked against pdftotext -enc UTF-8 output; Tables 2 and 3 transcribed from the PDF p. 5 and p. 7 renders (layout text layer shifts rows); Table 1 values from the text layer. Table 3's no-intervention 15.5% vs its footnote's "observed risk was 15.4%" recorded as printed.
6. Negation & qualification fidelity: yes. Kept: "may decrease", "have not reported", "may partially reflect", "under the assumptions of no unmeasured confounding and no model misspecification", "relies critically on", "cannot be excluded", "may not be generalizable", "but not potential future benefits", "close to null", "appeared to increase ... but plateaued".
7. Causal vs associational language: yes. The paper's counterfactual "would have been prevented" / "would have experienced" phrasing is kept as the paper's g-formula estimates under its stated assumptions.
8. Cross-page conflict: no conflict with an existing canonical page; no ## Knowledge Conflict block.

Frontmatter (mantra):
- study_design TTE: the paper specifies and emulates a target trial.
- paradigm Robins: candidates Robins / hybrid. The estimator is the parametric g-formula (Robins; refs 20, 21 Robins & Hernán 2009, Hernán & Robins 2017), threshold interventions (ref 13 Young, Hernán & Robins 2014); no DAG, no potential-outcome notation in the main text. Scope: main text (Web Appendices unavailable). Matches the parametric g-formula pages in the vault.
- estimand omitted: the contrast is the 10-year risk had all men adhered to each sustained dynamic threshold strategy vs the natural course (risk ratio, risk difference, population attributable risk); the paper names no estimand from the enum. per-protocol is the nearest enum value (adherence to sustained strategies), left for the audit session.
- Year: references.bib year 2018 (Advance Access 29 November 2018) used for slug and citation_key; print issue 2019 (vol 188(3)), as is the raw file name, which was not renamed.
-->
