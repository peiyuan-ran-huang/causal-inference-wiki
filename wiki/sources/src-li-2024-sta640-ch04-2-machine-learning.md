---
title: "STA 640 — Chapter 4.2: Treatment effect heterogeneity — machine learning approaches"
type: source
tags: [slides, STA640, fan-li, duke, heterogeneity, CATE, machine-learning, double-ML, R-learner, TMLE, BART, causal-forest, pseudo-outcomes, semiparametric]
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
estimand: CATE
url: https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html
deck_chapter: "4.2"
deck_title: "Treatment Effect Heterogeneity: Machine Learning Approaches"
deck_pages: 64
deck_authored: 2026-02-23
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-25 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-07-24, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html)

# STA 640 — Chapter 4.2: Treatment effect heterogeneity — machine learning approaches

## TL;DR

A broad survey of **machine-learning estimators of the CATE** $`\tau(x) = \mu(1, x) - \mu(0, x)`$ (where $`\mu(z, x) = \mathbb{E}[Y \mid Z=z, X=x]`$), spanning the modern HTE toolbox. The simplest approach is a **linear interaction model** $`f(Z, X) = \beta_0 + \beta_x X + \beta_z Z + \beta_{zx} ZX`$ giving $`\tau(x) = \beta_z + \beta_{zx} X`$ (testing $`\beta_{zx} = 0`$ tests for heterogeneity). The deck's theoretical core is **double/debiased machine learning (DML)** (Chernozhukov et al., 2017, 2018): naively plugging ML into causal estimation fails because of **regularization bias** (slow convergence) and **overfitting bias**; the fixes are **double learning** (use ML for *both* the outcome and the treatment/PS model, then regress residual-on-residual — the Frisch–Waugh–Lovell / Robinson, 1988 idea generalized) plus **sample-splitting / cross-fitting**, applied to the **partial linear model** $`Y = Z\tau + \mu(X) + U`$, $`Z = e(X) + V`$. Extending DML to the CATE gives the **R-learner** (Nie and Wager, 2021), a residualized objective $`\hat\tau = \arg\min \sum_i [(Y_i - \hat m_{-i}(X_i)) - (Z_i - \hat e_{-i}(X_i))\tau(X_i)]^2 + \Lambda(\tau)`$. Related "double-learning" estimators: **TMLE** (van der Laan and Rubin, 2006; a fully-iterated DR plug-in reaching the semiparametric efficiency bound). The **meta-learners**: **S-learner** (one model for $`\mu(z, x)`$), **T-learner** (separate $`\mu_1, \mu_0`$ — flexible but $`\mathrm{Var}(\hat\tau) = \nu_0 + \nu_1`$, too variable), and **pseudo-outcome / DR-learner** approaches (Kennedy, 2023) that regress a transformed outcome — the **IPW** transform $`O_i = \frac{Z_iY_i}{e(X_i)} - \frac{(1-Z_i)Y_i}{1-e(X_i)}`$ (with $`\mathbb{E}[O_i \mid X=x] = \tau(x)`$) or the **DR/AIPW** transform — against covariates, decoupling CATE complexity from nuisance complexity. **Bayesian** approaches: **BART** (Hill, 2011; Chipman et al., 2010) and **Bayesian Causal Forest** (Hahn et al., 2020), which puts *separate* priors on $`\mu(x)`$ and $`\tau(x)`$ and includes the PS to mitigate **regularization-induced confounding**. **Causal trees/forests** (Wager and Athey, 2018; Athey et al., 2019) directly split to **maximize treatment-effect heterogeneity** $`\frac{|\hat\tau_l - \hat\tau_r|}{\sqrt{\widehat{\mathrm{Var}}(\hat\tau_l) + \widehat{\mathrm{Var}}(\hat\tau_r)}}`$, with the **honesty criterion** (Athey and Imbens, 2016 — a sample may set splits *or* estimate effects, not both) enabling asymptotic normality (R package `grf`). The closing message: **ML expands the outcome-modeling toolbox but does not solve the fundamental problem** — overlap, balance, and unconfoundedness remain, and the unifying tricks are sample-splitting, double learning, and flexible modeling.

