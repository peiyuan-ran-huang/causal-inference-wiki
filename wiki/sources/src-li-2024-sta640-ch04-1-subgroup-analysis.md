---
title: "STA 640 — Chapter 4.1: Treatment effect heterogeneity — causal subgroup analysis"
type: source
tags: [slides, STA640, fan-li, duke, heterogeneity, CATE, subgroup-analysis, effect-modification, ITE, propensity-score, IPW, personalized-medicine]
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
estimand: CATE
url: https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html
deck_chapter: "4.1"
deck_title: "Treatment Effect Heterogeneity: Causal Subgroup Analysis"
deck_pages: 26
deck_authored: 2024-02-27
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-25 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html)

# STA 640 — Chapter 4.1: Treatment effect heterogeneity — causal subgroup analysis

## TL;DR

This deck on **treatment effect heterogeneity (HTE)** is motivated by personalized medicine, limited-resource targeting, transportability, and the fact that a near-zero **ATE can mask** positive and negative individual effects. It lays out the **estimand menu**: the **CATE** $`\tau(x) = \mathbb{E}[Y(1) - Y(0) \mid X = x]`$ (the most common target, with $`\text{ATE} = \mathbb{E}[\tau(X)] = \int \tau(x) f_X(x)\,dx`$ recoverable from it); the **subgroup-specific** effect $`\mathbb{E}[Y(1) - Y(0) \mid X \in C_g]`$ over pre-specified non-overlapping regions; the **partial-covariate** effect $`\mathbb{E}[Y(1) - Y(0) \mid V = v]`$ (heterogeneity in a few predictors $`V`$ while still adjusting for all confounders $`X`$); and the **individual treatment effect (ITE)** $`Y_i(1) - Y_i(0)`$, which is *not* the CATE (generally much harder, wider prediction intervals, stronger assumptions). **Identification is effectively the same** as for marginal effects: under SUTVA + unconfoundedness + overlap, $`\tau(x) = \mathbb{E}[Y \mid Z=1, X=x] - \mathbb{E}[Y \mid Z=0, X=x]`$. This deck covers the **simplest** form of HTE — **subgroup analysis (SGA)** with *pre-specified* subgroups (data-driven subgroup discovery raises post-selection-inference issues, mitigable by data splitting). The estimators are the familiar weighting and outcome-modeling machinery **restricted to the subgroup** (similar issues occur for DR estimators, slide 20): the subgroup IPW estimator $`\frac{1}{N_g}\{\sum_{i: X_i \in C_g} \frac{Y_i Z_i}{e(X_i)} - \sum_{i: X_i \in C_g} \frac{Y_i(1-Z_i)}{1-e(X_i)}\}`$ (and likewise overlap/ATT weights and outcome models). An important question is the **bias–variance trade-off** in how the propensity score is fit — full-sample (aims at balance in the entire target population, should work well if the PS is correctly specified) vs. within-subgroup (better subgroup balance, less efficient) — and a main-effects-only logistic PS is "not usually adequate" for SGA. Modern remedies: the **subgroup-balancing propensity score** (Dong et al., 2020), the **post-LASSO** PS algorithm (Yang et al., 2021, selecting covariate–subgroup interactions), and the **Connect-S plot** for visualizing $`K \times P`$ subgroup-balance statistics at once.

## Background

This is Chapter 4.1 of STA 640 (Fan Li, Duke). The slide deck credits **Joey Antonelli (University of Florida)** with writing a large part of the lecture (slide 2). The motivation for studying HTE (slides 2–5): whether a treatment or policy affects *some* individuals more than others is of huge scientific and clinical interest — **personalized medicine** (what treatment a given individual should get), cancer treatments that work only on a subset, **limited-resource targeting** (treat those most likely to benefit), and **transportability** (two populations might have different characteristics and therefore different ATEs). An additional issue: a **marginal/average effect can mask** a policy that helps some and harms others (the ATE will likely be very close to 0 while the treatment is in truth very important), so heterogeneous effects provide more scientific information than marginal ones alone (and the marginal effect is recoverable from them). The slides print no authoring date and no course URL, so the `deck_authored` and `url` values in the frontmatter are not verified against the deck. What this page says of other chapters and decks of the course is a cross-reference of the vault; the deck names none of them.

