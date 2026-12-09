---
title: "Causal inference on human behaviour"
type: source
tags:
  - causal-inference
  - observational
  - triangulation
  - confounding
  - collider
  - effect-heterogeneity
  - interference
  - IV
  - review
created: 2026-06-21
last_updated: 2026-06-22
status: cross-verified
sources:
  - bailey2024causalinferencehuman
citation_key: bailey2024causalinferencehuman
study_design: commentary
doi: 10.1038/s41562-024-01939-z
audit_scope: facts-only
audited_on: 2026-06-21
audited_by: opus-confirming-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1038/s41562-024-01939-z](https://doi.org/10.1038/s41562-024-01939-z)

# Causal inference on human behaviour

## TL;DR

A non-technical, interdisciplinary review identifying six major challenges to causal inference on human behaviour (ambiguous causal language, statistical under- or over-control, effect heterogeneity, interference, timescales of effects, and fat-handed/complex treatments) and arguing that methods optimized for one challenge frequently exacerbate others. The authors advocate clearly specified research questions and a triangulation approach comparing causal estimates from (quasi-)experimental and observational research in light of theory and assumptions.

## Background

The paper brings together perspectives from economics, epidemiology, political science, psychology, neuroscience, and sociology. It notes that many human behaviours and experiences are difficult or impossible to manipulate in controlled settings, yet their causal mechanisms are central research questions across these fields. Advances in causal inference methodology and the increasing availability of longitudinal data hold potential for causally informative analyses from observational data, but the authors argue that the challenges are more numerous and interconnected than researchers typically appreciate.

The paper focuses on longitudinal data because the authors view methodological advances in longitudinal analysis as offering partial solutions. The paper resulted from a cross-disciplinary workshop funded by the Jacobs Foundation and CIFAR.

## Methods

This paper does not report empirical methods. Instead, it presents a conceptual taxonomy of six interrelated challenges to causal inference on human behaviour and proposes a triangulation framework as a general approach.

### Taxonomy of challenges

The paper identifies six "major challenges":

1. **Failing to ask appropriately specific research questions** (Box 2). The authors distinguish backward/reverse causal questions ("Why are some people happier than others?") from forward causal questions ("What are the economic returns to completing an additional year of schooling?"), noting that only the latter maps onto a well-defined causal effect. They cite the Many Analysts Project (Silberzahn et al., 2018, ref 67) as illustrating how ambiguity in research questions contributes to variability in effect estimates. The reanalysis by Auspurg and Brüderl (ref 68) showed that restricting analyses to those interpreting the same causal question substantially narrowed the variability of estimates.

2. **Under-control** (Box 3). Omitted confounders threaten causal inferences from observational studies. The authors argue that for human behaviour, the cumulative impact of omitted confounders "could indeed rarely be ignorable" (p. 1450), citing Cinelli and Hazlett (ref 22) on quantifying bias from multiple omitted confounders. They note that even when confounders are known, measurement quality limits causal inference, and model misspecification (e.g., failure to account for measurement error) can bias estimates even with sufficient confounder measures.

3. **Over-control** (Box 4). Controlling for mediators biases total effect estimates; controlling for colliders introduces collider bias. The authors use the happiness-health example: controlling for sleep quality is problematic because it is plausibly both a confounder and a mediator, and "thus cannot be used to recover the effect of happiness on health without additional information" (p. 1451). They cite the police use-of-force example from Knox, Lowe, and Mummolo (ref 33) as a real-world collider bias case: being stopped is a collider influenced by both perceived race and criminal activity.

4. **Effect heterogeneity** (Box 5). Average treatment effects may fail to describe many individuals in a heterogeneous population. The failure to model heterogeneity across covariates, individuals, or time can lead to biased estimates of average causal effects under some conditions (refs 36-38). Effect heterogeneity also complicates interpreting conflicting findings, as researchers cannot distinguish bias, heterogeneity, and random variation in the absence of a strong causal design.

5. **Interference** (Box 6). Most causal inference techniques assume the absence of interference (also called spillover or contamination), meaning one individual's potential outcome is unaffected by others' treatment status (Rubin, 2005, ref 39). The authors note that in studies of human behaviour where individuals interact (e.g., school or social settings), this assumption is often violated. They cite sibling spillover research (refs 40-42) showing that educational experiences appear to affect siblings' choices and outcomes.

6. **Timescales of effects** (Box 8) and **fat-handed/complex interventions** (Box 7). The timing of measurement relative to intervention can miss or obscure effects. Fat-handed interventions alter not only the treatment but also other variables; the authors argue that psychological constructs (e.g., "happiness") are especially prone to this problem because they are "often unclearly or ambiguously defined, or conceptually overlap with other constructs" (Bringmann et al., ref 51, cited at p. 1453). The paper discusses how the consistency assumption may be violated when the causal variable is not directly manipulable (citing Robins et al. 2003, ref 45, and VanderWeele & Hernán 2013, ref 46, as representing the view that this renders the question ill-defined, versus Pearl 2018, ref 47, who maintains such effects can be well defined).

### Proposed triangulation framework

The paper proposes a triangulation approach (Fig. 1) with three interconnected elements: (1) estimates from observational data, (2) impacts of well-defined (but likely fat-handed) interventions, and (3) theoretical assumptions. The framework calls for comparing estimates across identification strategies and reasoning through convergences and divergences in light of tentative theories. The authors illustrate with the example of estimating the effects of cognitive skills on educational and occupational success. They describe a within-study comparison approach that sometimes finds converging (refs 89, 90) and other times diverging (ref 91) results, arguing that understanding what set of plausible explanations best accounts for variation in estimates is key. They note structural models — formal models of behaviour making predictions about future experiments — as a worthy aspiration (citing Todd and Wolpin 2006, ref 99, who validated a model of schooling decisions using a randomized experiment).

## Identification

The paper does not develop a formal identification strategy. It reviews identification challenges across multiple frameworks. Relevant assumptions discussed include:

- **No unmeasured confounding** (conditional exchangeability): the paper argues this is rarely satisfied for human behaviour studies because "the cumulative impact of those omitted confounders (including their higher-order interactive effects) could indeed rarely be ignorable" (p. 1450).
- **No interference (SUTVA)**: discussed as frequently violated in behavioural research with interacting individuals.
- **Consistency**: discussed in the context of fat-handed interventions and ill-defined treatments, noting the debate between the view that effects of non-manipulable variables are ill-defined (Robins et al. 2003; VanderWeele & Hernán 2013) and the view that they can be well defined (Pearl 2018).
- **Exclusion restriction**: discussed briefly in the instrumental variable context (the happiness-intervention example, p. 1453).

## Results

The paper does not report quantitative results. Its core substantive conclusions are:

1. Methods optimized for one challenge frequently exacerbate other problems. "Sceptics with strong priors on either side of a scientific disagreement can offer plausible reasons why any study or set of similar studies presenting evidence against their position should not convince them of the opposite view" (p. 1453).

2. Clearly specified research questions are necessary for credible causal estimates. A clearly specified cause, effect, timescale, and population of interest are necessary, though the research question of interest may be broader.

3. Observational work should be discussed in terms of its implications for causal theories "in a continuous, not a binary manner" (p. 1454). The authors argue against the norm of deliberately avoiding causal language in non-experimental research, citing Hernán (2018, ref 18) on "the C-word."

4. The proposed triangulation approach allows systematic investigation of theoretical and methodological factors that might lead estimates to converge or diverge across studies.

5. Under triangulation, "no single study is definitive" and "evidence from a wide variety of sources is admissible" (p. 1456).

## Figures

### Figure 1 (p. 1455)

The paper contains a single figure: "A framework for triangulating on causal effects." It is a schematic diagram showing three boxes — "Estimates from observational data" (left), "Impacts of well-defined interventions" (top), and "Refine assumptions and theory" (right) — connected by labelled arrows: "Compare" (between observational estimates and interventions), "Inform" (from both empirical boxes to theory), and theory informing study designs (from theory back to both empirical boxes). Caption text: "Designs of intervention and observational studies should be theory informed, and the results of interventional and observational studies need to be compared as well as to be interpreted in light of and to inform theory."



## Limitations

The authors do not state explicit limitations of the paper. However, several scope limitations are evident from the text:

- The review is deliberately "non-technical" and does not provide formal treatment of any of the challenges or solutions discussed.
- The focus on longitudinal data means that challenges specific to cross-sectional or purely experimental settings receive less attention.
- The triangulation framework is illustrated with a qualitative running example (cognitive skills and educational success) rather than formal quantitative implementation guidance.
- The authors note that triangulation "will not necessarily provide a simple satisfactory answer" to broad causal questions (p. 1456).

## Connections

- [src-lawlor-2017-triangulation-aetiological-epidemiology](src-lawlor-2017-triangulation-aetiological-epidemiology.md) — the paper cites Munafò and Davey Smith (2018, ref 77) on triangulation; Lawlor et al. (2017) is a foundational triangulation paper in epidemiology. Bailey et al.'s triangulation framework shares the core logic but emphasizes the comparison of experimental and observational estimates, whereas Lawlor et al. frame triangulation more broadly across study designs with different bias structures.
- [src-shapland-2024-quantitative-evidence-triangulation](src-shapland-2024-quantitative-evidence-triangulation.md) — quantitative evidence triangulation methods; the Bailey et al. framework is qualitative/conceptual in comparison.
- [src-gutierrez-2025-evidence-triangulation](src-gutierrez-2025-evidence-triangulation.md) — another triangulation framework; can be compared on how triangulation is operationalized.
- [src-hernan-2018-c-word-scientific-euphemisms](src-hernan-2018-c-word-scientific-euphemisms.md) — Bailey et al. cite Hernán (2018, ref 18) directly, arguing that avoiding causal language in observational research is counterproductive.
- [consistency](../assumptions/consistency.md) (assumes) — the paper discusses the consistency assumption in the context of fat-handed interventions and multiple versions of treatment.
- [vague-intervention](../pitfalls/vague-intervention.md) — the discussion of fat-handed interventions and ill-defined psychological constructs directly parallels the vague-intervention pitfall.
- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) — the under-control challenge maps onto the confounding framework in What If Ch 7.
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) — the over-control / collider bias challenge maps onto selection bias in What If Ch 8.
- [src-hernan-2020-what-if-ch4-effect-modification](src-hernan-2020-what-if-ch4-effect-modification.md) — the effect heterogeneity challenge connects to effect modification.
- [src-munafo-2017-collider-scope](src-munafo-2017-collider-scope.md) — the paper's discussion of collider bias in police use-of-force data and study participation is related.

