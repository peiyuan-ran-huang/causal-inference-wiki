---
title: "Evidence Triangulation in Health Research"
type: source
tags:
  - triangulation
  - MR
  - IV
  - DAG
  - confounding
  - selection-bias
  - negative-controls
  - quantitative-bias-analysis
created: 2026-06-07
last_updated: 2026-12-24
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-10
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources:
  - gutierrez2025evidencetriangulationhealth
citation_key: gutierrez2025evidencetriangulationhealth
study_design: methods-paper
doi: 10.1007/s10654-024-01194-6
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-24, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1007/s10654-024-01194-6](https://doi.org/10.1007/s10654-024-01194-6)

# Evidence Triangulation in Health Research

## TL;DR
Gutierrez, Glymour & Davey Smith (*European Journal of Epidemiology*, 2025) introduce evidence triangulation as a systematic framework for evaluating causal claims by integrating findings from diverse study designs that rest on different assumptions and for which biases should be unrelated, so that consistent results across complementary approaches strengthen causal conclusions. The paper delineates biases due to confounding, measurement, and selection; reviews specific triangulation approaches (instrumental variables, Mendelian randomization, negative controls, cross-context comparisons, quantitative bias analysis); and illustrates the framework using the example of estimating the effects of alcohol use on dementia.

## Background
The health effects of alcohol consumption have been investigated for over a century, yet findings remain contested. Low-to-moderate alcohol consumption is favorably associated with several health outcomes, including dementia, but these observational findings are vulnerable to confounding, reverse causation, and selection bias. A large-scale RCT could in principle adjudicate contested interpretations, but such a trial faces "huge practical, ethical, financial, and time-scale challenges" (p. 743). The termination of the NIH- and industry-funded Moderate Alcohol and Cardiovascular Health (MACH) trial illustrated many of these difficulties. Even if the trial had been completed, it would, at best, have answered only one narrow piece of the overall question. Complementary study designs are therefore required, and in the absence of any large long-term trials a systematic approach to integrating results from disparate designs is needed (p. 744).

The paper builds on the foundational triangulation framework of Lawlor, Tilling & Davey Smith (2016), as well as the broader causal inference literature including work on DAGs (Greenland, Pearl & Robins, 1999; Digitale, Martin & Glymour, 2022), instrumental variables (Greenland, 2000; Angrist, Imbens & Rubin, 1996), Mendelian randomization (Sanderson et al., 2022; Davey Smith & Ebrahim, 2003), negative controls (Lipsitch, Tchetgen Tchetgen & Cohen, 2010), and quantitative bias analysis (Lash et al., 2014).

## Methods
This is a methods essay, not an empirical study. Its structure proceeds as follows:

1. **Definition of evidence triangulation**: a systematic framework for evaluating causal claims based on integrating findings from diverse samples and study designs, where the central tenet is to identify the most important weaknesses for any given study approach (and for each specific study applying it) and, if necessary, to identify which new sources of evidence that do not share these weaknesses are required.

2. **Delineation of biases**: the paper delineates likely biases of three categories: (a) confounding bias (unmeasured confounders, poorly measured confounders, and reverse causation from subclinical disease, which the paper calls a form of residual confounding, p. 751); (b) measurement bias (differential and non-differential measurement error); (c) selection bias (selective survival, differential recruitment). Figure 1 uses DAGs to illustrate such biases in the alcohol-dementia example (panels A-F); its panel C shows adjustment for downstream variables, which can introduce bias if the variable adjusted for is a collider.

3. **Specific triangulation approaches** (Box 2): grouped into methods that summarize across similar studies (meta-analysis, stratified meta-analysis), methods that use instrumental variables instead of confounder control (Mendelian randomization and IVs from natural experiments such as policy changes; the box lists randomized trials in this group too), and tools to assess and quantify bias (cross-context comparisons, negative and positive controls, evaluation of reverse causation, quantitative bias analysis). Of meta-analysis the box says that it "[h]elps rule out chance as an explanation for an association observed in a single study but does not address biases" (p. 746). Of the instrumental-variable methods the paper says that additional assumptions are required "to understand the generality of this effect estimate within a population" (p. 748).

4. **Quantitative vs qualitative triangulation** (Figure 2): a schematic decision flow for assessing comparability of estimates. The paper distinguishes situations where quantitative combination is feasible (same causal and statistical estimands, same exposure/outcome definition, comparable populations; where one is not met, conversion to it or, for populations, restriction, standardization or transport is a possible solution) from situations in which studies might be compared qualitatively (consistency of direction, bounding of effects). Two of its examples: MR studies "nearly always estimate effects of an unknown series of alterations in the exposures induced by the genetic instruments across the life course", which is a challenge when they are compared with conventional observational studies; and the collider bias from selecting people with a particular medical condition "may masquerade as effect heterogeneity" (p. 751). The feasibility of combining the estimates is to be assessed "while adjusting for identified biases" (p. 751). When the likely direction of bias in the different studies is clear, "the true effect size likely falls between estimates from upwardly biased and downwardly biased studies" (p. 752). Two independent estimates from the same study can be combined too, with the "evidence factors" framework (p. 750).

5. **Remaining challenges**: cherry-picking and HARKing, pre-registration of triangulation protocols, measurement crosswalks, data accessibility, and honest reporting of bias magnitudes.

## Identification
The paper discusses several identification strategies and their respective assumptions, in the context of how triangulation exploits the complementarity of these assumption sets:

**Confounder-control methods** (multivariable regression, stratification, propensity scores, inverse probability weighting): rely on having all confounders accurately measured, modeled, and adjusted for. Causal inferences also rest on assumptions about measurement and selection.

**Randomized controlled trials**: randomization ensures exchangeability across groups -- "treatment assignment is statistically unrelated to the outcomes people would potentially have under either treatment" (p. 744). However, ideal randomized trials assume full adherence to treatment, perfect blinding, and no differential loss to follow-up after randomization. Even RCT evidence may be affected by selection or other biases.

**Instrumental variable methods** (including MR): the most critical assumption in IV methods is usually that the IV has no reason to be associated with the outcome other than through its association with the exposure. The assumptions for IV analyses are described as "identical to the assumptions for RCTs", with randomization conceptualized as an ideal IV. IV methods can identify causal effects despite unmeasured confounding of the treatment-outcome association, but have less statistical power than conventional analyses of the same question obtained from the same sample. Evaluating the confidence interval of an IV estimate is therefore "essential to guide interpretation; in many cases, little is learned from an IV analysis because the instrument is weakly tied to the exposure of interest or the sample size is too small" (p. 748).

**Negative controls**: exposures or outcomes for which the confounding structure is likely similar to that in the original study but for which causal effects are implausible. They can detect the presence of residual confounding, recall bias, and other analytic flaws, including reverse causation and selection bias. **Positive controls** are used in the context of a well-established non-null causal association with the exposure or outcome, which should be identified by any reliable method being used for effect identification or estimation.

**Cross-context comparisons**: leverage multiple populations where the confounders of concern in one population are either irrelevant or expected to induce an opposite direction of bias in another population. If the association is causal, it should persist across populations; if not causal, the association should vary. This inference assumes that the causal effect is similar across the settings (p. 749).

**Sibling designs**: among comparisons within sibships (e.g., twin studies, discordant sibships), those between siblings with discordant exposures avoid confounding by factors shared between siblings, even if unmeasured (p. 748).

The paper does not present a formal identification analysis of its own; rather, it surveys how different approaches carry different identifying assumptions, and how triangulation uses the differences between these assumption sets to strengthen causal conclusions.

## Results
This is a methods essay without an empirical analysis of its own; results of other studies serve as examples (e.g., p. 750). The paper's normative contributions include: a systematic framework for evaluating causal claims by integrating findings from diverse study designs; a delineation of bias categories (confounding, measurement, selection) using DAGs; a taxonomy of specific triangulation approaches (Box 2); and a schematic decision flow for assessing the feasibility of quantitative vs qualitative triangulation (Figure 2).

## Figures

Two figures were extracted from the source PDF via `extract-figures.py` (Docling 2.94.0) and visually verified against their captions. Docling over-extracted 20 image regions; 18 were not figures (journal furniture or decorative images) and were dropped during curation (recorded in `manifest.json`). Figure 1 is a vector multi-panel DAG figure for which Docling returned a null caption, so its full panel-by-panel legend was hand-transcribed verbatim from the PDF text layer (de-hyphenated); Figure 2's caption auto-matched at Tier 1.

### Figure 1 (page 8)
![Figure 1](../source-figures/gutierrez-2025-evidence-triangulation/raw/fig-01-page-8.png)

*Fig. 1 Directed acyclic graphs for common biases in the estimated association between alcohol consumption and dementia. The panel headings A through F correspond to the scenarios depicted in each panel. The directed acyclic graphs presented in panels A through F represent assumed data structures that could lead to biased associations between alcohol consumption and dementia. A The direct arrows from unknown confounders U to alcohol consumption and to dementia indicate that they share an unmeasured common cause (e.g., lifestyle, genetics) that cannot be conditioned on; this factor leads to residual confounding bias. This is denoted by the missing box around U indicating a lack of statistical control for U. B The direct arrows from known "true" confounders C to alcohol consumption and to dementia indicate that they share a common cause; however, C* represents the inaccurately measured value of C. The backdoor path from alcohol consumption to dementia via C cannot be fully blocked by conditioning on the measured C* leading to measurement bias. This is denoted by the box around C* indicating statistical control. C Adjustment for downstream variables caused by alcohol consumption, such as other behaviors or health conditions, can introduce bias if the variable adjusted for is a collider influenced by the exposure and the outcome. D Alcohol consumption is ascertained by interviewing study participants, and the presence of dementia may affect the ability to recall alcohol consumption. Therefore, one would expect an arrow from dementia to the error in the exposure measurement (UE). This resulting differential measurement error in the exposure can be an example of recall bias influencing the measured alcohol consumption. Non-differential measurement error (UY) is expected to occur if, for example, dementia cases are identified from electronic medical records, where data entry errors occur randomly and are unrelated to the true value of the exposure, alcohol consumption. As a result, one would expect arrows pointing from the true value of the outcome, dementia, and from UY, influencing the measured dementia. E Subclinical disease changes in dementia neuropathology may influence changes in alcohol consumption and will certainly be linked to subsequent dementia risk. This form of residual confounding is sometimes referred to as reverse causation, as it would appear that dementia risk *causes* changes in alcohol use. F The effect of alcohol consumption is harmful overall but appears beneficial at older ages because of selection or survival bias, e.g., most people who drink alcohol who are susceptible to developing dementia due to their alcohol consumption and genetic risk of dementia do so by a specific age threshold, and thus this age group of older adults without dementia at study baseline is depleted of participants who drink alcohol and would be susceptible to dementia due to their genetic risk. Source: Gutierrez, Glymour & Davey Smith (2025), European Journal of Epidemiology.*

*Figure from Gutierrez et al. (2025), [original source](https://doi.org/10.1007/s10654-024-01194-6). Reproduced under CC BY 4.0.*

### Figure 2 (page 10)
![Figure 2](../source-figures/gutierrez-2025-evidence-triangulation/raw/fig-02-page-10.png)

*Fig. 2 Schematic for how to assess comparability of estimates when contrasting or combining results from different studies. Source: Gutierrez, Glymour & Davey Smith (2025), European Journal of Epidemiology.*

*Figure from Gutierrez et al. (2025), [original source](https://doi.org/10.1007/s10654-024-01194-6). Reproduced under CC BY 4.0.*

## Limitations
The paper states the following limitations and remaining challenges:

- Different approaches may inadvertently share the same biases in both direction and magnitude: "[i]f, however, all presumed biases consistently operate in the same direction and with similar magnitudes across various study designs, triangulation may not necessarily increase confidence in the robustness of the findings" (p. 754).
- The methodology of quantitative triangulation is "very much a work in progress" (p. 752), with methods for formally combining findings from heterogeneous sources still in development.
- Inconsistencies in populations, measurement instruments, study design, or analytic procedures may render quantitative synthesis impossible, so that it has to be evaluated first whether the interpretation must be largely qualitative (p. 749).
- There is a risk of cherry-picking and HARKing when many analyses can be conducted across different study designs; the balance of advantages and downsides of pre-registration for triangulation exercises is "not well characterized at present" (p. 753).
- Health research data sets "have historically originated predominantly from high-income countries and overrepresent socially advantaged individuals" (p. 754); in the context of studies of older adults, data opportunities to support cross-context comparisons "remain a high priority" (p. 754).
- Confirmation bias can affect interpretation of triangulation results; the paper acknowledges that "stories are deceptively easy to weave from preliminary or ambiguous findings" (p. 749). In turn, triangulation "can serve as a 'checks and balance' system to objectively evaluate evidence and help overcome confirmation bias" (p. 749).

## Connections
- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) -- the paper discusses confounding as a central category of bias that triangulation addresses, using DAGs to represent shared common causes of exposure and outcome.
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) -- selection bias (including collider stratification, selective survival) is discussed as a key bias category, with Figure 1 panels C and F depicting collider and survival bias.
- [src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams](src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams.md) -- measurement bias (differential and non-differential) is discussed as a bias category, with Figure 1 panel D depicting recall bias.
- [src-hernan-2020-what-if-ch16-instrumental-variable-estimation](src-hernan-2020-what-if-ch16-instrumental-variable-estimation.md) -- IV estimation is a core triangulation approach; the paper discusses how IV assumptions differ from confounder-control assumptions.
- [src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects](src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects.md) -- DAGs are presented as valuable for guiding evidence triangulation (p. 744; introduced in Box 1).
- [src-lawlor-2017-triangulation-aetiological-epidemiology](src-lawlor-2017-triangulation-aetiological-epidemiology.md) -- the paper explicitly builds on Lawlor, Tilling & Davey Smith (2016) as the foundational triangulation framework (reference [5]); evidence triangulation is defined as integrating findings from diverse study designs that rest on different assumptions.
- [triangulation](../concepts/triangulation.md) (depends-on) -- the concept page for evidence triangulation.
- negative-controls (uses) -- negative controls are discussed as a specific triangulation tool for detecting residual confounding.
- quantitative-bias-analysis (uses) -- quantitative bias analysis is discussed as a tool that can help correct estimates within the triangulation framework (p. 749).
- [collider](../concepts/collider.md) -- Box 1 defines a collider; collider stratification is named as a bias that differing selection processes may introduce (p. 749), and collider bias as inherent in selecting people with a particular medical condition (p. 751).

## Common confusions
- **Confounding vs Selection bias** (Disambiguation Dictionary) -- this paper treats these as separate bias categories within the triangulation framework. Confounding arises from shared common causes of exposure and outcome (Figure 1 panels A-B), while selection bias arises from conditioning on a shared effect or from differential survival (Figure 1 panels C, F) and may arise from selective enrollment (p. 749). Analyses that control for covariates in a single sample assume "[n]o selection bias or survival bias", besides no residual confounding and valid measurements (Box 2, p. 746), while cross-context comparisons can help with confounding and with selection bias (p. 749).
- **Estimand vs Estimator vs Estimate** (Disambiguation Dictionary) -- the paper's discussion of quantitative triangulation feasibility (Figure 2) names as one of the first considerations whether the studies address the same target question, which requires evaluating the consistency of estimands, exposure definitions and outcome measures (p. 749). The paper notes that "studies of essentially the same research question may focus on different causal estimands (e.g., the effect in the entire population versus the effect in a subgroup) or on different statistical estimands (e.g., the odds ratio versus a risk ratio)" (p. 749). It is important, the paper says, to assess whether these would be expected to diverge substantively; even when statistical estimands differ, the estimates can often be converted (p. 749-750).
- **Identification vs Estimation** (Disambiguation Dictionary) -- relevant because the paper discusses how different study designs carry different identifying assumptions, and triangulation uses the differences between these assumption sets. The paper uses the phrase "effect identification or estimation" (p. 749) when describing the use of positive controls; the distinction between the identification conditions underlying each approach and the statistical estimation procedures applied within them is this page's.

## Quotes
> "The central tenet of evidence triangulation is to identify the most important weaknesses for any given study approach (and for each specific study applying that approach) and, if necessary, to identify which new sources of evidence that do not share these weaknesses are required." (p. 743)

> "A common concern about evidence triangulation is that such an approach will uncover clear divergencies. Perhaps we ought not look under the rock because we may find a nest of troublesome snakes? This head-in-the-sand approach is antithetical to science." (p. 754)

> "[W]hen results are consistent across studies that rest on different assumptions, and for which biases should be unrelated, the conclusions are on much sturdier ground." (p. 743)

## Open Questions
- How does the "evidence factors" framework (Rosenbaum, 2021) relate to formal quantitative triangulation? The paper mentions it briefly as a way to legitimately combine two independent estimates from the same study but does not elaborate.
- The paper notes that pre-registration for triangulation exercises has uncertain trade-offs. What would a pre-registered triangulation protocol look like in practice?
- How should triangulation handle situations where different approaches share the same biases in both direction and magnitude, potentially giving false confidence in consistency?

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

<details>
<summary>Maintenance history</summary>

- 2026-06-07 — [figures-backfill]: Extracted figures from the source PDF via `extract-figures.py` (Docling 2.94.0) into `source-figures/gutierrez-2025-evidence-triangulation/`; added the `## Figures` section + `figures_manifest:`. Docling over-extracted 20 image regions (mostly layout fragments of the text Boxes, 18 of them sub-2KB with no caption); the 2 real figures — Figure 1 (panels A-F, alcohol/dementia bias DAGs, 156 KB) and Figure 2 (schematic for assessing estimate comparability, 320 KB, Docling-captioned at Tier 1) — were identified by visual inspection and kept; the 18 fragments were dropped during curation (recorded in `manifest.json` `curation_note`). Figure 1's caption returned null from Docling (vector multi-panel figure), so the full panel-by-panel legend was hand-transcribed verbatim from the PDF text layer (de-hyphenated). Both images visually verified against captions and the PDF. Content augmentation only — `status` stays `audit-passed` (`audit_scope`/`audited_on`/`audited_by` preserved); `last_updated` set to 2026-06-07.
- 2026-06-10 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 5 fixes applied: GUT-D6-01 page locator (p. 746)->(p. 744) for RCT exchangeability quote; GUT-D7-01 manifest Figure 1 caption_tier 1->null and caption_quality high->low-needs-review to match hand-transcription provenance; GUT-D7-02 restored italic *causes* in Figure 1 caption panel E; GUT-D3-01 removed 'sibling designs' from Box 2 taxonomy parenthetical (not a named Box 2 row); GUT-D6-02 page locator (p. 750)->(p. 749) for estimand quote. 1 fix skipped: GUT-D8-01 references.bib Davey Smith compound surname (out of scope per rules). status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-21 — [hardening-sweep] (full-80 batch4, audit-only — status stays ai-verified): clean. 1 visual finder candidate triaged → refuted: §Quotes blockquote "…evidence triangulation is that such an approach will uncover clear divergencies" — the finder claimed the source omits "that", but the source (p.754 Conclusion) reads "is **that** such an approach", so the wiki is verbatim-correct. No fix. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch4.md`.
<!--
Tier 1 light review (2026-06-07):
Q1 source-grounding: yes — all claims trace to Gutierrez, Glymour & Davey Smith (2025); no outside knowledge introduced
Q2 out-of-source (no LLM filler): yes — content derived entirely from the paper's text
Q3 term-drift vs Disambiguation Dictionary: yes — terminology consistent (confounding, selection bias, IV, exchangeability, estimand used per dictionary definitions)
Q4 common-confusions cited: yes — three Disambiguation Dictionary rows cited (Confounding vs Selection bias; Estimand vs Estimator vs Estimate; Identification vs Estimation)
Q5 quantitative fidelity (verbatim numbers): yes — paper contains minimal quantitative data; the scaling example ("roughly 40% of the effect seen in RCTs compared to MR studies", p. 750) is not reproduced in the wiki body (methods essay — quantitative details are sparse and the page focuses on the conceptual framework); no numerical claims in the body to verify
Q6 negation/qualification fidelity: yes — qualifications preserved (e.g., "may not necessarily increase confidence", "very much a work in progress", "not well characterized at present")
Q7 causal-vs-associational language preserved: yes — the paper's own causal language ("causal effects", "causal claims") preserved; associational language ("favorably associated with") not upgraded
Q8 cross-page conflict with a canonical page: no — no canonical pages contradict; the triangulation framework complements existing pages on confounding, selection bias, and IV estimation
-->

</details>
