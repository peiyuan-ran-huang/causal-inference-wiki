---
title: "IP weighting (inverse probability weighting)"
type: method
tags: [IPW, MSM, g-methods, pseudo-population, propensity-scores, stabilized-weights, confounding, censoring, observational]
created: 2026-06-11
last_updated: 2026-12-27
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-11
audited_by: fable5-pageauthor-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-26
sources: [hernan2020causalinferencewhat, hernan2016usingbigdata, imai2015robustestimationinverse, wang2019minimaldispersionapproximately, kallus2021optimalbalancingtimedependent, avagyan2021stableinverseprobability]
paradigm: Robins
estimand: ATE
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-26 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

# IP weighting (inverse probability weighting)

## TL;DR

IP weighting estimates causal effects by weighting each individual by the inverse of the conditional probability (or density) of the treatment actually received, $`W^A = 1/f(A|L)`$, creating a **pseudo-population** in which treatment is independent of the measured confounders $`L`$ (Hernán & Robins 2020, Ch 2 §2.4; Ch 12). Under conditional exchangeability, positivity, and consistency, the pseudo-population's association is the original population's causal effect — for the canonical saturated marginal structural model $`E[Y^a] = \beta_0 + \beta_1 a`$, the ATE. **Stabilized weights** $`SW^A = f(A)/f(A|L)`$ are expected to have mean 1 and typically yield narrower confidence intervals, an advantage possible only when the weighted model is not saturated (Ch 12 §12.3). The machinery extends to censoring ($`W^{A,C} = W^A \cdot W^C`$), effect modification, and continuous treatments; for the last, the effect estimates "may be exquisitely sensitive" to the model or algorithm for $`f(A|L)`$ (Ch 12, p. 171). The 2015–2021 work on more stable weights that the chapter cites is surveyed in [stable-ip-weight-estimation-2015-2021](../syntheses/stable-ip-weight-estimation-2015-2021.md). Worked NHEFS estimate: quitting smoking increases weight by 3.4 kg (95% CI 2.4, 4.5), or 3.5 kg (95% CI 2.5, 4.5) after censoring adjustment (Ch 12).

## Definition and mechanics

**Nonparametric origin** (Hernán & Robins 2020, Ch 2 §2.4). Under conditional randomization with covariate $`L`$, weighting each individual by $`W^A = 1/f[A|L]`$ simulates what would have been observed had everyone's treatment been assigned independently of $`L`$: "Informally, the pseudo-population is created by weighting each individual in the population by the inverse of the conditional probability of receiving the treatment level that she indeed received." (Ch 2, p. 23). In the pseudo-population the treated and untreated are unconditionally exchangeable, so the pseudo-population's associational risk ratio equals the causal risk ratio. Technical Point 2.3 proves that IP weighting and standardization yield the same answer for a discrete treatment under positivity; both "adjust for" — in a slight abuse of language, "control for" — $`L`$ analytically rather than physically (Ch 2, p. 23).

**Parametric implementation** (Ch 12 §12.2). With high-dimensional $`L`$ (the NHEFS example uses 9 baseline covariates), $`\Pr[A=1|L]`$ is estimated by a parametric model, in the example a logistic regression with linear and quadratic terms for the (quasi-)continuous covariates. The estimated nonstabilized weights $`W^A = 1/f(A|L)`$ in NHEFS ranged from 1.05 to 16.7 (mean 2.00); weighted least squares on the saturated mean model $`E[Y|A] = \theta_0 + \theta_1 A`$ (strictly, $`E[Y|A, C=0]`$ fitted among the uncensored, as Ch 12 §12.6, p. 172, clarifies) gave $`\hat{\theta}_1 = 3.4`$ kg (conservative 95% CI 2.4, 4.5 via the robust variance estimator), against a crude associational difference of 2.5 kg (95% CI 1.7, 3.4) (Ch 12 §12.1–§12.2).

**Stabilized weights** (Ch 12 §12.3). "The IP weights $`W^A = 1/f(A|L)`$ are referred to as nonstabilized weights, and the IP weights $`SW^A = f(A)/f(A|L)`$ are referred to as stabilized weights. The mean of the stabilized weights is expected to be 1 because the size of the pseudo-population equals that of the study population." (Ch 12, p. 168). In NHEFS the stabilized weights ranged 0.33–4.30 (mean 1.00) and gave the identical point estimate and interval ($`\hat{\theta}_1 = 3.4`$, 95% CI 2.4, 4.5) because the weighted model is saturated; stabilization can narrow confidence intervals only when the IP-weighted model is *not* saturated.

