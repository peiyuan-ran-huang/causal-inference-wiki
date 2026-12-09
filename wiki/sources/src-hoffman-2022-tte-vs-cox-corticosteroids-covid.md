---
title: "Comparison of a target trial emulation framework vs Cox regression to estimate the association of corticosteroids with COVID-19 mortality"
type: source
tags:
  - causal-inference
  - TTE
  - target-trial-emulation
  - observational
  - confounding
  - time-varying-confounding
  - g-formula
  - doubly-robust
  - per-protocol
  - immortal-time-bias
  - Cox-regression
  - COVID-19
  - corticosteroids
  - LMTP
  - machine-learning
  - pharmacoepidemiology
created: 2026-06-25
last_updated: 2026-06-26
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-26
audited_by: opus-confirming-ci-audit-wf-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-26
sources:
  - hoffman2022comparisontargettrial
citation_key: hoffman2022comparisontargettrial
study_design: TTE
doi: 10.1001/jamanetworkopen.2022.34425
paradigm: Robins
estimand: per-protocol
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-26 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1001/jamanetworkopen.2022.34425](https://doi.org/10.1001/jamanetworkopen.2022.34425)

# Comparison of a target trial emulation framework vs Cox regression to estimate the association of corticosteroids with COVID-19 mortality

## TL;DR
An **applied methods demonstration** (Hoffman, Díaz et al.; *JAMA Network Open* 2022) using a single retrospective EHR cohort of **3298** hospitalized COVID-19 patients (NewYork–Presbyterian Hospital, March–May 2020) to contrast a **"question-first" target trial emulation (TTE)** — combining a Hernán-Robins target-trial protocol with **doubly robust, machine-learning–based estimation** (a sequentially doubly robust [SDR] estimator of a longitudinal g-formula) — against multiple **"model-first" Cox regression** specifications. The TTE estimated that a corticosteroids-if-severely-hypoxic regimen would **reduce 28-day mortality from 32.2% (95% CI, 30.9%-33.5%) to 25.7% (95% CI, 24.5%-26.9%)**, a rate difference of **6.5% (95% CI, 5.7%-7.4%)** — equivalent to an OR of **0.73 (95% CI, 0.68-0.74)**, **qualitatively the same** as the WHO RCT-meta-analysis benchmark **OR 0.66 (95% CI, 0.53-0.82)**. In contrast, ten Cox specifications on the *same data* ranged from **HR 0.50 (95% CI, 0.41-0.62) to 1.08 (95% CI, 0.80-1.47)**, mostly non-significant; the only significant "protective" Cox models (A, F, I) were those the authors attribute to **immortal time bias** from undefined/extended treatment windows. The take-home: observational data **can** recover RCT-like answers, but only with design and estimation principles "different from the current standard in clinical research."

## Background
Observational databases are valuable when RCTs are infeasible, but the correctness of the conclusions "hinges on the careful consideration of study design principles and choice of estimation methods." The paper frames a contrast between two workflows:

- **Model-first** (the "traditional" clinical-research default): faced with a time-to-event outcome, researchers "automatically fit a Cox regression model" and read its coefficients as the answer. The authors enumerate five problems this induces: (1) regression coefficients "often do not represent quantities of primary scientific interest or well-defined effects"; (2) modelling assumptions such as proportional hazards "are rarely correct in medical research, since hazards cannot be proportional when a treatment effect changes over time"; (3) regression models "cannot correctly handle time-dependent feedback among confounders, treatment, and the outcome"; (4) a tendency to interpret every coefficient — the **table 2 fallacy**; and (5) failure to account for the variance induced during model selection, "leading to incorrect statistical conclusions."
- **Question-first** (TTE / the "roadmap for causal inference"): begin by defining a hypothetical **target trial** and a **target of inference (estimand)** that answers the scientific question, then "select an estimation technique that mitigates model misspecification biases."

The case study is deliberately chosen as a **natural experiment**: NYPH in Spring 2020, **before** the RECOVERY trial's preliminary results (June 2020) established corticosteroid efficacy and changed practice. Lack of clinical guidance produced "high variability ... in the administration and timing of corticosteroids," which "aids in the estimation of treatment effects by yielding data sets with adequate natural experimentation" while complicating analysis. The TTE results are benchmarked against the WHO RCT meta-analysis (7 RCTs; ref 15).

## Methods
A retrospective cohort study (STROBE-reporting), designed in April 2020 *prior to* corticosteroid RCT results. The target trial is specified along the **Hernán-Robins 7-component protocol**:

- **Eligibility criteria** — Adult patients with SARS-CoV-2 infection (confirmed by RT-PCR on nasopharyngeal swab) admitted to NYPH's Cornell, Lower Manhattan, or Queens locations. Tests were obtained at hospital admission, "ie, at the same time of eligibility and time zero." **Excluded**: chronic corticosteroid use prior to hospitalization, or transfer in from an outside hospital. Of 3737 unique admitted adults, **165 excluded** (outside-hospital transfer) and **274 excluded** (chronic corticosteroid use), leaving **3298** (eAppendix §1).
- **Treatment strategies** — Two regimens to which patients "would be randomized on their first day of hospitalization": (a) standard of care **without** corticosteroids; vs (b) standard of care **plus** corticosteroids "to be administered if and when criteria for severe hypoxia were met." The corticosteroid arm is a **dynamic regimen**: a minimum of **0.5 mg/kg methylprednisolone equivalent per 24-hour period for 6 days** (prednisone, prednisolone, methylprednisolone, hydrocortisone, or dexamethasone, at attending discretion). **Severe hypoxia** = initiation of high-flow nasal cannula, venturi-mask, noninvasive or invasive mechanical ventilation, OR oxygen saturation < 93% after 6 L supplemental oxygen via nasal cannula.
- **Assignment procedure** — In the hypothetical trial, randomization at first day of hospitalization. In the **emulation**, treatment was not randomized but "depended on physiological characteristics of each patient"; confounding is addressed "by adjustment for confounders during analysis."
- **Follow-up period** — 28 days from hospitalization; patients lost to follow-up "by discharge or transfer to an external hospital system."
- **Outcome** — 28-day mortality from time of randomization.
- **Causal contrast (estimand)** — "the 28-day mortality rate **difference** comparing actual receipt of the 2 treatment regimens (ie, **the per-protocol analysis**)." The eMethods (§1) explicitly choose **per-protocol over intention-to-treat**: ITT "is rarely possible to emulate ... using observational data," and the per-protocol effect ("the difference in patients who actually follow each of the regimes of interest") is targeted by accounting for baseline and time-dependent confounders of adherence.
- **Analysis plan** — Under perfect adherence and no loss to follow-up, the contrast is the difference in outcome proportions. With observed loss to follow-up, the estimand is "identifiable by a longitudinal **g-computation formula**" under conditional randomization. Primary estimation used a **sequentially doubly robust (SDR)** estimator with a **dynamic intervention, time-varying confounders, and a time-to-event outcome**, fitting both treatment and outcome regressions via an **ensemble super learner** (candidate learners: MARS, BART, penalized linear regression [Ridge, Elastic Net, LASSO], and an intercept-only mean model). The authors used **10-fold cross-validation** on the super learner and **10-fold cross-fitting** on the SDR estimator, assuming day-*t* outcomes depend only on baseline confounders and time-varying covariates from the previous two days. Software: **R 4.0.3** with the **lmtp** package (eMethods §10).

**Model-first comparator.** For contrast, the authors replicated study designs "common in" a COVID-19 corticosteroids meta-analysis (Ebrahimi Chaharom et al.) on the same data: nine **point-treatment Cox models** (A–I), differing by the exposure window (anytime / ≤ 1 day / ≤ 5 days after hypoxia) and by how patients who died in the window, who were treated before hypoxia, or who were treated after the window are excluded or censored; plus one **time-varying Cox model** (J). Point-treatment estimates "apply only to the hypoxic population," whereas the TTE estimate applies "to the population of hospitalized patients" — they are not the same estimand.

## Identification
The g-formula identification rests on a **sequential no-unmeasured-confounding** assumption: "Under the assumption that treatment and loss to follow-up each day were randomized conditional on the baseline and time-dependent confounders, this estimand is identifiable by a longitudinal g-computation formula." The authors emphasize that "**conditional randomization is a key assumption without which the target emulation may fail**." Equivalently (eMethods §6): "treatment and loss-to-follow-up are independent of the counterfactual outcome at every time point conditional on measured confounders."

Confounders were chosen by a team of pulmonologists, intensivists, and microbiologists. **Baseline confounders** (in L0): age, sex, race, ethnicity, BMI, comorbidities (coronary artery disease, cerebral vascular event, hypertension, diabetes, cirrhosis, COPD, active cancer, asthma, interstitial lung disease, chronic kidney disease, immunosuppression, HIV, home oxygen use), mode of respiratory support within 3 hours of admission, and hospital admission location. **Time-dependent confounders** (L1...L27): vital signs, laboratory results (e.g., serum urea nitrogen–creatinine ratio, creatinine, D-dimers, C-reactive protein, arterial blood gases), mode of respiratory support, and cotreatments (vasopressors, diuretics, ACE inhibitors/ARBs, hydroxychloroquine, tocilizumab). Critically, the **measurement process itself** ("whether a clinician decided to measure these variables") was treated as an informative confounder, handled via missingness indicators. Figure 2 of the paper is an illustrative DAG over (L_t, A_t, Y_t).

The authors note the g-formula "is not the only possible identification strategy"; alternatives they did **not** use (eMethods §6) include "double negative controls, identification of bounds, sensitivity analyses, or front-door criterion." Benchmarking against the WHO RCTs additionally requires **transportability** assumptions that are "not exact" (eMethods §7) — differences in corticosteroid type, race/comorbidity distributions, and study location (RECOVERY in the UK vs NYC).

## Results
**Cohort.** All **3298** patients (median [IQR] age, **65 [53-77]** years; **1970 [60%]** men) were analyzed. **1690** reached severe hypoxia; **423** received corticosteroids at any point during follow-up; **699** died before 28 days.

**Target trial emulation (the headline contrast).** The estimated 28-day mortality rate was **32.2% (95% CI, 30.9%-33.5%)** under the **no-corticosteroids** regimen and **25.7% (95% CI, 24.5%-26.9%)** under the **corticosteroids** regimen — an estimated mortality reduction of **6.5% (95% CI, 5.7%-7.4%)** "if this policy had been implemented." In the Discussion this is reported as "equivalent to an OR of **0.73 (95% CI, 0.68-0.74)**, which is qualitatively the same as the WHO's OR estimate of **0.66 (95% CI, 0.53-0.82)**." Two sensitivity analyses yielded near-identical results: removing co-treatments as confounders → **6.3% (5.4-7.2)** reduction; MICE multiple imputation → **6.5% (5.7-7.3)** reduction.

**Model-first (Cox) comparators (the same data, ten specifications).** Among patients meeting severe hypoxia criteria, 72 received corticosteroids within 1 day of hypoxia and 191 within 5 days; 18 died within 1 day of hypoxia without corticosteroids and 451 died within 5 days without corticosteroids. The HR estimates ranged **from 0.50 (95% CI, 0.41-0.62) to 1.08 (95% CI, 0.80-1.47)** and "range in size and direction":

| Model | Exposure window & handling (Table 1) | HR (95% CI) | P value |
|---|---|---|---|
| A | Anytime during hospitalization; all included | 0.50 (0.41-0.62) | <.001 |
| B | ≤ 1 d after hypoxia; all included | 0.95 (0.66-1.37) | .78 |
| C | ≤ 1 d; died-in-window excluded; later-treated → control | 0.92 (0.63-1.33) | .65 |
| D | ≤ 1 d; died-in-window & pre-hypoxia-treated excluded; later-treated → control | 0.89 (0.56-1.41) | .61 |
| E | ≤ 1 d; pre-hypoxia-treated excluded; later-treated censored at receipt | 0.66 (0.41-1.04) | .07 |
| F | ≤ 5 d after hypoxia; all included | 0.77 (0.60-0.99) | .045 |
| G | ≤ 5 d; died-in-window excluded; later-treated → control | 1.05 (0.77-1.45) | .75 |
| H | ≤ 5 d; died-in-window & pre-hypoxia-treated excluded; later-treated → control | 1.04 (0.75-1.45) | .80 |
| I | ≤ 5 d; died-in-window & pre-hypoxia-treated excluded; later-treated censored at receipt | 0.63 (0.48-0.83) | <.001 |
| J | Time-varying covariate from hospitalization (time-varying Cox) | 1.08 (0.80-1.47) | .60 |

*(Models A–J are Table 1 designs; HR/CI/P values are from the Figure 3 forest plot. Models B–H, J were mostly non-significant in either direction; only A, F, and I reached a significant "protective" association.)*

"Most model-first approaches could not recover the RCT benchmark using the same data source." This aligns with other corticosteroid research: the Ebrahimi Chaharom et al. meta-analysis (>18 000 patients) "found no overall association of corticosteroid use with mortality (OR, 1.12 [95% CI, 0.83-1.50])." The authors attribute the three significant-protective Cox models specifically to bias: "the study designs that found a statistically significant protective association of corticosteroids had extreme **immortal time bias** through undefined or extended treatment time windows (models A, F, and I)." Point-treatment designs are additionally "subject to **collider bias** by subsetting to patients who are severely ill," and "while the time-varying Cox approach does not have the same time-alignment biases as the point-treatment design, it cannot properly account for time-dependent confounders."

## Limitations
The authors state four limitations (verbatim structure):

1. The Spring-2020 time frame, "ideal for natural experimentation," nonetheless "includes surge conditions and rapidly changing clinical practice, challenging the assumptions needed for transportability and benchmarking."
2. "We cannot rule out **unmeasured confounding** in the treatment, censoring, or outcome mechanisms"; different discharge pathways (home, nursing home) "may be associated with unmeasured patient characteristics and lead to very different outcomes."
3. "We did not have the data to look at individual corticosteroid types, making comparisons to a specific RCT impossible."
4. "The binning of our data into 24-hour intervals may induce issues related to the correct time-ordering of events."

## Connections
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) (uses) — the target trial **framework** this paper applies (the case cites Hernán & Robins 2016 *Using big data to emulate a target trial*, ref 11, as its TTE source).
- [src-pearce-2023-tte-gold-standard-observational-studies](src-pearce-2023-tte-gold-standard-observational-studies.md) (contradicts) — the **critical counterpoint**: Pearce & Vandenbroucke argue TTE is *not* a universal gold standard because confounding may stay intractable. This Hoffman paper is the **proponent-side worked example** — a successful TTE that recovers an RCT benchmark — and so reads as the optimistic mirror image of Pearce's caution (both agree confounding is the binding constraint; they disagree on how often a TTE plus modern estimation can resolve it).
- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) — confounding, the bias addressed by adjustment here.
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) (uses) — immortal time bias and collider-by-severe-illness as selection/time-alignment problems in the point-treatment Cox designs.
- g-formula (uses) · doubly-robust-estimation (uses) · longitudinal-modified-treatment-policy (uses) — *forward-refs* (⚠ MVI-advisory; analytic buckets not yet populated): the longitudinal g-computation identification + SDR/super-learner (lmtp) estimation engine.
- time-varying-confounding (assumes) · [per-protocol](../estimands/per-protocol.md) · [immortal-time-bias](../pitfalls/immortal-time-bias.md) (contradicts) · table-2-fallacy · cox-proportional-hazards (contradicts) — *forward-refs* (⚠ MVI-advisory): the assumption, estimand, and pitfalls the paper turns on, plus the model-first comparator it argues against.

