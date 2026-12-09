---
title: "Modern Evidence Generation on Medication Effectiveness and Safety During Pregnancy: Study Design Considerations"
type: source
tags:
  - TTE
  - target-trial-emulation
  - pregnancy
  - perinatal
  - pharmacoepidemiology
  - medication-safety
  - teratogenicity
  - selection-bias
  - collider-stratification-bias
  - immortal-time-bias
  - competing-events
  - left-truncation
  - right-truncation
  - prevalent-user-bias
  - confounding-by-indication
  - time-zero
  - clone-censor-weighting
  - controlled-direct-effect
  - observational
  - causal-inference
created: 2026-07-01
last_updated: 2026-07-02
status: cross-verified
sources:
  - huybrechts2025modernevidencegeneration
citation_key: huybrechts2025modernevidencegeneration
study_design: methods-paper
doi: 10.1002/cpt.3598
audit_scope: facts-only
audited_on: 2026-07-01
audited_by: confirming-CI-audit-opus
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-07-01
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-07-01 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-07-02, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1002/cpt.3598](https://doi.org/10.1002/cpt.3598)

# Modern Evidence Generation on Medication Effectiveness and Safety During Pregnancy: Study Design Considerations

**Huybrechts KF, Bateman BT, Hernández-Díaz S.** *Clinical Pharmacology & Therapeutics.* 2025;117(4):895-909. doi:10.1002/cpt.3598 (State of the Art Review)

## TL;DR

A State of the Art Review arguing that non-randomized studies "will remain the mainstay" for evidence on medication effects in pregnancy (since pregnant participants in RCTs are too few for uncommon serious outcomes), and that **target trial emulation (TTE)** — while "not a panacea" — is a valuable discipline for designing such studies once **gestational time** is taken seriously. Organized around a **catalog of restrictions** that pregnancy registries and healthcare databases commonly impose on eligibility (Sections 3.1–3.10) and treatment strategies (Sections 4.1–4.4), each mapped to the causal challenge it creates (mostly **selection bias from collider stratification**, plus **immortal time bias**) and to the assumptions or solutions that permit a causal interpretation. Recurring themes: specify the estimand/causal question first; keep cohort selection independent of post-baseline events; align eligibility, treatment assignment, and time zero; and distinguish total, direct, and composite-outcome effects when losses/conception are competing events. A companion roadmap (Figure 1) and summary (Table 1) tie each practice to protocol component, challenge, and solution.

## Background

Observational studies are the main source of evidence on treatment safety and effectiveness in pregnant populations because pregnant women are typically excluded from RCTs. When interventions are pregnancy-specific (hyperemesis, preterm labor, preeclampsia, gestational diabetes) they can only be evaluated in pregnant women and occasional RCTs do so; but for non-pregnancy-specific indications the number of pregnancies in RCTs is "generally too small to draw meaningful conclusions." Even under the conceptual shift toward protecting pregnant women "through research" rather than "from research," rare consequential outcomes (e.g., birth defects) would require infeasibly large RCTs — hence continued reliance on observational evidence. Since the **FDA Amendments Act of 2007** gave the FDA authority to request pregnancy exposure registries or healthcare-database studies as a post-marketing requirement, the frequency of such studies has increased (a similar trend for other regulatory agencies). The review contrasts **pregnancy exposure registries** (prospective cohorts of pregnant volunteers receiving a drug of interest) with **healthcare database studies** (claims, electronic medical records, national registers identifying population-based cohorts nested in existing data); multicenter/multinational collaborations (e.g., Sentinel, the International Pregnancy Safety Study [InPreSS] consortium, ConcePTION) boost size and precision at the cost of complexity.

Historically (for reasons tied to the **thalidomide scandal**) drug-safety-in-pregnancy work has focused on **teratogenicity**, traditionally comparing "exposed vs. unexposed" during the first trimester. The review notes that from a modern epidemiology perspective this comparison "at first sight … violates several fundamental principles of causal inference." When an effect is strong and pathognomonic (e.g., a 100-fold increased risk of phocomelia) study design plays only a modest role; but for the more common moderate effects (e.g., a twofold increased risk of oral clefts), results are more sensitive to confounding, selection, or misclassification biases, so robust designs and large numbers are crucial. Building on prior guidance (drug-safety-study guidance and a TTE blueprint), the review "further elaborate[s] on the considerations in developing a protocol for a target trial … and its observational emulation in databases and registries," focusing on the study-design elements most directly affected by the framework: the causal question, eligibility criteria, and treatment strategies.

## Methods

This is a **narrative State of the Art Review** (not a systematic review or an empirical analysis); it presents no new data and draws illustrative examples from previously published studies.

**Organizing device — the target trial protocol as scaffolding.** The review uses the hypothetical **target trial** (the RCT one would run to answer a causal question absent constraints of funding, time, ethics, or feasibility) and its **observational emulation** to expose design flaws and biases. It stresses that "the hypothetical target trial we would like to emulate is not necessarily the same as the target trial that we can realistically emulate given the available data" (e.g., one can only evaluate treatment strategies that exist in the real world), so "specifying the target trial … inevitably becomes an iterative process informed by the available data." The framework is explicitly framed as a guiding tool, "not a panacea."

**Structure.** After a "What is the question?" section on estimand specification, the review is organized around key restrictions that registries or database studies impose:

- **Study population / eligibility / enrollment / selection into the cohort** — Sections 3.1–3.10.
- **Treatment strategies** — Sections 4.1–4.4.

For each, it identifies challenges that make pregnancy studies deviate from the optimal protocol and discusses solutions or the assumptions needed for valid causal estimates. A **roadmap (Figure 1)** maps protocol components to sections and to the corresponding registry/database emulation choices; **Table 1** summarizes, per section, the common practice, whether it applies to registries and/or databases, the challenge, and the implication or solution. The guidance is framed for drug effects but is noted to apply "more broadly to any clinical or behavioral intervention that may influence the course and outcome of pregnancy."

## Identification

The review's identification logic is that **most design deviations in pregnancy studies are forms of selection bias induced by conditioning on post-baseline events**, and that a causal interpretation then requires additional (often untestable) assumptions:

- **Core guiding principle**: "the selection into the cohort must be independent of post-baseline events since these cannot be applied at the time of randomization into the hypothetical target trial." Enrollment in a target trial happens at baseline (time zero) — when eligibility is met, interventions are initiated, and follow-up starts — before the outcome occurs.
- **Alignment**: eligibility criteria, treatment-strategy assignment, and time zero must be aligned; misalignment produces **selection bias** and/or **immortal time bias**.
- **Conditioning on conception (pre-conception interventions)**: restricting to conceptions estimates a **direct effect on malformations** and is valid under either (i) treatment is not (directly or indirectly) associated with the probability of conception, or (ii) there are no unmeasured common causes of conception and outcome; otherwise **collider stratification bias** arises. Lack of conception is a **competing event** for any pregnancy outcome.
- **Conditioning on survival until the outcome (restriction to live births / right truncation)**: estimating the direct effect in the stratum of survivors (the **controlled direct effect**) requires that there be no uncontrolled common cause of the early loss and the malformation (no collider bias), or that treatment is not associated with losses.
- **Informative censoring**: when censoring (e.g., disenrollment, non-response) is informative, results can be biased; **inverse probability of censoring weighting** can help, assuming censoring can be predicted from measured covariates.
- **Confounding by indication**: addressed by **restriction** to those with the treatment indication (a transparent design-stage control) or by analytic-stage adjustment (matching, standardization, model adjustment), assuming **conditional exchangeability within levels of covariates**.
- **Transportability**: baseline risks may differ across RCT/registry/database populations, but "the effect of interventions is expected to be more transportable across populations as the causal effects estimated are biological in nature," except when populations differ in the distribution of effect modifiers.
- The review stresses that whether violations of these assumptions "impact the results in a meaningful way will depend on the specific research question being addressed," and that "strong associations with unmeasured covariates are required to produce meaningful selection bias."

## Results

The substantive output is a **catalog of common practices → challenges → assumptions/solutions**, summarized in Table 1 and elaborated in Sections 3 and 4.

### What is the question? (estimand specification)

Because different clinical questions lead to different designs, the review argues one must "first … explicitly state what we are trying to estimate (i.e., the estimand)." A descriptive question (predicting prognosis) may be answered by descriptive quantification (e.g., "patients on insulin have an increased risk of having offspring with cardiac malformations"), but a "naïve assumption of causality can lead to inappropriate clinical guidance (e.g., discontinuing insulin in patients with diabetes is unlikely to reduce the risk of cardiac malformations)." An appropriate causal question is framed as risk under treatment "relative to if I had not used it," and — since counterfactuals are unobserved — as the average risk in a group who use the medication relative to an identical group who do not. This still needs a testable intervention in a well-defined population (whether the drug was initiated before or after conception; dose; duration; the alternative strategy), which TTE forces the investigator to make explicit.

### Eligibility, enrollment, and selection into the cohort (Sections 3.1–3.10)

- **3.1 Conditioning on pregnancy after treatment initiation** (registry + database): for pre-conception interventions, conception is a post-baseline event; conditioning on conception affects the estimand (estimates a "direct effect … not mediated through fertility/conception"). Causal interpretation requires that treatment is not associated with the probability of conception, **or** that there are no unmeasured common causes of conception and outcome. Because observational studies already adjust for factors associated with treatment and outcome, these assumptions are "likely quite reasonable even when the treatment affects conception."
- **3.2 Enrollment after outcome is known** (registry): registries should enroll prospectively (before knowledge of the outcome through screening or clinical diagnosis) to avoid the outcome affecting inclusion; otherwise **collider stratification bias** by conditioning on a common effect of exposure and outcome. Illustrated by the **North American Antiepileptic Drug (AED) Registry**, where women who enrolled later — especially after prenatal screening — were at higher risk of congenital malformations than those enrolling earlier. Solution: exclude from the primary analysis subjects who enroll after an ultrasound or **after 15 weeks of gestation**.
- **3.3 Conditioning on ongoing pregnancy at enrollment: left truncation** (registry): requiring an ongoing pregnancy left-truncates events (e.g., spontaneous abortion, SAB) occurring before enrollment; for pre-conception initiations early SABs are missed, and among enrollees the time between conception and enrollment is essentially **immortal** (women cannot enroll if the pregnancy is lost). SAB risk has a strong time trend; women enrolling after 20 weeks' gestation are no longer at risk. Solution: comparison groups should have a similar distribution of gestational age at enrollment and start of follow-up. In database studies (and the target trials they emulate) a pre-baseline enrollment period (typically 3 months to 1 year before conception for pre-conception initiations) ensures comprehensive baseline-covariate capture and avoids this left truncation.
- **3.4 Conditioning on the end of pregnancy at enrollment** (database): databases often implicitly require enrollment through a minimum follow-up by identifying cohort members from end-of-pregnancy codes (live birth, stillbirth, termination, spontaneous abortion). If pregnancy outcomes affect remaining in the insurance system, this resembles the registry outcome-affects-selection problem. Solution: identify pregnancies at the first positive pregnancy test or first prenatal visit (independent of end-of-pregnancy markers) and censor at the outcome/end of enrollment/end of follow-up (e.g., 3 months after the end of pregnancy). The introduction of **Z-codes with ICD-10 in 2015 in the US** facilitates gestational-age timing of prenatal visits, though start-of-pregnancy indicator sensitivity/specificity may be low; the concern is "mostly theoretical" because disenrollment during pregnancy is uncommon.
- **3.5 Conditioning on complete follow-up** (registry + database): requiring continuous enrollment throughout pregnancy preferentially selects **shorter pregnancies** (non-live births, preterm births occur earlier), overestimating the absolute risk of non-live births and risk differences for outcomes associated with shorter pregnancies (relative measures may be unaffected if insurance coverage is independent of exposure). Solutions: require enrollment for a fixed time following the start of pregnancy (e.g., 10 months); use inverse probability of censoring weights (assuming censoring is predictable); avoid preferential selection near study end by not including pregnancies with conception **less than 9 months** before the end of the study period. For childhood outcomes, continuous-enrollment requirements can substantially truncate the cohort, but studies of neurodevelopmental outcomes did not show evidence of differential retention in insurance programs.
- **3.6 Conditioning on survival until the outcome: right truncation** (registry + database): restricting to live births conditions on survival until the outcome can occur (early losses/premature end of pregnancy are competing events; conception is an additional competing event for pre-conception initiations). For congenital malformations (Y) after at-conception initiation of A, how SABs (S1) are handled depends on the causal question, defining **three causal questions**: (i) **total effect** — outcome "fetuses with malformations" (Figure 2, Panel A); (ii) **composite outcome** — "early loss S1 or malformation Y" (Panel B); (iii) **direct effect in the stratum of survivors** — outcome "malformations among fetuses," conditioning on survival, which "estimates the direct effect in the stratum of survivors (known as the **controlled direct effect**)," valid only if there is no uncontrolled common cause of the early loss and the malformation, or treatment is not associated with losses (Panels D, E; Panel C = collider stratification bias). In the first (total-effect) approach a treatment that increases abortion risk would reduce the risk of the outcome (fetus with malformation); in the composite approach a true effect on malformations would be diluted by the more numerous abortions.
- **3.7 Conditioning on survival with the outcome until diagnosis** (registry + database): restriction to live births also conditions on survival *with* the outcome (fetal outcomes prevalent at birth), causing selection bias if pregnancy losses after outcome onset (S2 in Figure 4) are associated with both treatment and outcome (e.g., exposed malformations more severe → higher non-viable pregnancy risk, or exposed women more likely to terminate after a malformation diagnosis). "As long as the risk of terminations for malformations is non-differential with respect to the exposure, the selection would cancel out." Impact can be bounded via algebraic or probabilistic bias analyses; studies suggest these selections are often non-differential and unlikely to bias relative risks meaningfully.
- **3.8 Conditioning on access to infant records** (registry + database): infant-outcome analyses in databases are restricted to live births with linkable maternal-infant records; registries face selection when families do not release infant records. If restriction is differential by treatment, analyses must adjust for common causes of successful linkage/retrieval and the outcome and assume conditional exchangeability within levels of covariates.
- **3.9 Restriction based on indication: eligibility criteria affect confounding** (registry + database): most target trials randomize only patients with a treatment indication and clinical equipoise. Restriction is a transparent, effective design-stage way to prevent **confounding by indication**, but confounding can also be addressed analytically (matching, standardization, model adjustment). Example: evaluating teratogenicity of antidiabetic treatments, "restriction to patients with type 2 diabetes was essential to reduce confounding." Restriction may not be necessary when studying unintended benefits (e.g., metformin for cancer prevention) or safety outcomes unrelated to the indication.
- **3.10 Selection of participants and generalizability** (registry + database): target-trial emulations tend to include populations closer to real clinical practice than conventional RCTs; but registries rely on volunteer participation (typically higher socioeconomic status), with a tradeoff between generalizability/diversity and validity (responses and retention decline with social-media enrollment of less-motivated individuals). Databases are population-based but may not represent a particular geography/population; still, biological causal effects are expected to be more transportable (e.g., "thalidomide is a teratogen for all pregnant populations").

### Treatment strategies (Sections 4.1–4.4)

Strategies must correspond to explicit causal questions and be initiated at baseline (time zero). "Initiator"/"new user" does not mean never-treated; "initiation" means a change in therapeutic strategy (initiation, discontinuation, switching, adding, escalating dose, etc.). Observational analogs: for acute treatments, prescription-based information may be an **intent-to-treat** analog and patient-reported use a **per-protocol** analog (pharmacy dispensations mid-way); for long-term strategies, the first prescription/dispensation may be intent-to-treat and adherence to the expected sequence the per-protocol approach.

- **4.1 Pre-conception initiation: selection of prevalent users** (database): classifying sustained treatments by presence around/after conception conditions on both conception and **prevalent use**, risking **selection bias** (reasons for discontinuation before conception may be associated with outcome) and **time-varying confounding** (confounders measured at conception may include time-varying characteristics affected by pre-conception treatment). Depletion of susceptibles is illustrated (Figure 5) with an antipsychotic/gestational-diabetes example: selecting prevalent users at conception (those who tolerated the drug and did not develop pre-gestational diabetes) can even yield an inverse association without informing any specific intervention. "In most scenarios, however, pre-conception effects of past treatment are not as strongly associated with pregnancy outcomes." Solution: control for factors associated with use at conception and not affected by prior treatment, assuming exchangeability within those covariate levels; an intention-to-treat analysis classified on pre-conception baseline assignment can avoid the adherence-driven selection.
- **4.2 Post-conception initiation: misalignment of time zero** (database): since few interventions start exactly at conception, strategies may be identifiable only weeks later, risking looking into the future. **If time zero is placed at conception**, the time until treatment initiation is immortal (immortal time bias). **If time zero is placed at treatment initiation**, there is a selection of pregnancies surviving without the outcome until initiation (selection bias). Two solutions correspond to two causal questions: (a) immediate initiation staggered over gestation, with multiple starting points handled by **sequential trial emulations** (e.g., vaccination at first prenatal visit vs. no vaccination — each gestational week is a separate time zero; or matching on gestational age at initiation); (b) assignment at conception (or a fixed point such as week 26) with a **grace period**, handled by the **clone-censor-weighting approach** (clones censored when data stop being consistent with the assigned strategy; adjust for the post-time-zero censoring selection through weighting). If the outcome can only occur after the grace period, identification of the strategy by the period's end suffices and no cloning is needed.
- **4.3 Focus on biological effects and etiologically relevant periods** (registry + database): studies of drug effects in pregnancy often specify outcomes first (to target etiologically relevant windows — e.g., first trimester for teratogenicity, after 20 weeks for brain development), reversing the usual treatment-strategy-first organization. Comparing exposed vs. unexposed fetuses during the etiologically relevant period is intuitive for biology but does not explicitly evaluate whether the corresponding clinical action (e.g., switching antiseizure medication when planning pregnancy, or discontinuing valproate at conception) improves outcomes. Example: "maternal use of valproate during the first trimester is associated with a fivefold increased risk of malformations in the offspring; therefore, we infer that valproate is teratogenic." TTE reframes the causal question in terms of feasible interventions (e.g., "switching from valproate to lamotrigine at pregnancy recognition"), noting that discontinuing at conception is often implausible because many pregnancies are unplanned and unrecognized until organogenesis is underway. If the etiologically relevant period (effect modification by timing of exposure) is unknown, the solution is a **series of target trials** enrolling at different gestational ages and reporting results by week/month/trimester of initiation.
- **4.4 Use of non-user reference groups** (database): non-user comparators risk residual confounding by indication severity. **Active reference groups** (women using another medication for the same condition) correspond to the clinically relevant "which medication is safer" question and facilitate confounding control, but can be hard to identify (widely used, definitive safety data) and reduce power. Because "limited power is not a conservative approach when evaluating safety," pregnancy safety studies often compare to unexposed pregnant women (answering safety vs. no pharmacological treatment), which is reasonable when confounding by indication is of limited concern (safety outcomes unrelated to the indication). Since there is no placebo, using unexposed as reference assumes comparable surveillance, access to care, and other diagnosis-affecting factors — made plausible by balancing on measured SES/health-care-utilization indicators.

### Conclusion

The review concludes that beyond the long-standing focus on confounding and misclassification, TTE emphasizes biases from **temporal misalignment** between eligibility fulfillment, treatment-strategy assignment, and start of follow-up — naturally aligned at time zero in an RCT but offering "multiple opportunities for misalignment in observational studies." Examining eligibility and treatment strategies "touched upon all other protocol components," since all study aspects are "inherently intertwined." Even when deviations from the framework's prescripts are unavoidable given the natural history of pregnancy and the available data, the framework is "highly valuable as it forces us to think and be explicit about where the deviations occur and the assumptions we are making." "Most deviations are a form of selection bias resulting from collider stratification," and "in most instances, it is reasonable to assume exchangeability between treatment groups within levels of covariates that are already being adjusted for, and strong associations with unmeasured covariates are required to produce meaningful selection bias"; implications can be informed by quantitative bias analyses.

**Funding**: "No funding was received for this work." **Conflict of interest**: "The authors declared no competing interests for this work."

## Limitations

Author-stated caveats and scope limits (this review has no formal Limitations section; the following are the paper's own qualifications):

1. **Not a panacea** — "the target trial framework is not a panacea for the many challenges we encounter when evaluating a drug's safety or effectiveness in pregnancy"; it is a guiding tool to avoid "self-inflicted" biases and to make unavoidable deviations explicit, and "whether violations of these assumptions impact the results in a meaningful way will depend on the specific research question being addressed."
2. **Aspiring vs. realistic** — "the target trial emulation framework is aspiring, [but] the reality is that sometimes we have no choice but to deviate from its prescripts given the natural history of pregnancy and the characteristics of the real-world data sources we have available."
3. **Iterative, data-constrained specification** — the target trial one *would like* to emulate is not necessarily the one that can *realistically* be emulated given available data.
4. **Scope** — the review focuses primarily on study-design elements (causal question, eligibility criteria, treatment strategies); other protocol components are touched upon only as they intersect. Guidance is framed for drug effects but stated to apply more broadly to any intervention influencing pregnancy.
5. **Residual/unmeasured bias** — deviations (mostly selection bias from collider stratification) require assumptions about exchangeability within measured covariates; the magnitude of residual bias is generally assessable only through quantitative bias analyses, not eliminated.

## Connections

- [src-hernandez-diaz-2022-emulating-target-trial-pregnancy](src-hernandez-diaz-2022-emulating-target-trial-pregnancy.md) (grounds) — the authors' own TTE "blueprint" for interventions initiated during pregnancy (cited as ref 25; COVID-19 vaccination example), the methodological foundation this review elaborates
- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) — the big-data TTE framework and 7-component protocol underlying this review
- [src-hernan-2020-what-if-ch22-target-trial-emulation](src-hernan-2020-what-if-ch22-target-trial-emulation.md) — textbook treatment of target trial emulation
- [src-chiodo-2023-tte-perinatal-pharmacoepidemiology](src-chiodo-2023-tte-perinatal-pharmacoepidemiology.md) — closely parallel review of TTE challenges in perinatal pharmacoepidemiology (same field, overlapping bias taxonomy)
- [src-caniglia-2023-sequence-target-trials-immortal-time](src-caniglia-2023-sequence-target-trials-immortal-time.md) — sequence-of-target-trials application (antibiotic initiation / preterm delivery) exemplifying the sequential-trial-emulation solution to immortal time bias (in this batch)
- [src-chiu-2024-metformin-first-trimester-nonlive-birth](src-chiu-2024-metformin-first-trimester-nonlive-birth.md) — TTE of metformin first-trimester exposure with nonlive birth as a competing event; the type-2-diabetes-restriction / confounding-by-indication example (cited as ref 32) (in this batch)
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) — structural (collider-stratification) account of selection bias, the review's central bias mechanism
- [src-hernan-2020-what-if-ch23-causal-mediation](src-hernan-2020-what-if-ch23-causal-mediation.md) — direct vs total effects / controlled direct effect, invoked for restriction to survivors
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — exchangeability within levels of measured covariates, required for causal interpretation of each design deviation
- [consistency](../assumptions/consistency.md) (assumes) — well-defined interventions under the emulated treatment strategies
- [positivity](../assumptions/positivity.md) (assumes) — treatment strategies must exist in the real world to be emulable
- [ip-weighting](../methods/ip-weighting.md) (uses) — inverse probability of censoring weighting for informative censoring, and clone-censor-weighting for grace-period strategies
- [vague-intervention](../pitfalls/vague-intervention.md) (contradicts) — the review's insistence on well-defined, feasible interventions counters designs organized around etiologic windows rather than treatment strategies
- Sibling source (in this batch): [src-yland-2024-metformin-pregnancy-pregestational-t2dm](src-yland-2024-metformin-pregnancy-pregestational-t2dm.md) — perinatal outcomes with metformin in pregestational type 2 diabetes (cited as ref 34)
- Sibling source (in this batch): [src-latour-2026-healthy-live-births-censoring-competing-events](src-latour-2026-healthy-live-births-censoring-competing-events.md) — censoring / competing-events handling for live-birth restriction
- Sibling source (in this batch): [src-hernan-2025-target-trial-framework-why-when](src-hernan-2025-target-trial-framework-why-when.md) — general TTE framework (why/when)
- Sibling source (in this batch): [src-acton-2023-core-concepts-pharmacoepidemiology-biases](src-acton-2023-core-concepts-pharmacoepidemiology-biases.md) — core pharmacoepidemiology biases (immortal time, prevalent user, confounding by indication)
- Pitfall (page not yet created): [immortal-time-bias](../pitfalls/immortal-time-bias.md) (signalled-by) — misalignment of time zero and treatment initiation across gestational windows
- Pitfall: [collider-stratification-bias](../pitfalls/collider-stratification-bias.md) (signalled-by) — conditioning on conception, live birth, or enrollment as common effects
- Pitfall (page not yet created): [prevalent-user-bias](../pitfalls/prevalent-user-bias.md) (signalled-by) — classifying sustained treatments by prevalent use at conception (depletion of susceptibles)
- Pitfall (page not yet created): confounding-by-indication (signalled-by) — disease severity/indication driving both treatment and outcome
- Estimand: [controlled-direct-effect](../estimands/controlled-direct-effect.md) (operationalized-by) — restriction to survivors (non-early-losses) estimating the direct effect in the stratum of survivors
- Estimand (page not yet created): [intention-to-treat](../estimands/intention-to-treat.md) (uses) — the ITT observational analog as a selection-bias/immortal-time mitigation
- Estimand (page not yet created): [per-protocol](../estimands/per-protocol.md) (uses) — the per-protocol observational analog (adherence to the assigned strategy)

