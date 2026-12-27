---
title: "STA 640 — Lab 1: Analyzing randomized trials — balance check and covariate adjustment"
type: source
tags: [slides, STA640, fan-li, duke, lab, R, RCT, covariate-adjustment, balance-check, standardized-difference, propensity-score, ATE]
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
deck_chapter: "lab-1"
deck_title: "Lab on Analyze Randomized Trials: Balance Check and Covariate Adjustment"
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-25 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-07-24, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html)

# STA 640 — Lab 1: Analyzing randomized trials — balance check and covariate adjustment

## TL;DR

An **R computing lab**, demonstrating the analysis workflow for a **randomized trial**: load the data, **check covariate balance** (absolute standardized differences and two-sample $`t`$-statistics), estimate the **causal effect** (difference in means and **covariate-adjusted regression**), and apply **propensity-score weighting** (overlap and inverse-probability weights). The lab states it is **adapted from Chapter 6.4 of Peng Ding's textbook *A First Course in Causal Inference***; the data are in `star.dta` from **Angrist et al. (2009)**, an experiment to evaluate strategies to improve academic performance among college freshmen at a Canadian university. Treatment $`Z`$ = `sfsp` (the arm offered **academic support services and financial incentives for good grades**) vs. control; outcome $`Y`$ = first-year GPA; a subset of $`n = 1156`$ students. Because assignment is randomized, the covariates are **well balanced** — the standardized differences for `female` and `gpa0` are tiny ($`-0.034`$ and $`-0.033`$, under the 0.1 threshold) and the $`t`$-statistics small ($`-0.55`$, $`-0.54`$) — so covariate adjustment is for **precision**, not de-confounding. The treatment effect on GPA is small and **not statistically significant** across all methods (unadjusted $`0.052`$, interacted-OLS $`0.068`$, OW/IPW $`0.067`$; $`p = 0.35`$–$`0.50`$). The lab implements the **ASD** and **$`t`$-statistic** balance functions from scratch, then Lin's interacted regression and PS weighting.

## Background

This is an R computing lab from STA 640 (Fan Li, Duke), an HTML/R-Markdown worksheet ("Housekeeping → Introduction → Analysis → Conclusions"). The lab's Introduction states the **example and code are adapted from Chapter 6.4 of Peng Ding's textbook *A First Course in Causal Inference***; in the course sequence (per the syllabus, not stated in the lab) it serves as the hands-on counterpart to the randomized-experiment theory of Chapters 2.1 (Fisher's and Neyman's inference) and 2.2 (covariate balance and adjustment), which are cross-referenced under §Connections. The data file `star.dta` is from **Angrist et al. (2009)** — an experiment to evaluate different strategies to improve academic performance among college freshmen at a Canadian university; the worksheet subsets to the **control** and **`sfsp`** arms (the latter offered academic support services and financial incentives for good grades).

## Methods

The R workflow (using base R plus `car` and `foreign`):
- **Load and subset (`foreign::read.dta`).** `angrist = read.dta("star.dta")`; subset to control + sfsp arms → $`n = 1156`$, 48 variables.
- **Define analysis variables.** Outcome $`Y`$ = `GPA_year1` (missing values mean-imputed); treatment $`Z`$ = `sfsp`; covariates $`X`$ = `{female, gpa0}` (a two-covariate focus).
- **Balance check — absolute standardized difference (ASD).** A from-scratch function: $`\text{ASD} = \dfrac{\bar X_1 - \bar X_0}{\sqrt{\widehat{\operatorname{Var}}(X_1) + \widehat{\operatorname{Var}}(X_0)}}`$ for each covariate, with the lab's stated **threshold of 0.1** (no citation given in the lab for the threshold).
- **Balance check — two-sample $`t`$-statistic.** $`t = \dfrac{\bar X_1 - \bar X_0}{\sqrt{\widehat{\operatorname{Var}}(X_1)/n_1 + \widehat{\operatorname{Var}}(X_0)/n_0}}`$ per covariate, with the lab's stated **threshold of 1.96**.
- **Causal estimate.** The unadjusted difference in means (`lm(y ~ z)`) and the **interacted regression of Lin (2013)** (the fully-interacted, centred-covariate OLS estimator), with HC2 robust SEs.
- **Propensity-score weighting.** Estimate a working PS by logistic regression and compute the weighted estimate under **two weighting schemes the lab runs side by side — overlap weights (OW) and inverse-probability weights (IPW)** (the lab notes only that "the technical details of PSW" are deferred to a later session; the Chapter-3.4 PS-weighting page is the course-sequence companion, linked under §Connections — not named in this lab).

## Identification

This lab analyses a **randomized** experiment, so identification is **by design**: randomization guarantees $`\{Y(1), Y(0)\} \perp\!\!\!\perp Z`$, making the simple difference in means unbiased for the ATE. Covariate adjustment (regression, PS weighting) is therefore for **variance reduction / precision**, not for removing confounding — and, as the balance diagnostics confirm, the covariates are already balanced. The lab's pedagogical point is that the *same* balance-check and weighting tools used to *de-confound* observational data are used here only to *verify* randomization and *sharpen* the estimate.

## Results

