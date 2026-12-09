---
title: "Clone-censor-weight"
type: method
tags: [clone-censor-weight, cloning, CCW, IPCW, grace-period, artificial-censoring, TTE, target-trial-emulation, immortal-time-bias, per-protocol, observational]
created: 2026-11-06
last_updated: 2026-12-08
status: draft
sources: [hernan2020causalinferencewhat, hernan2016usingbigdata, hernan2022targettrialemulation, maringe2020reflectionmodernmethods, lin2026immortaltimebias, hansford2026identifyingavoidingdesign, fu2026startingrightaligning, hernan2025structuraldescriptionbiases, brown2026continuingglucagonlikepeptide1, chiu2024metforminusefirst, huybrechts2025modernevidencegeneration, hernandez-diaz2022emulatingtargettrial]
paradigm: Robins
estimand: per-protocol
drafted_by: claude(claude-opus-5-5)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

# Clone-censor-weight

## TL;DR

**Clone-censor-weight (CCW)** is a way to emulate a target trial when an individual's data at time zero are compatible with more than one treatment strategy, for example under a grace period for initiation. Each individual is cloned into every compatible strategy, each clone is artificially censored when its observed treatment stops being compatible with its assigned strategy, and weights correct for the selection that this censoring can introduce (Hansford et al. 2026 source page, § Background and § Identification; Lin et al. 2026 source page, § Methods; Maringe et al. 2020 source page, § Background). It is one of several approaches the sources list for strategies that cannot be distinguished at time zero: Hernán et al. 2025 list it alongside changing the causal question and the plug-in g-formula (Hernán et al. 2025 source page, § Methods), and Hansford et al. 2026 alongside redefining the strategies and sequential trial emulation (Hansford et al. 2026 source page, § Results). Under grace periods, *What If* Ch 22 states that the intention-to-treat effect cannot be estimated because nearly every individual contributes a clone to each strategy, and Hernán & Robins 2016 that it cannot be emulated because each individual may be assigned to many or even all strategies, so analyses are geared towards a per-protocol effect (*What If* Ch 22 source page, § Methods; Hernán & Robins 2016 source page, § Methods). The sources differ on the third step (inverse-probability-of-censoring weighting, standardisation, or the g-formula), and on whether a hazard ratio should be reported. The framework is on [target-trial-emulation](target-trial-emulation.md); time zero on [time-zero](../concepts/time-zero.md); the bias the method prevents on [immortal-time-bias](../pitfalls/immortal-time-bias.md).

## How it works

- **Clone.** Fu et al. 2026 describe the step as to "make as many copies (clones) of an individual's data as the number of compatible strategies" and assign each clone to a different strategy (Fu et al. 2026 source page, § Methods). Hansford et al. 2026 define the method as used where "baseline information alone is insufficient to classify individuals into a treatment strategy" (Hansford et al. 2026 source page, § Background). Lin et al. 2026 (a medRxiv preprint, not peer-reviewed) describe cloning as mimicking baseline assignment instead of the treatment eventually received, because classifying by eventual treatment would use post-baseline information (Lin et al. 2026 source page, § Background).
- **Censor.** A clone is censored when its data stop being consistent with its assigned strategy (Hernán & Robins 2016 source page, § Methods, p. 762). In Maringe et al.'s surgery example, clones in the no-surgery arm are censored at the time of surgery within the 6 months, and clones in the surgery arm are censored at 6 months if no surgery has occurred (Maringe et al. 2020 source page, § Methods). The Maringe et al. page reports the paper stressing that this censoring "is not the same as censoring due to loss to follow-up or administrative censoring" (Maringe et al. 2020 source page, § Quotes, p. 1726).
- **Weight.** The censoring is likely informative and needs adjustment for time-varying factors, for example by inverse probability weighting (Hernán & Robins 2016 source page, § Methods, p. 762). The sources name what the censoring induces differently: a selection bias (Maringe et al. 2020 source page, § Background), which Hansford et al. say the censoring may induce if adherence is differential between the strategies (Hansford et al. 2026 source page, § Identification), "confounding over time" in a sentence the Maringe et al. page quotes (§ Quotes, p. 1726), and potential confounding arising from censoring after cloning (Brown et al. 2026 source page, § Methods). This page does not choose between the terms.

