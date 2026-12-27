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
last_updated: 2026-12-24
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
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-24, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1177/0962280210386207](https://doi.org/10.1177/0962280210386207)

# Diagnosing and Responding to Violations in the Positivity Assumption

## TL;DR
Petersen et al. (2010) discuss the positivity assumption in causal inference, presenting the parametric bootstrap as a diagnostic tool that gives an optimistic estimate of the bias caused by positivity violations and near-violations (the estimate is informally called "ETA.Bias"), and surveying four practical approaches for responding to such violations -- all of which trade proximity to the initial target parameter for improved identifiability.

## Background
The identifiability of causal effects requires not only sufficient control of confounding but also sufficient variability in treatment assignment within confounder strata -- the positivity (or experimental treatment assignment, ETA) assumption. While confounding bias is well-recognized, positivity violations and near-violations can increase both the variance and bias of causal effect estimates and, if undiagnosed, can threaten the validity of causal inferences.

Positivity violations arise for two reasons: (1) structural (theoretical) violations, where it is theoretically impossible for certain covariate subgroups to receive a given treatment (e.g., absolute contraindications), which do not improve with increasing sample size; and (2) practical (finite-sample) violations arising by chance, which are a particular problem in small samples but also occur frequently in moderate to large samples when treatment is continuous or multi-level, or when the covariate adjustment set is large and/or contains continuous or multi-level variables. The paper builds on prior work by Wang et al. (ref 5), who proposed a parametric bootstrap-based diagnostic, and on the G-computation, marginal structural model and IPTW estimation literature of Robins and colleagues (refs 2-4, 9-10, 21).

## Methods
The paper is structured as a methods review and methodological contribution, organized around six components:

1. **Causal model and target parameter** (Section 2): A non-parametric structural equation model (NPSEM) framework is used to define the causal model and target parameter. The target causal parameter is defined using a marginal structural working model (MSM) as the projection of the true causal curve E_FX(Ya | V) onto a parametric model m(a, V | beta) according to a projection function h(a, V) (equation 4). The authors emphasize the "working model" approach, which defines the target parameter within the original non-parametric statistical model without requiring the parametric model to be correctly specified.

2. **Estimator behaviour under positivity violations** (Section 3): Three classes of estimators are reviewed -- G-computation, IPTW, and doubly robust (A-IPTW and TMLE) -- and their differential sensitivity to positivity violations is characterized. The IPTW estimator is shown to be particularly sensitive: as fewer individuals in a covariate stratum receive treatment, weights become extreme, and when no individuals receive treatment, bias can increase while variance decreases (so that threats to valid inference are not reflected in either the weights or in estimator variance).

3. **Parametric bootstrap diagnostic** (Section 4): The ETA.Bias algorithm is presented, which uses the parametric bootstrap to give an optimistic estimate of finite-sample bias that specifically targets the component due to violations and near violations of the positivity assumption; the goal is a diagnostic tool, not an accurate estimate of bias (p. 41). The algorithm estimates the data-generating distribution, generates bootstrap samples, and compares the mean of the bootstrapped estimator with the known true parameter value under the estimated distribution.

4. **Simulation study and data application** (Section 5): The diagnostic is evaluated using simulated data (from a data-generating distribution published by Freedman and Berk, ref 29) and applied to an HIV resistance mutations dataset.

5. **Responses to positivity violations** (Section 6): Four approaches are reviewed, each trading proximity to the initial target for improved identifiability.

6. **Systematic parameter selection** (Section 6.5): The paper advocates defining a family of parameters indexed by a tuning parameter and using the parametric bootstrap to select the member that maximizes proximity to the initial target while maintaining acceptable bias.

## Identification
The paper discusses two identifying assumptions for causal effects under the NPSEM framework:

- **Randomisation assumption**: A is independent of Ya given W, for all a (equation 6). Under the Markov NPSEM (equation 1), this holds automatically; alternatively, it can be assessed via the backdoor criterion on the causal graph (citing Pearl 2000, ref 6).

- **Strong positivity assumption (ETA)**: inf_{a in A} g0(a | W) > 0, a.e. (equation 7) -- each possible treatment level occurs with positive probability within each stratum of W. The strong form is needed for non-parametric identification of P_FX(Ya = y, W = w) for all (a, y, w).

- **Weaker positivity assumption**: The paper shows that the positivity assumption needed for identifiability is both model-specific and parameter-specific. For the MSM working model parameter beta(FX, m, h), the required positivity assumption (equation 8) is: sup_{a in A} h(a, V) / g0(a | W) < infinity, a.e. -- which can be substantially weaker than (7) depending on the projection function h(a, V). For example, choosing h(a, V) = g0(a | V) (stabilized weights) weakens the assumption by allowing extrapolation to sparse areas via the model m.

The paper emphasizes that parametric model assumptions can further weaken positivity requirements but warns that such assumptions "are particularly dangerous; however, because they extrapolate to regions of the joint distribution of (A, W) that are not supported by the data" (p. 36).

## Results
**Simulation study** (Section 5.1): Data were simulated from a distribution with W = (W1, W2) bivariate normal, Q-bar_0(A, W) = 1 + A + W1 + 2W2, and g0(1 | W) = Phi(0.5 + 0.25W1 + 0.75W2), yielding g0 in [0.001, 1] (practical positivity violation). The true target parameter was E(Y1 - Y0) = 1. Key findings from 250 samples of size 1000:

- The G-computation estimator remained minimally biased when Q-bar_n was consistent (bias = 0.007, MSE = 0.009 under Qcgc) but was biased when Q-bar_n was misspecified (bias = 1.145, MSE = 1.336 under Qmgc).
- The IPTW estimator showed substantial bias even with consistent models (bias = 0.544, MSE = 0.989 under Qcgc with unbounded weights), and bias increased with weight truncation (bias = 1.935, MSE = 3.787 at gn bounds [0.1, 0.9]).
- The DR estimators (A-IPTW, TMLE) achieved lowest MSE when Q-bar_n was consistent and gn was inconsistent but satisfied positivity. TMLE performed well even when Q-bar_n was inconsistent but gn was correctly specified and bounded at [0.025, 0.975]. Double robustness itself needs positivity: when positivity fails, "the consistency of the DR estimators relies entirely on consistent estimation of Q0" (the outcome regression together with the distribution of W), so they have the same vulnerabilities as the G-computation estimator (p. 39).
- Bias / MSE of the DR estimators for gn unbounded and bounded at [0.025, 0.975], [0.05, 0.95] and [0.1, 0.9] (Table 2, p. 44). Both models correct (Qcgc): A-IPTW 0.080 / 0.972, 0.012 / 0.017, 0.011 / 0.014, 0.009 / 0.011; TMLE 0.251 / 0.540, 0.016 / 0.028, 0.013 / 0.020, 0.010 / 0.014. Q-bar_n misspecified (Qmgc): A-IPTW −0.096 / 16.987, 0.430 / 0.219, 0.556 / 0.334, 0.706 / 0.519; TMLE −0.675 / 0.824, −0.004 / 0.049, 0.163 / 0.054, 0.384 / 0.166.
- For correctly specified Q-bar_n and gn (unbounded), the mean ETA.Bias across 10 of the 250 samples was 78% and 69% of the true finite-sample bias for the IPTW and TMLE estimators, respectively. With bounded gn, the mean ETA.Bias for IPTW was 96-98% of the true bias.

**HIV resistance mutations application** (Section 5.2): Analysis of 401 treatment change episodes (TCEs) from an observational cohort of HIV-infected patients, estimating the effect of two protease mutations (p82AFST, present in 25% of TCEs; p82MLC, present in 1% of TCEs) on viral response to lopinavir, with a set of 35 baseline characteristics as W (Q-bar_0 and g0 estimated with stepwise forward selection of main terms by AIC).

- For p82AFST (unbounded): TMLE estimate 0.65 (SE 0.13, ETA.Bias -0.01); IPTW estimate 0.66 (SE 0.15, ETA.Bias -0.01). The parametric bootstrap raised no red flag.
- For p82MLC (unbounded): TMLE estimate 2.85 (SE 0.14, ETA.Bias -0.37); IPTW estimate 1.29 (SE 0.14, ETA.Bias 0.09). ETA.Bias for the unbounded TMLE exceeded the SE in absolute value, flagging potential positivity bias. Non-parametric bootstrap SEs (unbounded: 2.77 for TMLE, 1.17 for IPTW; bounded: 0.84 and 1.12) "dramatically changed interpretation of results, suggesting that the current analysis was unable to provide essentially any information on the presence, magnitude, or direction of the p82CLM effect" (p. 48; the paper writes both p82MLC and p82CLM for this mutation).

**Four practical responses to positivity violations** (Section 6):

1. **Change the projection function h(a, V)**: e.g., restrict to a range of treatment values h(a, V) = I(a in [c, d]), or use stabilized weights h(a, V) = g(a | V). Both weaken the positivity assumption at the cost of redefining the target parameter.
2. **Restrict the adjustment set**: Exclude covariates responsible for positivity violations, trading confounding bias for reduced positivity violations. A subset W' may exist under which both the randomisation assumption and positivity hold. Often, however, "those covariates that are most problematic from a positivity perspective are also strong confounders" (p. 49).
3. **Restrict the sample (trimming)**: Discard subjects for whom treatment assignment shows no or limited variability. Shifts the target parameter (e.g., from E(Y1 - Y0) to E(Y1 - Y0 | W < 4)) and shrinks sample size, which can introduce new practical positivity violations.
4. **Change the intervention of interest (realistic treatment rules)**: Redefine the intervention using dynamic treatment regimes that assign a given treatment only to individuals whose probability of receiving it exceeds a user-specified threshold alpha, and otherwise a viable (well-supported) alternative (p. 51). This ensures the estimated causal parameter is supported by the data.

**Red flag criteria** for ETA.Bias, suggested with the caveat that the problematic threshold varies with the scientific question and the point and variance estimates (p. 43): (1) when ETA.Bias is of the same magnitude as or larger than the estimated SE; (2) when the interpretation of a bias-corrected confidence interval would differ meaningfully from initial conclusions.

<!-- no figures extracted; this source is text-only or figure-extract was skipped -->
## Limitations
The authors state several limitations of the parametric bootstrap diagnostic:

- The diagnostic provides an "optimistic" (i.e., underestimating) bias estimate by design -- it eliminates bias due to model misspecification other than truncation, and its performance "suffers when the target estimator is not asymptotically normally distributed" (p. 45, citing ref 31).
- When the target parameter is poorly identified due to positivity violations, its value under the estimated data-generating distribution P-hat_0 may be a poor estimate of its value under P0, so the bootstrap may not provide a good estimate of the true bias.
- The authors caution against using the parametric bootstrap for bias correction; it is proposed as a diagnostic tool.
- The paper focuses on a single time-point treatment setting. Extension to longitudinal settings introduces "considerable additional complexity" because (a) the product of time-point-specific treatment probabilities can easily produce very small conditional probabilities, and (b) implementation of the parametric bootstrap requires Monte Carlo simulation for both the G-computation estimator and bootstrap sample generation.
- ETA.Bias "will also capture some of the bias in [the estimator] due to finite sample bias of the estimators gn and Q-bar_n (a form of sparsity only partially related to positivity)" (p. 41), making the bias source attribution imprecise.

## Connections
- [positivity](../assumptions/positivity.md) (assumes) -- the central assumption under study
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) -- the paper's "randomisation assumption" (equation 6), discussed as sufficient for the identifiability result (equation 5)
- [ip-weighting](../methods/ip-weighting.md) (uses) -- IPTW estimation is a primary estimator discussed
- [g-formula](../methods/g-formula.md) (uses) -- G-computation estimation reviewed as one of three estimator classes
- [marginal-structural-models](../methods/marginal-structural-models.md) (uses) -- MSMs define the target parameter framework
- [tmle](../methods/tmle.md) (uses) -- targeted maximum likelihood estimation is one of the DR estimators studied
- identifiability -- the paper frames positivity as a condition for parameter identifiability
- positivity-violations -- the paper's primary subject
- dynamic-treatment-regimes -- realistic treatment rules (Section 6.4) use dynamic regimes to avoid positivity violations

