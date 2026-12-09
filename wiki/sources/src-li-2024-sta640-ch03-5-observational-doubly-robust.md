---
title: "STA 640 — Chapter 3.5: Doubly robust estimation"
type: source
tags: [slides, STA640, fan-li, duke, observational, doubly-robust, AIPW, propensity-score, outcome-regression, semiparametric, ATE, ATT]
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
paradigm: hybrid
estimand: ATE
url: https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html
deck_chapter: "3.5"
deck_title: "Doubly Robust Estimation"
deck_pages: 46
deck_authored: 2024-02-20
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-25 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-07-24, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html)

# STA 640 — Chapter 3.5: Doubly robust estimation

## TL;DR

The capstone of the estimation block: **combine** an outcome-regression (OR) model $`m_z(X)`$ and a propensity-score (PS) model $`e(X)`$ into one estimator that is **consistent if *either* model is correct** — the **doubly-robust (DR)**, a.k.a. **augmented IPW (AIPW)**, estimator. Starting from the population identity $`\tau = \mathbb{E}[m_1(X) + \tfrac{Z\{Y - m_1(X)\}}{e(X)}] - \mathbb{E}[m_0(X) + \tfrac{(1-Z)\{Y - m_0(X)\}}{1-e(X)}]`$ (a regression estimator augmented by inverse-probability-weighted residuals), the sample DR estimator $`\hat\tau_{\text{dr}} = \hat\mu_{1,\text{dr}} - \hat\mu_{0,\text{dr}}`$ plugs in $`\hat e`$ and $`\hat m_z`$. Its convergence decomposes as $`\mathbb{E}\{Y(1)\} + \mathbb{E}[\tfrac{Z - e(X)}{e(X)}\{Y(1) - m_1(X)\}]`$, and the second (bias) term vanishes if **either** the PS model is correct (so $`\text{true } e - e = 0`$) **or** the OR model is correct (so $`\mathbb{E}\{Y(1) - m_1 \mid X\} = 0`$) — "**two chances to get it right (and wrong).**" From semiparametric theory (the AIPW is the **optimal estimating function**; Robins, Rotnitzky and Zhao, 1994), DR also **improves the efficiency** of IPW when both models are right. But there is **"double jeopardy"**: under **poor overlap** DR inherits IPW's extreme weights *and* amplifies OR residuals, so non-trimmed DR can be **worse** than the plain OR estimator (Li et al., 2019) — and empirically the **outcome model dominates** the PS model. The deck covers DR variance (Lunceford and Davidian, 2004; M-estimator sandwich), alternative constructions (Bang and Robins, 2005 "clever covariate"; Robins et al., 2007 weighted regression), DR as a **diagnostic** (Robins and Rotnitzky, 2001), DR for the **ATT** (needs only the $`Y(0)`$ model — Mercatanti and Li, 2014; Moodie et al., 2018), the absence of an exact DR for **overlap weights** but augmented WATE estimators (Mao et al., 2019; Zhou et al., 2020), and a debit-card case study. Practical guide: **always check overlap/balance first; combine a nonparametric PS method with a flexible outcome model; the outcome model is the key.**

## Background

This is Chapter 3.5 of STA 640 (Fan Li, Duke), the final estimation deck of the observational block, named explicitly back in Chapter 3.1 as the "doubly-robust" combination of the outcome-regression and IPW estimators. It opens (slide 2) by recalling that confounding is the obstacle between association and causation, that outcome regression needs a model for $`m_z(X) = \mathbb{E}(Y(z) \mid X)`$ while PS methods need a model for $`e(X)`$, and that DR **combines both**; "for now, focus on the ATE estimand $`\tau`$."

