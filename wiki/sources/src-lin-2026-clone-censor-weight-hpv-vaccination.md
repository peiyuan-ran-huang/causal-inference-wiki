---
title: "Immortal Time Bias Can Reverse the Estimated Association: A Clone-Censor-Weight Analysis in an EHR-Based HPV Vaccination Target Trial Emulation"
type: source
tags:
  - preprint
  - TTE
  - CCW
  - HPV
  - HR
  - IPCW
  - immortal-time-bias
  - per-protocol
  - target-trial-emulation
  - observational
  - EHR
  - survival-analysis
created: 2026-07-01
last_updated: 2026-11-17
status: cross-verified
audit_scope: facts-only
audited_on: 2026-11-15
audited_by: CI-wiki-audit-v0.25
cross_model_verified_by: codex(gpt-6)
cross_model_verified_on: 2026-11-17
sources:
  - lin2026immortaltimebias
citation_key: lin2026immortaltimebias
study_design: TTE
paradigm: hybrid
doi: 10.64898/2026.04.21.26351413
estimand: per-protocol
preprint: true
preprint_server: medRxiv
preprint_version: 3
drafted_by: claude(claude-opus-5-5)
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-11-17 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.64898/2026.04.21.26351413](https://doi.org/10.64898/2026.04.21.26351413)

# Immortal Time Bias Can Reverse the Estimated Association: A Clone-Censor-Weight Analysis in an EHR-Based HPV Vaccination Target Trial Emulation

## TL;DR
**Preprint (medRxiv, not peer-reviewed):** this page describes version 3 of a medRxiv preprint (DOI 10.64898/2026.04.21.26351413), whose page header reads "this version posted July 19, 2026" and whose title page is dated July 17, 2026; it is made available under a CC-BY-NC-ND 4.0 International license, and its footer states that it "reports new research that has not been certified by peer review and should not be used to guide clinical practice." Treat all findings below as provisional. The version number is medRxiv's own label (its version history, read on 2026-11-14 outside the PDF, lists versions 1 and 2 and calls version 3 the most recent); the PDF itself prints no version number. An earlier version 2 (per medRxiv's version history and the version-2 PDF kept in `raw/papers/` under a ` - v2` file name, neither part of this page's verified source and not checked against version 3: posted April 23, 2026, under the title "Demystifying Clone-Censor-Weight Method in Target Trial Emulation: A Real-World Study of HPV Vaccination Strategies") also exists. This page was rebuilt from version 3 alone. Version 3 is much shorter (7 pages) and does not report the inverse probability of treatment weighting (IPTW) analyses, the baseline-characteristics table or the methodological tutorial sections that version 2 contains (per the version-2 PDF; not re-checked here), so a wiki claim that rests on those parts of version 2 has no support in this version.

Lin et al. use an electronic health record (EHR)-based human papillomavirus (HPV) vaccination example to "show that immortal time bias can reverse the direction of an estimated association" (Abstract, p. 1). In a retrospective target trial emulation (TTE) on University of Florida (UF) Health Integrated Data Repository data, comparing completion of a 3-dose 9vHPV series within 12 months with remaining partially vaccinated, a naive Cox analysis gave a hazard ratio (HR) of 1.85 (95% CI: 0.95-3.57), while the clone-censor-weight (CCW) analysis with stabilized inverse probability of censoring weighting (IPCW) gave HR 0.44, with a 95% CI of 0.18-1.04 under unclustered variance and 0.33-0.57 under the individual-clustered sandwich variance that is the paper's primary variance estimator (pp. 4-5). The authors interpret the weighted Cox HR as "a model-based per-protocol contrast" that "should not automatically be interpreted as a causal effect" (p. 2).

## Background
The Introduction (p. 2) states that TTE "prespecifies eligibility, treatment strategies, time zero, follow-up, outcomes, and censoring rules to structure electronic health record (EHR) analyses." In longitudinal TTE, using treatment observed after time zero to define groups can assign event-free pretreatment time to those treated later, "creating immortal time bias that may distort or reverse the estimated association"; the paper adds that "baseline adjustment cannot correct this use of future information", citing its refs 1 and 2 (Hernán and Robins 2016; Suissa 2008).

The CCW approach is presented as addressing "this design problem" by assigning a clone of each eligible individual to every strategy at time zero; clones are censored when observed treatment becomes incompatible with the assigned strategy, and uncensored records are weighted for this artificial censoring (refs 3 and 4: Hernán 2018; Gaber et al. 2024). The cloning step "mirrors the potential outcome framework: each individual is represented under every treatment strategy being compared" (ref 5: Rubin 1974).

The paper lists practical issues that "remain" (p. 2): TTE elements and grace-period data processing must be prespecified; artificial censoring must be distinguished from administrative censoring; IPCW must be evaluated using diagnostics and sensitivity analyses; and dependence between clones must be accounted for in variance estimation. Stabilized weights "may reduce extreme-weight influence but do not replace these checks."

## Methods

A retrospective TTE using the UF Health Integrated Data Repository from January 1, 2012, through February 28, 2025 (p. 2). The paper states that "[t]he complete target trial protocol is provided in Multimedia Appendix Table S1" (p. 2); that appendix is not part of the 7-page PDF, and medRxiv's supplementary-material page for version 3 offered no file when read on 2026-11-14 (an observation outside the PDF), so the protocol below is taken only from the main text. Mapped by this page onto the seven-component Hernán-Robins target-trial template:

- **Eligibility criteria** — female; aged 15-26 years at the first 9vHPV dose; a health care encounter during the prior year and after the 12-month grace period; and prespecified dosing-interval criteria met. **Excluded**: baseline HIV, immunosuppressive conditions, hysterectomy, pregnancy, sexually transmitted infection, high-risk HPV positivity, abnormal cervical cytology or histology, or cervical cancer (p. 2). The dosing-interval criteria themselves are not stated in the main text.
- **Treatment strategies** — completing 3 doses within 365 days, or remaining partially vaccinated (pp. 2, 4).
- **Assignment procedure** — time zero was the first 9vHPV dose; each individual "was cloned and assigned to both strategies" (p. 2).
- **Follow-up period** — partial-vaccination clones were censored upon a third dose, and completion clones were censored at day 365 if a third dose had not been received; follow-up ended at the first outcome, death, 5 years, study end, or strategy-specific artificial censoring (p. 4).
- **Outcome** — a composite of persistent high-risk HPV infection (2 positive tests at least 6 months apart), cervical intraepithelial neoplasia grade 2 or higher, or cervical cancer (p. 4; ref 6, Koshiol et al. 2008).
- **Causal contrast (estimand)** — a per-protocol contrast: the authors "interpreted the hazard ratio (HR) as a model-based per-protocol contrast" (p. 4), which "should not automatically be interpreted as a causal effect" (p. 2) and "should not, by itself, be interpreted as a causal effect" (p. 6).
- **Analysis plan** — clone-specific stabilized IPCW estimated "using baseline and time-varying covariates" (p. 4; ref 7, Cole and Hernán 2008), addressing artificial censoring; administrative censoring "was assumed noninformative and was not separately weighted" (p. 4). Weighted Cox models with assigned strategy as the predictor; no additional outcome-model covariates, under conditional exchangeability of artificial censoring and correct IPCW models (p. 4). The primary variance estimator was a robust sandwich estimator clustered by individual (ref 8, Lin and Wei 1989), compared with a naive Cox model, unclustered variance, and bootstrap at the individual level before cloning (ref 9, Field and Welsh 2007). Sensitivity analyses used unstabilized weights and random forest (RF) censoring models (p. 4).

### The CCW framework as drawn in Figure 1 (p. 3)

Figure 1 ("Overview of the clone-censor-weight framework in a retrospective TTE comparing HPV vaccination strategies") shows four steps: **Step 1, Building Cohorts** (all eligible patients, with an illustrative table of months at dose 1, dose 2, dose 3 and infection for patients P1-P5); **Step 2, Cloning & Censoring** (each patient copied into "Arm 1: Partial" and "Arm 2: Complete", each arm with its own censoring row); **Step 3, Weighting** (the stabilized IPCW); and **Step 4, Statistical Inference Procedure** (weighted Cox proportional hazards model, weighted survival analysis with the hazard ratio, robust sandwich variance estimators, and "Estimate model-based per-protocol contrast"). The stabilized IPCW printed in Step 3 is

```math
\tilde{w}_i^C(t) = \frac{\Pr(C_i \ge t \mid A_i(0), X_i(0))}{\Pr(C_i \ge t \mid \bar{A}_i(t^-), \bar{X}_i(t^-))}
```

with $`C_i`$ the artificial censoring variable, $`A_i`$ the treatment variable, $`X_i`$ the covariates, and $`\bar{A}_i`$ and $`\bar{X}_i`$ the treatment and covariate histories (Figure 1 legend).

### Data source

The UF Health Integrated Data Repository, January 1, 2012, through February 28, 2025 (p. 2). Version 3's main text gives no further description of the repository.

## Identification
The paper does not set out a formal list of identifying assumptions. What it states is:

- **Immortal time bias is a design problem, addressed by design.** Using post-time-zero treatment to define groups can create the bias, and "baseline adjustment cannot correct this use of future information" (p. 2). The Discussion calls CCW "a design-stage solution rather than a post hoc adjustment": cloning represents each individual under every strategy at time zero, artificial censoring removes follow-up when observed treatment becomes incompatible with the assigned strategy, and IPCW "reconstructs the strategy-specific risk sets under sustained adherence" (p. 5).
- **Conditional exchangeability of artificial censoring** is named once, as the condition (together with correct IPCW models) under which no additional outcome-model covariates were included in the weighted Cox model (p. 4).
- **Administrative censoring** "was assumed noninformative and was not separately weighted" (p. 4).
- **Hazard-ratio caveat**: the weighted Cox HR is a model-based per-protocol contrast and "should not, by itself, be interpreted as a causal effect" (p. 6).
- **Residual threats**: the stated limitations "include potential residual confounding and limited generalizability beyond a single health system" (p. 6).

Positivity, consistency and SUTVA are not named in the text (searched in the version 3 text extract: "positivity" occurs only as "high-risk HPV positivity" in the exclusion criteria, p. 2; "consistency" and "SUTVA" do not occur).

## Results

### Cohort (p. 4)
"Among 3902 vaccine initiators, 923 (23.7%) completed 3 doses within 12 months and 2979 (76.3%) remained partially vaccinated, with 14 and 24 outcome events, respectively." Those who completed the series were older (mean [SD] age: 21.0 [3.3] vs 19.3 [3.3] years). The partially vaccinated group included larger proportions of non-Hispanic Black individuals (23.7% vs 11.2%) and of individuals who initiated vaccination during 2021-2023 (30.5% vs 23.5%). Version 3 has no baseline-characteristics table.

### Naive versus CCW estimates (pp. 4-5)
In the naive analysis, vaccine completion "was associated with a higher hazard of HPV-related cervical disease" (HR = 1.85, 95% CI: 0.95-3.57). After CCW with unclustered variance, "the association reversed" (HR = 0.44, 95% CI: 0.18-1.04). Naive and CCW-weighted Kaplan-Meier curves are said to be in Multimedia Appendix Figure S1, which is not part of the PDF.

### Variance under cloning (pp. 4-5)
Individual-clustered sandwich variance "left the HR unchanged but yielded a narrower interval" (HR = 0.44, 95% CI: 0.33-0.57). The individual-level bootstrap gave a similar interval (HR = 0.44, 95% CI: 0.34-0.62) but required approximately 45 minutes for 1,000 iterations.

### Weights and sensitivity analyses (p. 5)
"Stabilized weights were mostly concentrated below 15 without extreme values." The sensitivity analysis with unstabilized weights "yielded a higher estimate" (HR = 0.56, 95% CI: 0.40-0.79). Estimates from RF weight models "varied with tuning": minimum leaf sizes of 20, 50 and 100 gave HRs of 0.11, 0.18 and 0.30 respectively (no CIs printed for these three), and a leaf size of 200 "yielded the estimate closest to the primary result" (HR = 0.42, 95% CI: 0.26-0.68).

**Table 1 (p. 5): "Association of completing the 3-dose 9vHPV series within 12 months with HPV-related cervical disease"** (reference strategy: remaining partially vaccinated; P-values as printed)

| Analysis Method | HR (95% CI) | P-value |
|---|---|---|
| Naive analysis | 1.85 (0.95-3.57) | .068 |
| CCW, stabilized IPCW, unclustered variance | 0.44 (0.18-1.04) | .063 |
| CCW, stabilized IPCW, clustered sandwich variance | 0.44 (0.33-0.57) | <.001 |
| CCW, stabilized IPCW, bootstrap | 0.44 (0.34-0.62) | <.001 |
| CCW, unstabilized IPCW, clustered sandwich variance | 0.56 (0.40-0.79) | <.001 |
| CCW, RF-based IPCW, clustered sandwich variance | 0.42 (0.26-0.68) | <.001 |

The table does not state the RF leaf size; the text gives 200 for the 0.42 (0.26-0.68) estimate.

### Discussion statements (pp. 5-6)
The naive and CCW estimates "pointed in opposite directions, illustrating how immortal time bias can reverse an estimated association when treatment is defined during follow-up." Here the individual-clustered sandwich and individual-level bootstrap intervals were similar, "whereas the unclustered interval led to a different inferential conclusion"; bootstrapping, which resamples individuals before cloning and repeats the whole analysis, is "considerably more computationally intensive." On weights: "Stabilized IPCW showed no extreme values, but estimates changed with unstabilized weights and across random forest specifications" (p. 6).

## Figures

### Figure 1 (page 3)
![Figure 1](../source-figures/lin-2026-clone-censor-weight-hpv-vaccination/raw/fig-01-page-3.png)

*Figure 1: Overview of the clone-censor-weight framework in a retrospective TTE comparing HPV vaccination strategies. (Panels, read from the image: "Step 1: Building Cohorts", "Step 2: Cloning & Censoring" with "Arm 1: Partial" and "Arm 2: Complete", "Step 3: Weighting" with the stabilized IPCW formula, and "Step 4: Statistical Inference Procedure", which ends "Estimate model-based per-protocol contrast".) Source: Lin, Li, Huang, Chen, Gui and Guo (2026), medRxiv preprint version 3, p. 3.*

*Figure from Lin et al. (2026), [original source](https://doi.org/10.64898/2026.04.21.26351413). Reproduced under CC BY-NC-ND 4.0.*

<!-- Docling ground truth (raw/) holds this one figure. Docling also detected 1 table, not copied to the manifest (wrapper v0.7 limitation); Table 1 (p. 5) is transcribed under ## Results. The Multimedia Appendix items the paper cites (Table S1, the target trial protocol; Figure S1, the Kaplan-Meier curves) are not in the PDF and medRxiv offered no supplementary files on 2026-11-14, so they are not in raw/. -->

## Limitations
- **Preprint, not peer-reviewed** — the footer states that the preprint "reports new research that has not been certified by peer review and should not be used to guide clinical practice."
- **Residual confounding and generalizability** — the authors' stated limitations "include potential residual confounding and limited generalizability beyond a single health system" (p. 6).
- **Hazard-ratio interpretation** — "The weighted Cox HR is a model-based per-protocol contrast and should not, by itself, be interpreted as a causal effect" (p. 6).
- **Sensitivity to the weight model** — estimates "changed with unstabilized weights and across random forest specifications" (p. 6), with RF estimates ranging from HR 0.11 (leaf size 20) to 0.42 (leaf size 200) (p. 5); the authors add that "[f]lexible models do not replace careful TTE design, weight diagnostics, or sensitivity analyses" (p. 6).
- **Material outside the PDF (wiki comment)** — the complete target trial protocol (Multimedia Appendix Table S1) and the naive and CCW-weighted Kaplan-Meier curves (Multimedia Appendix Figure S1) are not in the 7-page PDF, so this page cannot transcribe them; the dosing-interval criteria and the covariates used in the censoring models are likewise not specified in the main text.

## Connections
- [clone-censor-weight](../methods/clone-censor-weight.md) (uses) — the method this paper applies and explains (cloning, artificial censoring at strategy incompatibility, IPCW).
- [ip-weighting](../methods/ip-weighting.md) (uses) — the weighting step is inverse probability of censoring weighting, stabilized in the primary analysis.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — the paper names "conditional exchangeability of artificial censoring" (p. 4) as a condition for its weighted Cox specification.
- [positivity](../assumptions/positivity.md) — implicit requirement for the censoring weights to be defined (mapped here; not named in the paper's text).
- [per-protocol](../estimands/per-protocol.md) — the paper's contrast is a "model-based per-protocol contrast" between the two vaccination strategies.
- [immortal-time-bias](../pitfalls/immortal-time-bias.md) — the bias whose direction-reversing effect the example demonstrates.
- [censoring](../concepts/censoring.md) — the paper separates artificial censoring (weighted by IPCW) from administrative censoring (assumed noninformative, not weighted).
- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) — the paper's ref 1, cited with Suissa 2008 for the claim that immortal time bias from post-time-zero grouping cannot be corrected by baseline adjustment.
- [src-hernan-2025-structural-description-immortal-time-biases](src-hernan-2025-structural-description-immortal-time-biases.md) — a structural account of immortal time bias (vault-level link; not cited by this paper).
- [src-caniglia-2023-sequence-target-trials-immortal-time](src-caniglia-2023-sequence-target-trials-immortal-time.md) — a TTE that avoids immortal time bias with a sequence of trials rather than cloning (vault-level link; not cited by this paper).
- [src-hernan-2025-target-trial-framework-why-when](src-hernan-2025-target-trial-framework-why-when.md) — the target trial framework in which this CCW application is set (vault-level link; not cited by this paper).

## Common confusions
- **Estimand vs Estimator / Estimate** (Disambiguation Dictionary) — the paper keeps the reported number apart from a causal parameter: the weighted Cox HR "is a model-based per-protocol contrast and should not automatically be interpreted as a causal effect" (p. 2).
- **Informative censoring vs Non-informative censoring** (Disambiguation Dictionary) — the paper treats its two kinds of censoring differently: artificial censoring at strategy incompatibility is weighted by IPCW (the paper names conditional exchangeability of artificial censoring and correct IPCW models as the condition under which no additional outcome-model covariates were included), while administrative censoring "was assumed noninformative and was not separately weighted" (p. 4).

## Quotes
> "In longitudinal TTE, using treatment observed after time zero to define groups can assign event-free pretreatment time to those treated later, creating immortal time bias that may distort or reverse the estimated association; baseline adjustment cannot correct this use of future information [1, 2]." (p. 2)

> "Stabilized weights may reduce extreme-weight influence but do not replace these checks. The weighted Cox hazard ratio is a model-based per-protocol contrast and should not automatically be interpreted as a causal effect." (p. 2)

> "Under conditional exchangeability of artificial censoring and correct IPCW models, no additional outcome-model covariates were included." (p. 4)

> "This work shows why CCW is a design-stage solution rather than a post hoc adjustment. Cloning represents each individual under every strategy at time zero, artificial censoring removes follow-up when observed treatment becomes incompatible with the assigned strategy, and IPCW reconstructs the strategy-specific risk sets under sustained adherence." (p. 5)

> "Ignoring within-individual dependence can invalidate interval estimates even when the point estimate is unchanged." (p. 5)

> "Flexible models do not replace careful TTE design, weight diagnostics, or sensitivity analyses." (p. 6)

## Open Questions
- The unclustered CI for the stabilized-IPCW CCW estimate (0.44, 0.18-1.04) crosses 1, whereas the individual-clustered sandwich CI (0.44, 0.33-0.57) and the bootstrap CI (0.44, 0.34-0.62) exclude it; the paper reports that the clustered interval was "narrower" (p. 4). Why is the dependence-aware interval narrower rather than wider here, and how should that bear on the substantive conclusion?
- The RF sensitivity analysis gives HRs from 0.11 (minimum leaf size 20) to 0.42 (leaf size 200). How should the tuning parameter be chosen in advance so that flexible censoring-model estimation does not itself drive the estimate?
- The complete protocol (Multimedia Appendix Table S1), including the dosing-interval criteria and the covariates of the censoring models, and the Kaplan-Meier curves (Multimedia Appendix Figure S1) are not in the PDF and were not offered on medRxiv's supplementary-material page for version 3 on 2026-11-14. Where is the appendix available?

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

<details>
<summary>Maintenance history</summary>

- 2026-07-03 — [hardening-sweep] W2 Tier-A (ADR-0009, audit-only). 1 CONFIRMED section-xref/attribution fix: `## Methods` "seven … components, as specified by the authors (Table 4)" → "as mapped from the authors' protocol (Table 4 and the §4 analysis text)" — Table 4 (p.15) lists nine components (Aim / Eligibility Criteria / Time Zero / Follow-up & Grace Periods / Treatment Strategies / Assignment Framework / Outcomes / Causal Contrast / Censoring Rules) and no "Analysis plan" row; the seven-component structure is the canonical Hernán-Robins scaffold and the analysis-plan element is drawn from §4, not Table 4. (F1 quote-start-capitalisation candidate refuted as standard convention.) Page stays `ai-verified`; queued stale-reverify. Report `_meta/audit-reports/2026-07-03-hardening-sweep-w2-tierA.md`.
- 2026-11-14 [reverse-transition cross-verified→audit-passed]: the source changed version. The page had been cross-verified (2026-11-10) against version 2 of the preprint (posted April 23, 2026), while the DOI now serves version 3 (posted July 19, 2026). The owner ruled on 2026-11-14 to rewrite this page to version 3 under the same path and citation key ("原页改写为 v3 (Recommended)"; English: "rewrite the original page to version 3 (Recommended)"). The cross-model verification does not cover the rewritten content, so `cross_model_verified_by` / `cross_model_verified_on` are removed.
- 2026-11-14 [reverse-transition audit-passed→draft]: same cause. The page was rebuilt from version 3 alone, so the 2026-07-01 audit no longer applies; `audit_scope` / `audited_on` / `audited_by` are removed, and the page is queued for a first audit of the new content. Version 2 is kept as `raw/papers/Lin - 2026 - clone-censor-weight method for HPV vaccination TTE - v2.pdf`.

</details>

