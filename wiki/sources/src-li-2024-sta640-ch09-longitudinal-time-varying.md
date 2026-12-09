---
title: "STA 640 — Chapter 9: Sequential / longitudinal treatments"
type: source
tags: [slides, STA640, fan-li, duke, longitudinal, time-varying-treatment, g-formula, g-computation, MSM, IPTW, sequential-ignorability, treatment-confounder-feedback, time-varying-confounding]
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
paradigm: Robins
estimand: ATE
url: https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html
deck_chapter: "9"
deck_title: "Sequential/Longitudinal Treatments"
deck_pages: 73
deck_authored: 2022-04-07
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-25 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-07-24, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html)

# STA 640 — Chapter 9: Sequential / longitudinal treatments

## TL;DR

The first **Robins-paradigm** deck: estimating the effect of a **time-varying treatment** $`\bar A = (A_1, \dots, A_T)`$ on a later outcome when confounders are **time-varying and themselves affected by past treatment** (e.g. HbA1c in a diabetes study both *responds to* the antiglycaemic drug and *predicts* future dosing and cardiac events). The central lesson: **standard regression adjustment fails** — *not* conditioning on the time-varying confounder $`L`$ leaves confounding, while *conditioning* on it (a treatment-affected covariate on the causal pathway) **blocks part of the effect and induces collider-stratification bias**. A toy $`T=2`$ example makes it concrete: the naive "don't adjust" gives $`60\%-60\% = 0`$ and the naive "adjust" gives $`60\%-80\% = -20\%`$ — **both wrong** — whereas the correct answer is **$`+20\%`$**. Under **positivity** and **sequential ignorability** $`\{Y(\bar a_t)\ \forall \bar a_t\} \perp\!\!\!\perp A_{i,t} \mid H_{i,t}`$ (Robins, 1986 — the potential outcomes *for all regimes* are independent of treatment given history), the effect is identified by the **g-formula / g-computation** $`\Pr(Y(\bar a_T)) = \sum_{\bar L} \Pr(Y^{obs} \mid \bar L, \bar A = \bar a)\prod_t \Pr(L_t \mid \text{history})`$ — an outcome-modeling approach, operationalized parametrically by Monte Carlo (Keil et al., 2014), with the caveat of the **g-null paradox** (model misspecification can reject the causal null *a priori*; Robins, 2003). To beat the curse of dimensionality, the **longitudinal propensity score** $`e_t = \Pr(A_t=1 \mid \bar A_{t-1}, \bar L_t)`$ enables two routes: **marginal structural models (MSM)** (Robins, Hernán and Brumback, 2000) fit by **IPTW** with **stabilized weights** $`\mathrm{SW} = \prod_t \frac{P(A_t \mid \bar A_{t-1})}{P(A_t \mid \bar A_{t-1}, \bar L_t)}`$ (the structural model $`\mathbb{E}[Y(\bar a)] = h(\bar a; \gamma)`$, marginal over time-varying confounders); and **regression on the longitudinal-PS history** (Achy-Brou, Frangakis and Griswold, 2010). **Doubly-robust MSM** (Bang and Robins, 2005) augments the iterated-conditional-expectation g-formula by a "clever covariate." MSM avoids the g-null paradox and needs fewer models, but is exposed to **extreme weights** under poor longitudinal overlap (worsening with $`T`$).

## Background

This is Chapter 9 of STA 640 (Fan Li, Duke) — the first deck on **longitudinal** causal inference, where treatment, covariates, and outcomes are repeatedly measured over time. **Notation switches** (to match the longitudinal literature): treatment $`A_t`$ (was $`Z`$), time-varying confounder $`L_t`$ (was $`X`$), with history $`H_{i,t} = (A_1, \dots, A_{t-1}; L_1, \dots, L_{t-1})`$ and overbar for histories $`\bar a_t = (a_1, \dots, a_t)`$. The motivating example (Daniel et al., 2013): type-II diabetes patients on two antiglycaemic drugs, followed with repeated HbA1c, BP, cholesterol, BMI; the goal is the effect on HbA1c / cardiac risk. **HbA1c is a time-varying confounder** — high HbA1c raises the dose *and* the cardiac risk — but it is *also affected by* the treatment (an effective drug lowers it), so it lies **on the causal pathway**; this **treatment–confounder feedback** is the defining difficulty.

## Methods