## Common confusions
- **Identification vs Estimation** (Disambiguation Dictionary) -- the paper distinguishes identifiability of the causal parameter (whether the target is a function of the observed-data distribution under the model and assumptions) from estimation (recovering that parameter from a finite sample). The positivity assumption operates at the identification level: if one or more treatment levels of interest do not occur within some covariate strata, some conditional probabilities in the G-computation formula are not well defined and the identifiability result breaks down (pp. 35-36), so a parameter that needs them, such as the average treatment effect in the paper's example, is not identified without additional parametric assumptions, regardless of sample size. The parametric bootstrap, in contrast, diagnoses finite-sample bias -- an estimation-level concern -- that can arise from practical (near-)violations even when the structural assumption holds.
- **Estimand vs Estimator vs Estimate** (Disambiguation Dictionary) -- a recurring theme is that responses to positivity violations can change the estimand, not just the estimator: changing h(a,V), trimming and realistic rules "all change the causal effect being estimated", whereas restricting the adjustment set "often results in estimation of a non-causal parameter" (p. 53). The paper explicitly frames this as a "trade-off between identifiability and proximity to the initial target of inference" (p. 53), requiring clarity about which estimand is actually being targeted after each adjustment.
- **Conditional effect measure vs Marginal effect measure** (Disambiguation Dictionary) -- the marginal structural model is a model for the expected counterfactual outcome given effect modifiers V, so its example with a binary treatment implies an average treatment effect within stratum V = v (p. 34); the paper's discussion of alternative projection functions h(a, V) defines "which values of (A, V) should be given greater weight when estimating beta" (p. 48) and affects the identifiability-proximity trade-off, though the paper does not explicitly frame the choice of h(a, V) as a shift between marginal and conditional effect measures.