## Methods

Notation: treatment $`Z`$, covariates $`X`$, potential outcomes $`Y(1), Y(0)`$, propensity score $`e(X)`$, CATE $`\tau(x)`$.

**Estimand menu (slides 6–10).**
- **CATE** — the most common target: $`\tau(x) = \mathbb{E}[Y(1) - Y(0) \mid X = x]`$, with $`\text{ATE} = \mathbb{E}[Y(1) - Y(0)] = \int_x \tau(x) f_X(x)\,dx`$ (knowing the CATE immediately gives the ATE).
- **Subgroup-specific effect** — over a pre-specified region $`C`$ of covariate space (e.g. an age/gender/history stratum), $`\mathbb{E}[Y(1) - Y(0) \mid X \in C]`$; commonly non-overlapping regions $`C_1, \dots, C_G`$ with $`\mathbb{E}[Y(1) - Y(0) \mid X \in C_g]`$, again marginalizing back to the ATE.
- **Partial-covariate effect** — heterogeneity by a subset of predictors $`V \subset X`$: $`\mathbb{E}[Y(1) - Y(0) \mid V = v]`$; useful in high dimensions where one cares about heterogeneity in a *few* covariates while still adjusting for all $`X`$ for confounding (still need $`X`$ for confounding, but not for the heterogeneity).
- **Individual treatment effect (ITE)** — $`\tau_i = Y_i(1) - Y_i(0)`$ (the personalized-medicine question); generally **much harder** to estimate (more uncertainty, prediction intervals wider than for a mean, stronger assumptions).

**CATE vs ITE (slides 9–10).** The literature often conflates the two, but $`Y_i(1) - Y_i(0) \neq \mathbb{E}[Y(1) - Y(0) \mid X = X_i]`$: the CATE is a conditional mean, the ITE an individual realization. The CATE at $`x`$ is a good *point estimate* for the ITE of an individual with $`X = x`$, and under an outcome-modeling approach all of these estimands are estimated in the same fashion — but the ITE generally carries more uncertainty.

**Identification (slides 11–13).** HTE **identification is effectively the same** as for marginal effects. Under SUTVA and unconfoundedness,
```math
\tau(x) = \mathbb{E}[Y(1) - Y(0) \mid X = x] = \mathbb{E}[Y(1) \mid X = x] - \mathbb{E}[Y(0) \mid X = x] = \mathbb{E}[Y \mid Z=1, X=x] - \mathbb{E}[Y \mid Z=0, X=x],
```
unconfoundedness letting the $`Z=0`$ data estimate $`\mathbb{E}[Y(0) \mid X = x]`$ in the whole population (and symmetrically for $`Y(1)`$). **Overlap remains fundamental**: where some covariate regions are always treated, estimating $`\mathbb{E}[Y \mid Z=0, X=x]`$ there requires **extrapolation**, heavily reliant on model specification with unclear uncertainty; the deck announces a bit more on overlap in subgroup analysis (slide 12). The deck mostly covers estimation issues ("There are a lot!"); plausibility, sensitivity analysis, and overlap/balance checks all carry over.

**Subgroup analysis (SGA) — the simplest HTE (slides 14–15).** With pre-specified non-overlapping subsets $`C_1, \dots, C_G`$, the goal is $`\mathbb{E}[Y(1) - Y(0) \mid X \in C_g]`$. **Pre-specification matters**: it is important that subgroups are chosen beforehand, often one-variable-at-a-time (which might look old-fashioned but is still informative and widely used in practice, e.g. medical research). **Data-driven** subgroup discovery generally complicates analyses (post-selection-inference issues; valid inference becomes challenging), which **data splitting** can alleviate; this deck focuses on **known-beforehand** subgroups.

