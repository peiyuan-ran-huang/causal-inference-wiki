---
title: "Reporting of observational studies explicitly aiming to emulate randomized trials: a systematic review"
type: source
tags:
  - TTE
  - target-trial-emulation
  - reporting
  - systematic-review
  - meta-research
  - observational
  - STROBE
  - causal-inference
  - PRISMA
created: 2026-06-21
last_updated: 2026-12-27
status: cross-verified
sources:
  - hansford2023reportingobservationalstudies
citation_key: hansford2023reportingobservationalstudies
study_design: methods-paper
doi: 10.1001/jamanetworkopen.2023.36023
audit_scope: facts-only
audited_on: 2026-06-21
audited_by: opus-confirming-audit-v1
cross_model_verified_by: codex(gpt-6)
cross_model_verified_on: 2026-12-27
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-27 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1001/jamanetworkopen.2023.36023](https://doi.org/10.1001/jamanetworkopen.2023.36023)

# Reporting of observational studies explicitly aiming to emulate randomized trials: a systematic review

## TL;DR

A systematic review of 200 observational studies that explicitly aimed to emulate a target trial found that reporting was inconsistent: 115 (58%) completely reported how the target trial was emulated, but only 87 (44%) described both the target trial protocol and its emulation, and 43 (22%) reported using a published reporting guideline. The authors state the findings will be used to inform the development of a reporting guideline for studies explicitly aiming to emulate a target trial.

## Background

Since at least the 1950s, observational analyses have been conceptualized as attempts to approximate the goals of randomized trials. Hernán and Robins (2016) formalized this as the target trial emulation framework, providing a template for specifying a target trial protocol (eligibility criteria, treatment strategies, assignment procedures, follow-up period, outcomes, causal contrasts, and analysis plan) and then emulating it using observational data. Several articles have been published to assist researchers in conducting and interpreting these studies, but there was limited understanding of how researchers actually report their target trial emulations. Consistent reporting is essential for quality appraisal, evidence synthesis, and translation of findings to policy and practice.

## Methods

The review was reported according to PRISMA 2020 and prospectively registered on the Open Science Framework (OSF).

- **Databases**: Medline, Embase, PsycINFO, and Web of Science
- **Date range**: March 13, 2012 to October 20, 2022
- **Inclusion**: Observational studies that explicitly aimed to emulate a target trial of a medical intervention (explicit phrases listed in eAppendix 3)
- **Exclusions**: Studies not investigating a medical intervention; not including human participants; not written in English; protocol-only publications without results; full text unavailable
- **Screening**: Two reviewers double-screened titles/abstracts and full text; disagreements resolved by discussion
- **Data extraction**: Performed in duplicate by seven reviewers (H.J.H., M.D.J., S.R.G.D., J.J.D., S.A.W., R.R.N.R., A.G.C.) using a standardized spreadsheet piloted with 3 studies; disagreements resolved by lead author (H.J.H.) or discussion
- **Predefined extraction items**: 7 key components of the target trial protocol and its emulation (eligibility criteria, treatment strategies, treatment assignment, outcomes, follow-up, causal contrasts, and analysis plan), informed by the Hernán-Robins framework; additional items on study characteristics and reporting practices
- **Supplementary searching**: Forward citation tracking of 5 seminal papers using citationchaser, plus papers known to the authorship team
- **Analysis**: Cleaned and analyzed in R version 4.2.0 using tableone, openxlsx, tidyverse, and readxl packages; categorical variables summarized as counts and percentages; continuous variables as mean and SD or median and IQR; post hoc stratification by guideline use

## Identification

This paper is a systematic review of reporting practices and does not itself rely on causal identification assumptions. The 7 predefined target-trial protocol components it assesses (eligibility criteria, treatment strategies, treatment assignment, outcomes, follow-up, causal contrasts, analysis plan) are the standard elements of the Hernán-Robins emulation framework, which the paper says may help reduce common biases in observational analyses.

## Results

**Study flow**: 3870 records identified through database and citation searching + 16 additional records from other sources; 3132 after duplicates removed; 2686 reports excluded (2676 after review, 10 not retrieved); 446 assessed for eligibility; 246 excluded (94 not a target trial emulation, 92 abstract or protocol, 40 other, 16 not observational, 1 not in humans, 1 not in English, 1 not in medicine, 1 methodological paper); **200 studies included**.

**Study characteristics (Table 1)**:
- 168 (84%) published from January 2020 to October 2022
- 26 subfields of medicine: infectious disease 43 (22%; 27 [14%] on COVID-19), cardiology 30 (15%), oncology 30 (15%), nephrology 14 (7%), endocrinology 11 (6%), rheumatology 10 (5%), internal medicine 9 (5%), neurology 7 (4%), psychiatry 6 (3%), other 40 (20%)
- Data source: electronic health record data 49 (25%), linked data 46 (23%), claims data 36 (18%), registry 32 (16%), prospective cohort 30 (15%), randomized clinical trial 6 (3%), not reported 1 (1%)
- Sample size, median (IQR): eligible 11 253 (2157-101 078), analyzed 9799 (1995-98 718)
- Primary outcome: death 72 (36%), major adverse cardiovascular event 19 (10%), cancer 8 (4%), other 101 (51%)
- Treatment strategies compared: 2 strategies in 187 (94%), 3 in 5 (3%), 4 in 4 (2%), 5 in 2 (1%), 6 in 2 (1%), 10 in 1 (1%)
- Type of treatment strategy (No./total No. [%]): pharmacological 228/435 (52%), no change to current treatment 82/435 (19%), other 61/435 (14%), surgical 37/435 (9%), vaccine 19/435 (4%), medical device 8/435 (2%)
- 131 studies (66%) used data from electronic health records, claims databases, or linked data sources

**Target trial protocol reporting (Table 2)**:
- How the protocol of the emulated target trial was reported: not fully described 85 (42%; the abstract reports this same 85-study figure as 43%, both rounding 85/200 = 42.5%), only in text 59 (30%), table 56 (28%)
- Both target trial protocol and its emulation described explicitly as such: 87 (44%)
- 115 studies (58%) completely reported how the target trial was emulated (i.e., reported all 7 protocol items of the emulation)
- 113 (57%) did not describe the protocol of the target trial and its emulation [= 200 - 87]
- Per-component reporting of the emulation: eligibility criteria 193 (97%), treatment strategies 191 (96%), assignment procedures 173 (87%), outcome(s) 196 (98%), follow-up 186 (93%), causal contrast(s) 146 (73%), analysis plan 194 (97%)
- Specification of time zero (ie, baseline): 165 (83%)

**Further reporting items (Table 3)**:
- Aim to emulate a target trial described in: title 70 (35%), abstract 148 (74%), introduction 119 (60%), methods 180 (90%), results 55 (28%), discussion 142 (71%)
- Study prospectively registered: 20 (10%); 16 of 20 (80%) provided access information
- 126 (63%) specified whether an RCT could be feasibly conducted; 61 (31%) stated the RCT was possible; most common reason for emulation when RCT was possible: generalizability of available trial findings 22/61 (36%)
- Reporting guideline reported: 43 (22%); most commonly STROBE 29/43 (67%), ISPOR 5/43 (12%), RECORD 4/43 (9%), Nature Research Reporting Summary 3/43 (7%), RECORD-PE 2/43 (5%), TRIPOD 1/43 (2%)
- No qualitative differences in target trial emulation reporting when stratified by guideline use
- Aspects of treatment strategies described: type 417 (96%), dose 83 (19%), duration 57 (13%), frequency 54 (12%), none 18 (4%), other 13 (3%)
- Variables adjusted in analyses listed: 187 (94%)
- How variables were selected described: 77 (39%)
- Potential unmeasured confounders listed: 73 (37%)
- Analytic and causal assumptions stated: exchangeability given selected confounders 158 (79%), positivity 27 (14%), consistency 13 (7%), statistical assumptions 24 (12%), other 4 (2%), none 35 (18%)
- 26 studies (13%) reported reliance on more than 1 causal assumption
- Sensitivity analyses given: 131 (66%); most frequent: different approach to confounding adjustment 42/131 (32%), negative control 23/131 (18%), additional adjustment for confounding 19/131 (15%), E-value 15/131 (11%), different censoring procedure 10/131 (8%), different approach to handling missing data 4/131 (3%), other 24/131 (18%)
- Table describing baseline characteristics presented: 171 (86%)
- Data source cited: 125 (63%)

## Figures

### Figure 1. Study Flow Diagram (page 4)
![Figure 1](../source-figures/hansford-2023-reporting-observational-studies-emulating-rcts/curated/fig-01-page-4.png)

PRISMA flow diagram showing 3870 records identified through database and citation searching + 16 additional records; 3132 after duplicates removed; 2686 excluded; 446 assessed for eligibility; 246 excluded; 200 studies included. Source: Hansford et al. (2023), JAMA Netw Open, p. 4.

*Figure from Hansford et al. (2023), [original source](https://doi.org/10.1001/jamanetworkopen.2023.36023). Reproduced under CC BY.*

### Figure 2. Number of Explicit Emulations of a Target Trial Included in Review Published per Year (page 4)
![Figure 2](../source-figures/hansford-2023-reporting-observational-studies-emulating-rcts/curated/fig-02-page-4.png)

Bar chart showing publication counts by year (2013-2022), with a marked increase from 2018 onward and the majority published in 2021-2022. Source: Hansford et al. (2023), JAMA Netw Open, p. 4.

*Figure from Hansford et al. (2023), [original source](https://doi.org/10.1001/jamanetworkopen.2023.36023). Reproduced under CC BY.*

**Table 1. Characteristics of 200 Included Studies (pages 5-6)**
Study characteristics including domain, data source, sample size, primary outcome, and treatment strategies. Source: Hansford et al. (2023), JAMA Netw Open, pp. 5-6.

**Table 2. Characteristics of Target Trials and How They Were Emulated (page 7)**
Reporting rates for target trial protocol components and emulation descriptions. Source: Hansford et al. (2023), JAMA Netw Open, p. 7.

**Table 3. Reporting of Further Items That Relate to the Target Trial Emulation (pages 8-9)**
Detailed reporting rates for items beyond the core protocol. Source: Hansford et al. (2023), JAMA Netw Open, pp. 8-9.


## Limitations

The authors state three limitations:

1. Only studies that **explicitly** stated they aimed to emulate a target trial were included; therefore findings "may present a more positive view of reporting practices compared with all observational analyses comparing interventions."
2. Reporting items were prespecified based on published recommendations for the specification of the target trial protocol (Hernán and Robins), so ratings "may be skewed toward a particular way of reporting studies explicitly emulating a target trial."
3. The appropriateness of methods was not assessed, only their reporting.

Additional note from the Strengths and Limitations subsection: the framework is "neither necessary nor sufficient for obtaining valid causal effect estimates from observational analyses; however, the framework may guide the implementation of sound principles of causal inference and study design."

## Connections

- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) (depends-on) — The foundational target trial framework paper (Hernán & Robins, 2016) that this review uses as the reference standard for its 7 protocol components
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) (depends-on) — Hernán (2022) JAMA paper on the TTE framework
- [src-hernan-2020-what-if-ch22-target-trial-emulation](src-hernan-2020-what-if-ch22-target-trial-emulation.md) (depends-on) — What If Ch 22 on target trial emulation
- [src-cashin-2025-target-statement-transparent-reporting-tte](src-cashin-2025-target-statement-transparent-reporting-tte.md) — The TARGET reporting guideline (Cashin et al., 2025) cites this systematic review as the first step of its development (read in the TARGET article, not in this paper, and not cross-model verified; the present paper states "The findings of this review will be used to inform the development of a reporting guideline for studies explicitly aiming to emulate a target trial")
- [src-dickerman-2020-counterfactual-prediction](src-dickerman-2020-counterfactual-prediction.md) — Dickerman is a co-author of this review
- [src-keogh-2023-sequential-trials-and-msm](src-keogh-2023-sequential-trials-and-msm.md) — Related TTE methodology
- [src-pearce-2023-tte-gold-standard-observational-studies](src-pearce-2023-tte-gold-standard-observational-studies.md) — TTE as a gold standard for observational research

## Common confusions

**ITT vs Per-protocol** (Disambiguation Dictionary row 4): This review extracts whether studies reported their causal contrast(s)/estimand(s), finding that only 146 (73%) did so. The target trial framework requires explicit specification of whether the study targets an intention-to-treat effect or a per-protocol effect; the main article does not say how many studies made this distinction. The review operationalized the 7 protocol components (including the causal contrast) in eAppendix 4 in Supplement 1; in the target trial framework, the causal contrast corresponds to the estimand of interest, e.g., the intention-to-treat or per-protocol effect.

**Identification vs Estimation** (Disambiguation Dictionary row 13): The review's figures can be read as a gap between identification (specifying the target trial protocol and the assumptions required for causal inference) and estimation (the statistical analysis plan); this reading is the wiki's, not the authors'. While 194 (97%) reported an analysis plan and 158 (79%) reported exchangeability, only 27 (14%) reported positivity and 13 (7%) reported consistency — suggesting that identification assumptions beyond exchangeability are underreported even when estimation methods are described.

## Quotes

> "Eighty-five studies (43%) did not describe all key items of how the target trial was emulated and 113 (57%) did not describe the protocol of the target trial and its emulation." (Abstract, p. 1)

> "The aim to emulate a target trial was explicit in 70 study titles (35%)." (Abstract, p. 1)

> "No established, consensus-based guidelines are available to support authors reporting studies emulating a target trial." (Discussion, p. 10)

> "Using the target trial framework is neither necessary nor sufficient for obtaining valid causal effect estimates from observational analyses; however, the framework may guide the implementation of sound principles of causal inference and study design." (Strengths and Limitations, p. 10)

> "The findings of this review will be used to inform the development of a reporting guideline for studies explicitly aiming to emulate a target trial." (Introduction, p. 2)

## Personal Notes

_(user reflection space — not AI-written)_

## Open Questions

- The review found no qualitative differences in reporting when stratified by guideline use (eAppendix 7). Does this imply that existing general guidelines (e.g., STROBE) are insufficient for TTE-specific reporting, or that guideline adherence is weak regardless?
- Only 73 (37%) reported potential unmeasured confounders. How does this compare to the subsequent TARGET guideline's (Cashin et al., 2025) requirements?
- Only 20 (10%) studies were prospectively registered. Has this rate improved since 2022?
- Of the 200 studies, 131 (66%) used electronic health records, claims, or linked data. Does data source type correlate with reporting completeness?

## Wiki Log

- 2026-06-22 — Cross-model re-verify (option-B concurrent-batch re-pass; `/cross-verify`, verifier codex(gpt-5.5)). Two fixes: (1) §Methods continuous-variable summary **"median and IQR" → "mean and SD or median and IQR"** (source p.4 lists both; the wiki had dropped the "mean and SD or" alternative); (2) §Limitations attribution **"from the Discussion" → "from the Strengths and Limitations subsection"** — the "neither necessary nor sufficient" sentence sits under that distinct heading (p.10), aligning the body with the §Quotes attribution. Round-2 reconverged (residual flags REFUTED: the generalizability-as-most-common claim is the source's own prose characterization — a `-layout`-garbled Table 3 misled codex; a dropped superscript ref marker "¹⁵" in a quote). Report: `_meta/audit-reports/2026-06-22-reverify-b-option-b.md`. Stays `ai-verified`.
- 2026-06-23 [hardening-sweep]: H1 inward-hardening ADR-0009 3-finder sweep (red-line 2 main-agent independent re-verification vs raw PDF extract). **0 finder candidates → swept clean**; no change, no stale-reverify. Consolidated report `_meta/audit-reports/2026-06-23-hardening-sweep-h1-consolidated-clean.md`. Stays `ai-verified`.
