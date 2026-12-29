---
title: "Transparent Reporting of Observational Studies Emulating a Target Trial—The TARGET Statement"
type: source
tags:
  - causal-inference
  - observational
  - TTE
  - TARGET
  - reporting-guideline
  - target-trial-emulation
  - methods-paper
  - ITT
  - per-protocol
created: 2026-06-02
last_updated: 2026-12-29
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-09
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources:
  - cashin2025transparentreportingobservationalb
citation_key: cashin2025transparentreportingobservationalb
study_design: methods-paper
doi: 10.1001/jama.2025.13350
pmid: 40899949
paradigm: hybrid
estimand: [ITT, per-protocol]
co_published_in: BMJ
co_publication_doi: 10.1136/bmj-2025-087179
co_publication_citation_key: cashin2025transparentreportingobservationale
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1001/jama.2025.13350](https://doi.org/10.1001/jama.2025.13350) · [PubMed 40899949](https://pubmed.ncbi.nlm.nih.gov/40899949/)

# Transparent Reporting of Observational Studies Emulating a Target Trial—The TARGET Statement

## TL;DR
The TARGET Statement (Cashin, Hansford, et al., 2025; *JAMA* Special Communication) is a consensus-based reporting guideline for observational studies that explicitly emulate a target trial to estimate causal effects. It provides a **21-item checklist** organized into 6 sections (abstract, introduction, methods, results, discussion, other information), developed under the EQUATOR framework. Its scope covers observational studies emulating a **parallel-group, individually randomized target trial with adjustment for baseline confounders**; it is a reporting tool, explicitly **not** a risk-of-bias or quality-assessment instrument.

## Background
When randomized trials are unavailable or not feasible, observational (nonrandomized) data can be used in an attempt to emulate a hypothetical pragmatic randomized trial—the target trial. The target trial framework has 2 steps: (1) specifying the causal questions in the form of the target trial protocol defining the causal effect of interest (causal estimand), the key assumptions, and the data analysis plan, and (2) describing how each component of the protocol is mapped to the observational data. When followed correctly, the framework should eliminate some biases due to incorrect use of the observational data (e.g., selection bias from inclusion of individuals after treatment initiation, or other biases that generate "immortal time"), so that investigators can focus on other sources of bias due to the data's limitations (confounding, measurement error, missing data). The framework's value is increasingly recognized by investigators, regulators, research organizations, and journals. However, published studies using the framework have been inconsistently reported, often not reporting key aspects of the target trial protocol. Existing guidelines — STROBE (Strengthening the Reporting of Observational Studies in Epidemiology), RECORD (Reporting of studies Conducted using Observational Routinely Collected Health Data), and their extensions — do not capture some key nuances of target trial emulations, and no specific reporting guidance existed.

## Methods
This is a **reporting-guideline development** paper, not an empirical study. The TARGET guideline was developed according to the EQUATOR (Enhancing the Quality and Transparency of Health Research) guidance, in four stages (detailed methods in the published protocol, Hansford et al. 2023):

1. **Systematic review** of the reporting of published studies that explicitly aimed to emulate a target trial, and of available reporting guidance — which identified **44 items for reporting**.
2. **Two-round online survey** (August 2023–March 2024; **18 expert participants from 6 countries**) to reach agreement on the importance of candidate items and to identify additional items.
3. **Three-day expert consensus meeting** (June 2024; **18 panelists** — methodologists, statisticians, clinical trialists, epidemiologists, clinical researchers, clinicians, evidence-synthesis experts, industry representatives, and journal editors) to establish the final checklist.
4. **Piloting** with potential users (internal n = 13; external n = 95; **total n = 108**; September 2024–February 2025) to ensure acceptability and appropriateness; item wording was finalized after consolidating the piloting feedback.

The 44 candidate items were refined to the final **21-item checklist**.

**The checklist content mirrors the 2-step structure of the target trial framework** (the paper's substance rather than a study protocol of its own): items **6a–h (target trial specification)** and **7a–h (emulation)** are presented side-by-side, covering the 8-component protocol — eligibility criteria (6a/7a), treatment strategies (6b/7b), assignment procedures (6c/7c), follow-up (6d/7d), outcomes (6e/7e), causal contrasts incl. effect measures (6f/7f), identifying assumptions (6g/7g), and data analysis plan (6h/7h). Item 6 specifies the causal estimand; item 7 describes how each component was operationalized with (mapped to) the observational data (items 7g and 7h are further split into i/ii).

## Identification
The checklist's identification content (items 6g/7g) distinguishes the assumptions needed for the two causal contrasts:

- **Intention-to-treat (assignment) effect**: if there are no losses to follow-up, it can be validly estimated under assumptions expected to hold due to the randomized assignment; **additional assumptions are required when there are losses to follow-up** (and, for some estimands, competing events).
- **Per-protocol effect**: correctly estimating it requires **additional assumptions such as the absence of unmeasured baseline or time-varying confounding**.

For the emulation (item 7g.i), because of the lack of randomized assignment, identification of causal effects "likely requires the assumption of exchangeability (comparability) conditional on baseline variables (ie, the assumption that there is no unmeasured confounding conditional on those variables)." The paper's glossary (Table 1) lists example identifying assumptions for the per-protocol effect: (1) within levels of the adjustment variables, groups receiving each treatment strategy at each time have the same counterfactual risk of the outcome (**conditional exchangeability**); (2) for every combination of the adjustment variables there is a nonzero (positive) probability of receiving each treatment strategy at each time (**positivity**); and (3) the treatment strategies are **sufficiently well-defined**.

The checklist also asks authors to report how two recurring complications are handled. For **treatment strategies not distinguishable at time zero** (e.g., timing-of-treatment questions), items 7c and 7h.i request that the classification approach be reported, naming **cloning**, and, for eligibility at multiple times, **emulation of sequential trials**; the design-related-bias mechanics behind these remedies are developed in the sibling page [src-hansford-2026-design-related-biases-target-trial-framework](src-hansford-2026-design-related-biases-target-trial-framework.md). For **competing events**, item 6f asks how they were defined and incorporated into the causal contrasts, and item 7g.i notes that additional conditional-exchangeability assumptions may be required to handle them, alongside loss to follow-up and (for per-protocol effects) nonadherence.

The checklist further specifies how to **report** these emulations. Where cloning or sequential trials are used, item 8 asks the **flow diagram** to give both the number of unique individuals and the total analyzed, with terms such as "person-trials" or "clones" that can help differentiate the numbers analyzed from unique individuals; and for each estimand, item 7h.ii asks authors to describe any **sensitivity analyses** conducted to assess robustness to the choice of operationalizations, assumptions, and analysis — which "may include outcome or population controls and quantitative bias analysis."

## Results
TARGET produced a **21-item checklist** (Table 2), grouped according to the typical structure of an original investigation: **abstract** (item 1), **introduction** (items 2–4), **methods** (items 5–7), **results** (items 8–14), **discussion** (items 15–16), and **other information** (items 17–21). The four headline recommendations are to (1) identify the study as an observational emulation of a target trial; (2) summarize the causal question and the reason for emulating a target trial; (3) clearly specify the target trial protocol (the causal estimand, identifying assumptions, data analysis plan) and how it was mapped to the observational data; and (4) report the estimate obtained for each causal estimand, its precision, and findings from additional analyses to assess the sensitivity of the estimates to assumptions and to design and analysis choices.

**TARGET 21-item checklist (Table 2; item wording condensed):**

| Section | Item | Recommendation |
|---|---|---|
| Abstract | 1a | Identify that the study attempts to emulate a target trial using observational data; state the objectives and briefly summarize the specified target trial. |
| | 1b | Report the data sources used for emulation. |
| | 1c | Summarize key assumptions, statistical methods, findings and conclusions. |
| Introduction | 2 Background | Describe the scientific background of the study and the gap in knowledge. |
| | 3 Causal question | Summarize the causal question. |
| | 4 Rationale | Describe the rationale for emulating a target trial with the available data; cite randomized trials informing the design if applicable. |
| Methods | 5 Data sources | Cite the data sources; for each describe original purpose, type, geographic locations, setting, and time period; describe linkage/pooling if relevant. |
| | 6 / 7 (a–h) | **Side-by-side** target trial *specification* (6a–h) and *emulation* (7a–h): a eligibility criteria, b treatment strategies, c assignment procedures, d follow-up, e outcomes, f causal contrasts (incl. effect measures), g identifying assumptions, h data analysis plan. Item 6 specifies the causal estimand; item 7 describes how each component was operationalized with the data (7g and 7h split into i/ii). |
| Results | 8 Participant selection | Report numbers assessed for eligibility, eligible, and assigned to each treatment strategy; a flow diagram is strongly recommended. |
| | 9 Baseline data | Describe the distribution of baseline characteristics, by treatment strategy. |
| | 10 Follow-up | Summarize length of follow-up and describe reasons for end of follow-up for each treatment strategy and causal contrast. |
| | 11 Missing data | Describe the frequency of missing data in all variables, by treatment strategy when applicable. |
| | 12 Outcomes | Describe the frequency or distribution of each outcome, by treatment strategy. |
| | 13 Effect estimates | Report the effect estimates for each causal contrast with measures of precision, including both absolute and relative measures of effect when applicable. |
| | 14 Additional analyses | Report results of all analyses assessing the sensitivity of the estimates to choices in operationalizations, assumptions, and analysis. |
| Discussion | 15 Interpretation | Provide an interpretation of the key findings. |
| | 16 Limitations | Discuss limitations considering differences between the target trial and its emulation, and the plausibility of assumptions, including baseline confounding due to lack of randomization. |
| Other information | 17–21 | Ethics approval (17); study registration (18); sharing of study data/analytic code/materials (19); funding sources (20); conflicts of interest (21). |

*(The TARGET Checklist is licensed by the TARGET group under the Creative Commons Attribution-NoDerivs [CC BY-ND] 4.0 International license; condensed here for indexing.)*

The **glossary (Table 1)** defines terms used across studies emulating a target trial — causal contrast, causal estimand, confounding, design-related biases, identifying assumptions, and the target trial framework — with explanations adapted from Hernán et al. 2020 (*What If*) and Hernán et al. 2025.

Development metrics: the systematic review identified **44** candidate items; the survey involved **18** experts from **6** countries; the consensus meeting **18** panelists; piloting **n = 108** (13 internal + 95 external). Published in *JAMA* 2025;334(12):1084-1093 (online September 3, 2025).

<!-- no figures extracted; this Special Communication is text-only (0 figure labels in the text layer). The eFigure showing item flow through the 4 development stages lives in the Supplement (out of single-PDF ingest scope). Tables 1 (glossary) and 2 (the 21-item checklist) are transcribed inline in ## Results and ## Identification per the Step 10.0 tables-inline pattern. -->
## Limitations
The authors note the guideline supports comprehensive and clear reporting but **does not describe all settings, methods, and assumptions** that may be required in this evolving field. It focuses on the **most common application** of the target trial framework — emulation of a parallel-group trial with adjustment for confounders — providing the minimum essential items for those studies. It **does not** specifically intend to guide the reporting of target trial emulations that use **instrumental variable estimation or other methods for confounder control** which require additional information. The authors also emphasize that TARGET is a *reporting* tool: it was **not designed to be used as a tool to assess the risk of bias or quality** of a target trial (though improved reporting can facilitate systematic reviewers applying assessment tools such as ROBINS-I), and it should **not** be interpreted as an attempt to prescribe reporting in a rigid format — the order and format for presenting information depend on author preferences and journal style. The authors situate TARGET as built using the target trial framework **alongside the CONSORT and STROBE checklists as a point of departure**, and note the framework's application is **rapidly expanding across study designs, settings, and methods** — anticipating that the guidance will be **updated and extensions developed** as it is applied to new settings.

## Connections
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) (depends-on) — the target trial framework (Hernán et al.) that TARGET operationalizes for reporting; TARGET cites the framework as its foundation (refs 1, 3).
- [src-hernan-2020-what-if-ch22-target-trial-emulation](src-hernan-2020-what-if-ch22-target-trial-emulation.md) — the textbook treatment of TTE; TARGET's glossary explanations are adapted from Hernán & Robins (2020), *What If* (ref 19).
- [src-dahabreh-2024-causal-inference-effects-of-interventions-observational-studies-medical-journals](src-dahabreh-2024-causal-inference-effects-of-interventions-observational-studies-medical-journals.md) — the companion *JAMA* causal-inference framework; TARGET cites Dahabreh & Bibbins-Domingo (2024) as journal recognition of the framework (ref 2).
- [src-feeney-2026-guiding-causal-inference-research-in-general-medical-journals](src-feeney-2026-guiding-causal-inference-research-in-general-medical-journals.md) — the *BMJ* editorial that endorses TARGET (Cashin et al.) as the consensus-based TTE reporting guideline.
- [immortal-time-bias](../pitfalls/immortal-time-bias.md) — can result from design-related biases (selection, misclassification), which starting follow-up when each eligible individual is assigned to a treatment strategy can avoid (item 7d).
- [target-trial-emulation](../methods/target-trial-emulation.md) · reporting-guidelines — method + concept the page sits within (the concept link is a forward-ref).
- [intention-to-treat](../estimands/intention-to-treat.md) · [per-protocol](../estimands/per-protocol.md) — the two causal contrasts TARGET centers on.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) · [positivity](../assumptions/positivity.md) · [consistency](../assumptions/consistency.md) — the identifying assumptions in TARGET's glossary (sufficiently well-defined treatment strategies ≈ consistency).

