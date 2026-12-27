---
title: "Interpreting the results of intention-to-treat, per-protocol, and as-treated analyses of clinical trials"
type: source
tags:
  - ITT
  - RCT
  - per-protocol
  - as-treated
  - nonadherence
  - selection-bias
  - confounding
  - estimand
  - clinical-trials
  - CABANA
  - randomization
created: 2026-07-19
last_updated: 2026-07-19
status: cross-verified
sources:
  - smith2021interpretingresultsintentiontotreat
citation_key: smith2021interpretingresultsintentiontotreat
study_design: commentary
estimand: [ITT, per-protocol]
doi: 10.1001/jama.2021.2825
pmid: 34342631
audit_scope: facts-only
audited_on: 2026-07-19
audited_by: CI-wiki-audit-v0.1
cross_model_verified_by: codex(gpt-5.3-codex)
cross_model_verified_on: 2026-07-19
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-07-19 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1001/jama.2021.2825](https://doi.org/10.1001/jama.2021.2825) · [PubMed 34342631](https://pubmed.ncbi.nlm.nih.gov/34342631/)

# Interpreting the results of intention-to-treat, per-protocol, and as-treated analyses of clinical trials

## TL;DR

A JAMA *Guide to Statistics and Methods* piece explaining how **intention-to-treat (ITT)**, **per-protocol (PP)**, and **as-treated (AT)** analyses of a randomized clinical trial (RCT) differ in the patient population and treatment assignment they use, and therefore in what treatment effect they estimate. ITT estimates the effect of *assigning* treatment (preserving randomization); PP and AT estimate the effect of *receiving* treatment but sacrifice randomization's protection against confounding, so they must adjust for adherence-related confounders using non-randomized-study methods under an untestable no-unmeasured-confounding assumption. The trade-off is illustrated with the CABANA trial of catheter ablation versus drug therapy for atrial fibrillation, where the three approaches gave progressively larger apparent benefits of ablation (ITT hazard ratio [HR] 0.86, PP 0.74, AT 0.67).

## Background

Nonadherence in an RCT occurs when participants do not follow the randomly assigned treatment protocol — for example, not taking trial medications, crossing over to the other intervention, or accessing treatment outside the trial; nonadherence can also occur when the clinician is unable to complete the assigned therapy (e.g., a surgical procedure) as intended. The piece is motivated by the **CABANA trial** (Packer et al., their ref 1; JAMA 2019;321(13):1261–1274), which was difficult to interpret because of nonadherence with substantial crossover between groups: patients with atrial fibrillation were randomized to undergo catheter ablation or to receive conventional medical (drug) therapy, but of the 1108 randomized to ablation, 102 (9%) did not receive the procedure, and of the 1096 randomized to drug therapy, 301 (27%) underwent ablation during follow-up. Because ITT, PP, and AT approaches differ in how the included patient population and treatment assignments are defined, they carry important — and different — implications for interpreting treatment effects.

## Methods

The piece contrasts three analysis approaches (adapting the source template's Methods section to a methods-explainer rather than a study protocol):

- **Intention-to-treat (ITT)** — the most commonly used approach for the primary analysis of RCTs. It measures the effect of *assigning* patients to treatment, which includes differences in individuals' adherence. All randomized patients are included, analyzed according to the groups to which they were initially randomly assigned.
- **Per-protocol (PP)** — estimates the effect of *receiving* a treatment. It analyzes only data from participants who follow the protocol, excluding their data after they become nonadherent.
- **As-treated (AT)** — considers the treatment actually received by the participant, without regard to adherence to their randomization assignment.

Because AT and PP analyses give up the elimination of systematic bias in treatment assignment that randomization provides, they must apply the statistical methods used in non-randomized studies to account for differences among patients and mitigate confounding.

**How CABANA was analyzed by each approach:**

- **PP analysis** — patients in the medical-therapy group who underwent ablation had their follow-up results included in the medical-therapy group up to the time they underwent ablation; the ablation group included patients initially randomized to ablation who underwent an ablation within 6 months.
- **AT analysis** — used a Cox model with catheter ablation included as a time-dependent covariate, using all data and updating treatment status as patients received ablation, regardless of the group to which they were assigned.
- Both the AT and PP analyses used Cox regression with a set of prespecified baseline characteristics included as covariates to adjust for potential bias due to nonadherence.

## Identification

The approaches differ in the identifying assumptions they rely on:

- **ITT** leans on randomization: on average it balances baseline characteristics across groups, so the effect of *assignment* is identified without needing to model adherence.
- **PP and AT** lose that balance, because patients who are and are not adherent with the randomized treatment may differ in important characteristics that also influence their outcomes. In principle, the patient characteristics associated with the decision to adhere (or to pursue alternative treatments) *and* with the outcome must be measured and accounted for in AT or PP analyses. However, the paper stresses that **the assumption that these characteristics can be quantified is untestable**, which limits the ability to draw firm conclusions about treatment effects from PP or AT analyses. Selection bias and confounding arise if more-adherent patients differ in outcome-relevant ways from less-adherent patients; when comparing medical and procedure-based treatments (as in CABANA), patients who can undergo a procedure may have different prognoses from those who cannot.

## Results

CABANA's primary composite outcome was death, disabling stroke, serious bleeding, or cardiac arrest. The three approaches gave progressively larger apparent benefits of ablation (all hazard ratios for ablation vs drug therapy, verbatim from the source):

| Approach | Hazard ratio (95% CI) | Source's characterization |
|---|---|---|
| **Intention-to-treat (ITT)** | **0.86 (0.65–1.15)** | "no meaningful differences between trial groups"; being randomized to ablation "did not significantly reduce" the primary composite outcome vs drug therapy (CI includes 1) |
| **Per-protocol (PP)** | **0.74 (0.54–1.01)** | "a potentially larger, but still not statistically significant, effect of catheter ablation" (CI includes 1) |
| **As-treated (AT)** | **0.67 (0.50–0.89)** | "the resulting estimate of benefit of undergoing ablation reached statistical significance" (CI excludes 1) |

The paper's own interpretation: taken together, the ITT, PP, and AT results suggest a *possible* beneficial effect of ablation when patients are able to undergo the procedure. The effect estimated from PP or AT is frequently larger than the ITT-based estimate, particularly when adherence to treatment is associated with larger treatment effects.

<!-- no figures extracted; this source is a text-only 2-page JAMA Guide to Statistics and Methods commentary (0 figures, 0 tables in the source; Docling skipped per ingest Step 10.0). -->
## Limitations

The piece sets out the limitations of each approach (preserved with explicit paraphrase):

- **ITT** — effect estimates depend on the amount of adherence to randomized treatment and may not generalize to settings where adherence behavior differs from that observed in the study. Because it is generally not possible to know at treatment initiation whether a patient will adhere, individual-patient treatment outcomes cannot necessarily be predicted from an ITT-based analysis.
- **PP and AT** — the beneficial effects of the between-group balance created by randomization are lost, so results should be interpreted with caution because confounding bias can be introduced without randomization. The requirement that adherence-and-outcome-related characteristics be measured and accounted for rests on an untestable assumption; the paper's worked caution is that if some patients discontinue treatment because they find it ineffective, comparing their outcomes with those of patients who continue (without addressing the reasons for discontinuation) may make the treatment appear more effective than it truly is.
- **Deviations from strict ITT** — the paper notes that many RCTs analyzing patients by randomized group do not strictly follow the ITT principle (e.g., limiting analyses to patients who received a first dose, or only analyzing patients who completed follow-up); such modifications have the potential to introduce selection bias.
- The paper adds that future CABANA analyses considering postrandomization factors (drug adverse-effect profiles, recurrent atrial-fibrillation episodes) that might have influenced treatment decisions may provide additional insight; it gives two directional confounding scenarios — if patients unable to undergo ablation had worse health status, results could be biased to favor ablation (healthier patients get the procedure); conversely, if medical-therapy patients with severe symptoms sought ablation, this could make ablation appear less effective in a PP or AT analysis.

## Connections

- [itt-vs-per-protocol](../comparisons/itt-vs-per-protocol.md) — the central contrast this page elaborates; ITT (effect of assignment) vs per-protocol (effect of receiving/adhering to treatment).
- [selection-bias](../concepts/selection-bias.md) — PP/AT reintroduce selection bias when adherence is associated with outcome-relevant characteristics.
- [confounding](../concepts/confounding.md) — losing randomization's balance means PP/AT must adjust for confounding using non-randomized-study methods.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — the (untestable) requirement that all adherence-and-outcome-related characteristics are measured and adjusted for is the no-unmeasured-confounding / conditional-exchangeability condition for a valid PP or AT effect.
- [src-maringe-2020-trial-emulation-immortal-time-bias](src-maringe-2020-trial-emulation-immortal-time-bias.md) — an observational per-protocol effect estimated by target-trial emulation; the same ITT-vs-per-protocol distinction, in observational rather than RCT data.
- [src-caniglia-2023-sequence-target-trials-immortal-time](src-caniglia-2023-sequence-target-trials-immortal-time.md) — a target-trial emulation targeting an ITT (assignment) estimand.
- [src-lin-2026-clone-censor-weight-hpv-vaccination](src-lin-2026-clone-censor-weight-hpv-vaccination.md) — clone-censor-weight estimation of a per-protocol effect in observational data.

## Common confusions

- **[itt-vs-per-protocol](../comparisons/itt-vs-per-protocol.md)** (Disambiguation: *ITT vs Per-protocol*) — this piece is the canonical RCT-side statement of the distinction: **ITT** estimates the effect of *being assigned* to treatment (includes real-world nonadherence, preserves randomization), whereas **per-protocol** estimates the effect of *receiving/adhering to* treatment (targets the "undiluted" effect but must adjust for post-randomization confounding). The PP/AT effect is frequently *larger* than the ITT effect when adherence is associated with larger treatment effects.
- **Per-protocol (PP) vs as-treated (AT)** — both aim at the effect of *receiving* treatment but define it differently: PP restricts to protocol-adherent follow-up (excluding a participant's data after nonadherence), while AT classifies participants by the treatment *actually received* regardless of randomized assignment. AT is an analysis *approach* (here, a Cox model with treatment as a time-dependent covariate), not a distinct estimand enum value; both PP and AT require modelling post-randomization confounding.
- **Confounding vs selection bias** (Disambiguation: *Confounding vs Selection bias*) — the paper attributes the bias in PP/AT to *both* confounding (adherent vs non-adherent patients differ on prognostic characteristics) and selection (restricting/reclassifying by post-randomization behavior), distinct from the clean randomized comparison ITT preserves.

## Quotes

> The ITT principle is the most commonly used approach for the primary analysis of RCTs. It measures the effect of assigning patients to treatment, which includes differences in individuals’ adherence. (pp. 433–434)

> As-treated and PP analyses are not simple to interpret because of the potential loss of an important benefit of randomization: the elimination of systematic bias in treatment assignment. (pp. 433–434)

> the assumption that these characteristics can be quantified is untestable, resulting in an inability to draw firm conclusions about treatment effects from PP or AT analyses. (pp. 433–434)

> The treatment effect estimated from PP or AT analyses is frequently larger than the effect size estimated from the ITT-based approach, particularly when adherence to treatment is associated with larger treatment effects. (pp. 433–434)

## Open Questions

- How should postrandomization factors (drug adverse-effect profiles, recurrent atrial-fibrillation episodes) be incorporated to sharpen the per-protocol/as-treated interpretation of CABANA? The paper flags these as directions for future analysis but does not resolve them.
- The paper asserts that the confounder-measurement assumption underlying PP/AT is untestable — what modern estimators (e.g., inverse-probability weighting, g-methods, or target-trial emulation of the per-protocol effect) best operationalize a defensible per-protocol analysis when that assumption is only approximately met? (Its refs to Hernán & Hernández-Díaz 2012 and Hernán & Robins 2017 point toward this literature.)

## Personal Notes

<!-- User reflection zone. Per Convention 7 (Dual-track), AI does not read or write substantive content here. -->

