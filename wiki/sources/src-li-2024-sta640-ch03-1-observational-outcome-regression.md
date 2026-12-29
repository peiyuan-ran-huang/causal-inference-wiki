---
title: "STA 640 — Chapter 3.1: Observational studies — outcome regression"
type: source
tags: [slides, STA640, fan-li, duke, observational, outcome-regression, unconfoundedness, overlap, positivity, propensity-score, strong-ignorability, ATE, ATT, doubly-robust]
created: 2026-06-25
last_updated: 2026-12-28
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-25
audited_by: opus-confirming-audit-v1
cross_model_verified_by: codex(gpt-6)
cross_model_verified_on: 2026-12-28
sources: [li2024sta640causalinference]
citation_key: li2024sta640causalinference
study_design: textbook-chapter
paradigm: Rubin
estimand: ATE
url: https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html # not printed in the deck; not re-checked by cross-verify (no web access)
deck_chapter: "3.1"
deck_title: "Observational Studies - Outcome Regression"
deck_pages: 21
deck_authored: 2026-01-26 # not printed in the deck; creation date in the PDF metadata, not verified by cross-verify
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-28 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html)

# STA 640 — Chapter 3.1: Observational studies — outcome regression

## TL;DR

The first observational-studies deck makes the course's central pivot: in observational data the **assignment mechanism is neither known nor controlled**, so **confounding** is the obstacle between association and causation and identification must be *assumed*, not designed in. It states the two pillars of **strong ignorability** (Rosenbaum and Rubin, 1983): **unconfoundedness** $`\{Y(0), Y(1)\} \perp\!\!\!\perp Z \mid X`$ (no unmeasured confounders — untestable in most observational studies) and **overlap / positivity** $`0 < \Pr(Z = 1 \mid X) < 1`$ (every covariate value has both treated and control units — directly checkable, and "as important as unconfoundedness"). Under strong ignorability the counterfactual distribution is nonparametrically identified, $`\Pr(Y(z) \mid X) = \Pr(Y \mid X, Z = z)`$, giving two equivalent ATE formulae — an **outcome-model** form $`\mathbb{E}\{\mu_1(X) - \mu_0(X)\}`$ and an **inverse-probability-weighting** form $`\mathbb{E}\{ZY/e(X) - (1-Z)Y/(1-e(X))\}`$, with $`e(X)`$ the **propensity score**. These motivate three estimators: **outcome modeling / regression** (Rubin, 1979), **IPW** (Rosenbaum, 1987), and their combination, the **doubly-robust** estimator (Chapter 3.5). The deck develops the outcome-modeling route — fit $`\mu_z(X)`$, impute the missing potential outcomes, average — noting that with a linear model it reproduces the ANCOVA estimator of Chapter 2.2 but, **unlike in an RCT, is no longer consistent if the model is misspecified**. A toy heart-attack example with *complete lack of overlap* drives home the deck's thesis: regression "comes with a package" of assumptions and will silently extrapolate where the data carry no information, so **ensuring covariate overlap and balance — not fancier models — is the key distinction between a prediction task and a causal task**.

## Background

This is Chapter 3.1 of STA 640 (Fan Li, Duke), the first deck on **observational studies**, opening the second major block of the course after randomized experiments (Chapters 2.1–2.2).

**The observational setting (slide 2).** Unlike a randomized experiment, in an observational study we **do not control or know the assignment mechanism**. **Confounding** is therefore the main complication between association and causation, and measured *and unmeasured* confounders are usually **unbalanced** between treatment groups (in contrast to an RCT). Terminology: measured confounders are also called covariates, pre-treatment variables, or independent variables.

**Running example — Framingham Heart Study (slides 3–5).** One of the longest-running observational studies: three cohorts first recruited in the early 1950s, 1970s, and 2000s; over 15,000 participants with 5–60 years of follow-up, examined every 2–8 years; a pioneer of cardiovascular risk prediction. The deck's analysis uses a cross-sectional population from the **offspring cohort with a visit 6 (1995–1998)**: treatment = statin use at visit 6 vs. no statin; outcomes = CV death, myocardial infarction (MI), stroke, followed for roughly 10 years from visit 6; confounders = a long list of patient characteristics (sex, age, BMI, diabetes, histories of MI / PAD / stroke / atherosclerotic CVD, current smoking, systolic and diastolic blood pressure, blood-pressure medications, total / HDL cholesterol, triglycerides, fasting glucose). A covariate-balance plot (slide 5) shows the expected imbalance of observational data.

## Methods

