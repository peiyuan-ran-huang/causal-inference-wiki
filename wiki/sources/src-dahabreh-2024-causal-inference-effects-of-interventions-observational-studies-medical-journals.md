---
title: "Causal Inference About the Effects of Interventions From Observational Studies in Medical Journals"
type: source
tags:
  - causal-inference
  - observational
  - methods-paper
  - causal-language
  - estimand
  - identification
  - JAMA-guide
created: 2026-06-02
last_updated: 2026-12-29
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-10
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources:
  - dahabreh2024causalinferenceeffects
citation_key: dahabreh2024causalinferenceeffects
study_design: methods-paper
doi: 10.1001/jama.2024.7741
paradigm: hybrid
estimand: ATE
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1001/jama.2024.7741](https://doi.org/10.1001/jama.2024.7741)

# Causal Inference About the Effects of Interventions From Observational Studies in Medical Journals

## TL;DR
Dahabreh & Bibbins-Domingo (*JAMA*, 2024) propose a **6-core-question framework** for deciding *whether and how* causal language and causal interpretation may be used when describing observational studies. It is offered to replace the binary, **randomization-centered criterion** that JAMA and many medical journals use to gate causal language, treating causal interpretation as a graded, assumption-dependent, context-informed judgment rather than an automatic consequence of randomization.

## Background
Many medical journals restrict causal language (e.g., "effect", "causes") to randomized clinical trials (RCTs); current JAMA / JAMA Network Instructions for Authors direct that for non-randomized designs "methods and results should be described in terms of association or correlation and should avoid cause-and-effect wording" (a recommendation also in the *AMA Manual of Style*). The authors give three reasons to revisit this now: (1) decision-makers increasingly seek answers to causal questions that are challenging or impossible to address with trials (e.g., long-term or rare effects, heterogeneity of treatment effects, effects of health-care policies); (2) frameworks for posing causal questions and elaborating the assumptions needed to answer them have been widely disseminated; (3) observational data from multiple sources (registries, health-care claims, electronic health records) are increasingly available, so analyses across sources with different measurement characteristics can support robustness evaluation. They build on the extensive causal-inference literature across medicine, epidemiology, biostatistics, economics, and other social sciences.

## Methods
This is a methodological / framework paper (a *JAMA* Special Communication), not an empirical study. Its "method" is to (a) lay out the challenges inherent in drawing causal inferences from observational studies, (b) critique the randomization-centered criterion for permitting causal language, and (c) propose an alternative framework summarized as **6 core questions**:

1. **What is the causal question?** Frame the question in causal terms, comparing ≥2 well-defined alternatives ("interventions") with respect to clearly defined outcomes of interest, for a specific target population, during a period of follow-up.
2. **What quantity would, if known, answer the causal question?** Specify the *causal estimand* (the causal effect of interest): the population, the interventions/strategies compared, outcome definitions and timing of ascertainment, and the choice of effect measure (e.g., risk difference, relative risk). Formal specification can use mathematical causal models (counterfactual, potential outcome, or structural models) and can be aided by describing the (hypothetical) **target trial**.
3. **What is the study design?** How new data are collected or existing data used — data sources, sampling of individuals and their follow-up, and collection of treatment, covariate, and outcome information over time. Design choices (e.g., the start of follow-up / "time zero" and its alignment with the time eligibility is determined) make the causal assumptions more plausible and facilitate learning about the estimand.
4. **What causal assumptions are being made?** Observational causal inference requires assumptions — e.g., that given the measured covariates there is "no uncontrolled confounding"; other approaches (instrumental-variable, difference-in-differences, regression-discontinuity analyses) require different assumption sets. Causal assumptions are typically untestable with data alone and must be examined on the basis of background knowledge (e.g., clinical knowledge of the treatment-selection process).
5. **How can the observed data be used to answer the causal question, in principle and in practice?** *Identification analysis* asks whether — under the causal assumptions — the estimand can in principle be learned from the data (or only bounded); *statistical analysis* asks how to estimate it from a finite sample with good statistical performance (acceptably low bias, valid confidence intervals). Missing data and measurement error often introduce additional, untestable assumptions.
6. **Is a causal interpretation of the analyses tenable?** A subjective judgment informed by background knowledge and the research context, drawing on multiple sources of evidence — triangulation across analyses or data sources, attempts to falsify the causal assumptions (e.g., negative-control analyses), and quantitative bias / sensitivity analyses.

Across all six questions, background knowledge is integral throughout, not merely a final check at Q6: it "is needed in all steps of the framework, from framing the research question to evaluating the plausibility of assumptions and evaluating whether a causal interpretation is tenable."

(For the relationship between Q5's two layers — identification and estimation — see **## Identification**.)

## Identification
The Supplement (eText + eFigure 1) formalizes Q5 as a chain linking three objects:

- **Causal estimand** — the quantity that, if known, would answer the causal question (e.g., the causal risk difference comparing outcome risk *if all individuals in the population received the new treatment* vs *if all received the control treatment*). It "cannot be directly estimated using the data because we cannot observe the same individuals under all the interventions we want to compare at the same time."
- **Identification analysis** — under explicit causal assumptions, expresses the causal estimand as a function of the observed-data distribution; "this function is the statistical estimand." When point identification is not possible, the estimand may instead be **bounded**. Named identification (or bounding) strategies include g-computation, propensity scores, instrumental variables, difference-in-differences, and regression-discontinuity approaches.
- **Statistical estimation** — applies **estimators** (functions of the observed data) to produce **estimates** of the statistical estimand, requiring good performance (e.g., low or no statistical bias, consistency) and often additional **modeling assumptions** (e.g., correct functional form).

eFigure 1 depicts this flow left-to-right when *reporting* (study question → causal estimand → statistical estimand → statistical methods + data) and right-to-left when *presenting results* (estimates → statistical inference about the statistical estimand → judging whether the causal assumptions support a causal interpretation).

Two stylized worked examples instantiate the chain:

- **Example 1 (RCT).** With treatment well-defined at the individual level (e.g., no interference, no hidden versions, etc.), complete adherence, no missing data, and no loss to follow-up, randomization makes the unadjusted population risk difference equal to the causal estimand; the crude risk-difference estimator is consistent and asymptotically unbiased, and a causal interpretation is tenable *because randomization supports the assumption of no confounding (by measured or unmeasured variables)* (and under perfect adherence to the assigned treatment, this estimand "is both the intention-to-treat and the per-protocol effect of the treatment").
- **Example 2 (observational study, same treatments and outcomes; again complete adherence, no missing data, no loss to follow-up).** The unadjusted risk difference is typically *not* equal to the causal estimand, because of differences between treatment and control groups in pre-treatment covariates that predict the outcome (confounding). Under **no uncontrolled confounding** (given measured covariates) plus a **positivity** condition (sufficient overlap between the two treatment groups), the causal estimand equals the *standardized* population risk difference, estimable either by outcome regression followed by standardization **or** by inverse probability of treatment weighting. Here whether a causal interpretation is tenable "depends critically on the assumption of no uncontrolled confounding," to be examined with background knowledge and quantitative bias analyses.

(Frontmatter `estimand: ATE` records this worked-example estimand — the marginal, whole-population causal risk difference; the framework *itself* is estimand-general.)

## Results
The framework is the paper's deliverable; there are no empirical effect estimates. The principal normative claims:

- The **binary, randomization-centered criterion** for permitting causal language is inadequate for many studies: it does not accommodate precise descriptions of goals, research questions, methods, assumptions, and interpretations; it impedes transparent reporting and critique of methods (without causal language "the description and critique of research methods becomes challenging because the connection between ends (causal goals) and means (research methods) is obscured"); and it risks "allowing inappropriately drawn implicit causal inferences" while prohibiting explicit ones. Using a single study design element (randomization) as the sole criterion also "risks giving the impression of complacency about potential weaknesses that can affect both randomized trials and observational studies." Prohibiting causal language when describing observational studies "does not allow authors to communicate their research goals clearly and fully."
- **"Randomization strengthens the plausibility of a causal interpretation of study results, but randomization alone is not sufficient. Conversely, the absence of randomization does not on its own render a causal interpretation completely untenable."** The judgment of tenability must rest on a context-informed examination of all relevant aspects of design, conduct, and analysis.
- The framework is deliberately **pluralistic**: it does not single out any of the popular frameworks (structural approaches; identification strategies; the target trial framework; the causal roadmap and targeted learning), any specific statistical/epidemiologic/econometric method, or any philosophy of statistical inference (frequentist or Bayesian). It aims to instill intellectual humility and to make disagreements about interpretation explicit and debatable.
- Practically, it licenses causal language to (a) state research questions and goals (Introduction), (b) describe methods and the assumptions under which they yield a causal interpretation (Methods), and (c) reason about the plausibility of assumptions and the degree to which a causal interpretation is tenable while acknowledging its limitations (Discussion) — via an explicit **"if–then" (conditional) structure** (e.g., *if* certain assumptions hold, *then* a causal interpretation of the findings is tenable). The authors frame **two elements as central** to presenting observational studies: first, being explicit about this "if–then" structure; and second, acknowledging that careful, context-informed judgments are needed to evaluate whether the assumptions are plausible and a causal interpretation is tenable.
- The framework redistributes **freedom and responsibility across stakeholders**: for authors it "provides more freedom to express causal goals and assumptions of observational studies, but also entails the responsibility to explicitly discuss and evaluate assumptions and openly acknowledge limitations" and may require additional work (e.g., to report technical details; to conduct triangulation, falsification, and bias analyses); reviewers need familiarity with causal-inference methods plus background knowledge to judge the appropriateness of the methods; readers benefit from clearer communication of causal questions and methods, with technical detail placed in supplements.
- Although framed for observational studies, the framework "can also be applied to randomized trials and may be particularly helpful for pragmatic trials with baseline randomization that otherwise share many characteristics of observational studies" (e.g., nonstandardized follow-up protocols, limited systematic efforts to enhance adherence to the assigned treatment).

## Figures

The three figures live in the article's Supplemental Online Content (eText + eFigures 1–3), not the main text; all three were extracted from the `_Suppl.pdf` via a direct `extract-figures.py` invocation (Docling 2.94.0). Docling's caption auto-matcher returned null for all three (its label regex requires a word boundary before "Figure", which "eFigure" lacks), so `manifest.json` records null captions as wrapper ground truth; the verbatim eFigure titles below were transcribed by hand from the Supplement text layer. All three are stylized schematics of the same estimand → identification → estimation chain described in prose under `## Identification` (eFigure 1 = general; eFigure 2 = RCT worked example; eFigure 3 = observational worked example).

### eFigure 1 (Supplement page 4)
![eFigure 1](../source-figures/dahabreh-2024-causal-inference-effects-of-interventions-observational-studies-medical-journals/raw/fig-01-page-4.png)

*Schematic of the Relationship Between Causal Estimands, Statistical Estimands, and Statistical Analysis Methods Applied to Data. Source: Dahabreh & Bibbins-Domingo (2024), JAMA, Supplemental Online Content, eFigure 1 (p. 4).*

*Figure from Dahabreh and Bibbins-Domingo (2024), [original source](https://doi.org/10.1001/jama.2024.7741). © its authors or publisher; not covered by this repository's licence.*

### eFigure 2 (Supplement page 5)
![eFigure 2](../source-figures/dahabreh-2024-causal-inference-effects-of-interventions-observational-studies-medical-journals/raw/fig-02-page-5.png)

*Relationship between Causal Estimands, Statistical Estimands, and Statistical Analysis Methods/Estimators Applied to Data – Randomized Clinical Trial. Source: Dahabreh & Bibbins-Domingo (2024), JAMA, Supplemental Online Content, eFigure 2 (p. 5).*

*Figure from Dahabreh and Bibbins-Domingo (2024), [original source](https://doi.org/10.1001/jama.2024.7741). © its authors or publisher; not covered by this repository's licence.*

### eFigure 3 (Supplement page 7)
![eFigure 3](../source-figures/dahabreh-2024-causal-inference-effects-of-interventions-observational-studies-medical-journals/raw/fig-03-page-7.png)

*Relationship Between Causal Estimands, Statistical Estimands, and Statistical Analysis Methods/Estimators Applied to Data – Observational Study. Source: Dahabreh & Bibbins-Domingo (2024), JAMA, Supplemental Online Content, eFigure 3 (p. 7).*

*Figure from Dahabreh and Bibbins-Domingo (2024), [original source](https://doi.org/10.1001/jama.2024.7741). © its authors or publisher; not covered by this repository's licence.*

## Limitations
Stated by the authors, mainly under "What the Framework Does Not Do" and "Implications":

- Well-conducted randomized clinical trials "remain the preferred approach for answering causal questions" (p. E1). Observational studies depend more heavily on causal and statistical modeling assumptions than large, well-conducted trials; therefore, "all other study aspects being equal, drawing causal inferences from observational studies is inherently more speculative", though those aspects "are often not equal" (p. E2).
- It does **not** imply that all, or even most, observational studies merit a causal interpretation; for some observational studies that start with causal goals, causal inference may prove impossible and estimates retain only associational interpretations — and many important descriptive and predictive research questions can be answered by observational studies that "do not require causal notions" at all.
- It does **not** address whether a general causal claim is warranted (e.g., whether some exposure is "a cause" of some outcome); it focuses on whether a *particular* observational study can contribute independent, credible evidence about the effects of interventions in a particular population, time, and place. General causal claims instead rest on **evidence synthesis** combining many inputs — "in addition to trials and observational studies comparing interventions — basic science investigations, case reports, noncomparative studies, meta-analyses, and simulation modeling studies, as well as background knowledge" — which lies outside this framework's single-study scope.
- It does **not** cover issues that apply broadly to all empirical research regardless of design (e.g., prespecifying/preregistering analyses, following the principles of reproducible science, sharing research materials).
- Implementation entails complex judgments that require vigilance against cognitive biases; scale-up requires retaining expert reviewers and increased cooperation among editors, authors, and reviewers; complex technical detail may need to move to supplements to preserve readability.

## Connections
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) — the (hypothetical) target trial is named as an aid for specifying the causal estimand (Q2) and as one of the compatible frameworks.
- [src-hernan-2020-what-if-ch10-random-variability](src-hernan-2020-what-if-ch10-random-variability.md) — also treats the estimand / estimator / estimate and identification / estimation distinctions used in Q5 and the Supplement.
- [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md) — outcome regression + standardization (Example 2 estimation path).
- [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) — inverse probability weighting (Example 2 estimation path).
- [src-hernan-2020-what-if-ch3-observational-studies](src-hernan-2020-what-if-ch3-observational-studies.md) — exchangeability / no unmeasured confounding in observational studies (Q4; Example 2).
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) · [positivity](../assumptions/positivity.md) (assumes) · [consistency](../assumptions/consistency.md) (assumes) — identifying assumptions of the worked examples: the first two are stated in Example 2 (exchangeability as "no uncontrolled confounding"); consistency is this wiki's reading of the well-defined treatment ("no hidden versions") in Example 1.
- identification · estimand · [triangulation](../concepts/triangulation.md) · negative-controls · quantitative-bias-analysis — concepts central to the framework (forward-refs).

## Common confusions
- **Estimand vs Estimator vs Estimate** (Disambiguation Dictionary) — the Supplement is built on this three-way distinction (causal estimand → statistical estimand → estimator → estimate); conflating them obscures what "the effect" refers to.
- **Identification vs Estimation** (Disambiguation Dictionary) — Q5 separates whether the estimand is in-principle recoverable from the observed-data distribution (identification; assumes effectively infinite data) from how to recover it in a finite sample (estimation; sampling variability). eFigure 1's two arrows are exactly this distinction.
- **Conditional exchangeability vs No unmeasured confounding** (Disambiguation Dictionary) — the paper uses the "no uncontrolled confounding" phrasing (Example 2, Q4); operationally this is the conditional-exchangeability identifying assumption.

## Quotes
> "Randomization strengthens the plausibility of a causal interpretation of study results, but randomization alone is not sufficient. Conversely, the absence of randomization does not on its own render a causal interpretation completely untenable." (p. E3)

> "The causal estimand cannot be directly estimated using the data because we cannot observe the same individuals under all the interventions we want to compare at the same time. Identification analysis allows us, under explicit causal assumptions, to express the causal estimand as a function of the observed data; this function is the statistical estimand." (Supplement, eFigure 1)

> "Far from being a list of separate items, the framework highlights that multiple interrelated components are needed to report, evaluate, and interpret observational studies." (p. E4)

## Open Questions
- How does this 6-question framework map onto the TARGET reporting statement (Group B) and the "How and when to use causal and associational language" guidance (Paper 2)? Where does estimand-specification discipline overlap across these JAMA-network pieces, and where do they diverge?

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

<details>
<summary>Maintenance history</summary>

- 2026-06-04 [figures-backfill]: Extracted Supplement eFigures 1–3 from `_Suppl.pdf` via `extract-figures.py` (Docling 2.94.0) into `source-figures/dahabreh-2024-causal-inference-effects-of-interventions-observational-studies-medical-journals/`; added the `## Figures` section + `figures_manifest:` and bumped `last_updated` (substantive content addition). Docling's caption auto-matcher returned null for all three (its label regex requires a word boundary before "Figure", which "eFigure" lacks), so `manifest.json` is preserved as wrapper ground truth and the verbatim eFigure titles were hand-transcribed from the Supplement text layer into the `## Figures` captions. Resolves the prior `## Open Questions` eFigure-extraction item.
- 2026-06-04 [reaudit — audit-passed re-certified]: Figure delta certified by a fresh-spawn 2-agent adversarial confirming audit (confirm + refute framings; facts-only scope — image↔eFigure correspondence, verbatim captions incl. the "between"/"Between" case distinction + literal " - " hyphen, attribution, no fabrication, prose consistency) → both agents `overall_pass`, 0 findings. Page remains `audit-passed`; `audited_on` bumped 2026-06-02 → 2026-06-04 to re-establish full-page audit coverage (`last_updated` == `audited_on`). The figure addition is an augmentation (prose unchanged since 2026-06-02), not a substantive rewrite, so `audit-passed` was retained rather than reset to `draft`.
- 2026-06-09 — [fidelity-fix]: eFigure 2 & eFigure 3 titles — restored the source en-dash `Applied to Data – Randomized/Observational` (was a hyphen), confirmed against the supplement PDF (PyMuPDF codepoint U+2013). Content augmentation; `status` stays `audit-passed`; `last_updated` → 2026-06-09.
- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 10 fixes applied: DAH-D3-01 removed fabricated "and selecting appropriate study designs" from Q6 background-knowledge sentence; DAH-D3-02 square brackets → parentheses in causal-goals/research-methods quote; DAH-D3-03 restored missing "drawn" in implicit-causal-inferences quote; DAH-D3-04 "articulating" → "elaborating" per source verb; DAH-D4-01 restored "e.g." / "etc." hedging and "well-defined at the individual level" framing in Example 1; DAH-D4-02 restored "systematic" and "to the assigned treatment" in pragmatic-trials parenthetical; DAH-D4-03 restored "to the assigned treatment" in perfect-adherence clause; DAH-D3-06 restored omitted "in addition to trials and observational studies comparing interventions" in evidence-synthesis quote; DAH-D3-07 restored "to report technical details" in additional-work parenthetical; DAH-D7-01 manifest attribution updated to include co-author Bibbins-Domingo across all 3 figures. Status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-10 — Spot-audit (false-negative guard, fresh Opus auditor vs raw main-text + supplement PDFs): 4 minor paraphrase-fidelity restorations. Restored "(by measured or unmeasured variables)" scope on the RCT no-confounding clause (Example 1, suppl. p.5); restored "counterfactual" in the causal-models list (Q2, main p.E3); restored "research questions" in the inadequacy list (Results, main p.E2); restored "following the principles of reproducible science" in the broadly-applicable-issues list (Limitations, main p.E4). All verified against the actual PDFs (pdftotext on both main-text and supplement). One flagged item skipped: "difference-in-differences" → singular NOT applied (the plural is standard usage and appears in the paper's own main text). status unchanged (audit-passed); last_updated/audited_on → 2026-06-10.
- 2026-06-21 — [hardening-sweep] (full-80 batch3, audit-only — status stays ai-verified): clean. 3 blind finders returned 0 candidates; main-agent ch7-lesson spot-check found 0 multi-year citations and no section/figure cross-ref anomaly. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch3.md`.

</details>
