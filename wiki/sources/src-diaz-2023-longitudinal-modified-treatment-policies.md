---
title: "Nonparametric causal effects based on longitudinal modified treatment policies"
type: source
tags:
  - causal-inference
  - LMTP
  - MTP
  - TMLE
  - IPW
  - SDR
  - g-formula
  - positivity
  - doubly-robust
  - continuous-exposure
  - longitudinal
  - time-varying-confounding
  - targeted-learning
  - methods-paper
created: 2026-06-25
last_updated: 2026-12-29
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-26
audited_by: opus-confirming-ci-audit-wf-v1
cross_model_verified_by: codex(gpt-6)
cross_model_verified_on: 2026-12-28
sources:
  - diaz2023nonparametriccausaleffects
citation_key: diaz2023nonparametriccausaleffects
study_design: methods-paper
doi: 10.1080/01621459.2021.1955691
paradigm: hybrid
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-28 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1080/01621459.2021.1955691](https://doi.org/10.1080/01621459.2021.1955691)

# Nonparametric causal effects based on longitudinal modified treatment policies

## TL;DR
The **theory paper** behind the LMTP framework (Díaz, Williams, Hoffman & Schenck; *JASA* 2023). Most causal-inference methods define counterfactuals under interventions that **set the exposure to a fixed value**; for continuous or multi-valued, time-varying exposures such static counterfactuals "may be of little practical interest" and **positivity violations** are likely with most such exposures. **Longitudinal modified treatment policies (LMTPs)** instead define interventions where the post-intervention exposure is a function `d(at, ht)` of the unit's own (natural) treatment value and history — e.g., increase the exposure by a given amount whenever this is feasible. The paper's contributions: (1) a **novel sequential-regression identification formula** (an alternative expression of the extended g-formula) for the LMTP effect; (2) derivation of the **efficient influence function (EIF)** and the **nonparametric efficiency bound**; (3) **four estimators** — IPW, g-computation/substitution, **TMLE**, and a **sequentially doubly robust (SDR)** estimator. TMLE and SDR are efficient and √n-consistent under assumptions; the SDR is consistent if, *at each time point*, **either** an outcome regression **or** a treatment mechanism is consistently estimated. Methods are implemented in the open-source R package **`lmtp`** (GitHub: `nt-williams/lmtp`, and CRAN). The motivating application estimates the effect on 14-day survival of **increasing the P/F (PaO₂/FiO₂) ratio by 50 units** for patients with acute respiratory failure (P/F < 300), among intubated ICU patients.

## Background
Most modern causal-inference methods use a potential-outcome framework that defines effects as contrasts between outcome distributions under hypothetical worlds in which the cause is set to a fixed value. For binary exposures the difference in mean outcome between the two worlds is the average treatment effect; for multi-valued exposures, the **dose-response curve** (outcome expectation under assigning each fixed exposure value to the whole population). The paper lists four challenges that motivate an alternative:

1. **No feasible static intervention.** For some exposures (e.g., physical activity) it is hard to conceive an intervention that would set them statically ("make everyone exercise 30 min"), even in principle, so the dose-response effect cannot reasonably be realised in the real world.
2. **Restrictive parametric assumptions.** Summarising the infinite-dimensional dose-response curve often requires arbitrary parametric assumptions (often encoded in marginal structural models) that "are typically wrong".
3. **No √n-consistency.** Nonparametric estimators of the dose-response curve cannot achieve √n-consistency because the parameter is not pathwise differentiable (e.g., Kennedy et al. 2017 converge at the slower (nh)^{1/2} rate).
4. **Positivity violations.** Static effects are not identified when some units have zero chance of receiving some of the exposure levels under consideration — "violations to the positivity assumption" — which are likely with most continuous and multi-valued exposures and are **exacerbated when exposures are measured at multiple time points**.

As a remedy the literature has considered interventions that depend on unit characteristics (**dynamic regimes**), draw from a possibly-unknown distribution (**stochastic interventions**), or are a random or deterministic function of the **observed** treatment value (Stock 1989; Robins, Hernán & Siebert 2004). Díaz & van der Laan (2012) studied exposure-shifting interventions for a single time point; **Haneuse & Rotnitzky (2013)** generalised these and coined **modified treatment policy (MTP)**, the name adopted here. The present paper extends MTPs to the longitudinal setting, building on the **natural value of treatment** (the value treatment would take at time `t` if the intervention were discontinued just before `t`; Robins, Hernán & Siebert 2004; Richardson & Robins 2013; Young, Hernán & Robins 2014).

## Methods
This is a **methods/theory paper**; it is organised around notation, two effect definitions, three examples, identification, optimality theory, and four estimators.

**Notation.** A unit's data are `Z = (L₁, A₁, L₂, A₂, …, L_τ, A_τ, Y) ~ P`, where `Lt` are time-varying covariates, `At` is a **vector of intervention variables** (treatment and/or censoring status), `Y = L_{τ+1}` is the end-of-follow-up outcome, and `τ` is the number of time points. `Ht` denotes history just before `At`. Effects are formalised through a **nonparametric structural equation model (NPSEM; Pearl 2009)**: `Lt = f_{Lt}(At−1, Ht−1, U_{L,t})`, `At = f_{At}(Ht, U_{A,t})`, `Y = f_Y(Aτ, Hτ, U_Y)`.

**The two effects** (contrasts under different functions `d`; `ψ` on this page is the paper's `θ`). Both are defined via a **user-given function `d(at, ht)`** that maps a treatment value and history to a new exposure value:
- **LMTP** — `ψ_lmtp = E{Y(Ā^d)}`, the outcome mean under the regime (which may include a randomizer, p. 849) that, at each `t`, sets the exposure to `d(At(Ā^d_{t−1}), Ht(Ā^d_{t−1}))` (a function of the natural value of treatment).
- **LMTP stochastic intervention (LMTP-SI)** — `ψ_lmtp-si = E{Y(Q̄^d)}`, where each unit's exposure is a **random draw** from `G^d_t`, the distribution of `d(At, Ht)` given `Ht`, rather than set by `d` from the unit's own natural value; in the paper's example (encouraging people to exercise more) this represents a population-level behaviour shift. The paper notes the difference between LMTP and LMTP-SI is "subtle but important" and leads to **different identification assumptions**.

**Three illustrative regimes `d`:**
- **Example 1 (Threshold LMTP).** Effect of exercising ≥30 min/day on coronary heart disease (revisiting Taubman et al. 2009): `d(at, ht) = 1(at ≥ 30)at + 1(at < 30)30` — set exercise to 30 if below 30, otherwise leave unchanged.
- **Example 2 (Shift LMTP).** A continuous exposure (drug dose, P/F ratio): `d(at, ht) = at + δ` if `at ≤ ut(ht) − δ`, else `at` — increase the exposure by `δ` **whenever that increase is feasible** for a unit with that history. The motivating application uses δ = 50 for P/F ratio, in patients with a P/F ratio below 300. First introduced (single time point) by Díaz & van der Laan (2012).
- **Example 3 (Incremental propensity-score interventions; Kennedy 2019).** For binary exposures, `A^d_t` is a Bernoulli draw with a **shifted propensity score**.

**Four estimators** (Section 5):
1. **IPW** (inverse probability weighted) — extends Young, Hernán & Robins (2014), reweighting by the product over time of the density ratios `rt = g^d_t / gt`.
2. **g-computation / substitution** — extends Robins, Hernán & Siebert (2004) and Taubman et al. (2009), plugging the recursively-estimated sequential regressions into Equation (2). Under data-adaptive estimation of the nuisance parameters, the IPW and substitution estimators generally cannot achieve √n-consistency, and the asymptotic distribution will generally be unknown, making it difficult to construct confidence intervals (pp. 851-852).
3. **TMLE** (targeted minimum loss-based estimator) — a generalisation of van der Laan & Gruber (2012) / Díaz & van der Laan (2018); iteratively tilts the outcome regressions to solve the EIF estimating equation. **Locally efficient, √n-consistent, and (τ+1)-multiply robust consistent, under assumptions.**
4. **SDR** (sequential regression estimator via SDR unbiased transformations) — generalises Luedtke et al. (2017) and Rotnitzky, Robins & Babino (2017). Same efficiency properties as the TMLE but **2^τ-multiply (sequentially doubly) robust consistent.**

For the nuisance functions the authors propose the **Super Learner** ensemble; cross-fitting (sample splitting) is used to obtain √n-convergence while avoiding entropy conditions. The density ratio `rt` is estimated by **recasting it as a classification problem** on an augmented dataset of size `2n` (each observation duplicated, once with its observed exposure and once with the intervened exposure; Section 5.4).

## Identification
The first step is to write the causal parameters as a function of only the observed-data distribution `P`. Three sufficient assumptions are stated under the NPSEM (a fourth follows for the optimality theory):

- **Assumption 1 (Positivity).** If `(at, ht) ∈ supp{At, Ht}` then `(d(at, ht), ht) ∈ supp{At, Ht}` for all `t`. Informally: any history under which a given exposure is observable must also admit the post-intervention exposure `d(at, ht)`. The paper notes that this assumption **"may be enforced by definition of `d`"** when enough is known about the conditional support; LMTPs "can be designed to satisfy the positivity assumption" (p. 846).
- **Assumption 2 (Standard sequential randomization).** `U_{A,t} ⊥ (U_{L,s} : s > t) | Ht` — satisfied if all common causes of `At` and future covariates `Ls : s > t` are measured and recorded in `Ht`.
- **Assumption 3 (Strong sequential randomization).** `U_{A,t} ⊥ (U_{L,s}, U_{A,s} : s > t) | Ht` — **stronger** than Assumption 2; satisfied if all common causes of `At` and `(As, Ls) : s > t` are measured and recorded in `Ht`.

**Theorem 1 (Identification).** Set `m_{τ+1} = Y`; for `t = τ,…,1` recursively define `mt(at, ht) = E[m_{t+1}(A^d_{t+1}, H_{t+1}) | At = at, Ht = ht]`, and `ψ = E[m₁(A^d₁, L₁)]`. Then **(i)** under Assumptions 1 and 2, `ψ_lmtp-si` is identified as `ψ`; **(ii)** under Assumptions 1 and **3**, `ψ_lmtp` is identified as `ψ`. The two effects thus differ in the *strength* of the sequential-randomization assumption required (Theorem 1 uses the stronger Assumption 3 for LMTP and only Assumption 2 for LMTP-SI — identical to that required for ordinary dynamic interventions, so the LMTP functional "can still be interpreted as a causal effect even under the standard identifiability assumptions required for dynamic regimes").

This **sequential-regression formula is an alternative expression of the extended g-formula** of Robins, Hernán & Siebert (2004) and Richardson & Robins (2013). The setup also accommodates **loss-to-follow-up** (let one component of `At` be an uncensored indicator with monotone censoring), **survival/time-to-event analysis**, and **missing exposures**.

**Assumption 4 (Piecewise smooth invertibility for continuous exposures)** is added for the optimality theory: the support of `At` given `ht` can be partitioned into subintervals on which `d(·, ht)` is invertible and the inverse has a derivative — sufficient to handle non-smooth interventions such as the shift in Equation (1) via a change-of-variable formula.

## Results
### Optimality theory
**Theorem 2 (Efficient influence function).** Assuming either `At` is discrete for all `t`, or `At` is continuous and `d` satisfies Assumption 4 (and `d` does not depend on `P`), the EIF in the nonparametric model for `ψ = E[m₁(A^d₁, L₁)]` is `φ₁(Z) − ψ`. For a single time point (`τ = 1`) this reduces to the EIF of Díaz & van der Laan (2012): `r(A,L)[Y − m(A,L)] + m(d(A,L), L) − ψ`, with efficiency bound `Var{φ₁(Z) − ψ} = E[r²(A,L)Var(Y|A,L)] + E[m(d(A,L),L) − ψ]²` (the last square is taken inside the expectation). The bound depends on (i) the conditional outcome variance, (ii) treatment-effect heterogeneity, and (iii) how much the intervention `d` differs from the observed regime (via the density ratio `r`). That the EIF supports **multiple robustness** is described as "a surprising fact that should not be expected for general interventions that depend on the natural value of treatment".

**Weak convergence.** Under the conditions of **Theorem 3 (TMLE)** and **Theorem 4 (SDR)** — essentially `Σt ‖r̂t − rt‖·‖m̃t − mt‖ = oP(n^{−1/2})`, with `m̃t` the tilted outcome regression of the TMLE, where for the SDR the second factor is the outer-regression error `‖m̌t − m̌†t‖`, achievable if each nuisance is estimated at `oP(n^{−1/4})`, and density ratios `rt` and estimates `r̂t` that are bounded by a constant with probability 1 (pp. 853-854) — both estimators are asymptotically normal at the nonparametric efficiency bound, enabling Wald-type confidence intervals. **TMLE is (τ+1)-multiply robust (Lemma 2); SDR is 2^τ-multiply / sequentially doubly robust (Lemma 4)** — the SDR is consistent if, for each `t`, *either* `‖r̂t − rt‖ = oP(1)` *or* the outer-regression error is `oP(1)`.

### Illustrative application (ICU hypoxemia)
The effect of increasing the **P/F ratio by 50 units among patients with acute respiratory failure (P/F < 300)** on 14-day survival was estimated in **10,044 intubated ICU patients** (Weill Cornell Critical carE Database for Advanced Research, WC-CEDAR). Study time begins at intubation; baseline confounders included age, sex, race, number of Elixhauser comorbidities, and pneumonia status; time-dependent confounders included daily mechanical-ventilation status (invasive/non-invasive) and the **SOFA score with the pulmonary component removed**; patients were censored at hospital discharge; there were **14 time points**. The nuisance functions `rt`, `mt` were fit with a Super Learner (MARS, extreme gradient boosting, ℓ₁-regularised logistic [LASSO], and simple logistic), conditioning on the complete history with **no Markov assumptions**.

Using **SDR** adjusting for right censoring: estimated 14-day survival was **88.3% (95% CI 87.5, 89.0%)** under no intervention and **89.8% (95% CI 88.0, 91.5%)** under the +50 P/F shift among hypoxic patients — an estimated **increase of 1.5% (95% CI −0.1, 3%)**. The TMLE, substitution, and SDR estimators produced comparable results, but the **IPW estimated an increase of 22% in survival** (a difference of 0.223 in Table 1); the disagreement is attributed to the **high variability of the density ratios** (the weights `Πt r̂t` have a coefficient of variation of 5.5%), and the authors note this IPW instability "does not mean that there are positivity violations in our application" (the maximum value of `Πt r̂t` was 97.7).

**Table 1** (values transcribed verbatim, column headings shortened; the source caption reads "28-day ICU mortality", but the body text and the tabulated values describe **14-day survival** — see the fidelity note below the table):

| Estimator | No shift Est. | SE | 95% CI | Trt. Policy Est. | SE | 95% CI | Trt. Effect Est. | SE | 95% CI | P |
|---|---|---|---|---|---|---|---|---|---|---|
| IPW | 0.754 | – | (–, –) | 0.978 | – | (–, –) | 0.223 | – | (–, –) | – |
| Sub. | 0.877 | – | (–, –) | 0.891 | – | (–, –) | 0.014 | – | (–, –) | – |
| TMLE | 0.888 | 0.004 | (0.880, 0.895) | 0.896 | 0.009 | (0.879, 0.914) | 0.009 | 0.008 | (−0.006, 0.024) | 0.244 |
| SDR | 0.883 | 0.004 | (0.875, 0.890) | 0.898 | 0.009 | (0.880, 0.915) | 0.015 | 0.008 | (−0.001, 0.030) | 0.053 |

*Source: Díaz et al. (2023), Table 1, p. 856. **Fidelity note:** the printed caption says "28-day ICU mortality", yet the body text reports "14-day survival" and the "No shift" SDR estimate (0.883) equals the 88.3% 14-day survival under no intervention of the body text, i.e., these are survival probabilities, not mortality. This is a source-internal inconsistency, preserved here verbatim and not silently reconciled.*

### Simulation study (supplement)
A Monte Carlo study (n ∈ {200, 800, 1800, 3200, 5000}, τ = 4, 1000 datasets each) gave results that "are largely what should be expected according to theory": when all nuisances are consistent the √n-bias of TMLE and SDR converges to zero and they attain the efficiency bound; **when only the SDR's weaker (2^τ) condition holds but not the TMLE's, only the SDR seems consistent**, illustrating the practical payoff of sequential double robustness. The IPW is inconsistent whenever any `rt` estimator is inconsistent. With all models correctly specified, the EIF-based standard error seems to **underestimate** the true SE at all sample sizes considered, yielding slightly below-nominal coverage; in the three scenarios with some or all nuisances inconsistent, both estimators' intervals had zero asymptotic coverage (suppl. p. 4). The inconsistent estimators ignore all covariates and fit an intercept-only model, a type of inconsistency that the authors call unlikely in practice (suppl. p. 2).

## Figures

### Figure 1 (p. 855)
![Figure 1](../source-figures/diaz-2023-longitudinal-modified-treatment-policies/curated/fig-01-page-11.png)

*Figure 1. Pre- and postintervention distribution of the P/F ratio at day 1 in our illustrative application.*

*Figure from Díaz et al. (2023), [original source](https://doi.org/10.1080/01621459.2021.1955691). © its authors or publisher; not covered by this repository's licence.*

## Limitations
Stated by the authors (and structural limits of the framework):
- **EIF/efficiency theory requires `d` not to depend on `P`** (Theorems 2-4). Multiple robustness "is not generally possible for random regimes `d` that depend on `P`"; such data-dependent interventions fall outside the efficiency results given here.
- The **parameter of the threshold intervention of Example 1 is not pathwise differentiable**, so √n-consistent estimators of its effect cannot be constructed; the reason given is that it involves the effect of a static intervention setting a continuous exposure to one value, and efficient estimation theory is not available for such parameters in the nonparametric model (p. 850). For continuous exposures the efficiency results assume piecewise smooth invertibility (Assumption 4), which leaves out that threshold rule.
- **No multiply robust confidence regions / p-values.** "[T]he TMLE and SDR estimators proposed in this paper do not allow for the construction of multiply robust confidence regions or p-values"; they "could possibly be adapted" by extending the methods of Díaz (2019).
- **SDR pseudo-outcomes can fall outside the outcome bounds**, potentially yielding an estimate outside the parameter space — this "may be especially problematic if the intervention `d` is allowed to yield near violations of the positivity assumption," where `rt` may be highly variable (remediable by truncation; an infinite-dimensional TMLE extension may be more principled).
- **Convergence rates under misspecification are not provided** for the TMLE and the SDR (Lemmas 2 and 4 give consistency conditions, not rates; the paper calls the rate of the SDR unknown in its example of `τ = 2` with `m₂` inconsistently estimated); the authors *conjecture* better finite-sample behaviour for the SDR than for the TMLE and explore it in the simulation studies of the supplement.

## Connections
- [src-hoffman-2022-illustrated-guide-modified-treatment-policies](src-hoffman-2022-illustrated-guide-modified-treatment-policies.md) — the **applied/tutorial companion** to this theory paper (illustrated guide to MTPs); read together as theory ↔ illustration.
- [src-williams-2024-beyond-the-ate-ser-course](src-williams-2024-beyond-the-ate-ser-course.md) — SER course material on going "beyond the ATE", covering the LMTP/MTP estimands this paper formalises.
- [src-sverdrup-2023-treatment-heterogeneity-right-censored-grf](src-sverdrup-2023-treatment-heterogeneity-right-censored-grf.md) — a neighbouring strand on treatment-effect heterogeneity under right censoring; it too corrects for censoring and first estimates nuisance functions, for one binary treatment.
- [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md) — the **g-formula**; the sequential-regression identification (Theorem 1) re-expresses its extended form.
- [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) — IP weighting / MSMs; the LMTP IPW estimator extends this lineage (and the paper critiques static MSM dose-response curves).
- [src-hernan-2020-what-if-ch14-g-estimation-of-structural-nested-models](src-hernan-2020-what-if-ch14-g-estimation-of-structural-nested-models.md) — g-estimation, another of the g-methods, there for a treatment that does not vary over time.
- [ip-weighting](../methods/ip-weighting.md) (uses) — one of the four estimators is an inverse-probability (density-ratio) weighted estimator.
- [consistency](../assumptions/consistency.md) (assumes) — the link between observed and potential outcomes, in this wiki's reading; the article builds its counterfactuals from structural equations.
- [positivity](../assumptions/positivity.md) (assumes) — an assumption central to this paper.
- [tmle](../methods/tmle.md)
- *Forward-refs* (⚠ MVI-advisory; pages not yet built): sequential-randomization (assumes) · sequentially-doubly-robust-estimation · modified-treatment-policy · efficient-influence-function — the named assumptions, estimators, and concepts central to this paper.

## Common confusions
- **Estimand vs Estimator vs Estimate** (Disambiguation Dictionary) — this paper is a textbook case of the distinction: it first *defines* a fixed target parameter (the LMTP statistical estimand `ψ = E[m₁(A^d₁, L₁)]`), then proposes **four different estimators** of that single estimand (IPW, substitution, TMLE, SDR), which can produce materially different *estimates* in one sample (for the difference between the two policies, the IPW's 22% vs the others' 0.9% to 1.5%) without the estimand changing. Keeping the three separate is what makes the paper's explanation, that the IPW disagrees because of the high variability of the density ratios, a statement about estimators, not about the causal effect.
- **Identification vs Estimation** (Disambiguation Dictionary) — the paper's architecture mirrors this exactly: Section 3 (**identification**, Theorem 1) asks whether `ψ_lmtp` / `ψ_lmtp-si` are functions of the observed-data distribution under the (infinite-population) assumptions of positivity + sequential randomization, while Sections 4-5 (**estimation**) ask how to recover the identified parameter from a finite sample with valid inference (efficiency bound, √n-consistency, multiple robustness). The threshold-LMTP example shows a parameter can be *identified* yet not √n-*estimable*.
- **Conditional exchangeability vs No unmeasured confounding** (Disambiguation Dictionary) — the paper's **sequential randomization** Assumptions 2/3 are the longitudinal, NPSEM-phrased analogue of conditional exchangeability/no-unmeasured-confounding at each time point; the "[s]tandard" vs "[s]trong" distinction (whether future *treatment* as well as future *covariates* are de-confounded) is what separates identification of the LMTP-SI from that of the LMTP.

## Quotes
> "Longitudinal modified treatment policies (LMTPs) are a recently developed nonparametric alternative that yield effects of immediate practical relevance with an interpretation in terms of meaningful interventions such as reducing or increasing the exposure by a given amount." (p. 846)

> "LMTPs also have the advantage that they can be designed to satisfy the positivity assumption required for causal inference." (p. 846)

> "Two of our estimators are efficient, and one is sequentially doubly robust in the sense that it is consistent if, for each time point, either an outcome regression or a treatment mechanism is consistently estimated." (p. 846)

> "Using SDR to adjust for right censoring, we estimated the 14-day survival under no intervention on P/F ratios to be 88.3% (95% CI 87.5, 89.0%)." (p. 856)

## Open Questions
- The framework establishes **consistency** for SDR under misspecification but leaves the **convergence rate unknown**; the conjecture that SDR has better finite-sample behaviour than TMLE is empirical here — how does this resolve in subsequent work?
- The proposed TMLE/SDR do not yield **multiply robust confidence regions / p-values**; the authors point to extending Díaz (2019) — a concrete open extension.
- The printed **Table 1 caption ("28-day ICU mortality")** is inconsistent with the body's "14-day survival" and with the tabulated survival probabilities; an erratum or the package documentation would clarify which label is intended (the values match the 14-day-survival narrative).
- How do the LMTP estimands and the `lmtp` software interface with the **target-trial / per-protocol** literature on sustained time-varying strategies (a bridge worth a dedicated comparison page)?

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->


