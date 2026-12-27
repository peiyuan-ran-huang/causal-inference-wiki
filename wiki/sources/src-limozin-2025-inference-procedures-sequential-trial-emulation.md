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
last_updated: 2026-12-27
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-21
audited_by: opus-confirming-audit-v1
cross_model_verified_by: codex(gpt-6)
cross_model_verified_on: 2026-12-10
sources:
  - limozin2025inferenceproceduressequential
citation_key: limozin2025inferenceproceduressequential
study_design: methods-paper
paradigm: Robins
estimand: per-protocol
doi: 10.1177/09622802251356594
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-10 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1177/09622802251356594](https://doi.org/10.1177/09622802251356594)

# Inference procedures in sequential trial emulation with survival outcomes: comparing confidence intervals based on the sandwich variance estimator, bootstrap and jackknife

## TL;DR
Limozin, Seaman & Su (Statistical Methods in Medical Research 2025) tackle a neglected problem in **sequential trial emulation (STE)** with survival outcomes: how to construct valid **confidence intervals for the marginal risk difference (MRD)**. They compare four CI method families — the simple sandwich variance estimator, nonparametric bootstrap, a newly-adapted **linearised estimating function (LEF) bootstrap**, and jackknife — in an 81-scenario simulation; the HERS HIV-cohort application (HAART → all-cause mortality) uses sandwich, nonparametric bootstrap and both LEF forms. LEF bootstrap CIs give better coverage than nonparametric bootstrap and sandwich CIs in the small/moderate-sample, low-event-rate, low-treatment-prevalence regimes that motivate STE, and are faster than nonparametric bootstrap; with large samples and medium/high event rates the sandwich CIs are best and fastest. On this page's reading it is an **inference companion** to Keogh et al. (2023), which established the STE↔MSM estimand connection.

## Background
In target trial emulation (TTE) with survival outcomes, the per-protocol effect of a sustained treatment strategy can be estimated by fitting a **marginal structural Cox model (MSCM)** (or, provided that the probability of failure between the discrete times is small, its pooled-logistic approximation) by inverse probability weighting (IPW), after artificially censoring follow-up at treatment non-adherence; the weights are a product of an IPCW (loss-to-follow-up) and an artificial-censoring weight. Because the **counterfactual hazard ratio has been criticised as lacking a causal interpretation**, other estimands have been proposed, for example the **marginal risk difference (MRD)**. **Sequential trial emulation (STE)** (Hernán et al. 2008; Gran et al. 2010) emulates a sequence of trials from successive eligible time points and pools them, which can improve efficiency when any single trial has few treated patients.

While variance estimation / CI construction for IPW-based counterfactual **hazard ratios** has been studied (sandwich estimators — Lin & Wei; Shu et al.; Enders et al.; bootstrap — Austin; Mao et al.; Seaman & Keogh; jackknife — Gran et al.), there is **little research on CIs for the MRD in STE** specifically, and nonparametric bootstrap (which accounts for weight-estimation uncertainty) is computationally expensive. This paper fills that gap and develops a computationally cheaper alternative (LEF bootstrap).

## Methods
A **methods paper** (Robins/Hernán time-varying-treatment tradition): a simulation study plus a worked application, focused on **inference** (CI construction), taking STE point estimation (a pooled logistic MSM with inverse probability weights estimated as in Danaei et al. 2013) as given.

**Setting / notation** (Section 3.1). $`n`$ patients followed from $`t_0`$; time-varying variables at regular visits $`t_0<t_1<\dots`$. From these, a sequence of $`n_v`$ trials is created; trial $`m`$ ($`m=0,\dots,n_v-1`$) begins at $`t_m`$, enrols eligible patients ($`E_m=1`$), and ends at $`t_{n_v}`$. Per patient: eligibility $`E_m`$, discrete-time event indicator $`Y_{m,k}`$, time-fixed covariates $`V`$, treatment $`A_{m,k}`$, time-varying covariates $`L_{m,k}`$, censoring $`C_{m,k}`$; temporal ordering $`(L_{m,k},A_{m,k},Y_{m,k},C_{m,k})`$. A patient can be eligible for (and contribute to) multiple trials.

**Estimand** (Section 3.2). The per-protocol effect, expressed as the marginal risk difference at trial visit $`k`$ in trial $`m`$:
```math
\mathrm{MRD}_m(k) = \Pr(Y^{\bar a=1}_{m,k}=1) - \Pr(Y^{\bar a=0}_{m,k}=1),
```
contrasting "always treated from time $`t_m`$ up to time $`t_{m+k}`$" vs "not treated at all" over the same time, among the population eligible for trial $`m`$.

**Identification assumptions** (Section 3.2 — five, stated explicitly):
1. **No interference** — patient $`i`$'s treatment does not affect patient $`j`$'s potential outcomes.
2. **Consistency** — observed outcomes/covariates equal their potential versions under the treatment actually received.
3. **Positivity** of treatment assignment, treatment adherence, *and* censoring — non-zero probabilities of being assigned to either treatment at trial baseline, of adhering to it, and of remaining in the study, conditional on the observed histories of treatment and covariates.
4. **Sequentially ignorable treatment assignment** — conditional on past treatment and covariate history, no unmeasured confounding between potential outcome and current treatment.
5. **Sequentially ignorable loss to follow-up** — censoring is independent of future event risk given treatment and covariate history.

**MSM with IPW** (Section 3.3). The MSM is a **pooled logistic model** (eq. 3) for the counterfactual discrete-time hazard, with a trial-specific intercept $`\beta_0(m)`$, a visit-specific term $`\beta_1(k)`$ (the paper calls it "the baseline hazard at trial visit $`k`$"; in the logit model of eq. 3 it stands on the log-odds scale), a treatment coefficient $`\beta_2`$, and coefficients for $`V`$ and baseline $`L_{m,0}`$. A **combined analysis across trials** (after Danaei et al. 2013: trial-specific intercepts but a common treatment coefficient) borrows strength; Keogh et al. (2023) is cited for recommending that **formal tests** be performed for the inclusion of any covariate interaction. Follow-up is **artificially censored** at treatment non-adherence; weighting uses the **stabilised inverse probability of treatment and censoring weight (SIPTCW)** = stabilised IPTW × stabilised IPCW, with the conditional probabilities estimated by logistic models on the original observational data (duplicates across trials discarded).

**Estimating the estimand** (Section 3.4). The MRD is recovered by **empirical standardisation** (eq. 4) over a 5-step procedure: (1) estimate SIPTCWs; (2) expand data into eligible trials + artificially censor; (3) fit the weighted MSM; (4) create two datasets of the same patients (all-treated / all-untreated) and predict each patient's counterfactual survival; (5) average and difference. Implemented in the R package **`TrialEmulation`**.

**Four CI methods** (Section 4):
- **Sandwich variance estimator** — the simple sandwich for the pooled logistic model, accounting for weights and the correlation from patients in multiple trials, but **ignoring weight-estimation uncertainty** (which, as p. 2012 says of point treatments, can lead to an overestimate of the true variance; the abstract calls the estimator conservative). CIs built via Mandel's (2013) parametric simulation: draw $`S`$ (say 500) MSM-parameter vectors from $`\mathrm{MVN}(\hat\beta,\hat\Sigma)`$, recompute the MRD, take 2.5/97.5 percentiles. (Currently the only CI method implemented in `TrialEmulation`.)
- **Nonparametric bootstrap** — resample patients (the resampling unit), refit everything per bootstrap sample, CI via the non-Studentised **pivot method**. Accounts for weight-estimation uncertainty but computationally expensive, and the fit may not converge in some bootstrap samples.
- **LEF (linearised estimating function) bootstrap** — Hu & Kalbfleisch developed the estimating function bootstrap; the LEF bootstrap was proposed by Rao & Tausi and by Binder et al. (2004), in survey data with design weights, to avoid ill-conditioned matrices when fitting logistic models to bootstrap samples. Here it is **newly adapted to STE** in two forms (Approach 1 "LEF outcome"; Approach 2 "LEF both"). Taylor-linearises the estimating function around the original-data fit, so a model is fit **once** to the original data (vs refit on every bootstrap sample), which can reduce computation time considerably and reduces (does not eliminate) non-convergence problems. Approach 1 linearises **only the outcome MSM** — the SIPTCW weight models are still re-estimated on each bootstrap sample; Approach 2 linearises the **SIPTCW weight models too**, which is what avoids refitting them, and could be useful when there are many covariates relative to the sample size, where ill-conditioned matrices may arise in some bootstrap samples.
- **Jackknife** — leave-one-patient-out, in two forms (Approach 1 "Jackknife Wald"; Approach 2 "Jackknife MVN"); applied only at $`n=200`$ (computationally inefficient relative to bootstrap at larger $`n`$, and a linear approximation to the bootstrap).

## Identification
See the five assumptions under Methods. Identification of $`\mathrm{MRD}_m(k)`$ from observational data requires no interference, consistency, positivity (of assignment, adherence, and censoring), sequentially ignorable treatment assignment (no unmeasured confounding given $`V,\bar L_{m,k}`$, past treatment), and sequentially ignorable loss to follow-up. The MRD estimator is **consistent provided the MSM for the survival outcome is correctly specified** (p. 2012), and "the consistency of the weighted estimators of the MSM parameters relies on correct specification of treatment and censoring models" (pp. 2030-2031). The paper notes that, because of the **non-collapsibility** of the logistic model used in the data-generating mechanism, the pooled-logistic MSM could not be correctly specified at later visits ($`k\ge1`$), motivating a rich (visit-varying-coefficient) MSM to minimise this mis-specification.

## Results
**Estimand:** marginal risk difference (MRD), that is, the marginal cumulative incidence under "always treated" minus that under "never treated", per trial visit.

**Simulation** (Section 5). Data generated by the **Young & Tchetgen Tchetgen (2014)** algorithm (past treatment affects time-varying confounders that affect both current treatment and outcome hazard). Three **event-rate** settings via the intercept of the discrete-time hazard model ($`-4.7/-3.8/-3`$, which the paper calls the baseline hazards) → low (5–6.5%), medium (10–14%), high (20–25%). **81 scenarios** total (combinations of event rate, sample size, time-varying confounding strength, and treatment prevalence — low 25–30%, medium 50–60%, high 75–80%), **1000 datasets** each. Five trials emulated; estimand = MRD at $`k=0,\dots,4`$ for trial-0-eligible patients (longest follow-up). $`S=500`$ (sandwich), $`B=500`$ (bootstrap); jackknife only at $`n=200`$. True MRDs from two extremely large simulated datasets of 1,000,000 patients each, one with every patient always treated and one with every patient never treated (Kaplan–Meier); "pseudo-true" MRDs from the misspecified MSM, averaged over multiple (200) simulated datasets of 200,000 patients each, differed from the KM true values by **< 0.001** in absolute terms (main text; the supplement reports at most 0.001 in almost all scenarios, with more datasets used in a few). R 4.1.3; `TrialEmulation` v0.0.3.9; 12 hours on 67 HPC cores.

Key findings:
- **Bias of MRD estimates**: minimal at earlier visits ($`k<2`$, approaching zero as $`n`$ grows); increasing absolute bias at later visits ($`k>2`$), which the authors suggest could be explained by data sparsity and treatment-arm imbalance (very few events after trial visit 2 in most scenarios). Low or high treatment prevalence gave larger biases than medium prevalence; no clear pattern for confounding strength or event rate.
- **Coverage**: in small/medium sample sizes, low/medium event rates, and low/medium treatment prevalence, **LEF bootstrap CIs had relatively better coverage** than nonparametric bootstrap and sandwich CIs. The two LEF forms performed near-identically. The rankings in this bullet are relative: coverage deteriorated at later visits in all scenarios (p. 2024), and "all methods performed poorly when treatment prevalence was high" (§5.2.4, p. 2029). In the low-event-rate scenarios on which the text concentrates, the authors report that with low treatment prevalence coverage "did not achieve the nominal 95% level at later visits" ($`k>2`$) "even with larger sample sizes" (p. 2024); with high treatment prevalence, nominal coverage "was rarely achieved, except at the baseline visit" ($`k=0`$), and coverage "decayed considerably at later visits" for the sandwich, nonparametric bootstrap and LEF bootstrap CIs (pp. 2024-2025). With **large samples and medium/high event rates, sandwich CIs had the best coverage and were the fastest** to compute. The jackknife CIs, run only at $`n=200`$, also reached close-to-nominal coverage in some settings: Jackknife Wald with low treatment prevalence, and Jackknife MVN with medium/high event rates and low/medium treatment prevalence (§ 5.2.4; Table 5, p. 2029).
- **Computation**: LEF bootstrap is substantially faster than nonparametric bootstrap (fits the MSM once, not once per resample); sandwich fastest overall.
- Bias-eliminated coverage and "pseudo-true"-based coverage differed negligibly from the true-MRD coverage.

**HERS application** (Sections 2 and 6). The HIV Epidemiology Research Study: **1310** women with or at high risk of HIV at four sites (Baltimore, Detroit, New York, Providence), enrolled **1993–1995**, followed to **2000**, with **12** approximately six-monthly visits. Target: effect of self-reported **HAART** (vs no HAART) on **all-cause mortality** among HIV-infected patients in the cohort. Baseline = visit 8 (1996, when HAART was more widely used); **584** women assessed at visit 8; **24 deaths** total; **179** assessed at the last follow-up visit 12. Only **76** patients initiated HAART under a single trial with baseline at visit 8; **STE across 5 trials** (baselines at visits 8–12) raised the treatment arm to **234** (e.g., +62 initiating at visit 9), as the text says (p. 2014); the treated cells of Table 1 on the same page add up to 60 for trial 1 and to 232 over the five trials (this page's sums). Total eligible by trial (Table 1): trials 0–4 = **491, 398, 319, 254, 179**. The fitted MSM (Table 6) gave an assigned-treatment (HAART vs non-HAART) coefficient of **−0.0002 (robust SE 0.5528)** with intercept **−5.1510 (SE 1.1250)**; the model also has an interaction between treatment and the CD4 count at the visit before trial baseline. The estimated MRD of all-cause mortality (trial 0) was **not statistically significant — all four CIs included zero**.

## Figures
<!-- The article also has extensive Supplemental Materials (Figures 1–21, Tables 1–15) not inventoried here. -->

### Figure 1 (p. 2024)
![Figure 1](../source-figures/limozin-2025-inference-procedures-sequential-trial-emulation/curated/fig-01-page-14.png)

"Empirical coverage of the CIs in the scenarios with low event rates. Bootstrap: CIs constructed by nonparametric bootstrap. LEF both: CIs constructed by applying Approach 2 of LEF bootstrap. LEF outcome: CIs constructed by applying Approach 1 of LEF bootstrap. Jackknife Wald: CIs constructed by applying Approach 1 of jackknife resampling; Jackknife MVN: CIs constructed by applying Approach 2 of jackknife resampling; Sandwich: CIs based on the sandwich variance estimator. ... CI: confidence interval; LEF: linearised estimating function."

*Figure from Limozin et al. (2025), [original source](https://doi.org/10.1177/09622802251356594). © its authors or publisher; not covered by this repository's licence.*

### Figure 2 (p. 2024)
![Figure 2](../source-figures/limozin-2025-inference-procedures-sequential-trial-emulation/curated/fig-02-page-14.png)

"Empirical biases of the marginal risk difference (MRD) estimates in various simulation scenarios."

*Figure from Limozin et al. (2025), [original source](https://doi.org/10.1177/09622802251356594). © its authors or publisher; not covered by this repository's licence.*

### Figure 3 (p. 2026)
![Figure 3](../source-figures/limozin-2025-inference-procedures-sequential-trial-emulation/curated/fig-03-page-16.png)

"Ratio of the estimated standard error to empirical standard deviation of the MRD estimator (SE ratio) in low event rate and small sample size scenarios. ..."

*Figure from Limozin et al. (2025), [original source](https://doi.org/10.1177/09622802251356594). © its authors or publisher; not covered by this repository's licence.*

### Figure 4 (p. 2027)
![Figure 4](../source-figures/limozin-2025-inference-procedures-sequential-trial-emulation/curated/fig-04-page-17.png)

"Ratio of the estimated standard error to empirical standard deviation of the MRD estimator (SE ratio) in low event rate and small sample size scenarios. ..."

*Figure from Limozin et al. (2025), [original source](https://doi.org/10.1177/09622802251356594). © its authors or publisher; not covered by this repository's licence.*

### Figure 5 (p. 2031)
![Figure 5](../source-figures/limozin-2025-inference-procedures-sequential-trial-emulation/curated/fig-05-page-21.png)

"Estimates and pointwise 95% CIs of the MRD of all-cause mortality under HAART treatment strategy and the non-HAART strategy for patients enrolled in the first emulated trial (trial 0) of the HERS data. ..." (all four CIs include zero).

*Figure from Limozin et al. (2025), [original source](https://doi.org/10.1177/09622802251356594). © its authors or publisher; not covered by this repository's licence.*

- *(Table 4 (computation time) is referenced in Section 5 but its caption is not transcribed here.)*
- **Table 1** (p. 2014): tabulation of the HERS data prepared for a per-protocol STE analysis (by treatment/outcome/censoring per trial; total eligible 491/398/319/254/179).
- **Table 2** (Section 5): simulation data-generating mechanism (Young & Tchetgen Tchetgen).
- **Table 3** (Section 5): simulation scenario specifications.
- **Table 6** (p. 2030): fitted MSM for the sequentially emulated trials using HERS data (estimates + robust SEs).

## Limitations
Stated by the authors (Discussion):
- **Dependent censoring** was not included in the simulation data-generating mechanism (the authors expect the relative performance of LEF bootstrap and sandwich CIs to hold under dependent censoring + IPCW, but with additional weight-estimation uncertainty and possibly worse finite-sample bias from loss of information).
- Focused on **pooled logistic** MSMs; additive-hazards models were not explored (usable at moderate/high event rates but can give negative hazard estimates at low event rates — inference for additive-hazards STE is flagged as future work).
- Weights estimated by **parametric** models; data-adaptive/nonparametric weight estimation can make subsequent inference challenging.
- Assumed **no unmeasured confounders** — unlikely to hold in practice; sensitivity-analysis methods for unmeasured confounding in STE are flagged as warranting further research.
- *(Sections 5.1.3 and 5.2.1, not the Discussion)* The pooled-logistic MSM is mis-specified at later visits ($`k\ge1`$) due to non-collapsibility (the visit-varying-coefficient model was chosen to minimise, not eliminate, the misspecification); data sparsity could explain the larger bias at later visits.

## Connections
- [src-keogh-2023-sequential-trials-and-msm](src-keogh-2023-sequential-trials-and-msm.md) (depends-on) — the paper establishing the STE↔MSM estimand connection and the MRD point estimator whose **inference** this paper develops (its reference 20).
- [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) (uses) — MSM + IP weighting.
- [src-hernan-2020-what-if-ch17-causal-survival-analysis](src-hernan-2020-what-if-ch17-causal-survival-analysis.md) (uses) — survival-outcome counterfactual risks.
- [src-hernan-2020-what-if-ch19-time-varying-treatments](src-hernan-2020-what-if-ch19-time-varying-treatments.md) (assumes) — sequential ignorability / positivity for time-varying treatments.
- [src-hernan-2020-what-if-ch22-target-trial-emulation](src-hernan-2020-what-if-ch22-target-trial-emulation.md) — target-trial framing.
- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) — TTE framework (its reference 1).
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) — TTE framework.
- [src-stensrud-2025-why-proportional-hazards](src-stensrud-2025-why-proportional-hazards.md) — on hazard ratios (not cited by this paper, whose motivation for the marginal risk difference cites, among others, Hernán 2010, "The hazards of hazard ratios", its reference 18).

## Common confusions
- **ITT vs Per-protocol** (Disambiguation Dictionary): the paper targets the **per-protocol** effect (sustained adherence, handled by artificial censoring + weighting); it says that non-adherence also has to be handled when this effect is the causal effect of interest (p. 2012).
- **Conditional exchangeability vs No unmeasured confounding** (Disambiguation Dictionary): the paper's "[s]equentially ignorable treatment assignment" assumption is the time-varying form of conditional exchangeability, i.e., no unmeasured confounding given the measured history.
- **Estimand vs Estimator vs Estimate** (Disambiguation Dictionary): the paper mainly concerns **inference** — different *interval estimators* (sandwich/bootstrap/jackknife) for a single fixed *estimand* (the MRD); the simulation compares the methods by the empirical coverage of their CIs against the true MRD.
- **Conditional vs Marginal effect measure** (Disambiguation Dictionary): the target is the **marginal** risk difference (population-standardised), recovered by empirical standardisation even though the fitted MSM conditions on baseline covariates.

## Quotes
> "LEF bootstrap CIs demonstrated better coverage than nonparametric bootstrap CIs and sandwich-variance-estimator-based CIs with small/moderate sample sizes, low event rates and low treatment prevalence, which were the motivating scenarios for STE. They were less affected by treatment group imbalance and faster to compute than nonparametric bootstrap CIs." (Abstract, p. 2011)

> "With large sample sizes and medium/high event rates, the sandwich-variance-estimator-based CIs had the best coverage and were the fastest to compute." (Abstract, p. 2011)

> "We note that the results are not statistically significant given that all four CIs include zero." (Section 6, p. 2030)

## Open Questions
- How do the CI methods behave under **dependent censoring** with estimated IPCWs (not simulated here)?
- Inference for STE using **additive-hazards** MSMs (better-behaved at moderate/high event rates) — left for future work.
- Valid inference when weights are estimated by **data-adaptive/machine-learning** methods.
- **Sensitivity analysis** for unmeasured confounding tailored to STE.

## Personal Notes

<details>
<summary>Maintenance history</summary>

- 2026-06-21 [ingest]: created via `/ingest` (final batch, sub-batch 1, paper 2/12). Docling figure extraction deferred — `## Figures` holds a hand-transcribed caption inventory (main-text figures only; extensive Supplemental figures/tables not inventoried); run `extract-figures.py` to backfill.
- 2026-06-22 [ai-verified]: original cross-model check-triage-fix converged (`/cross-verify`, verifier codex(gpt-5.5); reports `_meta/audit-reports/2026-06-21-xmodel-limozin-2025-inference-procedures-sequential-trial-emulation.md` + `2026-06-21-confirming-limozin-...md`) → promoted `audit-passed` → `ai-verified`.
- 2026-06-23 [hardening-sweep + stale-reverify]: H1 inward-hardening ADR-0009 3-finder sweep (red-line 2 main-agent independent re-verification vs raw PDF extract). 1 finder fix (§Methods eq-3 MSM params α→β per source eq (3) §3.3; α reserved for the simulation DGM) + 1 GPT cross-verify fix (§Methods LEF-bootstrap bullet: distinguished Approach 1 [Taylor-linearises only the outcome MSM] from Approach 2 [also linearises the SIPTCW weight models, avoiding their refit], with Binder et al. 2004 non-convergence attribution). Re-converged round 2 (0 main-agent-confirmed; residual codex flags — sandwich framing, Figure 5/Table 6 chunk-boundary locators, Table 6 column-displacement — all verified page-faithful). Reports `_meta/audit-reports/2026-06-23-hardening-sweep-limozin-2025-inference-procedures-sequential-trial-emulation.md` + `2026-06-23-xmodel-limozin-2025-inference-procedures-sequential-trial-emulation.md`. `cross_model_verified_on` → 2026-06-23. Stays `ai-verified`.

</details>
