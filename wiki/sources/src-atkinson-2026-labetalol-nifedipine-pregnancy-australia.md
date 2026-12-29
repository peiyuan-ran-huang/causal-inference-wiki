---
title: "A comparison of the safety of oral labetalol versus nifedipine to manage hypertension in pregnancy in Australia: a target trial emulation"
type: source
tags:
  - TTE
  - IPW
  - IPWRA
  - ITT
  - per-protocol
  - E-value
  - pregnancy
  - perinatal
  - hypertension
  - labetalol
  - nifedipine
  - doubly-robust
  - record-linkage
  - pharmacoepidemiology
  - observational
created: 2026-11-04
last_updated: 2026-12-29
status: cross-verified
audit_scope: facts-only
audited_on: 2026-11-04
audited_by: CI-wiki-audit-v0.24
cross_model_verified_by: codex(gpt-6.1-sol)
cross_model_verified_on: 2026-11-04
sources:
  - atkinson2026comparisonsafetyoral
citation_key: atkinson2026comparisonsafetyoral
study_design: TTE
paradigm: Robins
estimand: ITT
doi: 10.1016/j.eclinm.2026.104002
pmid: 42306491
drafted_by: claude(claude-opus-5-5)
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-11-04 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1016/j.eclinm.2026.104002](https://doi.org/10.1016/j.eclinm.2026.104002) · [PubMed 42306491](https://pubmed.ncbi.nlm.nih.gov/42306491/)

# A comparison of the safety of oral labetalol versus nifedipine to manage hypertension in pregnancy in Australia: a target trial emulation

## TL;DR

An applied **target trial emulation** (Atkinson, Lindquist, Tong, Hiscock, Forsythe, Gordon, Walker, Chua, Cluver, Myers and Hastie; eClinicalMedicine 2026;96:104002) comparing first-line **oral labetalol versus oral nifedipine** among pregnant women with a hypertensive disorder of pregnancy (chronic hypertension, gestational hypertension or preeclampsia) first dispensed either drug between 11+0 and 36+6 weeks' gestation. It uses linked statewide data from Victoria, Australia (pregnancy episodes 2009-2020) and a **doubly robust inverse probability-weighted regression adjustment (IPWRA)** estimator under an intention-to-treat approach. Of **7416** eligible pregnancies, **6745 (91.0%)** received labetalol and **671 (9.0%)** nifedipine first. Nifedipine was associated with a higher risk of the co-primary **composite maternal outcome** (6.6% versus 9.4%; **aRR 1.33, 95% CI 1.07, 1.64**) and no difference in the **composite neonatal outcome** (43.0% versus 46.1%; **aRR 0.97, 95% CI 0.89, 1.06**). The authors conclude that labetalol "may have a better safety profile" as a first-line therapy and that future trials are required (p. 1, Summary).

## Background

Hypertensive disorders of pregnancy are among the leading causes of maternal and neonatal morbidity and mortality. Labetalol (a combined alpha- and beta-blocker) and nifedipine (a dihydropyridine calcium channel blocker) are the most commonly prescribed oral antihypertensives in pregnancy in Australia, both subsidised under the Pharmaceutical Benefits Scheme (PBS). The few randomised trials comparing them in non-emergency hypertension (a 2017 pilot trial, a secondary analysis of the CHAP trial, a 2015 trial from India) could not assess hard endpoints such as serious morbidity and mortality as primary outcomes, and the authors argue that trials powered for these rare outcomes may not be feasible (pp. 2-3, Introduction). They propose target trial emulation of observational data as a solution (refs 16-17, among them Hernán, Wang and Leaf 2022, ref 17), cite refs 18-20, among them Hernán and Robins 2016 (ref 20), for how an emulation mimics a randomised trial, and refs 21-22 for the statement that "[w]hen applied appropriately, this approach has been shown to produce similar results to those of real-world randomised trials" (p. 2). The emulation's design was informed by the ongoing **Giant PANDA** randomised trial (UK), whose primary outcomes the main text gives as changes in blood pressure, not severe morbidity or mortality (p. 3), whereas Supplement 1 (table Target Trial Emulation, row (E)) lists for it a primary neonatal composite of "stillbirth, neonatal death (until 28 days post-birth), and NICU admission requiring separation of infant and mother (until 28 days post-birth)".

## Methods

Reported per the **TARGET** statement (ref 23). Analytical framework and causal assumptions were outlined in a prespecified statistical analysis plan agreed by all authors before analysis (Supplement 1) (p. 3, Study design).

**Data sources**: Victorian Perinatal Data Collection (VPDC; checked against the Victorian Births, Deaths, and Marriages registry), nationwide PBS dispensing data (outpatient pharmacy dispensations only), the Victorian Emergency Minimum Dataset (VEMD), the Victorian Admitted Episodes Dataset (VAED) and the National Death Index (NDI); diagnoses by ICD-10-AM and procedures by ACHI 8th edition codes; outcome definitions in Supplement 2, Table S9 (pp. 3-4).

**Target-trial protocol (Table 1, p. 3; Hernán-Robins components)**:

| Component | Target trial | Emulation |
|---|---|---|
| Eligibility | All women with a hypertensive disorder of pregnancy (chronic hypertension, gestational hypertension or preeclampsia) requiring antihypertensive treatment between 11+0 and 36+6 weeks' gestation. Exclusions: contraindication to labetalol or nifedipine; taking both medications prior to randomisation | Women with a hypertensive disorder of pregnancy prescribed oral labetalol and/or nifedipine between 11+0 and 36+6 weeks. Exclusions: taking both prior to 11 weeks; both received on the same day ("unable to be randomised"); neither received (contraindication or non-indication) |
| Treatment strategies | Start the allocated antihypertensive at baseline and continue until no longer indicated | Same as target trial |
| Assignment | Randomised at diagnosis of hypertension requiring medical intervention (first dispensation of study drug) | "Randomised" (via inverse probability-weighting) at first dispensation of labetalol or nifedipine between 11+0 and 36+6 weeks |
| Follow-up | From baseline (first dispensation) until 28 days postpartum | Same as target trial |
| Outcome | Maternal or neonatal mortality or severe morbidity | Same as target trial |
| Causal contrasts of interest | Relative risk (RR) and risk difference (RD) of each outcome (point estimate and 95% CI) | Estimand = average treatment effect (ATE), represented as RR and RD of each outcome; estimator model = doubly robust inverse probability-weighted regression adjustment |
| Analysis plan | Intention to treat (all women randomised to labetalol or nifedipine, regardless of discontinuation or crossover); per-protocol (all women randomised who continued the allocated treatment until end of trial) | ITT: same as target trial; per-protocol: same as target trial |

(Row assignment checked against the page-3 render; the text layer misaligns this table.)

**Eligibility details**: women taking another antihypertensive (e.g., methyldopa) before 11 weeks were eligible if they ceased it and commenced labetalol or nifedipine at or beyond 11 weeks. Exposure beyond 37+0 weeks was excluded because SOMANZ recommends delivery from 37 weeks. Episodes with missing conception or birth date, and women dispensed either drug without a confirmed hypertensive diagnosis (indication not determinable), were excluded (pp. 3-4).

**Exposure and assignment**: first date of dispensation of oral labetalol or nifedipine between 11+0 and 36+6 weeks in PBS data was "deemed the hypothetical point of randomisation" (p. 4). Women dispensed both drugs during the study were classified as **crossovers** and grouped by first medication dispensed. Open-label emulation (no blinding possible with retrospective data).

**Outcomes**: co-primary composites. **Maternal**: all-cause maternal mortality; eclampsia; HELLP syndrome; stroke; cortical blindness; retinal detachment; pulmonary oedema; placental abruption; renal failure requiring dialysis; organ failure requiring ECMO. **Neonatal**: stillbirth ≥20 weeks; neonatal death ≤28 days postpartum; birthweight ≤3rd centile; cardiac arrest or heart failure; hypoxic-ischemic encephalopathy; intracranial haemorrhage; invasive resuscitation (intubation or mechanical ventilation); non-invasive resuscitation; necrotizing enterocolitis; neonatal asphyxia; neonatal seizures (p. 4). **Secondary**: requirement for additional antihypertensives; disease progression (gestational hypertension to preeclampsia post-randomisation); iatrogenic preterm birth (induction of labour or caesarean section not in labour); major congenital abnormality (EUROCAT); neonatal hypoglycaemia; birthweight ≤3rd centile (Hadlock) (p. 4).

**Covariates**: chosen a priori by the authorship team using **DAGs** (Supplement 1): indication (type of hypertensive disorder at first dispensation), maternal age, BMI, assisted reproductive technology conception, pre-existing comorbidities, gestational diabetes, smoking, socioeconomic status, plurality, parity, and mode of birth (neonatal outcomes only). Gestational age at birth was not adjusted for in neonatal analyses because of "its role as a mediator" (pp. 4-5).

**Missing data**: missing only for covariates and outcomes, none for exposure; data missing at random or completely at random were imputed (BMI, ART conception, socioeconomic status, smoking, neonatal birthweight). Bootstrapping per the von Hippel method: B = 1000 bootstrap samples, M = 2 imputations each, n = 2000 analysis datasets (p. 5).

**Statistical analysis**: the ATE is "based on the potential outcomes framework" (p. 5); estimands for the primary outcomes are presented as the ATE with 95% CI, as between-treatment RD and RR. Primary estimator: doubly robust IPW selection model with a regression-adjustment outcome model (IPWRA); balance assessed by standardised mean difference (<0.1 taken as balance), reported as achieved for all measured covariates (Supplement 1). Maternal clustering handled by standard-error adjustment on a unique maternal identifier. Sample size fixed by available data; the authors report 80% power to detect a difference of ≥3.0% in the maternal and ≥5.6% in the neonatal primary outcome. Stata 19, `teffects` suite; analyses December 2024 to November 2025 (pp. 5-6).

**Sensitivity and subgroup analyses**: ad hoc: complete-case; per-protocol (excluding crossovers); subgroups by indication (chronic or gestational hypertension versus preeclampsia), gestational age at birth (≤34 versus >34 weeks, neonatal outcomes) and timing of first prescription (11+0 to 19+6, 20+0 to 27+6, 28+0 to 36+6 weeks). Post hoc (after consumer and peer-review input): adjustment for year of delivery; exclusion of women with asthma plus restriction to the first pregnancy episode per woman; propensity score matching in place of IPWRA. **E-values** for primary and secondary outcomes (refs 48-49) (pp. 6-7).

## Identification

The emulated contrast is **initiation of oral nifedipine versus oral labetalol** (labetalol the reference) at first dispensation, analysed under an **intention-to-treat** approach (crossovers kept in the group of the first drug dispensed), with a per-protocol analysis excluding crossovers as a sensitivity analysis. The paper names its estimand the **average treatment effect (ATE)**, expressed as RR and RD (Table 1, p. 3, emulation column of the "Causal contrasts of interest" row; pp. 5-6), while Table 1's analysis-plan row lists the ITT and per-protocol analyses; the vault records it as `estimand: ITT` because the primary causal contrast is the ITT one, and the per-protocol analysis is a sensitivity analysis rather than a co-primary estimand. (Hedge: the enum value is the vault's classification, not the paper's own label.)

Identification rests on balancing measured covariates by inverse probability weighting ("[r]andomised" via IPW at first dispensation), with a doubly robust IPWRA estimator. The Introduction describes target trial emulation in general as declaring all steps in a prespecified analysis plan "applied to the observational data under a set of identifiable assumptions" (p. 2); the paper refers to the causal assumptions in its prespecified analysis plan (Supplement 1), but the main text does not name the assumptions individually; the analysis plan names them as "counterfactual consistency, ignorability (conditional exchangeability), and positivity", calling the implied absence of important unmeasured confounders "an untestable assertion" (Supplement 1, Statistical Analysis Plan v2.3, "Causal contrasts of interest", "Estimand"; Supplement 1 .docx as read at ingest, not covered by the cross-model gate, which had no supplement extract), and prespecifies "propensity scores overlap, to assess positivity assumption", with remedies if positivity fails (Supplement 1, Statistical Analysis Plan v2.3, "(A) Selection model using inverse probability weights (IPW)"; as read at ingest, not cross-model verified), and propensity score overlap plots are presented for the primary maternal and neonatal analyses (Supplement 1, overlap-plot caption after the balance output; as read at ingest, not cross-model verified); the authors acknowledge that "unmeasured residual confounding or model misspecification" could bias the ATE, noting in particular that maternal blood pressure and laboratory measures (serum creatinine, proteinuria) were unavailable, and use E-values to argue robustness (pp. 11-12). The `paradigm: Robins` value follows the vault's filing of applied target trial emulations with g-method weighting; the paper itself grounds the ATE in "the potential outcomes framework" (p. 5), citing refs 43-44 for it (pp. 5-6): Imbens and Rubin, "Rubin causal model" (2010), and Rosenbaum and Rubin, "The central role of the propensity score in observational studies for causal effects" (Biometrika 1983) (p. 13), and it uses DAGs for covariate selection. The paper does not name a paradigm; in the vault's reading, its citation of the Rubin causal model for the ATE makes `Rubin` or `hybrid` a live alternative to the vault's `Robins` filing (hedge).

## Results

**Cohort** (Fig. 1; p. 7): the Results text reports 880,185 pregnancies captured in 2009-2020, of which 7416 (0.8%) met inclusion criteria; 6745 (91.0%) were first prescribed labetalol and 671 (9.0%) nifedipine. 1729 (23.3%) women were already taking antihypertensives before randomisation; 5688 (76.7%) were new users. Neonates: 6855 labetalol and 690 nifedipine (Table 2 header). Compared with labetalol users, nifedipine users were slightly older, had a lower BMI, and were more likely to have multiple pregnancies, comorbidities, higher socioeconomic background, ART conception, and an indication of preeclampsia or chronic hypertension rather than gestational hypertension; their infants were more often born by planned caesarean section, at earlier gestational age and lower birthweight (p. 7, Table 2).

**Table 3 — Primary maternal and neonatal outcomes** (p. 8; nifedipine versus labetalol). n (%); RD in %; adjusted estimates by IPWRA.

| Outcome | Labetalol n (%) | Nifedipine n (%) | Unadjusted RD (95% CI) | Unadjusted RR (95% CI) | Adjusted RD (95% CI) | Adjusted RR (95% CI) |
|---|---|---|---|---|---|---|
| Composite maternal, all hypertensive disorders | 447 (6.6) | 63 (9.4) | 2.76 (0.48, 5.05) | 1.42 (1.10, 1.82) | 2.25 (0.37, 4.13) | 1.33 (1.07, 1.64) |
| Composite maternal, preeclampsia | 273 (11.8) | 43 (15.9) | 4.14 (−0.40, 8.71) | 1.35 (1.01, 1.82) | 3.96 (2.63, 5.28) | 1.32 (1.21, 1.45) |
| Composite maternal, gestational or chronic hypertension | 174 (3.9) | 20 (5.0) | 1.06 (−1.15, 3.26) | 1.27 (0.81, 1.99) | 1.58 (−0.58, 3.73) | 1.39 (0.91, 2.11) |
| Composite neonatal, all hypertensive disorders | 2947 (43.0) | 318 (46.1) | 3.10 (−0.80, 7.00) | 1.07 (0.98, 1.17) | −1.25 (−5.15, 2.64) | 0.97 (0.89, 1.06) |
| Composite neonatal, preeclampsia | 1261 (53.2) | 159 (55.6) | 2.39 (−3.71, 8.49) | 1.04 (0.94, 1.17) | −1.94 (−5.80, 1.91) | 0.96 (0.89, 1.04) |
| Composite neonatal, gestational or chronic hypertension | 1686 (37.6) | 159 (39.4) | 1.76 (−3.21, 6.73) | 1.05 (0.92, 1.19) | −1.09 (−6.70, 4.52) | 0.97 (0.83, 1.13) |

Strata are by diagnosis at treatment initiation (randomisation). The authors describe the maternal result as "largely driven by" eclampsia (1.6% versus 3.0%), HELLP syndrome (3.0% versus 4.3%) and renal failure requiring dialysis (1.0% versus 1.5%) (p. 7, Table 4). Maternal components from **Table 4** (p. 8), labetalol versus nifedipine: maternal mortality 0 (0) versus 0 (0); eclampsia 105 (1.6) versus 20 (3.0); HELLP syndrome 200 (3.0) versus 29 (4.3); stroke 10 (0.2) versus 0 (0); placental abruption 99 (1.5) versus 8 (1.2); renal failure requiring dialysis 69 (1.0) versus 10 (1.5); cells with <6 individuals suppressed. For the neonatal composite, there was no difference between groups when stratifying by gestational age at birth (≤34 weeks: aRR 1.02, 95% CI 1.00, 1.05; >34 weeks: aRR 0.90, 95% CI 0.80, 1.02; Supplement 2, Table S4, which prints <34 and ≥34) (p. 8).

**Table 5 — Secondary outcomes** (p. 9; nifedipine versus labetalol). n (%); adjusted by IPWRA.

| Outcome | Labetalol n (%) | Nifedipine n (%) | Adjusted RD (95% CI) | Adjusted RR (95% CI) |
|---|---|---|---|---|
| Requirement for additional antihypertensives | 1284 (19.0) | 316 (47.1) | 26.6 (23.6, 29.5) | 2.35 (2.20, 2.51) |
| Disease progression (gestational hypertension to preeclampsia) | 905 (31.3) | 65 (28.3) | 0.38 (−6.08, 6.83) | 1.01 (0.82, 1.24) |
| Iatrogenic preterm birth <37 weeks | 1832 (26.7) | 243 (35.2) | 7.01 (4.10, 9.92) | 1.26 (1.15, 1.38) |
| Iatrogenic preterm birth <34 weeks | 538 (7.9) | 88 (12.8) | 4.19 (3.53, 4.85) | 1.52 (1.44, 1.61) |
| Iatrogenic preterm birth <32 weeks | 269 (3.9) | 49 (7.1) | 2.48 (1.37, 3.59) | 1.62 (1.36, 1.93) |
| Iatrogenic preterm birth <28 weeks | 87 (1.3) | 19 (2.8) | 1.77 (1.39, 2.15) | 2.39 (2.04, 2.79) |
| Major congenital abnormality | 423 (6.2) | 51 (7.4) | 0.39 (−1.60, 2.37) | 1.05 (0.79, 1.40) |
| Neonatal hypoglycaemia | 1635 (23.9) | 153 (22.2) | −5.07 (−6.07, −4.07) | 0.79 (0.75, 0.83) |
| Birthweight ≤3rd centile | 722 (10.5) | 75 (10.9) | −0.60 (−2.10, 0.90) | 0.94 (0.81, 1.09) |

(Unadjusted estimates are also printed in Table 5 and are not transcribed here.)

**Sensitivity analyses** (p. 9): the composite maternal outcome "remained similar" in complete-case and per-protocol analyses; the composite neonatal outcome remained unchanged in all sensitivity analyses (Tables S1-S4, S6-S8, S10). By timing of first exposure, the maternal composite showed no difference for 11+0 to 19+6 weeks (aRR 0.95, 95% CI 0.65, 1.37), a 57% increase for 20+0 to 27+6 weeks (aRR 1.57, 95% CI 1.44, 1.71) and a 19% increase for 28+0 to 36+6 weeks (aRR 1.19, 95% CI 1.07, 1.32) (Supplement 2, Table S3). Adjusting for year of birth (post hoc) made "little difference" to the primary findings (maternal aRR 1.40, 95% CI 1.05, 1.87; p. 11; Table S5), and the propensity-score-matched analysis "yielded similar results" (p. 11). **E-value** for the primary maternal aRR: 1.99 (1.34 for the confidence limit closest to the null) (p. 9, Table S10).

## Figures

### Fig. 1 (page 5)
![Fig. 1](../source-figures/atkinson-2026-labetalol-nifedipine-pregnancy-australia/raw/fig-03-page-5.png)

*Fig. 1: Flowchart of participants. (Boxes transcribed from the page-5 render:) All pregnancy episodes in Victoria, Australia between 2009 - 2020 (n= 888,185) → total with diagnosed hypertensive disorder of pregnancy (n= 101,568) → exclusions (n=95,996: no recorded antihypertensive prescription n=91,913; prescribed other antihypertensive n=4,083) → population exposed to labetalol or nifedipine (n= 9,655) → exclusions (n=2,239: exposed <11 weeks' or ≥37 weeks' gestation n=2,219; missing data n=20) → population for analysis (n= 7,416) → randomised to labetalol (n=6,745) and to nifedipine (n=671). Source: Atkinson, Lindquist, Tong, Hiscock, Forsythe, Gordon, Walker, Chua, Cluver, Myers and Hastie (2026), eClinicalMedicine 96:104002, p. 5.*

*Figure from Atkinson et al. (2026), [original source](https://doi.org/10.1016/j.eclinm.2026.104002). Reproduced under CC BY 4.0.*

<!-- Docling ground truth (raw/) also holds 2 page-1 graphics, fig-01-page-1.png (the "Check for updates" badge) and fig-02-page-1.png (the "open access" badge), both label-less and non-substantive, preserved in raw/ for audit but excluded from this view. Docling also detected 6 tables, not copied to the manifest (wrapper v0.7 limitation); Tables 3 and 5 and part of Table 4 are transcribed under ## Results from the page renders. -->

### Supplementary materials
*Two supplements fold here per Convention 11 (not separate pages). Supplement 1, "Supplementary Methods" (`- Suppl (methods).docx`): the prespecified analysis plan, causal assumptions, DAGs, covariate-balance diagnostics, and the missing-data, imputation and bootstrapping approach, as the main text describes it. Supplement 2, the supplementary tables (`- Suppl (tables).docx`): Table S1 complete case sensitivity analysis; S2 per-protocol sensitivity analysis, excluding women who changed antihypertensive agent; S3 stratified by timing of randomisation; S4 stratified by timing of birth (neonatal outcomes); S5 adjusting for year of delivery; S6 excluding women with asthma; S7 restricting to first pregnancy episode per woman; S8 propensity score matching; S9 definitions used for primary and secondary outcomes; S10 E-values for point estimates and the 95% confidence limit closest to the null for the RRs and RDs of statistically significant primary and secondary outcomes. These titles and scopes are from the .docx supplements as read at ingest; the cross-model gate had no supplement extract and did not cover them.*

## Limitations

Author-stated (pp. 11-12):

- **Outpatient dispensing only**: in-hospital antihypertensives were not captured; the authors expect acute short-duration use not to change the findings, given the non-emergency focus.
- **No NICU admission data**: the neonatal composite was built from severe morbidities likely to lead to NICU admission, so less severe morbidity may be missed.
- **Pooled strata**: chronic and gestational hypertension were combined in stratified analyses because of small numbers (n < 5 in one arm for the maternal outcome among chronic hypertension).
- **Eleven-year pooling and prescribing change**: nifedipine became less commonly prescribed over the period (p. 9); adjusting for year of birth changed little (Table S5).
- **Selection of labetalol over nifedipine** ("suggesting possible selection bias"), with no clinical explanation identifiable from the data; the authors state they were "able to eliminate potential selection bias" by IPW balancing, and a propensity-score-matched sensitivity analysis gave similar results.
- **Imputation and bootstrap model dependence**: results depend on a correctly specified imputation model; complete-case analysis gave similar results (Table S1).
- **Unmeasured residual confounding and model misspecification**: no maternal blood pressure or laboratory measures; E-values are offered as evidence of robustness.
- **Generalisability to low-risk populations** (consumer-feedback paragraph of the Results, pp. 9-10): the authors emphasise that the study "was conducted in a very high-risk group of women (hypertension requiring pharmacological treatment) and examined relatively rare outcomes", and state: "It is important to note that these findings may not be generalisable to low-risk populations."

Source-internal inconsistencies, recorded as printed (not corrected):

- Study period: "an eleven-year period" (p. 11) versus pregnancy episodes from January 1, 2009 to December 31, 2020 (pp. 1, 3), which spans twelve years.
- Total pregnancies: 880,185 in the Results text (p. 7) versus 888,185 in Fig. 1 (p. 5).
- Fig. 1's first exclusion step does not reconcile arithmetically as printed (101,568 − 95,996 = 5,572, while the next box reads 9,655); the later steps do (9,655 − 2,239 = 7,416).
- Prior users plus new users: 1729 + 5688 = 7417, against 7416 included (p. 7).
- Iatrogenic preterm birth <28 weeks: the text gives "aRR 2.04, 95% CI 2.04, 2.79" (p. 8), Table 5 gives 2.39 (2.04, 2.79) (p. 9).
- Birthweight ≤3rd centile, labetalol: 772 (10.5) in Table 4 (p. 8) versus 722 (10.5) in Table 5 (p. 9).
- The composite definitions in the footnotes of Tables 3 and 5 include liver rupture (maternal) and bacterial sepsis (neonatal), which the Methods list on p. 4 does not; Table 4 lists a "Liver failure" component, named in neither the Methods list nor those footnotes.
- Mode of birth as a covariate: the analysis plan states "All potential confounders are pre-exposure or at exposure" and lists "Mode of birth (neonatal outcomes only)" among the "Covariates to be included in the selection model" (Supplement 1, Statistical Analysis Plan v2.3, "Target Trial Emulation"; Supplement 1 .docx as read at ingest, not covered by the cross-model gate); the paper adjusts all neonatal models for "mode of birth (for neonatal outcomes only)" (p. 4; Table 3 footnote, p. 8), while infants in the nifedipine group "were more likely to be born via planned caesarean section" (p. 7, Table 2). The main text gives a mediator rationale only for gestational age at birth (pp. 4-5) and states no reason for including mode of birth. In the vault's reading, mode of birth is fixed at delivery, after first dispensation, so if the drug affects it, adjusting for it would move the neonatal aRR away from the stated ATE; the source does not establish whether the drug affects mode of birth.
- Gestational age at birth as a covariate: footnote a of Supplement 2 Tables S1 (complete case), S2 (per-protocol), S3 (stratified by timing of randomisation) and S4 (stratified by timing of birth) reads "Neonatal models additionally adjusted for gestational age at birth and mode of delivery" (Supplement 2, footnote a under each of Tables S1-S4; Supplement 2 .docx as read at ingest, not covered by the cross-model gate, which applies also to the Tables S5-S7 footnote form below), whereas the main text states "Neonatal analyses were not adjusted for gestational age at birth due to its role as a mediator" (pp. 4-5), and the footnotes of Table 3 (p. 8) and Tables S5-S7 give mode of birth, without gestational age at birth, as the added neonatal covariate ("Neonatal models also adjusted for mode of birth"). The source does not say which description matches the fitted models.

Not stated by the authors (vault reading):

- **Inclusion conditioned on the pregnancy continuing past 20 weeks**: "All pregnancies continuing beyond 20 weeks' gestation are captured in the VPDC registry" (pp. 3-4); the analysis plan defines the source population as women who gave birth in Victoria in 2009-2020 (Supplement 1, Statistical Analysis Plan v2.3; as read at ingest, not cross-model verified), and pregnancy episodes with a missing birth date were excluded (p. 4), while eligibility and time zero open at first dispensation from 11+0 weeks (Table 1, p. 3). In the vault's reading, an exposed pregnancy that ended between first dispensation and 20 weeks cannot enter the cohort, so inclusion depends on an event after time zero; of the timing strata, only first exposure at 11+0 to 19+6 weeks is open to this.

## Connections

- [target-trial-emulation](../methods/target-trial-emulation.md) (uses) — the design applied here; the emulated protocol is Table 1.
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) — the target trial framework, cited as ref 17.
- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) — cited as ref 20 among the TTE background references.
- [src-leonard-2025-labetalol-nifedipine-pregnancy](src-leonard-2025-labetalol-nifedipine-pregnancy.md) — a different TTE of the same drug pair (chronic hypertension only; per the Leonard page, also U.S. commercial claims and new users initiating in the first 20 weeks), cited here as ref 57. Atkinson et al. note its similar sample size (N = 6724) and that it "showed no difference" in its examined outcomes, and that their own iatrogenic preterm birth finding "contrasts" with Leonard's null result for medically indicated preterm birth, adding that Leonard's chronic-hypertension-only population makes comparison "difficult" (p. 10). The two pages record different study populations and results.
- [src-ditosto-2026-antihypertensive-gestational-hypertension-botswana](src-ditosto-2026-antihypertensive-gestational-hypertension-botswana.md) — another antihypertensive-in-pregnancy TTE in the vault (initiation versus no initiation for non-severe gestational hypertension, per the DiTosto page), not a labetalol-versus-nifedipine comparison.
- [src-hernandez-diaz-2022-emulating-target-trial-pregnancy](src-hernandez-diaz-2022-emulating-target-trial-pregnancy.md) and [src-chiodo-2023-tte-perinatal-pharmacoepidemiology](src-chiodo-2023-tte-perinatal-pharmacoepidemiology.md) — the vault's pregnancy-TTE methods pages (not cited by this paper).
- [src-haneuse-2019-e-value-unmeasured-confounding](src-haneuse-2019-e-value-unmeasured-confounding.md) — the vault's E-value source page; this paper cites Linden, Mathur and VanderWeele (ref 48) and VanderWeele and Ding (ref 49) instead.
- [itt-vs-per-protocol](../comparisons/itt-vs-per-protocol.md) — the primary analysis is ITT, with a per-protocol sensitivity analysis that excludes crossovers.

