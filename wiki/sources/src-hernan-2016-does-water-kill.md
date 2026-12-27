---
title: "Does Water Kill? A Call for Less Casual Causal Inferences"
type: source
tags:
  - causal-inference
  - consistency
  - well-defined-intervention
  - observational
  - vague-intervention
  - potential-outcomes
  - target-trial
  - commentary
created: 2026-06-06
last_updated: 2026-12-26
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-09
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources:
  - hernan2016doeswaterkill
citation_key: hernan2016doeswaterkill
study_design: commentary
doi: 10.1016/j.annepidem.2016.08.016
paradigm: Robins
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-26, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1016/j.annepidem.2016.08.016](https://doi.org/10.1016/j.annepidem.2016.08.016)

# Does Water Kill? A Call for Less Casual Causal Inferences

Hernán MA. Does Water Kill? A Call for Less Casual Causal Inferences. *Annals of Epidemiology*. 2016;26(10):674-680. doi:10.1016/j.annepidem.2016.08.016

## TL;DR

Hernán (2016) argues that the potential outcomes approach (quantitative counterfactual theory) explicitly highlights the inherent vagueness of causal questions, and that this transparency is a feature, not a flaw. The paper reviews the consistency condition, decomposes it into two components -- (1) sufficiently well-defined interventions and (2) linkage between interventions and data -- and proposes a taxonomy of well-defined interventions (feasible vs infeasible, present vs absent in the data) with implications for scientific and policy decisions. The commentary addresses three common misunderstandings about the potential outcomes framework.

## Background

The potential outcomes approach, formalized by Neyman (ref [1]) for randomized experiments, extended to nonexperimental -- or observational -- studies with time-fixed treatments by Rubin (refs [2,3]), and generalized to randomized and observational settings with time-varying treatments by Robins (refs [4,5]), provides conceptual definitions and supports analytic methods for producing and interpreting numerical estimates of causal effects. However, the potential outcomes approach is not universally accepted. In the same issue of the journal, Schwartz et al. (ref [6]) criticize some restrictions imposed on causal inference by quantitative counterfactual theory. A recent article (Vandenbroucke et al., ref [7]) warns that the approach is damaging and "hardline", is based on "a restrictive set of convictions", makes "imperious claims", and "cannot explain how [other approaches work]" (p. 674). Others have said that the approach is "socially conservative" because "it neglects, discourages, and dismisses [...] radical change" (ref [8]).

This commentary is based on a talk delivered at the John Snow Lecture Theater, London School of Hygiene and Tropical Medicine, during the UK Causal Inference Meeting, April 14, 2016. It addresses three common misunderstandings about the potential outcomes framework:

1. **First misunderstanding** (shoot-the-messenger): The potential outcomes approach explicitly highlights the inherent vagueness of all causal questions, and some critics have used this transparency as ammunition against it (p. 674).
2. **Second misunderstanding** (confusing quantitative and philosophical causality): The potential outcomes approach is concerned with questions of the sort "what is the average causal effect of $`A`$ on $`Y`$?" in a particular setting, where the answer is a number (or several numbers) plus a statistical measure of uncertainty. Philosophical discussions about causality often revolve around "is $`A`$ a cause of $`Y`$?" where the answer is "yes" or "no" -- the potential outcomes approach does not privilege a particular definition of "cause" and therefore may not necessarily provide definite yes/no answers to questions about causes (ref [11]) (p. 674).
3. **Third misunderstanding** (restriction to feasible interventions): Some critics believe the potential outcomes framework restricts causal inference to the effects of humanly feasible, or practicable, interventions (ref [13]). This is not necessarily the case (p. 675).

## Methods

This is a conceptual commentary, not an empirical study. The argument proceeds through the following structure:

**Causal contrasts.** The average causal effect of a binary treatment $`A`$ on an outcome $`Y`$ in a particular population is expressed as $`E[Y^{a=1}] - E[Y^{a=0}]`$, where $`Y^{a=1}`$ is the counterfactual outcome that would have been observed had an individual received treatment level $`a = 1`$, $`Y^{a=0}`$ is the outcome under $`a = 0`$, and $`E[Y^a]`$ is the mean of $`Y^a`$ in the population of interest. A nonzero average causal effect $`E[Y^{a=1}] - E[Y^{a=0}] \neq 0`$ can be viewed as a sufficient, but not necessary, condition for $`A`$ to be "a cause" (ref [11]). Therefore, a counterfactual contrast like $`E[Y^{a=1}] - E[Y^{a=0}]`$ can be used to define causal effects, but it cannot generally be used to identify causes because it cannot encompass all definitions of "cause" (p. 675).

**The consistency condition.** In its simplest form, consistency is stated as $`Y^a = Y`$ for every individual with $`A = a`$. That is, among individuals who received treatment level $`A = a`$, their potential outcome $`Y^a`$ under treatment level $`a`$ is equal to their observed outcome $`Y`$. The paper unpacks this by explicitly describing its two main components (ref [3]): (1) the definition of the interventions $`a`$ and (2) their linkage to the data (p. 675).

**Component #1 -- Sufficiently well-defined interventions.** The paper uses the "does water kill?" example (an homage to John Snow) to demonstrate that the question "does exposure to water have a non-null average causal effect on the 1-week risk of death among London residents in 1854" is too vague because the treatment "water" is ill-defined. It can mean fresh water, salty water, a specific volume, from a specific source, over a specific period, compared with a specific alternative. The paper presents a series of progressively refined "versions" of the treatment (numbered #2 through #8); the most refined, "Version #8", is drinking a swig of water from the Broad Street pump between August 31 and September 10, and not initiating a rehydration treatment if diarrhea starts, compared with drinking all your water from other pumps (p. 675). It separately invokes a hypothetical "Version #1,000,000" to illustrate that even an exhaustively long specification would be "very long but still imprecise" (p. 675).

A similar progression is applied to the question "does obesity shorten life?" (ref [28]), showing that even "having a BMI >= 30" requires progressive refinement (at what age, achieved how, maintained how long, compared with what alternative trajectory) (p. 676).

The best we can do is to specify the versions of treatment with as much detail as we believe necessary, which is precisely what protocols of randomized experiments do (p. 676). The paper concludes that: (1) the original question was hopelessly vague because there are many possible versions of the treatment "water"; (2) certain degree of vagueness remains despite efforts to refine; however, experts are more comfortable with version 8 than with versions 1 and 2; (3) experts believe that many versions of treatment are irrelevant and do not bother to specify them (p. 676). Declaring a version of treatment sufficiently well-defined is a matter of agreement among experts based on available substantive knowledge, and a question viewed as relatively well-defined at present may turn out to be viewed as too vague in the future (p. 676).

**Component #2 -- Linkage between interventions and the data.** Even with sufficiently well-defined interventions, the consistency condition $`Y^a = Y`$ requires that the existing versions of treatment in the data can be linked to the interventions $`a`$. If the data come from a population of 50-year-olds in which some became obese through interactions between their genes, gut bacteria, and environmental exposures throughout their lifetimes, we would not expect the 10-year death risk of those individuals to equal the death risk of individuals who became obese through a decade of smoking cessation and physical inactivity. Therefore, we would not use those data to quantify the effect of hypothetical public health interventions on smoking and physical activity (p. 677). Ill-defined interventions like "exposure to water", "obesity", "high blood pressure" do not allow us to interpret causal effect estimates and neither do well-defined interventions in the absence of appropriate data (p. 677). One way out is to assume that the effects of all versions of treatment are identical or at least all in the same direction, which in some cases may be a reasonable assumption (p. 677).

**Exchangeability and positivity.** The versions of treatment in observational data are not randomly assigned and each may be partly determined by different factors, meaning the set of confounders required to achieve conditional exchangeability depends on the intervention and outcome of interest (ref [28]), and the same goes for the set of confounders over which positivity is required (p. 678). The formal expression of the conditions of exchangeability and positivity (sometimes jointly referred to as ignorability) under multiple versions of treatment are similar to that of the conditions for the identification of direct effects (ref [30]) (p. 678).

**A taxonomy of well-defined interventions and their political implications.** Interventions $`a`$ that define the potential outcome $`Y^a`$ can be classified as either (a) absent in the data or (b) present in the data; and separately as (1) infeasible or (2) feasible. Infeasible interventions, by definition, come with two problems: causal predictions about infeasible interventions cannot yet be verified by conducting a randomized experiment, and infeasible interventions do not necessarily translate into actionable causal inferences because the interventions cannot yet be implemented in practice (ref [34]) (p. 678). The paper also notes a potentially useful function of comparing outcomes under ill-defined interventions: the identification of targets for action (ref [6]). For example, it might be argued that a white-black comparison identifies racism as a target for intervention, which begs the question of how to reduce racism -- a question that can only be answered by sufficiently specifying the feasible interventions that we propose to implement (p. 679). The tension between infeasible interventions and the urgency of action is illustrated by recent discussions about the role of race in the United States: white-black numerical discrepancies in health outcomes have been used to support the statement "race is a cause" of health outcomes (ref [35]), a statement about which the potential outcomes framework has little to say because the interventions of interest are extremely ill defined (p. 678).

## Identification

The paper does not present a formal identification proof but discusses the identifying conditions for the average causal effect from observational data:

- **Consistency**: $`Y^a = Y`$ for every individual with $`A = a`$. Decomposed into two components: (1) sufficiently well-defined interventions (the treatment versions $`a`$ must be specified precisely enough that experts agree no meaningful vagueness remains) and (2) linkage between interventions and data (the versions of treatment in the data can be linked to the interventions of interest).
- **Exchangeability**: The set of confounders required to achieve conditional exchangeability (with positivity sometimes jointly referred to as ignorability) depends on the intervention and outcome of interest (p. 678).
- **Positivity**: Required alongside exchangeability. The set of confounders over which it is required also depends on the intervention and outcome of interest (p. 678).
- **No measurement error and no interference**: Assumed for simplicity (refs [14,15]) (p. 675).

The paper emphasizes that the specification of sufficiently well-defined interventions only ensures the first component of consistency; a relatively unambiguous interpretation of numerical estimates also requires the second component (linkage between interventions and data) (p. 677).

## Results

This is a purely conceptual commentary. There are no empirical effect estimates, no sample sizes, no confidence intervals, and no p-values. The illustrative examples (the "water" question about London residents in 1854, the "obesity" question about US residents in 2016) are used to develop the argument, not to present empirical results. The paper's deliverables are the decomposition of the consistency condition and the taxonomy of well-defined interventions.

<!-- no figures extracted; this source is text-only or figure-extract was skipped -->
## Limitations

The author does not present a formal limitations section. Caveats embedded in the argument include:

- The paper acknowledges that "Certain degree of vagueness remains despite our efforts to refine the versions of treatment" (p. 676) and that "It is impossible to provide an absolutely precise definition of a version of treatment" (refs [19,20]) (p. 675).
- Declaring a version of treatment sufficiently well-defined is a matter of expert consensus: "What we view as a scientifically meaningful, relatively well-defined causal question at present may turn out to be viewed as too vague in the future after learning that finer components of the versions of $`a`$ affect the outcome and therefore the magnitude of the causal effect" (p. 676).
- The potential outcomes approach was "not designed to determine whether $`A`$ is or is not a cause but to quantify the magnitude of the causal effect of $`A`$ on $`Y`$" -- this quantification is only possible when the interventions are sufficiently well defined (p. 677).
- The tension between ill-defined interventions and urgent political or policy decisions is acknowledged: "when the goal is urgent political change rather than an eventual understanding the world, a comparison of ill-defined interventions is simply inadequate to provide input for decision makers, especially in light of the severe political and economic constraints they often face" (p. 679).
- Ethical constraints for genome editing are acknowledged but deferred as "another story" (p. 678).
- The paper questions whether "pure effects" of states of nature (e.g., being obese, being black) that do not depend on how the state was reached generally exist, and therefore whether nonparametric structural equations models (ref [43], Pearl) are always scientifically meaningful (p. 679).

## Connections

- [src-hernan-2020-what-if-ch1-a-definition-of-causal-effect](src-hernan-2020-what-if-ch1-a-definition-of-causal-effect.md) -- Hernán-Robins define the average causal effect $`E[Y^{a=1}] - E[Y^{a=0}]`$ and the consistency condition; this 2016 commentary elaborates the consistency condition's decomposition into well-defined interventions + data linkage.
- [src-hernan-2020-what-if-ch3-observational-studies](src-hernan-2020-what-if-ch3-observational-studies.md) -- the target trial concept, which this commentary uses as a device for sharpening causal questions ("the hypothetical randomized experiment that we would have liked to conduct", p. 676; refs [21-23]).
- [src-hernan-2020-what-if-ch3-observational-studies](src-hernan-2020-what-if-ch3-observational-studies.md) -- exchangeability and positivity conditions discussed in this commentary's "Exchangeability and positivity" section.
- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) -- the chapter on confounding; this commentary adds that the set of confounders required to achieve conditional exchangeability depends on the intervention and outcome of interest (p. 678).
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) -- target trial emulation framework; this commentary provides foundational reasoning for why specifying the target trial protocol sharpens the interventions of interest.
- [src-labrecque-2026-how-and-when-to-use-causal-and-associational-language](src-labrecque-2026-how-and-when-to-use-causal-and-associational-language.md) -- Labrecque & Kezios (2026) on causal and associational language; the "estimated causal effect" terminology requires that the identifying assumptions (including consistency / well-defined interventions) hold.
- [consistency](../assumptions/consistency.md) (assumes) -- the consistency condition ($`Y^a = Y`$ for $`A = a`$) is the central subject of this commentary.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) -- discussed as a condition for causal inference from observational data (p. 678).
- [positivity](../assumptions/positivity.md) (assumes) -- discussed alongside exchangeability (p. 678).
- well-defined-intervention -- forward-ref; the paper's core concept (Component #1 of consistency).
- [intervention-specification-ambiguity](../syntheses/intervention-specification-ambiguity.md) -- this paper is one of the sources of the synthesis on intervention specification ambiguity.

