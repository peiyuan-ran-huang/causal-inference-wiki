---
title: "A structural description of biases that generate immortal time"
type: source
tags:
  - immortal-time
  - selection-bias
  - misclassification-bias
  - TTE
  - DAG
  - survival-analysis
  - g-formula
  - grace-period
created: 2026-07-01
last_updated: 2026-11-10
status: cross-verified
sources:
  - hernan2025structuraldescriptionbiases
citation_key: hernan2025structuraldescriptionbiases
study_design: methods-paper
doi: 10.1097/EDE.0000000000001808
audit_scope: facts-only
audited_on: 2026-07-01
audited_by: confirming-CI-audit-opus
cross_model_verified_by: codex(gpt-6.1-sol)
cross_model_verified_on: 2026-11-10
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-11-10 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1097/EDE.0000000000001808](https://doi.org/10.1097/EDE.0000000000001808)

# A structural description of biases that generate immortal time

## TL;DR
Hernán, Sterne, Higgins, Shrier & Hernández-Díaz (*Epidemiology*, 2025) argue that the term "immortal time bias" is somewhat misleading: the immortal time is not itself the source of bias but a *consequence* of one of two distinct structural mechanisms — **selection** (applying an eligibility criterion after treatment assignment) or **misclassification** (assigning treatment strategies using post-eligibility information when the strategies are indistinguishable at time zero). Each mechanism is represented with a causal directed acyclic graph (DAG), and each ultimately traces to a failure to synchronize eligibility and treatment assignment at the start of follow-up. Explicit target trial emulation prevents immortal time by making eligibility and assignment explicit and aligning them at time zero.

## Background
Immortal time, or event-free time, is a period included in a survival analysis during which a person cannot, by definition, develop the event of interest (if the event is death, the person is "immortal" during that period). Survival analyses with immortal time yield biased effect estimates, as has been documented across the last two centuries. The authors note that individuals are not truly immortal; rather, immortal time in analyses of observational data results from a failure to correctly emulate the hypothetical randomized trial — the target trial — that would answer the causal question of interest. Specifically, immortal time arises when the eligibility criteria and treatment assignment of the emulated target trial are not synchronized at the start of follow-up, either because of selection on eligibility criteria applied after the start of follow-up, or because of misclassification when treatment strategies are assigned after the start of follow-up. The paper is positioned against prior debates that, in the authors' view, decouple the observational analysis from the target trial it attempts to emulate — a decoupling that "has led to proposed solutions that cannot generally yield unbiased estimates."

## Methods
This is a methodological/structural paper (not an empirical study): it reviews the two situations that produce immortal time, proposes causal diagrams to represent them, and summarizes analytic approaches that avoid generating immortal time. The argument is developed through stylized numerical thought experiments and causal DAGs.

**Mechanism 1 — immortal time due to selection (post-assignment eligibility).** An eligibility criterion is (incorrectly) applied *after* the start of follow-up.
- *Randomized-trial thought experiment*: A trial randomizes 16 million eligible individuals to "start treatment immediately" (Z=1) or "never start treatment" (Z=0), with full adherence and no loss to follow-up. Time zero is the time of assignment. Investigators then accidentally delete the first 3 months of follow-up, so anyone who died in the first 3 months disappears from the dataset. Two biased analyses follow: (B) construct survival curves from assignment — flat for the first 3 months (a 3-month "immortal" period); (C) construct survival curves starting at 3 months rather than at assignment — avoiding immortal time but incorrectly setting time zero at 3 months.
- *Observational analogue*: An observational cohort is used to emulate the trial (assuming the groups A0=1 and A0=0 are exchangeable, so no confounding adjustment is needed, and no treatment switching or loss to follow-up). Restricting the analysis to individuals who completed 3 months of follow-up induces the same bias as the accidental deletion.

**Mechanism 2 — immortal time due to misclassification (post-eligibility assignment).** Individuals are misclassified into a treatment group differing from the one they were (or should have been) assigned to; this may arise when some strategies under study cannot be distinguished at time zero (grace periods, waiting periods, differing treatment durations).
- *Grace-period thought experiment*: A trial randomizes 16 million individuals to "start treatment within 3 months" (Z=1, a 3-month grace period) or "never start treatment" (Z=0), full adherence. If the assignment indicator Z is deleted, it cannot be reconstructed from treatment A0 because people untreated at time zero may belong to either strategy — the two strategies are not distinguishable at time zero. Investigators instead build a reconstructed indicator Z* (Z*=1 if treated within 3 months, i.e., Am=1 for m=0, 1, or 2; Z*=0 otherwise), which misclassifies grace-period deaths.
- *Heart-transplant example*: In the original heart-transplant studies, time zero was set when patients were accepted as candidates, but patients who died while waiting were assigned to the "no heart transplant" group (Gail's "bias in the assignment of subjects").

**Analytic approaches summarized ("What to do").** For selection: "we generally need to ensure that all eligibility criteria are defined at time zero" (p. 4, author-manuscript version), and explicitly emulate a target trial from the time of treatment assignment. For misclassification, three approaches that *eliminate* the possibility of immortal time — (1) change the causal question to compare strategies distinguishable at time zero (Gail 1972; generalized to sequential target trials); (2) cloning followed by censoring (with inverse-probability weighting for censoring-induced selection bias), or the less-efficient alternative of randomly assigning each individual to one compatible strategy; (3) the plug-in g-formula. Two further approaches — landmark analysis and person–time analysis — avoid immortal time but do not explicitly specify the target trial and so do not eliminate the misalignment of eligibility and assignment.

## Identification
The paper is fundamentally about *bias structure* (mis-identification), not the identification of a specific causal effect. Its logic is graphical and target-trial-based:

- **Selection mechanism (Figure 2).** Conditioning on a post-assignment eligibility criterion Y3=0 (surviving to month 3) is a form of selection. When the eligibility criterion is affected by treatment it is a *collider*, so an association between treatment and outcome is expected even in the absence of a causal effect of treatment on the outcome. Crucially, the authors state that "even if the eligibility criterion were not affected by treatment (i.e., it is not a collider in Figure 2), the selection on Y3 prevents correct estimation of the absolute risks — and ... of the hazard ratio in the corresponding target trial." To prevent this selection bias, "we generally need to ensure that all eligibility criteria are defined at time zero, so that no selection occurs after treatment assignment" (p. 4, author-manuscript version).
- **Misclassification mechanism (Figure 4).** The reconstructed assignment Z* is a *deterministic function* of treatment and outcome during the early follow-up (A0-2 and Y1-2). Because Z* depends on the outcome, this outcome-dependent misclassification is expected to create an association between Z* and the outcome Y12 "even when treatment has no effect on the outcome." A consequence highlighted by the authors: "when Z* is used as the treatment variable, the unmeasured susceptibility factors U become confounders even when they are not confounders for the effect of treatment Am." An alternative reading treats A0-2 as the treatment and the analysis as conditional on values of Z* (e.g., Z*=2 vs. Z*=0) — under which a box is drawn around Z* and the distortion is described as selection bias.

The unifying identification message: aligning eligibility with assignment at time zero (as explicit target trial emulation forces) prevents both the selection and the misclassification that generate immortal time.

## Results
The paper's "results" are the worked numerical illustrations. All figures below use Ym as an indicator of death by month m.

**Selection thought experiment (randomized trial, full adherence, no loss to follow-up):**
- Of 8 million assigned to Z=1, 4 million died in the first 3 months and 2 million between months 4 and 12.
- Of 8 million assigned to Z=0, 2 million died in the first 3 months and 1 million between months 4 and 12.
- Causal risk ratio at 3 months, Pr[Y3=1|Z=1]/Pr[Y3=1|Z=0], is consistently estimated by (4/8)/(2/8) = 2.
- Causal risk ratio at 12 months, Pr[Y12=1|Z=1]/Pr[Y12=1|Z=0], by (6/8)/(3/8) = 2.
- Corresponding risk differences: (4/8) − (2/8) = 1/4 at 3 months; (6/8) − (3/8) = 3/8 at 12 months.
- After deletion of the first 3 months, the risks Pr[Y12=1|Z=1] and Pr[Y12=1|Z=0] cannot be correctly estimated because, due to selection of surviving individuals, neither the numerator nor the denominator is known; the selection bias results from a differential exclusion of the individuals most susceptible to the outcome in each group. When the analysis includes the immortal time (Figure 1B), the resulting selection bias is often referred to as "immortal time bias"; the analysis that excludes it by setting time zero at 3 months (Figure 1C) yields a selection bias with differential depletion of susceptibles sometimes called "prevalent user bias" (present in high-profile failures such as postmenopausal hormone therapy and coronary heart disease).

**Misclassification thought experiment (grace-period trial, 16 individuals each representing one million, full adherence):**
- Of the 8 individuals assigned to Z=0, none received treatment during follow-up (Am=0 at all months).
- Of the 8 assigned to Z=1, 6 started treatment at the end of the grace period (Am=0 for m=0, 1; Am=1 for m≥2); the other 2 died during the grace period while untreated. Mortality was identical in the two groups.
- The causal 12-month risk ratio Pr[Y12=1|Z=1]/Pr[Y12=1|Z=0] is consistently estimated by (3/8)/(3/8) = 1 (three individuals died within 12 months under each strategy).
- Under the reconstructed indicator Z* (the 2 grace-period deaths reclassified into Z*=0), the risk ratio Pr[Y12=1|Z*=1]/Pr[Y12=1|Z*=0] is estimated by (1/6)/(5/10) — biased for the causal risk ratio. Nobody in the Z*=1 group dies during the grace period, so its survival curve is flat during the first 3 months ("immortal" until treatment initiation).

**Three-strategy example (durations):** Strategies "Never receive treatment" (Z=0), "Start treatment immediately, stop after 1 month" (Z=1), and "Start treatment immediately, stop after 2 months" (Z=2), where strategies 1 and 2 are indistinguishable at time zero. Constructing Z* (Z*=0 if never treated; Z*=2 if Am=1 for m=0 and m=1; Z*=1 otherwise) reclassifies Z=2 individuals who died before completing 2 months into Z*=1, making Z*=2 "look better than the strategy Z=2 actually is." Even if the causal risk ratio Pr[Y12=1|Z=2]/Pr[Y12=1|Z=1] were 1, the risk ratio Pr[Y12=1|Z*=2]/Pr[Y12=1|Z*=1] would be less than 1. For the comparison Z*=2 vs. Z*=0, the bias results from a *combination* of misclassification (between the indistinguishable strategies Z=1 and Z=2) and selection (of individuals in Z=2 classified as Z*=2).

**On the hazard ratio.** The authors caution that exclusive reliance on the hazard ratio as an effect measure is problematic: because hazard ratios are expected to vary over follow-up (proportional hazards "is not generally expected to hold"), there is not a single hazard ratio but a sequence of hazard ratios over time; a Cox model computes a weighted average of those time-varying hazard ratios, and when the observational analysis includes immortal periods for some individuals, this weighted average will generally differ from the one that would have been estimated in the corresponding target trial.

## Limitations
The paper contains no formal limitations section (it is a structural/methodological exposition). The authors do, however, delimit the scope of their prescriptions: the analytic approaches they summarize assume that longitudinal data are available to emulate the target trial from the time of treatment assignment. They explicitly note that "[t]he synchronization of eligibility and assignment is not possible if the dataset is left-truncated or includes only cases and controls without sufficient historical information to emulate a target trial." They also stress that the three recommended approaches (changing the causal question, cloning or randomizing, and the g-formula) still require adjustment for baseline confounders when estimating the effect of *assignment* to treatment strategies, and further adjustment for time-varying confounders when estimating the effect of *adherence* to the strategies. Landmark and person–time analyses are noted to prevent immortal time but not the underlying misalignment — person–time analysis in particular "does not generally estimate correct risks from time zero, and requires a constant hazard ratio assumption (implausible unless the treatment has no effect on the outcome) to estimate validly the hazard ratio from the target trial."

## Connections
- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) (grounds) — the target trial concept (ref 13) that this paper uses as the reference standard against which immortal time is diagnosed.
- [src-hernan-2020-what-if-ch22-target-trial-emulation](src-hernan-2020-what-if-ch22-target-trial-emulation.md) (depends-on) — the target trial emulation framework whose synchronization of eligibility and assignment at time zero is the paper's prescribed prevention.
- [src-fu-2026-time-zero-alignment-target-trial](src-fu-2026-time-zero-alignment-target-trial.md) — directly complementary: aligning eligibility and treatment assignment at time zero is precisely the mechanism this paper invokes to avoid immortal time.
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) (extends) — the structural (DAG) treatment of selection bias that Figure 2 instantiates for the post-assignment-eligibility case.
- [src-hansford-2026-design-related-biases-target-trial-framework](src-hansford-2026-design-related-biases-target-trial-framework.md) — catalogues immortal time among design-related biases avoidable via the target trial framework (a batch-sibling applied treatment of the same idea).
- [src-stensrud-2025-why-proportional-hazards](src-stensrud-2025-why-proportional-hazards.md) — expands the paper's caution that the hazard ratio varies over follow-up and a single Cox hazard ratio is problematic.
- [src-hernan-2020-what-if-ch17-causal-survival-analysis](src-hernan-2020-what-if-ch17-causal-survival-analysis.md) — the causal-survival-analysis machinery (risks, hazards, person-time) the numerical examples draw on.
- [src-mcgrath-2020-gformula-r-package-parametric-g-formula](src-mcgrath-2020-gformula-r-package-parametric-g-formula.md) (uses) — software for the plug-in g-formula, one of the three prevention approaches.
- [src-munafo-2017-collider-scope](src-munafo-2017-collider-scope.md) — a sibling structural treatment of selection/collider bias in epidemiology.
- [src-day-2016-collider-bias-gwas](src-day-2016-collider-bias-gwas.md) — a sibling illustration of collider bias (via covariate adjustment); here the collider is a post-assignment eligibility criterion conditioned on via selection.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — the selection example explicitly assumes the treatment groups are exchangeable, isolating the immortal-time bias from confounding.
- [src-caniglia-2023-sequence-target-trials-immortal-time](src-caniglia-2023-sequence-target-trials-immortal-time.md) — batch-sibling (sequence-of-target-trials treatment of immortal time).

