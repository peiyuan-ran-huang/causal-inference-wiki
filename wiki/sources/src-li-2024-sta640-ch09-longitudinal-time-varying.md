---
title: "STA 640 — Chapter 9: Sequential / longitudinal treatments"
type: source
tags: [slides, STA640, fan-li, duke, longitudinal, time-varying-treatment, g-formula, g-computation, MSM, IPTW, sequential-ignorability, treatment-confounder-feedback, time-varying-confounding]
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
paradigm: Robins
estimand: ATE
url: https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html
deck_chapter: "9"
deck_title: "Sequential/Longitudinal Treatments"
deck_pages: 73
deck_authored: 2022-04-07
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-28 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html)

# STA 640 — Chapter 9: Sequential / longitudinal treatments

## TL;DR

A **Robins-paradigm** deck: estimating the effect of a **time-varying treatment** $`\bar A = (A_1, \dots, A_T)`$ on a later outcome when confounders are **time-varying and themselves affected by past treatment** (e.g. HbA1c in a diabetes study *responds to* the antiglycaemic drug, while a high value likely leads to a higher dose and is thought to raise the risk of a cardiac event). The challenge: **standard regression adjustment fails** — *not* conditioning on the time-varying confounder $`L`$ leaves confounding, while *conditioning* on it (a treatment-affected covariate on the causal pathway) **blocks part of the effect and risks inducing collider-stratification bias**. A toy $`T=2`$ example makes it concrete: the naive "don't adjust" gives $`60\%-60\% = 0`$ and the naive "adjust" gives $`60\%-80\% = -20\%`$ — **both wrong** — whereas the correct answer is **$`+20\%`$**. Under **consistency**, **positivity** and **sequential ignorability** $`\{Y(\bar a_t)\ \forall \bar a_t\} \perp\!\!\!\perp A_{i,t} \mid H_{i,t}`$ (Robins, 1986 — the potential outcomes *for all regimes* are independent of treatment given history), the effect is identified by the **g-formula / g-computation** $`\Pr(Y(\bar a_T)) = \sum_{\bar L} \Pr(Y^{obs} \mid \bar L, \bar A = \bar a)\prod_t \Pr(L_t \mid \text{history})`$ — an outcome-modeling approach, operationalized parametrically by Monte Carlo (Keil et al., 2014), with the caveat of the **g-null paradox** (model misspecification leads to tests that inevitably reject the null as the sample size increases, even when the causal null is true; Robins, 2003). To beat the curse of dimensionality, the **longitudinal propensity score** $`e_t = \Pr(A_t=1 \mid \bar A_{t-1}, \bar L_t)`$ enables two routes: **marginal structural models (MSM)** (Robins, Hernán and Brumback, 2000) fit by **IPTW** with **stabilized weights** $`\mathrm{SW} = \prod_t \frac{P(A_t \mid \bar A_{t-1})}{P(A_t \mid \bar A_{t-1}, \bar L_t)}`$ (the structural model $`\mathbb{E}[Y(\bar a)] = h(\bar a; \gamma)`$, marginal over time-varying confounders); and **regression on the longitudinal-PS history** (Achy-Brou, Frangakis and Griswold, 2010). **Doubly-robust MSM** (Bang and Robins, 2005) augments the iterated-conditional-expectation g-formula by a "clever covariate". MSM is not prone to the g-null paradox and needs fewer models, but is exposed to **extreme weights** under poor longitudinal overlap (much more likely with large $`T`$).

## Background

This is Chapter 9 of STA 640 (Fan Li, Duke), on **longitudinal** causal inference, where treatment, covariates and/or outcome are repeatedly measured over time. **Notation switches** (to match the longitudinal literature): treatment $`A_t`$ (was $`Z`$), time-varying confounder $`L_t`$, with history $`H_{i,t} = (A_1, \dots, A_{t-1}; L_1, \dots, L_{t-1})`$ (slide 15; slide 28 prints $`\{\bar L_{it}, \bar A_{i,t-1}\}`$, which includes $`L_{it}`$) and overbar for histories $`\bar a_t = (a_1, \dots, a_t)`$. The motivating example (Daniel et al., 2013): type-II diabetes patients in a study comparing two antiglycaemic drugs, followed with repeated HbA1c, BP, cholesterol, BMI; the goal is the effect on HbA1c / cardiac risk. **HbA1c is a time-varying confounder** — high HbA1c likely leads to a higher dose *and* is thought to raise the cardiac risk — but it is *also affected by* the treatment (an effective drug lowers it), so it lies **on the causal pathway**; this **treatment–confounder feedback** is the challenge. The slides print no authoring date and no course URL, so the `deck_authored` and `url` values in the frontmatter are not verified against the deck. What this page says of other chapters and decks of the course is a cross-reference of the vault; the deck itself names only "Lecture 7" (slides 45 and 52).

