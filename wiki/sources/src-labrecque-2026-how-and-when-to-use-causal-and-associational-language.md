---
title: "How and When to Use Causal and Associational Language"
type: source
tags:
  - causal-inference
  - observational
  - methods-paper
  - causal-language
  - association
  - descriptive
  - prediction
created: 2026-06-02
last_updated: 2026-12-29
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-09
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources:
  - labrecque2026howwhenuse
citation_key: labrecque2026howwhenuse
study_design: methods-paper
doi: 10.1136/bmj-2025-085749
paradigm: hybrid
estimand: ATE
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1136/bmj-2025-085749](https://doi.org/10.1136/bmj-2025-085749)

# How and When to Use Causal and Associational Language

## TL;DR
Labrecque & Kezios (*BMJ*, 2026) argue that when the underlying research question is causal, using causal language ("causal effect") is not merely preferable but *necessary* — associational language cannot articulate a causal question and creates unresolvable problems for discussing bias. They classify research questions as descriptive, predictive, or causal, and give concrete, section-by-section guidance (Table 1 + Fig 1 decision flowchart) on when to use "causal effect", "association", and "estimated causal effect".

## Background
Research questions fall into one of three categories — descriptive, predictive, or causal. Over the past decade there have been repeated calls to use causal language when the underlying question is causal, yet researchers commonly avoid it; a recent random sample of articles from five top epidemiology journals found that 69% appeared to have causal goals but used non-causal language (e.g., "association", "risk factor", "linked to", "related to") in the research question (Kezios). The paper clarifies why, when the underlying question is causal, causal language is *necessary*, and proposes guidelines for the often-misused terms "causal effect", "association", and "estimated causal effect". It builds on recent advice (Hernán's "C-word"; Dahabreh & Bibbins-Domingo) about which sections of an article should carry causal language.

## Methods
A conceptual / guidance paper (*BMJ* Research Methods and Reporting). The argument proceeds through:

- **What associations are and how they arise.** An association is a relationship between two variables. Many different associations exist between two variables (crude, adjusted for one covariate set, adjusted for another) and these are *different statistical estimands*; the phrases "the association" / "an association" lack precision. Excluding chance, an association can arise because one variable causes the other (causation), the two share a common cause (confounding), a common effect of the two has been conditioned on (selection / collider bias), or measurement error that is in some way correlated. Saying two variables are "associated" states that at least one such mechanism is present without committing to which.
- **A fictional dialogue (Box 1)** between coauthors showing that a goal stated as "estimate the association" is ambiguous (which adjusted association? — in the example, the vitamin-B / dementia association adjusted for "age, sex, baseline cognition, apolipoprotein E, and education level") and that causal research questions cannot be articulated with associational language.

Two specific problems are developed:

- **Issue 1 — research questions should come before the methods.** Because the adjustment set is chosen as part of the methods (and may depend on a causal graph that is itself determined by the research question), it cannot be specified a priori in the research question. "A causal effect is defined without reference to what is being adjusted for"; an associational question that names an adjustment set lets the methods drive the research question.
- **Issue 2 — questions about associations make it difficult to talk about bias.** If the research question *is* the associational risk difference adjusted for a specified list of variables, and the analysis estimates exactly that, then by construction there can be no unmeasured confounders for that estimand — so one cannot coherently discuss unmeasured confounding. Framing the question as the *causal* risk difference (no adjustment set named) restores the ability to discuss uncontrolled confounding.

## Identification
The "simple way forward" is to use causal and associational language *together*, each where appropriate (Table 1):

- **"Causal effect"** — the true, unobservable causal effect. Use in the introduction (the goal), the methods (the quantity the methods target), and the discussion (potential bias between the true and estimated effect).
- **"Association" (or other non-causal terms)** — the relationship between variables without any reference to causal assumptions. Use in the methods (the value the estimator will return), the results (describing the estimates produced), and the discussion (describing the estimate before considering the validity of the causal assumptions).
- **"Estimated causal effect"** — the estimated association *in conjunction with* causal assumptions. Use in the discussion when interpreting the estimate; this must include a critical evaluation of how violations of the causal assumptions would bias the estimated causal effect.

Table 1 illustrates all three on one scenario (vitamin B supplements / 5-year dementia risk): the **causal effect** — "Our objective was to estimate the causal risk difference of the effect of taking vitamin B supplements on 5-year dementia risk"; the **association** — "After adjusting for confounding from measured variables, the associational risk difference in 5-year dementia risk... was -5%"; and the **estimated causal effect** — "The estimated causal risk difference of the effect of vitamin B supplements on 5-year dementia risk was -5%. This estimate relies on causal assumptions that cannot be verified."

This maps onto the identification logic: the *causal effect* is the (causal) estimand; the *association* is the statistical estimand / what the estimator returns; the *estimated causal effect* is the association reinterpreted causally *only when the identifying assumptions hold*. The authors posit that positivity and consistency are more often ignored than exchangeability / confounding. (Frontmatter `estimand: ATE` reflects the paper's illustrative vitamin-B / dementia example — a causal risk difference; the paper itself is estimand-general, as its subject is language rather than any specific estimand.)

A key qualification: **"Asking a causal question does not mean the estimate will be causal."** Stating a research question in causal terms does not, by itself, license a stronger causal interpretation of the result; only strong evidence that the causal assumptions are satisfied can. Randomised trials can provide some of this evidence, particularly with blinding, perfect adherence and no loss to follow-up, but randomised designs cannot guarantee unbiased estimates either; when assumptions are not guaranteed by design, the analyst must argue from substantive knowledge, causal graphs, bias analyses, triangulation, and negative controls.

The authors frame the avoidance of causal language as an unjustified double standard: researchers "openly profess to pursuing predictive goals without having to guarantee the performance of their prediction models a priori" and pursue descriptive goals "without having to guarantee that their estimates come from a random sample of their target population," yet "this freedom appears to not extend to causal questions." They revisit the Petitti–Savitz exchange (1990–91), in which Petitti commented that the research question of Savitz et al was not incorrect but "may promise more than an observational study can deliver" and suggested associational language be used instead — and counter with the framing question: "Is a research question a promise of what we can deliver, or is it simply an expression of what we want to know?" Causal belief is ultimately a matter of degree: "Roughly speaking, the degree to which it can be convincingly argued that the causal assumptions are satisfied and that any bias present is minimal, is the degree to which one should believe a result is causal."

## Results
There are no empirical effect estimates (the vitamin-B-supplements / dementia example is illustrative). The deliverables are the guidance table and decision flowchart, and the central claims:

- When the underlying question is causal, **causal language is necessary** (not just preferable); associational language used for a causal question makes the question unclear and "leads to unresolvable issues".
- **Use both causal and associational language**, each in the appropriate section of the article, per Table 1.
- **Stating a research question as causal does not allow a stronger causal interpretation** of the result or estimate; only strong evidence in support of the causal assumptions can.
- Associational / non-causal language is appropriate for **descriptive** questions (comparisons between groups; clearest with terms like "characterise", "describe", "document", "differences", "distributions", "patterns", "trends", "summarise") and **predictive** questions (clearest with prediction terms like "classify", "forecast", "predict", "predictive performance", "prognostic", "risk score", "risk stratification"); for prediction, "association" may be less warranted, because "the overarching goal of prediction is not about estimating or interpreting associations between variables... but instead to produce the most valid and precise prediction" (covariates chosen to maximise predictive performance, not to control confounding). Causal aims are instead signalled by terms such as "affect", "cause", "effect", "impact", "influence", "(hypothetical) intervention", and "lead to"; the first five of these are listed as terms to avoid in the study aim of descriptive / predictive questions.
- Potential benefits of causal language: it may clarify the inherent goal of the research and encourage adoption of suitable frameworks (the Causal Roadmap, Target Trial Emulation), which would likely improve study conduct and transparent reporting, and which emphasise the assumptions required for causal inference, including positivity and consistency.

## Figures

### Table 1 — definitions and suggested use of causal / associational language (p. 3)

![Table 1 — definitions and suggested use of causal/associational language](../source-figures/labrecque-2026-how-and-when-to-use-causal-and-associational-language/curated/table-1-page-3.png)

*Labrecque & Kezios (2026), BMJ 2026;392:e085749, Table 1, p. 3: Definitions and suggested use of the phrases "causal effect," "association," and "estimated causal effect" in research articles.*

*Table from Labrecque and Kezios (2026), [original source](https://doi.org/10.1136/bmj-2025-085749). © its authors or publisher; not covered by this repository's licence.*

### Fig 1 — causal / descriptive / predictive decision flowchart (p. 4)

![Fig 1 — causal/descriptive/predictive decision flowchart](../source-figures/labrecque-2026-how-and-when-to-use-causal-and-associational-language/curated/fig-02-page-4.png)

*Labrecque & Kezios (2026), BMJ 2026;392:e085749, Fig 1, p. 4: for a research goal that is causal, descriptive, or predictive, the chart gives example phrases, terms that signal the intent, and terms to avoid in the study aim. Content also captured in prose under ## Results / ## Identification.*

*Figure from Labrecque and Kezios (2026), [original source](https://doi.org/10.1136/bmj-2025-085749). © its authors or publisher; not covered by this repository's licence.*

## Limitations
The authors frame caveats rather than formal limitations:
- They caution that, in their experience, researchers and readers often find it difficult to differentiate descriptive from causal research questions once covariate adjustment is used, especially when similar language ("association") frames both; they therefore encourage articulating descriptive questions with specific descriptive language and being clear about the role covariate adjustment has. Descriptive questions "may also sometimes include adjustment variables in the research question without running into the issues pointed out in box 1 if the adjustment variable is part of the research question and not selected to address a nuisance such as confounding" — e.g., asking for "age adjusted dementia risk" between people with and without a high school diploma.
- They acknowledge the reasonable concern that permitting causal language could lead readers to over-interpret results as more causal than warranted — addressed by the "estimated causal effect" terminology and by insisting that a causal interpretation requires evidence that the assumptions hold, not merely a causal phrasing of the question.
- The guidance concerns *language*; it does not itself establish that any particular study's causal assumptions hold.

## Connections
- [src-dahabreh-2024-causal-inference-effects-of-interventions-observational-studies-medical-journals](src-dahabreh-2024-causal-inference-effects-of-interventions-observational-studies-medical-journals.md) — companion *JAMA* guidance, cited by this paper as recent advice on which sections of an article should carry causal language; this *BMJ* paper's stated contribution is complementary — specifying *which quantities* should be referred to with causal vs non-causal language within those sections.
- [src-hernan-2020-what-if-ch3-observational-studies](src-hernan-2020-what-if-ch3-observational-studies.md) — confounding / exchangeability and the no-unmeasured-confounding assumption underlying "estimated causal effect".
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) — selection / collider bias, one of the non-causal sources of an association.
- [src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams](src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams.md) — correlated measurement error, another non-causal source of an association.
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) — Target Trial Emulation, named as a framework that adopting causal language encourages.
- [positivity](../assumptions/positivity.md) (assumes) · [consistency](../assumptions/consistency.md) (assumes) · [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — the identifying assumptions the "estimated causal effect" interpretation depends on.
- [confounding](../concepts/confounding.md) · [selection-bias](../concepts/selection-bias.md) · measurement-error · descriptive-research · prediction — concepts (measurement-error, descriptive-research, prediction are forward-refs).

## Common confusions
- **Estimand vs Estimator vs Estimate** (Disambiguation Dictionary) — the paper's three-term scheme partly maps onto this distinction: "causal effect" = the (causal) estimand, "association" = the statistical estimand / what the estimator returns, "estimated causal effect" = the estimate interpreted under causal assumptions.
- **Confounding vs Selection bias** (Disambiguation Dictionary) — both are non-causal sources of an association, but confounding is a shared cause (open backdoor path) whereas selection / collider bias is conditioning on a shared effect; the paper lists them as distinct mechanisms by which an association arises.
- **Identification vs Estimation** (Disambiguation Dictionary) — "[a]sking a causal question does not mean the estimate will be causal": an association (statistical estimand) is estimated; whether it *identifies* the causal effect is the separate question of whether the identifying assumptions hold.

## Quotes
> "When referring to the causal quantity of interest (ie, the causal estimand), causal language should be used because it refers to the true causal effect, not an estimated effect. When referring to the relationship between variables without any causal assumptions, non-causal or associational language should be used because it does not distinguish between associations due to causation, confounding, selection bias, or measurement error." (p. 2)

> "Stating a research question as causal does not allow for a stronger causal interpretation of the result or estimate; only strong evidence in support of the causal assumptions can lead to a stronger causal interpretation." (Summary points, p. 1)

## Open Questions
- Fig 1 (the causal / descriptive / predictive decision flowchart) and Table 1 (term-by-section language guidance) are now both in the `## Figures` section (Table 1 backfilled 2026-06-09 per Convention 11 v2.3); their content is also captured in prose here.
- How does the descriptive / predictive / causal trichotomy interact with the Dahabreh 6-question framework and the TARGET reporting statement — could a unified, section-by-section language + estimand checklist be assembled for JAMA/BMJ authors?

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

<details>
<summary>Maintenance history</summary>

- 2026-06-09 — [table-backfill]: Backfilled 1 Docling-detected-but-not-copied table (Table 1 p.3, the causal / associational language guidance table) as a PNG render → `curated/`; added the `## Figures` entry + `manifest.json` `figures[]` entry (Convention 11 v2.3 dropped-table-backfill case), and updated the prior `## Figures` provenance comment + `## Open Questions` note that had flagged this table as not-yet-extracted. Rendered from the Docling element bbox via PyMuPDF (BOTTOMLEFT→top-left clip); the verbatim caption + cell text cross-checked ≥2× (Docling grid + visual render + pdftotext) plus an independent Opus image-correspondence subagent check. Content augmentation — `status` stays `audit-passed`; `last_updated` → 2026-06-09. Verification ladder: L3.
- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 6 fixes applied: restored "Roughly speaking," qualifier in degree-of-causal-belief quote (LAB-D4-01); corrected "is itself a poor fit" to hedged "may be less warranted" per source (LAB-D5-01); expanded descriptive signal-term list from 4 to 8 per Fig 1 (LAB-D3-01); expanded predictive signal-term list from 3 to 7 per Fig 1 (LAB-D3-02); restored truncated quote "of their target population" (NEW-1); corrected manifest idx 0-3 attribution to include co-author Kezios (LAB-D7-01). status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-21 — [hardening-sweep] (full-80 batch4, audit-only — status stays ai-verified): 1 attribution fix + 1 refute. Fix: §Background Petitti–Savitz exchange reworded from "Petitti argued … recommended associational language" to the source's hedged "Petitti commented that … suggested associational language be used instead" (the source uses "commented" / "suggested", not the stronger "argued" / "recommended"; verbatim-attribution fidelity). Refuted: a finder flagged the "69% of papers" sentence as citing refs 5+6 — but that sentence cites only ref 5 (Kezios); no change. Beyond-cosmetic (attribution verbs) → page appended to `cross-verify-queue.md` (stale-reverify); GPT /cross-verify deferred to the end-of-run stale-reverify phase. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch4.md`.

</details>
