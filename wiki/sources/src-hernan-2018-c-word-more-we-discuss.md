---
title: "The C-Word: The More We Discuss It, the Less Dirty It Sounds"
type: source
tags:
  - causal-inference
  - causal-language
  - target-trial
  - TTE
  - confounding
  - triangulation
  - observational
created: 2026-06-07
last_updated: 2026-12-29
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-09
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources:
  - hernan2018cwordmorewe
citation_key: hernan2018cwordmorewe
study_design: commentary
doi: 10.2105/ajph.2018.304392
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.2105/ajph.2018.304392](https://doi.org/10.2105/ajph.2018.304392)

# The C-Word: The More We Discuss It, the Less Dirty It Sounds

## TL;DR
Hernán (AJPH, 2018) responds to five commentaries on his earlier editorial, reinforcing a three-step process for causal inference from observational data: (1) specify the target trial, (2) emulate the target trial using data, assumptions, and statistical methods, and (3) triangulate across emulations using different methods and data sources. He argues that "causal" must stop being treated as a dirty word ("the C-word") that investigators and editors avoid, because precise definition of the causal effect of interest is a prerequisite for accurate estimation and for meaningful triangulation.

## Background
This editorial is a response piece within a multi-author exchange in the same AJPH issue (May 2018, Vol 108, No. 5). Hernán responds to reactions from Chiolero (p. 622), Ahern (p. 621), Glymour and Hamad (p. 623), Jones and Schooling (p. 624), and Begg and March (p. 620), all of whom commented on his initial commentary (p. 616 in the same issue; cross-referenced via "See also Galea and Vaughan, p. 602; Hernán, p. 616"). The exchange addresses the role of causal language and causal thinking in public health and epidemiologic research, with the commentators raising concerns about the distinction between causal questions and analytic procedures, the risk of over-reliance on statistical techniques at the expense of study design, and the limits of observational studies for causal claims.

## Methods
This is a short editorial (2 printed pages), not an empirical study. Its argumentative structure proceeds through three named sections that map a process for causal inference from observational data:

1. **Specify the target trial** — in Ahern's words, "to articulate the scientific question, including definition of the causal parameter of interest." "One way of performing this step precisely" is to specify the protocol of the hypothetical randomized trial that would estimate it. "Some of us have argued" that causal questions that cannot be translated into a hypothetical experiment are ill defined, and that ill-defined questions lead to data analyses that yield numerical estimates "not easily interpretable as estimates of causal effect" (p. 625).

2. **Emulate the target trial** — use a combination of data, empirically unverifiable assumptions, and statistical methods. Hernán acknowledges the concern (raised by Jones and Schooling) that emulation may drive too much attention to sophisticated statistical techniques (e.g., inverse probability weighting) for confounding adjustment at the expense of a thoughtful consideration of design issues and of expert knowledge summarized in causal theories. He grants that the process "can be misused", in which case they "will find me by their side fighting for sound design": "Indeed, incorrect causal inferences from observational data are often the result of a flawed emulation of the basic design of the target trial (e.g., choice of time zero and classification of treatment groups) rather than of emulation of its randomized assignment (i.e., insufficient confounding adjustment)" (p. 625).

3. **Triangulate** — because no single study can produce uncontroversial estimates of causal effect, triangulation consists in explicitly emulating the target trial of interest using different methods and data sources. When some of those emulations are expected to be differentially affected by bias, investigators can use the imperfect estimates from each emulation to try to pinpoint or bound the magnitude of the true causal effect.

## Identification
The paper does not present formal identification assumptions in the standard sense (no exchangeability/positivity/consistency derivation). However, it notes that the second step (emulate the target trial) relies on "empirically unverifiable assumptions" (p. 625) and that even the best estimate may be affected by systematic bias from selection, confounding, or mismeasurement. Reverse causation "[...] can often be viewed as a form of confounding in which an undetected outcome or its precursors confound the effect of treatment on the detected outcome" (p. 625). Hernán also notes that the process of specifying and emulating a target trial provides "a systematic way to explore each type of bias and its potential influence on the effect estimate" (p. 625), connecting to the Cochrane tool (Sterne et al., 2016, ref. 3) for assessing risk of bias of nonrandomized studies.

## Results
This is a commentary with no empirical results. The key normative claims are:

- The need to distinguish the causal question from the procedure used to answer it; formulating adequate causal questions "had [not] been formalized" until recently in health research (Chiolero, as quoted by Hernán, p. 625).
- Specifying and emulating the target trial does not imply that an observational study "has fulfilled its purpose and correctly identified a causal effect" (Jones and Schooling, as quoted by Hernán, p. 625); it means (1) the causal effect being estimated can be scientifically described, and (2) a best estimate has been provided, though that estimate "may be affected by systematic bias attributable to selection, confounding, or mismeasurement" (p. 625).
- Incorrect causal inferences from observational data "are often the result of a flawed emulation of the basic design of the target trial (e.g., choice of time zero and classification of treatment groups) rather than of emulation of its randomized assignment (i.e., insufficient confounding adjustment)" (p. 625).
- Triangulation requires precisely defining the causal effect of interest in each study; without this, "researchers will end up trying to triangulate study estimates that cannot be triangulated" (p. 626).

<!-- no figures extracted; this source is text-only or figure-extract was skipped -->
## Limitations
This is a short editorial response, not a systematic argument. The paper does not state formal limitations. Hernán does caution that, because of systematic bias, "the association estimated from any data analysis is always causally suspect" (p. 625).

## Connections
- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) — the foundational paper defining the target trial emulation framework, cited here as reference 1.
- [src-hernan-2016-does-water-kill](src-hernan-2016-does-water-kill.md) — Hernán's earlier commentary arguing that causal questions that cannot be translated into a hypothetical experiment are ill defined, cited here as reference 2.
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) — later elaboration of the target trial emulation framework.
- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) — confounding as a bias source discussed in this editorial.
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) — selection bias as a bias source discussed in this editorial.
- [src-hernan-2020-what-if-ch22-target-trial-emulation](src-hernan-2020-what-if-ch22-target-trial-emulation.md) — textbook treatment of target trial emulation.
- [src-dahabreh-2024-causal-inference-effects-of-interventions-observational-studies-medical-journals](src-dahabreh-2024-causal-inference-effects-of-interventions-observational-studies-medical-journals.md) — a later JAMA framework paper that similarly argues for permitting causal language in observational studies under explicit assumptions.
- [triangulation](../concepts/triangulation.md) — triangulation as the third step in the process.
- [target-trial-emulation](../methods/target-trial-emulation.md) (uses) — the target trial framework is central to the argument.
- causal-language — the editorial's core topic: rehabilitating causal language in epidemiology (forward-ref).