**Marginal structural models** (Ch 12 §12.4–§12.5). The weighted fit estimates, under the identifying assumptions, the parameters of a model for counterfactual means — e.g., the saturated MSM $`E[Y^a] = \beta_0 + \beta_1 a`$ for dichotomous treatment, the non-saturated $`E[Y^a] = \beta_0 + \beta_1 a + \beta_2 a^2`$ for a continuous treatment, or a marginal structural logistic model for a dichotomous outcome (NHEFS causal odds ratio for death by 1992 $`\exp(\hat{\theta}_1) = 1.0`$, 95% CI 0.8, 1.4). Effect modification by a baseline variable $`V`$ enters as $`E[Y^a|V] = \beta_0 + \beta_1 a + \beta_2 V a + \beta_3 V`$ with weights $`SW^A(V) = f(A|V)/f(A|L)`$. Conditioning on the full $`L`$ collapses the weights to 1 and reduces the analysis to an unweighted outcome regression — the chapter's "faux marginal structural model" (Ch 12, p. 172).

**Censoring weights** (Ch 12 §12.6). Selection bias from censoring is handled by a second weight, $`W^{A,C} = W^A \cdot W^C`$ with $`W^C = 1/\Pr[C=0|L,A]`$ for uncensored individuals; the stabilized product $`SW^{A,C}`$ in NHEFS ranged 0.35–4.09 (mean 1.00) and gave $`\hat{\theta}_1 = 3.5`$ kg (95% CI 2.5, 4.5).

```mermaid
flowchart TB
  S1[1 - Probability of the treatment received, given confounders]
  S2[2 - Weight by its inverse]
  S3[3 - Then multiply by the weight for censoring]
  P([Pseudo-population])
  S4[4 - Weighted model for the mean outcome, given treatment]
  R([Causal effect, if the conditions hold])
  S1 --> S2
  S2 -- some censored --> S3 --> P
  S2 -- none censored --> P
  P --> S4 --> R
```

**How to read the drawing.** The steps (square boxes) run from top to bottom; the rounded boxes show what they lead to. Step 1 estimates the probability, or density, of the treatment received, given the measured confounders. Step 2 weights by its inverse, or by the stabilized weight. Step 3 is needed only when some individuals are censored: for the uncensored, the weight is multiplied by the inverse probability of remaining uncensored, given treatment and measured confounders, or the stabilized product is used. In the pseudo-population, treatment is independent of the measured confounders. Step 4 fits, with these weights, the model for the mean outcome given treatment among the uncensored. The result is the causal effect in the original population, if conditional exchangeability, positivity and consistency hold. With censoring, exchangeability and positivity must hold jointly for treatment and censoring (where treatment affects some of the confounders, alternative exchangeability conditions can serve), and the effect is the one that would be seen if nobody were censored (Hernán & Robins 2020, Ch 2 §2.4; Ch 12 §12.2–§12.6). Misspecification of the model for the probability or density in step 1 biases the effect estimate (Ch 12 §12.2).

## Identifying assumptions

Identification of $`E[Y^{a=1}] - E[Y^{a=0}]`$ via IP weighting rests on the three standard identifiability conditions (Hernán & Robins 2020, Ch 12, which imports the Ch 3 §3.1 conditions; the same triad as standardization/g-formula):