## Background

This is Chapter 4.2 of STA 640 (Fan Li, Duke), the machine-learning half of the heterogeneity block. Where Chapter 4.1 used *pre-specified, static* subgroups, this deck moves to the literature's increasingly *dynamic, post-analysis* identification of effect heterogeneity via flexible learners. The throughline: under unconfoundedness the CATE is $`\tau(x) = \mu(1, x) - \mu(0, x)`$, so any outcome model for $`\mu(z, x)`$ yields a CATE — but **good prediction does not imply good causal estimation**, and naive ML carries regularization and overfitting biases that must be corrected.

## Methods

Notation: treatment $`Z`$, covariates $`X`$ (high-dimensional), outcome $`Y`$, propensity score $`e(X)`$, outcome mean $`\mu(z, x) = \mathbb{E}[Y \mid Z=z, X=x]`$, CATE $`\tau(x)`$.

**Basic interaction models (slides 2–6).** Any outcome model yields a CATE; the simplest is the **linear interaction** $`f(Z, X) = \beta_0 + \beta_x X + \beta_z Z + \beta_{zx} ZX`$, giving $`\tau(x) = \beta_z + \beta_{zx} X`$ — simple, interpretable, with heterogeneity testable via $`H_0: \beta_{zx} = 0`$ and the magnitudes of the $`\beta_{zx}`$ entries showing which covariates modify the effect most (related SVM approaches: Imai and Ratkovic, 2013). With $`X`$ centred, $`\mathbb{E}[Y(1) - Y(0)] = \beta_z`$; otherwise $`\beta_z + \beta_{zx}\mathbb{E}(X)`$. A **separate-models** variant fits $`\mu(1, x) = \beta_{01} + \beta_{x1} X`$ and $`\mu(0, x) = \beta_{00} + \beta_{x0} X`$ ($`\tau(x) = \beta_{01} - \beta_{00} + (\beta_{x1} - \beta_{x0})X`$) — identical to the interaction model for *linear* fits, but very different once flexible.

**Why naive ML fails (slides 8–9).** High dimensionality (many covariates, or many model parameters) invites ML, but ML is built for *prediction*; the causal (counterfactual) task differs. Good predictive performance does not translate into good causal-parameter estimation because of **regularization bias** (L1/L2 shrinkage trades variance for bias and slower convergence) and **overfitting bias**.

**Double/debiased ML (slides 10–16; Chernozhukov et al., 2017, 2018).** The unifying fix. Precursor: **double selection** (Belloni et al., 2014; Farrell, 2015) — LASSO-select confounders for *both* the PS and outcome models and use their union, giving $`\sqrt{n}`$-consistency that single-selection cannot reach. The mechanism is the **Frisch–Waugh–Lovell theorem** (regress $`Y`$ on $`X`$ and $`Z`$ on $`X`$, then the $`Y`$-residual on the $`Z`$-residual to recover $`\tau`$), generalized by **Robinson (1988)** to nonparametric/kernel regressions and by **DML** to arbitrary ML. The **causal partial linear model** is $`Y = Z\tau + \mu(X) + U`$, $`Z = e(X) + V`$ with $`\mathbb{E}(U \mid X, Z) = 0`$, $`\mathbb{E}(V \mid X) = 0`$ ($`\mu, e`$ are complex nuisances). The naive iterative plug-in is biased; the **DML algorithm**: (1) split the data into $`K`$ folds; (2) on the auxiliary folds train any regularized ML for the PS $`\hat e`$ and (3) for the outcome $`\hat m`$; (4) in the held-out fold form residuals $`\tilde Z = Z - \hat e(X)`$, $`\tilde Y = Y - \hat m(X)`$ and regress $`\tilde Y`$ on $`\tilde Z`$; (5) **cross-fit** across folds. Double learning removes regularization bias; **cross-fitting** removes overfitting bias.

