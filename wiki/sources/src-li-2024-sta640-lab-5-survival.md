---
title: "STA 640 — Lab 5: Analyzing survival observational data with weighting"
type: source
tags: [slides, STA640, fan-li, duke, lab, R, survival, weighting, SPCE, RMST, marginal-hazard-ratio, IPCW, overlap-weights, RHC, ATE]
created: 2026-06-25
last_updated: 2026-12-28
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-25
audited_by: opus-confirming-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-25
sources: [li2024sta640causalinference]
citation_key: li2024sta640causalinference
study_design: textbook-chapter
paradigm: Rubin
estimand: ATE
url: https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html
deck_chapter: "lab-5"
deck_title: "Lab: Analyzing survival observational data with weighting"
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-25 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-28, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html)

# STA 640 — Lab 5: Analyzing survival observational data with weighting

## TL;DR

The R computing lab for **causal inference with survival outcomes** (Chapter 11), pairing propensity-score weighting with survival estimators on the **right heart catheterization (RHC)** data — now with the **time-to-event** outcome (`survtime`, `death`, and the censoring indicator `censor = 1 − death`; $`n = 5735`$, 3722 events, mean follow-up 186 days). Authored with **Laine Thomas** (who wrote part of the Chapter-11 deck). It walks through the chapter's full toolbox: **(Step 1)** estimate the PS and check **weighted balance** (IPW vs. overlap weights); **(Step 2)** the **survival probability causal effect (SPCE)** via **weighted Kaplan–Meier** and weighted survival curves — at $`t = 180`$ days, SPCE $`= -0.075`$ unadjusted, $`-0.039`$ (IPW), $`-0.054`$ (OW); **(Step 3)** the **weighted marginal hazard ratio** via weighted Cox — $`1.16`$ unadjusted, $`1.09`$ (IPW), $`1.11`$ (OW); **(Step 4)** **robust (sandwich) CIs** for the marginal HR (IPW HR $`\approx 1.1`$, 95% CI $`[1.0, 1.2]`$); **(Step 5)** the **restricted mean survival time (RMST)** to a 365-day horizon — control $`\approx 192`$–$`197`$ vs. RHC $`\approx 172`$–$`178`$ days, i.e. restricted mean survival is shorter with RHC by ≈ 14–18 days after weighting (≈ 25 unadjusted). A final **IPCW** section models the **censoring process** (a per-arm Cox model) and **computes the combined IPTW + IPCW SPCE at $`t = 180`$ days inline** — IPW $`-0.037`$, OW $`-0.052`$ — under covariate-dependent censoring, without the patients who have one of three rare conditions (cited in the lab as Cheng et al., 2022, *AJE*); only the SPCE *effect curve* is left to the companion `SurvEffectWithCox` function. Every estimate points the same way: **worse survival with RHC**.

## Background

