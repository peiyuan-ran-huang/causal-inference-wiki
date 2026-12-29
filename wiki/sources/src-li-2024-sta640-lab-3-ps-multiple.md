---
title: "STA 640 — Lab 3: Propensity-score weighting with multiple treatments"
type: source
tags: [slides, STA640, fan-li, duke, lab, R, propensity-score, generalized-propensity-score, multiple-treatments, overlap-weights, IPW, health-disparities, PSweight, MEPS, ATE]
created: 2026-06-25
last_updated: 2026-12-27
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
deck_chapter: "lab-3"
deck_title: "Lab: Propensity Score Weighting with Multiple Treatments"
deck_pages: 15
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-25 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html)

# STA 640 — Lab 3: Propensity-score weighting with multiple treatments

## TL;DR

The R computing lab for **propensity-score weighting with a multi-valued "treatment"**, extending Lab 2's binary toolbox to $`J > 2`$ groups via the **generalized propensity score (GPS)** and **generalized balancing weights** (the content of Chapter 3.6). It uses the **`PSweight`** package on a **synthetic 2009 MEPS** (Medical Expenditure Panel Survey) dataset to study **health-expenditure disparities** across four race groups — **Asian, Black, Hispanic, White** ($`n`$: Asian 1458, Black 4003, Hispanic 5221, White 9764) — with outcome `healthExp` (2009 total health expenditure), 20 categorical + 5 continuous covariates, framed as **"unconfounded descriptive comparisons."** The GPS is fit by **multinomial logistic regression**; overlap is checked per group (the Asian and Black GPS are right-skewed); then **IPW**, **overlap weighting (generalized OW)**, and **ATT weighting** (relative to a reference group) estimate the **six pairwise contrasts** (the average controlled difference in expenditure between each pair of the four groups), with **robust sandwich SEs**, plus **augmented** versions. The IPW results show **Asian has the lowest adjusted expenditure**: Black − Asian $`\approx \$1764`$ ($`[928, 2599]`$), Hispanic − Asian $`\approx \$1684`$ ($`[655, 2713]`$), White − Asian $`\approx \$2272`$ ($`[1552, 2992]`$) — all clearly above zero without trimming; after trimming, of these three only White − Asian excludes zero. With IPW without trimming, the Black/Hispanic/White pairwise differences are smaller, and their robust sandwich intervals include zero (the bootstrap interval for White − Black, $`[53, 957]`$, from a number of replicates that the lab calls "likely not adequate" (p. 7), does not, nor does the augmented IPW one, $`[66, 1085]`$).

## Background

This is a lab on propensity-score weighting with multiple treatments from STA 640 (Fan Li, Duke), the computing companion to **Chapter 3.6 (causal inference with non-binary / multiple treatments)**. It shows the **balancing-weights framework generalized from binary to multi-valued treatments** through the GPS $`e_j(X) = \Pr(Z = j \mid X)`$ and the generalized weights, using the `PSweight` package. The application is a **health-disparities** problem: comparing 2009 health expenditure across four race groups on synthetic MEPS data — a setting where race is not a manipulable "treatment", so the analysis is explicitly a **descriptive comparison** that *adjusts for* (balances) measured covariates to isolate the controlled difference, rather than a manipulation-based causal effect. Covariate interpretations follow the reference the lab cites for its covariate table, Li and Li (2019) (its description as the generalized-overlap-weights paper is external context, per Chapter 3.6, not stated in the lab). The lab prints no course URL, so the `url` value in the frontmatter is not verified against it.

## Methods