## Common confusions
- **ITT vs Per-protocol (TTE)** (Disambiguation Dictionary) — central to the paper's design. The eMethods (§1, "Per-protocol effect versus intention-to-treat") explicitly forgo ITT — "rarely possible to emulate ... using observational data" — and target the **per-protocol** effect (the difference under *actual* adherence to each regimen), which requires g-methods adjustment for time-varying confounders of adherence. The dynamic "6 days of corticosteroids if and when severely hypoxic" arm is a sustained-strategy per-protocol contrast, not an as-assigned ITT contrast.
- **Confounding vs Selection bias** (Disambiguation Dictionary) — the paper separates these mechanisms cleanly. The TTE handles **confounding** (a shared cause of treatment and outcome) by adjustment for baseline + time-dependent confounders; the Cox comparators additionally fail on **selection-type** problems — **immortal time bias** (from undefined/extended treatment windows) and **collider bias** (from subsetting to the severely ill, since corticosteroids affect severity). The two require different remedies, which is why "no estimation method can solve these study design issues."
- **Identification vs Estimation** (Disambiguation Dictionary) — the "question-first" thesis is exactly this distinction operationalized: first define the estimand and its **identification** (the longitudinal g-formula under conditional randomization), then *separately* choose an **estimation** method (SDR + super learner) that "mitigates model misspecification biases." The model-first failure mode collapses the two by letting the Cox model define the question. (Closely related row: **Estimand vs Estimator vs Estimate** — the paper foregrounds "the so-called estimand, or quantity to be estimated" as the object chosen before any estimator.)

