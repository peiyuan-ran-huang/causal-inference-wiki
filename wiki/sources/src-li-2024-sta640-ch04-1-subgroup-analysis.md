---
title: "STA 640 — Chapter 4.1: Treatment effect heterogeneity — causal subgroup analysis"
type: source
tags: [slides, STA640, fan-li, duke, heterogeneity, CATE, subgroup-analysis, effect-modification, ITE, propensity-score, IPW, personalized-medicine]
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
estimand: CATE
url: https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html
deck_chapter: "4.1"
deck_title: "Treatment Effect Heterogeneity: Causal Subgroup Analysis"
deck_pages: 26
deck_authored: 2024-02-27
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-25 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-07-24, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html)

# STA 640 — Chapter 4.1: Treatment effect heterogeneity — causal subgroup analysis

## TL;DR

The first deck on **treatment effect heterogeneity (HTE)** opens the course's fourth block, motivated by personalized medicine, limited-resource targeting, transportability, and the fact that a near-zero **ATE can mask** strongly positive and negative individual effects. It lays out the **estimand menu**: the **CATE** $`\tau(x) = \mathbb{E}[Y(1) - Y(0) \mid X = x]`$ (the most common target, with $`\text{ATE} = \mathbb{E}[\tau(X)] = \int \tau(x) f_X(x)\,dx`$ recoverable from it); the **subgroup-specific** effect $`\mathbb{E}[Y(1) - Y(0) \mid X \in C_g]`$ over pre-specified non-overlapping regions; the **partial-covariate** effect $`\mathbb{E}[Y(1) - Y(0) \mid V = v]`$ (heterogeneity in a few predictors $`V`$ while still adjusting for all confounders $`X`$); and the **individual treatment effect (ITE)** $`Y_i(1) - Y_i(0)`$, which is *not* the CATE (harder, wider intervals, stronger assumptions). **Identification is effectively the same** as for marginal effects: under SUTVA + unconfoundedness + overlap, $`\tau(x) = \mathbb{E}[Y \mid Z=1, X=x] - \mathbb{E}[Y \mid Z=0, X=x]`$. This deck covers the **simplest** form of HTE — **subgroup analysis (SGA)** with *pre-specified* subgroups (data-driven subgroup discovery raises post-selection-inference issues, mitigable by data splitting). The estimators are the familiar weighting/outcome-modeling/DR machinery **restricted to the subgroup**: the subgroup IPW estimator $`\frac{1}{N_g}\{\sum_{i: X_i \in C_g} \frac{Y_i Z_i}{e(X_i)} - \sum_{i: X_i \in C_g} \frac{Y_i(1-Z_i)}{1-e(X_i)}\}`$ (and likewise overlap/ATT weights and outcome models). The central tension is a **bias–variance trade-off** in how the propensity score is fit — full-sample (global balance, efficient if correct) vs. within-subgroup (better subgroup balance, less efficient) — and a main-effects-only logistic PS is "not usually adequate" for SGA. Modern remedies: the **subgroup-balancing propensity score** (Dong et al., 2020), the **post-LASSO** PS algorithm (Yang et al., 2021, selecting covariate–subgroup interactions), and the **Connect-S plot** for visualizing $`K \times P`$ subgroup-balance statistics at once.

## Background

This is Chapter 4.1 of STA 640 (Fan Li, Duke), the first deck of the treatment-effect-heterogeneity block (following the observational-estimation block 3.1–3.6). The slide deck credits **Joey Antonelli (University of Florida)** with writing a large part of the lecture (slide 2). The motivation for studying HTE (slides 2–5): whether a treatment helps *some* individuals more than others is of huge scientific and clinical interest — **personalized medicine** (what treatment a given individual should get), cancer treatments that work only on a subset, **limited-resource targeting** (treat those most likely to benefit), and **transportability** (two populations with different covariate distributions have different ATEs). A key point: a **marginal/average effect can mask** a policy that helps some and harms others (the ATE ≈ 0 while the treatment is in truth very important), so heterogeneous effects carry strictly more scientific information than marginal ones (and the marginal effect is recoverable from them).

## Methods

Notation: treatment $`Z`$, covariates $`X`$, potential outcomes $`Y(1), Y(0)`$, propensity score $`e(X)`$, CATE $`\tau(x)`$.

