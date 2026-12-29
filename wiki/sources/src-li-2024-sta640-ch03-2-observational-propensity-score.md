---
title: "STA 640 — Chapter 3.2: Propensity score"
type: source
tags: [slides, STA640, fan-li, duke, observational, propensity-score, balancing-score, unconfoundedness, covariate-balance, overlap, IPW, stratification, matching]
created: 2026-06-25
last_updated: 2026-12-27
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-25
audited_by: opus-confirming-audit-v1
cross_model_verified_by: codex(gpt-6)
cross_model_verified_on: 2026-12-24
sources: [li2024sta640causalinference]
citation_key: li2024sta640causalinference
study_design: textbook-chapter
paradigm: Rubin
estimand: ATE
url: https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html
deck_chapter: "3.2"
deck_title: "Propensity Score"
deck_pages: 15
deck_authored: 2026-01-28
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-24 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html)

# STA 640 — Chapter 3.2: Propensity score

## TL;DR

This deck establishes the **propensity score** $`e(X) = \Pr(Z = 1 \mid X) = \mathbb{E}(Z \mid X)`$ (Rosenbaum and Rubin, 1983) and the two theorems that give it its "central role". **Property 1 (balancing):** the propensity score balances the covariates, $`Z \perp\!\!\!\perp X \mid e(X)`$, and is the **coarsest** balancing score: $`e(X)`$ is a function of every balancing score (slide 3 prints this relation the other way round; see § Identification). **Property 2 (unconfoundedness reduction):** if treatment is unconfounded given the full covariate vector $`X`$, it is also unconfounded given the *scalar* $`e(X)`$, $`\{Y(1), Y(0)\} \perp\!\!\!\perp Z \mid X \Longrightarrow \{Y(1), Y(0)\} \perp\!\!\!\perp Z \mid e(X)`$ — so adjustment can collapse a high-dimensional $`X`$ to a single number. The deck then lays out the **two-stage propensity-score analysis**: *Stage 1* estimate $`\hat e(X)`$ (logistic regression or machine learning) — whose main purpose is **overlap and balance, not "perfect fit" or prediction**, so overfitting is usually not a concern as long as the important covariates are balanced (Rosenbaum, 1987); *Stage 2* estimate the causal effect by **stratification, weighting, matching, regression, or a mixed procedure**. Practical workflow: check overlap and, when the non-overlapping range is big, discard non-overlapping units; then assess balance and, if one or more covariates are seriously unbalanced, re-fit the model with some of their higher-order terms, splines or interactions, until most covariates are balanced. On **which covariates to include**, the **P/I/S taxonomy**: include **confounders (S)** to deconfound, include **prognostic (P)** covariates to gain precision, and **exclude instruments (I)** — they amplify bias ("bias amplifiers", Middleton et al. 2016; related to M-bias, Pearl). The deck stresses two caveats: the propensity score balances the **observed** covariates but "does not generally balance unobserved covariates", and in most observational studies $`e(X)`$ is **unknown and must be estimated**.

## Background

This is Chapter 3.2 of STA 640 (Fan Li, Duke), the second deck of the observational-studies block. Chapter 3.1 established **strong ignorability** (unconfoundedness + overlap) and previewed three estimators (outcome regression, IPW, doubly-robust), the last two of which use the propensity score $`e(X)`$. This deck steps back to define the propensity score itself and to state *why* a single scalar score can stand in for the entire covariate vector — the result that makes the Stage-2 estimators of Chapters 3.3–3.5 feasible in practice. The slides print no authoring date and no course URL, so the `deck_authored` and `url` values in the frontmatter are not verified against the deck.

The framing is captured by the deck's opening section header (slide 2), "Central Role of Propensity score in Causal Inference", echoing Rosenbaum and Rubin's (1983) landmark paper of nearly the same name.

## Methods

Notation follows Fan Li's convention: treatment $`Z`$, pre-treatment covariates $`X = (X_1, \dots, X_p)`$, potential outcomes $`Y(1), Y(0)`$, propensity score $`e(X)`$.