## Common confusions

- **Estimand vs Estimator vs Estimate** (Disambiguation Dictionary) -- the paper does not set out this distinction, but its argument can be read in these terms: the causal estimand ($`E[Y^{a=1}] - E[Y^{a=0}]`$, which requires well-defined interventions to be interpretable), the statistical associations estimated from data (which may not identify the causal estimand if consistency fails), and the estimate itself (a number that is "hard to interpret" without well-defined interventions, p. 677). The first component of consistency turns on whether the interventions $`a`$ in the estimand are sufficiently well defined (p. 675).
- **Identification vs Estimation** (Disambiguation Dictionary) -- the paper's argument concerns identification: whether the average causal effect is identifiable depends on the consistency condition (well-defined interventions + data linkage), without which numerical estimates have no relatively unambiguous interpretation (p. 677). As the paper states, "the specification of sufficiently well-defined interventions only ensures the first component of consistency" (p. 677) -- the second component is needed too, and even then causal inference generally rests on exchangeability and positivity; without a linkage to the data, qualitatively different assumptions about mechanisms are needed (p. 678).
- **Identifiability vs Identifying assumption** (Disambiguation Dictionary) -- the paper treats consistency as an identifying assumption whose first component is a matter of expert judgment about whether the interventions are "sufficiently well defined" ("a matter of agreement among experts based on the available substantive knowledge", p. 676). It calls consistency "a key condition for the identifiability of causal effects from observational data" (p. 675).