**Estimand menu (slides 6–10).**
- **CATE** — the most common target: $`\tau(x) = \mathbb{E}[Y(1) - Y(0) \mid X = x]`$, with $`\text{ATE} = \mathbb{E}[Y(1) - Y(0)] = \int_x \tau(x) f_X(x)\,dx`$ (knowing the CATE immediately gives the ATE).
- **Subgroup-specific effect** — over a pre-specified region $`C`$ of covariate space (e.g. an age/sex/history stratum), $`\mathbb{E}[Y(1) - Y(0) \mid X \in C]`$; commonly non-overlapping regions $`C_1, \dots, C_G`$ with $`\mathbb{E}[Y(1) - Y(0) \mid X \in C_g]`$, again marginalizing back to the ATE.
- **Partial-covariate effect** — heterogeneity by a subset of predictors $`V \subset X`$: $`\mathbb{E}[Y(1) - Y(0) \mid V = v]`$; useful in high dimensions where one cares about heterogeneity in a *few* covariates while still adjusting for all $`X`$ for confounding (still need $`X`$ for confounding, but not for the heterogeneity).
- **Individual treatment effect (ITE)** — $`\tau_i = Y_i(1) - Y_i(0)`$ (the personalized-medicine question); generally **much harder** to estimate (more uncertainty, prediction intervals wider than for a mean, stronger assumptions).

**CATE vs ITE (slide 10).** The literature often conflates the two, but $`Y_i(1) - Y_i(0) \neq \mathbb{E}[Y(1) - Y(0) \mid X = x]`$: the CATE is a conditional mean, the ITE an individual realization. The CATE at $`x`$ is a good *point estimate* for the ITE of an individual with $`X = x`$, and under an outcome-modeling approach all of these estimands are estimated in the same fashion — but the ITE carries more uncertainty.

**Identification (slides 11–13).** HTE **identification is effectively the same** as for marginal effects. Under SUTVA and unconfoundedness,
```math
\tau(x) = \mathbb{E}[Y(1) - Y(0) \mid X = x] = \mathbb{E}[Y(1) \mid X = x] - \mathbb{E}[Y(0) \mid X = x] = \mathbb{E}[Y \mid Z=1, X=x] - \mathbb{E}[Y \mid Z=0, X=x],
```
unconfoundedness letting the $`Z=0`$ data estimate $`\mathbb{E}[Y(0) \mid X = x]`$ in the whole population (and symmetrically for $`Y(1)`$). **Overlap remains fundamental**: where some covariate regions are always treated, estimating $`\mathbb{E}[Y \mid Z=0, X=x]`$ there requires **extrapolation**, heavily reliant on model specification with unclear uncertainty — a concern the deck stresses recurs in subgroup analysis. The deck's focus is estimation issues (of which "there are a lot"); plausibility, sensitivity analysis, and overlap/balance checks all carry over.

**Subgroup analysis (SGA) — the simplest HTE (slides 14–15).** With pre-specified non-overlapping subsets $`C_1, \dots, C_G`$, the goal is $`\mathbb{E}[Y(1) - Y(0) \mid X \in C_g]`$. **Pre-specification matters**: subgroups are usually chosen beforehand, often one-variable-at-a-time (old-fashioned but informative and widely used in practice, e.g. medical research). **Data-driven** subgroup discovery complicates inference (post-selection-inference issues; valid inference is challenging), mitigable by **data splitting**; this deck focuses on **known-beforehand** subgroups.

**SGA by weighting (slides 16–19).** All balancing weights apply directly; for IPW, the subgroup target $`\mathbb{E}[Y(1) - Y(0) \mid X \in C_g] = \mathbb{E}[\frac{ZY}{e(X)} - \frac{(1-Z)Y}{1-e(X)} \mid X \in C_g]`$ is estimated by
```math
\frac{1}{N_g}\left\{\sum_{i: X_i \in C_g} \frac{Y_i Z_i}{e(X_i)} - \sum_{i: X_i \in C_g} \frac{Y_i(1 - Z_i)}{1 - e(X_i)}\right\}, \qquad N_g = \sum_{i=1}^n \mathbb{I}(X_i \in C_g),
```
i.e. the ordinary IPW estimator averaged over just the subgroup (likewise for overlap or ATT weights, separately within each subgroup). **Bias–variance trade-off (slide 19):** how is the PS estimated — on the **full sample** (aims at balance in the *whole* target population; works well if the PS is correctly specified) or on **just the subgroup** (improves *within-subgroup* balance but is less efficient)? A simple main-effects-only logistic PS is "not usually adequate" for SGA.

**SGA by outcome modeling / DR (slides 20–21).** The outcome-modeling estimator $`\frac{1}{n}\sum_i \{\hat m_1(X_i) - \hat m_0(X_i)\}`$ becomes $`\frac{1}{N_g}\sum_{i: X_i \in C_g}\{\hat m_1(X_i) - \hat m_0(X_i)\}`$. The same full-sample-vs-subgroup decision recurs: fitting the outcome model only on $`X \in C_g`$ is more flexible but less efficient; an alternative fits the full sample with **covariate × subgroup-indicator interactions** (akin to separate regressions), with **penalization** on the interactions to shrink toward the pooled fit and balance bias/variance. A dedicated solution is the **subgroup-balancing propensity score** (Dong et al., 2020), which compromises between global and subgroup balance (but is cumbersome to implement).