## Common confusions
- **ITT vs Per-protocol** (Disambiguation Dictionary) — TARGET's two typical causal contrasts: the effect of *assignment* to a treatment strategy (intention-to-treat effect) versus the effect of *receiving/adhering to* the strategy under full adherence (per-protocol effect). The two require different identifying assumptions: in the randomized target trial (item 6g), the per-protocol effect needs additional ones, "such as the absence of unmeasured baseline or time-varying confounding"; in the emulation (item 7g.i), identifying causal effects in general likely requires no unmeasured confounding conditional on baseline variables.
- **Estimand vs Estimator vs Estimate** (Disambiguation Dictionary) — TARGET structurally separates the three: items 6a–f specify elements of the **causal estimand**, items 6h/7h the **data analysis plan / estimator**, and item 13 the reported **estimate** with its measures of precision.
- **Identification vs Estimation** (Disambiguation Dictionary) — item 6g (the identifying assumptions linking the estimand to the observed data) is the identification step; item 6h (data analysis procedures and statistical modeling) is the estimation step. TARGET requires the data analysis plan for each causal estimand to be reported separately.

## Quotes
> "When randomized trials are unavailable or not feasible, observational (nonrandomized) data can be used in an attempt to emulate a hypothetical pragmatic randomized trial—the target trial." (p. 1085)

