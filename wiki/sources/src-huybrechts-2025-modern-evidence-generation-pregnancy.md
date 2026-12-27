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
last_updated: 2026-12-27
status: cross-verified
sources:
  - huybrechts2025modernevidencegeneration
citation_key: huybrechts2025modernevidencegeneration
study_design: methods-paper
doi: 10.1002/cpt.3598
audit_scope: facts-only
audited_on: 2026-07-01
audited_by: confirming-CI-audit-opus
cross_model_verified_by: codex(GPT-6)
cross_model_verified_on: 2026-12-27
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-27 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1002/cpt.3598](https://doi.org/10.1002/cpt.3598)

# Modern Evidence Generation on Medication Effectiveness and Safety During Pregnancy: Study Design Considerations

**Huybrechts KF, Bateman BT, Hernández-Díaz S.** *Clinical Pharmacology & Therapeutics.* 2025;117(4):895-909. doi:10.1002/cpt.3598 (State of the Art Review)

## TL;DR

A State of the Art Review arguing that non-randomized studies "will remain the mainstay" for evidence on medication effects in pregnancy (since pregnant participants in RCTs are too few for uncommon serious outcomes), and that **target trial emulation (TTE)** — while "not a panacea" — is a valuable discipline for designing such studies, with unique challenges due to the distinct role of **gestational time**. Organized around a **catalog of restrictions** that pregnancy registries and healthcare databases commonly impose on eligibility (Sections 3.1–3.10) and treatment strategies (Sections 4.1–4.4), each mapped to the causal challenge that may arise from it (mostly **selection bias from collider stratification**, plus **immortal time bias**) and to the assumptions required for a causal interpretation or potential solutions. Recurring themes: specify the estimand/causal question first; keep cohort selection independent of post-baseline events; align eligibility, treatment assignment, and time zero; and distinguish total, direct, and composite-outcome effects when pregnancy losses or lack of conception are competing events. A companion roadmap (Figure 1) and summary (Table 1) tie each practice to protocol component, challenge, and implication or solution.

## Background

Observational studies are the main source of evidence on treatment safety and effectiveness in pregnant populations because pregnant women are typically excluded from RCTs. When interventions are pregnancy-specific (hyperemesis, preterm labor, preeclampsia, gestational diabetes) they can only be evaluated in pregnant women and occasional RCTs do so; but for non-pregnancy-specific indications the number of pregnancies in RCTs is "generally too small to draw meaningful conclusions". Even under the conceptual shift toward protecting pregnant women "through research" rather than "from research", rare consequential outcomes (e.g., birth defects) would require, in most instances, infeasibly large RCTs — hence continued reliance on observational evidence. Since the **FDA Amendments Act of 2007** gave the FDA authority to request pregnancy exposure registries or healthcare-database studies as a post-marketing requirement, the frequency of such studies has increased (a similar trend for other regulatory agencies). The review contrasts **pregnancy exposure registries** (prospective cohorts of pregnant volunteers receiving a drug of interest as part of their routine clinical care) with **healthcare database studies** (claims, electronic medical records, national registers identifying population-based cohorts nested in existing data); multicenter/multinational collaborations (e.g., Sentinel, the International Pregnancy Safety Study [InPreSS] consortium, ConcePTION) boost size and precision at the cost of complexity.

Historically (for reasons tied to the **thalidomide scandal**) drug-safety-in-pregnancy work has focused on **teratogenicity**, traditionally comparing "exposed vs. unexposed" during the first trimester. The review notes that from a modern epidemiology perspective this comparison "at first sight … violates several fundamental principles of causal inference." When an effect is strong and pathognomonic (e.g., a 100-fold increased risk of phocomelia) the study design may play only a modest role; but for the more common moderate effects (e.g., a twofold increased risk of oral clefts), results are more sensitive to confounding, selection, or misclassification biases, so robust designs and large numbers are crucial. Building on prior guidance (drug-safety-study guidance and a TTE blueprint), the authors "further elaborate on the considerations in developing a protocol for a target trial … and its observational emulation in databases and registries", focusing on the study-design elements most directly affected by the framework: the causal question, eligibility criteria, and treatment strategies.

## Methods

This is a **narrative State of the Art Review** (not a systematic review or an empirical analysis); it presents no new data and draws illustrative examples from previously published studies.

**Organizing device — the target trial protocol as scaffolding.** The review uses the hypothetical **target trial** (the RCT one would run to answer a causal question absent constraints of funding, time, ethics, or feasibility) and its **observational emulation** to expose design flaws and biases. It stresses that "the hypothetical target trial we would like to emulate is not necessarily the same as the target trial that we can realistically emulate given the available data" (e.g., one can only evaluate treatment strategies that exist in the real world), so "[s]pecifying the target trial … inevitably becomes an iterative process informed by the available data." The framework is explicitly framed as a guiding tool, "not a panacea".

**Structure.** After a "What is the question?" section on estimand specification, the review is organized around key restrictions that registries or database studies often impose:

- **Study population / eligibility / enrollment / selection into the cohort** — Sections 3.1–3.10.
- **Treatment strategies** — Sections 4.1–4.4.

For each, it identifies challenges that may cause pregnancy studies to deviate from the optimal protocol and discusses potential solutions or the assumptions needed for valid causal estimates. A **roadmap (Figure 1)** maps protocol components to sections and to the corresponding registry/database emulation choices; **Table 1** summarizes, per section, the common practice, whether it applies to registries and/or databases, the challenge, and the implication or solution. The guidance is framed for drug effects but is noted to apply "more broadly to any clinical or behavioral intervention that may influence the course and outcome of pregnancy."

## Identification

The review's identification logic is that **most design deviations in pregnancy studies are forms of selection bias resulting from collider stratification**, and that a causal interpretation then requires additional (sometimes untestable) assumptions:

- **Core guiding principle**: "the selection into the cohort must be independent of post-baseline events since these cannot be applied at the time of randomization into the hypothetical target trial." Enrollment in a target trial happens at baseline (time zero) — when eligibility is met, interventions are initiated, and follow-up starts — before the outcome occurs.
- **Alignment**: eligibility criteria, treatment-strategy assignment, and time zero must be aligned; misalignment can introduce **selection bias** and/or **immortal time bias**.
- **Conditioning on conception (pre-conception interventions)**: restricting to conceptions estimates a **direct effect on malformations** and is valid under either (i) treatment is not (directly or indirectly) associated with the probability of conception, or (ii) there are no unmeasured common causes of conception and outcome; otherwise there could be **collider stratification bias**. Lack of conception can be considered a **competing event** for any pregnancy outcome.
- **Conditioning on survival until the outcome (restriction to non-early-losses / right truncation)**: estimating the direct effect in the stratum of survivors (the **controlled direct effect**) requires that there be no uncontrolled common cause of the early loss and the malformation (no collider bias), or that treatment is not associated with losses.
- **Informative censoring**: when censoring (e.g., disenrollment, non-response) is informative, results can be biased; **inverse probability of censoring weighting** can help, assuming censoring can be predicted.
- **Confounding by indication**: addressed by **restriction** to those with the treatment indication (a transparent design-stage control) or by analytic-stage adjustment (matching, standardization, model adjustment).
- **Transportability**: baseline risks in RCT, registry or database study populations might differ from those in the general population of women using the drug of interest, but "the effect of interventions is expected to be more transportable across populations as the causal effects estimated are biological in nature", except when populations differ in the distribution of effect modifiers.
- The review stresses that whether violations of these assumptions "impact the results in a meaningful way will depend on the specific research question being addressed", and that "strong associations with unmeasured covariates are required to produce meaningful selection bias."

## Results

The substantive output is a **catalog of common practices → challenges → assumptions/solutions**, summarized in Table 1 and elaborated in Sections 3 and 4.

### What is the question? (estimand specification)

Because different clinical questions lead to different designs, the review argues one must "first … explicitly state what we are trying to estimate (i.e., the estimand)." A descriptive question (predicting prognosis) may be answered by descriptive quantification (e.g., "patients on insulin have an increased risk of having offspring with cardiac malformations"), but a "naïve assumption of causality can lead to inappropriate clinical guidance (e.g., discontinuing insulin in patients with diabetes is unlikely to reduce the risk of cardiac malformations)." An appropriate causal question is framed as risk under treatment "relative to if I had not used it", and — since counterfactuals are unobserved — as the average risk in a group of people like the patient who use the medication relative to an identical group who do not. This still needs a testable intervention in a well-defined population (whether the drug was initiated before or after conception; dose; duration; the alternative strategy), which TTE forces the investigator to make explicit.

### Eligibility, enrollment, and selection into the cohort (Sections 3.1–3.10)

- **3.1 Conditioning on pregnancy after treatment initiation** (registry + database): for pre-conception interventions, conception is a post-baseline event; conditioning on conception affects the estimand (estimates a "direct effect … not mediated through fertility/conception"). Causal interpretation requires that treatment is not associated with the probability of conception, **or** that there are no unmeasured common causes of conception and outcome. Because observational studies already adjust for factors associated with treatment and outcome, these assumptions are "likely quite reasonable even when the treatment affects conception."
- **3.2 Enrollment after outcome is known** (registry): registries should enroll prospectively (before knowledge of the outcome through screening or clinical diagnosis) to avoid the outcome affecting inclusion; otherwise, if treatment and outcome affect enrollment, **collider stratification bias** by conditioning on a common effect of exposure and outcome. Illustrated by the **North American Antiepileptic Drug (AED) Registry**, where women who enrolled later — especially after prenatal screening — were at higher risk of congenital malformations than those enrolling earlier. Solution: exclude from the primary analysis subjects who enroll after an ultrasound or **after 15 weeks of gestation**.
- **3.3 Conditioning on ongoing pregnancy at enrollment: left truncation** (registry): requiring an ongoing pregnancy left-truncates events (e.g., spontaneous abortion, SAB) occurring before enrollment; for pre-conception initiations effects on early SABs would be missed, for post-conception initiations immediate transient effects on SABs would be missed, and among enrollees the time between conception and enrollment is essentially **immortal** (women cannot enroll if the pregnancy is lost). SAB risk has a strong time trend; women enrolling after 20 weeks' gestation are no longer at risk. Solution: comparison groups in research on early pregnancy events should have a similar distribution of gestational age at enrollment and start of follow-up. In database studies (and the target trials they emulate) a pre-baseline enrollment period (typically 3 months to 1 year before conception for pre-conception initiations) is imposed to ensure comprehensive baseline-covariate capture and avoids this left truncation.
- **3.4 Conditioning on the end of pregnancy at enrollment** (database): databases often implicitly require enrollment through a minimum follow-up by identifying cohort members from end-of-pregnancy codes (live birth, stillbirth, termination, spontaneous abortion). If pregnancy outcomes affect remaining in the insurance system, this resembles the registry outcome-affects-selection problem. Solution: identify pregnancies at the first positive pregnancy test or first prenatal visit (independent of end-of-pregnancy markers) and censor at the outcome/end of the study period/end of enrollment/end of follow-up (e.g., 3 months after the end of pregnancy). The introduction of **Z-codes with ICD-10 in 2015 in the US** facilitates gestational-age timing of prenatal visits, though start-of-pregnancy indicator sensitivity/specificity may be low; the concern is "[m]ostly theoretical" because disenrollment during pregnancy is uncommon.
- **3.5 Conditioning on complete follow-up** (registry + database): requiring continuous enrollment throughout pregnancy preferentially selects, where people change insurance, **shorter pregnancies** (non-live births, which on average occur earlier than live births, and preterm births), overestimating the absolute risk of non-live births and risk differences for outcomes associated with shorter pregnancies (relative measures may be unaffected if insurance coverage is independent of exposure). Solutions: in databases, require enrollment for a fixed time following the start of pregnancy (e.g., 10 months), assuming that a pregnancy loss or preterm delivery does not affect insurance coverage, or for relative risks at least not differentially among comparison groups, within levels of baseline covariates; use inverse probability of censoring weights (assuming censoring is predictable); avoid preferential selection near study end by not including pregnancies with conception **less than 9 months** before the end of the study period. For childhood outcomes, continuous-enrollment requirements can substantially truncate the cohort, but studies of neurodevelopmental outcomes did not show evidence of differential retention in insurance programs.
- **3.6 Conditioning on survival until the outcome: right truncation** (registry + database): restricting to live births conditions on survival until the outcome can occur (early losses/premature end of pregnancy are competing events; lack of conception is an additional one for pre-conception initiations, as p. 900 and Figure 2 word it; p. 902 prints "conception"). For congenital malformations (Y) after at-conception initiation of A, how SABs (S1) are handled depends on the causal question, defining **three causal questions**: (i) **total effect** — outcome "fetuses with malformations" (Figure 2, Panel A); (ii) **composite outcome** — "early loss S1 or malformation Y" (Panel B, which assumes shared etiology or equal clinical relevance); (iii) **direct effect in the stratum of survivors** — outcome "malformations among fetuses", conditioning on survival, which "estimates the direct effect in the stratum of survivors (known as the **controlled direct effect**)", valid only if there is no uncontrolled common cause of the early loss and the malformation, or treatment is not associated with losses (Panels D, E; Panel C = collider stratification bias). In the first (total-effect) approach a treatment that increases abortion risk would reduce the risk of the outcome (fetus with malformation); in the composite approach a potential effect on malformations would be diluted by the more numerous abortions.
- **3.7 Conditioning on survival with the outcome until diagnosis** (registry + database): restriction to live births also conditions on survival *with* the outcome (fetal outcomes prevalent at birth), causing selection bias if pregnancy losses after outcome onset (S2 in Figure 4) are associated with both treatment and outcome (e.g., exposed malformations more severe → higher non-viable pregnancy risk, or exposed women more likely to terminate after a malformation diagnosis). "As long as the risk of terminations for malformations is non-differential with respect to the exposure, the selection would cancel out". Algebraic or probabilistic bias analyses can estimate a range of plausible impacts; studies have shown that, even when fetal malformations affect the probability of terminations and perinatal deaths, these selections are often non-differential and unlikely to bias relative risk estimates meaningfully.
- **3.8 Conditioning on access to infant records** (registry + database): infant-outcome analyses in databases are restricted to live births with linkable maternal-infant records; registries face potential selection when medical records are required and not all families release infant records. If restriction is differential by treatment, analyses must adjust for common causes of successful linkage/retrieval and the outcome and assume conditional exchangeability within levels of covariates.
- **3.9 Restriction based on indication: eligibility criteria affect confounding** (registry + database): most target trials randomize only patients with a treatment indication and clinical equipoise. Restriction is a transparent, effective design-stage way to prevent **confounding by indication**, but confounding can also be addressed analytically (matching, standardization, model adjustment). Example: evaluating teratogenicity of antidiabetic treatments, "restriction to patients with type 2 diabetes was essential to reduce confounding." Restriction may not be necessary when studying unintended benefits (e.g., metformin for cancer prevention) or safety outcomes (as opposed to effectiveness).
- **3.10 Selection of participants and generalizability** (registry + database): target-trial emulations tend to include populations closer to real clinical practice than conventional RCTs; but registries rely on volunteer participation (typically higher socioeconomic status), with sometimes a tradeoff between generalizability/diversity and validity (responses and retention decline with social-media enrollment of less-motivated individuals). Databases are population-based but may not represent a particular geography/population; still, biological causal effects are expected to be more transportable (e.g., "thalidomide is a teratogen for all pregnant populations").

### Treatment strategies (Sections 4.1–4.4)

Strategies must correspond to explicit causal questions and be initiated at baseline (time zero). "[I]nitiator"/"new user" does not mean never-treated; "initiation" means a change in therapeutic strategy (initiation, discontinuation, switching, adding, escalating dose, etc.). Observational analogs: for acute treatments, prescription-based information may be an **intent-to-treat** analog and patient-reported use a **per-protocol** analog (pharmacy dispensations mid-way); for long-term strategies that require consecutive prescriptions or dispensations, the first prescription/dispensation may be intent-to-treat and adherence to the expected sequence the per-protocol approach.

- **4.1 Pre-conception initiation: selection of prevalent users** (registry + database): classifying sustained treatments by presence around/after conception conditions on both conception and **prevalent use**, risking **selection bias** (reasons for discontinuation before conception may be associated with outcome) and **time-varying confounding** (confounders measured at conception may include time-varying characteristics affected by pre-conception treatment). Depletion of susceptibles is illustrated (Figure 5) with an antipsychotic/gestational-diabetes example: selecting prevalent users at conception (those who tolerated the drug and did not develop pre-gestational diabetes) can even yield an inverse association without informing any specific intervention directly. "In most scenarios, however, pre-conception effects of past treatment are not as strongly associated with pregnancy outcomes." One solution: control for factors associated with use at conception and not affected by prior treatment, assuming exchangeability within those covariate levels, although "there can still be selection consequential for the interpretation if for a particular pregnancy outcome, a depletion of those susceptible had already occurred" (p. 905); a target trial could avoid the adherence-driven selection by an intention-to-treat analysis classified on pre-conception baseline assignment, but the observational emulation that considers treatment at conception only identifies prevalent use.
- **4.2 Post-conception initiation: misalignment of time zero** (registry + database): since few interventions start exactly at conception, strategies may be identifiable only weeks later, risking looking into the future. **If time zero is placed at conception**, the time until treatment initiation is immortal (immortal time bias). **If time zero is placed at treatment initiation**, there is a selection of pregnancies surviving without the outcome until initiation (selection bias). The paper adds that the first problem "typically arises when the treatment is defined as 'at any time during a period' and the event can occur during this period", and in its vaccination example the second arises when the non-vaccinated get time zero at conception while the vaccinated start follow-up at vaccination (p. 906). Two solutions correspond to two causal questions: (a) immediate initiation staggered over gestation, with multiple starting points that can be handled by **sequential trial emulations** (e.g., vaccination at first prenatal visit vs. no vaccination during pregnancy — each gestational week is a separate time zero), or by matching on gestational age at initiation; (b) assignment at conception (or a fixed point such as week 26) with a **grace period**, handled by the **clone-censor-weighting approach** (clones censored when data stop being consistent with the assigned strategy; adjust for the potential selection bias from the post-time-zero censoring through weighting). If the outcome can only occur after the grace period, identification of the strategy by the period's end suffices and no cloning is needed.
- **4.3 Focus on biological effects and etiologically relevant periods** (registry + database): studies of drug effects in pregnancy often specify outcomes first (to target etiologically relevant windows — e.g., first trimester for teratogenicity, after 20 weeks for brain development), reversing the usual treatment-strategy-first organization. Comparing exposed vs. unexposed fetuses during the etiologically relevant period is intuitive for biology but does not explicitly evaluate whether the corresponding clinical action (e.g., switching antiseizure medication when planning pregnancy, or discontinuing valproate at conception) improves outcomes; the extrapolation "might often but not always be correct" (p. 907). Example: "maternal use of valproate during the first trimester is associated with a fivefold increased risk of malformations in the offspring; therefore, we infer that valproate is teratogenic". TTE reframes the causal question in terms of feasible interventions (e.g., "switching from valproate to lamotrigine at pregnancy recognition"), noting that discontinuing at conception or during the first weeks thereafter is implausible in real life because many pregnancies are unplanned and unrecognized until organogenesis is underway. If the etiologically relevant period (effect modification by timing of exposure) is unknown, the solution would be to emulate a **series of target trials** enrolling at different gestational ages and reporting results by week/month/trimester of initiation.
- **4.4 Use of non-user reference groups** (registry + database): non-user comparators risk residual confounding by indication severity. **Active reference groups** (women using another medication for the same condition) correspond to the clinically relevant "which medication is safer" question and facilitate confounding control, but can be hard to identify (widely used, definitive safety data) and reduce power. For these reasons, and because "limited power is not a conservative approach when evaluating safety," pregnancy safety studies often compare to unexposed pregnant women (answering safety vs. no pharmacological treatment), which might be reasonable when confounding by indication is of limited concern (e.g., safety outcomes unrelated to the indication). Since there is no placebo, using unexposed as reference assumes comparable surveillance, access to care, and other diagnosis-affecting factors — an assumption that can be made plausible by balancing on factors such as measured SES indicators and health care utilization at baseline.

### Conclusion

The review concludes that beyond the long-standing focus on confounding and misclassification, TTE emphasizes biases from **temporal misalignment** between eligibility fulfillment, treatment-strategy assignment, and start of follow-up — naturally aligned at time zero in an RCT but offering "multiple opportunities for misalignment in observational studies". Examining eligibility and treatment strategies "touched upon all other protocol components", illustrating that all these study aspects are "inherently intertwined." Even when deviations from the framework's prescripts are unavoidable given the natural history of pregnancy and the available data, the framework is "highly valuable as it forces us to think and be explicit about where the deviations occur and the assumptions we are making". "[M]ost deviations are a form of selection bias resulting from collider stratification", and "in most instances, it is reasonable to assume exchangeability between treatment groups within levels of covariates that are already being adjusted for, and strong associations with unmeasured covariates are required to produce meaningful selection bias"; implications can be informed by quantitative bias analyses.

**Funding**: "No funding was received for this work." **Conflict of interest**: "The authors declared no competing interests for this work."

## Figures

### Figure 1 (p. 897)
![Figure 1](../source-figures/huybrechts-2025-modern-evidence-generation-pregnancy/curated/fig-01-page-3.png)

*Figure 1. Challenges for pragmatic target trial emulation in pregnancy*

*Figure from Huybrechts et al. (2025), [original source](https://doi.org/10.1002/cpt.3598). © its authors or publisher; not covered by this repository's licence.*

### Figure 2 (p. 900)
![Figure 2](../source-figures/huybrechts-2025-modern-evidence-generation-pregnancy/curated/fig-02-page-6.png)

*Figure 2. Survival until the outcome. How to consider competing events depends on the causal question.*

*Figure from Huybrechts et al. (2025), [original source](https://doi.org/10.1002/cpt.3598). © its authors or publisher; not covered by this repository's licence.*

### Figure 3 (p. 903)
![Figure 3](../source-figures/huybrechts-2025-modern-evidence-generation-pregnancy/curated/fig-03-page-9.png)

*Figure 3. Tree diagram to help project how to handle early losses and terminations under different assumptions.*

*Figure from Huybrechts et al. (2025), [original source](https://doi.org/10.1002/cpt.3598). © its authors or publisher; not covered by this repository's licence.*

### Figure 4 (p. 903)
![Figure 4](../source-figures/huybrechts-2025-modern-evidence-generation-pregnancy/curated/fig-04-page-9.png)

*Figure 4. Survival with the outcome. Restriction to live birth when evaluating the effect of early pregnancy interventions on structural fetal malformations.*

*Figure from Huybrechts et al. (2025), [original source](https://doi.org/10.1002/cpt.3598). © its authors or publisher; not covered by this repository's licence.*

### Figure 5 (p. 905)
![Figure 5](../source-figures/huybrechts-2025-modern-evidence-generation-pregnancy/curated/fig-05-page-11.png)

*Figure 5. Prevalent users when comparing "exposed vs. unexposed" in the first trimester for treatments initiated pre-conception.*

*Figure from Huybrechts et al. (2025), [original source](https://doi.org/10.1002/cpt.3598). © its authors or publisher; not covered by this repository's licence.*

### Figure 6 (p. 906)
![Figure 6](../source-figures/huybrechts-2025-modern-evidence-generation-pregnancy/curated/fig-06-page-12.png)

*Figure 6. Immortal time bias when comparing "exposed vs. unexposed" at any time during a gestational age window during which treatments are initiated and outcomes can already accumulate.*

*Figure from Huybrechts et al. (2025), [original source](https://doi.org/10.1002/cpt.3598). © its authors or publisher; not covered by this repository's licence.*

<!-- The source contains: Figure 1 (roadmap — challenges for pragmatic target trial emulation in pregnancy, mapping protocol components to Sections 3.1–3.9 and 4.1–4.4); Figure 2 (Survival until the outcome — Panels A–E DAGs: A total effect incl. effect mediated through S1; B effect on composite outcome; C direct effect in one stratum with collider bias through covariates L; D like C assuming no association between A and competing event S1; E like C assuming exchangeability within levels of controlled covariates L); Figure 3 (tree diagram for handling early losses/terminations under different assumptions); Figure 4 (Survival with the outcome — restriction to live birth when evaluating the effect of early-pregnancy interventions on structural fetal malformations; S2 = live birth, whose probability the treatment may affect through terminations or stillbirths affected by malformations in the fetus); Figure 5 (prevalent users comparing exposed vs. unexposed in the first trimester for pre-conception-initiated treatments); Figure 6 (immortal time bias when comparing exposed vs. unexposed at any time in a gestational-age window during which treatments are initiated and outcomes can already accumulate); Table 1 (challenges arising from common practices, by section/registry/database). Numeric and label content transcribed into ## Results. -->

## Limitations

Author-stated caveats and scope limits (this review has no formal Limitations section; the following are the paper's own qualifications):

1. **Not a panacea** — "the target trial framework is not a panacea for the many challenges we encounter when evaluating a drug's safety or effectiveness in pregnancy"; it is a guiding tool to help avoid "self-inflicted" biases and to make unavoidable deviations explicit, and "[w]hether violations of these assumptions impact the results in a meaningful way will depend on the specific research question being addressed."
2. **Aspiring vs. realistic** — "While the target trial emulation framework is aspiring, the reality is that sometimes we have no choice but to deviate from its prescripts given the natural history of pregnancy and the characteristics of the real-world data sources we have available."
3. **Iterative, data-constrained specification** — the target trial one *would like* to emulate is not necessarily the one that can *realistically* be emulated given available data.
4. **Scope** — the review focuses primarily on study-design elements (causal question, eligibility criteria, treatment strategies); other protocol components are touched upon in examining these. Guidance is framed for drug effects but stated to apply more broadly to any clinical or behavioral intervention that may influence the course and outcome of pregnancy.
5. **Residual/unmeasured bias** — deviations (mostly selection bias from collider stratification) require assumptions about exchangeability within levels of covariates that are already being adjusted for, which the review finds reasonable in most instances; the implications can be informed by quantitative bias analyses.

## Connections

- [src-hernandez-diaz-2022-emulating-target-trial-pregnancy](src-hernandez-diaz-2022-emulating-target-trial-pregnancy.md) (grounds) — the authors' own TTE "blueprint" for interventions initiated during pregnancy (cited as ref 25; COVID-19 vaccination example), the methodological foundation this review elaborates
- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) — the big-data TTE framework and 7-component protocol
- [src-hernan-2020-what-if-ch22-target-trial-emulation](src-hernan-2020-what-if-ch22-target-trial-emulation.md) — textbook treatment of target trial emulation
- [src-chiodo-2023-tte-perinatal-pharmacoepidemiology](src-chiodo-2023-tte-perinatal-pharmacoepidemiology.md) — closely parallel review of TTE challenges in perinatal pharmacoepidemiology (same field, overlapping bias taxonomy)
- [src-caniglia-2023-sequence-target-trials-immortal-time](src-caniglia-2023-sequence-target-trials-immortal-time.md) — sequence-of-target-trials application (antibiotic initiation / preterm delivery) exemplifying the sequential-trial-emulation solution to immortal time bias (in this batch)
- [src-chiu-2024-metformin-first-trimester-nonlive-birth](src-chiu-2024-metformin-first-trimester-nonlive-birth.md) — TTE of metformin use in the first trimester and the risk for nonlive birth and congenital malformations; the type-2-diabetes-restriction / confounding-by-indication example (cited as ref 32) (in this batch)
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) — structural (collider-stratification) account of selection bias, the mechanism behind most of the deviations in the review
- [src-hernan-2020-what-if-ch23-causal-mediation](src-hernan-2020-what-if-ch23-causal-mediation.md) — direct vs total effects / controlled direct effect, invoked for restriction to survivors
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — exchangeability within levels of covariates that are already being adjusted for, which the review finds reasonable to assume in most instances
- [consistency](../assumptions/consistency.md) (assumes) — well-defined interventions under the emulated treatment strategies
- [positivity](../assumptions/positivity.md) (assumes) — treatment strategies must exist in the real world to be emulable
- [ip-weighting](../methods/ip-weighting.md) (uses) — inverse probability of censoring weighting for informative censoring, and clone-censor-weighting for grace-period strategies
- [vague-intervention](../pitfalls/vague-intervention.md) (contradicts) — the review's insistence on well-defined, feasible interventions counters designs organized around etiologic windows rather than treatment strategies
- Sibling source (in this batch): [src-yland-2024-metformin-pregnancy-pregestational-t2dm](src-yland-2024-metformin-pregnancy-pregestational-t2dm.md) — perinatal outcomes with metformin in pregestational type 2 diabetes (cited as ref 34)
- Sibling source (in this batch): [src-latour-2026-healthy-live-births-censoring-competing-events](src-latour-2026-healthy-live-births-censoring-competing-events.md) — healthy live births handled as censoring versus competing events
- Sibling source (in this batch): [src-hernan-2025-target-trial-framework-why-when](src-hernan-2025-target-trial-framework-why-when.md) — general TTE framework (why/when)
- Sibling source (in this batch): [src-acton-2023-core-concepts-pharmacoepidemiology-biases](src-acton-2023-core-concepts-pharmacoepidemiology-biases.md) — core pharmacoepidemiology biases (immortal time, prevalent user, confounding by indication)
- Pitfall: [immortal-time-bias](../pitfalls/immortal-time-bias.md) (signalled-by) — misalignment of time zero and treatment initiation across gestational windows
- Pitfall: [collider-stratification-bias](../pitfalls/collider-stratification-bias.md) (signalled-by) — conditioning on conception, live birth, or enrollment as possible common effects
- Pitfall: [prevalent-user-bias](../pitfalls/prevalent-user-bias.md) (signalled-by) — classifying sustained treatments by prevalent use at conception (depletion of susceptibles)
- Pitfall (page not yet created): confounding-by-indication (signalled-by) — disease severity/indication driving both treatment and outcome
- Estimand: [controlled-direct-effect](../estimands/controlled-direct-effect.md) (operationalized-by) — restriction to survivors (non-early-losses) estimating the direct effect in the stratum of survivors
- Estimand: [intention-to-treat](../estimands/intention-to-treat.md) (uses) — the ITT analysis of a target trial as a selection-bias mitigation, and its observational analog
- Estimand: [per-protocol](../estimands/per-protocol.md) (uses) — the per-protocol observational analog (adherence to the assigned strategy)

## Common confusions

Per CLAUDE.md Disambiguation Dictionary (Tier 1 Q4 mandatory):

- **Confounding vs Selection bias** — The review structurally separates the two: it argues "most deviations are a form of selection bias resulting from collider stratification" (conditioning on conception, live birth, enrollment, or complete follow-up — possible common effects of exposure and outcome, or of their causes), which is distinct from **confounding by indication** (disease severity a shared cause of treatment and outcome, handled by restriction/adjustment) and from **immortal time bias**. Different mechanisms, different remedies.
- **NDE vs CDE (controlled direct effect)** — Restriction to non-early-losses "estimates the direct effect in the stratum of survivors (known as the controlled direct effect)"; the review contrasts this with the **total effect** (outcome "fetuses with malformations", no conditioning on survival) and an **effect on a composite outcome**. On this page's reading this maps to the NDE-vs-CDE distinction — the CDE fixes the mediating/competing-event status at a level for everyone, answering a different question than a total or natural effect.
- **ITT vs Per-protocol** — The review gives observational analogs, as what "might be considered" one or the other (p. 905): prescription-based classification / first prescription as the **intent-to-treat** analog, and patient-reported use / adherence to the expected sequence as the **per-protocol** analog (pharmacy dispensations "mid-way"). ITT preserves baseline assignment (in a target trial, a selection-bias mitigation); per-protocol, for long-term strategies, targets adherence to the expected sequence, and per-protocol estimates based on those who remain on treatment at conception are invalidated if initiators stop before conception for reasons potentially associated with the pregnancy outcome (p. 905).
- **Conditional exchangeability vs No unmeasured confounding** — The review uses "exchangeability … within levels of covariates" between treatment groups, and "no unmeasured common causes" of conception and malformations; on this page's reading the first is the requirement for the treatment comparison, the second one of the two alternative conditions for conditioning on conception (p. 900; the other is that treatment is not associated with the probability of conception).

## Quotes

> "the target trial framework is not a panacea for the many challenges we encounter when evaluating a drug's safety or effectiveness in pregnancy. Rather, it is a useful tool to 'guide' us through the study design, to help avoid 'self-inflicted' biases, and to identify unavoidable deviations from the optimal protocol. Making these deviations explicit elucidates the assumptions we make when drawing causal conclusions." (p. 896)

> "A core guiding principle is that the selection into the cohort must be independent of post-baseline events since these cannot be applied at the time of randomization into the hypothetical target trial." (p. 897)

> "one conditions on survival until the outcome can occur (i.e., restriction to non-early-losses) and estimates the direct effect in the stratum of survivors (known as the controlled direct effect)." (p. 902)

> "With 'initiation' we refer to a change in therapeutic strategy: it can be initiation, discontinuation, switching, adding, escalating dose, etc." (p. 904)

> "maternal use of valproate during the first trimester is associated with a fivefold increased risk of malformations in the offspring; therefore, we infer that valproate is teratogenic for the fetus ergo it should be avoided in the mother when planning or upon recognition of a pregnancy." (p. 907)

> "As we have illustrated, most deviations are a form of selection bias resulting from collider stratification. Fortunately, in most instances, it is reasonable to assume exchangeability between treatment groups within levels of covariates that are already being adjusted for, and strong associations with unmeasured covariates are required to produce meaningful selection bias." (p. 908)

## Open Questions

1. When conditioning on conception or live birth, how large in practice are the collider-stratification biases if, as the review argues, it is "in most instances" reasonable to assume exchangeability within levels of the covariates already adjusted for, and for which drug-outcome pairs do the "strong associations with unmeasured covariates" required for meaningful bias actually occur?
2. For post-conception grace-period strategies, how do the **clone-censor-weighting** and **sequential-trial-emulation** solutions compare quantitatively for the same question (bias, variance, interpretability of the resulting estimand)?
3. How should competing-events estimand choices (total effect vs composite vs controlled direct effect) be pre-specified and reported so that clinical readers interpret pregnancy-outcome results correctly?
4. When the etiologically relevant window is unknown, what is the practical cost (power, multiplicity) of the recommended "series of target trials" reporting results by week/month/trimester of initiation?
5. How well do first-positive-pregnancy-test / first-prenatal-visit anchors (aided by ICD-10 Z-codes since 2015) perform for start-of-pregnancy identification across databases with differing sensitivity/specificity?

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->


