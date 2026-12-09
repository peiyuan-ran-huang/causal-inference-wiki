---
title: "Diagnosing and Responding to Violations in the Positivity Assumption"
type: source
tags:
  - positivity
  - causal-inference
  - IPTW
  - marginal-structural-model
  - double-robust
  - TMLE
  - parametric-bootstrap
  - methods-paper
created: 2026-06-07
last_updated: 2026-06-12
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-09
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources:
  - petersen2010diagnosingrespondingviolations
citation_key: petersen2010diagnosingrespondingviolations
study_design: methods-paper
doi: 10.1177/0962280210386207
paradigm: hybrid
estimand: ATE
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1177/0962280210386207](https://doi.org/10.1177/0962280210386207)

# Diagnosing and Responding to Violations in the Positivity Assumption

## TL;DR
Petersen et al. (2010) provide a comprehensive treatment of the positivity assumption in causal inference, presenting the parametric bootstrap as a diagnostic tool for quantifying estimator-specific bias due to positivity violations (termed "ETA.Bias"), and reviewing four practical approaches for responding to such violations -- all of which trade proximity to the initial target parameter for improved identifiability.

## Background
The identifiability of causal effects requires not only sufficient control of confounding but also sufficient variability in treatment assignment within confounder strata -- the positivity (or experimental treatment assignment, ETA) assumption. While confounding bias is well-recognized, positivity violations and near-violations can increase both the variance and bias of causal effect estimates and, if undiagnosed, can threaten the validity of causal inferences.

Positivity violations arise for two reasons: (1) structural (theoretical) violations, where it is theoretically impossible for certain covariate subgroups to receive a given treatment (e.g., absolute contraindications), which do not improve with increasing sample size; and (2) practical (finite-sample) violations arising by chance, which are particularly common when treatment is continuous or multi-level, or when the covariate adjustment set is large and/or contains continuous variables. The paper builds on prior work by Wang et al. (ref 5), who proposed a parametric bootstrap-based diagnostic, and on the marginal structural model and IPTW estimation literature of Robins and colleagues (refs 2-4, 9-10, 21).

## Methods
The paper is structured as a methods review and methodological contribution, organized around six components:

1. **Causal model and target parameter** (Section 2): A non-parametric structural equation model (NPSEM) framework is used to define the causal model and target parameter. The target causal parameter is defined using a marginal structural working model (MSM) as the projection of the true causal curve E_FX(Ya | V) onto a parametric model m(a, V | beta) according to a projection function h(a, V) (equation 4). The authors emphasize the "working model" approach, which defines the target parameter within the original non-parametric statistical model without requiring the parametric model to be correctly specified.

2. **Estimator behaviour under positivity violations** (Section 3): Three classes of estimators are reviewed -- G-computation, IPTW, and doubly robust (A-IPTW and TMLE) -- and their differential sensitivity to positivity violations is characterized. The IPTW estimator is shown to be particularly sensitive: as fewer individuals in a covariate stratum receive treatment, weights become extreme, and when no individuals receive treatment, bias can increase while variance decreases (a dangerous pattern where threats to valid inference are not reflected in either the weights or in estimator variance).

3. **Parametric bootstrap diagnostic** (Section 4): The ETA.Bias algorithm is presented, which uses the parametric bootstrap to estimate the component of finite-sample bias specifically attributable to positivity violations. The algorithm estimates the data-generating distribution, generates bootstrap samples, and compares the mean of the bootstrapped estimator with the known true parameter value under the estimated distribution.

4. **Simulation study and data application** (Section 5): The diagnostic is evaluated using simulated data (from a data-generating distribution published by Freedman and Berk, ref 29) and applied to an HIV resistance mutations dataset.

5. **Responses to positivity violations** (Section 6): Four approaches are reviewed, each trading proximity to the initial target for improved identifiability.

6. **Systematic parameter selection** (Section 6.5): The paper advocates defining a family of parameters indexed by a tuning parameter and using the parametric bootstrap to select the member that maximizes proximity to the initial target while maintaining acceptable bias.

## Identification
The paper discusses two identifying assumptions for causal effects under the NPSEM framework:

- **Randomisation assumption**: A is independent of Ya given W, for all a (equation 6). Under the Markov NPSEM (equation 1), this holds automatically; alternatively, it can be assessed via the backdoor criterion on the causal graph (citing Pearl 2000, ref 6).

- **Strong positivity assumption (ETA)**: inf_{a in A} g0(a | W) > 0, a.e. (equation 7) -- each possible treatment level occurs with positive probability within each stratum of W. This is the paper's primary focus. The strong form is needed for non-parametric identification of P_FX(Ya = y, W = w) for all (a, y, w).

- **Weaker positivity assumption**: The paper shows that the positivity assumption needed for identifiability is both model-specific and parameter-specific. For the MSM working model parameter beta(FX, m, h), the required positivity assumption (equation 8) is: sup_{a in A} h(a, V) / g0(a | W) < infinity, a.e. -- which can be substantially weaker than (7) depending on the projection function h(a, V). For example, choosing h(a, V) = g0(a | V) (stabilized weights) weakens the assumption by allowing extrapolation to sparse areas via the model m.

The paper emphasizes that parametric model assumptions can further weaken positivity requirements but warns that such assumptions "are particularly dangerous; however, because they extrapolate to regions of the joint distribution of (A, W) that are not supported by the data" (p. 36).

## Results
**Simulation study** (Section 5.1): Data were simulated from a distribution with W = (W1, W2) bivariate normal, Q-bar_0(A, W) = 1 + A + W1 + 2W2, and g0(1 | W) = Phi(0.5 + 0.25W1 + 0.75W2), yielding g0 in [0.001, 1] (practical positivity violation). The true target parameter was E(Y1 - Y0) = 1. Key findings from 250 samples of size 1000:

- The G-computation estimator remained minimally biased when Q-bar_n was consistent (bias = 0.007, MSE = 0.009 under Qcgc) but was highly biased when Q-bar_n was misspecified (bias = 1.145, MSE = 1.336 under Qmgc).
- The IPTW estimator showed substantial bias even with consistent models (bias = 0.544, MSE = 0.989 under Qcgc with unbounded weights), and bias increased with weight truncation (bias = 1.935, MSE = 3.787 at bounds [0.1, 0.9]).
- The DR estimators (A-IPTW, TMLE) achieved lowest MSE when Q-bar_n was consistent and gn was inconsistent but satisfied positivity. TMLE performed well even when Q-bar_n was inconsistent but gn was correctly specified and bounded at [0.025, 0.975].
- For correctly specified Q-bar_n and gn (unbounded), the mean ETA.Bias was 78% and 69% of the true finite-sample bias for the IPTW and TMLE estimators, respectively. With bounded gn, ETA.Bias for IPTW was 96-98% of the true bias.

**HIV resistance mutations application** (Section 5.2): Analysis of 401 treatment change episodes (TCEs) from an observational cohort of HIV-infected patients, estimating the effect of two protease mutations (p82AFST, present in 25% of TCEs; p82MLC, present in 1% of TCEs) on viral response to lopinavir, adjusting for 35 baseline covariates.

- For p82AFST: TMLE estimate 0.65 (SE 0.13, ETA.Bias -0.01); IPTW estimate 0.66 (SE 0.15, ETA.Bias -0.01). The parametric bootstrap raised no red flag.
- For p82MLC (unbounded): TMLE estimate 2.85 (SE 0.14, ETA.Bias -0.37); IPTW estimate 1.29 (SE 0.14, ETA.Bias 0.09). ETA.Bias for the unbounded TMLE exceeded the SE, flagging potential positivity bias. Non-parametric bootstrap SEs (2.77 for TMLE, 1.17 for IPTW unbounded) "dramatically changed interpretation of results, suggesting that the current analysis was unable to provide essentially any information on the presence, magnitude, or direction of the p82CLM effect" (p. 48).

**Four practical responses to positivity violations** (Section 6):

1. **Change the projection function h(a, V)**: e.g., restrict to a range of treatment values h(a, V) = I(a in [c, d]), or use stabilized weights h(a, V) = g(a | V). Both weaken the positivity assumption at the cost of redefining the target parameter.
2. **Restrict the adjustment set**: Exclude covariates responsible for positivity violations, trading confounding bias for reduced positivity violations. A subset W' may exist under which both the randomisation assumption and positivity hold. Often, however, "those covariates that are most problematic from a positivity perspective are also strong confounders" (p. 49).
3. **Restrict the sample (trimming)**: Discard subjects for whom treatment assignment shows no or limited variability. Shifts the target parameter (e.g., from E(Y1 - Y0) to E(Y1 - Y0 | W < 4)) and can reduce sample size while potentially introducing new practical positivity violations.
4. **Change the intervention of interest (realistic treatment rules)**: Redefine the intervention using dynamic treatment regimes that assign treatment only when the propensity score exceeds a user-specified threshold alpha. This ensures the estimated causal parameter is supported by the data.

**Red flag criteria** for ETA.Bias (p. 43): (1) when ETA.Bias is of the same magnitude as or larger than the estimated SE; (2) when the interpretation of a bias-corrected confidence interval would differ meaningfully from initial conclusions.

## Limitations
The authors state several limitations of the parametric bootstrap diagnostic:

- The diagnostic provides an "optimistic" (i.e., underestimating) bias estimate by design -- it eliminates bias due to model misspecification other than truncation, and its performance "suffers when the target estimator is not asymptotically normally distributed" (p. 45, citing ref 31).
- When the target parameter is poorly identified due to positivity violations, the estimated data-generating distribution P-hat_0 may be a poor estimate of P0, so the bootstrap may not provide a good estimate of the true bias.
- The authors caution against using the parametric bootstrap for bias correction; it is intended as a diagnostic tool only.
- The paper focuses on a single time-point treatment setting. Extension to longitudinal settings introduces "considerable additional complexity" because (a) the product of time-point-specific treatment probabilities can easily produce very small conditional probabilities, and (b) implementation of the parametric bootstrap requires Monte Carlo simulation for both the G-computation estimator and bootstrap sample generation.
- ETA.Bias "will also capture some of the bias in [the estimator] due to finite sample bias of the estimators gn and Q-bar_n (a form of sparsity only partially related to positivity)" (p. 41), making the bias source attribution imprecise.

## Connections
- [positivity](../assumptions/positivity.md) (assumes) -- the central assumption under study
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) -- the paper's "randomisation assumption" (equation 6), discussed as a prerequisite for identifiability
- [ip-weighting](../methods/ip-weighting.md) (uses) -- IPTW estimation is a primary estimator discussed
- g-computation (uses) -- G-computation estimation reviewed as one of three estimator classes
- marginal-structural-models (uses) -- MSMs define the target parameter framework
- tmle (uses) -- targeted maximum likelihood estimation is one of the DR estimators studied
- identifiability -- the paper frames positivity as a condition for parameter identifiability
- positivity-violations -- the paper's primary subject
- dynamic-treatment-regimes -- realistic treatment rules (Section 6.4) use dynamic regimes to avoid positivity violations

