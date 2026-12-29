---
title: "STA 640 — Chapter 3.3: Stratification and matching"
type: source
tags: [slides, STA640, fan-li, duke, observational, stratification, subclassification, matching, propensity-score, nearest-neighbor, bias-corrected-matching, ATE]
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
deck_chapter: "3.3"
deck_title: "Observational Studies - Stratification and Matching"
deck_pages: 19
deck_authored: 2026-01-28
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-25 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-28, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html)

# STA 640 — Chapter 3.3: Stratification and matching

## TL;DR

This deck develops two Stage-2 estimators that adjust on covariates (or the propensity score) and that, in their basic form, need no outcome model (the wiki's reading): **stratification** and **matching**. *Stratification (subclassification):* with a single discrete covariate that makes assignment ignorable, $`\hat\tau = \sum_k (\bar Y_{k,1} - \bar Y_{k,0})\, n_k/n`$ (eq. 1; **not** generally applicable for a non-linear contrast of the potential outcomes); with many covariates, stratify on the **propensity score** into $`K`$ quantile strata (Rosenbaum and Rubin, 1984) and average $`\hat\tau^{\text{ATE}} = \sum_{k=1}^{K} (\bar Y_{k,1} - \bar Y_{k,0})\,(N_{k,1} + N_{k,0})/N`$. Cochran (1968), for a single covariate: **5 or more strata remove ~90% of the bias** for a large class of underlying models (Fan Li's experience: 5 is usually not enough, consider a higher number such as 10). The propensity-score stratification estimator is **asymptotically biased** (Lunceford and Davidian, 2004) and less efficient than weighting or matching, but less sensitive in cases with extreme outliers (coarsening = smoothing) and was the first PS method. *Matching:* imputes the missing potential outcomes from the nearest neighbours of the opposite arm (1-to-$`M`$ NN matching), $`\hat\tau^{m}_{\text{ATE}} = \sum_i (\hat Y_i(1) - \hat Y_i(0))/N`$. NN matching with a fixed $`M`$ and replacement is generally **biased, with asymptotic bias of order $`O(N^{-1/p})`$** ($`p`$ = number of continuous covariates; Abadie and Imbens, 2006), and the **bootstrap** estimate of its standard error is generally **biased** (Abadie and Imbens, 2008). **Bias-corrected matching** combines matching with a regression on the matched sample (the old idea of Rubin, 1973; Abadie and Imbens, 2011; double-robust in the form given by Lin, Ding and Han, 2023, by an argument in which $`M \to \infty`$). The deck covers the **Mahalanobis** distance metric, the many **tuning decisions** of matching (the choice of a specific method is "more of a personal preference"), the **target population**, which can be ambiguous, and dimensional reduction as the motivation for the propensity score. Take-home: **matching can be used as a pre-processing step and is "the starting point, not the end"** — to be combined with regression or weighting to mop up residual imbalance.

## Background

