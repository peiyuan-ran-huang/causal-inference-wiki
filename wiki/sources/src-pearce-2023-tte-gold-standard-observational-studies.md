---
title: "Are target trial emulations the gold standard for observational studies?"
type: source
tags:
  - causal-inference
  - observational
  - TTE
  - target-trial-emulation
  - confounding
  - triangulation
  - matching
  - commentary
created: 2026-06-02
last_updated: 2026-06-12
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-10
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources:
  - pearce2023aretargettrial
citation_key: pearce2023aretargettrial
study_design: commentary
doi: 10.1097/EDE.0000000000001636
pmid: 37255243
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1097/EDE.0000000000001636](https://doi.org/10.1097/EDE.0000000000001636) · [PubMed 37255243](https://pubmed.ncbi.nlm.nih.gov/37255243/)

# Are target trial emulations the gold standard for observational studies?

## TL;DR
A **critical commentary** (Pearce & Vandenbroucke; *Epidemiology* 2023) arguing that target trial emulation (TTE) — and especially the **matched** TTE design — is appropriate and valid in *some* circumstances but is **not** the universal "gold standard" for observational studies. The authors' core claims: (1) TTE narrows the methodologic framework to a single RCT-mimicking "ideal study," yet **confounding in a TTE study may simply be intractable** as in any standard observational analysis (vaccinated-vs-unvaccinated comparisons, anti-hypertensives), where other designs — **test-negative design, difference-in-differences, instrumental variables, regression discontinuity, Mendelian randomization, and triangulation** — may be more valid; (2) **matched TTE** specifically "throws away" data (lower precision, no validity gain — it is essentially stratification with fewer numbers) and makes **residual-confounding assessment much harder** (the unadjusted-vs-adjusted comparison is lost when confounders are matched). Causal inference "usually involves an approach that incorporates evidence from a wide variety of study designs," not a single ideal study. TTE "is a useful approach in some circumstances ... but it is not the ideal solution for all research questions."

## Background
There has been long-running debate in epidemiology about whether the randomised controlled trial (RCT) is the gold standard for epidemiologic studies. Almost all agree a well-conducted RCT, where possible and appropriate, is preferred — randomisation ensures, on average and absent other biases, that the compared groups are comparable (exchangeable) with regard to baseline outcome risk. It is therefore tempting to apply the RCT paradigm to observational studies: if an RCT is not possible, propose an observational study that closely mimics the RCT. From this, it has been argued that observational studies addressing a causal question should be based on a hypothetical **target trial** the observational study attempts to emulate (Hernán & Robins), and recent years have seen many "target trial emulation" (TTE) studies. Some go further and create a cohort in which exposed and non-exposed are made as alike as possible by **matching** on key variables — the authors coin **"matched target trial emulation"** for this subgroup of the general TTE approach. The commentary grants that many TTE studies are excellent and produce apparently valid findings (pharmacoepidemiology, health policy) but disputes the elevation of TTE to a universal gold standard.

The authors note the idea is **not new**: as early as **1953, Dorn** recommended asking "How would the study be conducted if it were possible to do it by controlled experimentation?" (quoted by Cochran in 1965). Pearce & Vandenbroucke have themselves used this RCT-thinking to design studies — but as **case-control** studies (beta-agonists and asthma death; antibiotic prophylaxis before dental treatment), not cohort designs; imagining the RCT clarified how to sample cases and controls, without restricting the design to mimic an RCT cohort.

## Methods
This is an **opinion/commentary** (no empirical analysis of its own). Its argument is organised in two parts: (1) **General limitations of the TTE approach** — that it assumes any causal analysis must be framed within the single-"ideal-study" RCT paradigm, when confounding may be intractable in a TTE study just as in standard observational analyses, and when other designs may be more valid; (2) **Specific problems of the matched TTE design** — data loss from matching, and the impaired ability to assess residual confounding. It closes with a Discussion and conclusion positioning TTE as one useful tool among many, recommending **triangulation** (comparison of studies whose expected biases run in opposite directions) as the preferred general approach to causal inference.

## Identification
The commentary's central identification argument is that **time-zero alignment and RCT-mimicry do not solve confounding** — the binding constraint for many observational questions. "There are important situations where even the best possible target trial emulation study that relies on emulating conditional randomization cannot answer a causal question." When comparing **vaccinated vs unvaccinated** (as opposed to comparing two vaccines, which is closer to a natural experiment), there are usually substantial differences in lifestyle, socioeconomic factors, and health-seeking behaviour that standard adjustment (multiple regression, propensity scores) cannot eliminate; a TTE design does nothing to remove this **intractable confounding**, "as the final analysis would have met the same problems." The authors note this limitation is acknowledged by **Hernán & Robins** for active-treatment-vs-no-treatment/usual-care comparisons, but contend the implication — that TTE simply would not work in such cases (e.g., anti-hypertensives) — is not acknowledged. They add that the target-trial-emulation framing itself "may suggest a level of methodologic rigor that simply cannot be obtained" when confounding is intractable — an appearance of rigour the analysis cannot deliver.

For matched TTE specifically, **matching removes confounding by the matching factors at time zero** (it may still be necessary to control for them because of differential censoring), but the **same aim is achieved by not matching** — using the whole dataset and controlling for the same factors in analysis — "usually with a gain in precision." Matching "does in essence not differ from any other stratified analysis by multiple strata," throwing away data from each stratum. Critically, matching **forecloses the unadjusted-vs-adjusted comparison** that signals residual confounding: in a standard analysis, an unadjusted risk ratio of 2.0 that only drops to 1.9 after adjustment suggests little residual confounding, whereas a drop from 2.0 to 1.4 suggests it would likely change further (perhaps to 1.0) with better confounder information — a diagnostic "impossible" once confounders are matched between groups. In developing this diagnostic the authors leave aside questions of collapsibility and the validity of the change-in-estimate approach; and they note that, although Hernán & Robins mention several possible approaches for assessing residual confounding such as using **reversed strategies** or **negative control outcomes**, they do not consider the more straightforward approach of assessing the effects of confounder adjustment, which matching forecloses.

The commentary raises a further design constraint: emulating an RCT can **restrict eligible cohorts to individuals followed from first exposure onwards** (incident users), which the authors argue "would seriously handicap chronic disease epidemiology"; quite satisfactory methods are available to adjust for time since first exposure when appropriate (ref 39).

## Results
The argument is carried by published worked examples:

- **Vaccine comparisons (Dickerman et al.).** Comparing the Pfizer and Moderna vaccines is "unlikely to have substantial residual confounding" because all participants were vaccinated — essentially a natural experiment as to which vaccine was received. But comparing **vaccinated vs unvaccinated** invites intractable confounding. The matched TTE in Dickerman et al.'s US-veterans comparative-effectiveness study (BNT162b2 vs mRNA-1273) **reduced the analysed participants from 764,803 to 439,684 — a reduction of 43%** — producing **219,842 pairs** matched on the calendar date, age, sex, race, urbanicity of residence, and geographic location. The matched-pairs population experienced **2016 SARS-CoV-2 infections, 559 symptomatic, 411 hospitalisations, 125 ICU admissions, and 81 deaths**; for the rarer outcomes the confidence intervals were wide (for death, the **risk ratio comparing the two vaccines was 1.11; 95% CI 0.69, 1.91**). The participants excluded by matching are not reported, but a substantial number of events were discarded — illustrating the precision cost with no validity gain.
- **Anti-hypertensives (Danaei et al.).** Recent articles have shown that the "intractability" of confounding by indication persists despite "the application of the most modern forms of analyses" (refs 17, 18). One notable recent example: a TTE design and found the **expected protective effects of statins on mortality** (as in RCTs) but found **anti-hypertensives increased mortality**, in contrast with the established findings of many RCTs — an example of confounding by indication persisting despite a TTE design.
- **COVID-19 vaccine safety (Whiteley et al.).** A standard cohort study of 46 million adults in England (per ref 16 title) found adjusted hazard ratios close to 1.0 for venous/arterial thromboses in those aged <70, but "strong protective effects" for those ≥70 that are "unlikely biologically"; the authors themselves noted residual unmeasured confounding — which the elements of a TTE design "would not have altered anything to this intrinsic intractability of confounding in those data, as the final analysis would have met the same problems."
- **A broader pattern of intractable confounding.** Beyond anti-hypertensives, the commentary lists further domains where apparently intractable confounding produced observational findings later contradicted by randomised trials and/or Mendelian randomisation (breast-cancer recurrence with adjuvant chemotherapy, religious-service attendance and mortality, vegetarian diet, screening colonoscopy, and vitamin E supplements), arguing that the observational findings were in most instances contradicted by findings from RCTs and/or Mendelian randomisation studies. For confounding by indication, the authors draw a key distinction between studies of "intended and non-intended effects."
- **Postmenopausal hormone therapy and coronary heart disease.** Target trial re-analyses of hormone-therapy and CHD data produced useful, apparently valid findings, but the commentary observes that very similar findings were obtained from a more conventional observational study analysis adjusting for potential confounders and for time since first exposure; for the authors, this illustrates that TTE need not offer a unique validity gain over well-conducted standard analysis.

More broadly, the authors conclude that matched TTE "has considerable appeal in terms of marketing observational studies to policymakers and other non-epidemiologists" but judge it of "little scientific benefit" because it usually produces the same findings as an unmatched analysis, with lower precision and less ability to assess residual confounding.

The proposed alternatives — **test-negative design (TND)** (where health-seeking biases apply roughly equally to test-positive cases and test-negative controls), **difference-in-differences**, **instrumental variables, regression discontinuity, Mendelian randomization**, and especially **triangulation** across studies with biases in opposite directions — are presented as going *beyond* the TTE framework and providing "additional information and checks for bias" it cannot supply.

## Limitations
The authors are explicit that their critique is **bounded**, not a rejection of TTE:

- TTE **"is a useful approach in some circumstances and complements other important methods"** — appropriate and valid where the required data are available and confounding can be controlled by matching or standard adjustment. The critique targets its **elevation to a universal gold standard**, not its legitimate use.
- The matched-TTE arguments are illustrated with a deliberately **simplified hypothetical** (matching on a single binary age variable) and a single worked example (the veterans study); the authors acknowledge effect estimates "may not be exactly the same" across matched vs unmatched analyses because of differing effect-modifier distributions.
- The piece is a **positional commentary**, not a systematic evaluation; the recommendation of triangulation as "the best approach for many situations" is the authors' stated view (they have argued for methodological pluralism elsewhere) rather than an empirically adjudicated claim.

## Connections
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) — the target trial **framework** this commentary critically engages; read together as proponent ↔ critic. (Pearce's ref 3 — cited as acknowledging the intractable-confounding limit for active-vs-no-treatment comparisons — is Hernán & Robins 2016, the *Using big data to emulate a target trial* paper, a different publication from this linked 2022 framework page.)
- [src-cashin-2025-target-statement-transparent-reporting-tte](src-cashin-2025-target-statement-transparent-reporting-tte.md) · [src-hansford-2026-design-related-biases-target-trial-framework](src-hansford-2026-design-related-biases-target-trial-framework.md) — the Group B TTE-favourable papers; this page is the **critical counterpoint** (TTE removes *design*-related biases but, per Pearce & Vandenbroucke, not *intractable confounding*).
- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) — confounding, the bias the commentary argues TTE cannot resolve.
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) (uses) — matching as a selection operation at time zero; the matched-TTE precision/assessment critique.
- [src-hernan-2020-what-if-ch16-instrumental-variable-estimation](src-hernan-2020-what-if-ch16-instrumental-variable-estimation.md) — instrumental variables, one of the "beyond-TTE" alternatives the authors endorse.
- triangulation · test-negative-design · mendelian-randomization · matched-target-trial-emulation — *forward-refs* (⚠ MVI-advisory; analytic buckets not yet populated): the alternative designs and the matched-TTE subgroup the commentary names.