## Common confusions
- **Identification vs Estimation** (Disambiguation Dictionary) -- the paper explicitly distinguishes identifiability of the causal parameter (whether the target is a function of the observed-data distribution under the model and assumptions) from estimation (recovering that parameter from a finite sample). The positivity assumption operates at the identification level: when it fails, the conditional distributions in the G-computation formula are undefined, so the parameter is non-identified regardless of sample size. The parametric bootstrap, in contrast, diagnoses finite-sample bias -- an estimation-level concern -- that arises from practical (near-)violations even when the structural assumption holds.
- **Estimand vs Estimator vs Estimate** (Disambiguation Dictionary) -- a recurring theme is that responses to positivity violations (changing h(a,V), trimming, restricting adjustment set, realistic rules) all change the estimand, not just the estimator. The paper explicitly frames this as a "trade-off between identifiability and proximity to the initial target of inference" (p. 53), requiring clarity about which estimand is actually being targeted after each adjustment.
- **Conditional effect measure vs Marginal effect measure** (Disambiguation Dictionary) -- the MSM working model parameter beta is a marginal effect measure (projected over the population distribution of V); the paper's discussion of alternative projection functions h(a, V) defines "which values of (A, V) should be given greater weight when estimating beta" (p. 48) and affects the identifiability-proximity trade-off, though the paper does not explicitly frame the choice of h(a, V) as a shift between marginal and conditional effect measures.