The intellectual lineage is distinctive: the DR / AIPW estimator and its semiparametric-efficiency theory are **Robins, Rotnitzky and Zhao's (1994)** contribution, developed for **missing data** — causal inference being the special case of inferring the full data $`(Y(1), Y(0), X)`$ from the incomplete observed data $`(Y, Z, X)`$ (slide 20). The deck thus blends the Rubin potential-outcome / propensity-score framework with Robins-school semiparametric estimation (see §Open Questions on the `paradigm: hybrid` tag).

## Methods

Notation: treatment $`Z`$, covariates $`X`$, outcome $`Y`$, true propensity score $`e(X)`$ and outcome means $`m_z(X) = \mathbb{E}(Y(z) \mid X)`$, with postulated/estimated models $`\hat e(X) = e(X; \hat\beta)`$ and $`\hat m_z(X) = m_z(X; \hat\alpha)`$ (the deck's convention: $`\alpha`$ parametrizes the **outcome** model, $`\beta`$ the **PS** model — slides 3, 4, 9).

**Recap — the two single-model estimators (slides 3–4).** The **outcome-regression (OR)** ATE estimator (the deck names it $`\hat\tau_{adj}`$, slide 3) is $`\hat\tau^{\text{reg}} = N^{-1}\sum_i\{\hat m_1(X_i) - \hat m_0(X_i)\}`$, equivalently $`N^{-1}\sum_i\{Z_i(Y_i - \hat m_0(X_i)) + (1-Z_i)(\hat m_1(X_i) - Y_i)\}`$ — consistent and efficient *if* the regression model is true, sensitive when overlap is weak. The **IPW** estimator (Hájek form) is consistent if the PS model is true but can be inefficient. The DR estimator answers: *can we combine the virtues of both?*

**The DR identity (slide 5).** With the **true** $`m_z(X)`$ and $`e(X)`$,
```math
\tau = \mathbb{E}\!\left[m_1(X_i) + \frac{Z_i\{Y_i - m_1(X_i)\}}{e(X_i)}\right] - \mathbb{E}\!\left[m_0(X_i) + \frac{(1-Z_i)\{Y_i - m_0(X_i)\}}{1-e(X_i)}\right] = \mu_1 - \mu_0 = \mathbb{E}[Y(1)] - \mathbb{E}[Y(0)].
```

**The DR / AIPW estimator (slide 6).** Replacing the true functions by estimates gives $`\hat\tau_{\text{dr}} = \hat\mu_{1,\text{dr}} - \hat\mu_{0,\text{dr}}`$ with two **mathematically equivalent** forms: $`\hat\mu_{1,\text{dr}} = \tfrac1N\sum_i\{\tfrac{Z_iY_i}{\hat e(X_i)} - \tfrac{Z_i - \hat e(X_i)}{\hat e(X_i)}\hat m_1(X_i)\} = \tfrac1N\sum_i[\hat m_1(X_i) + \tfrac{Z_i\{Y_i - \hat m_1(X_i)\}}{\hat e(X_i)}]`$ (and symmetrically for $`\hat\mu_{0,\text{dr}}`$). The first form **augments an IPW estimator by outcome regression**; the second **augments an OR estimator by IPW**; the first is the one usually called the **doubly-robust** estimator.

**Why it is doubly robust (slides 8–12).** $`\hat\mu_{1,\text{dr}}`$ converges to $`\mathbb{E}\{Y(1)\} + \mathbb{E}\!\left[\tfrac{Z - e(X)}{e(X)}\{Y(1) - m_1(X)\}\right]`$; it estimates $`\mathbb{E}\{Y(1)\}`$ iff the second term is 0. Writing that term as $`\mathbb{E}\!\left[\tfrac{\text{true }e(X) - e(X)}{e(X)}\,\mathbb{E}\{Y(1) - m_1(X) \mid X\}\right]`$:
- **Scenario 1 (slide 9):** PS model wrong, OR model correct → $`\mathbb{E}\{Y(1) - m_1(X) \mid X\} = m_{1,\text{true}}(X) - m_1(X) = 0`$.
- **Scenario 2 (slide 10):** PS model correct, OR model wrong → $`\text{true }e(X) - e(X) = 0`$.

In **either** case the bias term vanishes in large samples, so $`\hat\mu_{1,\text{dr}}`$ (and symmetrically $`\hat\mu_{0,\text{dr}}`$, hence $`\hat\tau_{\text{dr}}`$) is consistent. **Double robustness:** *$`\hat\tau_{\text{dr}}`$ is consistent for the ATE if **either** the PS model **or** the outcome model is correct — not necessarily both* — "two chances to get it right (and wrong)." It is a **large-sample** property. Efficiency trade-off: if both models are correct, DR has **smaller** variance than IPW; if the OR model is correct, DR has **larger** variance than the direct regression estimator but buys protection against OR misspecification.

**Double jeopardy (slide 13).** Finite-sample DR depends critically on **overlap**: poor overlap makes DR inherit IPW's extreme weights *and* amplify the OR residuals, so non-trimmed DR is often **worse than the OR estimator**. Remedy: DR with **trimmed** weights, or overlap weighting (no augmentation).

**Efficiency / semiparametric view (slides 17–20).** Writing the IPW estimating function $`\psi_{\text{ipw}}(O; \mu_1) = \tfrac{Z}{e(X)}Y - \mu_1`$, the class of estimating functions for "regular" estimators of $`\mu_1`$ is $`\mathcal{H} = \{h \mid h(O; \mu_1) = \tfrac{ZY}{e(X)} - \mu_1 + \Lambda\}`$ with $`\Lambda = \{Z - e(X)\}L(X)`$ for arbitrary $`L`$. IPW sets $`L = 0`$; the **most efficient** sets $`L(X) = m_1(X) = \mathbb{E}[Y \mid Z=1, X]`$, yielding exactly the **AIPW / DR** estimating function $`h_{\text{dr}}(O; \mu_1) = \tfrac{ZY}{e(X)} - \tfrac{Z - e(X)}{e(X)}m_1(X) - \mu_1`$, which $`\hat\mu_{1,\text{dr}}`$ solves. Because DR uses the **optimal** estimating function it improves IPW's large-sample efficiency. **Robins, Rotnitzky and Zhao (1994, JASA)** prove DR is the *(locally) semiparametric efficient* estimator within the class of inversely-weighted estimators; they proposed it for **missing data**, of which causal inference is a special case.

**Variance (slides 21–23).** A simple estimator (Lunceford and Davidian, 2004): $`\hat\sigma^2_{\text{dr}} = \sum_i (\hat I_i - \hat\tau_{\text{dr}})^2 / N^2`$ (eq. 2), where $`\hat I_i`$ is the per-unit DR influence quantity $`\hat I_i = [\tfrac{Z_iY_i}{\hat e} - \tfrac{Z_i - \hat e}{\hat e}\hat m_1(X_i)] - [\tfrac{(1-Z_i)Y_i}{1-\hat e} + \tfrac{Z_i - \hat e}{1-\hat e}\hat m_0(X_i)]`$; it ignores the variability of estimating $`e`$ and $`m`$, so it can be biased in small samples (works well in large samples; or bootstrap). A more accurate route is the **sandwich variance via M-estimation** (slides 22–23), stacking the DR moment with the PS- and OR-model score equations and applying the standard $`\big(\sum \dot\psi\big)^{-1}\big(\sum \psi^2\big)\big(\sum \dot\psi\big)^{-1}`$ sandwich.

**Cautionary remarks (slide 24).** Empirically (and in the instructor's experience), the **outcome model plays a more prominent role** than the PS model: OR misspecification causes much larger bias than PS misspecification; even a correct PS does not rescue a misspecified OR; the extra protection from PS augmentation is "somewhat limited." **Kang and Schafer (2007, Stat Sci)** give an example where *moderate* misspecification of **both** models — a very likely scenario — produces large bias and variance.

**Alternative constructions (slides 25–28).** The DR form is not unique; same large-sample behaviour, different finite-sample performance. The moment/one-step plug-in (above); **regression on a "clever covariate"** $`\hat e^{-1}(X; \hat\beta)`$ added to a canonical-link GLM (Bang and Robins, 2005); **weighted regression** with inverse-probability weights (Robins et al., 2007); calibrated weighting.

**DR connections (slides 29–32).** The DR property was first noted in causal inference by **Scharfstein, Rotnitzky and Robins (1999)**, but predates it in the survey literature (Cassel, Särndal and Wretman, 1976, with known sampling weights — "design consistency"). As a **diagnostic** (Robins and Rotnitzky, 2001): if DR ≈ IPW but ≠ OR, the outcome model is likely wrong; if DR ≈ OR but ≠ IPW, the PS model is likely wrong; if DR is far from both, change/flexibilize models (an empirical example in Mercatanti and Li, 2014). **DR for the ATT** (Mercatanti and Li, 2014; Moodie et al., 2018): $`\hat\tau^{\text{ATT}}_{\text{dr}} = \sum_i\big[Y_iZ_i - \tfrac{Y_i(1-Z_i)\hat e_i + \hat m_0(X_i)(Z_i - \hat e_i)}{1 - \hat e_i}\big]\big/N_1`$, which needs only the $`Y(0)`$ (i.e. $`Y \mid Z=0`$) model, because $`\mathbb{E}[Y(1) \mid Z=1]`$ is identified non-parametrically by the treated group's mean.

**DR for balancing weights (slides 33–37).** IPW (ATE) and ATT weights are balancing weights that still involve inverse PS and can have excessive variance. There is **no exact DR for overlap weights** — the ATO estimand itself involves $`e(X)`$, so if $`e`$ is misspecified the ATO is ill-defined — but augmentation can still improve efficiency. **Mao et al. (2019)** give an augmented WATE estimator that reduces to the DR-for-ATE when $`h = 1`$, $`w_1 = 1/e`$, $`w_0 = 1/(1-e)`$, and extends to alternative estimands (e.g. ATO) by choosing $`h`$ as a function of the PS; with a correctly *defined* $`h`$, OR misspecification still leaves a consistent (singly-robust) estimator, and a misspecified $`e`$ still gives a consistent estimator for a *well-defined* WATE $`\mathbb{E}[h^*(X)Y(1)]/\mathbb{E}[h^*(X)]`$ (where $`h^*`$ is the misspecification-induced tilting function, distinct from the targeted $`h`$). **Zhou, Matsouaka and Thomas (2020)** show analytically and by simulation that **overlap weighting is less sensitive to PS misspecification** than ATT/IPW weights (inverse weights with $`e`$ near 0/1 exacerbate the asymptotic bias; "middle-focused" weights like OW and matching weights do not).

**DR beyond weighting & practical guide (slides 38–40).** Other DR forms: bias-corrected matching (Abadie and Imbens, 2011), OR + stratification (Gutman and Rubin, 2015), penalized-spline-of-propensity regression (Zhou, Elliott and Little, 2019), Bayesian (Hahn et al., 2020) — the DR property is often weaker than the AIPW's but the essence is the same. **Practical guide:** always check overlap and balance first; combining a nonparametric PS method (weighting/matching/stratification) with an outcome model beats either alone; the **outcome model is always the key** — prefer flexible models (splines, power series, ML) over simple linear regression; among DR methods there is "no panacea." Realistic, **real-data-based** simulations (retaining the data's covariate/treatment structure but simulating the outcome) are more informative than arbitrary ones.

## Identification

This is an **estimation** deck; identification rests on the strong-ignorability assumptions of Chapters 3.1–3.2 (unconfoundedness + overlap), unchanged. Its distinctive idea is at the *estimation* layer: the DR moment condition is **valid under a union model** — correct specification of the PS model *or* the outcome model suffices for consistency — so identification of the ATE is operationalized by an estimator that does not require the analyst to know which of the two nuisance models is right. The semiparametric view (slides 17–20) frames this as choosing the **efficient influence function** within the class of regular estimators, connecting causal identification to the missing-data theory of Robins, Rotnitzky and Zhao (1994).

## Results

A teaching deck; the substantive numbers are illustrative.

- **Simulations (slides 14–16; setting from Li et al., 2019).** 3 continuous + 3 binary covariates; true PS $`\operatorname{logit}(e(x)) = \nu\,\gamma' x`$ with $`\gamma = (0.2, 0.3, 0.4, -0.25, -0.3, -0.3)`$ and $`\nu = 1`$ (good overlap) or $`\nu = 3`$ (poor overlap) — the deck writes this $`\operatorname{logit}(e(X)) = \alpha X'`$ with $`\alpha = d\,(\dots)`$, $`d = 1`$ or $`3`$; renamed here $`\alpha \to \gamma`$, $`d \to \nu`$ to avoid the deck's $`\alpha`$-overload with the trimming thresholds $`\alpha = 0.05`$ or $`0.1`$ — the intercept set so $`\Pr(Z=1) = 0.4`$ (more balanced) or $`0.1`$ (less balanced); true linear outcome model (homogeneous effect $`\tau = 1`$) with $`\beta = (-0.5, -0.8, -1.2, 0.8, 0.8, 1)`$; various misspecifications; methods IPW and DR (with/without trimming) and OW, reporting mean absolute bias (MAB) and root-mean-squared error (RMSE). **Findings:** under poor overlap, even with *both* models correctly specified, **DR without trimmed weights performs worse than the outcome model or OW**; the outcome model is much more dominant than the PS model, and a correct PS does little to fix a misspecified outcome model. (The full RMSE/MAB values are tabulated on slides 15–16 — e.g. with both models correct, doubly-robust *without* trimming under prevalence 0.4 / $`d=3`$: RMSE 0.31, MAB 0.14; under poor overlap prevalence 0.1 / $`d=3`$, IPW-no-trimming RMSE 1.46 vs overlap-weighting RMSE 0.10 — confirming the qualitative findings above.)
- **Case study — debit cards and household spending (slides 41–42; Mercatanti and Li, 2014, *Annals of Applied Statistics*).** Effect of possessing a debit card on monthly household consumption (estimand: **ATT**) using the Italy Survey on Household Income and Wealth (SHIW), with flexible semiparametric (power-series) models and four estimators — `reg` (outcome regression), `wt` (IPW), `mix` (bias-corrected matching), `dr` (doubly robust). Estimated **PATT (population ATT) in thousands of Italian Lira (standard errors in parentheses)**, with PATT/AOT the effect relative to the average outcome of the treated (AOT):

  | span | AOT | reg PATT (SE) | reg / AOT | wt PATT (SE) | wt / AOT | mix PATT (SE) | mix / AOT | dr PATT (SE) | dr / AOT |
  |---|---|---|---|---|---|---|---|---|---|
  | 1993–95 | 2092.9 | 90.2 (41.8) | 0.043 | 102.3 (47.1) | 0.049 | 100.6 (50.4) | 0.048 | 97.2 (42.7) | 0.046 |
  | 1995–98 | 2027.6 | 199.1 (87.6) | 0.098 | 160.7 (73.4) | 0.079 | 208.7 (69.8) | 0.103 | 202.2 (93.2) | 0.100 |
  | 1998–00 | 2116.4 | 148.1 (68.5) | 0.069 | 137.7 (73.1) | 0.065 | 122.8 (60.7) | 0.058 | 142.1 (70.5) | 0.067 |

  The four estimators broadly agree (a reassuring DR-diagnostic signal), with debit-card possession associated with a positive ATT on monthly consumption of roughly 4–10% of the treated mean across the three survey spans.

## Figures

Per the per-deck figure policy (Convention 11; default skip for slide decks), no bitmaps are curated; the figure slides are noted with their locations:

- **Simulation RMSE/MAB tables (slides 15–16).** Numeric *tables* (not plots) of RMSE and mean absolute bias for outcome regression / IPW / doubly-robust (each ±trimming) / overlap weighting, by treatment prevalence (0.4, 0.1) and overlap ($`d=1`$ good, $`d=3`$ poor); representative values and the qualitative findings (DR's poor-overlap failure; outcome-model dominance) are under §Results.
- **Case-study results table (slide 42).** The numeric PATT table is reproduced in full under §Results (a table, not a bitmap figure).

## Limitations

- **Double robustness is asymptotic.** Consistency-under-a-union-model is a *large-sample* property; finite-sample behaviour can be poor (slides 12–13).
- **Double jeopardy under poor overlap.** DR inherits IPW's extreme-weight instability and amplifies OR residuals, so non-trimmed DR can be **worse than plain OR** under poor overlap (slide 13).
- **"Get it right twice or wrong twice."** If *both* models are even moderately misspecified — a realistic case — DR can have large bias and variance (Kang and Schafer, 2007, slide 24); the union-model guarantee gives no protection when neither model holds.
- **The outcome model dominates.** The PS-augmentation's extra protection is empirically limited; a misspecified outcome model usually biases DR even with a correct PS (slide 24) — so DR is not a substitute for careful outcome modeling.
- **No exact DR for overlap weights.** Because the ATO estimand depends on $`e(X)`$, a misspecified PS makes the ATO ill-defined; only augmentation-for-efficiency (not full double robustness) is available (slide 33).
- **Variance is delicate.** The simple plug-in variance ignores nuisance-estimation uncertainty (small-sample bias); correct inference needs the M-estimator sandwich or bootstrap (slides 21–23).

## Connections

Companion vault pages already present:

- [src-li-2024-sta640-ch03-1-observational-outcome-regression](src-li-2024-sta640-ch03-1-observational-outcome-regression.md) — the outcome-regression estimator and the slide-12 preview that named the doubly-robust estimator as "Chapter 3.5"; DR augments that OR estimator.
- [src-li-2024-sta640-ch03-4-observational-ps-weighting](src-li-2024-sta640-ch03-4-observational-ps-weighting.md) (uses) — the IPW/Hájek and balancing/overlap weights that DR augments; the no-DR-for-overlap-weights discussion builds directly on the ATO of 3.4.
- [src-li-2024-sta640-ch03-3-observational-stratification-matching](src-li-2024-sta640-ch03-3-observational-stratification-matching.md) — bias-corrected matching (Abadie and Imbens, 2011) is itself a DR construction (slide 38).
- [ip-weighting](../methods/ip-weighting.md) (uses) — the IPW estimator the AIPW is built on and shown to dominate in efficiency.
- [src-li-2024-sta640-ch03-2-observational-propensity-score](src-li-2024-sta640-ch03-2-observational-propensity-score.md) — the propensity score and its estimation, one of the two nuisance models.
- [src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores](src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores.md) — the *What If* counterpart combining outcome regression and the propensity score.
- [src-petersen-2010-positivity-assumption-violations](src-petersen-2010-positivity-assumption-violations.md) — the overlap/positivity that "double jeopardy" hinges on.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) — the unconfoundedness underpinning the union-model consistency.

Forward-references in prose (target pages not yet ingested):

- The machine-learning chapter (4.2) develops **double/debiased machine learning** (Chernozhukov et al., 2018) and **targeted maximum likelihood** (van der Laan and Rubin, 2006) — the modern flexible-nuisance descendants of the AIPW listed in this deck's reference slides (43–46).

## Common confusions

Related distinctions:

- **Identification vs estimation** — DR changes nothing about *identification* (still strong ignorability); it is an **estimation** strategy whose novelty is a consistent estimator under a *union* of nuisance-model assumptions. The estimand (ATE) is identified before any model is chosen.
- **PS methods vs outcome regression** — DR is precisely the *combination* of the PS route (weighting and matching, the dictionary's PSM-vs-IPW pair) and the outcome-model route, so "matching/weighting vs regression" is a false dichotomy here: the DR / AIPW estimator uses both, and its efficiency result says doing so is optimal.

Deck-internal distinctions worth flagging:

- **Doubly robust vs singly robust** — DR is consistent if *either* nuisance model is correct; the augmented-WATE estimators for overlap weights (Mao et al., 2019) are only **singly robust** (need the tilting $`h`$, hence the PS, correctly defined) — augmentation-for-efficiency, not full double robustness (slides 33–36).
- **DR for ATE vs DR for ATT** — DR-ATE needs models for **both** $`m_1`$ and $`m_0`$; DR-ATT needs only the $`Y(0)`$ model, because the treated mean identifies $`\mathbb{E}[Y(1)\mid Z=1]`$ non-parametrically (slide 32).
- **"Double robustness" vs "double jeopardy"** — the asymptotic union-model guarantee (a *strength*) coexists with a finite-sample fragility under poor overlap and double misspecification (a *weakness*); the two names describe the same estimator from opposite ends (slides 12–13, 24).

## Quotes

> "Double Robustness: $`\hat\tau_{\text{dr}}`$ is a consistent estimator of the ATE if either the propensity score model or the potential outcome model is, but not necessary both are, correctly specified." (slide 12)

> "Offers protection against model mis-specification: give you two chances to get it right (and wrong)!" (slide 12)

> "Outcome model is always the key." (slide 39, Practical Guide)

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

## Open Questions

- **`paradigm: hybrid` (not `Rubin`).** Unlike Chapters 3.1–3.4 (tagged `Rubin`: potential outcomes + Rosenbaum–Rubin propensity score), this deck's core — the DR / **AIPW** estimator, its **efficient-influence-function / semiparametric-efficiency** theory, and the **missing-data** formulation — is the contribution of **Robins, Rotnitzky and Zhao (1994)** and **Scharfstein, Rotnitzky and Robins (1999)**, which the deck explicitly invokes (RRZ 1994 on slide 20, SRR 1999 on slide 29). The estimand and identification stay Rubin/Rosenbaum–Rubin, but the estimation paradigm is Robins-school, so the page is tagged `paradigm: hybrid`. (Recorded for auditability: a reviewer preferring series consistency might argue `Rubin`, but the five-question mantra on the deck's explicit Robins attributions favours `hybrid`.)
- **Stale cross-reference "the second term in (4)".** Slides 8 and 36 both say "the second term in **(4)** must be 0", but the relevant displayed equation is numbered **(1)** on slide 8 (and (3)–(4) context on slide 36). This looks like a stale equation cross-reference from an earlier deck version; transcribed as the deck gives it and flagged here (the *content* — which term must vanish — is unambiguous and correct).
- **In-text citations absent from the reference list (slides 43–46).** **Li et al. (2019)** (the simulation setting, slide 14), **Gutman and Rubin (2015)** (OR + stratification, slide 38), **Abadie and Imbens (2011)** (bias-corrected matching, slide 38), and **Li, Morgan and Zaslavsky (2018)** (balancing weights, slide 33) are cited in the body but not in this deck's reference list; transcribed as given, flagged for completeness.
- **Minor deck typos (rendered correctly).** Slide 6 "refereed" (→ *referred*); slide 14 "misspecfication" (→ *misspecification*). Trivial, noted per convention.
- **Estimand field set to `ATE`.** The deck explicitly states "for now, focus on the ATE estimand $`\tau`$" (slide 2) and develops DR for the ATE throughout; the ATT (slide 32) and WATE/ATO (slides 33–37) are presented as *extensions*, and the case study targets the ATT. A scalar `estimand: ATE` is retained as the deck's primary worked estimand, consistent with the observational series.