1. **Conditional exchangeability** — [assumes](../assumptions/conditional-exchangeability.md): $`Y^a \perp\!\!\!\perp A | L`$ for all $`a`$ (the [conditional-exchangeability](../assumptions/conditional-exchangeability.md) assumption page).
2. **Positivity** — [assumes](../assumptions/positivity.md): $`\Pr[A = a | L = l] > 0`$ for every $`l`$ with $`\Pr[L = l] > 0`$ (the [positivity](../assumptions/positivity.md) assumption page; lint check 3 symmetric pair). Two IP-weighting-specific points: (a) under positivity failure the IP weighted mean remains *defined* (its denominator is never zero) but is a **biased** estimate of $`E[Y^a]`$ even under exchangeability — for a binary treatment the IPW contrast then has no causal interpretation, because it is "a contrast between two different groups" (Ch 3, Technical Point 3.1); (b) Fine Point 12.2 distinguishes structural from random zeroes — "Every time we use parametric estimation of IP weights in the presence of zero cells—like we did in estimating $`θ̂₁ = 3.4`$—, we are effectively assuming random nonpositivity." (Ch 12, p. 169). Structural zeroes, by contrast, preclude population-level inference — inference must be restricted to the strata in which structural positivity holds (Fine Point 12.2).
3. **Consistency** — [assumes](../assumptions/consistency.md): the observed outcome of an individual who received treatment level $`a`$ is the counterfactual outcome $`Y^a`$ (Ch 12, importing the Ch 3 §3.1 conditions); its two components are a precise definition of the counterfactual outcomes, through the specification of the intervention, and their linkage to the observed outcomes (Ch 3 §3.4–§3.5). The NHEFS example's own multiple-versions caveat (quitting progressively vs abruptly, etc.) is recorded at Ch 13, p. 182 — see [vague-intervention](../pitfalls/vague-intervention.md).

For the censoring extension, identification of $`E[Y^{a,c=0}]`$ additionally requires joint exchangeability $`Y^{a,c=0} \perp\!\!\!\perp (A, C) | L`$ and joint positivity for $`(A=a, C=0)`$; when components of $`L`$ are affected by treatment, this joint exchangeability will not generally hold, and alternative exchangeability conditions can license IP weighting (Ch 12 §12.6, p. 173).

## Limitations and cautions

- **Weight-model misspecification.** Misspecification of the model for $`f(A|L)`$ biases the effect estimate; robust-variance confidence intervals are conservative under correct specification but may undercover under misspecification (Ch 12 §12.2). Because IP weighting models the treatment while standardization models the outcome, the two methods' biases under misspecification generally differ, so "Large differences between the IP weighted and standardized estimate will alert us to the presence of serious model misspecification in at least one of the estimates." (Ch 13, p. 180). Chapter 13's practical advice: "Often there is no need to choose between IP weighting and the parametric g-formula. When both methods can be used to estimate a causal effect, just use both methods. Also, whenever possible, use doubly robust methods that combine models for treatment and for outcome in the same estimator." (Ch 13, p. 181).
- **Continuous treatments.** $`f(A|L)`$ is then a conditional density, which is generally hard to estimate, above all when $`L`$ is high-dimensional and has continuous components; the chapter therefore calls the use of IP weighting for continuous treatments often dangerous (Ch 12, p. 170). The chapter's headline warning: "One should be careful when using IP weighting for continuous treatments because the effect estimates may be exquisitely sensitive to the choice of the model or algorithm used to estimate the conditional density $`f(A|L)`$." (Ch 12, p. 171).
- **Near-violations of positivity** can produce extreme weights and unstable estimates; see the stable-weight frontier below.

## Stable weight estimation — the 2015–2021 frontier

A margin note of Ch 12 calls methods for more stable estimation of the weights an active area of research and refers to Imai and Ratkovic (2015), Wang and Zubizarreta (2020), Kallus and Santacatterina (2018), and Avagyan and Vansteelandt (2021) (Hernán & Robins 2020, Ch 12, p. 171, margin note; the Wang & Zubizarreta reference corresponds to the 2019 *Biometrika* article and the Kallus & Santacatterina reference to the 2021 *Journal of Causal Inference* journal version). The four contributions, each replacing or augmenting the "estimate the propensity score, then invert" pipeline with covariate balancing: through balancing estimating equations for the propensity-score coefficients (CBPS, SEAVE) or through direct optimization of the weights (minimal-dispersion weights, KOW):

