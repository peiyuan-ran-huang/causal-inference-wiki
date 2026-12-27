---
title: "Avoidable flaws in observational analyses: an application to statins and cancer"
type: source
tags:
  - TTE
  - target-trial-emulation
  - sequential-trials
  - ITT
  - per-protocol
  - immortal-time-bias
  - prevalent-user-bias
  - time-zero
  - IPW
  - pooled-logistic-regression
  - dynamic-strategies
  - statins
  - cancer
  - EHR
  - CPRD
  - CALIBER
created: 2026-10-06
last_updated: 2026-11-10
status: cross-verified
sources:
  - dickerman2019avoidableflawsobservational
citation_key: dickerman2019avoidableflawsobservational
study_design: TTE
doi: 10.1038/s41591-019-0597-x
paradigm: Robins
estimand: [ITT, per-protocol]
drafted_by: claude(claude-opus-5-5)
audit_scope: facts-only
audited_on: 2026-10-12
audited_by: CI-wiki-audit-v0.21
cross_model_verified_by: codex(gpt-6.1-sol)
cross_model_verified_on: 2026-11-10
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-11-10 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1038/s41591-019-0597-x](https://doi.org/10.1038/s41591-019-0597-x)

# Avoidable flaws in observational analyses: an application to statins and cancer

Dickerman BA, García-Albéniz X, Logan RW, Denaxas S, Hernán MA. *Nat Med* 2019;25:1601–1606 (Analysis; received 16 June 2019, accepted 28 August 2019, published online 7 October 2019). This page uses the main article (printed pp. 1601–1606 = PDF pp. 1–6), the Methods (PDF pp. 7–8, unpaginated) and Extended Data Figs. 1–8 (PDF pp. 10–17). The Nature Research Reporting Summary bound into the PDF (pp. 18–19) was not used. The supplement file in `raw/` (`… - Suppl.docx`) holds only the eight Extended Data figure images, the same as PDF pp. 10–17.

## TL;DR

Many observational studies reported that statin users had much lower cancer risk than non-users, while meta-analyses of randomized trials suggest no effect. The authors argue the discrepancy comes from avoidable design flaws rather than lack of randomization. Using UK primary-care records (CPRD via CALIBER) of 733,804 adults, they specify and emulate a target trial of statins and cancer: the observational analogs of the intention-to-treat and per-protocol 10-yr cancer-free survival differences were −0.5% (95% CI −1.0%, 0.0%) and −0.3% (95% CI −1.5%, 0.5%). Replicating a previous study's approach in the same data (classifying people by observed duration of statin use during follow-up, and including prevalent users) gave hazard ratios of 0.22 and 0.23 for total cancer. A parallel target trial for type 2 diabetes gave an intention-to-treat HR of 1.11 (0.98, 1.25), close to the trial benchmark of 1.09 (abstract, pp. 1601–1603).

## Background

Randomized trials are preferred to evaluate benefit–risk but may not be feasible or timely, especially for long-term effects or subgroups; large healthcare databases fuel a debate on whether real-world data can play a role, e.g. the FDA's Real-World Evidence Program (p. 1601, refs 1–6). The debate has centred on confounding from non-random treatment assignment; "this emphasis on confounding often blinds critics to other fundamental, and ubiquitous, flaws in the analyses of observational data, which can result in substantial selection bias and immortal time bias", flaws that, unlike lack of randomization, "can be easily prevented by designing the observational analysis to explicitly emulate a (hypothetical) pragmatic target trial" (p. 1601, ref 7).

Many observational studies reported lower cancer risk in statin users (refs 8–19), some by 50–65% (refs 9, 12, 15), whereas analyses of randomized trials suggested no effect on cancer incidence (refs 20, 21). Critics attributed the observational results to confounding (refs 22, 23), but "confounding is unlikely to explain strong associations between a treatment (statin) and an outcome (cancer) that was not an intended effect of the treatment" (p. 1601, ref 24).

The paper has four steps (pp. 1601–1602): specify a target trial of statins and cancer in adults with LDL cholesterol below 5 mmol/L; emulate it in a large observational database; replicate in the same data the approach of a previous study that reported a much lower cancer risk in statin users (ref 12, Khurana et al. 2007); and repeat the exercise for type 2 diabetes, whose intention-to-treat effect is known from trials (odds ratio 1.09, 95% CI 1.02, 1.17; ref 25).

## Methods

**Target trial and its emulation (Table 1, p. 1602; Methods, PDF p. 7):**

- *Eligibility criteria.* Age ≥30 between 1 January 1998 and 29 February 2016; no history of cancer (except non-melanoma skin cancer); no statin contraindication (hepatic impairment or myopathy); no statin prescription within the past year; LDL cholesterol <5 mmol/L; at least 1 yr of up-to-standard data in a CPRD practice; at least 1 yr of potential follow-up. Baseline is the first month in which all criteria are met. Emulation: the same, with hepatic impairment defined as a code for hepatic failure or ALT ≥120 IU/L and myopathy as codes for muscle aches, pain or weakness, and requiring lab values measured in the past year and lifestyle factors in the past 4 yr.
- *Treatment strategies.* Dynamic strategies: (1) initiate any statin at baseline and continue until a contraindication develops; (2) no statin initiation unless an indication develops (LDL cholesterol ≥5 mmol/L). Patients and physicians decide on starting, stopping or switching when clinically warranted; a primary-care consultation at least every 4 yr. Emulation: initiation is the first prescription date; discontinuation from daily dose and quantity of pills; treatment continuous if there was a gap of less than 30 d between successive prescriptions.
- *Treatment assignment.* Random at baseline, unblinded. Emulation: "We classified individuals according to the strategy that their data were compatible with at baseline and attempted to emulate randomization by adjusting for baseline confounders" (age, sex, BMI, smoking, LDL and HDL cholesterol and time since their last measurement, coronary heart disease, hypertension, cerebrovascular disease, other cardiovascular disease, diabetes, antihypertensive and aspirin use, hormone-replacement therapy and oral contraceptives for breast and colorectal cancer, and number of referrals in the past 3 months).
- *Outcomes.* Total cancer and seven site-specific invasive cancers: female breast, colorectal, hematological (leukemia, lymphoma), melanoma, lung (non-small cell), prostate, urothelial. Recorded as Read terms in primary care; previous validation confirmed a high proportion (95%) of recorded cancers (ref 33).
- *Follow-up.* From baseline to the month of first cancer diagnosis, death, loss to follow-up (transfer out, or 4 yr after the last recorded confounder values), 10 yr after baseline, or administrative end (end of practice data collection or 29 February 2016).
- *Causal contrasts (estimands).* The intention-to-treat effect of being assigned to statin initiation vs no initiation at baseline, and the per-protocol effect of initiation and continuation unless contraindicated vs no initiation unless indicated. Emulation: their observational analogs.
- *Statistical analysis.* Pooled logistic regression for HRs and standardized survival curves; per-protocol analysis by censoring at deviation and IP weighting; subgroups by baseline age (<70 vs ≥70 yr), sex and coronary heart disease.

**Sequential emulation (Methods, PDF pp. 7–8).** The target trial was emulated as "a series of trials starting at each of the 194 months between January 1999 and February 2015, such that each individual may participate in multiple trials", which "is more statistically efficient than choosing just one of those times as time zero" (ref 44, García-Albéniz et al. 2017). One pooled logistic model covers all 194 trials, with a time-varying intercept in baseline month and follow-up month (linear and quadratic terms) and the baseline covariates; the odds ratio approximates a Cox HR given a low monthly risk (ref 38).

**Per-protocol analysis (Methods, PDF pp. 7–8).** Initiators are censored when they stop statins in the absence of a contraindication, non-initiators when they start in the absence of an indication. Time-varying nonstabilized IP weights adjust for time-varying confounding of adherence (ref 39); the denominator models are fitted separately for those untreated and treated in the previous month, using baseline covariates and their most recent values (plus an indicator for cancer at another site in site-specific analyses). Because a 30-d gap after the end of a prescription was allowed, the first person-month after initiation is excluded from the weight models (the probability of treatment in that period was 1). People who stop because of a contraindication or start because of an indication are not censored, and their weights stay constant from then on. Weights were truncated at the 99th percentile.

**Absolute risks and inference.** Pooled logistic models with a treatment-by-time product term give 10-yr cancer-free survival under each strategy, standardized to the joint baseline-covariate distribution. Percentile-based 95% CIs for survival differences from 500 nonparametric bootstrap samples, including all initiators and, for computational efficiency, a random 10% of non-initiators; robust variances for "conservative" HR CIs (PDF p. 7). SAS 9.4.

**Sensitivity analyses (PDF p. 7).** (1) 60-d instead of 30-d maximum gap; (2) additional adjustment for physical activity, alcohol, family history of cancer, practice region, influenza vaccination and cancer screening in the past year; (3) ever-diagnosis of cardiovascular disease and diabetes carried forward; (4) weights truncated at the 99.5th percentile; (5) additional weights for censoring due to loss to follow-up.

**Replication of previous analyses (p. 1603; PDF pp. 7–8).** The previous study (ref 12) reported an odds ratio for lung cancer of 0.23 (95% CI 0.20, 0.26) for long-term statin users (>4 yr) vs non-users. It deviated from its target trial in two ways: classifying individuals by observed duration of statin use during follow-up ("using postbaseline information to assign baseline treatment status") and including prevalent users (without counting pre-baseline use towards duration). The authors implemented these deviations sequentially in their own data: first, initiators = statin use for >4 yr during follow-up and non-initiators = never users; second, additionally removing the eligibility criteria of no statin prescription in the past year and LDL <5 mmol/L; unweighted pooled logistic models adjusted for baseline and time-varying covariates.

**Statins and type 2 diabetes (p. 1603; PDF p. 8).** Same data with an additional eligibility criterion of no history of diabetes; the analytic flaws were also replicated. For diabetes "We emulated a single target trial rather than a sequence of trials", with bootstrap CIs (Extended Data Fig. 7 footnote, PDF p. 16).

## Identification

The emulation assumes the two groups "were exchangeable at baseline, conditional on the covariates in Table 2" (p. 1602). For the intention-to-treat HR: "Under the assumptions of no unmeasured confounding given the included covariates and a low monthly risk of the outcome within levels of those covariates", the exponentiated treatment coefficient "validly estimates the intention-to-treat hazard ratio (averaged over follow-up) that would be seen in a target trial with a similar adherence pattern as the CPRD data" (PDF p. 8). The per-protocol HR additionally needs adjustment for time-varying confounders, by nonstabilized IP weights that create "a pseudo-population in which treatment is independent of the measured confounders at all time points" (PDF p. 8).

The authors expect little confounding by indication here: "Because not much confounding by indication is expected for cancer outcomes, estimating the effect of statins on cancer seems a suitable aim for a study based on real-world data" (p. 1605).

The central design argument is time-zero alignment: "A basic tenet of any trial, including a target trial emulated using observational data, is the alignment of eligibility and treatment assignment with time zero of follow-up (baseline)" (p. 1603, ref 7). The protective estimate from classifying people by observed duration of use during follow-up is "likely the result of immortal time bias because classification as a long-term user necessitates having survived without cancer and having remained under follow-up for a long time"; including prevalent users "may contribute to selection bias owing to the selection of individuals who received treatment for some time before baseline and remained at risk and under follow-up at baseline" (pp. 1603–1604, refs 7, 28). Explicitly specifying the protocol and its emulation "ensures synchronization of eligibility and treatment assignment with time zero, and therefore prevents these biases" (p. 1605).

## Results

**Population (p. 1603; Fig. 1; Table 2).** 2,978,424 individuals aged ≥30 between 1988 and 2016; 733,804 eligible individuals and 13,110,711 baseline person-months; 187,630 initiator person-trials (133,188 unique individuals) and 12,923,081 non-initiator person-trials (714,442 individuals); counts do not sum to 733,804 because some individuals contributed to both groups in different trials. Initiators were on average older (64.1 (SD 11.7) vs 59.3 (13.8) yr), less often female (45% vs 54%), with more diabetes (28% vs 11%), antihypertensive use (62% vs 38%) and aspirin use (28% vs 9%) (Table 2, text layer). Over the 10-yr follow-up (mean 4 yr), 28,408 individuals developed cancer: 4,287 female breast, 3,091 colorectal, 2,770 hematological, 1,302 melanoma, 2,993 lung, 4,486 prostate, 1,615 urothelial.

**Table 3, transcribed from the page render (p. 1604).** Number of incident cancers (initiators / non-initiators), estimated 10-yr standardized cancer-free survival difference (%), and HR.

| Outcome | Initiators | Non-initiators | 10-yr survival difference, % (95% CI) | HR (95% CI) |
|---|---|---|---|---|
| *Intention-to-treat* | | | | |
| Total cancer | 8,001 | 27,181 | −0.5 (−1.0, 0.0) | 1.02 (0.99, 1.05) |
| Breast, female | 859 | 4,166 | −0.1 (−0.5, 0.3) | 1.00 (0.92, 1.09) |
| Colorectal | 893 | 2,958 | −0.1 (−0.3, 0.1) | 1.04 (0.95, 1.13) |
| Hematological | 761 | 2,657 | 0.0 (−0.2, 0.2) | 0.96 (0.88, 1.06) |
| Melanoma | 338 | 1,250 | −0.1 (−0.2, 0.1) | 1.06 (0.93, 1.20) |
| Lung (non-small-cell) | 1,021 | 2,826 | −0.1 (−0.3, 0.1) | 1.08 (0.99, 1.17) |
| Prostate | 1,344 | 4,263 | −0.3 (−0.7, 0.3) | 1.02 (0.95, 1.09) |
| Urothelial | 564 | 1,522 | 0.0 (−0.2, 0.1) | 1.09 (0.98, 1.21) |
| *Per-protocol* | | | | |
| Total cancer | 5,834 | 20,626 | −0.3 (−1.5, 0.5) | 1.01 (0.96, 1.06) |
| Breast, female | 603 | 3,465 | 0.0 (−0.7, 0.7) | 0.97 (0.85, 1.11) |
| Colorectal | 643 | 2,224 | 0.0 (−0.4, 0.3) | 1.00 (0.86, 1.16) |
| Hematological | 543 | 2,035 | 0.3 (−0.1, 0.6) | 0.84 (0.71, 1.00) |
| Melanoma | 253 | 978 | −0.1 (−0.2, 0.2) | 1.16 (0.88, 1.53) |
| Lung (non-small-cell) | 723 | 1,996 | −0.3 (−0.7, 0.1) | 1.13 (0.96, 1.32) |
| Prostate | 993 | 3,179 | −0.3 (−1.2, 0.9) | 0.98 (0.85, 1.13) |
| Urothelial | 414 | 1,059 | 0.1 (−0.3, 0.3) | 1.13 (0.91, 1.41) |

Footnotes: adjusted for the baseline covariates listed under Methods (breast and colorectal additionally for hormone replacement therapy and oral contraceptives); survival differences standardized to the joint baseline-covariate distribution; event counts in the two groups do not sum to the total because some individuals were events in both groups in different trials. Intention-to-treat compares initiation vs no initiation at baseline; per-protocol compares initiation and continuation unless contraindicated with no initiation unless indicated.

The text summarises the site-specific ITT differences as ranging "from −0.3% to 0.0%" and the per-protocol ones "from −0.3% to 0.3%"; cancer-free survival curves "almost overlapped" (Fig. 2); estimates for total cancer were similar by age, sex and coronary heart disease status (Extended Data Fig. 1) and under the sensitivity analyses (Extended Data Figs. 2–6) (p. 1603). Extended Data Figs. 1–6 are not transcribed here.

**Replicating previous analyses (p. 1603; Extended Data Fig. 7, PDF p. 16).** Total cancer, >4-yr statin users vs never-users classified by observed duration during follow-up: HR 0.22 (95% CI 0.21, 0.23); additionally including prevalent users: 0.23 (0.22, 0.24); versus 1.02 (ITT) and 1.01 (per-protocol) under the target trial approach. Lung cancer: 0.26 (0.23, 0.30) and 0.27 (0.25, 0.29). Extended Data Fig. 7 (render checked) shows the HR falling as observed duration rises, excluding prevalent users:

| Outcome | Target trial, ITT HR | 0 mo | >0–6 | >6–12 | >12–24 | >24–48 | >48 |
|---|---|---|---|---|---|---|---|
| Total cancer | 1.02 (0.99, 1.05) | 1 | 1.00 (0.95, 1.05) | 0.92 (0.87, 0.98) | 0.88 (0.84, 0.93) | 0.58 (0.56, 0.61) | 0.22 (0.21, 0.23) |
| Type 2 diabetes | 1.11 (0.98, 1.25) | 1 | 1.45 (1.38, 1.52) | 1.07 (1.01, 1.14) | 1.04 (0.99, 1.09) | 0.59 (0.56, 0.62) | 0.19 (0.18, 0.20) |

**Diabetes (p. 1603).** Target-trial ITT HR 1.11 (95% CI 0.98, 1.25), "close to the 1.09 estimate from a meta-analysis of randomized trials"; misclassifying by observed duration (>4 yr vs 0 yr) gave an HR of 0.2 (Extended Data Fig. 7, which prints 0.19).

**Discussion (pp. 1603–1605).** "[W]e found little indication that statin therapy influences cancer incidence", consistent with meta-analyses of randomized trials; mimicking previous analyses gave "apparently protective estimates for cancer of an implausible magnitude". The additional inclusion of prevalent users had "a small influence on this estimate", the lung-cancer hazard ratio of 0.26 (pp. 1603–1604), "possibly because, as in the particular study whose analysis we replicated, pre-baseline statin use was not counted toward treatment duration". The authors cite the hormone-therapy example, where an emulation of the trial yielded intention-to-treat estimates similar to the trial's, "suggesting that the discrepancies were largely due to different analytic approaches rather than unmeasured confounding" (p. 1605, refs 29–32).

## Figures

### Fig. 1 (page 4)
![Fig. 1](../source-figures/dickerman-2019-avoidable-flaws-statins-cancer/raw/fig-05-page-4.png)

*Fig. 1 | Flowchart for selection of eligible individuals from CALIBER for emulating a target trial of statin therapy and cancer risk (1999–2016). Numbers in parentheses represent unique individuals in each group. The presented counts of initiators and non-initiators do not sum to the total number of eligible individuals because some eligible individuals contributed to both groups in different nested emulated trials. Source: Dickerman, García-Albéniz, Logan, Denaxas & Hernán (2019), Nat Med 25:1601–1606, doi:10.1038/s41591-019-0597-x, p. 1604.*

*Figure from Dickerman et al. (2019), [original source](https://doi.org/10.1038/s41591-019-0597-x). © its authors or publisher; not covered by this repository's licence.*

### Fig. 2 (page 5)
![Fig. 2](../source-figures/dickerman-2019-avoidable-flaws-statins-cancer/raw/fig-07-page-5.png)

*Fig. 2 | Standardized cancer-free survival curves comparing statin therapy with no statin therapy, CALIBER, 1999–2016. Observational analog to an intention-to-treat analysis (a) and per-protocol analysis (b). Source: Dickerman, García-Albéniz, Logan, Denaxas & Hernán (2019), Nat Med 25:1601–1606, doi:10.1038/s41591-019-0597-x, p. 1605.*

*Figure from Dickerman et al. (2019), [original source](https://doi.org/10.1038/s41591-019-0597-x). © its authors or publisher; not covered by this repository's licence.*

<!-- Page numbering: each heading's "(page N)" is the manifest page_no, i.e. the PDF page index; captions and body locators use the printed page on PDF pp. 1-6 (1601-1606) and the PDF index elsewhere (Methods PDF pp. 7-8, references p. 9, Extended Data PDF pp. 10-17, Reporting Summary pp. 18-19). Docling ground truth (raw/) holds 14 crops, of which only two are figures: fig-05 is Fig. 1 (the manifest's Tier-3 page-adjacency label calls it "Table 3") and fig-07 is Fig. 2 (manifest label "Fig. 2", Tier 3 "reused"). The other 12 are page furniture, preserved in raw/ and excluded from this view: the red "ANALYSIS" running-header tab (fig-03, fig-04, fig-06, fig-08, fig-09, fig-10, fig-11, fig-12, fig-13; several carry Tier-3 labels such as "Table 1", "Fig. 2", "Fig. 6", "Fig. 8" by page adjacency), the "nature research" logo of the Reporting Summary (fig-14), and two page-1 items (fig-01, fig-02). Extended Data Figs. 1-8 (PDF pp. 10-17) are table-like images that Docling did not crop; they are not in this view. Extended Data Fig. 7 was read from the PDF p. 16 render and is transcribed in ## Results. Table 3 transcribed from the PDF p. 4 render (the layout text layer scrambles its rows); Table 2 values cited from the text layer. Figure-label inventory: 10 figure labels (Figs. 1-2, Extended Data Figs. 1-8) and 3 table labels in the text layer; 2 of 10 figures extracted (count mismatch from the 8 Extended Data images). The supplement .docx holds the same 8 Extended Data images. -->

## Limitations

As stated by the authors (p. 1605):

- Individuals are not randomly assigned, which may result in confounded estimates; successful emulation of randomization needs adjustment for all baseline confounders.
- Reliance on prescription records and diagnosis codes, which "may contribute to measurement error and residual confounding", although validation studies confirm a high proportion of recorded cancers (95%) and other diagnoses (refs 33, 34).
- Subtypes of site-specific cancers could not be assessed, so the previously reported inverse association between statins and advanced, but not total, prostate cancer (relative risk 0.77, 95% CI 0.64, 0.93; ref 35) could not be studied. However, prostate cancers are expected to be more advanced at diagnosis in the UK than in the US given the absence of a national UK screening programme (ref 36).
- CPRD does not capture over-the-counter low-dose statins (available since 2004); one study found only 0.7% of a nationally representative sample used them, 72% of whom also used prescribed statins, so misclassification of non-initiators "is therefore expected to be minimal" (ref 37).
- "Though obtaining better effect estimates from observational data is not necessarily helpful when effect estimates from randomized trials are available", such analyses guide causal analysis of observational data where trials are not yet, or will not be, available.

## Connections

- [target-trial-emulation](../methods/target-trial-emulation.md) (uses): the paper's four-step approach is an explicit target trial specification and emulation (Table 1).
- [src-danaei-2013-observational-emulation-statin-trials-chd](src-danaei-2013-observational-emulation-statin-trials-chd.md): the earlier THIN emulation of statin trials for CHD by the same group, with monthly sequential trials and a current-vs-never-users comparison; not cited by this paper.
- [src-dickerman-2020-case-control-statins-colorectal](src-dickerman-2020-case-control-statins-colorectal.md): the same group's case-control emulation of statins and colorectal cancer in the same data source.
- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md): this paper's ref 1.
- [src-hernan-2025-structural-description-immortal-time-biases](src-hernan-2025-structural-description-immortal-time-biases.md) / [src-fu-2026-time-zero-alignment-target-trial](src-fu-2026-time-zero-alignment-target-trial.md): later vault pages on immortal time and time-zero alignment, the flaws this paper replicates; not cited by this paper.
- [src-caniglia-2023-sequence-target-trials-immortal-time](src-caniglia-2023-sequence-target-trials-immortal-time.md): a sequence of target trials to avoid immortal time bias; not cited by this paper.
- [intention-to-treat](../estimands/intention-to-treat.md) / [per-protocol](../estimands/per-protocol.md) / [itt-vs-per-protocol](../comparisons/itt-vs-per-protocol.md): the two causal contrasts.
- [ip-weighting](../methods/ip-weighting.md) (uses): nonstabilized time-varying IP weights for the per-protocol analysis.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes): exchangeability at baseline conditional on the Table 2 covariates.
- [selection-bias](../concepts/selection-bias.md): prevalent-user inclusion as selection bias.