## Common confusions

This paper's content touches several disambiguation dictionary pairs:

- **Confounding vs Selection bias**: the paper discusses under-control (confounding) and over-control (collider/selection bias) as distinct challenges, noting that the same variable (e.g., sleep quality) can be both a confounder and a mediator, complicating the choice of what to control for. This aligns with the dictionary's distinction: confounding arises from shared causes (open backdoor path); selection bias arises from conditioning on a shared effect (collider).

- **Effect modification vs Interaction**: the paper discusses effect heterogeneity as a distinct challenge, noting that average treatment effects may not describe individuals in a heterogeneous population. While the paper does not use the formal effect modification vs interaction distinction (Hernán-Robins 2020 Ch 4-5), its discussion of heterogeneity across subgroups, time, and contexts is closely related.

- **ATE vs ATT**: the paper discusses how a focus on "average causal effects" provides a "simple summary" but may fail to capture individual-level heterogeneity. The paper uses the term "average treatment effect" or "average causal effect" without formally distinguishing ATE from ATT.

- **Estimand vs Estimator vs Estimate**: the paper defines "estimand" and "estimate" in Box 1 (Glossary) in terms consistent with the dictionary's three-way distinction, though it does not use the specific Hernán-Robins Ch 10 formalization.

- **Identification vs Estimation**: although the paper does not use these exact terms to draw the distinction, its core argument that "the capacity of causal inference from observational data is substantially determined by how we design the research, not solely by advanced statistical techniques" (p. 1453) implicitly separates the identification problem (research design, assumptions, confounding structure) from the estimation problem (statistical techniques applied to data).

