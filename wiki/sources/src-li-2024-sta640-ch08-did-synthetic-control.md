---
title: "STA 640 — Chapter 8: Causal inference with time — difference-in-differences, synthetic control, and beyond"
type: source
tags: [slides, STA640, fan-li, duke, difference-in-differences, DID, synthetic-control, panel-data, parallel-trends, ATT, staggered-adoption, lagged-dependent-variable, matrix-completion]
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
paradigm: Rubin
estimand: ATT
url: https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html
deck_chapter: "8"
deck_title: "Causal Inference with time: Difference-in-Differences, Synthetic Control, and Beyond"
deck_pages: 90
deck_authored: 2024-04-04
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-25 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-07-24, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html)

# STA 640 — Chapter 8: Causal inference with time — difference-in-differences, synthetic control, and beyond

## TL;DR

At 90 slides, the largest deck in the vault's STA640 set: causal inference from **panel / repeated-cross-section data with time**. A treatment-control comparison can be confounded by group differences, and a before-after comparison by time trends; the **treatment-control before-after design** combines both ("a unit is the best match for itself"). In the $`2\times2`$ setup (groups $`G \in \{0,1\}`$, periods $`t, t+1`$, treatment only for $`G=1`$ at $`t+1`$), the estimand is the **ATT** $`\tau^{\text{ATT}} = \mathbb{E}[Y_{t+1}(1) - Y_{t+1}(0) \mid G=1]`$, whose counterfactual $`\mathbb{E}[Y_{t+1}(0) \mid G=1]`$ must be inferred. **Difference-in-differences (DID)** identifies it under the **parallel-trends** assumption (the two groups would have moved in parallel absent treatment), giving the **double difference** $`\hat\tau_{DID} = (\bar Y_{1,t+1} - \bar Y_{1,t}) - (\bar Y_{0,t+1} - \bar Y_{0,t})`$ — eliminating both the time trend (vs. before-after) and the group difference (vs. cross-sectional). Equivalently a fixed-effects regression with an ATT coefficient. The alternative, **lagged-dependent-variable (LDV) adjustment**, instead assumes **ignorability given the lagged outcome**. Parallel trends and ignorability are **non-nested**; **Ding and Li (2019)** prove a model-free **bracketing relationship** — DID and LDV err on opposite sides, bracketing the true effect *when one of the two assumptions holds* (if neither does, the truth can fall outside) — so the practical guide is to **report both** (illustrated on Card–Krueger's minimum-wage and the Elbe-flood studies). For **comparative case studies** (one/few treated units, many controls, long time series), the **synthetic control (SC)** method (Abadie, Diamond and Hainmueller, 2010; e.g. California's Proposition 99) builds the counterfactual as a **convex combination of control units** under an **interactive-fixed-effects / factor model** $`Y_{it}(0) = \mu_i'\lambda_t + \delta_t + X_i'\beta + \epsilon_{it}`$ (allowing time-varying unobserved confounding), with **permutation inference**. "Beyond": **synthetic DID** (Arkhangelsky et al., 2021, doubly-robust SC+DID), **matrix completion** (Athey et al., 2021, nuclear-norm-regularized — unifying DID/SC), **staggered-adoption DID** (Callaway and Sant'Anna, 2021, group-time ATTs), and **Bayesian structural time-series** (Brodersen et al., 2015).

## Background

This is Chapter 8 of STA 640 (Fan Li, Duke) — at 90 slides, the largest deck in the vault's STA640 set — on **causal inference with time**: settings with two or more groups observed in two or more periods, where some group/period combinations are treated (panel or repeated cross-sections). Canonical examples: **Card and Krueger (1994)** — the effect of New Jersey's 1992 minimum-wage increase on fast-food employment, with adjacent Pennsylvania as the control; transportation-safety before-after designs (Hauer, 1997); and policy changes affecting only some clusters. The design's appeal is that it can credibly handle **time-invariant** group differences that a pure cross-section cannot.

## Methods

Notation: groups $`G \in \{0, 1\}`$ ($`G=1`$ treatment), periods $`t`$ (before) and $`t+1`$ (after), outcome $`Y_{i,t}`$ with potential outcomes $`Y_{i,t}(0), Y_{i,t}(1)`$, treatment status $`Z_{iT} = G_i \cdot \mathbf{1}\{t = t+1\}`$, group-period cell means $`\bar Y_{g,t}`$ and counts $`n_{g,t}`$.

