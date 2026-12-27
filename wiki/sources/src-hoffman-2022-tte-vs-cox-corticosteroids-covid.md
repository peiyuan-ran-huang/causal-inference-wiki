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
last_updated: 2026-12-27
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-26
audited_by: opus-confirming-ci-audit-wf-v1
cross_model_verified_by: codex(gpt-6)
cross_model_verified_on: 2026-12-22
sources:
  - hoffman2022comparisontargettrial
citation_key: hoffman2022comparisontargettrial
study_design: TTE
doi: 10.1001/jamanetworkopen.2022.34425
paradigm: Robins
estimand: per-protocol
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1001/jamanetworkopen.2022.34425](https://doi.org/10.1001/jamanetworkopen.2022.34425)

# Comparison of a target trial emulation framework vs Cox regression to estimate the association of corticosteroids with COVID-19 mortality

## TL;DR
An **applied methods demonstration** (Hoffman, Díaz et al.; *JAMA Network Open* 2022) using a single retrospective EHR cohort of **3298** hospitalized COVID-19 patients (NewYork–Presbyterian Hospital, March–May 2020) to contrast a **"question-first" target trial emulation (TTE)** — combining a Hernán-Robins target-trial protocol with **doubly robust, machine-learning–based estimation** (a sequentially doubly robust [SDR] estimator of a longitudinal g-formula) — against multiple **"model-first" Cox regression** specifications. The TTE estimated that a corticosteroids-if-severely-hypoxic regimen would **reduce 28-day mortality from 32.2% (95% CI, 30.9%-33.5%) to 25.7% (95% CI, 24.5%-26.9%)**, a rate difference of **6.5% (95% CI, 5.7%-7.4%)** — equivalent to an OR of **0.73 (95% CI, 0.68-0.74)**, **qualitatively the same** as the WHO RCT-meta-analysis benchmark **OR 0.66 (95% CI, 0.53-0.82)**. In contrast, ten Cox specifications on the *same data* ranged from **HR 0.50 (95% CI, 0.41-0.62) to 1.08 (95% CI, 0.80-1.47)**, mostly non-significant; the only significant "protective" Cox models (A, F, I) were those the authors attribute to **immortal time bias** from undefined/extended treatment windows. The take-home: observational data **can** recover RCT-like answers, but only with design and estimation principles "different from the current standard in clinical research."

## Background
Observational databases are valuable when RCTs are infeasible, but the correctness of the conclusions "hinges on the careful consideration of study design principles and choice of estimation methods." The paper frames a contrast between two workflows:

- **Model-first** (the "traditional" clinical-research default): faced with a time-to-event outcome, researchers "automatically fit a Cox regression model" and read its coefficients as the answer. The authors enumerate five problems this induces: (1) regression coefficients "often do not represent quantities of primary scientific interest or well-defined effects"; (2) modelling assumptions such as proportional hazards "are rarely correct in medical research, since hazards cannot be proportional when a treatment effect changes over time"; (3) regression models "cannot correctly handle time-dependent feedback among confounders, treatment, and the outcome"; (4) a tendency to interpret every coefficient — the **table 2 fallacy**; and (5) failure to account for the variance induced during model selection, "leading to incorrect statistical conclusions."
- **Question-first** (TTE / the "roadmap for causal inference"): begin by defining a hypothetical **target trial** and a **target of inference (estimand)** that answers the scientific question, then "select an estimation technique that mitigates model misspecification biases."

The case study is set at NYPH in Spring 2020, **before** the RECOVERY trial "published preliminary results in June 2020 and significantly changed clinical practice afterwards" (eMethods §2). Lack of clinical guidance produced "high variability ... in the administration and timing of corticosteroids," which "aids in the estimation of treatment effects by yielding data sets with adequate natural experimentation" while complicating analysis. The TTE results are benchmarked against the WHO RCT meta-analysis (7 RCTs; ref 15).

## Methods
A retrospective cohort study (STROBE-reporting), designed in April 2020 *prior to* corticosteroid RCT results. The "[d]ata were analyzed from October 2021 to March 2022" (Abstract, p. 1), which is after RECOVERY's preliminary results (June 2020) and the WHO meta-analysis used as the benchmark (ref 15, published in 2020); the comparison of dates is the wiki's. The target trial follows the **target trial emulation framework** the authors cite to Hernán and Robins (ref 11), set out here under seven headings (the wiki's arrangement):

- **Eligibility criteria** — Adult patients with SARS-CoV-2 infection (confirmed by RT-PCR on nasopharyngeal swab) admitted to NYPH's Cornell, Lower Manhattan, or Queens locations. Tests were obtained at hospital admission, "ie, at the same time of eligibility and time zero." **Excluded**: chronic corticosteroid use prior to hospitalization, or transfer in from an outside hospital. Of 3737 unique admitted adults, **165 excluded** (outside-hospital transfer) and **274 excluded** (chronic corticosteroid use), leaving **3298** (eAppendix §1).
- **Treatment strategies** — Two regimens to which patients "would be randomized on their first day of hospitalization": (a) standard of care **without** corticosteroids; vs (b) standard of care **plus** corticosteroids "to be administered if and when criteria for severe hypoxia were met." The corticosteroid arm is a **dynamic regimen**: a minimum of **0.5 mg/kg methylprednisolone equivalent per 24-hour period for 6 days** (prednisone, prednisolone, methylprednisolone, hydrocortisone, or dexamethasone, at attending discretion). **Severe hypoxia** = initiation of high-flow nasal cannula, venturi-mask, noninvasive or invasive mechanical ventilation, OR oxygen saturation < 93% after 6 L supplemental oxygen via nasal cannula.
- **Assignment procedure** — In the hypothetical trial, randomization at first day of hospitalization. In the **emulation**, treatment was not randomized but "depended on physiological characteristics of each patient"; confounding is addressed "by adjustment for confounders during analysis."
- **Follow-up period** — 28 days from hospitalization; patients lost to follow-up "by discharge or transfer to an external hospital system."
- **Outcome** — 28-day mortality from time of randomization.
- **Causal contrast (estimand)** — "the 28-day mortality rate **difference** comparing actual receipt of the 2 treatment regimens (ie, **the per-protocol analysis**)." The eMethods (§1) explicitly choose **per-protocol over intention-to-treat**: ITT "is rarely possible to emulate ... using observational data," and the per-protocol effect ("the difference in patients who actually follow each of the regimes of interest") is targeted by accounting for baseline and time-dependent confounders of adherence.
- **Analysis plan** — Under perfect adherence and no loss to follow-up, the contrast is the difference in outcome proportions. With observed loss to follow-up, the estimand is "identifiable by a longitudinal **g-computation formula**" under conditional randomization. Primary estimation used a **sequentially doubly robust (SDR)** estimator with a **dynamic intervention, time-varying confounders, and a time-to-event outcome**, fitting both treatment and outcome regressions via an **ensemble super learner** (candidate learners: MARS, BART, penalized linear regression [Ridge, Elastic Net, LASSO], and an intercept-only mean model). The authors used **10-fold cross-validation** on the super learner and **10-fold cross-fitting** on the SDR estimator, assuming day-*t* outcomes depend only on baseline confounders and time-varying covariates from the previous two days. Software: **R 4.0.3** with the **lmtp** package (eMethods §10).

**Model-first comparator.** For contrast, the authors replicated study designs "common in" a COVID-19 corticosteroids meta-analysis (Ebrahimi Chaharom et al.) on the same data: nine **point-treatment Cox models** (A–I), differing by the exposure window (anytime / ≤ 1 day / ≤ 5 days after hypoxia) and by how patients who died in the window, who were treated before hypoxia, or who were treated after the window are handled (included, excluded, kept in the control group, or censored); plus one **time-varying Cox model** (J). Point-treatment estimates "apply only to the hypoxic population," whereas the TTE estimate applies "to the population of hospitalized patients" — they are not the same estimand.

## Identification
The g-formula identification rests on a **sequential no-unmeasured-confounding** assumption: "Under the assumption that treatment and loss to follow-up each day were randomized conditional on the baseline and time-dependent confounders, this estimand is identifiable by a longitudinal g-computation formula." The authors emphasize that "**conditional randomization is a key assumption without which the target emulation may fail**." Equivalently (eMethods §6): "treatment and loss-to-follow-up are independent of the counterfactual outcome at every time point conditional on measured confounders."

Confounders were chosen by a team of pulmonologists, intensivists, and microbiologists. **Baseline confounders** (in L0): age, sex, race, ethnicity, BMI, comorbidities (coronary artery disease, cerebral vascular event, hypertension, diabetes, cirrhosis, COPD, active cancer, asthma, interstitial lung disease, chronic kidney disease, immunosuppression, HIV, home oxygen use), mode of respiratory support within 3 hours of admission, and hospital admission location. **Time-dependent confounders** (recorded from day 0 to day 27): vital signs, laboratory results (e.g., serum urea nitrogen–creatinine ratio, creatinine, D-dimers, C-reactive protein, arterial blood gases), mode of respiratory support, and cotreatments (vasopressors, diuretics, ACE inhibitors/ARBs, hydroxychloroquine, tocilizumab). Critically, the **measurement process itself** ("whether a clinician decided to measure these variables") was treated as an informative confounder, handled via missingness indicators. Figure 2 of the paper is an illustrative DAG over (L_t, A_t, Y_t).

The authors note the g-formula "is not the only possible identification strategy"; alternatives they did **not** use (eMethods §6) include "double negative controls, identification of bounds, sensitivity analyses, or front-door criterion." On benchmarking, the supplement (eMethods §7, "Transportability", pp. 3-4) says that "[t]he comparability of our hypothetical target trial to the RCTs in the WHO working group's corticosteroid meta-analysis as a benchmark is not exact". It names differences in corticosteroid type, race and some comorbidities, study location (RECOVERY in the UK vs NYC), and the **causal contrast**: "we looked at different contrasts of interest". The emulation targets the per-protocol effect, which "may also limit comparability, since the RCTs were often interested in intention-to-treat as the primary outcome". eTable 1 (p. 6) lists the contrast as intention-to-treat for RECOVERY and per-protocol for the emulation.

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
| I | ≤ 5 d; pre-hypoxia-treated excluded; later-treated censored at receipt (Table 1 prints "after the 1-d time window" in this 5-d row); died-in-window exclusion stated in the Results text (p. 8), not in Table 1 | 0.63 (0.48-0.83) | <.001 |
| J | Time-varying covariate from hospitalization (time-varying Cox) | 1.08 (0.80-1.47) | .60 |

*(Models A–J are Table 1 designs; HR/CI/P values are from the Figure 3 forest plot. Models B–H, J were mostly non-significant in either direction; only A, F, and I reached a significant "protective" association.)*

"[M]ost model-first approaches could not recover the RCT benchmark using the same data source." This aligns with other corticosteroid research: the Ebrahimi Chaharom et al. meta-analysis (>18 000 patients) "found no overall association of corticosteroid use with mortality (OR, 1.12 [95% CI, 0.83-1.50])." The authors attribute the three significant-protective Cox models specifically to bias: "the study designs that found a statistically significant protective association of corticosteroids had extreme **immortal time bias** through undefined or extended treatment time windows (models A, F, and I)." Point-treatment designs are additionally "subject to **collider bias** by subsetting to patients who are severely ill," and "[w]hile the time-varying Cox approach does not have the same time-alignment biases as the point-treatment design, it cannot properly account for time-dependent confounders."

## Figures

### Figure 1 (p. 4)
![Figure 1](../source-figures/hoffman-2022-tte-vs-cox-corticosteroids-covid/curated/fig-01-page-4.png)

*Figure 1. Illustrated Example of 2 Patients Under the 2 Hypothetical Treatment Regimens of the Target Trial Emulation*

*Figure from Hoffman et al. (2022), [original source](https://doi.org/10.1001/jamanetworkopen.2022.34425). Reproduced under CC BY.*

### Figure 2 (p. 5)
![Figure 2](../source-figures/hoffman-2022-tte-vs-cox-corticosteroids-covid/curated/fig-02-page-5.png)

*Figure 2. Illustrative Directed Acyclic Graph Showing the Relationship Between Confounders ($`L_t`$), Corticosteroid Exposure ($`A_t`$), and Mortality ($`Y_t`$)*

*Figure from Hoffman et al. (2022), [original source](https://doi.org/10.1001/jamanetworkopen.2022.34425). Reproduced under CC BY.*

### Figure 3 (p. 8)
![Figure 3](../source-figures/hoffman-2022-tte-vs-cox-corticosteroids-covid/curated/fig-03-page-8.png)

*Figure 3. Forest Plot of Model-First Results*

*Figure from Hoffman et al. (2022), [original source](https://doi.org/10.1001/jamanetworkopen.2022.34425). Reproduced under CC BY.*

## Limitations
The authors state four limitations (verbatim structure):

1. The Spring-2020 time frame, "ideal for natural experimentation," nonetheless "includes surge conditions and rapidly changing clinical practice, challenging the assumptions needed for transportability and benchmarking."
2. "[W]e cannot rule out **unmeasured confounding** in the treatment, censoring, or outcome mechanisms"; different discharge pathways (home, nursing home) "may be associated with unmeasured patient characteristics and lead to very different outcomes."
3. "[W]e did not have the data to look at individual corticosteroid types, making comparisons to a specific RCT impossible."
4. "[T]he binning of our data into 24-hour intervals may induce issues related to the correct time-ordering of events."

## Connections
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) (uses) — the target trial **framework** this paper applies (the case cites Hernán & Robins 2016 *Using big data to emulate a target trial*, ref 11, as its TTE source).
- [src-pearce-2023-tte-gold-standard-observational-studies](src-pearce-2023-tte-gold-standard-observational-studies.md) (contradicts) — the **critical counterpoint**: Pearce & Vandenbroucke argue TTE is *not* a universal gold standard because confounding may stay intractable. This Hoffman paper is the **proponent-side worked example** — a successful TTE that recovers an RCT benchmark — and so reads as the optimistic mirror image of Pearce's caution (this contrast is the wiki's reading; Hoffman et al. name conditional randomization as a key assumption and unmeasured confounding as a limitation).
- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) — confounding, the bias addressed by adjustment here.
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) (uses) — immortal time bias and collider-by-severe-illness as selection/time-alignment problems in the point-treatment Cox designs.
- [g-formula](../methods/g-formula.md) (uses) · [doubly-robust-estimation](../methods/doubly-robust-estimation.md) (uses) · longitudinal-modified-treatment-policy (uses) — *forward-refs* in part (⚠ MVI-advisory; no page yet for longitudinal modified treatment policies): the longitudinal g-computation identification + SDR/super-learner (lmtp) estimation engine.
- time-varying-confounding (assumes) · [per-protocol](../estimands/per-protocol.md) · [immortal-time-bias](../pitfalls/immortal-time-bias.md) (contradicts) · table-2-fallacy · cox-proportional-hazards (contradicts) — *forward-refs* in part (⚠ MVI-advisory; no page yet for time-varying confounding, the Table 2 fallacy or Cox proportional hazards): the assumption, estimand, and pitfalls the paper turns on, plus the model-first comparator it argues against.

## Common confusions
- **ITT vs Per-protocol (TTE)** (Disambiguation Dictionary) — central to the paper's design. The eMethods (§1, "Per-protocol effect versus intention-to-treat") explicitly forgo ITT — "rarely possible to emulate ... using observational data" — and target the **per-protocol** effect (the difference under *actual* adherence to each regimen), which they estimate by adjusting for baseline and time-dependent confounders of corticosteroid administration, here through the longitudinal g-formula. The dynamic "6 days of corticosteroids if and when they meet severe hypoxia criteria" arm is a sustained-strategy per-protocol contrast, not an as-assigned ITT contrast.
- **Confounding vs Selection bias** (Disambiguation Dictionary) — the paper separates these mechanisms cleanly. The TTE handles **confounding** (a shared cause of treatment and outcome) by adjustment for baseline + time-dependent confounders; the **point-treatment** Cox comparators (models A–I) additionally have **selection-type** problems: **collider bias** (from subsetting to the severely ill, since corticosteroids can affect severity of illness) and, in models A, F and I, extreme **immortal time bias** (from undefined or extended treatment windows). The time-varying Cox approach (model J) "does not have the same time-alignment biases as the point-treatment design," but "it cannot properly account for time-dependent confounders" (p. 9). The two mechanisms require different remedies, which is why "no estimation method can solve these study design issues."
- **Identification vs Estimation** (Disambiguation Dictionary) — the "question-first" thesis is exactly this distinction operationalized: first define the estimand and its **identification** (the longitudinal g-formula under conditional randomization), then *separately* choose an **estimation** method (SDR + super learner) that "mitigates model misspecification biases." The model-first failure mode collapses the two by letting the Cox model define the question. (Closely related row: **Estimand vs Estimator vs Estimate** — the paper foregrounds "the so-called estimand, or quantity to be estimated" as the object chosen before any estimator.)

## Quotes
> "We refer to this approach as a 'model-first' approach, due to the primacy of the regression model." (p. 2)

> "It is important to emphasize that conditional randomization is a key assumption without which the target emulation may fail." (p. 5)

> "We show that using the target trial framework succeeds in recovering the benchmark findings obtained in a meta-analysis of RCTs." (p. 8)

> "This is problematic because it introduces an immortal time bias, which biases results toward a protective association of corticosteroids." (p. 9)

> "Using observational data to guide clinical practice is possible but relies on the use of contemporary statistical and epidemiological principles." (p. 9)

## Open Questions
- The headline estimand is a **dynamic-regime per-protocol effect** estimated through the **lmtp** (longitudinal modified treatment policy) machinery; the page tags it `per-protocol` per the authors' own framing, but the relationship between "per-protocol" in the Hernán-Robins TTE sense and the modified-treatment-policy / dynamic-regime effect that `lmtp` actually targets would be worth a dedicated estimand page to disambiguate.
- The paper demonstrates that **estimation method choice matters as much as design** (SDR + super learner vs Cox on the same time-varying data), but does not isolate how much of the TTE-vs-Cox gap is design (time-zero alignment, immortal-time avoidance) vs estimation (doubly robust ML vs proportional-hazards). A worked decomposition would sharpen the teaching point.
- Benchmarking against the WHO meta-analysis assumes transportability the authors flag as "not exact" (different corticosteroid types, race/comorbidity mix, UK-vs-NYC setting); how robust the "recovers the benchmark" claim is to these transport gaps is left open.
- The companion GitHub tutorial (github.com/kathoffman/steroids-trial-emulation) and the `lmtp` R package are the reproducibility artifacts; a vault entity page for `lmtp` would connect this to other longitudinal-causal sources.

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

<!--
Tier-1 light review (8 questions): yes / no / unsure(reason)
Q1 source-grounding: yes — every claim traces to the Hoffman 2022 main text or its eMethods/eAppendix/eTables; numbers cross-checked against the abstract, Results, Discussion, and Figure 3 image.
Q2 out-of-source: yes (clean) — no outside knowledge introduced; "immortal time bias", "collider bias", "table 2 fallacy", g-formula, SDR, super learner, transportability are all the paper's own terms. Forward-ref wikilinks are structural pointers, not claims.
Q3 term-drift: yes — terminology matches the Disambiguation Dictionary (per-protocol vs ITT; confounding vs selection bias; identification vs estimation). "per-protocol" used exactly as the authors use it.
Q4 common-confusions: yes — cites 3 Dictionary rows (ITT vs Per-protocol; Confounding vs Selection bias; Identification vs Estimation), each grounded in specific source passages.
Q5 quantitative-fidelity: yes — 3298 / 1690 / 423 / 699; age 65 [53-77]; 1970 [60%] men; TTE 32.2% (30.9-33.5) → 25.7% (24.5-26.9), diff 6.5% (5.7-7.4); OR 0.73 (0.68-0.74); WHO OR 0.66 (0.53-0.82); all 10 Cox HRs/CIs/Ps verified against Figure 3 image (page 8); sensitivity 6.3% (5.4-7.2) & 6.5% (5.7-7.3); Ebrahimi Chaharom OR 1.12 (0.83-1.50); exclusion flow 3737→165+274→3298. Figure-3 OCR column displacement was resolved by reading the PDF image directly.
Q6 negation/qualification: yes — preserved "if and when", "may fail", "not the only possible identification strategy", "cannot rule out", "qualitatively the same/identical", "not exact", "mostly did not yield statistically significant results".
Q7 causal-vs-associational: yes — the paper's own register is mixed by design (title/abstract say "association of corticosteroids with mortality" for the model-first framing; the TTE targets a counterfactual rate difference / "would be associated with reduced ... mortality"). Preserved this register; did not upgrade the model-first "association" language to causal, nor downgrade the TTE counterfactual contrast.
Q8 cross-page-conflict: no hard conflict — this page is the proponent-side mirror of the Pearce 2023 critic page; they agree confounding is the binding constraint and differ in optimism, which is a complementary tension noted in Connections, not a contradiction. No ## Knowledge Conflict block needed.
mantra-hedges:
  - paradigm=Robins: classified from the dominant machinery (longitudinal g-computation [Robins 1986 cited, ref 20], time-varying confounding, dynamic treatment regimes, SDR/doubly-robust, lmtp) — strong single-paradigm fit; potential-outcomes rate-difference framing adds a Rubin flavor but Robins is the clearest classification. Confidence medium-high.
  - estimand=per-protocol: taken verbatim from the authors ("the per-protocol analysis"; eMethods §1 title); flagged that it is technically a dynamic-regime / modified-treatment-policy effect (lmtp), noted in Open Questions and selfFlags so the auditor can scrutinize whether the enum value over-simplifies.
  - Connection to src-hernan-2022 framework page asserted as "uses": the paper's actual TTE citation (ref 11) is Hernán & Robins 2016 (AJE, "Using big data to emulate a target trial"), which may be a different vault page than the 2022 framework slug linked; flagged in selfFlags.
audit-fix (blind fresh-context, 2026-06-25): findings C=0/M=0/m=2; applied=2; residual=0.
cross-verify-fix (Gate 2 audit-passed->ai-verified, 2026-06-26): round 1 confirmed 1 — §Results model-first Cox table Model-E cell wrongly added 'died-in-window excluded' (absent from Table 1 row E; Results attributes death-exclusion to model I only). Fixed E-cell only ('died-in-window & ' dropped); blind Table-1 transcription confirmed D/H carry both clauses (correct) and I is Results-supported (correct), so no over-correction. Round 2 full re-run converged, 0 confirmed.
-->
