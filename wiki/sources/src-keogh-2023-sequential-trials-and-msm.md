---
title: "Causal inference in survival analysis using longitudinal observational data: sequential trials and marginal structural models"
type: source
tags:
  - MSM
  - IPTW
  - IPW
  - IPCW
  - TTE
  - survival
  - time-varying-treatment
  - sequential-trials
  - time-dependent-confounding
created: 2026-06-21
last_updated: 2026-12-27
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-21
audited_by: opus-confirming-audit-v1
cross_model_verified_by: codex(gpt-6.1-sol)
cross_model_verified_on: 2026-11-14
sources:
  - keogh2023causalinferencesurvival
citation_key: keogh2023causalinferencesurvival
study_design: methods-paper
paradigm: Robins
estimand: per-protocol
doi: 10.1002/sim.9718
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-11-14 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1002/sim.9718](https://doi.org/10.1002/sim.9718)

# Causal inference in survival analysis using longitudinal observational data: sequential trials and marginal structural models

## TL;DR
Keogh, Gran, Seaman, Davies & Vansteelandt (Statistics in Medicine 2023) establish the formal connection between two methods for estimating the causal effect of a time-varying treatment on a time-to-event outcome from longitudinal observational data: marginal structural models fitted by inverse probability of treatment weighting (MSM-IPTW) and the **sequential trials** approach. They show the sequential trials approach can be understood as fitting a *particular* MSM, so both can target the **same** causal estimand — the marginal risk difference between the sustained strategies "always treat" vs "never treat." A simulation study compares their relative efficiency, and the methods are applied to the UK Cystic Fibrosis Registry to estimate the effect of dornase alfa (DNase) on death-or-transplant.

## Background
With longitudinal observational data, estimating the effect of *sustained* treatment strategies is complicated by **time-dependent confounding**: time-varying covariates that predict later treatment, are affected by earlier treatment, and affect the outcome through pathways that are not just through subsequent treatment (p. 2196). Standard survival methods (e.g., Cox regression adjusting for time-updated covariates) do not generally allow such causal effects to be estimated directly. Two literatures address this:
- **MSM-IPTW** — marginal structural models (Robins et al.) extended to survival by Hernán et al. via marginal structural Cox models; a 2019 review (Clare et al.) found this the most commonly used approach in practice.
- **Sequential trials** — described by Hernán et al. (2008) and Gran et al. (2010): construct a sequence of "trials" from successive new time origins (e.g., visits), comparing initiators vs non-initiators, censoring individuals when they deviate from their start-of-trial treatment status, and weighting to account for that censoring. Closely related to other methods for longitudinal data (Thomas et al. review them, the sequential trials approach among them, as "longitudinal matching methods"): sequential stratification (Schaubel et al. — which matches treated to untreated individuals sequentially and targets the effect *on the treated*, a different estimand from the marginal risk difference centred here), and history-adjusted MSMs (van der Laan et al.; Petersen & van der Laan).

Most prior applications of the sequential trials approach stated target parameters informally and a formal counterfactual description was lacking; Gran & Aalen called for the causal estimands of the sequential trials approach to be established, and an earlier simulation comparison of the two approaches (Karim et al.) had used them to estimate *different* quantities, marginal vs conditional hazard ratios (p. 2221), which were therefore not directly comparable. This paper's aim is to (a) define, in counterfactual terms, what each approach estimates; (b) show when they identify the same estimand; (c) compare how each uses the data and what assumptions each needs; and (d) compare their efficiency in simulation.

## Methods
The paper is a **methods paper** in the Robins/Hernán tradition for time-varying treatments. It uses the **target trial** framework to anchor the estimand. Table 1 specifies the target trial protocol and its emulation in the UK CF Registry. The protocol it tabulates comprises **six components**:

- **Eligibility criteria** — *Target trial*: people with CF aged ≥12 who have not used DNase for ≥3 years. *Emulation*: UK CF Registry individuals 2008–2018; at an annual visit from 2008 to 2017, aged ≥12, ≥3 preceding visits (≥1 in the prior 18 months) recorded as not using DNase, with observed FEV1% and BMI z-score at the current and previous visit. First eligible visit is $`k=0`$; subsequent visits $`k=1,2,\dots`$ (max 11 visits, $`k=10`$ = 2018).
- **Treatment strategies** — (i) do not start DNase during follow-up ("never treat"); (ii) start DNase and continue throughout ("always treat").
- **Assignment** — *Target trial*: random assignment, unblinded. *Emulation*: treatment use assumed to be informed by a rich covariate set that is also assumed to affect the outcome, so adjustment for these covariates is relied on for conditional exchangeability (sex, genotype class, age, FEV1%, BMI z-score, infections (for *Pseudomonas aeruginosa*: chronic infection or use of nebulised antibiotics), CF-related diabetes, pancreatic insufficiency, IV-antibiotic days, other hospitalisation, other mucoactive treatments, oxygen therapy, CFTR modulators, past DNase use).
- **Follow-up** — *MSM-IPTW*: starts at $`k=0`$, ends at death/transplant, loss-to-follow-up, or end of 2018. *Sequential trials*: a trial is formed from each visit $`k=0,\dots,9`$; in trial $`k`$ follow-up starts at $`k`$ and ends at treatment-status switch, event, loss-to-follow-up, or end of 2018.
- **Outcome** — composite of death or transplant.
- **Causal contrast** — **per-protocol** treatment effect: marginal survival curves up to 11 years and marginal **risk differences** under the two sustained strategies, for the population meeting the eligibility criteria in 2018 (the target trial's own; in the emulation, the trial emulation's).
_(The analysis approach — MSM-IPTW and sequential trials — is developed in **Section 4** rather than as a Table 1 row, each with Cox proportional-hazards and Aalen additive-hazards MSMs.)_

**Two estimation approaches:**

*MSM-IPTW.* Specify an MSM for the counterfactual hazard — Cox form $`h_{T^{\underline{a}_0}}(t)=h_0(t)e^{g(\bar a_{\lfloor t\rfloor};\beta_A)}`$ (eq. 4; $`\bar a_{\lfloor t\rfloor}`$ is the treatment pattern up to the most recent visit before $`t`$) or Aalen additive form (eq. 5), optionally conditioning on baseline covariate history $`V`$ (eqs. 6–7). Estimate by **inverse probability of treatment weighting** (stabilized weights typical; eqs. 31–32 give them for the simulation), with **inverse probability of censoring weights (IPCW)** for informative loss-to-follow-up; total weight = IPTW × IPCW. An MSM for a marginal hazard gives the marginal survival probabilities directly (eqs. 8-9); from an MSM conditional on baseline covariates they are recovered via empirical standardization (eq. 10), which can be done by "cloning" each individual into an always-treated and a never-treated copy.

*Sequential trials.* Apply the eligibility criteria at every visit to form a sequence of trials (each new time origin $`t=0`$). Within trial $`k`$, individuals are **artificially censored** at the first visit $`m>k`$ where treatment deviates from its start-of-trial value, and this informative artificial censoring is handled by **inverse probability of artificial-censoring weights (IPACW)** (eq. 33, in the form for the simulation, where treatment is never stopped; the sequential-trials MSMs themselves are eqs. 13–14, fitted using these weights; IPACW = 1 at times $`0<t<1`$ within each trial). Trials can be pooled in a **combined analysis**, in which "[s]ome or all parameters" of the MSMs "could be assumed common across trials" (§4.3.3, p. 2202); if the treatment coefficient is assumed the same across trials, "it is recommended to assess this assumption using a formal test" (p. 2203). The sequential-trials MSM, as described in the paper and in earlier uses of the approach, **conditions on covariate history at the start of each trial** ($`\bar L_{k},Z`$) to control confounding — using regression adjustment rather than weights for confounding at the start of the trial. Recover the marginal risk via empirical standardization (eq. 16). IPCW additionally handles informative loss-to-follow-up (distinct from IPACW; total weight = IPACW × IPCW).

**Key theoretical result.** The sequential trials estimator can be written as fitting a particular MSM (eqs. 13–15) for the counterfactual hazard conditional on trial-start covariate history. Both approaches can therefore be used to estimate the *same* marginal risk difference, under the assumptions given below under Identification. A nonparametric causal-tree example (Section 5.1, Figures 2–3) shows that for $`\Pr(Y_1^{a_0=a}=0)`$ the MSM-IPTW estimate (eq. 18) and the sequential-trials estimate from the trial starting at time 0 (eq. 19) are **algebraically identical** — an instance of the well-established equivalence between IPW estimates and g-formula/standardization estimates in the nonparametric setting. The methods differ in how they use the data: to use individuals who switch treatment, MSM-IPTW makes modelling assumptions that borrow information across treatment regimes, whereas the sequential trials approach borrows information across populations (p. 2208; the passage is quoted in full under Quotes).

**Collapsibility caveat.** Additive-hazard model parameters are collapsible, so an additive-hazards MSM can be correctly specified *simultaneously* for both approaches (for sequential trials with common parameters assumed across trials, p. 2208); Cox hazard ratios are **non-collapsible**, so the two Cox MSMs cannot in general both be correctly specified at once. The simulation therefore generates data under an additive-hazards model to enable a fair comparison.

## Identification
Both approaches identify the marginal risk difference under the **four key assumptions** (stated explicitly): **no interference**, **positivity**, **consistency**, and **conditional exchangeability (i.e., no unmeasured confounding)**. Additionally, any censoring is assumed **uninformative conditional on observed time-fixed and time-dependent covariates and treatment**; censoring that depends on time-updated covariates can be handled by IPCW. The DAG (Figure 1) includes an unmeasured individual frailty $`U`$ with direct effects on $`L_k`$ and $`Y_k`$ but *not* on $`A_k`$; because $`U`$ is not a confounder of the $`A_k`$–$`Y_k`$ association given the observed confounders, leaving it unmeasured does not threaten identification. Estimating the sequential-trials MSMs via IPACW is valid under the *same* four assumptions required for MSM-IPTW.

## Results
**Estimand.** Primary estimand = marginal risk difference $`\Pr(T^{\underline{a}_0=1}\le\tau)-\Pr(T^{\underline{a}_0=0}\le\tau)`$ contrasting "always treated" vs "never treated" up to horizon $`\tau`$, standardized to a defined population (focus on the risk difference, because "hazard ratios, and generally also hazard differences, have been shown not to have a straightforward causal interpretation", p. 2193).

**Simulation study** (Section 6). $`n=5000`$ individuals, up to 5 visits ($`k=0,\dots,4`$), administrative censoring at time 5, 1000 simulated datasets; data generated under a conditional additive-hazards model (eq. 27). Three scenarios (Table 2):
- **Scenario 1** ("standard"): log-OR for $`L_k`$ in the treatment model = 0.5 (moderate dependence of treatment initiation on $`L_k`$); 25% have $`A_0=1`$; ~57% experience the event.
- **Scenario 2**: lower treatment initiation (~5% have $`A_0=1`$); ~62% event.
- **Scenario 3**: log-OR for $`L_k`$ = 3 (strong dependence of treatment on $`L_k`$); ~56% event.

True values obtained by generating data "as though from a large randomized controlled trial": two datasets from the same 1 million individuals, one with all "always treated" and one with all "never treated" (pp. 2211-2212; Kaplan–Meier under each strategy).

Selected Table 3 numbers (risk difference, mean over 1000 sims, empirical SD):
- Scenario 1, RD at $`\tau=5`$: MSM-IPTW 0.138 (SD 0.047); sequential trials 0.137 (SD 0.055). Both unbiased at all time points.
- Scenario 2, RD at $`\tau=5`$: MSM-IPTW 0.145 (SD 0.077); sequential trials 0.140 (SD 0.062).
- Scenario 3, RD at $`\tau=5`$: MSM-IPTW 0.115 (SD 0.103); sequential trials 0.114 (SD 0.133).

> **Source-fidelity note (risk-difference orientation):** the Table 3 values above are transcribed as printed. Table 3 reports the RD as survival under "always treated" minus survival under "never treated", which equals $`\Pr(T^{\underline{a}_0=0}\le\tau)-\Pr(T^{\underline{a}_0=1}\le\tau)`$, the negative of the risk difference defined in equation (1) (p. 2197) and stated in the Estimand paragraph above. A positive Table 3 RD therefore means better survival (lower event risk) under "always treated", and "biased upward" in the scenario 2 finding below refers to this reported orientation. The text on Figure 9 (p. 2218) reads the RD in the same orientation, but prints "greater than 1" as the threshold for better survival, where a difference of two probabilities calls for greater than 0. The switch of orientation is in the source (p. 2197 vs pp. 2213, 2218), not in this page.

Key efficiency findings:
- **Scenario 1**: both unbiased; sequential trials more efficient up to time 4, MSM-IPTW more efficient thereafter. Efficiency gain greatest at earlier horizons (on the assumption that treatment effects on the hazard are the same across trials, which is true under the data-generating mechanism, sequential trials uses information about period $`0<t<1`$ from all 5 trials, $`1\le t<2`$ from 4 trials, etc.; only the $`k=0`$ trial informs $`4\le t<5`$). The Discussion names a second assumption behind the gains at some time points: how much covariate history at the start of each trial has to be conditioned on in the MSM to control for confounding (p. 2221).
- **Scenario 2**: sequential trials unbiased at all time points and more efficient at all time points; MSM-IPTW slightly biased upward after time 3 (small but statistically significant by Monte Carlo 95% CIs), attributed to large IPTW weights combined with finite-sample bias from few treated individuals.
- **Scenario 3**: both biased after time 1 (small and of similar magnitude; the authors say it may be attributed to near violations of positivity under strong dependence of treatment on $`L_k`$); sequential trials more efficient up to ~time 2.5, MSM-IPTW thereafter.
- Across scenarios the **IPACW tend to be less extreme than the IPTW**, in scenario 1 at the earlier time points, and most clearly in scenario 2.

**UK CF Registry application** (Section 7). Eligibility met by **3855** individuals at ≥1 visit during 2008–2017. Among them, **338 events (266 deaths and 72 transplants)**. Of the 3517 without the event, **1780 (51%)** were administratively censored, the rest lost to follow-up. In the sequential trials approach, **18 439** rows contribute at the start of trials; at visit $`k=10`$, **643** individuals remain in the MSM-IPTW analysis vs only **241** rows in the sequential-trials analysis (due to artificial censoring). At the first eligible visit, **612 (16%)** initiated DNase; of initiators, 69% used DNase at all visits, and of non-initiators 53% were non-users at all visits. Treated proportion was 15–17% across visits under MSM-IPTW, and rose from 15% (k=0) to 22% (k=10) under sequential trials. For the sequential trials analysis the authors "performed tests of whether the coefficients for treatment status differed by trial. There was no evidence of this and so we used a combined analysis across trials" (p. 2216). Bootstrap (1000 samples, percentile method) for 95% CIs.

Baseline characteristics at $`k=0`$ (Table 4): age mean 24.32 years (SD 11.56; median 21.6, IQR 14.39–30.54); FEV1% mean 76.12 (SD 21.93); BMI z-score mean 0.15 (SD 1.22); male 2120 (55%), female 1735 (45%); genotype class high 2586 (67%), low 596 (15%), not assigned 594 (15%), missing 79 (2%).

**Conclusion of application:** *none of the analyses provide evidence that DNase use affects the death-or-transplant outcome*, in either the short or long term, under either approach. (Consistent with Seaman et al.'s structural-nested-model analysis of data from the same registry; Keogh et al. describe a separate US-registry pooled-logistic analysis (Sawicki et al.) of the risk of death in the next year as finding evidence of a reduced risk with DNase use.)

> **Source-fidelity note (Sawicki citation):** Keogh's prose frames the Sawicki et al. study as being about DNase, but the work cited at Keogh's reference 61 is titled *"Reduced mortality in cystic fibrosis patients treated with tobramycin inhalation solution"* — by its title a tobramycin study rather than a DNase study. The attribution above faithfully reproduces Keogh's prose; the DNase-vs-tobramycin discrepancy appears to be a citation slip **in the source** (not in this page) and was independently flagged by both the confirming audit and the cross-model verification gate. Do not propagate "Sawicki found DNase reduces death" without checking the underlying reference.

## Figures

### Figure 1 (p. 2196)
![Figure 1](../source-figures/keogh-2023-sequential-trials-and-msm/curated/fig-01-page-6.png)

"Directed acyclic graph (DAG) illustrating relationships between treatment $`A`$, time-dependent covariates $`L`$, discrete time outcome $`Y`$, and unmeasured covariates $`U`$. Time-fixed covariates $`Z`$ are omitted from the diagram but are assumed to potentially affect all other variables."

*Figure from Keogh et al. (2023), [original source](https://doi.org/10.1002/sim.9718). Reproduced under CC BY.*

### Figure 2 (p. 2204)
![Figure 2](../source-figures/keogh-2023-sequential-trials-and-msm/curated/fig-02-page-14.png)

"Causal tree diagram illustrating a study with a binary treatment $`A_t`$ and binary covariate $`L_t`$, both measured at two time points ($`t=0,1`$). $`Y_t`$ is a discrete time survival outcome. Thick lines indicate branches for groups of individuals who were untreated or treated at both time points."

*Figure from Keogh et al. (2023), [original source](https://doi.org/10.1002/sim.9718). Reproduced under CC BY.*

### Figure 3 (p. 2205)
![Figure 3](../source-figures/keogh-2023-sequential-trials-and-msm/curated/fig-03-page-15.png)

"Illustration of the sequential trials approach using causal tree diagram from Figure 2. (A) Trial starting at $`t=0`$. (B) Trial starting at $`t=1`$. [...]" *(Shows the artificial-censoring restriction.)*

*Figure from Keogh et al. (2023), [original source](https://doi.org/10.1002/sim.9718). Reproduced under CC BY.*

### Figure 4 (p. 2211)
![Figure 4](../source-figures/keogh-2023-sequential-trials-and-msm/curated/fig-04-page-21.png)

"Simulation results: mean estimated survival curves obtained using the sequential trials analysis and the MSM-IPTW analysis. [...]"

*Figure from Keogh et al. (2023), [original source](https://doi.org/10.1002/sim.9718). Reproduced under CC BY.*

### Figure 5 (p. 2212)
![Figure 5](../source-figures/keogh-2023-sequential-trials-and-msm/curated/fig-05-page-22.png)

"Simulation results: bias in estimation of the risk difference using the sequential trials analysis and the MSM-IPTW analysis. [...]"

*Figure from Keogh et al. (2023), [original source](https://doi.org/10.1002/sim.9718). Reproduced under CC BY.*

### Figure 6 (p. 2214)
![Figure 6](../source-figures/keogh-2023-sequential-trials-and-msm/curated/fig-06-page-24.png)

"Simulation results: relative efficiency of the sequential trials analysis compared with the MSM-IPTW analysis, defined as the inverse of the ratio of the empirical variances of the risk difference estimates at each time."

*Figure from Keogh et al. (2023), [original source](https://doi.org/10.1002/sim.9718). Reproduced under CC BY.*

### Figure 7 (p. 2214)
![Figure 7](../source-figures/keogh-2023-sequential-trials-and-msm/curated/fig-07-page-24.png)

"Simulation results: Plots of the largest weight (by time period) in each of the 1000 simulated data sets under the sequential trials analysis (IPACW) compared with the inverse probability weighted estimation of marginal structural model analysis. [...]"

*Figure from Keogh et al. (2023), [original source](https://doi.org/10.1002/sim.9718). Reproduced under CC BY.*

### Figure 8 (p. 2219)
![Figure 8](../source-figures/keogh-2023-sequential-trials-and-msm/curated/fig-08-page-29.png)

"Estimated survival curves under the 'always treated' and 'never treated' with DNase strategies from the MSM-IPTW and sequential trials analyses. The shaded areas show the 95% confidence intervals."

*Figure from Keogh et al. (2023), [original source](https://doi.org/10.1002/sim.9718). Reproduced under CC BY.*

### Figure 9 (p. 2219)
![Figure 9](../source-figures/keogh-2023-sequential-trials-and-msm/curated/fig-09-page-29.png)

"Estimated risk difference ('always treated' vs 'never treated' with DNase) from the MSM-IPTW and sequential trials analyses. The shaded area shows the 95% confidence intervals."

*Figure from Keogh et al. (2023), [original source](https://doi.org/10.1002/sim.9718). Reproduced under CC BY.*

- **Table 1** (p. 2195): target trial protocol + UK CF Registry emulation (6 components).
- **Table 2** (p. 2209): simulation data-generating mechanisms (3 scenarios).
- **Table 3** (p. 2213): simulation survival probabilities, risk differences, and bias by time horizon.
- **Tables 4–5** (pp. 2217–2218): UK CF Registry baseline characteristics; numbers contributing by year / by visit.

## Limitations
Stated by the authors:
- DNase is used by a large proportion of the CF population from a young age; the analysis focused on initiators aged ≥12 (few deaths in younger individuals). Older-age initiators may have characteristics associated with survival not fully captured by the adjustment set.
- The number of events was relatively low, which at least in part explains the wide uncertainty; a relatively large number of adjustment variables (several continuous) relative to events, with no interaction terms in the weights models or MSMs.
- DNase **adherence is unknown** in the Registry (only prescription is recorded) and may be low and characteristic-dependent.
- The target trial was **pragmatic**: dose/regimen unspecified, and use of other treatments was unspecified under both strategies — so the estimated total DNase effect may operate partly through effects on other treatments.
- The methods as described in the paper assume treatment and time-dependent confounders are observed at **regular visit times**; extending to irregularly-timed routine data (exact treatment dates are now available for the UK CF Registry) is flagged as important future work.

Method-level: the MSM-IPTW Cox and sequential-trials Cox MSMs cannot in general both be correctly specified simultaneously (non-collapsibility); the sequential-trials approach as described targets only the "always treated" and "never treated" regimes (though extendable to other regimes by censoring individuals when they deviate from a specified regime; conversely, a modified version of MSM-IPTW can focus only on the "always treated" and "never treated" regimes, which the paper notes has been referred to as a "clone-censor-weight" approach), whereas MSM-IPTW handles any longitudinal regime. On that "clone-censor-weight" version the paper adds: "If this approach used baseline covariate adjustment instead of weighting, then the difference between this and the sequential trials approach would only be a matter of the use of several trials from new time origins in the sequential trials approach, which would typically be accompanied by assumptions about certain parameters being common across trials" (p. 2220). In their summary the authors judge that the assumptions of a sequential trials analysis combined across trials "are arguably stronger than those required in the MSM-IPTW approach" and that the consequences of model mis-specification "could be more severe" (pp. 2222-2223); a comparison of the two approaches with mis-specified MSMs is left to further work (p. 2221).

## Connections
- [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) (uses) — MSM + IP weighting foundation.
- [src-hernan-2020-what-if-ch17-causal-survival-analysis](src-hernan-2020-what-if-ch17-causal-survival-analysis.md) (uses) — survival-outcome counterfactual hazards / risks.
- [src-hernan-2020-what-if-ch19-time-varying-treatments](src-hernan-2020-what-if-ch19-time-varying-treatments.md) (assumes) — sequential exchangeability / positivity for time-varying treatments.
- [src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments](src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments.md) — g-methods context; IPW/standardization equivalence in the nonparametric setting.
- [src-hernan-2020-what-if-ch22-target-trial-emulation](src-hernan-2020-what-if-ch22-target-trial-emulation.md) — the target-trial framing of the estimand.
- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) — target trial emulation source.
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) — TTE framework.
- [src-stensrud-2025-why-proportional-hazards](src-stensrud-2025-why-proportional-hazards.md) — collapsibility / interpretability of hazard-based estimands (motivates the focus on risk differences).
- [src-limozin-2025-inference-procedures-sequential-trial-emulation](src-limozin-2025-inference-procedures-sequential-trial-emulation.md) — later paper comparing methods for constructing confidence intervals of marginal risk differences in sequential trial emulation with survival outcomes.

## Common confusions
- **ITT vs Per-protocol** (Disambiguation Dictionary): this paper centres the **per-protocol** (sustained-strategy) effect. Hernán et al. (2008) focused first on intention-to-treat effects, which need no such censoring; they also considered per-protocol effects, which they called "adherence adjusted" (p. 2192). In their approach for these, individuals are artificially censored when they switch from their treatment group at the start of the trial (p. 2202). Estimating per-protocol effects by the sequential-trials approach requires weights for the informative artificial censoring (IPACW) and the four identifying assumptions.
- **Conditional exchangeability vs No unmeasured confounding** (Disambiguation Dictionary): the paper uses the two phrasings interchangeably ("conditional exchangeability (ie, no unmeasured confounding)"); both name the same identifying condition under potential outcomes.
- **Conditional vs Marginal effect measure** (Disambiguation Dictionary): MSM-IPTW may use a fully marginal MSM, whose marginal survival probabilities refer directly to the population at time zero, or an MSM conditional on baseline covariates (eqs. 6–7), whose estimates are converted to a **marginal** risk via empirical standardization (eq. 10); the paper's simulation results focus on the conditional form (p. 2212), and in its application both methods condition on covariates measured at the first visit (except visit year), for the sequential trials the visit at the start of each trial (p. 2216). The sequential-trials MSM, as described in the paper and in prior uses of the approach, conditions on trial-start covariate history (the paper notes that weighting in the first time period could be used instead, though the method has not been described or used that way; pp. 2201, 2208) and is likewise standardized empirically to a marginal risk (eq. 16). Conditioning on the covariate history at time 0 makes an MSM more susceptible to mis-specification than an MSM for a marginal hazard (p. 2207); in the sequential trials approach, conditioning on covariates measured at the start of the trial enables standardization to a population with any distribution of the covariates at time 0 (though care should be taken not to extrapolate beyond the observed covariate distribution; p. 2208).
- **Estimand vs Estimator vs Estimate** (Disambiguation Dictionary): in this paper, MSM-IPTW and sequential trials are two **estimators** that can target the *same* **estimand** (the marginal risk difference) but use the data differently; an earlier comparison (Karim et al.) used them to estimate different quantities (marginal vs conditional hazard ratios).

## Quotes
> "We show that the sequential trials approach can estimate the parameters of a particular MSM." (Abstract, p. 2191)

> "The sequential trials approach, which tends to involve less extreme weights than MSM-IPTW, results in greater efficiency for estimating the marginal risk difference at most follow-up times, but this can, in certain scenarios, be reversed at later time points and relies on modelling assumptions." (Abstract, p. 2191)

> "To make use of individuals who switch their treatment status during follow-up, the MSM-IPTW approach makes modeling assumptions which borrows information across treatment regimes. The sequential trials approach instead borrows information across populations." (p. 2208)

> "None of the results provide evidence that DNase use affects the outcome, either in the short or long term." (p. 2218)

## Open Questions
- How do the efficiency conclusions change under MSM **mis-specification** (the simulation assumes correctly-specified models)? The authors flag this as future work.
- Extension to **irregularly-timed** treatment/confounder data (e.g., routine EHR with exact initiation dates) — the methods here assume regular visit times.
- Relationship to history-adjusted MSMs (HA-MSM) and sequential stratification (which targets the effect on the treated, a different estimand) — a unified comparison of the family of sequential methods is left open.

## Personal Notes

<details>
<summary>Maintenance history</summary>

- 2026-06-21 [ingest]: created via `/ingest` (final batch, sub-batch 1, paper 1/12). Docling figure extraction deferred — `## Figures` holds a hand-transcribed caption inventory; run `extract-figures.py` to backfill `raw/` images + `figures_manifest`.
- 2026-06-22 — Cross-model re-verify (option-B concurrent-batch re-pass; `/cross-verify`, verifier codex(gpt-5.5)). Six source-fidelity fixes, round-2 reconverged: (1) §Methods "7-component"→**six-component** Table 1 protocol — the analysis plan is the canonical 7th element, developed in Section 4, *not* a Table 1 row (source Table 1 has exactly 6 rows: eligibility, treatment strategies, assignment, follow-up, outcome, causal contrasts); (2) §Methods IPACW equation attribution — IPACW = **eq. 33**; the sequential-trials MSMs are **eqs. 13–14**, *fitted using* those weights (not IPACW definitions); (3–5) §Figures **Fig. 4 p.2212→p.2211**, **Figs. 8 & 9 p.2218→p.2219** (page-locator errors confirmed by mapping every figure/table caption to the extract's running-header line positions; Fig. 4 was an *additional* locator the per-page verifier initially missed and was caught on main-agent first-principles header/footer re-derivation — red-line 2); (6) Sawicki ref-61 title completed "…tobramycin **inhalation solution**". All other figure/table/quote page-locators independently re-verified correct. Report: `_meta/audit-reports/2026-06-22-reverify-b-option-b.md`. Stays `ai-verified`.
- 2026-06-23 [hardening-sweep]: H1 inward-hardening ADR-0009 3-finder sweep (red-line 2 main-agent independent re-verification vs raw PDF extract). **0 finder candidates → swept clean**; no change, no stale-reverify. Consolidated report `_meta/audit-reports/2026-06-23-hardening-sweep-h1-consolidated-clean.md`. Stays `ai-verified`.

</details>
