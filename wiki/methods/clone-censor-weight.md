---
title: "Clone-censor-weight"
type: method
tags: [clone-censor-weight, cloning, CCW, IPCW, grace-period, artificial-censoring, TTE, target-trial-emulation, immortal-time-bias, per-protocol, observational]
created: 2026-11-06
last_updated: 2026-12-29
status: cross-verified
audit_scope: facts-only
audited_on: 2026-12-22
audited_by: CI-wiki-audit-v0.25
cross_model_verified_by: codex(gpt-6)
cross_model_verified_on: 2026-12-29
sources: [hernan2020causalinferencewhat, hernan2016usingbigdata, maringe2020reflectionmodernmethods, lin2026immortaltimebias, hansford2026identifyingavoidingdesign, fu2026startingrightaligning, hernan2025structuraldescriptionbiases, brown2026continuingglucagonlikepeptide1, chiu2024metforminusefirst, huybrechts2025modernevidencegeneration]
paradigm: Robins
estimand: per-protocol
drafted_by: claude(claude-opus-5-5)
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-29 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

# Clone-censor-weight

## TL;DR

**Clone-censor-weight (CCW)** is a way to emulate a target trial when an individual's data at time zero are compatible with more than one treatment strategy, for example under a grace period for initiation. Each individual is cloned into every compatible strategy, each clone is artificially censored when its observed treatment stops being compatible with its assigned strategy, and weights correct for the selection that this censoring can introduce (Hansford et al. 2026 source page, § Background and § Identification; Lin et al. 2026 source page, § Methods; Maringe et al. 2020 source page, § Background). Hernán et al. 2025 list it alongside changing the causal question and the plug-in g-formula (Hernán et al. 2025 source page, § Methods), and Hansford et al. 2026 alongside redefining the strategies, with sequential trial emulation as a more efficient way to use several eligible times within that approach (Hansford et al. 2026 source page, § Background and § Results). The framework is on [target-trial-emulation](target-trial-emulation.md); time zero on [time-zero](../concepts/time-zero.md); the bias the method prevents on [immortal-time-bias](../pitfalls/immortal-time-bias.md).

## How it works

- **Clone.** Fu et al. 2026 describe the step as to "make as many copies (clones) of an individual's data as the number of compatible strategies" and assign each clone to a different strategy (Fu et al. 2026 source page, § Methods). Hansford et al. 2026 define the method as used where "baseline information alone is insufficient to classify individuals into a treatment strategy" (Hansford et al. 2026 source page, § Background).
- **Censor.** A clone is censored when its data stop being consistent with its assigned strategy (Hernán & Robins 2016 source page, § Methods, p. 762). In Maringe et al.'s surgery example, clones in the no-surgery arm are censored at the time of surgery within the 6 months, and clones in the surgery arm are censored at 6 months if no surgery has occurred (Maringe et al. 2020 source page, § Methods). The Maringe et al. page reports the paper stressing that this censoring "is not the same as censoring due to loss to follow-up or administrative censoring" (Maringe et al. 2020 source page, § Quotes, p. 1726).
- **Weight.** The potential bias from this likely informative censoring needs to be corrected by appropriate adjustment for time-varying factors, for example by inverse probability weighting (Hernán & Robins 2016 source page, § Methods, p. 762). The sources describe what the censoring induces or reflects differently: a selection bias (Maringe et al. 2020 source page, § Background), which Hansford et al. say the censoring may induce if adherence is differential between the strategies (Hansford et al. 2026 source page, § Identification), censoring that "reflects confounding over time" in a sentence the Maringe et al. page quotes (§ Quotes, p. 1726), and potential confounding arising from censoring after cloning (Brown et al. 2026 source page, § Methods). This page does not choose between the terms.

**Deaths before deviation count in both strategies.** If an individual dies during the grace period while the data are still consistent with both strategies, both clones have died and the death is assigned to both strategies, which prevents the bias that could arise if grace-period events were systematically assigned to one strategy only (Hernán & Robins 2016 source page, § Methods, p. 762).

