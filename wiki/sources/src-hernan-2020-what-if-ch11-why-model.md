---
title: "What If — Chapter 11: Why model?"
type: source
tags: [textbook, hernan-robins, what-if, ch11, statistical-modeling, parametric, nonparametric, smoothing, bias-variance, conditional-mean, regression]
created: 2026-05-12
last_updated: 2026-06-21
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-09
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources: [hernan2020causalinferencewhat]
citation_key: hernan2020causalinferencewhat
study_design: textbook-chapter
paradigm: hybrid
estimand: ATE
url: https://miguelhernan.org/whatifbook
chapter_pages: "153-162"
chapter_pdf_pages: "162-171"
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://miguelhernan.org/whatifbook)

# What If — Chapter 11: Why model?

## TL;DR

Chapter 11 is the methodological bridge between Part I (nonparametric estimators for hypothetical infinite populations) and Part II (parametric model-based estimators for finite samples). It uses a 16-person HIV/CD4 vignette to motivate why models are needed: when treatment $`A`$ is fine-grained (e.g., dose 0–100 mg/day), there are values of $`a`$ that no individual received, and the nonparametric treatment-specific sample average is undefined for those values. A **parametric conditional mean model** (e.g., linear $`E[Y|A] = \theta_0 + \theta_1 A`$) is "an a priori restriction on the joint distribution of the data" (Robins, Greenland 1986) that **borrows information** across individuals to estimate the unknown $`E[Y|A=a]`$ — at the cost of bias if the restriction is wrong. The chapter develops three core concepts: (1) **saturated models** (parameter count = unknown-quantity count → no restriction, no smoothing); (2) **smoothing** as the consequence of borrowing information from individuals with $`A \neq a`$; (3) the **bias-variance trade-off** (fewer parameters → smoother → more efficient but more biased if misspecified). It briefly distinguishes **identifiability assumptions** (parameter as a unique function of the population data) from **modeling assumptions** (additional restrictions needed because data are finite) — a sidebar concept that anchors Part II's entire structure. Causal considerations are explicitly paused; Chapter 12 resumes them.

## Background

Chapter 11 opens Part II of *Causal Inference: What If*. It declares an explicit deviation from Part I's framing: "we will not view these individuals as representatives of 1 billion individuals identical to them. Rather, these are just 16 individuals randomly sampled from a large, possibly hypothetical super-population." This is the conceptual move from **identification under infinite data** (Part I's program) to **estimation under finite samples** (Part II's program), and the chapter is explicit that "we will take a break from causal considerations until the next chapter." The 16-individual HIV / antiretroviral / CD4-cell-count vignette is the running example; the chapter introduces a new HIV/CD4 dataset (distinct from Part I's hypothetical examples) and foregrounds finite-sample considerations.

**Paradigm note (low confidence — see frontmatter)**: Ch 11 is **statistical-modeling pedagogy**, not a causal-inference chapter in the Rubin / Pearl / Robins sense. The chapter's substance — parametric vs nonparametric estimation, OLS, saturated models, smoothing, bias-variance trade-off, conditional mean models, Fisher consistency, kernel regression, GAMs — is **paradigm-agnostic** standard regression theory. The page is tagged `paradigm: hybrid` rather than a single paradigm because (a) the chapter's framing carries distinct Robins-school markers — the model definition is attributed verbatim to Robins, Greenland (1986) ("a model is defined by an a priori mathematical restriction on the possible states of nature"); the **identifiability assumptions vs modeling assumptions** sidebar distinction (§11.3 margin) is a canonical Robins-school methodological move — but (b) the chapter also cites Fisher (1922) for consistency, references frequentist / Bayesian inference (Fine Point 11.2), McCullagh–Nelder (1989) and McCulloch–Searle–Neuhaus (2008) for conditional mean models, Liang–Zeger (1986) for GEE, and Hastie–Tibshirani (1990) for GAMs — none of these are Rubin / Pearl / Robins paradigm citations. The five-question mantra hard gate (CLAUDE.md § Workflow) caps `confidence_in_my_understanding` at `low` because (i) the chapter has **no paradigm-specific causal apparatus**, (ii) the `hybrid` tag is itself a judgment call for a paradigm-agnostic chapter, and (iii) the `chapter-manifest.yaml` tagged this chapter `hybrid` tentatively 2026-05-03 with disclaimer "initial inference only." Consistent with the Gate #1 / Gate #2 deferral pattern, paradigm classification for this page is best resolved by a vault-wide convention in Phase 1 review.