**DML for CATE and R-learners (slides 17–21; Nie and Wager, 2021).** The generalized (varying-coefficient) partial linear model $`Y = \mu(X) + Z\tau(X) + \varepsilon`$ implies, on taking conditional expectations and subtracting, $`Y - m(X) = (Z - e(X))\tau(X) + \varepsilon`$ (the Robinson trick cancelling the nuisance $`m(X)`$), motivating the **R-learner**
```math
\hat\tau(\cdot) = \arg\min_\tau \frac{1}{n}\sum_i\big[(Y_i - \hat m_{-i}(X_i)) - (Z_i - \hat e_{-i}(X_i))\tau(X_i)\big]^2 + \Lambda(\tau(\cdot)),
```
with $`\hat m_{-i}, \hat e_{-i}`$ the cross-fitted nuisances (5-/10-fold, not leave-one-out) and $`\Lambda`$ a complexity penalty (smoothness, LASSO, …). This **decouples** the two stages — nuisance estimation and CATE estimation — allowing the CATE to be *simpler* than the outcome regression and to be fit by high-dimensional models, gradient boosting, neural networks, etc. (a special case of DML for the CATE; other $`\tau`$ choices: RKHS — Nie and Wager, 2021; random forest — Athey et al., 2019; sparse linear — Chernozhukov et al.).

**TMLE (slides 22–23; van der Laan and Rubin, 2006).** Targeted Maximum Likelihood Estimation: (1) an initial ML outcome model $`\hat\mu^{(0)}(z, x)`$; (2) a PS model giving the "clever covariate" $`H(z, x) = z/\hat e(x) + (1-z)/(1-\hat e(x))`$; (3) a **fluctuation** GLM of $`Y`$ on $`H`$ with offset $`\eta(\hat\mu^{(0)})`$, whose coefficient $`\hat\varepsilon`$ captures residual bias; (4) update $`\hat\mu(z, x) = \eta^{-1}\{\eta(\hat\mu^{(0)}(z,x)) + \hat\varepsilon H(z, x)\}`$ (slide 22 prints the fluctuation term *outside* the inverse link, $`\eta^{-1}\{\eta(\hat\mu^{(0)})\} + \hat\varepsilon H`$, which collapses trivially — an apparent slide typo; rendered here in the standard inside-link TMLE form); (5) plug-in $`\hat\tau = \frac1n\sum_i\{\hat\mu(1, X_i) - \hat\mu(0, X_i)\}`$. The fluctuation's score at $`\hat\varepsilon = 0`$ spans the doubly-robust estimating function (the clever-covariate connection of Chapter 3.5); TMLE is a fully-iterated DR estimator, ML-compatible and CATE-extensible, with inference via the **efficient influence curve** reaching the semiparametric (Cramér–Rao) efficiency bound.

**Meta-learners — S and T (slides 24, 34–38).** The **S-learner** ("single") fits one flexible model for $`\mu(z, x)`$ (treating $`z`$ as just another input) and reads off $`\tau(x) = \mu(1, x) - \mu(0, x)`$ — trees/forests (CART, random forest) and **BART** are popular. The **T-learner** ("two") fits separate $`\mu_1(x), \mu_0(x)`$ with $`\tau(x) = \mu_1(x) - \mu_0(x)`$ — extremely flexible and good when the two surfaces differ greatly, but **too flexible**: $`\mathrm{Var}(\hat\tau(x)) = \nu_0(x) + \nu_1(x)`$ exceeds either component's variance, badly so when one arm is small, and it imposes no structure on $`\tau`$ (we usually expect $`\tau`$ to be *simpler* than $`\mu`$). Remedies: shrink $`\tau`$ directly (Hahn et al., 2020), the R-learner penalty, multi-task learners sharing structure across $`\mu_1, \mu_0`$ (Alaa et al., 2017), or pseudo-outcome / direct-CATE methods.