For a teaching deck, this section captures the estimands and the outcome-modeling estimation route (Fan Li's notation: treatment $`Z`$, covariates $`X`$, outcome $`Y`$, propensity score $`e(X)`$, outcome model $`\mu_z(X)`$).

**Estimands (slides 6–7).**
- **CATE:** $`\tau(x) = \mathbb{E}[Y_i(1) - Y_i(0) \mid X_i = x]`$.
- **ATE:** $`\tau^{\text{ATE}} = \mathbb{E}[Y_i(1) - Y_i(0)]`$.
- **ATT / ATC:** $`\tau^{\text{ATT}} = \mathbb{E}[Y_i(1) - Y_i(0) \mid Z_i = 1]`$, $`\tau^{\text{ATC}} = \mathbb{E}[Y_i(1) - Y_i(0) \mid Z_i = 0]`$.
- **Binary outcomes — causal odds ratio:** $`\tau^{\text{OR}} = \dfrac{\Pr(Y_i(1) = 1)/\Pr(Y_i(1) = 0)}{\Pr(Y_i(0) = 1)/\Pr(Y_i(0) = 0)}`$.
- **Survival outcomes — causal hazard ratio** (Cox proportional-hazards model).

The difference estimands are linked by $`\tau^{\text{ATE}} = \Pr(Z = 1)\,\tau^{\text{ATT}} + \Pr(Z = 0)\,\tau^{\text{ATC}}`$. In randomized experiments ATE $`=`$ ATT $`=`$ ATC (the groups are comparable in expectation); **in observational studies the ATE usually differs from the ATT and ATC**, and the linear relation above does **not** hold for ratio estimands. Identifying any of them requires additional assumptions.

**Outcome-modeling estimation (slides 11–14).** Once strong ignorability gives the two identification formulae (see §Identification), the deck develops the **outcome-modeling (regression)** route: specify a regression model $`\mu_z(X)`$ for the (potential) outcome on treatment and covariates, fit it to the observed data, obtain fitted potential outcomes $`\hat{\mu}_z(X)`$ — i.e., **impute the missing potential outcomes** — and form any estimand from them. For the ATE, $`\hat{\tau}^{\text{reg}} = N^{-1}\sum_{i=1}^N \{\hat{\mu}_1(X_i) - \hat{\mu}_0(X_i)\}`$ (Rubin, 1979); the deck also gives the ATT estimator $`\hat{\tau}^{\text{ATT}} = \frac{1}{N_1}\sum_{i: Z_i = 1}\{Y_i - \hat{\mu}_0(X_i)\}`$ and the CATE estimator $`\hat{\tau}(x) = \hat{\mu}_1(x) - \hat{\mu}_0(x)`$.
- **Linear models (slide 14).** A common choice is the linear regression $`\mu_z(x) = \alpha_z + \beta_z X_i + \epsilon_{z,i}`$; fitting one model per arm is equivalent to adding an $`X{\cdot}Z`$ interaction (true only for *linear* models). The resulting outcome-modeling ATE estimator then has the **exact ANCOVA form** of Chapter 2.2, $`\hat{\tau}^{\text{ATE}} = \{\bar{Y}_1 - \hat{\beta}_1(\bar{X}_1 - \bar{X})\} - \{\bar{Y}_0 - \hat{\beta}_0(\bar{X}_0 - \bar{X})\}`$ (with $`\hat{\beta}_z`$ the OLS slope on the covariate $`X`$ in the arm-$`z`$ regression $`\mu_z(x)`$; slide 14 prints "coefficient of Z", but its model puts $`\beta_z`$ on $`X_i`$). The decisive contrast with an RCT: **here the estimator is *not* consistent if the linear model is misspecified** (the "model-free validity" that randomization ensures, Chapter 2.2, slide 36, is gone). Variance comes from the delta method or bootstrap; Bayesian posterior inference is automatic (later chapter).
- Beyond linear models, a wide range of frequentist, Bayesian, or machine-learning models can serve for $`\mu_z(X)`$; a key specification choice is **two separate arm-specific models vs. one unified model with a treatment indicator** — equivalent for linear models, but **not** for nonlinear ones; the choice is case dependent, and in a unified nonlinear model including treatment–covariate interactions is crucial (slide 18).

**Strategies to reduce model sensitivity (slide 19).** Two levers: **(1) design** — balance covariates (matching, weighting, often via propensity scores); **(2) analysis** — flexible models (semiparametric / power series; ML such as CART, random forests, boosting; Bayesian non-/semi-parametrics such as Gaussian processes, BART, Dirichlet-process mixtures). The best strategy uses **both jointly** (double-robust / "double learning"): balance covariates in the design stage, then fit flexible models in the analysis stage.

## Identification

This deck is where identification stops being free. With an unknown assignment mechanism, the ATE is identified only under two assumptions, jointly called **strong ignorability** (Rosenbaum and Rubin, 1983).

**Assumption 1 — Unconfoundedness / ignorability (slide 8).** $`\{Y_i(0), Y_i(1)\} \perp\!\!\!\perp Z_i \mid X_i`$, equivalently $`\Pr(Z_i \mid Y_i(0), Y_i(1), X_i) = \Pr(Z_i \mid X_i)`$: within subpopulations defined by the observed covariates, treatment is assigned as if at random. This **rules out unobserved confounders** (the "no unmeasured confounders" assumption); randomized experiments satisfy it by construction; it is **untestable** in most observational studies, though it can sometimes be indirectly probed and its violation assessed by sensitivity analysis.

**Assumption 2 — Overlap / positivity (slide 9).** *2a (overlap / positivity):* $`0 < \Pr(Z_i = 1 \mid X_i) < 1`$ for all $`X`$. *2b (strict overlap):* for some constant $`\eta \in (0, 0.5)`$, $`\eta < \Pr(Z_i = 1 \mid X_i) < 1 - \eta`$ for all $`X`$. The function $`e(x) = \Pr(Z_i = 1 \mid X_i = x)`$ is the **propensity score** (Rosenbaum and Rubin, 1983). Overlap means that at every covariate value there are both treated and control units; it matters **conceptually and operationally** (poor overlap inflates variance), and — unlike unconfoundedness — it can be **checked directly from the data**. Unconfoundedness and overlap together define **strong ignorability**.

**Overlap is underrated (slide 10).** Overlap is "as important as unconfoundedness" — both are needed for identification and estimation — yet practice usually emphasizes unconfoundedness and often takes overlap for granted or ignores it. A cautionary case is the "multiple causes" literature (Wang and Blei, 2019), which claims to bypass unconfoundedness with multiple treatments but implicitly (and unknowingly) violates overlap. With little overlap, reliable causal inference is practically impossible (extrapolation, large bias and variance). In high dimensions there is a curse of dimensionality (D'Amour et al., 2021, *J. Econometrics*): more covariates make unconfoundedness more plausible but overlap harder to satisfy.

**Nonparametric identification (slide 11).** Under strong ignorability, $`\Pr(Y_i(z) \mid X) = \Pr(Y_i \mid X, Z_i = z)`$ — the observed outcome distribution in arm $`Z = z`$ equals the potential-outcome distribution conditional on $`X`$ ("[i]f treatment and control groups have the same $`X`$: as if randomized"). This yields **two identification formulae for the ATE**:
```math
\tau^{\text{ATE}} = \mathbb{E}\{\mu_1(X) - \mu_0(X)\} = \mathbb{E}\left\{\frac{ZY}{e(X)} - \frac{(1 - Z)Y}{1 - e(X)}\right\}, \qquad \mu_z(X) = \mathbb{E}(Y_i(z) \mid X) = \mathbb{E}(Y_i \mid Z_i = z, X).
```

**Three estimation strategies (slide 12).** The two formulae motivate three estimators: (1) **outcome modeling / regression** (Rubin, 1979) $`\hat{\tau}^{\text{reg}} = N^{-1}\sum_i \{\hat{\mu}_1(X_i) - \hat{\mu}_0(X_i)\}`$; (2) **inverse probability weighting (IPW)** (Rosenbaum, 1987), in normalized (Hájek) form $`\hat{\tau}^{\text{ipw}} = \dfrac{\sum_i Z_i Y_i / \hat{e}(X_i)}{\sum_i Z_i / \hat{e}(X_i)} - \dfrac{\sum_i (1 - Z_i) Y_i / \{1 - \hat{e}(X_i)\}}{\sum_i (1 - Z_i) / \{1 - \hat{e}(X_i)\}}`$; and (3) the **doubly-robust (DR)** estimator (Chapter 3.5) that augments one by the other, $`\hat{\tau}^{\text{dr}} = \hat{\tau}^{\text{reg}} + N^{-1}\sum_i \{Z_i R_i / \hat{e}(X_i) - (1 - Z_i) R_i / (1 - \hat{e}(X_i))\}`$, where $`R_i = Y_i - \hat{\mu}_{Z_i}(X_i)`$ is the outcome-model residual (the slide prints $`\tau^{\text{reg}}`$ and $`\mu_{Z_i}`$ in these two expressions without hats).

## Results

The deck has no original empirical results; the Framingham example is descriptive (§Background) and the methods are illustrated by one conceptual toy example.

**Toy example — overlap failure (slides 15–17).** Population: patients with a heart attack; treatment $`Z`$ = surgery (1) vs. medical (0); outcome $`Y`$ = prognosis after 1 month; a single covariate $`X`$ = severity (0 = severe, 1 = mild-average), with all other covariates matched between groups. *In the observed sample, every patient with $`X = 0`$ received $`Z = 1`$, and every patient with $`X = 1`$ received* $`Z = 0`$ — a **complete lack of overlap** ($`X \cdot Z = 0`$ for all units). One might naively fit a no-interaction linear regression $`Y \sim Z + X`$ and read the OLS coefficient of $`Z`$ as the "treatment effect," then predict the prognosis of a new patient. But: the no-interaction model **implicitly assumes an additive (homogeneous) effect**; with no overlap there is *no information in the data to estimate an interaction* even if one were included; and regression itself does not register the lack of overlap — it **extrapolates on an untestable homogeneity assumption** to deliver a most-likely-wrong point prediction (e.g., for a hypothetical $`(Z=1, X=1)`$ or $`(Z=0, X=0)`$ patient). Take-home: *a regression (or any model) comes with a package — you must know and acknowledge the assumptions, explicit or implicit, that come with it.*

## Figures

> The pictures from the slides and labs of this lecture course are not shown in this public edition, because they are teaching material of the course and carry no open licence that we found. The captions are kept, and the originals can be seen through the [course page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html).

This deck's only data figure is the Framingham covariate-balance visualization (slide 5), pedagogically illustrating the imbalance of observational data; the conceptual content (which confounders, that imbalance is expected) is captured under §Background. The toy example (slides 15–17) has no figure (text and one displayed regression equation, slide 16) and is rendered in prose under §Results.

### Slide 2
*STA 640, Chapter 3.1, slide 2. Slide title: "Observational Studies".* (figure not shown)

### Slide 5
*STA 640, Chapter 3.1, slide 5. Slide title: "Visualize Covariate Balance in Framingham Study".* (figure not shown)

## Limitations

The deck is built around the limitations of the regression route.

- **No consistency under misspecification.** Unlike the randomized case, the outcome-modeling estimator is **not consistent if the (linear) model is wrong** (slide 14) — the loss of "model-free validity" (the phrase of Chapter 2.2, slide 36) is the price of an unknown assignment mechanism.
- **Models cannot manufacture overlap (slides 17–18, 20).** No model solves the **fundamental problem of causal inference** — the structural missing data of "at least half" of the potential outcomes; where covariate overlap is poor, model-based results lean on **extrapolation** and become highly sensitive to specification. Over-reliance on the outcome model can **obscure the crucial role of overlap and balance**.
- **Untestable assignment.** Because the true dependence of assignment on covariates is unknown, results are sensitive to model and a priori assumptions (slide 18); unconfoundedness itself is untestable in most observational studies (slide 8).
- **Prediction vs. causal task.** The deck's framing: ensuring covariate overlap and balance is "the key distinction between prediction and causal tasks" (slide 20) — a well-fitting predictive model is not the same as a credible causal estimate.

## Connections

Companion vault pages already present:

- [src-li-2024-sta640-ch02-2-rct-covariate-adjustment](src-li-2024-sta640-ch02-2-rct-covariate-adjustment.md) — the immediately preceding deck: the ANCOVA estimator reappears here as the linear outcome-model estimator, but now *without* the randomization guarantee of consistency under misspecification.
- [src-li-2024-sta640-ch02-1-rct-fisher-neyman](src-li-2024-sta640-ch02-1-rct-fisher-neyman.md) — the design-based benchmark this deck departs from (known mechanism → identification by design).
- [src-li-2024-sta640-ch01-introduction](src-li-2024-sta640-ch01-introduction.md) — Chapter 1 introduced unconfoundedness / ignorability and the propensity score; this deck formalizes them as the observational identification assumptions.
- [src-hernan-2020-what-if-ch3-observational-studies](src-hernan-2020-what-if-ch3-observational-studies.md) — the direct *What If* counterpart: STA 640's strong ignorability (joint unconfoundedness + overlap) corresponds to *full* conditional exchangeability + positivity; *What If* (Ch 3, p. 28 sidebar) reports exchangeability + positivity as weak ignorability.
- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) — confounding as the central obstacle the deck opens with.
- [src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores](src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores.md) — the methods counterpart: outcome regression and the propensity score, the bases of the two estimation strategies of this deck.
- [src-petersen-2010-positivity-assumption-violations](src-petersen-2010-positivity-assumption-violations.md) — a dedicated treatment of the overlap / positivity assumption (Assumption 2) that the deck stresses is underrated.
- [ip-weighting](../methods/ip-weighting.md) — the IPW estimator $`\hat{\tau}^{\text{ipw}}`$ (Rosenbaum, 1987) introduced here as the counterpart of the second identification formula.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) — the conditional-exchangeability assumption of which this deck's unconfoundedness is the Rubin-side formulation.

