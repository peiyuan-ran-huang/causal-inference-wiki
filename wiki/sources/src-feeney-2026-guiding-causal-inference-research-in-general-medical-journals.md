---
title: "Guiding Causal Inference Research in General Medical Journals"
type: source
tags:
  - causal-inference
  - observational
  - commentary
  - causal-language
  - TTE
  - reporting
created: 2026-06-02
last_updated: 2026-12-29
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-10
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources:
  - feeney2026guidingcausalinference
citation_key: feeney2026guidingcausalinference
study_design: commentary
doi: 10.1136/bmj.s282
paradigm: hybrid
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1136/bmj.s282](https://doi.org/10.1136/bmj.s282)

# Guiding Causal Inference Research in General Medical Journals

## TL;DR
A *BMJ* editorial (Feeney, Islam & Kurth, 2026; subtitle "Improving the conduct and reporting of newer methodological approaches") framing three recent *BMJ* Research Methods and Reporting (RMR) papers — two on target trial emulation (Fu et al.; Cashin et al. / TARGET) and one on causal vs associational language (Labrecque & Kezios) — as guidance for conducting and reporting causal inference in observational research. The editors endorse stating causal questions in causal language with explicit acknowledgement that multiple assumptions are required, and separating the "causal effect" from the "estimated causal effect".

## Background
Causal inference — "the multidisciplinary field focused on understanding cause and effect" — underpins many health and social care topics. While the role of RCTs in studying treatment effects is well established, causal inference in observational research is "currently undergoing a surge in popularity" and is increasingly appreciated by regulatory bodies (the cited examples being the FDA real-world evidence program and the NICE real-world evidence framework). This interest is mirrored by a growing number of causal-inference publications, including in *The BMJ*'s sections of original research and Research Methods and Reporting (RMR) — the editorial situates the three focal papers within a broader BMJ RMR causal-inference program (refs 4–11) spanning instrumental variable analysis, quantitative bias analysis, regression discontinuity, the PRINCIPLED process guide for healthcare-data studies, directed acyclic graphs, and target trial emulation. "In the past, most journals had limited their observational studies to using associational language only, although that is slowly changing." The editorial is commissioned (not externally peer reviewed); its authors are research editors (Feeney, Islam) and a statistical editor (Kurth) at *The BMJ*.

## Methods
A short editorial (not an empirical study). It surveys and endorses three recent *BMJ* RMR papers and draws practical implications:

- **Two target trial emulation papers.** Fu et al. ("Starting right: aligning eligibility and treatment assignment at time zero when emulating a target trial") illustrate how to set up a target trial emulation and avoid pitfalls such as immortal person time. Cashin et al. provide the consensus-based **TARGET** reporting guideline for studies using target trial emulation. The editors note that target trial emulation is a "methodological approach that we are anecdotally seeing more frequently", both in *BMJ* submissions and in the literature more widely.
- **The causal / associational language paper.** Labrecque & Kezios's recommendations on how research studies — interested in causation or not — should be presented and worded.

## Identification
Not an identification-analysis paper. The editorial endorses Labrecque & Kezios's identification-relevant guidance:

- Be explicit about the research question — is it a causal question, or, for example, a predictive or descriptive one — which "facilitates better reporting and communicates a clearer rationale for the methods used downstream." The same topic yields different designs: if researchers "want to know about vitamin B supplements and their association with dementia risk," they can simply describe how risk varies across intakes; a causal question about the *effect* of supplements instead requires adjusting for confounders and stating causal assumptions. Matching analysis to question type is a coherence requirement — "[a]djusting for confounders in a descriptive study does not make sense, while failing to fully address the necessary causal assumptions does not make sense if evaluating the effect of an intervention."
- For observational studies explicitly interested in causal questions, report findings as causal "with the caveat that multiple assumptions are necessary", a more transparent approach that helps readers determine whether the inferences are reasonable. When the primary question is causal, Labrecque & Kezios, as the editorial reports, "suggest not focusing on reporting associations", because they "are not related to the question at hand, contradict the true implications of the research findings, and are disconnected from the methods needed to make valid causal inferences."
- Separate the idea of the **causal effect** (the true but unobservable effect of treatment) from the **estimated causal effect** (the effect that we estimate using statistical analysis combined with the necessary causal assumptions, which may or may not represent the causal effect); certain assumptions are required to map from the estimation to the true effect. Using the vitamin-B-supplementation / dementia example: if researchers did not have all the covariates needed to adjust for confounding, they "should just be transparent about that limitation," and readers could then decide whether their estimated causal effect is likely to be a good representation of the true causal effect.

## Results
The editorial's stance and recommendations:

- As researchers and *BMJ* editors, the authors "find these recommendations compelling." They observe a frequent mismatch between the desire to obtain causal inferences and the challenges of communicating that work to a broad, generalist audience; as a result researchers "frequently temper their language, framing causal questions in terms of associations to avoid overinterpretation, but at the cost of obscuring their true scientific intent." Labrecque & Kezios's approach lets researchers "remain honest with their intent and maintain caution... while not obfuscating what researchers have done."
- Following the guidance should yield greater clarity about what researchers really want to know and why they did what they did, and allow for more candid limitations sections in which authors can highlight assumptions they think held, those that were weaker, and how to improve estimation going forward.
- Causal inference in observational research "is becoming more mainstream, and researchers need guidance on how to use newer methods and how to present their findings." The RMR papers serve "not only as illustrations of how to perform rigorous studies evaluating causal questions, but also how to responsibly report the findings while being true to the researchers' intent and maintaining appropriate restraint." The editors look forward to more RMR papers that highlight these topics and to original research in *The BMJ* and other journals making use of their guidance.

<!-- no figures extracted; this editorial is text-only (no figures or tables). -->
## Limitations
As a commissioned editorial it does not undertake an empirical study or develop methodology, and is explicitly "[c]ommissioned; not externally peer reviewed." It endorses the cited RMR papers' guidance rather than independently validating it, and (consistent with that guidance) does not claim that adopting causal language by itself makes any estimate causal — the underlying causal assumptions must still be argued.

## Connections
- [src-labrecque-2026-how-and-when-to-use-causal-and-associational-language](src-labrecque-2026-how-and-when-to-use-causal-and-associational-language.md) — the linked RMR paper this editorial most directly endorses (causal vs associational vs estimated-causal-effect language).
- [src-dahabreh-2024-causal-inference-effects-of-interventions-observational-studies-medical-journals](src-dahabreh-2024-causal-inference-effects-of-interventions-observational-studies-medical-journals.md) — the parallel *JAMA* causal-inference framework; the *BMJ* and *JAMA* pieces are companions in the broader movement.
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) — target trial emulation, the design framework behind the two TTE RMR papers the editorial highlights (Fu et al.; Cashin et al. / TARGET).
- [src-hernan-2020-what-if-ch22-target-trial-emulation](src-hernan-2020-what-if-ch22-target-trial-emulation.md) — TTE textbook treatment; immortal person time is the pitfall the editorial cites Fu et al. as avoiding.
- [immortal-time-bias](../pitfalls/immortal-time-bias.md) · [target-trial-emulation](../methods/target-trial-emulation.md) · real-world-evidence · reporting-guidelines — concepts (the last two are forward-refs).