## Methods

**The toy example and why standard adjustment fails (slides 7–12).** Cancer patients seen at two visits: treatment $`A_1`$, then cancer progression $`L^{obs}`$, then treatment $`A_2`$, then outcome $`Y`$; four potential outcomes $`\{Y(1,1), Y(1,0), Y(0,1), Y(0,0)\}`$. Target: $`\Pr(Y(1,1)=1) - \Pr(Y(0,0)=1)`$. **Approach 1** ("Do not condition on progression $`L^{obs}`$ because it is an intermediate outcome"): $`\Pr(Y=1 \mid A_1{=}1, A_2{=}1) - \Pr(Y=1 \mid A_1{=}0, A_2{=}0) = 60\% - 60\% = 0`$ — **biased** (uncontrolled confounding via $`L`$). **Approach 2** ("Condition on intermediate progression $`L^{obs}`$ because it was used in deciding treatment $`A_2`$"): $`\Pr(Y=1 \mid A_1{=}1, A_2{=}1, L{=}1) - \Pr(Y=1 \mid A_1{=}0, A_2{=}0, L{=}1) = 60\% - 80\% = -20\%`$ — **also biased** (conditioning on the treatment-affected $`L`$ blocks part of the effect and risks opening a collider path, as slide 6 says of HbA1c). Adjusting for $`L`$ alone is *not enough*.

**Assumptions (slides 13–15).** **Positivity** $`P(A_1=a_1) > 0`$ and $`P(A_2=a_2 \mid A_1, L) > 0`$ (harder to satisfy as $`T`$ grows or with multi-valued treatment). **Sequential ignorability** (Robins, 1986): $`\{Y_i(\bar a_t)\ \forall \bar a_t\} \perp\!\!\!\perp A_{i,t} \mid H_{i,t}`$ (the potential outcomes for *all* regimes $`\bar a_t`$) — treatment at each time is as-good-as-random given the observed past (treatment, covariate and intermediate-outcome history).

**The g-formula / g-computation (slides 16–20; Robins, 1986).** Sequential ignorability + consistency + the law of total probability give the **identifiability** chain (eqs. 1–5) and the **g-formula**:
```math
\Pr(Y(\bar a_T)) = \sum_{\bar L} \Pr(Y^{obs} \mid \bar L, \bar A = \bar a_T)\,\Pr(L_2 \mid A_1 = a_1)\cdots\Pr(L_T \mid A_1 = a_1, L_2, A_2 = a_2, \dots, L_{T-1}, A_{T-1} = a_{T-1}),
```
weighting the outcome by the *covariate history under the regime*. On the toy example, $`\Pr(Y(0,0)=1) = \sum_{L} \Pr(Y^{obs}=1 \mid A_1{=}0, L, A_2{=}0)\Pr(L \mid A_1{=}0) = 0\%(50\%) + 80\%(50\%) = \mathbf{40\%}`$; similarly $`\Pr(Y(1,1)=1) = 60\%`$, so the causal effect is $`60\% - 40\% = \mathbf{+20\%}`$ — the **correct** answer the two naive approaches missed (also $`\Pr(Y(0,1)=1) = 55\%`$, $`\Pr(Y(1,0)=1) = 50\%`$). It is an **outcome-modeling** approach, operationalized with models for the outcome *and* for each time-varying confounder (slide 20).

**Parametric g-formula & the g-null paradox (slides 21–26).** Operationalize by fitting a pooled (over persons and time) model for each confounder $`L_t`$ and a time-averaged model (or a set of time-specific models) for the outcome $`Y_T`$, then **Monte Carlo** simulating the regime forward and averaging (Keil et al., 2014). The parametric models may be mutually **incompatible** ("Compatibility itself is not a practical drawback", slide 25), and even compatible models are "practically (although not logically) certain to be misspecified" (Bang and Robins, 2005). The **g-null paradox** (Robins, 2003): model misspecification makes hypothesis tests **reject the causal null as $`n \to \infty`$ even when it is true** — the model form can rule out the null *a priori*; not easily assessed by frequentist approaches but can be somewhat relieved by flexible modeling, and assessable in the Bayesian g-formula (Keil et al., 2018).

