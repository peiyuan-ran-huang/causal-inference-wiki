---
title: "STA 640 — Chapter 3.4: Propensity score weighting"
type: source
tags: [slides, STA640, fan-li, duke, observational, propensity-score, IPW, IPTW, balancing-weights, overlap-weights, ATO, covariate-balance, ATE]
created: 2026-06-25
last_updated: 2026-12-29
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-25
audited_by: opus-confirming-audit-v1
cross_model_verified_by: codex(GPT-6)
cross_model_verified_on: 2026-12-28
sources: [li2024sta640causalinference]
citation_key: li2024sta640causalinference
study_design: textbook-chapter
paradigm: Rubin
estimand: ATE
url: https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html  # not printed on the deck
deck_chapter: "3.4"
deck_title: "Propensity Score Weighting"
deck_pages: 69
deck_authored: 2026-02-11  # not printed on the deck
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-28 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html)

# STA 640 — Chapter 3.4: Propensity score weighting

## TL;DR

A long deck (69 slides) on the instructor's own research area. It builds from **inverse-probability weighting (IPW / IPTW)** up to the general **balancing-weights** framework (Li, Morgan and Zaslavsky, 2018) and the **overlap weights** that minimize variance. IPW rests on the identity $`\mathbb{E}[ZY/e(X) - (1-Z)Y/(1-e(X))] = \tau^{\text{ATE}}`$ (it originates from the Horvitz–Thompson estimator, 1952, in the survey sampling literature; in causal inference it first appeared in Rosenbaum, 1987), with weights $`w_1 = 1/e(X)`$, $`w_0 = 1/(1-e(X))`$; the **Hájek** (normalized) estimator has smaller asymptotic variance. IPW's Achilles heel is **poor overlap**: propensity scores near 0/1 give extreme weights ("Basu's elephant"). Rather than trim/truncate ad hoc, the deck **moves the goalpost**: it defines a class of **weighted ATE (WATE)** estimands $`\tau_h = \mathbb{E}\{h(X)\tau(X)\}/\mathbb{E}\{h(X)\}`$ indexed by a **tilting function** $`h(x) = g(x)/f(x)`$ (the target-population density ratio), with **balancing weights** $`w_1 \propto h(x)/e(x)`$, $`w_0 \propto h(x)/(1-e(x))`$. Different $`h`$ recover the ATE ($`h=1`$), ATT ($`h=e`$), ATC ($`h=1-e`$), and **overlap / ATO** ($`h = e(1-e)`$). The **overlap weights** ($`w_1 \propto 1-e`$, $`w_0 \propto e`$ — each unit weighted by its probability of the *opposite* assignment) achieve the **smallest asymptotic variance** among all balancing weights under homoscedasticity (Corollary 1), are **bounded** (unlike IPW), and give **exact mean balance** of every included covariate under a logistic PS fitted by maximum likelihood (Theorem 3) — an algebraic by-product of the canonical-link score equations. The ATO target is the **"most overlap"** subpopulation (in medicine, patients in clinical equipoise); the deck says overlap weighting mimics attributes of a randomized trial. The deck closes the lecture with **regression on the propensity score** (Ding, 2024, Theorem 14.1: the OLS coefficient of $`Z`$ in $`Y \sim Z + e(X)`$ equals $`\tau^{\text{ATO}}`$ *algebraically*, given unconfoundedness and a correct PS model but whatever the outcome model, and not needing overlap), then three non-lecture asides (clustered data; racial-disparities / controlled descriptive comparisons; weighting-vs-balancing and CBPS). Software: the R package **`PSweight`**.

## Background

This is Chapter 3.4 of STA 640 (Fan Li, Duke), the **weighting** deck of the observational block, following stratification and matching (3.3). It is a long deck (69 slides), and propensity-score weighting — and especially the **balancing-weights / overlap-weights** framework — is the instructor's own line of research (Li, Morgan and Zaslavsky, 2018; Li, Thomas and Li, 2019).

**Running example — Framingham, revisited (slides 9–11, 15–16, 40–44).** The statin example of Chapter 3.1 returns: offspring cohort, visit 6 (1995–1998), statin use vs. none, outcomes CV death / MI / stroke. Significant covariate imbalance motivates weighting. The deck uses it to illustrate the **poor-overlap problem** and the trimming table (slide 15): symmetric trimming at $`\alpha = 0.025 / 0.05 / 0.10`$ excludes $`1048\,(31\%) / 1635\,(48\%) / 2270\,(68\%)`$ of patients respectively (almost all from the left/low-PS tail), showing how aggressively trimming discards data.

## Methods

Notation: treatment $`Z`$, covariates $`X`$, outcome $`Y`$, propensity score $`e(X)`$, potential outcomes $`Y(1), Y(0)`$, CATE $`\tau(x)`$, covariate density $`f(x)`$, target-population density $`g(x)`$.