**Deaths before deviation count in every arm.** If an individual dies during the grace period, both clones have died and the death is assigned to both strategies, which prevents the bias of systematically assigning grace-period events to one strategy (Hernán & Robins 2016 source page, § Methods, p. 762; *What If* Ch 22 source page, § Methods). Brown et al. note that "Some nonlive birth events are counted in both treatment strategies because of cloning and censoring." (Brown et al. 2026 source page, § Results, Figure 2 notes).

**What the third step is.** Maringe et al., Lin et al. and Hansford et al. use inverse-probability-of-censoring weights (IPCW) (Maringe et al. 2020 source page, § Methods; Lin et al. 2026 source page, § Methods; Hansford et al. 2026 source page, § Results), and Brown et al. use what they call censoring weights (Brown et al. 2026 source page, § Methods). Chiu et al. 2024 censor at deviation and standardise the risk estimates to the baseline covariates, not IP weighting, adjusting for baseline covariates only (Chiu et al. 2024 source page, § Methods and § Identification). Fu et al. name the plug-in g-formula as an alternative for the per-protocol analysis (Fu et al. 2026 source page, § Identification), and Hernán et al. 2025 list the plug-in g-formula as a separate approach from cloning (Hernán et al. 2025 source page, § Methods). The weight models also differ: Maringe et al. used a Cox model for the control arm and logistic regression for the surgery arm, which could deviate only at 6 months, while the page's statements of assumption (b) and of the limitations refer to Cox models (Maringe et al. 2020 source page, § Methods, § Identification and § Limitations); Brown et al. used pooled logistic regression (Brown et al. 2026 source page, § Methods).

The Maringe et al. page states that cloning makes the arms identical at diagnosis, removing confounding at baseline only, so that exchangeability holds at baseline by construction (Maringe et al. 2020 source page, § Methods and § Identification).

**Variance.** Clones of one person are correlated: Fu et al. describe the analysis as accounting for the repeated use of the same individual, for example by robust variance estimation or bootstrapping, and Lin et al. use robust variance estimation or bootstrapping (Fu et al. 2026 source page, § Methods; Lin et al. 2026 source page, § Methods), and Maringe et al. bootstrap with 1000 replicates because model-based standard errors are underestimated (Maringe et al. 2020 source page, § Methods).

## Grace periods

*What If* Ch 22 describes a grace period as a period during which initiation is still considered "immediate" (*What If* Ch 22 source page, § Methods, Fine Point 22.5), and Hernán & Robins 2016 as time allowed between assignment and actual treatment initiation; a 3-month grace period redefines the strategies as initiating therapy within 3 months of eligibility versus never initiating, so an individual who starts in month 3 has data consistent with both strategies in months 1 and 2 (Hernán & Robins 2016 source page, § Methods, p. 762). The sources apply it to different kinds of strategy:

| Source | Strategy the grace period governs |
|---|---|
| Maringe et al. 2020 | Surgery within 6 months of diagnosis versus none (§ Methods) |
| Chiu et al. 2024 | Treatment identifiable by 90 days after the last menstrual period (§ Methods) |
| Fu et al. 2026 | Start metformin within 3 months versus never (§ Methods, target trial 3) |
| Brown et al. 2026 | **Continuation**: at least 1 dispensation from the last menstrual period until the end of the remaining supply plus 6 weeks (§ Methods) |
| Lin et al. 2026 (preprint) | **Completion** of a 3-dose series, with the 3rd dose by 365 days after time zero (§ Methods) |

**Why a grace period calls for cloning.** Without cloning, assigning individuals by treatment observed later in the window misclassifies grace-period deaths into the comparator and creates immortal time (Hernán et al. 2025 source page, § Methods; Hansford et al. 2026 source page, § Results). Hernán & Robins 2016 also name random assignment of each individual to one compatible strategy (Hernán & Robins 2016 source page, § Methods), which Hernán et al. 2025 call less efficient (Hernán et al. 2025 source page, § Methods). Huybrechts et al. 2025 note that if the outcome can occur only after the grace period, identifying the strategy by the end of the period suffices and no cloning is needed (Huybrechts et al. 2025 source page, § Results, §4.2).