**SGA by weighting (slides 16–19).** All balancing weights apply directly; for IPW, the subgroup target $`\mathbb{E}[Y(1) - Y(0) \mid X \in C_g] = \mathbb{E}[\frac{ZY}{e(X)} - \frac{(1-Z)Y}{1-e(X)} \mid X \in C_g]`$ is estimated by
```math
\frac{1}{N_g}\left\{\sum_{i: X_i \in C_g} \frac{Y_i Z_i}{e(X_i)} - \sum_{i: X_i \in C_g} \frac{Y_i(1 - Z_i)}{1 - e(X_i)}\right\}, \qquad N_g = \sum_{i=1}^n \mathbb{I}(X_i \in C_g),
```
i.e. the ordinary IPW estimator averaged over just the subgroup (likewise for overlap or ATT weights, separately within each subgroup). **Bias–variance trade-off (slide 19):** how is the PS estimated — on the **full sample** (aims at balance in the *whole* target population; should work well if the PS is correctly specified) or on **just the subgroup** (improves *within-subgroup* balance but is less efficient)? A simple main-effects-only logistic PS is "not usually adequate" for SGA.

**SGA by outcome modeling / DR (slides 20–21).** The outcome-modeling estimator $`\frac{1}{N}\sum_i \{\hat\mu_1(X_i) - \hat\mu_0(X_i)\}`$ becomes $`\frac{1}{N_g}\sum_{i: X_i \in C_g}\{\hat\mu_1(X_i) - \hat\mu_0(X_i)\}`$. The same full-sample-vs-subgroup decision recurs: fitting the outcome model only on $`X \in C_g`$ is more flexible but less efficient; an alternative fits the full sample with **covariate × subgroup-indicator interactions** (akin to separate regressions), optionally with **penalization** on the interactions to shrink toward the pooled fit and balance bias/variance. A dedicated solution is the **subgroup-balancing propensity score** (Dong et al., 2020), which compromises between global and subgroup balance (but is, in general, cumbersome to implement).

**Post-LASSO PS algorithm (slide 22; Yang et al., 2021, *Statistics in Medicine*).** S1: fit a logistic PS with all pre-specified covariates, subgroup variables, and pairwise covariate–subgroup interactions, and LASSO-select the **interactions** (without penalizing main effects); S2: refit the logistic PS with all main effects + selected interactions; S3: form the chosen weights (e.g. IPW or OW) and check subgroup balance before/after; S4: estimate each subgroup effect by the **Hájek** estimator within subgroup.

**Visualizing subgroup balance — Connect-S plot (slides 23–24; Yang et al., 2021).** With $`K`$ subgroups and $`P`$ covariates there are $`K \times P`$ standardized differences ($`K`$ separate love plots are possible, but still cumbersome). The **Connect-S plot** shows all $`K \times P`$ balance statistics at once — rows = subgroup variables, columns = covariates, dot shade = imbalance severity (darker = worse).

## Identification

As above (§Methods, slides 11–13): HTE identification reuses the marginal-effect assumptions — **SUTVA + unconfoundedness + overlap** — with the CATE identified by the conditional outcome-mean contrast $`\mathbb{E}[Y \mid Z=1, X=x] - \mathbb{E}[Y \mid Z=0, X=x]`$. The deck says that *identification* is effectively the same and that *estimation* differs (subgroup-restricted weighting/modeling, the bias–variance trade-off in PS estimation, and balance diagnostics), plus the standing caution that **overlap** failures force extrapolation that relies heavily on model specification.

## Results

A teaching deck; the empirical content is one applied case study.