**Inverse-probability weighting (slides 2–6).** IPW (a.k.a. IPTW) rests on the identity
```math
\mathbb{E}\!\left[\frac{ZY}{e(X)} - \frac{(1-Z)Y}{1-e(X)}\right] = \tau^{\text{ATE}}, \qquad \text{since } \mathbb{E}\!\left[\frac{ZY}{e(X)}\right] = \mathbb{E}\!\left\{\frac{\mathbb{E}(Z\mid X)}{e(X)}\,\mathbb{E}[Y(1)\mid X]\right\} = \mathbb{E}\{\mathbb{E}[Y(1)\mid X]\} = \mathbb{E}[Y(1)].
```
The **inverse-probability weights** are $`w_1(X_i) = 1/e(X_i)`$ for $`Z_i = 1`$ and $`w_0(X_i) = 1/(1-e(X_i))`$ for $`Z_i = 0`$, giving the **Horvitz–Thompson** estimator $`\hat\tau^{HT} = \frac{1}{N}\sum_i \{Y_i Z_i w_1(X_i) - Y_i(1-Z_i)w_0(X_i)\}`$ (the HT estimator, Horvitz and Thompson, 1952; in causal inference first Rosenbaum, 1987). IPW creates a **weighted (target) population** in which the covariate distributions are balanced, $`\mathbb{E}[XZ/e(X)] = \mathbb{E}[X(1-Z)/(1-e(X))]`$, by **up-weighting "weirdos"** — units whose assignment is opposite to what their PS predicts.

**Hájek (normalized) estimator (slide 5).** A good practice is to **normalize** weights so each group's total weight is 1: $`\hat\tau^{\text{hajek}} = \dfrac{\sum_i Z_i Y_i/\hat e(X_i)}{\sum_i Z_i/\hat e(X_i)} - \dfrac{\sum_i (1-Z_i)Y_i/\{1-\hat e(X_i)\}}{\sum_i (1-Z_i)/\{1-\hat e(X_i)\}}`$, which has **smaller asymptotic variance**, $`\mathbb{V}(\hat\tau^{\text{hajek}}) \leq \mathbb{V}(\hat\tau^{HT})`$. Normalized weights are also called "stabilized weights" in longitudinal treatments (Robins, Hernán and Brumback, 2000).

**Variance and properties (slides 7–8).** Using the **estimated** PS (vs. the true PS) gives an asymptotically more efficient ATE estimate (Hirano, Imbens and Ridder, 2003) — but this holds only for the ATE/IPW, not for ATT or ATO (Yang and Ding, 2018; Reifeis and Hudgens, 2022). Variance: a closed-form **sandwich (M-estimator)** that accounts for PS-estimation uncertainty (Lunceford and Davidian, 2004), or the bootstrap (resample, refit PS, re-estimate). IPW's advantages (general to weighting): simple, explicit target population, global balance, extensible. Its disadvantages (specific to IPW): more sensitive to PS misspecification, extreme weights when $`e \to 0/1`$, many ad-hoc fixes, and the "ATE might not always be the sensible estimand".

**The poor-overlap problem (slides 11–16).** Propensity values near 0/1 give extreme inverse weights with severe finite-sample bias and variance ("**Basu's elephant**"); normalization helps "but not a lot". Poor overlap hurts other adjustment methods too (regression → more model sensitivity; matching → many unmatched exclusions; stratification → added bias due to residual imbalance within strata), so "[b]etter to fix IPW than to abandon weighting altogether." Ad-hoc fixes: **symmetric trimming** (exclude $`\hat e \notin [\alpha, 1-\alpha]`$, rule-of-thumb $`\alpha = 0.1`$; Crump et al., 2009) and **truncation** (set $`\hat e`$ to $`\alpha`$ if lower and to $`1-\alpha`$ if higher — "[y]ou can't be more ad hoc than this").

**Balancing weights — a general framework (slides 17–22).** The deck's central move: rather than fix IPW, **change the estimand**. With $`f_z(x) = \Pr(X = x \mid Z = z)`$ so that $`f_1(x) \propto f(x)e(x)`$ and $`f_0(x) \propto f(x)(1-e(x))`$, a target population is a density $`g(x)`$ and the **tilting function** is $`h(x) = g(x)/f(x)`$. This defines a class of **weighted ATE (WATE)** estimands (Hirano et al., 2003):
```math
\tau_h \equiv \mathbb{E}_g[Y_i(1) - Y_i(0)] = \frac{\int \tau(x)f(x)h(x)\,\mu(dx)}{\int f(x)h(x)\,\mu(dx)} = \frac{\mathbb{E}\{h(x)\tau(x)\}}{\mathbb{E}\{h(x)\}}. \tag{1}
```
For a chosen $`h`$, the **balancing weights** (eq. 2) are $`w_1(x) \propto h(x)/e(x)`$ and $`w_0(x) \propto h(x)/(1-e(x))`$, named because they balance the weighted covariate distributions across groups: $`f_1(x)w_1(x) = f_0(x)w_0(x) = f(x)h(x)`$. The **sample WATE estimator** (eq. 3) is $`\hat\tau_h = \dfrac{\sum_i w_1(x_i)Z_iY_i}{\sum_i w_1(x_i)Z_i} - \dfrac{\sum_i w_0(x_i)(1-Z_i)Y_i}{\sum_i w_0(x_i)(1-Z_i)}`$, consistent for $`\tau_h`$ (Theorem 1).

