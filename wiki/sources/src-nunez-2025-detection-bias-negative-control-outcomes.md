---
title: "Detection bias and the role of negative control outcomes"
type: source
tags:
  - detection-bias
  - negative-control-outcomes
  - measurement-bias
  - ascertainment
  - DAG
  - TTE
  - pragmatic-trial
  - observational
  - bias-structures
  - causal-inference
created: 2026-06-16
last_updated: 2026-12-28
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-16
audited_by: opus-confirming-ci-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources:
  - nunez2025detectionbiasrole
citation_key: nunez2025detectionbiasrole
study_design: methods-paper
doi: 10.1136/bmjmed-2025-001336
paradigm: hybrid
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-28, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1136/bmjmed-2025-001336](https://doi.org/10.1136/bmjmed-2025-001336)

# Detection bias and the role of negative control outcomes

**Núñez I, Matthews AA.** *BMJ Medicine.* 2025;4:e001336. doi:10.1136/bmjmed-2025-001336 (open access, CC BY 4.0; article type: Research Methods and Reporting)

## TL;DR

Unblinded (open-label) treatment assignment — intrinsic to **pragmatic randomised trials** and the **observational target-trial emulations** that mimic them — can cause **detection bias**: systematic differences in *how outcomes are determined* between treatment groups, because patients, clinicians, or investigators who know the assigned treatment change their care-seeking, monitoring, and ascertainment behaviour. The paper gives a **structural (DAG) definition**: treatment $`A`$ affects the *true* outcome $`Y`$, but also the *ascertained* outcome $`Y^*`$ through **unmeasured determinants of detection $`U_Y`$** (e.g., healthcare-seeking behaviour, clinician follow-up), so $`U_Y`$ is a **mediator** of $`A`$'s effect on $`Y^*`$ and the estimated effect on $`Y^*`$ mixes the true effect with the ascertainment effect. It then explains how **negative control outcomes (NCOs)** can detect this bias — an NCO is an outcome the treatment cannot plausibly affect, so any treatment–NCO association signals bias — but with a **critical condition specific to detection bias**: the NCO must **share the same unmeasured determinants of ascertainment ($`U_{YW}`$)** as the outcome of interest, otherwise a null NCO association does *not* rule out detection bias. All outcomes **except all-cause mortality** are susceptible to some degree.

## Background

Pragmatic randomised trials and observational analyses that emulate them (target trial emulations) are increasingly used to assess treatment effectiveness and safety. A core feature of both — regardless of randomisation — is **unblinded (open-label) treatment assignment**: one motivation for not blinding pragmatic trials is that the evidence reflects real-world conditions where patients and clinicians know the treatment, some interventions (lifestyle, surgical) might not be amenable to blinding, and observational analyses cannot be blinded by definition. When investigators, patients, or treating clinicians know which treatment is assigned, that knowledge can bias outcome determination — **detection bias**. The paper notes this bias has been acknowledged but **little guidance exists** on approaches to gauge the extent of the problem; it revisits the definition, gives published examples, and explains why and how negative control outcomes assess it.

## Methods

### Structural definition of detection bias

**Detection bias arises from systematic differences in determining outcomes between study groups, influenced by knowing which treatment is assigned.** Patients aware of their treatment may seek more frequent care; clinicians may monitor patients more closely, extend follow-up, or ask more probing questions. The paper stresses detection bias is **more often the result of an expected and appropriate change in behaviour** by providers/patients responding to a known treatment — contrasting it with **performance bias**, where the *quality of care* differs between arms (possibly from bad or unethical practice; e.g., in the per-protocol analysis of an unblinded trial where providers are stakeholders favouring an arm).

The structural account (Figure 1, a directed acyclic graph) sets up the aim of estimating the effect of an assigned treatment $`A`$ on the outcome $`Y`$, while the data provide only a **measured/ascertained outcome $`Y^*`$**. Assuming (for illustration) an open-label randomised trial with no common causes of $`A`$ and $`Y`$ (no confounding), if there exist **unmeasured determinants of the measured outcome, $`U_Y`$** (e.g., propensity to seek healthcare), that are affected by treatment, then the estimated effect of treatment on $`Y^*`$ **combines $`A`$'s effect on the true outcome $`Y`$ with $`A`$'s effect on ascertainment**. Thus $`U_Y`$ is a **mediator** of the effect of the intervention on the measured outcome $`Y^*`$.

### Which outcomes are susceptible

All outcomes **except all-cause mortality** can be influenced by detection bias to some degree. In the authors' proposed ordering, susceptibility increases as outcomes become less severe, more asymptomatic, and more subjective (Table 1, § Results). The **method of outcome collection** also matters: questionnaires and investigator telephone calls are prone to recall/probing effects (easily modified by knowing the treatment, since collected within the study), whereas outcomes from **routine data sources** (electronic health records, registers) are less likely to be influenced by study participation — differential recording there requires the patient or provider to *actively* change behaviour as a consequence of the assigned treatment.

## Identification

The paper's "identification" content is the **condition under which a negative control outcome validly detects detection bias**.

A **negative control outcome (NCO)** is an outcome on which the treatment under study has no plausible effect, or the effect is known to be null; hence any treatment–NCO association in the data **must be a consequence of bias**. But NCOs are **generally not bias-specific** — any association must be interpreted carefully in context (e.g., residual confounding is a competing explanation in observational studies; it would also threaten the **per-protocol** effect, but not the **intention-to-treat** effect in a randomised trial).

To assess **detection bias specifically**, the NCO must **share the same unmeasured determinants of ascertainment ($`U_{YW}`$)** as the outcome of interest. Figure 3 formalises three cases:
- **(A) Appropriate** — the ascertained outcome $`Y^*`$ and ascertained NCO $`W^*`$ are both affected by the **same** determinants of detection $`U_{YW}`$. Because $`A`$ does not affect $`W`$ other than through $`U_{YW}`$, any observed $`A`$–$`W^*`$ association is expected to be due to $`U_{YW}`$; if $`A`$ is associated with $`Y^*`$ but **not** with $`W^*`$, then $`U_{YW}`$ is negligible.
- **(B) Suboptimal** — $`W^*`$ shares **some but not all** determinants with $`Y^*`$; the unshared determinants ($`U_W`$) may make $`W^*`$ ineffective, so the bias is only **incompletely** accounted for.
- **(C) Incorrect** — $`Y^*`$ and $`W^*`$ share **no** determinants of detection, so no path exists from $`A`$ to $`W^*`$; the NCO provides no information about detection bias and any result is misleading.

Ideally the NCO should align with the main outcome on symptomatology, diagnostic work-up, severity, and other determinants of detection.

## Results

This is a methods/guidance paper; its "results" are the framework's outputs — a susceptibility taxonomy, worked examples, and selection guidance.

### Table 1 — outcomes by perceived likelihood of detection bias (verbatim)

| Likelihood of having detection bias | Type of outcome | Examples |
|---|---|---|
| Least likely | All cause mortality | — |
| | Cause specific mortality | Death from myocardial infarction, stroke, or pneumonia |
| | Severely symptomatic life threatening outcome | Major stroke, myocardial infarction, major bleeding, or major traumatic fractures |
| | Severely symptomatic non-life threatening outcome | Non-major bleeding, hallucinations, or minor traumatic fractures |
| | Asymptomatic outcome | Cholesterol levels, early chronic kidney disease, early type 2 diabetes, or most instances of hypertension |
| | Symptomatic non-life threatening outcome | Constipation, skin rash, or uncontrolled type 2 diabetes |
| Most likely | Subjective outcomes reported by patient | Anxiety, headache, fatigue, or mild non-specific pain |

(*Note: the example "asymptomatic" vs "symptomatic non-life-threatening" rows sit in the published source order shown above, which is a perceived-likelihood gradient rather than a strict monotone severity ranking; transcribed verbatim from Table 1 against the rendered PDF.*)

### Three published examples of detection bias (Figure 2)

- **(A) Surgical masks and respiratory infection** — a pragmatic trial of wearing surgical masks in public to reduce respiratory infection (Solberg et al. 2024, *BMJ*); participants were randomised to mask use, the outcome was a symptom questionnaire at 14 days, and investigators were blinded but participants were not. Wearing a mask likely affected healthcare-seeking behaviour and symptom reporting (e.g., those assigned to masks could be less likely to attribute non-specific symptoms to a respiratory infection because they felt more protected), which could partly explain the lower reported odds of respiratory symptoms — particularly as the largest benefit was in the subgroup who at baseline believed masks were beneficial.
- **(B) Statins and diabetes** — an observational target-trial emulation estimated an increased diabetes risk among statin initiators (Danaei et al. 2013). Statin initiators may have sought care more (attributing new symptoms to the drug) or received more monitoring appointments, increasing diabetes-screening opportunities, so the diabetes-diagnosis likelihood could be artificially higher.
- **(C) Stopping mineralocorticoid receptor antagonists (MRAs) and hyperkalaemia** — a target-trial emulation of stopping versus continuing MRAs in chronic kidney disease with hyperkalaemia (Trevisan et al. 2021). Because eligibility required hyperkalaemia (possibly MRA-induced) and hyperkalaemia is asymptomatic unless extreme, continued MRA users would undergo more routine testing → more testing → higher probability of detecting recurrent hyperkalaemia even absent a true difference.

### Selecting an NCO to assess detection bias

The NCO must be **determined comparably** with the outcome of interest; being at the **same level in Table 1** increases the chance of sharing determinants of ascertainment. Worked guidance:
- **Major stroke** (symptomatic, life-threatening) → **major traumatic fractures** as NCO, if the treatment has no plausible effect on fractures (both need immediate hospital care, similar reporting/recording likelihood); a null treatment–fracture association suggests detection bias is likely absent or negligible.
- For the **statins–diabetes** study, investigators used **peptic ulcers** (generally a symptom-based diagnosis) — likely appropriate for *symptomatic* diabetes but **suboptimal** for *asymptomatic* (screening-detected) diabetes (Figure 3B); only partially effective if all diabetes diagnoses are included.
- For the **MRA–hyperkalaemia** study, **bone fractures** were used — but hyperkalaemia is asymptomatic/blood-measured whereas fractures are generally symptomatic and often require emergency care, so they do not share determinants (Figure 3C); a better NCO might be **another laboratory value** (e.g., cholesterol or liver function tests) that MRAs do not plausibly affect but that would likely also be tested in MRA users.
- **Symptomatic covid-19** (e.g., evaluating covid-19 vaccines) → **symptomatic influenza/other respiratory infection** (overlapping symptoms and coinciding diagnostic pathways); hypertension would likely be a poor NCO (different determinants of testing).
- **Alternative**: use the **main outcome itself, measured during a period of no plausible effect** (e.g., covid-19 in the two weeks after vaccination, before antibodies form) — the advantage is that the determinants of detection are *known* to be the same.

An NCO must be **reasonably frequent** (low precision complicates interpretation); no formal frequency threshold exists — a subject-matter judgment call. A prespecified NCO analysis should still be performed, acknowledging low precision as a limitation. Figure 4 gives a decision flowchart for assessing detection bias with NCOs.

## Figures

### Figure 1 (page 2) — structure of detection bias
![Figure 1](../source-figures/nunez-2025-detection-bias-negative-control-outcomes/curated/fig-01-page-2.png)

_Detection bias. The treatment, A, directly affects the true outcome, Y, but also the ascertained outcome (Y*), through unmeasured determinants of detection (UY). Here, UY represents sources of detection bias such as an individual's healthcare seeking behaviour and the follow-up established by a clinician for that individual._ (DAG: $`A\to Y`$; $`A\to U_Y\to Y^*`$; $`Y\to Y^*`$.) Source: Núñez & Matthews (2025), p.2.

*Figure from Núñez and Matthews (2025), [original source](https://doi.org/10.1136/bmjmed-2025-001336). Reproduced under CC BY 4.0.*

### Figure 2 (page 3) — three published examples
![Figure 2](../source-figures/nunez-2025-detection-bias-negative-control-outcomes/curated/fig-02-page-3.png)

*Published examples likely having detection bias. (A) Surgical masks and respiratory infection. (B) Statins and diabetes. (C) Stopping treatment with mineralocorticoid receptor antagonists and hyperkalaemia. Common causes of treatment and outcome are omitted in the observational studies to avoid clutter.* Source: Núñez & Matthews (2025), p.3.

*Figure from Núñez and Matthews (2025), [original source](https://doi.org/10.1136/bmjmed-2025-001336). Reproduced under CC BY 4.0.*

### Figure 3 (page 4) — NCO selection for detection bias
![Figure 3](../source-figures/nunez-2025-detection-bias-negative-control-outcomes/curated/fig-03-page-4.png)

*Negative control outcomes for detection bias. (A) Example of the use of an appropriate negative control outcome. The ascertained outcome, Y*, and the ascertained negative control outcome, W*, are both affected by the same determinants of detection (UYW). Given that treatment A does not affect the negative control outcome, W, other than through UYW, any observed association is expected to be due to UYW. If an association is observed between A and Y* but not between A and W*, then UYW is negligible. (B, C) Examples of where a suboptimal negative control outcome was selected. (B) W* shares some but not all determinants of detection with Y*. Depending on the context, the determinants of detection that are not shared (UW) might make W* ineffective as a negative control outcome. (C) Y* and W* do not share determinants of detection, and consequently no path exists from A to W*. Thus the negative control outcome does not provide information about the possibility of detection bias, and any result will only be misleading.* Source: Núñez & Matthews (2025), p.4.

*Figure from Núñez and Matthews (2025), [original source](https://doi.org/10.1136/bmjmed-2025-001336). Reproduced under CC BY 4.0.*

### Figure 4 (page 5) — assessment flowchart
![Figure 4](../source-figures/nunez-2025-detection-bias-negative-control-outcomes/curated/fig-04-page-5.png)

*Considerations when assessing the presence of detection bias with negative control outcomes.* (Decision flowchart: concern for detection bias → select NCO with similar determinants of ascertainment → if unavailable, state detection-bias possibility as a limitation; if additional concern for confounding, consider the NCO's confounding structure; perform the same analytic procedures as the main analysis → null estimate = negligible concern; non-null estimate = evidence of residual bias.) Source: Núñez & Matthews (2025), p.5.

*Figure from Núñez and Matthews (2025), [original source](https://doi.org/10.1136/bmjmed-2025-001336). Reproduced under CC BY 4.0.*

### Figure 5 (page 5) — coexistence of confounding and detection bias
![Figure 5](../source-figures/nunez-2025-detection-bias-negative-control-outcomes/curated/fig-05-page-5.png)

*Coexistence of confounding and detection bias. U=unmeasured confounders, A=treatment, Y=true outcome, Y*=ascertained outcome, W=negative control outcome, W*=ascertained negative control outcome, UYW=determinants of detection.* Source: Núñez & Matthews (2025), p.5.

*Figure from Núñez and Matthews (2025), [original source](https://doi.org/10.1136/bmjmed-2025-001336). Reproduced under CC BY 4.0.*

## Limitations

Author-stated caveats on using NCOs to assess detection bias:

1. **Detection bias must be the primary suspected source** — attributing any treatment–NCO association to detection bias requires that detection bias (not, e.g., confounding) be the primary suspected source. Figure 5 depicts detection bias coexisting with unmeasured confounding $`U`$; the paper notes an inverse association between outcome severity and detection bias, while the **severity–confounding relationship is likely monotonic** (more severe outcomes such as death or cancer are likely more complex, affected by more $`U`$ variables, and thus more confounded).
2. **NCO ideally backed by empirical evidence of a negligible treatment effect** — which might be challenging for new treatments with many unknown effects (e.g., GLP-1 agonists, SGLT2 inhibitors, new antiretrovirals); the justification for a chosen NCO and supporting references should be clearly stated.
3. **NCOs not at the same Table-1 level but sharing some determinants** (as in Figure 3B) — can be reasonable if it is acknowledged the outcomes are not perfectly comparable; **a found association indicates detection bias, but lack of association does not rule it out**.
4. **NCOs may be unavailable or too different** (Figure 3C) — if possible, **blinding should be incorporated at the pragmatic-trial planning stage** when detection bias is a concern, or an NCO analysis could be discussed and included at planning; in observational analyses with pre-existing data, the possibility of detection bias should be acknowledged as a limitation when a convincing NCO is unavailable.

## Connections

- [src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams](src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams.md) — detection bias is a form of **measurement/ascertainment bias**; this paper's $`A\to U_Y\to Y^*`$ structure is the measurement-bias DAG machinery (true outcome $`Y`$ vs measured $`Y^*`$) applied to the open-label-trial setting.
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) — sibling structural bias; the paper situates detection bias against confounding and selection bias as distinct mechanisms.
- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) — the target-trial-emulation framing the paper's observational examples rely on (Hernán & Robins 2016, ref 3).
- [src-hansford-2026-design-related-biases-target-trial-framework](src-hansford-2026-design-related-biases-target-trial-framework.md) — design-related biases in the target-trial framework; detection bias is an ascertainment-side bias complementing the design-side biases catalogued there.
- Negative-control lineage (this batch / inward-phase "negative controls" concept page will formalise the cross-links): **Lipsitch, Tchetgen Tchetgen & Cohen 2010** (ref 13, the foundational negative-controls paper); **Shi, Miao & Tchetgen Tchetgen 2020** selective review of negative-control methods (ref 16); **Arnold et al. 2016** negative controls to detect selection/measurement bias (ref 14).
- Methodological background referenced in prose: **Hernán & Cole 2009** "Causal diagrams and measurement bias" (ref 18); **Greenland, Pearl & Robins 1999** causal diagrams (ref 7); **Matthews et al. 2022** target trial emulation (ref 2); **Hernán & Robins 2017** per-protocol analyses of pragmatic trials (ref 17).

## Common confusions

Per CLAUDE.md Disambiguation Dictionary (Tier 1 Q4 mandatory):

- **Confounding vs Selection bias** — the paper makes detection bias a **third, distinct mechanism**: not a *shared cause* of treatment and outcome (confounding), nor *conditioning on a collider* (selection bias), but a **measurement/ascertainment** bias in which knowledge of treatment distorts how $`Y`$ is recorded as $`Y^*`$. The paper explicitly treats **residual confounding as a competing explanation** for any treatment–NCO association (in a randomised trial, relevant to the per-protocol but not the intention-to-treat effect), so the three mechanisms must be kept apart when interpreting an NCO.
- **Detection bias vs performance bias** (in-paper distinction, not yet a Disambiguation row) — both arise under unblinding, but **detection bias** concerns *outcome ascertainment* (often an expected, appropriate behavioural response to a known treatment), whereas **performance bias** concerns *differential quality of care* between arms (possibly from poor/unethical practice). The paper proposes NCOs for assessing detection bias.
- **ITT vs Per-protocol (TTE)** — the paper notes residual confounding (a competing concern alongside detection bias) threatens the **per-protocol** effect but not the **intention-to-treat** effect of a randomised trial; the choice of estimand changes which competing biases must be considered when an NCO analysis is interpreted.

## Quotes

> "Detection bias arises from systematic differences in determining outcomes between study groups, which is influenced by knowing which treatment is assigned." (p. 1)

> "All outcomes, except all cause mortality, can be influenced by detection bias to some degree." (p. 1)

> "Thus UY is a mediator of the effect of the intervention on the measured outcome Y*." (p. 2)

> "A negative control outcome is one on which the treatment under study has no plausible effect or the effect is known to be null. Hence an association between the treatment and the negative control outcome in the data must be a consequence of bias." (p. 3)

> "When selecting an appropriate negative control outcome to assess detection bias, it must share the same unmeasured determinants of ascertainment with the outcome of interest." (p. 3)

> "Negative control outcomes are a valid way to assess if detection bias is a major problem in any given study. Negative control outcomes must reasonably share the same determinants of detection as the outcome of interest, however, because otherwise a finding of no association between the treatment and negative control outcome does not exclude detection bias for the outcome of interest." (p. 6)

## Open Questions

1. The paper requires the NCO to share the **same unmeasured determinants of ascertainment** ($`U_{YW}`$) as the outcome of interest — but those determinants are unmeasured by definition. How can an investigator empirically gauge the degree of sharing (Figure 3A vs 3B vs 3C) rather than assert it from clinical plausibility, and is there a sensitivity-analysis framework for partial sharing?
2. The "main outcome measured during a no-effect period" NCO (e.g., covid-19 in the 2-week post-vaccination window) is elegant but assumes the *determinants of detection* are stable across the no-effect and effect periods — when might that assumption fail (e.g., time-varying surveillance intensity), and how would one check it?
3. How does detection bias via negative control outcomes relate quantitatively to the broader negative-control-based confounding-adjustment literature (Lipsitch 2010 and the Shi-Miao-Tchetgen Tchetgen 2020 review, both cited by the paper) — i.e., when can an NCO move beyond *detecting* bias to *correcting* it?
4. All-cause mortality is the stated exception. Are there other "hard" outcomes for which detection bias is provably negligible, and does the susceptibility ordering in Table 1 hold across the data-collection modalities the paper notes (investigator questionnaires/calls vs routine EHR/registers)?

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-21 — [hardening-sweep] (full-80 batch5, audit-only — status stays ai-verified): clean. 1 finder candidate triaged → refuted: §Identification labels a figure panel "(C) Incorrect" — the finder (reading only the figure caption, which groups "(B, C) … suboptimal") claimed "Incorrect" is absent from the source. But the source body text explicitly reads "optimally (figure 3A), suboptimally (figure 3B), and incorrectly (figure 3C) selected negative control" — the wiki's label is verbatim-faithful to the body. Finder false-positive (caption-only read); no change. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch5.md`.

</details>