- **Case study — COMPARE UF (slides 24–26; Yang et al., 2021).** Goal: determine whether certain patient subgroups should receive **myomectomy vs. hysterectomy** (a two-treatment comparison for uterine fibroids). **35 pre-specified subgroups** (categories of 16 variables including race, age, baseline symptom severity); **20 covariates/confounders** (demographics, disease history, quality of life, symptoms); total **N = 1430** (567 myomectomy, 863 hysterectomy); **outcome = quality-of-life score after 1 year**. The Connect-S plot shows imbalance in many subgroup–confounder combinations. The analytic payoff is a **forest plot** of estimated subgroup effects (slide 26): UFS-QoL Total mean differences (95% CI), myomectomy − hysterectomy, per subgroup, under the **Logistic-Main IPW** vs. the **Post-LASSO OW** estimator. Most subgroup mean differences are negative (hysterectomy better on quality of life — e.g. severity ≥70 around −3 to −6.8 points, uterine volume ≤750 around −5.5 to −9.5), but under both estimators the interval includes zero in some subgroups (age 30-34, severity <30, uterine volume >750), and under the Logistic-Main IPW also in age ≥45 and severity ≥70; the post-LASSO/overlap-weight estimates generally shift relative to the main-effects IPW.

## Figures

> The pictures from the slides and labs of this lecture course are not shown in this public edition, because they are teaching material of the course and carry no open licence that we found. The captions are kept, and the originals can be seen through the [course page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html).

The figure slides are noted:

- **Connect-S plot (slide 24).** The $`K \times P`$ subgroup-balance visualization for the COMPARE UF study (rows = subgroup variables, columns = confounders, dot shade = imbalance), in three panels: Logistic-Main IPW, GBM IPW and Post-LASSO OW; its construction is described in prose under §Methods.
- **Subgroup-effect forest plot (slide 26).** The case-study *results*: UFS-QoL Total at 1 year, mean difference (95% CI) myomectomy − hysterectomy across the Age / Severity / EQ5D-VAS / Duration / Uterine-Volume strata, comparing two estimators — **Logistic-Main IPW** (black squares) vs **Post-LASSO OW** (grey circles); summarized under §Results.

### Slide 24
*STA 640, Chapter 4.1, slide 24. Slide title: "Connect S plot: example of COMPARE UF". Source named on the slide: Yang et al. 2021.* (figure not shown)

### Slide 26
*STA 640, Chapter 4.1, slide 26. Slide title: "Case study of subgroup analysis - COMPARE UF". Source named on the slide: Yang et al. 2021.* (figure not shown)

## Limitations

- **Overlap is still a fundamental assumption under heterogeneity.** Regions that are always treated force model-dependent extrapolation with poorly understood uncertainty (slide 12).
- **A bias–variance trade-off.** Full-sample vs. within-subgroup fitting trades global balance (PS) and efficiency against subgroup-specific balance (PS) or flexibility (outcome model), and a simple main-effects logistic PS is not usually adequate (slides 19, 21).
- **Data-driven subgroups complicate inference.** Letting the data choose subgroups introduces post-selection-inference problems that make valid inference challenging; data splitting can alleviate them, and the deck focuses on *pre-specified* subgroups (slide 15).
- **ITEs are hard.** Individual effects generally carry more uncertainty than conditional means (wider prediction intervals, stronger assumptions); the CATE is a good point estimate for the ITE (slides 9–10).
- **Implementation cost.** The subgroup-balancing PS is, in general, "cumbersome to implement" (slide 21).

## Connections

Companion vault pages already present:

- [src-li-2024-sta640-ch03-4-observational-ps-weighting](src-li-2024-sta640-ch03-4-observational-ps-weighting.md) (uses) — the balancing/overlap/IPW weights this deck restricts to subgroups; the subgroup IPW estimator is the ATE estimator averaged over $`C_g`$.
- [src-li-2024-sta640-ch03-5-observational-doubly-robust](src-li-2024-sta640-ch03-5-observational-doubly-robust.md) (uses) — the outcome-modeling estimator that the deck adapts to subgroup targets, and the doubly-robust estimators, for which it says that similar issues occur (slide 20).
- [src-li-2024-sta640-ch03-1-observational-outcome-regression](src-li-2024-sta640-ch03-1-observational-outcome-regression.md) — where the CATE $`\tau(x)`$ and the strong-ignorability identification appear; HTE identification is effectively the same.
- [ip-weighting](../methods/ip-weighting.md) (uses) — the IPW estimator restricted to the subgroup (with the Hájek normalization used in the post-LASSO algorithm).
- [src-li-2024-sta640-ch03-2-observational-propensity-score](src-li-2024-sta640-ch03-2-observational-propensity-score.md) — the propensity score whose subgroup-vs-full-sample estimation drives the bias–variance trade-off.
- [src-li-2024-sta640-ch04-2-machine-learning](src-li-2024-sta640-ch04-2-machine-learning.md) — the **machine-learning** sequel: data-driven CATE/ITE estimation (causal forests, BART, meta-learners, DML), the alternative to this deck's *pre-specified* subgroups (slide 15 mentions data-driven approaches for finding the subsets that benefit from treatment).