## Common confusions

- **Immortal time bias vs confounding**: the paper attributes the "striking so-called protective estimate" ("hazard ratio for lung cancer: 0.26, 95% CI 0.23, 0.30") to classifying individuals "on the basis of observed treatment duration over follow-up", which "is likely the result of immortal time bias" (p. 1603), whereas "[t]he additional inclusion of prevalent users had a small influence on this estimate" (pp. 1603–1604); it holds that "confounding is unlikely to explain strong associations between a treatment (statin) and an outcome (cancer) that was not an intended effect of the treatment" (p. 1601).
- **Intention-to-treat vs per-protocol in an emulation**: both are "observational analogs"; the per-protocol strategies here are dynamic (continue unless contraindicated, do not start unless indicated), so participants who stop statins because of a contraindication or start statins because of an indication are not censored.
- **Person-trials vs unique individuals**: 187,630 initiators and 12,923,081 non-initiators are person-trial counts; unique individuals are 133,188 and 714,442.
- **The replicated study's odds ratio vs this paper's hazard ratios**: the earlier lung-cancer estimate (0.23) is an odds ratio from a case-control study; the replications here are hazard ratios.
- **Sequence of trials (cancer) vs single trial (diabetes)**: the diabetes emulation used a single target trial, per the Extended Data Fig. 7 footnote.