## Quotes

> "Can this number be interpreted as a causal effect?" is a key question for scientists and decision makers. The potential outcomes approach, a quantitative counterfactual theory, describes conditions under which the question can be answered affirmatively. This article reviews one of those conditions, known as consistency, and its implications for real world decisions. (Abstract, p. 674)

> The inadequacy of the "does water kill?" question is even more obvious when we try to interpret the meaning of the counterfactual outcome $`Y^{a=1}`$: an individual's 1-week survival under exposure to water. Again, which form of exposure to water? The counterfactual outcome is ill defined because it can mean too many different things, and therefore the average causal effect $`E[Y^{a=1}] - E[Y^{a=0}]`$ is ill defined too. (p. 675)

> The goal of the potential outcomes framework is not to identify causes—or to "prove causality", as it sometimes said. That causality cannot be proven was already forcibly argued by Hume in the 18th century [39]. Rather, quantitative counterfactual inference helps us predict what would happen under different interventions, which requires our commitment to define the interventions of interest. As Rubin said in 1978: "Without treatment definitions that specify actions to be performed on experimental units, we cannot unambiguously define causal effects of treatments." The goal of the potential outcomes framework is to make quantitative causal inferences less casual. (p. 679)

> The inherent vagueness of all causal questions is brought to the forefront by the potential outcomes approach. Defining the intervention of interest as well as possible helps reduce that vagueness. Yet, some authors view the insistence on defining the interventions as a dogmatic attitude that stifles research. (p. 679)