Forward-references in prose:

- Sensitivity analysis is named among the issues that apply here as well, "to be covered in a couple of weeks" (slide 13); the course deck on it is Chapter 5.

## Common confusions

Per CLAUDE.md § Disambiguation Dictionary (Tier 1 Q4):

- **Effect modification vs interaction** — subgroup analysis estimates how the average treatment effect varies across pre-specified covariate strata (**effect modification** / heterogeneity), which is a statement about the *causal contrast within levels of* $`X`$, distinct from a statistical *interaction* term in a model; the deck's CATE/subgroup framing is squarely effect modification.
- **ATE vs ATT** — the subgroup estimands here are conditional **ATEs** within $`C_g`$ (averaging $`Y(1) - Y(0)`$ over the subgroup's whole population), recoverable to the marginal ATE; they are not ATTs (no conditioning on treatment received). The same weighting procedure applies to ATT weights as well (slide 18).

Deck-internal distinctions worth flagging:

- **CATE vs ITE** — explicitly addressed (slides 9–10): the literature often conflates them, but $`Y_i(1) - Y_i(0) \neq \mathbb{E}[Y(1) - Y(0) \mid X = X_i]`$; the CATE is a conditional *mean* (estimable), the ITE an individual *realization* (generally much harder, wider prediction intervals, stronger assumptions). The CATE at $`X_i`$ is a good point estimate for the ITE of individual $`i`$.
- **Pre-specified vs data-driven subgroups** — it is important that subgroups are chosen beforehand; data-driven subgroup *discovery* makes valid inference challenging (post-selection inference issues), which data splitting can alleviate. The deck deliberately scopes to the former (slide 15).
- **Full-sample vs subgroup nuisance estimation** — fitting on the full sample targets *global* balance (PS) and efficiency; fitting within $`C_g`$ targets *subgroup* balance (PS) or flexibility (outcome model) at an efficiency cost — the recurring SGA bias–variance decision (slides 19, 21).

## Quotes

> "Looking at heterogeneous treatment effects provides more scientific information than marginal effects alone" (slide 4)

> "What if a policy has a positive impact on some individuals and a negative impact on others? ATE will likely be very close to zero ... In truth the treatment is very important" (slide 4, on masked effects)

## Open Questions

- **Authorship acknowledgement.** Slide 2 states "Large part of this lecture is written by **Joey Antonelli** of University of Florida." The page is still attributed to the course/instructor citekey (`li2024sta640causalinference`) since it is part of Fan Li's STA 640 deck set, but the substantive authorship credit is recorded here per the factual-attribution gate.
- **No reference-list slide.** Unlike the Chapter-3 decks, this deck has **no dedicated References slide** (it ends at slide 26 with the COMPARE UF case study); all citations are in-text — **Dong et al. (2020)** (subgroup-balancing PS), **Yang et al. (2021)**, *Statistics in Medicine* (post-LASSO PS algorithm, Connect-S plot, COMPARE UF case study). No body-vs-reflist consistency check is therefore possible; the in-text citations are transcribed as given.
- **Estimand field set to `CATE`.** The deck explicitly names the **CATE** $`\tau(x) = \mathbb{E}[Y(1) - Y(0) \mid X = x]`$ as "[t]he most common target estimand" (slide 6); subgroup, partial-covariate, and ITE estimands are presented as the surrounding menu, with the subgroup effect a coarsened CATE. `estimand: CATE` (an enum value) is used — the first STA 640 page not tagged `ATE`, reflecting this deck's heterogeneity focus.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

