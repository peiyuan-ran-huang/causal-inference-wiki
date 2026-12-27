---
title: "Continuing Glucagon-Like Peptide-1 Receptor Agonists Into the First Trimester of Pregnancy and Pregnancy Outcomes: A Target Trial Emulation Study Using Claims Information"
type: source
tags:
  - TTE
  - GLP-1RA
  - CCW
  - IPCW
  - LMP
  - MCM
  - SGA
  - LGA
  - cloning
  - censoring
  - grace-period
  - per-protocol
  - competing-events
  - pregnancy
  - perinatal
  - pharmacoepidemiology
  - claims-data
  - observational
created: 2026-07-19
last_updated: 2026-12-27
status: cross-verified
sources:
  - brown2026continuingglucagonlikepeptide1
citation_key: brown2026continuingglucagonlikepeptide1
study_design: TTE
paradigm: Robins
estimand: per-protocol
doi: 10.7326/ANNALS-25-04820
pmid: 42258827
audit_scope: facts-only
audited_on: 2026-07-19
audited_by: CI-wiki-audit-v0.1
cross_model_verified_by: codex(gpt-6)
cross_model_verified_on: 2026-12-27
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-27 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.7326/ANNALS-25-04820](https://doi.org/10.7326/ANNALS-25-04820) · [PubMed 42258827](https://pubmed.ncbi.nlm.nih.gov/42258827/)

# Continuing GLP-1 receptor agonists into the first trimester of pregnancy and pregnancy outcomes

## TL;DR

A target trial emulation in U.S. MarketScan commercial claims (2011–2024) estimating whether **continuing** GLP-1 receptor agonist (GLP-1RA) dispensing into the first trimester, versus **not continuing** after the last menstrual period (LMP), affects nonlive birth, abnormal fetal growth, and major congenital malformation (MCM). Because the two strategies are indistinguishable at baseline, the authors use **cloning and censoring** to avoid immortal-time bias, and **censoring weights** to account for potential confounding from the censoring, targeting the **per-protocol** effect. Among 3572 pregnancies with a preconception GLP-1RA dispensation, the weighted risk for nonlive birth was 29.7% with continuation versus 27.1% with noncontinuation (adjusted risk ratio 1.09 [95% CI, 0.98 to 1.23]); prevalence ratios among live births were 1.29 (CI, 0.82 to 2.06) for SGA, 1.08 (CI, 0.84 to 1.40) for LGA, and 1.21 (CI, 0.83 to 1.82) for MCM. The authors read these as not indicating substantially increased risk while stating that the intervals for SGA and MCM remain compatible with clinically relevant differences. A secondary finding is an increased frequency of **elective termination** with continuation (adjusted RR 1.78 [CI, 1.29 to 2.60]). The authors give three explanations at graded modality — first, as "[o]ne likely explanation", that there may be more unintended pregnancies among continuers, then, as a potential contributor, a higher tendency to terminate after unintentional exposure due to perceived teratogenic risk, and possibly differences in malformation frequency — and on that last route they report that coding for known or suspected fetal abnormality was *not* more frequent among terminations under continuation.

## Background

GLP-1RA use has increased among women of reproductive age, but evidence on safety in pregnancy is limited. Current recommendations are to discontinue before pregnancy; because many pregnancies are unplanned, unintentional exposure **can occur** in the first trimester, an important period for embryologic and fetal development.

The prior evidence the paper builds on is mixed and thin:

- In pregnant **animals**, administration of several GLP-1RAs (including semaglutide and liraglutide) led to increased pregnancy losses, reduced fetal weights, and increased congenital anomalies. The authors judge applicability to humans unclear given differences in physiology, duration and dosage of exposure, and underlying cardiometabolic state.
- In **humans**, preliminary observational evidence did not indicate, from a clinical perspective, substantially increased risk for spontaneous abortion, SGA infants, or congenital malformations with first-trimester exposure **relative to comparator groups** — but small sample sizes limited precision, and interpretation is complicated by potential differences in glycemia between comparator groups.

The paper also names a second mechanism: beyond any direct effect of GLP-1RAs, **discontinuation itself** may affect perinatal outcomes through potential effects on maternal cardiometabolic state. Discontinuation outside pregnancy has been linked in trial data to rapid weight regain and reversion of glycemic levels.

*(Wiki voice, not the authors': the paper does not connect that mechanism to its choice of comparator. What it does state is that eligibility requires a GLP-1RA dispensation in the 90 days before the LMP, so every pregnancy in both arms is a preconception user and the contrast is continuation versus noncontinuation rather than ever versus never exposed; and that, relative to the earlier multicountry cohort study, it "focused the analysis on dispensation after the LMP rather than periconceptional use in the 90 days before or after the LMP". The design rationale the paper gives for target trial emulation itself is specifying a causal question and avoiding immortal time bias.)*

Methodologically, the authors adopt target trial emulation because it "helps investigators to specify a causal question and can facilitate the alignment of treatment assignment and the start of follow-up, thus avoiding immortal time bias (22, 23)."

## Methods

**Data.** Merative MarketScan Commercial Claims and Encounters (CCAE), 2011–2024 — a longitudinal U.S. commercial insurance claims data set with deidentified demographic, inpatient/outpatient diagnosis and procedure, and dispensed outpatient prescription data. Pregnancies were identified from end-of-pregnancy codes; gestational age was estimated with a validated algorithm, and the LMP was back-calculated from pregnancy end date and gestational age at end of pregnancy.

The eligibility criteria and broader design "were guided by specification and emulation of a hypothetical pragmatic target trial" (Supplement Methods and Supplement Table 1). Mapped onto the Hernán–Robins seven-component protocol, and reported here in the paper's own terms:

- **Eligibility criteria** — pregnant women aged 16 to 55 years with at least 1 GLP-1RA dispensation in the 90 days before the LMP. The last pre-LMP dispensation had to be for 28, 30, 84, or 90 days' supply (covering about 95% of dispensations), with dispensation date plus days' supply falling on or after 2 weeks before the LMP (that is, current or recent users at LMP); restricting days' supply facilitates adjustment for it. Continuous insurance coverage was required from 6 months before the estimated LMP until the end of pregnancy or 280 days after the LMP, whichever occurred later. Women enrolled as the child of an employee were excluded, because grandchildren of employees are typically not covered by the grandparent's insurance and so are usually not linkable for infant-outcome ascertainment. GLP-1RAs under investigation were exenatide, liraglutide, semaglutide, tirzepatide, and dulaglutide (p. 2); Supplement Table 5 also counts albiglutide (15 pregnancies) and lixisenatide (4) as the last agent dispensed before the LMP.
- **Treatment strategies** — (1) **noncontinuation**: no further GLP-1RA dispensations during pregnancy after the LMP; versus (2) **continuation**: at least 1 dispensation within a **grace period** running from the LMP until the end of the remaining weeks' supply from the pre-LMP dispensation, plus 6 weeks. In the target trial, treatment "can be adjusted as clinically needed after pregnancy end in both strategies."
- **Assignment procedure** — in the target trial, eligible women are randomly assigned and aware of their assignment. In the emulation, assignment is assumed "as if random within levels of time since last dispensation, last weeks' supply, and baseline covariates." Because the two strategies **are not distinguishable at baseline (the LMP)**, each pregnancy is **cloned** (duplicated), assigned to both strategies, and censored when observed treatment deviates from the assigned strategy, to avoid immortal-time bias.
- **Follow-up period** — starts at treatment assignment and ends at the earliest of delivery, nonlive birth, and end of insurance enrolment; for the emulation the table says "Same, except no loss of insurance enrolment" (Supplement Table 1, p. 5). In the emulation, baseline is defined as the **LMP** rather than conception (a sensitivity analysis redefines it as LMP + 14 days); the target trial's recruitment at conception is acknowledged as impractical in practice but emulable.
- **Outcome** — primary: nonlive birth (a composite of spontaneous abortion, elective termination, or stillbirth), SGA at birth, LGA at birth, and nonchromosomal MCM. Secondary: the 2 most common nonlive birth outcomes, spontaneous abortion and elective termination. SGA, LGA, and MCM were ascertained only among live-birth pregnancies linked to infants with infant enrollment to at least 90 days after delivery (except on earlier infant death). In a multiple pregnancy, an outcome was considered present if 1 or more fetuses had a diagnosis.
- **Causal contrast (estimand)** — the target trial's stated causal contrast is the **per-protocol effect**; the emulation targets the "**[o]bservational analogue of the per-protocol effect**" (Supplement Table 1, *Causal contrasts* row).
- **Analysis plan** — risks were estimated per strategy and compared via risk ratios and risk differences. Nonlive-birth risk used a **weighted Kaplan–Meier estimator with gestational week as the underlying timescale**. Censoring weights, which account for potential confounding arising from censoring after cloning due to nonadherence, were estimated with a **pooled logistic regression** for treatment including terms for week of pregnancy, weeks since last dispensation, prior weeks' supply (4 or 12 weeks), and baseline covariates; maternal age and gestational week were modelled with restricted cubic splines and year of LMP with linear and quadratic terms. For the specific nonlive-birth outcomes, **total effects** were estimated in the presence of competing events of other nonlive births using a weighted estimator based on the **subdistribution hazard**. For live-birth outcomes, both the prevalence among live births and the risk of live birth with the outcome were estimated, the latter as (1 − weighted risk for nonlive birth) × weighted prevalence among live births. 95% CIs came from **nonparametric bootstrapping with 1000 resamples**, resampling at the person level, by the percentile method. Analyses used R version 4.5.1.

**Making the grace-period strategy well defined.** The supplement is explicit that "[f]or grace period treatment strategies to be well-defined, the intervention probability of treatment in each interval of the grace period must be specified (3, 4)." The authors set that intervention probability for each week of the grace period using the observed frequency of treatment by week after dispensation and by weeks' supply in the year prior to the LMP (Supplement Table 2); these interventional probabilities contribute to the **numerator** of the censoring weights. They characterise the resulting strategy as "most analogous to a trial in which individuals are recommended to receive a further dispensation at the time that someone would typically receive one given previous dispensation date and days of medication supply."

**Covariates.** Ascertained in the 6 months before the LMP (medications, 3 months): calendar year, maternal age, tobacco use, overweight, obesity, severe obesity, hypothyroidism, pregestational type 2 diabetes, indicators of diabetes severity (complications, hyperglycemia, hypoglycemia), other diabetes treatments, cardiometabolic comorbidities and medications, fertility characteristics, tests ordered (HbA₁c, lipid panel, urine albumin–creatinine ratio), and number of outpatient visits.

**Secondary and sensitivity analyses.** Estimates were stratified by prior type 2 diabetes in case of effect modification by diabetes status. Exposure-definition sensitivity analyses: (1) grace period shortened from 6 weeks to 3 weeks after weeks' supply; (2) restriction to pregnancies whose last prior dispensation's days' supply ended on or after the LMP (current users); (3) restriction to pregnancies with less than 6 weeks' remaining supply at the LMP; (4) baseline redefined as LMP plus 2 weeks. A further sensitivity analysis restricted the cohort to pregnancies without a dispensation of known or suspected teratogens in the 90 days before the LMP and without prior recorded tobacco use, alcohol misuse, or illicit drug misuse.

Ethics approval was obtained from the institutional review board of the Harvard T.H. Chan School of Public Health (IRB15-3895); funding was NICHD R01 HD097778, and the funder had no role in design, collection, analysis, interpretation, or approval of the manuscript for submission.

## Identification

**Scope note (wiki voice).** This paper states its identifying assumptions **operationally rather than in canonical vocabulary**: across the full text layers of both the article and the supplement, the words *exchangeability*, *positivity*, and *consistency* do not appear. The three conditions it does set out explicitly are given below — two quoted and phrased as assumptions ("We assume…"), the third a definitional requirement on the grace-period strategy. The mapping to the vault's canonical assumption names is this page's, not the authors'; so is the identification of the further design features that follow, including where positivity bites.

- **Treatment assignment as-if-random within measured strata** — "We assume treatment assignment is as if random within levels of time since last dispensation, last weeks' supply, and baseline covariates" (Supplement Table 1, *Treatment assignment*, emulation column). This is the paper's conditional-exchangeability condition; note that the conditioning set explicitly includes the two *timing* variables (time since last dispensation, last weeks' supply), not only the clinical covariates.
- **Linkage/enrolment independent of outcome given baseline covariates** — "We assume that among live births, successful linkage and enrolment is independent of the outcome within levels of baseline covariates" (Supplement Table 1, *Outcomes*, target trial specification column — the row's emulation cell reads only "Same as in the target trial."). The bullet with this sentence names MCM and SGA; on this page's reading the assumption also governs the LGA analysis, since all three outcomes are restricted to the linked, adequately-enrolled subset.
- **Grace-period strategy well defined** — a grace-period strategy is well defined only once the intervention probability of treatment in each interval of the grace period is specified (Supplement Methods, citing Cain et al. 2010 and Wanis et al. 2024). The authors satisfy this by specifying that distribution empirically (Supplement Table 2).

Three further identification-relevant considerations are engaged by the Methods rather than stated as named assumptions:

- **Censoring after cloning may not be ignorable.** The paper's stated reason for cloning is that the strategies "are not distinguishable at baseline (LMP)", so cloning and censoring are used "to avoid immortal time bias". Censoring at deviation then induces "potential confounding arising from censoring after cloning due to nonadherence to the treatment strategy of interest" — addressed by the censoring weights, whose model conditions on baseline covariates alongside week of pregnancy, weeks since last dispensation, and prior weeks' supply.
- **Competing events among nonlive-birth outcomes.** For the specific outcomes of spontaneous abortion and elective termination, the other nonlive-birth types are **competing events**; the paper targets **total effects** in their presence via a subdistribution-hazard-based weighted estimator, citing Young et al. 2020.
- **Positivity is engaged by the weight denominator, not by any stated assumption.** The censoring weights are fitted by pooled logistic regression on week of pregnancy, weeks since last dispensation, prior weeks' supply, and baseline covariates; an inverse-probability estimator of that form requires that adherence to each strategy retain non-zero probability within every such stratum. The paper does not name this condition and reports no diagnostic bearing on it — the ASMDs below are *balance* measures, which a weighted sample can satisfy however thin the support underlying its weights, and no weight distribution or truncation is reported in either document. Restricting eligibility to four days'-supply values, which the paper says facilitates adjustment for days' supply, narrows the space over which the condition must hold. Whether it holds here is not assessable from what is reported.

Balance diagnostics, tabulated for the live-birth pregnancies: after weighting, absolute standardized mean differences (ASMDs) were less than 0.1 for all baseline covariates (Supplement Table 7) and 0.1 or less for other antidiabetic medications in the first trimester (Supplement Table 8).

## Results

**Cohort assembly.** Among **2 135 592** pregnancies meeting maternal age and enrollment eligibility criteria, there were **3572** pregnancies among **3427** women with a GLP-1RA dispensation in the 90 days before the LMP and prior days' supply meeting eligibility criteria. Pregnancies with a dispensation in the 90 days before the LMP increased substantially: from **2 per 1000** pregnancies in 2020 to **15 per 1000** in 2024 (Figure 1).

Among the 3572 pregnancies: mean age at LMP 34.0 years; **41.1% (n = 1467)** had type 2 diabetes; **23.1% (n = 826)** chronic hypertension; **25.6% (n = 915)** hypercholesterolemia. The last GLP-1RA dispensed before the LMP was most commonly semaglutide (n = 1644 [46.0%]) or liraglutide (n = 903 [25.3%]).

There were **996 (27.8%)** nonlive births (percentage as printed; 996 of 3572 is 27.9%) — 791 spontaneous abortions, 168 elective terminations, and 37 stillbirths — and **2576** live births. Of the 2576 live-birth pregnancies, **47** were not adherent to either treatment strategy (receipt of a first post-LMP GLP-1RA after the grace period) and were censored for both strategies. Among the **2529** remaining live-birth pregnancies, **1443 (57.1%)** received at least 1 GLP-1RA dispensation after the LMP. Of 2529 uncensored live-birth pregnancies, **1980 (78.3%)** could be linked to an infant and **1499 (59.3%)** also had adequate infant enrollment.

**Exposure pattern among continuers** (Table 2; live-birth pregnancies): the majority of live-birth pregnancies among continuers had only 1 GLP-1RA dispensation after the LMP (n = 918 [63.6%]) and dispensations in the first trimester only (n = 1209 [83.8%]). Median week of last GLP-1RA dispensation before end of pregnancy relative to LMP was 3.0 (IQR, 1.0 to 7.0) for continuers versus −4.0 (IQR, −6.0 to −2.0) for noncontinuers (ASMD 1.59).

**Baseline comparison, live-birth pregnancies** (Table 1; continuers n = 1443 vs noncontinuers n = 1086). Continuers were slightly older (mean age at LMP 33.7 years [SD, 4.9] vs 32.9 [SD, 4.7]; ASMD 0.16) and more frequently had type 2 diabetes (616 [42.7%] vs 377 [34.7%]; ASMD 0.16), prior cholesterol-lowering medication (163 [11.3%] vs 82 [7.6%]; ASMD 0.13), a lipid panel (708 [49.1%] vs 475 [43.7%]; ASMD 0.11), and an HbA₁c test ordered in the 6 months before the LMP (848 [58.8%] vs 592 [54.5%]; ASMD 0.09). Continuers had fewer weeks' remaining supply at the LMP (1.7 [SD, 2.2] vs 3.3 [SD, 3.6]; ASMD 0.52) — the largest baseline imbalance in the table.

**Results of the primary analysis, primary and secondary outcomes — Figure 2 (weighted risks among 3572 pregnancies, by continuation strategy), values as printed:**

| Outcome | Events, *n* (overall / continuation\* / noncontinuation\*) | Risk, % (95% CI) — continuation | Risk, % (95% CI) — noncontinuation | Risk difference, percentage points (95% CI) | Risk ratio (95% CI) |
|---|---|---|---|---|---|
| Nonlive birth | 988 / 771 / 413 | 29.7 (27.4 to 31.9) | 27.1 (24.8 to 29.6) | 2.6 (−0.7 to 5.8) | 1.09 (0.98 to 1.23) |
| Spontaneous abortion | 789 / 618 / 350 | 22.8 (20.8 to 24.8) | 23.0 (20.7 to 25.4) | −0.2 (−3.1 to 2.7) | 0.99 (0.88 to 1.13) |
| Elective termination | 166 / 132 / 51 | 5.8 (4.7 to 7.0) | 3.2 (2.3 to 4.2) | 2.5 (1.2 to 4.0) | 1.78 (1.29 to 2.60) |
| SGA among live births | 87 / 53 / 34 | 6.1 (4.5 to 7.9) | 4.8 (3.2 to 6.4) | 1.4 (−1.1 to 3.8) | 1.29 (0.82 to 2.06) |
| LGA among live births | 256 / 143 / 113 | 18.1 (15.0 to 21.2) | 16.8 (13.6 to 19.8) | 1.4 (−3.0 to 5.7) | 1.08 (0.84 to 1.40) |
| MCM among live births | 115 / 68 / 47 | 8.3 (6.3 to 10.8) | 6.9 (5.0 to 8.9) | 1.4 (−1.5 to 4.7) | 1.21 (0.83 to 1.82) |

*Figure 2 notes: prevalence of SGA, LGA, and MCM was ascertained only among the subset of uncensored live-birth pregnancies with linkage to infants (n = 1499 [829 continuers]). Event numbers are among uncensored pregnancies. \* Some nonlive birth events are counted in both treatment strategies because of cloning and censoring.* The 1499 are the pregnancies that also had adequate infant enrollment, out of 1980 linked to an infant (p. 5).

Crude estimates differed little from adjusted ones — the crude RR for nonlive birth was **1.09 (CI, 1.00 to 1.18)**. The authors state that risk ratios for live birth with SGA, LGA, and MCM among all pregnancies were nearly identical to the corresponding prevalence ratios among live births. Supplement Figure 6, which they cite for this, prints only the rows "SGA among live births", "LGA among live births", and "MCM among live births", with the same values as Figure 2, so it does not show the adjusted risks of live birth with these outcomes (supplement p. 24, read off the picture).

**Elective-termination follow-up (post hoc).** Seven of 132 elective terminations occurring with continuation (5.3%) and 8 of 51 occurring with noncontinuation (15.7%) were accompanied by a code for a known or suspected fetal malformation — that is, the fetal-abnormality coding frequency was **not** higher among terminations under continuation.

**Malformation groups** (Table 3; unweighted counts among uncensored, linked live-birth pregnancies with adequate infant enrollment; continuers n = 829, noncontinuers n = 670). Any major malformation 68 (8.2%) vs 47 (7.0%); cardiovascular 20 (2.4%) vs 17 (2.5%); oral 4 (0.5%) vs 3 (0.4%); central nervous system 5 (0.6%) vs 6 (0.9%); eye 0 (0.0%) vs 1 (0.1%); ear 2 (0.2%) vs 1 (0.1%); other vascular 1 (0.1%) vs 0 (0.0%); respiratory 2 (0.2%) vs 2 (0.3%); gastrointestinal 8 (1.0%) vs 3 (0.4%); genital 13 (1.6%) vs 9 (1.3%); urinary 7 (0.8%) vs 5 (0.7%); musculoskeletal 5 (0.6%) vs 3 (0.4%); limb 5 (0.6%) vs 6 (0.9%); abdominal wall 1 (0.1%) vs 0 (0.0%); other 0 (0.0%) vs 1 (0.1%). The authors note counts of specific malformations were small, and that pregnancies may have infants with malformations in more than 1 specific grouping.

**Stratified by recorded type 2 diabetes** (Figure 3). Without recorded diabetes (n = 2105): nonlive birth RR 1.16 (CI, 0.98 to 1.35); spontaneous abortion 1.00 (CI, 0.83 to 1.19); elective termination 2.00 (CI, 1.34 to 3.11); SGA 1.55 (CI, 0.84 to 2.94); LGA 1.25 (CI, 0.91 to 1.77); MCM 1.21 (CI, 0.76 to 1.90). With recorded diabetes (n = 1467): nonlive birth 1.01 (CI, 0.86 to 1.24); spontaneous abortion 0.98 (CI, 0.80 to 1.22); elective termination 1.58 (CI, 0.87 to 3.42); SGA 0.96 (CI, 0.47 to 2.17); LGA 0.85 (CI, 0.55 to 1.30); MCM 1.16 (CI, 0.55 to 2.87). The authors describe the estimates in these strata as "broadly consistent with those from the primary analyses, although with wide CIs for termination, SGA, and MCM (Figure 3)." The authors describe the sensitivity analyses as consistent with the primary analysis, although CIs were wide, particularly for SGA, MCM, and elective termination. With baseline redefined as the LMP plus 2 weeks, however, the RR for nonlive birth was 1.23 (CI, 1.10 to 1.38) (Supplement Figure 11, supplement p. 29, read off the picture).

**Interpretation as stated.** For MCM, "the CI ranged from 1.5% lower to 4.7% higher prevalence among GLP-1RA continuers relative to noncontinuers." The authors note the prevalence of LGA among both groups was relatively high, "as might be anticipated given the known effect of underlying type 2 diabetes and obesity on macrosomia."

**Placement against prior work.** A multicountry cohort study using MarketScan CCAE, Israeli, and 4 Nordic countries' data compared malformation prevalence with periconceptional dispensation **among women with pregestational type 2 diabetes**, and reported a standardized MCM prevalence among 938 GLP-1RA users (461 with a first-trimester dispensation) that was not higher than among insulin users (adjusted RR 0.95 [CI, 0.72 to 1.26]). Relative to that study, the present one adds 3 years of MarketScan data, includes GLP-1RA users without type 2 diabetes, analyzes additional outcomes of nonlive birth and abnormal fetal growth, and focuses on dispensation *after* the LMP rather than periconceptional use in the 90 days before or after it. A separate large study limited by aggregate data reported, among pregnant women with type 2 diabetes (n = 143 593), a crude malformation prevalence of 3.3% in both those with (n = 35 083) and those without GLP-1RA use **at any time during pregnancy** — a broader exposure window than the present paper's.

## Figures

### Figure 1 (page 3)
![Figure 1](../source-figures/brown-2026-glp1ra-continuation-first-trimester/raw/fig-03-page-3.png)

*Figure 1. Frequency of GLP-1RA dispensation in the 90 days before the LMP, by year. (The source's caption continues: "Counts are among 2 135 592 pregnancies meeting maternal age and enrollment criteria. Error bars indicate Wilson score 95% CIs.") Source: Brown et al. (2026), Ann Intern Med, doi:10.7326/ANNALS-25-04820, p. 3.*

*Figure from Brown et al. (2026), [original source](https://doi.org/10.7326/ANNALS-25-04820). © its authors or publisher; not covered by this repository's licence.*

<!-- Docling ground truth (raw/) also holds 2 page-1 decorative graphics — fig-01-page-1.png (the "ORIGINAL RESEARCH" section banner) and fig-02-page-1.png (the drop-cap "G") — both label-less and non-substantive, preserved in raw/ for audit but excluded from this curated view. Docling additionally detected 5 tables and classified the article's Figure 2 and Figure 3 (forest plots, page 6 and page 7) among them rather than as figures, so neither was written to raw/ as an image; Figure 2 is transcribed as a markdown table and the risk ratios of Figure 3 are given in the text in ## Results above, read from visual renders of the source pages. Figure-label inventory: 3 labelled figures in the text layer vs 1 labelled figure extracted — a known partial-extraction signal for text-dense forest plots, not a data loss here. -->

## Limitations

Stated by the authors (preserved with explicit paraphrase):

- **Potential residual confounding, particularly by prior glycemic control** — the paper's single stated abstract limitation, which it words as "[p]otential residual confounding by prior glycemic control". HbA₁c and other test *values* are not available for most MarketScan CCAE enrollees. The authors offer three mitigations: similar glycemic levels were achievable **among pregnant women** in a study of U.S. claims across antidiabetic treatment strategies through adjustment for routinely measured covariates alone; restricting to GLP-1RA users should reduce **potential** confounding by indication; and minimal differences were observed between crude and adjusted estimates.
- **Time-varying confounding** related to use of other antidiabetic medications might be present, though the authors did not find major differences in first-trimester antidiabetic dispensing between strategies. They add that in pregnancy, noncontinuation "may be due more to earlier pregnancy recognition than glycemic control."
- **Only recognized pregnancies** among women presenting to a clinician are included, so the data are **not informative about any potential effect on very early losses among unrecognized pregnancies**.
- **Little information on later exposure** — the data speak to early-pregnancy exposure; most continuers had only one further dispensation, "which is indicative of delayed discontinuation due to later pregnancy recognition."
- **Out-of-pocket dispensations** would not be captured, although restriction to a population with insurance-covered dispensations "would be expected to reduce the likelihood of this".
- **Dispensation does not necessarily equate to use**, although continuers might be expected to continue use until at least their last dispensation date.
- **SGA misclassification** — sensitivity for SGA was low in validation studies although specificity was high; because misclassification is not anticipated to be differential, the authors expect bias in relative risk estimates to be minimal.

The authors also flag that codes marking termination for known or suspected fetal abnormality "are likely to undercapture malformations among terminations in claims data."

## Connections

- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) (grounds) — the target-trial-emulation framework this study applies (the paper's ref 22 and the supplement's ref 1).
- [src-hernan-2025-structural-description-immortal-time-biases](src-hernan-2025-structural-description-immortal-time-biases.md) (grounds) — cited by this paper (ref 23, supplement ref 2) for the structural account of immortal-time bias that the cloning design is meant to avoid.
- [src-hernan-2020-what-if-ch22-target-trial-emulation](src-hernan-2020-what-if-ch22-target-trial-emulation.md) — the framework chapter for the seven-component protocol used above; *What If* is cited by this paper as ref 26.
- [src-hernan-2020-what-if-ch17-causal-survival-analysis](src-hernan-2020-what-if-ch17-causal-survival-analysis.md) — IP-weighted survival estimation; the chapter's weights are for treatment, not for censoring as here.
- [ip-weighting](../methods/ip-weighting.md) (uses) — censoring weights from a pooled logistic regression are the estimation engine for the per-protocol contrast.
- [g-methods](../methods/g-methods.md) — cloning + censoring + weighting sits in the g-methods / marginal-structural-model family.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — in the paper's operational form, treatment assignment as-if-random within levels of time since last dispensation, last weeks' supply, and baseline covariates.
- [consistency](../assumptions/consistency.md) (assumes) — engaged indirectly via the requirement that a grace-period strategy be well defined by specifying the within-grace-period intervention probability. The second component of consistency, linkage of the well-defined intervention to the observed data, is engaged by the paper's own "dispensation of medication does not necessarily equate to use" caveat.
- [positivity](../assumptions/positivity.md) (assumes) — not named by the paper anywhere; engaged structurally by the censoring-weight denominator, over the covariate and timing strata of the pooled logistic model.
- [censoring](../concepts/censoring.md) — the censoring here is protocol-deviation censoring introduced by the cloning design, not loss to follow-up.
- [selection-bias](../concepts/selection-bias.md) — restriction of live-birth outcomes to the linked, adequately-enrolled subset (1499 of 2529) is a selection step, handled by an explicit independence assumption rather than by weighting.
- [censoring-vs-competing-events](../comparisons/censoring-vs-competing-events.md) — the specific nonlive-birth outcomes are analysed with other nonlive births as **competing events**, via a subdistribution-hazard-based weighted estimator.
- [itt-vs-per-protocol](../comparisons/itt-vs-per-protocol.md) — the emulation targets the observational analogue of the **per-protocol** effect, not an intention-to-treat contrast.
- [src-latour-2026-healthy-live-births-censoring-competing-events](src-latour-2026-healthy-live-births-censoring-competing-events.md) — directly relevant methodological counterpart on whether healthy live births should be treated as censoring or as competing events in prenatal medication studies; this paper conditions live-birth outcomes on live birth *and* estimates the composite risk of live-birth-with-outcome.
- [src-chiu-2024-metformin-first-trimester-nonlive-birth](src-chiu-2024-metformin-first-trimester-nonlive-birth.md) — the closest design analogue (also *Annals*, also first-trimester continuation, also nonlive birth plus malformations, also per-protocol via cloning and censoring), for metformin rather than GLP-1RAs. Not cited by this paper.
- [src-yland-2024-metformin-pregnancy-pregestational-t2dm](src-yland-2024-metformin-pregnancy-pregestational-t2dm.md) — continuing-versus-discontinuing metformin in pregnancy by target trial emulation; same design family and overlapping author group. Not cited by this paper.
- [src-huybrechts-2025-modern-evidence-generation-pregnancy](src-huybrechts-2025-modern-evidence-generation-pregnancy.md) — design considerations for pregnancy pharmacoepidemiology; Huybrechts is a co-author of the present paper.
- [src-lin-2026-clone-censor-weight-hpv-vaccination](src-lin-2026-clone-censor-weight-hpv-vaccination.md) — a clone-censor-weight analysis in the same method family.
- [src-maringe-2020-trial-emulation-immortal-time-bias](src-maringe-2020-trial-emulation-immortal-time-bias.md) — a tutorial on the same cloning + IPCW machinery that this study applies in a pharmacoepidemiologic setting. Not cited by this paper.

## Common confusions

- **[itt-vs-per-protocol](../comparisons/itt-vs-per-protocol.md)** (Disambiguation: *ITT vs Per-protocol*) — the target trial's stated causal contrast is the **per-protocol** effect, and the emulation explicitly targets its "[o]bservational analogue"; the paper reports no intention-to-treat contrast. *(Wiki voice, not the authors': the paper's stated reason for cloning is that the strategies "are not distinguishable at baseline (LMP)" — which is also why there is no observed assignment for an ITT analysis to preserve. The paper does not itself draw that second inference.)*
- **[censoring-vs-competing-events](../comparisons/censoring-vs-competing-events.md)** (Disambiguation: *Censoring vs Competing event*) — this paper uses **both** devices and keeps them distinct. Protocol deviation is handled as **censoring** (with weights); the other nonlive-birth types, when a specific nonlive-birth outcome is the target, are handled as **competing events** via a subdistribution-hazard-based estimator targeting total effects. Reading the competing-event handling as if it were ordinary censoring would misstate the estimand.
- **Informative vs non-informative censoring** (Disambiguation: *Informative vs Non-informative censoring*) — the deviation censoring induced by cloning may be **informative**: the paper describes "potential confounding arising from censoring after cloning due to nonadherence" and uses censoring weights to account for it. It is not loss to follow-up.
- **The prevalence of an outcome among live births is not the risk of live birth with that outcome** — SGA, LGA, and MCM prevalences are estimated *among live births linked to infants with sufficient enrollment*, which conditions on a **post-baseline** variable that treatment could affect. The paper handles the linkage step with an explicit assumption (among live births, linkage and enrolment are independent of the outcome within levels of baseline covariates), and complements the prevalences among live births by *also* estimating the risk of **live birth with the outcome** among all pregnancies (computed as (1 − weighted nonlive-birth risk) × weighted prevalence). See [src-latour-2026-healthy-live-births-censoring-competing-events](src-latour-2026-healthy-live-births-censoring-competing-events.md) and [selection-bias](../concepts/selection-bias.md).
- **An elevated elective-termination rate is not by itself evidence of teratogenicity** — the only outcome in Figure 2 whose CIs exclude the null (RR 1.78 [CI, 1.29 to 2.60]) is elective termination — a *secondary* outcome, per the Outcome definition above. The authors give three explanations at graded modality: "One likely explanation is that there may be more unintended pregnancies among continuers" (typically recognized later, more continuation of medications with potential fetal harm, higher termination rates); "[a]nother potential contributor" is that women unintentionally exposed to drugs in pregnancy have a higher tendency to terminate on perceived teratogenic risk; and differences "could also arise from differences in the frequency of congenital malformations" — but on that third route the authors report that coding for known or suspected fetal abnormality was *not* more frequent among terminations with continuation.

## Quotes

> Target trial emulation helps investigators to specify a causal question and can facilitate the alignment of treatment assignment and the start of follow-up, thus avoiding immortal time bias (22, 23). (p. 2)

> Because these treatment strategies are not distinguishable at baseline (LMP), to avoid immortal time bias in analyses, cloning and censoring were used (24–26), in which each pregnancy is cloned (duplicated in the data), assigned to both treatment strategies, and censored when treatment deviates from the assigned strategy (Supplement Methods, Supplement Figure 1, and Supplement Table 2, available at Annals.org). (p. 2)

> For grace period treatment strategies to be well-defined, the intervention probability of treatment in each interval of the grace period must be specified (3, 4). (Supplement, p. 3)

> We assume treatment assignment is as if random within levels of time since last dispensation, last weeks' supply, and baseline covariates. (Supplement Table 1, p. 4)

> We assume that among live births, successful linkage and enrolment is independent of the outcome within levels of baseline covariates. (Supplement Table 1, p. 5)

> Risks for nonlive birth, SGA, LGA, and MCM were not definitively higher with continuation of GLP-1RAs into early pregnancy. However, estimates for MCM and SGA were imprecise and were compatible with both no increased risk and clinically relevant differences in risk. (p. 1)

> However, although the data are compatible with no increased risk, they are also—given substantive uncertainty in effect estimates—compatible with clinically relevant differences in risk, particularly for the less common outcomes of SGA and MCM, for which the upper bound of the CI for the RR is close to 2. (pp. 7–8)

> One likely explanation is that there may be more unintended pregnancies among continuers. (p. 6)

## Open Questions

- The authors call for **a larger study**, "which should be feasible as additional data accumulate", to produce more precise risk estimates and to estimate risk with **specific GLP-1RAs**, for **specific malformation subtypes**, and in **subgroups**. With most continuers receiving only one further dispensation, what design would give traction on *later* or *sustained* first-trimester exposure?
- The elective-termination finding is interpreted as a marker of unintended pregnancy rather than of fetal harm, but claims data undercapture malformations among terminations. How could the termination pathway be modelled explicitly — as a competing event, as a mediator, or as an outcome in its own right — rather than absorbed into the nonlive-birth composite?
- The live-birth outcomes rest on an untestable assumption that linkage and adequate infant enrolment are independent of the outcome given baseline covariates, with only 1499 of 2529 uncensored live-birth pregnancies qualifying. How sensitive are the SGA/LGA/MCM estimates to violations of that assumption?
- The grace-period intervention distribution is estimated from pre-LMP dispensing behaviour. How much do the estimates depend on that choice, beyond the reported 6-week-versus-3-week sensitivity analysis?

## Personal Notes

<!-- User reflection zone. Per Convention 7 (Dual-track), AI does not read or write substantive content here. -->