**Making a grace-period strategy well defined.** The Brown et al. supplement states: "For grace period treatment strategies to be well-defined, the intervention probability of treatment in each interval of the grace period must be specified." (Brown et al. 2026 source page, § Quotes, Supplement p. 3), citing Cain et al. 2010 and Wanis et al. 2024 (same page, § Identification). The authors set that probability for each week from the observed frequency of treatment, and it enters the numerator of the censoring weights (same page, § Methods). This is stated as a requirement, not as a point on which sources disagree; see § Open Questions on what the *What If* Ch 22 source page records.

**Consequence for the estimand.** With grace periods nearly every individual contributes a clone to each strategy, so the intention-to-treat effect cannot be estimated (*What If* Ch 22 source page, § Methods, Fine Point 22.5); because each individual may be assigned to many or even all strategies at baseline, analyses with a grace period at baseline are geared towards a per-protocol effect (Hernán & Robins 2016 source page, § Methods, p. 762). The sources' reasons are compared on [intention-to-treat](../estimands/intention-to-treat.md) (§ When the ITT effect cannot be emulated: cloning and grace periods).

## Provenance

The source pages attribute the method in three differently worded ways, reported side by side:

- **Hernán & Robins 2016** describe cloning as one possibility for grace periods, citing earlier work for it (their refs 35-38) and for inverse probability weighting (ref 39) (Hernán & Robins 2016 source page, § Methods, p. 762).
- **Hernán et al. 2022** use cloning by name for an initiation window, citing their ref 4 (Hernán et al. 2016, *J Clin Epidemiol*), and do not formalise the censoring and weighting steps (Hernán et al. 2022 source page, § Methods, p. 2446; § Connections).
- **Maringe et al. 2020** build on the cloning strategy they credit to Hernán, citing two papers jointly (their refs 9 and 10), and take the inverse-probability-of-censoring machinery from Robins et al. (their ref 11). They note that the two papers had been cited over 160 times, yet only two articles had, to their knowledge, reported using the cloning approach (Maringe et al. 2020 source page, § Background). The Maringe et al. page identifies ref 9 as Hernán & Robins 2016 (same page, § Connections).

## Estimand

`estimand: per-protocol`. Maringe et al. target the per-protocol effect because observational data carry no information on the planned treatment (Maringe et al. 2020 source page, § Quotes, p. 1722); Brown et al., Chiu et al. and Lin et al. state a per-protocol contrast (Brown et al. 2026 source page, TL;DR; Chiu et al. 2024 source page, TL;DR; Lin et al. 2026 source page, § Methods). Lin et al. report a weighted Cox hazard ratio but write that it "is a model-based per-protocol contrast and should not automatically be interpreted as a causal effect" (Lin et al. 2026 source page, § Quotes, p. 2), while Maringe et al. advise against a simple Cox model, because the proportional hazard assumption is violated given the design of the emulated trial with the cloning step and the similarities between arms in the grace period, and write that "hazard ratios are not recommended for causal inference" (Maringe et al. 2020 source page, § Quotes, p. 1724). Hernán et al. 2025 describe their three approaches, cloning among them, as still requiring baseline-confounder adjustment when estimating the effect of *assignment* and further adjustment when estimating the effect of *adherence* (Hernán et al. 2025 source page, § Limitations); how that wording relates to the per-protocol conclusion above is discussed on [intention-to-treat](../estimands/intention-to-treat.md), and this page does not restate it as an ITT target.

## Identifying assumptions

The sources state the conditions in different vocabularies:

- **Maringe et al. 2020** list four assumptions for IPCW after cloning: no unmeasured confounders of treatment assignment and deviation, correct specification of the weight models, positivity, and consistency (Maringe et al. 2020 source page, § Identification). The page records positivity in the paper's terms, as a non-zero probability of deviating from the protocol at all follow-up times of the grace period and for each patient (same page, § Identification), and the Discussion's view that positivity usually holds if the inclusion criteria are defined appropriately, the authors, having restricted to older NSCLC patients still potentially eligible for surgery, believing that every included patient had a non-null probability of either receiving surgery or not (same page, § Identification). *What If* Ch 8 states the positivity condition for IP weighting of censoring as required only for being uncensored, not censored (*What If* Ch 8 source page, TL;DR and § Methods). The two wordings are reported as written.
- **Lin et al. 2026** frame identification through the weighting machinery, naming "conditional exchangeability of artificial censoring" once and not naming positivity or consistency (Lin et al. 2026 source page, § Identification).
- **Brown et al. 2026** do not use the words exchangeability, positivity or consistency. They state: "We assume treatment assignment is as if random within levels of time since last dispensation, last weeks' supply, and baseline covariates." (Brown et al. 2026 source page, § Quotes, Supplement Table 1, p. 4); the source page maps that statement to conditional exchangeability, positivity to the censoring-weight denominator and consistency to the well-defined grace-period strategy, as the page's mappings, not the authors' (Brown et al. 2026 source page, § Identification and § Connections).
- **Chiu et al. 2024** assume that adjustment for baseline covariates suffices for censoring at protocol deviation and loss to follow-up (Chiu et al. 2024 source page, § Identification).