## Quotes

> Although such discrepancies are often attributed to a lack of randomization in the observational studies, they might be explained by flaws that can be avoided by explicitly emulating a target trial (the randomized trial that would answer the question of interest). (Abstract, p. 1601)

> However, confounding is unlikely to explain strong associations between a treatment (statin) and an outcome (cancer) that was not an intended effect of the treatment. (p. 1601)

> A basic tenet of any trial, including a target trial emulated using observational data, is the alignment of eligibility and treatment assignment with time zero of follow-up (baseline). (p. 1603)

> The former flaw resulted in a striking so-called protective estimate (hazard ratio for lung cancer: 0.26, 95% CI 0.23, 0.30), as in the previously published study (odds ratio: 0.23, 95% CI 0.20, 0.26), which is likely the result of immortal time bias because classification as a long-term user necessitates having survived without cancer and having remained under follow-up for a long time. (p. 1603)

> In summary, our findings suggest that statin therapy does not influence cancer incidence and that explicitly emulating a target trial helped us reduce the discrepancies between the effect estimates from observational analyses and randomized trials. (p. 1605)

## Open Questions

- The diabetes emulation used a single target trial while the cancer emulation used 194 monthly trials; would the diabetes ITT estimate change under the sequential design?
- The non-initiator group was subsampled to 10% for the bootstrap; how does this interact with the per-protocol CI being much wider than the ITT CI for total cancer?
- Including prevalent users barely changed the replicated estimate here, possibly because pre-baseline use was not counted towards duration; how large would the prevalent-user contribution be if it were?