**Definition (slide 2).** The propensity score is the conditional probability of receiving treatment given pre-treatment covariates,
```math
e(X) = \Pr(Z = 1 \mid X) = \mathbb{E}(Z \mid X), \tag{1}
```
where $`X = (X_1, \dots, X_p)`$ is the collection of $`p`$ covariates. It is a **probability**, analogous to a summary statistic of the assignment mechanism.

**Two-stage propensity-score analysis (slide 7).** A propensity-score analysis in observational studies typically involves two stages:
- **Stage 1 — estimate the propensity score** $`\hat e(X)`$, e.g. by a logistic regression $`\big(e(X_i; \hat\beta) = 1 / (1 + \exp(-X_i^\top \hat\beta))\big)`$ or machine-learning methods.
- **Stage 2 — estimate the causal effect** using the estimated propensity score via **stratification, weighting, matching, regression**, or a **mixed procedure** of the above. (These are the subjects of Chapters 3.3–3.5.)

**Stage 1: the goal is balance, not fit (slide 8).** The main purpose of estimating the propensity score is to ensure **overlap and balance** of covariates between treatment groups, *not* "finding a perfect fit" or "prediction". As long as the important covariates are balanced, model **overfitting is usually not a concern** (Rosenbaum, 1987); essentially any balancing score (not necessarily the propensity score) would do for practical purposes. A standard procedure is: initial fit → discard outliers → check covariate balance → re-fit if necessary.

**Stage 1: the estimation flow (slide 9).**
1. For binary treatments, most commonly via a logistic regression.
2. Estimate the propensity score by logistic regression $`\operatorname{logit} \Pr(Z_i = 1 \mid X_i) = \beta X_i \tag{2}`$ (e.g. with stepwise selection over covariates and interactions) to get an initial estimate $`e^0(X_i) = \exp(\hat\beta X_i) / (1 + \exp(\hat\beta X_i))`$.
3. **Check overlap** of the propensity score between treatment groups; when the non-overlapping range is large, **discard the observations with non-overlapping PS**, otherwise proceed.
4. **Assess balance** under the initial model (2), using matching, weighting, or stratification (depending on the Stage-2 estimation method).
5. If one or more covariates are seriously unbalanced, **include some of their higher-order terms, splines, and/or interactions** and re-fit, repeating steps 2–3 until most covariates are balanced.

**Checking balance (slide 10).** *How* to check balance depends on the Stage-2 method: **stratification** → check balance (e.g. by ASD, absolute standardized difference) of all important covariates *within each stratum*; **matching** → check their balance in the *matched sample*; **weighting** → check balance of the *weighted* covariates between groups. A useful visualization is the histogram or density of the estimated propensity score by treatment and control group.

**Flexible propensity-score models (slide 12).** Estimates of causal effects can be sensitive to mis-specification of the propensity score (Drake, 1993; Zhao, 2008). Flexible options: **splines**; machine-learning methods (**CART, random forest**); ensemble learners (**generalized boosted models** — McCaffrey et al., 2004, R package `twang`; **super learners**). In low dimensions, "fancy models do NOT bring advantages" (Alam et al., 2019); Fan Li's stated experience is that "logistic regression with some interactions are usually good enough". In high dimensions, **double machine learning** uses ML models for both the outcome and the propensity score (Chernozhukov et al.).

**Which covariates to include — the P/I/S taxonomy (slide 14).** Covariates must be **pre-treatment** variables — conditioning on post-treatment variables induces bias. Three types of pre-treatment covariate:
- **$`\mathcal{P}`$ (prognostic):** predictive of the outcome but not of treatment.
- **$`\mathcal{I}`$ (instrumental):** predictive of treatment but not of the outcome.
- **$`\mathcal{S}`$ (confounder):** predictive of both treatment and outcome.

Guidance: **include $`\mathcal{S}`$** to deconfound; **include $`\mathcal{P}`$** to increase precision; **exclude $`\mathcal{I}`$** — including instruments leads to bias and loss of efficiency, the phenomenon known as **bias amplification** (Middleton et al., 2016), related to **M-bias** (Pearl).

## Identification