## Common confusions
- **Confounding vs Selection bias** (Disambiguation Dictionary) — the commentary turns on keeping these separate: TTE/time-zero alignment is aimed at design-/selection-type problems, but the authors' central claim is that it leaves **confounding** (especially confounding by indication and unmeasured confounding in vaccinated-vs-unvaccinated comparisons) **intractable**. Matching, meanwhile, is a *selection* operation that removes confounding by the matching factors at time zero but does not address residual confounding and discards data.
- **PSM vs IPW** (Disambiguation Dictionary) — the matched-TTE critique is essentially that **matching** on confounders is, for cohort data, no better than (and often worse than) **controlling for the same factors in the analysis using all the data**: "the same aim can be achieved by not matching ... usually with a gain in precision." The page frames matching vs standard covariate adjustment, the conceptual neighbourhood of propensity-score matching vs weighting/regression.

## Quotes
> "More generally, we argue that causal inference usually involves an approach that incorporates evidence from a wide variety of study designs and populations, rather than focusing on a single ideal study." (p. 614)

> "Thus, there are important situations where even the best possible target trial emulation study that relies on emulating conditional randomization cannot answer a causal question." (p. 615)

> "The target trial emulation approach is a useful approach in some circumstances and complements other important methods, but it is not the ideal solution for all research questions." (p. 617)

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