## Quotes
> "The assumption of positivity or experimental treatment assignment requires that observed treatment levels vary within confounder strata." (p. 31)

> "However, as the number of individuals within a covariate stratum who receive a given treatment level shifts from few (each of whom receive a large weight and thus increase the variance) to none, estimator variance can decrease while bias increases rapidly." (p. 38-39)

> "We caution against using the parametric bootstrap for any form of bias correction." (p. 42)

> "In summary, we offer the following advice for applied analyses: First, define the causal effect of interest based on careful consideration of structural positivity violations. Second, consider estimator behaviour in the context of positivity violations when selecting an estimator. Third, apply the parametric bootstrap provide a quantitative measure of estimator bias under data simulated to approximate the true data generating distribution. Finally, when positivity violations are a concern, choose an estimator that selects systematically among a family of parameters based on the trade-off between data support and proximity to the initial target of inference." (p. 53)

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

## Open Questions
- How does the ETA.Bias diagnostic compare with more recent positivity diagnostics (e.g., propensity score overlap measures, practical positivity diagnostic plots)?
- The paper notes that extension to longitudinal settings introduces "considerable additional complexity" -- has subsequent work (e.g., by the same group or the LTMLE literature) developed longitudinal versions of the parametric bootstrap diagnostic?
- How does the "family of parameters" approach (Section 6.5) relate to more recent work on data-adaptive target parameters and realistic interventions in the targeted learning literature?

<details>
<summary>Maintenance history</summary>

- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 4 fixes applied: P1 restored dropped "However," in quote (p. 38-39); P2 corrected page reference p. 52 -> p. 53 for identifiability-proximity trade-off quote; P3 corrected threshold parameter name delta -> alpha (Section 6.4); P4 replaced out-of-source "exchangeability" with paper's "randomisation assumption" (Section 6.2). 1 fix skipped (P5: page reference already present — drift). Status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-21 — [hardening-sweep] (full-80 batch5, audit-only — status stays ai-verified): 1 page-locator fix. §Common confusions inline quote "which values of (A, V) should be given greater weight when estimating beta" page-cite (p. 35) → (p. 48) — the verbatim phrase is in §6.1 on printed p.48 (PDF running-header confirmed; p.35/§2.2 carries only the differently-worded "placing greater emphasis on specific parts of the curve"). Quote words faithful; only the page-locator was wrong. Beyond-cosmetic (numeric) → page appended to `cross-verify-queue.md` (stale-reverify); GPT /cross-verify deferred to the end-of-run phase. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch5.md`.

</details>

