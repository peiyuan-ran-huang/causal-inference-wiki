---
title: "Using Big Data to Emulate a Target Trial When a Randomized Trial Is Not Available"
type: source
tags:
  - TTE
  - target-trial-emulation
  - ITT
  - per-protocol
  - observational
  - confounding
  - causal-inference
  - IPW
  - g-methods
  - immortal-time-bias
  - grace-period
  - cloning
  - new-user-design
  - comparative-effectiveness
created: 2026-06-06
last_updated: 2026-12-26
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-09
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-6)
cross_model_verified_on: 2026-12-26
sources:
  - hernan2016usingbigdata
citation_key: hernan2016usingbigdata
study_design: methods-paper
doi: 10.1093/aje/kwv254
paradigm: Robins
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-26 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1093/aje/kwv254](https://doi.org/10.1093/aje/kwv254)

# Using Big Data to Emulate a Target Trial When a Randomized Trial Is Not Available

**Hernán MA, Robins JM.** Using Big Data to Emulate a Target Trial When a Randomized Trial Is Not Available. *American Journal of Epidemiology.* 2016;183(8):758-764. doi:10.1093/aje/kwv254

## TL;DR

A framework paper proposing that causal inference from large observational databases ("big data") be viewed as an attempt to emulate a target trial -- the hypothetical randomized experiment that would answer the question of interest. The paper specifies 7 key protocol components (eligibility criteria, treatment strategies, assignment procedures, follow-up period, outcome, causal contrasts of interest, and analysis plan), discusses obstacles to their emulation in observational data, and describes strategies for handling time-zero definition, grace periods, and cloning. The paper uses postmenopausal hormone therapy and breast cancer as a running worked example.

## Background

Large observational databases are frequently used to answer questions about comparative effectiveness or safety when randomized trials are not feasible, ethical, and timely (p. 758). The authors argue that the concept of a target trial is implicit in many big data analyses but that the target trial itself is rarely characterized. The paper proposes making the target trial explicit, thereby channelling existing counterfactual theory for comparing the effects of point treatments (ref 3) and sustained treatment strategies (refs 4-6), organizing analytic approaches dispersed throughout the literature, providing a structured process for criticism of observational studies, and helping avoid common methodologic pitfalls (p. 758).

The framework is presented as consistent with a "formal counterfactual theory of causality" (ref 4, Robins 1986) while avoiding the theory's often unfamiliar mathematical notation and concepts (p. 762). If the emulation is successful, the analysis of the observational data yields the same effect estimates (except for random variability) as the target trial would have yielded (p. 758).

## Methods

This paper is itself the methods paper. The "Methods" section here describes the framework being proposed, illustrated with a running worked example: the effect of estrogen plus progestin hormone therapy on the 5-year risk of breast cancer among postmenopausal women.

### Hernán-Robins 7-component protocol

The paper lists 7 key components of the target trial protocol (Table 1, p. 759):

| # | Component | Description |
|---|---|---|
| 1 | Eligibility criteria | Postmenopausal women within 5 years of menopause between the years 2005 and 2010 and with no history of cancer and no use of hormone therapy in the past 2 years |
| 2 | Treatment strategies | Refrain from taking hormone therapy during the follow-up. Initiate estrogen plus progestin hormone therapy at baseline and remain on it during the follow-up unless you are diagnosed with deep vein thrombosis, pulmonary embolism, myocardial infarction, or cancer |
| 3 | Assignment procedures | Participants will be randomly assigned to either strategy at baseline and will be aware of the strategy to which they have been assigned |
| 4 | Follow-up period | Starts at randomization and ends at diagnosis of breast cancer, death, loss to follow-up, or 5 years after baseline, whichever occurs first |
| 5 | Outcome | Breast cancer diagnosed by an oncologist within 5 years of baseline |
| 6 | Causal contrasts of interest | Intention-to-treat effect, per-protocol effect |
| 7 | Analysis plan | Intention-to-treat effect estimated via comparison of 5-year cancer risks among individuals assigned to each treatment strategy. Per-protocol effect estimation requires adjustments for pre- and postbaseline prognostic factors associated with adherence to the strategies of interest. All analyses will be adjusted for pre- and postbaseline prognostic factors associated with loss to follow-up (ref 57). This analysis plan implies that the investigators prespecify and collect data on the adjustment factors. |

### Eligibility criteria (p. 759)

The observational analysis should apply the same eligibility criteria used in the target trial. The authors impose a restriction that women must have been included in the database long enough to apply exclusion criteria (at least 2 years) and early enough to contribute 5 or more years of active follow-up. Key constraint: eligibility criteria cannot include restrictions based on postbaseline events (e.g., "include only individuals who ever used therapy during the follow-up"), as this may introduce bias in the analysis of both randomized and observational data and cannot be applied at the time of randomization in a true trial (p. 759).

Emulating desired eligibility criteria can be problematic: when a criterion requires data not available in the database (e.g., mammography findings when only billing codes exist), the investigators must decide whether emulating a different target trial also addresses a question of interest (p. 759). When a criterion requires that individuals can be expected to remain actively engaged with their health care providers during follow-up (an expectation that can be assessed at recruitment in a true trial but is often elusive in observational analyses), restricting to individuals in regular contact with the system before baseline is a common emulation strategy (p. 759).

### Treatment strategies (pp. 759-760)

The emulated target trial will typically be a pragmatic trial comparing treatment strategies under usual conditions in which they will be applied. Placebo-controlled trials with tight monitoring and enforcement of adherence cannot be emulated (p. 759). Individuals who did not start any of the strategies of interest are excluded from the emulation (considered ineligible). In the presence of effect modification, this exclusion means the effect is not estimated in the entire population of eligible women -- a somewhat analogous situation arises in truly randomized trials restricted to women who wish to participate (p. 759).

### Assignment procedures (p. 760)

Only target trials without blind assignment (the standard design of pragmatic trials) can be emulated, since individuals and health care workers are usually aware of treatments received. This is not necessarily a limitation if the goal is comparing the effects of realistic treatment strategies in individuals who are aware of their care (p. 760).

To emulate random assignment, adjustment for all confounding factors required to ensure comparability (exchangeability) of groups defined by initiation of the treatment strategies is needed. Adjustment may be performed via matching (perhaps on propensity score), stratification, regression, standardization, inverse probability weighting, g-estimation, or doubly robust methods (p. 760, citing ref 14 [Hernán & Robins 2016 textbook]).

Two indirect approaches that may alert about possible unmeasured confounding are discussed (p. 760):
- **Reversed target trial**: emulating a trial with reversed strategies ("continue using therapy" vs "stop using therapy") among hormone therapy users (ref 13). Incompatible or surprising effect estimates from both the original and reversed trials suggest at least one emulation failed to ensure a fair comparison. As an aside, the paper notes that in both target trials individuals with a common treatment history at baseline (nonusers in the original trial and users in the reversed trial) are compared, which is the basic idea of g-estimation (ref 17).
- **Outcome controls** (ref 18): considering outcomes for which no causal effect is expected (e.g., brain cancer or pneumonia in the hormone therapy example). If confounders for the study and control outcomes are sufficiently similar, outcome controls can help detect confounding.

### Outcome (p. 760)

Independent outcome validation is often warranted, because several studies have shown that lack of outcome validation may result in misleading effect estimates (refs 22-25). The authors often would prefer to emulate a target trial with systematic and blind ascertainment of the outcome to ensure that knowledge of treatment status does not influence a doctor's decision to look for the outcome. In the worked example, differential ascertainment could result in an increased incidence of breast cancer diagnosis among hormone users even in the absence of a biological effect (p. 760).

However, because doctors are generally aware of the treatment received by the individual, observational data cannot be used to emulate a target trial with systematic and blind outcome ascertainment except when outcome ascertainment cannot be affected by treatment history (e.g., if the outcome is death and is independently ascertained from a death registry) (p. 760).

### Causal contrasts of interest (pp. 760-761)

Two common causal effects are distinguished:
- **Intention-to-treat (ITT) effect**: the comparative effect of being assigned to the treatment strategies at baseline, regardless of whether the individuals continue following the strategies after baseline.
- **Per-protocol effect**: the comparative effect of following the treatment strategies specified in the study protocol.

In the worked example, the closest observational analog of the ITT analysis is a comparison of initiators of the different treatment strategies, assuming adequate adjustment for baseline confounders. A comparison of initiators parallels the ITT analysis in target trials where assignment and initiation of treatment strategies always occur together at baseline (p. 761). The paper notes that if data on prescription (rather than dispensing) of therapy were available, a comparison based on prescription at baseline would be somewhat more analogous to the ITT analysis in the target trial (p. 761).

The per-protocol effect in both actual trials and emulated trials requires adjustment for baseline and postbaseline confounding when the treatment strategies under study are sustained over time. Because postbaseline prognostic factors associated with subsequent adherence to the strategies may be affected by prior adherence, Robins's g-methods are generally required, even in the absence of unmeasured confounding and model misspecification (p. 761, citing ref 6 [Robins & Hernán 2008]).

Furthermore, in the presence of selection bias due to loss to follow-up, adjustment for postbaseline factors might also be needed to validly estimate both ITT and per-protocol effects in both actual trials and observational analyses that emulate a target trial (p. 761).

### Defining time zero (p. 761)

Successful emulation requires a proper definition of time zero of follow-up (baseline). Eligibility criteria need to be met at that point but not later; study outcomes begin to be counted after that point but not earlier (p. 761).

In the paper's target trial, the natural start of follow-up is the time when the treatment strategy is assigned, which often occurs either shortly before or at the same time as initiation of treatment strategy. Starting after randomization could result in selection bias because all outcome cases between randomization and time zero would be excluded from the analysis (p. 761).

With observational data, the best way to emulate time zero is to define it as the time when an eligible individual initiates a treatment strategy. However, eligibility criteria can be met at many different times for the same individual, creating multiple candidate time zeros (p. 761).

Two scenarios are discussed:

1. **Eligibility criteria met at a single time** (p. 761): follow-up starts at the time the eligibility criteria are met, which may vary across individuals. Examples include comparing high vs low epoetin doses after 3 months of hemodialysis; comparing immediate vs delayed initiation of antiretroviral therapy when the CD4 cell count first drops below 500 cells/μL in patients infected with HIV.

2. **Eligibility criteria met at multiple times** (p. 761): the individual may qualify for the target trial at multiple times (e.g., a woman meeting criteria continuously between ages 51 and 65). Two unbiased choices of time zero: (a) a single eligible time (e.g., the first eligible time or a random eligible time), or (b) all eligible times or a large subset thereof, emulating multiple nested trials each with a different start of follow-up (refs 31-33). The second strategy may be more efficient statistically but requires appropriate adjustment of the usual variance estimator.

   Under the second strategy, how many nested trials to emulate depends on how frequently data on treatment and covariates are collected. With fixed-schedule data collection (e.g., Nurses' Health Study, every 2 years): emulate a new trial starting at each prespecified time (ref 13). For subject-specific, possibly unscheduled, data collection (e.g., electronic medical records): choose a short fixed time unit (e.g., a month) and emulate a new trial starting at each time unit (ref 34).

### Specifying a grace period (pp. 761-762)

A grace period allows time between assignment and actual treatment initiation in a pragmatic trial. For example, a woman assigned to "initiate hormone therapy" may be allowed a 1-month grace period (compliant if she initiates within a month). This has consequences (p. 762):

- During the grace period, an individual's data is consistent with more than 1 strategy. In the example, the introduction of a 3-month grace period redefines the strategies as "initiate therapy within 3 months of eligibility" versus "never initiate therapy." An individual who starts therapy in month 3 has data consistent with both strategies during months 1 and 2 (p. 762).

- **Random assignment**: one possibility when an individual's baseline data are consistent with 2 or more strategies is to randomly assign her to 1 of them.

- **Cloning**: another possibility is to create 2 exact copies (clones) of the individual and assign each to a different strategy (refs 35-38). Clones are censored when their data stop being consistent with their assigned strategy. The potential bias from this likely informative censoring needs to be corrected by appropriate adjustment for time-varying factors (e.g., via inverse probability weighting, ref 39). Importantly, if the individual in the example (who would start therapy in month 3) had died in month 2, while her data were still consistent with both strategies, both clones would have died and the death would have been assigned to both strategies -- preventing the bias that could arise if events during the grace period were systematically assigned to only 1 strategy (p. 762).

- A consequence of cloning and censoring is that an ITT effect cannot be emulated because each individual may be assigned to many or even all strategies at baseline. Therefore, analyses with a grace period at baseline are geared towards estimating a per-protocol effect (p. 762).

## Identification

The framework's identifying assumptions (implicit in the paper as standard conditions for valid causal inference from observational data; surfaced here per the vault template):

- **Conditional exchangeability** (exchangeability of treatment groups given measured baseline confounders): "we need to adjust for all confounding factors required to ensure comparability (exchangeability) of the groups defined by initiation of the treatment strategies" (p. 760). On this page's reading, for per-protocol effects involving sustained strategies this extends to sequential exchangeability conditional on time-varying confounders.
- **Positivity**: not stated in the paper; listing it here is this page's inference. The paper states that eligible individuals are assigned to the strategy or strategies consistent with their baseline data and that those who did not start any of the strategies of interest are excluded (p. 759).
- **Consistency**: not stated in the paper; listing it here is this page's inference. The framework, as read here, relies on the observed outcome under a treatment strategy equalling the counterfactual outcome under that strategy; the paper states that a successful emulation yields the same effect estimates (except for random variability) as the target trial (p. 758).
- **No interference**: the paper explicitly states (p. 762) that "we did not consider target trials with interference (52–54) or crossover, and we ignored effects that may result from the scaling up of the treatment strategies outside of the studied populations." This is a declared scope restriction: the paper does not consider such target trials (reading interference as one unit's treatment affecting another's outcome is this page's gloss; the paper does not define the term).

Beyond confounding, the paper ties several design-level biases to the emulation itself: eligibility criteria cannot include restrictions based on postbaseline events, which "may introduce bias in the analysis of both randomized trials and observational data" (p. 759); comparisons of initiators (new-user designs) are "1 simple way to avoid biases due to the selection of individuals who meet eligibility criteria that are defined after the initiation of a treatment strategy", and comparing current (prevalent) users with never users "may have contributed" to the failure to identify the early effect of estrogen plus progestin therapy on the risk of coronary heart disease in observational studies (p. 760); starting follow-up after randomization "could result in selection bias" (p. 761); and the target trial approach "naturally leads to analytic approaches that prevent apparent paradoxes and common biases" (p. 762). Adjustment for all confounding factors required to ensure comparability at baseline is what emulates the random assignment (p. 760).

## Results

This is a conceptual/methodological framework paper. There are no primary empirical results (no original data analysis). The worked example uses the hypothetical target trial of hormone therapy and breast cancer to illustrate the framework's components, but no quantitative effect estimates are reported in the paper itself.

The paper references prior work, including an empirical application (ref 13):
- Hernán et al 2008 (ref 13): an application of analyzing observational studies like randomized experiments to postmenopausal hormone therapy and coronary heart disease, cited in the context of prevalent user bias: the comparison of current (prevalent) users with never users "may have contributed to the failure to identify the early effect of estrogen plus progestin therapy on the risk of coronary heart disease in observational studies" (p. 760, refs 12, 13).
- Hernán and Robins 2008 (ref 12): observational studies analyzed like randomized experiments.
- The Discussion (p. 762) frames the target trial approach as "an organizing principle for causal inference methods that implicitly rely on counterfactual reasoning (e.g., new-users design, negative outcome controls)," establishing a link between methods for the analysis and reporting of observational studies and randomized trials (refs 2, 40), naturally leading to analytic approaches that prevent apparent paradoxes and common biases (ref 41, Suissa 2008 on immortal time bias), and facilitating systematic methodologic evaluation of observational studies (refs 42, 43) and the transportability of their estimates (refs 44-46).
- The Discussion (p. 762) also says that the advantages of the approach become clearer when emulating target trials that compare dynamic strategies sustained over time that adjust treatment to the evolving characteristics of patients (refs 28, 29, 48), and that the approach can be extended to case-control sampling designs (refs 49-51).

No tables of quantitative results, no confidence intervals, no p-values are presented. The single table (Table 1, p. 759) summarizes the target trial protocol components for the worked example.

<!-- no figures extracted; this source is text-only or figure-extract was skipped -->
## Limitations

The paper's own stated limitations and scope restrictions (pp. 758-760, 762-763):

1. **Random assignment cannot be successfully emulated if baseline confounders are insufficiently recorded or not identified.** Even if all other components of the target trial are correctly emulated, adjustment for confounders is still required. Confounding bias may be especially serious when comparing an active treatment with no treatment (or usual care) rather than with another active treatment (p. 760, refs 15-16).
2. **Generally cannot determine whether emulation failed due to uncontrolled confounding.** Although it is generally impossible to determine whether the emulation failed because of uncontrolled confounding, indirect approaches (reversed target trial, outcome controls) may alert about possible unmeasured confounding (p. 760).
3. **Only target trials without blind assignment (the standard design of pragmatic trials) can be emulated.** Cannot emulate placebo-controlled trials with tight monitoring and enforcement of adherence (p. 759). Cannot emulate a target trial with systematic and blind outcome ascertainment except when outcome ascertainment cannot be affected by treatment history (e.g., death independently ascertained from a death registry) (p. 760).
4. **Data quality challenges.** Because the health care claims data used in the worked example were not collected for research purposes, data codes may be inconsistent or ambiguous. Researchers unfamiliar with the data must both consult with knowledgeable data users and conduct data validation studies (p. 758-759).
5. **Interference and crossover excluded.** The paper does not consider target trials with interference (refs 52-54) or crossover, and ignores effects that may result from scaling up the treatment strategies outside the studied populations (p. 762).
6. **Rarely emulates the ideal target trial.** Investigators will rarely be able to emulate the ideal trial in which they are most interested. A number of compromises will have to be made regarding eligibility criteria, strategies to be compared, etc. The specification of the protocol will typically be an iterative process (p. 762).
7. **Big data certification gap.** Big data -- and the increasingly sophisticated tools used for analysis -- may not always suffice to appropriately emulate the ideal trial (p. 763). The certification of big data as research grade will generally require harmonization and standardization procedures that accommodate time-varying clinical workflows, idiosyncratic coding practices, and changes of software versions (p. 762).

## Connections

- Method root: [target-trial-emulation](../methods/target-trial-emulation.md)
- Identifying assumptions: [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes), [positivity](../assumptions/positivity.md) (assumes), [consistency](../assumptions/consistency.md) (assumes), no-interference (assumes)
- Pitfalls TTE addresses: [immortal-time-bias](../pitfalls/immortal-time-bias.md), time-zero misalignment ([time-zero](../concepts/time-zero.md)), [prevalent-user-bias](../pitfalls/prevalent-user-bias.md)
- Confounding-adjustment methods: [ip-weighting](../methods/ip-weighting.md) (uses), [g-formula](../methods/g-formula.md), [propensity-score](../methods/propensity-score.md), [g-estimation](../methods/g-estimation.md)
- Estimands: [intention-to-treat](../estimands/intention-to-treat.md), [per-protocol](../estimands/per-protocol.md)
- Synthesis pages this paper feeds: [intervention-specification-ambiguity](../syntheses/intervention-specification-ambiguity.md) (listed as a source in that page's frontmatter)
- Related source pages:
  - [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) -- a later 2022 JAMA Guide short piece on target trial emulation (description per that page, not established by this paper; see that source page for its authors, worked example and citations)
  - Hernán & Robins 2020 *What If* textbook chapters (various) -- the textbook that formalizes the counterfactual theory referenced here (this page's characterisation, and the 2020 year and *What If* title are not established by this paper; the paper cites ref 14, *Causal Inference*, 2016)
  - Robins JM 1986/1987 (refs 4-5 in this paper) -- the foundational new-approach-to-causal-inference papers that underpin the g-methods framework (characterisation is this page's; the paper cites them as sustained-treatment counterfactual theory, p. 758)

## Common confusions

Per CLAUDE.md Disambiguation Dictionary (Tier 1 Q4 mandatory):

- **ITT (TTE) vs Per-protocol (TTE)** -- this paper explicitly presents both as causal contrasts of interest (Table 1, p. 759). In the worked example, the closest observational analog of the ITT analysis is a comparison of initiators of the different treatment strategies, assuming adequate adjustment for baseline confounders (p. 761). When the treatment strategies are sustained over time, the per-protocol effect requires adjustment for baseline and postbaseline confounding, with g-methods generally required (p. 761). The paper further clarifies that analyses with a grace period at baseline are geared towards estimating a per-protocol effect because, after cloning and censoring, an ITT effect cannot be emulated: each individual may have been assigned to many or even all strategies at baseline (p. 762).
- **Conditional exchangeability (Hernán-Robins) vs No unmeasured confounding (Rubin)** -- the paper uses the word "exchangeability" (p. 760: "adjust for all confounding factors required to ensure comparability (exchangeability) of the groups"). Attributing the term to Hernán-Robins and reading this use as consistent with the Robins paradigm are this page's characterisation, following the Disambiguation Dictionary row, and are not established by this paper.
- **Confounding vs Selection bias** -- the paper treats selection-type biases (prevalent users, p. 760; postbaseline eligibility, p. 759; follow-up starting after randomization, p. 761) separately from confounding by non-random assignment (p. 760), though it does not state this contrast itself. Reading the framework as addressing biases that confounding adjustment alone cannot fix is this page's inference; the paper says the approach "helps avoid common methodologic pitfalls" (p. 758) and "naturally leads to analytic approaches that prevent apparent paradoxes and common biases" (p. 762). The new-user (initiator) design is presented as a simple way to avoid biases from selecting individuals who meet eligibility criteria that are defined after the initiation of a treatment strategy and are therefore possibly affected by it, with the comparison of prevalent (current) users with never users as the example (p. 760; ref 11 for the general point, refs 12 and 13 for the prevalent-user example).
- **Estimand vs Estimator vs Estimate** -- the 7-component protocol explicitly separates the causal contrast of interest (component 6, the estimand -- ITT effect, per-protocol effect) from the analysis plan (component 7, the estimator -- e.g., IPW-adjusted comparison of 5-year risks). (The estimand and estimator labels, and the IPW-adjusted comparison of 5-year risks as an example, are this page's mapping; the paper's own terms are causal contrasts and analysis plan.) This separation is a structural feature of the framework.

## Quotes

> "Causal inference from large observational databases (big data) can be viewed as an attempt to emulate a randomized experiment—the target experiment or target trial—that would answer the question of interest." (p. 758)

> "Though the concept of a target trial is implicit in many big data analyses, the target trial itself is rarely characterized. In this paper, we outline a framework for comparative effectiveness research using big data that revolves around the explicit description and emulation of the target trial." (p. 758)

> "We can only emulate target trials without blind assignment, which is the standard design of pragmatic trials, because individuals in the data set and their health care workers are usually aware of the treatments that participants receive." (p. 760)

> "Although it is generally impossible to determine whether the emulation failed because of uncontrolled confounding, indirect approaches may alert about possible unmeasured confounding." (p. 760)

> "To estimate the per-protocol effect in both true randomized trials and emulated trials like ours, adjustment for baseline and postbaseline confounding is necessary when the treatment strategies under study are sustained over time. Because postbaseline prognostic factors associated with subsequent adherence to the strategies may be affected by prior adherence, Robins's g-methods are generally required, even in the absence of unmeasured confounding and model misspecification." (p. 761)

> "The target trial approach is consistent with a formal counterfactual theory of causality (4) yet avoids the theory's often unfamiliar mathematical notation and concepts." (p. 762)

> "we did not consider target trials with interference (52–54) or crossover, and we ignored effects that may result from the scaling up of the treatment strategies outside of the studied populations." (p. 762)

> "Even so, the target trial approach allows us to systematically articulate the tradeoffs that we are willing to accept." (p. 763)

> "Refrain from taking hormone therapy during the follow-up. Initiate estrogen plus progestin hormone therapy at baseline and remain on it during the follow-up unless you are diagnosed with deep vein thrombosis, pulmonary embolism, myocardial infarction, or cancer." (Table 1, p. 759)

## Open Questions

Questions raised by the paper but not answered (own additions, traceable to the paper's scope):

1. The paper states that analyses with a grace period are "geared towards estimating a per-protocol effect" (p. 762) because cloning prevents ITT estimation. Under what conditions, if any, can a modified ITT-like estimand be recovered with cloning? The cloning literature (refs 35-38) presumably addresses this, but this paper does not.
2. The paper describes multiple nested trials for handling eligibility met at multiple times (pp. 761-762, refs 31-33). What are the statistical properties (efficiency, bias) of the nested-trial approach versus the single-eligible-time approach? The paper notes the second strategy "can be more efficient" but defers details.
3. The paper did not consider target trials with interference (p. 762, refs 52-54). Can TTE be extended to settings with interference (e.g., vaccine trials with herd immunity effects), or is this a fundamental limitation?
4. The reversed target trial approach for detecting uncontrolled confounding (p. 760, ref 13) -- how powerful is this diagnostic in practice? What fraction of confounding biases would it detect vs miss?
5. The paper mentions that novel technologies (NLP, advanced image processing, machine learning) might ameliorate unmeasured confounding by extracting information from previously impractical sources (p. 760, refs 19-21). Has this prediction been realized in the decade since publication?

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 5 fixes applied: TL;DR removed spurious "causal" before "question of interest" (D3-01); grace-period header page ref corrected pp. 762 -> pp. 761-762 (D6-02); ref 13 characterization aligned to this paper's framing rather than imported from ref 13's own conclusions (D3-02); Limitations item 3 blind-ascertainment page ref corrected p. 761 -> p. 760 (D6-01); Limitations item 4 restored dropped qualifier "unfamiliar with the data" and "both" (D4-01). status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-21 — [hardening-sweep] (full-80 batch4, audit-only — status stays ai-verified; beyond-cosmetic edit → queued for stale-reverify): 1 confirmed page-locator fix — §Open Questions item 5 "novel technologies (NLP, advanced image processing, ML)… (p. 761, refs 19-21)" → "(p. 760, refs 19-21)" (the refs-19-21 paragraph is in the right column of printed p.760, PDF-visual-confirmed; same p.761→p.760 class as the 2026-06-09 D6-01 fix). 2 structural section-span candidates refuted as defensible (Assignment-procedures "(pp.760-761)" and Defining-time-zero "(pp.761-762)" — section/discussion spans, finder uncertain) + 1 visual candidate refuted (the "we did not consider…" blockquote starts lowercase mid-sentence — a standard leading partial quote, no ellipsis required). Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch4.md`.
- 2026-06-22 — [cross-verify] Stale-reverify GPT /cross-verify gate (verifier codex(gpt-5.5), 2 chunks, 2 rounds) re-verifying the 2026-06-21 hardening-sweep batch4 fix + the 2026-06-18 slug-drift edit. CONVERGED round 2. Round 1 surfaced 1 beyond-sweep fix (re-verified vs source p.758): §Background negation-scope `not feasible, ethical, or timely` → `not feasible, ethical, and timely` (source p.758: "the target trial—is not feasible, ethical, and timely"; "and" vs "or" changes the logical scope under negation). Round 2 0 confirmed (the "7 protocol components incl. analysis plan" = Table 1 verbatim; "no quantitative effect estimates are reported" is accurate — the paper's illustrative thresholds, e.g. CD4 500 cells/μL, are not effect estimates — both REFUTED). Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch4.md` §8 (stale-reverify outcome). Stays ai-verified.

</details>
