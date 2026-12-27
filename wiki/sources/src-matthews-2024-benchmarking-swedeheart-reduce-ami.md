---
title: "Prospective benchmarking of an observational analysis in the SWEDEHEART registry against the REDUCE-AMI randomized trial"
type: source
tags:
  - TTE
  - benchmarking
  - target-trials
  - RCT
  - IPW
  - ITT
  - per-protocol
  - SWEDEHEART
  - observational
  - causal-inference
  - beta-blockers
created: 2026-07-01
last_updated: 2026-12-27
status: cross-verified
sources:
  - matthews2024prospectivebenchmarkingobservational
citation_key: matthews2024prospectivebenchmarkingobservational
study_design: TTE
paradigm: Robins
doi: 10.1007/s10654-024-01119-3
estimand: [ITT, per-protocol]
audit_scope: facts-only
audited_on: 2026-07-01
audited_by: confirming-CI-audit-opus
cross_model_verified_by: codex(gpt-6)
cross_model_verified_on: 2026-11-18
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-11-18 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1007/s10654-024-01119-3](https://doi.org/10.1007/s10654-024-01119-3)

# Prospective benchmarking of an observational analysis in the SWEDEHEART registry against the REDUCE-AMI randomized trial

## TL;DR
Matthews, Dahebreh (as printed in the byline; the paper's own reference list spells the name Dahabreh), … Hernán et al. (*European Journal of Epidemiology*, 2024) specify a target trial matched as closely as possible to the ongoing REDUCE-AMI randomized trial (long-term beta blockers vs no beta blockers after myocardial infarction with preserved ejection fraction), then emulate it using SWEDEHEART registry data — **before the trial's results are known**. This is *prospective* benchmarking: because the trial findings are still unavailable, the exercise relies exclusively on aligning the two protocols and cannot be tuned to reproduce a known answer. The emulated per-protocol estimate is a reduction in the 5-year risk of death or myocardial infarction of 0.8 percentage points for beta blockers versus no beta blockers, with effects from a 4.5-percentage-point reduction to a 2.8-percentage-point increase compatible with the data under conventional statistical criteria; the head-to-head comparison against REDUCE-AMI is deferred until the trial publishes.

## Background
An observational analysis can complement a randomized trial by addressing questions the trial could not answer (e.g., extending inferences to longer follow-up or to under-represented populations). Such extensions can be supported by **benchmarking** — a systematic comparison of an observational analysis and a trial that aim to ask the same question. The authors argue that confidence in the benchmarking process is higher when the observational analysis is completed **before** the trial's findings are known, because investigators can then be confident that data have not been manipulated until they produce estimates that agree with the trial; ideally the observational analysis also uses the same source population from which trial participants were recruited.

The index trial here is REDUCE-AMI (Randomized Evaluation of Decreased Usage of Betablockers After Myocardial Infarction; ClinicalTrials.gov NCT03278509), a registry-based, prospective, randomized, open-label, parallel trial mainly embedded in the SWEDEHEART registry. It started recruitment on 11th September 2017 in Sweden (38 centers), Estonia (1 center), and New Zealand (6 centers); stopped recruitment on 3rd May 2023 with 5014 individuals enrolled; and was expected to report initial results in 2024. REDUCE-AMI aimed to estimate the effect of long-term use of beta blockers on the risk of death and myocardial infarction following a myocardial infarction with preserved left ventricular systolic ejection fraction. Because SWEDEHEART also contains data on individuals with myocardial infarction *before* September 2017, there is an opportunity to emulate a similar trial in the same underlying population. Benchmarking is defined as "successful" if the same clinical decision would be made on the basis of either source of evidence; if unsuccessful, the authors will conduct a "postmortem" analysis to identify the reasons for the discrepancy.

## Methods
Causal inference from observational data is framed as an attempt to emulate a pragmatic randomized trial (the target trial) in two steps: (1) specify the protocol of the target trial, and (2) emulate it using observational data and appropriate methods. The authors follow the Hernán-Robins target-trial-emulation protocol, specifying each component so as to match REDUCE-AMI, with deviations only where the observational data did not correspond to information collected in the trial (protocols laid out side-by-side in Table 1). The observational data come from the SWEDEHEART registry and linked registers (the Swedish Total Population Register, National Patient Register, Cause of Death Register, and Prescribed Drug Register); SWEDEHEART was created in 2009 by merging four cardiovascular quality registries (RIKSHIA, SCAAR, the Swedish Heart Surgery Registry, and SEPHIA).

**Eligibility criteria.** Recruitment for the target trial is only in the Swedish centers participating in REDUCE-AMI and runs from 1st September 2010 until 10th September 2017 (the day before REDUCE-AMI recruitment began; this difference "only reflects data availability"). Relative to the index trial, eligibility extends through 30 days after angiography; individuals are required to have received statin and anti-thrombotic treatment at baseline (because most individuals who initiate beta blockers also receive these); and no prior beta blocker use is allowed (because a protocol-mandated tapering of beta blockers in the no-beta-blocker group cannot be reliably emulated). Individuals with an event in the 30 days following angiography were excluded, which the authors argue "is unlikely to introduce bias" because an acute effect of beta blockers is not expected and individuals at very high risk of an imminent outcome will not be included in the index trial. Vaguely worded index-trial criteria were operationalized using register data (e.g., contraindications as bradycardia, AV-block II-III, hypotension, syncope, asthma, COPD, or stroke in the previous 3 years).

**Treatment strategies.** (1) Long-term oral beta blockers (metoprolol succinate or bisoprolol) unless a contraindication arises, vs (2) no beta blockers unless indicated for a reason other than secondary prevention following myocardial infarction. In the emulation, the daily dose in the beta blocker group was assumed to be 100 mg for metoprolol and 5 mg for bisoprolol (because the Prescribed Drug Register dose is only correct for the primary indication, and secondary prevention is not the primary beta-blocker indication).

**Treatment assignment.** In the trial, individuals are randomly assigned and aware of their assignment. In the emulation, eligible individuals were "assigned" to the beta blocker group if they received a beta blocker prescription within 30 days of angiography, and to the no-beta-blocker group otherwise; if there was no record of a prescription but SWEDEHEART indicated a beta blocker at discharge, the prescription was dated at discharge (Table 1, p. 351); assignment was assumed random within levels of the baseline covariates (listed in Supplementary Table 1).

**Follow-up.** Starts at assignment; ends at the earliest of 31st December 2017, five years after baseline, or the outcome of interest. Migration dates could not be identified in the observational data.

**Outcome.** Primary: composite of death from any cause or new myocardial infarction (death from the Swedish Total Population Register; myocardial infarction from SWEDEHEART). Secondary: each component of the primary outcome.

**Causal contrast (estimand).** Both the intention-to-treat and the per-protocol effects. (REDUCE-AMI's own primary contrast is the intention-to-treat effect; the index-trial protocol does not consider the per-protocol effect a primary aim, but the authors plan to estimate it once trial data become available.)

**Analysis plan.** Absolute risks estimated parametrically via a pooled logistic regression model with an indicator for assigned strategy, follow-up time (restricted cubic spline with knots at 6, 12, 24, and 48 months), and a product term between assignment and time; 5-year risks in each group compared via risk differences and risk ratios. An estimate analogous to a Cox hazard ratio was obtained from the same pooled logistic model without the assignment-time product term (reported as an *average* hazard ratio; for the Cox model planned in REDUCE-AMI the paper says that such an average depends on the length of follow-up and the distribution of censoring, p. 358). Inverse probability (IP) weighting adjusted for prognostic factors imbalanced at baseline (intention-to-treat) and, additionally, for time-varying prognostic factors associated with non-adherence (per-protocol). For the per-protocol analysis, participants are censored if and when they deviate from their assigned treatment strategy, and time-varying IP weights adjust for post-baseline prognostic factors: diagnosis of renal disease; and dispensation of angiotensin 2 receptor blockers, ACE inhibitors, calcium channel blockers, diuretics, nitrates, or diabetes treatments. Adherence (undefined in the REDUCE-AMI protocol) was operationalized per group: in the beta blocker group, a gap of less than 180 days between the end of one dispensation and the next (unless preceded by a contraindication); in the no-beta-blocker group, continuing to not dispense beta blockers (unless preceded by a new indication). To estimate the total effect on myocardial infarction, individuals who die are treated as not experiencing the outcome after death. For primary analyses, missing continuous covariates were imputed with the median and a missing category was added for categorical variables; non-parametric bootstrapping with 500 samples was used for 95% confidence intervals. Sensitivity analyses varied, for the intention-to-treat analysis, the modelling (baseline covariates in the pooled logistic model instead of IP weights), the prior-beta-blocker eligibility operationalization, the missing-data handling (complete-case; a "missing" category for continuous variables), and the 30-day baseline extension (cloning-and-censoring), and — for the per-protocol analysis — reduced the allowed dispensation gap from 180 to 90 days.

## Identification
The emulation's key identifying assumption is stated explicitly: "We assumed that assignment (first prescription) was random within levels of the baseline covariates" (p. 354). In general terms the paper says: "A successful emulation that relies on conditional exchangeability at baseline … requires detailed data on baseline confounders" (p. 352). Because treatment is assigned at random in the target trial but "under clinical practice in the emulation", the emulation assumes conditional exchangeability given measured baseline covariates in place of the randomization it lacks — hence IP weighting on a large baseline covariate set. Positivity, which the paper does not name, is required for the IP-weighting estimator. For the **per-protocol** contrast, censoring at non-adherence can induce selection bias, so identification additionally requires adjustment (made here via time-varying IP weights) for the post-baseline prognostic factors associated with non-adherence (in this page's terms, sequential/conditional exchangeability over follow-up). The authors flag that, without continuously updated lab values and out-of-hospital diagnoses, potential prognostic factors associated with non-adherence are missed, which "could be a source of residual bias in our per protocol analyses" (p. 358).

## Results
Figure 1 shows the selection flowchart; Table 2 gives baseline characteristics for the **10,926 eligible individuals** — **9,728 assigned to beta blockers** and **1,198 to no beta blockers**. Compared with the no-beta-blocker group, those on beta blockers were, on average, younger (median age 64.0 [56.0, 72.0] vs 67.0 [58.0, 74.0] years), more likely to smoke, more likely to present with NSTEMI (reported as such in the source prose, though its Table 2 shows the NSTEMI proportion higher in the no-beta-blocker group — 5492 [56.5%] vs 786 [65.6%]; a source-internal prose/table discrepancy reported as printed) with a higher proportion of coronary stenosis, and less likely to have prior cardiac diseases; they also had higher heart rate and blood pressure. Female: 2060 (21.2%) vs 235 (19.6%).

**Intention-to-treat effect (effect of prescription vs no prescription at baseline).** Median follow-up was 41 months (beta blockers) and 36 months (no beta blockers). Estimated 5-year risks (Table 3):

| Outcome (ITT) | Beta blockers — events; risk % (95% CI) | No beta blockers — events; risk % (95% CI) | Risk difference % (95% CI) | Risk ratio (95% CI) |
|---|---|---|---|---|
| Composite | 637; 10.2 (9.4, 11.1) | 88; 11.9 (8.5, 15.3) | −1.7 (−5.5, 1.9) | 0.86 (0.64, 1.23) |
| Death | 324; 5.6 (4.9, 6.3) | 45; 5.9 (3.7, 8.4) | −0.3 (−2.9, 1.9) | 0.96 (0.65, 1.48) |
| Myocardial infarction | 353; 5.3 (4.7, 5.8) | 47; 6.9 (4.4, 9.7) | −1.6 (−4.5, 1.0) | 0.76 (0.53, 1.22) |

Average hazard ratios by 5 years (from the text): composite 0.78 (0.59, 1.12); death 0.85 (0.59, 1.38); myocardial infarction 0.75 (0.53, 1.21). For the risk ratio of death the text prints the interval (0.67, 1.45) (p. 354), Table 3 (0.65, 1.48) (p. 358).

**Per-protocol effect (effect under full adherence to the treatment strategy).** Adherence was 74% in the beta blocker group and 91% in the no-beta-blocker group. After censoring at non-adherence but before IP weighting, median follow-up was 29 months (beta blockers) and 31 months (no beta blockers). Estimated 5-year risks (Table 3):

| Outcome (per-protocol) | Beta blockers — events; risk % (95% CI) | No beta blockers — events; risk % (95% CI) | Risk difference % (95% CI) | Risk ratio (95% CI) |
|---|---|---|---|---|
| Composite | 523; 10.2 (9.3, 11.2) | 75; 11.0 (7.6, 14.4) | −0.8 (−4.5, 2.8) | 0.92 (0.69, 1.37) |
| Death | 259; 5.6 (4.9, 6.5) | 41; 5.7 (3.5, 8.5) | −0.1 (−2.8, 2.2) | 0.99 (0.67, 1.60) |
| Myocardial infarction | 295; 5.2 (4.6, 5.9) | 37; 5.9 (3.3, 8.5) | −0.7 (−3.3, 2.1) | 0.88 (0.60, 1.59) |

Average hazard ratios by 5 years (from the text): composite 0.84 (0.64, 1.24); death 0.85 (0.58, 1.36); myocardial infarction 0.86 (0.60, 1.53).

**Average hazard ratios of the composite outcome at 3, 4, and 5 years (Table 4).** Intention-to-treat: 3 years 0.75 (0.54, 1.12) (events 454 vs 65); 4 years 0.69 (0.51, 0.99) (545 vs 83); 5 years 0.78 (0.59, 1.12) (637 vs 88). Per-protocol: 3 years 0.79 (0.57, 1.25) (390 vs 56); 4 years 0.74 (0.56, 1.11) (457 vs 70); 5 years 0.84 (0.64, 1.24) (523 vs 75).

**Headline framing.** The Discussion summarises the per-protocol composite result as: "Had everyone adhered to the treatment strategy as specified in the target trial protocol, we estimated a reduction in the 5-year risk of death or myocardial infarction of 0.8 percentage points for beta blockers compared with no beta blockers. However, effects ranging from a reduction of 4.5 percentage points to an increase of 2.8 percentage points are compatible with our data under conventional statistical criteria" (pp. 355, 357; the sentence begins on p. 355 and its numeric content sits on p. 357, as Table 2 floats across p. 356; = per-protocol composite risk difference −0.8% [−4.5%, 2.8%]).

**No benchmarking comparison is reported in this paper.** Because REDUCE-AMI's results were not yet available, the paper presents only the emulated observational estimates; the comparison against the trial's estimates is explicitly deferred: "Once results of REDUCE-AMI are published, we will compare the results of our observational analysis against those from the trial" (p. 349). Sensitivity-analysis results were broadly similar to the main analysis for the composite outcome.

## Figures

### Figure 1 (p. 355)
![Figure 1](../source-figures/matthews-2024-benchmarking-swedeheart-reduce-ami/curated/fig-01-page-7.png)

*Figure 1. Flowchart for selection of eligible individuals into an emulation of a target trial of beta blockers versus no beta blockers in individuals with myocardial infarction with preserved ejection fraction in Sweden, 2011–2017*

*Figure from Matthews et al. (2024), [original source](https://doi.org/10.1007/s10654-024-01119-3). Reproduced under CC BY 4.0.*

<!-- Figure 1 (page 355): flowchart for selection of eligible individuals into the emulation of the target trial (beta blockers vs no beta blockers in individuals with myocardial infarction with preserved ejection fraction, Sweden 2011-2017). -->

### Figure 2 (p. 359)
![Figure 2](../source-figures/matthews-2024-benchmarking-swedeheart-reduce-ami/curated/fig-02-page-11.png)

*Figure 2. Estimated risk of death and myocardial infarction under beta blockers versus no beta blockers. Intention-to-treat analysis of an emulated target trial in individuals with myocardial infarction with preserved ejection fraction in Sweden, 2011–2017 (shaded intervals represent limits of the pointwise 95% CIs)*

*Figure from Matthews et al. (2024), [original source](https://doi.org/10.1007/s10654-024-01119-3). Reproduced under CC BY 4.0.*

<!-- Figure 2 (page 359): three stacked cumulative-risk plots (Composite; Death; Myocardial infarction) of estimated 5-year risk (%) over 60 months of follow-up under beta blockers (red) vs no beta blockers (blue), intention-to-treat analysis; shaded intervals are pointwise 95% CIs. At 60 months the no-beta-blocker curve lies above the beta-blocker curve in all three panels (in the death panel only after about the first year), with wide overlapping CIs. The corresponding numeric 5-year risks and hazard ratios are transcribed into ## Results (Table 3 / Table 4) above. -->

<!-- Supplementary Fig. 1 (referenced p. 355, not in main text): estimated risk for the per-protocol composite outcome; not extracted (supplementary). Tables 1-4 (protocol side-by-side; baseline characteristics; 5-year risks; average hazard ratios) are given in ## Methods and ## Results rather than as images (Table 2 only in part). -->

## Limitations
The authors anticipate (this being a prospective design, before the trial's data are available) three reasons the study populations of the emulation and the index trial "will be slightly different": (1) the emulation "cannot exclude individuals who would not enrol in a randomized trial", so index-trial participants are expected to have "less severe disease and a lower comorbidity burden"; (2) the emulation "cannot fully replicate eligibility criteria that are vaguely articulated for the index trial" (e.g., an "indication for beta blockers other than as secondary prevention according to the treating physician") — operationalized instead as use of any beta blocker recorded in SWEDEHEART or the prescribed drug register in the prior 3 years, or characteristics indicating a reason other than secondary prevention (high heart rate, high blood pressure, heart failure, atrial flutter), and a sensitivity analysis including prior beta-blocker users gave higher 5-year risks in both groups with attenuated effect estimates; (3) the emulation was restricted to individuals who received statins and anti-thrombotic treatment at baseline (94% of otherwise eligible individuals), excluding those ineligible for statins or anti-thrombotics.

Data limitations: no access to primary care records, so some individuals with other beta blocker indications or a contraindication may have been missed; and without continuously updated lab values and non-hospital diagnoses, potential prognostic factors associated with non-adherence are missed, which "could be a source of residual bias in our per protocol analyses". Measure-comparability: because the average hazard ratio depends on the length of follow-up and the distribution of censoring, hazard-ratio estimates in the index trial and the emulated target trial may differ; the risk difference and risk ratio at a fixed time (e.g., five years) are more comparable, and average hazard ratios at three, four, and five years are reported to ameliorate the problem. The magnitude of the intention-to-treat effect depends on assignment type and adherence, so ITT estimates in the trial and the emulation "may differ" (randomized prescription vs routine prescription; adherence in the trial still unknown at the time of writing); the per-protocol effect is described as "[a] more comparable contrast".

## Connections
- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) — Hernán & Robins (2016), the target-trial-emulation framework this analysis operationalizes (cited by the paper as ref 10).
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) — Hernán, Wang & Leaf (2022) TTE framework (cited as ref 11).
- [src-hernan-2020-what-if-ch22-target-trial-emulation](src-hernan-2020-what-if-ch22-target-trial-emulation.md) — textbook treatment of target trial emulation. This paper gives the approach as two steps, to specify the protocol and then to emulate the target trial, and says that the only unavoidable difference between the target trial and its emulation is how treatment is assigned (p. 352).
- [ip-weighting](../methods/ip-weighting.md) (uses) — IP weighting adjusts for baseline imbalance (intention-to-treat) and for time-varying prognostic factors associated with non-adherence (per-protocol).
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — the emulation assumes that assignment was random within levels of the baseline covariates (p. 354).
- [positivity](../assumptions/positivity.md) (assumes) — required for the IP-weighting-based estimation (this wiki's reading; the paper does not name the assumption).
- [src-hansford-2023-reporting-observational-studies-emulating-rcts](src-hansford-2023-reporting-observational-studies-emulating-rcts.md) — reporting of observational studies explicitly aiming to emulate randomized trials (cited as ref 13).
- [src-wang-2023-rct-duplicate-32-trials](src-wang-2023-rct-duplicate-32-trials.md) — RCT-DUPLICATE, a sibling benchmarking effort comparing database trial emulations against their randomized trials.
- [src-wang-2026-concordance-tte-rct-meta-analysis](src-wang-2026-concordance-tte-rct-meta-analysis.md) — meta-analytic concordance between target trial emulations and RCTs (the broader benchmarking literature).
- [src-islam-2026-concordance-discordance-rct-emulated](src-islam-2026-concordance-discordance-rct-emulated.md) — concordance and discordance between randomised trials and emulated target trials.
- [src-stensrud-2025-why-proportional-hazards](src-stensrud-2025-why-proportional-hazards.md) — a later (2025) paper on methods that require proportional hazards; this paper's own caution that the average hazard ratio depends on the length of follow-up and the distribution of censoring rests on its ref 26 (Hernán, "The hazards of hazard ratios", 2010), and it reports average hazard ratios at three, four, and five years in response (p. 358).

## Common confusions
- **ITT (TTE) vs Per-protocol (TTE)** (Disambiguation Dictionary) — this paper's target trial names both as causal contrasts, neither as primary, and they answer different questions. The intention-to-treat effect is the effect of *assignment* (here, of first prescription vs no prescription) under whatever adherence occurs, and its magnitude "depends on the type of assignment and adherence" (p. 358); the per-protocol effect is the effect under *sustained adherence* to the assigned strategy, and is estimated here by censoring at deviation plus time-varying IP weighting to adjust for the potential selection bias induced by this censoring (p. 353). The authors note the per-protocol contrast is "[a] more comparable contrast" after noting that differences in assignment or adherence between the trial and the observational data can make the two ITT estimates differ (p. 358), even if both are correct (p. 353).
- **Conditional effect measure vs Marginal effect measure** (Disambiguation Dictionary) — the reported risk differences, risk ratios, and (average) hazard ratios are, in this page's reading, *marginal* effect measures obtained from the pooled logistic model with IP weighting for baseline imbalances (in the per-protocol analysis also for time-varying prognostic factors), not conditional (within-stratum) estimates; this matters when comparing against a trial's own marginal contrast.

## Quotes
> "Prospective benchmarking of an observational analysis against a randomized trial increases confidence in the benchmarking process as it relies exclusively on aligning the protocol of the trial and the observational analysis, while the trials findings are unavailable." (p. 349)

> "Benchmarking such an observational analysis against the, currently unknown, results of REDUCE-AMI will be deemed 'successful' if the same clinical decision would be made on the basis of either source of evidence (i.e., using the trial or the observational analysis results)." (p. 350)

> "Explicit target trial emulation means the only unavoidable difference between the target trial and its emulation is how treatment is assigned to eligible individuals at the start of follow-up: at random in the target trial; under clinical practice in the emulation. A successful emulation that relies on conditional exchangeability at baseline, therefore, requires detailed data on baseline confounders." (p. 352)

> "Prospective benchmarking shifts the investigator focus away from an endeavour to use observational data to obtain similar results as a completed randomized trial, to a systematic attempt to align the design and analysis of the trial and the observational analysis." (p. 349)

## Open Questions
- The paper is deliberately incomplete by design: it reports only the emulated estimates and defers the actual benchmarking comparison until REDUCE-AMI publishes. What did the subsequent head-to-head comparison show, and was the benchmarking judged "successful" (same clinical decision from either evidence source)?
- The intention-to-treat and per-protocol composite point estimates are similar (risk differences −1.7% vs −0.8%) with wide, overlapping confidence intervals spanning benefit and harm. How informative can such a small no-beta-blocker group (1,198 individuals; 88 composite events) be for a benchmarking verdict, and would a "postmortem" analysis be triggered by an imprecise rather than a discrepant result?
- The emulation substitutes conditional exchangeability at baseline for randomization over a large covariate set. Which residual differences (unmeasured non-adherence confounders; the statin/anti-thrombotic restriction; excluded prior-beta-blocker users) would most plausibly explain any future discrepancy with the trial?

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->


