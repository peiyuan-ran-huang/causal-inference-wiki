---
title: "STA 640 — Lab 2: Propensity-score matching and weighting (binary treatment)"
type: source
tags: [slides, STA640, fan-li, duke, lab, R, propensity-score, matching, IPW, overlap-weights, AIPW, RHC, PSweight, ATE]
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
deck_chapter: "lab-2"
deck_title: "Lab: Propensity score matching and weighting (binary treatment)"
deck_pages: 23
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-25 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html)

# STA 640 — Lab 2: Propensity-score matching and weighting (binary treatment)

## TL;DR

The R computing lab for **observational causal inference with a binary treatment**, walking through methods of Chapters 3.1–3.5 on a real dataset: **outcome regression**, **nearest-neighbour matching** (R package `Matching`, on the covariate design matrix with default normalized Euclidean distance), **propensity-score weighting** (R package **`PSweight`** — IPW for the ATE, ATT weights, and **overlap weights (OW)** for the ATO), and **augmented (AIPW) weighting** (doubly-robust for IPW, only singly-robust for the other schemes). The data are the **right heart catheterization (RHC)** study (Connors et al., 1996): $`n = 5735`$ hospitalized adult patients, treatment $`Z`$ = `swang1` (RHC within 24 h of admission; $`n_1 = 2184`$ treated, $`n_0 = 3551`$ control), binary outcome $`Y`$ = `death` at 30 days (the lab's label; its own summary on p. 3, with a mean of 0.649 for `death` and a median of 166 for `survtime`, does not fit deaths within 30 days if `survtime` is in days), restricted to **20 top confounders**. The workflow estimates the **causal risk difference (RD), risk ratio (RR), and odds ratio (OR)** over **three target populations** — **ATE** (the population represented by the sample), **ATT** (the treated), and **ATO** (the overlap / clinical-equipoise population). The design stage estimates the PS by logistic regression and checks **balance** (standardized mean differences before vs. after weighting); the weighting improves balance (e.g., with IPW, COPD SMD $`0.342 \to 0.002`$, Coma $`0.207 \to 0.028`$). The augmented estimates show **RHC increases 30-day mortality** (e.g. OW-augmented RR $`= 1.075`$, 95% CI $`[1.036, 1.117]`$; OW-augmented OR $`= 1.231`$ $`[1.104, 1.373]`$), with **overlap weighting giving the narrowest confidence intervals compared to other weighting methods** — the lab's closing observation (p. 23; on p. 9 it calls the overlap of this dataset "satisfactory" and says that OW "tends to have the smallest variance").

## Background

This is a lab from STA 640 (Fan Li, Duke), the computing companion to the observational-study chapters (3.1 outcome regression, 3.3 matching, 3.4 weighting, 3.5 doubly-robust). It uses the **RHC** dataset: as the lab states, Connors et al. (1996) studied "the effectiveness of RHC with an observational study design" — right heart catheterization being a diagnostic procedure for directly measuring cardiac function in critically ill patients. (That the original Connors analysis controversially found RHC associated with *worse* survival is well-established external background, not stated in this lab.) The lab uses a cleaned version (`rhc_demo.csv`) with 20 confounders selected by an ad-hoc exploratory step "only to make the code run faster and by no means a recommended practice" (the lab is explicit that this is a teaching shortcut). Covariate interpretations follow the reference the lab cites for its covariate table, Hirano and Imbens (2001; the lab prints "Hirno"). The lab prints no course URL, so the `url` value in the frontmatter is not verified against it. It names no course, lab number or chapter either; what this page says of them is a cross-reference of the vault.

## Methods

The R workflow (packages `PSweight`, `Matching`, `glmnet`, `progress`):
- **Estimands and target populations.** Marginal **RD / RR / OR**, each over three target populations: **ATE** (the population represented by the sample), **ATT** (treated population), **ATO** (overlap population at clinical equipoise) — point estimate, SE, and 95% CI for each.
- **Design — PS estimation and balance.** Estimate the propensity score $`e(X) = \Pr(Z=1 \mid X)`$ by **logistic regression** on the 20 confounders; inspect overlap via **density plots** of $`\hat e(X)`$ by arm; quantify **balance** via **standardized mean differences (SMD)** for each covariate, **before vs. after** weighting (the design stage uses no outcome data — the design/analysis separation; the "Rubin" attribution is lecture/external context, not named in the lab).
- **Outcome regression.** Two logistic outcome models, one with the main effects of all covariates and one with main effects and treatment interactions selected by LASSO, give the predicted probabilities of death under treatment and control; potential outcomes are drawn from these probabilities, and the RD, RR and OR are calculated from the draws, with confidence intervals that the lab obtains "via bootstrap" (the code repeats the draws 1000 times from the same predicted probabilities, without resampling the data; pp. 10-13; the Chapter-3.1 baseline).
- **Matching (`Matching`).** Nearest-neighbour matching (this page's term, not the lab's) via the `Matching` package's `Match()` on the **covariate design matrix** with its **default normalized Euclidean distance** (the lab matches on covariates, *not* on the estimated PS), with `estimand = "ATE"` / `"ATT"`, then estimate the effect on the matched sample (Chapter 3.3).
- **Weighting (`PSweight`).** **IPW** (→ ATE), **ATT weights**, and **overlap weights** $`w \propto 1-e(X)`$ for treated, $`\propto e(X)`$ for control (→ ATO — the overlap weights of Chapter 3.4; the lab itself gives no methodology citation), with closed-form (sandwich) SEs.
- **Augmented weighting (AIPW / doubly-robust).** Combine the PS weights with an outcome model — the augmented IPW / ATT / OW estimators (Chapter 3.5). For each of the three the output prints the warning "The sandwich matrix not pd, therefore not invertable, use conservative variance instead, please double check" (pp. 20-21). The lab is explicit that *only* the augmented **IPW** estimator is **doubly-robust** (consistent if *either* the PS or the outcome model is correct); for the **other weighting schemes (ATT / OW)** the augmented estimator is **only singly-robust**.

## Identification

The lab is an **observational** analysis, so identification rests on the Chapter-3 assumptions — **unconfoundedness** $`\{Y(1), Y(0)\} \perp\!\!\!\perp Z \mid X`$ and **overlap** $`0 < e(X) < 1`$. Unconfoundedness is *assumed*, not testable; the overlap is visually assessed with density plots and called "satisfactory" (pp. 4, 9). The lab operationalizes the **design-then-analysis** discipline: estimate the PS and check covariate balance *before* the outcome analysis. For the **overlap population (ATO)** the lab reports exact balance after weighting and, compared to other weighting methods, the narrowest CIs. The augmented **IPW** estimator adds a **double-robustness** safeguard against PS *or* outcome-model misspecification; for the ATT and OW schemes the augmented estimator is **only singly-robust**.

## Results

- **Weighting improves balance.** Pre-weighting SMDs show substantial imbalance (e.g. COPD $`0.342`$, Coma $`0.207`$, `dementhx` (dementia, stroke or cerebral infarct, Parkinson's disease) $`0.163`$); after IPW they are close to zero (COPD $`0.002`$, Coma $`0.028`$, `dementhx` $`0.035`$).
- **RHC increases 30-day mortality (augmented estimates).** Risk ratio (augmented OW) $`= 1.075`$, SE $`0.019`$ (on this page's reading of the code on the log scale, like the SEs of the odds ratios below; pp. 22-23), 95% CI $`[1.036, 1.117]`$. Odds ratio: **augmented IPW** $`= 1.209`$ $`[1.071, 1.364]`$ (SE $`0.062`$; the plain non-augmented IPW OR is the slightly different $`1.211`$ $`[1.072, 1.369]`$); augmented ATT $`= 1.214`$ $`[1.071, 1.375]`$ (SE $`0.064`$); augmented OW $`= 1.231`$ $`[1.104, 1.373]`$ (SE $`0.056`$). All point to RHC *raising* the 30-day risk of death. The plain (non-augmented) ATT-weighted estimates point the same way, but their intervals include the null value: risk difference $`0.028`$ $`[-0.000, 0.057]`$, risk ratio $`1.043`$ $`[0.999, 1.089]`$, odds ratio $`1.135`$ $`[0.998, 1.290]`$ (pp. 18-20).
- **Overlap weighting has the smallest standard errors.** "OW augmented weighting method has the smallest standard errors or the narrowest confidence intervals compared to other weighting methods" — the lab's closing observation.

## Figures

> The pictures from the slides and labs of this lecture course are not shown in this public edition, because they are teaching material of the course and carry no open licence that we found. The captions are kept, and the originals can be seen through the [course page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html).

The lab's figures are the **propensity-score density plots and histogram** (overlap by treatment arm) and the **balance (love) plots** of SMD before vs. after weighting, whose key numbers are reproduced under §Results.

### Page 5, plot 1
*STA 640, Lab 2, page 5, plot 1. Comment in the lab: "Density plots of estimated propensity scores"; command: `plot(bal.rhc, type = 'density')`; heading of the plot: "Propensity score for group No RHC".* (figure not shown)

### Page 5, plot 2
*STA 640, Lab 2, page 5, plot 2. Comment in the lab: "Density plots of estimated propensity scores"; command: `plot(bal.rhc, type = 'density')`; heading of the plot: "Propensity score for group RHC".* (figure not shown)

### Page 6
*STA 640, Lab 2, page 6. Command: `plot(bal.rhc, type = 'hist')`.* (figure not shown)

### Page 10
*STA 640, Lab 2, page 10. Comment in the lab: "Check covariates balance using the metric average standardized differences (ASD)"; command: `plot(bal.rhc, metric = 'ASD')`.* (figure not shown)

### Page 16
*STA 640, Lab 2, page 16. Comment in the lab: "Covariates balance after trimming"; command: `plot(bal.rhc.trim, metric = 'ASD')`.* (figure not shown)

### Page 17, plot 1
*STA 640, Lab 2, page 17, plot 1. Comment in the lab: "Density plots of estimated propensity scores after trimming"; command: `plot(bal.rhc.trim, type = 'density')`; heading of the plot: "Propensity score for group No RHC".* (figure not shown)

### Page 17, plot 2
*STA 640, Lab 2, page 17, plot 2. Comment in the lab: "Density plots of estimated propensity scores after trimming"; command: `plot(bal.rhc.trim, type = 'density')`; heading of the plot: "Propensity score for group RHC".* (figure not shown)

## Limitations

- **Ad-hoc covariate selection.** The 20 confounders were picked by an exploratory step the lab itself flags as "by no means a recommended practice" — a speed shortcut, not a principled confounder-selection strategy.
- **Unconfoundedness is assumed.** With 20 of many possible confounders, residual confounding cannot be excluded; the estimates are causal *only* under the (untestable) unconfoundedness assumption.
- **Target-population dependence.** The ATE/ATT/ATO estimates answer *different* causal questions on *different* populations; the narrower ATO CIs are for the overlap population.
- **Bootstrap variance for matching is biased.** The lab flags that bootstrapping the matching estimator's variance gives a biased variance estimate (Abadie and Imbens, 2008); Lin et al. (2023) provide a simple closed-form fix (Ding's textbook, p. 207-208). The lab nonetheless illustrates the bootstrap for pedagogy.

## Connections

Companion vault pages already present:

- [src-li-2024-sta640-ch03-4-observational-ps-weighting](src-li-2024-sta640-ch03-4-observational-ps-weighting.md) (uses) — the **direct lecture companion**: IPW, ATT weights, and **overlap weights** via the **`PSweight`** package, here applied to RHC.
- [src-li-2024-sta640-ch03-5-observational-doubly-robust](src-li-2024-sta640-ch03-5-observational-doubly-robust.md) (uses) — the **augmented** weighting estimators the lab's final section implements.
- [src-li-2024-sta640-ch03-1-observational-outcome-regression](src-li-2024-sta640-ch03-1-observational-outcome-regression.md) — the outcome-regression baseline and the unconfoundedness + overlap assumptions.
- [src-li-2024-sta640-ch03-3-observational-stratification-matching](src-li-2024-sta640-ch03-3-observational-stratification-matching.md) (uses) — the matching chapter; the lab's matching section uses the `Matching` package on the covariate matrix (nearest-neighbour, normalized Euclidean — not PS-distance matching).
- [src-li-2024-sta640-lab-1-covariate-adjustment](src-li-2024-sta640-lab-1-covariate-adjustment.md) — the prior lab; the same SMD balance diagnostics, here used to check the balance before and after *weighting* (not to verify randomization).

Forward-references in prose:

- The multi-valued-treatment generalization of this weighting workflow is the subject of Lab 3 (GPS / multiple treatments).

## Common confusions

Per CLAUDE.md § Disambiguation Dictionary (Tier 1 Q4):

- **Matching vs IPW** — the lab runs *both* nearest-neighbour **matching** (`Matching`, on the covariate matrix, forming pairs) and **inverse-probability weighting** (`PSweight`, reweighting the sample). Note the lab's matching is on covariate distance, not on the PS.
- **ATE vs ATT** — the lab reports both, plus the **ATO** (overlap population); they are *different estimands* on *different populations*, not three estimates of one number.
- **Conditional vs marginal effect measure** — the lab targets **marginal** RD/RR/OR (built from marginal means over the target population), distinct from a conditional (covariate-specific) effect; the OR's non-collapsibility makes the marginal/conditional distinction matter.

Deck-internal distinctions worth flagging:

- **Design vs analysis stage** — PS estimation and balance checking use *no* outcome data; the outcome is analysed after the balance check (the design/analysis separation; "Rubin" and the Chapter-3.4 pointer are external course context).
- **Weighting vs augmented weighting** — plain IPW/OW relies on a correct PS model; the **augmented** (AIPW) version adds an outcome model — **doubly-robust only for IPW**, but **only singly-robust for the other weighting schemes** (ATT / OW) (p. 20).

## Quotes

> "Right heart catheterization (RHC) is a diagnostic procedure for directly measuring cardiac function in critically ill patients ... Connors et al. (1996) studied the effectiveness of RHC with an observational study design." (lab §1.1)

> "OW augmented weighting method has the smallest standard errors or the narrowest confidence intervals compared to other weighting methods." (lab §1.6, the closing observation)

## Open Questions

- **Lab artifact (PDF, R Markdown).** This is an R-Markdown computing lab rendered to PDF (`lab-2-PS-binary.pdf`, 23 pp); `source_pdf` points to it and `deck_chapter: "lab-2"` places it as the Chapter-3 (observational) lab.
- **Dataset citation.** The lab cites the RHC data (`rhc_demo.csv`) as "Connors et al. (1996)" (the right-heart-catheterization study; the *JAMA* journal is external background); the companion data file is referenced but **not downloaded** here. The covariate-interpretation table cites "Hirno and Imbens, 2001" — a **typo for Hirano and Imbens (2001)** — used above with the correct spelling; the lab cites it only for the covariate table.
- **Estimand / paradigm.** `estimand: ATE` (alongside the ATT and ATO target populations; the survival-mortality contrast is reported as RD/RR/OR) and `paradigm: Rubin` (potential outcomes, propensity scores, design-vs-analysis, overlap weights), inherited from the Chapter-3 lecture material the lab implements.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

