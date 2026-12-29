---
title: "Estimating the effect of nutritional interventions using observational data: the American Heart Association's 2020 Dietary Goals and mortality"
type: source
tags:
  - TTE
  - nutrition
  - g-formula
  - parametric-g-formula
  - threshold-intervention
  - sustained-intervention
  - per-protocol
  - ITT
  - time-varying-confounding
  - mortality
  - negative-control-outcome
  - causal-inference
  - observational
created: 2026-06-16
last_updated: 2026-12-29
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-16
audited_by: opus-confirming-ci-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources:
  - chiu2021estimatingeffectnutritional
citation_key: chiu2021estimatingeffectnutritional
study_design: TTE
doi: 10.1093/ajcn/nqab100
paradigm: Robins
estimand: per-protocol
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1093/ajcn/nqab100](https://doi.org/10.1093/ajcn/nqab100)

# Estimating the effect of nutritional interventions using observational data: the American Heart Association's 2020 Dietary Goals and mortality

**Chiu Y-H, Chavarro JE, Dickerman BA, Manson JE, Mukamal KJ, Rexrode KM, Rimm EB, Hernán MA.** *American Journal of Clinical Nutrition.* 2021;114(2):690-703. doi:10.1093/ajcn/nqab100

## TL;DR

A worked **target-trial-emulation** of *sustained* dietary interventions, demonstrating how nutritional epidemiology can estimate long-term causal effects from observational cohorts when randomized trials of decades-long dietary change are impractical. The 2-step approach (specify a hypothetical target trial, then emulate it) is applied to the **food-based American Heart Association (AHA) 2020 Dietary Goals** and **20-year all-cause mortality**, using the **parametric g-formula** in three cohorts (HPFS, NHS, NHS II; **n = 165,411**). Diet is intervened on as **threshold interventions** (maintain each food within a pre-specified range), and the estimated contrast is the **per-protocol effect** (sustained adherence vs no intervention). Adherence was estimated to lower 20-y mortality risk: risk differences **−3.9%** (HPFS), **−2.6%** (NHS), **−0.35%** (NHS II); risk ratios 0.85 / 0.79 / 0.86. Risk differences were larger in the two older cohorts, where they were partly driven by whole grains.

## Background

Estimating long-term effects of diet relies mostly on observational studies, which may be **confounded** (people who eat differently differ in lifestyle/health) and subject to **measurement error** (self-reported long-term diet) — leading some to criticize nutritional epidemiology (notably an assessment applying RCT-quality standards to observational dietary studies, which they "predictably, failed"). But long, massive RCTs of *sustained* dietary change may be impractical. The paper's answer: estimating diet's effects with currently-available data "remains a legitimate scientific goal," operationalized via the **2-step target-trial approach** (specify the protocol of a hypothetical target trial; emulate it with observational data). It is explicit that this approach has been applied before, including to dietary interventions.

## Methods

### The AHA 2020 food-based Dietary Goals (Table 1)
The analysis restricts to the **6 food-based** components (dropping the 2 nutrient goals — sodium and saturated fat — which are more measurement-error-prone and "less well-defined targets for intervention"): fruits and vegetables **≥4.5 servings/d**; fish **≥2 servings/wk** (nonvegetarians only); whole grains **≥3 servings/d**; sugar-sweetened beverages **≤3 servings/wk**; processed meats **≤2 servings/wk**; nuts/seeds/legumes **≥4 servings/wk**.

### Target trial specification (Table 2)
Eligibility: individuals aged ≥25 y without a history of diabetes, CVD, or cancer. **14 dietary strategies**: no intervention (usual diet); joint intervention on all 6 components; 6 single-component strategies; 6 leave-one-component-out strategies — each sustained for 20 y. Primary outcome: 20-y all-cause mortality (secondary: CVD, cancer, other-cause death). Follow-up from assignment to death / incomplete follow-up / 20-y administrative end. **Causal contrasts: the intention-to-treat effect and the per-protocol effect.** Interventions are **threshold interventions**: e.g., "at least 2 servings/wk of fish" means a person already eating ≥2 is unchanged, while a person below is brought up to exactly 2 — maintaining diet within the range "while minimizing the number of individuals who require intervention."

### Emulation (3 cohorts) + parametric g-formula
Observational data: **HPFS** (51,529 men, est. 1986), **NHS** (121,701 women, est. 1976), **NHS II** (116,429 women, est. 1989); FFQ-based diet every 4 y. Baseline = return of the *second* dietary questionnaire (1990 HPFS / 1986 NHS / 1995 NHS II), enabling prebaseline-diet adjustment; implausible-energy exclusions (men 800-4200 kcal/d; women 500-3500). Two key emulation assumptions: each 4-y FFQ reflects (1) the average diet over the prior 4 y and (2) the *intended* diet under no intervention. Randomized assignment is emulated by **baseline-confounder adjustment** (age, family MI history <60 y, smoking, BMI, physical activity, aspirin, hypertension/hypercholesterolemia diagnosis, menopausal status/hormone therapy [NHS/NHS II], prebaseline food intakes + alcohol + total energy). The **parametric g-formula** (a generalized standardization, Monte-Carlo-approximated, using baseline + time-varying covariates) estimates the per-protocol/sustained-adherence risk; 95% CIs by **nonparametric bootstrap (500 samples)**; competing events (for CVD/cancer mortality) handled in an explicitly causal cause-specific way. Dietary intake truncated at the 99th percentile. SAS `GFORMULA` macro.

Sensitivity analyses: never-smokers only; +healthy-behavior score; lagged covariates; **mortality from external causes of injury/poisoning as a negative outcome control**; functional-form/ordering variations.

## Identification

The per-protocol/g-formula estimates require (stated p. 692, Methods — "Causal contrasts and statistical analysis"):
- **No unmeasured confounding and no selection bias** (incomplete follow-up = questionnaire nonresponse + incomplete dietary responses), given the measured baseline + time-varying covariates.
- **No measurement error** (in diet).
- **No model misspecification**.

The paper's central methodological argument for the g-formula over conventional regression: it "appropriately adjusts for time-varying confounders affected by past exposure" — e.g., a newly diagnosed disease both predicts mortality and influences future diet, and is itself affected by past diet (treatment-confounder feedback). The authors explicitly do **not** claim these assumptions hold exactly ("[w]e do not expect that these assumptions of accurate measurements and complete confounding adjustments will hold exactly") and use the **negative outcome control** (external-cause mortality, expected null) plus the close tracking of estimated-vs-observed no-intervention risk as partial, non-definitive reassurance.

## Results

**Cohort sizes / deaths**: 165,411 eligible (HPFS 32,685 men; NHS 60,635 women; NHS II 72,091 women); mean baseline age 57.4 y (HPFS), 52.4 y (NHS), 40.2 y (NHS II). Over 20 y, **13,241** died (HPFS 6221 [CVD 2173, cancer 2551, other 1497]; NHS 5847 [CVD 1154, cancer 3487, other 1206]; NHS II 1173 [CVD 127, cancer 672, other 374]). Observed (crude) 20-y mortality risks: 24.9% (HPFS), 11.8% (NHS), 2.3% (NHS II). **No individuals adhered to all AHA Dietary Goals throughout the entire follow-up.**

**All-cause mortality — joint intervention vs no intervention (Table 4)**:

| Cohort | 20-y risk, intervention | 20-y risk, no intervention | Risk difference | Risk ratio | % needing to change diet (average per follow-up period) |
|---|---|---|---|---|---|
| HPFS | 21.9% (21.1-23.3) | 25.8% (25.5-27.1) | −3.9% (−4.9 to −3.2) | 0.85 (0.81-0.88) | 46.9% |
| NHS | 10.0% (9.2-10.5) | 12.6% (11.9-12.8) | −2.6% (−3.1 to −1.8) | 0.79 (0.75-0.85) | 47.7% |
| NHS II | 2.1% (1.9-2.4) | 2.5% (2.2-2.6) | −0.35% (−0.56 to −0.09) | 0.86 (0.78-0.96) | 49.2% |

*(The NHS no-intervention risk is **12.6%** per Table 4 and the Abstract, consistent with the 95% CI 11.9-12.8; the Results-section restatement "12.9%" (p. 696, all-cause mortality) is an apparent typo — 12.9 exceeds its own CI upper bound 12.8 — so the Table-4/abstract value is used here per the higher-tier-source rule.)*

Single-food interventions yielded smaller risk differences than the joint intervention in all 3 cohorts; whole grains contributed most in the HPFS and NHS, and single-food effects were close to null in the NHS II. The joint-intervention benefit increased with intervention duration. **Subgroups**: the risk difference was larger for ≥50 y than <50 y (e.g., HPFS −5.9% [−7.2 to −4.7] vs −1.6% [−2.4 to −0.6]); similar across baseline BMI/physical-activity strata. **Cause-specific** (Table 5): CVD- and cancer-mortality risks were lower under intervention in HPFS and NHS but similar in NHS II (e.g., HPFS CVD 8.0% [7.4-8.9] vs 9.1% [8.8-9.7]; HPFS cancer 7.8% [7.1-8.7] vs 8.8% [8.6-9.4]). **Conventional analysis** (2-y mortality HR for adherence vs non-adherence) gave 0.73 (0.58-0.91) HPFS, 0.97 (0.76-1.25) NHS, 1.20 (0.67-2.14) NHS II; the authors write that these cannot be compared directly with the estimates of the explicit emulation (Supplementary Methods). Sensitivity analyses (incl. the negative outcome control, ≈ null) did not materially change estimates.

**PREDIMED comparison**: no randomized trial has assessed the AHA goals' effect on mortality; the AHA goals are broadly consistent with the Mediterranean diet; PREDIMED (Mediterranean + EVOO / + nuts vs reduced-fat, age 55-80, high CV risk, 4.8-y follow-up) found no all-cause-mortality difference (absolute risks 4.4% / 5.4% / 5.4%); the authors note that truncating their emulation at 4 y would likewise give a near-null difference, and that their younger/healthier/better-diet cohorts should show smaller reductions.

## Figures

The text layer labels four figures (Figure 1-4, pages 6/8/10/11); all four were extracted by Docling with tier-1 captions (1 page-1 supplemental-notice fragment in `raw/` omitted here). Tables 1-5 are summarized above; the supplement (Fig S1, Tables S1-7) holds model details and further results.

### Figure 1 (page 6) — eligibility flowchart (3 cohorts)
![Figure 1](../source-figures/chiu-2021-estimating-effect-nutritional-interventions/raw/fig-02-page-6.png)

*Derivation of the 165,411 eligible individuals (HPFS 32,685; NHS 60,635; NHS II 72,091) from enrolment through the questionnaire/disease/energy-intake exclusions; cohort windows HPFS 1990-2010, NHS 1986-2006, NHS II 1995-2015.*

*Figure from Chiu et al. (2021), [original source](https://doi.org/10.1093/ajcn/nqab100). © its authors or publisher; not covered by this repository's licence.*

### Figure 2 (page 8) — estimated 20-y survival curves
![Figure 2](../source-figures/chiu-2021-estimating-effect-nutritional-interventions/raw/fig-03-page-8.png)

*Estimated survival under hypothetical dietary interventions (no intervention vs joint AHA intervention) per cohort (HPFS, NHS, NHS II), based on the parametric g-formula with baseline, prebaseline, and time-varying covariates.*

*Figure from Chiu et al. (2021), [original source](https://doi.org/10.1093/ajcn/nqab100). © its authors or publisher; not covered by this repository's licence.*

### Figure 3 (page 10) — risk difference & risk ratio, multi-food interventions
![Figure 3](../source-figures/chiu-2021-estimating-effect-nutritional-interventions/raw/fig-04-page-10.png)

*Estimated (A) risk difference and (B) risk ratio of 20-y mortality for multi-food (leave-one-out) dietary strategies vs no intervention, in HPFS, NHS, and NHS II.*

*Figure from Chiu et al. (2021), [original source](https://doi.org/10.1093/ajcn/nqab100). © its authors or publisher; not covered by this repository's licence.*

### Figure 4 (page 11) — risk difference & risk ratio, single-food interventions
![Figure 4](../source-figures/chiu-2021-estimating-effect-nutritional-interventions/raw/fig-05-page-11.png)

*Estimated (A) risk difference and (B) risk ratio of 20-y mortality under several single-food interventions vs no intervention, in HPFS, NHS, and NHS II.*

*Figure from Chiu et al. (2021), [original source](https://doi.org/10.1093/ajcn/nqab100). © its authors or publisher; not covered by this repository's licence.*

### Tables 1-5 (summarized above)
*Table 1 = food-based AHA goals; Table 2 = target-trial specification + emulation; Table 3 = baseline characteristics; Table 4 = all-cause-mortality risks; Table 5 = cause-specific mortality.*

## Limitations

Author-stated (Discussion):

1. **Unmeasured confounding** cannot be ruled out despite many adjustments; the negative-outcome-control null is "reassuring, but not a proof of lack of confounding."
2. **Measurement error** in self-reported FFQ diet is expected (though FFQs are biomarker-validated and detect change); per-protocol estimation is similarly measurement-error-susceptible even in RCTs (adherence is questionnaire-measured).
3. **Model misspecification** cannot be excluded, though estimated no-intervention risks closely tracked observed ones (which suggested no gross misspecification under the no-intervention condition).
4. **Generalizability** — results may not transfer to populations with different dietary practices (effects are vs *usual* diet) or age distributions (differences among cohorts might be explained by the age at which the intervention started).
5. **Emulation assumptions** (Methods, p. 694) — diet will typically not remain constant over 4-y intervals; the available data "impose significant assumptions".

## Connections

- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) — the 2-step target-trial approach (refs 17-18) this study operationalizes for nutrition
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) — the general TTE framework
- [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md) — the parametric g-formula, the estimation engine here
- [src-hernan-2020-what-if-ch19-time-varying-treatments](src-hernan-2020-what-if-ch19-time-varying-treatments.md) / [src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments](src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments.md) — time-varying treatments / g-methods (why conventional regression fails under treatment-confounder feedback)
- [src-young-2014-natural-value-of-treatment-interventions](src-young-2014-natural-value-of-treatment-interventions.md) — **threshold interventions** depending on the natural value of treatment (the exact intervention class used here; Taubman/Young lineage)
- [src-chiu-2020-intergenerational-exposure-interventions](src-chiu-2020-intergenerational-exposure-interventions.md) — same lead author, the IPW-MSM companion (representative interventions on SSB → BMI)
- [src-tobias-2021-what-would-the-trial-be-dietary-tte](src-tobias-2021-what-would-the-trial-be-dietary-tte.md) — emulating dietary intervention trials (nutrition TTE)
- [ip-weighting](../methods/ip-weighting.md) — IP weighting (the g-formula's sibling g-method; both target the per-protocol/sustained-adherence effect)
- [consistency](../assumptions/consistency.md) (assumes) — consistency under the threshold dietary strategies
- Method: [g-formula](../methods/g-formula.md) (uses) — the parametric g-formula
- Estimand: [per-protocol](../estimands/per-protocol.md) (assumes), [intention-to-treat](../estimands/intention-to-treat.md) (assumes) — the two causal contrasts of the target trial; the emulation estimates the observational analog of the per-protocol effect only
- Pitfall: [vague-intervention](../pitfalls/vague-intervention.md) (contradicts) — threshold interventions make sustained dietary strategies well-defined (vs nutrient goals, "less well-defined targets")
- Related source (not yet ingested): Young, Logan, Robins, Hernán (2019) representative interventions (the intervention-specification lineage)

## Common confusions

Per CLAUDE.md Disambiguation Dictionary (Tier 1 Q4 mandatory):

- **ITT vs Per-protocol** — The target-trial protocol lists both, but the paper argues that the **per-protocol effect** (mortality risk had everyone *adhered* to the sustained dietary strategy) "may be more relevant for setting dietary goals" if, "as expected, many individuals deviated from their dietary assignments" over the 20 y. The g-formula estimates the (observational analog of the) per-protocol effect; the reported 2-y HR from "conventional analysis" is neither.
- **Confounding vs Selection bias** — distinguished: *confounding* (diet correlated with lifestyle/health, addressed by baseline + time-varying covariate adjustment) vs *selection bias* from incomplete follow-up (questionnaire nonresponse / incomplete dietary responses, addressed within the g-formula's censoring handling).
- **Identification vs Estimation** — the target-trial *specification* (defining the estimand: which foods, ranges, durations, contrasts) is the step that defines the estimand; identification rests on the assumptions listed under §Identification; the *parametric g-formula* (with its parametric models + Monte Carlo standardization) is the estimation step. In the paper's words, specifying the target trial "clarifies the question of interest as a trial would do" (p. 698).

## Quotes

> "Because randomized trials of sustained dietary changes are sometimes impractical for long-term outcomes, the explicit emulation of a (hypothetical) target trial using observational data may be an important tool for nutritional epidemiology." (p. 690, Abstract)

> "These so-called threshold interventions maintain diet within a prespecified range (e.g., at least 2 servings/wk of fish), while minimizing the number of individuals who require intervention." (p. 691)

> "the information provided by the intention-to-treat effect would be limited if, as expected, many individuals deviated from their dietary assignments during the 20-y follow-up. In this setting, a contrast of the mortality risks that would have been observed if all individuals had adhered to their assigned dietary strategy (i.e., per-protocol effect) may be more relevant for setting dietary goals" (p. 692)

> "No individuals adhered to all AHA Dietary Goals throughout the entire follow-up period." (p. 694)

> "we estimate that adhering to the food-based AHA 2020 Impact Goals reduces the 20-y risk of all-cause mortality." (p. 698, Discussion)

## Open Questions

1. How sensitive is the "whole grains contribute most" finding to residual confounding by overall healthy-eating patterns, given the leave-one-out design cannot fully isolate a single food's causal contribution when foods are correlated?
2. The per-protocol g-formula estimate relies on the FFQ accurately reflecting *intended* diet under no intervention (an untestable emulation assumption) — how would the estimates change under plausible departures, and can the threshold-intervention framing be validated against any external adherence data?
3. How does this g-formula sustained-intervention estimate relate quantitatively to an IPW-MSM estimate of the same contrast (cf. the IP-weighting representative-intervention approach in chiu2020, paper #5)?
4. Given the cohort-age gradient in effect size, how much of the cross-cohort heterogeneity is age-at-intervention-start versus secular/cohort dietary differences?

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-21 — [hardening-sweep] (full-80 batch3, audit-only — status stays ai-verified): clean. 3 blind finders returned 0 candidates; main-agent ch7-lesson spot-check found 0 multi-year citations, and a representative deep-probe (this batch's densest finder-clean page, 21 cross-refs) found the cross-refs + cohort numbers internally consistent (Σ cohort = 165,411) with no finder-missed structural error. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch3.md`.

</details>
