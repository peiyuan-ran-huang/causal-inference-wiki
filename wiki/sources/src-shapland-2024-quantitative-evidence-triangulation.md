---
title: "A quantitative approach to evidence triangulation: development of a framework to address rigour and relevance"
type: source
tags:
  - triangulation
  - evidence-synthesis
  - meta-analysis
  - risk-of-bias
  - quantitative-bias-analysis
  - Bayesian
  - relevance
  - MR
  - RCT
  - observational
  - causal-inference
created: 2026-06-16
last_updated: 2026-12-27
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-16
audited_by: opus-confirming-ci-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources:
  - shapland2024quantitativeapproachevidence
citation_key: shapland2024quantitativeapproachevidence
study_design: methods-paper
doi: 10.1101/2024.09.20.24314046
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1101/2024.09.20.24314046](https://doi.org/10.1101/2024.09.20.24314046)

# A quantitative approach to evidence triangulation: development of a framework to address rigour and relevance

**Shapland CY, Bell JA, Borges M-C, Goncalves Soares A, Davey Smith G, Gaunt TR, Lawlor DA, McGuinness LA, Tilling K\*, Higgins JPT\*.** *medRxiv preprint* (not certified by peer review), posted 23 September 2024. doi:10.1101/2024.09.20.24314046 (CC-BY-NC-ND 4.0). Published since, according to PubMed, in the *European Journal of Epidemiology*, 16 November 2026 (PMID 43037922, doi:10.1007/s10654-026-01484-1); this page was written from the preprint, and its numbers are those of the preprint. \*Joint senior authors. (Mostly MRC Integrative Epidemiology Unit / Population Health Sciences, University of Bristol; also NIHR Bristol Biomedical Research Centre [Gaunt]; McGuinness is at Alexion Pharma International, Dublin.)

> **Note on `paradigm` (omitted)**: this is a meta-level **evidence-synthesis / quantitative-bias-analysis** framework (built on standard risk-of-bias tools + Bayesian bias modelling [Turner et al. 2009] + the Bristol triangulation tradition [Lawlor et al. 2016]). It does not adopt the machinery of a single causal paradigm (Rubin / Pearl / Robins), so the `paradigm` field is omitted per Convention 2 rather than force-fit. `estimand` is likewise omitted: the framework treats "the statistical parameter to be estimated" as one of six user-defined aspects of the target question (the case study targets a population-level risk ratio).

## TL;DR

Triangulation strengthens causal inference by integrating evidence from approaches with **different key sources of bias that are assumed to be largely unrelated**. Most triangulation so far has been **qualitative** (do studies agree on the *presence/direction* of an effect?); this paper develops a **quantitative** framework that estimates the *magnitude* of the effect by combining studies in a **Bayesian bias-adjusted meta-analysis**. The framework has four steps (Figure 1): (1) define a **target causal question** via six aspects (population, exposure measure, exposure window, how exposure is summarised over time, outcome measure, statistical parameter); (2) assess each study's **relevance** (external bias) and map its estimate onto the target contrast; (3) assess **rigour** (internal bias) using domain-based risk-of-bias tools, for example RoB 2 for RCTs, ROBINS-I/ROBINS-E for observational studies, and the Mamluk et al. tool for MR; (4) **combine** studies using the open-access `triangulate` R package, which encodes the postulated **type** (additive vs proportional), **direction**, and **extent** of each bias as an informative prior, then pools the bias-corrected estimates by standard meta-analysis (random-effects in the case study). Illustrated on **dietary beta-carotene → coronary heart disease (CHD) / cardiovascular disease (CVD)**: before bias correction, conventional observational studies suggested a protective effect (CHD pooled RR=0.83, 95% CI 0.76 to 0.91) while RCTs and MR showed little evidence; **after** bias correction the three designs converged on little evidence of an effect on CHD (bias-corrected pooled RRs 1.00 [RCT], 0.97 [observational], 1.02 [MR]); findings were similar for CVD, for which there was no MR study.

## Background

Triangulation in aetiological epidemiology is "*The practice of strengthening causal inferences by integrating results from several approaches, where each approach has different (and assumed to be largely unrelated) key sources of potential bias*" (Lawlor, Tilling & Davey Smith 2016, ref 1). The rationale: if studies subject to **different biases plausibly acting in different directions** all show an effect, confidence that the effect is real increases — even when the estimated magnitudes differ. Interest in triangulation has grown alongside the widening of approaches for evaluating exposure effects, such as Mendelian randomization (MR) and target trial emulation.

Applications so far have mostly been **qualitative** — seeking primarily to establish the *presence and direction* of a causal relationship. This paper develops a **quantitative** approach that estimates the *magnitude*, which matters for identifying safe exposure levels, trading off benefits and harms, and designing interventions. Quantifying a relationship requires defining the parameter being estimated, i.e., specifying the **target question** (population, exposure, outcome, and the assumed exposure–outcome relationship). Individual studies rarely answer the target question directly, for two reasons: (1) their participants/exposures/outcomes typically differ from each other and from the target (**relevance**, a.k.a. *external* bias); (2) they suffer different internal biases (**rigour**, a.k.a. *internal* bias). The framework handles relevance by transforming/scaling study results to the target, and rigour by deriving bias adjustments from formal risk-of-bias assessments; the analysis is undertaken within a Bayesian framework, with informative priors for the bias adjustments (following Turner et al. 2009).

## Methods

The framework has four components (Figure 1): define the target causal question → assess relevance → assess rigour (internal bias) → combine while adjusting for bias and relevance.

### 1. Defining the target causal question

Six key aspects: **population**, **exposure measure**, **exposure window**, **how exposure is summarised over time** (e.g., single event, time-invariant, average over 20 years in mid-life, maximum dose over a year), **outcome measure**, and the **statistical parameter** to be estimated. As with any design, the causal question should ideally be defined *before* identifying studies (eTable 1 lists considerations per aspect).

### 2. Relevance (external bias): mapping to a comparable metric

Identify a pool of potentially related studies and assess how directly each maps onto the target question, using the same six aspects. Populations/outcomes are generally derived easily from the eligibility criteria and outcome measurements; exposure measure/duration are straightforward in RCTs but harder in observational studies (the assumed start time and exposure window are rarely articulated, so the analyst may have to *declare* them). To be included, a study's effect estimate must be **mathematically relatable** to the exposure effect of interest in the target question — possibly using external information (e.g., converting % fat mass to BMI via a known correlation, or converting circulating to dietary beta-carotene), provided that this information is considered **transportable** to the study.

### 3. Rigour (internal bias): risk-of-bias assessment

Domain-based tools assess risk of bias in each study; different tools have different domains and judgement levels (Table 1). Standard systematic-review practice applies (≥2 independent assessors per study). Table 1 maps the bias domains across the three tools used:

| Domain | RCTs — **RoB 2** | Observational exposure — **ROBINS-E** | MR — **Mamluk et al.** |
|---|---|---|---|
| D1 | Randomization process | Confounding | Weak instrument |
| D2 | Deviations from intended interventions | Measurement of the exposure | Genetic confounding |
| D3 | Missing outcome data | Selection of participants into the study (or into the analysis) | Other confounding |
| D4 | Measurement of the outcome | Post-exposure interventions | Additional direct effects between instrumental variable and outcome (exclusion restriction assumption) |
| D5 | Selection of the reported result | Missing data | Selection of participants |
| D6 | — | Measurement of outcomes | — |
| D7 | — | Selection of the reported result | — |
| **Judgements** | Low / Some concerns / High | Low / Some concerns / High / Very high | Low / Moderate / High |

(RoB 2 = Risk of Bias 2; ROBINS-E = Risk Of Bias In Non-randomized Studies — of Exposure; the MR tool is the one developed by Mamluk et al. 2020. ROBINS-I — for non-randomized studies of *interventions* — is also named in the framework.)

### 4. Combining via Bayesian bias adjustment

The open-access `triangulate` R package (McGuinness & Shapland 2024, v0.1.0) integrates risk-of-bias judgements and adjusts for bias and relevance using prior distributions, then pools the adjusted estimates by standard meta-analysis. Implementing the bias correction requires postulating, per domain, the **type** of bias and whether it is **additive** or **proportional**:

- **Additive** bias subtracts from / adds to the true exposure effect: "**Favours experimental**" (negative sign) or "**Favours comparator**" (positive sign).
- **Proportional** bias acts multiplicatively (affects magnitude, not direction): "**Towards the null**" or "**Away from the null**".
- "**Unpredictable**" bias is used when the direction cannot be predicted: the prior should likely have a **mean of zero but a non-zero variance**, so it does not shift the estimate but **increases its uncertainty**.

Prior distributions (Table 2, the package defaults derived from Turner et al. 2009) quantify the likely extent of bias by judgement level. The caption of the table defines the values as log-normal distributions, N(µ, σ²); in the algebra of eAppendix 1b, the mean and variance are those of the additive bias itself and of the logarithm of the proportional bias:

| Bias level | Additive | Proportional | "Unpredictable" additive | "Unpredictable" proportional |
|---|---|---|---|---|
| Low | — | — | — | — |
| Moderate | N(0.09, 0.05) | N(0.03, 0.016) | N(0, 0.05) | N(0, 0.016) |
| High | N(0.18, 0.1) | N(0.06, 0.032) | N(0, 0.1) | N(0, 0.032) |
| Very high | N(0.36, 0.2) | N(0.12, 0.064) | N(0, 0.2) | N(0, 0.064) |

The authors recommend **including** "very high risk of bias" studies (their results can still be informative when contrasted with those of other designs), using a prior for "very high" with **double** the mean and variance of the "high" prior.

## Identification

The framework specifies the assumptions under which heterogeneous studies' **bias-corrected** estimates can be combined to estimate the **target causal effect**:

1. **Relevance / transportability** — each included study's effect estimate must be mathematically relatable to the exposure effect of interest in the target question (here, that of +5,000 µg/day dietary beta-carotene), for which external information could be used if it is considered transportable to the study (p. 4); eTable 1 also asks whether the effect in the study population is expected to be plausibly the same as the effect in the target population, which would not be true if effect modification is expected.
2. **Rigour** — the type and the **direction** of bias in each risk-of-bias domain (or that the direction is unpredictable) are postulated, and prior distributions quantify its likely **extent** (p. 5).
3. **Combining assumptions**: bias distributions are assumed **exchangeable across study designs** (each design has the same bias distributions), which, the authors note, "may not be the case", and **the same for each domain and independent between domains** — though prior meta-epidemiologic studies of RCTs suggest that the effect of bias may differ by domain, and domains are unlikely to be independent in practice.

## Results

Case study: effect of dietary beta-carotene on cardiovascular outcomes. Target question — "*in a general population of adults (above age 40) initially free of known CVD, what is the effect of an average increase of 5,000 µg per day of dietary beta-carotene on the incidence of a CVD [or CHD] event expressed as a risk ratio (RR) assumed constant over a 20-year period?*" Studies were retrieved from systematic reviews (Scopus search, Feb 2023): 19 observational studies (ref 16) and 8 RCTs (ref 17) for beta-carotene and CVD/CHD (the RCTs tested supplements, and their risk ratios were converted to per 5,000 µg/day, pp. 6-7); one MR study (Luo et al. 2021, ref 18, which included three estimates) was found by separate search (the authors did not identify any systematic reviews of MR studies). For the MR study the authors took lifetime cumulative dietary intake as the summary exposure, because the genetic instrument is assumed to act from conception onwards (p. 6). Two assessors independently rated risk of bias; analyses in R 4.2.2 using the default priors of the package.

> **Fidelity note on study counts**: the **Abstract** summarises the illustration as "Five RCTs and one MR study" and "13 MVR studies" for CHD, but the **main-text CHD analysis** used **3 RCTs, 7 conventional observational studies, and 1 MR study**, while the **CVD analysis (eAppendix 2e)** used **5 RCTs, 12 observational studies, and no MR study**. The Abstract's headline counts therefore do not map one-to-one onto either per-design analysis; figures below are transcribed verbatim from the named sections.

### CHD (secondary outcome, p. 5; main text — Figure 2)

- **Studies**: 3 RCTs (Hennekens/Physicians' Health Study; Törnwall/ATBC, in smokers; Cook/Women's Antioxidant Cardiovascular Study, in female patients with a history of CVD; Table 3 and eTable 3), 7 conventional observational studies, 1 MR study (Luo, 3 estimates).
- **Without bias correction**: RCTs and MR provided **no evidence** of an effect and did not show evidence of heterogeneity between studies. Conventional observational studies gave a pooled **RR = 0.83 (95% CI 0.76 to 0.91)**, without evidence of heterogeneity (i.e., a protective signal).
- **With bias-corrected estimates** (Figure 2, right panel): pooled **RRs = 1.00 (95% CI 0.99 to 1.02)** from RCTs, **0.97 (95% CI 0.75 to 1.24)** from conventional observational (MVR), and **1.02 (95% CI 0.98 to 1.06)** from MR — i.e., an estimated null effect across all three designs. One RCT and one MR analysis were high-risk but judged "unpredictable" in direction, so they widened the CI without shifting the estimate.

### CVD (main outcome, p. 5; eAppendix 2e — eFigure 1)

- **Studies**: 17 total — 5 RCTs, 12 observational studies, **0 MR** (no MR study existed for beta-carotene and CVD).
- **Without bias correction**: RCTs **RR = 1.01 (95% CI 0.99 to 1.02)**, little heterogeneity (I²=3.6%, τ²=0); observational **RR = 0.91 (95% CI 0.85 to 0.97)** (a protective signal) with greater heterogeneity (I²=18.7%, τ²=0).
- **With bias correction**: RCTs **RR = 1.02 (95% CI 0.99 to 1.04)**; observational **RR = 1.05 (95% CI 0.86 to 1.27)** — again little evidence of an effect, with wider CIs and reduced between-study heterogeneity. Findings for CVD are similar to CHD.

The headline message: bias correction reconciled the apparent **discrepancy between observational estimates (protective) and those of RCTs and MR (no or little evidence of an effect)** — the three designs agree that there is little evidence of an effect on the risk of CHD, and findings were similar for CVD, for which only RCTs and observational studies were available.

## Figures

Per Convention 11, tables here are recorded by their verbatim captions. Figures 1–2 are a flowchart and forest plots; the supplementary file `Shapland - 2024 - quantitative approach to evidence triangulation - Suppl.pdf` is ingested as this parent page's appendix (its eTables/eFigure are listed below, NOT as a standalone page).

### Figure 1 (main, p.14) — framework flowchart
![Figure 1](../source-figures/shapland-2024-quantitative-evidence-triangulation/curated/fig-01-page-14.png)

*Flow chart demonstrating our proposed triangulation framework.* (Boxes/diamonds: **Define target question** → **Identify evidence** → branches to **Assess relevance** / **Assess bias** → **Map to common metric** / **Quantify bias** → **Combine studies**.) Source: Shapland et al. (2024), p.14.

*Figure from Shapland et al. (2024), [original source](https://doi.org/10.1101/2024.09.20.24314046). Reproduced under CC BY-NC-ND 4.0.*

### Figure 2 (main, p.15) — CHD meta-analyses
![Figure 2](../source-figures/shapland-2024-quantitative-evidence-triangulation/curated/fig-02-page-15.png)

*Unadjusted (left panel) and bias-corrected (right panel) random effects meta-analysis for CHD events as endpoint with risk-of-bias assessment (middle panel). See Table 1 for description of D1–D7 of each bias assessment tool. O is the overall judgment of the risk of bias. RCT, randomized controlled trial; Obs, conventional observational study; MR, Mendelian randomization; CI, confidence intervals; RE, random effects; p, p-value of the pooled effect estimate; I², heterogeneity variance / total variance; τ², estimated amount of heterogeneity. The colours and symbols are shown in the legend on the plot.* Source: Shapland et al. (2024), p.15.

*Figure from Shapland et al. (2024), [original source](https://doi.org/10.1101/2024.09.20.24314046). Reproduced under CC BY-NC-ND 4.0.*

**Tables (main text)**
- **Table 1** (p.12) — *Bias domains and risk-of-bias judgements for each study design* (RoB 2 / ROBINS-E / Mamluk et al.; transcribed under § Methods step 3).
- **Table 2** (p.12) — *Prior distributions mapped to different extents of bias* (log-normal N(µ, σ²); transcribed under § Methods step 4).
- **Table 3** (pp.12–13) — *Characteristics of included studies where endpoint is coronary heart disease (CHD)* (per-study RRs: e.g., RCTs Hennekens All MI 0.96 [0.85, 1.08], Törnwall All CHD 1.03 [0.92, 1.16] / All MI 1.07 [0.91, 1.24], Cook All CHD 1.00 [0.89, 1.13] / All MI 0.97 [0.77, 1.23]; observational range 0.22–0.95; MR Luo 1.05 [0.95, 1.17] / 1.02 [0.93, 1.11] / 1.03 [0.84, 1.26]).

**Supplementary appendix (`… - Suppl.pdf`)**
- **eTable 1** — Considerations for study populations, exposure, exposure window and outcomes of the target causal question.
- **eTable 2** — Population and exposure for included studies where outcome is cardiovascular disease (CVD).
- **eTable 3** — Population and exposure for included studies where outcome is coronary heart disease (CHD).
- **eTable 4** — Points of consideration when specifying exposure window for evaluation of observational (cohort) studies of the effect of beta-carotene on cardiovascular disease or coronary heart disease in middle aged adults.
- **eTable 5** — List of confounders (the a priori minimal set: age, sex, socioeconomic background, ethnicity, BMI, dietary features; and a second group headed "Desirables", such as family history of CVD, smoking and blood pressure).
- **eTable 6** — Characteristics of included studies where endpoint is cardiovascular disease (CVD).
- **eFigure 1** — *Unadjusted (left panel) and bias-corrected (right panel) random effects meta-analysis for CVD events as endpoint with risk-of-bias assessment (middle panel).* (Caption otherwise parallels Figure 2.)
- **Appendix 1** (Method: relevance mapping; bias-adjustment algebra) and **Appendix 2** (Application: study identification; relevance; metric mapping incl. circulating→dietary conversion factor *k*; confounder list; CVD results).

### eFigure 1 (supplement, PDF p. 11)
![eFigure 1](../source-figures/shapland-2024-quantitative-evidence-triangulation/curated/efig-01-suppl-page-11.png)

*eFigure 1. Unadjusted (left panel) and bias-corrected (right panel) random effects meta-analysis for CVD events as endpoint with risk-of-bias assessment (middle panel).*

*Figure from Shapland et al. (2024), [original source](https://doi.org/10.1101/2024.09.20.24314046). Reproduced under CC BY-NC-ND 4.0.*

## Limitations

Author-stated caveats on the framework and its illustration (from the Discussion):

1. **Default priors may not generalise** — the package default bias priors (Table 2) are derived from a single study (Turner et al. 2009, on routine anti-D prophylaxis in Rhesus-negative women); the authors assume, "for the sake of illustrating the methods", that these apply to the beta-carotene–cardiovascular question, which may not hold.
2. **Exchangeability of bias distributions across designs** — the authors assume that each study design has the same bias distributions, though the mean and uncertainty of bias may in fact differ between RCTs, conventional observational studies, and MR.
3. **Bias distributions assumed equal across, and independent between, domains** — prior meta-epidemiologic studies of RCTs showed evidence that the effect of bias may differ by domain, and domains are unlikely to be independent in practice (e.g., exposure-measurement bias may correlate with missing-data bias for FFQ-based studies).
4. **Weak MR risk-of-bias tool** — the MR tool (Mamluk et al. 2020) was designed for Mamluk et al.'s own systematic review, unlike RoB 2 and ROBINS-E (products of expert teams and years of piloting); it lacks domains for measurement error, sensitivity analysis, and missing data, highlighting the need for a more thorough MR risk-of-bias tool.
5. **Classical measurement-error assumption** — the case study treated exposure measurement error as classical random error (biasing towards the null); this assumes no measurement error in confounders. If confounders are also mismeasured (e.g., health-conscious participants over-reporting both physical activity and beta-carotene intake), the bias can instead be *away* from the null.
6. **Subjective relevance judgement** — judging relevance is "potentially more subjective than judging risk of bias"; the `triangulate` package supports relevance assessment over population/exposure/outcome domains, but "[f]urther work is needed to establish guidance for assessing relevance".
7. **Dated and assumed-complete evidence base** — the two underlying systematic reviews (refs 16–17) were published in 2018 and so exclude newer evidence; the illustration assumed those reviews captured all relevant papers and followed best practice.
8. **Single illustrative example** — the framework is demonstrated on one exposure and two outcomes (beta-carotene → CHD and CVD), where all designs happened to align after bias correction; in other applications, heterogeneity may remain in the bias-adjusted estimates and would require investigation.

## Connections

- [src-lawlor-2017-triangulation-aetiological-epidemiology](src-lawlor-2017-triangulation-aetiological-epidemiology.md) — this paper is the **quantitative extension** of Lawlor, Tilling & Davey Smith's (2016) qualitative triangulation framework (ref 1); it adds bias-correction and effect-magnitude estimation on top of the logic that different studies are subject to different biases.
- [src-gutierrez-2025-evidence-triangulation](src-gutierrez-2025-evidence-triangulation.md) — sibling page on evidence triangulation; complementary perspective on integrating multi-design evidence.
- [src-hernan-2020-what-if-ch4-effect-modification](src-hernan-2020-what-if-ch4-effect-modification.md) — for relevance, eTable 1 asks whether the **effect in the study population is expected to be plausibly the same as the effect in the target population**, which would not be true if effect modification is expected.
- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) — confounding is domain D1 of ROBINS-E, one of the internal-bias domains the framework adjusts for in observational studies.
- [src-nunez-2025-detection-bias-negative-control-outcomes](src-nunez-2025-detection-bias-negative-control-outcomes.md) — the paper lists **negative controls** (alongside within-sibship analyses and target trial emulation) as an *alternative* approach *within the same study* when individual-level data are available and the structure of the study supports it (p. 11).
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) — **target trial emulation** is named both as one of the widening approaches that accompany the interest in triangulation (p. 3, citing ref 3) and as an alternative within-study approach (p. 11).
- Referenced in prose (no page yet): **Lawlor et al. 2008** (genes as instruments in MR, ref 2); **Turner et al. 2009** bias modelling in evidence synthesis (ref 4, the `triangulate` method's basis); risk-of-bias tools **RoB 2** (Sterne 2019, ref 5), **ROBINS-I** (Sterne 2016, ref 6), **ROBINS-E** (2022, ref 7), **Mamluk et al. 2020** (ref 11); **Munafò & Davey Smith 2018** "Repeating experiments is not enough" (ref 43); the `triangulate` (ref 12) and `robvis` (ref 21) R packages. On MR itself, see [src-sanderson-2022-mendelian-randomization-primer](src-sanderson-2022-mendelian-randomization-primer.md) and [src-sanderson-2026-mr-challenges-future-directions](src-sanderson-2026-mr-challenges-future-directions.md).

## Common confusions

Per CLAUDE.md Disambiguation Dictionary (Tier 1 Q4 mandatory):

- **Effect modification vs Interaction** — the framework's **relevance** step asks about effect modification: whether the effect in the study population is expected to be plausibly the same as the effect in the target population, which would not be true if effect modification is expected (eTable 1, which also asks "Are age and/or sex effect modifiers?"). This is the *transportability* sense of effect modification (one exposure across populations), distinct from interaction (joint effect of two exposures).
- **Conditional vs Marginal effect measure** — the case study assumes **OR ≈ HR ≈ IRR ≈ RR** because CVD/CHD are rare (this rare-event approximation is the source's only claim here), allowing heterogeneous study estimands to be pooled on one RR scale. Connecting to the Dictionary concept: the RR is collapsible, so — unlike the odds ratio — conditional and marginal RRs coincide absent effect modification; the rare-event approximation therefore sidesteps the non-collapsibility issue (this collapsibility framing is from the Disambiguation Dictionary, not stated in the paper).
- **Internal vs external bias (rigour vs relevance)** *(in-paper distinction, not a Disambiguation Dictionary row)* — the paper's central conceptual split: **rigour** = internal bias (confounding, measurement, selection — assessed by RoB tools) vs **relevance** = external bias (population/exposure/outcome mismatch with the target — handled by mapping/transportation). *(Candidate Disambiguation row for the inward phase.)*

## Quotes

> "Triangulation of epidemiological evidence has been defined as 'The practice of strengthening causal inferences by integrating results from several approaches, where each approach has different (and assumed to be largely unrelated) key sources of potential bias'." (Introduction, quoting Lawlor et al. 2016)

> "These two realms have been described as 'relevance' and 'rigour', and have also been referred to as 'external' and 'internal' bias, respectively." (Introduction)

> "Proportional bias acts multiplicatively on the estimated exposure effect so impacts only the magnitude and not the direction of any effect." (Methods — Prior distributions and bias adjustment)

> "Conventional observational studies gave a pooled RR of 0.83 with a 95% CI from 0.76 to 0.91, without evidence of heterogeneity." (Results — CHD, meta-analyses without bias correction)

> "Meta-analysing the bias-adjusted effect estimates gave an estimated null effect of beta-carotene on CHD from RCT, conventional observational, and MR studies … The pooled RRs were 1.00 (95% CI=0.99 to 1.02), 0.97 (95% CI=0.75 to 1.24) and 1.02 (95% CI=0.98 to 1.06) from RCTs, MVR and MR analyses, respectively" (Results — CHD, meta-analyses with bias-corrected estimates)

> "Even though imposing prior distributions on bias is challenging, failure to acknowledge bias and assuming all effect estimates are unbiased is even more problematic and may lead to false conclusions, as seems to have been the case in some systematic reviews of RCTs." (Discussion)

## Open Questions

1. The Abstract's summary study counts (5 RCTs, 1 MR, 13 MVR for CHD) do not match the main-text CHD analysis (3 RCTs, 7 observational, 1 MR) or the CVD analysis (5 RCTs, 12 observational, 0 MR). Is this a labelling slip in a non-peer-reviewed preprint, or are the Abstract counts drawn from the broader retrieval pool? (Resolved conservatively here by transcribing each figure from its named section.)
2. The default bias priors (Table 2) are derived from a single study of anti-D prophylaxis in Rhesus-negative women (Turner et al. 2009). How sensitive are the bias-corrected pooled estimates to this prior choice, and what would empirically-grounded, design- and domain-specific priors (from meta-epidemiologic studies + expert elicitation) change?
3. The framework assumes bias distributions are **exchangeable across designs** and **equal/independent across domains** — the paper says that the first "may not be the case" and that the domains "are unlikely to be independent in practice". How much do realistic correlations between domains (e.g., exposure-measurement bias correlated with missing-data bias for FFQ-based studies) alter the synthesis?
4. Relevance assessment is described as "potentially more subjective than judging risk of bias," and "[f]urther work is needed to establish guidance". What would an operational, reproducible relevance-grading scheme look like (analogous to RoB 2/ROBINS-E for rigour)?

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-21 — [hardening-sweep] (full-80 batch5, audit-only — status stays ai-verified): 1 figure page-locator fix. §Figures Figure 2 (CHD meta-analyses) heading + Source narrowed pp.14–15 → p.15 — the extract page markers place Figure 1 on p.14 and Figure 2 entirely on p.15 (References start after it on p.15); Figure 1's p.14 is correct, unchanged. 1 finder candidate refuted: the abbreviated author affiliation "Alexion Pharma International" (vs the full "…Operations Limited, College Park, Dublin 15") is an informal header gloss, not a quote or frontmatter identifier. Beyond-cosmetic (numeric) → page appended to `cross-verify-queue.md` (stale-reverify); GPT /cross-verify deferred to the end-of-run phase. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch5.md`.

</details>
