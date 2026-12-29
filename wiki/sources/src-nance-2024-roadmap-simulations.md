---
title: "The Causal Roadmap and simulations to improve the rigor and reproducibility of real-data applications"
type: source
tags:
  - causal-inference
  - causal-roadmap
  - simulation
  - plasmode
  - prespecification
  - TMLE
  - RWD
  - statistical-analysis-plan
  - estimator-selection
  - observational
created: 2026-06-16
last_updated: 2026-12-29
status: cross-verified
sources:
  - nance2024causalroadmapsimulations
citation_key: nance2024causalroadmapsimulations
study_design: methods-paper
paradigm: hybrid
doi: 10.1097/EDE.0000000000001773
audit_scope: facts-only
audited_on: 2026-06-16
audited_by: opus-confirming-ci-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1097/EDE.0000000000001773](https://doi.org/10.1097/EDE.0000000000001773)

# The Causal Roadmap and simulations to improve the rigor and reproducibility of real-data applications

## TL;DR

The Causal Roadmap leads a researcher to a well-defined statistical estimand and a realistic statistical model, but it does **not** prescribe which estimation algorithm to use — and the algorithm that performs best in a given real-data application is often unclear a priori. This methods/guidance paper (UC Berkeley group: Nance, Petersen, van der Laan, Balzer; Petersen and van der Laan are also authors of [Dang et al. 2023](src-dang-2023-causal-roadmap.md), which it cites as ref 10) argues for using **realistic simulations** — informed by the Roadmap, reflecting the application's key challenges (strong confounding, dependent or missing outcomes), and run **after data collection but before any effect estimation** — to objectively compare candidate estimators and fully prespecify the statistical analysis plan (SAP). Doing so protects research integrity (the analyst stays blinded to the true effect), produces quality-controlled computing code, and helps to improve rigor and reproducibility. Illustrated with two worked examples: an observational longitudinal study (outcome-blind simulations for longitudinal TMLE) and a cluster randomized trial with missing outcomes (treatment-blind simulations for two-stage TMLE).

## Background

Formal frameworks for causal and statistical inference — the paper names the **Causal Roadmap** and **target trial emulation** ([Hernán & Robins 2016](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md), ref 3) — help researchers structure the links between research question, causal model, data, statistical estimation, and interpretation. The paper situates itself within a movement to prespecify the statistical analysis plan: regulatory and funding agencies typically require prespecification before effectiveness analyses in randomized trials (refs 6–9, e.g. ICH E9 and its R1 estimands addendum), and there is a growing push to apply the same rigor to observational studies (refs 10–13).

The motivating gap: the Roadmap's first six steps set up a *statistical estimation problem* (a statistical estimand that is a function of the observed-data distribution, plus a realistic statistical model), but the Roadmap itself does not tell us which algorithm to apply for estimation and inference. While an algorithm's theoretical properties (efficiency, double robustness) can narrow the field, it is often unclear a priori which approach will perform best in the real-data application. The paper warns against the resulting temptations: simply applying one's preferred algorithm with default package settings or recycled code, or trying several implementations and picking the one yielding the most favorable/logical result — ad hoc analyses, which can lead to a "fishing expedition" and inflated type-I error rates.

The paper's presentation assumes familiarity with foundational causal-and-statistical-inference concepts (causal models, identifiability assumptions, the G-computation formula) and refers to Petersen & van der Laan (ref 1) and Dang et al. (ref 16, the semaglutide hybrid-design companion) for the Roadmap itself.

## Methods

### The Causal Roadmap (8-step articulation)

This paper enumerates the Roadmap in **eight steps** (Table 1); steps 1–6 set up the statistical estimation problem, step 7 estimates, step 8 interprets:

1. **Research question** — specify the primary exposure(s), outcome, and target population.
2. **Causal model** — describe the confounding structure, missing-data mechanism, (in)dependence structure.
3. **Causal effect** — using counterfactuals, specify the target effect and scale of interest.
4. **Observed data** — describe the data observed (or to be observed), including exposures and outcomes.
5. **Identifiability** — evaluate the assumptions needed to express the causal effect as a statistical estimand.
6. **Define the statistical estimation problem** — specify the statistical estimand and statistical model.
7. **Estimate and obtain inference** — in a prespecified way, choose and implement an estimator.
8. **Interpret** — state the results in light of the causal and statistical assumptions.

> **Relationship to the sibling 7-step articulation.** [Dang et al. 2023](src-dang-2023-causal-roadmap.md) presents the *same* Causal Roadmap with a 7-step numbering (collapsing question/model/estimand and adding explicit sensitivity-analysis and compare-designs steps). The difference is granularity of articulation, not a different framework. This page reproduces Nance et al.'s 8-step enumeration faithfully; see [src-dang-2023-causal-roadmap](src-dang-2023-causal-roadmap.md) for the 7-step version.

The paper's process slots into **step 7**: using simulations to select the estimator.

### The proposed process — Roadmap-informed simulations for estimator selection

The statistical analysis plan must state the *precise implementation* of the estimator — not just the statistical estimand (e.g. the longitudinal G-computation formula) and the general estimator class (e.g. TMLE), but also how nuisance parameters are estimated and how inference is obtained. (**Nuisance parameters** are quantities needed to evaluate the statistical estimand but are not the estimand itself, e.g. outcome regressions and propensity scores.) The paper's process prespecifies four elements:

1. **Candidate estimators** — choose candidates that all target the *statistical estimand of interest* (a caution: without care one can end up comparing estimators of marginal vs conditional effects, especially in hierarchical data). The set can be narrowed further by asymptotic properties (efficiency, double robustness). Even within one class (e.g. TMLE) there remain choices: nuisance-parameter estimation (often machine learning, e.g. **Super Learner** — requires specifying candidate learners with their tuning parameters, cross-validation scheme, loss function), propensity-score truncation under practical positivity violations, and variance estimation (nonparametric bootstrap; standard or cross-validated influence-curve estimates; plug-in variance; other doubly robust options).
2. **Data-generating process** — choose a process *close to the real one*. The paper contrasts traditional **Monte Carlo** simulations (sample from a known, usually parametric process; parametric models often fail to reflect longitudinal/clustered complexity) with **plasmode** simulations (semiparametric methods that sample partially from the empirical data distribution while allowing user specification), which "may be particularly useful" for estimator selection after data collection but before effect estimation. The paper uses two plasmode variants:
   - **Outcome-blind simulations** — preserve relationships among baseline covariates while simulating the outcome (and other variables) via parametric/semiparametric methods; the simulated effect's value is known, but the analyst remains blinded to the true exposure–outcome relationship.
   - **Treatment-blind simulations** — preserve the covariate–outcome data but randomly permute the treatment indicator, so the null hypothesis is **true by design** — particularly suited to evaluating type-I error control.
3. **Performance metrics** — bias and variance of point estimates, mean-squared error (= Bias² + variance), bias–variance ratio, variance-to-estimated-variance ratio, **Oracle coverage** (CIs computed using the variance of point estimates across iterations — agnostic to the variance estimator, evaluating the extent to which bias is negligible), confidence-interval coverage, power, and type-I error (Table 3).
4. **Selection scheme** — a prespecified, objective rule for choosing the best-performing candidate (and hence the primary analysis); in the examples, good-but-not-optimal candidates were prespecified as sensitivity analyses.

## Identification

For a methods/guidance paper, identification appears as Roadmap **step 5** plus the **causal-gap** concept. The two worked examples make their identifying assumptions explicit (Table 1):

- **Observational study**: no unmeasured confounding, sufficient data support (no practical positivity violations), and censoring at random. The causal effect is then expressed as a contrast of the iterated conditional expectation expression of the **longitudinal g-formula** ([standardization / parametric g-formula](src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md)) under a nonparametric statistical model.
- **Randomized trial**: within each clinic and values of adjustment variables, individual-level outcomes are missing at random and there is a positive probability of measurement; the statistical model is semiparametric (reflecting only the known treatment randomization).

**Causal gap.** A key Roadmap property the paper emphasizes: even if the identifiability assumptions do not fully hold, the Roadmap still guides the analyst to a statistical estimand that comes as close as possible to the wished-for effect; the size of the causal gap can be formally explored in sensitivity analyses and is taken into account during interpretation (ref 5, Dang & Balzer 2023). This is the same causal-gap idea formalized in [Dang et al. 2023](src-dang-2023-causal-roadmap.md) as the difference between the causal estimand and the statistical estimand.

Practical positivity violations — too little exposure variability within confounder strata — are flagged, with confounding and censoring, as threats that "can be particularly fraught" with longitudinal exposures, and the paper cites [Petersen et al. (positivity diagnostics)](src-petersen-2010-positivity-assumption-violations.md) (ref 45) for their definition (p. 794) and for responses to them (pp. 795, 798).

## Results

The paper's "results" are the two worked examples and the estimators each simulation study selected. The examples are "inspired by real studies" (p. 792) and serve to demonstrate the approach.

### Example 1 — Observational longitudinal study (outcome-blind simulations)

- **Question**: effect of sustained sodium-glucose cotransporter-2 (SGLT2) inhibitor use on the onset of renal disease among patients with diabetes in a US integrated healthcare system.
- **Causal estimand** (causal risk difference at time $`t`$): $`E[Y^{\bar{a}=1,\bar{c}=0}(t)] - E[Y^{\bar{a}=0,\bar{c}=0}(t)]`$, where $`Y^{\bar{a},\bar{c}}(t)`$ is the counterfactual outcome at time $`t`$ under SGLT2 use $`\bar{A}=\bar{a}`$ and no censoring $`\bar{C}=0`$ throughout follow-up.
- **Statistical estimand / model**: a contrast of the iterated conditional expectation expression of the longitudinal g-formula; nonparametric statistical model.
- **Inferential threats**: confounding, censoring, and practical positivity violations under a long-term *rare* exposure and rare outcome.
- **Simulation**: outcome-blind plasmode — resample baseline covariates from the empirical distribution, then apply the **highly adaptive lasso (HAL)** to simulate the longitudinal exposures, censoring, time-varying covariates, and outcome. Candidates were longitudinal TMLE implementations varying Super Learner (with/without covariate prescreening), propensity-score truncation, and variance estimation (influence curve vs nonparametric bootstrap). Selection (1000 iterations, two-step, in R): first the nuisance-parameter approach minimizing empirical variance while preserving Oracle coverage; then the inference approach minimizing the variance estimate while preserving 95% CI coverage.
- **Selected primary analysis**: longitudinal TMLE with Super Learner with algorithm prescreening and *without* propensity-score truncation, with influence-curve-based variance estimation.
- **Interpretation (step 8 of the worked example, Table 1, p. 793)**: after flexibly accounting for measured time-varying confounders, 2 years of continuous use of SGLT2 inhibitors was associated with a **5% (95% CI: 2.75%, 7.25%) decrease** in the risk of renal disease onset.

### Example 2 — Cluster randomized trial with missing outcomes (treatment-blind simulations)

- **Question**: effect of the multicomponent **SEARCH-Youth** intervention on viral suppression among 15–24-year-olds with HIV in rural Kenya and Uganda (ref 17).
- **Statistical estimand**: $`\Psi = \dfrac{(1/N)\sum_i E(Y^c \mid A^c=1, E_i^c)}{(1/N)\sum_i E(Y^c \mid A^c=0, E_i^c)}`$, where, within each clinic, the cluster-level endpoint accounting for missingness is $`Y^c = E[E(Y \mid \Delta=1, W, M)]`$; the statistical model is semiparametric.
- **Challenges**: dependence among participants within clinics, potential biases from missing outcomes (equivalent to time-dependent confounding), and few randomized units — specifically **28 clinics**.
- **Simulation**: treatment-blind plasmode — preserve covariate–outcome structure, randomly permute the treatment indicator (null true by design), and impose missingness via a measurement indicator generated by an independent statistician. Candidates were two-stage TMLE varying the cluster-level-endpoint estimator (empirical mean among those measured; TMLE with main-terms regression; TMLE with Super Learner), the precision-adjustment strategy (adaptive prespecification, limited vs expanded adjustment set), and influence-curve variance (standard vs cross-validated). Selection (1000 iterations, two-step): first the cluster-level-endpoint approach attaining nominal CI coverage for those endpoints and type-I error control for the overall effect; then the effect/variance approach maximizing precision without sacrificing type-I error.
- **Selected primary analysis**: two-stage TMLE using (i) TMLE with Super Learner for the cluster-level endpoints, (ii) TMLE with adaptive prespecification with limited candidates for the intervention effect, and (iii) cluster-level influence-curve variance estimation.
- **Reported trial result** (Table 1, from ref 17): after flexibly accounting for missing outcomes and clustering, SEARCH-Youth increased viral suppression among adolescents and young adults with HIV by **10% (risk ratio = 1.10, 95% CI: 1.03, 1.16)**.

### Consequences for transparency and reproducibility

The process yields (1) a fully prespecified SAP whose analytic decisions can be critically evaluated, and (2) computing code for *all* candidate estimators, so that the simulations are an invaluable tool for debugging and catching issues (e.g. non-convergence from rare outcomes) before the real analysis; uploading simulation + analysis code and results to a repository (e.g. GitHub), with detailed explanations through a markup language, further improves reproducibility. The approach aligns with regulatory guidance permitting SAP updates based on a *blinded* review of the data (ref 6). The simulation may also reveal that it is "not feasible to reliably estimate" the statistical estimand; then one may have to return to the early steps of the Roadmap and modify the research question and the causal estimand (p. 798).

## Figures

This paper's display items are three tables (no figures):

- **Table 1** (p. 793) — *Overview of the Causal Roadmap for the Two Running Examples*: the 8 Roadmap steps applied side-by-side to the observational SGLT2/renal-disease study and the SEARCH-Youth cluster RCT (carries the causal estimand, statistical estimand, identifiability assumptions, and the two interpretation results).
- **Table 2** (p. 796) — *Overview of Simulation Setup and Results for the Two Running Examples*: statistical estimation problem, estimators compared, data-generating process, performance metrics & selection approach, and the resulting primary analysis for each example.
- **Table 3** (p. 797) — *Examples of Performance Metrics to Use in Simulations to Inform Real-data Analyses*: bias, variance, MSE, bias–variance ratio, variance-to-estimated-variance ratio, Oracle coverage, CI coverage, power, type-I error, each with its calculation (as printed, the row for power also says "the true null hypothesis is rejected"; the text on the same page defines power by "the false null hypothesis").

## Limitations

The authors enumerate five (Discussion):

1. The presentation focuses on **plasmode** simulations and does not cover alternatives that might be needed when the real data are unavailable or only partially available.
2. It emphasizes emulating the real data closely but does not discuss how to *assess the quality* of the emulation; simulated data "too close" to the truth can raise fears of data "snooping" (ref 69) — prespecification and code sharing can help alleviate these fears.
3. It does not cover practical implementation (varying simulation parameters, choosing the number of iterations, parallelization); the authors refer to Morris et al. (ref 23) for those.
4. The worked examples incorporate confounding, dependence, and missing data, but do not treat generalizability, transportability, or partial identification in detail (refs 71–75).
5. The presented process is two-step (simulate → implement the selected estimator); single-step alternatives such as auto-TMLE that dynamically evaluate and implement the optimal estimator are under development (refs 76–77).

## Connections

- [Dang et al. 2023 — A causal roadmap for generating high-quality real-world evidence](src-dang-2023-causal-roadmap.md) — **the foundational sibling companion**, cited here as ref 10. Dang et al. lay out the (7-step) Roadmap for RWE and the causal-gap formalism; this paper extends it with the simulation-for-estimator-selection layer at step 7. (Nance et al. also cite the semaglutide hybrid-design companion, Dang et al. *J Clin Transl Sci* 2023;7:e231, as ref 16.)
- [Hernán & Robins 2016 — Using big data to emulate a target trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) — named (ref 3) as a parallel formal framework (target trial emulation) alongside the Causal Roadmap.
- [Hernán et al. 2022 — Target trial emulation framework](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) — the TTE framework, which the paper names beside the Roadmap (citing ref 3, not this article).
- [Petersen et al. — Diagnosing and responding to violations in the positivity assumption](src-petersen-2010-positivity-assumption-violations.md) — cited (ref 45) for handling the practical positivity violations central to the observational example.
- [What If — Ch 13: Standardization and the parametric g-formula](src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md) — a contrast of the longitudinal g-formula is the observational example's statistical estimand.

## Common confusions

- **Estimand vs estimator vs estimate** (Disambiguation Dictionary) — the paper separates the first two: the Roadmap fixes the *statistical estimand* (what to estimate), but the *estimator* (how) is selected by simulation; candidates must all target the same estimand, or one risks comparing estimators of different (e.g. marginal vs conditional) targets.
- **Identification vs estimation** (Disambiguation Dictionary) — Roadmap steps 1–5 lead up to identification (causal effect → statistical estimand under assumptions); steps 6–7 are the statistical estimation problem and its solution. The paper is explicitly about the *estimation* half, starting from the statistical estimand that the earlier steps define.
- **Conditional vs marginal effect measure** (Disambiguation Dictionary) — the paper warns that, especially in hierarchical/clustered data, candidate estimators may inadvertently target marginal vs conditional effects; faithful candidate selection requires all candidates to estimate the same estimand.

## Quotes

> Here, we call for the use of simulations that realistically reflect the application, including key characteristics such as strong confounding and dependent or missing outcomes, to objectively compare candidate estimators and facilitate full specification of the statistical analysis plan. Such simulations are informed by the Causal Roadmap and conducted after data collection but prior to effect estimation. (Abstract)

> As a result, prespecification of the statistical analysis plan helps improve transparency and protect against ad hoc analyses, which can lead to a "fishing expedition" to find the most promising results and inflated type-I error rates. (p. 792)

> Altogether, our approach facilitates objective selection and implementation of the best analysis to answer our research question, while protecting research integrity by ensuring we remain blinded to the true causal effect. (Fostering Transparent and Reproducible Research, p. 798)

## Open Questions

- **Math-glyph fidelity.** The two estimands were reconstructed in canonical LaTeX from a PDF text layer that corrupts the overline/superscript notation: the observational causal risk difference $`E[Y^{\bar{a}=1,\bar{c}=0}(t)] - E[Y^{\bar{a}=0,\bar{c}=0}(t)]`$ and the trial prevalence-ratio estimand $`\Psi`$ with cluster-level endpoint $`Y^c = E[E(Y \mid \Delta=1, W, M)]`$. The confirming audit of 2026-06-16 compared both with Table 1 (p. 793) in the PDF visual layer, and they match.
- **`paradigm: hybrid` classification** — hedged (five-question mantra). The Targeted Learning / Causal Roadmap synthesis draws on Pearl-style causal models, Neyman–Rubin counterfactuals, and Robins-style longitudinal g-computation/TMLE; `hybrid` is the defensible label and matches the sibling [src-dang-2023-causal-roadmap](src-dang-2023-causal-roadmap.md), but it is an editorial classification, not a self-label in the paper.
- **`estimand` field omitted** — the methodology (simulation-based estimator selection) is estimand-agnostic; the two worked examples carry distinct estimands (a longitudinal risk difference and a cluster-level prevalence ratio, both average/marginal contrasts). Omission matches the sibling Dang et al. 2023 page and is consistent with the post-MVI (page 31+) RECOMMENDED-not-REQUIRED status.
- **"Associated with" in a causal interpretation.** Table 1's observational interpretation reads "was associated with a 5% … decrease," associational language inside an explicitly causal Roadmap analysis; transcribed verbatim (Tier-1 Q7), not upgraded to causal phrasing.

## Personal Notes

<!-- User-only zone. AI never reads or writes here. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-21 [hardening-sweep]: clean (0 confirmed; F1/F2/F3 finders clean + main-agent multi-year-cite spot-check = 0 hits; SGLT2 footnote-marker-fusion locus re-confirmed correct). (report _meta/audit-reports/2026-06-21-hardening-sweep-nance-2024.md)

</details>
