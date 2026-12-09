---
title: "STA 640 — Lab 2: Propensity-score matching and weighting (binary treatment)"
type: source
tags: [slides, STA640, fan-li, duke, lab, R, propensity-score, matching, IPW, overlap-weights, AIPW, RHC, PSweight, ATE]
created: 2026-06-25
last_updated: 2026-07-24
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
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-25 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-07-24, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html)

# STA 640 — Lab 2: Propensity-score matching and weighting (binary treatment)

## TL;DR

The R computing lab for **observational causal inference with a binary treatment**, walking through the full toolbox of Chapters 3.1–3.5 on a real dataset: **outcome regression**, **nearest-neighbour matching** (R package `Matching`, on the covariate design matrix with default normalized Euclidean distance), **propensity-score weighting** (R package **`PSweight`** — IPW for the ATE, ATT weights, and **overlap weights (OW)** for the ATO), and **augmented (AIPW) weighting** (doubly-robust for IPW, only singly-robust for the other schemes). The data are the **right heart catheterization (RHC)** study (Connors et al., 1996): $`n = 5735`$ critically ill patients, treatment $`Z`$ = `swang1` (RHC within 24 h of admission; $`n_1 = 2184`$ treated, $`n_0 = 3551`$ control), binary outcome $`Y`$ = `death` at 30 days, restricted to **20 top confounders**. The workflow estimates the **causal risk difference (RD), risk ratio (RR), and odds ratio (OR)** over **three target populations** — **ATE** (the sample population), **ATT** (the treated), and **ATO** (the overlap / clinical-equipoise population). The design stage estimates the PS by logistic regression and checks **balance** (standardized mean differences before vs. after weighting); the weighting dramatically improves balance (e.g. COPD SMD $`0.342 \to 0.002`$, Coma $`0.207 \to 0.028`$). The augmented estimates show **RHC increases 30-day mortality** (e.g. OW-augmented RR $`= 1.075`$, 95% CI $`[1.036, 1.117]`$; OW-augmented OR $`= 1.231`$ $`[1.104, 1.373]`$), with **overlap weighting giving the narrowest confidence intervals** — the lab's punchline, illustrating OW's general efficiency property (the lab notes this dataset's overlap is "satisfactory", so this is OW's efficiency in general, not a poor-overlap rescue).

## Background

This is the second lab of STA 640 (Fan Li, Duke), the computing companion to the observational-study chapters (3.1 outcome regression, 3.3 matching, 3.4 weighting, 3.5 doubly-robust). It uses the well-known **RHC** dataset: as the lab states, Connors et al. (1996) studied "the effectiveness of RHC with an observational study design" — right heart catheterization being a diagnostic procedure for directly measuring cardiac function in critically ill patients. (That the original Connors analysis controversially found RHC associated with *worse* survival is well-established external background, not stated in this lab.) The lab uses a cleaned version (`rhc_demo.csv`) with 20 confounders selected by an ad-hoc exploratory step "only to make the code run faster and by no means a recommended practice" (the lab is explicit that this is a teaching shortcut). Covariate interpretations follow the reference the lab cites for its covariate table, Hirano and Imbens (2001).

## Methods

The R workflow (packages `PSweight`, `Matching`, `glmnet`, `progress`):
- **Estimands and target populations.** Marginal **RD / RR / OR**, each over three target populations: **ATE** (sample population), **ATT** (treated population), **ATO** (overlap population at clinical equipoise) — point estimate, SE, and 95% CI for each.
- **Design — PS estimation and balance.** Estimate the propensity score $`e(X) = \Pr(Z=1 \mid X)`$ by **logistic regression** on the 20 confounders; inspect overlap via **density plots** of $`\hat e(X)`$ by arm; quantify **balance** via **standardized mean differences (SMD)** for each covariate, **before vs. after** weighting (the design stage uses no outcome data — the design/analysis separation; the "Rubin" attribution is lecture/external context, not named in the lab).
- **Outcome regression.** Direct regression adjustment for $`Y`$ on $`Z`$ and $`X`$ (the Chapter-3.1 baseline).
- **Matching (`Matching`).** Nearest-neighbour matching via the `Matching` package's `Match()` on the **covariate design matrix** with its **default normalized Euclidean distance** (the lab matches on covariates, *not* on the estimated PS), with `estimand = "ATE"` / `"ATT"`, then estimate the effect on the matched sample (Chapter 3.3).
- **Weighting (`PSweight`).** **IPW** (→ ATE), **ATT weights**, and **overlap weights** $`w \propto 1-e(X)`$ for treated, $`\propto e(X)`$ for control (→ ATO — the overlap weights of Chapter 3.4; the lab itself gives no methodology citation), with closed-form (sandwich) SEs.
- **Augmented weighting (AIPW / doubly-robust).** Combine the PS weights with an outcome model — the augmented IPW / ATT / OW estimators (Chapter 3.5). The lab is explicit that *only* the augmented **IPW** estimator is **doubly-robust** (consistent if *either* the PS or the outcome model is correct); for the **other weighting schemes (ATT / OW)** the augmented estimator is **only singly-robust** (consistent only if the chosen single model is correct). The augmentation improves efficiency in either case.