## Common confusions

Related distinctions:

- **Confounding vs Selection bias** — The review structurally separates the two: it argues "most deviations are a form of selection bias resulting from collider stratification" (conditioning on conception, live birth, enrollment, or complete follow-up — common effects of exposure and outcome), which is distinct from **confounding by indication** (disease severity a shared cause of treatment and outcome, handled by restriction/adjustment) and from **immortal time bias** (a time-related misclassification of person-time). Different mechanisms, different remedies.
- **NDE vs CDE (controlled direct effect)** — Restriction to live births / non-early-losses "estimates the direct effect in the stratum of survivors (known as the controlled direct effect)"; the review contrasts this with the **total effect** (outcome "fetuses with malformations," no conditioning on survival) and an **effect on a composite outcome**. This maps to the NDE-vs-CDE distinction — the CDE fixes the mediating/competing-event status at a level for everyone (here, restricting to survivors), answering a different question than a total or natural effect.
- **ITT vs Per-protocol** — The review gives explicit observational analogs: prescription-based classification / first prescription as the **intent-to-treat** analog, and patient-reported use / adherence to the expected sequence as the **per-protocol** analog (pharmacy dispensations "mid-way"). ITT preserves baseline assignment (a selection-/immortal-time mitigation); per-protocol targets sustained adherence and needs adjustment for informative censoring by adherence.
- **Conditional exchangeability vs No unmeasured confounding** — The review uses "exchangeability … within levels of covariates" and "no unmeasured common causes" interchangeably in the Hernán-Robins sense; the concern that databases lack indication/severity or linkage-related covariates is the no-unmeasured-confounding reading of the same conditional-exchangeability requirement.