**The tilting-function menu (slide 21).** The choice of $`h(x)`$ jointly fixes the target population, estimand, and weights:

| target population | $`h(x)`$ | estimand | weight $`(w_1, w_0)`$ |
|---|---|---|---|
| combined | $`1`$ | ATE | $`\big(\tfrac{1}{e(x)}, \tfrac{1}{1-e(x)}\big)`$ [HT] |
| treated | $`e(x)`$ | ATT | $`\big(1, \tfrac{e(x)}{1-e(x)}\big)`$ |
| control | $`1-e(x)`$ | ATC | $`\big(\tfrac{1-e(x)}{e(x)}, 1\big)`$ |
| overlap | $`e(x)(1-e(x))`$ | ATO | $`(1-e(x), e(x))`$ |
| trimming | $`\mathbf{1}(\alpha \le e(x) \le 1-\alpha)`$ | — | $`\big(\tfrac{\mathbf{1}(\alpha \le e \le 1-\alpha)}{e(x)}, \tfrac{\mathbf{1}(\alpha \le e \le 1-\alpha)}{1-e(x)}\big)`$ |
| matching | $`\min\{e(x), 1-e(x)\}`$ | — | $`\big(\tfrac{\min\{e, 1-e\}}{e(x)}, \tfrac{\min\{e, 1-e\}}{1-e(x)}\big)`$ |

**Overlap weights (slides 23–33).** *Theorem 2* gives the large-sample variance $`N\cdot\mathbb{E}_x\mathbb{V}[\hat\tau_h \mid X] \to \int f(x)h(x)^2[\tfrac{v_1(x)}{e(x)} + \tfrac{v_0(x)}{1-e(x)}]\mu(dx)/C_h^2`$ ($`v_z = \mathbb{V}[Y(z)\mid X]`$, $`C_h = \int h f\,\mu(dx)`$); *Corollary 1*: under homoscedasticity, $`h(x) \propto e(x)(1-e(x))`$ **minimizes** the asymptotic variance among all $`h`$. This motivates the **overlap weights** (Li, Morgan and Zaslavsky, 2018): $`h(x) = e(x)(1-e(x))`$, so $`w_1(x) \propto 1-e(x)`$ for $`Z=1`$ and $`w_0(x) \propto e(x)`$ for $`Z=0`$ — **each unit weighted by its probability of being assigned to the *opposite* group**. The function $`e(1-e)`$ peaks at $`e = 0.5`$ (value $`0.25`$), so the overlap target is the **most-overlap** subpopulation: the units whose characteristics could appear with substantial probability in either treatment group (slide 25); $`e(1-e)`$ is a harmonic mean (and the Gini index of classification-tree literature). The corresponding estimand is the **ATO** (average treatment effect in the overlap population).
- **Exact balance (Theorem 3 and Corollary 2, slides 27–30).** When the PS is estimated by **maximum likelihood under a logistic model** $`\operatorname{logit}\{e(x_i)\} = \beta_0 + x_i'\beta`$, the overlap weights give **exact balance in the means** of every included covariate: $`\dfrac{\sum_i x_{ij}Z_i(1-\hat e_i)}{\sum_i Z_i(1-\hat e_i)} = \dfrac{\sum_i x_{ij}(1-Z_i)\hat e_i}{\sum_i (1-Z_i)\hat e_i}`$ for $`j = 1,\dots,p`$ (eq. 4). This follows algebraically from the logistic score equations $`S_k = \sum_i x_{ik}(Z_i - \hat e) = 0`$ (eq. 5), whose MLE satisfies $`\sum_i Z_i = \sum_i \hat e_i`$ and $`\sum_i x_{ik}Z_i = \sum_i x_{ik}\hat e_i`$. It extends to derived covariates (higher-order/interaction terms), and to subgroups defined by an interacted binary covariate (Corollary 2, Yang et al., 2022). Caveat: exact balance holds **regardless of whether the PS model is correct** — a "[d]ouble-edge sword", a math artifact of the GLM canonical link (logit for binary, identity for a linear $`e`$); it is a by-product, not the main motivation (which is minimum variance), so one should still fit a good PS model, "even if this may break the exact balance" (slide 30).
- **Advantages (slide 31; conditions from slides 23 and 27):** minimum asymptotic variance among balancing weights under homoscedasticity (an assumption the deck calls "not crucial in practice"); exact mean balance under a maximum-likelihood logistic PS; **bounded** weights (unlike IPW); a continuous version of trimming that avoids ad-hoc truncation/exclusion.
- **Adaptive (slide 32):** the overlap weights adapt — the ATO approximates the ATE when groups are nearly balanced in size and distribution ($`e \approx 1/2`$), the ATT when treatment propensity is always small ($`e \approx 0`$), and the ATC when control propensity is small.
- **Scientific relevance (slide 33):** the overlap population is the one closest to an RCT's (clinical-equipoise patients in medicine; in policy, the units whose treatment assignment would be most responsive to a policy shift as new information is obtained), emphasizing internal validity. Overlap weighting was first proposed by A. Zaslavsky and applied in medical journals since Schneider et al. (2001); useful when a large RCT is not immediately available (e.g. COVID-19, Thomas et al., 2020b).