**Estimand note (low confidence)**: The chapter's primary worked quantity is the **conditional population mean** $`E[Y|A=a]`$ — *not* a causal estimand. Ch 11 deliberately suspends causal interpretation ("This chapter is not about making causal inferences. Our current goal is simply to motivate the need for models when trying to estimate population quantities like the mean $`E[Y|A=a]`$, irrespective of whether the estimates do or do not have a causal interpretation"). The vault `estimand` enum (CLAUDE.md §Schema: `ATE / ATT / CATE / LATE / ITT / per-protocol / NDE / NIE / CDE / TCE`) has no slot for "non-causal conditional mean"; the page is tagged `estimand: ATE` as a forward-compatibility placeholder because Part II's parametric estimators (developed in Chapters 12 onward) ultimately target the ATE family of causal estimands using the machinery this chapter introduces. The mapping is a deliberate vault-enum stretch (same pattern flagged in ch2 R2-Mn3/Mn5 and ch3 R2-Mn1 audits), hedged via `confidence_in_my_understanding: low` and this note. Forward to Phase 1 review for vault-enum scale / non-causal-target dimension extension.

## Methods

Ch 11 is methodological pedagogy on estimators; the substance is the apparatus itself.

**Setup and notation**:
- **Target population**: large, possibly hypothetical super-population from which the 16 study individuals are randomly sampled. Estimand: unknown population parameter $`E[Y|A=a]`$.
- $`A`$ — treatment variable, scoped at three resolutions across the chapter's three figures: dichotomous ($`A \in \{0, 1\}`$, Figure 11.1), polytomous ($`A \in \{1, 2, 3, 4\}`$, Figure 11.2), continuous-dose ($`A`$ integer 0–100, Figure 11.3).
- $`Y`$ — continuous outcome (CD4 cell count, cells/mm³).
- $`\hat{E}[Y|A=a]`$ — estimator (a function of the data); the chapter contrasts the **sample average among those with $`A = a`$** (a consistent estimator) with **the first observed value with $`A = a`$** (not consistent).
- $`\hat{\theta}_0, \hat{\theta}_1`$ — estimates of parameters from a model.