**What the third step is.** Maringe et al. and Lin et al. use inverse-probability-of-censoring weights (IPCW) (Maringe et al. 2020 source page, § Methods; Lin et al. 2026 source page, § Methods), and Brown et al. use what they call censoring weights (Brown et al. 2026 source page, § Methods). Chiu et al. 2024 censor at deviation and standardise the risk estimates to the baseline covariates, adjusting for baseline covariates only (Chiu et al. 2024 source page, § Methods and § Identification). Fu et al. name the plug-in g-formula as an alternative for the per-protocol analysis (Fu et al. 2026 source page, § Identification), and Hernán et al. 2025 list the plug-in g-formula as a separate approach from cloning (Hernán et al. 2025 source page, § Methods).

The Maringe et al. page states that cloning makes the arms identical at diagnosis, removing confounding at baseline only, so that exchangeability holds at baseline by construction (Maringe et al. 2020 source page, § Methods and § Identification).

**Variance.** Fu et al. describe the analysis as accounting for the repeated use of the same individual, for example by robust variance estimation or bootstrapping (Fu et al. 2026 source page, § Methods), and Maringe et al. bootstrap with 1000 replicates because model-based standard errors are underestimated by the artificial increase in the number of events (Maringe et al. 2020 source page, § Methods).

## Grace periods

*What If* Ch 22 describes a grace period as a period during which initiation is still considered "immediate" (*What If* Ch 22 source page, § Methods, Fine Point 22.5), and Hernán & Robins 2016 as time allowed between assignment and actual treatment initiation; a 3-month grace period redefines the strategies as initiating therapy within 3 months of eligibility versus never initiating, so an individual who starts in month 3 has data consistent with both strategies in months 1 and 2 (Hernán & Robins 2016 source page, § Methods, pp. 761-762).

| Source | Strategy the grace period governs |
|---|---|
| Maringe et al. 2020 | Surgery within 6 months of diagnosis versus no surgery within 6 months (§ Methods) |
| Chiu et al. 2024 | Discontinue metformin and initiate insulin versus continue metformin and add insulin, in each case with no other antidiabetics and within 90 days of the last menstrual period (§ Methods) |
| Fu et al. 2026 | Start metformin within 3 months and continue use unless contraindications arise versus never start metformin unless an absolute indication arises (§ Results, Table 1, target trial 3) |
| Brown et al. 2026 | **Continuation**: at least 1 dispensation from the last menstrual period until the end of the remaining supply plus 6 weeks (§ Methods) |
| Lin et al. 2026 (preprint) | **Completion** of a 3-dose series, with the 3rd dose by 365 days after time zero (§ Methods) |

Without cloning, assigning individuals by treatment observed later in the window can misclassify deaths that occur before treatment starts into the comparator and so can create immortal time (Hernán et al. 2025 source page, § Results; Hansford et al. 2026 source page, § Results). Hernán & Robins 2016 also name random assignment of each individual to one compatible strategy (Hernán & Robins 2016 source page, § Methods), which Hernán et al. 2025 call less efficient (Hernán et al. 2025 source page, § Methods). Huybrechts et al. 2025 note that if the outcome can occur only after the grace period, identifying the strategy by the end of the period suffices and no cloning is needed (Huybrechts et al. 2025 source page, § Results, §4.2).

**Making a grace-period strategy well defined.** The Brown et al. supplement states: "For grace period treatment strategies to be well-defined, the intervention probability of treatment in each interval of the grace period must be specified" (Brown et al. 2026 source page, § Quotes, Supplement p. 3), citing Cain et al. 2010 and Wanis et al. 2024 (same page, § Identification). The authors set that probability for each week from the observed frequency of treatment by week after dispensation and by weeks' supply in the year prior to the last menstrual period, and it enters the numerator of the censoring weights (same page, § Methods).

**Consequence for the estimand.** With grace periods nearly every individual contributes a clone to each strategy, so the intention-to-treat effect cannot be estimated (*What If* Ch 22 source page, § Methods, Fine Point 22.5); because each individual may be assigned to many or even all strategies at baseline, analyses with a grace period at baseline are geared towards a per-protocol effect (Hernán & Robins 2016 source page, § Methods, p. 762). The sources' reasons are compared on [intention-to-treat](../estimands/intention-to-treat.md) (§ When the ITT effect cannot be emulated: cloning and grace periods).