Forward-references in prose:

- The next STA 640 decks develop the estimators this one previews: Chapter 3.2 (propensity score), 3.4 (PS weighting; the IPW form here), and 3.5 (doubly-robust estimation, named explicitly on slide 12). The flexible-model menu (slide 19) is revisited in the heterogeneous-treatment-effects chapter (4.x).

## Common confusions

Per CLAUDE.md § Disambiguation Dictionary (Tier 1 Q4):

- **Conditional exchangeability vs no unmeasured confounding** — the deck uses "unconfoundedness", "ignorability", and "no unmeasured confounders" for the same Assumption 1; these correspond to *What If*'s conditional exchangeability. They are the substantive identifying condition, distinct from its many surface names.
- **ATE vs ATT** — pivotally, the deck shows (slide 7) that in observational studies ATE, ATT, and ATC *generally differ* (unlike in an RCT), linked by $`\tau^{\text{ATE}} = \Pr(Z=1)\tau^{\text{ATT}} + \Pr(Z=0)\tau^{\text{ATC}}`$ — a relation that does **not** extend to ratio estimands.
- **Identification vs estimation** — the deck cleanly separates *identifying* the ATE (the two formulae under strong ignorability) from *estimating* it (outcome modeling, IPW, DR); the same identified estimand admits multiple estimators.
- **Identifiability vs identifying assumption** — strong ignorability is the *identifying assumption*; the resulting nonparametric formula is the *identifiability* result. Without the assumption the estimand is not identified, however well a model fits.