**§11.1 Data cannot speak for themselves**: A consistent estimator (chapter cross-references Ch 10's rigorous definition) is one where "the larger the sample size, the closer the estimate to the population value." The treatment-specific sample average is consistent for $`E[Y|A=a]`$ when the cell $`\{A = a\}`$ is non-empty. With 16 individuals and treatment levels at 2 / 4 / 101 distinct values, the cell counts decrease and 95% CIs widen as the number of categories increases. For continuous-dose $`A`$ (Figure 11.3), there are values of $`a`$ (e.g., $`a = 90`$) that no individual received → the sample-average estimator is **undefined** for those values. "If treatment $`A`$ were a truly continuous variable, then the sample average would be undefined for nearly all treatment levels." This motivates the need to supplement the data with a model.

**§11.2 Parametric estimators of the conditional mean**: A **parametric conditional mean model** is an a priori restriction on the shape of $`E[Y|A]`$ in terms of a **finite number of parameters**. The chapter develops the linear model
```math
E[Y|A] = \theta_0 + \theta_1 A
```
with parameters $`\theta_0`$ (intercept) and $`\theta_1`$ (slope). **Ordinary least squares (OLS)** minimizes the sum of squared residuals $`\sum_{i=1}^{16}(Y_i - \theta_0 - \theta_1 A_i)^2`$ and yields exactly unbiased estimates of $`\theta_0`$ and $`\theta_1`$ (under standard regression assumptions). For Figure 11.3's continuous-dose data: $`\hat{\theta}_0 = 24.55`$, $`\hat{\theta}_1 = 2.14`$; predicted $`\hat{E}[Y|A = 90] = 24.55 + 90 \times 2.14 = 216.9`$ (Wald 95% CI: 172.1, 261.6, under homoscedasticity). The crucial conceptual move: "the mean of $`Y`$ in the group $`A = a`$ … is estimated by **borrowing information** from individuals who have values of treatment $`A`$ not equal to $`a`$."

**Model definition**: the main text (§11.2, p.155) states "a model is defined by an a priori restriction on the joint distribution of the data." A sidebar (§11.3, p.156) offers a related formulation attributed to Robins, Greenland (1986): "an a priori mathematical restriction on the possible states of nature." The linear model restricts the conditional mean function $`E[Y|A]`$ to a straight line; the restriction encodes — for example — that the mean of $`Y`$ for $`A = 90`$ must lie between the means for $`A = 80`$ and $`A = 100`$. The trade-off: "this is not a free lunch. When using a parametric model, the inferences are correct only if the restrictions encoded in the model are correct, i.e. if the model is correctly specified."

**§11.3 Nonparametric estimators of the conditional mean** (with Fine Point 11.1 on Fisher consistency): A **nonparametric estimator** of the conditional mean function produces estimates from the data "without any a priori restrictions on the conditional mean function." The treatment-specific sample average is nonparametric in this sense — it imposes no model on the shape of $`E[Y|A]`$. **Saturated models** are the formal equivalent: "the model is saturated whenever the number of parameters in a conditional mean model is equal to the number of unknown conditional means in the population." With dichotomous $`A`$, the linear model $`E[Y|A] = \theta_0 + \theta_1 A`$ has 2 parameters and 2 unknown means ($`E[Y|A=0]`$ and $`E[Y|A=1]`$) → saturated → no restriction → model-based estimates equal sample averages exactly ($`\hat{\theta}_0 = 67.5`$, $`\hat{\theta}_1 = 78.75`$, so $`\hat{E}[Y|A=0] = 67.5`$ and $`\hat{E}[Y|A=1] = 146.25`$, matching the §11.1 sample averages). With continuous $`A`$ (0–100), the linear model has 2 parameters but estimates 101 quantities → parsimonious but heavily restricted. Fine Point 11.1 clarifies the chapter's "nonparametric" terminology corresponds to **Fisher-consistent** estimators (Fisher 1922) — estimators that, applied to the entire population, yield the true value. The chapter notes that the broader statistics literature sometimes uses "nonparametric" for estimators with very weak (but non-zero) restrictions, such as kernel regression — covered in Technical Point 11.1.

**Identifiability vs modeling assumptions** (sidebar margin, §11.3): A canonical Robins-school methodological distinction:
- **Identifiability assumptions** — the assumptions needed to compute the parameter even with an infinite amount of data; they make the parameter a unique function of the joint distribution of the observed data.
- **Modeling assumptions** — the additional assumptions needed to *estimate* the parameter because data are finite; they encode shape restrictions a finite dataset cannot rule out.

This distinction is load-bearing for the rest of Part II: Part I established identifiability conditions (exchangeability, positivity, consistency); Part II adds modeling assumptions (functional form, link function, parametric family). Misspecified models violate the latter, not the former.

**§11.4 Smoothing**: Adding parameters (e.g., extending to $`E[Y|A] = \theta_0 + \theta_1 A + \theta_2 A^2`$, still called "linear" because the model is linear in parameters) makes the conditional mean curve more "wiggly" — more inflection points. The 3-parameter quadratic model fitted to Figure 11.3 yields $`\hat{\theta}_0 = -7.41`$, $`\hat{\theta}_1 = 4.11`$, $`\hat{\theta}_2 = -0.02`$; predicted $`\hat{E}[Y|A=90] = -7.41 + 90 \times 4.11 + 90 \times 90 \times (-0.02) = 197.1`$ (Wald 95% CI: 142.8, 251.5). Operational characterization: "the fewer parameters in the model, the smoother the prediction (response) surface will be." Smoothing arises mechanically from borrowing information across individuals: the 2-parameter linear model borrows from all 16; a 16-parameter saturated model borrows from none (at sampled values of $`A`$). Intermediate degrees of smoothing are achievable via intermediate parameter counts or **window restrictions** (e.g., fit the 2-parameter model on individuals with $`A \in [80, 100]`$ only — a local-regression style approach).

**§11.5 The bias-variance trade-off** (with Fine Point 11.2 on frequentist vs Bayesian intervals): The chapter compares the 2-parameter linear estimate $`\hat{E}[Y|A=90] = 216.9`$ (95% CI: 172.1, 261.6) with the 3-parameter quadratic estimate $`\hat{E}[Y|A=90] = 197.1`$ (95% CI: 142.8, 251.5). The trade-off:
- Larger parameter count → less smooth → fewer restrictions → less bias from model misspecification (the 3-parameter model is correct whether the truth is linear or parabolic; the 2-parameter is correct only if linear).
- Larger parameter count → wider CIs (more variance) per point estimate.
- "When the estimate $`\hat{E}[Y|A=90]`$ based on the 2-parameter model is biased, the standard (nominal) 95% confidence interval is not calibrated, i.e., it does not cover the true parameter $`E[Y|A=90]`$ 95% of the time."

Fine Point 11.2 clarifies that in **simple, low-dimensional parametric models with large samples**, 95% Bayesian credible intervals coincide with 95% frequentist confidence intervals (data swamps prior); in **high-dimensional or nonparametric models**, they diverge (a Bayesian 95% credible interval may trap the estimand much less than 95% of the time; the prior can pull the credible interval center away from true parameter values).

**Technical Point 11.1 — taxonomy of commonly used models**: Linear conditional mean models $`E[Y|X] = \sum_{i=0}^{p} \theta_i X_i`$ are a subset of the **larger class of conditional mean models** (McCullagh and Nelder 1989; McCulloch, Searle, and Neuhaus 2008) characterized by two components: (a) a linear predictor $`\sum_{i=0}^{p} \theta_i X_i`$ and (b) a **link function** $`g(\cdot)`$ such that $`g\{E[Y|X]\} = \sum_{i=0}^{p} \theta_i X_i`$. Standard link choices:
- **Identity link** ($`g(u) = u`$): $`E[Y|X] = \sum \theta_i X_i`$ (standard linear regression).
- **Log link** ($`g(u) = \log u`$): $`\log E[Y|X] = \sum \theta_i X_i`$, $`E[Y|X] = \exp(\sum \theta_i X_i)`$; used for strictly-positive outcomes (counts, incidence-rate numerators).
- **Logit link** ($`g(u) = \log\{u / (1-u)\}`$): $`\text{logit}\, E[Y|X] = \sum \theta_i X_i`$, $`E[Y|X] = \text{expit}(\sum \theta_i X_i)`$; used for dichotomous outcomes. **Logistic regression models** use this link and are widely used in subsequent chapters of the book.

For canonical links, $`\theta`$ is consistently estimated by maximum likelihood under appropriate working models (normal / Poisson / logistic). The chapter also mentions **GEE models** (Liang and Zeger 1986) for repeated measures, **kernel regression** ($`\hat{E}[Y|X=x] = \sum w_h(x - X_i)Y_i / \sum w_h(x - X_i)`$ with kernel function $`w_h`$ peaked at 0 and bandwidth $`h`$), and **generalized additive models (GAMs)** (Hastie and Tibshirani 1990) which replace the linear predictor by a sum of smooth functions $`\sum f_i(X_i)`$, fitted iteratively via backfitting.

**Two senses of "nonparametric" in the text** (Technical Point 11.1 clarification): Earlier sections use "nonparametric" for **Fisher-consistent saturated** estimators (no information borrowing — only individuals with $`X = x`$ exactly are used). Technical Point 11.1 acknowledges the statistics literature also uses "nonparametric" for **weak-restriction smoothers** (kernel regression / GAMs) that borrow only from $`X`$ near $`x`$. Both senses appear in the book; context disambiguates.

## Identification

Ch 11 is **not an identification chapter**; it presupposes that the target estimand $`E[Y|A=a]`$ is well-defined and focuses purely on the estimation problem. The chapter's only nod to identification is the sidebar margin note distinguishing identifiability assumptions from modeling assumptions (§11.3). For ch11's parametric estimation, the implicit conditions are:

1. **Target estimand is well-defined and the parameter equals a unique function of the population distribution** — i.e., **identifiability assumptions hold** (treated as given in this chapter; the chapter's exchangeability sidebar in §11.1 — "Under exchangeability of the treated and the untreated, the difference 146.25 − 67.50 would be interpreted as an estimate of the average causal effect" — is the only causal-identification gesture, and the chapter immediately walks back from it: "this chapter is not about making causal inferences").
2. **Correctly-specified parametric model** (modeling assumption proper) — when using a parametric estimator, "the inferences are correct only if the restrictions encoded in the model are correct." This is the load-bearing assumption Ch 11 introduces and that Part II's chapters will repeatedly stress-test via sensitivity analyses.
3. **Standard regression assumptions for OLS validity** — independent residuals; finite second moments. The Wald 95% confidence intervals quoted in the chapter assume **homoscedasticity** (residual variance constant in $`A`$); this is stated explicitly in the sidebar (§11.2 right margin).

Punted to subsequent chapters: realistic deviations (loss to follow-up, time-varying covariates, multiple versions of treatment, mis-measurement) → Part II chapters in topic order; **causal interpretation of model-based estimates** → Chapter 12 ("we will take a break from causal considerations until the next chapter").

## Results

A textbook chapter has no original empirical results in the methods-paper sense; the chapter uses three illustrative figures and one HIV/CD4 vignette to motivate concepts. Verbatim numbers below.

**Figure 11.1 — dichotomous treatment**: 16 individuals, $`A \in \{0, 1\}`$; 8 treated ($`A = 1`$), 8 untreated ($`A = 0`$).
- Sample average outcome among $`A = 1`$: 146.25 CD4 cells/mm³.
- Sample average outcome among $`A = 0`$: 67.50 CD4 cells/mm³.
- Under exchangeability (NOT asserted in this chapter — only mentioned in a hypothetical-frame sidebar), the difference 146.25 − 67.50 = 78.75 would be interpreted as an average causal effect estimate. The chapter does **not** make this causal claim; the numbers are presented purely as conditional-mean estimates.

**Figure 11.2 — polytomous treatment** (4 levels): $`A \in \{1, 2, 3, 4\}`$; 4 individuals per level.
- Sample-average outcomes: 70.0, 80.0, 117.5, 195.0 for $`A = 1, 2, 3, 4`$ respectively.
- Per-category 95% confidence intervals are wider than in Figure 11.1 because per-category $`n`$ has dropped from 8 to 4.

**Figure 11.3 — continuous-dose treatment** (integer 0–100): 16 individuals with widely-spaced doses.
- Many treatment doses (e.g., $`A = 90`$) have **zero individuals** in the sample → the treatment-specific sample-average estimator is undefined for those values.
- **Linear OLS fit (Figure 11.4)**: $`\hat{\theta}_0 = 24.55`$, $`\hat{\theta}_1 = 2.14`$. Predicted $`\hat{E}[Y|A=90] = 24.55 + 90 \times 2.14 = 216.9`$. Wald 95% CIs under homoscedasticity: $`\hat{\theta}_0 \in (-21.2, 70.3)`$; $`\hat{\theta}_1 \in (1.28, 2.99)`$; $`\hat{E}[Y|A=90] \in (172.1, 261.6)`$.
- **Quadratic OLS fit (Figure 11.5)**: $`\hat{\theta}_0 = -7.41`$, $`\hat{\theta}_1 = 4.11`$, $`\hat{\theta}_2 = -0.02`$. Predicted $`\hat{E}[Y|A=90] = -7.41 + 90 \times 4.11 + 90 \times 90 \times (-0.02) = 197.1`$. Wald 95% CI under homoscedasticity: $`\hat{E}[Y|A=90] \in (142.8, 251.5)`$.

**Saturated-model demonstration (§11.3 dichotomous-$`A`$ case)**: Linear OLS on Figure 11.1's dichotomous data gives $`\hat{\theta}_0 = 67.5`$ and $`\hat{\theta}_1 = 78.75`$, so $`\hat{E}[Y|A=0] = 67.5`$ and $`\hat{E}[Y|A=1] = 67.5 + 78.75 = 146.25`$. These exactly match the §11.1 sample averages — confirming that with dichotomous $`A`$, the 2-parameter linear model is saturated (2 parameters, 2 unknown means) and imposes no restriction.

## Figures

### Figure 11.1 (page 2)
*[Figure omitted from the reader edition; see the original source.]* Figure 11.1
*Figure 11.1. Source: Hernán & Robins (2020), What If Ch11 Why Model, p.154.*

### Figure 11.2 (page 2)
*[Figure omitted from the reader edition; see the original source.]* Figure 11.2
*Figure 11.2. Source: Hernán & Robins (2020), What If Ch11 Why Model, p.154.*

### Figure 11.3 (page 2)
*[Figure omitted from the reader edition; see the original source.]* Figure 11.3
*Figure 11.3. Source: Hernán & Robins (2020), What If Ch11 Why Model, p.154.*

### Figure 11.4 (page 3)
*[Figure omitted from the reader edition; see the original source.]* Figure 11.4
*Figure 11.4. Source: Hernán & Robins (2020), What If Ch11 Why Model, p.155.*

### Figure 11.5 (page 6)
*[Figure omitted from the reader edition; see the original source.]* Figure 11.5
*Figure 11.5. Source: Hernán & Robins (2020), What If Ch11 Why Model, p.158.*

## Limitations

Ch 11 is explicit about the limits of its framework.

- **Bias from model misspecification (§11.2, §11.5)**: "When using a parametric model, the inferences are correct only if the restrictions encoded in the model are correct." Parametric models are "rarely, if ever, perfectly specified, [so] a certain degree of model misspecification is almost always expected." Part II will assume correctly specified models throughout for tractability, but this is "an unrealistic assumption" — sensitivity analyses are recommended in practice.
- **Bias-variance trade-off has no automatic optimum (§11.5)**: "Though some formal procedures exist to aid these decisions, in practice many investigators decide which model to use based on criteria like tradition, interpretability of the parameters, and software availability." The chapter does not recommend a specific selection procedure — it surfaces the trade-off and leaves the choice to the analyst.
- **Saturated models bypass modeling assumptions but not data-coverage limits (§11.3)**: For categorical $`A`$ where every level has at least one individual, the saturated model coincides with the sample average → no modeling assumption needed. But this fails when the data don't cover all $`A`$ values (continuous case, sparse polytomous case) — the saturated approach is undefined and modeling is unavoidable.
- **Bayesian-frequentist coincidence breaks in high dimensions (Fine Point 11.2)**: "In high-dimensional or nonparametric models, a Bayesian 95% credible interval may not be a 95% confidence interval as it may trap the estimand much less than 95% of the time." Prior selection becomes consequential in high-dimensional settings.
- **Causal interpretation deferred (chapter intro + §11.1)**: The chapter explicitly suspends causal considerations. The figures' numerical contrasts are not causal effect estimates within this chapter; their causal interpretation requires the identification assumptions of Part I, which are reactivated in Chapter 12 onward.
- **Two non-equivalent meanings of "nonparametric" coexist in the book (Technical Point 11.1)**: The chapter's main-text "nonparametric" (Fisher-consistent saturated) and the broader statistics literature's "nonparametric" (kernel regression / GAMs / weak-restriction smoothers) are not the same concept. Reader must track which sense applies in context — a documented source of confusion.

## Connections

Companion vault pages already present:

- [src-hernan-2020-what-if-ch1-a-definition-of-causal-effect](src-hernan-2020-what-if-ch1-a-definition-of-causal-effect.md) — defines $`Y^a`$ and the population-level average causal effect; Ch 11's "we have been estimating the conditional mean E[Y|A=a] without yet asserting causal interpretation" position presupposes Ch 1's separation between association and causation.
- [src-hernan-2020-what-if-ch2-randomized-experiments](src-hernan-2020-what-if-ch2-randomized-experiments.md) (extends) — Ch 2's standardization and IP weighting are nonparametric estimators in the Ch 11 sense (saturated, no a priori restrictions). Ch 11 acknowledges this explicitly: "All methods for causal inference that we described in Part I of this book — standardization, IP weighting, stratification, matching — were based on nonparametric estimators of population quantities under a saturated model." `|extends` is the v1.2 typed-verb convention proposed Phase 1 candidate for textbook-chapter conceptual progression (per ch3 Gate #2 Item ③ deferral); if not adopted, drop to plain `[[...]]`.
- [src-hernan-2020-what-if-ch3-observational-studies](src-hernan-2020-what-if-ch3-observational-studies.md) (extends) — Ch 3 punts realistic deviations + finite-data modeling to "Part II." Ch 11 IS that bridge. Ch 11's identifiability-vs-modeling assumptions sidebar makes explicit the boundary Ch 3 implicitly drew.
- [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) — Ch 12 is the chapter the running "we will take a break from causal considerations until the next chapter" promise refers to. Ch 12 picks up parametric IPW (logistic propensity score models) using the link-function machinery introduced here in Technical Point 11.1.
- [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md) — the parametric g-formula uses linear and logistic conditional mean models for outcome regression. Ch 13's mechanics are direct applications of Ch 11's apparatus.

Forward-references in prose (target pages not yet ingested):

- **Conditional mean model**: future `wiki/methods/conditional-mean-model.md` (or a sub-section of a "parametric estimators" page) should anchor on §11.2 + Technical Point 11.1's link-function taxonomy.
- **Saturated model**: future `wiki/concepts/saturated-model.md` should anchor on §11.3 + the dichotomous-A worked example.
- **Bias-variance trade-off**: future `wiki/concepts/bias-variance-tradeoff.md` should anchor on §11.5 + the 2-vs-3-parameter Figure 11.3 comparison.
- **Linear and logistic regression as canonical link functions**: future `wiki/methods/linear-regression.md` and `wiki/methods/logistic-regression.md` should anchor on Technical Point 11.1.
- **Kernel regression / GAMs**: future `wiki/methods/kernel-regression.md` and `wiki/methods/generalized-additive-models.md` should anchor on Technical Point 11.1.
- **Identifiability vs identifying assumption (Dictionary candidate)**: future row in CLAUDE.md § Disambiguation Dictionary should anchor on §11.3 margin sidebar + Ch 3 Fine Point 3.1 (cross-chapter consolidation; this is one of the STRONG Dictionary candidates surfaced in ch3 R3 — see `_meta/ingest-pipeline/dictionary-proposals.md`).
- **Modeling assumptions (general)**: future `wiki/concepts/modeling-assumptions.md` should distinguish from identifiability assumptions per §11.3 sidebar.
- **Fisher consistency**: future `wiki/concepts/fisher-consistency.md` (or as a sub-section of `wiki/concepts/consistency.md`, distinct from Ch 3's *causal* consistency) should anchor on Fine Point 11.1 (Fisher 1922).
- **Frequentist vs Bayesian inference**: future row in CLAUDE.md § Disambiguation Dictionary (or `wiki/concepts/frequentist-vs-bayesian.md`) should anchor on Fine Point 11.2.

## Common confusions

Related distinctions:

- **Disambig row 1 (Conditional exchangeability (Hernán-Robins) vs No unmeasured confounding (Rubin))** — Ch 11 references exchangeability only in passing in §11.1 ("Under exchangeability of the treated and the untreated, the difference 146.25 − 67.50 would be interpreted as an estimate of the average causal effect") to frame the dichotomous-$`A`$ vignette; it does not develop the assumption. Cross-reference to Ch 3 §3.2 for the canonical formalization.
- **No other Disambig rows directly relevant** to Ch 11 — this chapter is statistical-modeling pedagogy and most CLAUDE.md Disambig rows are paradigm / identification / mediation concepts.

Chapter-internal terminology disambiguation (should seed future Disambiguation Dictionary rows):

- **Identifiability assumptions vs modeling assumptions (§11.3 sidebar margin)** — distinct logical types. Identifiability assumptions are needed even with infinite data and make the parameter a unique function of the joint distribution of the observed data (e.g., exchangeability, positivity, consistency from Part I). Modeling assumptions are the additional restrictions needed because data are finite — they encode shape restrictions (linearity, quadratic functional form, log link) that a finite dataset cannot rule out. The full causal-inference machinery requires BOTH; misspecification of the model is distinct from violation of the causal identification conditions. Confusing the two leads to misdiagnosed bias sources.
- **Identifiability vs identifying assumption (Ch 3 Fine Point 3.1 + Ch 11 §11.3 sidebar combined)** — Identifiability is a property of an assumption-set + observed-data distribution (the assumption-set is identifying when it implies the observed-data distribution is compatible with a single value of the effect measure). An identifying assumption is the specific assumption supplementing data to achieve identification. Different logical types: identifiability is what the analyst achieves; identifying assumption is what the analyst supplies. **Cross-chapter merge candidate** — Ch 3 Fine Point 3.1 establishes the formal definition; Ch 11 §11.3 sidebar adds the parametric-modeling counterpart. Together they anchor the STRONG Dictionary candidate already in `_meta/ingest-pipeline/dictionary-proposals.md`.
- **Two senses of "nonparametric" in the book (main text §11.3 vs Technical Point 11.1)** — main-text "nonparametric" = Fisher-consistent saturated (no information borrowing); Technical Point 11.1 "nonparametric" = weak-restriction smoothers (kernel regression / GAMs that borrow from nearby $`X`$ but not far $`X`$). Both senses appear; context disambiguates. Conflating the two causes confusion about what kernel regression "is" in causal inference settings.
- **Parametric estimator vs parametric conditional mean model (§11.2 vs §11.3)** — A parametric estimator is one *based on* a parametric model. The model is the a priori shape restriction; the estimator is the algorithmic procedure (OLS, ML) that uses the model to produce numerical estimates from data. Treating "parametric model" and "parametric estimator" as synonyms loses the conceptual layering: data + model → estimator → estimates.
- **Saturated model: parameter count vs information borrowing (§11.3)** — A model is saturated when the parameter count equals the unknown-quantity count, irrespective of whether the parametric form is "linear" or any other shape. Equivalently, a saturated model imposes no a priori restriction and borrows no information across distinct $`A`$ values. Treating saturated as a "no model" condition rather than a special parameter-count case loses the chapter's main pedagogical move (the linear model is sometimes saturated, sometimes not, depending on whether $`A`$ is dichotomous or continuous).
- **Smoothing as a function of parameter count vs as a separate operation (§11.4)** — Smoothing is the *consequence* of a parametric model with fewer parameters than data points (information is borrowed across individuals); it is not a separate operation layered on top of estimation. Treating smoothing as a post-hoc step (analogous to a 2D image smoothing filter) misses the chapter's insight that the choice of model dimension *is* the choice of smoothing degree.
- **Functional form vs functional form selection (§11.5)** — The chapter uses "functional form" (sidebar §11.2) to mean the shape of the conditional mean's dependence on covariates. Choosing between $`E[Y|A] = \theta_0 + \theta_1 A`$ and $`E[Y|A] = \theta_0 + \theta_1 A + \theta_2 A^2`$ is functional-form selection — a modeling decision subject to the bias-variance trade-off. The chapter explicitly warns against "dose-response curve" as a synonym because it "suggests that the dose of treatment causally affects the response, which could be false in the presence of confounding" — the functional form is a statistical shape, not a causal claim.

## Quotes

> "We will take a break from causal considerations until the next chapter." (p.153, chapter intro)

> "We cannot always let the data 'speak for themselves' to obtain a meaningful estimate. Rather, we often need to supplement the data with a model." (§11.1, p.154 paraphrased; "the above description shows that we cannot always let the data 'speak for themselves' to obtain a meaningful estimate. Rather, we often need to supplement the data with a model, as we describe in the next section.", p.154)

> "A parametric conditional mean model is, through its a priori restrictions, adding information to compensate for the lack of sufficient information in the data." (§11.2, p.156)

> "But this is not a free lunch. When using a parametric model, the inferences are correct only if the restrictions encoded in the model are correct, i.e. if the model is correctly specified." (§11.2, p.156)

> "A model is defined by an a priori restriction on the joint distribution of the data." (§11.2, p.155)
>
> (The Robins-Greenland 1986 attribution belongs to a differently-worded sidebar definition on p.156: "an a priori mathematical restriction on the possible states of nature" — already captured in the ## Methods Model definition paragraph.)

> "\"Models\" which do not impose restrictions on the distribution of the data are saturated models. Because they formally look like models even if they do not fit our definition of model, saturated models are ordinarily referred to as models too." (§11.3, p.156)

> "Identifiability assumptions are the assumptions that we have to make to compute the parameter even if we had an infinite amount of data. Modeling assumptions are the additional assumptions that we have to make to estimate the parameter because we do not have an infinite amount of data." (§11.3 margin sidebar, p.157)

> "Often modeling can be viewed as a procedure to transform noisy data into more or less smooth curves. This smoothing occurs because the model borrows information from many data points to predict the outcome value at a particular combination of values of the covariates." (§11.4, p.158)

> "In general, the larger the number of parameters in the model, the fewer restrictions the model imposes; the less smooth the model, the more protection afforded against bias from model misspecification." (§11.5, p.159)

> "When the estimate $`\hat{E}[Y|A=90]`$ based on the 2-parameter model is biased, the standard (nominal) 95% confidence interval is not calibrated, i.e., it does not cover the true parameter $`E[Y|A=90]`$ 95% of the time." (§11.5, p.160)

> "In practice, careful investigators will always question the validity of their models and will conduct alternative analysis under different model specifications that are compatible with existing expert knowledge. Their goal is to assess the sensitivity of their estimates to model specification." (§11.5, p.160)

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

## Open Questions

- **Identifiability-vs-modeling assumption boundary in g-methods**: Ch 11 §11.3 sidebar draws a clean line between identifiability (Part I) and modeling (Part II) assumptions. In g-methods (Ch 13, parametric g-formula; Ch 12, IPW), the parametric outcome / treatment models are stated as modeling assumptions, but they only become identifying assumptions in the relevant subsets where positivity fails (per Ch 3 Technical Point 3.1 IPW-positivity discussion). Where exactly does the boundary live in finite-sample g-formula analyses with sparse strata?
- **Cross-validation / sample-splitting for bias-variance trade-off in Part II**: Ch 11 §11.5 acknowledges "formal procedures exist to aid these decisions" but does not enumerate them. Part II's standard recipe is "assume correctly specified models throughout." Modern causal-ML practice (TMLE, double-robust estimators with cross-fitting, Athey-Wager double/debiased ML) directly attacks this trade-off via sample-splitting. Is the book's Part II silence on these methods intentional (out of scope), historical (book pre-dating DML's mainstream adoption), or pedagogical (to keep focus on classical g-methods)?
- **Bandwidth selection for kernel-regression-style nonparametric methods**: Technical Point 11.1 introduces kernel regression but the book uses parametric estimators throughout Part II. When would Hernán-Robins recommend a kernel / GAM approach over a parametric one — and is that recommendation in a later chapter or out of scope entirely?
- **Saturated parametric models with categorical covariates beyond dichotomous A**: §11.3 establishes that the 2-parameter linear model is saturated for dichotomous $`A`$. For 4-level polytomous $`A`$ (Figure 11.2), a "saturated parametric" model would need 4 parameters (one per category, equivalent to category dummies plus intercept). The chapter doesn't explicitly note this generalization — the saturated case for categorical $`A`$ corresponds to the **fully-saturated indicator-variable encoding** in standard regression. Implicit but worth a future cross-reference.
- **The "no causation without manipulation" thread re-engages in Ch 12+**: Ch 11 punts causal interpretation entirely. Ch 12 onward resumes it for parametric estimators. The question of whether parametric model assumptions can be "well-defined" in the same sense Ch 3 §3.4 demands for interventions is implicit and worth cross-referencing once `wiki/concepts/well-defined-intervention.md` exists.
- **Robins-school marker density in Hernán-Robins Part II**: The Robins-Greenland 1986 citation for "model = a priori restriction" plus the identifiability-vs-modeling distinction makes Ch 11 carry distinctly Robins-school framing despite paradigm-agnostic content. Subsequent Part II chapters (Ch 12 IPW, Ch 13 g-formula, Ch 14 g-estimation, Ch 19–21 time-varying methods) are *explicit* Robins-school methods. Pattern check: do Part II chapters' paradigm tags differ from Part I in a tractable way? — note for re-visit at ch4-23 ingests.
- **Frequentist-Bayesian coincidence and high-dimensional ML**: Fine Point 11.2 notes the breakdown in high-dimensional / nonparametric models. With ML methods (random forests, neural nets, gradient boosting) increasingly used for causal-inference nuisance estimation, the practical relevance of this divergence is high but Ch 11 does not extrapolate. Worth a vault page on Bayesian methods in causal inference once the surface arises.

<details>
<summary>Maintenance history</summary>

- 2026-06-09: Figure-fidelity fixes from the vault-wide confirming audit (AI-side figure QC) — corrected figure-caption attribution to credit co-author Robins (5 captions). Substantive layer unchanged → status `audit-passed` preserved. Verification ladder: L3.
- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 11 fixes applied: CH11-F01 deconflated main-text vs sidebar model-definition quote attribution (p.156 Robins-Greenland → p.155 main text); CH11-F02 distinguished main-text and sidebar model definitions in ## Methods; CH11-F03 corrected full-text quote page locator p.155 → p.154; CH11-F04 restored source double-quotes around "Models"; CH11-F05 removed unsupported "first time" cross-chapter claims in ## Background; CH11-F06 restored dropped "simple," qualifier in Fine Point 11.2; CH11-F07 expanded credible-interval divergence parenthetical to include coverage-failure language; CH11-F08 corrected Hernan → Hernán in 5 figure captions + 5 manifest attributions; NEW-1 corrected 1st quote page locator p.154 → p.153; NEW-2 corrected frontmatter chapter_pages 154-162 → 153-162; NEW-3 aligned paraphrased quote wording closer to source. status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-21 — [hardening-sweep] (full-80 batch1, audit-only — status stays ai-verified; beyond-cosmetic edit → queued for stale-reverify): 1 confirmed quote-fidelity fix — §11.2 p.156 blockquote restored the dropped sentence-initial "But" ("This is not a free lunch." → "But this is not a free lunch."; source p.156 reads "…But this is not a free lunch."). Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch1.md`.

</details>
