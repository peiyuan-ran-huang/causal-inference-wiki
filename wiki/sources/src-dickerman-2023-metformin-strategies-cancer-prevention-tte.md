---
title: "Evaluating metformin strategies for cancer prevention: a target trial emulation using electronic health records"
type: source
tags:
  - TTE
  - target-trial-emulation
  - sequential-trials
  - ITT
  - per-protocol
  - dynamic-strategies
  - immortal-time-bias
  - time-zero
  - IPW
  - pooled-logistic-regression
  - metformin
  - cancer
  - diabetes
  - EHR
  - CPRD
  - CALIBER
created: 2026-10-06
last_updated: 2026-10-12
status: cross-verified
sources:
  - dickerman2023evaluatingmetforminstrategies
citation_key: dickerman2023evaluatingmetforminstrategies
study_design: TTE
doi: 10.1097/EDE.0000000000001626
paradigm: Robins
estimand: [ITT, per-protocol]
drafted_by: claude(claude-opus-5-5)
audit_scope: facts-only
audited_on: 2026-10-11
audited_by: CI-wiki-audit-v0.21
cross_model_verified_by: codex(gpt-6.1-sol)
cross_model_verified_on: 2026-10-11
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-10-11 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-10-12, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1097/EDE.0000000000001626](https://doi.org/10.1097/EDE.0000000000001626)

# Evaluating metformin strategies for cancer prevention: a target trial emulation using electronic health records

Dickerman BA, García-Albéniz X, Logan RW, Denaxas S, Hernán MA. *Epidemiology* 2023;34(5):690–699 (submitted 26 November 2022, accepted 4 May 2023). Locators are the printed page numbers (pp. 690–699; PDF page = printed page − 689). The Supplementary Appendix (`… - Suppl.docx`; the main article cites eMethods 1–2 and eTables 1–8) was read via markitdown for its structure; the supplement itself was not part of the cross-model check; numbers on this page come from the main article unless marked.

## TL;DR

Many observational studies report much lower cancer risk in metformin users than non-users; the authors argue these inverse associations may come from avoidable flaws. Using linked UK electronic health records (CPRD, Hospital Episode Statistics, Office of National Statistics; 2009–2016), they emulate target trials of dynamic metformin strategies vs no metformin, one among individuals with type 2 diabetes and one regardless of diabetes status, each as a sequence of 71 monthly trials. Among individuals with diabetes the 6-year risk differences (metformin − no metformin) for total cancer were −0.2% (95% CI = −1.6%, 1.3%) intention-to-treat and 0.0% (95% CI = −2.1%, 2.3%) per-protocol; estimates regardless of diabetes status were also close to zero and more precise. Replicating previous approaches gave strongly inverse estimates (ever- vs never-users HR 0.54). The authors conclude the findings "are consistent with the hypothesis that metformin therapy does not meaningfully influence cancer incidence" (abstract, p. 690).

## Background

Observational studies suggest that metformin users have "a substantially lower risk of cancer compared with nonusers" (refs 1–10), whereas secondary analyses of randomized trials in diabetes prevention suggest no cancer-protective effect; those trial estimates are imprecise, being "based on a relatively small number of cases of total cancer" (p. 690, ref 11). Trials of site-specific cancers may not be feasible given the sample size and follow-up required, so observational data can be used to emulate target trials, which requires "the comparison of clinically realistic treatment strategies, the avoidance of biases related to mishandling of time zero of follow-up (selection bias and immortal time bias), and sufficient adjustment for confounding for treatment initiation" (pp. 690–691, refs 12, 13; ref 12 is [Dickerman 2019](src-dickerman-2019-avoidable-flaws-statins-cancer.md)).

On restriction to the indication (p. 691): "if diabetes (an indication for metformin initiation) were a risk factor for cancer, the observational analysis would restrict eligibility to individuals with diabetes to adjust for confounding by diabetes; otherwise, no restriction to individuals with diabetes would be necessary, even though the prevalence of diabetes is expected to be much higher among individuals who receive metformin than among those who do not receive it." The study therefore runs separate analyses among individuals with type 2 diabetes and regardless of diabetes status.

## Methods

**Target trials and their emulation (Table 1, p. 692; pp. 691–693):**

- *Eligibility criteria (trial among individuals with diabetes).* Age ≥30 years between 1 April 2009 and 29 February 2016; type 2 diabetes (diagnosis codes); no history of cancer (except nonmelanoma skin cancer); no metformin contraindication (hepatic impairment: hepatic-failure code or ALT ≥120 IU/L; renal impairment: renal failure, end-stage renal disease or eGFR <30 mL/min/1.73m² by the MDRD equation; lactic acidosis code); HbA1c <64 mmol/mol (<8.0%); no prescription for metformin or other glucose-lowering medication in the past year; at least 1 year of up-to-standard CPRD data; at least 1 year of potential follow-up; HbA1c measured in the past year and smoking and BMI in the past 4 years. Baseline is the first month all criteria are met. The second trial (regardless of diabetes status) has the same criteria except type 2 diabetes. Emulation: same.
- *Treatment strategies.* Dynamic: (1) initiate metformin at baseline and continue until a contraindication (hepatic or renal impairment or lactic acidosis) or cancer diagnosis; (2) no metformin until an indication (HbA1c ≥64 mmol/mol [≥8.0%]). Treatment is continuous if there is a gap of <30 days between successive prescriptions. When these conditions arise, individuals and clinicians decide whether to start, stop or switch. These are "clinically relevant strategies, in contrast to the static strategies evaluated in previous observational studies" (p. 691, refs 16, 17). A primary-care consultation at least every 2 years (lab factors) and every 4 years (lifestyle factors).
- *Treatment assignment.* Random, unblinded; emulation classifies individuals by the strategy their data are compatible with at baseline and assumes randomization conditional on baseline covariates (Table 2 covariates; eTable 1).
- *Outcomes.* Total cancer and the 4 most common site-specific invasive cancers in this population: female breast, colorectal, lung (nonsmall cell), prostate, ascertained with Read codes (version 2) and ICD-10 codes; previous validation confirmed 95% of recorded cancers (ref 18).
- *Follow-up.* From treatment assignment to the cancer outcome, death, loss to follow-up (transfer out, or incomplete follow-up: 2 years after the last recorded lab or 4 years after the last recorded lifestyle prognostic factors), 6 years after baseline, or the administrative end of follow-up (end of practice data collection or 29 February 2016), whichever happens first.
- *Causal contrasts.* "The causal estimands of interest are the intention-to-treat effect of being assigned to the treatment strategies and the per-protocol effect of adhering to them" (p. 691); emulation: their observational analogs.
- *Statistical analysis.* Pooled logistic regression for hazard ratios and standardized risk curves. Intention-to-treat: a model with the strategy indicator, linear and quadratic months since randomization and a treatment-by-time product term, giving 6-year risks standardized to baseline covariates (eMethods 1); without the product term the odds ratio approximates the HR because the monthly risk is low (ref 19). Per-protocol: the same model after censoring individuals when they deviate (initiators when they stop metformin unless a contraindication or cancer develops; non-initiators when they start unless an indication develops), with time-varying IP weights from a pooled logistic model for treatment with baseline and time-varying factors; after a contraindication or indication develops, the adherence weights stay constant; weights truncated at the 99th percentile. Percentile-based 95% CIs from 500 bootstrap samples for risks; robust variances for "conservative" HR CIs (pp. 691–693). Weights for loss to follow-up "had a negligible influence on the point estimates and were omitted from the primary analysis for simplicity" (Table 1).
- *Subgroups.* Age (<70 vs ≥70 years), sex and, in the diabetes trial, time since diabetes diagnosis (<1 vs ≥1 year).

**Data (p. 693).** CPRD primary care, Hospital Episode Statistics and Office of National Statistics death registrations for approximately 15 million individuals, accessed through CALIBER (refs 15, 20).

**Sequential emulation (p. 693).** "[W]e emulated the target trial as a sequence of trials starting at each of the 71 months between April 2009 and February 2015", which accommodates individuals meeting eligibility at several times "and is more statistically efficient than choosing just one of those times as time zero" (refs 12, 23–25; ref 24 is [Danaei 2013](src-danaei-2013-observational-emulation-statin-trials-chd.md), ref 25 García-Albéniz et al.). Results are pooled over the 71 trials.

**Sensitivity analyses (p. 693).** (1) 60-day instead of 30-day maximum gap; (2) additional adjustment for practice region, family history of cancer, cancer screening and influenza vaccination in the past year ("a marker of health care seeking behavior"); (3) weights truncated at the 99.5th percentile; (4) weights for censoring due to loss to follow-up; individuals with diabetes allowed to discontinue metformin on starting insulin; treatment values lagged by 6 months to explore reverse causation.

**Third target trial (p. 693; eMethods 2).** To address the argument that any protective effect reflects glycemic control generally, intensification to metformin–sulfonylurea dual therapy vs continuation of metformin monotherapy among individuals receiving metformin monotherapy for diabetes, additionally requiring HbA1c ≥48 mmol/mol (≥6.5%).

**Conventional analyses (pp. 693–694).** Three deviations from target trial emulation that may explain some previous estimates were replicated among individuals with diabetes: "(1) mishandling of time zero by comparing ever-users vs. never-users of metformin therapy over the follow-up; (2) comparison of unrealistic (static) strategies of metformin vs. no metformin therapy, regardless of clinical indications for stopping or starting treatment; and (3) failure to apply the same eligibility criteria to all treatment groups under study" (the last as in comparing metformin-monotherapy initiators with no recent glucose-lowering prescription against metformin–sulfonylurea initiators, then censoring at switching; ref 17).

## Identification

The emulation assumes the two groups "were exchangeable at baseline conditional on the covariates in Table 2" (p. 693), with time-varying covariate values in the per-protocol IP weights. The authors argue that "much less confounding by indication is expected when evaluating unintended effects (e.g., cancer outcomes) vs. intended effects (e.g., coronary heart disease and death)" (p. 698, ref 34), that the groups were similar in demographics and medical history, and that they adjusted for many baseline and time-varying confounders.

Time zero: "Unhitching eligibility assessment and treatment assignment from time zero can lead to substantial selection bias and immortal time bias" (p. 698). Static strategies "are unrealistic because they require that individuals continue taking treatment even after the onset of contraindications or toxicity. As a result, using real-world data to compare static strategies can lead to positivity violations and bias" (p. 698). HbA1c is used in the eligibility criteria and the strategies "to reduce potential confounding as well as positivity violations" (p. 698).

Restriction to the indication "protects against bias that would arise if diabetes were a risk factor for cancer, conditional on the other measured clinical features"; when evaluating unintended effects, "confounding by indication may be a smaller concern and lower variance may be achieved by omitting the indication from the eligibility criteria" (p. 698). A recent HbA1c was required even for individuals without diabetes to adjust for glycemic status, which "increased the proportion of individuals in our study who had a reason to have their HbA1c assessed (e.g., a cardiometabolic disorder)" (p. 698).

## Results

**Population (pp. 694–695; Figure 1; Table 2).** 44,237 individuals eligible for the trial among individuals with type 2 diabetes and 216,785 for the trial regardless of diabetes status. Table 2 gives person-trial counts of 9,835 metformin initiators and 1,021,112 non-initiators (diabetes) and 11,919 and 3,100,055 (regardless of diabetes status). Initiators were on average younger, with higher HbA1c and BMI and more recent specialist referral; among individuals with diabetes they had a shorter time since diagnosis. Regardless of diabetes status, 89% of metformin initiators and 34% of non-initiators had type 2 diabetes (data not tabulated). Diabetes trial: 2777 cancers (272 female breast, 365 colorectal, 368 lung, 416 prostate) over 6 years (median 3.3 years; IQR 2.0–4.9). Trial regardless of diabetes status: 7507 cancers (821 breast, 934 colorectal, 1001 lung, 1214 prostate; median 2.1 years; IQR 1.3–2.6).

**Table 3, checked against the page render (p. 696).** Number of incident cancers (initiators / non-initiators), 6-year standardized risks (%), risk difference (%) and HR, each with 95% CI.

| Outcome | Initiators | Non-initiators | 6-y risk, initiators | 6-y risk, non-initiators | Risk difference | HR |
|---|---|---|---|---|---|---|
| **Among individuals with diabetes** | | | | | | |
| *Intention-to-treat* | | | | | | |
| Total cancer | 467 | 2,694 | 12.5 (10.9, 14.2) | 12.6 (11.5, 13.7) | −0.2 (−1.6, 1.3) | 1.00 (0.90, 1.10) |
| Breast, female | 48 | 265 | 3.3 (2.0, 5.0) | 2.7 (1.9, 3.6) | 0.7 (−0.5, 2.0) | 1.00 (0.74, 1.36) |
| Colorectal | 60 | 355 | 1.4 (1.0, 2.1) | 1.4 (1.1, 1.7) | 0.1 (−0.4, 0.7) | 1.02 (0.77, 1.33) |
| Lung | 58 | 360 | 2.3 (1.5, 3.3) | 1.8 (1.4, 2.3) | 0.5 (−0.3, 1.4) | 1.00 (0.76, 1.33) |
| Prostate | 79 | 399 | 3.2 (2.3, 4.3) | 3.5 (2.8, 4.5) | −0.4 (−1.4, 0.7) | 1.07 (0.85, 1.35) |
| *Per-protocol* | | | | | | |
| Total cancer | 309 | 2,350 | 12.7 (10.8, 15.0) | 12.7 (11.5, 13.9) | 0.0 (−2.1, 2.3) | 0.99 (0.86, 1.13) |
| Breast, female | 32 | 227 | 4.1 (2.1, 6.7) | 2.4 (1.7, 3.3) | 1.6 (−0.2, 4.3) | 1.15 (0.74, 1.78) |
| Colorectal | 45 | 309 | 1.7 (1.0, 2.7) | 1.4 (1.1, 1.8) | 0.4 (−0.3, 1.4) | 1.20 (0.83, 1.73) |
| Lung | 28 | 320 | 1.6 (0.8, 2.8) | 1.8 (1.3, 2.4) | −0.2 (−1.2, 0.9) | 0.75 (0.49, 1.17) |
| Prostate | 59 | 342 | 3.5 (2.4, 5.0) | 3.6 (2.7, 4.6) | −0.1 (−1.7, 1.4) | 1.20 (0.86, 1.66) |
| **Among individuals regardless of diabetes status** | | | | | | |
| *Intention-to-treat* | | | | | | |
| Total cancer | 558 | 7,430 | 10.1 (9.0, 11.3) | 10.5 (9.8, 11.2) | −0.4 (−1.5, 0.8) | 0.97 (0.89, 1.06) |
| Breast, female | 56 | 815 | 2.5 (1.7, 3.8) | 2.3 (1.8, 2.9) | 0.2 (−0.6, 1.5) | 0.94 (0.72, 1.23) |
| Colorectal | 73 | 922 | 1.1 (0.8, 1.5) | 1.1 (1.0, 1.3) | 0.0 (−0.4, 0.3) | 0.92 (0.73, 1.17) |
| Lung | 67 | 991 | 1.7 (1.2, 2.4) | 1.5 (1.2, 1.8) | 0.2 (−0.3, 0.9) | 0.93 (0.72, 1.20) |
| Prostate | 95 | 1,200 | 2.8 (2.2, 3.7) | 3.1 (2.6, 3.7) | −0.3 (−1.0, 0.6) | 1.04 (0.85, 1.29) |
| *Per-protocol* | | | | | | |
| Total cancer | 361 | 6,985 | 10.0 (8.5, 11.6) | 10.5 (9.8, 11.3) | −0.5 (−2.2, 1.2) | 0.95 (0.84, 1.07) |
| Breast, female | 37 | 767 | 3.1 (1.9, 5.1) | 2.2 (1.7, 2.8) | 1.0 (−0.4, 2.8) | 1.02 (0.70, 1.49) |
| Colorectal | 52 | 860 | 1.1 (0.8, 1.7) | 1.1 (0.9, 1.3) | 0.1 (−0.4, 0.6) | 1.02 (0.74, 1.41) |
| Lung | 33 | 942 | 1.3 (0.7, 2.1) | 1.5 (1.2, 1.9) | −0.2 (−0.9, 0.7) | 0.72 (0.49, 1.05) |
| Prostate | 69 | 1,124 | 3.1 (2.1, 4.2) | 3.2 (2.6, 3.9) | −0.1 (−1.2, 1.1) | 1.13 (0.85, 1.51) |

Footnotes: adjusted for age, sex, BMI, smoking, HbA1c and months since its last measure, coronary heart disease, hypertension, cerebrovascular and other cardiovascular disease, antihypertensive, aspirin and NSAID use, and any specialist referral in the past 3 months (breast and colorectal also for hormone replacement therapy and oral contraceptives; the diabetes trial also for time since diagnosis); risk differences standardized to the joint baseline-covariate distribution; event counts do not sum across groups because some individuals were events in both groups in different trials, and are lower in the per-protocol analysis because of censoring.

**Text summary (p. 696).** Among individuals with diabetes, site-specific ITT risk differences ranged "from −0.4% to 0.7%" and per-protocol "from −0.2% to 1.6%"; regardless of diabetes status, estimates were similar "but confidence intervals were narrower"; risk curves "were almost overlapping" (Figure 2). Estimates for total cancer were similar in subgroups (eTable 2), under the sensitivity analyses (eTables 3–6), when allowing discontinuation on starting insulin (eTable 7), with treatment lagged by 6 months (ITT HR 1.08 in both trials), when adjusting only for age (diabetes: ITT HR 1.01, per-protocol 1.01; regardless of diabetes status: 1.05, 1.04), and identical when additionally adjusting for other glucose-lowering medications (pp. 696–697).

**Third trial (p. 697).** Intensification to metformin–sulfonylurea dual therapy vs continued monotherapy: ITT HR for total cancer 1.03 (95% CI = 0.71, 1.50); per-protocol 0.89 (95% CI = 0.45, 1.75).

**Conventional analyses (p. 697).** Different eligibility criteria per group (metformin monotherapy vs metformin–sulfonylurea initiators): HR for total cancer 1.17 (95% CI = 0.92, 1.48). Static metformin vs no metformin: total cancer HR 0.97 (95% CI = 0.84, 1.13), but lung cancer 0.64 (95% CI = 0.39, 1.05), "further from the null" than the primary analysis (eTable 8). Ever-users vs never-users of metformin over follow-up: total cancer HR 0.54 (95% CI = 0.49, 0.60) (data not tabulated); ever- vs never-users of sulfonylureas: 0.67 (95% CI = 0.57, 0.79).

**Discussion (pp. 697–699).** "[W]e found little indication that metformin therapy influences cancer incidence over the study period, regardless of whether eligibility was restricted to having diabetes", consistent with secondary analyses of trials (ref 11) but inconsistent with previous observational studies. The static-strategy lung cancer estimate was more "protective" than under dynamic strategies (HR 0.64 vs 0.75); "Further exploration of this issue was limited by the imprecision of our estimates for lung cancer" (p. 698). A systematic review found that the previous studies "least likely to be affected by these biases also suggested no effect of metformin on cancer risk" (p. 698, ref 7).

## Figures

### FIGURE 1 (page 6)
![FIGURE 1](../source-figures/dickerman-2023-metformin-strategies-cancer-prevention-tte/raw/fig-02-page-6.png)

*FIGURE 1. Selection and flow of eligible individuals when emulating a target trial of metformin therapy and cancer risk (A) among individuals regardless of diabetes status and (B) among individuals with diabetes, 2009–2016. B, shows the flow of individuals after applying the additional eligibility criterion of type 2 diabetes. Numbers in parentheses represent unique individuals in each group. The counts of initiator and noninitiator individuals do not sum to the total number of eligible individuals because some eligible individuals contributed to both groups in different nested trials. Source: Dickerman, García-Albéniz, Logan, Denaxas & Hernán (2023), Epidemiology 34(5):690–699, doi:10.1097/EDE.0000000000001626, p. 695.*

*Figure from Dickerman et al. (2023), [original source](https://doi.org/10.1097/EDE.0000000000001626). © its authors or publisher; not covered by this repository's licence.*

### FIGURE 2 (page 8)
![FIGURE 2, panels A-B](../source-figures/dickerman-2023-metformin-strategies-cancer-prevention-tte/raw/fig-03-page-8.png)
![FIGURE 2, panels C-D](../source-figures/dickerman-2023-metformin-strategies-cancer-prevention-tte/raw/fig-04-page-8.png)

*FIGURE 2. Estimated risk of cancer by metformin therapy among individuals with diabetes (observational analog to an intention-to-treat [A] and per-protocol [B] analysis), and among individuals regardless of diabetes status (observational analog to an intention-to-treat [C] and per-protocol [D] analysis), using linked electronic health records from Clinical Practice Research Datalink, Hospital Episode Statistics, and Office of National Statistics, 2009–2016. Shaded areas represent pointwise 95% confidence intervals. Source: Dickerman, García-Albéniz, Logan, Denaxas & Hernán (2023), Epidemiology 34(5):690–699, doi:10.1097/EDE.0000000000001626, p. 697.*

*Figure from Dickerman et al. (2023), [original source](https://doi.org/10.1097/EDE.0000000000001626). © its authors or publisher; not covered by this repository's licence.*

<!-- Page numbering: each heading's "(page N)" is the manifest page_no, i.e. the PDF page index; captions and body locators use the printed page (printed = PDF index + 689). Docling ground truth (raw/) holds 4 crops: fig-02 is FIGURE 1 (its crop omits the panel-A heading; panel B's heading is inside the crop), fig-03 and fig-04 are FIGURE 2 panels A-B and C-D (fig-04 has no Docling caption), and fig-01 is the page-1 "SDC" (supplemental digital content) badge, preserved in raw/ and excluded from this view. Captions from the manifest (Tier 1) and the PDF text layer. Flowchart, from the fig-02 crop: (A) 2,978,224 individuals aged ≥30 between 1 April 2009 and 29 February 2016; 216,785 eligible individuals, 3,111,974 baseline person-months; 11,919 initiators (11,709 individuals), 3,100,055 non-initiators (215,023); (B) 44,237 eligible individuals with diabetes, 1,030,947 baseline person-months; 9,835 initiators (9,665), 1,021,112 non-initiators (42,181). Table 3 checked against the PDF p. 7 render. Figure-label inventory: 2 figure labels (Figures 1-2) and 3 table labels (Tables 1-3) plus eTable references in the text layer; both figures extracted. -->

## Limitations

As stated by the authors (p. 698):

- Treatment strategy assignment was not randomized; possibly imbalanced unmeasured variables include diet and physical activity (non-initiators with diabetes may have controlled it by diet and exercise) and non-diabetes indications for metformin such as polycystic ovary syndrome in the general analysis. Smoking was coarsely measured; lung cancer estimates were similar when adjusting only for age (ITT HR among individuals with diabetes 1.00 vs 1.00 in the primary analysis; regardless of diabetes status 0.99 vs 0.93), "suggesting a potentially limited role for confounding in this setting".
- Reliance on prescription records and diagnosis codes "may contribute to measurement error and residual confounding", although validation studies confirm a high proportion of recorded cancers (95%) and other diagnoses (refs 18, 35).
- Follow-up "may have been insufficient to capture slowly progressing cancers", although previous studies with comparable or shorter follow-up reported substantially lower risks among metformin users (refs 36, 37).
- Lung cancer estimates were imprecise.

## Connections

- [target-trial-emulation](../methods/target-trial-emulation.md) (uses): explicit target trial specification and emulation (Table 1).
- [src-dickerman-2019-avoidable-flaws-statins-cancer](src-dickerman-2019-avoidable-flaws-statins-cancer.md): ref 12 ("Avoidable flaws in observational analyses: an application to statins and cancer"), by the same authors, cited here for time zero and emulation procedures.
- [src-danaei-2013-observational-emulation-statin-trials-chd](src-danaei-2013-observational-emulation-statin-trials-chd.md): ref 24, cited for the sequence-of-trials design.
- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md): ref 14.
- [intention-to-treat](../estimands/intention-to-treat.md) / [per-protocol](../estimands/per-protocol.md) / [itt-vs-per-protocol](../comparisons/itt-vs-per-protocol.md): the causal estimands.
- [ip-weighting](../methods/ip-weighting.md) (uses): time-varying IP weights for the per-protocol analysis.
- [positivity](../assumptions/positivity.md): static strategies "can lead to positivity violations"; HbA1c criteria used to reduce them.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes): exchangeability at baseline conditional on the Table 2 covariates.
- [src-yland-2024-metformin-pregnancy-pregestational-t2dm](src-yland-2024-metformin-pregnancy-pregestational-t2dm.md) / [src-chiu-2024-metformin-first-trimester-nonlive-birth](src-chiu-2024-metformin-first-trimester-nonlive-birth.md): other metformin emulations in the vault; not cited by this paper.