## Common confusions
- **Estimand vs Estimator vs Estimate** (Disambiguation Dictionary) — the editorial's "causal effect" (true, unobservable) vs "estimated causal effect" (estimate + causal assumptions) distinction is this row applied to reporting language.
- **Identification vs Estimation** (Disambiguation Dictionary) — the editorial's point that "certain assumptions are required to map from the estimation to the true effect" covers the identification step.

## Quotes
> "researchers frequently temper their language, framing causal questions in terms of associations to avoid overinterpretation, but at the cost of obscuring their true scientific intent." (p. 2)

> "Our experience suggests that there is often a mismatch between the desire to obtain causal inferences and the challenges of communicating that work to a broad, generalist audience." (p. 2)

## Open Questions
- This editorial bundles the *BMJ* RMR causal-inference papers (TTE: Fu et al., Cashin / TARGET; language: Labrecque & Kezios) — several of which (e.g., TARGET in batch-1 Group B) are themselves ingest candidates; worth cross-linking once those pages exist.
- The *BMJ* (this editorial) and *JAMA* (the Dahabreh & Bibbins-Domingo framework, ref 16) are moving in parallel on causal-inference reporting — will the two journal families converge or diverge in how they operationalize causal language? (The vault's [src-flanagin-2024-proposed-causal-inference-framework-jama-network-journals](src-flanagin-2024-proposed-causal-inference-framework-jama-network-journals.md) Editor's Note is the JAMA-side counterpart, though it is not itself referenced by this editorial.)

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

<details>
<summary>Maintenance history</summary>

- 2026-06-09/10 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 12 fixes applied across campaign: F1 'causal evidence' → 'causal inferences'; F2 reworded TTE inline quote boundaries; F3 modal 'can' → 'could'; F4 restored active voice in parenthetical definition; F5 restored dropped 'how to' in quote; F6 removed editorializing 'a dual purpose'; F7 restored two dropped qualifiers in closing sentence + residual pronoun corrected; F8 removed unsourced estimand: ATE from frontmatter; NEW-1 singular 'challenge' → plural 'challenges'; NEW-2 'the estimated' → 'their estimated'; R1 tense 'hold' → 'held' per PDF past tense; residual fixes + log consolidation in confirming round. status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-21 — [hardening-sweep] (full-80 batch3, audit-only — status stays ai-verified): clean. 1 visual finder candidate triaged → refuted: §Identification "readers could then decide whether…" vs source "Readers then could decide…" is a word-order difference, but the clause is unquoted wiki paraphrase (only "should just be transparent about that limitation," is quoted), within paraphrase latitude — not a verbatim-quote violation. No fix. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch3.md`.
- 2026-06-22 [stale-reverify / cross-verify]: full-range cross-verify (re-verify C; verifier codex(gpt-5.5); converged round 2). 1 fidelity fix: §Limitations verbatim quote "commissioned; not externally peer reviewed." → "[c]ommissioned; not externally peer reviewed." — the source ("Provenance and peer review: Commissioned; not externally peer reviewed.") capitalises Commissioned; the bracket marks the editorial case-change of this mid-sentence verbatim quote. Report: `_meta/audit-reports/2026-06-22-reverify-c-full-range.md`. Stays ai-verified.

</details>