The "central role" of the propensity score rests on two theorems; the deck names Rosenbaum and Rubin (1983) for the definition of the score and for the coarsest balancing score (slides 2-3).

**Property 1 — Balancing property (slide 3).** The propensity score $`e(X)`$ balances the distribution of all covariates $`X`$ between the treatment groups:
```math
Z \perp\!\!\!\perp X \mid e(X),
```
equivalently $`\Pr(Z_i = 1 \mid X_i, e(X_i)) = \Pr(Z_i = 1 \mid e(X_i))`$. More generally, a **balancing score** $`b(x)`$ is any function of the covariates such that $`Z \perp\!\!\!\perp X \mid b(X)`$. The propensity score is a balancing score, and Rosenbaum and Rubin (1983) show it is the **coarsest** one (slide 3).

> **Source-fidelity note (direction of the relation):** slide 3 explains "coarsest" with the words "all balancing score is a function of $`e(X)`$". That is the wrong way round: $`e(X)`$ is a function of every balancing score. The correction is this wiki's, derived from the slide's own definition; Rosenbaum and Rubin (1983) has no source page here. The full vector, $`b(X) = X`$, is a balancing score, but it is in general not a function of the scalar $`e(X)`$. Conversely, if $`b(X)`$ is a balancing score, then $`e(X) = \Pr(Z = 1 \mid X) = \Pr(Z = 1 \mid X, b(X)) = \Pr(Z = 1 \mid b(X))`$, which depends on $`X`$ only through $`b(X)`$.

**Remarks on balancing (slide 4).** (1) If a subclass of units, or a matched treated–control pair, is homogeneous in $`e(X)`$, then the treated and control units have the **same distribution of $`X`$**. (2) If a subclass of units, or a matched treated–control pair, is homogeneous in both $`e(X)`$ *and* certain components of $`X`$, the other components are also balanced within those refined classes — the practical basis for estimating causal estimands in subpopulations (e.g. male vs. female). (3) The balancing property is a statement about the **distribution of $`X`$**, *not* about the assignment mechanism or the potential outcomes.

**Property 2 — Unconfoundedness reduction (slide 5).** If $`Z`$ is unconfounded given $`X`$, then $`Z`$ is also unconfounded given $`e(X)`$:
```math
\{Y_i(1), Y_i(0)\} \perp\!\!\!\perp Z_i \mid X_i \;\Longrightarrow\; \{Y_i(1), Y_i(0)\} \perp\!\!\!\perp Z_i \mid e(X_i).
```
Given a covariate vector that ensures unconfoundedness, **adjusting for differences in the propensity score removes all biases associated with differences in the covariates**; $`e(X)`$ acts as a summary score of the observed covariates, so causal inference can proceed by stratification, matching, or weighting on the *scalar* $`e(X)`$ instead of the high-dimensional $`X`$.

**Caveats on the score (slide 6).** The propensity score balances the **observed** covariates but does **not** generally balance unobserved covariates; in most observational studies $`e(X)`$ is **unknown and must be estimated**; and there is a **bias–variance trade-off** between modeling $`e(X)`$ and directly modeling the outcome $`\Pr(Y(z) \mid X)`$.

## Results

This is a teaching deck with no original empirical results. The methods are illustrated by the Framingham Heart Study (the running example introduced in Chapter 3.1): a density plot of the estimated propensity score (slide 11) shows the treated/control overlap and the effect of re-weighting (overlap weights, IPW) on the propensity-score distribution. See §Figures.

## Figures

> The pictures from the slides and labs of this lecture course are not shown in this public edition, because they are teaching material of the course and carry no open licence that we found. The captions are kept, and the originals can be seen through the [course page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html).

The two figure slides are described here in prose with their slide locations:

