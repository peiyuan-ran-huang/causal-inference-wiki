---
title: "Safety of antihypertensive medication for the management of non-severe gestational hypertension among pregnant individuals in Botswana — emulating a series of target trials"
type: source
tags:
  - TTE
  - pregnancy
  - perinatal
  - pharmacoepidemiology
  - gestational-hypertension
  - antihypertensive
  - immortal-time-bias
  - selection-bias
  - sequential-trial-emulation
  - ITT
  - IPTW
  - causal-inference
  - observational
  - Botswana
  - Sub-Saharan-Africa
created: 2026-06-20
last_updated: 2026-11-10
status: cross-verified
sources:
  - ditosto2026safetyantihypertensivemedication
citation_key: ditosto2026safetyantihypertensivemedication
study_design: TTE
doi: 10.1111/ppe.70079
pmid: 41121542
paradigm: Robins
estimand: ITT
audit_scope: facts-only
audited_on: 2026-06-20
audited_by: opus-confirming-ci-audit-v1
cross_model_verified_by: codex(gpt-6.1-sol)
cross_model_verified_on: 2026-11-10
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-11-10 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1111/ppe.70079](https://doi.org/10.1111/ppe.70079) · [PubMed 41121542](https://pubmed.ncbi.nlm.nih.gov/41121542/)

# Safety of antihypertensive medication for the management of non-severe gestational hypertension among pregnant individuals in Botswana — emulating a series of target trials

**DiTosto JD, Zash R, Jacobson DL, Johnson K, Diseko M, Mayondi G, Mabuta J, Mmalane M, Makhema J, Mumford SL, Lockman S, Shapiro R, Caniglia EC.** *Paediatric and Perinatal Epidemiology.* 2026;40(2):248-260. doi:10.1111/ppe.70079 (The PMID in this page's frontmatter is not printed in the article PDF and was not checked against it.)

## TL;DR

A sequential target trial emulation in the Tsepamo study (Botswana, 2014-2022) estimated the safety of initiating antihypertensive medication for non-severe gestational hypertension (systolic 140-159 mmHg or diastolic 90-109 mmHg, ≥20 weeks' gestation) on adverse birth outcomes. Twelve weekly trials were emulated with enrolment from 24 to 35 weeks' gestation, comparing initiation versus no initiation. In pooled analyses (1676 initiator and 5211 non-initiator person-trials), antihypertensive initiation was not associated with increased risk of stillbirth (adjusted RR 0.92 [95% CI 0.68, 1.19]) or SGA (1.09 [0.97, 1.23]), with similar null findings for secondary outcomes.

## Background

Hypertensive disorders of pregnancy affect nearly one in five pregnancies, causing significant maternal and neonatal morbidity and mortality. While antihypertensive treatment for severe HDP is widely accepted, the benefits of treating non-severe gestational hypertension (elevated blood pressures between 140 and 159 systolic or 90-109 diastolic) remain debated. Antihypertensive medication may prevent progression to severe hypertension and thereby reduce adverse birth outcomes, but safety concerns include maternal hypotension, reduced uteroplacental perfusion, and potential foetal growth restriction from decreased uterine blood flow.

The 2018 WHO endorsement of treatment for non-severe gestational hypertension was based on a Cochrane review where most included trials also enrolled individuals with severe or chronic hypertension. The CHIPS trial found that antihypertensive initiation reduced adverse outcomes among individuals with chronic or gestational hypertension, but only 25% of the cohort (N = 251) had gestational hypertension, limiting generalisability.

Observational studies on antihypertensive use among individuals with non-severe gestational hypertension, particularly in Sub-Saharan Africa, are limited and inconsistent. A prior case-control study in Botswana using Tsepamo data reported higher odds of antihypertensive use among cases with SGA or stillbirth, but that analysis may have been susceptible to immortal time bias (defining use as use at any time after the diagnosis of gestational hypertension) and selection bias (excluding individuals who later developed severe gestational hypertension). Target trial emulation can reduce these biases by explicitly designing hypothetical trials to leverage observational data.

## Methods

### Eligibility criteria

Pregnant individuals were eligible if they: (1) presented to antenatal care before 20 weeks' gestation, (2) had a singleton pregnancy, (3) had at least two elevated non-severe blood pressure readings with the first elevated reading occurring at or after 20 weeks' gestation and one elevated reading within 1 week of the trial start (e.g., for the 24-week trial, between 23 weeks 0 days and 24 weeks 6 days), (4) had no history of chronic hypertension or elevated blood pressure before 20 weeks, (5) had no prior use of antihypertensive medications, (6) had no prior or current severe blood pressure reading, and (7) had no evidence of proteinuria.

The emulation differed from the target trial in that participants also had to receive antenatal care at one of the Tsepamo study sites. The study lacked data on pre-eclampsia diagnosis timing; individuals with pre-eclampsia were included with the assumption that pre-eclampsia developed after enrolment (tested in a sensitivity analysis).

### Treatment strategies

(1) Initiate antihypertensives at baseline; (2) refrain from taking antihypertensives at baseline. Initiation was defined as the first prescription of methyldopa, nifedipine, or hydralazine after non-severe gestational hypertension.

### Assignment procedure

Participants were assumed to be randomly assigned at baseline within levels of baseline confounders, emulated via stabilised inverse probability of treatment weighting (IPTW). The treatment model included: maternal age (<18, 18-35, ≥35 years), parity (nulliparous vs parous), history of preterm birth or stillbirth, occupation (salaried vs other/unknown), HIV status, trimester of first antenatal care visit (first [<12 weeks] vs second [12-20 weeks]), first trimester weight (<50, 50-80, ≥80 kg), systolic and diastolic blood pressure at the first non-severe gestational hypertensive reading and at the qualifying reading within 1 week of trial start (modelled using restricted cubic splines with three knots), delivery site (urban vs rural), and calendar year of delivery (2014-2016, 2017-2019, 2020-2022).

### Follow-up period

Followed from baseline (gestational week of trial start) until outcome of interest or discharge from birth hospitalisation.

### Outcome

**Primary**: risk of stillbirth and birth of an infant small for gestational age (SGA).

**Secondary**: very small for gestational age (VSGA), preterm birth, very preterm birth, in-hospital neonatal death, development of severe gestational hypertension.

Outcome definitions: stillbirth = Apgar scores of 0 and 0 at 1 and 5 min; SGA = birth weight below the 10th percentile for gestational age; VSGA = birth weight below the 3rd percentile; preterm birth = birth at <37 weeks; very preterm birth = birth at <32 weeks; neonatal death = deaths before 28 days after birth among infants who never left the hospital; severe gestational hypertension = blood pressure reading of ≥160 mmHg systolic and/or ≥110 mmHg diastolic ≥20 weeks' gestation.

### Causal contrast (estimand)

The observational analogue to the intention-to-treat effect: the effect of initiating versus not initiating antihypertensives at baseline. The study does not estimate a per-protocol effect.

### Analysis plan

Sequential target trial emulation with 12 weekly trials (enrolment from 24 to 35 weeks' gestation). An individual could be eligible for multiple sequential trials: classified as a non-initiator in weeks before initiating, and as an initiator in the week they started treatment. This approach avoids immortal time bias by aligning follow-up with treatment initiation.

Baseline covariates were updated at the start of each trial. Data from all trials were pooled into a single weighted log-binomial regression model including "trial week" (values 1-12) as a covariate. 95% CIs were obtained using bootstrapping with 200 samples. For very preterm birth (<32 weeks), only seven trials (24-30 weeks) were emulated.

Software: SAS 9.4 (analyses); RStudio (figures).

**Sensitivity analyses** (four):
1. Required both elevated blood pressure readings to occur within 1 week of each other (stricter timing).
2. Required antihypertensive initiation on the same day as the second elevated blood pressure reading (minimise residual immortal time bias).
3. Excluded all individuals ever diagnosed with pre-eclampsia.
4. Revised eligibility assessment to occur at the end of the trial week.

## Identification

The paper states only the assignment assumption, in Table 1. The other conditions below are the standard target-trial conditions, listed here as an editorial reading, not as statements by the authors:

- **Conditional exchangeability** (no unmeasured confounding given measured baseline covariates): participants are assumed randomly assigned within levels of the measured covariates listed in the IPTW model. The authors acknowledge that "residual confounding may prevent a causal interpretation of our findings, as there may have been unmeasured clinical characteristics related to decisions on antihypertensive initiation and risk of adverse birth outcomes" (p. 254).
- **Positivity**: each treatment strategy has nonzero probability within covariate strata at each trial week.
- **Consistency**: the observed outcome under the received treatment strategy equals the counterfactual outcome.
- **No interference**: pregnancy outcomes for one individual are unaffected by others' treatment.

The central methodological contribution is the prevention of **immortal time bias** and **selection bias** through sequential target trial emulation with weekly recruitment. The prior case-control study in Botswana (Johnson et al. 2022, ref 13) defined antihypertensive use as use at any time after diagnosis, potentially introducing immortal time bias (which "typically causes bias away from the null," making the exposure appear harmful; the authors add that this bias "has recently been demonstrated in an example of antibiotics and preterm birth", citing Caniglia et al., ref 17), and excluded individuals who developed severe gestational hypertension, potentially introducing selection bias.

## Results

### Study population

Of 23,436 pregnant individuals eligible for any target trial, 1676 (7.1%) initiated antihypertensive medication at some point between 24 and 35 weeks 6 days. This corresponds to **1676 initiator person-trials** and **5211 non-initiator person-trials** (6887 total person-trials). The percentage of initiators increased throughout pregnancy: 4.2% (52/176) in Week 24 compared to 11.8% (103/978) in Week 35.

Initiators and non-initiators had similar baseline characteristics, except that initiators were more likely to receive antenatal care at a rural site and were less likely to deliver between 2020 and 2022 (Table 2). Nearly all initiators (94.6%, N = 1585) were prescribed methyldopa; less commonly nifedipine (7.0%, N = 118) or hydralazine (0.2%, N = 3). Median gestational age at initiation was 32 weeks for all three agents, with IQR 30-34 (hydralazine wider at 27-35, possibly reflecting its small N=3).

### Baseline characteristics (Table 2 key values)

| Characteristic | Overall (6887) | Initiators (1676) | Non-initiators (5211) |
|---|---|---|---|
| Maternal age <18 years | 2382 (34.6%) | 565 (33.7%) | 1817 (34.9%) |
| Maternal age 18-35 years | 2977 (43.2%) | 741 (44.2%) | 2236 (42.9%) |
| Maternal age ≥35 years | 1528 (22.2%) | 370 (22.1%) | 1158 (22.2%) |
| Nulliparous | 2824 (41.0%) | 672 (40.1%) | 2152 (41.3%) |
| Living with HIV | 1422 (20.6%) | 328 (19.6%) | 1094 (21.0%) |
| Rural site | 3200 (46.5%) | 913 (54.5%) | 2287 (43.9%) |
| SBP/DBP at diagnosis, median (IQR) | 141 (134-146) / 90 (81-93) | 141 (134-146) / 90 (84-93.5) | 141 (133-146) / 90 (80-93) |
| SBP/DBP at trial start, median (IQR) | 142 (135-147) / 91 (84-94) | 144 (140-149) / 93 (88-97) | 141 (133-146) / 90 (82-93) |

### Primary outcomes (pooled adjusted RR, initiators vs non-initiators)

| Outcome | Initiators events/total (%) | Non-initiators events/total (%) | Pooled adjusted RR (95% CI) |
|---|---|---|---|
| Stillbirth | 111/1474 (7.5%) | 269/5211 (5.2%) | **0.92 (0.68, 1.19)** |
| SGA | 467/1665 (28.0%) | 1141/5175 (22.0%) | **1.09 (0.97, 1.23)** |

*(Denominators are outcome-specific per Table 4 and differ from the 1676/5211 total person-trial counts reported in the Results text, which summarise across all trials; Table 4's denominators vary by outcome (initiators: stillbirth 1474, SGA 1665, neonatal death 1541); the article's main text does not explain why they differ (the supplement was not checked). The Results narrative separately reports descriptive cross-trial counts, e.g., stillbirth 6.6% (N = 111) among all 1676 initiator person-trials, via the supplemental Table S1.)*

### Secondary outcomes (pooled adjusted RR)

| Outcome | Pooled adjusted RR (95% CI) |
|---|---|
| Very SGA (VSGA) | **1.05 (0.88, 1.25)** |
| Preterm birth | **1.09 (0.96, 1.22)** |
| Very preterm birth | **1.05 (0.78, 1.47)** |
| Neonatal death | **1.23 (0.68, 2.24)** |
| Severe gestational hypertension | **0.88 (0.74, 1.07)** |

### Sensitivity analyses (Table 4, stillbirth pooled aRR)

| Sensitivity analysis | Pooled aRR (95% CI) |
|---|---|
| S1: Require elevated BPs within 1 week | 0.65 (0.46, 1.17) |
| S2: Initiate on same day as elevated BP | 0.82 (0.58, 1.11) |
| S3: Exclude those ever diagnosed with pre-eclampsia | 0.61 (0.38, 1.02) |
| S4: Assess eligibility at end of trial week | 0.99 (0.75, 1.34) |

*(Note: for S3, the source Results text [p. 252] reports the stillbirth upper CI bound as 1.11 whereas Table 4 reports 1.02, an internal discrepancy in the source; the value above follows Table 4.)*

SGA risk ratios were similar to the primary analysis across sensitivity analyses. The notable exception: the aRR for very preterm birth was 0.66 (95% CI 0.38, 1.02) in S3 (excluding pre-eclampsia), compared to 1.05 (0.78, 1.47) in the primary analysis.

### Subgroup analyses (exploratory, limited sample sizes)

Stillbirth aRR was lower than primary analysis among individuals living with HIV (0.64 [0.43, 1.03]), <50 kg first trimester weight (0.54 [0.28, 0.97]), and ≥80 kg first trimester weight (0.65 [0.42, 1.01]). SGA aRR was higher among those <50 kg (1.57 [1.10, 2.02]). Results were consistent across parity subgroups.

## Figures



### Figure 1 (page 7) — Forest plots for primary and exploratory outcomes
*Adjusted risk ratios and 95% confidence intervals for primary and exploratory outcomes comparing antihypertensive initiation to no initiation between 24 and 35 weeks' gestation. (A) Stillbirth; (B) Small for Gestational Age; (C) Very Small for Gestational Age; (D) Preterm birth. Source: DiTosto et al. (2026), Paediatr Perinat Epidemiol, p. 254.*

### Figure 2 (page 8) — Forest plots for exploratory outcomes
*Adjusted risk ratios and 95% confidence intervals for exploratory outcomes. (A) Very Preterm Birth; (B) Neonatal Death; (C) Severe Gestational Hypertension. Source: DiTosto et al. (2026), Paediatr Perinat Epidemiol, p. 255.*

### Table 1 (page 4) — Target trial protocol and emulation
*Protocol of target trial and emulation using observational data from the Tsepamo study. Transcribed inline in Methods. Source: DiTosto et al. (2026), Paediatr Perinat Epidemiol, p. 251.*

### Table 2 (page 6) — Baseline characteristics
*Baseline characteristics of antihypertensive initiators and non-initiators. Key values transcribed in Results. Source: DiTosto et al. (2026), Paediatr Perinat Epidemiol, p. 253.*

### Table 3 (page 6) — Antihypertensive types
*Frequency of initiating each type of antihypertensive. Transcribed in Results. Source: DiTosto et al. (2026), Paediatr Perinat Epidemiol, p. 253.*

### Table 4 (pages 9-11) — Primary and sensitivity analyses
*Primary and sensitivity analyses of risk ratios for all outcomes. Key values transcribed in Results. Source: DiTosto et al. (2026), Paediatr Perinat Epidemiol, pp. 256-258.*

## Limitations

Author-stated limitations (Comment section, §§4.3 Limitations of the Data and 4.4 Interpretation, pp. 253-259):

1. **Prescribing-practice data unavailable**: clinicians in Botswana may delay initiating antihypertensive medication for non-severe elevated blood pressure, opting to wait for subsequent high readings. This may explain the increase in initiators with progressing gestational weeks.
2. **Residual confounding**: despite adjusting for a wide range of time-varying covariates, "residual confounding may prevent a causal interpretation of our findings, as there may have been unmeasured clinical characteristics related to decisions on antihypertensive initiation and risk of adverse birth outcomes" (p. 254). Confounding by indication is specifically noted: "more severe clinical presentations among those who initiated antihypertensives may have gone unmeasured."
3. **Pre-eclampsia timing unavailable**: the Tsepamo study lacks data on when pre-eclampsia was diagnosed; addressed via sensitivity analysis excluding all individuals ever diagnosed with pre-eclampsia.
4. **Residual immortal time bias**: target trial emulations were defined on the gestational-week scale (1-week enrolment windows), not day-scale, which may leave residual immortal time bias. The authors tested this in sensitivity analyses "requiring stricter criteria and shorter time periods for enrolment": the results "were not appreciably different, though confidence intervals were wide" (p. 259).
5. **Limited generalisability**: distinctive Botswana cohort characteristics including higher incidence rates of study outcomes, elevated baseline HIV prevalence, and predominant use of methyldopa rather than other agents more commonly prescribed elsewhere.
6. **Iatrogenic vs spontaneous preterm birth not distinguishable**: the study included very preterm birth (<32 weeks) as a secondary outcome since most births before 32 weeks are spontaneous.
7. **Differential effects by antihypertensive type**: methyldopa (94.6% of initiators) "may be less effective at preventing severe hypertension than other agents" (p. 259).
8. **Modest reduction in severe hypertension**: only a 12% reduced risk (aRR 0.88 [95% CI 0.74, 1.07]) of developing severe gestational hypertension, compared to the 30-70% reduction reported in a meta-analysis of randomised trials (ref 26). The authors suggest "the primary benefit may be limited to blood pressure control" and that the modest reduction may explain why associations with other outcomes were also modest.

## Connections

- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) (uses) — the general TTE framework this study operationalises
- [src-hernandez-diaz-2022-emulating-target-trial-pregnancy](src-hernandez-diaz-2022-emulating-target-trial-pregnancy.md) — foundational pregnancy-specific TTE methodological framework (related context; the study's own sequential weekly emulation follows Caniglia et al., ref 17, rather than citing this paper directly)
- [src-chiodo-2023-tte-perinatal-pharmacoepidemiology](src-chiodo-2023-tte-perinatal-pharmacoepidemiology.md) — companion perinatal pharmacoepidemiology TTE methods piece
- [src-wood-2023-treatment-decision-design](src-wood-2023-treatment-decision-design.md) — treatment-decision design for perinatal interventions
- [src-leonard-2025-labetalol-nifedipine-pregnancy](src-leonard-2025-labetalol-nifedipine-pregnancy.md) — sibling pregnancy-TTE study (labetalol vs nifedipine)
- [ip-weighting](../methods/ip-weighting.md) (uses) — stabilised IPTW for confounding adjustment
- [consistency](../assumptions/consistency.md) (assumes) — consistency assumption under the emulated treatment strategies
- Pitfall (page not yet created): [immortal-time-bias](../pitfalls/immortal-time-bias.md) (contradicts) — the central preventable bias this study addresses via sequential trial emulation
- Assumption: [positivity](../assumptions/positivity.md) (assumes)

## Common confusions

Related distinctions:

- **ITT vs Per-protocol** — This study estimates only the observational analogue to the **intention-to-treat effect** (initiation vs no initiation at baseline, regardless of subsequent adherence). It does not estimate a per-protocol effect. The paper explicitly states "the observational analogue to the intention-to-treat effect" (p. 249) and "[i]ntention-to-treat analysis" (Table 1). The contrast is Hernández-Díaz et al. (2022), which co-primaries both ITT and per-protocol effects (per that paper's own source page; not stated in DiTosto et al.). Editorial note, not from the paper: in this applied study, the per-protocol effect would require censoring at treatment deviation and adjusting for adherence predictors, which was not performed.

- **Confounding vs Selection bias** — The study's central methodological motivation is preventing **immortal time bias** and **selection bias** through sequential target trial emulation. The prior case-control study of antihypertensive use in Botswana (Johnson et al. 2022, ref 13) was susceptible to both: immortal time bias from defining use as use at any time after the diagnosis of gestational hypertension ("typically causes bias away from the null," making the exposure appear harmful), and selection bias from excluding individuals who later developed severe gestational hypertension (editorially, conditioning on a post-treatment variable). Residual **confounding** by indication (more severe unmeasured clinical presentations among initiators) remains a limitation despite IPTW adjustment.

## Quotes

> "antihypertensive medication initiation between 24 and 35 weeks' gestation for non-severe gestational hypertension was not associated with increased risk of adverse birth outcomes." (p. 249, Conclusions)

> "Observational studies on antihypertensive use among individuals with non-severe gestational hypertension, particularly in Sub-Saharan Africa, are limited and inconsistent." (p. 249)

> "analyses of observational data may be susceptible to immortal time bias by classifying medication use as any time during pregnancy or selection bias by excluding individuals who later developed severe gestational hypertension." (p. 249)

> "residual confounding may prevent a causal interpretation of our findings, as there may have been unmeasured clinical characteristics related to decisions on antihypertensive initiation and risk of adverse birth outcomes." (p. 254)

> "methyldopa was the predominant medication prescribed, which may be less effective at preventing severe hypertension than other agents." (p. 259)

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

## Open Questions

1. Would day-level (rather than week-level) sequential trial emulation meaningfully reduce the residual immortal time bias acknowledged by the authors, or is the week-level definition adequate given the clinical context of infrequent prenatal visits?
2. How does the very high methyldopa use (94.6%) in Botswana limit comparisons with settings where labetalol or nifedipine are first-line? Could there be differential effects on SGA by antihypertensive type?
3. The 12% reduced risk of severe gestational hypertension (aRR 0.88 [0.74, 1.07]) is substantially lower than the 30-70% reductions from RCT meta-analyses — is this entirely due to confounding by indication, or could it reflect a genuinely different treatment effect in this population (e.g., methyldopa efficacy, HIV comorbidity, nutritional status)?
4. The pre-eclampsia sensitivity analysis (S3) notably shifted the very preterm birth aRR from 1.05 to 0.66 — what does this suggest about pre-eclampsia as a mediator or effect modifier in the causal pathway?
5. How should the discrepancy between this sequential TTE study (null findings) and the prior Botswana case-control study (higher odds of antihypertensive use among SGA/stillbirth cases) be interpreted — as evidence that immortal time bias and selection bias explained the prior positive associations?

<details>
<summary>Maintenance history</summary>

- 2026-06-21 [hardening-sweep]: 3 confirmed fidelity fixes applied (Fig 1 caption capitalization; §4.3 → §§4.3+4.4 limitation-source label; HD2022 → Caniglia ref 17 attribution in ## Connections + ## Common confusions). (report _meta/audit-reports/2026-06-21-hardening-sweep-ditosto-2026.md)

</details>