**Bayesian — BART and Bayesian Causal Forest (slides 25–33).** **BART** (Chipman et al., 2010; first used for $`\mu(z,x)`$ by Hill, 2011) is a sum-of-trees $`\mu(z, x) = \sum_{j=1}^m g(z, x; T_j, M_j)`$ with the tree structure and depth **regularized by priors**: the split probability at depth $`d`$ is $`\alpha(1+d)^{-\beta}`$ ($`\alpha, \beta > 0`$), and terminal-node means are shrunk $`\sim N(0, \sigma^2/m)`$. BART outperforms a single tree and random forests, is effectively tuning-free, and gives easy Bayesian inference (con: computationally intensive). **Bayesian Causal Forest (BCF)** (Hahn et al., 2020) addresses BART's failure to separate nuisance from target: it uses the partial-linear form $`\mu(z, x) = \mu(x) + \tau(x)z`$ with **separate BART priors** on $`\mu(x)`$ and $`\tau(x)`$ (simpler trees for $`\tau`$), and **includes the propensity score** $`\mu(x, \hat e(x)) + \tau(x)z`$ to mitigate **regularization-induced confounding** (shrinkage indirectly zeroing out confounding bias). Prior choice (BART vs. Gaussian Process vs. Dirichlet-process mixture) depends on **overlap**: all do well with good overlap, but with poor overlap a robust prior that adaptively reflects uncertainty is needed (BART struggles; GP and DPM do better).

**Pseudo-outcomes / DR-learner (slides 39–48; Kennedy, 2023).** Run a regression of a *transformed* outcome on $`X`$. Since $`\mathbb{E}[\frac{ZY}{e(X)} - \frac{(1-Z)Y}{1-e(X)} \mid X=x] = \tau(x)`$, the **IPW transform** $`O_i = \frac{Y_iZ_i}{e(X_i)} - \frac{Y_i(1-Z_i)}{1-e(X_i)}`$ has $`\mathbb{E}(O_i) = \tau^{\text{ATE}}`$ and $`\mathbb{E}(O_i \mid X=x) = \tau(x)`$. The **DR/AIPW transform** $`O_i = \{\frac{Z_iY_i}{e(X_i)} - \frac{Z_i - e(X_i)}{e(X_i)}m_1(X_i)\} - \{\frac{(1-Z_i)Y_i}{1-e(X_i)} + \frac{Z_i - e(X_i)}{1-e(X_i)}m_0(X_i)\}`$ satisfies $`\mathbb{E}(O_i \mid X=x) = \tau(x)`$ if **either** $`e`$ **or** $`m_z`$ is correct (a doubly-robust CATE, provided the $`\tau(\cdot)`$ model is also correctly specified). The two-stage strategy (estimate nuisances → build $`O_i`$ → regress $`O_i`$ on $`X`$ by any method) **decouples** CATE complexity from nuisance complexity, accommodates heterogeneity by a chosen $`V`$ (univariate second-stage), and the DR version converges *faster* than either nuisance if both are correct; but the IPW transform inherits IPW's extreme-weight fragility under poor overlap.

