---
title: "STA 640 — Lab 4: Principal stratification analysis with the PStrata package"
type: source
tags: [slides, STA640, fan-li, duke, lab, R, principal-stratification, PStrata, noncompliance, CACE, encouragement-design, bayesian, LATE]
created: 2026-06-25
last_updated: 2026-12-29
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
estimand: LATE
url: https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html
deck_chapter: "lab-4"
deck_title: "Lab: Principal Stratification Analysis with the PStrata package"
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-25 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html)

# STA 640 — Lab 4: Principal stratification analysis with the PStrata package

## TL;DR

The R computing lab for **principal stratification** (Chapter 6.2), demonstrating the **`PStrata`** package (Liu and Li, 2023 — Fan Li and Bo Liu's Bayesian-mixture-model implementation, R → Stan). It fits the latent-stratum mixture model and reports **principal causal effects (PCEs)** via three functions — `PStrata` (fit), `PSOutcome` (stratum-specific outcome means), and `PSContrast` (within-stratum contrasts) — across three examples. **Example 1 (flu data, real):** an **encouragement design** for influenza vaccination — `encouragement` (physician reminder) → `vaccination` → `hospital` (flu-related hospitalization) — fit under **monotonicity** (strata `n = "00*"` never-taker, `c = "01"` complier, `a = "11*"` always-taker; `*` = exclusion restriction). The estimated stratum proportions are **never-taker 0.69, complier 0.11, always-taker 0.19**; the complier hospitalization probabilities are $`0.167`$ (control) vs. $`0.070`$ (treated), giving a **complier average causal effect (CACE)** of **$`-0.098`$, 95% CrI $`[-0.244, 0.023]`$** (encouragement-induced vaccination lowers compliers' flu-hospitalization risk by ≈ 10 pp, the credible interval crossing zero), with the never-taker and always-taker contrasts pinned to $`0`$ by the exclusion restriction. **Examples 2–3 (simulated)** illustrate the package: two-sided noncompliance with true stratum probabilities $`(0.3, 0.5, 0.2)`$, estimated as $`(0.27, 0.54, 0.19)`$, and an extension to two post-treatment variables.

## Background

This is the principal-stratification computing lab of STA 640 (Fan Li, Duke; authored with **Bo Liu**, dated 2023-12-01), the hands-on companion to **Chapter 6.2**. (Its internal title is "Lab 6"; it is the fourth lab in this batch's `labs/` folder.) It operationalizes the latent-mixture estimation of principal causal effects with the **`PStrata`** R package, which fits the Bayesian principal-stratification mixture model (priors + Stan/MCMC) and exposes a clean fit → outcome → contrast workflow. The flagship example is the classic **flu vaccine encouragement design** — the lab states that the data were first studied by **McDonald, Hui and Tierney (1992)** and later reanalyzed by **Hirano et al. (2000)**: physicians were randomly sent a reminder to encourage influenza vaccination, but actual vaccination was the patient's choice — a noncompliance setting.

## Methods

The R workflow (package `PStrata`, Bayesian backend):
- **`PStrata(S.formula, Y.formula, Y.family, data, strata, prior_intercept, prior_coefficient, ...)`** — fit the mixture model. The **S-formula** (`encouragement + vaccination ~ age + copd`) is the principal-strata model (covariates predicting stratum membership); the **Y-formula** (`hospital ~ age + copd`, `binomial(logit)`) is the stratum-specific outcome model. The **`strata` argument** declares the allowed strata and assumptions: `c(n = "00*", c = "01", a = "11*")` encodes **monotonicity** (no defiers — the omitted `"10"` stratum) and the **exclusion restriction** (the `*` on `00`/`11`, fixing never-takers' and always-takers' treatment effects to zero). Priors are normal; fit by MCMC (`chains`, `warmup`, `iter`).
- **`PSOutcome(fit)`** — posterior stratum-specific outcome means $`\mathbb{E}[Y(z) \mid S]`$ (e.g. `c:0`, `c:1` for compliers under control/treatment).
- **`PSContrast(outcome, Z = TRUE)`** — the within-stratum treatment contrasts $`\mathbb{E}[Y(1) - Y(0) \mid S]`$, i.e. the **principal causal effects** (the complier row is the CACE; the ER strata are exactly 0).
- **Simulation examples (2–3):** generate data with known strata and fit them, including a **two-post-treatment-variable** extension.

## Identification

The lab is the computational realization of Chapter 6.2's identification: principal strata $`S = (D(0), D(1))`$ are **latent**, so the observed $`(Z, D)`$ cells are mixtures, and identification of the **principal causal effects** rests on **unconfoundedness** (randomized encouragement), **monotonicity** (no defiers — encoded by omitting the `"10"` stratum), and the **exclusion restriction** (encoded by the `*`, forcing $`\mathbb{E}[Y(1) - Y(0) \mid S] = 0`$ for never-takers and always-takers, so the assignment effect for them is zero). Under these, the **complier** contrast is the identified **CACE/LATE**. Estimation is via the Bayesian **`PStrata`** mixture model under the stated normal priors (`prior_normal(0, 1)`); the posterior credible intervals carry the estimation uncertainty (the flu CACE's CrI crosses zero). (The identification-vs-weak-identification theory of PCEs belongs to the **Chapter 6.2 lecture**, not this lab — the lab itself only fits the model and contrasts the strata.)