- **CBPS** — Imai & Ratkovic (2015) estimate the propensity score by GMM-based covariate-balancing moment conditions instead of maximum likelihood, generalized to longitudinal MSMs ([src-imai-2015-robust-estimation-of-inverse-probability-weights](../sources/src-imai-2015-robust-estimation-of-inverse-probability-weights.md)).
- **Minimal dispersion approximately balancing weights** — Wang & Zubizarreta (2019) drop the explicit propensity model and solve a convex optimization minimizing weight dispersion subject to approximate balance constraints ([src-wang-2019-minimal-dispersion-approximately-balancing-weights](../sources/src-wang-2019-minimal-dispersion-approximately-balancing-weights.md)).
- **Kernel Optimal Weighting (KOW)** — Kallus & Santacatterina (2021) minimize worst-case RKHS discrepancies for time-dependent confounders plus a penalty for deviation from uniform weights, with the discrepancy count growing linearly (not exponentially) in the number of time periods ([src-kallus-2021-optimal-balancing-of-time-dependent-confounders](../sources/src-kallus-2021-optimal-balancing-of-time-dependent-confounders.md)).
- **SEAVE** — Avagyan & Vansteelandt (2021) retain the parametric propensity model but replace MLE with calibration-based estimating equations that adapt to the target estimand ([src-avagyan-2021-stable-inverse-probability-weighting-estimation](../sources/src-avagyan-2021-stable-inverse-probability-weighting-estimation.md)).

Full comparative analysis (what each method trades, scaling in $`T`$, theoretical guarantees): [stable-ip-weight-estimation-2015-2021](../syntheses/stable-ip-weight-estimation-2015-2021.md).

## Paradigm note

`paradigm: Robins`. The inverse-probability idea has survey-sampling roots (Horvitz-Thompson 1952, cited at What If Ch 2 for the nonparametric IPW machinery's origins, and Technical Point 12.1 for the Horvitz-Thompson vs Hajek estimator distinction), but IP weighting as a causal-inference method — the pseudo-population construction, marginal structural models, and censoring weights — is developed in the Robins g-methods program: "Both IP weighting and standardization are estimators of the g-formula, a general method for causal inference first described in 1986" (Ch 13, p. 181, citing Robins's g-computation algorithm formula), and the vault's canonical chapter source for the method (Ch 12) carries `paradigm: Robins`. The Ch 2 source page carries `paradigm: hybrid` because the chapter straddles paradigms (Rubin-style exchangeability statements alongside Robins-developed IP-weighting machinery); this method page follows the canonical Ch 12 chapter tag. Within the same program, per-protocol effects of sustained strategies in target trial emulation generally require g-methods — "Robins's g-methods are generally required, even in the absence of unmeasured confounding and model misspecification" (Hernán & Robins 2016, p. 761) — and inverse probability weighting also appears in that framework's list of adjustment methods for emulating random assignment (p. 760). The propensity score $`\Pr[A=1|L]`$ itself is shared nuisance machinery with propensity-score matching (the score is named at Ch 12, p. 165, margin, with a forward reference to Ch 15; see Common confusions).

## Connections

- [consistency](../assumptions/consistency.md) (assumes) — identifying assumption (with [positivity](../assumptions/positivity.md) and [conditional exchangeability](../assumptions/conditional-exchangeability.md)).
- [vague-intervention](../pitfalls/vague-intervention.md) — the several versions of treatment, which bear on the consistency condition in the method's own NHEFS working example (Ch 13, p. 182).
- [ate](../estimands/ate.md)
- [propensity-score](propensity-score.md)
- [doubly-robust-estimation](doubly-robust-estimation.md)
- [tmle](tmle.md)
- [marginal-structural-models](marginal-structural-models.md)
- [model-misspecification](../pitfalls/model-misspecification.md)
- [stable-ip-weight-estimation-2015-2021](../syntheses/stable-ip-weight-estimation-2015-2021.md) — synthesis of the four ch12-p.171-signalled stable-weight papers.
- [src-hernan-2020-what-if-ch2-randomized-experiments](../sources/src-hernan-2020-what-if-ch2-randomized-experiments.md) — nonparametric introduction (§2.4, pseudo-population, Technical Points 2.2–2.3).
- [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](../sources/src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) — canonical chapter: parametric IPW, stabilization, MSMs, censoring weights.
- [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](../sources/src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md) — the methodological twin (outcome-model side); "use both methods" guidance and doubly-robust extensions.
- [g-formula](g-formula.md)
- [g-estimation](g-estimation.md)
- [src-hernan-2020-what-if-ch3-observational-studies](../sources/src-hernan-2020-what-if-ch3-observational-studies.md) — identifiability conditions; Technical Point 3.1 on IPW behavior under positivity failure.
- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](../sources/src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) — IP weighting among the adjustment methods for target trial emulation; g-methods generally required for per-protocol effects of sustained strategies.
- [src-imai-2015-robust-estimation-of-inverse-probability-weights](../sources/src-imai-2015-robust-estimation-of-inverse-probability-weights.md), [src-wang-2019-minimal-dispersion-approximately-balancing-weights](../sources/src-wang-2019-minimal-dispersion-approximately-balancing-weights.md), [src-kallus-2021-optimal-balancing-of-time-dependent-confounders](../sources/src-kallus-2021-optimal-balancing-of-time-dependent-confounders.md), [src-avagyan-2021-stable-inverse-probability-weighting-estimation](../sources/src-avagyan-2021-stable-inverse-probability-weighting-estimation.md) — the stable-weight-estimation frontier.