**Connection to matching and regression (slides 35–36).** Weighting (top-down, global balance, all units) and matching (bottom-up, discard unmatched) are intrinsically connected: overlap weighting **approaches many-to-many matching** as the PS model becomes saturated. At a saturated model the PS at design point $`x`$ is $`\hat e(x_i) = N_{1i}/(N_{0i}+N_{1i})`$; the total overlap weight at $`x`$ is $`N_{0i}N_{1i}/(N_{0i}+N_{1i})`$ — **exactly the precision weight** attached to the within-cell difference $`\bar y_{1i} - \bar y_{0i}`$ in the fixed-effects OLS outcome model $`Y_{zi} = \alpha_i + z\tau + \epsilon_{zi}`$.

**Binary outcomes (slides 37–38).** For binary outcomes the overlap-population risks are $`\tau_1 = \mathbb{E}_f[h(X)\mu_1(X)]/\mathbb{E}_f[h(X)]`$ and $`\tau_0 = \mathbb{E}_f[h(X)\mu_0(X)]/\mathbb{E}_f[h(X)]`$, giving the **causal risk difference** $`\tau^{\text{ATO}} = \tau_1 - \tau_0`$, **risk ratio** $`\tau_{\text{RR}} = \tau_1/\tau_0`$, and **odds ratio** $`\tau_{\text{OR}} = \tfrac{\tau_1/(1-\tau_1)}{\tau_0/(1-\tau_0)}`$, estimated by $`\hat\tau_1 = \tfrac{\sum_i Z_i Y_i(1-\hat e_i)}{\sum_i Z_i(1-\hat e_i)}`$, $`\hat\tau_0 = \tfrac{\sum_i (1-Z_i)Y_i \hat e_i}{\sum_i (1-Z_i)\hat e_i}`$. A closed-form M-estimator variance for the ATO under a logistic PS is given by Li, Thomas and Li (2019); variances for the RR/OR can also be derived (delta method).

**PS weighting for covariate adjustment in RCTs (slides 45–47).** Although developed for observational studies, PS weighting also adjusts for **chance imbalance** in RCTs (improving precision over an unadjusted estimate), as an alternative to ANCOVA-with-interaction (Yang and Tsiatis, 2001; Lin, 2013). The procedure is identical to the observational case: fit a "working" PS model, then use a PS-weighting moment estimator. Both IPW (Williamson et al., 2014; Shen et al., 2014) and OW (Zeng et al., 2020) are asymptotically equivalent to ANCOVA (the same semiparametric family, Tsiatis et al., 2008). Key difference: in an RCT the PS is **known and constant**, so $`h(x)`$ for OW is constant and IPW and OW target **exactly the same estimand (ATE)**. Finite-sample, OW is more efficient than IPW and can even beat a correctly-specified ANCOVA — thanks to its exact-balance property; it avoids outcome modeling (more objective/transparent). This is an instance of "estimated PS is better than true PS" (Rosenbaum, 1987).

**"What is balancing all about?" (slides 48–49).** The balancing methods are designed to balance the **functions of $`X`$ the analyst specifies**; if an outcome-relevant function (e.g. an interaction $`X_1 X_2`$) is left unbalanced, the conclusion will still be biased. The "[e]lephant in the room" is not *how* to balance but *what* to balance — ultimately the **outcome model / generating mechanism** is what matters. Fan Li's view for observational studies: ensure covariate balance to a degree (via PS), then proceed with **flexible outcome models**.