The R workflow (package `PSweight`):
- **Estimands.** The **six pairwise contrasts** among the four race groups (the average controlled difference in expenditure between two groups), each over a chosen **target population** — point estimate, **robust sandwich SE** (for the IPW estimates, pp. 6-7, the bootstrap is shown beside it; for the augmented ATT estimates, p. 15, the bootstrap with 20 replicates is used), and 95% CI.
- **Design — GPS estimation and balance.** Fit the **generalized propensity score** by **multinomial logistic regression** ($`e_j(X)`$ for each of the 4 groups); visually check **overlap** via per-group GPS density plots (`SumStat` with `weight = c("IPW","overlap","treated")`); assess **balance** via standardized differences after each weighting scheme.
- **Analysis — weighting.** Three balancing-weight schemes for multiple groups: **IPW** (→ generalized ATE), **overlap weighting** (→ the generalized overlap / equipoise population), and **ATT weighting** relative to a **reference group** (not specified in the lab's code, so the last in alphabetic order, White; p. 13). The pairwise contrasts are read off via a contrast matrix (e.g. `c(-1,1,0,0)` = group 2 − group 1).
- **Augmented weighting.** Augmented versions of each scheme (Chapter 3.5), combining the GPS weights with an outcome model. Not all of them are doubly robust: there is no doubly robust estimator for overlap weights (Chapter 3.5, slide 33).

## Identification

This is an **unconfounded descriptive comparison**, not a manipulation experiment: race is a non-manipulable attribute, so the target is the **average controlled difference** in expenditure between groups *after balancing measured covariates*. It involves no potential outcomes and so requires neither SUTVA nor unconfoundedness; **overlap of the GPS** across all groups is still needed (Chapter 3.4, slide 58). The GPS reduces the multi-group covariate-balancing problem to balancing on the $`J`$-vector of scores; the **generalized overlap weights** target the **equipoise subpopulation** where all groups have comparable covariate profiles, trading representativeness for balance and precision. On this page's reading, the estimand is a **disparity** (a descriptive, covariate-controlled contrast), not a counterfactual effect of changing race.

## Results

IPW estimates of the six pairwise expenditure contrasts (point estimate, 95% CI; positive = first-named group spends more), with robust sandwich SEs:

- **Black − Asian:** $`\$1763.88`$ $`[928.45, 2599.32]`$ ($`p < 0.001`$).
- **Hispanic − Asian:** $`\$1683.97`$ $`[654.58, 2713.36]`$ ($`p = 0.001`$).
- **White − Asian:** $`\$2272.11`$ $`[1552.28, 2991.93]`$ ($`p < 0.001`$).
- **Hispanic − Black:** $`-\$79.92`$ $`[-982.28, 822.45]`$ ($`p = 0.86`$).
- **White − Black:** $`\$508.22`$ $`[-14.04, 1030.48]`$ ($`p = 0.056`$).
- **White − Hispanic:** $`\$588.14`$ $`[-206.49, 1382.77]`$ ($`p = 0.15`$).

The pattern: **Asian has the lowest adjusted health expenditure** — Black, Hispanic, and White all spend roughly \$1.7–2.3k more than Asian (CIs excluding zero) — whereas the differences *among* Black, Hispanic, and White are small and not distinguishable from zero. The other schemes give different numbers: with overlap weighting, Black − Asian is $`\$573.04`$ $`[41.11, 1104.97]`$, and White − Black, $`\$567.08`$ $`[108.44, 1025.71]`$, excludes zero, as does White − Hispanic, $`\$486.34`$ $`[24.63, 948.04]`$ (p. 14; overlap weighting generally gives the narrowest CIs, as in Lab 2). After IPW trimming at $`\delta = 0.03`$ the intervals for Black − Asian, $`\$486.67`$ $`[-197.49, 1170.83]`$, and Hispanic − Asian, $`\$529.09`$ $`[-51.72, 1109.90]`$, include zero (p. 10), and so they do after optimal trimming (p. 13) and with augmented overlap weighting (p. 15); the interval for White − Asian excludes zero in every scheme. Overlap is adequate across groups, though the Asian and Black GPS distributions are right-skewed (some units have very small GPS for the Asian group).

## Figures

> The pictures from the slides and labs of this lecture course are not shown in this public edition, because they are teaching material of the course and carry no open licence that we found. The captions are kept, and the originals can be seen through the [course page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html).

The lab's figures are the **per-group generalized-PS density plots** (overlap diagnostics across the four race groups) and the **balance plots** across weighting schemes, whose substance (overlap adequacy, Asian/Black right-skew) is described under §Methods/§Results.

### Page 3
*STA 640, Lab 3, page 3. Comment in the lab: "Density plots of estimated propensity scores"; command: `plot(bal.meps, type = 'density')`; heading of the plot: "Propensity score for group Asian".* (figure not shown)

### Page 4, plot 1
*STA 640, Lab 3, page 4, plot 1. Comment in the lab: "Density plots of estimated propensity scores"; command: `plot(bal.meps, type = 'density')`; heading of the plot: "Propensity score for group Black".* (figure not shown)

### Page 4, plot 2
*STA 640, Lab 3, page 4, plot 2. Comment in the lab: "Density plots of estimated propensity scores"; command: `plot(bal.meps, type = 'density')`; heading of the plot: "Propensity score for group Hispanic".* (figure not shown)

### Page 4, plot 3
*STA 640, Lab 3, page 4, plot 3. Comment in the lab: "Density plots of estimated propensity scores"; command: `plot(bal.meps, type = 'density')`; heading of the plot: "Propensity score for group White".* (figure not shown)

### Page 5
*STA 640, Lab 3, page 5. Comment in the lab: "Check covariates balance using the metric average standardized differences (ASD)"; command: `plot(bal.meps, metric = 'ASD')`.* (figure not shown)

### Page 8
*STA 640, Lab 3, page 8. Comment in the lab: "Covariates balance after trimming"; command: `plot(bal.meps.trim, metric = 'ASD')`.* (figure not shown)

### Page 9, plot 1
*STA 640, Lab 3, page 9, plot 1. Comment in the lab: "Density plots of estimated propensity scores after trimming"; command: `plot(bal.meps.trim, type = 'density')`; heading of the plot: "Propensity score for group Asian".* (figure not shown)

### Page 9, plot 2
*STA 640, Lab 3, page 9, plot 2. Comment in the lab: "Density plots of estimated propensity scores after trimming"; command: `plot(bal.meps.trim, type = 'density')`; heading of the plot: "Propensity score for group Black".* (figure not shown)

### Page 9, plot 3
*STA 640, Lab 3, page 9, plot 3. Comment in the lab: "Density plots of estimated propensity scores after trimming"; command: `plot(bal.meps.trim, type = 'density')`; heading of the plot: "Propensity score for group Hispanic".* (figure not shown)

### Page 10
*STA 640, Lab 3, page 10. Comment in the lab: "Density plots of estimated propensity scores after trimming"; command: `plot(bal.meps.trim, type = 'density')`; heading of the plot: "Propensity score for group White".* (figure not shown)

### Page 11
*STA 640, Lab 3, page 11. Comment in the lab: "Covariates balance after trimming"; command: `plot(bal.meps.trim.opt, metric = 'ASD')`.* (figure not shown)

### Page 12, plot 1
*STA 640, Lab 3, page 12, plot 1. Comment in the lab: "Density plots of estimated propensity scores after trimming"; command: `plot(bal.meps.trim.opt, type = 'density')`; heading of the plot: "Propensity score for group Asian".* (figure not shown)

### Page 12, plot 2
*STA 640, Lab 3, page 12, plot 2. Comment in the lab: "Density plots of estimated propensity scores after trimming"; command: `plot(bal.meps.trim.opt, type = 'density')`; heading of the plot: "Propensity score for group Black".* (figure not shown)

### Page 12, plot 3
*STA 640, Lab 3, page 12, plot 3. Comment in the lab: "Density plots of estimated propensity scores after trimming"; command: `plot(bal.meps.trim.opt, type = 'density')`; heading of the plot: "Propensity score for group Hispanic".* (figure not shown)

### Page 13
*STA 640, Lab 3, page 13. Comment in the lab: "Density plots of estimated propensity scores after trimming"; command: `plot(bal.meps.trim.opt, type = 'density')`; heading of the plot: "Propensity score for group White".* (figure not shown)

## Limitations

- **Synthetic data.** The MEPS dataset is *synthetic* — the disparity numbers are illustrative of the method, not real-world health-disparity estimates.
- **Descriptive, not manipulative.** Race is not a manipulable treatment; the contrasts are covariate-controlled *disparities*.
- **Overlap caveats with more groups.** The lab finds the overlap sufficient; the right-skewed Asian/Black GPS and the units with very small GPS for the Asian group flag regions where IPW can be unstable. The lab's stated remedy is **IPW trimming** to avoid undue influence of units with extremely small propensity scores: fixed-threshold trimming at $`\delta = 0.03`$ (excluding units whose smallest GPS is below 0.03) trims **nearly 30.6%** of patients (mostly Black, Hispanic, and White), with covariate balance preserved and overlap maintained after trimming (an alternative **optimal trimming** rule trims far fewer). Separately, the love plot shows that **overlap weighting balances all covariates relatively well**, whereas **IPW and ATT weighting no longer provide an effective improvement** of balance compared to the binary treatment case — some covariates have a *larger* standardized mean difference than unweighted. OW also generally has the narrowest CIs.

## Connections

Companion vault pages already present:

- [src-li-2024-sta640-ch03-6-observational-non-binary-treatment](src-li-2024-sta640-ch03-6-observational-non-binary-treatment.md) (uses) — the **direct lecture companion**: the generalized propensity score and **generalized overlap weights** for multi-valued treatments (Li and Li, 2019), here applied to the four-group MEPS disparities.
- [src-li-2024-sta640-ch03-4-observational-ps-weighting](src-li-2024-sta640-ch03-4-observational-ps-weighting.md) (uses) — the binary balancing-weights framework (IPW, overlap weights, `PSweight`) this lab generalizes.
- [src-li-2024-sta640-lab-2-ps-binary](src-li-2024-sta640-lab-2-ps-binary.md) — the binary-treatment lab on the same `PSweight` package; this lab is its multi-group extension.
- [src-li-2024-sta640-ch03-5-observational-doubly-robust](src-li-2024-sta640-ch03-5-observational-doubly-robust.md) (uses) — the augmented (AIPW) weighting the lab's analysis section also runs.

Forward-references in prose:

- The health-disparities framing (descriptive comparison vs. manipulable cause) connects to the broader "causal inference for non-manipulable exposures" discussion beyond the course.

## Common confusions

Per CLAUDE.md § Disambiguation Dictionary (Tier 1 Q4):

- **PSM vs IPW** — the lab uses **weighting** (generalized IPW / overlap / ATT) rather than matching.
- **ATE vs ATT** — in the terms of Chapter 3.6 (the lab itself does not define the first two), the lab reports the generalized ATE (IPW), the overlap-population (ATO) contrasts, and ATT relative to a **reference group**; with four groups each is a *set of six pairwise* contrasts, not a single number.

Deck-internal distinctions worth flagging:

- **Binary vs multiple treatments** — the GPS $`e_j(X) = \Pr(Z=j \mid X)`$ (multinomial) generalizes the binary $`e(X)`$; the balancing weights and the overlap-weight equipoise population extend accordingly (Chapter 3.6).
- **Causal effect vs descriptive disparity** — race is non-manipulable, so the contrasts are **covariate-controlled disparities** ("unconfounded descriptive comparisons"), not effects of an intervention. The lab states the descriptive aim (p. 1) but not this reason, and once writes "causal risk difference" (p. 10).
- **Weighting vs augmented weighting** — plain GPS weighting vs the augmented versions (Chapter 3.5).

## Quotes

> "This analysis will be focusing on unconfounded descriptive comparisons." (lab §1, on the health-disparities framing)

> "We wish to study the health disparities between Asian, Black, White, and Hispanic (race) ... estimating six marginal (marginal means over the specific target population) contrasts of two out of four groups, i.e., the average controlled difference between two groups regarding the medical expenditure." (lab §1.1)

## Open Questions

- **Lab artifact (PDF, R Markdown).** This is an R-Markdown computing lab rendered to PDF (`lab-3-PS-multiple.pdf`, 15 pp); `source_pdf` points to it and `deck_chapter: "lab-3"` places it as the Chapter-3.6 (multiple-treatment) lab.
- **Estimand field set to `ATE`.** The lab's estimand is the **average controlled difference** (the pairwise disparity) over a target population — closest to the generalized **ATE** (with overlap-ATO and reference-group-ATT variants); no "controlled difference / disparity" value exists in the schema enum, so `estimand: ATE` is used, with the descriptive-disparity nature noted. `paradigm: Rubin` (generalized propensity score, balancing weights), inherited from Chapter 3.6.
- **Synthetic dataset.** The `meps_syn.csv` is a *synthetic* version of 2009 MEPS data; the companion file is referenced by the lab but **not downloaded** here. The lab cites **Li and Li (2019)** only for the covariate-interpretation table (its topic — generalized overlap weights — is external context per Chapter 3.6).

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