## Quotes
> "We refer to this approach as a 'model-first' approach, due to the primacy of the regression model." (p. 2)

> "It is important to emphasize that conditional randomization is a key assumption without which the target emulation may fail." (p. 5)

> "We show that using the target trial framework succeeds in recovering the benchmark findings obtained in a meta-analysis of RCTs." (p. 8)

> "This is problematic because it introduces an immortal time bias, which biases results toward a protective association of corticosteroids." (p. 9)

> "Using observational data to guide clinical practice is possible but relies on the use of contemporary statistical and epidemiological principles." (p. 9)

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

## Open Questions
- The headline estimand is a **dynamic-regime per-protocol effect** estimated through the **lmtp** (longitudinal modified treatment policy) machinery; the page tags it `per-protocol` per the authors' own framing, but the relationship between "per-protocol" in the Hernán-Robins TTE sense and the modified-treatment-policy / dynamic-regime effect that `lmtp` actually targets would be worth a dedicated estimand page to disambiguate.
- The paper demonstrates that **estimation method choice matters as much as design** (SDR + super learner vs Cox on the same time-varying data), but does not isolate how much of the TTE-vs-Cox gap is design (time-zero alignment, immortal-time avoidance) vs estimation (doubly robust ML vs proportional-hazards). A worked decomposition would sharpen the teaching point.
- Benchmarking against the WHO meta-analysis assumes transportability the authors flag as "not exact" (different corticosteroid types, race/comorbidity mix, UK-vs-NYC setting); how robust the "recovers the benchmark" claim is to these transport gaps is left open.
- The companion GitHub tutorial (github.com/kathoffman/steroids-trial-emulation) and the `lmtp` R package are the reproducibility artifacts; a vault entity page for `lmtp` would connect this to other longitudinal-causal sources.