Confounding can remain after cloning: Lin et al. flag confounding as a residual threat (Lin et al. 2026 source page, § Limitations), Maringe et al. note that the confounding that the informative censoring introduces can be addressed with censoring weights only if all confounders are measured, which is difficult to assess in practice, and that unmeasured factors such as social support and postoperative care may confound the surgery–survival relationship (Maringe et al. 2020 source page, § Identification), Chiu et al. state possible residual confounding by glycemic control and body mass index (Chiu et al. 2024 source page, § Limitations), and Brown et al. state potential residual confounding by prior glycemic control and that time-varying confounding related to use of other antidiabetic medications might be present (Brown et al. 2026 source page, § Limitations).

## Worked examples

| Source | Comparison | Naive estimate | CCW estimate |
|---|---|---|---|
| Maringe et al. 2020 | Surgery within 6 months vs none, older patients with NSCLC | 22.4% difference in 1-year survival (Kaplan–Meier); 17.3% after cloning without weights | 11.4% with IPCW (§ Results) |
| Lin et al. 2026 (preprint) | Complete vs partial 9vHPV series | HR 1.85 (95% CI 0.95-3.57) | HR 0.44 (95% CI 0.18-1.04) with IPCW; with a sandwich variance estimator, HR 0.44 (0.33-0.57) with IPCW (§ Results) |
| Boyne et al., as reported by Hansford et al. 2026 | Shorter vs longer adjuvant chemotherapy for colon cancer | HR 3.33 (95% CI 1.04 to 10.65) | HR 0.96 (0.43 to 2.14), against a trial HR of 0.96 (0.85 to 1.08) (§ Results) |
| Chiu et al. 2024 | Continuing metformin plus insulin vs insulin alone in the first trimester | RR 0.94 (0.89 to 0.98) for nonlive birth without cloning | RR 1.02 (1.01 to 1.04), cloning with standardisation (§ Results) |
| Brown et al. 2026 | Continuing vs not continuing GLP-1RA into the first trimester | Crude RR 1.09 (95% CI 1.00 to 1.18) for nonlive birth; the paper does not state how the crude estimate was computed (§ Results) | Adjusted RR 1.09 (95% CI 0.98 to 1.23) for nonlive birth (TL;DR) |

Each row is reported on its own source page at the section shown. Hernández-Díaz et al. 2022 are **not** a CCW example: their proposed design is sequential weekly trials in which each booster recipient is matched with an eligible woman who did not receive one that week (Hernández-Díaz et al. 2022 source page, § Methods), and the Chiu et al. page records that neither a grace period nor cloning appears in that paper (Chiu et al. 2024 source page, § Connections).

## Limitations

- **Estimates moved with the weight specification.** In Lin et al.'s sensitivity analysis, unstabilised weights gave HR 0.56 (95% CI 0.40-0.79), and random-forest (RF) weights gave HR 0.42 (0.26-0.68) at minimum leaf size 200 down to 0.11 at leaf size 20 (Lin et al. 2026 source page, § Results). Maringe et al. note that more flexible censoring-weight modelling could be considered (Maringe et al. 2020 source page, § Limitations).
- **Variance is not standard.** Maringe et al. call for further work on a variance estimator, since the bootstrap is computationally intensive for large datasets and model-based errors are distorted by the artificial inflation of events (Maringe et al. 2020 source page, § Limitations); Lin et al. report the bootstrap took about 45 minutes (Lin et al. 2026 source page, § Results).
- **Multiple imputation with the bootstrap.** Maringe et al. note that multiple imputation combined with the bootstrap required for cloning is computationally intensive (Maringe et al. 2020 source page, § Limitations).
- **Confounding can remain.** Lin et al. frame CCW as a design-stage solution to immortal time bias (Lin et al. 2026 source page, § Identification), while they, Maringe et al., Chiu et al. and Brown et al. note that confounding can still bias the result (§ Identifying assumptions).