**The toy example and why standard adjustment fails (slides 7–12).** Cancer patients seen at two visits: treatment $`A_1`$, then cancer progression $`L^{obs}`$, then treatment $`A_2`$, then outcome $`Y`$; four potential outcomes $`\{Y(1,1), Y(1,0), Y(0,1), Y(0,0)\}`$. Target: $`\Pr(Y(1,1)=1) - \Pr(Y(0,0)=1)`$. **Approach 1** ("don't condition on $`L`$, it's an intermediate"): $`\Pr(Y=1 \mid A_1{=}1, A_2{=}1) - \Pr(Y=1 \mid A_1{=}0, A_2{=}0) = 60\% - 60\% = 0`$ — **biased** (uncontrolled confounding via $`L`$). **Approach 2** ("condition on $`L`$, it drove $`A_2`$"): $`\Pr(Y=1 \mid A_1{=}1, A_2{=}1, L{=}1) - \Pr(Y=1 \mid A_1{=}0, A_2{=}0, L{=}1) = 60\% - 80\% = -20\%`$ — **also biased** (conditioning on the treatment-affected $`L`$ blocks part of the effect and opens a collider path). Adjusting for $`L`$ alone is *not enough*.

**Assumptions (slides 13–15).** **Positivity** $`P(A_1=a_1) > 0`$ and $`P(A_2=a_2 \mid A_1, L) > 0`$ (harder to satisfy as $`T`$ grows or with multi-valued treatment). **Sequential ignorability** (Robins, 1986): $`\{Y_i(\bar a_t)\ \forall \bar a_t\} \perp\!\!\!\perp A_{i,t} \mid H_{i,t}`$ (the potential outcomes for *all* regimes $`\bar a_t`$) — treatment at each time is as-good-as-random given the observed past (covariate + intermediate-outcome history).

**The g-formula / g-computation (slides 16–20; Robins, 1986).** Sequential ignorability + consistency + the law of total probability give the **identifiability** chain (eqs. 1–5) and the **g-formula**:
```math
\Pr(Y(\bar a_T)) = \sum_{\bar L} \Pr(Y^{obs} \mid \bar L, \bar A = \bar a_T)\,\Pr(L_2 \mid A_1 = a_1)\cdots\Pr(L_T \mid A_1 = a_1, L_2, A_2, \dots),
```
weighting the outcome by the *covariate history under the regime*. On the toy example, $`\Pr(Y(0,0)=1) = \sum_{L} \Pr(Y^{obs}=1 \mid A_1{=}0, L, A_2{=}0)\Pr(L \mid A_1{=}0) = 0\%(50\%) + 80\%(50\%) = \mathbf{40\%}`$; similarly $`\Pr(Y(1,1)=1) = 60\%`$, so the causal effect is $`60\% - 40\% = \mathbf{+20\%}`$ — the **correct** answer the two naive approaches missed (also $`\Pr(Y(0,1)) = 55\%`$, $`\Pr(Y(1,0)) = 50\%`$). It is an **outcome-modeling** approach requiring models for the outcome *and* for each time-varying confounder.

**Parametric g-formula & the g-null paradox (slides 21–26).** Operationalize by fitting pooled (over persons/time) models for each confounder $`L_t`$ and the outcome $`Y_T`$, then **Monte Carlo** simulating the regime forward and averaging (Keil et al., 2014). Pitfalls: the confounder/outcome models may be mutually **incompatible**, and are "practically certain to be misspecified" (Bang and Robins, 2005). The **g-null paradox** (Robins, 2003): model misspecification makes hypothesis tests **reject the causal null as $`n \to \infty`$ even when it is true** — the model form can rule out the null *a priori*; mitigated by flexible modeling, and assessable in the Bayesian g-formula (Keil et al., 2018).

**Longitudinal propensity score & dimension reduction (slides 27–28).** With $`T`$ large the g-formula's covariate dimension explodes. Define the **longitudinal propensity score** $`e_{it} = \Pr(A_{it} = 1 \mid H_{it})`$, $`H_{it} = (\bar L_{it}, \bar A_{i,t-1})`$. Under sequential ignorability it suffices to adjust for the **PS history** rather than the full covariate history: $`\{Y_i(\bar a_t)\} \perp\!\!\!\perp A_{i,t} \mid e_{i,1}, A_{i,1}, \dots, e_{i,t-1}, A_{i,t-1}`$ (eq. 6) — a major dimension reduction, enabling **weighting (MSM)** or **regression on the PS history**.

