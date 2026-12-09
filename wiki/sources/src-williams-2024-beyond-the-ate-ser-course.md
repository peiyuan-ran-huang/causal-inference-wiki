---
title: "Beyond the Average Treatment Effect: estimating the causal effects of binary, categorical, continuous, and multivariate exposures in R (SER 2024 short course)"
type: source
tags:
  - causal-inference
  - MTP
  - LMTP
  - TMLE
  - SDR
  - ATE
  - IPSI
  - doubly-robust
  - super-learner
  - positivity
  - counterfactual
  - longitudinal
  - survival
  - continuous-exposure
  - machine-learning
  - methods-paper
created: 2026-06-25
last_updated: 2026-07-03
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-26
audited_by: opus-confirming-ci-audit-wf-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-26
sources:
  - williams2024beyondate
citation_key: williams2024beyondate
study_design: methods-paper
url: https://beyondtheate.com/
paradigm: hybrid
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-26 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-07-03, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://beyondtheate.com/)

# Beyond the Average Treatment Effect: estimating the causal effects of binary, categorical, continuous, and multivariate exposures in R (SER 2024 short course)

## TL;DR
A hands-on **methods short course** (Nicholas Williams, Kara E. Rudolph, Iván Díaz; first delivered at SER 2024, hosted at <https://beyondtheate.com/>) teaching how to define and estimate the causal effects of **categorical, continuous, and multivariate exposures** — not just binary ones — using **modified treatment policies (MTPs)** and the **`lmtp` R package**. MTPs are "hypothetical interventions where the post-intervention exposure is defined as a modification of the natural value of the exposure that can also depend on the unit's history," generalising the familiar **static** and **dynamic** interventions. The course works through (1) the causal model (NPSEM) and counterfactual notation; (2) a taxonomy of intervention/shift functions `d(aₜ, hₜ, εₜ)` — static, dynamic, additive/multiplicative shift, randomized, incremental propensity score interventions (IPSI), threshold; (3) identification of the MTP effect `θ = E[Y^{A^d}]` under **positivity** and **strong sequential exchangeability**; (4) four estimators — **sequential regression / g-computation**, **IPW (reweighted)**, **TMLE**, and the **sequentially doubly robust (SDR)** estimator — with the recommendation to use TMLE or SDR (which can incorporate machine learning while remaining √n-consistent) and to "never" use IPW or sequential regression; and (5) `lmtp` usage across point-treatment, longitudinal, survival (incl. competing risks), and multivariate-exposure settings.

## Background
The course's motivating premise is that "most papers we read in the methodological causal inference literature assume that the treatment or exposure variable is binary," a simplification adopted to make causal effects easy to define — yet "many exposures of interest in reality are not binary." The workshop therefore works with settings where the exposure `A` is **binary, categorical, multivariate, or continuous**, and presents a unified framework — **modified treatment policies (MTPs)** — for defining and estimating their effects. MTPs were "recently called" by that name and build on a lineage the course cites: Haneuse & Rotnitzky (2013, "Estimation of the Effect of Interventions That Modify the Received Treatment"), Muñoz & van der Laan (2012), Young, Hernán & Robins (2014), and Díaz, Williams, Hoffman & Schenck (2023, *JASA*, "Nonparametric Causal Effects Based on Longitudinal Modified Treatment Policies").

The workshop's stated **learning objectives** are to be able to (1) generalise static and dynamic interventions intuitively and using notation; (2) estimate the effect of a static or dynamic intervention with `lmtp` for point-treatment and longitudinal studies; (3) estimate the effect of an MTP on a continuous-valued exposure; and (4) estimate the effect of multivariate exposures. It "assumes the participant has a basic understanding of fundamental concepts in causal inference such as the concept of counterfactuals, and some experience with the R programming language."

**Instructors** (per the course's own *Instructors* page): **Nick Williams** — a PhD student in Biostatistics at the University of California, Berkeley and a Senior Data Analyst in Columbia University's Mailman School of Public Health, Department of Epidemiology, with interests in statistical computing tools for novel causal inference methods, and author/maintainer of multiple R packages; **Kara Rudolph** — an Assistant Professor of Epidemiology at Columbia University, Mailman School of Public Health, whose work develops and applies transportability and mediation methods for drug-use-disorder prevention and treatment; **Iván Díaz** — an Associate Professor of Biostatistics at New York University Grossman School of Medicine, working on non-parametric statistical methods for causal inference using machine learning (mediation, continuous exposures, longitudinal/survival data). (Katherine L. Hoffman, a frequent co-author and the source of several data-structure diagrams "Adapted from Hoffman et al., 2022," is **not** an instructor of this course.)

The site is a **living, multi-venue course**: its *Welcome* page lists deliveries at SER 2024 (Austin, TX), ACIC 2025 (Detroit, MI), SER 2025 (Boston, MA), LiDS 2025 (Brooklyn, NY), ACIC 2026 (Salt Lake City, UT), SER 2026 (Phoenix, AZ), and SLDS 2026 (Brooklyn, NY). This page records the SER-2024-keyed instance (`williams2024beyondate`); the static archive used here was captured 2026-06-25.

## Methods
This is an applied teaching resource (built with Quarto + webR), not an empirical study. Its methodological spine is the **causal roadmap** of Petersen & van der Laan (2014), an 8-step procedure: (1) specify the research question; (2) define the causal model; (3) using counterfactuals, define the causal effects of interest; (4) describe the observed data; (5) under clearly stated assumptions, identify the causal effect as a statistical estimand; (6) define the statistical estimation problem; (7) estimate the statistical estimand; (8) interpret results in the context of the research question and the causal/statistical assumptions. The course concentrates on steps 2 and 5 in its theory sections and steps 6–7 in its software sections.

**Causal model and notation.** Data `(L, A, Y)` (pre-treatment covariates/confounders `L`, treatment/exposure `A`, outcome `Y`) are assumed generated by a **Non-parametric Structural Equation Model (NPSEM)**: `L = f_L(U_L)`, `A = f_A(L, U_A)`, `Y = f_Y(A, L, U_Y)`, with the structural functions `f` fixed but likely unknown and `U` a vector of exogenous unmeasured variables. **Counterfactuals** are "random variables that would have been observed, possibly contrary to fact, in an alternative world." The course generalises the usual deterministic interventions: a **shift function** `d(A, L)` (more generally `d(aₜ, hₜ, εₜ)`) "takes a natural treatment value `A` and a covariate profile `L` and returns a new value of treatment"; the counterfactual outcome under it is written `Y^{A^d}`. Because we can never observe the alternative world, this is "the fundamental problem of causal inference." The longitudinal notation adds time index `t` (up to `τ`), history `H_t = (Ā_{t-1}, L̄_t)`, time-varying confounders `L_t`, treatments `A_t`, censoring/observation indicators `C_t`, and an optional randomizer.

**Intervention/shift-function taxonomy.** The course builds up from simple to complex:
- **Static** — `d` always returns the same value regardless of input (e.g., `d₁ = 1`, `d₀ = 0`). Contrasting `E[Y^{A^{d₁}}] − E[Y^{A^{d₀}}] = E[Y^{A=1} − Y^{A=0}]` recovers the **average (comparative) treatment effect (ATE)**.
- **Dynamic treatment regime** — `d` depends only on the history `H_t` (e.g., "treat if age > 50"; a BUP-NX dose-increase rule keyed to prior-week opioid use, after Rudolph, Williams et al. 2022).
- **Modified treatment policy (MTP)** — `d` may also depend on the **natural value** of treatment `A_t`. Introduced to solve two problems with "treat-everyone" static/dynamic interventions: (1) such interventions "may be inconceivable" (e.g., setting all surgeries to a fixed duration), and (2) they "may induce positivity violations." Sub-types: **additive shift** (`aₜ + δ` when feasible — e.g., Díaz et al. 2023 increasing the P/F ratio by 50 units among acute-respiratory-failure patients with P/F < 300); **multiplicative shift** (`aₜ × δ` — e.g., Nugent & Balzer 2023 decreasing mobile-device density at commercial locations by 25%, `× 0.75`); **randomized interventions**; and **incremental propensity score interventions (IPSI)** based on the risk ratio (shifting the conditional probability of treatment — e.g., `ipsi(2)` doubles, `ipsi(0.5)` halves, the likelihood of treatment; Kennedy 2019; Wen et al. 2023 PrEP-uptake example). The course notes that **odds-ratio-scale** IPSIs "should not be estimated with `lmtp`," whereas risk-ratio IPSIs can.

**The four estimators** (see `## Results` for the consolidated property table). The MTP effect can be estimated by (1) a **sequential regression / g-computation / iterative conditional expectation (ICE)** plug-in; (2) **IPW** (more accurately a "reweighted" estimator) built on the estimated **density ratio**; (3) **TMLE** (targeted minimum-loss based estimation); and (4) the **SDR** (sequentially doubly robust) estimator. Estimators (2)–(4) rely on the **density ratio** `rₜ(aₜ, hₜ) = g^d_t(aₜ|hₜ) / gₜ(aₜ|hₜ)` — the ratio of the post-intervention to the observed treatment density, which the course calls the **intervention mechanism** — estimated by a **classification trick** on an augmented `2n` dataset (fully automated and hidden from the user inside `lmtp`). TMLE and SDR are constructed from the **efficient influence function (EIF)**, which "characterizes the asymptotic behavior of all regular and efficient estimators" and the "first-order bias of plug-in estimators." The EIF construction requires `A` discrete, or (if continuous) `d` **piecewise smooth invertible** (threshold interventions are explicitly *not* piecewise smooth invertible), and that `d` not depend on the observed distribution `P` (the reason odds-ratio IPSIs are excluded).

**The `lmtp` package** (software companion to Díaz et al. 2023; Williams & Díaz 2023, *Observational Studies*) "could be your default package for conducting causal analyses in R." It fills gaps the course identifies in existing software: `ipw` and `gfoRmula` require "unrealistic parametric assumptions," and `ltmle`/`survtmle` are doubly robust but "do not support continuous valued exposures, multiple exposures, interventions that depend on the natural value of the exposure, or stochastic interventions." Usage conventions: data in **wide** format (one column per variable per time point; `data.frame` or `tibble`, **not** `data.table`); shift policies passed via the `shift` (a two-argument function) or `shifted` (a pre-modified dataset) argument; key arguments `trt`, `cens`, `baseline`, `time_vary`, `outcome`, `outcome_type` (`"continuous"`/`"binomial"`/`"survival"`), `mtp = TRUE` for modified treatment policies, `id` for clustering, `compete` for competing risks; nuisance parameters estimated with the **super learner** ensemble (`SuperLearner` package) via `learners_trt`/`learners_outcome`, with the treatment/exposure mechanism always estimated by **classification**; **cross-fitting** automated (citing Chernozhukov et al. 2018, Díaz 2020, Zivich & Breskin 2021). Estimates are returned as `ife` objects (the `ife` package, an S7 influence-function class) that support arithmetic for automatic standard errors and confidence intervals; `lmtp_contrast()` produces the ATE, causal risk ratio (`type = "rr"`), and causal odds ratio (`type = "or"`).

## Identification
The MTP estimand is the **mean counterfactual outcome under the intervention**, `θ = E[Y^{A^d}]`, "agnostic to the type of outcome" (mean for continuous `Y`; population proportion for dichotomous `Y`; cumulative incidence for time-to-event `Y`). It is identified from observed data under two identification assumptions (with **consistency** invoked in the proof and in the course's manuscript template):

1. **Positivity** — "If `(aₜ, hₜ) ∈ supp{Aₜ, Hₜ}` then `d(aₜ, hₜ) ∈ supp{Aₜ, Hₜ}` for `t ∈ {1, …, τ}`." Informally: if there is a unit with observed treatment value `aₜ` and covariates `hₜ`, there must also be a unit with the **shifted** treatment value `d(aₜ, hₜ)` and the same covariates `hₜ`. (This MTP-tailored positivity is precisely why MTPs avoid the positivity violations that "treat-everyone" static interventions can induce.)
2. **Strong sequential exchangeability** — "All the common causes of `Aₜ` and `(Lₛ, Aₛ, Y)` are measured and contained in `Hₜ` for all `s ∈ {t+1, …, τ}`." Informally: for all times `t`, the history `Hₜ` "contains sufficient variables to adjust for confounding of `Aₜ` and any subsequent variables, including future treatment."

Under these assumptions, "the distribution of the natural value of treatment at time `t` is equal to the distribution of the observed value of treatment at time `t` conditional on the observed history," and `θ` is identified by the **iterated conditional expectation (g-computation) formula**: set `m_{τ+1} = Y`; for `t = τ, …, 1` recursively define `mₜ(aₜ, hₜ) = E[m_{t+1}(A_{t+1}, H_{t+1}) | Aₜ = aₜ, Hₜ = hₜ]` evaluated at the shifted treatment `A^d_t = d(Aₜ, Hₜ)`; then `θ = E[m₁(A^d_1, L₁)]`. The course gives a full longitudinal proof (for `τ = 2`) using the law of total expectation, strong sequential exchangeability, and consistency. An equivalent **reweighting** identification underlies the IPW estimator: `θ = E[{∏_{t=1}^{τ} rₜ(aₜ, hₜ)} Y]`, with `rₜ` the density-ratio/intervention-mechanism above.

For **survival with competing risks**, the course notes that "treating competing risks as censoring events involves estimating the effect of an intervention that eliminates the competing event," and that "the identification assumptions for this intervention are stronger than [an] intervention that doesn't consider eliminating the competing event"; treating the competing event as a competing risk (via `lmtp`'s `compete` argument) instead targets **cumulative incidence effects**, interpreted as "the total effect of treatment operating through pathways that include the competing events" (citing Young, Stensrud, Tchetgen Tchetgen & Hernán 2020).

## Results
Because the course is built with **webR** (in-browser R), most of the live estimator output renders as "Loading…" in the static archive, so the actual point estimates and confidence intervals for the worked examples are **not** captured (see `## Limitations`). What the source states directly are the **data structures / designs** of the teaching datasets, the two numeric values quoted below, and the **estimator-property comparison** that drives the course's recommendations.

**Estimator properties (consolidated from the course's per-estimator "Pros/Cons" tables and its "Summary of estimator properties" Table 1).** The static archive's check-mark glyphs in the summary grid did not survive text extraction, so the ✓/✗ pattern below is reconstructed from the course's explicit prose statements (flagged in `## __ingest_review`):

| Property | Sequential regression / G-computation | IPW (reweighted) | TMLE | SDR |
|---|---|---|---|---|
| Uses outcome regression | ✓ | ✗ | ✓ | ✓ |
| Uses the propensity score / density ratio | ✗ | ✓ | ✓ | ✓ |
| Substitution estimator (estimate stays in valid range) | ✓ | ✗ | ✓ | ✗ |
| Valid inference with machine learning | ✗ | ✗ | ✓ | ✓ |
| τ+1 doubly robust | ✗ | ✗ | ✓ | ✓ |
| Sequentially doubly robust | ✗ | ✗ | ✗ | ✓ |

The course's per-estimator cons stated verbatim: g-computation and IPW require "correct estimation of all regressions" for consistency and "pre-specified parametric models" for valid uncertainty quantification; TMLE is "not sequentially doubly-robust"; SDR is "not a substitution estimator," so it "could produce a point estimate outside the valid range of the outcome." Definitions distinguished: an estimator is **doubly robust** (single time point) if consistent when "either the outcome model is consistently estimated or the treatment (and censoring) model(s) are consistently estimated"; **τ+1 doubly robust** if, for some time `s`, all outcome regressions for `t > s` and all intervention mechanisms for `t ≤ s` are consistent; **sequentially doubly robust** (a.k.a. `2^τ`-multiply robust) if consistent whenever, at every time, **either** the outcome **or** the intervention mechanism is consistent. **Rate** double robustness (distinct from doubly robust *consistency*) means the estimator error is the product of the two nuisance-estimation errors, so it "can be small in cases where both models are wrong."

**Recommendations (verbatim force preserved).** "In general we never recommend using the IPW or sequential regression estimator," because both "require the use of correctly pre-specified parametric models for valid statistical inference." TMLE and SDR "are both doubly or sequentially doubly robust and can be used with machine-learning algorithms while remaining √n-consistent under reasonable assumptions." Choosing between them: "If treatment is not time-varying, use the TMLE"; "If treatment is time-varying and the parameter `θ` has clear bounds, such as probabilities, beware of the SDR estimator. Use TMLE preferably" (because SDR, not being a substitution estimator, may leave the valid range).

**Teaching datasets / worked examples (designs as stated):**
- **Synthetic COVID RCT** (`covid`): `n = 1000` patients from a hypothetical clinical trial for a treatment to decrease intubation and death, based on a database of "over 1,500 patients hospitalized at Weill Cornell Medicine New York Presbyterian Hospital prior to 15 May 2020 with COVID-19 confirmed through PCR." A hypothetical treatment `A` is randomly assigned per observation with probability **0.5**; the outcome `event` is "intubation or death by 15-days post-hospitalization"; "Treatment is associated with increased survival." Used for the static-intervention ATE example; the result is reported only qualitatively — "we've estimated the treatment as being associated with decreased intubation or death."
- **Simulated BMI two-stage RCT** (`bmi`, from the `DynTxRegime` package): a two-stage trial of meal-replacement (`MR`) shakes vs a calorie-deficit (`CD`) diet on adolescent obesity; primary outcome BMI at 12 months; "There is no censoring." Used for the dynamic-treatment-regime example.
- **Synthetic neighbourhood community-violence MTP** (`crime`; simulated by Chris Dharma): effect of decreasing community violence (a "highly endogenous exposure") on preterm birth. Stated result: "under a hypothetical intervention that reduces neighborhood violence by 50%, preterm birth would decrease by **approximately 4 percentage points**."
- **Time-varying survival** (`intubation`; synthetic version of Hoffman et al. 2024): effect of "preventing invasive mechanical ventilation (IMV) on mortality among patients hospitalized with COVID-19 in New York City during the first COVID-19 wave." `n = 2000`, followed for `τ = 14` days, with 10 baseline confounders and 4 time-varying confounders; outcome is "an indicator for death on day `t`"; loss-to-follow-up arises from hospital discharge or transfer. Treatment is a 3-level categorical (`0` no supplemental oxygen; `1` non-IMV supplemental oxygen support; `2` IMV); the intervention assigns non-IMV supplemental oxygen to those naturally observed receiving IMV. Also re-analysed treating discharge/transfer as a **competing risk** (cumulative incidence effect).
- **Multivariate exposures / NIEHS mixtures** (`mixtures`; simulated data from the 2015 NIEHS Mixtures Workshop): `n = 500`, "intended to replicate a prospective cohort study," with 7 log-normally distributed correlated exposures `X1`–`X7`, a single continuous outcome `Y`, and one binary confounder `Z`; "no missing covariate data, no measurement error, and no censoring." Only `X1, X2, X4, X5, X7` have an effect; `X1, X2, X7` are positively and `X4, X5` negatively associated with the outcome. Used for a simultaneous-intervention MTP on all 7 exposures.
- **Pedagogical toy example.** For a 2-time-point simulated example with the randomized intervention `d(aₜ, εₜ) = 0 if εₜ < 0.5 and aₜ = 1, else aₜ`, "the true value under this intervention is approximately **−0.37**" — used to check the hand-coded identification and estimation steps.

## Limitations
- **Static-archive / webR capture limitation** (archive-level, not a course claim): the course's interactive in-browser R cells are powered by **webR**, which renders live-executed cell output as "Loading…" in any static print. Consequently the **numeric estimator output (point estimates, standard errors, confidence intervals, survival plots, histograms) is not captured** in this archived snapshot. The authored prose, displayed code, and static figures *are* captured. To run the code live or recover the numeric results, use the live site (<https://beyondtheate.com/>) or the source repository (<https://github.com/nt-williams/lmtp-workshop>).
- **Course-stated methodological caveats:** the IPW and sequential-regression estimators are **not recommended** (they require correctly pre-specified parametric models for valid inference); the sequential-regression adjustment set "can become large very quickly" (the course's example: with 3 covariates measured at each of 10 time points, "the number of covariates in the regression of Y is 33"); the **SDR** estimator is **not a substitution estimator** and can return estimates outside the valid outcome range, so for bounded time-varying outcomes TMLE is preferred; the **EIF**-based (TMLE/SDR) methods require `A` discrete or `d` piecewise smooth invertible (excluding **threshold** interventions) and `d` independent of `P` (excluding **odds-ratio** IPSIs, though risk-ratio IPSIs are allowed); for **competing risks**, the identification assumptions for an intervention that eliminates the competing event are "stronger" than otherwise.
- **Scope:** the workshop "assumes the participant has a basic understanding of fundamental concepts in causal inference such as the concept of counterfactuals, and some experience with the R programming language" — it is a teaching resource, not a primary methods paper (those are the cited Díaz et al. 2023 and Williams & Díaz 2023).

## Connections
- **LMTP cluster (this batch).** This page is the workshop/applied-tutorial node of a cluster of LMTP / modified-treatment-policy sources ingested together in this batch (the Díaz–Williams–Rudolph methodology). The shared methodological anchors are Díaz, Williams, Hoffman & Schenck (2023, *JASA*) and Williams & Díaz (2023, *Observational Studies*); the sibling source pages in this batch cover the underlying methods papers and related applications. (Exact sibling page slugs are resolved by the orchestrator in `wiki/index.md`; not hard-linked here to avoid guessing filenames.)
- modified-treatment-policies (uses) · lmtp (uses) — the central framework and its software implementation. *(forward-refs ⚠ MVI-advisory; pages not yet built.)*
- targeted-maximum-likelihood-estimation (uses) · sequentially-doubly-robust-estimator (uses) · g-computation (uses) · inverse-probability-weighting (uses) — the four estimators the course compares. *(forward-refs ⚠ MVI-advisory.)*
- incremental-propensity-score-intervention (uses) · dynamic-treatment-regime (uses) — special cases of the general shift-function family. *(forward-refs ⚠ MVI-advisory.)*
- [positivity](../assumptions/positivity.md) (assumes) · [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) · [consistency](../assumptions/consistency.md) (assumes) — the identifying assumptions (the course's "strong sequential exchangeability" is the longitudinal form of conditional exchangeability).
- efficient-influence-function (depends-on) · super-learner (depends-on) · cross-fitting (depends-on) · counterfactual — the semiparametric machinery and conceptual substrate. *(forward-refs ⚠ MVI-advisory.)*
- ate — the ATE is the static-intervention special case the course explicitly recovers, en route to going "beyond" it. *(forward-ref ⚠ MVI-advisory.)*

## Common confusions
- **Estimand vs Estimator vs Estimate** (Disambiguation Dictionary) — the course is organised precisely around this distinction: it first **defines a single causal estimand** `θ = E[Y^{A^d}]` (the MTP effect), then presents **four different estimators** (g-computation, IPW, TMLE, SDR) that all target that same estimand, each producing a numerical **estimate** in a given sample. The pedagogical message — "never use IPW or sequential regression," "use TMLE or SDR" — is a statement about *estimators*, not about the estimand, exactly the three-way object distinction (Hernán-Robins 2020 Ch 10 §10.1) this row guards.
- **Identification vs Estimation** (Disambiguation Dictionary) — the course's structure mirrors this stage distinction directly: the Petersen–van der Laan causal roadmap separates **identification** (step 5: writing `θ` as a function of the observed-data distribution under positivity + sequential exchangeability + consistency — a property of the model and assumptions) from **estimation** (steps 6–7: recovering the identified estimand from a finite sample, where the bias/variance trade-offs and the doubly-robust estimator choice live). The same MTP effect can be identified yet estimated well or badly depending on the estimator and sample.
- **Conditional exchangeability vs No unmeasured confounding** (Disambiguation Dictionary) — the course's manuscript template glosses its key assumption as "conditional exchangeability, meaning that there is no unobserved/unmeasured confounding of the relationship between the set of treatments and outcome conditional on covariates," and its theory section names the longitudinal version "strong sequential exchangeability." These are the potential-outcomes/Hernán-Robins names for what the Rubin tradition calls no unmeasured confounding — operationally equivalent labels rather than distinct assumptions.

## Quotes
*Locators are the course's named web-page sections (this is a webR-built course site without stable PDF page numbers); each quote is reproduced verbatim from the archived section text.*

> "MTPs are hypothetical interventions where the post-intervention exposure is defined as a modification of the natural value of the exposure that can also depend on the unit's history." (*Welcome* section)

> "Unfortunately, we are never able to collect data from this alternative world. This is called the fundamental problem of causal inference." (*The Causal Model and Notation* section)

> "An intervention characterized by a hypothetical world where the natural value of treatment is modified is called a modified treatment policy." (*Defining General, Hypothetical Interventions* section)

> "In general we never recommend using the IPW or sequential regression estimator." (*Estimators* section)

> "lmtp could be your default package for conducting causal analyses in R!" (*The lmtp package* section)

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

## Open Questions
- The static archive does not capture the **numeric results** (point estimates / CIs / survival curves) of any worked example except the neighbourhood-violence figure (~4 percentage points) and the toy true value (≈ −0.37); reproducing the rest requires running the live site or the `nt-williams/lmtp-workshop` repo.
- The course flags but does not develop the **odds-ratio IPSI** exclusion (these "should not be estimated with `lmtp`" because the shift depends on `P`) — a methodological boundary worth a dedicated note if an odds-ratio-scale intervention is ever of interest.
- Practical estimator choice for **bounded, time-varying outcomes** ("beware of the SDR estimator … use TMLE preferably") is given as a heuristic; the trade-off between SDR's stronger robustness and TMLE's substitution (range-respecting) property could be expanded.
- **Vault TODO:** build out the LMTP-cluster method/assumption/concept pages this source anchors (modified treatment policies, `lmtp`, TMLE, SDR, IPSI, the density-ratio/intervention-mechanism, super learner, EIF, cross-fitting), and cross-link them to the sibling batch sources once their slugs are settled in `index.md`.

<details>
<summary>Maintenance history</summary>

- 2026-07-03 — [cross-verify / web-resource] Item-3 live-web fidelity check (Fable5 engagement plan §4 W2 web-resource deferral; this source has no C: PDF, so it is verified against the live site rather than the codex text gate). 1 CONFIRMED fact fix: the `## Background` venue→city list was systematically **off by one** — each city was shifted down one venue and the true SLDS-2026 city was dropped. Corrected against the live source (`beyondtheate.com` *Welcome* page, WebFetch 2026-07-03): SER 2024 → Austin TX · ACIC 2025 → Detroit MI · SER 2025 → Boston MA · LiDS 2025 → Brooklyn NY · ACIC 2026 → Salt Lake City UT · SER 2026 → Phoenix AZ · SLDS 2026 → Brooklyn NY. (The source misspells the last city as "Pheonix"; the page paraphrases rather than quotes, so the correct "Phoenix" is kept.) City-attribution change → beyond-cosmetic; `last_updated`→2026-07-03. Page stays `ai-verified` (ADR-0006: flagged, not demoted); queued stale-reverify. Report `_meta/audit-reports/` not applicable (live-web check; disposition recorded here + in `wiki/log.md`).

</details>