> "The TARGET guideline provides consensus-based recommendations on the minimum items that should be reported in observational studies that aim to estimate causal effects by explicitly emulating a target trial." (p. 1091)

> "The TARGET guideline does not, for example, specifically intend to guide the reporting of target trial emulations that use instrumental variable estimation or other methods for confounder control which require additional information." (p. 1091)

## Open Questions
- A separate **"explanation and elaboration"** document — giving the rationale, interpretation, and reporting examples for each item — is referenced as forthcoming; it is a natural future ingest that would complement this page.
- TARGET's scope is limited to **parallel-group emulation with baseline-confounder adjustment**; reporting of IV-based or other-method emulations is explicitly out of scope, with extensions anticipated as the framework evolves.
- The Group B sibling **Hansford et al. 2026** ("Identifying and avoiding design related biases ... using the target trial framework", `hansford2026identifyingavoidingdesign`) is the next batch ingest and directly complements TARGET's design-bias guidance; cross-link once that page exists.
- Reporting templates are available at target-guideline.org; the checklist will be indexed in the EQUATOR Network.

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

<details>
<summary>Maintenance history</summary>

- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 4 fixes applied: CASHIN-D1-01 corrected "7-component" to "8-component" protocol (major; the wiki enumerated all 8 sub-items a-h but stated 7); CASHIN-D3-01 restored full phrasing of the target trial framework's step 1 per PDF p. 1085; CASHIN-D3-02 changed "44 candidate items" to "44 items for reporting" per PDF terminology; CASHIN-D8-01 (noted here) the frontmatter `estimand: ITT` captures only one of the two causal contrasts the paper equally centers — the per-protocol effect is already in `tags:` but the single-valued schema field cannot list both; no frontmatter change made, pending future multi-value schema support. Status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-12 — **CASHIN-D8-01 resolved**: schema v2.6 introduced `estimand` field multiplicity (single value or YAML array). Frontmatter `estimand: ITT` → `estimand: [ITT, per-protocol]`, capturing both causal contrasts the TARGET Statement equally centres (the per-protocol effect was already in `tags:` and detailed in `## Identification` / `## Common confusions`). The change aligns frontmatter with body content that was cross-model-verified in the 2026-06-12 converged pass — it adds no new factual claim. Per the v2.4 edit-accountability rule, this >cosmetic edit (estimand classification is a protected token) appended a `stale-reverify` line to `_meta/ingest-pipeline/cross-verify-queue.md`; page stays `ai-verified` (staleness is flagged, not demoted, lint check 21 advisory). `last_updated` 2026-06-12 (= `cross_model_verified_on`).
- 2026-06-21 — [hardening-sweep] (full-80 batch3, audit-only — status stays ai-verified): clean. 1 structural finder candidate triaged → refuted: the §Connections What-If-link annotation ("glossary explanations are adapted from Hernán & Robins (2020), *What If*, ref 19") is contextually scoped to the linked ch22 page and accurate; the complete "Hernán 2020 *and* Hernán 2025" attribution (source Table 1 footnote a) is correctly present in §Results — no contradiction, no fix. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch3.md`.

</details>