**Marginal structural models (slides 31–42; Robins, Hernán and Brumback, 2000).** With $`2^{T+1}`$ treatment paths, characterizing all $`\mathbb{E}[Y(\bar a)]`$ is infeasible; an **MSM** simplifies via a GLM $`\mathbb{E}[Y(\bar a)] = h(\bar a; \gamma)`$ (the deck's structural-parameter symbol $`\gamma`$), e.g. $`h(\bar a; \gamma) = \gamma_1 + \gamma_2 \operatorname{cum}(\bar a)`$ with $`\operatorname{cum}(\bar a) = \sum_t a(t)`$ (optionally + baseline effect modifiers $`V \subseteq L_0`$). An MSM is a **structural** model (of the counterfactual mean), distinct from the **associational** model $`\mathbb{E}(Y \mid \bar A = \bar a) = h(\bar a; \alpha)`$, which is *biased* under time-varying confounding. **IPTW** recovers the MSM: the **stabilized weights**
```math
\mathrm{SW}_i = \prod_{t=0}^{T} \frac{P(A_t = A_t^{obs} \mid \bar A_{t-1})}{P(A_t = A_t^{obs} \mid \bar A_{t-1}, \bar L_t)}
```
(unstabilized = numerator 1; $`\mathrm{SW}\text{-}V`$ puts $`V`$ in the numerator), and the MSM parameters solve the weighted score equation $`\sum_i \mathrm{SW}_i \cdot S(Y_i^{obs}, A_{i0}, A_{i1}; \gamma) = 0`$ (a weighted GLM, e.g. `svyglm`). Procedure: build the outcome MSM + per-time PS models; check **overlap** at each time and trim non-overlap; compute SW; fit the weighted regression. Case study: **Hernán, Brumback and Robins (2000)** — the zidovudine/HIV-survival *application* paper (Epidemiology 561–570) — via a **marginal structural Cox model** (distinct from the same-year methodology paper Robins, Hernán and Brumback, 2000, Epidemiology 550–560, cited above for the MSM framework).

**Doubly-robust MSM (slides 44–52; Bang and Robins, 2005).** IPTW alone is inefficient and biased if the weights are wrong. The **iterated-conditional-expectation (ICE)** g-formula can fit the MSM, and augmenting its sequential regressions with a **"clever covariate"** $`\bar\pi_t^{-1}(\hat\beta)`$, where $`\bar\pi_t(\hat\beta) = \prod_{k=0}^{t} P(A_k = A_k^{obs} \mid \bar A_{k-1}, \bar L_k; \hat\beta)`$ (cumulative inverse-PS; $`\hat\beta`$ is the PS-model estimate, the longitudinal analogue of the point-treatment clever covariate of Chapter 3.5 — the deck's "Lecture 7") yields a **doubly-robust** MSM estimator — consistent if *either* the sequence of PS models *or* the sequence of outcome models is correct, and **semiparametric efficient** when both are. (Operationalized by repeated pseudo-outcome imputation: expand the data $`2^t`$-fold at each backward step, fit OLS with the clever covariate, until all $`2^{T+1}`$ potential outcomes are imputed and averaged.)

**Other estimators & extensions (slides 53–73).** **Covariate-balancing PS** (Imai and Ratkovic, 2015) and residual balancing (Zhou and Wodtke, 2020) bypass extreme weights by directly balancing; whether the **balancing-weights / overlap-weights** family (Chapter 3.4) extends to MSMs is an **open question** (the tilting on time-varying confounders is conceptually fraught). **Regression on the longitudinal PS (RLPS)** (Achy-Brou, Frangakis and Griswold, 2010): a g-computation-style identity in the PS history (eq. 8) — more efficient than weighting if correctly specified, less sensitive to extreme weights, but needs models for the PS distributions. **Loss to follow-up** is handled by an extra IPW-of-censoring factor under MAR. **Bayesian** longitudinal inference (Zajonc, 2012) imputes the missing potential outcomes via posterior prediction.

## Identification

The deck's identification core is **sequential ignorability** (Robins, 1986) plus **longitudinal positivity** — the time-varying analogues of unconfoundedness and overlap, conditioning on the *evolving history* $`H_{i,t}`$. The decisive subtlety, distinguishing this from all earlier chapters: **the adjustment set is dynamic and the time-varying confounder is on the causal pathway**, so neither "always adjust" nor "never adjust" identifies the effect — only the **g-formula** (and its IPTW/MSM and regression-on-PS equivalents), which adjusts for the confounder history *as it would evolve under the regime*, does. Identification holds for any treatment **regime** $`\bar a`$ (giving the marginal $`\mathbb{E}[Y(\bar a)]`$), and the dimension reduction to the **longitudinal propensity score** (eq. 6) preserves it while making estimation feasible. The g-null paradox is an identification-adjacent warning that *parametric* g-formulae can be internally inconsistent with the causal null.

## Results

A teaching deck; the quantitative content is the toy example and described case studies.

- **Toy $`T=2`$ worked example (slides 11–18).** Naive "no adjustment" $`= 0\%`$; naive "adjust for $`L`$" $`= -20\%`$; **g-formula** $`\Pr(Y(0,0)) = 40\%`$, $`\Pr(Y(1,1)) = 60\%`$, so the **true effect $`= +20\%`$** (with $`\Pr(Y(0,1)) = 55\%`$, $`\Pr(Y(1,0)) = 50\%`$). The simulation analogue (Daniel et al., 2013) generates data from a **true MSM** with parameters $`\gamma_0 = -0.5`$, $`\gamma_1 = -0.75`$, $`\gamma_{01} = 0.2`$ (the deck reserves $`\gamma`$ for the true/structural MSM; $`\beta`$ is the *biased adjusted-associational* model, whose slide-40 estimates $`\hat\beta_0 = -0.585`$, $`\hat\beta_1 = -0.746`$, $`\hat\beta_{01} = 0.258`$ miss the truth): both the unadjusted and adjusted associational models fail, while g-computation/MSM recover the $`\gamma`$ truth.
- **RLPS diabetes case study (slides 59–60; Achy-Brou, Frangakis and Griswold, 2010).** Diabetes patients on active treatments; $`T = 3`$; $`n = 131{,}714`$; four treatment options (Insulin / Exenatide / both / other); outcomes = hospitalization rate and total cost; 3 baseline + 18 time-varying covariates; the goal is to compare sustained regimes (Insulin³, Exenatide³, Other³) adjusting for time-varying confounding via the longitudinal-PS regression.

## Figures

Per the per-deck figure policy (Convention 11; default skip for slide decks), no bitmaps are curated; the figure slides are noted: the time-varying-confounding **feedback DAGs** ($`A_1 \to L \to A_2 \to Y`$, slides 5, 13, 15, 19), the toy **two-time-point assignment probability tree** (slide 9; $`Z`$ assignment, $`X^{obs}`$ intermediate), and the Daniel et al. (2013) **result tables** (slide 41 — Table III g-computation and Table V IPW estimates, *not* a plot; this deck's illustration is entirely tabular), all of which encode the treatment–confounder-feedback structure described in §Methods.

## Limitations

- **Standard adjustment is wrong by construction.** With a treatment-affected confounder, both adjusting and not adjusting are biased; only g-methods work (slides 6, 12, 40) — the foundational warning of the chapter.
- **Parametric g-formula is model-heavy and risks the g-null paradox.** It needs correct models for the outcome *and every* time-varying confounder; misspecification can reject the causal null asymptotically (Robins, 2003).
- **IPTW/MSM is exposed to extreme weights.** Longitudinal overlap is hard (worse with $`T`$); stabilized weights help "but not a lot," and trimming/truncation is ad hoc (Cole and Hernán, 2008); MSM is also *marginal* over time-varying confounders, so it cannot explore treatment–confounder interactions.
- **Positivity degrades with horizon.** As $`T`$ grows (or treatment is multi-valued), positivity is less plausible and few subjects follow any given trajectory (slides 14, 31).
- **Balancing-weights / overlap extensions are open.** Generalizing the design-based overlap-weight ideas of Chapter 3.4 to the longitudinal MSM is unresolved (slide 56).

## Connections

Companion vault pages already present:

- [src-hernan-2020-what-if-ch20-treatment-confounder-feedback](src-hernan-2020-what-if-ch20-treatment-confounder-feedback.md) — the **direct counterpart**: *What If*'s chapter on **treatment–confounder feedback**, the exact structure (time-varying confounder affected by prior treatment) that makes standard adjustment fail and motivates the g-methods.
- [ip-weighting](../methods/ip-weighting.md) (uses) — IPTW with **stabilized weights** is the longitudinal generalization of the inverse-probability weighting of Chapter 3.4; the "stabilized weights" name was introduced there (Robins, Hernán and Brumback, 2000).
- [src-li-2024-sta640-ch03-4-observational-ps-weighting](src-li-2024-sta640-ch03-4-observational-ps-weighting.md) (uses) — the propensity score, IPW, balancing/overlap weights, and CBPS that this deck generalizes to time-varying treatments (the overlap-weight extension being an open question).
- [src-li-2024-sta640-ch03-5-observational-doubly-robust](src-li-2024-sta640-ch03-5-observational-doubly-robust.md) (uses) — the **doubly-robust / clever-covariate** estimator (Bang and Robins, 2005) whose longitudinal version is the DR-MSM here; the point-treatment AIPW is the $`T=1`$ special case.
- [src-li-2024-sta640-ch03-1-observational-outcome-regression](src-li-2024-sta640-ch03-1-observational-outcome-regression.md) — the unconfoundedness whose **sequential** generalization (sequential ignorability) is the identifying assumption.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) — sequential ignorability is the longitudinal, Robins-paradigm form of the conditional-exchangeability assumption.

Forward-references in prose (target pages not yet ingested):

- The Bayesian-causal chapter (Chapter 10) develops the posterior-predictive imputation (Zajonc, 2012) sketched here; censoring / survival outcomes connect to the causal-survival chapter (Chapter 11).

## Common confusions

Related distinctions:

- **Conditional exchangeability vs no unmeasured confounding** — **sequential ignorability** is the *longitudinal* version of conditional exchangeability: treatment at each time is unconfounded given the *evolving history*. It is the Robins-paradigm restatement of the same identifying idea, generalized across time.
- **Confounding vs selection bias** — conditioning on a treatment-affected confounder both **blocks part of the effect** (over-adjustment for a mediator) *and* **induces collider-stratification (selection) bias** — the deck's central illustration of why a covariate's *role* (confounder vs. mediator vs. collider) depends on the time structure, not its label.

Deck-internal distinctions worth flagging:

- **Time-varying vs time-fixed confounder** — a confounder *affected by prior treatment* cannot be adjusted for like a baseline covariate; the g-formula adjusts for it *as it evolves under the regime*, which standard regression cannot (slides 2, 6).
- **g-formula vs MSM vs RLPS** — all identify $`\mathbb{E}[Y(\bar a)]`$ under the same assumptions, but g-formula models the outcome *and all confounders* (most efficient, most model-dependent, prone to the g-null paradox); MSM models only the treatment (PS) and the structural mean (fewer models, no g-null paradox, but extreme-weight-prone); RLPS regresses on the PS history (a middle ground).
- **Structural (MSM) vs associational model** — $`\mathbb{E}[Y(\bar a)] = h(\bar a; \gamma)`$ (counterfactual mean) vs. $`\mathbb{E}[Y \mid \bar A = \bar a] = h(\bar a; \alpha)`$ (observed mean); they coincide *only* without time-varying confounding, and fitting the associational model directly is biased (slide 33).

## Quotes

> "Conditioning on HbA1c blocks some of the effect of the treatment and, in addition, conditioning on a consequence of treatment risks inducing collider-stratification bias." (slide 6, on treatment–confounder feedback)

> "Both approaches are incorrect for the goal — adjusting for $`L^{obs}`$ alone is not enough." (slide 12, on the toy example)

> The g-null paradox: "model misspecification leads to hypothesis tests that inevitably reject the null hypothesis as sample size increases, even when the causal null hypothesis is true." (slide 26, quoting Robins, 2003)

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

## Open Questions

- **`paradigm: Robins` (first such page in the STA 640 set).** Unlike Chapters 3–8 (Rubin / hybrid), this deck is squarely **Robins-paradigm**: g-formula / g-computation (Robins, 1986), marginal structural models and IPTW (Robins, Hernán and Brumback, 2000), sequential ignorability, the g-null paradox (Robins, 2003), and **treatment–confounder feedback** — the defining machinery of the Robins school for time-varying treatments. Tagged `paradigm: Robins` accordingly.
- **Estimand field set to `ATE`.** The deck's estimand is the **marginal causal effect of a treatment regime**, $`\mathbb{E}[Y(\bar a) - Y(\bar a')]`$ (e.g. always-high vs. always-low), which is an *average* (population-marginal) effect — recorded as `estimand: ATE`. The deck frames it as a **sustained-treatment-strategy** effect (the per-protocol / regime effect of the target-trial literature); since the schema enum has no "regime"/"sustained-strategy" value and the contrast is a population-average effect, `ATE` is used, with this regime framing noted (a candidate companion to `per-protocol` if longitudinal-regime sources recur).
- **Notation switch (deliberate).** The deck **explicitly switches** from the earlier $`Z`$ (treatment) / $`X`$ (covariate) to $`A_t`$ (treatment) / $`L_t`$ (time-varying confounder), with $`H_{i,t}`$ the history and overbars for histories — to match the longitudinal / Robins / *What If* literature (slide 7). This page follows the deck's $`A`$/$`L`$/$`H`$ notation throughout.
- **Earliest deck-authoring date in the set (2022-04-07).** This deck's PDF metadata predates the others (most are 2024–2026), consistent with the evolving multi-year deck set; recorded only to explain the `deck_authored: 2022-04-07` field.