## Quotes

> "the target trial framework is not a panacea for the many challenges we encounter when evaluating a drug's safety or effectiveness in pregnancy. Rather, it is a useful tool to 'guide' us through the study design, to help avoid 'self-inflicted' biases, and to identify unavoidable deviations from the optimal protocol. Making these deviations explicit elucidates the assumptions we make when drawing causal conclusions." (p. 896)

> "A core guiding principle is that the selection into the cohort must be independent of post-baseline events since these cannot be applied at the time of randomization into the hypothetical target trial." (p. 897)

> "one conditions on survival until the outcome can occur (i.e., restriction to non-early-losses) and estimates the direct effect in the stratum of survivors (known as the controlled direct effect)." (p. 902)

> "With 'initiation' we refer to a change in therapeutic strategy: it can be initiation, discontinuation, switching, adding, escalating dose, etc." (p. 904)

> "maternal use of valproate during the first trimester is associated with a fivefold increased risk of malformations in the offspring; therefore, we infer that valproate is teratogenic for the fetus ergo it should be avoided in the mother when planning or upon recognition of a pregnancy." (p. 907)

> "As we have illustrated, most deviations are a form of selection bias resulting from collider stratification. Fortunately, in most instances, it is reasonable to assume exchangeability between treatment groups within levels of covariates that are already being adjusted for, and strong associations with unmeasured covariates are required to produce meaningful selection bias." (p. 908)

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

## Open Questions

1. When conditioning on conception or live birth, how large in practice are the collider-stratification biases the review argues are "usually" small, and for which drug-outcome pairs do the "strong associations with unmeasured covariates" required for meaningful bias actually occur?
2. For post-conception grace-period strategies, how do the **clone-censor-weighting** and **sequential-trial-emulation** solutions compare quantitatively for the same question (bias, variance, interpretability of the resulting estimand)?
3. How should competing-events estimand choices (total effect vs composite vs controlled direct effect) be pre-specified and reported so that clinical readers interpret pregnancy-outcome results correctly?
4. When the etiologically relevant window is unknown, what is the practical cost (power, multiplicity) of the recommended "series of target trials" reporting results by week/month/trimester of initiation?
5. How well do first-positive-pregnancy-test / first-prenatal-visit anchors (aided by ICD-10 Z-codes since 2015) perform for start-of-pregnancy identification across databases with differing sensitivity/specificity?