> In summary, the potential outcomes framework does not limit the scope of the causal questions; it just makes it transparent the interpretability and reliance on data of our effect estimates. We owe this transparency to those who will ground their decisions on the results of our research. (p. 679)

## Open Questions

- The paper argues that "sufficiently well-defined" is a matter of expert consensus that changes over time. How do current frameworks (e.g., the TARGET reporting statement, Cashin et al. 2025) operationalize the judgment of "sufficiently well-defined" beyond the informal expert-agreement criterion described here?
- The taxonomy of interventions (feasible/infeasible x present/absent in data) raises the question: how should we handle interventions that are partially present in the data (e.g., some versions present, others not)? The paper's analysis of exchangeability and positivity under multiple versions (ref [30], VanderWeele-Hernán 2013) suggests this is a frontier area.
- The race/health disparities discussion (pp. 678-679, refs [35-37]) remains actively debated: the paper argues the potential outcomes framework is "the ideal tool to frame causal discussions about how to eliminate racial disparities" by specifying feasible interventions. How has this position evolved in the decade since publication?

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 11 fixes applied: DWK-01 page ref p.677->p.676 in Connections target-trial quote; DWK-02 removed spurious "separate" and corrected quote-scope around "damaging"/"hardline"; DWK-03 restored "average causal effect" (was "value"); DWK-04 fixed logic inversion in third misunderstanding (stated rebuttal as the misconception); DWK-05 removed fabricated "(4)" numbering and restructured summary list to match source's 3-item list; DWK-06 restored omitted counterpoint in summary point (2); DWK-07 restored "therefore" logical connective; DWK-08 restored "your" in Version #8; DWK-09 restored "sufficiently" qualifier and "that we propose to" phrasing; DWK-10 corrected page citation p.676->pp.676-677 for cross-page synthesis; NEW-1 removed inserted "of" in Limitations quote to match source verbatim. status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-11 — Page-ref fix (user-approved follow-up to the 2026-06-11 forward-ref campaign): the § Limitations line coupling the "certain degree of vagueness remains…" and "it is impossible to provide an absolutely precise definition…" quotes cited both under a single (p. 676). Fresh pdftotext re-verification places quote 1 on printed p. 676 (the summary-list item 2) and quote 2 on printed p. 675 — citation split accordingly: (p. 676) after quote 1, (refs [19,20]) (p. 675) after quote 2. Same mis-cite class as that campaign's p. 676 → p. 675 fixes on `wiki/assumptions/consistency.md` / `wiki/pitfalls/vague-intervention.md` (this page was the upstream copy source). Observation, not changed: the in-quote lowercase "certain" vs the source's sentence-initial "Certain" (cosmetic case nuance). status unchanged (audit-passed); `last_updated` bumped 2026-06-09 → 2026-06-11.
- 2026-06-12 — Quote-fidelity fix (user-authorized, /auto-run): § Limitations in-quote "certain" → "Certain", restoring the source's verbatim sentence-initial capital (printed p. 676 summary-list item 2: "2. Certain degree of vagueness remains despite our efforts to refine the versions of treatment."; re-verified against the raw PDF extract). Resolves the case nuance flagged "Observation, not changed" in the 2026-06-11 entry above. Capitalization-only; status unchanged (audit-passed); `last_updated` bumped 2026-06-11 → 2026-06-12.
- 2026-06-21 — [hardening-sweep] (full-80 batch4, audit-only — status stays ai-verified; beyond-cosmetic edits → queued for stale-reverify): 2 confirmed fixes, both PDF-confirmed (printed p.675 = PDF p.2): (1) §Methods "Version #1,000,000 … 'very long but still imprecise' (p. 676)" → "(p. 675)" — the Version #1,000,000 sentence sits at the bottom of p.675 (p.676 begins "clothes worn while drinking the water"), consistent with the §Limitations sibling quote already cited p.675; (2) §Limitations verbatim quote "it is impossible to provide an absolutely precise definition…" → "It is impossible…" (sentence-initial capital), matching the source and this page's own 2026-06-12 capitalization-fidelity precedent (the sibling "Certain" fix). Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch4.md`.

</details>
