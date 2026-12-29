---
title: "Emulating a Target Trial of Interventions Initiated During Pregnancy with Healthcare Databases: The Example of COVID-19 Vaccination"
type: source
tags:
  - TTE
  - pregnancy
  - perinatal
  - pharmacoepidemiology
  - healthcare-databases
  - immortal-time-bias
  - competing-events
  - gestational-age
  - sequential-trial-emulation
  - negative-controls
  - ITT
  - per-protocol
  - causal-inference
  - observational
created: 2026-06-16
last_updated: 2026-12-29
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-16
audited_by: opus-confirming-ci-audit-v1
cross_model_verified_by: codex(GPT-6)
cross_model_verified_on: 2026-11-17
sources:
  - hernandez-diaz2022emulatingtargettrial
citation_key: hernandez-diaz2022emulatingtargettrial
study_design: methods-paper
doi: 10.1097/EDE.0000000000001562
paradigm: Robins
estimand: [ITT, per-protocol]
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-11-17 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1097/EDE.0000000000001562](https://doi.org/10.1097/EDE.0000000000001562)

# Emulating a Target Trial of Interventions Initiated During Pregnancy with Healthcare Databases: The Example of COVID-19 Vaccination

**Hernández-Díaz S, Huybrechts KF, Chiu Y-H, Yland JJ, Bateman BT, Hernán MA.** *Epidemiology.* 2023;34(2):238-246. doi:10.1097/EDE.0000000000001562
*(Submitted April 2021; accepted November 2022; the bibliography keys this entry to 2022, hence the `2022` citation key/slug; the journal print year is 2023.)*

## TL;DR

A step-by-step methodological framework for using healthcare databases (electronic medical records, insurance claims) to estimate the effects of **interventions initiated during pregnancy**, via the two-step target-trial-emulation (TTE) logic: (1) specify the protocol of a hypothetical pragmatic randomized trial, then (2) emulate each component with observational data. The pregnancy-specific contributions are: (a) classifying target trials into **four types by gestational age at enrollment** (periconceptional, early-pregnancy, late-pregnancy, any-trimester) because the eligible gestational window is dictated by the outcome; (b) handling **pregnancy losses as competing events**; and (c) showing that **immortal time bias is avoidable** by aligning the start of follow-up (time zero) with the gestational age at the intervention — operationalized via *sequential* target-trial emulation with weekly recruitment. Illustrated throughout with a target trial of a COVID-19 vaccine booster during pregnancy.

## Background

Most randomized trials — including the pre-approval COVID-19 vaccine trials — exclude pregnant women, and the few who are included are too few to estimate effects precisely across gestational ages in both mothers and offspring. Consequently observational healthcare databases are increasingly used to evaluate interventions during pregnancy. The paper frames causal inference from such databases as two steps (p. 238): first, formulate the causal question unambiguously as a hypothetical pragmatic randomized trial (the *target trial*); second, use the observational data to emulate each component of the target-trial protocol as closely as possible.

The design of trials in pregnancy — and therefore their emulation — "requires explicit considerations about gestational age and pregnancy losses" (p. 239). The authors note the analogy to non-pregnant trials (gestational age ↔ age; pregnancy loss/end ↔ death), but stress that "the condensed biologic timeframe makes these issues more prominent for trials in pregnancy."

## Methods

The paper is itself a methods/framework paper (no primary data analysis); the COVID-19 booster trial is a worked specification. Two layers: *design of randomized trials in pregnancy* (Section "Design of Randomized Trials During Pregnancy", incl. Table 1) and *specification + emulation* of the target trial (Table 2).

### Pregnancy-specific design considerations

- **Gestational age at enrollment** (weeks since last menstrual period, LMP): the range must be relevant to the outcome. For congenital malformations the trial must start before week 12 (most organogenesis ends); for spontaneous abortion, before week 20; for preterm birth, before week 37; for a maternal outcome that may happen at any time (e.g., COVID-19 infection), any gestational age, though the effect may need to be evaluated separately by gestational age. "Lack of attention to gestational age at enrollment is a common source of confusion in pregnancy studies" (p. 239): two trials enrolling at 36 vs 25 weeks yield different preterm-birth risks simply because of the time left for outcome accumulation.

- **Four types of pregnancy target trials** (Table 1), by the gestational-age range implied by the outcome:

| Type | Gestational-age window | Example outcomes |
|---|---|---|
| Periconceptional | before 12 weeks | major congenital malformations |
| Early pregnancy | before 20 weeks | spontaneous abortion, elective termination |
| Early or late pregnancy | before 37 weeks / during pregnancy | preterm delivery, stillbirth, low birth weight, SGA, microcephaly, maternal obstetric complications |
| Late pregnancy | after 20 weeks | mode of delivery, neonatal complications (NICU admission, neonatal death), infant neurodevelopment |
| Any-trimester | at any time | COVID-19, adverse events, tolerability, immunogenicity |

  The printed Table 1 gives the gestational window and trial type only on the first outcome of each group (in the early-or-late group, on its first two outcomes: "Before 37 weeks" on Preterm Delivery and "During pregnancy" on Stillbirth) and leaves the following outcome rows blank, so the placement of those rows in this transcription is inferred from the layout.

- **Gestational age at administrative end of follow-up**: the enrolment-to-end period must cover a term pregnancy (>39 weeks); otherwise, if only completed pregnancies are included in the analyses, short pregnancies (spontaneous abortions, preterm births) would be overrepresented towards the end of the study period. Operationally, the authors propose that one can require enrolment only if LMP is ≥12 months before the administrative end of follow-up (≈9 months for a term pregnancy + ~3 months for outcome ascertainment); the period would need to be extended for outcomes that need longer to diagnose (e.g., neurodevelopmental outcomes); e.g., a trial ending December 2022 ends recruitment December 2021 (Figure 1).

- **Pregnancy losses as competing events**: losses are competing events for later outcomes. The authors propose reporting the risk of livebirth together with the joint and conditional probabilities of neonatal outcomes (e.g., the joint risk of "having a livebirth and admission to a neonatal intensive care unit (NICU)" and the conditional risk of NICU admission among livebirths); continuous outcomes (e.g., birth weight) are undefined after a loss. Restricting to livebirths can distort causal interpretation — the extreme being **terathanasia**, where an intervention causing immediately lethal malformations makes exposed embryos with the malformation die before the malformation is diagnosed, so the trial may find a *lower* malformation risk among exposed livebirths, and the inference would then be that the intervention reduces the risk of the malformation when it increases it. "Even if the study is not restricted to livebirths, pregnancy losses may prevent the ascertainment of malformations", so the prevalence identified at birth may underestimate the true risk (pp. 240–241).

- **Periconceptional trials may be specified but not easily carried out**: assigning at conception is impractical (time of conception is unknown/uncontrolled), but such trials *may still be* emulated from databases that record accurate treatment and LMP dates (which allow identification of exposures initiated in the weeks following conception, even when the pregnancy had not yet been diagnosed).

### Target-trial protocol — the COVID-19 booster example (7 components)

| # | Component | Specification (COVID-19 booster target trial) |
|---|---|---|
| 1 | Eligibility | Pregnant women aged 18-50 in 2021; primary vaccination (2 doses) completed ≥6 months ago; no previous booster; no positive SARS-CoV-2 test (text, p. 241; Table 2 instead reads "No active SARS-CoV-2 infection (past infection allowed)"); enrolled in the healthcare system ≥12 months. Gestational-age window by trial type (<12 wk periconceptional, <20 wk early, >20 wk late, unrestricted any-trimester) |
| 2 | Treatment strategies | (1) an mRNA vaccine booster dose at enrollment; (2) no vaccine doses during pregnancy |
| 3 | Assignment | Random; e.g., select pairs of women matched on gestational age, calendar time, and region and randomly assign one to vaccination |
| 4 | Follow-up | Starts at assignment; ends at the earliest of: outcome of interest, 140 days after LMP (for spontaneous abortions), 90 days after birth (for other outcomes), pregnancy loss (for safety outcomes), death, or loss to follow-up |
| 5 | Outcomes | Effectiveness: lab-confirmed maternal/infant COVID-19 and severe COVID-19 (hospitalization, ICU, death). Safety: major congenital malformation, spontaneous abortion, other maternal/infant complications |
| 6 | Causal contrast | Intention-to-treat effect **and** per-protocol effect |
| 7 | Analysis | ITT: compare cumulative incidences by assigned group via risk differences/ratios (vaccine effectiveness = 1 − risk/hazard ratio); estimate via Kaplan-Meier or pooled logistic model; adjust for loss-to-follow-up selection bias. Per-protocol: same but censor at protocol deviation + adjust for adherence predictors, both under the assumption that the measured variables include approximately all risk factors that predict loss to follow-up or adherence (IPW, standardization, or — with only baseline covariates — matching/outcome regression). Subgroup analyses by gestational age; 95% CIs by bootstrapping |

### Emulation and component-specific challenges (Table 2 + text)

- **Eligibility**: identified via diagnosis/procedure codes (and free text where available); must assume absence of a code implies absence of the event; mitigated by restricting to individuals expected to receive all their care within one health system and enrolled for a minimum period.
- **Treatment strategies**: identifying the *unvaccinated* is the first challenge (assume no vaccine code = unvaccinated). For safety outcomes, three sensitivity analyses could be conducted: (1) a control group of women who did not receive a booster during pregnancy and were ineligible for the emulation because they had a *pre-pregnancy* booster record (assuming pre-pregnancy boosters don't affect the outcome); (2) pregnancies in the same month the prior year (assuming no temporal trends); (3) a case-crossover / case-time-control design for direction (not magnitude) of effect, restricted to events with a clear onset. A second challenge is timing vaccination relative to LMP in claims data, where, in the absence of Z3A codes, studies have often assigned fixed gestational ages (e.g., 10 weeks for all spontaneous abortions, 28 weeks for all stillbirths), risking exposure misclassification.
- **Treatment assignment**: assumed random conditional on baseline covariates (gestational age, calendar month, region, maternal age at LMP, obstetric characteristics, prior SARS-CoV-2 infection, comorbidities and their treatments, healthcare-utilization proxies). Robustness checks: negative controls (negative-control period, outcome, or population — e.g., paternal vaccination for safety) and, for events with a clear onset, case-crossover or case-time-control designs confirming the direction of the association.
- **Follow-up**: claims databases require continuous enrollment (since pregnancies are identified via end-of-pregnancy claims); conditioning on continuous enrollment (a post-assignment factor) can introduce selection bias even under the null, if vaccination is associated with continuous coverage or a successful linkage, and these are in turn associated with the outcomes (the authors hope the bias is small after adjustment for baseline variables).
- **Outcomes**: in claims databases, code-based algorithms (mostly validated, high positive predictive value); in electronic health records, ascertainment may also inspect free text; challenges are outcome misclassification and uncertain time of onset (prodromal symptoms may reduce vaccination before the recorded outcome) — explorable via probabilistic bias analysis.
- **Causal contrast (emulation)**: the observational analog of the per-protocol effect (vaccine booster vs no booster during pregnancy).
- **Data analysis (the immortal-time-bias fix)**: because observational data have *no* assignment date, time zero must be chosen so the gestational-age distribution at time zero is the same in both groups. The proposed solution is **emulation of sequential target trials with weekly recruitment**: each gestational week, identify eligible women who received a booster that week and match each to an eligible woman who did not; unvaccinated women can serve as controls for multiple weeks until they receive a booster; both members of a matched pair are censored when the control receives a booster; data are pooled across the sequential trials. The authors "proposed weekly trials considering that wider intervals are more at risk of immortal time bias, but that too fine intervals may be unnecessary or unrealistic" (p. 244).

## Identification

The framework inherits the Hernán-Robins identifying assumptions (treated as defaults; surfaced here per Tier 2 default-assumption disclosure):

- **Conditional exchangeability** (no unmeasured confounding given measured baseline covariates) — the paper's "assignment is random conditional on the baseline variables …" (p. 243). See CLAUDE.md §Disambiguation Dictionary for the Hernán-Robins ↔ Rubin terminology equivalence.
- **Positivity** — each treatment strategy has nonzero probability within covariate strata.
- **Consistency** — the observed outcome under the received strategy equals the corresponding counterfactual outcome.
- **No interference** between units.

Beyond these, the paper's central identification message is a **taxonomy of pregnancy-specific threats** and which step they affect (Abstract): (i) **censoring and competing events** (pregnancy losses) affect the *target trial itself* and thus its emulation; (ii) **confounding, immortal time, and measurement biases** affect *mostly the emulation*. The key constructive claim is that **immortal time bias is avoidable**: "immortal time bias can be avoided by aligning the start of follow-up with the gestational age at the time of the intervention, as we would do in the target trial" (p. 238, Abstract). Healthcare databases readily avoid it by starting follow-up at the gestational week of the intervention, whereas in prospective studies that enroll women already pregnant, avoiding immortal time bias requires starting follow-up at enrolment (which may be several weeks after the intervention); because pregnancy losses between the intervention and enrolment are never included, the estimates may be affected by selection bias.

## Results

This is a methods paper; its "results" are the framework, the four-type classification (Table 1), the worked COVID-19 booster specification + emulation (Table 2), and the bias taxonomy — not empirical effect estimates. The quantitative content is structural: gestational-age thresholds (12/20/37 weeks), the ≥12-month administrative-end rule (≈9 + 3 months; longer for outcomes such as neurodevelopment), the follow-up censoring rule (140 days after LMP for spontaneous abortions; 90 days after birth otherwise), and the fixed gestational ages that studies have often assigned in claims data lacking Z3A codes (10 weeks for all spontaneous abortions, 28 weeks for all stillbirths). The Discussion critiques the existing COVID-19 vaccine trials in pregnancy for studying vaccinations administered only in weeks 24-34 of gestation — "not the etiologically relevant window for implantation, placentation, and organogenesis."

## Figures

The text layer labels one figure (Figure 1, page 3); Docling extracted it with a tier-1 caption (1 page-1 journal-mark fragment in `raw/` omitted here). Table 1 is transcribed inline in Methods; the 7-component protocol table there summarises Table 2 together with the protocol text (pp. 241-242).

### Figure 1 (page 3) — recruitment vs follow-up windows
![Figure 1](../source-figures/hernandez-diaz-2022-emulating-target-trial-pregnancy/raw/fig-02-page-3.png)

*Target trial of vaccination in pregnancy during 2021 with follow-up of pregnancies throughout 2022, illustrating why requiring a "completed pregnancy" within the recruitment year would over-capture short pregnancies (spontaneous abortions, preterm births) towards the end — motivating the ≥12-month LMP-to-administrative-end rule.*

*Figure from Hernández-Díaz et al. (2022), [original source](https://doi.org/10.1097/EDE.0000000000001562). © its authors or publisher; not covered by this repository's licence.*

### Tables 1-2 (inline above)
*Table 1 = the four types of pregnancy target trials by gestational-age window (in Methods); Table 2 = specification + emulation of each protocol component for the COVID-19 booster example; summarised, not transcribed, in Methods, following the protocol text where it differs from the table.*

## Limitations

Author-stated:

1. **Some biases may be unavoidable** — e.g., bias due to missing data and residual confounding; healthcare databases "typically lack information on behavioral and lifestyle factors." (The paper hedges this as "may be unavoidable," Abstract/Discussion — not a definitive assertion.)
2. **Gestational-age ascertainment** — a reliable LMP-estimation algorithm for *pregnancy losses* "has yet to be developed"; in the absence of Z3A codes, studies have often assigned fixed gestational ages, risking exposure misclassification.
3. **Continuous-enrollment selection bias** — conditioning on continuous enrollment (needed for pregnancy identification and mother-infant linkage) is a post-assignment factor that can bias estimates even under the null, if vaccination is associated with continuous coverage or a successful linkage, and these are in turn associated with the outcomes (the authors hope the bias is small after adjustment for baseline variables).
4. **Scope of the worked example** — it treats a *simple* scenario (a point intervention + a sustained strategy of not receiving any vaccine doses during the follow-up); it makes "the simplifying assumption that confounders measured at baseline were sufficient to estimate the comparative effect of interest", yet emulating target trials of sustained treatment strategies "generally requires detailed longitudinal information on time-varying treatments and confounders, as well as the use of g-methods in the presence of treatment-confounder feedback."
5. **Competing-events handling is unsettled** — the proposed livebirth-risk + joint/conditional-probability reporting is offered "[u]ntil a consensus is reached on how to handle competing events in pregnancy trials".

## Connections

- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) — the canonical big-data TTE paper (ref 10) this framework operationalizes for pregnancy
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) — the general TTE framework; this paper is its pregnancy-specific instantiation
- [src-hernan-2020-what-if-ch22-target-trial-emulation](src-hernan-2020-what-if-ch22-target-trial-emulation.md) — textbook treatment of TTE
- [src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments](src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments.md) — g-methods for the sustained dynamic strategies that the Discussion says the framework can be applied to but that the worked example does not cover
- [src-hansford-2026-design-related-biases-target-trial-framework](src-hansford-2026-design-related-biases-target-trial-framework.md) — design-related biases (incl. immortal time bias) in the TTE framework
- [src-cashin-2025-target-statement-transparent-reporting-tte](src-cashin-2025-target-statement-transparent-reporting-tte.md) — TARGET reporting guideline; shares the ITT + per-protocol estimand structure
- [ip-weighting](../methods/ip-weighting.md) (uses) — IPW for adjusting selection bias (loss to follow-up, protocol deviation)
- [consistency](../assumptions/consistency.md) (assumes) — counterfactual consistency under the emulated strategies
- Pitfall: [immortal-time-bias](../pitfalls/immortal-time-bias.md) (contradicts) — the central preventable bias this framework targets
- Estimand: [intention-to-treat](../estimands/intention-to-treat.md) (assumes), [per-protocol](../estimands/per-protocol.md) (assumes) — the two causal contrasts of interest (the paper does not designate either as primary)
- Assumption: [positivity](../assumptions/positivity.md) (assumes)
- Related source (in this batch): Chiodo et al. (2023) "Emulating a Target Trial in Perinatal Pharmacoepidemiology" (paper #3) — companion perinatal-pharmacoepi methods piece
- Related source (in this batch): Chiu et al. (2020) "Effects of intergenerational exposure interventions" (paper #5) — applies these ideas to adolescent outcomes
- Related source (not yet ingested): Hernán & Robins (2017) *NEJM* "Per-Protocol Analyses of Pragmatic Trials" (ref 27) — the per-protocol-effect basis

## Common confusions

Per CLAUDE.md Disambiguation Dictionary (Tier 1 Q4 mandatory):

- **ITT vs Per-protocol** — The paper's target trial specifies both as its causal contrasts of interest, without designating either as primary (its emulation targets only the observational analog of the per-protocol effect) and is explicit about the distinction: the ITT effect compares groups *as assigned* (ignoring adherence), while the per-protocol effect compares them under sustained adherence — emulated by censoring at deviation and adjusting for adherence predictors (the "[o]bservational analog of the per-protocol effect"). In the target trial, neither is read off naively: ITT requires loss-to-follow-up adjustment, per-protocol additionally requires adherence-predictor adjustment.
- **Confounding vs Selection bias** — The paper separates the two threats structurally: *confounding* arises from non-comparable treatment groups (handled by baseline-covariate adjustment and matching; the paper lists residual confounding among the biases that may be unavoidable), whereas *selection bias* arises from conditioning on post-assignment factors such as continuous enrollment or loss to follow-up. Immortal time bias is treated as a design/time-zero problem distinct from both.
- **Conditional exchangeability vs No unmeasured confounding** — the assignment-is-random-conditional-on-baseline-covariates assumption is the exchangeability condition; the paper's worry that "[v]accinated and unvaccinated individuals may differ on risk factors not recorded in the database" is precisely the *no unmeasured confounding* reading of the same assumption.

## Quotes

> "immortal time bias can be avoided by aligning the start of follow-up with the gestational age at the time of the intervention, as we would do in the target trial." (p. 238, Abstract)

> "Lack of attention to gestational age at enrollment is a common source of confusion in pregnancy studies." (p. 239)

> "because exposed embryos with the malformation die before the malformation is diagnosed, the target trial may find a lower risk of the malformation in exposed livebirths than in unexposed livebirths. The inference would then be that the intervention reduces the risk of the malformation when it increases it." (p. 240, on terathanasia)

> "Like periconceptional trials, periconceptional interventions may be specified but not easily implemented." (p. 241)

> "explicitly emulating target trials helps reduce bias, improves the interpretability of effect estimates, and clarifies the nature of the remaining challenges to estimate the effects of interventions initiated during pregnancy." (p. 245, Conclusion)

## Open Questions

1. How does the proposed sequential-trial-emulation-with-weekly-recruitment-and-matching compare, in finite-sample bias and efficiency, with other immortal-time-bias remedies (e.g., landmark analysis, clone-censor-weight without the sequential structure)?
2. The competing-events reporting recommendation (livebirth risk + joint/conditional neonatal probabilities) is offered pending consensus — how does it relate to the separable-effects / total-vs-direct-effect framing of competing events (Young, Stensrud, Tchetgen Tchetgen, Hernán 2020, ref 16)?
3. For the per-protocol effect under *dynamic* sustained strategies, the paper defers to g-methods — what time-varying confounders are realistically measurable in claims databases during pregnancy, and how sensitive are estimates to their omission?
4. How well do the three treatment-strategy sensitivity analyses (pre-pregnancy-booster controls, prior-year controls, case-crossover) actually bound the bias from misclassifying unvaccinated women, and can they be triangulated formally?

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-21 — [hardening-sweep] (full-80 batch4, audit-only — status stays ai-verified): 1 page-locator fix. §Identification conditional-exchangeability quote ("assignment is random conditional on the baseline variables …") page-cite corrected `(p. 242)` → `(p. 243)`, confirmed against the PDF running-header page numbers. Beyond-cosmetic (numeric page token) → page appended to `cross-verify-queue.md` (stale-reverify); GPT /cross-verify deferred to the end-of-run stale-reverify phase. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch4.md`.
- 2026-06-22 — [cross-verify] Stale-reverify GPT /cross-verify gate (verifier codex(gpt-5.5), 3 chunks, 2 rounds) re-verifying the 2026-06-21 hardening-sweep batch4 fix + the 2026-06-18 slug-drift edit. CONVERGED round 2. Round 1 surfaced 1 beyond-sweep fix (re-verified vs source + the page's own Table 1): §Methods eligibility gestational-age caps `≤12 wk … ≤20 wk` → `<12 wk … <20 wk` (source says "before 12 weeks" / "before 20 weeks", strictly <; the page's own Table 1 rows already use "before 12/20 weeks" — the parenthetical `≤` was both a source-boundary error and an internal inconsistency). Round 2 0 confirmed: Table-1 "Four types" is source-faithful (the source prose enumerates 4 base trial types; the "Early or late pregnancy" row is the source Table 1's own disjunctive designation for preterm-delivery/stillbirth, self-signalled by "or"); the Conclusion quote is verbatim from source p.245 (codex had compared it to the shorter abstract on p.238); "no positive SARS-CoV-2 test" is verbatim from the source body (the source itself carries both that phrasing and Table 2's "no active infection") — all REFUTED. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch4.md` §8 (stale-reverify outcome). Stays ai-verified.

</details>