This is the survival computing lab of STA 640 (Fan Li, Duke; authored with **Laine Thomas**, 2023-11-17), the hands-on companion to **Chapter 11 (causal survival)**. It reuses the **RHC** dataset — the lab states it "is introduced previously in **Lab 3**" and "we follow the setting in Lab 3" (the course's internal "Lab 3" = the binary RHC PS lab, which is this vault's `lab-2-ps-binary` file; the batch filename numbering is offset from the course's internal lab numbers). Here the outcome is treated as **time to death** with right-censoring, so the analysis combines propensity-score weighting (for confounding) with survival methods (for censoring). (The RHC/Connors-et-al.-1996 origin is external background — the lab itself only loads `rhc_demo.csv` and cites Cheng et al., 2022 for the method.) The lab is structured as the five estimation steps of Chapter 11 plus an IPCW extension. Its stated goal is the difference of the **counterfactual survival functions** (the SPCE) in a target population; the marginal HR and the RMST are estimated as further steps.

## Methods

The R workflow (`PSweight` — `SumStat` for balance and `SurvEffectWithCox` / `CensorScoreWithCox` via the companion `PSweight_survival.R`; `survival`; `survminer`/`ggsurvplot`; with the IPW/ATT/OW weights also hand-coded in base R):
- **Step 1 — PS estimation and balance.** Logistic PS on the same ~20 RHC confounders; construct **IPW**, **ATT**, and **overlap (OW)** weights; compare weighted covariate means (unweighted vs. IPW vs. OW) to check balance.
- **Step 2 — SPCE and weighted survival curves.** Estimate the **counterfactual survival functions** $`S^{(z)}(t)`$ by **weighted Kaplan–Meier** (`survfit` with weights), plot weighted survival curves by arm, and read off the **survival probability causal effect** $`\Delta^{SPCE}(t) = S^{(1)}(t) - S^{(0)}(t)`$ at a chosen $`t`$.
- **Step 3 — weighted marginal HR.** Fit a **weighted Cox model** `coxph(Surv(survtime, death) ~ swang1, weights = ...)` for the **marginal hazard ratio** $`\exp(\hat\beta_{MHR})`$ under IPW / OW.
- **Step 4 — CIs for the marginal HR.** Obtain confidence intervals via the **robust (sandwich)** variance (`summary(coxph(..., robust = TRUE))$conf.int`), since the model-based SE depends on the scale of the weights and is too small with the raw IPW weights (the lab contrasts the robust vs. model-based SE; it does not use the bootstrap here).
- **Step 5 — weighted RMST.** Compute the **restricted mean survival time** (`rmean` from `survfit` to an upper limit $`t^* = 365`$ days) per arm and difference them (the RMST contrast).
- **IPCW extension.** Model the **censoring** process with a per-arm **Cox censoring model** (`Surv(survtime, censor) ~ X`), compute **censoring scores** $`K_c`$ and plot their **density** by arm, then form **inverse-probability-of-censoring weights** and **compute the IPTW + IPCW SPCE at $`t = 180`$ days inline** (IPW $`-0.037`$, OW $`-0.052`$) under **covariate-dependent "censoring at random"** (Cheng et al., 2022). Only the SPCE *effect curve* is deferred: the lab's final section ("Treatment effect curve with IPTW and IPCW") is **prose + citation only** — it points to the unified `SurvEffectWithCox` function in the companion `PSweight_survival.R` and the Cheng et al. (2022) supplementary material, rather than rendering an effect curve in the document.

## Identification

The lab is the computational realization of Chapter 11's identification: the survival causal estimands are identified under **unconfoundedness + overlap** (for the treatment, via PS weighting) **and a censoring assumption**. Steps 1–5 assume **completely-at-random (non-informative) censoring** so a weighted Kaplan–Meier suffices; the **IPCW** section relaxes this to **covariate-dependent "censoring at random"** (related to measured covariates, not to the outcome given those covariates), requiring the *second* (censoring) weight on top of the treatment weight — the chapter's "IPTW is not enough" point made operational. The **overlap weights** again target the overlap population. The lab computes the marginal HR beside the **SPCE** and the **RMST** and does not itself rank them.

## Results

All estimands point the same way — **RHC reduces survival** (the direction of the well-known Connors et al. RHC analysis — external background, not stated in this lab):

- **SPCE at $`t = 180`$ days.** Unadjusted $`-0.075`$ (untreated $`S = 0.53`$ vs. treated $`0.46`$); **IPW-adjusted $`-0.039`$** (0.52 vs. 0.48); **OW-adjusted $`-0.054`$** (0.52 vs. 0.47) — RHC lowers 180-day survival probability by ≈ 4–5 pp after weighting.
- **Marginal hazard ratio.** Unadjusted $`\exp(\hat\beta) = 1.16`$ ($`\hat\beta = 0.15`$, $`p \approx 6\times10^{-6}`$); **IPW-weighted $`1.09`$** (robust SE $`0.04`$, $`p = 0.03`$); **OW-weighted $`1.11`$** ($`p = 0.005`$). The IPW marginal-HR 95% CI (raw weights, robust SE) is $`\approx [1.0, 1.2]`$.
- **Restricted mean survival time (RMST, $`t^* = 365`$ days).** Unadjusted: control $`\approx 197`$ vs. RHC $`\approx 172`$ days; IPW: $`192`$ vs. $`178`$; OW: $`194`$ vs. $`176`$ — restricted mean survival over the year is **shorter** with RHC by ≈ 14–18 days after weighting (≈ 25 unadjusted).
- **IPTW + IPCW (covariate-dependent censoring).** The lab fits a per-arm Cox censoring model, plots the **censoring-scores density** by arm, then **computes and prints the IPCW-adjusted SPCE at $`t = 180`$ days inline** — **IPW $`-0.037`$, OW $`-0.052`$** (the censoring scores $`K_c`$ enter the survival-probability denominators) — the double-weighting (IPTW + IPCW) approach of Cheng et al. (2022). These IPCW-adjusted values are distinct from the Step-2 weighted-Kaplan–Meier SPCEs above ($`-0.039`$ IPW, $`-0.054`$ OW), which assume completely-at-random censoring and use the full sample; the IPCW step leaves out patients with cirrhosis, colon cancer or lung cancer (`cat2`). Only the SPCE *effect curve* is not rendered: the lab's final section ("Treatment effect curve with IPTW and IPCW") is prose + citation, pointing to the unified `SurvEffectWithCox` function (companion `PSweight_survival.R`) and the Cheng et al. (2022) supplementary material rather than plotting a curve in the document.

## Figures

> The pictures from the slides and labs of this lecture course are not shown in this public edition, because they are teaching material of the course and carry no open licence that we found. The captions are kept, and the originals can be seen through the [course page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html).

The lab renders **six** figures: two **PS density plots** (overlap by arm, Step 1), three **(weighted/unweighted) Kaplan–Meier survival curves** with risk tables (Step 2), and one **censoring-scores density plot** (treated vs. control, IPCW Step 1). Their key numbers (SPCE, HR, RMST) are reproduced under §Results. (The lab does *not* render an IPTW+IPCW treatment-effect curve — that final section is prose + citation only.)

### Plot 1
*STA 640, Lab 5, plot 1. Comment in the lab: "Density plots of estimated propensity scores"; command: `plot(bal.rhc, type = 'density')`; heading of the plot: "Propensity score for group 0".* (figure not shown)

### Plot 2
*STA 640, Lab 5, plot 2. Comment in the lab: "Density plots of estimated propensity scores"; command: `plot(bal.rhc, type = 'density')`; heading of the plot: "Propensity score for group 1".* (figure not shown)

### Plot 3
*STA 640, Lab 5, plot 3. Title in the plot: "Unadjusted survival curves by treatment".* (figure not shown)

### Plot 4
*STA 640, Lab 5, plot 4. Title in the plot: "IPW survival curves by treatment".* (figure not shown)

### Plot 5
*STA 640, Lab 5, plot 5. Title in the plot: "OW survival curves by treatment".* (figure not shown)

### Plot 6
*STA 640, Lab 5, plot 6. Comment in the lab: "density plot for the censoring scores".* (figure not shown)

## Limitations

- **Hazard ratio is not a clean causal estimand.** The lab computes the marginal HR but, per Chapter 11, the SPCE and RMST are the causally-interpretable contrasts; the HR carries the built-in selection bias (depletion of susceptibles).
- **Censoring assumptions.** Steps 1–5 assume completely-at-random (non-informative) censoring; the IPCW step relaxes to covariate-dependent "censoring at random" but adds a censoring-model misspecification risk (and the lab excludes a few rare conditions that destabilize the censoring model).
- **Unconfoundedness assumed.** As in the binary RHC lab (the course's "Lab 3" = this vault's `lab-2-ps-binary`), the RHC causal interpretation rests on the (untestable) no-unmeasured-confounding assumption the RHC literature debates.

## Connections

Companion vault pages already present:

- [src-li-2024-sta640-ch11-causal-survival](src-li-2024-sta640-ch11-causal-survival.md) (uses) — the **direct lecture companion**: SPCE, weighted Kaplan–Meier, marginal HR, RMST, and the **IPTW + IPCW** estimator (the lab cites Cheng et al., 2022) this lab implements step-for-step.
- [src-li-2024-sta640-lab-2-ps-binary](src-li-2024-sta640-lab-2-ps-binary.md) — the **same RHC dataset** and PS-weighting (IPW / OW) machinery, there for a binary mortality outcome, here for the time-to-event outcome (this is the lab the survival worksheet calls "Lab 3" in its own internal numbering; the vault batch filename is `lab-2-ps-binary`).
- [src-li-2024-sta640-ch03-4-observational-ps-weighting](src-li-2024-sta640-ch03-4-observational-ps-weighting.md) (uses) — the propensity-score / overlap-weighting framework underlying the treatment weights.

Forward-references in prose:

- The dependent-censoring / intercurrent-event case (where IPCW is insufficient and principal stratification is needed) connects to Chapter 11's dependent-censoring section and the principal-stratification lab (Lab 4).

## Common confusions

Per CLAUDE.md § Disambiguation Dictionary (Tier 1 Q4):

- **Confounding vs selection bias** — the lab uses **two** distinct weights: **IPTW** (for confounding) and **IPCW** (for censoring/selection); the chapter's point that IPTW alone is insufficient under covariate-dependent censoring is made concrete here.
- **Conditional vs marginal effect measure** — the lab targets the **marginal** HR and the marginal SPCE/RMST (averaged over the target population), not conditional (covariate-specific) survival effects.

Deck-internal distinctions worth flagging:

- **Hazard ratio vs SPCE/RMST** — the lab computes all three; the SPCE (survival-probability difference) and RMST (restricted-mean-survival difference) are the causal estimands, the HR the discouraged summary (Chapter 11).
- **IPTW vs IPTW+IPCW** — Steps 1–5 use only the treatment weight (completely-at-random, non-informative censoring); the IPCW section adds the censoring weight for covariate-dependent censoring.
- **Weighted KM vs weighted Cox** — the SPCE/RMST come from weighted Kaplan–Meier; the marginal HR from weighted Cox; the lab runs both.

## Quotes

> "Analyzing survival observational data with weighting" (lab title; authors Fan Li and Laine Thomas, 2023-11-17)

> "Survival Probability Causal Effect at time 180 = -0.054" (lab Step 2, the OW-adjusted SPCE output)

## Open Questions

- **Lab artifact (HTML, R Markdown).** This is an R-Markdown computing lab rendered to HTML (`lab-5-survival.html`); `source_pdf` points to the `.html` file and `deck_pages` is omitted. Its internal title "**Lab 5**" happens to match this batch's filename order, but **the course's internal lab numbering is offset from the batch filenames** — e.g. the survival lab cross-references the binary RHC lab as "Lab 3" (this vault's `lab-2-ps-binary`), and the principal-stratification lab's internal title is "Lab 6" (`lab-4`). Wikilinks here point by **content** (the correct page), with the source's internal lab number noted in prose.
- **Estimand field set to `ATE`.** The lab's causal estimands are the **survival-scale ATEs** — the SPCE $`S^{(1)}(t) - S^{(0)}(t)`$ and the RMST difference — over the sample / overlap target populations; no survival-specific value exists in the schema enum, so `estimand: ATE` is used (matching Chapter 11). The marginal HR is computed but, per the chapter, is *not* treated as a clean causal estimand. `paradigm: Rubin` (potential outcomes, PS / overlap weighting, weighted survival estimators).
- **Dataset / method citations.** The lab loads the RHC data (`rhc_demo.csv`) without citing Connors (the RHC/Connors-1996 origin is external background); the companion file is referenced but **not downloaded** here. The IPTW+IPCW method is cited in the lab only as **"Cheng et al. (2022)"** (*AJE*; DOI 10.1093/aje/kwac043) — the four-author list "Cheng, Li, Thomas and Li" is external enrichment; it is the same paper underlying Chapter 11's conditionally-independent-censoring estimator (and the lab's co-author Laine Thomas is a co-author of both the paper and the Chapter-11 deck).

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

