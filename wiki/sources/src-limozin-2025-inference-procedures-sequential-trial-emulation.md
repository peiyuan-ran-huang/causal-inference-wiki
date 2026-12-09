---
title: "Inference procedures in sequential trial emulation with survival outcomes: comparing confidence intervals based on the sandwich variance estimator, bootstrap and jackknife"
type: source
tags:
  - STE
  - TTE
  - MSM
  - IPW
  - IPCW
  - survival
  - confidence-intervals
  - bootstrap
  - jackknife
  - time-dependent-confounding
created: 2026-06-21
last_updated: 2026-12-08
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-21
audited_by: opus-confirming-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-23
sources:
  - limozin2025inferenceproceduressequential
citation_key: limozin2025inferenceproceduressequential
study_design: methods-paper
paradigm: Robins
estimand: per-protocol
doi: 10.1177/09622802251356594
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-23 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-08, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1177/09622802251356594](https://doi.org/10.1177/09622802251356594)

# Inference procedures in sequential trial emulation with survival outcomes: comparing confidence intervals based on the sandwich variance estimator, bootstrap and jackknife

## TL;DR
Limozin, Seaman & Su (Statistical Methods in Medical Research 2025) tackle a neglected problem in **sequential trial emulation (STE)** with survival outcomes: how to construct valid **confidence intervals for the marginal risk difference (MRD)**. They compare four CI methods — the simple sandwich variance estimator, nonparametric bootstrap, a newly-adapted **linearised estimating function (LEF) bootstrap**, and jackknife — across an 81-scenario simulation and a HERS HIV-cohort application (HAART → all-cause mortality). LEF bootstrap CIs give better coverage in the small/moderate-sample, low-event-rate, low-treatment-prevalence regimes that motivate STE, and are faster than nonparametric bootstrap; with large samples and medium/high event rates the sandwich CIs are best and fastest. This is the **inference companion** to Keogh et al. (2023), which established the STE↔MSM estimand connection.

## Background
In target trial emulation (TTE) with survival outcomes, the per-protocol effect of a sustained treatment strategy is commonly estimated by fitting a **marginal structural Cox model (MSCM)** (or its pooled-logistic approximation) by inverse probability weighting (IPW), after artificially censoring follow-up at treatment non-adherence; the weights are a product of an IPCW (loss-to-follow-up) and an artificial-censoring weight. Because the **counterfactual hazard ratio lacks a causal interpretation**, the **marginal risk difference (MRD)** is preferred. **Sequential trial emulation (STE)** (Hernán et al. 2008; Gran et al. 2010) emulates a sequence of trials from successive eligible time points and pools them, improving efficiency when any single trial has few treated patients.

While variance estimation / CI construction for IPW-based counterfactual **hazard ratios** has been studied (sandwich estimators — Lin & Wei; Shu et al.; Enders et al.; bootstrap — Austin; Mao et al.; Seaman & Keogh; jackknife — Gran et al.), there is **little research on CIs for the MRD in STE** specifically, and nonparametric bootstrap (the natural choice that accounts for weight-estimation uncertainty) is computationally expensive. This paper fills that gap and develops a computationally cheaper alternative (LEF bootstrap).

## Methods
A **methods paper** (Robins/Hernán time-varying-treatment tradition): a simulation study plus a worked application, focused on **inference** (CI construction), taking the STE point-estimation machinery of Keogh et al. (2023) as given.

**Setting / notation** (Section 3.1). $`n`$ patients followed from $`t_0`$; time-varying variables at regular visits $`t_0<t_1<\dots`$. From these, a sequence of $`n_v`$ trials is created; trial $`m`$ ($`m=0,\dots,n_v-1`$) begins at $`t_m`$, enrols eligible patients ($`E_m=1`$), and ends at $`t_{n_v}`$. Per patient: eligibility $`E_m`$, discrete-time event indicator $`Y_{m,k}`$, time-fixed covariates $`V`$, treatment $`A_{m,k}`$, time-varying covariates $`L_{m,k}`$, censoring $`C_{m,k}`$; temporal ordering $`(L_{m,k},A_{m,k},Y_{m,k},C_{m,k})`$. A patient can be eligible for (and contribute to) multiple trials.

**Estimand** (Section 3.2). The per-protocol effect, expressed as the marginal risk difference at trial visit $`k`$ in trial $`m`$:
```math
\mathrm{MRD}_m(k) = \Pr(Y^{\bar a=1}_{m,k}=1) - \Pr(Y^{\bar a=0}_{m,k}=1),
```
contrasting "always treated from $`t_m`$" vs "never treated," among the population eligible for trial $`m`$.

**Identification assumptions** (Section 3.2 — five, stated explicitly):
1. **No interference** — patient $`i`$'s treatment does not affect patient $`j`$'s potential outcomes.
2. **Consistency** — observed outcomes/covariates equal their potential versions under the treatment actually received.
3. **Positivity** of treatment assignment, treatment adherence, *and* censoring — non-zero conditional probabilities of either treatment, of adhering, and of remaining uncensored.
4. **Sequentially ignorable treatment assignment** — conditional on past treatment and covariate history, no unmeasured confounding between potential outcome and current treatment.
5. **Sequentially ignorable loss to follow-up** — censoring is independent of future event risk given treatment and covariate history.

**MSM with IPW** (Section 3.3). The MSM is a **pooled logistic model** (eq. 3) for the counterfactual discrete-time hazard, with a trial-specific intercept $`\beta_0(m)`$, a visit-specific baseline hazard $`\beta_1(k)`$, a treatment coefficient $`\beta_2`$, and coefficients for $`V`$ and baseline $`L_{m,0}`$. A **combined analysis across trials** (after Danaei et al. 2013: trial-specific intercepts but a common treatment coefficient) borrows strength; Keogh et al. (2023) is cited for recommending that **formal tests** be performed for the inclusion of any covariate interaction. Follow-up is **artificially censored** at treatment non-adherence; weighting uses the **stabilised inverse probability of treatment and censoring weight (SIPTCW)** = stabilised IPTW × stabilised IPCW, with the conditional probabilities estimated by logistic models on the original observational data (duplicates across trials discarded).

**Estimating the estimand** (Section 3.4). The MRD is recovered by **empirical standardisation** (eq. 4) over a 5-step procedure: (1) estimate SIPTCWs; (2) expand data into eligible trials + artificially censor; (3) fit the weighted MSM; (4) create two cloned datasets (all-treated / all-untreated) and predict each patient's counterfactual survival; (5) average and difference. Implemented in the R package **`TrialEmulation`**.

**Four CI methods** (Section 4):
- **Sandwich variance estimator** — the simple Lin–Wei robust sandwich for the pooled logistic model, accounting for weights and the correlation from patients in multiple trials, but **ignoring weight-estimation uncertainty** (hence conservative/over-estimating). CIs built via Mandel's (2013) parametric simulation: draw $`S=500`$ MSM-parameter vectors from $`\mathrm{MVN}(\hat\beta,\hat\Sigma)`$, recompute the MRD, take 2.5/97.5 percentiles. (Currently the only CI method implemented in `TrialEmulation`.)
- **Nonparametric bootstrap** — resample patients (the resampling unit), refit everything per bootstrap sample, CI via the non-Studentised **pivot method**. Accounts for weight-estimation uncertainty but computationally expensive and prone to non-convergence.
- **LEF (linearised estimating function) bootstrap** — Hu & Kalbfleisch's estimating-function bootstrap, **newly adapted to STE** in two forms (Approach 1 "LEF outcome"; Approach 2 "LEF both"). Taylor-linearises the estimating function around the original-data fit, so a model is fit **once** to the original data (vs refit on every bootstrap sample) — much faster, and avoiding the non-convergence from ill-conditioned, non-invertible matrices that nonparametric bootstrap of logistic models can hit (Binder et al. 2004). Approach 1 linearises **only the outcome MSM** — the SIPTCW weight models are still re-estimated on each bootstrap sample; Approach 2 linearises the **SIPTCW weight models too**, which is what avoids refitting them and is specifically useful when many covariates make those weight-model matrices ill-conditioned.
- **Jackknife** — leave-one-patient-out, in two forms (Approach 1 "Jackknife Wald"; Approach 2 "Jackknife MVN"); applied only at $`n=200`$ (computationally inefficient relative to bootstrap at larger $`n`$, and a linear approximation to the bootstrap).

## Identification
See the five assumptions under Methods. Identification of $`\mathrm{MRD}_m(k)`$ from observational data requires no interference, consistency, positivity (of assignment, adherence, and censoring), sequentially ignorable treatment assignment (no unmeasured confounding given $`V,\bar L_{m,k}`$, past treatment), and sequentially ignorable loss to follow-up. The MRD estimator is **consistent provided the MSM for the survival outcome is correctly specified** — and the paper notes that, because of the **non-collapsibility** of the logistic model used in the data-generating mechanism, the pooled-logistic MSM cannot be correctly specified at later visits ($`k\ge1`$), motivating a rich (visit-varying-coefficient) MSM to minimise this mis-specification.

## Results
**Estimand:** marginal risk difference (MRD) of the survival/cumulative-incidence outcome under "always treated" vs "never treated," per trial visit.

**Simulation** (Section 5). Data generated by the **Young & Tchetgen Tchetgen (2014)** algorithm (past treatment affects time-varying confounders that affect both current treatment and outcome hazard). Three **event-rate** settings via baseline hazard $`-4.7/-3.8/-3`$ → low (5–6.5%), medium (10–14%), high (20–25%). **81 scenarios** total (combinations of sample size, time-varying confounding strength, and treatment prevalence — low 25–30%, medium 50–60%, high 75–80%), **1000 datasets** each. Five trials emulated; estimand = MRD at $`k=0,\dots,4`$ for trial-0-eligible patients (longest follow-up). $`S=500`$ (sandwich), $`B=500`$ (bootstrap); jackknife only at $`n=200`$. True MRDs from a 1,000,000-patient simulated RCT (Kaplan–Meier); "pseudo-true" MRDs from a 200,000-patient misspecified MSM differed from the KM true values by **< 0.001** in absolute terms. R 4.1.3; `TrialEmulation` v0.0.3.9; ~12 hours on 67 HPC cores.

Key findings:
- **Bias of MRD estimates**: minimal at earlier visits ($`k<2`$, approaching zero as $`n`$ grows); increasing absolute bias at later visits ($`k>2`$) from data sparsity and treatment-arm imbalance (very few events after trial visit 2). Low or high treatment prevalence gave larger biases than medium prevalence; no clear pattern for confounding strength or event rate.
- **Coverage**: in small/medium sample sizes, low/medium event rates, and low/medium treatment prevalence, **LEF bootstrap CIs had relatively better coverage** than nonparametric bootstrap and sandwich CIs. The two LEF forms performed near-identically. With **large samples and medium/high event rates, sandwich CIs had the best coverage and were the fastest** to compute.
- **Computation**: LEF bootstrap is substantially faster than nonparametric bootstrap (fits the model once, not once per resample); sandwich fastest overall.
- Bias-eliminated coverage and "pseudo-true"-based coverage differed negligibly from the true-MRD coverage.

**HERS application** (Section 6). The HIV Epidemiology Research Study: **1310** women with or at high risk of HIV at four sites (Baltimore, Detroit, New York, Providence), enrolled **1993–1995**, followed to **2000**, with **12** approximately six-monthly visits. Outcome: effect of self-reported **HAART** (vs no HAART) on **all-cause mortality**. Baseline = visit 8 (1996, when HAART was more widely used); **584** women assessed at visit 8; **24 deaths** total; **179** assessed at the last follow-up visit 12. Only **76** patients initiated HAART under a single trial with baseline at visit 8; **STE across 5 trials** (baselines at visits 8–12) raised the treatment arm to **234** (e.g., +62 initiating at visit 9). Total eligible by trial (Table 1): trials 0–4 = **491, 398, 319, 254, 179**. The fitted MSM (Table 6) gave an assigned-treatment (HAART vs non-HAART) coefficient of **−0.0002 (robust SE 0.5528)** with intercept **−5.1510 (SE 1.1250)**. The estimated MRD of all-cause mortality (trial 0) was **not statistically significant — all four CIs included zero**.

## Figures


- **Figure 1** (p. 2024): "Empirical coverage of the CIs in the scenarios with low event rates. Bootstrap: CIs constructed by nonparametric bootstrap. LEF both: CIs constructed by applying Approach 2 of LEF bootstrap. LEF outcome: CIs constructed by applying Approach 1 of LEF bootstrap. Jackknife Wald: CIs constructed by applying Approach 1 of jackknife resampling; Jackknife MVN: CIs constructed by applying Approach 2 of jackknife resampling; Sandwich: CIs based on the sandwich variance estimator. ... CI: confidence interval; LEF: linearised estimating function."
- **Figure 2** (p. 2024): "Empirical biases of the marginal risk difference (MRD) estimates in various simulation scenarios."
- **Figure 5** (p. 2031): "Estimates and pointwise 95% CIs of the MRD of all-cause mortality under HAART treatment strategy and the non-HAART strategy for patients enrolled in the first emulated trial (trial 0) of the HERS data. ..." (all four CIs include zero).
- *(Additional main-text figures on SE-ratio and relative computation time are referenced in Section 5 but their captions are not transcribed here pending figure extraction.)*
- **Table 1** (p. 2014): tabulation of the HERS data prepared for a per-protocol STE analysis (by treatment/outcome/censoring per trial; total eligible 491/398/319/254/179).
- **Table 2** (Section 5): simulation data-generating mechanism (Young & Tchetgen Tchetgen).
- **Table 3** (Section 5): simulation scenario specifications.
- **Table 6** (p. 2030): fitted MSM for the sequentially emulated trials using HERS data (estimates + robust SEs).

## Limitations
Stated by the authors (Discussion):
- **Dependent censoring** was not included in the simulation data-generating mechanism (the authors expect the relative CI-method findings to hold under dependent censoring + IPCW, but with additional weight-estimation uncertainty).
- Focused on **pooled logistic** MSMs; additive-hazards models were not explored (useful at moderate/high event rates but can give negative hazard estimates at low event rates — inference for additive-hazards STE is flagged as future work).
- Weights estimated by **parametric** models; data-adaptive/nonparametric weight estimation makes subsequent inference challenging.
- Assumed **no unmeasured confounders** — unlikely to hold in practice; sensitivity-analysis methods for unmeasured confounding in STE are flagged as warranting further research.
- The pooled-logistic MSM is mis-specified at later visits ($`k\ge1`$) due to non-collapsibility (mitigated, not eliminated, by the visit-varying-coefficient model); data sparsity at later visits limits estimability.

## Connections
- [src-keogh-2023-sequential-trials-and-msm](src-keogh-2023-sequential-trials-and-msm.md) (depends-on) — the companion paper establishing the STE↔MSM estimand connection and the MRD point estimator whose **inference** this paper develops (its reference 20).
- [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) (uses) — MSM + IP weighting.
- [src-hernan-2020-what-if-ch17-causal-survival-analysis](src-hernan-2020-what-if-ch17-causal-survival-analysis.md) (uses) — survival-outcome counterfactual risks.
- [src-hernan-2020-what-if-ch19-time-varying-treatments](src-hernan-2020-what-if-ch19-time-varying-treatments.md) (assumes) — sequential ignorability / positivity for time-varying treatments.
- [src-hernan-2020-what-if-ch22-target-trial-emulation](src-hernan-2020-what-if-ch22-target-trial-emulation.md) — target-trial framing.
- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) — TTE framework (its reference 1).
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) — TTE framework.
- [src-stensrud-2025-why-proportional-hazards](src-stensrud-2025-why-proportional-hazards.md) — "hazards of hazard ratios" motivation for using the marginal risk difference over hazard ratios.