## Quotes
> "The assumption of positivity or experimental treatment assignment requires that observed treatment levels vary within confounder strata." (p. 31)

> "However, as the number of individuals within a covariate stratum who receive a given treatment level shifts from few (each of whom receive a large weight and thus increase the variance) to none, estimator variance can decrease while bias increases rapidly." (p. 38)

> "We caution against using the parametric bootstrap for any form of bias correction." (p. 42)

> "In summary, we offer the following advice for applied analyses: First, define the causal effect of interest based on careful consideration of structural positivity violations. Second, consider estimator behaviour in the context of positivity violations when selecting an estimator. Third, apply the parametric bootstrap provide a quantitative measure of estimator bias under data simulated to approximate the true data generating distribution. Finally, when positivity violations are a concern, choose an estimator that selects systematically among a family of parameters based on the trade-off between data support and proximity to the initial target of inference." (p. 53)

## Open Questions
- How does the ETA.Bias diagnostic compare with more recent positivity diagnostics (e.g., propensity score overlap measures, practical positivity diagnostic plots)?
- The paper notes that extension to longitudinal settings introduces "considerable additional complexity" -- has subsequent work (e.g., by the same group or the LTMLE literature) developed longitudinal versions of the parametric bootstrap diagnostic?
- How does the "family of parameters" approach (Section 6.5) relate to more recent work on data-adaptive target parameters and realistic interventions in the targeted learning literature?

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