**Estimand and naive estimators (slides 7–9).** The **ATT** $`\tau^{\text{ATT}} = \mathbb{E}\{Y_{t+1}(1) - Y_{t+1}(0) \mid G=1\} = \mu_1 - \mu_0`$, where $`\mu_1 = \mathbb{E}(Y_{t+1} \mid G=1)`$ is identified but $`\mu_0 = \mathbb{E}\{Y_{t+1}(0) \mid G=1\}`$ is counterfactual. The **before-after** estimator $`\hat\tau^{BA} = \bar Y_{1,t+1} - \bar Y_{1,t}`$ assumes $`\mathbb{E}[Y_{t+1}(0) \mid G=1] = \mathbb{E}[Y_t(0) \mid G=1]`$ (no time trend — wrong if outcomes drift); the **cross-sectional** estimator $`\hat\tau^{CS} = \bar Y_{1,t+1} - \bar Y_{0,t+1}`$ assumes $`\mathbb{E}[Y_{t+1}(0) \mid G=1] = \mathbb{E}[Y_{t+1}(0) \mid G=0]`$ (no group difference — wrong if groups differ).

**DID — identification and estimation (slides 10–15).** The **parallel-trends** assumption: $`\mathbb{E}[Y_{t+1}(0) - Y_t(0) \mid G=1] = \mathbb{E}[Y_{t+1}(0) - Y_t(0) \mid G=0]`$ (eq. 1; equivalently the "constant-difference" form, eq. 2). Then the ATT is nonparametrically identified and estimated by the **double difference**
```math
\hat\tau_{DID} = (\bar Y_{1,t+1} - \bar Y_{1,t}) - (\bar Y_{0,t+1} - \bar Y_{0,t}) = \hat\tau_1^{BA} - \hat\tau_0^{BA},
```
which **eliminates both the time trend** (vs. the before-after estimator) **and the group difference** (vs. the cross-sectional estimator). Parallel trends is **scale-dependent** (may hold for $`Y`$ but not a nonlinear transform — Athey and Imbens, 2006). Variance (homoscedastic) $`\mathbb{V}(\hat\tau_{DID}) = \sigma^2(\tfrac{1}{n_{11}} + \tfrac{1}{n_{10}} + \tfrac{1}{n_{01}} + \tfrac{1}{n_{00}})`$, or the heteroscedastic (cell-specific) version.