## Paradigm note

`paradigm: Robins`, hedged. Five-question mantra: candidates Rubin / Pearl / Robins / hybrid; authority = the source pages this page cites; cheap check = their frontmatter. *What If* Ch 22, Hernán & Robins 2016, Hernán et al. 2022, Maringe et al. 2020, Fu et al. 2026, Brown et al. 2026 and Hernández-Díaz et al. 2022 carry `paradigm: Robins`; Hansford et al. 2026 and *What If* Ch 8 (cited here only for a positivity wording) carry `hybrid`; Lin et al. 2026, Hernán et al. 2025, Chiu et al. 2024 and Huybrechts et al. 2025 carry none. Maringe et al. take the weighting step from Robins et al.'s marginal-structural-model machinery (Maringe et al. 2020 source page, § Background). Independence is limited: the tags are the vault's classifications of whole papers, not of this method, so the assignment is hedged; `confidence_in_my_understanding` is already `low`. `estimand: per-protocol` is a scalar because Maringe et al., Brown et al., Chiu et al. and Lin et al. state a per-protocol target (§ Estimand); Hernán et al. 2025's wording on the effect of assignment is noted there and is not taken as a co-primary ITT target.

## Connections

- [target-trial-emulation](target-trial-emulation.md) — the framework; cloning handles data compatible with more than one strategy.
- [time-zero](../concepts/time-zero.md) — strategies not yet distinguishable at time zero; the placement of sequential emulation across sources.
- [immortal-time-bias](../pitfalls/immortal-time-bias.md) — the bias cloning prevents and the worked naive-versus-CCW contrasts.
- [per-protocol](../estimands/per-protocol.md) — the estimand the grace-period analyses target.
- [intention-to-treat](../estimands/intention-to-treat.md) — why the ITT effect cannot be emulated under cloning (§ When the ITT effect cannot be emulated).
- [itt-vs-per-protocol](../comparisons/itt-vs-per-protocol.md) — the choice between the two contrasts.
- [ip-weighting](ip-weighting.md) (uses) — inverse-probability-of-censoring weights.
- [g-methods](g-methods.md) — the plug-in g-formula as an alternative third step or separate approach.
- [positivity](../assumptions/positivity.md) (assumes) — stated by Maringe et al. in their own wording (§ Identifying assumptions).
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — no unmeasured confounders of assignment and deviation (Maringe et al.); Brown et al.'s as-if-random assignment, as mapped by the Brown et al. 2026 source page.
- [consistency](../assumptions/consistency.md) (assumes) — Maringe et al.'s assumption (d); Brown et al.'s well-defined grace-period strategy, as mapped by the Brown et al. 2026 source page.
- [censoring](../concepts/censoring.md), [selection-bias](../concepts/selection-bias.md) — artificial censoring of clones and the selection it induces.
- [src-maringe-2020-trial-emulation-immortal-time-bias](../sources/src-maringe-2020-trial-emulation-immortal-time-bias.md) (grounds) — the step-by-step tutorial with IPCW.
- [src-lin-2026-clone-censor-weight-hpv-vaccination](../sources/src-lin-2026-clone-censor-weight-hpv-vaccination.md) (grounds) — (preprint) the three steps and variance.
- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](../sources/src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) (grounds) — grace periods, random assignment or cloning, deaths in both arms, and no ITT effect.
- [src-hernan-2020-what-if-ch22-target-trial-emulation](../sources/src-hernan-2020-what-if-ch22-target-trial-emulation.md) (grounds) — cloning for multiple compatible strategies; Fine Point 22.5.
- [src-hansford-2026-design-related-biases-target-trial-framework](../sources/src-hansford-2026-design-related-biases-target-trial-framework.md) — definition and the Boyne et al. example.
- [src-fu-2026-time-zero-alignment-target-trial](../sources/src-fu-2026-time-zero-alignment-target-trial.md) — target trial 3 and combination with sequential emulation.
- [src-hernan-2025-structural-description-immortal-time-biases](../sources/src-hernan-2025-structural-description-immortal-time-biases.md) — cloning as one of three approaches.
- [src-brown-2026-glp1ra-continuation-first-trimester](../sources/src-brown-2026-glp1ra-continuation-first-trimester.md) — a continuation grace period and its well-definedness requirement.
- [src-chiu-2024-metformin-first-trimester-nonlive-birth](../sources/src-chiu-2024-metformin-first-trimester-nonlive-birth.md) — cloning with standardisation; the no-cloning comparison.
- [src-huybrechts-2025-modern-evidence-generation-pregnancy](../sources/src-huybrechts-2025-modern-evidence-generation-pregnancy.md) — when no cloning is needed.
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](../sources/src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) — cloning named for an initiation window.
- [src-hernandez-diaz-2022-emulating-target-trial-pregnancy](../sources/src-hernandez-diaz-2022-emulating-target-trial-pregnancy.md) — a contrast case: matched sequential trials, not cloning.
- [prevalent-user-bias](../pitfalls/prevalent-user-bias.md) — the other design-related bias from misaligned time zero (Dictionary row 39).
- [sequential-trial-emulation](sequential-trial-emulation.md) — the companion design for several possible times zero, which multiplies the trials rather than the person (Dictionary row 30).