## Common confusions
- **ITT vs Per-protocol** (Disambiguation Dictionary): the paper targets the **per-protocol** effect (sustained adherence, requiring artificial censoring + weighting); it contrasts this with the intention-to-treat effect that needs no adherence handling.
- **Conditional exchangeability vs No unmeasured confounding** (Disambiguation Dictionary): the paper's "sequentially ignorable treatment assignment" assumption is the time-varying form of conditional exchangeability, i.e., no unmeasured confounding given the measured history.
- **Estimand vs Estimator vs Estimate** (Disambiguation Dictionary): the entire paper concerns **inference** — different *interval estimators* (sandwich/bootstrap/jackknife) for a single fixed *estimand* (the MRD); the CI compares how well each interval estimator's coverage tracks the truth.
- **Conditional vs Marginal effect measure** (Disambiguation Dictionary): the target is the **marginal** risk difference (population-standardised), recovered by empirical standardisation/cloning even though the fitted MSM conditions on baseline covariates.

## Quotes
> "LEF bootstrap CIs demonstrated better coverage than nonparametric bootstrap CIs and sandwich-variance-estimator-based CIs with small/moderate sample sizes, low event rates and low treatment prevalence, which were the motivating scenarios for STE. They were less affected by treatment group imbalance and faster to compute than nonparametric bootstrap CIs." (Abstract, p. 2011)