Forward-references in prose (target pages not yet authored; no wikilinks until they exist): a **pseudo-population** concept page.

## Common confusions

Per vault `CLAUDE.md` § Disambiguation Dictionary (Tier 1 Q4 mandatory cross-reference):

- **PSM vs IPW (Dictionary row 5).** Both use the propensity score — $`\Pr[A=1|L]`$ is named the propensity score in Ch 12 (p. 165, margin, with forward reference to [Ch 15](../sources/src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores.md)) — but with different mechanics: PSM resamples (matches treated to control on the score) and discards unmatched units; IPW reweights every unit by $`1/f(A|L)`$ and retains all, with variable weights. The row's full decision-framework expansion (estimand, overlap, inference, and software axes) is at [psm-vs-ipw](../comparisons/psm-vs-ipw.md).
- **Conditional vs Marginal effect measure (Dictionary row 11).** IP weighting yields **marginal** estimates (the MSM $`E[Y^a]`$ averages over the population), or conditional ones when the MSM itself conditions on a baseline $`V`$ — the §12.5 model $`E[Y^a|V]`$, fitted with $`W^A`$, $`SW^A`$ or (typically more efficient) $`SW^A(V) = f(A|V)/f(A|L)`$. Stratification and outcome regression, by contrast, yield conditional estimates, unless these are averaged over $`L`$ (standardization).
- **Conditional exchangeability (Hernán-Robins) vs No unmeasured confounding (Rubin) (Dictionary row 1).** The method's first identifying assumption, written $`Y^a \perp\!\!\!\perp A | L`$ in the Hernán-Robins notation used throughout Ch 12; operationally equivalent to Rubin's "no unmeasured confounding".
- **Confounding vs Selection bias (Dictionary row 7).** The method operationalizes the distinction with separate weights: confounding (shared causes of $`A`$ and $`Y`$) is adjusted via $`W^A`$; selection bias from censoring is adjusted via $`W^C`$; joint adjustment uses $`W^{A,C} = W^A \cdot W^C`$ (Ch 12, §12.6).
- **Nonstabilized vs stabilized weights.** $`W^A = 1/f(A|L)`$ versus $`SW^A = f(A)/f(A|L)`$ (Ch 12, p. 168). Same point estimate under a saturated weighted model; stabilization buys narrower confidence intervals only for non-saturated models. Not to be confused with weight truncation, in which outlying weights are replaced with less extreme ones (Kallus & Santacatterina 2021, p. 4; see [stable-ip-weight-estimation-2015-2021](../syntheses/stable-ip-weight-estimation-2015-2021.md) § Common confusions).
- **IP weighting vs standardization (g-formula).** Equivalent nonparametrically under positivity for a discrete treatment (Ch 2, Technical Point 2.3; the equivalence fails for continuous $`A`$) but parametrically distinct: IPW models the treatment, standardization models the outcome; their misspecification biases will not generally have the same magnitude and direction (Ch 13, §13.4). *[Dictionary-expansion candidate — also flagged by the Ch 13 source page's Common confusions.]*

## Open Questions

- **Continuous treatments with time-varying confounders.** The Ch 12 caveat is specifically about the continuous case, yet all four signalled papers work with binary treatments (the three longitudinal methods assume a binary treatment at each time point; Wang & Zubizarreta 2019 works with a binary treatment indicator in the point-treatment setting); the extension of covariate-balancing and kernel-based approaches to continuous treatments with time-varying confounders remains an open frontier as of 2021 (see [stable-ip-weight-estimation-2015-2021](../syntheses/stable-ip-weight-estimation-2015-2021.md) § Open Questions).
- **Doubly robust combinations.** Ch 13 §13.4 (Fine Point 13.2, Technical Points 13.2–13.3) develops doubly-robust estimators combining the IPW treatment model with an outcome model (AIPW, TMLE connections).
- **Time-varying treatments.** This page covers the time-fixed setting of Part II; IP weighting of MSMs for sustained strategies (Part III; sequential exchangeability; treatment-confounder feedback) is not developed here.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md § Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-11 — Page created (AI-authored under the user-authorized 2026-06-11 forward-ref completion task; resolves the forward-ref from [stable-ip-weight-estimation-2015-2021](../syntheses/stable-ip-weight-estimation-2015-2021.md) § Connections; the Ch 2 source page's prose forward-reference names this slug, `wiki/methods/ip-weighting.md`, as the anchor target). All claims grounded in the `sources:` entries via their audit-passed source pages; quotes copied verbatim from PDF-verified text. `status: draft` pending CI-wiki-audit substantive audit + fresh-spawn confirming audit.
- 2026-06-11 (promotion) — CI-wiki-audit-style 18-question audit (6 fresh-spawn D-rounds + V-round disconfirmation verifiers) found 0 Critical / 5 confirmed Major (frontmatter `sources:` missing `hernan2016usingbigdata`; over-asserted "is THE g-method deployed for time-varying treatments in Part III"; missing Dictionary row 7 cross-reference despite the page operationalizing $`W^A`$ vs $`W^C`$; dropped Ch 3 Technical Point 3.1 hedge; "G-method status" content misplaced under Limitations) — all fixed, plus 6 minor fixes (incl. the Ch 2 `paradigm: hybrid` acknowledgment in the Paradigm note and the unsourced "Rosenbaum-Rubin matching tradition" gloss replaced with sourced phrasing). A fresh-spawn confirming audit on the fixed page returned clean (48 claims vs the 9 raw PDFs; all quotes word-for-word, all numerics exact); its one cosmetic note (phantom "Ch 12 § Identification" section shorthand) was fixed post-verdict. `draft → audit-passed`; `audit_scope: facts-only` / `audited_on: 2026-06-11` / `audited_by: fable5-pageauthor-v1` written; report `_meta/audit-reports/2026-06-11-0541-ip-weighting.md`; `wiki/index.md` row synced. Mental-model layer (→ `reviewed`) remains the user's.
- 2026-06-26 (promotion) — `audit-passed → ai-verified`. GPT cross-model check-triage-fix gate via `codex(gpt-5.5)` (manual NON-SOURCE track, Option-A PDF-fallback per ADR 0014). 1 confirmed fix: `(Ch 12 §12.2, Limitations)` → `(Ch 12 §12.2)` ("Limitations" was this wiki page's own section name, not a What-If Ch 12 subsection). 2 math-delimiter `$…$`-vs-backtick FPs refuted; NIS chain-gap quotes (Ch 3 Technical Point 3.1 "no causal interpretation…"; Ch 12 p.170 continuous-density) PDF-verified verbatim; round-2 PDF-fallback codex CLEAN. Blind fresh-spawn confirming audit (Auditor B, IPW nexus): 0 Critical / 0 Major / 0 minor on this page (one note on `last_updated: 2026-06-26` — adjudicated: pre-existing on `main` from the 2026-06-25/26 A0 cross-linking, not this task's edit, resolved by this promotion). `cross_model_verified_by: codex(gpt-5.5)` / `cross_model_verified_on: 2026-06-26` written (audit triple preserved); index.md row synced; report `_meta/audit-reports/2026-06-26-xmodel-ip-weighting.md`. Mental-model layer (→ `reviewed`) remains the user's.
- 2026-07-07 — § Common confusions row-5 bullet gained a pointer to the newly-landed [psm-vs-ipw](../comparisons/psm-vs-ipw.md) comparison page (that row's decision-framework expansion). Beyond-cosmetic edit on a cross-verified page → queued stale-reverify per the v2.4 responsibility rule (page stays `cross-verified`; staleness marks but never demotes).

</details>
