---
title: "Emulating a Target Trial in Perinatal Pharmacoepidemiology: Challenges and Methodological Approaches"
type: source
tags:
  - TTE
  - perinatal
  - pharmacoepidemiology
  - pregnancy
  - immortal-time-bias
  - prevalent-user-bias
  - depletion-of-susceptibles
  - treatment-decision-design
  - confounding-by-indication
  - competing-events
  - sequential-trial-emulation
  - time-zero
  - causal-inference
  - observational
created: 2026-06-16
last_updated: 2026-12-26
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-16
audited_by: opus-confirming-ci-audit-v1
cross_model_verified_by: codex(gpt-6.1-sol)
cross_model_verified_on: 2026-11-11
sources:
  - chiodo2023emulatingtargettrial
citation_key: chiodo2023emulatingtargettrial
study_design: methods-paper
doi: 10.1007/s40471-023-00339-7
paradigm: Robins
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-11-11 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-26, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1007/s40471-023-00339-7](https://doi.org/10.1007/s40471-023-00339-7)

# Emulating a Target Trial in Perinatal Pharmacoepidemiology: Challenges and Methodological Approaches

**Chiodo S, Tailor L, Platt RW, Wood ME, Grandi SM.** *Current Epidemiology Reports.* 2023;10:275-285. doi:10.1007/s40471-023-00339-7

## TL;DR

A review (narrative in style, by this page's reading) of how target trial emulation (TTE) is — and should be — applied in **perinatal pharmacoepidemiology** (estimating medication safety/effectiveness during pregnancy from observational healthcare databases, since RCTs systematically exclude pregnant people). From n = 9 identified studies (2018-2023; 5 emulations + 4 methodological-guidance papers, one a preprint), the review maps the field's recurring **challenges** — assessing eligibility with limited historical data, anchoring **time zero**, **immortal time bias**, **prevalent-user bias / depletion of susceptibles**, exposure/outcome ascertainment, **competing events** (left open), and **confounding by indication** — to concrete **mitigation strategies**: restricting to continuously-enrolled individuals, emulating **sequential nested target trials** (e.g., one per gestational week), the **treatment decision design**, intention-to-treat anchoring, and confounder-adjustment methods (incl. high-dimensional propensity scores and machine learning). A recurring worked example is Caniglia et al.'s antibiotic-initiation/preterm-delivery study.

## Background

RCTs are the recognized gold standard for causal effects, but pregnant individuals are systematically excluded for ethical reasons (unknown medication safety, potential harm to the birthing person and the fetus), leaving the safety/efficacy of medications used in pregnancy uncertain. Healthcare databases (EMR, administrative claims) are therefore widely used, but observational comparative-safety analyses are "susceptible to common biases including confounding, selection, misclassification, and immortal time" (p. 276). Hernán and colleagues' **target trial emulation** (ref 9 = Hernán & Robins 2016, big-data TTE) addresses both the feasibility gap and these biases by explicitly mimicking a hypothetical pragmatic trial. The review notes perinatal pharmacoepi has *unique* challenges: identifying pregnancies, the short timescale of pregnancy, time-dependent sensitive exposure/outcome windows defined by gestational age, varying gestation lengths, and left censoring/truncation — all of which can introduce time-related biases if not considered in the design and analysis.

## Methods

### The review's methodology
A literature search in Medline, EMBASE, and PubMed from inception to **May 2023**, with terms `("Pregnancy"[Mesh] OR perinatal OR neonatal OR childbirth OR obstetrics) AND ("target trial" OR "target trials")`; titles/abstracts screened by one reviewer (SC) in Covidence + manual reference-list searching. **Nine articles** (published 2018-2023, including one preprint) on TTE in perinatal pharmacoepi were identified: **five** emulations evaluating medication effectiveness/safety in pregnancy and **four** providing methodological guidance. The review highlights select examples (full descriptions in Online Table 1, supplementary).

### The TTE 7-component protocol (per Hernán-Robins, ref 9)
The review states a target trial and its emulation require a protocol with seven components: (1) participant eligibility; (2) assigned treatment strategies, including specific start and end times; (3) assignment procedures; (4) start and duration of follow-up; (5) primary outcome; (6) causal comparisons of interest; (7) analytical plan.

## Identification

The review's identification logic centres on achieving **exchangeability without randomization** plus **time-related-bias mitigation by design**:

- **Exchangeability via confounder adjustment**: in emulated trials, exchangeability is approached "through the careful adjustment of confounders measured prior to cohort entry" using matching, standardization, propensity-score methods (matching/adjustment/IPW), g-estimation, and targeted maximum likelihood estimation (adjusting for baseline and, when relevant, time-varying confounders) (p. 282).
- **Confounding by indication is a major identification concern**: disease severity can drive both medication use and outcomes, and may be missing from the data. Two worked examples:
  - **Meyer et al. (2022)** evaluated anti-tumor-necrosis-factor (anti-TNF) continuation after 24 weeks of pregnancy using a French national administrative database lacking clinical/biomarker data (C-reactive protein, fecal calprotectin); the inability to capture disease severity "may have induced confounding by indication and a lack of exchangeability". *(The review's prose labels the condition "irritable bowel syndrome (IBS)"; the title of the cited study [ref 14] says "women with **inflammatory bowel disease**"; reported here per the cited study.)*
  - **Caniglia antibiotic study**: inability to adjust for the indications (such as maternal infection) may have resulted in residual confounding, comparing infected-and-treated against an untreated group, some of whom may have had infections; since infection is associated with preterm delivery, this could make antibiotics "appear more harmful".
- **Time-zero / eligibility / assignment alignment** minimizes the potential for time-related and selection biases: "the alignment of eligibility criteria, treatment assignment, and time zero in target trials minimizes the potential for inducing time-related biases and selection bias" (p. 276). The review notes that even with perfect alignment, causal inference can still be biased "if treatment assignment is not independent of baseline covariates" (pp. 276–277).
- **High-dimensional propensity scores / machine learning** are noted as improving on standard approaches to confounder adjustment; for rare exposures/outcomes, algorithms such as random forests or neural networks may help to identify important predictors.

## Results

The review's substantive output is a **challenge → mitigation** taxonomy with worked examples.

### Eligibility, cohort entry, and start of follow-up
- **Limited historical data** in claims/administrative databases makes assessing eligibility based on obstetric history (e.g., nulliparity) hard, risking selection bias from systematic exclusion of subgroups. Common mitigation: restrict to individuals receiving **continuous care** from one provider/system — but this may improve internal validity at the expense of **external validity** (individuals who are in regular contact with the healthcare system may be healthier).
- **Time zero** must be precisely defined. For **point exposures with multiple eligible time points** (e.g., antibiotics administrable repeatedly), two strategies: (1) choose a single eligible time point (first or random); (2) use all eligible time points within an individual, or a large subset of them → emulate **multiple sequential nested trials** (e.g., one per gestational week), with eligible time points kept within the etiologically relevant exposure window.
- **Prevalent users of chronic medications** (e.g., antidepressants): time-zero alignment is more complex; risk of **prevalent-user bias** via **depletion of susceptibles** (higher-risk individuals removed from the at-risk population). Mitigations: stratified analysis of new vs prevalent users; the **treatment decision design** (Brookhart 2015, ref 25; described for pregnancy by Wood et al. 2023, ref 11) — anchoring time zero at clinical decision points (lab results, encounters) and aligning treatment assignment with the diagnostic criteria that make a person treatment-eligible; for the antihypertensive example, stratifying randomization by pre-pregnancy use.

### Immortal time bias
Often arises from misalignment of treatment initiation and start of follow-up: the interval between time zero and treatment initiation is misclassified as "exposed" person-time, during which the exposed cannot (by design) experience the outcome (Fig. 1). Worked example — **Caniglia et al. (2023)** (antibiotic initiation 24-37-week gestation, preterm delivery): the authors emulated **a sequence of nested target trials at each gestational week from 24 to 36 weeks (13 sequential trials, 1-week enrolment each)**, pooling estimates. A **time-fixed** exposure definition (initiation any time in 24-37 weeks) produced a **spuriously protective** risk ratio; the sequential-nested approach instead suggested a small **increased** risk of preterm delivery (though likely confounded by indication, as bacterial-infection data were unavailable). General mitigations: align time zero with treatment initiation; sequential nested trials; an **intention-to-treat** approach (ignores post-baseline treatment changes), which, "particularly when treatment is anchored to time zero, can potentially mitigate the risk of immortal time bias"; the treatment decision design (assigns time zero independent of prescription-fill timing).

### Exposure assessment
Timing of medication initiation/discontinuation may be unrecorded; pregnant people self-discontinue and/or are less adherent than non-pregnant populations; **dynamic treatment regimens** (decision rules adjusting treatment to evolving health, e.g., HIV therapy) complicate exposure assignment. Worked example — **Caniglia et al. (2018)** (pre-conception ZDV/3TC/NVP vs TDF/FTC/EFV for HIV, adverse birth outcomes): used **historical and contemporaneous comparisons** to address time-varying confounding in dynamic treatment scenarios.

### Outcome assessment
Observational perinatal studies are often restricted to pregnancies with a *documented outcome*, excluding unrecorded early losses, which could potentially introduce selection bias (worked example: Chiu et al. 2022, IUI vs assisted reproductive technology, with pregnancies identified by codes for abortion, termination, stillbirth or live birth). **Competing events** (pregnancy loss for a preterm-birth outcome) are an important concern, but "questions surrounding the appropriate method to account for competing events, particularly how to interpret causal estimands resulting from methods to deal with these events, remain" — an in-depth estimand discussion is explicitly beyond the review's scope.

## Figures

The text layer labels two figures (Fig. 1-2); both are vector schematics extracted as uncaptioned images among 12 sub-threshold page fragments — the two substantive schematics were identified by bbox area and visually verified against the source. Online Table 1 lives in the supplementary file.

### Figure 1 (page 5) — immortal time bias schematic
![Figure 1](../source-figures/chiodo-2023-tte-perinatal-pharmacoepidemiology/raw/fig-06-page-5.png)

*A hypothetical target trial of medication use in pregnancy showing how immortal time bias is induced by misalignment of time zero and treatment initiation: the interval from start of follow-up to treatment initiation among exposed individuals (dotted red line) is misclassified as "exposed" person-time, during which the exposed group cannot experience the event.*

*Figure from Chiodo et al. (2023), [original source](https://doi.org/10.1007/s40471-023-00339-7). © its authors or publisher; not covered by this repository's licence.*

### Figure 2 (page 7) — sequential nested target trials schematic
![Figure 2](../source-figures/chiodo-2023-tte-perinatal-pharmacoepidemiology/raw/fig-09-page-7.png)

*Hypothetical emulation of a series of sequential nested target trials at each gestational week from conception to 36-week gestation (so the printed caption; the figure itself numbers the nested trials 1 to 37); individuals not initiating treatment and remaining eligible can contribute to multiple trials until they initiate treatment, experience the outcome, or reach delivery; researchers can align the trial sequence with the etiologically relevant exposure window.*

*Figure from Chiodo et al. (2023), [original source](https://doi.org/10.1007/s40471-023-00339-7). © its authors or publisher; not covered by this repository's licence.*

### Online Table 1 (supplementary)
*Detailed description of the nine identified articles (not extracted here).*

## Limitations

Author-acknowledged and inherent:

1. **Competing-events estimands out of scope** — the review flags that how to interpret causal estimands under competing events remains unsettled and defers an in-depth treatment (refs 34-37).
2. **Generalizability cost of the continuous-care restriction** — a commonly used remedy for missing-history selection bias may improve internal validity at the expense of external validity (individuals who are in regular contact with the healthcare system may be healthier and have better access to care, and so may not reflect the target population), mirroring the RCT internal-vs-external-validity tension.
3. **Narrative-style synthesis (this page's characterisation; the review does not label its own type)** — the review focuses on *select examples* from the nine studies to illustrate challenges, rather than exhaustively analyzing all.
4. **Confounding by indication can be hard to address** — when the data lack disease-severity markers (CRP/calprotectin) or data on the indication (bacterial infection), residual confounding can persist despite correct TTE design (alignment minimizes the potential for time-related and selection biases, p. 276, but inference may still be biased if treatment assignment is not independent of baseline covariates, p. 277).

## Connections

- [src-hernandez-diaz-2022-emulating-target-trial-pregnancy](src-hernandez-diaz-2022-emulating-target-trial-pregnancy.md) — the COVID-pregnancy TTE methods paper (ref 5•), heavily drawn on for time-zero anchoring + point-exposure strategies
- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) — the TTE framework + 7-component protocol (ref 9) this review applies
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) — the general TTE framework
- [src-hernan-2020-what-if-ch22-target-trial-emulation](src-hernan-2020-what-if-ch22-target-trial-emulation.md) — textbook TTE
- [src-hansford-2026-design-related-biases-target-trial-framework](src-hansford-2026-design-related-biases-target-trial-framework.md) — design-related biases (immortal time, prevalent-user) in the TTE framework
- [src-young-2014-natural-value-of-treatment-interventions](src-young-2014-natural-value-of-treatment-interventions.md) — the *natural value of treatment* / dynamic-regime methodology (Young et al. 2014, a different paper), adjacent to the review's dynamic-treatment-regimen discussion; for competing-events estimands the review cites refs 34-37, of which ref 34 = Young et al. 2020 (no vault page yet)
- [ip-weighting](../methods/ip-weighting.md) (uses) — one of the confounder-adjustment methods the review lists for exchangeability
- [consistency](../assumptions/consistency.md) (assumes) — counterfactual consistency under the emulated strategies (a vault-level link, not a statement made in the review)
- Pitfall: [immortal-time-bias](../pitfalls/immortal-time-bias.md) (contradicts) — a central preventable bias the review targets
- Pitfall: [prevalent-user-bias](../pitfalls/prevalent-user-bias.md) (contradicts) — depletion-of-susceptibles bias the treatment decision design mitigates
- Estimand: [intention-to-treat](../estimands/intention-to-treat.md) (assumes) — the ITT approach as a potential immortal-time-bias mitigation
- [src-wood-2023-treatment-decision-design](src-wood-2023-treatment-decision-design.md): Wood ME, Latour CD, Petito LC (2023) "Treatments for pregestational chronic conditions during pregnancy: emulating a target trial with a treatment decision design" (ref 11; arXiv:2305.13540) — the treatment-decision-design preprint = Batch-1 paper #4
- Related source (in this batch): Chiu et al. (2020) "Effects of intergenerational exposure interventions" (paper #5)

## Common confusions

Per CLAUDE.md Disambiguation Dictionary (Tier 1 Q4 mandatory):

- **Confounding vs Selection bias** — The review structurally separates the two: *selection bias* can arise from missing eligibility history (for which continuous-care restriction is a common remedy, at a possible cost in external validity) and could potentially arise from restricting to documented pregnancy outcomes (conditioning on post-baseline/future events), whereas *confounding (by indication)* arises when disease severity, or an indication such as infection, is related to both medication use and outcome and cannot be adjusted for. Immortal time bias is treated separately, as a *time-related* bias (misclassified person-time).
- **ITT vs Per-protocol** — The review highlights the **intention-to-treat** approach (ignoring post-baseline treatment changes) as a potential *immortal-time-bias* mitigation, "particularly when treatment is anchored to time zero" (p. 280); this is distinct from a per-protocol contrast (in general TTE usage, not stated in this review, a per-protocol contrast would censor at deviation and require adherence-predictor adjustment) — the review does not center per-protocol estimation.
- **Conditional exchangeability vs No unmeasured confounding** — The review treats "confounding by indication" as a threat to "exchangeability" (approached by confounder adjustment) (p. 282). Reading the worry that databases lack disease-severity markers as the *no-unmeasured-confounding* form of the same exchangeability condition, in the Hernán-Robins sense, is this page's inference and is not stated by the review.

## Quotes

> "researchers need to provide a clearly defined protocol for both the hypothetical trial and its emulation using observational data with seven key components, including (1) participant eligibility; (2) the assigned treatment strategies, including their specific start and end times; (3) assignment procedures; (4) the start and duration of the follow-up period; (5) the primary outcome of interest; (6) the causal comparisons of interest; and (7) the analytical plan" (p. 276)

> "This bias arises when the treatment is initiated after the start of follow-up, and the period between the start of follow-up (time zero) and treatment initiation is classified as "exposed" person-time" (p. 279, on immortal time bias)

> "the risk ratio (RR) using a time-fixed definition found a spuriously protective effect of antibiotics for preterm delivery" (p. 280, the Caniglia example)

> "[the treatment decision design] anchors time zero at relevant decision points based on lab results or clinical encounters and aligns treatment assignment with the diagnostic criteria that render an individual eligible for treatment" (p. 278)

> "questions surrounding the appropriate method to account for competing events, particularly how to interpret causal estimands resulting from methods to deal with these events, remain ... a more in-depth discussion of possible estimands, particularly in the setting of competing events, is beyond the scope of this paper" (p. 282)

## Open Questions

1. How does the **treatment decision design** (Brookhart 2015; Wood et al. 2023) generalize across chronic-condition / drug pairs beyond antihypertensives and antidepressants, and how does it compare quantitatively to the sequential-nested-trials approach for the same question?
2. The review defers competing-events estimands — how would the separable-effects / total-vs-controlled-direct-effect frameworks (Young et al. 2020, ref 34; Stensrud) concretely change the interpretation of, say, a preterm-birth analysis with pregnancy loss as a competing event?
3. When does adding high-dimensional propensity scores / machine learning to confounder adjustment actually reduce confounding-by-indication bias (vs merely adding proxies) in rare perinatal exposures, and how is that validated without a gold-standard severity measure?
4. For dynamic treatment regimens in pregnancy (e.g., HIV therapy), what longitudinal data are realistically available in claims databases to support g-methods, and how sensitive are estimates to unmeasured time-varying severity?

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-21 — [hardening-sweep] (full-80 batch3, audit-only — status stays ai-verified; beyond-cosmetic edit → queued for stale-reverify): 1 confirmed provenance-clarity fix — §Connections the `[[src-young-2014-natural-value-of-treatment-interventions]]` link carried the parenthetical "(ref 34 = Young et al. 2020)", which (under this page's convention that "(ref N)" names the *linked* paper) implied the 2014 vault page IS ref 34; in fact ref 34 = Young et al. 2020 (a different, competing-events paper, *Stat Med* 2020;39(8):1199–236, no vault page yet). Reworded to disambiguate the 2014 adjacency link from the review's 2020 ref. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch3.md`.

</details>