## Quotes

> "Making causal inferences regarding human behaviour is difficult given the complex interplay between countless contributors to behaviour, including factors in the external world and our internal states." (p. 1448)

> "As can be seen in various formulas that quantify the bias due to multiple omitted confounders, the cumulative impact of those omitted confounders (including their higher-order interactive effects) could indeed rarely be ignorable." (p. 1450)

> "Sceptics with strong priors on either side of a scientific disagreement can offer plausible reasons why any study or set of similar studies presenting evidence against their position should not convince them of the opposite view." (p. 1453)

> "We argue that observational work should be discussed in terms of its implications for causal theories, where the causal implications are judged in a continuous, not a binary manner." (p. 1454)

> "Like others before, we argue that successful examples from the study of human behaviour triangulate a causal effect (or set of causal effects) of interest by considering multiple findings using various identification strategies and reasoning through them in the context of tentative theories and assumptions (Fig. 1)." (p. 1454)

> "Under such an approach, evidence from a wide variety of sources is admissible, and no single study is definitive." (p. 1456)

## Personal Notes

_(user reflection space -- not AI-written)_

## Open Questions

- How does the triangulation framework proposed here relate to the more formalized quantitative triangulation approaches (e.g., Shapland et al. 2024)? Is there a path from this conceptual framework to quantitative implementation?
- The paper argues that constructs in the behavioural sciences are "often unclearly or ambiguously defined" (p. 1453), making fat-handed interventions inevitable. How does this relate to the consistency assumption debate (Robins et al. 2003 vs Pearl 2018)? Under what conditions can causal effects of ill-defined constructs be identified at all?
- The authors mention structural models (formal behavioural models) as a "worthy goal" (p. 1455). How widely has this approach been adopted outside economics? What are the barriers in psychology and neuroscience?