<details>
<summary>Maintenance history</summary>

- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 4 fixes applied: P1 restored dropped "However," in quote (p. 38-39); P2 corrected page reference p. 52 -> p. 53 for identifiability-proximity trade-off quote; P3 corrected threshold parameter name delta -> alpha (Section 6.4); P4 replaced out-of-source "exchangeability" with paper's "randomisation assumption" (Section 6.2). 1 fix skipped (P5: page reference already present — drift). Status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-21 — [hardening-sweep] (full-80 batch5, audit-only — status stays ai-verified): 1 page-locator fix. §Common confusions inline quote "which values of (A, V) should be given greater weight when estimating beta" page-cite (p. 35) → (p. 48) — the verbatim phrase is in §6.1 on printed p.48 (PDF running-header confirmed; p.35/§2.2 carries only the differently-worded "placing greater emphasis on specific parts of the curve"). Quote words faithful; only the page-locator was wrong. Beyond-cosmetic (numeric) → page appended to `cross-verify-queue.md` (stale-reverify); GPT /cross-verify deferred to the end-of-run phase. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch5.md`.
<!--
Tier 1 light review (2026-06-07):
Q1 source-grounding: yes — all claims trace to the paper's content (sections, equations, tables, data application)
Q2 out-of-source (no LLM filler): yes (post-audit fix) — out-of-source "Consistency assumption" bullet and "(conditional exchangeability)" parenthetical removed per CI-wiki-audit M1/m2; remaining content comes from this paper
Q3 term-drift vs Disambiguation Dictionary: yes (post-audit fix) — terminology now consistent; out-of-source "conditional exchangeability" alias removed (paper uses "randomisation assumption"); remaining terms (positivity, identifiability, MSM, IPTW, DR estimator) used as in the paper
Q4 common-confusions cited: yes — three Disambiguation Dictionary rows cited (Identification vs Estimation, Estimand vs Estimator vs Estimate, Conditional vs Marginal effect measure)
Q5 quantitative fidelity (verbatim numbers): yes — simulation parameters (g0 range [0.001, 1], true ATE = 1, n = 1000, 250 samples), Table 2/3/4/5 values, HIV data (401 TCEs, 25% p82AFST, 1% p82MLC, 35 covariates), ETA.Bias percentages (78%, 69%, 96-98%) all copied verbatim
Q6 negation/qualification fidelity: yes — preserved "caution against using the parametric bootstrap for any form of bias correction", "particularly dangerous" re parametric extrapolation, "optimistic bias estimate", "unable to provide essentially any information"
Q7 causal-vs-associational language preserved: yes — paper uses causal language throughout (causal effects, counterfactual outcomes, causal parameter); no upgrading or downgrading applied
Q8 cross-page conflict with a canonical page: no — no canonical pages on positivity exist yet in the vault
-->

</details>