**Causal trees and forests (slides 49–60; Wager and Athey, 2018; Athey et al., 2019).** Frequentist tree methods that **directly** estimate the CATE, finding regions where the effect varies most (no functional form for $`\tau`$; assumed constant within a leaf). Unlike a regression tree (split to minimize prediction MSE, leaf value = outcome mean), a **causal tree** splits to **maximize treatment-effect heterogeneity** and the leaf value is the within-leaf treatment effect (a difference in means, unbiased if treatment is as-if-randomized within the leaf). One split criterion: maximize the treatment-effect-heterogeneity $`t`$-statistic $`\frac{|\hat\tau_l - \hat\tau_r|}{\sqrt{\widehat{\mathrm{Var}}(\hat\tau_l) + \widehat{\mathrm{Var}}(\hat\tau_r)}}`$ (the deck presents this as the default approach and cites Athey and Imbens, 2016 for *other* split approaches). Confounding within leaves can be handled by within-leaf PS stratification or by incorporating the PS into the splits (Powers et al., 2018). **Inference** (hard for forests) is enabled by sample-splitting (one part finds splits, another estimates effects), giving asymptotic normality with the **infinitesimal jackknife** variance (Wager et al., 2014); averaging over many trees gives the **causal forest** (R package `grf`). The most recent versions combine causal forests with the **R-learner** objective for the splits. The **honesty criterion** (Athey and Imbens, 2016; Athey, Tibshirani and Wager, 2019; the slide-60 subtitle mis-cites the latter as 2018) — *a sample may be used to decide model structure OR to estimate effects, not both* (the study sample split three ways: build-tree / estimate-effects / test) — is what secures asymptotic normality and unbiasedness.

**Tuning for causal inference (slide 59).** Cross-validation needs a performance metric; for a CATE estimator the natural MSE $`\mathbb{E}[(Y(1) - Y(0) - \hat\tau(X))^2]`$ is **not computable** — even in test data the true causal effect is unknown (Rolling and Yang, 2014; Athey and Imbens, 2016) — so approximations to the truth are required.

## Identification

Identification is unchanged from the marginal/heterogeneous setting (SUTVA + unconfoundedness + overlap; §Chapter 4.1): under unconfoundedness $`\tau(x) = \mu(1, x) - \mu(0, x) = \mathbb{E}[Y \mid Z=1, X=x] - \mathbb{E}[Y \mid Z=0, X=x]`$. The deck's contribution is at the **estimation/efficiency** layer — how to estimate the identified $`\tau(x)`$ with ML nuisances **without** inheriting their regularization/overfitting biases. The deck frames the fixes elementarily (slide 15): **regularization bias** is removed by **double learning** — using ML twice (learn $`Y`$ on $`X`$ and $`Z`$ on $`X`$) and regressing residual on residual, the **FWL / Robinson (1988) partialling-out** style — and **overfitting bias** by **sample-splitting / cross-fitting**. Efficiency claims are method-specific: **TMLE** alone is stated to reach the **semiparametric (Cramér–Rao) efficiency bound** via its efficient influence curve (slide 23), whereas the **AIPW / DR-learner pseudo-outcome** is claimed only to converge at a **faster rate than either nuisance** when both are correctly specified (slide 44), not to attain a blanket efficiency bound. (Neyman orthogonality is the standard principle underlying these orthogonalized estimating equations, but the deck does not invoke it in its own framing.) The standing caution: ML does not relax overlap, balance, or unconfoundedness, which "remain the same and requires more care."

## Results

A teaching deck; the empirical content is illustrative.

- **NHANES interaction analysis (slide 5).** Coefficients $`\beta_{zx}`$ for effect modifiers (age, weight, height, gender, race, SES, chronic/coronary disease, education); the overall ATE is estimated at **−0.08 (−0.19, 0.03)**, with a more pronounced (negative) effect in higher-weight individuals.
- **Prior-choice simulation (slides 31–33; "Surya Tokdar" example, Li et al., 2022 review).** 250 treated + 250 control; a single covariate $`X \sim`$ Gamma with mean **60** (control) / **35** (treatment) and SD 8 in both; true outcome $`Y_i(z) = 10 + 5z - 0.3X_i + \epsilon_i`$, $`\epsilon_i \sim N(0, 1)`$ — so the CATE is a **constant** $`\tau(x) = 5`$; covariate overlap is good in the middle ($`X \approx 40`$–$`50`$) but deteriorates in the tails. Used to show BART vs. GP vs. DPM uncertainty behaviour under varying overlap.
- **T-learner over-variability illustration (slide 37).** In a simulated no-heterogeneity dataset, **separate BART** models give extremely wide, variable interval estimates of the individual effects, whereas a single BART and BCF are far tighter — visualizing $`\mathrm{Var}(\hat\tau) = \nu_0 + \nu_1`$.
- **Pseudo-outcome adaptivity (slides 46–47; Kennedy, 2023).** Where the two arm-specific regression surfaces are complex but their difference is zero, the T-learner (plug-in) inherits the complexity while pseudo-outcome (DR-learner) estimates adapt to the simpler true CATE.

