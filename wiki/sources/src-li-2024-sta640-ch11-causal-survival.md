---
title: "STA 640 — Chapter 11: Causal inference with survival outcomes"
type: source
tags: [slides, STA640, fan-li, duke, survival, time-to-event, hazard-ratio, RMST, censoring, propensity-score, overlap-weights, IPCW, ATE]
created: 2026-06-25
last_updated: 2026-12-28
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
estimand: ATE
url: https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html
deck_chapter: "11"
deck_title: "Causal Inference with Survival Outcomes"
deck_pages: 35
deck_authored: 2024-04-19
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-25 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-28, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html)

# STA 640 — Chapter 11: Causal inference with survival outcomes

## TL;DR

Chapter 11, the last deck in the vault's ingested STA 640 ch01–ch11 set, applies causal inference to **time-to-event (survival)** outcomes, which are often **right-censored** and need special handling. Its headline argument: the **hazard ratio is not a causal estimand** (except under the null), even in a randomized trial. Because the hazard at time $`t`$ is defined among the **at-risk set** (those who haven't yet failed), and treatment **differentially depletes** that set ("depletion of susceptibles"), the HR compares two **non-comparable, post-treatment-selected** populations — a built-in **selection bias** (Hernán, 2010; Martinussen et al., 2020) — and proportional hazards will not hold with enough data or time. The **better, genuinely causal estimands** (on the potential failure times $`T(1), T(0)`$, under SUTVA) are on the **survival-function scale** (Mao et al., 2018): the **survival probability causal effect** $`\Delta^{SPCE}(t) = S^{(1)}(t) - S^{(0)}(t)`$; the **average causal effect** $`\Delta^{ACE} = \int \Delta^{SPCE}(t)\,dt = \mathbb{E}[T(1)] - \mathbb{E}[T(0)]`$ (a mean-survival-time difference, *rarely identifiable* under censoring); and the **restricted average causal effect** $`\Delta^{RACE} = \mathbb{E}[\min\{T(1), t^*\}] - \mathbb{E}[\min\{T(0), t^*\}]`$ (a **restricted-mean-survival-time, RMST**, difference up to $`t^*`$ — the practical estimand). Estimation **combines standard survival estimators with propensity-score weighting**: under unconfoundedness + overlap + independent censoring, $`S^{(z)}(t)`$ is obtained by a **weighted Kaplan–Meier** using any balancing weight (IPW, ATT, **overlap weights**). When censoring depends on covariates, a **second weight (IPCW)** is needed on top of the **IPTW** — *IPTW alone is not enough* — giving the IPTW+IPCW estimator (Cheng et al., 2022) with the censoring survival $`K_c^{(z)}(t, X)`$ modeled by Weibull/Cox; **overlap weights are the optimal** balancing weight under some conditions. If censoring is **dependent** through unmeasured common causes of an intercurrent event and the outcome, neither suffices and **principal stratification** is required.

## Background

This is Chapter 11 of STA 640 (Fan Li, Duke), on **survival / time-to-event** outcomes (part of the slides written by **Laine Thomas**). Survival outcomes are common in comparative-effectiveness research and are often **incompletely observed due to right-censoring**. The "[s]tandard (but questionable) practice" is **weighted Cox regression for a causal hazard ratio**, but the deck's thesis (following Hernán, 2010) is that the HR's treatment coefficient **usually has no causal interpretation**; the chapter instead develops potential-outcome survival estimands estimated by combining survival methods with propensity-score weighting. (Note: this deck lacks the uniform "STA 640 / Chapter 11" beamer header of the other decks — its title slide reads simply "Causal Inference with Survival Outcomes.")

## Methods

Notation: treatment $`Z \in \{0,1\}`$, covariates $`X`$, failure time $`T`$, censoring time $`C`$, observed $`Y = T \wedge C`$, censoring indicator $`\delta = \mathbf{1}\{T \le C\}`$; observed data $`O = (Z, X, Y, \delta)`$; potential failure/censoring times $`T(z), C(z)`$ with $`T = ZT(1) + (1-Z)T(0)`$ (SUTVA).