## Estimand

`estimand: per-protocol`. Fu et al. write that when clones are assigned to different strategies "the effect of treatment assignment is not relevant because the groups are identical at time zero, and the effect of interest is typically a per protocol effect" (Fu et al. 2026 source page, § Results). Hernán et al. 2025 write that cloning, like their other recommended approaches, needs adjustment for baseline confounders to estimate the effect of assignment to treatment strategies and further adjustment for time-varying confounders to estimate the effect of adherence to the strategies (Hernán et al. 2025 source page, § Limitations). Maringe et al. target the per-protocol effect because observational data carry no information on the planned treatment (Maringe et al. 2020 source page, § Quotes, p. 1722); Brown et al., Chiu et al. and Lin et al. state a per-protocol contrast (Brown et al. 2026 source page, TL;DR; Chiu et al. 2024 source page, TL;DR; Lin et al. 2026 source page, § Methods). Lin et al. report a weighted Cox hazard ratio but write that it "is a model-based per-protocol contrast and should not automatically be interpreted as a causal effect" (Lin et al. 2026 source page, § Quotes, p. 2).

## Identifying assumptions

- **Maringe et al. 2020** list four assumptions for IPCW after cloning: no unmeasured confounders of treatment assignment and deviation, correct specification of the weight models, positivity, and consistency (Maringe et al. 2020 source page, § Identification). The page records positivity in the paper's terms, as a non-zero probability of deviating from the protocol at all follow-up times of the grace period and for each patient (same page, § Identification), and the Discussion's view that positivity usually holds if the inclusion criteria are defined appropriately, the authors, having restricted to older NSCLC patients still potentially eligible for surgery, believing that every included patient had a non-null probability of either receiving surgery or not (same page, § Identification).
- **Brown et al. 2026** do not use the words exchangeability, positivity or consistency. They state: "We assume treatment assignment is as if random within levels of time since last dispensation, last weeks' supply, and baseline covariates." (Brown et al. 2026 source page, § Quotes, Supplement Table 1, p. 4); the source page maps that statement to conditional exchangeability, positivity to the censoring-weight denominator and consistency to the well-defined grace-period strategy, as the page's mappings, not the authors' (Brown et al. 2026 source page, § Identification and § Connections).
- **Chiu et al. 2024** assume that adjustment for baseline covariates suffices for censoring at protocol deviation and loss to follow-up (Chiu et al. 2024 source page, § Identification).

Confounding can remain after cloning: Lin et al. flag confounding as a residual threat (Lin et al. 2026 source page, § Limitations), Maringe et al. note that the confounding that the informative censoring introduces can be addressed with censoring weights only if all confounders are measured, which is difficult to assess in practice, and that unmeasured factors such as social support and postoperative care may confound the surgery–survival relationship (Maringe et al. 2020 source page, § Identification), Chiu et al. state possible residual confounding by glycemic control and body mass index (Chiu et al. 2024 source page, § Limitations), and Brown et al. state potential residual confounding by prior glycemic control and that time-varying confounding related to use of other antidiabetic medications might be present (Brown et al. 2026 source page, § Limitations).

## Limitations

- **Variance estimation.** Maringe et al. call for further work on a variance estimator, since the bootstrap can be computationally intensive for large datasets and model-based errors are distorted by the artificial inflation of events (Maringe et al. 2020 source page, § Limitations).
- **Multiple imputation with the bootstrap.** Maringe et al. note that multiple imputation combined with the bootstrap required for cloning can be challenging and very computationally intensive (Maringe et al. 2020 source page, § Limitations).
- **Hazard ratios.** Maringe et al. state that hazards are likely non-proportional due to the design and cloning, so a Cox proportional-hazards model would be inappropriate, and that the hazard ratio cannot have a causal interpretation, being an average of conditional time-specific effects from a cohort changing over time (Maringe et al. 2020 source page, § Limitations).
- **Confounding can remain.** Lin et al. frame CCW as a design-stage solution to immortal time bias (Lin et al. 2026 source page, § Identification), while they, Maringe et al., Chiu et al. and Brown et al. note that confounding can still bias the result (§ Identifying assumptions).
- **Sensitivity to the weight model.** In their preprint, Lin et al. report that estimates "changed with unstabilized weights and across random forest specifications" and write that "[f]lexible models do not replace careful TTE design, weight diagnostics, or sensitivity analyses" (Lin et al. 2026 source page, § Limitations); they add that "[s]tabilized weights may reduce extreme-weight influence but do not replace these checks" (Lin et al. 2026 source page, § Quotes).