## Figures

Per the per-deck figure policy (Convention 11; default skip for slide decks), no bitmaps are curated; the figure slides are noted: the NHANES coefficient (caterpillar) plot (slide 5); the prior-choice simulation plots (slide 33); the T-learner interval-width plot (slide 37, "Single BART / Separate BART / BCF"); and the Kennedy pseudo-outcome illustrations (slides 46–47). Their content is summarized under §Results.

## Limitations

- **ML does not solve causal inference.** Overlap, balance, and unconfoundedness are untouched by flexible learners and require *more* care (slide 61); the fundamental problem of causal inference remains.
- **Naive ML is biased.** Regularization and overfitting biases break the plug-in; correctness requires double learning *and* cross-fitting (slides 9, 15) — using ML without these is actively misleading.
- **T-learner over-variance.** Separate-arm flexible models give $`\mathrm{Var}(\hat\tau) = \nu_0 + \nu_1`$ and impose no structure on a CATE we expect to be simple; badly variable when an arm is small (slides 35–37).
- **Poor overlap still bites.** BART struggles to reflect uncertainty under poor overlap (slide 31); the IPW pseudo-outcome inherits IPW's extreme-weight fragility (slide 48); causal-forest leaves need enough within-leaf data for valid difference-in-means.
- **No usable CATE MSE.** The true individual effect is never observed, so CATE-estimator tuning/model-selection lacks a directly computable validation metric and must approximate the truth (slide 59).
- **Computational and inferential cost.** Bayesian methods are computationally intensive (slide 27); forest inference needs honesty/sample-splitting, costing effective sample size (slide 60).

## Connections

Companion vault pages already present:

- [src-li-2024-sta640-ch04-1-subgroup-analysis](src-li-2024-sta640-ch04-1-subgroup-analysis.md) — the pre-specified-subgroup approach this deck's data-driven learners generalize; both estimate the CATE under the same identification.
- [src-li-2024-sta640-ch03-5-observational-doubly-robust](src-li-2024-sta640-ch03-5-observational-doubly-robust.md) (uses) — the doubly-robust / AIPW machinery the DML, R-learner, TMLE, and DR-pseudo-outcome estimators are built on (the clever-covariate connection of TMLE; Farrell, 2015).
- [src-li-2024-sta640-ch03-4-observational-ps-weighting](src-li-2024-sta640-ch03-4-observational-ps-weighting.md) (uses) — the IPW identity $`\mathbb{E}[\frac{ZY}{e(X)} - \frac{(1-Z)Y}{1-e(X)}] = \text{ATE}`$ that the IPW pseudo-outcome transform extends to the CATE.
- [src-li-2024-sta640-ch03-1-observational-outcome-regression](src-li-2024-sta640-ch03-1-observational-outcome-regression.md) — the outcome model $`\mu(z, x)`$ and CATE definition the S-learner flexibilizes.
- [ip-weighting](../methods/ip-weighting.md) (uses) — the inverse-probability weights inside the IPW pseudo-outcome (with the extreme-weight fragility carried over).

Forward-references in prose:

- Sensitivity analysis (Chapter 5) is the named recurring concern for the unconfoundedness these ML estimators still assume; the double/debiased-ML and TMLE lineage continues the semiparametric-efficiency thread opened in Chapter 3.5.

## Common confusions

Per CLAUDE.md § Disambiguation Dictionary (Tier 1 Q4):