## Common confusions
- **Confounding vs Selection bias** (Disambiguation Dictionary) — Hernán lists "selection, confounding, or mismeasurement" as distinct sources of systematic bias that may affect any observational estimate, and notes that reverse causation "can often be viewed as a form of confounding in which an undetected outcome or its precursors confound the effect of treatment on the detected outcome" (p. 625).

## Quotes
> "Indeed, incorrect causal inferences from observational data are often the result of a flawed emulation of the basic design of the target trial (e.g., choice of time zero and classification of treatment groups) rather than of emulation of its randomized assignment (i.e., insufficient confounding adjustment)." (p. 625)

> "But the success of triangulation efforts to estimate causal effects requires that \"causal\" stop being considered the C-word that investigators and editors avoid." (p. 625)

> "In the absence of a precise definition of the causal effect of interest in each study, researchers will end up trying to triangulate study estimates that cannot be triangulated, just as travelers who obtain mixed readings from multiple transmitters cannot locate the position of any of them." (p. 626)

## Open Questions
- How does this 2018 editorial relate to the later Dahabreh & Bibbins-Domingo (2024) JAMA framework, which proposes a more detailed 6-question structure for the same goal of permitting causal language in observational studies? Is the 2024 framework a formalization of the process sketched here?
- The paper states that reverse causation "can often be viewed as" a form of confounding. Is this perspectival framing universally accepted, or do some authors treat reverse causation as a distinct bias mechanism?
- What specific triangulation methods does Hernán envision beyond "different methods and data sources"? The Lawlor et al. (2017) triangulation framework provides more detail.

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

<details>
<summary>Maintenance history</summary>

- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 6 fixes applied: F1 restored "Indeed," to opening of key blockquote and inline quote; F2 restored source's double quotes around "causal" in triangulation blockquote; F3 added ellipsis marker for omitted parenthetical in reverse-causation quote; F4 restored full specificity of Jones-and-Schooling paraphrase (statistical techniques, confounding adjustment, design issues, causal theories); F5 corrected British "nonrandomised" to source's American "nonrandomized"; F6 restored "data analyses" intermediary in ill-defined-questions causal chain. Status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-21 — [hardening-sweep] (full-80 batch4, audit-only — status stays ai-verified): clean. 1 structural finder candidate triaged → refuted: §Background "his initial commentary (p. 616)" — the source body's "my commentary (p. 625)" is a self-referential marker (this response editorial is itself on p.625), while the initial *euphemisms* commentary genuinely starts on p.616 (per the source's "See also" box), so the wiki's p.616 is correct. No fix. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch4.md`.
<!--
Tier 1 light review (2026-06-07):
Q1 source-grounding: yes — all claims trace to the editorial text (pp. 625-626); no external knowledge introduced beyond identifying existing wiki pages for Connections.
Q2 out-of-source (no LLM filler): no — post-audit correction: Limitations section originally included out-of-source examples ("ill-defined interventions, interference between units") and Common confusions section imposed an identification/estimation interpretive overlay not present in the editorial. Both fixed per audit findings M2 and M4.
Q3 term-drift vs Disambiguation Dictionary: yes — terminology consistent; "target trial", "confounding", "selection bias", "mismeasurement", "triangulation" used as in source.
Q4 common-confusions cited: yes — one Disambiguation Dictionary row cited (Confounding vs Selection bias); the previously cited Identification vs Estimation row was removed as an out-of-source overlay (M2).
Q5 quantitative fidelity (verbatim numbers): yes — no quantitative results in this commentary; page numbers and volume/issue cited verbatim.
Q6 negation/qualification fidelity: yes — "do not imply", "not easily interpretable", "are often the result of... rather than" preserved with original force.
Q7 causal-vs-associational language preserved: yes — the paper's causal language ("causal effect", "causal inferences", "causal parameter") preserved throughout; associational language ("associations that do not have a causal interpretation") also preserved.
Q8 cross-page conflict with a canonical page: no — no conflicts detected with existing canonical pages.
-->

</details>
