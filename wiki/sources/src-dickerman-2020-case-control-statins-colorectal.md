---
title: "Emulating a target trial in case-control designs: an application to statins and colorectal cancer"
type: source
tags: [TTE, case-control, observational, statins, colorectal-cancer, CALIBER, CPRD, IPW, target-trial-emulation, incidence-density-sampling, pooled-logistic-regression]
created: 2026-06-21
last_updated: 2026-12-27
status: cross-verified
sources: [dickerman2020emulatingtargettrial]
citation_key: dickerman2020emulatingtargettrial
doi: 10.1093/ije/dyaa144
study_design: TTE
paradigm: Robins
estimand: [ITT, per-protocol]
audit_scope: facts-only
audited_on: 2026-06-21
audited_by: opus-confirming-audit-v1
cross_model_verified_by: codex(gpt-6)
cross_model_verified_on: 2026-11-18
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-11-18 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1093/ije/dyaa144](https://doi.org/10.1093/ije/dyaa144)

# Emulating a target trial in case-control designs: an application to statins and colorectal cancer

## TL;DR

This paper demonstrates how to emulate a target trial using case-control data by (i) specifying the protocol of a hypothetical target trial, (ii) defining the observational cohort study that emulates it, and (iii) sampling cases and controls from that cohort. Applied to statins and colorectal cancer in 752 469 UK adults (CALIBER 1999-2016), the target trial emulation found little evidence of a statin effect (cohort analysis: intention-to-treat HR 1.00, 95% CI: 0.87, 1.16; per-protocol HR 0.90, 95% CI: 0.71, 1.12), and case-control sampling from the emulating cohort yielded the same point estimates (ORs 1.00 and 0.90), consistent with randomized trial meta-analyses, whereas replicating in these data the analytical approach of a previous case-control study, which deviated from the target trial framework, yielded implausibly protective estimates (OR 0.57, 95% CI: 0.36, 0.91, for ≥5 vs. <5 years of statin use).

## Background

Previous case-control studies have reported strong associations between statin use and lower cancer risk. For example, Poynter et al. (2005, ref 6 in the paper) reported a substantially lower risk of colorectal cancer among long-term statin users compared with shorter-term and non-users. The magnitude of this protective estimate is implausible and incompatible with meta-analyses of randomized trials (odds ratio for colon cancer 0.95, 95% CI: 0.73, 1.25; the article cites Dale et al. 2006 and Emberson et al. 2012, refs 11-12). This lower risk is also unlikely to be entirely explained by confounding, because the indications for statins (e.g., elevated LDL cholesterol) are not such strong drivers of colorectal cancer risk. The target trial approach has mostly been applied to cohort (follow-up) studies, but can be extended to case-control studies when (i) the goal is to estimate relative (not absolute) risks or rates, and (ii) treatment or confounder information is not available for the entire cohort but can be obtained for a smaller subset of cases and controls. For the estimates to be equivalent (and meaningful), both the cohort analysis and the case-control analysis must estimate the same quantities as the target trial; deviations from the target trial framework may lead to the same biases as in cohort studies, including time-varying confounding and selection bias due to loss to follow-up and inclusion of prevalent users.

## Methods

**Eligibility criteria**: Age ≥30 years between January 1998 and February 2016, no history of cancer (except nonmelanoma skin cancer), no statin contraindication (hepatic impairment or myopathy), no statin prescription within the past year, LDL cholesterol <5 mmol/L, at least 1 year of up-to-standard data in a CPRD practice, and at least 1 year of potential follow-up. Baseline is defined as the first month in which all eligibility criteria are met. In the emulation, hepatic impairment was defined as a code for hepatic failure or ALT ≥120 IU/L, and myopathy as codes for muscle aches, pain, or weakness. Laboratory values measured during the past year and lifestyle factors during the past 4 years were required.

**Treatment strategies**: Two dynamic strategies: (i) initiation of any statin therapy at baseline and continuation over follow-up until the development of a contraindication (hepatic impairment or myopathy); (ii) no initiation of statin therapy over follow-up unless there is an indication (LDL cholesterol ≥5 mmol/L). Treatment was considered continuous if there was a gap of <30 days between successive prescriptions. Participants must have a primary care consultation at least once every 4 years.

**Assignment procedure**: In the target trial, individuals are randomly assigned to a strategy at baseline. In the emulation, individuals were classified according to the strategy that their data were compatible with at baseline, and baseline confounders were adjusted for to emulate randomization.

**Follow-up period**: From baseline until colorectal cancer diagnosis, death, loss to follow-up (transfer out of the practice or incomplete follow-up [4 years after the last recorded prognostic factors]), 6 years after baseline, or administrative end of follow-up (end of practice data collection or February 2016), whichever came first.

**Outcome**: Colorectal cancer incidence. Diagnoses were recorded as Read codes in primary care and ICD-10 codes in hospitals.

**Causal contrast (estimand)**: Intention-to-treat effect (being assigned to treatment initiation vs. no initiation at baseline) and per-protocol effect (adhering to assigned treatment strategies) on colorectal cancer incidence.

**Analysis plan**: Pooled logistic regression to estimate hazard ratios and standardized risk differences. Intention-to-treat analysis adjusted for baseline confounders (age, sex, BMI, smoking status, LDL cholesterol, HDL cholesterol, months since last measure of LDL/HDL cholesterol, coronary heart disease, hypertension, cerebrovascular disease, other cardiovascular disease, diabetes, antihypertensive use, aspirin use, hormone replacement therapy, oral contraceptive use, number of specialist referrals in the past 3 months). Per-protocol analysis additionally applied time-varying inverse-probability weights to adjust for time-varying confounding, with censoring at deviation from the assigned strategy. Weights truncated at the 99th percentile. Absolute risks standardized to the joint distribution of baseline covariates. 500 bootstrap samples for percentile-based 95% CIs.

**Case-control sampling**: Incidence density sampling from the assembled cohort. All colorectal cancer cases selected. 1000 controls randomly selected per case. Same pooled logistic models applied to case-control data. The odds ratio from the case-control data is an unbiased estimator of the rate ratio from the full cohort (per Miettinen 1976, ref 4).

**Deviations analysis**: The analytical approach of a previous case-control study (Poynter et al. 2005) was replicated to demonstrate how deviations from the target trial framework lead to bias. That study deviated from the target trial in four ways; three of these were sequentially implemented in the authors' own case-control analysis: (1) imposing a 3-month survival requirement from the time of selection, (2) classifying exposure by cumulative duration of statin use (≥5 vs. <5 years) after baseline, assessed through the time of selection for cases and through selection + 3 months for controls, and (3) adjusting for covariates measured at the time of selection rather than baseline. The fourth deviation — (4) including prevalent users — could not be explored, because the authors lacked complete pre-baseline statin therapy histories for some individuals in the cohort.

## Identification

The identification strategy rests on:

- **Conditional exchangeability**: Treatment groups are assumed exchangeable at baseline conditional on measured covariates (demographics, lifestyle, laboratory values, diagnoses, medications, healthcare utilization). For the per-protocol analysis, time-varying exchangeability is additionally required conditional on prior treatment and the measured covariate history (baseline values and most recent measurements).
- **Positivity** (wiki framing; the paper does not discuss positivity explicitly): All covariate strata must have a nonzero probability of being in each treatment group. The eligibility criteria exclude anyone with a statin prescription in the past year.
- **Consistency** (wiki framing): Well-defined treatment strategies ("initiation of any statin therapy" and "no initiation") — the dynamic strategies accommodate clinically warranted changes (start/stop due to indications or contraindications).
- **No interference** (wiki framing): one individual's statin use is assumed not to affect another's colorectal cancer risk.

The authors note that the case-control odds ratio is an unbiased estimator of the cohort hazard ratio; that no identification conditions are then needed beyond those of the cohort analysis is the wiki's inference. The case-control analysis must be anchored to the underlying cohort that emulates the target trial.

## Results

**Cohort**: 752 469 eligible individuals; 25 032 statin initiators, 727 437 non-initiators. Over the 6-year follow-up, 3596 individuals developed colorectal cancer.

**Case-control sample**: 3596 cases and 3 596 000 controls (1000 controls per case via incidence density sampling).

**Target trial emulation (Table 3)**:
- Intention-to-treat: HR 1.00 (95% CI: 0.87, 1.16); 6-year risk 0.8% in both groups; risk difference 0% (95% CI: -0.1%, 0.2%). Case-control OR identical: 1.00 (95% CI: 0.86, 1.16).
- Per-protocol (n = 2735 cases after censoring): HR 0.90 (95% CI: 0.71, 1.12); 6-year risk 0.8% initiators vs. 0.9% non-initiators; risk difference -0.1% (95% CI: -0.2%, 0.1%). Case-control OR 0.90 (95% CI: 0.71, 1.15).

**Deviations analysis (Table 3)**:
- Imposing a 3-month survival requirement (n = 2924 cases; still comparing treatment initiation vs. no initiation at baseline, footnote f): OR 1.02 (95% CI: 0.86, 1.20); cohort HR 1.02 (95% CI: 0.86, 1.20).
- Adding cumulative statin use ≥5 vs. <5 years classification: OR 0.55 (95% CI: 0.35, 0.87); cohort HR 0.55 (95% CI: 0.35, 0.87).
- Additionally adjusting for covariates at the time of selection: OR 0.57 (95% CI: 0.36, 0.91); cohort HR 0.57 (95% CI: 0.36, 0.91).
- Reported in the text only ("data not tabled"), both comparing ≥5 vs. <5 years of statin use: with no survival requirement, OR 0.95 (95% CI: 0.67, 1.34) (p. 1644); with the 3-month survival requirement but statin use assessed through the time of selection for both cases and controls, OR 0.84 (95% CI: 0.53, 1.34) (p. 1642).

**Mechanism of bias**: The 3-month survival requirement resulted in a loss of 672 eligible cases (18.7%), including 418 who died (11.6%), and a loss of 298 380 eligible controls (8.3%), including 13 047 who died (0.4%). Among individuals who remained alive and under follow-up 3 months after selection, a slightly lower proportion of cases was classified as having ≥5 years of statin use compared with the distribution at the time of selection (0.6% vs. 1.0%), and 6847 surviving controls were re-classified as having ≥5 years of statin use when assessed through selection + 3 months. These small absolute shifts in treatment classification (slight depletion of cases and enrichment of controls for ≥5 years of statin use) are responsible for the large shifts on the odds ratio (multiplicative) scale. In the Discussion the authors name two deviations that "appeared to drive the biased estimates in this particular application: (i) the requirement for cases and controls to survive for 3 additional months and (ii) the assessment of treatment duration over a longer time period for controls compared with cases" (p. 1644).

**All-cause mortality (secondary analysis, Table S3)**: Emulating a target trial of statins and all-cause mortality (with additional eligibility criteria of no cardiovascular disease at baseline, increased cardiovascular risk defined as LDL cholesterol ≥3.4 mmol/L (p. 1641; the footnote of Table S3 prints ">3.4"), up to 10 years of follow-up), the intention-to-treat HR was 0.87 (95% CI: 0.79, 0.95), close to the meta-analysis of randomized trials (risk ratio 0.86, 95% CI: 0.80, 0.93). This estimate progressively decreased (became more protective) when the analytical flaws were applied: 3-month survival requirement (which resulted in a loss of controls, not cases) OR 0.86 (95% CI: 0.79, 0.94), adding ≥5 vs. <5 years classification OR 0.82 (95% CI: 0.75, 0.91), additionally adjusting for covariates at selection OR 0.80 (95% CI: 0.72, 0.89).

**Sensitivity analyses**: Hazard ratios were identical when additionally adjusting for cancer screening in the past year. Hazard ratios were similar when only adjusting for age (ITT HR 1.03, 95% CI: 0.89, 1.19; per-protocol HR 0.97, 95% CI: 0.80, 1.20). A 6-month survival requirement yielded stronger inverse associations (Table S2): imposing the 6-month survival requirement alone yielded OR 1.02 (95% CI: 0.86, 1.21), adding ≥5 vs. <5 years yielded OR 0.35 (95% CI: 0.20, 0.62), additionally adjusting for covariates at selection yielded OR 0.37 (95% CI: 0.21, 0.65).

## Figures

### Figure 1 (p. 1642)
![Figure 1](../source-figures/dickerman-2020-case-control-statins-colorectal/curated/fig-01-page-6.png)

Flowchart for selection of eligible individuals from CALIBER when emulating a target trial of statin therapy and colorectal cancer risk, 1999-2016. Shows 2 978 424 individuals aged ≥30 → exclusions → 752 469 eligible → 25 032 initiators (1563 died, 2570 transferred out, 7235 incomplete follow-up, 187 colorectal cancers, 13 477 colorectal cancer-free at end) and 727 437 non-initiators (27 489 died, 77 234 transferred out, 288 272 incomplete follow-up, 3409 colorectal cancers, 331 033 colorectal cancer-free at end).

*Figure from Dickerman et al. (2020), [original source](https://doi.org/10.1093/ije/dyaa144). © its authors or publisher; not covered by this repository's licence.*

### Figure 2 (p. 1645)
![Figure 2](../source-figures/dickerman-2020-case-control-statins-colorectal/curated/fig-02-page-9.png)

Distribution of statin exposure among cases and controls under no survival requirement (A) and a 3-month survival requirement (B) from the time of selection, and proportions of individuals lost to various causes (C). Panel A: Cases — ≥5 years statin use 35, <5 years 3561, total 3596; Controls — ≥5 years 20 150, <5 years 3 575 850, total 3 596 000. Panel B: Cases — ≥5 years 19, <5 years 2905, total 2924; Controls — ≥5 years 20 116, <5 years 3 277 504, total 3 297 620.

*Figure from Dickerman et al. (2020), [original source](https://doi.org/10.1093/ije/dyaa144). © its authors or publisher; not covered by this repository's licence.*

**Table 1** (pp. 1640-1641): Specification and emulation of a target trial of statin therapy and colorectal cancer risk using observational data from linked electronic health records accessed through the CALIBER resource (7-component protocol comparison: target trial specification vs. cohort analysis vs. case-control analysis).

**Table 2** (p. 1643): Baseline characteristics of eligible individuals in the cohort analysis and selected individuals in the case-control analysis when emulating a target trial of statin therapy and colorectal cancer risk, CALIBER, 1999-2015 (footnote a: baseline ranges from January 1999 to February 2015).

**Table 3** (p. 1644): Estimated risk of colorectal cancer comparing statin therapy with no statin therapy, CALIBER, 1999-2016.

**Table S1** (Supplement): Covariates used when emulating a target trial of statin therapy and colorectal cancer.

**Table S2** (Supplement): Sensitivity analysis imposing a 6-month survival requirement from the time of selection.

**Table S3** (Supplement): Estimated risk of all-cause mortality comparing statin therapy with no statin therapy.

## Limitations

The authors acknowledge the following limitations:

- Reliance on diagnosis codes and prescription records, which may contribute to measurement error and residual confounding (though previous validation studies confirmed a high proportion of recorded cancers at 95% and other diagnoses in the CPRD database).
- Among other deviations from the target trial that may, in general, matter: comparing cumulative duration of treatment above vs. below a certain threshold (e.g., ≥5 vs. <5 years) does not capture information on the precise timing, duration, or reasons for switching treatment, which may be important for risk.
- The study was unable to use pre-baseline statin therapy to quantify total duration of use because of incomplete pre-baseline histories for some individuals, and therefore could not explore the deviation of including prevalent users.
- Adjustment for variables measured at or after the time of selection will not appropriately adjust for confounding and may induce selection bias (though in this particular application it had little impact possibly because, as suggested by the similarity between age- and fully-adjusted estimates, the adjustment variables were not strong predictors of the outcome regardless of when they were measured).
- Failure to adjust for loss to follow-up may result in selection bias if remaining uncensored depends on treatment history and risk factors (though estimates were similar when additionally applying IPW for censoring due to loss to follow-up in this application).

## Connections

- [src-dickerman-2020-counterfactual-prediction](src-dickerman-2020-counterfactual-prediction.md) — separate Dickerman & Hernán (2020) commentary on counterfactual prediction (same first author). The statins-and-cancer CPRD cohort companion is Dickerman et al. 2019, *Nat Med* (this paper's ref 13), now ingested as [src-dickerman-2019-avoidable-flaws-statins-cancer](src-dickerman-2019-avoidable-flaws-statins-cancer.md).
- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) (depends-on) — the foundational Hernán & Robins (2016) framework for emulating a target trial using observational data, which this paper extends to case-control designs
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) — later Hernán (2022) framework paper on target trial emulation
- [src-hansford-2023-reporting-observational-studies-emulating-rcts](src-hansford-2023-reporting-observational-studies-emulating-rcts.md) — systematic review of reporting in observational studies explicitly aiming to emulate randomized trials
- [src-hernan-2020-what-if-ch22-target-trial-emulation](src-hernan-2020-what-if-ch22-target-trial-emulation.md) (depends-on) — What If Ch 22 on target trial emulation (the textbook treatment of the framework this paper operationalizes)
- [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) (uses) — What If Ch 12 on IP weighting, the g-method used for per-protocol analysis in this paper
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) — What If Ch 8 on selection bias, directly relevant to the paper's demonstration that deviations from the target trial in case-control analyses lead to bias
- [src-pearce-2023-tte-gold-standard-observational-studies](src-pearce-2023-tte-gold-standard-observational-studies.md) — Pearce (2023) argues that TTE cannot be universally adopted as the gold standard for observational studies
- [src-cashin-2025-target-statement-transparent-reporting-tte](src-cashin-2025-target-statement-transparent-reporting-tte.md) — TARGET statement for transparent reporting of TTE studies

## Common confusions

- **ITT vs Per-protocol** (Disambiguation Dictionary): This paper explicitly estimates both the intention-to-treat effect (analysis preserves baseline assignment regardless of adherence) and the per-protocol effect (censors individuals when they deviate from their assigned strategy, with IPW adjustment for time-varying confounding). The paper shows that a previous case-control approach that classified exposure by cumulative duration of statin use (≥5 vs. <5 years) through the time of diagnosis for cases but through post-selection for controls corresponds to neither the ITT analysis nor the per-protocol analysis.

- **Identification vs Estimation** (Disambiguation Dictionary): The paper illustrates the identification-estimation distinction in the context of case-control studies. The paper states that if the cohort analysis correctly estimates the hazard ratios from the target trial, the case-control analysis does too, so the case-control design is an efficient sampling strategy for estimation, not a different identification framework; mapping this onto named identification conditions (exchangeability, positivity, consistency) is the wiki's inference. The paper treats the deviations from the target trial (survival requirements, differential exposure assessment windows) as departures that lead to bias, and notes that the cumulative-duration contrast corresponds to neither the intention-to-treat nor the per-protocol analysis; the prevalent-user deviation could not be explored in its data.

- **Confounding vs Selection bias** (Disambiguation Dictionary): The paper calls it a common misconception that case-control analyses are immune to biases such as time-varying confounding and selection bias (p. 1643). Two deviations together, the 3-month survival requirement (which depleted cases for ≥5 years of statin use) and the longer treatment-assessment window for controls (which enriched controls for ≥5 years of statin use), led to small shifts in treatment classification; reading these shifts as selection bias rather than confounding is the wiki's inference. Including prevalent users may contribute to selection bias due to the selection of individuals who received pre-baseline treatment for some time and remained at risk and under follow-up at baseline; the authors were unable to explore this deviation in their data.

## Quotes

> "like any study that attempts to emulate a target trial, case-control designs generally require an explicit definition of the start of follow-up (time zero) as well as data on time-varying treatments and time-varying confounders from the start of follow-up." (p. 1638)

> "for these estimates to be equivalent (and meaningful), both the cohort analysis and the case-control analysis must estimate the same quantities as the target trial." (p. 1638)

> "a failure to anchor this to an underlying cohort study that explicitly emulates a target trial contributes to two common misconceptions about case-control analyses: (i) that they are immune to many of the biases that afflict cohort analyses, such as time-varying confounding and selection bias due to loss to follow-up and the inclusion of prevalent users, and (ii) that they do not require complete treatment and confounder history for cases and controls." (p. 1643)

> "These small shifts in absolute proportions (slight depletion of cases and enrichment of controls for ≥5 years of statin use) are responsible for the large shifts on the odds ratio (multiplicative) scale." (p. 1642)

> "our findings suggest that flaws in case-control analyses can be mapped to decisions in a cohort analysis which would lead to bias, particularly on the multiplicative scale." (p. 1645)

## Personal Notes

_(user reflection space — not AI-written)_

## Open Questions

- How would the results differ if matching (rather than inverse-probability weighting) were used for confounding adjustment in the case-control design?
- Can this approach be extended to nested case-control designs with exposure-based sampling (where controls are selected based on exposure status rather than from the full risk set)?
- What is the minimum number of controls per case needed to achieve adequate precision when emulating a target trial in case-control designs?
- How does the prevalence of treatment switching affect the relative magnitude of bias from the deviations identified in this paper?
- The paper was unable to explore the deviation of including prevalent users — how large might this additional source of bias be in the statins-colorectal cancer context?

## Wiki Log

- 2026-06-22 — Cross-model re-verify (option-B concurrent-batch re-pass; `/cross-verify`, verifier codex(gpt-5.5)). §Methods Deviations analysis corrected: the source identified **four** Poynter-study deviations but implemented only **three** in the authors' own case-control analysis (3-month survival requirement; cumulative-duration exposure classification; covariates at time of selection); the fourth — including prevalent users — **could not be explored** because complete pre-baseline statin therapy histories were unavailable for some individuals. The wiki had said all four were "sequentially implemented", contradicting its own §Limitations note (source pp.1641, 1645). Round-2 reconverged (CLEAN). Report: `_meta/audit-reports/2026-06-22-reverify-b-option-b.md`. Stays `ai-verified`.
- 2026-06-23 [hardening-sweep]: H1 inward-hardening ADR-0009 3-finder sweep (red-line 2 main-agent independent re-verification vs raw PDF extract). **0 finder candidates → swept clean**; no change, no stale-reverify. Consolidated report `_meta/audit-reports/2026-06-23-hardening-sweep-h1-consolidated-clean.md`. Stays `ai-verified`.
