---
title: "What would the trial be? Emulating randomized dietary intervention trials to estimate causal effects with observational data"
type: source
tags:
  - causal-inference
  - observational
  - TTE
  - target-trial-emulation
  - nutritional-epidemiology
  - per-protocol
  - time-varying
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
  - tobias2021whatwouldtrial
citation_key: tobias2021whatwouldtrial
study_design: commentary
doi: 10.1093/ajcn/nqab169
pmid: 34041528
paradigm: Robins
estimand: per-protocol
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1093/ajcn/nqab169](https://doi.org/10.1093/ajcn/nqab169) · [PubMed 34041528](https://pubmed.ncbi.nlm.nih.gov/34041528/)

# What would the trial be? Emulating randomized dietary intervention trials to estimate causal effects with observational data

## TL;DR
A favourable **editorial** (Tobias & Lajous; *American Journal of Clinical Nutrition* 2021) accompanying Chiu et al.'s study, making the case for **target trial emulation in nutritional epidemiology**. Its argument: large, long-term dietary RCTs for outcomes like cardiovascular disease or mortality are largely impractical, and nutritional epidemiology and dietary RCTs "are often asking inherently different questions" — so explicitly aligning observational data to a **hypothetical dietary RCT (the target trial)** can sharpen causal questions and enable a direct observational-vs-RCT comparison. Commenting on Chiu et al.'s emulation of the **American Heart Association (AHA) 2020 diet goals vs no intervention on 20-year survival**, the editorial highlights both the promise (a per-protocol-style estimate that, after adjustment for prebaseline diet determinants, "would not differ that wildly" from an RCT per-protocol analysis) and the threats (nonrandom baseline dietary choices requiring sufficient adjustment; dietary measurement error/misclassification). It urges that uptake be "accompanied, when possible, with rigorous performance evaluation" — benchmarking against real-world RCTs — and closes by encouraging epidemiologists to begin by asking, "What would the trial be?"

## Background
RCTs can quantify the causal effects of dietary interventions on disease risk, but for most major outcomes (incident cardiovascular disease, mortality) they are uncommon — the scale and investment required, plus the impracticality of blinding and long-term adherence, make them rare. Nutrition science draws on several lines of evidence (animal models, short-term mechanistic experiments, pragmatic randomised trials, long-term cohort studies). Observational "nutritional epidemiology" traditionally contributes descriptive dose-response associations with unparalleled follow-up durations; when evidence across these realms fails to concur, the discordance is often attributed to **confounding and reliance on self-reported diet** (a critique the editorial cites via Ioannidis 2013). The editorial's key reframing: it is **underappreciated that nutritional epidemiology and dietary intervention RCTs are often asking inherently different questions** — passively observing free-living individuals over years is not the equivalent of intervening on volunteers to follow a regimented diet. The motivating question is whether, when observational data are *explicitly aligned* to approximate the same causal hypothesis an RCT would address, one observes more agreement than disagreement between designs — even with imprecise diet measures and imperfect confounder control.

## Methods
This is an **editorial / comment** (no analysis of its own) on Chiu et al. (*AJCN* 2021;114(2):690-703). It summarises and appraises Chiu et al.'s approach: developing a detailed protocol for a "target trial" (the hypothetical RCT the investigator would have liked to perform) and **emulating it with longitudinal data from three observational cohort studies**. The editorial draws attention to Chiu et al.'s **Table 2**, which lays the target trial alongside its observational implementation **side-by-side for each protocol component** — enrollment eligibility criteria, follow-up period, the specific dietary intervention, outcome definition, effect estimate (the causal contrast), and statistical analysis plan — the canonical specify-and-map TTE structure. The editorial situates this within the Hernán-Robins extension of trial emulation to **time-varying exposures**, of which dietary intake is a paradigmatic case.

## Identification
The editorial's identification logic is the per-protocol estimation of a **sustained dietary-adherence** effect from observational data:

- Because cohort participants' **baseline dietary choices are motivated by personal preferences, environment, and other nonrandom reasons** (not random assignment), "sufficient adjustment for these predictors is necessary to obtain a valid estimate of the dietary intervention's effect on survival" — i.e., the no-unmeasured-confounding assumption conditional on (pre)baseline determinants of diet.
- Over a 20-year horizon, participants in *either* study type may **drift from their original diet (nonadherence)** or be **lost to follow-up (selection bias)**; Chiu et al. address these with **repeated assessments of diet and other time-varying prognostic factors** — the g-methods machinery for time-varying confounding that distinguishes per-protocol estimation of sustained strategies. After adjusting for prebaseline diet determinants, the editorial judges the 20-year all-cause-mortality emulation "would not differ that wildly from the per protocol analysis that might have been conducted with the real-world RCT data."
- **Measurement error / misclassification** of dietary exposure is flagged as an additional threat ("imprecision in estimating dietary intake may also undermine the performance of the emulation").

The recommended validation is **benchmarking** the observational causal estimate against a similar real-world RCT; absent a 20-year AHA-diet RCT, the editorial points to validation against existing shorter-term RCTs.

## Results
The substantive content is the editorial's appraisal and recommendations:

- **Chiu et al.'s headline estimate:** sustained adherence to the **AHA 2020 diet goals compared with no intervention reduced 20-year mortality by 0.4% to 3.9% among 165,411 US cohort participants**. The editorial notes the emulation's performance could be evaluated directly only if a parallel RCT existed.
- **Track record of TTE:** while only sparsely implemented for dietary exposures so far (the two prior dietary applications the editorial cites being Lajous et al. 2013 on fish consumption and coronary heart disease, and Danaei et al. 2013 on hypothetical midlife interventions and type 2 diabetes), the target trial framework has been "extensively applied and validated" in comparative-effectiveness realms — pharmacoepidemiology, HIV, cancer screening, and (more recently) COVID-19 vaccination.
- **Recommendations:** (1) accompany dietary TTE uptake "with rigorous performance evaluation," benchmarking against real-world RCTs; (2) treat observational emulations as feeding an **"observational-to-RCT pipeline,"** short-listing the most promising and feasible dietary interventions; (3) use the framework, paired with controlled eligibility criteria, to identify **precision-nutrition** priorities; and (4) at minimum, use it as a discipline to **define precise causal questions** enabling direct observational-vs-RCT comparison. The overall stance: invest in (rather than withdraw from) nutrition observational research, since longitudinal cohorts offer flexibility, cost-efficiency, and long follow-up RCTs rarely match.

<!-- no figures extracted; this is a text-only Editorial (0 own figure/table labels; the single "Table 2" reference points to Chiu et al.'s article, not this editorial). -->
## Limitations
The editorial flags scope caveats (its own and the approach's):

- **No parallel long-term RCT exists** to directly evaluate the emulation's performance (a 20-year pragmatic AHA-diet RCT "does not currently exist"); validation must lean on shorter-term RCTs, so the emulation's validity is argued rather than benchmarked here.
- **Nonrandom baseline diet** means validity hinges on sufficient adjustment for prebaseline determinants — an assumption that cannot be fully verified.
- **Dietary measurement error / misclassification** can undermine the emulation independently of confounding control.
- As an **editorial**, it advocates and frames rather than evaluates; it explicitly encourages — but does not itself demonstrate — the recommended "rigorous performance evaluation."

## Connections
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) (depends-on) — the Hernán-Robins target trial **framework** (ref 4 in this editorial = Hernán & Robins 2016 Am J Epidemiol; linked page covers the 2022 JAMA framework paper).
- [src-hernan-2020-what-if-ch19-time-varying-treatments](src-hernan-2020-what-if-ch19-time-varying-treatments.md) (uses) · [src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments](src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments.md) (uses) — the time-varying-treatment / g-methods machinery (Robins 1986, ref 3) underlying sustained-adherence per-protocol estimation with repeated diet assessments.
- [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) (uses) — inverse-probability/marginal-structural handling of time-varying confounding (nonadherence + loss to follow-up over 20 years).
- [src-pearce-2023-tte-gold-standard-observational-studies](src-pearce-2023-tte-gold-standard-observational-studies.md) — the Group B **critical counterpoint**: Pearce & Vandenbroucke caution against treating TTE as the universal gold standard; this editorial is the favourable, application-forward view in nutrition. Read as a proponent ↔ critic pair.
- [src-cashin-2025-target-statement-transparent-reporting-tte](src-cashin-2025-target-statement-transparent-reporting-tte.md) · [src-hansford-2026-design-related-biases-target-trial-framework](src-hansford-2026-design-related-biases-target-trial-framework.md) — the reporting-guideline and design-bias siblings; this editorial supplies the nutrition-domain motivation.
- nutritional-epidemiology · [per-protocol](../estimands/per-protocol.md) · [tte-rct-benchmarking-and-concordance](../syntheses/tte-rct-benchmarking-and-concordance.md) — *forward-refs* in part (⚠ MVI-advisory; no page yet for nutritional epidemiology).

## Common confusions
- **ITT vs Per-protocol** (Disambiguation Dictionary) — the editorial centres on a **per-protocol** estimand: the effect of *sustained adherence* to the AHA 2020 diet goals (vs no intervention), explicitly comparing it to "the per protocol analysis that might have been conducted with the real-world RCT data." This is the adherence-adjusted effect that requires modelling nonadherence and loss to follow-up, distinct from an intention-to-treat (assignment) effect.
- **Confounding vs Selection bias** (Disambiguation Dictionary) — the editorial keeps two threats distinct: **confounding** by nonrandom baseline diet determinants (requiring conditional-exchangeability adjustment) versus **selection bias** from loss to follow-up over 20 years (named as such), with nonadherence ("drift from their original diet") handled by the same time-varying machinery — plus measurement error as a third, separate threat.

## Quotes
> "However, it is underappreciated that nutritional epidemiology and dietary intervention RCTs are often asking inherently different questions." (p. 416)

> "Ultimately, it is unrealistic to expect that large long-term randomized intervention studies will be conducted to address every important causal question of diet and health." (p. 417)

> "Going forward, when appropriate, we encourage nutritional epidemiologists to begin formulating their hypotheses by asking, 'What would the trial be?'" (p. 417)

## Open Questions
- The editorial points to **benchmarking** observational emulations against real-world RCTs (Dahabreh, Robins & Hernán 2020, ref 11) as the validity check — a natural future ingest to anchor a `benchmarking-observational-vs-rct` page.
- **Chiu et al. (2021)** — the empirical study this editorial accompanies (AHA-2020-diet emulation, *AJCN* 114(2):690-703) — is the obvious paired ingest to give the headline 0.4%–3.9% / 165,411-participant estimate its primary source.
- The **"observational-to-RCT pipeline"** and **precision-nutrition** framings are forward-looking programmatic ideas, not methods — worth a concept note if the vault expands into nutritional-epidemiology applications.

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

<details>
<summary>Maintenance history</summary>

- 2026-06-10 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (two passes: 2026-06-09 and 2026-06-10). 3 fixes applied: (TOB-D3-01) removed interpretive "methodological response" gloss on Ioannidis 2013 citation in Background; (TOB-D6-01) clarified Connections wikilink-vs-parenthetical mismatch (linked 2022 JAMA paper, ref 4 is 2016 Am J Epidemiol); (TOB-D9-01) reordered ## Figures after ## Results to restore canonical template section order. 1 fix already in target state (TOB-D2-01, quote punctuation). 1 fix out of scope per rules (TOB-D8-02, references.bib publisher field). Confirming re-audit 2026-06-10: clean, no deviations found; residual fixes + log consolidation in confirming round. Status unchanged (audit-passed); audited_on/audited_by refreshed.

</details>