## Results

- **Flu encouragement design (Example 1, real data).** Stratum proportions (posterior mean): **never-taker $`0.694`$, complier $`0.114`$, always-taker $`0.192`$** (most patients would not vaccinate regardless of the reminder). Complier hospitalization probability: **$`0.167`$ under control vs. $`0.070`$ under encouragement**. **CACE** (complier $`\{1\}-\{0\}`$ contrast): **$`-0.098`$, 95% CrI $`[-0.244, 0.023]`$** (the `PSContrast` code table's 2.5% bound is $`-0.2439`$, which rounds to $`-0.244`$ as this page reports; the lab's prose separately states $`-0.247`$, a source-internal discrepancy from the table's $`-0.2439`$) — encouragement-induced vaccination reduces compliers' flu-hospitalization risk by ≈ 10 percentage points, though the interval includes zero. Never-taker and always-taker contrasts are exactly $`0.000`$ (the exclusion restriction, by construction).
- **Two-sided noncompliance (Example 2, simulated, $`N = 500`$).** True stratum probabilities $`(0.3, 0.5, 0.2)`$ are estimated by posterior means **$`(0.271, 0.536, 0.192)`$**; the complier contrast is $`6.070`$, 95% CrI $`[6.018, 6.125]`$ (mean effect in the data-generating model: $`6`$). (The executed code sets $`N = 500`$ — the value reported here; the lab's prose separately says it generates "1000 units," a source-internal discrepancy.)
- **Two post-treatment variables (Example 3, simulated).** Demonstrates the package's extension to multiple intermediate variables (the Chapter-6.2 "multiple intermediates" case), fit and contrasted analogously. This wiki's observation: the stratum proportions come out close to the simulated ones except for `cc` ($`0.26`$, simulated $`0.20`$), and the printed contrasts of the two strata with an effect do not. For `nc` the posterior median is $`-5.11`$ (simulated: $`-2`$), for `cc` it is $`6.08`$ (simulated: $`3`$); the 95% CrIs, $`[-5.41, -1.91]`$ and $`[2.84, 6.28]`$, only just contain the simulated values. The lab does not comment on this. (The code sets $`N = 500`$ and gives `cc` the effect of $`3`$; the prose says 10,000 units and gives that effect to 0011, `na`.)

## Figures

Per the per-deck figure policy (Convention 11; default skip for slide/lab decks), no bitmaps are curated; the lab's output is posterior-summary tables (stratum proportions, stratum-specific outcomes, contrasts) reproduced numerically under §Results; any MCMC trace/posterior-density diagnostics are not curated.

## Limitations

- **Wide credible interval.** The flu CACE's credible interval crosses zero — the complier subgroup is small (≈ 11%), so the effect is imprecisely estimated, not a coding flaw.
- **Assumption-laden.** The point identification relies on **monotonicity** and the **exclusion restriction** (encoded in `strata`). The Bayesian fit also depends on the prior and the (parametric) S- and Y-model specifications.
- **Teaching-scale fits.** Two of the three examples use simulated data, and Example 2 runs a single chain of 1,000 iterations; the lab text shows no convergence diagnostics, which real analyses need.

## Connections

Companion vault pages already present:

- [src-li-2024-sta640-ch06-2-principal-stratification](src-li-2024-sta640-ch06-2-principal-stratification.md) (uses) — the **direct lecture companion**: principal stratification, the latent-mixture model, monotonicity / exclusion restriction, and the **`PStrata`** package (Liu and Li, 2023) this lab drives.
- [src-li-2024-sta640-ch06-1-instrumental-variables](src-li-2024-sta640-ch06-1-instrumental-variables.md) — the noncompliance / CACE / LATE framework the flu encouragement design instantiates (encouragement as the instrument).
- [src-li-2024-sta640-ch10-bayesian-causal](src-li-2024-sta640-ch10-bayesian-causal.md) (uses) — Bayesian causal inference, the approach behind the mixture models that `PStrata` fits.

Forward-references in prose:

- The truncation-by-death and survival principal-stratification settings connect to the causal-survival lab (Lab 5) and Chapter 11's dependent-censoring discussion.

## Common confusions

Per CLAUDE.md § Disambiguation Dictionary (Tier 1 Q4):

- **ITT vs per-protocol** — the encouragement design's ITT (effect of the *reminder*) differs from the complier-specific **CACE** (effect of *vaccination* among compliers); `PStrata` targets the latter via the latent strata, not a naive per-protocol comparison.
- **Identifiability vs identifying assumption** — the strata are latent (not point-identified without assumptions); **monotonicity** and **exclusion restriction** (the `*`/omitted-stratum encoding) are the *identifying assumptions* that make the CACE estimable.

Deck-internal distinctions worth flagging:

- **Stratum encoding `"00*"` / `"01"` / `"11*"`** — the digit pair is $`(D(0), D(1))`$; the omitted `"10"` encodes **monotonicity** (no defiers) and the `*` encodes the **exclusion restriction** (zero assignment effect for that stratum).
- **`PSOutcome` vs `PSContrast`** — the former gives stratum-specific *levels* $`\mathbb{E}[Y(z)\mid S]`$, the latter the *differences* (the PCEs); the complier difference is the CACE.

## Quotes

> "Principal Stratification Analysis with the PStrata package" (lab title; authors Fan Li and Bo Liu, 2023-12-01)

## Open Questions

- **Lab artifact (HTML; internal title "Lab 6").** This is an R-Markdown computing lab rendered to HTML (`lab-4-principal-stratification.html`); `source_pdf` points to the `.html` file and `deck_pages` is omitted. Its **internal title is "Lab 6"** (course-internal numbering), but it is the **fourth** lab in this batch's `labs/` folder — `deck_chapter: "lab-4"` follows the batch/file order, with the "Lab 6" title recorded here.
- **Estimand field set to `LATE`.** The lab's identified estimand is the **complier average causal effect (CACE = LATE)** — the complier-stratum principal causal effect; the never-taker / always-taker PCEs are zero by the exclusion restriction, and the general object is the **PCE** (not a schema enum value), so `estimand: LATE` is used (matching Chapter 6.2). `paradigm: Rubin` (potential outcomes, principal strata, Bayesian mixture).
- **Dataset / package citations.** The lab states the flu data (`flu-clean.txt`) was "originally studied by Mcdonald, Hui, and Tierney (1992) and subsequently reanalyzed by Hirano et al. (2000)" — both attributions are kept above (an earlier draft dropped the 1992 original-study citation and expanded "Hirano et al." to the four-author "Hirano, Imbens, Rubin and Zhou" form, which is externally correct but beyond the lab's "et al." wording). The lab prints "**Mcdonald**"; the conventional spelling **McDonald** is used in prose above. The companion file is referenced but **not downloaded** here. The **`PStrata`** package is by **Fan Li and Bo Liu** (per the lab header); the full citation form **Liu and Li (2023), arXiv:2304.02740, CRAN** is external enrichment (the lab itself just uses the package), the same software introduced in Chapter 6.2.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

