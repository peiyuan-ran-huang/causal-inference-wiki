---
title: "Healthy Live Births as Censoring Versus Competing Events in Studies of Prenatal Medication Use"
type: source
tags: [competing-events, censoring, time-to-event, pregnancy, simulation, pharmacoepidemiology, TCE, CDE, ITT]
created: 2026-07-01
last_updated: 2026-12-27
status: cross-verified
sources: [latour2026healthylivebirths]
citation_key: latour2026healthylivebirths
study_design: methods-paper
doi: 10.1111/ppe.70043
estimand: [TCE, CDE]
audit_scope: facts-only
audited_on: 2026-07-01
audited_by: confirming-CI-audit-opus
cross_model_verified_by: codex(gpt-6)
cross_model_verified_on: 2026-12-22
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1111/ppe.70043](https://doi.org/10.1111/ppe.70043)

# Healthy Live Births as Censoring Versus Competing Events in Studies of Prenatal Medication Use

## TL;DR

A Monte Carlo simulation study (motivated by the CHAP trial) showing that, in time-to-event analyses of prenatal medication use, treating a healthy live birth as a **censoring** event rather than a **competing** event overestimates absolute risks and produces biased, imprecise total-treatment-effect estimates. Modelling healthy live births as competing events (Aalen–Johansen estimator) recovers unbiased risks, risk differences, and risk ratios; censoring them (Kaplan–Meier estimator) instead effectively targets the controlled direct effect.

## Background

- Miscarriages and induced abortions are increasingly recognised as competing events for estimating the total effects of prenatal exposures on subsequent outcomes without bias [1–7]. The logic is intuitive: when a pregnancy ends in miscarriage at 12 gestational weeks, later outcomes (e.g., low birthweight) are prevented.
- The paper's key premise: **healthy live births may also be competing events** [8] — a normal-birthweight infant delivered at 37 weeks cannot be delivered at week 40 with low birthweight — yet a healthy live birth is often censored in time-to-event analyses.
- Time-to-event estimators of incidence are critical in studies with right-censored data but are sensitive to the handling of competing events. This was illustrated by the **Chronic Hypertension and Pregnancy (CHAP) trial** [9], in which pregnant people with mild chronic hypertension were randomised to initiate/continue antihypertensive therapy (treatment) or delay therapy unless hypertension became severe (control). The primary outcome was a composite endpoint including preeclampsia with severe features and fetal or neonatal death. In the primary analysis, the observed absolute risks were 30.2% versus 37.0% among the treated and control arms, respectively, and the risk ratio (RR) was 0.82 (95% CI 0.74, 0.92), estimated using a log-binomial model. However, supplemental analyses using a Kaplan–Meier estimator gave converging arm risks, inflated risks (~68%), and a null RR. One possible explanation is that pregnancies no longer at risk for the study outcome (i.e., healthy live births) were censored.
- The paper evaluates the potential for bias in total-effect estimates in time-to-event analyses that censor healthy live births as opposed to treating them as competing events, using the CHAP trial as a motivating example and comparing the effect of treatment on two outcomes using non-parametric time-to-event estimators.

## Methods

Monte Carlo simulation of a simplified version of the CHAP trial (Table 1). Design and data generation (protocol components tabulated in the paper's Table 1):

- **Eligibility / cohort**: 2000 cohorts of 7500 conceptions with mild chronic hypertension, no prior antihypertensive use. Pregnancies that experienced fetal death prior to trial entry (week 10) under untreated potential outcomes were excluded.
- **Treatment strategies / assignment**: pregnancies indexed into the trial at gestational week 10 from conception (week 12 from LMP) and randomised 1:1 to initiate vs not initiate antihypertensives. Perfect compliance and persistence assumed.
- **Estimand focus**: the intention-to-treat estimand — the **total treatment effect** among those randomised at baseline (see § Identification).
- **Two study outcomes**:
  1. **Composite**: severe prenatal preeclampsia (preeclampsia with severe features developing before delivery) or fetal death. At risk from randomization through delivery; a live delivery without severe preeclampsia prevents the outcome later (i.e., live birth without severe prenatal preeclampsia is a competing event).
  2. **SGA live birth**: delivery of a liveborn small-for-gestational-age infant. At risk from gestational week 24 through delivery; the competing events (fetal death or delivery of a non-SGA liveborn infant) prevent the outcome from occurring later.
- **Data generation**: based on the directed acyclic graphs in Figure 1 (and eFigure 1). Independent weekly potential pregnancy outcomes (fetal death, live birth, or continuing pregnancy) simulated under 'no treatment' (weeks 0–40) and 'treatment' (weeks 10–40) via week-specific probabilities and a Bernoulli draw each week; a pregnancy's final potential outcome was the first fetal death or live birth. Untreated weekly probabilities mirrored published estimates (conditional upon trial entry at 10 weeks) such that 5%–10% of untreated potential outcomes would be fetal death, with risk highest early in gestation. Weekly probabilities of fetal death and live birth were modelled via log-binomial regression; severe preeclampsia (possible from gestational week 24, increasing with gestational age) via logistic regression; SGA (among live births) via log-binomial regression. Simulated pregnancies had a 1% probability of loss to follow-up (LTFU) at each gestational week after trial entry, independent of treatment and outcome (non-informative). The process was repeated 2000 times for **12 scenarios** (Table 2) distinguished by the effect of initiation on the risk of miscarriage, preterm birth, and SGA.
- **Effect measures**: risk difference (RD) per 100 pregnancies and risk ratio (RR).

**Estimators / analyses within cohorts:**

- **Kaplan–Meier (KM)** — a non-parametric estimator of cumulative incidence that accommodates one outcome. It accounts for right censoring by imputing and redistributing censored individuals' eventual events to future event times according to the distribution of outcomes among uncensored individuals. By censoring individuals at a competing event, the estimator assumes that individuals who experienced a competing event go on to experience the primary event with the same time-specific hazard as those remaining uncensored. As a result, when censoring competing events, the KM estimator effectively estimates the **controlled direct effect** of treatment on the study outcome (the effect if all competing events could be prevented); in the absence of competing events, it effectively estimates the **total effect**.
- **Aalen–Johansen (AJ)** — a non-parametric estimator of cumulative incidence that allows for multiple outcomes. Upon experiencing any outcome, an individual's probabilities of other outcomes (including the event of interest) are zero, and eventual events from censored individuals are redistributed across all outcomes. As a result, AJ effectively estimates the total effect of treatment regardless of the presence of competing events, so long as they are modelled as such [24].
- **Event-handling by outcome:**
  - *Composite*: fetal death or severe prenatal preeclampsia = event; live births without severe prenatal preeclampsia = competing events (AJ) or censoring events (KM); LTFU = censoring.
  - *SGA*: two AJ analyses — (1) SGA live birth = outcome, fetal death = competing event, non-SGA live birth and LTFU = censoring; (2) SGA live birth = outcome, fetal death and non-SGA live birth = separate competing events, LTFU = censoring. These highlight the bias that may result if only fetal death is considered a competing event.
- **Recovering the truth**: results were compared to the potential outcomes under full follow-up with no censoring — the true total effect and the target statistical estimand of a time-to-event under non-informative censoring; the truth was the average of estimates across the 2000 trials. Each scenario was summarised by average estimate, bias, empirical standard error, and root mean squared error.

## Identification

The paper's target statistical estimand is the **true total effect** under non-informative censoring — the potential-outcome contrast obtained under full follow-up with no censoring. The paper's central argument is that **how competing events are handled determines which estimand the analysis effectively targets**:

- **Non-informative censoring**: LTFU was simulated independently of treatment and outcome, so it is non-informative; the true total effect is the target estimand of a time-to-event analysis under non-informative censoring. (Real studies, including trials, would need to account for informative censoring [26].)
- **Censoring competing events → controlled direct effect**: censoring at a competing event (KM) assumes that individuals who experienced the competing event share the same time-specific hazard for the primary event as the uncensored; under competing events, this changes the target to the controlled direct effect.
- **Modelling competing events as such → total effect**: the AJ estimator effectively estimates the total effect regardless of the presence of competing events, provided they are modelled as competing events.
- **Total effect vs controlled direct effect, and the intervention it implies**: the total treatment effect aligns with a defined intervention that can be implemented in the real world. By contrast, the controlled direct effect does not align with a clear intervention — it estimates the risk of an outcome if all competing events could be prevented without altering the hazard of the event of interest; when healthy live births are a competing event, such an intervention is not desirable. Furthermore, obtaining a valid estimate of the direct effect requires controlling for causes of both the competing event and the study outcome, even in a trial. The paper notes that discussions about preferred estimands are outside its scope.

## Results

**Descriptive.** The median number of pregnancies included in each trial ranged from 7168 to 7171 across the 12 scenarios. Per scenario, 10.3%–10.4% of initiators and 9.8%–11.0% of non-initiators were LTFU, and 5.3%–15.3% of initiators and 8.8%–8.9% of non-initiators experienced pregnancy loss. Considering all pregnancy outcomes under full follow-up, the median gestational age at pregnancy loss was 14 weeks post-conception and at live birth was 35 weeks. 17.4%–25.5% of pregnancies experienced preeclampsia and 8.9%–12.5% experienced SGA live birth.

**Composite outcome (fetal death or severe prenatal preeclampsia).**
- The KM estimator overestimated the absolute risk among initiators and non-initiators by **42.3 to 49.1 percentage points**; the AJ estimator estimated the absolute risk without bias across scenarios.
- KM RD bias (per 100 pregnancies) ranged from **−6.18 to 0.46**, and the bias in the log-transformed RRs ranged from **−0.08 to 0.21**; AJ RD and RR estimates were not biased.
- Scenario 1 (treatment decreased the risk of miscarriage, preterm live birth, and SGA live birth): KM RD −9.36 per 100 pregnancies (bias −1.6) and RR 0.88 (bias 0.14); AJ RD −7.80 (bias 0.0) and RR 0.77 (bias 0.00).
- The empirical standard error was much higher for KM than AJ: in scenario 1, the empirical standard errors were 0.10 (KM) and 0.01 (AJ) for the RDs.

**SGA live birth.**
- The KM estimator overestimated the risk (range 30.0–37.7 percentage-points difference). The AJ estimator that **censored** non-SGA live births similarly overestimated the absolute risks (range 40.9–52.4), while the AJ estimator with non-SGA live birth as a **competing** event did not (bias 0.00).
- Both the KM estimator and the AJ estimator that censored non-SGA live births produced biased RD estimates, while the AJ estimator treating non-SGA live births as competing events did not.
- Scenario 2 (treatment increased the risk of miscarriage and decreased the risk of preterm and SGA live birth): the bias in the KM RD (per 100 pregnancies) and log-transformed RR estimates was −6.18 and 0.09, respectively; the corresponding biases for the AJ estimator that censored non-SGA live births were −8.95 and 0.08; only the AJ estimator treating non-SGA live birth as a competing event was unbiased for both (bias 0.00 for both).
- The AJ estimator treating non-SGA live birth as a competing event gave the least variable estimates: in scenario 2, the empirical standard error for the RD was 0.01, versus 0.16 (KM) and 0.21 (AJ censoring non-SGA live births).

**Abstract-level summary.** Censoring non-preeclamptic live births overestimated the absolute risk by 42.3 to 49.1 percentage points (composite outcome). Censoring non-SGA live births (with or without fetal death as a competing event) overestimated absolute risk by 30.0 to 37.7 and 40.9 to 52.4 percentage points on average, with RD bias ranges −7.45 to 0.79 and −9.62 to 1.81, respectively. Analyses in which healthy live births were modelled as competing events produced unbiased risks, RDs, and RRs.

## Figures

### Figure 1 (p. 164)
![Figure 1](../source-figures/latour-2026-healthy-live-births-censoring-competing-events/curated/fig-01-page-3.png)

*Figure 1. Directed acyclic graphs used for the data generation process.*

*Figure from Latour et al. (2026), [original source](https://doi.org/10.1111/ppe.70043). © its authors or publisher; not covered by this repository's licence.*

### Figure 2 (p. 168)
![Figure 2](../source-figures/latour-2026-healthy-live-births-censoring-competing-events/curated/fig-02-page-7.png)

*Figure 2. Risk, risk difference (per 100 simulated pregnancies), and risk ratio estimates from the Kaplan–Meier (KM) and Aalen–Johansen (AJ) estimators for the composite outcome of fetal death or severe prenatal preeclampsia for scenarios 1–6.*

*Figure from Latour et al. (2026), [original source](https://doi.org/10.1111/ppe.70043). © its authors or publisher; not covered by this repository's licence.*

### Figure 3 (p. 169)
![Figure 3](../source-figures/latour-2026-healthy-live-births-censoring-competing-events/curated/fig-03-page-8.png)

*Figure 3. Risk, risk difference (per 100 simulated pregnancies), and risk ratio estimates from the Kaplan–Meier (KM) and Aalen–Johansen (AJ) estimators for small-for-gestational-age (SGA) for scenarios 1–6: Antihypertensive initiation decreased the risk of SGA.*

*Figure from Latour et al. (2026), [original source](https://doi.org/10.1111/ppe.70043). © its authors or publisher; not covered by this repository's licence.*

### Figure 4 (p. 170)
![Figure 4](../source-figures/latour-2026-healthy-live-births-censoring-competing-events/curated/fig-04-page-9.png)

*Figure 4. Risk, risk difference (per 100 simulated pregnancies), and risk ratio estimates from the Kaplan–Meier (KM) and Aalen–Johansen (AJ) estimators for small for gestational age (SGA) for scenarios 7–12: Antihypertensive initiation had no direct effect on the risk of SGA.*

*Figure from Latour et al. (2026), [original source](https://doi.org/10.1111/ppe.70043). © its authors or publisher; not covered by this repository's licence.*

<!-- Figure/table numeric values transcribed verbatim into ## Results. Source figures/tables: Figure 1 = data-generation DAGs (indexed by gestational week i: Gestational Age_i and Treatment_i → Fetal Death_{i+1} / Live Birth_{i+1}; in phases 3-4 (i ≥ 24) also Treatment_i → Preeclampsia_{i+1} and SGA_{i+1}, Preeclampsia_{i+1} → SGA_{i+1}; dashed = deterministic outcome (Preeclampsia_{i+1} → Live Birth_{i+1}; Live Birth_{i+1} → SGA_{i+1})); Figures 2-4 = KM vs AJ risk / RD / RR by scenario (Fig 2 composite scenarios 1-6, identical for 7-12; Figs 3-4 SGA scenarios 1-6 and 7-12); Table 1 = CHAP vs simulated protocol; Table 2 = 12-scenario definitions. Supplement (eMethods, eTables, eFigure 1; file format not checked) NOT ingested — see ## Open Questions. -->

## Limitations

Author-stated limitations (paraphrased, faithful to text):

- Statistical simulations are necessarily simplifications of the real world. Weekly potential pregnancy outcomes were independently selected and the first occurrence retained, simplifying pregnancy; the overall conclusions are expected to hold in real-world cohorts, but the magnitude of bias may differ.
- All pregnancies were indexed at the same gestational age, which is impractical in real-world studies.
- Losses to follow-up were simulated as uninformative; real studies (including trials) would need to account for informative censoring [26].
- Induced abortions were not considered (a CHAP inclusion criterion was the intention not to terminate pregnancy, so termination risk was assumed negligible); other studies may consider induced abortions as distinct competing events.
- A simple data-generating procedure was used for SGA: SGA was simulated at live birth and did not depend on gestational age, rather than simulating intrauterine fetal growth over time — intended to reflect data available in real data sources.
- All study outcomes were defined prior to or at delivery. The authors emphasise these issues persist for postpartum outcomes: e.g., CHAP's severe preeclampsia ≤ 2 weeks after delivery would merely delay the impact of censoring versus handling healthy outcomes as competing events by 2 weeks (surviving 2 weeks postpartum without the study outcome would then be a competing event).

## Connections

- [src-chiu-2024-metformin-first-trimester-nonlive-birth](src-chiu-2024-metformin-first-trimester-nonlive-birth.md) — companion prenatal-pharmacoepidemiology study addressing non-live-birth / competing events (same intake batch).
- [src-yland-2024-metformin-pregnancy-pregestational-t2dm](src-yland-2024-metformin-pregnancy-pregestational-t2dm.md) — companion metformin-in-pregnancy study (same intake batch).
- [src-huybrechts-2025-modern-evidence-generation-pregnancy](src-huybrechts-2025-modern-evidence-generation-pregnancy.md) — modern evidence generation for medication safety in pregnancy (same intake batch).
- [src-hernan-2025-target-trial-framework-why-when](src-hernan-2025-target-trial-framework-why-when.md) — target-trial framework, why/when to apply (same intake batch).
- [src-hernan-2020-what-if-ch17-causal-survival-analysis](src-hernan-2020-what-if-ch17-causal-survival-analysis.md) (extends) — foundational causal survival analysis (hazards, censoring); this paper extends a sparse existing literature on time-to-event methodology in pregnancy by illustrating why healthy live births should be represented as competing events when estimating total effects (p. 170).
- [src-hernan-2020-what-if-ch23-causal-mediation](src-hernan-2020-what-if-ch23-causal-mediation.md) — vault page on mediation that covers the controlled direct effect (CDE), the estimand KM effectively targets when competing events are censored (the paper's own refs for this are 19, 20, 23).
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) — selection bias from conditioning on a post-baseline event (live birth); the paper cites [1–7] for treating miscarriages and induced abortions as competing events, and refs 1–3 of that set address bias from selecting on, restricting to or conditioning on live births.
- [src-ditosto-2026-antihypertensive-gestational-hypertension-botswana](src-ditosto-2026-antihypertensive-gestational-hypertension-botswana.md) — applied antihypertensive-in-pregnancy study (CHAP-adjacent clinical context).
- [src-hernandez-diaz-2022-emulating-target-trial-pregnancy](src-hernandez-diaz-2022-emulating-target-trial-pregnancy.md) — target-trial emulation in pregnancy.
- [src-chiodo-2023-tte-perinatal-pharmacoepidemiology](src-chiodo-2023-tte-perinatal-pharmacoepidemiology.md) — review of target trial emulation in perinatal pharmacoepidemiology, which notes competing events as an important concern.
- [vague-intervention](../pitfalls/vague-intervention.md) — the CDE is the effect if we were able to "prevent all competing events", which the paper argues "does not align with a clear intervention"; when healthy live births are a competing event, "such interventions are not desirable".

## Common confusions

- **NDE (natural direct effect) vs CDE (controlled direct effect)** (§ Disambiguation Dictionary): the paper explicitly states that a Kaplan–Meier estimator censoring competing events "effectively estimates the controlled direct effect of treatment on the study outcome: the effect if we were able to prevent all competing events." This is the CDE (competing event fixed/prevented for everyone), distinct from the total effect targeted by the Aalen–Johansen estimator. The paper does not invoke the NDE.
- **Estimand vs Estimator vs Estimate** (§ Disambiguation Dictionary): the censoring-vs-competing choice is not a mere estimator (KM vs AJ) detail — it changes the *estimand*. Censoring healthy live births (KM) silently redefines the target from the total effect to the controlled direct effect, so the same data yield a different estimand depending on event handling.
- **ITT vs Per-protocol** (§ Disambiguation Dictionary): the paper targets the intention-to-treat total effect (assuming perfect compliance and persistence), aligning with the CHAP trial's ITT estimand; per-protocol effects are not estimated here.
- **Censoring vs competing event** (paper-grounded confusion note; Disambiguation Dictionary row 15): a *censoring* event assumes the individual remains at risk and would eventually experience the study outcome (so the eventual event is imputed/redistributed to later times); a *competing* event precludes the study outcome entirely. Per the paper: "censoring implies that the person will go on to experience the event and should only be done in those cases where a pregnancy truly could continue." A healthy live birth removes the pregnancy from risk, so it is a competing (not censoring) event; misclassifying it as censoring inflates absolute risks.

## Quotes

> "Pregnancy loss is recognised as a competing event in studies of prenatal medication use. A healthy live birth also precludes subsequent pregnancy outcomes, yet is often censored in time-to-event analyses." (p. 162)

> "a normal-birthweight infant delivered at 37 weeks cannot be delivered at week 40 with low birthweight." (p. 163)

> "In the primary analysis, the observed absolute risks were 30.2% versus 37.0% among the treated and control arms, respectively, and the risk ratio (RR) was 0.82 (95% confidence interval [CI] 0.74, 0.92), estimated using a log-binomial model." (p. 163)

> "Throughout this study, we focus on the total treatment effect—the effect of the treatment among those randomised at baseline—which aligns with the target estimand from the CHAP trial and corresponds to the effect of an intervention that can be implemented in the real world." (p. 164)

> "when censoring competing events, the Kaplan–Meier estimator effectively estimates the controlled direct effect of treatment on the study outcome: the effect if we were able to prevent all competing events." (p. 166–167)

> "These findings emphasise the importance of treating any non-outcome that prevents the pregnancy from experiencing the study outcome as a competing event: censoring implies that the person will go on to experience the event and should only be done in those cases where a pregnancy truly could continue." (p. 171)

## Open Questions

- The paper explicitly places "discussions about preferred estimands" (total effect vs controlled direct effect) outside its scope and calls for this to be "a focus of future work" — an open methodological question for prenatal-exposure studies.
- How do these results extend when pregnancies are indexed at *different* gestational ages (as in real-world studies) rather than all at week 10? The paper notes events at the same gestational age may occur at different times from cohort entry.
- Handling of **informative** censoring / LTFU in real studies (only non-informative LTFU was simulated).
- Whether induced abortions should be modelled as distinct competing events (not considered here).
- **Supplement not ingested**: the `.docx` supplement (eMethods 1–2, eTables 1–8, eFigure 1) could not be read by the ingest tooling (Read tool cannot extract `.docx`). The full per-scenario numeric results (eTables 4, 6, 7, 8), the exact data-generating parameters, and eFigure 1 remain unverified against this page and should be cross-checked if promoted.



## Personal Notes

<!-- user-only reflection zone; AI does not read or write here (Dual-track, Convention 7) -->

