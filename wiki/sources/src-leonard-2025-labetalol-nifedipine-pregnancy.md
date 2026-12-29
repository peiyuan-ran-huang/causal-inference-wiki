---
title: "Comparative effectiveness and safety of labetalol versus nifedipine for treatment of chronic hypertension during pregnancy"
type: source
tags: [TTE, RWE, pregnancy, chronic-hypertension, labetalol, nifedipine, IPTW, pharmacoepidemiology, claims-data, selection-bias, ITT]
created: 2026-06-20
last_updated: 2026-12-28
status: cross-verified
sources: [leonard2025comparativeeffectivenesssafety]
citation_key: leonard2025comparativeeffectivenesssafety
study_design: TTE
paradigm: Robins
estimand: ITT
doi: 10.1016/j.jacadv.2025.102054
pmid: 40772922
audit_scope: facts-only
audited_on: 2026-06-20
audited_by: opus-confirming-ci-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-28, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1016/j.jacadv.2025.102054](https://doi.org/10.1016/j.jacadv.2025.102054) · [PubMed 40772922](https://pubmed.ncbi.nlm.nih.gov/40772922/)

# Comparative effectiveness and safety of labetalol versus nifedipine for treatment of chronic hypertension during pregnancy

## TL;DR

An applied **target-trial-emulation** study (Leonard, Hernández-Díaz, Bateman et al.) comparing **new users of labetalol vs nifedipine** for chronic hypertension in pregnancy, using the U.S. **Merative MarketScan Commercial** claims database (2007-2022) and **stabilized inverse-probability-of-treatment weighting (IPTW)** for confounding control. Among **6,724** pregnant individuals (labetalol n=5,504 [82%]; nifedipine n=1,220 [18%]), the two first-line agents had **similar effectiveness and safety**: the composite effectiveness outcome (severe preeclampsia/eclampsia, medically indicated preterm birth, placental abruption, or stillbirth) occurred in 42% (labetalol) vs 44% (nifedipine), **IPTW-adjusted RR 1.03 (95% CI 0.96-1.11)**, RD 1.35 per 100 births (95% CI −1.76 to 4.45); the safety outcome (infant small for gestational age, SGA) occurred in 13% vs 12%, **IPTW-adjusted RR 0.98 (95% CI 0.82-1.16)**, RD −0.26 per 100 births (95% CI −2.33 to 1.81). Conclusion: agent selection should rest on patient/physician preference, side effects, regimen, and access.

## Background

Chronic hypertension affects a growing proportion of pregnancies and is implicated in rising U.S. pregnancy-related morbidity/mortality. U.S. and European guidelines recommend medication treatment to a target BP <140/90 mm Hg, with **labetalol or nifedipine as first-line therapy** (methyldopa is a first-line option for some bodies but was removed by ACOG in 2019). Both are vasodilators of differing mechanism; labetalol (combined α/β-blocker) also reduces cardiac output and renin release. **No large RCT** has compared labetalol vs nifedipine head-to-head for chronic hypertension in pregnancy — the low prevalence of chronic hypertension in pregnancy (~2%-3%) and low outcome incidence make such trials difficult. The authors therefore generate real-world evidence from nationwide observational data via target trial emulation.

## Methods

A comparative-effectiveness observational study designed with the **target-trial-emulation framework** (the hypothetical pragmatic RCT specified first, then emulated with observational data; see Table 1 below).

**Data source**: Merative MarketScan Commercial claims (2007-2022) — inpatient/outpatient services, outpatient pharmacy fills, enrollment. Live births + stillbirths identified; gestational duration estimated; live-birth and infant records linked. Included individuals with continuous insurance enrollment from 90 days pre-pregnancy through 28 days after birth, continuous pharmacy coverage 90 days pre-pregnancy to 20 weeks' gestation (exposure period), giving birth Feb 1 2008 – Dec 31 2022. Chronic hypertension by ICD-9/10-CM codes (401, 642.0, 642.7, I10, O10.0, O11); a prior validation found high validity (sensitivity 88%, specificity 99%, PPV 89%, NPV 99%). Stanford IRB approval.

**Target-trial protocol (Table 1, Hernán-Robins 7-component)**:

| Component | Target trial | Emulation |
|---|---|---|
| Eligibility | Enrollment May 1 2007 – Apr 30 2022; pregnant 4-20 weeks; chronic-hypertension dx 90 days pre-pregnancy to 20 weeks; not taking an oral antihypertensive at enrollment | Same, except restricted to live birth/stillbirth Feb 1 2008 – Dec 31 2022; pregnancy + chronic hypertension identified by diagnosis/procedure codes; no oral-antihypertensive dispensation 90 days pre-pregnancy to first treatment date |
| Treatment strategies | Initiate labetalol or nifedipine during first 20 weeks of pregnancy, continue as medically indicated | Same, based on pharmacy dispensations (new users, not dispensed both on the same date) |
| Assignment | Open-label random assignment to labetalol or nifedipine | Treatment groups assumed comparable conditional on baseline characteristics |
| Follow-up | Starts at treatment assignment; ends 28 days after end of pregnancy or LTFU | Starts at treatment dispensation; same except excluding individuals without a live birth/stillbirth |
| Outcome | Primary effectiveness: composite of severe preeclampsia/eclampsia, medically indicated preterm birth, placental abruption, or stillbirth. Primary safety: small for gestational age. Secondary: composite components | Same, by diagnosis/procedure codes |
| Causal contrast | Intention-to-treat effects | Observational equivalent to intention-to-treat effects |
| Analysis plan | Estimate outcome risks per group, compare via risk ratios and risk differences; adjust for censoring (LTFU) | Same, except complete-case analysis (non-missing region) and adjustment for confounders |

**Statistical analysis**: generalized linear models, binomial distribution — log link for **risk ratios (RR)**, identity link for **risk differences (RD)**, each unadjusted and adjusted. Primary confounding adjustment = **stabilized IPTW** (weights = inverse probability of received treatment); propensity scores trimmed at bounds (0.1, 0.9) for positivity; stabilized weights via the **WeightIt** R package. **High-dimensional propensity scores (hdPS)** used as an *additional* adjustment approach (empirically selected confounders from diagnoses/procedures/medications). Confounders prespecified a priori with a DAG (Supplemental Figure 1): birth year, age, U.S. region, chronic comorbidities (weighted obstetric comorbidity score + indicators), other BP-affecting/comorbidity-marker medications (aspirin, insulin, metformin, glyburide, anti-inflammatories, mood-disorder meds), and 2-week-interval week-of-initiation. Secondary analyses in restricted cohorts (preexisting diabetes; comorbidity score ≥5) and a post hoc <14-week-initiation subset. R 4.1.1.

## Identification

Emulation targets the **intention-to-treat effect** of initiating nifedipine vs labetalol (labetalol = reference). Identification rests on **conditional exchangeability** after adjustment for the prespecified confounders via stabilized IPTW (and the supplementary hdPS), **positivity** (PS trimming at 0.1/0.9 to keep all members eligible for either treatment), and **consistency / well-defined interventions** (new-user, active-comparator design with a target-trial protocol). The new-user active-comparator design minimizes **confounding by indication** (both drugs are first-line, plausibly used interchangeably by provider preference; measured severity-correlated characteristics were comparable between groups). A key residual threat is **selection bias from conditioning on live birth/stillbirth** (an event occurring after treatment initiation), which the authors argue should not bias the *direct effect* because early pregnancy losses are not expected to be differential by treatment.

## Results

**Cohort** (Figure 1; Table 2): 6,724 individuals — **labetalol n=5,504 (82%)**, **nifedipine n=1,220 (18%)**. Mean age 32.7 years; majority in the South (58%); ~53% had ≥1 prespecified comorbidity (mean comorbidity score 5.6). Nifedipine users had a modestly higher mean comorbidity score (6.4 vs 5.4) and more diabetes (12.0% vs 8.6%), and were more likely in the South (68% vs 56%). Mean gestational age at initiation = ~10 weeks in both groups. After trimming + weighting, all covariates were balanced (absolute standardized mean difference ≤0.01).

**Primary effectiveness** (composite): occurred in **42% labetalol / 44% nifedipine**; unadjusted and IPTW-adjusted **RR 1.03 (95% CI 0.96-1.11)**; IPTW-adjusted **RD 1.35 per 100 births (95% CI −1.76 to 4.45)**. Consistent across components. **Primary safety** (SGA): **13% labetalol / 12% nifedipine**; IPTW-adjusted **RR 0.98 (95% CI 0.82-1.16)**; IPTW-adjusted **RD −0.26 per 100 births (95% CI −2.33 to 1.81)**. hdPS adjustment had minimal impact. Even with treatment, nearly half (43%) experienced an adverse outcome.

**Table 3 — Risk ratios, nifedipine vs labetalol (reference)**. n (%); RR (95% CI).

| Outcome | Nifedipine n(%) | Labetalol n(%) | Unadjusted RR | IPTW-adj RR | hdPS-adj RR |
|---|---|---|---|---|---|
| Adverse pregnancy outcome (any) | 532 (44) | 2,326 (42) | 1.03 (0.96-1.11) | 1.03 (0.96-1.11) | 0.99 (0.90-1.08) |
| Preeclampsia w/ severe features or eclampsia | 459 (38) | 1,963 (36) | 1.05 (0.97-1.14) | 1.06 (0.98-1.15) | 1.07 (0.97-1.17) |
| Medically indicated preterm birth | 171 (14) | 762 (14) | 1.01 (0.87-1.18) | 1.00 (0.85-1.17) | 0.96 (0.80-1.14) |
| Placental abruption | 12 (1.0) | 71 (1.3) | 0.76 (0.41-1.40) | 0.79 (0.42-1.47) | 0.72 (0.38-1.37) |
| Stillbirth | 30 (2.5) | 108 (2.0) | 1.25 (0.84-1.87) | 1.19 (0.79-1.80) | 0.96 (0.62-1.49) |
| Small for gestational age (safety) | 146 (12) | 698 (13) | 0.94 (0.80-1.12) | 0.98 (0.82-1.16) | 0.95 (0.79-1.14) |

**Table 4 — Risk differences per 100 births, nifedipine vs labetalol (reference)**.

| Outcome | Unadjusted RD | IPTW-adj RD | hdPS-adj RD |
|---|---|---|---|
| Adverse pregnancy outcome (any) | 1.35 (−1.73 to 4.42) | 1.35 (−1.76 to 4.45) | −0.55 (−3.61 to 2.50) |
| Preeclampsia w/ severe features or eclampsia | 1.96 (−1.04 to 4.96) | 2.25 (−0.79 to 5.28) | 2.32 (−0.69 to 5.34) |
| Medically indicated preterm birth | 0.17 (−1.98 to 2.32) | 0.00 (−2.16 to 2.17) | −0.62 (−2.73 to 1.49) |
| Placental abruption | −0.31 (−0.94 to 0.32) | −0.27 (−0.92 to 0.37) | −0.36 (−0.98 to 0.26) |
| Stillbirth | 0.50 (−0.45 to 1.44) | 0.39 (−0.56 to 1.34) | −0.09 (−0.95 to 0.78) |
| Small for gestational age | −0.71 (−2.74 to 1.31) | −0.26 (−2.33 to 1.81) | −0.63 (−2.67 to 1.40) |

**Subgroups**: Among **625** individuals with preexisting diabetes (Table 5; nifedipine n=149, labetalol n=476), composite IPTW-adjusted RR **0.99 (0.82-1.19)**; incidence of severe preeclampsia/eclampsia marginally higher (48% vs 43%) and medically indicated preterm birth marginally lower (16% vs 20%) with nifedipine but imprecise; SGA RR 1.23 (0.74-2.04). Among **2,286** with comorbidity score ≥5 (Table 6; nifedipine n=472, labetalol n=1,814), composite IPTW-adjusted RR **1.00 (0.90-1.12)**; SGA RR 0.90 (0.69-1.18). Post hoc, among 5,062 (75%) who initiated before 14 weeks, incidence of severe preeclampsia/eclampsia was 35% (labetalol) vs 36% (nifedipine).

## Figures

<!-- Key data tables (1, 3, 4) transcribed inline; the Suppl (.docx) appendix folds here per Convention 11. -->

### Figure 1 (p. 5) — Selection of study sample
![Figure 1](../source-figures/leonard-2025-labetalol-nifedipine-pregnancy/curated/fig-01-page-5.png)

*CONSORT-style flow from 4,698,174 births (Feb 1 2008 – Dec 31 2022) → 75,676 with chronic hypertension → 6,724 new users initiating labetalol or nifedipine in the first 20 weeks, with exclusion counts at each step (continuous-enrollment, pharmacy-coverage, chronic-hypertension-dx, treatment, dual-treatment [n=197], prior-antihypertensive [n=16,434], missing-region [n=60]). Source: Leonard et al. (2025), JACC Adv 4(9):102054, p.5.*

*Figure from Leonard et al. (2025), [original source](https://doi.org/10.1016/j.jacadv.2025.102054). Reproduced under CC BY-NC-ND 4.0.*

### Figure 2 (p. 7) — Risk ratios (forest plot), nifedipine vs labetalol (reference)
![Figure 2](../source-figures/leonard-2025-labetalol-nifedipine-pregnancy/curated/fig-02-page-7.png)

*Forest plot of RR (95% CI) for the six outcomes (adverse pregnancy outcome, preeclampsia severe/eclampsia, medically indicated preterm birth, placental abruption, stillbirth, SGA) under Unadjusted, IPTW-Adjusted, and hdPS-Adjusted models; reference line at RR=1.0. Source: Leonard et al. (2025), p.7.*

*Figure from Leonard et al. (2025), [original source](https://doi.org/10.1016/j.jacadv.2025.102054). Reproduced under CC BY-NC-ND 4.0.*

### Figure 3 (p. 8) — Risk differences (forest plot), nifedipine vs labetalol (reference)
![Figure 3](../source-figures/leonard-2025-labetalol-nifedipine-pregnancy/curated/fig-03-page-8.png)

*Forest plot of RD per 100 births (95% CI) for the six outcomes under the three models; reference line at RD=0. Source: Leonard et al. (2025), p.8.*

*Figure from Leonard et al. (2025), [original source](https://doi.org/10.1016/j.jacadv.2025.102054). Reproduced under CC BY-NC-ND 4.0.*

### Central Illustration (p. 10) — Labetalol vs nifedipine summary
![Central Illustration](../source-figures/leonard-2025-labetalol-nifedipine-pregnancy/curated/central-illustration-page-10.png)

*Visual summary: 6,724 individuals (5,504 labetalol / 1,220 nifedipine); effectiveness 42% vs 44% adverse pregnancy outcome; safety 13% vs 12% SGA; the RR forest plot; conclusion "First-line medications for chronic hypertension in pregnancy had similar effectiveness and safety in a U.S. commercial claims database, 2007-2022." Source: Leonard et al. (2025), p.10.*

*Figure from Leonard et al. (2025), [original source](https://doi.org/10.1016/j.jacadv.2025.102054). Reproduced under CC BY-NC-ND 4.0.*

**Supplementary materials**
*Supplemental Tables 1-4 (antihypertensive-washout detail; study-variable ICD codes/medication-windows; post-weighting balance; exposure-model summaries) + Supplemental Figures 1-2 (confounder DAG; histogram of the propensity scores by exposure group). The `… (Suppl).docx` appendix folds here per Convention 11.*

### Supplemental Figure 1 (supplement, Word file)
![Supplemental Figure 1](../source-figures/leonard-2025-labetalol-nifedipine-pregnancy/curated/suppl-fig-01-docx.png)

*Supplemental Figure 1. Directed acyclic graph*

*Figure from Leonard et al. (2025), [original source](https://doi.org/10.1016/j.jacadv.2025.102054). Reproduced under CC BY-NC-ND 4.0.*

### Supplemental Figure 2 (supplement, Word file)
![Supplemental Figure 2](../source-figures/leonard-2025-labetalol-nifedipine-pregnancy/curated/suppl-fig-02-docx.png)

*Supplemental Figure 2. Histogram of the propensity scores by exposure group. Red = nifedipine. Blue = labetalol.*

*Figure from Leonard et al. (2025), [original source](https://doi.org/10.1016/j.jacadv.2025.102054). Reproduced under CC BY-NC-ND 4.0.*

## Limitations

Author-stated:

- **Generalizability**: a large contemporary U.S. **commercially insured** sample; generalizability to the publicly insured (Medicaid) population and other countries is unknown.
- **No race/ethnicity or other sociodemographic data** in the claims source, precluding those subgroup analyses (prior trial data did not suggest effectiveness differences for Black vs non-Black individuals).
- **Selection bias from conditioning on birth**: restriction to live births/stillbirths excludes early pregnancy losses; conditioning on birth (post-treatment-initiation event) can cause selection bias, though the *direct effect* estimate should be valid since early losses are not expected to be differential by treatment.
- **Confounding by indication** (hypertension severity, e.g., pre-treatment BP, could drive the treatment decision) — minimized by the new-user active-comparator design and robust balancing of measured confounders; comparable measured severity-correlated characteristics argue against meaningful channeling.

## Connections

- [src-hernandez-diaz-2022-emulating-target-trial-pregnancy](src-hernandez-diaz-2022-emulating-target-trial-pregnancy.md) — the pregnancy-TTE methods companion (Hernández-Díaz co-authors both); supplies the framework for emulating interventions initiated during pregnancy with healthcare databases. (In Leonard's reference list this framework appears as ref 17, the 2024 "authors respond" follow-up [Epidemiology 2024;35(3):e10, doi:10.1097/EDE.0000000000001710]; the wikilink points to the original 2022 paper.)
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) — the canonical target-trial-emulation framework (cited ref 18) operationalized in this applied study.
- [src-wood-2023-treatment-decision-design](src-wood-2023-treatment-decision-design.md) and [src-chiodo-2023-tte-perinatal-pharmacoepidemiology](src-chiodo-2023-tte-perinatal-pharmacoepidemiology.md) — the perinatal/pregnancy-pharmacoepi TTE cluster (treatment-decision design; perinatal-pharmacoepi emulation challenges) this paper extends.
- [src-wang-2023-rct-duplicate-32-trials](src-wang-2023-rct-duplicate-32-trials.md) — RWE-vs-RCT benchmarking; this study is an RWE TTE whose discussion cites a secondary analysis, by drug prescribed, of the **CHAP** trial (Tita et al. 2022, NEJM, ref 20; the composite outcome was aligned to CHAP).
- Referenced in prose (not ingested): **CHAP trial** (Tita AT et al., *N Engl J Med* 2022;386:1781-1792, ref 20); **Schneeweiss et al.** hdPS (ref 29); **Crump et al.** propensity-score trimming/overlap (Biometrika 2009, ref 27).

## Common confusions

Per CLAUDE.md Disambiguation Dictionary (Tier 1 Q4):

- **ITT vs per-protocol (TTE)** — the causal contrast here is explicitly **intention-to-treat** ("observational equivalent to intention-to-treat effects", Table 1): individuals are analyzed by their *initiated* agent regardless of subsequent adherence/switching, so the estimate is the effect of treatment **strategy initiation**, not of sustained adherence (which would require a per-protocol analysis with g-methods/IPW for time-varying prognostic factors that also bear on adherence).
- **Confounding vs selection bias** — the paper carefully separates the two threats: **confounding by indication** (a possible shared cause of treatment choice and outcome — hypertension severity — addressed by new-user active-comparator design + IPTW/hdPS) versus **selection bias** induced by conditioning on a post-treatment collider (live birth/stillbirth restriction). Different mechanisms, different remedies; the authors argue that the direct effect estimate should be valid despite the selection, as they do not expect early losses to differ by treatment.

## Quotes

> "We used a target trial emulation approach to compare new users of labetalol with new users of nifedipine." (Abstract, Methods)

> "This study suggests that labetalol and nifedipine have similar effectiveness and safety in treating chronic hypertension during pregnancy." (Abstract, Conclusions)

> "In addition, we were restricted to live births and stillbirths, excluding early pregnancy losses, and this conditioning on birth—an event occurring after treatment initiation—can cause a selection bias. However, our estimate of the direct effect should be valid, as we do not expect early pregnancy losses to be differential by treatment status." (p. 9, Strengths and Limitations)

> "Given the similar effectiveness and safety of these 2 medications, the selection of agent should be based on patient and physician preference, in consideration of potential side effects, differences in regimen, and access." (p. 11, Conclusions)

## Open Questions

- The emulation targets the **ITT-analogue** effect of *initiation*; a per-protocol (sustained-use) contrast was not estimated, and adherence in pregnancy is known to be low (ref 42) — how much would non-adherence dilute an as-initiated comparison of two interchangeable first-line agents?
- The **conditioning-on-birth** selection-bias argument rests on early losses being non-differential by treatment; this is asserted, not tested. A live-birth-restricted design's bias for the *total* (vs direct) effect remains an open methodological question for pregnancy TTEs (shared with [src-wood-2023-treatment-decision-design](src-wood-2023-treatment-decision-design.md) and [src-chiodo-2023-tte-perinatal-pharmacoepidemiology](src-chiodo-2023-tte-perinatal-pharmacoepidemiology.md)).

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-21 [hardening-sweep]: clean (0 confirmed; F1/F2/F3 finders clean; ref-17 HD2024-followup clarification re-verified and held — the correct-pattern model for ditosto's ref-1 fix). (report _meta/audit-reports/2026-06-21-hardening-sweep-leonard-2025.md)

<!-- Tier-1 8Q light review (per CLAUDE.md §Workflow rules) -->

</details>


