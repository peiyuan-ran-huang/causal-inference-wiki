---
title: "The target trial framework for causal inference from observational data: Why and when is it helpful?"
type: source
tags:
  - TTE
  - target-trial-emulation
  - causal-inference
  - observational
  - ITT
  - per-protocol
  - conditional-exchangeability
  - immortal-time
  - selection-bias
  - well-defined-intervention
  - comparative-effectiveness
  - design-bias
created: 2026-07-01
last_updated: 2026-12-23
status: cross-verified
sources:
  - hernan2025targettrialframework
citation_key: hernan2025targettrialframework
study_design: methods-paper
doi: 10.7326/ANNALS-24-01871
audit_scope: facts-only
audited_on: 2026-07-01
audited_by: confirming-CI-audit-opus
cross_model_verified_by: codex(gpt-6)
cross_model_verified_on: 2026-12-23
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-23 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.7326/ANNALS-24-01871](https://doi.org/10.7326/ANNALS-24-01871)

# The target trial framework for causal inference from observational data: Why and when is it helpful?

## TL;DR
Hernán, Dahabreh, Dickerman & Swanson (*Annals of Internal Medicine*, 2025) answer two questions about target trial emulation — "Why is it helpful?" and "When is it helpful?" They describe a 2-step framework for causal inference from observational data: (1) specify the protocol of the hypothetical randomized pragmatic trial (the target trial) that would answer the causal question of interest, and (2) use the observational data to attempt to emulate that trial. The framework's value is not statistical innovation ("few or no methodological innovations") but reducing the ambiguity of causal questions and preventing common **design** biases (such as those involving selection and immortal time); it "resolves problems related to incorrect design but not those related to data limitations" (e.g., unmeasured confounding, measurement error). In the authors' experience, the framework is especially helpful when (i) the treatment strategies are based on sufficiently well-defined interventions and (ii) the components of the target trial protocol can be mapped to existing or newly generated data.

## Background
Randomized trials are often not available to answer a causal question about the comparative effectiveness or safety of interventions; in such cases, causal inferences are drawn from observational data. Using observational data to explicitly emulate a hypothetical randomized trial — the target trial — has received much attention from researchers in recent years. The authors note that "[a]ntecedents to the idea of the target trial emerged in statistics and econometrics in the middle of the 20th century," and that concepts akin to "target trial emulation" "were the basis of subsequent causal inference discussions ... until its general formalization by Robins in 1986." The increasing popularity of the approach raises questions about its utility and scope, which the authors condense into two key questions — "Why is it helpful?" and "When is it helpful?" To answer them, they propose an updated structure for target trial emulations, clarify what problems the approach does and does not solve, and describe settings where it is advantageous. They begin with a brief review of why randomized trials are a deservedly trusted tool for causal inference in health research.

## Methods
This is a conceptual/methodological perspective (not an empirical study). It develops the framework's structure and the specify-then-emulate logic.

**Why randomized trials are trusted (3 reasons).** Randomized trials are trusted to guide decisions about treatment strategies for 3 reasons: they ask a well-defined causal question, describe a plan to collect data, and incorporate a mechanism (randomized assignment of treatment) to answer the causal question using the collected data "without the need for unverifiable assumptions, provided that the data were collected as planned." The random assignment of treatment strategies is "the defining characteristic of randomized trials."

**The protocol components (6 + 1).** A well-conducted trial's protocol specifies six components: (a) the eligibility criteria for study participants, (b) the treatment strategies that will be compared, (c) the method of treatment assignment (for example, double-blinded), (d) the outcomes of interest, (e) the start and end of follow-up, and (f) the causal contrast (for example, the intention-to-treat effect). "These 6 components of the trial protocol articulate an unambiguous question about a causal effect, which is referred to as the causal estimand." A seventh component is the description of the statistical analysis, "which can be referred to as the estimation procedure or estimator of the causal effect." The intention-to-treat effect (a contrast of the outcome distribution under assignment to different treatment strategies) "can therefore be referred to as the effect of assignment"; the per protocol effect is "the effect of receiving the assigned treatment strategies as indicated in the trial's protocol."

**Two steps: specification and emulation.** Observational studies "by definition, do not incorporate randomized assignment, but there is no reason they should not ask well-defined causal questions." The authors stress that "the lack of an explicitly stated, well-defined question is a common problem of causal inference from observational data, which leads to inappropriate data analyses and estimates that are hard to interpret." The emulation "begins with the mapping of eligibility criteria, treatment strategies, assignments, outcomes, and follow-up to the available data items"; the process "usually is to construct a data set that looks approximately as if the target trial had actually been conducted." Assignment, for instance, is mapped to observational items such as prescription of a treatment.

**The target trial is an emulable, typically pragmatic trial — not an idealized one.** "It is important to note that the target trial is not an idealized randomized trial that the investigators would design and conduct in the absence of constraints. Rather, the target trial is a randomized trial that can be reasonably emulated with the available observational data." Consequently the target trial is typically a pragmatic trial, and "[s]pecification and emulation are not independent procedures: A trial that cannot possibly be emulated cannot be the target of an actual observational analysis." If an eligibility criterion cannot be mapped to the existing data at all, the Specification should be modified by removing that criterion; if it can be only partly operationalized, the Emulation must explain that, and sensitivity analyses can explore the impact of different mappings.

**The updated structure (Figure — reproduced below).** The updated format organizes the Specification column into 3 sections: (1) the elements that define the causal estimand; (2) the assumptions made to identify the causal estimand in the target trial; and (3) the estimator (data analysis) that, under the identifying assumptions and any additional modeling assumptions, would yield a valid estimate of the causal estimand if the target trial were conducted. The table "reorganizes and expands on previously proposed items for the target trial framework, which were themselves an expansion of previous proposals." The Emulation column outlines how each element of the causal estimand is mapped to existing data (or measured if new data are collected), the identifying assumptions, and the data analysis.

*Figure. Example of specification and emulation of a target trial with the emulation based on existing data* (transcription of the table, reformatted for markdown):

| | Specification | Emulation |
|---|---|---|
| **Causal Estimand** | Eligibility criteria | Data mapping for each criterion\* |
| | Treatment strategies | Data mapping for each component |
| | Assignment (unmasked) | Data mapping for assignment† |
| | Outcomes | Data mapping for each outcome |
| | Start/end of follow-up | Same |
| | Causal contrasts‡ | Observational analogues of causal contrasts |
| **Identifying Assumptions** | For effect of assignment (intention-to-treat): Randomized assignment§ | Assumption of conditional exchangeability‖; list baseline confounders and describe data mapping for each one |
| | If applicable, assumption of conditional exchangeability for: Loss to follow-up (list factors) | Data mapping for each factor |
| | Competing events (list factors) | Data mapping for each factor |
| | For per protocol effect: Assumption of conditional exchangeability (list baseline/time-varying confounders) | Data mapping for each confounder |
| **Estimator** | For each causal estimand: data analysis, including subgroup analyses, and modeling assumptions | Describe modifications required for emulation, if any, and sensitivity analyses |

Table footnotes (verbatim):
- \* Except willingness to participate in an experiment, which in practice is an eligibility criterion for the target trial but not for its emulation.
- † For example, treatment prescription or dispensation.
- ‡ Incorporating competing events, when appropriate. The causal estimand implicitly includes no loss to follow-up and therefore the assumption that no loss to follow-up corresponds to a sufficiently well-defined intervention.
- § No need for adjustment is expected, but adjustment may be justified in the presence of random imbalances in baseline factors.
- ‖ The assumption that the baseline confounders are known and measured.

Figure caption note (verbatim): "The causal contrasts are the effect of assignment (with conditional exchangeability as the identification assumption) and the per protocol effect. The identifying assumptions are the assumptions that are needed to identify the effect even if the sample size were infinite."

## Identification
The framework makes the identifying assumptions explicit. "The identifying assumptions are, informally, the assumptions that are needed to quantify (or identify) the effect even if the sample size were infinite."

- **Effect of assignment (intention-to-treat).** In a target trial with randomized assignment, "the identifying assumption of no baseline confounding, used for the intention-to-treat effect, would be expected to hold by design." In the paper's example of an emulation, the key identifying assumption for this effect is that "the baseline confounders are known and measured; this is also referred to as conditional exchangeability between groups assigned to different treatment strategies (which roughly corresponds to the terms selection on observables and no omitted variable bias used in other disciplines)."
- **Selection from loss to follow-up / competing events.** Even with random assignment at baseline, "assumptions about potential selection bias due to loss to follow-up or competing events would generally be needed for the intention-to-treat effect." Competing events, when present, "need to be incorporated in the specification of the causal contrast, whose valid estimation may require additional assumptions."
- **Per protocol effect.** "[A]ssumptions about baseline and time-varying confounding are generally required to identify the per protocol effect in the target trial." Unadjusted estimates of per protocol effects (often obtained by excluding participants when they stop following their assigned strategy) "may not be valid because the receipt — as opposed to the assignment — of treatment is not randomized," so valid estimation "relies on assumptions that are not justified by randomization alone."
- **Randomization is the only necessary difference.** "In fact, the randomized assignment is the only necessary difference between a target trial and an analysis of observational data that emulates it. Emulating a target trial with observational data requires assumptions that, if they held true, would make up for the lack of randomized assignment and support the identification of some causal effects of interest as if randomized assignment had actually occurred."
- **Other identification strategies.** The framework "can be used with other identification strategies, such as instrumental variable estimation, difference-in-differences, or proximal causal inference." Sensitivity analyses can be conducted to explore the impact of different identifying assumptions.

## Results
The paper's substantive content is its argument for *why* and *when* the framework helps.

**Why is the target trial framework helpful?**
- **Articulation of the question.** By explicitly specifying eligibility criteria, treatment strategies, assignments, outcomes, follow-up, and causal contrast, "investigators can articulate precise causal estimands without being versed in technical language involving counterfactuals." By explicitly specifying the assumptions and data analysis, they "can conduct analyses of the observational data that naturally parallel those of a randomized trial." The framework facilitates both the articulation of the question — "especially when the question involves treatment strategies that are sustained over a period of follow-up" — and the implementation of sound procedures to answer it.
- **Prevents design biases.** "[A]n explicit target trial emulation helps to eliminate design biases arising from decisions made by the investigators when designing their analyses of observational data. Common design biases, such as those involving selection and immortal time, are prevented" because the study population is "defined by eligibility criteria that are met at the time of assignment to a treatment strategy rather than at some earlier or later time." Restricting one treatment group to people who never started treatment during follow-up "can introduce selection bias"; restricting one group to people who started treatment at some point during follow-up "can introduce immortal time bias." The historical failures (below) "illustrate the design biases that can arise in practice when eligibility determination and assignment to treatment strategies are not synchronized."
- **Does NOT fix data biases.** "An explicit target trial emulation can help avoid design biases but does not eliminate data biases arising from data limitations, such as measurement error and insufficient information to adjust for confounding and selection bias from losses to follow-up. A target trial emulation that relies on adjustment for baseline confounders will fail when important confounders are unmeasured or mismeasured in the observational data." A goal of emulation is "preventing design biases so that investigators can focus their attention on data limitations (such as unmeasured confounding)."
- **Two 20th-century failures reanalysed.** Observational studies reported apparently strong protective effects of hormone therapy on coronary heart disease and of statins on cancer, but randomized trials did not confirm these benefits. "Subsequent investigations revealed that these failures were not explained by limitations of the observational data but by errors in how the data were used." In reanalyses that explicitly specified the causal estimand via a target trial protocol and emulated it, "the discrepancies between the observational studies and the randomized trials disappeared or were greatly attenuated." "[A] prerequisite for answering the causal question was translating it into an estimand that included a contrast of well-defined interventions."
- **What the framework *is*.** "[T]he target trial framework is a structured procedure to operationalize good practices for study design, data analysis, and reporting." These good practices "can be appropriately implemented in observational research without explicit reference to a target trial, as investigators have done in the past and continue to do now," yet "are not universally incorporated in observational research in the health and social sciences." The flaws "tend to be more severe when it is necessary to account for time-varying treatments and confounders." The framework can be viewed as "methodological scaffolding for investigators, especially those who are not expected to be experts in causal inference methods." "It is important to note that the target trial framework is not a statistical method or a particular estimation procedure but a unifying approach for asking and attempting to answer causal questions using observational data. From a statistical standpoint, target trial emulation provides few or no methodological innovations because most components of the framework have been described previously."

**When is the target trial framework helpful?**
Two conditions: "(i) the treatment strategies in the causal estimand are based on sufficiently well-defined interventions, and (ii) the investigators can map the components of the target trial protocol to existing or newly generated data." Under both, observational analyses "can typically be recast as the emulation of a target trial," which clarifies the causal question, helps avoid design errors, and facilitates transparent reporting of compromises. "[W]hen conditions (i) and (ii) hold, in our experience, the target trial framework is especially helpful."

- **If it is uncertain whether (i) holds.** When there is reasonable debate among subject-matter experts over whether an intervention is sufficiently well defined (for example, the effect of social media), "the target trial framework facilitates concrete discussion about this disagreement." For more extreme cases based on ill-defined interventions that "may be too vague for articulation of a hypothetical experiment (such as the effect of loneliness)," it may be argued that "meaningful quantitative causal inference is not possible, regardless of the chosen identification strategy and estimator." However, asking investigators to articulate the estimand by specifying a target trial protocol "may lead to targeting better-defined interventions."
- **If (ii) does not hold.** Using the example of the effect of US tax reform on the next generation's life expectancy (there is "only 1 United States," so "no observational data set can be used to emulate a hypothetical experiment in which we observe different 'United States' under different tax policies over the same period"), the paper considers 3 possible approaches: (1) compare subsets of the United States (for example, states or counties) under different tax policies over the same period — but subset data "may not suffice to make inferences about the effect of scaling up the policy change to the entire population, particularly when scaling up the intervention changes the system (or the intervention itself) in fundamental ways"; (2) if the new policy were actually implemented, a "synthetic United States" combining information from other countries — which "requires very strong assumptions about stability and comparability across countries"; of both approaches the paper says that they "may require waiting many decades to obtain the effect estimate"; and (3) building a mathematical model of the system's structure to simulate outcomes under different policies — often used in public health, economics, and other disciplines for questions with system-wide interventions, long-term horizons, or other components that cannot be directly mapped to data, where "identifying the causal effect typically requires unverifiable modeling assumptions about the mechanisms that govern the system."
- **The feasibility boundary.** "Put simply, target trial emulation is not possible when the corresponding randomized trial is not possible, not even in principle." First, when treatment strategies are not based on sufficiently well-defined interventions, "neither a randomized trial nor its observational emulation is feasible because the causal question is too vague ... the counterfactual contrast is ill defined." Second, when protocol components cannot be mapped to data "because no suitable data exist or can ever exist," neither is feasible "because the causal question is too complex" — the counterfactual contrast may be well defined, but the question "involves a thought experiment that is not tethered to the real world."
- **Emulations may share trial limitations (transportability).** "The limitations of feasible randomized trials may also be present in their emulations." Inferences "from a randomized trial conducted in a particular study population at a particular time may not apply to another population with different characteristics or to the same population at a different time." A COVID-19 vaccine trial giving a valid estimate of the effect of assignment among previously unexposed people "may not appropriately quantify the effect in previously exposed people (different effect modifiers at baseline); in a community under lockdown (different interference patterns); or after changes in behavior ... (different environment)." "Neither a randomized trial nor its observational emulation can produce inferences that are automatically transportable across times, places, and populations."

**Conclusion.** "Explicitly emulating a specified target trial when analyzing observational data prevents design-induced biases and makes assumptions more transparent. However, the most impactful contribution of the target trial framework is reducing the ambiguity of causal questions because we cannot provide valid answers if we do not know what the question is."

<!-- The paper's single display item ("Figure") is a text table (specification and emulation of a target trial), not a graphical figure; its full content, footnotes (*, †, ‡, §, ‖), and caption note are transcribed verbatim into ## Methods above. No graphical figures to extract; figure-extract skipped for this text-only methods paper. -->
## Limitations
The paper is a perspective/methods article with no formal limitations section, but it explicitly delimits the scope of the framework:

- **Resolves design, not data, problems.** Target trial emulation "resolves problems related to incorrect design but not those related to data limitations." It "does not eliminate data biases arising from data limitations, such as measurement error and insufficient information to adjust for confounding and selection bias from losses to follow-up," and an emulation "that relies on adjustment for baseline confounders will fail when important confounders are unmeasured or mismeasured in the observational data."
- **Not a statistical innovation.** "From a statistical standpoint, target trial emulation provides few or no methodological innovations because most components of the framework have been described previously"; it "is not a statistical method or a particular estimation procedure but a unifying approach."
- **Infeasible when the corresponding trial is infeasible in principle.** Not possible when interventions are not sufficiently well-defined (causal question too vague / counterfactual contrast ill defined) or when protocol components cannot be mapped to any data that exist or could ever exist (causal question too complex).
- **Non-transportability.** The limitations of feasible trials may also be present in their emulations: inferences are not "automatically transportable across times, places, and populations."
- **Good practices predate the framework.** The good practices the framework operationalizes "can be appropriately implemented in observational research without explicit reference to a target trial."

## Connections
- [target-trial-emulation](../methods/target-trial-emulation.md) — the method root this paper defines and motivates.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — in the paper's example of an emulation, the key identifying assumption for the intention-to-treat effect: "the baseline confounders are known and measured" (Figure footnote ‖); the paper notes it "roughly corresponds to ... selection on observables and no omitted variable bias."
- [consistency](../assumptions/consistency.md) — condition (i) (sufficiently well-defined interventions) is needed for the counterfactual contrast to be well defined (when it fails, the contrast is "ill defined", p. 8); the paper frames ill-defined interventions (e.g., the effect of loneliness) as the boundary where this footing fails.
- [immortal-time-bias](../pitfalls/immortal-time-bias.md) — one of the "[c]ommon design biases" the framework prevents by synchronizing eligibility with assignment.
- [selection-bias](../concepts/selection-bias.md) — the other named design bias the framework prevents; restricting one treatment group to people who never started treatment during follow-up, for example, can introduce it.
- [vague-intervention](../pitfalls/vague-intervention.md) — ill-defined / too-vague interventions (loneliness) mark where condition (i) fails and it may be argued that meaningful quantitative causal inference is not possible.
- [intention-to-treat](../estimands/intention-to-treat.md) — the "effect of assignment," one of the two causal contrasts in the Figure.
- [per-protocol](../estimands/per-protocol.md) — the per protocol effect, the Figure's second causal contrast, generally requiring baseline + time-varying confounding assumptions.
- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) (extends) — the target trial framework (ref 11) whose items this paper "reorganizes and expands on" in an updated structure.
- [src-hernan-2020-what-if-ch22-target-trial-emulation](src-hernan-2020-what-if-ch22-target-trial-emulation.md) — the *What If* textbook chapter (the book is ref 26) on target trial emulation.
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) — companion TTE framework paper by the same lead author (vault sibling; not in this paper's reference list).
- [src-hernan-2025-structural-description-immortal-time-biases](src-hernan-2025-structural-description-immortal-time-biases.md) — ref 28, cited for the immortal-time design bias the framework prevents.
- [src-caniglia-2023-sequence-target-trials-immortal-time](src-caniglia-2023-sequence-target-trials-immortal-time.md) — batch-sibling; sequence-of-target-trials treatment of immortal time.
- [src-matthews-2024-benchmarking-swedeheart-reduce-ami](src-matthews-2024-benchmarking-swedeheart-reduce-ami.md) — batch-sibling; applied TTE benchmarked against a randomized trial.
- [src-chiu-2024-metformin-first-trimester-nonlive-birth](src-chiu-2024-metformin-first-trimester-nonlive-birth.md) — batch-sibling; applied TTE in pregnancy pharmacoepidemiology.
- [src-huybrechts-2025-modern-evidence-generation-pregnancy](src-huybrechts-2025-modern-evidence-generation-pregnancy.md) — batch-sibling on modern evidence generation in pregnancy.
- [src-lin-2026-clone-censor-weight-hpv-vaccination](src-lin-2026-clone-censor-weight-hpv-vaccination.md) — batch-sibling; clone-censor-weight estimation of a per-protocol-style effect.
- [src-acton-2023-core-concepts-pharmacoepidemiology-biases](src-acton-2023-core-concepts-pharmacoepidemiology-biases.md) — batch-sibling on design-related biases in pharmacoepidemiology.

## Common confusions
Per CLAUDE.md Disambiguation Dictionary (Tier 1 Q4 mandatory):

- **ITT (TTE) vs Per-protocol (TTE)** — the two causal contrasts in the paper's Figure. For the effect of assignment (intention-to-treat), no baseline confounding is expected to hold "by design" in the target trial; the paper's example of an emulation rests on conditional exchangeability for baseline confounders; in both, assumptions about selection bias due to loss to follow-up or competing events are generally needed as well. The per protocol effect "generally" requires assumptions about "baseline and time-varying confounding"; estimates obtained by naively excluding non-adherers "may not be valid because the receipt — as opposed to the assignment — of treatment is not randomized" (consistent with the Dictionary rule: ITT preserves randomization-style analysis; per-protocol requires g-methods / adjustment for time-varying confounding by adherence).
- **Conditional exchangeability (Hernán-Robins) vs No unmeasured confounding (Rubin)** — the paper explicitly bridges cross-disciplinary names: conditional exchangeability "roughly corresponds to the terms selection on observables and no omitted variable bias used in other disciplines," in the sense of the vault Dictionary's row on conditional exchangeability and no unmeasured confounding (operationally equivalent under potential outcomes; other paradigm names redirect).
- **Estimand vs Estimator vs Estimate** — the paper separates the causal estimand (the "unambiguous question about a causal effect" articulated by the 6 protocol components) from the estimator ("the description of the statistical analysis ... the estimation procedure or estimator of the causal effect," the 7th component), a clean instance of the Dictionary's three-way distinction.
- **Identification vs Estimation** — the paper's identifying assumptions "are, informally, the assumptions that are needed to quantify (or identify) the effect even if the sample size were infinite," exactly the Dictionary's separation of identification (a property of the model + assumptions, not sample size) from estimation.
- **Confounding vs Selection bias** — the paper distinguishes *design* biases it prevents (selection bias, immortal time, from unsynchronized eligibility and assignment) from *data* biases it does not eliminate, which arise from data limitations (such as measurement error, unmeasured or mismeasured confounders, and insufficient information to adjust for selection bias from losses to follow-up), a split that only partly follows the Dictionary's distinction between conditioning on a shared effect (selection) and a shared cause opening a backdoor path (confounding).

## Quotes
> "A helpful 2-step framework for causal inference from observational data is 1) specifying the protocol of the hypothetical randomized pragmatic trial that would answer the causal question of interest (the target trial), and 2) using the observational data to attempt to emulate that trial." (Abstract, p. 1, author-manuscript version)

> "We clarify that target trial emulation resolves problems related to incorrect design but not those related to data limitations." (Abstract, p. 1, author-manuscript version)

> "In fact, the randomized assignment is the only necessary difference between a target trial and an analysis of observational data that emulates it." (p. 5, author-manuscript version)

> "It is important to note that the target trial framework is not a statistical method or a particular estimation procedure but a unifying approach for asking and attempting to answer causal questions using observational data. From a statistical standpoint, target trial emulation provides few or no methodological innovations because most components of the framework have been described previously." (p. 6, author-manuscript version)

> "Put simply, target trial emulation is not possible when the corresponding randomized trial is not possible, not even in principle." (p. 8, author-manuscript version)

> "However, the most impactful contribution of the target trial framework is reducing the ambiguity of causal questions because we cannot provide valid answers if we do not know what the question is." (Conclusion, p. 8, author-manuscript version)

## Open Questions
- The paper argues the framework's "most impactful contribution" is reducing question ambiguity, while conceding it offers "few or no methodological innovations." How should this reframe the way TTE studies are evaluated by reviewers — as design/reporting discipline rather than as a novel estimator?
- Conditions (i) and (ii) are presented as the joint criterion for helpfulness, but the paper treats "sufficiently well-defined" and "mappable to data" qualitatively. Are there operational thresholds (or a graded scale) for when an intervention is "well-defined enough," beyond expert debate?
- For system-wide questions where (ii) fails, the paper lists subset comparison, synthetic-control, and mechanistic simulation as alternatives. When (if ever) can these be combined with, rather than substituted for, a target-trial specification?

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->