## Common confusions

- **Dynamic vs static strategies**: here the metformin strategies allow stopping on a contraindication or cancer and starting on an indication; the static comparison (no deviation allowed) is one of the replicated flaws.
- **Restricting to the indication vs not**: restriction to individuals with diabetes addresses confounding by diabetes only if diabetes is a risk factor for cancer conditional on the measured features; the trial regardless of diabetes status gave similar but more precise estimates.
- **Individuals vs person-trials**: Table 2's Ns (e.g. 1,021,112 non-initiators) count person-trials; 44,237 and 216,785 are individuals.
- **Ever-users vs never-users**: a comparison defined by use over follow-up, which the authors classify as mishandling time zero.

## Quotes

> These inverse associations may be explained by common flaws in observational analyses that can be avoided by explicitly emulating a target trial. (Abstract, p. 690)

> The causal estimands of interest are the intention-to-treat effect of being assigned to the treatment strategies and the per-protocol effect of adhering to them. (p. 691)

> Static strategies are unrealistic because they require that individuals continue taking treatment even after the onset of contraindications or toxicity. (p. 698)

> When evaluating unintended effects of treatment, as in the present study, confounding by indication may be a smaller concern and lower variance may be achieved by omitting the indication from the eligibility criteria. (p. 698)

> In summary, our findings suggest that metformin therapy does not meaningfully influence cancer incidence over 6 years. (p. 698)