- **Framingham propensity-score density plot (slide 11).** Titled "All Patients", it overlays four densities of the estimated propensity score across patients (x-axis 0–1, y-axis density 0–10): **Among Statins** and **Among Control** (the raw treated/control PS distributions, showing their imbalance and the region of overlap), and **Overlap** and **IPW** (the propensity-score densities after overlap-weighting and inverse-probability-weighting). It visualizes the overlap diagnostic — the treated/control PS densities and how the overlap/IPW weighting schemes reshape the PS distribution (the weighting is meant to balance the covariates, which slide 10 says to check, but the plot's axis is the propensity score).
- **Propensity-score analysis workflow flowchart (slide 13).** A schematic loop: *Calculate the propensity score* → *Subclassification, matching, or weighting* → *Check balance* → if **No**, *Revise the propensity-score model* and return to the top ("[m]ay go through multiple cycles without data snooping problem"); if **Yes**, *Compare outcomes between the two groups* ("[p]articularly useful for multiple covariates and/or outcomes"). The same loop is captured step-by-step in prose under §Methods (Stage-1 estimation flow).

### Slide 11
*STA 640, Chapter 3.2, slide 11. Slide title: "Visualization: Density Plot of PS in Framingham Study".* (figure not shown)

### Slide 13
*STA 640, Chapter 3.2, slide 13. Slide title: "Propensity Score Analysis Workflow".* (figure not shown)

## Limitations

- **Observed covariates only.** The propensity score balances the **observed** covariates; it "does not generally balance unobserved covariates" (slide 6) — strong ignorability is still assumed, not delivered, by the score.
- **Estimation error and mis-specification.** In most observational studies $`e(X)`$ is unknown and estimated; causal-effect estimates can be sensitive to PS mis-specification (Drake, 1993; Zhao, 2008). Overfitting, by contrast, is usually not a concern *as long as* the important covariates are balanced (Rosenbaum, 1987; slide 8). On this page's reading, mis-specification that leaves covariates unbalanced can still bias the result.
- **Variable selection matters.** Including instrumental covariates ($`\mathcal{I}`$) **amplifies** bias rather than reducing it (Middleton et al., 2016; M-bias, Pearl), so naively throwing all predictors of treatment, instruments included, into the model is harmful.
- **A modeling trade-off, not a free lunch.** The bias–variance trade-off between modeling the propensity score and modeling the outcome (slide 6) means the propensity-score route is one choice among others (motivating the doubly-robust combination of Chapter 3.5).

## Connections

Companion vault pages already present:

- [src-li-2024-sta640-ch03-1-observational-outcome-regression](src-li-2024-sta640-ch03-1-observational-outcome-regression.md) — the preceding deck, which introduced $`e(X)`$ inside the IPW identification formula and named the three estimators; this deck supplies the balancing/unconfoundedness theorems behind the two that use $`e(X)`$.
- [src-li-2024-sta640-ch01-introduction](src-li-2024-sta640-ch01-introduction.md) — Chapter 1 first introduced the propensity score and unconfoundedness; here they are formalized.
- [src-li-2024-sta640-ch02-1-rct-fisher-neyman](src-li-2024-sta640-ch02-1-rct-fisher-neyman.md) and [src-li-2024-sta640-ch02-2-rct-covariate-adjustment](src-li-2024-sta640-ch02-2-rct-covariate-adjustment.md) — the randomized benchmark where $`e(X)`$ is known by design rather than estimated.
- [ip-weighting](../methods/ip-weighting.md) (uses) — the Stage-2 weighting estimator that consumes $`\hat e(X)`$.
- [src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores](src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores.md) — the direct *What If* counterpart on the propensity score and outcome regression.
- [src-hernan-2020-what-if-ch3-observational-studies](src-hernan-2020-what-if-ch3-observational-studies.md) and [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) — the observational-setting and confounding context.
- [src-petersen-2010-positivity-assumption-violations](src-petersen-2010-positivity-assumption-violations.md) — overlap/positivity, the assumption that the deck's step of checking overlap and discarding non-overlapping observations operationalizes.
- [src-haneuse-2019-e-value-unmeasured-confounding](src-haneuse-2019-e-value-unmeasured-confounding.md) — the unobserved-confounding gap: the propensity score "does not generally balance unobserved covariates" (slide 6).
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) — the Rubin-side unconfoundedness that Property 2 reduces to the scalar score.

Forward-references in prose:

- The Stage-2 methods named on slide 7 are developed in Chapter 3.3 (stratification and matching), 3.4 (PS weighting), and 3.5 (doubly-robust estimation); the flexible-model menu (slide 12) returns in the machine-learning chapter (4.2).

## Common confusions

Per CLAUDE.md § Disambiguation Dictionary (Tier 1 Q4):

- **PSM vs IPW** — the deck lists matching/subclassification and weighting side by side as Stage-2 options (slide 7); they are *different estimators built on the same propensity score*, with different balance-checking procedures (slide 10) and, on this page's reading, different bias and variance, not interchangeable labels.
- **Confounding vs selection bias** — the P/I/S taxonomy (slide 14) is about **confounding** control (a confounder $`\mathcal{S}`$ predicts both treatment and outcome); it is a separate concern from selection/collider bias, which the deck touches on in the post-treatment-variable warning (conditioning on post-treatment variables induces bias) and in the mention of M-bias (both slide 14).

Deck-internal distinctions worth flagging:

- **Balancing score vs propensity score** — the propensity score is *a* balancing score (and the coarsest one), but **not the only one**; any function $`b(x)`$ with $`Z \perp\!\!\!\perp X \mid b(X)`$ qualifies (slide 3). Conflating "balancing score" with "propensity score" misses that the deck's guarantees attach to the *balancing* property, not to the logistic model per se.
- **Confounder ($`\mathcal{S}`$) vs instrument ($`\mathcal{I}`$)** — both predict treatment, but of the two only $`\mathcal{S}`$ should enter the PS model: including $`\mathcal{I}`$ **amplifies** bias (slide 14). Predicting treatment well is the wrong selection criterion.
- **Balance/overlap vs prediction/fit** — the main purpose of Stage 1 is covariate balance and overlap, *not* a well-fitting or well-predicting treatment model (slide 8); a better-fitting PS model is not necessarily a better one for causal inference.

## Quotes

> "The main purpose of estimating propensity score is to ensure overlap and balance of covariates between treatment groups, instead of 'finding a perfect fit' or 'prediction' of propensity score" (slide 8)

> "As long as the important covariates are balanced, model overfitting is usually not a concern (Rosenbaum, 1987)" (slide 8)

> "My experience: logistic regression with some interactions are usually good enough" (slide 12, on flexible PS models in low dimensions)

## Open Questions

- **Linear-predictor notation is written loosely.** Slide 7 writes the logistic propensity score with an explicit inner product, $`e(X_i; \hat\beta) = 1/(1 + \exp(-X_i^\top \hat\beta))`$, whereas slide 9 eq (2) writes $`\operatorname{logit}\Pr(Z_i = 1 \mid X_i) = \beta X_i`$ and $`e^0(X_i) = \exp(\hat\beta X_i)/(1 + \exp(\hat\beta X_i))`$ — i.e. $`\beta X_i`$ with the transpose and any intercept left implicit. The two are the same logistic model written at different levels of notational care; this page reproduces each slide's form verbatim and flags the inconsistency rather than silently homogenizing it.
- **In-text citations absent from the reference list (slide 15).** **Middleton et al. (2016)** (bias amplifiers, slide 14), **Rosenbaum (1987)** (overfitting remark, slide 8), and **Chernozhukov et al.** (double ML, slide 12) are cited in the lecture body but do not appear in the deck's reference list, which contains Alam et al. (2019), Drake (1993), Lunceford & Davidian (2004), McCaffrey et al. (2004), Rosenbaum & Rubin (1983), Rosenbaum & Rubin (1984), and Zhao (2008). Recorded for completeness; the in-text attributions are transcribed as the deck gives them.
- **Minor deck typos (rendered correctly here).** Slide 14 prints "int the PS model" (→ *in*) and "prognsotic covariates" (→ *prognostic*); these are trivial spelling slips, rendered in their corrected form above and noted here per the established same-page typo-handling convention.
- **Estimand field** — set to `ATE` for series consistency (the observational block's through-line and the default target of the Stage-2 estimators the propensity score feeds); the deck is method-centred (the score itself) rather than pinned to one estimand, and the score equally supports ATT/ATC, so a scalar `estimand: ATE` is retained as the representative target.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