Deck-internal confusions worth flagging:

- **Unconfoundedness vs overlap** — two *separate* components of strong ignorability: unconfoundedness is about *which* covariates are sufficient (untestable in most observational studies), overlap is about whether both arms are *populated* at each covariate value (checkable). The deck warns that overlap is often taken for granted or ignored (slide 10).
- **Prediction model vs causal estimate** — with little overlap between the groups, reliable causal inference is practically impossible (slide 10); covariate overlap/balance, not model fit, is what separates the two tasks (slide 20).
- **Separate arm models vs one model with a treatment indicator** — equivalent under a linear model (becomes an $`XZ`$ interaction), but *not* equivalent for nonlinear models; in a unified nonlinear model including treatment–covariate interactions is crucial (slide 18).

## Quotes

> "Regression (or any model) comes with a package, you need to know and acknowledge what assumptions—explicit or implicit—come with that model." (slide 17, the toy-example take-home message)

> "Ensuring covariate overlap and balance is the key for outcome modeling in causal inference — the key distinction between prediction and causal tasks." (slide 20)

## Open Questions

- **Slide-14 "coefficient of $`Z`$" typo (corrected to $`X`$, deck wording flagged)** — slide 14 labels $`\hat{\beta}_z`$ as "the OLS estimate of the coefficient of **$`Z`$** in the regression $`\mu_z(x)`$", but the model is $`\mu_z(x) = \alpha_z + \beta_z X_i + \epsilon_{z,i}`$, in which $`\beta_z`$ multiplies the **covariate $`X_i`$** (a per-arm regression contains no $`Z`$ term). The parallel Chapter 2.2 slide (26) correctly says "coefficient of $`X`$." This page uses the mathematically correct "coefficient of the covariate $`X`$"; the deck's literal wording is recorded here as an unambiguous same-symbol typo (cf. the Chapter 1 "Hollaran" → "Halloran" handling), to resolve only if judged otherwise.
- **Heckman, Ichimura and Todd (1997) uncited in body** — listed in the reference list (slide 21) but not visibly cited in the lecture body (likely background for the matching/weighting and overlap discussion). Noted for completeness.
- **Estimand field** — set to `ATE` (the deck's spine and the target of all three estimators); ATT/ATC/CATE/OR/HR are presented as the estimand menu, with ATE the worked case, so a scalar `estimand: ATE` is retained (cf. the Chapter 1 precedent).

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