- **Identification vs estimation** — every estimator here targets the *same* identified $`\tau(x) = \mu(1,x) - \mu(0,x)`$; the entire deck is about *estimation* (controlling ML nuisance bias), not new identification. Good prediction ≠ good causal estimation is the deck's refrain.
- **Conditional vs marginal effect measure** — the CATE $`\tau(x)`$ is a conditional (covariate-specific) effect; the ATE is its marginal average. The learners estimate the *function* $`\tau(\cdot)`$, from which the marginal effect follows.

Deck-internal distinctions worth flagging:

- **Prediction vs causal estimation** — ML is built to minimize predictive MSE; the causal (counterfactual) target needs orthogonalization (double learning) + cross-fitting to avoid regularization/overfitting bias (slides 8–9, 14–15).
- **S-learner vs T-learner vs DR-/pseudo-outcome learner** — S models $`\mu(z,x)`$ jointly (can over-shrink $`\tau`$); T fits arms separately (over-variable, $`\nu_0 + \nu_1`$); pseudo-outcome/DR-learners regress a transformed outcome, decoupling CATE complexity from nuisance complexity and gaining double robustness (slides 24, 34–44).
- **Regression tree vs causal tree** — a regression tree splits to minimize outcome MSE with leaf = outcome mean; a causal tree splits to **maximize effect heterogeneity** with leaf = treatment effect, and needs **honesty** (set splits or estimate effects, not both) for valid inference (slides 50–53, 60).
- **Regularization-induced confounding** — shrinkage applied carelessly in high dimensions can indirectly shrink the *confounding adjustment* toward zero (bias under strong confounding); BCF's inclusion of the PS in $`\mu(x, \hat e(x))`$ guards against it (slide 30).

## Quotes

> "But machine learning does not magically solve the fundamental problem of causal inference. The key issues in causal inference — overlap, balance, unconfoundedness — remain the same and requires more care." (slide 61)

> "Good prediction performance of ML models does not automatically translate into good performance for estimation of 'causal' parameters." (slide 9)

## Open Questions

- **`paradigm: hybrid` (not `Rubin`).** Like Chapter 3.5, the identification/estimand is Rubin (potential-outcome CATE under unconfoundedness), but the deck's theoretical spine is the **semiparametric-efficiency / Robins-school** machinery — Neyman-orthogonal double/debiased ML (Chernozhukov), AIPW pseudo-outcomes (Kennedy), TMLE with efficient influence curves (van der Laan and Rubin), and the Robinson (1988) decomposition — alongside Bayesian (BART/BCF) and frequentist-ML (causal-forest) estimation. The blend of Rubin framing and Robins-school efficiency theory makes `paradigm: hybrid` the accurate tag (mirroring ch03.5).
- **Estimand field set to `CATE`.** The entire deck estimates the **CATE** $`\tau(x)`$ (an enum value), consistent with the heterogeneity block; the ATE appears only as its marginal average.
- **Two-year deck dates within the STA 640 set.** This deck's PDF metadata is dated **2026-02-23**, whereas several Chapter-3 decks are dated 2024 — consistent with the course being an evolving, multi-year deck set (the shared course citekey and the 2024–2026 range are recorded in the references.bib `@misc` note). No content issue; flagged only to explain the `deck_authored: 2026-02-23` field.
- **In-text citations not in the reference list (slides 62–64).** **Alaa et al. (2017)** (multi-task learners, slide 38) is cited in-body but is not in the deck's reference list; **Li et al. (2022)** (the review paper for the prior-choice simulation, slide 32) likewise. Transcribed as given and flagged for completeness. (The deck's reference list does cover Chernozhukov 2017/2018, Nie–Wager 2021, Kennedy 2023, Wager–Athey 2018, Athey–Tibshirani–Wager 2019, Hahn 2020, Hill 2011, Chipman 2010, Robinson 1988, van der Laan–Rubin 2006, Belloni 2014/2017, Farrell 2015, Powers 2018, Rolling–Yang 2014, Imai–Ratkovic 2013, Ding 2025.)

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