**Regression with the propensity score as a covariate (slides 50–52).** Since $`\{Y(1), Y(0)\} \perp\!\!\!\perp Z \mid X`$ implies $`\perp\!\!\!\perp Z \mid e(X)`$, the effect is identified as $`\tau = \mathbb{E}[\mathbb{E}(Y \mid e(X), Z=1) - \mathbb{E}(Y \mid e(X), Z=0)]`$, motivating the OLS regression $`Y \sim 1 + Z + e(X)`$ with the coefficient of $`Z`$, $`\hat\tau_e`$. It is consistent for $`\tau^{\text{ATE}}`$ if the PS model is correct **and** the outcome is linear in $`Z`$ and $`e(X)`$. But — **Theorem 14.1 (Ding, 2024, *A First Course in Causal Inference*)** — if $`\{Y(1), Y(0)\} \perp\!\!\!\perp Z \mid X`$, then $`\hat\tau_e = \tau^{\text{ATO}} = \dfrac{\mathbb{E}[h_O(X)\tau(X)]}{\mathbb{E}[h_O(X)]}`$ with $`h_O(X) = e(X)(1-e(X))`$ — i.e. the OLS coefficient recovers the **overlap-weighted** estimand *algebraically*. What is special: it holds **regardless of outcome-model specification** (needing only a correct PS model) and **does not require overlap** (holds even if some $`e(x) = 0`$ or $`1`$). Corollaries: the coefficient of $`Z - e(X)`$ in the population OLS of $`Y`$ on $`\{1, Z - e(X)\}`$ also equals $`\tau^{\text{ATO}}`$; and the coefficient of $`Z`$ in the population OLS of $`Y`$ on $`\{1, Z, e(X), X\}`$ equals $`\tau^{\text{ATO}}`$ (a covariate-adjusted, smaller-variance version). These motivate three two-step estimators for the ATO (the PS-residual regression is cited to Lee, 2018); the direct Wald SE from OLS is **incorrect** (ignores PS-estimation uncertainty) → bootstrap.