## Common confusions
- **Confounding vs Selection bias** (Disambiguation Dictionary) — this paper is a clean structural statement of the distinction. The biases that generate immortal time are, in structural terms, *selection* (conditioning on a shared effect — the post-assignment eligibility criterion Y3=0, a collider in Figure 2) and *misclassification* (an outcome-dependent constructed assignment Z*, Figure 4), not *confounding* (a shared cause opening a backdoor path). A subtle corollary the authors emphasize sharpens the boundary: when the misclassified Z* is used as the treatment variable, the unmeasured susceptibility factors U "become confounders even when they are not confounders for the effect of treatment Am" — i.e., a variable's confounder status is defined relative to the (correctly specified) causal question, and mis-specifying the treatment variable can manufacture confounding where none existed for the intended contrast.
- **ITT vs Per-protocol** (Disambiguation Dictionary) — the paper flags that its three prevention approaches, as presented, target the effect of *assignment* to treatment strategies (an intention-to-treat-style contrast requiring baseline-confounder adjustment); estimating the effect of *adherence* to the strategies (a per-protocol contrast) requires additional adjustment for time-varying confounders. Immortal time itself is a distinct problem from the ITT/per-protocol choice, but the grace-period and duration examples show how indistinguishable-at-time-zero strategies (a per-protocol-flavoured concern) are exactly where misclassification-generated immortal time arises.