## Paradigm note

`paradigm: Robins`, hedged. Five-question mantra: candidates Rubin / Pearl / Robins / hybrid; authority = the source pages this page cites; cheap check = their frontmatter `paradigm:` field, which reads `Robins` on six (Hernán and Robins 2020 What If Ch 22, Hernán and Robins 2016, Maringe et al. 2020, Fu et al. 2026, Brown et al. 2026, Chiu et al. 2024 source pages), `hybrid` on two (Lin et al. 2026, Hansford et al. 2026 source pages) and is absent on two (Hernán et al. 2025, Huybrechts et al. 2025 source pages). Maringe et al. take the weighting step from Robins et al.'s marginal-structural-model machinery (Maringe et al. 2020 source page, § Background). Independence is limited: the tags are the vault's classifications of whole papers, not of this method, so the assignment is hedged; `confidence_in_my_understanding` is already `low`. `estimand: per-protocol` is a scalar because Maringe et al., Brown et al., Chiu et al. and Lin et al. state a per-protocol contrast (§ Estimand).

## Connections

- [target-trial-emulation](target-trial-emulation.md) — the framework; cloning handles data compatible with more than one strategy.
- [time-zero](../concepts/time-zero.md) — strategies not yet distinguishable at time zero; the placement of sequential emulation across sources.
- [immortal-time-bias](../pitfalls/immortal-time-bias.md) — the bias cloning prevents.
- [per-protocol](../estimands/per-protocol.md) — the estimand the grace-period analyses target.
- [intention-to-treat](../estimands/intention-to-treat.md) — why the ITT effect cannot be emulated under cloning with a grace period (§ When the ITT effect cannot be emulated).
- [itt-vs-per-protocol](../comparisons/itt-vs-per-protocol.md) — the choice between the two contrasts.
- [ip-weighting](ip-weighting.md) (uses) — inverse-probability-of-censoring weights.
- [g-methods](g-methods.md) — the plug-in g-formula as an alternative third step or separate approach.
- [positivity](../assumptions/positivity.md) (assumes) — stated by Maringe et al. in their own wording (§ Identifying assumptions).
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — no unmeasured confounders of assignment and deviation (Maringe et al.); Brown et al.'s as-if-random assignment, as mapped by the Brown et al. 2026 source page.
- [consistency](../assumptions/consistency.md) (assumes) — Maringe et al.'s assumption (d); Brown et al.'s well-defined grace-period strategy, as mapped by the Brown et al. 2026 source page.
- [censoring](../concepts/censoring.md), [selection-bias](../concepts/selection-bias.md) — artificial censoring of clones.
- [src-maringe-2020-trial-emulation-immortal-time-bias](../sources/src-maringe-2020-trial-emulation-immortal-time-bias.md) (grounds) — the step-by-step tutorial with IPCW.
- [src-lin-2026-clone-censor-weight-hpv-vaccination](../sources/src-lin-2026-clone-censor-weight-hpv-vaccination.md) (grounds) — (preprint) the three steps.
- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](../sources/src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) (grounds) — grace periods, random assignment or cloning, and deaths in both arms.
- [src-hernan-2020-what-if-ch22-target-trial-emulation](../sources/src-hernan-2020-what-if-ch22-target-trial-emulation.md) (grounds) — cloning for multiple compatible strategies; Fine Point 22.5.
- [src-hansford-2026-design-related-biases-target-trial-framework](../sources/src-hansford-2026-design-related-biases-target-trial-framework.md) — definition.
- [src-fu-2026-time-zero-alignment-target-trial](../sources/src-fu-2026-time-zero-alignment-target-trial.md) — target trial 3 and combination with sequential emulation.
- [src-hernan-2025-structural-description-immortal-time-biases](../sources/src-hernan-2025-structural-description-immortal-time-biases.md) — cloning as one of three approaches.
- [src-brown-2026-glp1ra-continuation-first-trimester](../sources/src-brown-2026-glp1ra-continuation-first-trimester.md) — a continuation grace period and its well-definedness requirement.
- [src-chiu-2024-metformin-first-trimester-nonlive-birth](../sources/src-chiu-2024-metformin-first-trimester-nonlive-birth.md) — cloning with standardisation.
- [src-huybrechts-2025-modern-evidence-generation-pregnancy](../sources/src-huybrechts-2025-modern-evidence-generation-pregnancy.md) — when no cloning is needed.
- [prevalent-user-bias](../pitfalls/prevalent-user-bias.md) — the other design-related bias from misaligned time zero (Dictionary row 39).
- [sequential-trial-emulation](sequential-trial-emulation.md) — the companion design for several possible times zero, which repeats a person across eligible times zero rather than across strategies (cf. Dictionary row 30).