**Why the hazard ratio is not causal (slides 4–7).** A Cox model $`\lambda(t \mid Z) = \lambda_0(t)\exp(\beta Z)`$ has $`\exp(\beta)`$ = the HR. Its interpretation in a randomized trial (Martinussen et al., 2020) is $`\exp(\beta) = \frac{\lim_{h\to0}\Pr(t \le T(1) \le t+h \mid T(1) \ge t)}{\lim_{h\to0}\Pr(t \le T(0) \le t+h \mid T(0) \ge t)}`$ (the deck's limit variable $`h`$ and two-sided window $`t \le T(z) \le t+h`$, slide 5) — but the numerator and denominator condition on **different, post-treatment risk sets** $`\{T(1) \ge t\}`$ vs. $`\{T(0) \ge t\}`$, equal only under the null. With a non-zero effect, treatment **depletes the susceptibles differentially**, so the HR compares non-comparable groups — a **built-in post-treatment selection bias** (Hernán, 2010) — and **proportional hazards will not hold** with enough time/data. "The causal interpretation of the hazard ratio is problematic even in a randomized study." Better estimands: cumulative survival probabilities, mean survival time, and **RMST**.

**Marginal hazard ratio (slides 8–9).** If one insists on an HR, the **marginal HR** (Austin, 2013) $`\exp(\beta_{MHR})`$ is the target of a misspecified marginal Cox model $`\lambda(t \mid Z) = \lambda_0(t)\exp(\beta_{MHR} Z)`$ — the HR one would get from a "gigantic, randomized clinical trial." It is estimated by fitting a weighted Cox model with $`Z`$ as the only covariate (weights = IPW/OW/any balancing weight), unbiased for the MHR by simulation, with bootstrap/sandwich variance — but inheriting all the MHR's non-causal limitations.

**Survival causal estimands (slides 10–14; Mao et al., 2018).** A "cultural difference": causal inference starts from the **estimand**, survival analysis from a **model**. The counterfactual survival functions are $`S^{(z)}(t \mid X) = \Pr(T(z) \ge t \mid X)`$ and $`S^{(z)}(t) = \mathbb{E}[S^{(z)}(t \mid X)]`$ (the deck uses the non-strict $`\ge t`$, slide 11). Then:
- **Survival probability causal effect (SPCE):** $`\Delta^{SPCE}(t) = S^{(1)}(t) - S^{(0)}(t)`$ — compare survival probabilities at $`t`$, or whole survival curves over $`[0, t_{max}]`$, with $`t_{max}`$ the maximum available follow-up.
- **Average causal effect (ACE):** $`\Delta^{ACE} = \int_0^\infty S^{(1)}(t)\,dt - \int_0^\infty S^{(0)}(t)\,dt = \int_0^\infty \Delta^{SPCE}(t)\,dt = \mathbb{E}[T(1)] - \mathbb{E}[T(0)]`$ — a mean-survival-time difference, **rarely identifiable** under right-censoring (the tail of $`S`$ is unobserved).
- **Restricted average causal effect (RACE):** $`\Delta^{RACE} = \int_0^{t^*} S^{(1)}(t)\,dt - \int_0^{t^*} S^{(0)}(t)\,dt = \mathbb{E}[\min\{T(1), t^*\}] - \mathbb{E}[\min\{T(0), t^*\}]`$ — a **restricted-mean-survival-time (RMST)** difference up to a horizon $`t^*`$ (e.g. "the average event time over the next $`t^* = 5`$ years would be 6 months greater if everyone were treated versus no one were treated"). All are defined on the **entire** population (nothing conditioned on) and extend to any **weighted** target population (expectations under the weighted distribution).

**Assumptions (slide 15).** (A1) **unconfoundedness** $`\{T(1), T(0)\} \perp\!\!\!\perp Z \mid X`$; (A2) **overlap** $`0 < e(X) = \Pr(Z=1 \mid X) < 1`$; (A3) **independent / non-informative censoring** $`C(z) \perp\!\!\!\perp T(z)`$ — progressively relaxed to **conditionally independent** $`C(z) \perp\!\!\!\perp T(z) \mid \mathbf{X}_C, Z = z`$ (the deck's censoring-covariate set $`\mathbf{X}_C`$) and then to **dependent** censoring conditional on measured time-varying covariates.

**Weighted estimators — independent censoring (slides 16–17).** Under independent censoring, $`\hat S^{(z)}(t)`$ is a **weighted Kaplan–Meier** with any balancing weight (Cole and Hernán, 2004; Xie and Liu, 2005; Conner et al., 2019 for RMST; the KM as an inverse-probability-of-censoring weighted average — Satten and Datta, 2001), and $`\hat\Delta = \int_0^{t^*}\hat\Delta^{SPCE}(t)\,dt`$.

**Conditionally independent censoring — IPTW + IPCW (slides 18–26; Cheng et al., 2022).** When censoring depends on covariates, IPTW (which pseudo-randomizes $`Z`$) is **not enough** — a **second weight, IPCW** (inverse-probability-of-censoring), pseudo-randomizes the censoring. With $`K_c^{(z)}(t, X) = \Pr(C(z) \ge t \mid X) = \Pr(C \ge t \mid X, Z=z)`$ the conditional censoring survival, the estimand is identified at observed failure times:
```math
S^{(1)}(t) = 1 - \mathbb{E}\!\left[\frac{Z_i \delta_i \mathbf{1}\{Y_i \le t\}}{e(X_i)\,K_c^{(1)}(Y_i, X_i)}\right] \Big/ \mathbb{E}\!\left[\frac{Z_i}{e(X_i)}\right]
```
("essentially 1 minus the weighted CDF"; $`S^{(0)}`$ analogous with $`Z \to 1-Z`$, $`e \to 1-e`$). $`K_c`$ is fit by Weibull/Cox, $`e(X)`$ as usual; the estimator is consistent and asymptotically normal **for any balancing weight**, with closed-form M-estimation sandwich variance or bootstrap. Crucially, **overlap weights (OW) are the optimal** member of the balancing-weight family (under some conditions), and simulations show "substantial efficiency improvement for OW compared to IPW when overlap is moderate or poor" — generalizing the balancing-weight / tilting-function framework of Chapter 3.4 to survival. The **confounding covariates $`\mathbf{X}`$ and censoring covariates $`\mathbf{X}_C`$ may differ** (clinical risk factors vs. censoring-related factors; the deck's symbols), but as long as both are **pre-treatment**, one can include them all in one covariate set.

**Dependent censoring (slides 31–34).** If $`\mathbf{X}_C`$ arises **post-treatment** (e.g. drug side-effects), the censoring score must condition on potential post-treatment covariates. If censoring is driven by an **intercurrent event** whose common causes with the outcome are **unmeasurable** (the full longitudinal disease process), censoring is **dependent** and conditioning on measured covariates is **insufficient** — an "[e]ntirely different methodology" is required: **principal stratification** (Chapter 6.2). The take-home: **confounding bias and censoring bias are different** and require thinking about the causal structure of censoring (its common causes with the outcome).

## Identification

The estimands are identified on the **potential failure times** under three assumptions, of which the deck relaxes the third step by step: **unconfoundedness + overlap** (as in all observational chapters) handle **confounding** (via PS/balancing weights), while a **censoring** assumption handles the *separate* censoring bias. Under **independent censoring**, a weighted Kaplan–Meier identifies $`S^{(z)}(t)`$; under **conditionally independent censoring**, the **IPTW+IPCW** double weighting identifies it (Cheng et al., 2022), with the censoring survival $`K_c^{(z)}`$ as an extra nuisance; under **dependent censoring** through unmeasured common causes of an intercurrent event and the outcome, the estimand is **not identified** by covariate adjustment and one must change the estimand/method (principal stratification). A recurring identification subtlety: the **confounding** and **censoring** adjustment sets ($`\mathbf{X}`$, $`\mathbf{X}_C`$) are conceptually distinct (different DAG roles) though often overlapping. The **hazard ratio**, by contrast, is *not* identified as a causal contrast at all (except under the null) — the chapter's central negative result.

## Results

A teaching deck; one fully-described application.

- **COMPARE-UF fibroid registry (slides 27–29; Cheng et al., 2022, *AJE*).** Comparing minimally invasive **hysterectomy (506 patients)** vs. **myomectomy (213 patients)** for symptomatic leiomyomas (women ≥ 30, not trying to conceive); outcome = **time from procedure to returning to work**, administratively censored at 60 days (≈ 10% censored). The PS is a logistic model on age/race/insurance/diagnosis-time/symptoms/etc.; censoring scores are Weibull regressions within each arm; **overlap is limited** (hysterectomy patients are older and more often multiparous). Comparing **IPTW vs. OW** weighting shows a **big difference in variance** (OW much more efficient under the limited overlap) — the practical payoff of the overlap-weight survival estimator. (This is the same **COMPARE-UF** registry as the Chapter-4.1 subgroup analysis, here with a different, time-to-event outcome.)

## Figures

> The pictures from the slides and labs of this lecture course are not shown in this public edition, because they are teaching material of the course and carry no open licence that we found. The captions are kept, and the originals can be seen through the [course page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html).

Some of the figure slides are noted: the censoring **DAGs** (random / conditionally-independent / dependent censoring; slides 16, 19–21, 30–32) that distinguish confounding from censoring bias, and the COMPARE-UF **weighted survival curves** under IPTW vs. OW (slide 29, "big difference in variance"), summarized under §Results.

### Slide 16
*STA 640, Chapter 11, slide 16. Slide title: "Independent/Non-informative censoring".* (figure not shown)

### Slide 19
*STA 640, Chapter 11, slide 19. Slide title: "Conditionally independent censoring".* (figure not shown)

### Slide 20
*STA 640, Chapter 11, slide 20. Slide title: "Conditionally independent censoring".* (figure not shown)

### Slide 21
*STA 640, Chapter 11, slide 21. Slide title: "Conditionally independent censoring".* (figure not shown)

### Slide 28
*STA 640, Chapter 11, slide 28. Slide title: "Example: COMPARE-UF". The slide gives no source.* (figure not shown)

### Slide 29
*STA 640, Chapter 11, slide 29. Slide title: "Example: COMPARE-UF". Text under the picture: "Left: IPTW; Right: OW. Big difference in variance." The slide gives no source.* (figure not shown)

### Slide 30
*STA 640, Chapter 11, slide 30. Slide title: "Conditionally independent censoring extensions".* (figure not shown)

### Slide 31
*STA 640, Chapter 11, slide 31. Slide title: "Conditionally independent censoring extensions".* (figure not shown)

### Slide 32
*STA 640, Chapter 11, slide 32. Slide title: "Dependent censoring".* (figure not shown)

## Limitations

- **The hazard ratio is not causal.** Even in an RCT, the HR carries built-in post-treatment selection bias (depletion of susceptibles) and proportional hazards will not hold with enough data or time — so HR-based "effects" are not causal estimands, except under the null (slides 5–7).
- **Mean survival (ACE) is rarely identifiable.** Right-censoring leaves the survival tail unobserved, so the full mean-survival difference is usually not estimable; the **restricted** RMST/RACE up to $`t^*`$ is the practical estimand (slides 12–13).
- **Censoring needs its own adjustment.** IPTW alone is insufficient under covariate-dependent censoring; the IPCW second weight (and a censoring model $`K_c`$) is required, adding a nuisance and its misspecification risk (slides 21–22).
- **Dependent censoring can break covariate adjustment.** When common causes of an intercurrent event and the outcome are unmeasured, weighting on the measured covariates does not identify the effect; one must switch to principal stratification, redefining the estimand (slides 32, 34).
- **Overlap still binds.** Limited overlap inflates IPTW variance (the COMPARE-UF case); overlap weights help but change the target population to the overlap subpopulation (slides 24, 28–29).

## Connections

Companion vault pages already present:

- [src-li-2024-sta640-ch03-4-observational-ps-weighting](src-li-2024-sta640-ch03-4-observational-ps-weighting.md) (uses) — the **balancing-weight / overlap-weight** framework (IPW, ATT, OW, tilting functions) directly generalized here to **weighted Kaplan–Meier** survival estimation; overlap weights are again the variance-optimal choice under some conditions.
- [src-li-2024-sta640-ch06-2-principal-stratification](src-li-2024-sta640-ch06-2-principal-stratification.md) (uses) — the method required for **dependent censoring** through unmeasured common causes (intercurrent events), exactly the post-treatment-confounding problem of Chapter 6.2.
- [src-li-2024-sta640-ch04-1-subgroup-analysis](src-li-2024-sta640-ch04-1-subgroup-analysis.md) — the **same COMPARE-UF** uterine-fibroid registry (myomectomy vs. hysterectomy), there for a quality-of-life subgroup analysis, here for a time-to-return-to-work survival analysis.
- [src-li-2024-sta640-ch03-1-observational-outcome-regression](src-li-2024-sta640-ch03-1-observational-outcome-regression.md) — the unconfoundedness + overlap (A1, A2) carried over unchanged; the survival twist is the *censoring* assumption (A3).
- [src-li-2024-sta640-ch09-longitudinal-time-varying](src-li-2024-sta640-ch09-longitudinal-time-varying.md) — the time-varying / post-treatment covariates that arise in the dependent-censoring extension connect to the longitudinal-treatment machinery.

Forward-references in prose:

- The IPTW+IPCW and weighted-KM estimators are demonstrated in the **survival lab** (the deck notes of the weighted-KM and RMST estimators: "[t]hese are illustrated in the lab section", slide 17); the dependent-censoring / intercurrent-event material connects to estimand frameworks for clinical trials.

## Common confusions

Per CLAUDE.md § Disambiguation Dictionary (Tier 1 Q4):

- **Confounding vs selection bias** — the deck's twin theme: **confounding** (common cause of treatment and outcome, handled by IPTW/PS) is *different* from **censoring/selection bias** (common cause of censoring and outcome, handled by IPCW), and from the **hazard ratio's** built-in selection bias (depletion of susceptibles). Two distinct biases need two distinct weights.
- **Conditional exchangeability vs no unmeasured confounding** — unconfoundedness (A1) is assumed for treatment; the *censoring* analogue (independent / conditionally-independent / dependent censoring) is a *separate* exchangeability condition for the censoring process.

Deck-internal distinctions worth flagging:

- **Hazard ratio vs causal estimand** — the HR is *associational*, not causal (except under the null), due to the changing, treatment-selected risk set; the causal estimands are on the survival-probability / RMST scale (slides 5–7, 10–13).
- **ACE vs RACE (RMST)** — the unrestricted mean-survival difference is rarely identifiable under censoring; the **restricted** RMST difference up to $`t^*`$ is the practical, identifiable causal estimand (slides 12–13).
- **IPTW vs IPTW+IPCW** — IPTW removes confounding but not covariate-dependent censoring bias; the second weight (IPCW) is needed even though both use the *same* covariate ideas (slides 21–22).
- **Independent vs conditionally-independent vs dependent censoring** — the three versions of A3 dictate the method: weighted KM, IPTW+IPCW, or, where the dependence runs through unmeasured common causes, principal stratification (slides 15, 32–33).

## Quotes

> "The causal interpretation of the hazard ratio is problematic even in a randomized study!" (slide 6)

> "Causal inference methodology for observational data involves rigorous specification of the causal estimand. Attention to the causal estimand excludes the hazard ratio." (slide 7)

> "Confounding is different than the bias that arises due to censoring." (slide 34, Key Points)

## Open Questions

- **Estimand field set to `ATE`.** The deck's causal estimands are **survival-scale ATEs** — the SPCE $`\Delta^{SPCE}(t) = S^{(1)}(t) - S^{(0)}(t)`$, the ACE $`\mathbb{E}[T(1)] - \mathbb{E}[T(0)]`$, and the **RMST** difference $`\Delta^{RACE}`$ — and the deck explicitly "first focus[es] on the sampled target population (**ATE**)" (slide 11), extending to weighted (ATO/ATT) target populations. `estimand: ATE` (an enum value) is used; the survival-specific forms (SPCE / RMST) have no separate enum representation and are recorded here. (The deck argues *against* the hazard ratio as a causal estimand.)
- **`paradigm: Rubin`.** The framing is potential-outcome survival estimands ($`T(1), T(0)`$, unconfoundedness, overlap) estimated by **propensity-score / overlap weighting** (Mao et al., 2018; Cheng, Li, Thomas and Li, 2022 — Fan Li's own line), squarely the Rubin/Rosenbaum–Rubin tradition. The hazard-ratio critique (Hernán, 2010) and the IPCW handling of censoring carry Hernán–Robins flavour, and dependent censoring routes to principal stratification (Frangakis–Rubin), but the dominant paradigm is Rubin; tagged accordingly.
- **`deck_title` / non-uniform header (§ batch quirk).** Unlike the other decks, this PDF's metadata title is plainly "Causal Inference with Survival Outcomes" (no "STA 640 — Chapter 11" prefix) and the beamer **navigation sidebar** (Introduction / Hazard ratio / Weighted MHR / Causal Estimands / Conditionally Independent Censoring / Dependent censoring / References) is interleaved into the text layer — a known quirk of this deck (handoff § 6). `deck_chapter: "11"` and the title are set from the course sequence; the sidebar text was filtered out during transcription.
- **Co-authorship acknowledgement.** Slide 2 notes "Part of the slides is written by **Laine Thomas**"; recorded per the factual-attribution gate (the page stays under the course/instructor citekey as part of Fan Li's STA 640 set).

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

