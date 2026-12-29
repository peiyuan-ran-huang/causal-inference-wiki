---
title: "Causal inference in physical activity epidemiology research: an opportunity for better evidence"
type: source
tags:
  - observational
  - TTE
  - confounding
  - collider
  - causal-inference
  - physical-activity
  - time-varying-confounding
  - DAG
  - marginal-structural-model
created: 2026-06-21
last_updated: 2026-12-29
status: cross-verified
sources:
  - ding2025causalinferencephysical
citation_key: ding2025causalinferencephysical
study_design: commentary
doi: 10.1136/bjsports-2024-109102
audit_scope: facts-only
audited_on: 2026-06-21
audited_by: opus-confirming-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-23
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-23 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1136/bjsports-2024-109102](https://doi.org/10.1136/bjsports-2024-109102)

# Causal inference in physical activity epidemiology research: an opportunity for better evidence

## TL;DR

This BJSM editorial argues that causal inference frameworks and methods, particularly target trial emulation, are underutilised in physical activity (PA) epidemiology despite their potential to mitigate biases (confounding, collider bias, time-varying confounding) and strengthen the evidence linking PA to chronic disease and mortality outcomes. It presents a practical roadmap (Table 1) of common suboptimal research practices at each stage of PA epidemiology and corresponding improvements guided by causal inference thinking.

## Background

Decades of research have established a link between physical activity and health outcomes, influencing policy and public awareness (refs 1-4 in source). However, the field continues to struggle with establishing causality for chronic disease prevention and premature mortality. Much of the evidence is derived from observational studies prone to biases, and newer causal inference frameworks designed for observational data have largely been overlooked in PA research, leading to a mismatch between causal research questions and the methods employed to answer them (p. 963).

Long-term RCTs in PA research face major feasibility constraints: most PA RCTs are limited to short-term interventions and outcomes, the small number of longer-term RCTs examining non-communicable disease and mortality outcomes have yielded inconclusive findings (ref 6), and conducting RCTs with time-varying exposures alongside long-term outcomes presents challenges of resources, participant compliance, and ethics of prolonged assignment to inactive control groups (p. 963).

## Methods

This is an editorial/commentary piece. No original empirical methods are employed. The authors present a narrative argument structured around (1) the limitations of current PA epidemiology methodology, (2) the potential of causal inference frameworks (with TTE as the focal example), and (3) a practical Table 1 mapping suboptimal practices to causal-inference-guided improvements across six stages of research: conceptualisation, defining exposure, identifying causal structure, selection of analytical sample, analysis of the effect of complex exposures, and interpretation.

## Identification

The editorial explicitly names four identifying assumptions for TTE-based causal inference: conditional exchangeability, positivity, consistency, and no interference (p. 963, citing refs 9 and 11). The authors note that TTE "does not guarantee findings can be interpreted as causal" but "increases the likelihood by framing the research appropriately and necessitating transparent reporting" (p. 963).

## Results

No original empirical results. The editorial cites two illustrative TTE applications in PA research:

- **Nguyen et al (ref 17)**: a TTE study among Australian women comparing emulated interventions with different PA regimes over 15 years. Consistent adherence to PA recommendations or beginning to meet guidelines by age 55 positively affected health-related quality of life around age 70.
- **Kim et al (ref 18)**: a TTE study in patients with chronic obstructive pulmonary disease (COPD) demonstrating that engaging in moderate-to-vigorous intensity PA reduced all-cause mortality by 16%.

The editorial also cites:
- TTE results can align with RCTs (ref 15), while findings from traditional observational studies in PA have often diverged from those of TTEs (ref 16, Dickerman et al 2019).
- A systematic review and meta-analysis (Wang et al, ref 19) revealed that analytical decisions made to address biases significantly altered the effect estimates of pre-diagnostic PA on breast cancer survival, underscoring the potential consequence of inadequate consideration of biases through a causal inference lens.

**Table 1** (p. 964) presents suboptimal common practices in PA epidemiology and improvements under causal inference frameworks, covering six stages:

1. **Conceptualisation** -- confusion about research objective (descriptive vs predictive vs causal) and question-method mismatch (ref 20).
2. **Defining exposure** -- ambiguous exposure definitions across participants or time points; recommends defining exposures analogously to a clinical trial, framed as a hypothetical intervention (ref 11).
3. **Identifying causal structure** -- blindly selecting confounders leading to over-adjustment or collider bias; recommends DAGs (ref 14).
4. **Selection of analytical sample** -- not excluding those who cannot perform PA (in the wiki's terms, a positivity problem); recommends explicitly defining the sample as in a clinical trial (ref 10).
5. **Analysis of the effect of complex exposures** -- using a single PA measurement for causal conclusions ignoring time-varying confounding; recommends marginal structural models under the counterfactual framework (ref 11).
6. **Interpretation** -- findings interpreted beyond what methodology supports; recommends transparency about research question, hypothesis, estimates, and interpretive limits (refs 20, 21).

<!-- no figures extracted; this source is a 3-page editorial with one table (Table 1) and no figures -->
## Limitations

The authors acknowledge several limitations and scope boundaries:

- The editorial does not advocate for the universal adoption of causal inference frameworks across all areas of PA research; such an approach may not be appropriate when the research question is not causal (e.g., developing predictive models) (p. 964).
- Practical challenges include the need for specialised statistical expertise, a suitable data structure (longitudinal data), and comprehensive measurement of all confounding factors (p. 964).
- The implementation of TTE in PA research remains limited, and there has been insufficient examination of biases in traditional observational studies in the field (ref 16) (p. 964).
- Table 1 is described as "not exhaustive" (p. 964).

## Connections

- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) (uses) -- TTE is the editorial's focal causal inference framework (ref 10)
- [src-hernan-2020-what-if-ch22-target-trial-emulation](src-hernan-2020-what-if-ch22-target-trial-emulation.md) (uses) -- Hernán & Robins What If textbook chapter on TTE (ref 11 in part)
- [src-hernan-2018-c-word-scientific-euphemisms](src-hernan-2018-c-word-scientific-euphemisms.md) -- Hernán 2018 C-word editorial cited as ref 21, on scientific euphemisms and causal inference from observational data
- [src-dahabreh-2024-causal-inference-effects-of-interventions-observational-studies-medical-journals](src-dahabreh-2024-causal-inference-effects-of-interventions-observational-studies-medical-journals.md) -- Dahabreh & Bibbins-Domingo 2024 JAMA article cited as ref 13, on journal acceptance of causal inference
- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) (uses) -- confounding discussion draws on standard framework
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) (uses) -- collider bias discussion
- [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) -- Table 1 recommends marginal structural models under the counterfactual framework, citing ref 11 (Hernán & Robins 2020 *What If*); ding also cites the foundational Hernán et al 2000 MSM/zidovudine paper (ref 12) in the body text
- [src-dickerman-2020-counterfactual-prediction](src-dickerman-2020-counterfactual-prediction.md) -- Dickerman is also represented in the vault; note that the Dickerman ref 16 in this editorial (Dickerman et al 2019 Am J Epidemiol, guideline-based PA and prostate cancer survival) is a different paper from this vault page
- [src-labrecque-2026-how-and-when-to-use-causal-and-associational-language](src-labrecque-2026-how-and-when-to-use-causal-and-associational-language.md) -- thematically related: causal vs associational language in epidemiology
- [src-feeney-2026-guiding-causal-inference-research-in-general-medical-journals](src-feeney-2026-guiding-causal-inference-research-in-general-medical-journals.md) -- thematically related: causal inference guidance for journals
- [src-flanagin-2024-proposed-causal-inference-framework-jama-network-journals](src-flanagin-2024-proposed-causal-inference-framework-jama-network-journals.md) -- thematically related: JAMA causal inference framework
- [src-cashin-2025-target-statement-transparent-reporting-tte](src-cashin-2025-target-statement-transparent-reporting-tte.md) -- thematically related: TARGET statement for TTE reporting
- [consistency](../assumptions/consistency.md) (assumes) -- consistency assumption named as one of the TTE identifying assumptions (p. 963)
- [vague-intervention](../pitfalls/vague-intervention.md) -- exposure definition issues in Table 1 connect to vague intervention pitfall
- [intervention-specification-ambiguity](../syntheses/intervention-specification-ambiguity.md) -- Table 1 "Defining exposure" stage resonates with intervention specification ambiguity

