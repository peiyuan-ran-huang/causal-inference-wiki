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
last_updated: 2026-12-27
status: cross-verified
sources:
  - hernan2025structuraldescriptionbiases
citation_key: hernan2025structuraldescriptionbiases
study_design: methods-paper
doi: 10.1097/EDE.0000000000001808
audit_scope: facts-only
audited_on: 2026-07-01
audited_by: confirming-CI-audit-opus
cross_model_verified_by: codex(gpt-6)
cross_model_verified_on: 2026-12-27
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-27 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1097/EDE.0000000000001808](https://doi.org/10.1097/EDE.0000000000001808)

# A structural description of biases that generate immortal time

## TL;DR
Hernán, Sterne, Higgins, Shrier & Hernández-Díaz (*Epidemiology*, 2025) argue that the term "immortal time bias" is somewhat misleading: the immortal time is not itself the source of bias but a *consequence* of one of two distinct structural mechanisms — **selection** (applying an eligibility criterion after treatment assignment while follow-up starts at assignment) or **misclassification** (assigning treatment strategies using post-eligibility information when the strategies are indistinguishable at time zero). Each mechanism is represented with a causal directed acyclic graph (DAG), and each ultimately traces to a failure to synchronize eligibility and treatment assignment at the start of follow-up. Explicit target trial emulation prevents immortal time by making eligibility and assignment explicit and aligning them at time zero.

## Background
Immortal time, or event-free time, is a period included in a survival analysis during which a person cannot, by definition, develop the event of interest (if the event is death, the person is "immortal" during that period). Survival analyses with immortal time yield biased effect estimates, as has been documented across the last two centuries. The authors note that individuals are not truly immortal; rather, immortal time in analyses of observational data results from a failure to correctly emulate the hypothetical randomized trial — the target trial — that would answer the causal question of interest. Specifically, immortal time arises when the eligibility criteria and treatment assignment of the emulated target trial are not synchronized at the start of follow-up, either because of selection on eligibility criteria applied after the start of follow-up, or because of misclassification when treatment strategies are assigned after the start of follow-up. The paper is positioned against prior debates that, in the authors' view, often decouple the observational analysis from the target trial it attempts to emulate — a decoupling that "has led to proposed solutions that cannot generally yield unbiased estimates."

## Methods
This is a methodological/structural paper (not an empirical study): it reviews the two situations that produce immortal time, proposes causal diagrams to represent them, and summarizes analytic approaches that avoid generating immortal time. The argument is developed through stylized numerical thought experiments and causal DAGs.

**Mechanism 1 — immortal time due to selection (post-assignment eligibility).** An eligibility criterion is (incorrectly) applied *after* the start of follow-up.
- *Randomized-trial thought experiment*: A trial randomizes 16 million eligible individuals to "start treatment immediately" (Z=1) or "never start treatment" (Z=0), with full adherence and no loss to follow-up. Time zero is the time of assignment. Investigators then accidentally delete the first 3 months of follow-up, so anyone who died in the first 3 months disappears from the dataset. Two biased analyses follow: (B) construct survival curves from assignment — flat for the first 3 months (a 3-month "immortal" period); (C) construct survival curves starting at 3 months rather than at assignment — avoiding immortal time but incorrectly setting time zero at 3 months.
- *Observational analogue*: An observational cohort is used to emulate the trial (assuming the groups A0=1 and A0=0 are exchangeable, so no confounding adjustment is needed, and no treatment switching or loss to follow-up). Restricting the analysis to individuals who completed 3 months of follow-up induces the same bias as the accidental deletion.

**Mechanism 2 — immortal time due to misclassification (post-eligibility assignment).** Individuals are misclassified into a treatment group differing from the one they were (or should have been) assigned to; this may arise when some strategies under study cannot be distinguished at time zero (grace periods, waiting periods, differing treatment durations).
- *Grace-period thought experiment*: A trial randomizes 16 million individuals to "start treatment within 3 months" (Z=1, a 3-month grace period) or "never start treatment" (Z=0), full adherence. If the assignment indicator Z is deleted, it cannot be reconstructed from treatment A0 because people untreated at time zero may belong to either strategy — the two strategies are not distinguishable at time zero. Investigators instead build a reconstructed indicator Z* (Z*=1 if treated within 3 months, i.e., Am=1 for m=0, 1, or 2; Z*=0 otherwise), which misclassifies individuals assigned to Z=1 who died before starting treatment.
- *Heart-transplant example*: In the original heart-transplant studies, time zero was set when patients were accepted as candidates, but patients who died while waiting were assigned to the "no heart transplant" group (Gail's "bias in the assignment of subjects").

**Analytic approaches summarized ("What to do").** For selection: "we generally need to ensure that all eligibility criteria are defined at time zero" (p. 4, author-manuscript version), and explicitly emulate a target trial based on data for all eligible individuals from the time of treatment assignment. For misclassification, three approaches that *eliminate* the possibility of immortal time — (1) change the causal question to compare strategies distinguishable at time zero (suggested, with its generalization to sequential target trials, by Gail in 1972); (2) cloning followed by censoring (with inverse-probability weighting, "generally required" because "censoring may introduce selection bias"; p. 8, author-manuscript version), or the less-efficient alternative of randomly assigning each individual to one compatible strategy; (3) the plug-in g-formula. Two further approaches — landmark analysis and person–time analysis — avoid immortal time but do not explicitly specify the target trial and so do not eliminate the misalignment of eligibility and assignment.

## Identification
The paper is fundamentally about *bias structure* (mis-identification), not the identification of a specific causal effect. Its logic is graphical and target-trial-based:

- **Selection mechanism (Figure 2).** Conditioning on a post-assignment eligibility criterion Y3=0 (surviving to month 3) is a form of selection. When the eligibility criterion is affected by treatment it is a *collider*, so an association between treatment and outcome is expected even in the absence of a causal effect of treatment on the outcome. Crucially, the authors state that "even if the eligibility criterion were not affected by treatment (i.e., it is not a collider in Figure 2), the selection on Y3 prevents correct estimation of the absolute risks—and ... of the hazard ratio in the corresponding target trial." To prevent this selection bias, "we generally need to ensure that all eligibility criteria are defined at time zero, so that no selection occurs after treatment assignment" (p. 4, author-manuscript version).
- **Misclassification mechanism (Figure 4).** The reconstructed assignment Z* is a *deterministic function* of treatment and outcome during the early follow-up (A0-2 and Y1-2). Because Z* depends on the outcome, this outcome-dependent misclassification is expected to create an association between Z* and the outcome Y12 "even when treatment has no effect on the outcome." A consequence highlighted by the authors: "when Z* is used as the treatment variable, the unmeasured susceptibility factors U become confounders even when they are not confounders for the effect of treatment Am." An alternative reading treats A0-2 as the treatment and the analysis as conditional on values of Z* (e.g., Z*=2 vs. Z*=0) — under which a box would be drawn around Z* and the distortion is described as selection bias.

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

**Three-strategy example (durations):** Strategies "Never receive treatment" (Z=0), "Start treatment immediately, stop after 1 month" (Z=1), and "Start treatment immediately, stop after 2 months" (Z=2), where strategies 1 and 2 are indistinguishable at time zero. Constructing Z* from observational data of a population in which individuals use treatment for 0, 1, or 2 months after eligibility (Z*=0 if never treated; Z*=2 if Am=1 for m=0 and m=1; Z*=1 otherwise) reclassifies Z=2 individuals who died before completing 2 months into Z*=1, making Z*=2 "look better than the strategy Z=2 actually is." Even if the causal risk ratio Pr[Y12=1|Z=2]/Pr[Y12=1|Z=1] were 1, the risk ratio Pr[Y12=1|Z*=2]/Pr[Y12=1|Z*=1] would be less than 1. For the comparison Z*=2 vs. Z*=0, the bias results from a *combination* of misclassification (between the indistinguishable strategies Z=1 and Z=2) and selection (of individuals in Z=2 classified as Z*=2).

**On the hazard ratio.** The authors caution that exclusive reliance on the hazard ratio as an effect measure is problematic: because hazard ratios are expected to vary over follow-up (proportional hazards "is not generally expected to hold"), there is not a single hazard ratio but a sequence of hazard ratios over time; a Cox model computes a weighted average of those time-varying hazard ratios, and when the observational analysis includes immortal periods for some individuals, this weighted average will generally differ from the one that would have been estimated in the corresponding target trial.

## Figures

<!-- All numeric values are transcribed into ## Results above. This is a DAG-heavy structural paper; the four figures were read from the rendered PDF page images and are described below. -->

### Figure 1 (author manuscript, p. 13)
![Figure 1](../source-figures/hernan-2025-structural-description-immortal-time-biases/curated/fig-01-page-13.png)

*Figure 1. Survival curves from a follow-up study based on all data (A), on data restricted to those who survive at least 3 months with follow-up starting at assignment (B), on data restricted to those who survive at least 3 months with follow-up starting at 3 months (C).*

*Figure from Hernán et al. (2025), [original source](https://doi.org/10.1097/EDE.0000000000001808). © its authors or publisher; not covered by this repository's licence.*

<!-- Figure 1 (page 13; author-manuscript p.13). Three survival-curve panels. (A) All data: two survival curves declining from time 0, Z=1 (red) below Z=0 (black), dashed vertical line at time 3; an "Assignment / Eligibility" box aligned at time 0 (eligibility and assignment synchronized). (B) Data restricted to individuals surviving ≥3 months, follow-up starting at assignment (time 0): both curves are FLAT for the first 3 months — the bracketed "immortal time" — then decline; "Assignment" box at time 0 and separate "Eligibility" box at time 3 (misaligned). (C) Data restricted to survivors of ≥3 months, follow-up starting at 3 months ("landmark"): a dashed vertical survival axis at −3, before the start of follow-up, curves begin at the landmark (time 0 = the old month 3), "Assignment" box at −3 and separate "Eligibility" box at the landmark (misaligned). Caption: "Survival curves from a follow-up study based on all data (A), on data restricted to those who survive at least 3 months with follow-up starting at assignment (B), on data restricted to those who survive at least 3 months with follow-up starting at 3 months (C)." -->

### Figure 2 (author manuscript, p. 14)
![Figure 2](../source-figures/hernan-2025-structural-description-immortal-time-biases/curated/fig-02-page-14.png)

*Figure 2. Causal directed acyclic graph of a follow-up study with treatment $`A_0`$ at time 0 and outcome $`Y_{12}`$ at time 12, and with selection represented by the conditioning on $`Y_3=0`$ at time 3, a post-assignment eligibility criterion.*

*Figure from Hernán et al. (2025), [original source](https://doi.org/10.1097/EDE.0000000000001808). © its authors or publisher; not covered by this repository's licence.*

<!-- Figure 2 (page 14; author-manuscript p.14). Causal DAG for the SELECTION mechanism. Nodes/edges: A0 → [Y3=0] (Y3=0 is boxed, i.e., conditioned on / selected); [Y3=0] → Y12 (top horizontal arrow); U → [Y3=0]; U → Y12. Thus the boxed eligibility criterion Y3=0 is a common effect (collider) of A0 and U, and conditioning on it opens the path A0 → Y3 ← U → Y12. Caption: "Causal directed acyclic graph of a follow-up study with treatment A0 at time 0 and outcome Y12 at time 12, and with selection represented by the conditioning on Y3=0 at time 3, a post-assignment eligibility criterion. U represents unmeasured susceptibility factors. Immortal time arises when the start of follow-up in the analysis remains at time 0." -->

### Figure 3 (author manuscript, p. 15)
![Figure 3](../source-figures/hernan-2025-structural-description-immortal-time-biases/curated/fig-03-page-15.png)

_Figure 3. Schematic representation of a study with 16 individuals (horizontal lines) assigned to one of two strategies indistinguishable at time zero: (A) original assignment $`Z`$, (B) reconstructed assignment $`Z^*`$ with immortal time, (C) reconfiguration of the data to emulate a study in which individuals are assigned to strategies that are distinguishable at time zero (no immortal time), and (D) reconfiguration of the data to allocate person-time to "exposed" and "unexposed" categories (no immortal time)._

*Figure from Hernán et al. (2025), [original source](https://doi.org/10.1097/EDE.0000000000001808). © its authors or publisher; not covered by this repository's licence.*

<!-- Figure 3 (page 15; author-manuscript p.15). Four schematic panels of a study with 16 individuals, drawn as horizontal timelines on a 0-to-12-month axis (panel C draws only 12 of them, 6 initiators and 6 non-initiators, from month 3); a syringe glyph marks treatment initiation; red = strategy under a grace period, black = never-treat; dots mark deaths. (A) Original assignment Z: Z=1 (red, 8 lines) with "Assignment / Eligibility" box synchronized at time 0, two red deaths during the grace period before the syringe; Z=0 (black, 8 lines). (B) Reconstructed assignment Z* with immortal time: "Eligibility" box at 0 and "Assignment" box near time 3 (misaligned), a bracketed "immortal time" over 0–3 for the Z*=1 group; the two grace-period deaths moved down into Z*=0. (C) Reconfiguration to distinguishable-at-time-zero strategies (no immortal time): "Treatment initiators" (red, follow-up starting at the landmark ~month 3) vs "Non-initiators" (black), "Assignment / Eligibility" box synchronized. (D) Reconfiguration allocating person-time to "Treated person-time" vs "Untreated person-time" (no immortal time), with an "Assignment? / Eligibility?" box flagged as unspecified. Caption: "Schematic representation of a study with 16 individuals (horizontal lines) assigned to one of two strategies indistinguishable at time zero: (A) original assignment Z, (B) reconstructed assignment Z* with immortal time, (C) reconfiguration of the data to emulate a study in which individuals are assigned to strategies that are distinguishable at time zero (no immortal time), and (D) reconfiguration of the data to allocate person-time to 'exposed' and 'unexposed' categories (no immortal time)." -->

### Figure 4 (author manuscript, p. 16)
![Figure 4](../source-figures/hernan-2025-structural-description-immortal-time-biases/curated/fig-04-page-16.png)

*Figure 4. Causal directed acyclic graph of a follow-up study with treatment $`A_0`$, $`A_1`$, and $`A_2`$ (jointly represented as $`A_{0-2}`$) at times 0, 1, and 2, respectively, and outcome $`Y_{1-2}`$ at times 1 and 2, and $`Y_{12}`$ at time 12.*

*Figure from Hernán et al. (2025), [original source](https://doi.org/10.1097/EDE.0000000000001808). © its authors or publisher; not covered by this repository's licence.*

<!-- Figure 4 (page 16; author-manuscript p.16). Causal DAG for the MISCLASSIFICATION mechanism. Nodes/edges: A0-2 → Z* (thick/bold arrow, deterministic); Y1-2 → Z* (thick/bold arrow, deterministic); Y1-2 → Y12; U → Y1-2; U → Y12. Thus Z* is a common effect of A0-2 and Y1-2 (a collider), constructed deterministically from treatment and outcome in the early follow-up. Caption: "Causal directed acyclic graph of a follow-up study with treatment A0, A1, and A2 (jointly represented as A0-2) at times 0, 1, and 2, respectively, and outcome Y1-2 at times 1 and 2, and Y12 at time 12. Z* represents post-eligibility assignment (to a treatment strategy) that is constructed as a deterministic function of A0-2 and Y1-2. U represents unmeasured susceptibility factors. Immortal time arises for some treatment strategies because individuals can only be assigned to them if they survived the early follow-up period (Y1-2=0)." -->

## Limitations
The paper contains no formal limitations section (it is a structural/methodological exposition). The authors do, however, delimit the scope of their prescriptions: the analytic approaches they summarize assume that longitudinal data are available to emulate the target trial from the time of treatment assignment. They explicitly note that "[t]he synchronization of eligibility and assignment is not possible if the dataset is left-truncated or includes only cases and controls without sufficient historical information to emulate a target trial." They also stress that the three approaches they described (changing the causal question, cloning or randomizing, and the g-formula) still require adjustment for baseline confounders when estimating the effect of *assignment* to treatment strategies, and further adjustment for time-varying confounders when estimating the effect of *adherence* to the strategies. Landmark and person–time analyses are noted to prevent immortal time due to misclassification but not the underlying misalignment — person–time analysis in particular "does not generally estimate correct risks from time zero, and requires a constant hazard ratio assumption (implausible unless the treatment has no effect on the outcome) to estimate validly the hazard ratio from the target trial."

## Connections
- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) (grounds) — the target trial concept (ref 13) that this paper uses as the reference standard against which immortal time is diagnosed.
- [src-hernan-2020-what-if-ch22-target-trial-emulation](src-hernan-2020-what-if-ch22-target-trial-emulation.md) (depends-on) — the target trial emulation framework whose synchronization of eligibility and assignment at time zero is the paper's prescribed prevention.
- [src-fu-2026-time-zero-alignment-target-trial](src-fu-2026-time-zero-alignment-target-trial.md) — directly complementary: aligning eligibility and treatment assignment at time zero is precisely the mechanism this paper invokes to avoid immortal time.
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) (extends) — the structural (DAG) treatment of selection bias that Figure 2 instantiates for the post-assignment-eligibility case.
- [src-hansford-2026-design-related-biases-target-trial-framework](src-hansford-2026-design-related-biases-target-trial-framework.md) — catalogues immortal time among design-related biases avoidable via the target trial framework (a batch-sibling applied treatment of the same idea).
- [src-stensrud-2025-why-proportional-hazards](src-stensrud-2025-why-proportional-hazards.md) — expands the paper's caution that exclusive reliance on the hazard ratio as an effect measure is problematic, because hazard ratios are expected to vary over follow-up.
- [src-hernan-2020-what-if-ch17-causal-survival-analysis](src-hernan-2020-what-if-ch17-causal-survival-analysis.md) — the causal-survival-analysis machinery (risks, hazards, person-time) behind the paper, whose numerical examples compute risks, risk ratios and risk differences.
- [src-mcgrath-2020-gformula-r-package-parametric-g-formula](src-mcgrath-2020-gformula-r-package-parametric-g-formula.md) — this wiki's link: software for the plug-in g-formula, one of the three prevention approaches (the paper names no software).
- [src-munafo-2017-collider-scope](src-munafo-2017-collider-scope.md) — a sibling structural treatment of selection/collider bias in epidemiology.
- [src-day-2016-collider-bias-gwas](src-day-2016-collider-bias-gwas.md) — a sibling illustration of collider bias (via covariate adjustment); here the collider is a post-assignment eligibility criterion affected by treatment, conditioned on via selection.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — the selection example explicitly assumes the treatment groups are exchangeable, isolating the immortal-time bias from confounding.
- [src-caniglia-2023-sequence-target-trials-immortal-time](src-caniglia-2023-sequence-target-trials-immortal-time.md) — batch-sibling (sequence-of-target-trials treatment of immortal time).

## Common confusions
- **Confounding vs Selection bias** (Disambiguation Dictionary) — this paper is a clean structural statement of the distinction. The biases that generate immortal time are, in structural terms, *selection* (on the post-assignment eligibility criterion Y3=0, a collider in Figure 2 when it is affected by treatment) and *misclassification* (an outcome-dependent constructed assignment Z*, Figure 4), not *confounding* (a shared cause opening a backdoor path). A corollary the authors state bears on the boundary: when the misclassified Z* is used as the treatment variable, the unmeasured susceptibility factors U "become confounders even when they are not confounders for the effect of treatment Am" — on this page's reading, a variable's confounder status is defined relative to the (correctly specified) causal question, and mis-specifying the treatment variable can manufacture confounding where none existed for the intended contrast.
- **ITT vs Per-protocol** (Disambiguation Dictionary) — the paper flags that its three prevention approaches, as presented, target the effect of *assignment* to treatment strategies (an intention-to-treat-style contrast requiring baseline-confounder adjustment); estimating the effect of *adherence* to the strategies (a per-protocol contrast) requires additional adjustment for time-varying confounders. Immortal time itself is a distinct problem from the ITT/per-protocol choice, but the grace-period and duration examples show how indistinguishable-at-time-zero strategies (on this page's reading, a per-protocol-flavoured concern; the paper does not frame it that way) are where misclassification-generated immortal time may arise.

## Quotes
> "Immortal time, or event-free time, is a period included in the analysis during which a person, by definition, cannot develop an event of interest. That is, if the event is death, the person is 'immortal'." (p. 2, author-manuscript version)

> "Explicit target trial emulation prevents the introduction of immortal time in survival analyses of observational data because it synchronizes eligibility and treatment assignment at the start of follow-up." (Abstract, p. 1, author-manuscript version)

> "The term 'immortal time bias' suggests that the source of the bias is the immortal time, but it is selection or misclassification that generates the immortal time, leading to bias." (Abstract, p. 1, author-manuscript version)

> "Regardless of terminology, immortal time is the consequence of an incorrect data analysis, not an inherent problem of the observational data." (p. 9, author-manuscript version)

## Open Questions
- The paper prescribes three approaches for the misclassification case (change the question, cloning/randomizing, g-formula). In a given applied setting with grace periods, what determines the choice among them beyond variance considerations (cloning giving narrower confidence intervals)?
- The authors argue immortal time "should not exist" in analyses that explicitly emulate target trials. How does this reconcile with settings where the required longitudinal pre-assignment data are unavailable (left-truncation, case-control designs) — is target trial emulation then simply infeasible, or are there partial remedies?
- The critique of person–time (time-varying) analyses turns on their reliance on a constant-hazard-ratio assumption. How large is the practical divergence between a correctly emulated target trial and a person–time analysis when the treatment effect is modest but non-null?

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->