## Common confusions

Per vault `CLAUDE.md` § Disambiguation Dictionary (Tier 1 Q4 mandatory cross-reference):

- **Sequential trial emulation vs Clone-censor-weight (row 30).** The first replicates the trial, the second replicates the person (row 30). Fu et al. say that the two can be combined when a person has several possible times zero and data compatible with several strategies: "has multiple possible times zero and have data compatible with assignment to multiple strategies, sequential trial emulation can be combined with cloning" (Fu et al. 2026 source page, § Methods). Hansford et al. describe sequential emulation within redefining the strategies so that they are distinguishable at baseline, as a more efficient way to use several eligible times (Hansford et al. 2026 source page, § Background and § Results); the placement across sources is on [time-zero](../concepts/time-zero.md).
- **ITT (TTE) vs Per-protocol (TTE) (row 4).** Under cloning with a grace period the ITT effect cannot be emulated and analyses are geared towards a per-protocol effect (§ Grace periods; § Estimand).
- **Static strategy vs Dynamic strategy (row 42).** Fu et al. list dynamic strategies that mandate a treatment change when a condition develops among the indistinguishable-strategy cases where cloning is used (Fu et al. 2026 source page, § Methods). Stopping that the protocol mandates is adherence, not deviation, and should not be censored as a deviation (row 42).
- **Informative vs Non-informative censoring (row 16).** The artificial censoring of clones is likely informative and then needs weights or another adjustment (§ How it works).
- **Confounding vs Selection bias (row 7).** Sources say that the censoring induces a selection bias, reflects confounding over time, or gives rise to potential confounding (§ How it works); the Dictionary classes bias from informative censoring as a selection bias, because restricting to the uncensored conditions on a collider (rows 7 and 16). Row 4 describes per-protocol estimation as generally requiring adjustment for prognostic factors that also bear on adherence, at baseline and during follow-up (row 4); Chiu et al. 2024 instead assume that adjustment for baseline covariates suffices for censoring at protocol deviation and loss to follow-up (Chiu et al. 2024 source page, § Identification and § Common confusions). Lin et al., Maringe et al., Chiu et al. and Brown et al. note that confounding can remain after cloning (§ Identifying assumptions).
- **Estimand vs Estimator vs Estimate (row 12).** Lin et al. write that the weighted Cox hazard ratio they report "is a model-based per-protocol contrast and should not automatically be interpreted as a causal effect" (Lin et al. 2026 source page, § Quotes, p. 2).
- **Immortal time bias vs Prevalent-user bias (row 39).** Cloning addresses the misclassification route to immortal time when strategies cannot be distinguished at time zero (§ Grace periods); the prevalent-user mechanism is on [prevalent-user-bias](../pitfalls/prevalent-user-bias.md), and the relation between the two on [immortal-time-bias](../pitfalls/immortal-time-bias.md).

## Open Questions

- Does *What If* Ch 22 state the same well-definedness requirement as Brown et al. (§ Grace periods)? The *What If* Ch 22 source page does not carry such a statement, so this page does not attribute one to the chapter; if the chapter states it, the point is a shared requirement, not a difference.
- The Hernán & Robins 2016 source page gives the numbers of the earlier works cited for cloning (refs 35-38) but not their identities. Recording them on the source page would let this page state the earlier lineage.

## Personal Notes