**Post-LASSO PS algorithm (slide 22; Yang et al., 2021, *Statistics in Medicine*).** S1: fit a logistic PS with all covariates, subgroup variables, and pairwise covariate–subgroup interactions, and LASSO-select the **interactions** (without penalizing main effects); S2: refit the logistic PS with all main effects + selected interactions; S3: form the chosen weights (IPW or OW) and check subgroup balance before/after; S4: estimate each subgroup effect by the **Hájek** estimator within subgroup.

**Visualizing subgroup balance — Connect-S plot (slides 23–24; Yang et al., 2021).** With $`K`$ subgroups and $`P`$ covariates there are $`K \times P`$ standardized differences (too many for $`K`$ separate love plots). The **Connect-S plot** shows all $`K \times P`$ balance statistics at once — rows = subgroup variables, columns = covariates, dot shade = imbalance severity (darker = worse).

## Identification

As above (§Methods, slides 11–13): HTE identification reuses the marginal-effect assumptions — **SUTVA + unconfoundedness + overlap** — with the CATE identified by the conditional outcome-mean contrast $`\mathbb{E}[Y \mid Z=1, X=x] - \mathbb{E}[Y \mid Z=0, X=x]`$. The deck's emphasis is that nothing new is needed for *identification*; the novelty is all in *estimation* (subgroup-restricted weighting/modeling, the bias–variance trade-off in PS estimation, and balance diagnostics), plus the standing caution that **overlap** failures force extrapolation that is especially consequential when slicing the population into subgroups.

## Results

A teaching deck; the empirical content is one applied case study.

- **Case study — COMPARE UF (slides 24–26; Yang et al., 2021).** Goal: determine whether certain patient subgroups should receive **myomectomy vs. hysterectomy** (a two-treatment comparison for uterine fibroids). **35 pre-specified subgroups** (categories of 16 variables including race, age, baseline symptom severity); **20 covariates/confounders** (demographics, disease history, quality of life, symptoms); total **N = 1430** (567 myomectomy, 863 hysterectomy); **outcome = quality-of-life score after 1 year**. The Connect-S plot reveals imbalance in many subgroup–confounder combinations, motivating the subgroup-balancing weighting approach. The analytic payoff is a **forest plot** of estimated subgroup effects (slide 26): UFS-QoL Total mean differences (95% CI), myomectomy − hysterectomy, per subgroup, under the naive **Logistic-Main IPW** vs. the **Post-LASSO OW** estimator. Most subgroup mean differences are small and negative (hysterectomy slightly better on quality of life — e.g. severity ≥70 around −3 to −6.8 points, uterine volume ≤750 around −5.5 to −9.5), with wide CIs in the smallest strata; the post-LASSO/overlap-weight estimates generally shift relative to the main-effects IPW, illustrating how the balanced approach changes the subgroup conclusions.

## Figures

Per the per-deck figure policy (Convention 11; default skip for slide decks), no bitmaps are curated; the figure slides are noted:

- **Connect-S plot (slide 24).** The $`K \times P`$ subgroup-balance visualization for the COMPARE UF study (rows = subgroup variables, columns = confounders, dot shade = imbalance); its construction is described in prose under §Methods.
- **Subgroup-effect forest plot (slide 26).** The case-study *results*: UFS-QoL Total at 1 year, mean difference (95% CI) myomectomy − hysterectomy across the Age / Severity / EQ5D-VAS / Duration / Uterine-Volume strata, comparing two estimators — **Logistic-Main IPW** (black squares) vs **Post-LASSO OW** (grey circles); summarized under §Results.

## Limitations

- **Overlap is even more binding under heterogeneity.** Slicing into subgroups thins the data and worsens overlap; regions that are always (or never) treated force model-dependent extrapolation with poorly understood uncertainty (slide 12).
- **A bias–variance trade-off with no free answer.** Full-sample vs. within-subgroup PS/outcome-model fitting trades global balance/efficiency against subgroup-specific balance; neither dominates, and a naive main-effects logistic PS is not usually adequate (slides 19, 21).
- **Data-driven subgroups break naive inference.** Letting the data choose subgroups introduces post-selection-inference problems; valid inference needs data splitting or other corrections — so the deck restricts to *pre-specified* subgroups (slide 15).
- **ITEs are hard.** Individual effects carry much more uncertainty than conditional means (wider prediction intervals, stronger assumptions); the CATE is only a point estimate for the ITE (slides 9–10).
- **Implementation cost.** The better solutions (subgroup-balancing PS, post-LASSO, Connect-S) are "cumbersome to implement" relative to one-variable-at-a-time subgrouping (slides 21–23).

## Connections

Companion vault pages already present:

- [src-li-2024-sta640-ch03-4-observational-ps-weighting](src-li-2024-sta640-ch03-4-observational-ps-weighting.md) (uses) — the balancing/overlap/IPW weights this deck restricts to subgroups; the subgroup IPW estimator is the ATE estimator averaged over $`C_g`$.
- [src-li-2024-sta640-ch03-5-observational-doubly-robust](src-li-2024-sta640-ch03-5-observational-doubly-robust.md) (uses) — the outcome-modeling and doubly-robust estimators that the deck adapts to subgroup targets.
- [src-li-2024-sta640-ch03-1-observational-outcome-regression](src-li-2024-sta640-ch03-1-observational-outcome-regression.md) — where the CATE $`\tau(x)`$ and the strong-ignorability identification first appeared; HTE identification reuses it unchanged.
- [ip-weighting](../methods/ip-weighting.md) (uses) — the IPW estimator restricted to the subgroup (with the Hájek normalization used in the post-LASSO algorithm).
- [src-li-2024-sta640-ch03-2-observational-propensity-score](src-li-2024-sta640-ch03-2-observational-propensity-score.md) — the propensity score whose subgroup-vs-full-sample estimation drives the bias–variance trade-off.
- [src-li-2024-sta640-ch04-2-machine-learning](src-li-2024-sta640-ch04-2-machine-learning.md) — the **machine-learning** sequel: data-driven CATE/ITE estimation (causal forests, BART, meta-learners, DML), the alternative to this deck's *pre-specified* subgroups (flagged on slide 15).

Forward-references in prose (target pages not yet ingested):

- Sensitivity analysis (Chapter 5) is named as a recurring HTE concern — the unconfoundedness these subgroup estimators still assume.

## Common confusions

Related distinctions:

- **Effect modification vs interaction** — subgroup analysis estimates how the treatment effect $`\tau(x)`$ varies across pre-specified covariate strata (**effect modification** / heterogeneity), which is a statement about the *causal contrast within levels of* $`X`$, distinct from a statistical *interaction* term in a model; the deck's CATE/subgroup framing is squarely effect modification.
- **ATE vs ATT** — the subgroup estimands here are conditional **ATEs** within $`C_g`$ (averaging $`Y(1) - Y(0)`$ over the subgroup's whole population), recoverable to the marginal ATE; they are not ATTs (no conditioning on treatment received).

Deck-internal distinctions worth flagging:

- **CATE vs ITE** — explicitly addressed (slide 10): the literature conflates them, but $`Y_i(1) - Y_i(0) \neq \mathbb{E}[Y(1) - Y(0) \mid X = x]`$; the CATE is a conditional *mean* (estimable), the ITE an individual *realization* (much harder, wider intervals, stronger assumptions). The CATE at $`x`$ is the natural point estimate for the ITE.
- **Pre-specified vs data-driven subgroups** — pre-specified subgroups permit standard inference; data-driven subgroup *discovery* invalidates naive inference (post-selection) unless corrected (e.g. data splitting). The deck deliberately scopes to the former (slide 15).
- **Full-sample vs subgroup nuisance estimation** — fitting the PS / outcome model on the full sample targets *global* balance/efficiency; fitting within $`C_g`$ targets *subgroup* balance at an efficiency cost — the recurring SGA bias–variance decision (slides 19, 21).

## Quotes

> "Looking at heterogeneous treatment effects provides more scientific information than marginal effects alone." (slide 4)

> "What if a policy has a positive impact on some individuals and a negative impact on others? ATE will likely be very close to zero ... In truth the treatment is very important." (slide 4, on masked effects)

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

## Open Questions

- **Authorship acknowledgement.** Slide 2 states "Large part of this lecture is written by **Joey Antonelli** of University of Florida." The page is still attributed to the course/instructor citekey (`li2024sta640causalinference`) since it is part of Fan Li's STA 640 deck set, but the substantive authorship credit is recorded here per the factual-attribution gate.
- **No reference-list slide.** Unlike the Chapter-3 decks, this deck has **no dedicated References slide** (it ends at slide 26 with the COMPARE UF case study); all citations are in-text — **Dong et al. (2020)** (subgroup-balancing PS), **Yang et al. (2021)**, *Statistics in Medicine* (post-LASSO PS algorithm, Connect-S plot, COMPARE UF case study). No body-vs-reflist consistency check is therefore possible; the in-text citations are transcribed as given.
- **Estimand field set to `CATE`.** The deck explicitly names the **CATE** $`\tau(x) = \mathbb{E}[Y(1) - Y(0) \mid X = x]`$ as "the most common target estimand" (slide 6); subgroup, partial-covariate, and ITE estimands are presented as the surrounding menu, with the subgroup effect a coarsened CATE. `estimand: CATE` (an enum value) is used — the first STA 640 page not tagged `ATE`, reflecting this deck's heterogeneity focus.