**DID — regression perspective (slides 16–21).** A fixed-effects model for the control potential outcome $`Y_{iT}(0) = \alpha + \gamma G_i + \delta_T + \epsilon_{iT}`$ (eq. 3; the deck states $`\gamma`$ is the **group fixed effect** entering via $`\gamma G_i`$, and $`\delta_T`$ is the **time effect**, with $`\alpha_i \equiv \alpha + \gamma G_i`$) **implies** parallel trends; the observed-outcome model $`Y_{iT} = \alpha + \gamma G_i + \delta_T + \tau Z_{iT} + \epsilon_{iT}`$ (eq. 4, with treatment indicator $`Z_{iT} = G_i\cdot\mathbf{1}\{t = t+1\}`$) has the ATT as the coefficient $`\tau`$, recovered by double-differencing. **Pros:** easy inference, covariates, multiple periods/treatments. **Cons:** parametric/misspecification risk (additivity is *not* needed nonparametrically). Extensions: change-in-change for nonlinear models (Athey and Imbens, 2006), semiparametric IPW DID (Abadie, 2005), doubly-robust DID (Callaway and Sant'Anna, 2021; Ding and Li, 2019).

**Conditional parallel trends & threats (slides 22–25).** With covariates $`X`$, **conditional parallel trends** (Heckman, Ichimura and Todd, 1997) allows unobserved confounders to affect assignment as long as their effect on $`Y(0)`$ is **separable and time-invariant** (Lechner, 2011). Threats: differential macro trends; **"Ashenfelter's dip"** (Ashenfelter, 1978 — trainees' earnings dip pre-training); much effort goes into *showing* trends are parallel (pre-period covariate balance, negative-control outcomes). DID is a case of using **multiple (three) control groups** (Rosenbaum, 2002).

**Serial correlation & staggered adoption (slides 26–28).** With many periods, **serial correlation** makes naive SEs over-reject — **cluster-robust (sandwich) variance** should be standard (Bertrand, Duflo and Mullainathan, 2004); a simple fix is to collapse to one "before"/"after" per unit. With **staggered adoption** (units treated at different times), causal interpretation of the two-way fixed-effects estimator is **tricky**.

**LDV adjustment (slides 29–32).** **Lagged-dependent-variable** adjustment assumes **ignorability given the lagged outcome** $`Y_{t+1}(0) \perp\!\!\!\perp G \mid Y_t`$, identifying $`\tilde\mu_{0,LDV} = \mathbb{E}\{\mathbb{E}(Y_{t+1} \mid G=0, Y_t) \mid G=1\}`$ (ignorability is **scale-free**, unlike parallel trends). Estimate by regressing $`Y_{t+1}`$ on $`Y_t`$ (eq. 8), the coefficient of $`Z`$ being $`\hat\tau_{LDV}`$; or by matching on pre-treatment variables; or semiparametric IPW (essentially ATT weighting). **Combining** DID + LDV (lagged outcome in a fixed-effects model, eq. 10) gives **inconsistent** OLS (Angrist and Pischke, 2009).

**DID vs LDV — the bracketing relationship (slides 33–35, 76–78; Ding and Li, 2019).** Parallel trends and ignorability are **two different, non-nested** assumptions; one hopes one holds but not which. **Angrist and Pischke (2009)** showed (for linear models) a **bracketing** relationship; **Ding and Li (2019)** extended it model-free: for a positive true effect, **if LDV is correct but you use DID you overestimate; if the fixed-effects model is correct but you use LDV you underestimate** (reversed for a negative effect). Practical guide: report **both** DID and LDV — they **bracket** the truth if one assumption holds — plus graphical checks and sensitivity analysis. (DID and LDV coincide when the lag coefficient $`= 1`$; otherwise the sign of their difference depends on the sign of the pre-period group gap $`\bar Y_{1,t} - \bar Y_{0,t}`$ — under the deck's $`\hat\beta < 1`$ case, $`\hat\tau_{DID} - \hat\tau_{LDV}`$ is *opposite* in sign to that gap: a smaller treated pre-period mean gives $`\hat\tau_{DID} > \hat\tau_{LDV}`$.)

**Synthetic control (slides 40–49; Abadie and Gardeazabal, 2003; Abadie, Diamond and Hainmueller, 2010).** For **comparative case studies** — one/few treated units, many controls, long pre/post series ("short-and-wide" data matrix) — the counterfactual $`Y_{1,t}(0)`$ for the single treated unit is built as a **convex combination** $`\sum_{j=2}^{J+1} w_j Y_{j,t}`$ of control ("donor pool") units, with $`w_j \ge 0`$, $`\sum w_j = 1`$. This is justified by an **interactive-fixed-effects / factor model** allowing **time-varying** unobserved confounding:
```math
Y_{it}(0) = \mu_i'\lambda_t + \delta_t + X_i'\beta + \epsilon_{it} \tag{11}
```
(generalizing DID's $`\alpha_i`$ to $`\mu_i'\lambda_t`$; the interactive-fixed-effects model of Bai, 2003 / latent-factor model). The weights $`w`$ minimize a discrepancy $`\|Z_1 - Z_0 w\|_V = \sqrt{(Z_1 - Z_0 w)'V(Z_1 - Z_0 w)}`$ (slide 47 writes these $`X_1, X_0`$; renamed $`Z_1, Z_0`$ here to avoid clashing with the covariates $`X_i`$, with $`Z_1 = (X_1', Y_{11}, \dots, Y_{1T_0})'`$ **stacking** the treated unit's pre-treatment covariates *and* outcomes and $`Z_0`$ likewise for the controls) (with $`V`$ diagonal, chosen to minimize the pre-treatment MSPE); the ATT estimate is $`\hat\tau_{1,t} = Y_{1,t} - \sum_{j\ge2} w_j Y_{j,t}`$ for $`t > t_0`$. Inference is by **permutation** (placebo) tests over which unit is "treated." Canonical example: **California's Proposition 99** tobacco-control program (1988), with 38 donor states — synthetic California tracks pre-1988 sales and diverges after.

**Beyond — synthetic DID, matrix completion (slides 50–69).** **Synthetic DID** (Arkhangelsky et al., 2021) writes SC, DID, and SDID in one weighted form and adds **unit weights** (balancing pre-trends, à la SC) **and time weights** plus an intercept (allowing parallel rather than exact pre-trends), giving a **doubly-robust** estimator (consistent if either DID or SC assumptions hold). **Matrix completion** (Athey et al., 2021) reframes panel causal inference as completing the $`Y(0)`$ matrix (observed for control unit/times, missing for treated): minimize $`\|P_{\mathcal{O}}(Y - L - \text{fixed effects})\|^2 + \lambda\|L\|_*`$ with the **nuclear norm** $`\|L\|_* = \sum_k \sigma_k(L)`$ regularizing the low-rank $`L`$ — generalizing DID, SC, and others. (Also: relaxing SC convexity — Doudchenko and Imbens, 2016; augmented SC — Ben-Michael, Feller and Rothstein, 2021; the unifying "Same Root Different Leaves" — Shen et al., 2024.)

**Staggered-adoption DID (slides 70–75; Callaway and Sant'Anna, 2021).** Under **staggered adoption** (once treated, always treated), define the **group-time ATT** $`\theta(g, t) = \mathbb{E}[Y_t(g) - Y_t(0) \mid G_g = 1]`$ (group = first-treatment period). Identification under **limited anticipation (A2)**, **conditional parallel trends** based on a **never-treated (A3)** or **not-yet-treated (A3')** comparison group, and **overlap (A4)**; estimate each $`\theta(g,t)`$ by OR / IPW / doubly-robust, then **aggregate** to summarize effects by exposure length, by group, or cumulatively. (One of the most-cited recent causal/econometrics papers.)

**Bayesian structural time series (slides 79–87; Brodersen et al., 2015).** Model the treated series before $`t_0`$ (optionally with contemporaneous, treatment-unaffected control series), **forecast** the counterfactual after $`t_0`$, and take the observed-minus-forecast difference as the effect, with uncertainty from the posterior — a **Bayesian structural time-series** state-space model handling seasonality, nonlinear trends, and time-varying effects, under a **stationarity** assumption. (The deck cites only Brodersen et al., 2015; the canonical implementation is the R package `CausalImpact`, named here as background — not on the slides.) **Placebo tests** on pre-treatment periods (where there should be no effect) probe parallel trends / stationarity.

## Identification

The deck is organized around **competing identifying assumptions** for the same ATT, none testable directly:
- **Parallel trends (DID):** the treated and control groups would have followed *parallel* $`Y(0)`$ trajectories — permits **time-invariant**, separable unobserved confounding, but is **scale-dependent** and fails under differential trends / anticipation (Ashenfelter's dip).
- **Ignorability given the lag (LDV):** treatment is as-good-as-random *conditional on the lagged outcome* — **scale-free**, but a different (non-nested) assumption; the **bracketing** theorem (Ding and Li, 2019) turns the choice into a *bound* by reporting both.
- **Factor / interactive-fixed-effects (SC, matrix completion):** $`Y(0)`$ follows a low-rank factor model, allowing **time-varying** unobserved confounding — identified by reproducing the treated unit's pre-treatment path with a convex (SC) or regularized (matrix completion) combination of controls.
- **Staggered conditional parallel trends (Callaway–Sant'Anna):** group-time ATTs identified against never- or not-yet-treated comparison groups.
Throughout the estimand is the **ATT** — causal claims are only for the **treated subpopulation**, since $`Y(1)`$ is observed only for treated-in-the-after-period units, *regardless* of model assumptions (slide 20).

## Results

A teaching deck; two fully-worked DID-vs-LDV illustrations and the SC case study.

- **Minimum wage and employment (slides 36–37; Card and Krueger, 1994).** Fast-food employment, NJ (treated, 1992 wage rise) vs. PA. The lagged-outcome coefficients are $`< 1`$ ($`\hat\beta = 0.288`$, $`\hat\beta' = 0.475`$ — the deck's symbols for the two lag coefficients, slide 37), so theory predicts $`\hat\tau_{DID} > \hat\tau_{LDV}`$ — borne out: $`\hat\tau_{DID} = 2.446`$ vs. the two LDV versions $`\hat\tau_{LDV} = 0.302`$ and $`0.865`$ (same conclusion under a quadratic model).
- **Short-term electoral returns to disaster aid (slides 38–39; Bechtel and Hainmueller, 2011).** The 2002 Elbe flood in Germany; treatment = flood-affected electoral district; outcome = SPD vote share (1998 → 2002). Here the lag coefficients are ≈ 1 ($`\hat\beta = 1.002`$, $`\hat\beta' = 0.997`$ — the deck's symbols, slide 39), so theory predicts $`\hat\tau_{DID} \approx \hat\tau_{LDV}`$ — and the estimates are nearly identical: $`\hat\tau_{DID} = 7.144`$, $`\hat\tau_{LDV} = 7.160`$ and $`7.121`$ (a ≈ 7-point SPD vote-share gain).
- **California's Proposition 99 (slides 41–43; Abadie, Diamond and Hainmueller, 2010).** Synthetic California (a weighted combination of the 38 donor states) matches actual California's per-capita cigarette sales before 1988 and falls well below it afterward — the visual signature of the tobacco-control effect (a figure, not tabulated here).

## Figures

Per the per-deck figure policy (Convention 11; default skip for slide decks), no bitmaps are curated; the figure slides are noted:

- **DID schematic (slide 11; Angrist and Pischke, 2009)** — the parallel-trends / double-difference picture.
- **DID-vs-LDV graphical checks (slides 37, 39)** — before-after scatterplots of the control group with linear/quadratic fits, and the empirical CDFs $`F_t(y \mid G)`$ illustrating stochastic monotonicity.
- **Synthetic-control trajectories (slides 42–43)** — California vs. the rest of the US, and California vs. synthetic California, per-capita cigarette sales over time.

## Limitations

- **Parallel trends is untestable and scale-dependent.** It can be probed (pre-period balance, placebo/negative controls) but never verified, and may hold on one scale and fail on another (Athey and Imbens, 2006); anticipation effects (Ashenfelter's dip) break it.
- **DID and LDV can disagree.** They rest on **non-nested** assumptions; the bracketing result *bounds* the truth only if **one** of them holds — if neither does, the truth can fall outside the bracket (slide 35).
- **Serial correlation inflates significance.** Multi-period DID needs cluster-robust SEs; naive variances badly over-reject (Bertrand et al., 2004).
- **Staggered two-way fixed effects is fragile.** The naive estimator's causal interpretation is "tricky"; group-time ATTs (Callaway–Sant'Anna) are the principled fix.
- **Synthetic control is data-hungry and ATT-local.** It needs many controls and long pre-periods, has only one/few treated units (little overlap), and inference rests on permutation; effects are for the treated unit(s) only.
- **Factor / matrix-completion inference is hard.** Low-rank methods generalize the toolbox but their inference (e.g. resampling) is unsettled (slide 68); Bayesian time-series methods add a **stationarity** assumption.

## Connections

Companion vault pages already present:

- [src-li-2024-sta640-ch05-sensitivity-analysis](src-li-2024-sta640-ch05-sensitivity-analysis.md) — the **lagged-outcome** and **negative-control / placebo** falsification tests of Chapter 5 are exactly the tools used here to probe parallel trends; lagged outcomes there *become* the LDV adjustment here.
- [src-li-2024-sta640-ch03-4-observational-ps-weighting](src-li-2024-sta640-ch03-4-observational-ps-weighting.md) (uses) — the semiparametric IPW DID (Abadie, 2005) and the IPW/DR group-time-ATT estimators (Callaway and Sant'Anna, 2021) reuse the propensity-score / ATT-weighting machinery.
- [src-li-2024-sta640-ch03-5-observational-doubly-robust](src-li-2024-sta640-ch03-5-observational-doubly-robust.md) (uses) — doubly-robust DID and the doubly-robust synthetic DID (Arkhangelsky et al., 2021) are the panel-data instances of the AIPW idea.
- [src-li-2024-sta640-ch03-3-observational-stratification-matching](src-li-2024-sta640-ch03-3-observational-stratification-matching.md) — the LDV-by-matching variant matches on pre-treatment variables, as in Chapter 3.3.
- [src-li-2024-sta640-ch02-2-rct-covariate-adjustment](src-li-2024-sta640-ch02-2-rct-covariate-adjustment.md) — the before-after / cross-sectional baselines connect to the simple difference-in-means and covariate-adjusted estimators.

Forward-references in prose (target pages not yet ingested):

- The interference / spillover extension (Menchetti and Bojinov, 2020) and the heterogeneous-treatment-effects / staggered-adoption extension (Antonelli and Beck, 2020), plus time-varying-treatment panel methods, connect to the longitudinal chapter (Chapter 9).

## Common confusions

Related distinctions:

- **ATE vs ATT** — DID, LDV, and SC all identify the **ATT** (effect on the treated), *not* the population ATE, because $`Y(1)`$ is observed only for the treated-after units; the deck stresses this holds "regardless of model assumptions" (slide 20).
- **Confounding vs selection bias** — parallel trends permits **time-invariant** unobserved confounding (a constant group gap) but is broken by **time-varying** confounding / differential trends; the factor-model (SC) generalization is precisely the attempt to accommodate time-varying confounding.

Deck-internal distinctions worth flagging:

- **Before-after vs cross-sectional vs DID** — before-after removes the group difference but not the time trend; cross-sectional removes the time trend but not the group difference; **DID's double difference removes both** (slide 14).
- **Parallel trends (DID) vs ignorability-given-lag (LDV)** — two **non-nested** assumptions; DID is **scale-dependent**, LDV is **scale-free**; they **bracket** the true effect from opposite sides (Ding and Li, 2019), so reporting both is the principled move (slides 33–35).
- **Fixed effects $`\alpha_i`$ vs interactive fixed effects $`\mu_i'\lambda_t`$** — DID's additive unit effect is generalized by SC's factor model to a **time-varying** unobserved effect, the key step that lets SC handle time-varying confounding (slide 44).
- **DID vs synthetic control** — DID suits **many treated + many control** units with a few periods; SC suits **one/few treated** units with **many controls and long time series** (a "short-and-wide" matrix); synthetic DID and matrix completion interpolate between them (slides 40, 50–67).

## Quotes

> "A unit is arguably the 'best match' for itself." (slide 2, the rationale for before-after comparison)

> "DID uses double difference to eliminate the bias of the one-group before-after estimator (eliminate time trend) and of the one-time cross-sectional estimator (eliminate group difference)." (slide 14)

> "Report results from both DID and LDV, giving a bracket that bounds the true effect if one of the two assumptions is correct." (slide 35, the practical guide)

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

## Open Questions

- **Bracketing-paper citation: "Ding and Li" (correct) vs the deck's two distinct name-garbles.** The DID-vs-LDV bracketing paper is cited in-body as **Ding and Li (2019)** (slides 34, 77) — the authors are **Peng Ding and Fan Li** — but the deck mis-renders the authorship **two different ways**: the in-text slide-21 citation prints "**Li and Li, 2019**", and the reference list (slides 88–90; this entry appears first on **slide 90**) prints "**Peng, D. and Li, F.** (2019). A bracketing relationship between difference-in-differences and lagged-dependent-variable adjustment. *Political Analysis*" — the latter **mis-parsing** Peng Ding's name (given name *Peng*, surname *Ding*) as surname "Peng" + initial "D." This page silently corrects **both** to the **correct** form **Ding and Li (2019)**.
- **Deck-internal in-text-vs-reference-list year conflicts (resolved to the reference list).** The deck cites two threats-to-parallel-trends papers with in-text years that conflict with its own reference list (slide 89); this page follows the **reference-list** (and correct real-world) years: **Lechner** — slide-22 in-text says 2001, the reflist says **2011** (the DiD survey); **Rosenbaum** — slide-25 in-text says 2000, the reflist says **2002** (*Observational Studies*, 2nd ed.). Both reflist years are used above. (Likewise the deck misspells the interference-paper author as "Manchetti" on slide 85; the page uses the correct "Menchetti".)
- **Estimand field set to `ATT`.** The deck's estimand is explicitly the **average treatment effect on the treated** (slide 7), targeted by DID, LDV, SC, synthetic DID, matrix completion, and the group-time ATTs of Callaway–Sant'Anna; `estimand: ATT` (an enum value) is used. The deck notes the regression coefficient *could* be read as an ATE only under a homogeneous-effect model imposed on the whole population, but causal claims are restricted to the treated (slide 19–20).
- **`paradigm: Rubin`.** Difference-in-differences and synthetic control are econometric methods, but the deck frames them in **potential outcomes** throughout ($`Y_{it}(0), Y_{it}(1)`$, ATT, the Callaway–Sant'Anna potential-outcomes formulation), so `paradigm: Rubin` is used; the fixed-effects / factor / matrix-completion models are treated as the estimation layer (not a separate paradigm).
- **Very large, survey-style scope.** At 90 slides the deck spans DID, LDV, the bracketing theory, synthetic control, synthetic DID, matrix completion, staggered-adoption DID, and Bayesian structural time series; the later "additional notes" sections (staggered DID, bracketing proofs, Bayesian time series) are summarized at the method level rather than transcribed formula-by-formula. The two numeric DID-vs-LDV examples and the SC case study are the concrete content and are reported in full under §Results.