This is a deck on observational studies from STA 640 (Fan Li, Duke). Chapter 3.2 defined the propensity score and stated its balancing and unconfoundedness-reduction properties; this deck cashes them out into two of the Stage-2 estimators previewed there — **stratification** and **matching** — leaving weighting to Chapter 3.4 and the doubly-robust combination to 3.5. (For a chapter-numbering quirk, see §Open Questions: the deck's internal title self-labels "Chapter 3.2", but the file and course sequence place it at **3.3**.) The slides print no authoring date and no course URL, so the `deck_authored` and `url` values in the frontmatter are not verified against the deck. What this page says of other chapters and decks of the course is a cross-reference of the vault; the deck names none of them.

The conceptual frame: when the number of covariates is **small**, balance can be achieved by **exact matching** (each treated subject paired to a control with identical covariates) or **stratification**; exact matching makes the covariate distributions identical across arms but is usually **infeasible** even in low dimensions (slide 2).

## Methods

Notation follows Fan Li's convention: treatment $`Z`$, covariates $`X`$, outcome $`Y`$, propensity score $`e(X)`$, outcome model $`\mu_z(x) = \mathbb{E}[Y(z) \mid X = x]`$, ATE $`\tau`$.

**Stratification, single discrete covariate (slide 3).** Suppose a single covariate $`X`$ with $`k`$ levels (e.g. age in tens) makes assignment ignorable. Then $`\mathbb{E}[Y(1)] = \sum_k \mathbb{E}(Y \mid X_i = k, Z = 1)\,\Pr(X = k)`$. With $`n_k`$ the number in cell $`X_i = k`$ and $`\bar Y_{k,z}`$ the sample mean of $`Y`$ among units with $`X_i = k, Z_i = z`$, estimate $`\mathbb{E}[Y(1)]`$ by $`\sum_k \bar Y_{k,1}\, n_k/n`$, giving
```math
\hat\tau = \sum_k (\bar Y_{k,1} - \bar Y_{k,0})\,\frac{n_k}{n}. \tag{1}
```
Equation (1) is **not** generally applicable for a non-linear contrast of the potential outcomes.

**Stratification, continuous covariate / propensity score (slides 4–6).** For continuous $`X`$, split it into $`k`$ classes and use the same $`\hat\tau^k = \sum_k (\bar Y_{k,1} - \bar Y_{k,0})\, n_k/n`$; this is generally **biased** for $`\tau`$ (Lunceford and Davidian, 2004). Defining $`R_k = 1 - \dfrac{\mathbb{E}(\hat\tau^k) - \tau}{\mathbb{E}(\hat\tau^1) - \tau}`$, **Cochran (1968)** showed $`R_k \approx 90\%`$ for $`k \geq 5`$ across a large class of models — in the slide's words, "generally stratification of over 5 blocks can remove 90% of the bias". With many covariates there are too many strata, so stratify on the **propensity score** as the single summary score (Rosenbaum and Rubin, 1984): divide units into $`K`$ strata by quantiles of the estimated PS and average the within-stratum ATEs by stratum size,
```math
\hat\tau^{\text{ATE}} = \sum_{k=1}^{K} (\bar Y_{k,1} - \bar Y_{k,0})\,\frac{N_{k,1} + N_{k,0}}{N},
```
with $`N_{k,1}, N_{k,0}`$ the treated/control counts in stratum $`k`$ (Fan Li: 5 blocks is usually not enough, consider a higher number such as 10). Variance via bootstrap or the estimator (slide 6, transcribed verbatim — see §Open Questions on a likely missing $`\mathrm{Var}(\cdot)`$ operator) $`\mathrm{Var}(\hat\tau) = \sum_{k=1}^{K} \{(\bar Y_{k,1}) + (\bar Y_{k,0})\}\big(\tfrac{N_{k,1} + N_{k,0}}{N}\big)^2`$. Stratification is a **coarsened** version of matching/weighting — good with extreme outliers (smoothing, less sensitive) — but the estimator is **asymptotically biased** (Lunceford and Davidian, 2004) and less efficient than weighting or matching; it was the **first PS method** (Rosenbaum and Rubin, 1984) but is now less popular. It can be **combined with regression** (estimate within-stratum effects by regression, then average).

**Matching as imputation (slides 7–8).** Like regression estimators, matching estimators **impute the missing potential outcomes** — but using the outcomes of the nearest neighbours (by a distance measure) of the opposite arm; matching is akin to nonparametric kernel regression. It is often (not exclusively) applied when the target estimand is the **ATT** and there is a large reservoir of controls (matching without replacement); more generally both arms are (potentially) matched, with replacement. For **1-to-$`M`$ NN matching**, let $`\mathcal{M}_i`$ be the indices of the $`M`$ closest matches of unit $`i`$ under norm $`\|\cdot\|`$, and impute
```math
\hat Y_i(0) = \begin{cases}\sum_{j \in \mathcal{M}_i} Y_j / M, & Z_i = 1 \\ Y_i, & Z_i = 0\end{cases}, \qquad \hat Y_i(1) = \begin{cases}Y_i, & Z_i = 1 \\ \sum_{j \in \mathcal{M}_i} Y_j / M, & Z_i = 0\end{cases},
```
giving the matching estimator $`\hat\tau^{m}_{\text{ATE}} = \sum_i (\hat Y_i(1) - \hat Y_i(0))\, / N`$. **Pros:** ensures covariate balance, generally robust. **Cons:** with fixed $`M`$ and matching with replacement the NN matching estimator is generally **biased**, with asymptotic bias of order $`O(N^{-1/p})`$ where $`p`$ is the number of **continuous** covariates (Abadie and Imbens, 2006).

**Variance of NN matching (slide 9).** With fixed $`M`$ and replacement, the **bootstrap** estimate of the matching estimator's standard error is generally **biased** (Abadie and Imbens, 2008) — intuitively, the bootstrap fails to reproduce the distribution of how many times each unit is used as a match. For Abadie and Imbens (2006) the slide has "Normal approximation to asymptotic variance of NN matching estimators". Matching estimators are generally not efficient; combining matching with regression adjustment is usually more efficient.

**Bias-corrected matching (slides 10–11).** Combining matching with regression is meant to (i) correct for bias from residual imbalance and (ii) increase efficiency; bias correction via regression on the matched sample is an old idea in Rubin (1973). With $`\mu_z(x) = \mathbb{E}[Y(z) \mid X = x]`$ and $`\hat\mu_z(X_i)`$ a regression estimator (e.g. OLS), **Abadie and Imbens (2011, JBES)** estimate the bias of $`\hat\tau^m`$ by $`\hat B = \sum_i^N \hat B_i / N`$ with $`\hat B_i = (2Z_i - 1)\frac{1}{M}\sum_{j \in \mathcal{M}_i}[\hat\mu_{1 - Z_i}(X_i) - \hat\mu_{1 - Z_i}(X_j)]`$ (for a treated unit, slide 10 prints $`\hat B_i = \sum_{j \in \mathcal{M}_i}[\hat\mu_0(X_i) - \hat\mu_0(X_j)]`$; the factor $`1/M`$ of the general formula is missing there), giving the bias-corrected estimator $`\hat\tau^{mbc} = \hat\tau^m - \hat B`$. **Lin, Ding and Han (2023, Econometrica)** give $`\hat\tau^{mbc} = \sum_i^N \hat\psi_i / N`$ with
```math
\hat\psi_i = \hat\mu_1(X_i) - \hat\mu_0(X_i) + (2Z_i - 1)\Big(1 + \frac{K_i}{M}\Big)[Y_i - \hat\mu_{Z_i}(X_i)],
```
where $`K_i`$ is the number of times unit $`i`$ is used as a match, and as sample variance estimator of $`\hat\tau^{mbc}`$ they give $`\hat V^{mbc} = \frac{1}{N^2}\sum_i^N (\hat\psi_i - \hat\tau^{mbc})^2`$. This $`\hat\tau^{mbc}`$ is **double-robust**: $`\hat\tau^{mbc} = \hat\tau^{\text{reg}} + \sum_i^N\big[(1 + \tfrac{K_i}{M}) Z_i \hat R_i - (1 + \tfrac{K_i}{M})(1 - Z_i)\hat R_i\big]`$ (as printed on slide 11; the factor $`1/N`$ of $`\hat\tau^{mbc} = \sum_i^N \hat\psi_i / N`$ is missing before the sum), because as $`M \to \infty`$, $`1 + K_i/M \to 1/e(X_i)`$ if $`Z_i = 1`$ and $`1/(1 - e(X_i))`$ if $`Z_i = 0`$ — i.e. the matching multipliers converge to the IPW weights.

**Distance metric: Mahalanobis (slide 16).** For two $`p`$-vectors $`x, y`$ from the same distribution with covariance matrix $`S`$, the Mahalanobis distance (Mahalanobis, 1936) is $`d(x, y) = \sqrt{(x - y)' S^{-1}(x - y)}`$. With $`S = I`$ it reduces to Euclidean distance; with $`S`$ diagonal, to a normalized Euclidean distance $`d(x, y) = \sqrt{\sum_{i=1}^p (x_i - y_i)^2 / s_i^2}`$ ($`s_i`$ = standard deviation of $`x_i`$). Widely applicable but computationally intensive in high dimensions.

**Tuning and target population (slides 12–15).** Beyond NN matching there are many methods and **tuning decisions**: distance metric (Mahalanobis, propensity score, "variance distributional discrepancies"); fixed vs. varying number of matches (a varying-$`M`$, sample-size-adaptive option is **kernel-based matching**, Heckman et al., 1998, slide 13); with vs. without replacement; **caliper** (e.g. 0.1) vs. nearest-neighbour; how to handle ties; for fixed $`M`$, the bias–variance trade-off in the choice of $`M`$ (smaller $`M`$ → less bias, more variance). Matching **with replacement** is computationally easier, can match both arms, but with high variances, and is not order-dependent, but some units, especially those with an extreme PS, can be matched many times and so "heavily influence overall estimates, similar to extreme weights in weighting" (slide 14). Software in R: `Matching` (Sekhon), `MatchIt` (Ho et al.). Different matching methods may lead to **very different matched samples**, which may correspond to very different subpopulations. "Always ask ahead what is your target population?"; it is "irrelevant" to compare methods that correspond to different **target populations** when effects are heterogeneous.

**Matching as a pre-processing step (slides 17–18).** Direct matching/stratification is nearly impossible with a large number of covariates (20 binary covariates → $`2^{20} \approx`$ a million patterns), motivating the propensity score for dimensional reduction. More generally, matching can be used as a **pre-processing step**: obtain a matched sample with a generic method ("nothing optimal") to ensure good balance, then apply regression (e.g. bias-corrected, or the regression coefficient as the estimate) or weighting on the matched sample to correct residual imbalance and improve efficiency. In high-dimensional cases, combining matching (or stratification or weighting) with regression is "the way to go" (**augmented or double learning**). Empirical results (e.g. on the famous **LaLonde** data) show that once a reasonably balanced matched sample is obtained, the point estimates from different additional methods are usually similar. "Matching is the starting point, not the end".

## Identification

This is a Stage-2 **estimation** deck: the identifying assumptions are inherited from Chapter 3.1 — **strong ignorability** (unconfoundedness + overlap) — and from 3.2's result that adjustment can proceed on the scalar propensity score. The operative local form here is that the **stratifying covariate "makes assignment ignorable"** (slide 3); the argument, in the wiki's words: within a stratum homogeneous in $`X`$ (or, by that result of 3.2, in $`e(X)`$), treatment is as-if randomized, so a simple difference in stratum means identifies the within-stratum effect, and the stratum-size-weighted average identifies the ATE. For matching, the outcomes of the nearest neighbours of the opposite arm, in terms of a distance measure, impute the missing potential outcomes (slide 7). No new identification result is introduced; the deck's contribution is estimators that operationalize the 3.1–3.2 assumptions.

## Results

A teaching deck with no original empirical results. The only data reference is the famous **LaLonde** data (slide 18), cited to make a methodological point — once a matched sample with reasonable balance is achieved, the point estimates from different downstream methods are usually similar — rather than to report a substantive finding.

## Figures

This deck contains **no data figures or schematics** — every slide is text or a displayed formula (the estimators of §Methods). Per the per-deck figure policy (Convention 11; default skip for slide decks), nothing is curated, and there is no figure content to describe in prose.

## Limitations

- **PS stratification is asymptotically biased and less efficient.** The PS-stratification estimator is asymptotically biased (Lunceford and Davidian, 2004) and less efficient than weighting or matching; its merit is that it is less sensitive in cases with extreme outliers, via coarsening (slide 6).
- **NN matching and its bootstrap SE are generally biased.** With fixed $`M`$ and replacement, NN matching is generally biased, with asymptotic bias of order $`O(N^{-1/p})`$ ($`p`$ = number of continuous covariates; Abadie and Imbens, 2006), and the bootstrap estimate of its standard error is generally biased (Abadie and Imbens, 2008).
- **Many tuning choices.** Matching involves many tuning decisions (slides 12–14), and the choice of a specific method is "more of a personal preference" (slide 12); different methods may lead to very different matched samples (slide 15).
- **Ambiguous target population.** Different matching methods (or the same method on different samples) can lead to **different target populations**, so ask ahead what the target population is (slide 15).
- **Matching is the starting point.** Matching can be used as a pre-processing step and is "not the end" (slide 18): regression or weighting on the matched sample then corrects for residual imbalance, and in high-dimensional cases combining matching with regression is "the way to go".

## Connections

Companion vault pages already present:

- [src-li-2024-sta640-ch03-2-observational-propensity-score](src-li-2024-sta640-ch03-2-observational-propensity-score.md) (uses) — the preceding deck: PS stratification uses the estimated propensity score $`\hat e(X)`$ and matching can use it as its distance metric; PS-stratification rests on its Property-2 unconfoundedness reduction.
- [src-li-2024-sta640-ch03-1-observational-outcome-regression](src-li-2024-sta640-ch03-1-observational-outcome-regression.md) — the strong-ignorability assumptions inherited here; the bias-corrected estimators graft this deck's matching onto that deck's outcome model $`\mu_z(X)`$.
- [ip-weighting](../methods/ip-weighting.md) — the weighting counterpart contrasted throughout (stratification is "a coarsened version of matching and weighting"; the Lin–Ding–Han multipliers converge to the IPW weights as $`M \to \infty`$).
- [src-li-2024-sta640-ch02-2-rct-covariate-adjustment](src-li-2024-sta640-ch02-2-rct-covariate-adjustment.md) — Austin (2011) appears in this deck's reference list (slide 19) but is **not** cited in its body; ch02.2 cites an "Austin, 2011" in-text for the 0.1 threshold of the standardized difference (its slide 4), but has no entry for it in its reference list, so that the two are the same paper is presumed.
- [src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores](src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores.md) — the *What If* counterpart covering propensity-score stratification and matching.
- [src-li-2024-sta640-ch01-introduction](src-li-2024-sta640-ch01-introduction.md) — the potential-outcome and imputation framing the matching estimators rely on.

Forward-references in prose:

- Chapter 3.4 develops propensity-score **weighting** (the IPW limit the matching multipliers converge to); Chapter 3.5 develops the **doubly-robust** estimators; this deck says that the bias-corrected matching estimator is double-robust as well (slide 11, by an argument in which $`M \to \infty`$; for augmented or double learning see slide 18).

## Common confusions

Per CLAUDE.md § Disambiguation Dictionary (Tier 1 Q4):

- **PSM vs IPW** — propensity-score *matching/subclassification* (this deck) and *inverse-probability weighting* (Chapter 3.4) both adjust via the propensity score, but matching/stratification do so by **grouping** units (imputation from neighbours; coarsened strata) whereas weighting **reweights** the whole sample; the deck explicitly frames stratification as "a coarsened version of matching and weighting" and shows the bias-corrected matching multipliers $`\to`$ the IPW weights as $`M \to \infty`$ — related, not identical, estimators.

Deck-internal distinctions worth flagging:

- **Stratification vs matching vs exact matching** — exact matching makes covariate distributions identical but is usually infeasible (slide 2); stratification coarsens covariates/PS into blocks (less sensitive to extreme outliers; the propensity-score form is asymptotically biased); matching imputes from nearest neighbours (with a fixed $`M`$ and replacement generally biased, as is the bootstrap estimate of its standard error).
- **Matching for ATT vs ATE** — matching is *often* applied when the estimand is the **ATT** with a large control reservoir (slide 7), but the deck's worked matching estimator $`\hat\tau^m_{\text{ATE}}`$ imputes the missing potential outcome for **all** units and targets the **ATE**; "matching" does not by itself fix the estimand.
- **Matching-imputation vs regression-imputation** — both impute the missing potential outcomes, but matching uses opposite-arm **neighbours' outcomes** (nonparametric, kernel-like) while regression uses a **fitted model** $`\hat\mu_z(X)`$; bias-corrected matching combines the two (slide 10).

## Quotes

> "Matching is the starting point, not the end" (slide 18, on matching as a pre-processing step)

> "Therefore, generally stratification of over 5 blocks can remove 90% of the bias" (slide 4, the deck's conclusion from Cochran, 1968)

> "My experience and recommendation: most matching methods lead to similar results; in applications, just pick an easy-to-implement method (say default in popular packages) and proceed" (slide 14)

## Open Questions

- **Deck internally mislabeled "Chapter 3.2".** The slide title and PDF metadata both read "Chapter 3.2: Observational Studies - Stratification and Matching", but the filename (`Chap03.3_...`) and the course sequence (3.2 was Propensity Score) place this deck at **3.3**. Per the batch handoff (§6 quirk note), the **filename is trusted** — `deck_chapter: "3.3"` — and the internal "3.2" is recorded here as a deck authoring slip, not a content error.
- **Slide-6 variance formula appears to be missing a $`\mathrm{Var}(\cdot)`$ operator.** Slide 6 literally prints $`\mathrm{Var}(\hat\tau) = \sum_{k=1}^{K}\{(\bar Y_{k,1}) + (\bar Y_{k,0})\}\big(\tfrac{N_{k,1}+N_{k,0}}{N}\big)^2`$ — i.e. the stratum **means** $`\bar Y_{k,1}, \bar Y_{k,0}`$ inside the braces (verified at -r 300). A variance estimator cannot sum the means times a squared weight; the statistically correct form is $`\sum_k \{\mathrm{Var}(\bar Y_{k,1}) + \mathrm{Var}(\bar Y_{k,0})\}\big(\tfrac{N_{k,1}+N_{k,0}}{N}\big)^2`$ (the **variances** of the within-stratum means). This page transcribes the slide's literal form and flags the apparent missing $`\mathrm{Var}(\cdot)`$ operator rather than silently correcting it.
- **Cochran ratio symbol — $`R_k`$ (definition) vs $`R^k`$ (result) on slide 4.** The slide *defines* the bias-removal ratio with a subscript, $`R_k = 1 - \frac{\mathbb{E}(\hat\tau^k) - \tau}{\mathbb{E}(\hat\tau^1) - \tau}`$, but *states the result* with a superscript, "$`R^k \approx 90\%`$ for $`k \geq 5`$." This page normalizes both to the subscript $`R_k`$ for readability; the substance (≈90% bias removal at $`k \geq 5`$) is unaffected. Recorded for fidelity, paralleling the deck's other notational slips.
- **In-text citations absent from the reference list (slide 19).** **Lunceford and Davidian (2004)** (stratification bias, slides 4, 6), **Rosenbaum and Rubin (1984)** (PS stratification, slides 5, 6), and the R packages **`Matching`** (Sekhon) and **`MatchIt`** (Ho et al.) (slide 14) are cited in the body but do not appear in the slide-19 reference list (which holds Abadie & Imbens 2006/2008/2011, Austin 2011, Cochran 1968, Heckman–Ichimura–Todd 1998, Lin–Ding–Han 2023, Mahalanobis 1936, Rubin 1973, Rubin 1976, Stuart 2010). Recorded for completeness; in-text attributions transcribed as given.
- **Abadie–Imbens (2011) treated-unit bias term.** The general bias term carries a $`\tfrac{1}{M}`$ factor; the slide-10 treated-unit specialization $`\hat B_i = \sum_{j \in \mathcal{M}_i}[\hat\mu_0(X_i) - \hat\mu_0(X_j)]`$ is displayed without an explicit $`\tfrac{1}{M}`$. Both are transcribed as the slide gives them; the general formula is the authoritative one.
- **Minor deck typo (rendered correctly).** Slide 11 prints "becasue" (→ *because*); trivial, noted per the established convention.
- **Estimand field** — set to `ATE`: the deck's stratification estimators target the ATE, and its worked matching estimator is written $`\hat\tau^m_{\text{ATE}}`$; the ATT is mentioned only as the *common-practice* target of matching (slide 7), not as a co-primary worked estimand, so a scalar `estimand: ATE` is retained.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