## Identification

The lab is an **observational** analysis, so identification rests on the Chapter-3 assumptions — **unconfoundedness** $`\{Y(1), Y(0)\} \perp\!\!\!\perp Z \mid X`$ and **overlap** $`0 < e(X) < 1`$ — *assumed*, not testable. The lab operationalizes the **design-then-analysis** discipline: estimate and balance the PS *before* touching the outcome, so the estimand (the RD/RR/OR over the chosen target population) is fixed by design. The choice of **target population** (ATE / ATT / ATO) is itself an identification decision — the **overlap population (ATO)** trades external generalizability for internal precision and exact (finite-sample) balance, which is why its CIs are narrowest. The augmented **IPW** estimator adds a **double-robustness** safeguard against PS *or* outcome-model misspecification; for the ATT and OW schemes the augmented estimator is **only singly-robust** (consistent only if the chosen single model is correct).

## Results

- **Weighting restores balance.** Pre-weighting SMDs show substantial imbalance (e.g. COPD $`0.342`$, Coma $`0.207`$, dementia $`0.163`$); after weighting they collapse toward zero (COPD $`0.002`$, Coma $`0.028`$, dementia $`0.035`$) — the design-stage success criterion.
- **RHC increases 30-day mortality (augmented estimates).** Risk ratio (augmented OW) $`= 1.075`$, SE $`0.019`$, 95% CI $`[1.036, 1.117]`$. Odds ratio: **augmented IPW** $`= 1.209`$ $`[1.071, 1.364]`$ (SE $`0.062`$; the plain non-augmented IPW OR is the slightly different $`1.211`$ $`[1.072, 1.369]`$); augmented ATT $`= 1.214`$ $`[1.071, 1.375]`$ (SE $`0.064`$); augmented OW $`= 1.231`$ $`[1.104, 1.373]`$ (SE $`0.056`$). All point to RHC *raising* the 30-day risk of death.
- **Overlap weighting is the most efficient.** "OW augmented weighting method has the smallest standard errors or the narrowest confidence intervals compared to other weighting methods" — the lab's closing observation, demonstrating the OW efficiency property (the lab states this dataset's overlap is satisfactory, so this reflects OW's general efficiency).

## Figures

Per the per-deck figure policy (Convention 11; default skip for slide/lab decks), no bitmaps are curated; the lab's figures are the **propensity-score density plots** (overlap by treatment arm) and the **balance (love) plots** of SMD before vs. after weighting, whose key numbers are reproduced under §Results.

## Limitations

- **Ad-hoc covariate selection.** The 20 confounders were picked by an exploratory step the lab itself flags as "by no means a recommended practice" — a speed shortcut, not a principled confounder-selection strategy.
- **Unconfoundedness is assumed.** With 20 of many possible confounders, residual confounding cannot be excluded; the estimates are causal *only* under the (untestable) unconfoundedness assumption — the very issue the RHC literature debates.
- **Target-population dependence.** The ATE/ATT/ATO estimates answer *different* causal questions on *different* populations; the narrower ATO CIs come at the cost of generalizing only to the overlap subpopulation.
- **Bootstrap variance for matching is biased.** The lab flags that bootstrapping the matching estimator's variance gives a biased variance estimate (Abadie and Imbens, 2008); Lin et al. (2023) provide a simple closed-form fix (Ding's textbook, p. 207-208). The lab nonetheless illustrates the bootstrap for pedagogy.