## Wiki Log

- 2026-06-22 — Cross-model re-verify (option-B concurrent-batch re-pass; `/cross-verify`, verifier codex(gpt-5.5)). Three page-locator fixes **p. 1452 → p. 1453** (the exclusion-restriction happiness-IV example in §Identification; the Bringmann ref-51 "unclearly or ambiguously defined" construct phrase in §Methods challenge 6 and §Open Questions) — all three passages sit between the p.1452 and p.1453 running-footers, consistent with bailey's known systematic +1 page-band pattern (cf. the earlier 1455↔1456 catch). `study_design: commentary` retained — the source is labelled a "Review article", but the schema enum has no "review" value and "commentary" is the least-bad fit (flagged as a schema limitation, not a fidelity error). Round-2 reconverged. Report: `_meta/audit-reports/2026-06-22-reverify-b-option-b.md`. Stays `ai-verified`.
- 2026-06-23 [hardening-sweep]: H1 inward-hardening ADR-0009 3-finder sweep (red-line 2 main-agent independent re-verification vs raw PDF extract). **0 finder candidates → swept clean**; no change, no stale-reverify. Consolidated report `_meta/audit-reports/2026-06-23-hardening-sweep-h1-consolidated-clean.md`. Stays `ai-verified`.
- The paper focuses on longitudinal data. How do the challenges and the triangulation framework apply to the intensive longitudinal data (experience sampling, ecological momentary assessment) that are increasingly available in behavioural research?

<!-- ## __ingest_review (transient Tier 1 self-review)

Q1 Source-grounding: YES — every claim in the page traces to the paper's content via page numbers or reference numbers.
Q2 Out-of-source: YES — no external knowledge introduced. Connections section references other vault pages but does not introduce claims not in the source.
Q3 Term-drift: YES — terminology consistent with vault disambiguation dictionary. Used "confounding" and "selection bias" per dictionary distinction; "effect heterogeneity" matches paper's own term; "triangulation" matches vault usage.
Q4 Common confusions: YES — five relevant disambiguation pairs cited and discussed.
Q5 Quantitative fidelity: YES — this is a non-quantitative review paper; the few quoted passages are verbatim from the extract with correct page numbers.
Q6 Negation & qualification fidelity: YES — preserved "could indeed rarely be ignorable" (hedged negative), "will not necessarily provide a simple satisfactory answer" (qualified negative), consistency debate framing ("ill-defined" vs "can be well defined").
Q7 Causal vs associational language: YES — preserved the paper's own careful distinctions (e.g., "is framed as a statistical, not a causal, problem" for question 2; "causally informative" as the paper's own calibrated term).
Q8 Cross-page conflict: NO conflict detected — the triangulation framework is complementary to existing vault pages on triangulation (Lawlor 2017, Shapland 2024, Gutierrez 2025), not contradictory.

Result: 8/8 pass
-->