## Personal Notes

<!-- User's reflection zone. AI does not read or write this section (Convention 7). -->

<!--
## __ingest_review

Tier 1 light review (2026-10-06, drafted_by claude(claude-opus-5-5), ingest-only session):

1. Source-grounding: yes. Claims cite printed pages 1601-1606, Methods/Extended Data PDF pages, tables and figures; sources: holds the one citation_key.
2. Out-of-source: yes. Connections entries the paper does not cite are labelled (Danaei 2013, Hernán 2025, Fu 2026, Caniglia 2023); Dickerman 2020 is a later paper by the same group (not citable by this one, so not labelled as cited); Hernán & Robins 2016 is ref 1.
3. Term-drift: yes. Checked against "ITT vs Per-protocol" (per-protocol strategies are dynamic; censoring only for non-clinical deviation), "Sequential trial emulation vs Clone-censor-weight" (sequential side: 194 monthly trials, pooled model; the paper's term is "sequential emulation" / "series of trials"), "Confounding vs Selection bias" (the paper calls prevalent-user inclusion a selection bias and duration classification immortal time bias), "Censoring vs Competing event" (death is a loss-to-follow-up-type end of follow-up in the protocol, not modelled as a competing event; recorded as the paper's protocol).
4. Common confusions: yes. Section present; row citations not required on source pages (v2.23).
5. Quantitative fidelity: yes. Abstract and text numbers checked against pdftotext -enc UTF-8 output. Table 3 transcribed from the PDF p. 4 render (its layout text layer scrambles rows); Fig. 1 numbers checked against the fig-05 crop; Extended Data Fig. 7 from the PDF p. 16 render. Table 2 values from the text layer (two clean columns; age/sex also in the Reporting Summary). Extended Data Figs. 1-6 not transcribed.
6. Negation & qualification fidelity: yes. Kept: "little indication", "not much confounding by indication is expected", "unlikely to explain", "likely the result of immortal time bias", "possibly because", "expected to be minimal", "not necessarily helpful", "does not influence" (as "our findings suggest").
7. Causal vs associational language: yes. The paper's "effect" language for its target-trial estimates is kept with its stated assumptions; the replicated estimates are called "apparently protective" / "so-called protective" as the paper does.
8. Cross-page conflict: no conflict with an existing canonical page; no ## Knowledge Conflict block.

Frontmatter (mantra):
- study_design TTE: the paper specifies and emulates a target trial (Table 1) and reports its estimates; its methodological argument (avoidable flaws) is made through that application. methods-paper is the alternative.
- paradigm Robins: candidates Robins / hybrid. Methods are pooled logistic regression, nonstabilized time-varying IP weights for dynamic strategies (ref 39, Hernán, Lanoy, Costagliola & Robins 2006), standardized survival; no DAG, no potential-outcome notation. Scope searched: main text, Methods, Extended Data captions. Matches the sibling Dickerman 2020 and Danaei 2013 pages.
- estimand [ITT, per-protocol]: Methods name "Causal contrasts (that is, estimands)" as the intention-to-treat effect and the per-protocol effect; both are reported throughout.
-->