**Non-lecture asides (slides 53–66; flagged on slide 53 as "not covered in lectures").** Summarized for completeness:
- *Aside 1 — clustered data (Li, Zaslavsky and Landrum, 2013).* With individually assigned treatments and patients clustered in hospitals/plans, incorporate clustering into at least one (preferably both) PS stages (cluster fixed/random/mixed effects); estimate by nonparametric weighting within clusters, averaged by the total weights in each cluster, or by augmenting with a multilevel outcome model (the DR estimator for IPW); SE by **cluster** bootstrap or, for augmented weighting, the sandwich (Lunceford and Davidian, 2004; slide 55 prints 2003). The augmented estimators with both SE methods are implemented in `PSweight` for IPW/OW/MW.
- *Aside 2 — racial-disparities / controlled descriptive comparisons (Li and Li, 2022).* "[N]o causation without manipulation" (Holland, 1986): race is not manipulable, so racial-disparity analyses are **not** causal — but the PS is still usable because its **balancing property does not involve potential outcomes**. These are **controlled descriptive comparisons** (adjust pre-specified covariate differences without a causal interpretation); the estimand is an **average controlled difference (ACD)** $`\delta = \mathbb{E}_g[\delta(X)] = \mathbb{E}[\delta(X)h(X)]/\mathbb{E}[h(X)]`$ with $`\delta(x) = \mathbb{E}(Y \mid G=1, X=x) - \mathbb{E}(Y \mid G=0, X=x)`$ (eqs. 6–7; the deck writes these with $`\tau`$ and $`Z`$ — relabelled here as $`\delta`$ and $`G`$ to mark the descriptive, non-causal group contrast, and the middle expectation $`\mathbb{E}_g`$ is over the target population $`g`$, not the plain population). They need only **overlap** (operationally), not SUTVA or unconfoundedness. Different weights → different target populations (IPW = union, OW = overlap/intersection, ATT-weight = one group's distribution).
- *Aside 3 — weighting vs. balancing / CBPS.* The deck says that balancing weights balance only **in expectation**, not in finite samples (slide 60); its own Theorem 3 is an exception, since overlap weights from a maximum-likelihood logistic PS balance the means of included covariates exactly in the sample (slide 27); a separate stream finds weights that **directly** balance covariates (minimize weight variation — entropy, CV — subject to balance constraints, usually via optimization), bypassing PS estimation: **entropy balancing** (Hainmueller, 2011), **CBPS** (Imai and Ratkovic, 2014), stabilized balancing weights (Zubizarreta, 2015), inverse-probability tilting (Graham, Pinto and Egel, 2012, 2016), approximate residual balancing (Athey, Imbens and Wager, 2016). The deck says that these estimators sacrifice some efficiency for finite-sample balance (slide 61). **CBPS** fits a logistic PS *subject to* covariate-balancing moment constraints (eqs. 8–10), is "just-identified" with $`p+1`$ parameters/constraints (over-identified: essentially a GMM estimator, Newey and McFadden, 1994, which generally improves asymptotic efficiency at the cost of finite-sample properties, slide 65), largely avoids extreme propensities, and is called more robust; the imposed moments stay balanced even if the PS model is completely misspecified (slide 66).

**Software.** The balancing-weights family is implemented in the R package **`PSweight`** (CRAN).

## Identification

This is a Stage-2 **estimation** deck; identification rests on SUTVA and the strong-ignorability assumptions of Chapters 3.1–3.2 (unconfoundedness $`\{Y(1), Y(0)\} \perp\!\!\!\perp Z \mid X`$ + overlap), with the propensity score the sufficient summary (3.2's Property 2). Its distinctive identification *idea* is that, given $`h(x)`$, the **WATE estimand** $`\tau_h`$ (eq. 1) is consistently estimated by the balancing-weights estimator (eq. 3, Theorem 1) — and that **the choice of $`h`$ is the choice of estimand and of target population**. A notable boundary case is Ding's (2024) Theorem 14.1: the regression-on-PS coefficient identifies the **ATO** purely algebraically, without requiring overlap and regardless of the outcome model, given unconfoundedness and a correct PS model.

## Results

A teaching deck with two illustrative analyses; it does not say whether either is original:

- **Simulated example (slide 39).** $`n_0 = n_1 = 1000`$; single covariate $`X_i \sim N(0, 1) + 2Z_i`$; outcome $`Y_i(z) \sim N(X_i, 1) + \tau z`$ with **true $`\tau = 1`$**. Estimating $`\tau`$ with the nonparametric weighted estimator under different weights:

  | | Unweighted | Overlap | HT | ATT |
  |---|---|---|---|---|
  | $`\hat\tau`$ | 2.945 | **1.000** | 0.581 | 0.640 |
  | $`\mathrm{SE}(\hat\tau)`$ | 0.054 | **0.038** | 0.386 | 0.402 |

  The **overlap** weights recover the truth ($`\hat\tau = 1.000`$) with the **smallest SE** (0.038); the unweighted estimate is far off (2.945); HT and ATT are off here (0.581, 0.640) with large SEs (0.386, 0.402) under this poor-overlap design — illustrating IPW's instability and the overlap weights' efficiency.
- **Framingham application (slides 40–44).** Weighted distributions of the propensity score (slide 41) and the Framingham risk score (slide 42), and results for composite CV death and all-cause mortality (slides 43-44), are shown on figure slides (the outcome slides plot hazard ratios for overlap weighting and three IPW versions).

## Figures

> The pictures from the slides and labs of this lecture course are not shown in this public edition, because they are teaching material of the course and carry no open licence that we found. The captions are kept, and the originals can be seen through the [course page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html).

Some of the figure slides are described here with their locations:

- **Overlap-population densities and weight curves (slide 26).** Top panel: the treated/control covariate densities $`f_1(x)`$ (green), $`f_0(x)`$ (red), the overall $`f(x)`$ (black dashed), and the **overlap-population density** $`f(x)h(x)`$ (blue, centred between the two groups). Bottom panel: the propensity and weight curves with $`h(x) = e(x)(1-e(x))`$ (blue dashed, the inverted-U peaked in the middle). **Note:** the bottom-panel curves are labelled $`w_1(x) = e(x)`$ and $`w_0(x) = 1 - e(x)`$, which is **swapped** relative to the deck's own overlap-weight definition (slides 21, 24: $`w_1 \propto 1 - e(x)`$ for treated, $`w_0 \propto e(x)`$ for control) — the page uses the slide-21/24 definition.
- **Simulation covariate distributions (slide 39).** Four panels (Unweighted / Overlap / HT / ATT) of the within-group covariate densities (Z=0 blue dashed, Z=1 red solid), showing how overlap weighting aligns the two groups' distributions while HT/ATT do so unstably. The accompanying numeric table is reproduced under §Results.
- **Framingham balance and weighted-distribution / results plots (slides 10, 40–44).** Covariate-balance (love) plots and weighted-density / outcome plots for the statin example.

### Slide 2
*STA 640, Chapter 3.4, slide 2. Slide title: "Confounding".* (figure not shown)

### Slide 10
*STA 640, Chapter 3.4, slide 10. Slide title: "Balance in Framingham Study (Statins vs. Control)".* (figure not shown)

### Slide 11
*STA 640, Chapter 3.4, slide 11. Slide title: "Challenge to IPW: Poor overlap".* (figure not shown)

### Slide 12
*STA 640, Chapter 3.4, slide 12. Slide title: "Example: Poor Overlap (Brennen et al. 2016)". Source named on the slide: Brennen et al. 2016.* (figure not shown)

### Slide 16
*STA 640, Chapter 3.4, slide 16. Slide title: "Symmetric Trimming $`\alpha = 0.10`$".* (figure not shown)

### Slide 26
*STA 640, Chapter 3.4, slide 26. The slide has no title; headings in the picture: "Densities for two groups and overlap population" and "Propensity score overlap weights and $`h(x)=e(x)(1-e(x))`$".* (figure not shown)

### Slide 39
*STA 640, Chapter 3.4, slide 39. Slide title: "A Simulated Example". Caption on the slide: "Covariate distributions within each treatment group"* (figure not shown)

### Slide 40
*STA 640, Chapter 3.4, slide 40. Slide title: "Framingham revisited".* (figure not shown)

### Slide 41
*STA 640, Chapter 3.4, slide 41. Slide title: "Weighted Distribution".* (figure not shown)

### Slide 42
*STA 640, Chapter 3.4, slide 42. Slide title: "Weighted Distribution".* (figure not shown)

### Slide 43
*STA 640, Chapter 3.4, slide 43. Slide title: "Results: composite CV death".* (figure not shown)

### Slide 44
*STA 640, Chapter 3.4, slide 44. Slide title: "Results: all-cause mortality".* (figure not shown)

## Limitations

- **IPW is fragile under poor overlap.** Extreme weights from $`e \to 0/1`$ cause severe finite-sample bias/variance ("Basu's elephant"); normalization helps little, and trimming/truncation are admittedly ad hoc (slides 8, 13–15, 31).
- **IPW is more sensitive to PS misspecification** and the ATE may not be the sensible estimand (slide 8).
- **Exact balance can mislead.** The overlap weights' exact-balance property holds **even under a wrong PS model** (a canonical-link artifact), so observed balance is not evidence the model is correct (slide 30).
- **Balancing only balances what is specified.** Unbalanced outcome-relevant functions (e.g. an unmodeled interaction) can still bias the result — "what to balance", set by the outcome model, is the real question (slides 48–49).
- **Variance is non-trivial.** Naive OLS/Wald SEs ignore PS-estimation uncertainty; the deck's remedies are the sandwich/M-estimator or the bootstrap for the weighting estimators (slides 7, 38) and the bootstrap for the OLS estimators (slide 52).
- **ATO answers a different question.** Moving the goalpost to the overlap population buys stability and puts the emphasis on internal validity (slides 17, 23, 31, 33). The ATO is defined on the overlap population, which in general differs from the whole population; the two coincide when the PS is constant, as in an RCT (slide 46).

## Connections

Companion vault pages already present:

- [ip-weighting](../methods/ip-weighting.md) (uses) — the IPW/IPTW estimator (Horvitz–Thompson; Rosenbaum, 1987) this deck builds on and then generalizes.
- [src-li-2024-sta640-ch03-2-observational-propensity-score](src-li-2024-sta640-ch03-2-observational-propensity-score.md) (uses) — the propensity score and its Property-2 unconfoundedness reduction that all the weights depend on.
- [src-li-2024-sta640-ch03-3-observational-stratification-matching](src-li-2024-sta640-ch03-3-observational-stratification-matching.md) — the matching/stratification counterparts; the deck shows that overlap weighting approaches many-to-many matching as the PS model grows more complex, and equals it at a saturated PS model.
- [src-li-2024-sta640-ch03-1-observational-outcome-regression](src-li-2024-sta640-ch03-1-observational-outcome-regression.md) — strong ignorability and the IPW identification formula introduced there.
- [src-li-2024-sta640-ch02-2-rct-covariate-adjustment](src-li-2024-sta640-ch02-2-rct-covariate-adjustment.md) — the RCT covariate-adjustment / ANCOVA (Lin, 2013) that IPW and overlap weighting in RCTs are shown to be asymptotically equivalent to (slides 45–47).
- [src-petersen-2010-positivity-assumption-violations](src-petersen-2010-positivity-assumption-violations.md) — the positivity/overlap violations that motivate trimming and the overlap weights.
- [src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores](src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores.md) — the *What If* counterpart on IP weighting and the propensity score.
- [stable-ip-weight-estimation-2015-2021](../syntheses/stable-ip-weight-estimation-2015-2021.md) — directly relevant to the stabilized-/normalized-weight (Hájek) discussion and weight stability.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) — the unconfoundedness underpinning all the WATE estimands.

Forward-references in prose:

- Chapter 3.5 develops the **doubly-robust** estimator (for IPW, the augmented weighting named here for clustered data); the heterogeneous-effects chapter (4.x) revisits the CATE and flexible outcome models that "what to balance" (slides 48–49) points to.

## Common confusions

Per CLAUDE.md § Disambiguation Dictionary (Tier 1 Q4):

- **PSM vs IPW** — both adjust via the propensity score, but matching/subclassification **group** units while weighting **reweights** the whole sample for global balance; the deck shows that overlap weighting approaches many-to-many matching as the propensity score model becomes increasingly complex (slides 35–36).
- **Conditional vs marginal effect measure** — the WATE estimands (ATE/ATT/ATO) are **marginal** effects over a target population (the CATE $`\tau(x)`$ averaged against $`h(x)`$); the deck is careful that "ATE over *what* target population?" (slide 17) is the real question — a marginal effect is undefined until its population is named.
- **ATE vs ATT** — two rows of the WATE table (slide 21): $`h = 1`$ vs. $`h = e(x)`$. The deck adds the **ATO** ($`h = e(1-e)`$), which in general is neither — a distinct estimand on the overlap population, not a robustness variant of the ATE.

Deck-internal distinctions worth flagging:

- **IPW (ATE) vs overlap weights (ATO)** — IPW targets the **whole-population** ATE but is unstable under poor overlap; overlap weights target the **equipoise** ATO, are bounded and, under homoscedasticity, minimum-variance, but answer a question about a *different* (overlap) population. In an RCT, where the score is known and constant, both target the ATE (slide 46); in general they are different estimands, not better/worse estimators of one estimand.
- **Causal vs controlled-descriptive comparison** — the PS's balancing property does **not** require potential outcomes, so it applies to non-manipulable "treatments" (race); but the resulting **ACD** is descriptive, **not** causal (no SUTVA / unconfoundedness invoked), needing only overlap (slides 56–58).
- **Exact balance vs a correct PS model** — overlap-weight exact balance is an algebraic by-product of the canonical-link score equations and holds **even if the PS model is wrong**; balance achieved is therefore not evidence of a correct model (slides 28, 30).

## Quotes

> "Elephant in the room: Not 'how to balance' but 'what to balance.'" (slide 49)

> "Better to fix IPW than to abandon weighting altogether." (slide 14)

> "Overlap weighting mimics attributes of a randomized clinical trial." (slide 33)

## Open Questions

- **Slide-26 overlap-weight figure labels are swapped.** The bottom panel labels the overlap weights $`w_1(x) = e(x)`$ and $`w_0(x) = 1 - e(x)`$, contradicting the deck's own authoritative definition on slides 21 and 24 ($`w_1 \propto 1 - e(x)`$ for the treated, $`w_0 \propto e(x)`$ for the control — "each unit weighted by its probability of the opposite assignment"). The page uses the slide-21/24 definition; the figure-label swap is recorded here as a deck slip, not a content error (verified against the figure rendered from the PDF).
- **Crump et al. citation year — in-text 2009 vs. reference-list 2006.** The trimming method is cited in-body as "Crump et al., 2009" (slide 15) but the slide-67 reference list reads "Crump, RK, Hotz, VJ, Imbens, GW, and Mitnik, OA. (2006). Dealing with Limited Overlap in Estimation of Average Treatment Effects. Biometrika, 96, 187–199." Biometrika volume 96 is **2009**, so the in-text 2009 matches the actual publication year and the reference-list "2006" appears to be a typo. Recorded; both forms transcribed as the deck gives them.
- **Numerous in-text citations absent from the reference list (slides 67–69).** Especially in the non-lecture asides — e.g. **Ding (2024)** (Theorem 14.1), **Thomas et al. (2020a/2020b)**, **Yang et al. (2022)** (Corollary 2), **Williamson et al. (2014)**, **Zeng et al. (2020)**, **Holland (1986)**, **Hainmueller (2011)**, **Zubizarreta (2015)**, **Graham–Pinto–Egel (2012/2016)**, **Athey–Imbens–Wager (2016)**, **Newey–McFadden (1994)**, **Lee (2018)**, and **Basu** (the "elephant") — are cited in the body but not in the 3-slide reference list. Transcribed as given; flagged for completeness rather than resolved.
- **Estimand field set to `ATE`.** The deck genuinely co-primaries IPW (→ ATE) and overlap weighting (→ **ATO**), but **ATO is not a value in the schema's `estimand` enum** (ATE/ATT/CATE/LATE/ITT/per-protocol/NDE/NIE/CDE/TCE). Among enum-valid options, ATE is the deck's baseline (IPW) and the reference point of the WATE family, so a scalar `estimand: ATE` is retained; the deck's *highlighted* estimand (the overlap-weighted ATO) is recorded here as falling outside the current enum — a candidate schema-extension if ATO-centred sources recur.
- **Minor deck typo (rendered correctly).** Slide 52 prints "varying coefficient (homogeneous treatment ffect)" (→ *effect*); trivial, noted per convention.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