## Common confusions

Related distinctions:

- **Sequential trial emulation vs Clone-censor-weight (row 30).** The first replicates the trial, the second replicates the person (row 30). Fu et al. combine the two when a person has several possible times zero and data compatible with several strategies: "has multiple possible times zero and have data compatible with assignment to multiple strategies, sequential trial emulation can be combined with cloning" (Fu et al. 2026 source page, § Methods). Hansford et al. list sequential emulation as a separate remedy for strategies indistinguishable at baseline (Hansford et al. 2026 source page, § Results); the placement across sources is on [time-zero](../concepts/time-zero.md). Hernández-Díaz et al. 2022 use sequential matched trials, not cloning (§ Worked examples).
- **ITT (TTE) vs Per-protocol (TTE) (row 4).** Under cloning with a grace period the ITT effect cannot be emulated and analyses are geared towards a per-protocol effect (§ Grace periods; § Estimand).
- **Static strategy vs Dynamic strategy (row 42).** Fu et al. list dynamic strategies among the indistinguishable-strategy cases where cloning is used (Fu et al. 2026 source page, § Methods). Stopping that the protocol mandates is adherence, not deviation, and should not be censored as a deviation (row 42).
- **Informative vs Non-informative censoring (row 16).** The artificial censoring of clones is likely informative and then needs weights or another adjustment (§ How it works).
- **Confounding vs Selection bias (row 7).** Sources call what the censoring induces a selection bias, confounding over time, or potential confounding (§ How it works); the Dictionary classes bias from informative censoring as a selection bias, because restricting to the uncensored conditions on a collider (rows 7 and 16). Row 4 describes per-protocol estimation as requiring g-methods or IV adjustment for time-varying confounding by adherence (row 4). Lin et al., Maringe et al., Chiu et al. and Brown et al. note that confounding can remain after cloning (§ Identifying assumptions).
- **Estimand vs Estimator vs Estimate (row 12).** Lin et al. write that the weighted Cox hazard ratio they report "is a model-based per-protocol contrast and should not automatically be interpreted as a causal effect" (Lin et al. 2026 source page, § Quotes, p. 2).
- **Immortal time bias vs Prevalent-user bias (row 39).** Cloning addresses the misclassification route to immortal time when strategies cannot be distinguished at time zero (§ Grace periods); the prevalent-user mechanism is on [prevalent-user-bias](../pitfalls/prevalent-user-bias.md), and the relation between the two on [immortal-time-bias](../pitfalls/immortal-time-bias.md).

## Personal Notes

## Open Questions

- Does *What If* Ch 22 state the same well-definedness requirement as Brown et al. (§ Grace periods)? The *What If* Ch 22 source page does not carry such a statement, so this page does not attribute one to the chapter; if the chapter states it, the point is a shared requirement, not a difference.
- The Hernán & Robins 2016 source page gives the numbers of the earlier works cited for cloning (refs 35-38) but not their identities, and the Maringe et al. page does not identify Maringe's ref 10. Recording them on the source pages would let § Provenance state the earlier lineage.