## Open Questions
- **Triangulation** (Lawlor, Tilling & Davey Smith) is offered as "the best approach for many situations" but is treated at the level of principle here; a dedicated vault page would let the TTE-vs-triangulation tension be developed against the proponent pages.
- The **test-negative design** and **matched target trial emulation** are named as distinct designs worth their own pages (the latter is the authors' own coinage for the matched subgroup).
- The commentary critiques TTE's elevation in **teaching and review scoring systems** (study quality scored by how closely a study mimics an RCT) — a meta-scientific concern complementary to the reporting-guideline thread ([src-cashin-2025-target-statement-transparent-reporting-tte](src-cashin-2025-target-statement-transparent-reporting-tte.md), which itself stresses TARGET is *not* a risk-of-bias tool).

<details>
<summary>Maintenance history</summary>

- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 9 fixes applied across two passes: PEARCE-D5-01 restored source hedge "may simply be intractable"; PEARCE-D1-01 restored "the calendar date" and "urbanicity of residence"; PEARCE-D6-01 moved general matched-TTE conclusion out of Dickerman bullet into standalone paragraph; NEW-1 restored "in contrast with the established findings of"; NEW-2 separated refs-17/18 "most modern forms of analyses" quote from Danaei-specific bullet; PEARCE-D3-01 flagged 46-million provenance as ref-16 title; PEARCE-D3-03 replaced editorial "did not survive the stronger designs" with source wording; PEARCE-D3-02 replaced editorial "prevalent-user cohorts" with source wording; NEW-1b restored truncated quote from "the most modern forms of analyses" to "the application of the most modern forms of analyses" (PDF p. 615). PEARCE-D3-04 skipped (cosmetic, no text change required). Status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-10 — Confirming re-audit residual fixes: PEARCE-R4 extended truncated Whiteley quote to full source wording ("would not have altered anything to this intrinsic intractability ..."); PEARCE-R1 consolidated duplicate Wiki Log entries; PEARCE-R2 skipped (wiki already has plural "effects"); PEARCE-R3 skipped (wiki already uses "found", not "recovered"). audited_on/audited_by refreshed. Round-2 confirming audit residual fixes: PEARCE-R2-01 extended quoted phrase to "... stratified analysis by multiple strata" (PDF p. 616); PEARCE-R2-02 restored "observational study analysis" (PDF p. 617); PEARCE-R2-03 accepted as-is (cosmetic parenthetical compression "(as in RCTs)" vs source "(i.e., as expected from the results of RCTs)").
- 2026-06-21 — [hardening-sweep] (full-80 batch5, audit-only — status stays ai-verified): 1 ref-provenance disambiguation + 1 refute. Fix: §Connections — the `[[src-hernan-2022-tte-framework]]` wikilink (the 2022 JAMA framework, Hernán/Wang/Leaf) carried the parenthetical "(Hernán & Robins, ref 3, …)", but this commentary's ref 3 = Hernán & Robins 2016 "Using big data to emulate a target trial" (a different paper) — reworded so the ref-3 confounding-limit acknowledgment is attributed to the 2016 paper, distinct from the linked 2022 framework page (same juxtaposition class as the batch3 chiodo fix). Refuted: §Identification "(ref 39)" end-placement vs the source's mid-sentence superscript 39 — a defensible compression (ref 39 = Vandenbroucke & Pearce 2015 supports both clauses). Beyond-cosmetic (ref-provenance) → page appended to `cross-verify-queue.md` (stale-reverify); GPT /cross-verify deferred to the end-of-run phase. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch5.md`.

</details>