- **Balance (the lab's own framing: "some but not statistically significant imbalance").** Absolute standardized differences: `female` $`= -0.034`$, `gpa0` $`= -0.033`$ (both well below the 0.1 threshold). Two-sample $`t`$-statistics: `female` $`= -0.55`$, `gpa0` $`= -0.54`$ (well below 1.96). The lab's Conclusions states "there is some but not statistically significant imbalance in two covariates" — consistent with a successful randomization on $`n = 1156`$.
- **Treatment-effect estimates (all non-significant; estimate, s.e., $`t`$, $`p`$).** Unadjusted ATE $`0.052`$ ($`0.078`$, $`0.67`$, $`0.50`$); **interacted OLS** (Lin, 2013) $`0.068`$ ($`0.074`$, $`0.92`$, $`0.35`$); **OW** $`0.067`$ ($`0.078`$, $`0.87`$, $`0.39`$); **IPW** $`0.067`$ ($`0.078`$, $`0.85`$, $`0.39`$). The OW and IPW difference-in-means both give $`0.067`$. With balance already achieved, covariate adjustment "changed the point estimate slightly" (lab Conclusions) — a small precision adjustment, not a de-confounding correction; the program's effect on first-year GPA is a ≈ 0.05–0.07 grade-point increase that is not statistically distinguishable from zero.

## Figures

Per the per-deck figure policy (Convention 11; default skip for slide/lab decks), no bitmaps are curated. This lab renders **no figures or plots** — its only outputs are R console tables (balance diagnostics, the estimate table), reproduced numerically under §Results.

## Limitations

- **Two-covariate focus.** The worksheet adjusts for only `{female, gpa0}` for illustration; a full analysis would check balance on all 48 variables.
- **Mean imputation of the outcome.** Missing GPAs are mean-imputed for simplicity — a pedagogical shortcut, not a principled missing-data handling.
- **Precision, not de-confounding.** The methods *look* like observational adjustment but, in a successful RCT, do not remove bias (there is none to remove); transferring the same code to observational data would rely on unconfoundedness.

## Connections

Companion vault pages already present:

- [src-li-2024-sta640-ch02-2-rct-covariate-adjustment](src-li-2024-sta640-ch02-2-rct-covariate-adjustment.md) — the **direct lecture companion**: covariate balance (the standardized-difference / 0.1 threshold) and ANCOVA covariate adjustment (Lin, 2013), here implemented in R.
- [src-li-2024-sta640-ch02-1-rct-fisher-neyman](src-li-2024-sta640-ch02-1-rct-fisher-neyman.md) — the randomized-experiment inference (difference in means, randomization) the lab's design-based identification rests on.
- [src-li-2024-sta640-ch03-4-observational-ps-weighting](src-li-2024-sta640-ch03-4-observational-ps-weighting.md) (uses) — the propensity-score weighting the lab applies (here for precision; there for de-confounding).

## Common confusions

Per CLAUDE.md § Disambiguation Dictionary (Tier 1 Q4):

- **Effect modification vs interaction** — covariate adjustment in an RCT (regression with covariates) targets *precision* of the ATE, not heterogeneity; the lab does not estimate effect modification, only the marginal effect.

Deck-internal distinctions worth flagging:

- **Balance-check-as-verification (RCT) vs balance-as-goal (observational)** — here ASD/$`t`$-stats *verify* that randomization balanced the covariates (and they did: ASD ≈ $`-0.03`$); in observational studies the same diagnostics drive the *design* (matching/weighting until balance is achieved).
- **Adjustment for precision vs for confounding** — covariate adjustment and PS weighting reduce variance in an RCT but remove bias only in observational data; the lab uses the same code for the former.

## Quotes

> "Lab on Analyze Randomized Trials: Balance Check and Covariate Adjustment" (the lab title)

## Open Questions

- **Stated provenance: Peng Ding, not (directly) Fan Li's chapters.** The lab's Introduction explicitly says "the example and code is adapted from **Chapter 6.4 of the textbook *A first course in causal inference* by Peng Ding**" (arXiv:2305.18793). This page records that as the lab's origin; the Chapter-2.1/2.2/3.4 links under §Connections are **course-sequence cross-references** (the lab is the Chapter-2 lab in the STA 640 sequence), *not* the lab's stated derivation — an earlier draft wrongly presented the Fan Li chapters as the source's provenance.
- **Lab artifact (HTML, not a slide deck).** R-Markdown rendered to HTML (`lab-1-covariate-adjustment.html`), so `deck_pages` is omitted and `source_pdf` points to the `.html`; `deck_chapter: "lab-1"` is the batch/file order. `study_design: textbook-chapter` is the batch convention for this course material (the schema enum has no "lab" value — a known gap).
- **Dataset citation (as the lab states it).** The lab cites the data only as "**Angrist et al. (2009)**" (the `star.dta` file; an experiment on academic incentives/support for college freshmen at a Canadian university), linking `economics.mit.edu/.../AEJ508.pdf`. The full attribution (Angrist, Lang and Oreopoulos, *AEJ: Applied Economics*, 2009) and the `sfsp`-arm expansion are **externally correct but not stated in the lab** — recorded here as background, not asserted as the lab's wording; the data file is referenced but **not downloaded** here. The 0.1 ASD / 1.96 $`t`$ thresholds are the lab's own (no Austin 2011 or other citation appears in the lab).
- **Lin (2013) year — deck-internal typo.** The lab's prose cites "the interacted regression by **Lin (2013)**" (the correct year of Lin's *Annals of Applied Statistics* paper), while its code comment reads "`#Interacted OLS (Lin, 2023)`" — an apparent typo; this page uses the correct **2013**.
- **Estimand / paradigm.** `estimand: ATE` (the program's effect on GPA, identified by randomization) and `paradigm: Rubin` (potential outcomes, design-based inference + PS weighting).

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