## Common confusions

This editorial touches on several concepts that are frequently confused in the Disambiguation Dictionary:

- **Confounding vs Selection bias**: The editorial distinguishes confounding bias (a third variable that is a common cause of both exposure and outcome) from collider bias (erroneously conditioning on a variable influenced by both the exposure and the outcome (or another variable linked to the outcome)); the editorial does not use the term "selection bias".
- **Identification vs Estimation**: The editorial implicitly invokes this distinction by noting that even when causal inference frameworks are not directly applied as analytical methods, they can serve as "guides to encourage researchers to rigorously and explicitly consider and address sources of biases at each stage of research" (p. 964) -- separating the conceptual identification step (framing the question correctly, specifying assumptions) from the estimation step (applying specific statistical methods).
- **Estimand vs Estimator vs Estimate**: Table 1's "Conceptualisation" stage highlights the mismatch between descriptive, predictive, and causal research objectives and their corresponding methodologies, which maps onto the distinction between specifying the right estimand (causal question) versus applying the right estimator (analytical method) to obtain the right estimate.

## Quotes

> "Consequently, causal research questions, such as the effects of physical activity on health outcomes, are often addressed without employing the most appropriate methods, leading to a mismatch between the research questions and methods." (p. 963)

> "However, merely adjusting for often underspecified or poorly measured confounders may not adequately address confounding issues. In fact, including variables without careful consideration can lead to even greater bias, such as collider bias…" (p. 963)