## Common confusions

- **ITT (TTE) versus per-protocol (TTE)**: the primary contrast groups crossovers by the first drug dispensed, so it estimates the effect of initiating one drug versus the other; the per-protocol sensitivity analysis here is defined by excluding women who changed agent (Table S2 title; Supplement 2 as read at ingest, not cross-model verified), which the paper reports as giving a similar maternal result.
- **Confounding versus selection bias**: the paper uses "selection bias" for the preferential prescribing of labetalol, a treatment-choice mechanism it addresses by IPW balancing of measured covariates (p. 11); the vault's Disambiguation Dictionary separates confounding (a shared cause of exposure and outcome) from selection bias (conditioning on a common effect), so a reader should map the paper's wording to the mechanism it describes rather than to the vault term.
- **ATE versus ITT label**: the paper's "ATE" and the vault's `estimand: ITT` describe the same primary contrast here (see ## Identification), with the caveat that the neonatal models also adjust for mode of birth (see ## Limitations); ATE refers to the population the effect is averaged over, ITT to how deviations after first dispensation are handled.
- **Effect modification versus stratifying on a mediator**: the paper reports the neonatal composite by gestational age at birth (≤34 versus >34 weeks; p. 8, Supplement 2, Table S4), while stating that neonatal analyses were not adjusted for gestational age at birth "due to its role as a mediator" (pp. 4-5) and reporting more iatrogenic preterm birth with nifedipine than with labetalol (p. 9, Table 5). In the vault's reading these strata are defined by a variable the paper treats as affected by treatment, so they are not effect-modification strata by a baseline variable, and the stratum estimates are not to be read as evidence that the neonatal effect does not differ between baseline subgroups.

## Quotes

> "Among women with hypertension in pregnancy, nifedipine was associated with an increased risk of poor maternal outcomes and iatrogenic preterm birth when compared with labetalol." (p. 1, Summary, Interpretation)

> "As this was an observational study emulating a target trial, no randomisation occurred. However, we balanced covariates between groups using inverse probability-weighting (IPW)." (p. 4, Randomisation and masking)

> "Neonatal analyses were not adjusted for gestational age at birth due to its role as a mediator (aside from birthweight centile for gestational age)." (pp. 4-5, Covariates)

> "However, we were able to eliminate potential selection bias by performing inverse probability-weighting to balance the groups across key covariates." (p. 11, Discussion)

> "However, it is possible that unmeasured residual confounding or model misspecification could have led to bias in estimating the average treatment effect." (p. 11, Discussion)

> "Future clinical trials are required to validate these findings." (p. 1, Summary, Interpretation)

## Open Questions

- 23.3% of included women were already taking an antihypertensive before first dispensation of a study drug (p. 7); the paper does not report results restricted to new users. How would a new-user restriction, as in Leonard 2025, change the comparison?
- The per-protocol sensitivity analysis is defined by excluding women who changed agent (Table S2 title); the main text does not describe weighting for post-baseline deviation, so it is open how this analysis relates to a per-protocol effect in the target-trial sense.
- The maternal composite risk ratio differs by timing of first exposure (aRR 0.95 at 11+0 to 19+6 weeks, 1.57 at 20+0 to 27+6, 1.19 at 28+0 to 36+6); the paper does not discuss this pattern further.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->


<!-- Tier-1 8Q light review (per CLAUDE.md §Workflow rules) -->
<!--
Q1 Source-grounding: YES. Every claim traces to atkinson2026comparisonsafetyoral (sole source). Connections to other vault pages state only what those pages or this paper's reference list support.

Q2 Out-of-source: YES. No external knowledge introduced. The paradigm/estimand mapping is labelled as the vault's classification; the arithmetic checks under Limitations are computed from printed numbers and labelled as such.

Q3 Term-drift: YES. "Target trial emulation", "intention-to-treat", "per-protocol", "inverse probability weighting", "doubly robust", "E-value" used per vault conventions; the paper's own use of "selection bias" for treatment channelling is flagged in Common confusions rather than adopted.

Q4 Common confusions: YES. ITT vs per-protocol (TTE), Confounding vs Selection bias, and ATE vs ITT label addressed (source page: row citations not required).

Q5 Quantitative fidelity: YES. Tables 3 and 5 and the Table 4 maternal components transcribed from the page renders (pp. 8-9), since the text layer misaligns table columns; Fig. 1 counts from the page-5 render; prose numbers from the text layer. Source-internal inconsistencies recorded as printed, not corrected.

Q6 Negation & qualification fidelity: YES. "may have a better safety profile", "no difference", "remained similar", "Future clinical trials are required" preserved.

Q7 Causal vs associational language: YES. Results are reported, as the paper reports them, as associations ("associated with"); the paper frames its design causally (ATE, potential outcomes) and the page keeps both registers without upgrading result statements.

Q8 Cross-page conflict: NO conflict with a canonical page (no canonical page covers this comparison). Compared with src-leonard-2025-labetalol-nifedipine-pregnancy (cross-verified, same drug pair, different study): different population (chronic hypertension only, U.S. claims, new users initiating in the first 20 weeks, versus all hypertensive disorders, Victoria, 11+0 to 36+6 weeks, prior users allowed) and different results (Leonard: composite RR 1.03, medically indicated preterm birth RR 1.00; Atkinson: maternal composite aRR 1.33, iatrogenic preterm birth aRR 1.26). Treated as a faithful source difference; neither page rewritten. Atkinson's own description of Leonard (N = 6724, no difference in examined outcomes) is consistent with the Leonard page.

RESULT: 8/8 pass. No flags.

MANTRA DISPOSITION:
- paradigm: Robins. Candidates Robins / Rubin / hybrid; the paper does not self-classify (potential outcomes framework for the ATE, DAGs for covariates, TTE design with IPW-based estimation). Filed with the vault's applied-TTE convention and hedged in ## Identification. no-downgrade: a filing label; the page's described design, estimand, assumptions and results are unchanged if it is wrong.
- estimand: ITT. The paper labels its estimand ATE (Table 1, p. 5) under an intention-to-treat primary analysis; per-protocol is a sensitivity analysis, not co-primary. Hedged in ## Identification. no-downgrade: both labels are the paper's own words for the same primary contrast, so a reader would not misread the analysis.
- Negative assertion "the main text does not name the assumptions individually": scope = full main text read (pp. 1-12 text layer); Supplement 1 not read, and the page says so.
-->