## Open Questions

- Requiring a recent HbA1c in the trial regardless of diabetes status enriched it for people with a reason to be tested; how does that selection affect transporting its more precise estimates to the general population?
- The static-strategy lung cancer HR (0.64) was further from the null than the dynamic one (0.75) but imprecise; is the positivity argument for dynamic strategies borne out with more lung cancer cases?
- Six years of follow-up (median 2.1–3.3 years) may miss slowly progressing cancers; would a longer horizon change the null finding?

## Personal Notes

<!-- User's reflection zone. AI does not read or write this section (Convention 7). -->

<!--
## __ingest_review

Tier 1 light review (2026-10-06, drafted_by claude(claude-opus-5-5), ingest-only session):

1. Source-grounding: yes. Claims cite printed pages, tables and figures; sources: holds the one citation_key.
2. Out-of-source: yes. Connections entries not cited by the paper are labelled (Yland 2024, Chiu 2024); refs 12, 14, 24 are vault pages and are named as refs.
3. Term-drift: yes. Checked against "ITT vs Per-protocol" (per-protocol under dynamic strategies; deviations for clinical reasons not censored), "Sequential trial emulation vs Clone-censor-weight" (sequential side: 71 monthly trials, pooled analysis), "Confounding vs Selection bias" (prevalent-user inclusion called selection bias; ever-vs-never called mishandling of time zero / immortal time bias), "Exposure effect vs Intervention effect" not applicable.
4. Common confusions: yes. Section present; row citations not required on source pages (v2.23).
5. Quantitative fidelity: yes. Abstract and text numbers checked against pdftotext -enc UTF-8 output; Table 3 checked against the PDF p. 7 render (the layout text layer splits rows); Table 2 cited only for its four column Ns, which are clean in the text layer (its body rows are column-shifted there) and match the Figure 1 crop. Flowchart numbers from the fig-02 crop. eTables not transcribed.
6. Negation & qualification fidelity: yes. Kept: "may be explained", "little indication", "consistent with the hypothesis", "does not meaningfully influence", "may be a smaller concern", "potentially limited role", "may have been insufficient", "(data not tabulated)", "negligible influence".
7. Causal vs associational language: yes. "Inverse associations" for previous studies and "effect" for the target-trial estimands, as the paper uses them.
8. Cross-page conflict: no conflict with an existing canonical page; no ## Knowledge Conflict block.

Frontmatter (mantra):
- study_design TTE: explicit target trial specification and emulation.
- paradigm Robins: candidates Robins / hybrid. Pooled logistic regression, time-varying IP weights for dynamic strategies, standardized risks; no DAG, no potential-outcome notation. Scope searched: main text; supplement headings (eMethods 1 models). Matches sibling Dickerman 2019 page.
- estimand [ITT, per-protocol]: the paper names both as "The causal estimands of interest" (p. 691).
-->