## Quotes
> "Immortal time, or event-free time, is a period included in the analysis during which a person, by definition, cannot develop an event of interest. That is, if the event is death, the person is 'immortal'." (p. 2, author-manuscript version)

> "Explicit target trial emulation prevents the introduction of immortal time in survival analyses of observational data because it synchronizes eligibility and treatment assignment at the start of follow-up." (Abstract, p. 1, author-manuscript version)

> "The term 'immortal time bias' suggests that the source of the bias is the immortal time, but it is selection or misclassification that generates the immortal time, leading to bias." (Abstract, p. 1, author-manuscript version)

> "Regardless of terminology, immortal time is the consequence of an incorrect data analysis, not an inherent problem of the observational data." (p. 9, author-manuscript version)

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

## Open Questions
- The paper prescribes three approaches for the misclassification case (change the question, cloning/randomizing, g-formula). In a given applied setting with grace periods, what determines the choice among them beyond variance considerations (cloning giving narrower confidence intervals)?
- The authors argue immortal time "should not exist" in analyses that explicitly emulate target trials. How does this reconcile with settings where the required longitudinal pre-assignment data are unavailable (left-truncation, case-control designs) — is target trial emulation then simply infeasible, or are there partial remedies?
- The critique of person–time (time-varying) analyses turns on their reliance on a constant-hazard-ratio assumption. How large is the practical divergence between a correctly emulated target trial and a person–time analysis when the treatment effect is modest but non-null?