> "With large sample sizes and medium/high event rates, the sandwich-variance-estimator-based CIs had the best coverage and were the fastest to compute." (Abstract, p. 2011)

> "We note that the results are not statistically significant given that all four CIs include zero." (Section 6, p. 2030)

## Personal Notes

## Open Questions
- How do the CI methods behave under **dependent censoring** with estimated IPCWs (not simulated here)?
- Inference for STE using **additive-hazards** MSMs (better-behaved at moderate/high event rates) — left for future work.
- Valid inference when weights are estimated by **data-adaptive/machine-learning** methods.
- **Sensitivity analysis** for unmeasured confounding tailored to STE.

<details>
<summary>Maintenance history</summary>

- 2026-06-21 [ingest]: created via `/ingest` (final batch, sub-batch 1, paper 2/12). Docling figure extraction deferred — `## Figures` holds a hand-transcribed caption inventory (main-text figures only; extensive Supplemental figures/tables not inventoried); run `extract-figures.py` to backfill.
- 2026-06-22 [ai-verified]: original cross-model check-triage-fix converged (`/cross-verify`, verifier codex(gpt-5.5); reports `_meta/audit-reports/2026-06-21-xmodel-limozin-2025-inference-procedures-sequential-trial-emulation.md` + `2026-06-21-confirming-limozin-...md`) → promoted `audit-passed` → `ai-verified`.
- 2026-06-23 [hardening-sweep + stale-reverify]: H1 inward-hardening ADR-0009 3-finder sweep (red-line 2 main-agent independent re-verification vs raw PDF extract). 1 finder fix (§Methods eq-3 MSM params α→β per source eq (3) §3.3; α reserved for the simulation DGM) + 1 GPT cross-verify fix (§Methods LEF-bootstrap bullet: distinguished Approach 1 [Taylor-linearises only the outcome MSM] from Approach 2 [also linearises the SIPTCW weight models, avoiding their refit], with Binder et al. 2004 non-convergence attribution). Re-converged round 2 (0 main-agent-confirmed; residual codex flags — sandwich framing, Figure 5/Table 6 chunk-boundary locators, Table 6 column-displacement — all verified page-faithful). Reports `_meta/audit-reports/2026-06-23-hardening-sweep-limozin-2025-inference-procedures-sequential-trial-emulation.md` + `2026-06-23-xmodel-limozin-2025-inference-procedures-sequential-trial-emulation.md`. `cross_model_verified_on` → 2026-06-23. Stays `ai-verified`.

</details>