**Longitudinal propensity score & dimension reduction (slides 27–28).** With $`T`$ large the g-formula's covariate dimension explodes. Define the **longitudinal propensity score** $`e_{it} = \Pr(A_{it} = 1 \mid H_{it})`$, $`H_{it} = (\bar L_{it}, \bar A_{i,t-1})`$. Under sequential ignorability it suffices to adjust for the **PS history** rather than the full covariate history: $`\{Y_i(\bar a_t)\} \perp\!\!\!\perp A_{i,t} \mid e_{i,1}, A_{i,1}, \dots, e_{i,t-1}, A_{i,t-1}`$ (eq. 6, as slide 28 prints it; eq. 8 on slide 57 conditions on the scores up to $`e_{i,T}`$) — a major dimension reduction, enabling **weighting (MSM)** or **regression on the PS history**.

**Marginal structural models (slides 31–42; Robins, Hernán and Brumback, 2000).** With $`2^{T+1}`$ treatment paths for a binary treatment (slide 29 now counts treatment from a baseline $`A_0`$, so $`\bar A`$ has $`T+1`$ entries here), characterizing all $`\mathbb{E}[Y(\bar a)]`$ becomes difficult to estimate and to interpret as $`T`$ increases; an **MSM** simplifies, for example via a GLM $`\mathbb{E}[Y(\bar a)] = h(\bar a; \gamma)`$ (the deck's structural-parameter symbol $`\gamma`$), e.g. $`h(\bar a; \gamma) = \gamma_1 + \gamma_2 \operatorname{cum}(\bar a)`$ with $`\operatorname{cum}(\bar a) = \sum_t a(t)`$ (optionally + baseline effect modifiers $`V \subseteq L_0`$). An MSM is a **structural** model (here of the counterfactual mean), distinct from the **associational** model $`\mathbb{E}(Y \mid \bar A = \bar a) = h(\bar a; \alpha)`$, which is *biased* under time-varying confounding. **IPTW** estimates the MSM (consistently if the propensity score weights are correctly estimated): the **stabilized weights**
```math
\mathrm{SW}_i = \prod_{t=0}^{T} \frac{P(A_t = A_t^{obs} \mid \bar A_{t-1})}{P(A_t = A_t^{obs} \mid \bar A_{t-1}, \bar L_t)}
```
(unstabilized = numerator 1, where slide 34 prints "denominator"; $`\mathrm{SW}\text{-}V`$ puts $`V`$ in the numerator), and, for two time points (slide 35), the MSM parameters solve the weighted score equation $`\sum_i \mathrm{SW}_i \cdot S(Y_i^{obs}, A_{i0}, A_{i1}; \gamma) = 0`$ (a weighted GLM, e.g. `svyglm`). Procedure: build the outcome MSM + per-time PS models; check **overlap** at each time and trim non-overlap; compute SW; fit the weighted regression. Case study: **Hernán, Brumback and Robins (2000)** — the zidovudine/HIV-survival *application* paper (Epidemiology 561–570) — via a **marginal structural Cox model** (distinct from the same-year methodology paper Robins, Hernán and Brumback, 2000, Epidemiology 550–560, where slide 71 prints "560-560", cited above for the MSM framework).

**Doubly-robust MSM (slides 44–52; Bang and Robins, 2005).** IPTW alone is inefficient and biased if the weights are wrong. The **iterated-conditional-expectation (ICE)** g-formula can fit the MSM, and augmenting its sequential (canonical-link) regressions with a **"clever covariate"** $`\bar\pi_t^{-1}(\hat\beta)`$, where $`\bar\pi_t(\hat\beta) = \prod_{k=0}^{t} P(A_k = A_k^{obs} \mid \bar A_{k-1}, \bar L_k; \hat\beta)`$ (cumulative inverse-PS; $`\hat\beta`$ is the PS-model estimate, the longitudinal analogue of the point-treatment clever covariate of Chapter 3.5 — the deck's "Lecture 7") yields a **doubly-robust** MSM estimator — consistent if *either* the sequence of PS models *or* the sequence of outcome models is correct, and **semiparametric efficient** when both are. (Operationalized by repeated pseudo-outcome imputation: expand the data at each backward step (two, four, then eight rows per patient with three time points), fit OLS with the clever covariate, until all potential outcomes are imputed and averaged.)

**Other estimators & extensions (slides 43, 53–58 and 61–64).** **Covariate-balancing PS** (Imai and Ratkovic, 2015) directly balances the mean covariates and bypasses the need to estimate a parametric PS model, but its balancing conditions become much more complicated with large $`T`$ (slide 53); residual balancing (Zhou and Wodtke, 2020; slide 53 prints "Zhou and Geoffrey, 2020") is another calibration estimator; whether the **balancing-weights / overlap-weights** family (Chapter 3.4) extends to MSMs is an **open question** (if the tilting function depends on time-varying confounders, the counterfactual time-varying covariates are not fully observable). **Regression on the longitudinal PS (RLPS)** (Achy-Brou, Frangakis and Griswold, 2010): a g-computation-style identity in the PS history (eq. 8) — more efficient than weighting (smaller variance in large samples) if correctly specified, less sensitive to extreme weights, but not as efficient as g-computation and in need of models for the PS distributions (slide 58). **Loss to follow-up** is handled by an extra IPW-of-censoring factor under MAR (slide 43). **Bayesian** longitudinal inference (Zajonc, 2012) imputes the missing potential outcomes via posterior prediction.

## Identification

The deck's identification core is **sequential ignorability** (Robins, 1986) plus **longitudinal positivity** — the time-varying analogues of unconfoundedness and overlap, conditioning on the *evolving history* $`H_{i,t}`$. The difference from the earlier chapters: **the adjustment set is dynamic and the time-varying confounder can be on the causal pathway**, so neither "always adjust" nor "never adjust" gives the effect. The effect is identified under these assumptions and consistency (slides 13–17); the **g-formula**, which adjusts for the confounder history *as it would evolve under the regime*, IPTW/MSM and regression on the PS history estimate it. Identification holds for any treatment **regime** $`\bar a`$ (giving the marginal $`\mathbb{E}[Y(\bar a)]`$), and the dimension reduction to the **longitudinal propensity score** (eq. 6) preserves it while substantially reducing the covariate dimension in modeling. The g-null paradox is an identification-adjacent warning that *parametric* g-formulae can be internally inconsistent with the causal null.

## Results

A teaching deck; the quantitative content is the toy example and described case studies.

- **Toy $`T=2`$ worked example (slides 11–18).** Naive "no adjustment" $`= 0\%`$; naive "adjust for $`L`$" $`= -20\%`$; **g-formula** $`\Pr(Y(0,0)=1) = 40\%`$, $`\Pr(Y(1,1)=1) = 60\%`$, so the **true effect $`= +20\%`$** (with $`\Pr(Y(0,1)=1) = 55\%`$, $`\Pr(Y(1,0)=1) = 50\%`$). The simulation analogue (Daniel et al., 2013; slides 39–41) generates data from a **true MSM** with parameters $`\gamma_0 = -0.5`$, $`\gamma_1 = -0.75`$, $`\gamma_{01} = 0.2`$ (the deck reserves $`\gamma`$ for the true/structural MSM; $`\beta`$ is the *biased adjusted-associational* model, whose slide-40 estimates $`\hat\beta_0 = -0.585`$, $`\hat\beta_1 = -0.746`$, $`\hat\beta_{01} = 0.258`$ differ from the true values, for $`\hat\beta_0`$ with a 95% CI, $`(-0.658, -0.511)`$, that excludes the true value): both the unadjusted and adjusted associational models fail, while g-computation/MSM recover the $`\gamma`$ truth.
- **RLPS diabetes case study (slides 59–60; Achy-Brou, Frangakis and Griswold, 2010, which slide 59 dates 2009).** Diabetes patients on active treatments; $`T = 3`$; $`n = 131{,}714`$; four treatment options (Insulin / Exenatide / both / other); outcomes = hospitalization rate and total health care cost; 3 baseline + 18 time-varying covariates; the goal is to compare sustained regimes (Insulin³, Exenatide³, Other³) adjusting for time-varying confounding via the longitudinal-PS regression.
- **Not summarized on this page: dynamic treatment regimes (slides 65-70).** The deck closes with regimes that assign treatment on the basis of time-varying as well as baseline covariates, and with a Bayesian, decision-theoretic way to find an optimal one (Zajonc, 2012).

## Figures

> The pictures from the slides and labs of this lecture course are not shown in this public edition, because they are teaching material of the course and carry no open licence that we found. The captions are kept, and the originals can be seen through the [course page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html).

The figure slides are noted: the time-varying-confounding **feedback DAGs** ($`A_1 \to L \to A_2 \to Y`$, with further arrows $`A_1 \to A_2`$, $`A_1 \to Y`$ and $`L \to Y`$; slides 5, 13, 15, 19), the toy **two-time-point assignment probability tree** (slide 9; $`Z`$ assignment, $`X^{obs}`$ intermediate), and the Daniel et al. (2013) **result tables** (slide 40, Table I, the naive analyses with and without adjusting for $`L_1`$; slide 41, Table III g-computation and Table V IPW estimates; *not* a plot; this deck's illustration is entirely tabular). The DAGs and the tree encode the treatment–confounder-feedback structure described in §Methods.

### Slide 5
*STA 640, Chapter 9, slide 5. Slide title: "Time-varying treatments: The challenge". Named below the title: Daniel et al. 2013, SIM.* (figure not shown)

### Slide 9
*STA 640, Chapter 9, slide 9. Caption on the slide, which has no title: "Example with treatment at two time points and sequentially ignorable assignment (Here $`Z`$ is the assignment, and $`X^{obs}`$ is the intermediate variable)". The slide gives no source.* (figure not shown)

### Slide 13
*STA 640, Chapter 9, slide 13. Slide title: "Assumption 1: Positivity/Overlap".* (figure not shown)

### Slide 15
*STA 640, Chapter 9, slide 15. Slide title: "Assumption 2: Sequential Ignorability (Robins, 1986)".* (figure not shown)

### Slide 19
*STA 640, Chapter 9, slide 19. Slide title: "g-computation".* (figure not shown)

## Limitations

- **Standard adjustment is wrong by construction.** With a treatment-affected confounder, both adjusting and not adjusting are biased (slides 2, 6, 12); for its illustrative analysis the deck names g-computation or MSM as the correct approach (slide 40), and it also names regression on the longitudinal PS history (slides 28, 57).
- **Parametric g-formula is model-heavy and risks the g-null paradox.** It needs models for the outcome *and every* time-varying confounder (slide 20); misspecification can bring bias (slide 25) and can lead to tests that reject a true causal null as the sample size increases (Robins, 2003).
- **IPTW/MSM is exposed to extreme weights.** Lack of longitudinal overlap is much more likely with large $`T`$ (slide 53); stabilized weights can help, but, "as we see in the cross-sectional setting, not a lot", and weight trimming or truncation (Cole and Hernán, 2008) is sensitive to the cutoff and leaves the target population ambiguous (slide 55); MSM is also *marginal* over time-varying confounders, so it cannot explore treatment–confounder interactions.
- **Positivity degrades with horizon.** As $`T`$ grows (or treatment is multi-valued), positivity is less likely to be satisfied (slide 14); as $`T`$ grows, the number of subjects following any given trajectory becomes insufficient (slide 31).
- **Balancing-weights / overlap extensions are open.** Generalizing the design-based overlap-weight ideas of Chapter 3.4 to the longitudinal MSM is unresolved (slide 56).

## Connections

Companion vault pages already present:

- [src-hernan-2020-what-if-ch20-treatment-confounder-feedback](src-hernan-2020-what-if-ch20-treatment-confounder-feedback.md) — the **direct counterpart**: *What If*'s chapter on **treatment–confounder feedback**, the exact structure (time-varying confounder affected by prior treatment) that makes standard adjustment fail and motivates the g-methods.
- [ip-weighting](../methods/ip-weighting.md) (uses) — IPTW with **stabilized weights** is the longitudinal generalization of the inverse-probability weighting of Chapter 3.4; the "stabilized weights" name was introduced there (Robins, Hernán and Brumback, 2000).
- [src-li-2024-sta640-ch03-4-observational-ps-weighting](src-li-2024-sta640-ch03-4-observational-ps-weighting.md) (uses) — the propensity score, IPW and CBPS, which this deck takes up for time-varying treatments, and the balancing/overlap weights, whose extension it calls an open question.
- [src-li-2024-sta640-ch03-5-observational-doubly-robust](src-li-2024-sta640-ch03-5-observational-doubly-robust.md) (uses) — the **doubly-robust / clever-covariate** estimator (Bang and Robins, 2005) whose longitudinal version is the DR-MSM here; it is a direct extension of the point-treatment doubly robust estimator.
- [src-li-2024-sta640-ch03-1-observational-outcome-regression](src-li-2024-sta640-ch03-1-observational-outcome-regression.md) — the unconfoundedness whose **sequential** generalization (sequential ignorability) is the identifying assumption.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) — sequential ignorability is the longitudinal, Robins-paradigm form of the conditional-exchangeability assumption.

Forward-references in prose:

- The Bayesian-causal chapter (Chapter 10) develops posterior-predictive imputation of missing potential outcomes, which is sketched here for time-varying treatments (Zajonc, 2012); censoring / survival outcomes connect to the causal-survival chapter (Chapter 11).

## Common confusions

Per CLAUDE.md § Disambiguation Dictionary (Tier 1 Q4):

- **Conditional exchangeability vs no unmeasured confounding** — **sequential ignorability** is the *longitudinal* version of conditional exchangeability: treatment at each time is unconfounded given the *evolving history*. It is the Robins-paradigm restatement of the same identifying idea, generalized across time.
- **Confounding vs selection bias** — conditioning on HbA1c, a treatment-affected confounder on the causal pathway (slide 6), both **blocks part of the effect** (over-adjustment for a mediator) *and* **risks inducing collider-stratification (selection) bias** — an illustration of why a covariate's *role* (confounder vs. mediator vs. collider) depends on the time structure, not its label.

Deck-internal distinctions worth flagging:

- **Time-varying vs time-fixed confounder** — a confounder *affected by prior treatment* cannot be adjusted for like a baseline covariate; the g-formula adjusts for it *as it evolves under the regime*, which standard regression cannot (slides 2, 6, 23).
- **g-formula vs MSM vs RLPS** — all estimate $`\mathbb{E}[Y(\bar a)]`$, identified under the same assumptions, but the parametric g-formula models the outcome *and all confounders* (most efficient in large samples if all models are correct, most model-dependent, prone to the g-null paradox); MSM models only the treatment (PS) and the structural mean (fewer models, not prone to the g-null paradox, but extreme-weight-prone); RLPS regresses on the PS history (a middle ground).
- **Structural (MSM) vs associational model** — $`\mathbb{E}[Y(\bar a)] = h(\bar a; \gamma)`$ (counterfactual mean) vs. $`\mathbb{E}[Y \mid \bar A = \bar a] = h(\bar a; \alpha)`$ (observed mean); they differ if there is time-varying confounding, and fitting the associational model directly is biased (slide 33).

## Quotes

> "[C]onditioning on HbA1c blocks some of the effect of the treatment and, in addition, conditioning on a consequence of treatment risks inducing collider-stratification bias" (slide 6, on treatment–confounder feedback)

> "Both approaches are incorrect for the goal - adjusting for $`L^{obs}`$ alone is not enough" (slide 12, on the toy example)

> The g-null paradox: "model misspecification leads to hypothesis tests that inevitably reject the null hypothesis as sample size increases, even when the causal null hypothesis is true" (slide 26, quoting Robins, 2003)

## Open Questions

- **`paradigm: Robins` (first such page in the STA 640 set).** Unlike Chapters 3–8 (Rubin / hybrid), this deck is squarely **Robins-paradigm**: g-formula / g-computation (Robins, 1986), marginal structural models and IPTW (Robins, Hernán and Brumback, 2000), sequential ignorability, the g-null paradox (Robins, 2003), and **treatment–confounder feedback** — the defining machinery of the Robins school for time-varying treatments. Tagged `paradigm: Robins` accordingly.
- **Estimand field set to `ATE`.** The deck's estimand is the **marginal causal effect of a treatment regime**, $`\mathbb{E}[Y(\bar a) - Y(\bar a')]`$ (e.g. always-high vs. always-low), which is an *average* (population-marginal) effect — recorded as `estimand: ATE`. The deck frames it as a **sustained-treatment-strategy** effect (the per-protocol / regime effect of the target-trial literature); since the schema enum has no "regime"/"sustained-strategy" value and the contrast is a population-average effect, `ATE` is used, with this regime framing noted (a candidate companion to `per-protocol` if longitudinal-regime sources recur).
- **Notation switch (deliberate).** The deck **explicitly switches** from the earlier $`Z`$ (treatment) / $`X`$ (covariate) to $`A_t`$ (treatment) / $`L_t`$ (time-varying confounder), with $`H_{i,t}`$ the history and overbars for histories — to match the longitudinal / Robins / *What If* literature (slide 7). This page follows the deck's $`A`$/$`L`$/$`H`$ notation throughout.
- **Earliest deck-authoring date in the set (2022-04-07).** This deck's PDF metadata predates the others (most are 2024–2026), consistent with the evolving multi-year deck set; recorded only to explain the `deck_authored: 2022-04-07` field.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