> "While using TTE does not guarantee findings can be interpreted as causal, it increases the likelihood by framing the research appropriately and necessitating transparent reporting that aids readers in evaluating the strength of any causal claims." (p. 963)

> "The objective of this editorial is not to advocate for the universal adoption of causal inference frameworks or methods across all areas of physical activity research." (p. 964)

> "Instead, we propose that causal inference frameworks serve as guides to encourage researchers to rigorously and explicitly consider and address sources of biases at each stage of research, from conceptualisation to interpretation." (p. 964)

> "While not all observational research can support causal inference, the application of these frameworks can undoubtedly enhance the rigour of investigations in this field. In certain instances, this approach may even enable observational research to support causal interpretations where only descriptive interpretations would otherwise be feasible." (p. 965)

## Personal Notes

_(user reflection space -- not AI-written)_

## Open Questions

- How many PA epidemiology studies have actually applied TTE or other formal causal inference methods since this editorial's publication? The editorial notes the approach is "rarely applied" (p. 963) -- quantifying the uptake gap would be informative.
- The editorial cites Clare et al 2019 (ref 9) as a systematic review of causal models adjusting for time-varying confounding -- is the PA field represented in that review, and if so, how?
- Table 1 recommends DAGs for identifying causal structure but does not discuss the challenges of DAG specification in complex PA-health relationships (multiple interconnected outcomes, bidirectional relationships over time). How should DAGs handle the "cyclical relationships between activity, health and confounders over time" the editorial acknowledges (p. 963)?

## Wiki Log

- _Audit history before this log (reconstructed):_ ingested via `/ingest` (final close-out batch, vault 80→92) → AI confirming substantive audit (`audit-passed`, `audited_by: opus-confirming-audit-v1`; Tier 1 8/8 — see `## __ingest_review`) → original cross-model check-triage-fix converged → `ai-verified` (verifier codex(gpt-5.5); report `_meta/audit-reports/2026-06-21-xmodel-ding-2025-causal-inference-physical-activity-epidemiology.md`). Dates per frontmatter `created` / `audited_on` / `cross_model_verified_on`.
- 2026-06-23 [hardening-sweep + stale-reverify]: H1 inward-hardening ADR-0009 3-finder sweep (red-line 2 main-agent independent re-verification vs raw PDF extract). 1 finder fix (§Connections ref-attribution: Table-1 MSM-recommendation citation ref 12 → ref 11, the *What If* wikilink target) + 3 GPT cross-verify quote-fidelity fixes (§Background "Much of the evidence is derived"; §Quotes prepend "Consequently,"; §Quotes collider-bias quote fabricated terminal-period → ellipsis marking verified truncation). Re-converged round 3 (0 main-agent-confirmed; residual codex over-flags on study_design + the ellipsis both verified page-faithful). Reports `_meta/audit-reports/2026-06-23-hardening-sweep-ding-2025-causal-inference-physical-activity-epidemiology.md` + `2026-06-23-xmodel-ding-2025-causal-inference-physical-activity-epidemiology.md`. `cross_model_verified_on` → 2026-06-23. Stays `ai-verified`.

<!--
## __ingest_review

Tier 1 light review (8 questions):

1. **Source-grounding** — yes. Every claim in the page traces to the editorial's text or its cited references. No unsourced claims.
2. **Out-of-source** — yes. Page does not introduce knowledge outside the cited source. All content derives from the editorial's own arguments, examples, and Table 1.
3. **Term-drift** — yes. Terminology is consistent with the vault's Disambiguation Dictionary (confounding, collider bias, selection bias, conditional exchangeability, positivity, consistency, no interference, estimand, DAG, MSM).
4. **Common confusions** — yes. The page references three relevant Disambiguation Dictionary rows: Confounding vs Selection bias, Identification vs Estimation, Estimand vs Estimator vs Estimate.
5. **Quantitative fidelity** — yes. The two specific numbers reported (15-year follow-up for Nguyen et al, 16% mortality reduction for Kim et al) are copied verbatim from the extract (lines 82-83, 91-92). Page numbers verified against the PDF.
6. **Negation & qualification fidelity** — yes. Key qualifications preserved: "does not guarantee" (p. 963), "not to advocate for the universal adoption" (p. 964), "may not be appropriate if the research question is not causal" (p. 964), "not exhaustive" (p. 964).
7. **Causal vs associational language** — yes. The editorial's own careful language (e.g., "linked to" vs "causal effects", "association" vs "causal relationship") is preserved. The editorial's hedged language about TTE ("increases the likelihood" rather than guaranteeing causality) is faithfully reported.
8. **Cross-page conflict** — no conflict detected with existing canonical pages. The editorial's framing of TTE, confounding, and collider bias aligns with the What If chapter pages already in the vault.
-->