## Connections

Companion vault pages already present:

- [src-li-2024-sta640-ch03-4-observational-ps-weighting](src-li-2024-sta640-ch03-4-observational-ps-weighting.md) (uses) — the **direct lecture companion**: IPW, ATT weights, and **overlap weights** via the **`PSweight`** package, here applied to RHC.
- [src-li-2024-sta640-ch03-5-observational-doubly-robust](src-li-2024-sta640-ch03-5-observational-doubly-robust.md) (uses) — the **augmented (AIPW / doubly-robust)** weighting estimators the lab's final section implements.
- [src-li-2024-sta640-ch03-1-observational-outcome-regression](src-li-2024-sta640-ch03-1-observational-outcome-regression.md) — the outcome-regression baseline and the unconfoundedness + overlap assumptions.
- [src-li-2024-sta640-ch03-3-observational-stratification-matching](src-li-2024-sta640-ch03-3-observational-stratification-matching.md) (uses) — the matching chapter; the lab's matching section uses the `Matching` package on the covariate matrix (nearest-neighbour, normalized Euclidean — not PS-distance matching).
- [src-li-2024-sta640-lab-1-covariate-adjustment](src-li-2024-sta640-lab-1-covariate-adjustment.md) — the prior lab; the same SMD balance diagnostics, here used to *de-confound* (not just verify randomization).

Forward-references in prose (target pages not yet ingested):

- The multi-valued-treatment generalization of this weighting workflow is the subject of Lab 3 (GPS / multiple treatments).

## Common confusions

Related distinctions:

- **Matching vs IPW** — the lab runs *both* nearest-neighbour **matching** (`Matching`, on the covariate matrix, forming pairs) and **inverse-probability weighting** (`PSweight`, reweighting the sample); they target the same estimand differently (matching discards unmatched units; weighting reweights all). Note the lab's matching is on covariate distance, not on the PS.
- **ATE vs ATT** — the lab reports both, plus the **ATO** (overlap population); they are *different estimands* on *different populations*, not three estimates of one number.
- **Conditional vs marginal effect measure** — the lab targets **marginal** RD/RR/OR (averaged over the target population), distinct from a conditional (covariate-specific) effect; the OR's non-collapsibility makes the marginal/conditional distinction matter.

Deck-internal distinctions worth flagging:

- **Design vs analysis stage** — PS estimation and balance checking use *no* outcome data; only after balance is achieved is the outcome analysed (the design/analysis separation; "Rubin" and the Chapter-3.4 pointer are external course context).
- **Weighting vs augmented weighting** — plain IPW/OW relies on a correct PS model; the **augmented** (AIPW) version adds an outcome model — **doubly-robust only for IPW**, but **only singly-robust for the other weighting schemes** (ATT / OW) — improving efficiency in either case (Chapter 3.5).

## Quotes

> "Right heart catheterization (RHC) is a diagnostic procedure for directly measuring cardiac function in critically ill patients ... Connors et al. (1996) studied the effectiveness of RHC with an observational study design." (lab §1.1)

> "OW augmented weighting method has the smallest standard errors or the narrowest confidence intervals compared to other weighting methods." (lab §1.6, the closing observation)

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

## Open Questions

- **Lab artifact (PDF, R Markdown).** This is an R-Markdown computing lab rendered to PDF (`lab-2-PS-binary.pdf`, 23 pp); `source_pdf` points to it and `deck_chapter: "lab-2"` places it as the Chapter-3 (observational) lab.
- **Dataset citation.** The lab cites the RHC data (`rhc_demo.csv`) as "Connors et al. (1996)" (the right-heart-catheterization study; the *JAMA* journal is external background); the companion data file is referenced but **not downloaded** here. The covariate-interpretation table cites "Hirno and Imbens, 2001" — a **typo for Hirano and Imbens (2001)** — used above with the correct spelling; the lab cites it only for the covariate table (its characterization as the "canonical RHC PS-weighting reanalysis" is external background, not stated in the lab).
- **Estimand / paradigm.** `estimand: ATE` (the lab's primary target, alongside the ATT and ATO target populations; the survival-mortality contrast is reported as RD/RR/OR) and `paradigm: Rubin` (potential outcomes, propensity scores, design-vs-analysis, overlap weights), inherited from the Chapter-3 lecture material the lab implements.
