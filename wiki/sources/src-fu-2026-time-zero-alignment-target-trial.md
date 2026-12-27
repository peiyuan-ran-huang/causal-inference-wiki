---
title: "Starting right: aligning eligibility and treatment assignment at time zero when emulating a target trial"
type: source
tags:
  - causal-inference
  - TTE
  - target-trial-emulation
  - time-zero
  - immortal-time-bias
  - selection-bias
  - ITT
  - per-protocol
  - IPW
  - sequential-trial-emulation
  - cloning
  - observational
created: 2026-06-25
last_updated: 2026-12-27
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-26
audited_by: opus-confirming-ci-audit-wf-v1
cross_model_verified_by: codex(GPT-6)
cross_model_verified_on: 2026-12-23
sources:
  - fu2026startingrightaligning
citation_key: fu2026startingrightaligning
study_design: methods-paper
doi: 10.1136/bmj-2025-084909
paradigm: Robins
estimand: [ITT, per-protocol]
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-23 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1136/bmj-2025-084909](https://doi.org/10.1136/bmj-2025-084909)

# Starting right: aligning eligibility and treatment assignment at time zero when emulating a target trial

## TL;DR
A **BMJ Research Methods and Reporting** article (Fu, Harhay, Schneeweiss, Desai, Hernán; 2026) giving step-by-step methodological guidance on how to **align eligibility criteria and treatment assignment at the start of follow-up (time zero)** when emulating a target trial with longitudinal observational/healthcare-database data, so as to prevent design-induced biases such as **immortal time** and **selection bias**. It works through **three target trials of increasing complexity** (the effect of metformin on all-cause mortality among people with type 2 diabetes who have not been previously treated), mapping each to a structuring approach — a **single trial**, **sequential trial emulation** (replicates, for individuals eligible at multiple times), or **cloning** (for individuals whose data are compatible with more than one strategy) — and provides a **decision diagram** (Fig 3) to choose the analysis. The article stresses that aligning at time zero avoids design biases but **does not** fix data inadequacies such as unmeasured confounding.

## Background
Randomised trials with primary data collection are the preferred approach for estimating causal effects, but trials are "not always feasible, ethical, or timely," and the number of clinically relevant questions far outnumbers the trials that can be conducted, so many researchers turn to observational datasets. The article frames **causal inference from observational data as an attempt to emulate a pragmatic randomised trial — the *target trial* — that would answer the causal question of interest**. Specifying the target trial protocol is "a natural device to articulate a well defined causal question and specify the target quantity of interest (causal estimand)." The protocol components that **define the causal estimand** are: eligibility criteria, treatment strategies, treatment assignment, outcomes of interest, start and end of follow-up, and causal contrast.

The article distinguishes two failure modes of emulation: it "will fail if the data are inadequate (eg, imperfect information on key confounders or outcomes) or if the data are inadequately used (ie, incorrect design of the observational analysis)." Target trial emulation **cannot remove bias from inadequate data**, but it **eliminates common biases induced by an incorrect design**, such as misclassification or selection bias that may result in **immortal time** — defined in the text as "a period of follow-up included in the analysis during which an individual, by definition, cannot develop an event of interest." Such design biases can be avoided by **synchronising eligibility and treatment assignment at the start of follow-up (time zero)**, and they are "more frequent in settings in which individuals meet the eligibility criteria at multiple times or when treatment strategies remain indistinguishable for some time."

In the Discussion, the authors place the procedure within the broader framework: the target trial framework "unifies several observational designs to estimate causal effects, such as incident user designs for the effect of treatment initiation, prevalent new user designs for the effect of treatment switching, and active comparator new user designs for head-to-head comparisons."

## Methods
This is a **methodological guidance article** (no empirical analysis of its own). It reviews general procedures to align eligibility and treatment assignment using healthcare databases, illustrated with **three target trials of increasing complexity** (Table 1, transcribed in § Results) and a running **hypothetical example person** (figures 1–2). The worked estimand throughout is the effect of metformin among people with type 2 diabetes who have **not been previously treated**, on **all-cause mortality**.

**The three-step emulation procedure** (per individual). The first step is "structuring the data for each individual in time intervals (eg, hours, days, weeks, months)," with the interval width "sufficiently short to capture changes in eligibility criteria, treatments, and outcomes" (for example, hourly for an ICU therapy, and typically weekly or monthly for a diabetes medication on long-term outcomes). Then, for each individual:
1. **Determine** at which intervals the individual meets the eligibility criteria.
2. **Assign (classify)** the individual, at each eligible interval, to the treatment strategies that are compatible with the individual's data **until that interval**.
3. **Start follow-up (set time zero)** at an interval when the individual meets eligibility and is assigned to a treatment strategy.

**Three scenarios** (which structuring approach applies depends on whether eligibility recurs and whether strategies are distinguishable):

- **Target trial 1 — eligibility met once, strategies distinguishable at eligibility → single trial.** Individuals can only be eligible during the month following their diabetes diagnosis, and during that month are assigned to exactly one of the two strategies based on whether they filled a metformin prescription during that time.
- **Target trial 2 — eligibility met at multiple intervals, strategies distinguishable at eligibility → multiple possible times zero.** For the example person, time zero "can possibly be set at three different times." One option is to "choose one of those times at random." A "more statistically efficient option is to use all times zero," achieved by constructing an **expanded dataset** in which each person contributes "as many replicates as eligible times zero" — i.e., **sequential trial emulation** (emulating a sequence of target trials with different starting points); the data can then be pooled "with appropriate variance estimation to account for the repeated use of the same individual (eg, by using robust variance estimation or bootstrapping)." **Sub-case:** when individuals are eligible multiple times but assigned only **once** — as can occur in a **head-to-head comparison of two treatments** (e.g., replacing "Never start metformin …" with "Start SGLT [sodium-glucose cotransporter]-2 inhibitor …") rather than treatment-vs-no-treatment — each individual has "at most a single time zero," so **sequential trial emulation is not required**. Some eligible individuals may never initiate any treatment and so cannot be assigned to any strategy, resulting in their exclusion from the head-to-head comparison; investigators may then clarify whether the target population is all eligible individuals (in which case a **generalisability analysis** can recalculate the effect for the target population) or only those who start a new treatment (in which case an eligibility criterion such as "physician's determination that treatment should be initiated," mapped to a drug prescription, can be added).
- **Target trial 3 — eligibility met once, strategies indistinguishable at eligibility → cloning.** A **grace period** (here three months) makes the strategies "Start metformin within 3 months …" and "Never start metformin …" indistinguishable for an example person at m=2, because the person who does not immediately start has data compatible with **both** strategies. One approach is **cloning**: "make as many copies (clones) of an individual's data as the number of compatible strategies," assigning each clone to a different strategy, with the statistical analysis again accounting for the repeated use of the same individual (robust variance estimation or bootstrapping). Besides grace-period strategies, other indistinguishable-strategy examples are strategies comparing different **treatment durations** and **dynamic strategies** that mandate a treatment change when a condition develops (e.g., "start metformin when HbA1c (glycated haemoglobin) first rises above 6.5%").

When a person "has multiple possible times zero and have data compatible with assignment to multiple strategies, sequential trial emulation can be combined with cloning."

**Decision diagram (Fig 3).** The article distils the choice into a flowchart: *Is any individual eligible during multiple intervals?* If **no** → single trial; if **yes** → *Can any individual be assigned to a treatment strategy at multiple intervals?* (no → single trial, i.e. each individual has at most a single time zero; yes → sequential trials). *Are treatment strategies indistinguishable for any individual at an eligible interval?* (yes → cloning; no → no cloning). For the analysis, cloning leads directly to censoring + IP weighting for time-fixed and time-varying confounders; without cloning, *Estimating per protocol effects of sustained strategies?* (yes → censoring + IP weighting for time-fixed **and** time-varying confounders; no → IP weighting for time-fixed confounders).

## Identification
A requirement that the article stresses for avoiding immortal time is that **treatment assignment at an eligible interval must use only information available at that interval**: "assignment to a treatment strategy must be determined based on information available at the eligible interval"; even though the example person starts metformin at m=4, "future information should not influence treatment assignment at m=2 to avoid introducing immortal time."

In the **per protocol analysis**, follow-up is **censored** when an individual stops adhering to the assigned strategy. But the article is explicit that "in both randomised trials and observational studies, censoring introduces selection bias if the censoring is related to risk factors for the outcome" (e.g., if individuals who deviate have more comorbid conditions than those who do not). The per protocol analysis "should account for this informative censoring by adjusting for baseline and time varying prognostic factors associated with adherence (eg, via inverse probability weighting)"; an alternative is "estimating the per protocol effect using the plug-in g-formula." The authors caution that "[r]egardless of the adjustment approach, the identification and measurement of the time varying prognostic factors may be difficult."

A key **scope boundary** of the method is stated directly: aligning eligibility and treatment assignment at time zero **avoids design biases but does not protect against data inadequacies** such as unmeasured confounding, measurement error, and missing data; dealing with these "typically requires high quality data on treatment, confounders, and outcomes." Moreover, "a failure to identify and correctly adjust for important confounders, because of inappropriate adjustment methods or misspecified models, may result in substantial bias in the effect estimates." So the paper contrasts **design-induced** biases, which time-zero alignment avoids, with **data inadequacies** such as unmeasured confounding, which it does not. Selection bias from informative censoring, described above, is discussed separately and needs its own adjustment.

## Results
This is a methods paper with no empirical findings; its substantive output is the procedures and the decision diagram (see § Methods), the **three-target-trial protocol table** and the discussion of the **causal contrasts**.

**Table 1 — Causal estimand: simplified protocols of three target trials aiming to investigate the causal effect of metformin on all cause mortality.** (Cell text transcribed verbatim; the header "Protocol element", the (1)/(2) numbering style, the bold type and the "common to all three" / "same" notes are this page's. Differences across the three trials lie only in *eligibility criteria* and *treatment strategies* — the remaining rows are common to all three.)

| Protocol element | Target trial 1 | Target trial 2 | Target trial 3 |
|---|---|---|---|
| **Eligibility criteria** | Diagnosis of type 2 diabetes in previous month; no previous use of diabetes drug treatments | Diagnosis of type 2 diabetes in past 3 months; no previous use of diabetes drug treatments | Diagnosis of type 2 diabetes in previous month; no previous use of diabetes drug treatments |
| **Treatment strategies** | (1) Start metformin and continue use unless contraindications arise; (2) Never start metformin unless an absolute indication arises | (1) Start metformin and continue use unless contraindications arise; (2) Never start metformin unless an absolute indication arises | (1) **Start metformin within 3 months** and continue use unless contraindications arise; (2) Never start metformin unless an absolute indication arises |
| **Treatment assignment** | Eligible individuals are randomly assigned to a strategy and are aware of the treatment strategy they are assigned to *(common to all three)* | *(same)* | *(same)* |
| **Outcomes** | All cause mortality *(common to all three)* | *(same)* | *(same)* |
| **Start and end of follow-up** | For each eligible individual, follow-up starts at the time of assignment to a treatment strategy and ends at the earliest of death, loss to follow-up, or administrative end of follow-up *(common to all three)* | *(same)* | *(same)* |
| **Causal contrast** | Intention-to-treat effect (effect of assignment to the treatment strategy); per protocol effect (effect of adhering to the assigned treatment strategy) *(common to all three)* | *(same)* | *(same)* |

**Causal contrasts.** "Typical causal contrasts of interest in the target trial are the intention-to-treat effect and the per protocol effect." The **intention-to-treat effect** (the effect of *assignment*) is estimated by comparing outcomes between groups assigned to different strategies at time zero; in observational data "[a] similar analysis (with adjustment for baseline confounders) can be conducted … after assigning individuals to treatment strategies" (in the example, classifying individuals by filled prescriptions). The **per protocol effect** (the effect of *adhering* to the assigned strategy) can be estimated by a per protocol analysis that censors individuals when they stop adhering (in target trial 1, the example person is censored at m=4 when metformin was started and no longer adheres to "Never start metformin …"). Investigators "may choose to estimate the effect of assignment or the per protocol effect, or both." An **exception** is target trial 3, where clones of the same individual are assigned to different strategies: "the effect of treatment assignment is not relevant because the groups are identical at time zero, and the effect of interest is typically a per protocol effect."

## Figures
### Figure 1 (p. 2)
![Figure 1](../source-figures/fu-2026-time-zero-alignment-target-trial/curated/fig-01-page-2.png)

*Figure 1. Aligning eligibility and treatment assignment at time zero of three target trials for an example person.*

*Figure from Fu et al. (2026), [original source](https://doi.org/10.1136/bmj-2025-084909). © its authors or publisher; not covered by this repository's licence.*

### Figure 2 (p. 3)
![Figure 2](../source-figures/fu-2026-time-zero-alignment-target-trial/curated/fig-02-page-3.png)

*Figure 2. Emulation of target trials 1-3 to estimate a per protocol effect via censoring using the example person in figure 1.*

*Figure from Fu et al. (2026), [original source](https://doi.org/10.1136/bmj-2025-084909). © its authors or publisher; not covered by this repository's licence.*

### Figure 3 (p. 4)
![Figure 3](../source-figures/fu-2026-time-zero-alignment-target-trial/curated/fig-03-page-4.png)

*Figure 3. Decision diagram for target trial emulation when sequential trials are used to handle multiple eligibility times, cloning is used to handle indistinguishable strategies, and inverse probability (IP) weighting is used to adjust for time fixed and time varying confounders*

*Figure from Fu et al. (2026), [original source](https://doi.org/10.1136/bmj-2025-084909). © its authors or publisher; not covered by this repository's licence.*

## Limitations
The article is explicit about what time-zero alignment does and does not deliver:

- Aligning eligibility and treatment assignment at time zero **avoids design biases but does not protect against data inadequacies** — unmeasured confounding, measurement error, and missing data; dealing with these "typically requires high quality data on treatment, confounders, and outcomes."
- **Confounder identification/adjustment is a separate burden**: "a failure to identify and correctly adjust for important confounders, because of inappropriate adjustment methods or misspecified models, may result in substantial bias in the effect estimates."
- For per protocol effects, "the identification and measurement of the time varying prognostic factors may be difficult."
- Some valid approaches are **statistically less efficient**: using all times zero is "more statistically efficient" than choosing one at random, and, when data are compatible with more than one strategy, "one valid (but statistically inefficient) approach is to randomly assign these individuals to a single strategy."
- The treatment is **simplified and illustrative** ("simplified protocols of three target trials"; a single hypothetical example person). Several members of the public "were presented the three step process to refine its clarity for a general audience".

## Connections
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) — the **target trial framework** this article operationalises at the design level (how to set time zero, structure intervals, and decide whether sequential emulation, cloning or both are needed). Read as foundational ↔ procedural.
- [src-hansford-2026-design-related-biases-target-trial-framework](src-hansford-2026-design-related-biases-target-trial-framework.md) (depends-on) — design-related biases (immortal time, selection bias) in the TTE framework; a closely adjacent vault page, since this article's stated aim is to prevent design-induced biases such as these.
- [src-pearce-2023-tte-gold-standard-observational-studies](src-pearce-2023-tte-gold-standard-observational-studies.md) (contradicts) — the critical counterpoint. Fu et al. and Pearce & Vandenbroucke **agree** that TTE does not remove unmeasured/intractable confounding; the tension is over emphasis — Fu et al. say that it eliminates common **design** biases, Pearce et al. argue that it cannot adequately deal with intractable **confounding** and that other designs may be more valid in particular circumstances.
- [src-cashin-2025-target-statement-transparent-reporting-tte](src-cashin-2025-target-statement-transparent-reporting-tte.md) — TARGET reporting guidance for TTE; complementary (reporting standard ↔ design procedure).
- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) — confounding; the article states that time-zero alignment does not protect against unmeasured confounding.
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) — selection bias; the article's "censoring introduces selection bias if the censoring is related to risk factors for the outcome" is the informative-censoring instance.
- [immortal-time-bias](../pitfalls/immortal-time-bias.md) · [ip-weighting](../methods/ip-weighting.md) (uses) · [g-formula](../methods/g-formula.md) (uses) · [sequential-trial-emulation](../methods/sequential-trial-emulation.md) · [clone-censor-weight](../methods/clone-censor-weight.md) · [intention-to-treat](../estimands/intention-to-treat.md) · [per-protocol](../estimands/per-protocol.md) — the design bias prevented, the two per-protocol adjustment methods, the two structuring approaches, and the two causal contrasts.

## Common confusions
- **ITT vs Per-protocol** (Disambiguation Dictionary) — this article centres **both** as the target trial's typical causal contrasts and shows how each is emulated: the ITT effect (effect of *assignment*) preserves the randomisation-style comparison of strategy groups at time zero (with baseline-confounder adjustment in observational data), whereas the per protocol effect (effect of *adhering* to the assigned strategy) can be estimated via **censoring at non-adherence plus adjustment for baseline and time-varying prognostic factors associated with adherence** (e.g., IP weighting), or, as an alternative, the plug-in g-formula — in line with the dictionary's distinction (which also allows IV adjustment, not mentioned in the article) that per-protocol "requires g-methods or IV adjustment for time-varying confounding by adherence." The article's target trial 3 adds the nuance that when clones are assigned to different strategies, the ITT/assignment effect "is not relevant" and "the effect of interest is typically a per protocol effect."
- **Confounding vs Selection bias** (Disambiguation Dictionary) — the article keeps these mechanisms distinct. Time-zero misalignment can generate **selection bias / immortal time** (a *design*-induced problem from how follow-up is constructed), which alignment prevents; informative **censoring** likewise "introduces selection bias if the censoring is related to risk factors for the outcome." **Confounding** is a separate, residual problem (on this page's gloss, bias from shared causes of treatment and outcome; the article does not define the term) that alignment does *not* address — it "does not protect against … unmeasured confounding" and typically requires high-quality data, along with correct adjustment. The paper's own split is design biases versus data inadequacies, of which unmeasured confounding is one.

## Quotes
> "Causal inference from observational data can be viewed as an attempt to emulate a pragmatic randomised trial—the target trial—that would answer the causal question of interest." (p. 1)

> "By aligning eligibility and treatment assignment at the start of follow-up (time zero), an explicit target trial emulation eliminates common design biases when analysing observational databases to investigate the effects of medical treatments" (p. 1)

> "Importantly, assignment to a treatment strategy must be determined based on information available at the eligible interval. Even though the person starts metformin at m=4, future information should not influence treatment assignment at m=2 to avoid introducing immortal time." (p. 2)

> "Although aligning eligibility and treatment assignment at time zero avoids design biases, it does not protect against data inadequacies such as unmeasured confounding, measurement error, and missing data." (p. 5)

## Open Questions
- The article notes that, for per protocol effects, "the identification and measurement of the time varying prognostic factors may be difficult" — leaving open how, in practice, time-varying confounders of adherence are to be measured and validated in routine healthcare data.
- When some eligible individuals never initiate any treatment, the choice of **target population** (all eligible individuals vs only those who start a new treatment) is flagged as something investigators "may want to clarify"; the **generalisability analysis** (recalculating the among-initiators effect for the full eligible population) is mentioned but its conditions of validity are not developed here.
- The decision diagram's analytical branch presumes correct **confounder identification** (time-fixed vs time-varying); the article states that failure to identify/adjust confounders "may result in substantial bias" but does not prescribe how to verify the confounder set.

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->


