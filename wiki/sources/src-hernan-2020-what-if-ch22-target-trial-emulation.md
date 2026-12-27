---
title: "What If — Chapter 22: Target trial emulation"
type: source
tags: [textbook-chapter, hernan-robins, what-if, causal-inference, TTE, ITT, per-protocol, g-methods]
created: 2026-05-06
last_updated: 2026-12-23
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-09
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-6)
cross_model_verified_on: 2026-12-23
sources: [hernan2020causalinferencewhat]
citation_key: hernan2020causalinferencewhat
study_design: textbook-chapter
paradigm: Robins
estimand: per-protocol
url: https://miguelhernan.org/whatifbook  # url, publication year, authorship and book title not checkable against the pinned chapter PDF (cross-verify 2026-12-17)
chapter_pages: "305-322"
chapter_pdf_pages: "314-331"  # full-book PDF pagination; not verified against the pinned chapter PDF (cross-verify 2026-12-11 r3)
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-23 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://miguelhernan.org/whatifbook)

# What If — Chapter 22: Target trial emulation

## TL;DR

Chapter 22 generalises the target-trial concept from time-fixed treatments (Parts I–II) to **sustained treatment strategies**, and articulates a unified framework for causal inference whether data arise from a randomised experiment or an observational study. It introduces the key estimand taxonomy — **intention-to-treat (ITT) vs per-protocol** — and argues that valid per-protocol estimation in either setting generally requires g-methods to adjust for time-varying confounding and selection bias.

## Background

Parts I and II of the book only referred to simplistic target trials that compared time-fixed treatments (p. 305). Chapter 22 closes the loop: with g-methods now in hand (developed in earlier chapters), the target-trial concept can be operationalised for realistic comparisons of sustained strategies and applied to observational data. The chapter's running clinical example is a target trial of antiretroviral therapy for HIV, comparing strategy `g1` (receive treatment continuously during the follow-up unless a contraindication or toxicity arises) with strategy `g0` (receive no treatment continuously during the follow-up).

The chapter's intellectual move is to dissolve the perceived methodological boundary between RCTs and observational analyses. Once both are framed as follow-up studies — one with baseline randomisation, one without — their per-protocol analyses face the same challenges and require the same machinery (generally g-methods; p. 320).

## Methods

The chapter (p. 313) lists the components of a target-trial protocol that must be specified for emulation:

> "At the very least, we need to specify the following key components of the protocol: eligibility criteria, start and end of follow-up, treatment strategies, outcomes of interest, causal contrast, and data analysis plan."

Note: the chapter enumerates **6 components**, not the 7-component decomposition used by the vault `§ Source template` (which, per the vault template, derives from Hernán-Robins methodological papers, e.g., Hernán & Robins 2016 AJE; not checked against this chapter). The mapping below uses the vault template's 7 slots and faithfully reports the chapter's content; "Assignment procedure" is not a separate item in the chapter's list; this page files it under "Treatment strategies".

### Hernán-Robins 7-component (applied to chapter's running HIV example)

- **Eligibility criteria**: 18 years and older; no AIDS; no previous use of antiretroviral therapy.
- **Treatment strategies**: dynamic strategy `g1` ("receive treatment `A_k = 1` continuously during the follow-up unless a contraindication or toxicity arises") vs `g0` ("receive treatment `A_k = 0` continuously during the follow-up"). The chapter emphasises that "[s]ensible trial protocols will not mandate that treatment be continued no matter what happens to the individual" (p. 311) — the per-protocol effect generally involves **dynamic**, not static, strategies.
- **Assignment procedure**: random assignment of indicator `Z` (= 1 for `g1`, 0 for `g0`) at baseline `k = 0`. (Not a separate item in the chapter's list; this page files it under Treatment strategies.)
- **Follow-up period**: starts at time of assignment (`k = 0`); ends at death, loss to follow-up, or 60 months after baseline (treatment times `k = 0` to `K = 59`), whichever occurs first.
- **Outcome**: failure time — all-cause mortality, indicator `D_k` for death by month `k`.
- **Causal contrast (estimand)**: two contrasts are explicitly defined.
  - **ITT**: `Pr[D_k^{z=1, c̄_k=0̄} = 1] − Pr[D_k^{z=0, c̄_k=0̄} = 1]` — counterfactual risk under assignment to each strategy if nobody had been lost to follow-up through time `k`. (Formula transcribed from the PDF text layer, which gives `c̄_k` with lowercase `k`; the typeset sub-subscript is too small to confirm from the rendered page.)
  - **Per-protocol**: `Pr[D_k^{g1, c̄_k=0̄} = 1] − Pr[D_k^{g0, c̄_k=0̄} = 1]` — counterfactual risk under full adherence to each strategy if nobody had been lost to follow-up through time `k`. (Formula transcribed from the PDF text layer, which gives `c̄_k` with lowercase `k`; the typeset sub-subscript is too small to confirm from the rendered page.)
- **Analysis plan**: ITT analysis compares assignment groups; per-protocol analysis treats post-randomisation deviations as observational and applies g-methods (e.g., IP weighting) to adjust for time-varying confounding and any selection bias due to differential loss to follow-up. For sustained strategies, ITT analysis may require adjustment for selection bias when loss to follow-up is informative (p. 319); per-protocol analysis generally requires g-methods for time-varying confounding and selection bias more broadly (p. 320).

### Emulation in observational data (§ 22.3)

"Emulating an intention-to-treat effect is rarely possible in observational analyses of existing data because the actual assignment to a treatment strategy is unknown" (p. 313). In the chapter's example, "the closest observational analog of the intention-to-treat effect is a comparison of initiation of the different treatment strategies" (p. 313), a **comparison of initiators** at baseline: contrast `Pr[D_k^{a_0=1, c̄_k=0̄}=1] − Pr[D_k^{a_0=0, c̄_k=0̄}=1]` (p. 314) (Formula transcribed from the PDF text layer, which gives `c̄_k` with lowercase `k`; the typeset sub-subscript is too small to confirm from the rendered page.). A margin note says this is equivalent to the *modified* ITT analysis of Fine Point 22.2, and a second margin note adds that, with data on prescription (rather than dispensing), a comparison by receipt of a prescription at baseline "would be somewhat more analogous to the intention-to-treat analysis in the target trial" (p. 314). The per-protocol effect, by contrast, is defined identically in the observational analysis as in the target trial.

### Time zero (§ 22.4)

The start of follow-up is "[a] crucial component of target trial emulation" and should generally be the time at which follow-up would have started in the target trial (p. 315). Two recurrent emulation pitfalls: (a) non-unique time zero when eligibility criteria can be met at multiple times during a person's lifetime, and (b) ambiguity about which strategy to assign individuals whose data are compatible with multiple strategies.

- **Non-unique time zero**: options include first-eligible time, randomly chosen eligible time, or **every eligible time** (sequential target trial emulation). Sequential emulation can be more statistically efficient (it uses more of the available data) but requires appropriate variance adjustment, which can be achieved by bootstrapping the entire analysis, because individuals may be included in multiple target trials.
- **Multiple-compatible-strategies**: one possibility is to assign such individuals to one of the strategies at random, which "would be statistically inefficient"; another is **cloning** + censoring + IP weighting (pp. 316-317). In the chapter's example (p. 316), individuals who started therapy at time zero are assigned to the immediate-start strategy; only individuals whose data are compatible with both of the other two strategies are cloned, with one clone assigned to each strategy. Clones are censored when their observed data become incompatible with the assigned strategy. Deaths occurring before incompatibility are assigned to *both* clones (preventing systematic mis-allocation of events during the waiting period).
- **Grace periods** (Fine Point 22.5): when treatment cannot be initiated exactly at time zero in real-world settings, define a grace period (e.g., 3 months) during which initiation is still considered "immediate". The resulting ambiguity can be handled by random assignment to one of the strategies or, better, by cloning + censoring + IP weighting (p. 317). Note: when grace periods are used with cloning and censoring, ITT cannot be estimated because almost everyone contributes a clone to each strategy — analyses with baseline grace periods are geared toward estimating some form of per-protocol effect.

## Identification

For the **ITT effect** in a true RCT: identification follows from baseline randomisation, under which exchangeability `Y^z ⫫ Z` is expected to hold (no backdoor paths from `Z` to `Y` given the trial design, p. 306). The associational risk ratio `Pr[Y=1|Z=1] / Pr[Y=1|Z=0]` equals the causal ITT risk ratio `Pr[Y^{z=1}=1] / Pr[Y^{z=0}=1]`. **Selection bias** can still arise post-randomisation if prognostic factors influence, or are associated with, differential loss to follow-up; valid estimation of the ITT effect "may require an 'intention-to-treat analysis' adjusted for post-randomization (time-varying) prognostic factors", and in the chapter's HIV example g-methods will be needed if dropout is influenced by the onset of symptoms or other risk factors for the outcome (p. 319). Fine Point 22.2 (p. 307) adds that, when some individuals do not complete follow-up, only a pseudo-intention-to-treat analysis restricted to individuals with complete follow-up can be conducted; it points to Chapter 8 for how censoring may induce selection bias, so that this estimate may be biased in either direction for the ITT effect, and states that in the presence of loss to follow-up or other forms of censoring the intention-to-treat analysis of randomized experiments "requires appropriate adjustment for selection bias" (p. 307).

For the **per-protocol effect** (in either RCT or observational study): identification by adjustment for measured confounders (g-methods) requires the standard sustained-strategy assumptions (the chapter names consistency, positivity and exchangeability as the identifiability conditions for sustained-strategy contrasts in Technical Point 22.1, p. 311, pointing to Chapter 19 for their precise characterization, and states the conditional-exchangeability requirement for the per-protocol effect on p. 308; the time-indexed formulation below is drawn from Part III, not stated in this chapter and not checked against Part III here), listed below; the chapter notes IV estimation as an alternative under different assumptions (pp. 308, 320).

- **Sequential exchangeability** for treatment `A_k` given measured time-varying covariate history (`A_k ⫫ Y^{ḡ} | Ā_{k−1} = ḡ(Ā_{k−2}, L̄_{k−1}), L̄_k`).
- **Positivity** at each time point.
- **Consistency** between observed treatment and the strategy under contrast.

(Background from Part III of the book, not stated in this chapter and not checked against Part III here:) With treatment-confounder feedback (time-varying confounders that are affected by prior treatment or share an unmeasured cause with it), standard regression adjustment generally fails. The chapter itself states that g-methods will generally be necessary for per-protocol analyses (p. 320; for sustained strategies, p. 308); the methods are, per the book's Part III (not stated in this chapter; not checked here), the g-formula, IP weighting of marginal structural models, and g-estimation of structural nested models.

The chapter's **structural claim** (p. 318, margin note) is that time-varying confounding in observational studies has the same structure as nonrandom non-compliance in RCTs. The chapter concludes that the book's methodology applies equally to the per-protocol analyses of both (p. 318).

## Results

The chapter is methodological/expository; it reports no original empirical estimates. The closest quantitative content is the worked example in **Fine Point 22.7** ("A counterintuitive comparison of a randomized trial and an observational study", p. 321), which constructs an extreme scenario, explicitly called unrealistic, to show that a confounded observational study can outperform an unconfounded RCT for *policy* purposes when there is maximal qualitative effect modification by a factor not measured in the trial and maximal confounding by that factor in the observational data; the margin note on p. 320 limits this to "some extremely rare circumstances".

The Fine Point 22.7 table (verbatim, p. 321):

| | A=0 | A=1 |
|---|---|---|
| Y=1 | 450 | 550 |
| Y=0 | 550 | 450 |
| | 1000 | 1000 |

Trial-arm risks: 45% (A=0), 55% (A=1). The companion observational study (n = 8000, the 80% not selected into the trial) yielded **0% mortality in both treated and untreated**. The chapter's resolution: under the constructed scenario, the population partitions into "hurt" (Y^{a=0}=0, Y^{a=1}=1) and "helped" (Y^{a=0}=1, Y^{a=1}=0) types with no "doomed" or "immune" individuals; in the observational data, individuals follow the optimal strategy through unmeasured private knowledge of their type, so the confounded observational study reveals the correct policy ("treat only individuals in ethnic group 2") while the unconfounded RCT cannot (because data on the effect modifier are not collected).

**Fine Point 22.8** generalises this: a randomised + observational data design may be more informative than randomised data alone, provided individuals in both data sets are random samples of all individuals eligible for the trial; for example, when the observational study reveals that `E[Y]` is below both `E[Y^{a=0}]` and `E[Y^{a=1}]` from the trial (lower `Y` preferable) — implying the community is following some strategy `g(·)` not in {treat all, treat none}.

## Figures

> The figures of this book are not shown in this public edition, out of respect for the copyright of its authors and publisher. The captions are kept, and the figures can be seen in [the book itself](https://miguelhernan.org/whatifbook).

### Figure 22.1 (page 1)
*Figure 22.1. Source: Hernán & Robins (2020), What If Ch22 Target Trial Emulation, p.305.* (figure not shown)

### Figure 22.2 (page 2)
*Figure 22.2. Source: Hernán & Robins (2020), What If Ch22 Target Trial Emulation, p.306.* (figure not shown)

### Figure 22.3 (page 4)
*Figure 22.3. Source: Hernán & Robins (2020), What If Ch22 Target Trial Emulation, p.308.* (figure not shown)

### Figure 22.4 (page 4)
*Figure 22.4. Source: Hernán & Robins (2020), What If Ch22 Target Trial Emulation, p.308.* (figure not shown)

## Limitations

The chapter's stated qualifications (preserved with original force):

- **ITT is not always conservative** (Fine Point 22.4, p. 309): the common argument that the ITT effect is "guaranteed to be conservative" is **not true in all settings**. If per-protocol effects are non-monotonic and non-adherence is high, per-protocol may be closer to the null than ITT. Even for monotonic effects, ITT is not necessarily conservative in head-to-head trials of two active treatments.
- **ITT may be dangerous for safety questions**: "one could naïvely conclude that a treatment A is safe because the intention-to-treat effect of Z on the adverse outcome is close to null, even if treatment A causes the adverse outcome in a significant fraction of patients" (p. 308).
- **Per-protocol estimation in RCTs is not protected by randomisation**: the conventional unadjusted "per-protocol analysis" (restricted to adherers; here for sustained strategies) is questionable — it is "akin to an observational analysis and thus requires g-methods to adjust for bias due to time-varying risk factors that affect the decision to stay on protocol" (pp. 319–320).
- **Errors in time-zero emulation are very frequent** (p. 315): "errors in the emulation of time zero of the target trial are very frequent". The discrepancy between observational studies and a randomized trial of postmenopausal hormone therapy and heart disease, partly due to mishandling of time zero in the former (margin note, citing Hernán et al. 2008), is the chapter's example.
- **The "efficacy-effectiveness" dichotomy is artificial** (p. 314–315): the chapter argues that, especially in settings with sustained strategies over long periods, both labels are ambiguous, and suggests that, rather than insisting on an artificial efficacy-effectiveness dichotomy, "it may be more helpful to accept that all causal effects are placed somewhere along the effectiveness continuum"; explicit specification of the strategies is more informative.
- **Some causal questions cannot be answered with available data**: "[i]n general, we can only use observational data to emulate target trials whose intended interventions are actually followed by at least some individuals in the study" (p. 314).

## Connections

Links to wiki pages (some do not exist yet):

- [g-methods](../methods/g-methods.md) (uses) — per-protocol estimation under sustained strategies generally requires g-methods (g-formula, IP weighting, g-estimation; this list is from Part III, not checked here).
- sequential-exchangeability (assumes) — identification of per-protocol effects by confounder adjustment requires sequential exchangeability conditional on time-varying covariate history (IV estimation is an alternative under different assumptions).
- [positivity](../assumptions/positivity.md) (assumes) — at each time point `k`.
- [consistency](../assumptions/consistency.md) (assumes) — between observed treatment trajectories and the strategy under contrast.
- [instrumental-variable-estimation](../methods/instrumental-variable-estimation.md) (uses) — Chapter 16; IV estimation can sometimes validly estimate per-protocol effects, under different assumptions (a valid instrument and strong modeling assumptions; p. 320).
- exclusion-restriction (assumes) — Fine Point 22.1 (chapter's own pointer to Technical Point 16.1).
- [intention-to-treat](../estimands/intention-to-treat.md) — primary alternative estimand discussed in this chapter.
- [per-protocol](../estimands/per-protocol.md) — primary estimand of focus in this chapter.
- dynamic-treatment-strategies — per-protocol effects for sustained treatments generally involve dynamic rather than static strategies.
- [clone-censor-weight](../methods/clone-censor-weight.md) (uses) — handles data compatibility with multiple strategies in observational emulation.
- [sequential-trial-emulation](../methods/sequential-trial-emulation.md) (uses) — handles non-unique time zero.
- [time-zero](../concepts/time-zero.md) — § 22.4 is the canonical reference.
- [clone-censor-weight](../methods/clone-censor-weight.md) (§ Grace periods) — Fine Point 22.5.
- [controlled-direct-effect](../estimands/controlled-direct-effect.md) — Technical Point 22.1.
- natural-direct-effect (contradicts) — chapter (TP 22.2, p. 312) states that pure/natural direct effects cannot be identified from a randomised experiment on `A`, `M`, or both, nor from observational data under an FFRCISTG model, contrasting with Pearl's result that under the NPSEM-IE model (which adds untestable cross-world independencies) they can be identified from observed data for certain causal graphs. Flag for cross-page reconciliation when natural-direct-effect is created.
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) — the JAMA 2022 paper (separate source page) is described on its own source page (not checked here); its relationship to this chapter is not checked against the chapter text.

## Common confusions

Per vault `CLAUDE.md` § Disambiguation Dictionary, this chapter is the canonical anchor for several rows:

- **ITT (TTE) vs per-protocol (TTE)** — the Disambiguation Dictionary row applies directly; this chapter is the primary source for the distinction. ITT preserves randomisation-style analysis (everyone in original assignment, regardless of adherence). Per-protocol estimates the effect under sustained adherence (generally requires g-methods; IV estimation is one alternative, under different assumptions; pp. 308, 320). See [itt-vs-per-protocol](../comparisons/itt-vs-per-protocol.md) for the head-to-head decision page (which effect answers the question, and when).
- **Conditional exchangeability (Hernán-Robins) ↔ no unmeasured confounding (Rubin)** — operationally equivalent under potential outcomes per the dictionary; this chapter uses the Hernán-Robins formulation throughout.
- **Exclusion restriction (IV) ↔ no horizontal pleiotropy (MR)** — Fine Point 22.1 references the IV-paradigm exclusion restriction (formal treatment in TP 16.1), which is the general parent of the MR-specific "no horizontal pleiotropy" assumption.
- **Confounding ↔ selection bias** — the chapter explicitly distinguishes both and notes both can arise post-randomisation in RCTs (p. 320).

The chapter also draws two further distinctions:

- **"as treated" analysis** (compare by `A`, ignoring `Z`) **vs so-called "per protocol" analysis** (restrict to `A = Z`, then compare `Z` groups) — Fine Point 22.3. Both are observational analyses that require appropriate adjustment for confounding and selection bias to obtain valid estimates of the per-protocol effect (p. 308).
- **Pure/natural direct effect ↔ controlled direct effect ↔ principal stratum direct effect** — TP 22.1 vs TP 22.2. TP 22.1 states that controlled direct effects could in principle be identified by an experiment with sequential randomization of both `A` and `M` (p. 311) and describes the TP 22.2 effects as direct effects "for which no target experiment exists"; pure direct effects cannot be identified from a randomised experiment on `A`, `M`, or both, nor from observational data under an FFRCISTG model; Pearl (2001) showed that, for certain causal graphs, they can be identified from observed data under his NPSEM-IE model, which assumes untestable cross-world independencies (TP 22.2, p. 312).

## Quotes

> "[C]ausal inference from observational data can be viewed as an attempt to emulate a hypothetical randomized trial, which we refer to as the target trial." (p. 305)

> "The controlled direct effects can also be validly estimated in observational studies as long as the identifiability conditions of consistency, positivity, and exchangeability hold for both A and M. A precise characterization of these identifiability conditions was actually provided in Chapter 19 because a controlled direct effect is just a particular case of a contrast of treatment strategies sustained over time." (Technical Point 22.1, p. 311)

> "In statistical terms, the intention-to-treat analysis provides a valid—though perhaps underpowered—α-level test of the null hypothesis of no average treatment effect in double-blind placebo-controlled randomized experiments." (p. 307, marginal note)

> "Time-varying confounding in observational studies is a bias with the same structure as nonrandom noncompliance in randomized trials." (p. 318, marginal note; the source breaks this word at a line-end hyphen, so "noncompliance" vs "non-compliance" is not determinable from the PDF; the chapter prints "noncompliance" unbroken on p. 313)

> "Aside from baseline randomization, there are no other necessary differences between analyses of observational data that emulate a target trial and of true randomized trials (see Fine Point 22.6)." (p. 318)

> "When we cannot conduct the randomized experiment that would answer our causal question, we resort to attempting to emulate it using observational data." (p. 320)

> "It is precisely the noncompliance that allows us to use the data from a given randomized trial to emulate other randomized trials that answer different, perhaps more relevant, causal questions." (p. 313)

> "The target trial framework facilitates that task by helping define the well-defined interventions that lead to well-defined counterfactuals." (p. 318)

## Open Questions

- **Component-count discrepancy**: the chapter lists 6 protocol components; Hernán-Robins methodological papers (and the vault `§ Source template`) use 7. When was the 7-component decomposition stabilised, and does the addition of "Assignment procedure" as a separate component reflect a substantive distinction or notational convenience? (Resolve when ingesting Hernán & Robins AJE 2016 / 2022 JAMA sources.)
- **Paradigm tag re-evaluation**: this page is tagged `paradigm: Robins`. The chapter integrates Pearl-style DAGs (Figs 22.1–22.4) and explicitly engages with NPSEM-IE/FFRCISTG (TP 22.2) and principal-stratum (Rubin/Robins) framings. Tier 2 review should reconsider whether `hybrid` is more faithful, given that the chapter is not paradigm-pure even though its primary action engine is Robins g-methods.
- **Cloning + censoring + IP weighting**: the chapter sketches the procedure but defers technical detail to Robins et al. (2008) and Cain et al. (2010). When does this procedure recover the per-protocol estimand exactly vs. up to a bias bounded by IP-weight extremity? (Open for ingestion of those primary methodological sources.)
- **Estimand choice for safety endpoints**: the chapter argues ITT is dangerous when evaluating treatment harms (p. 308). What is the canonical recommended estimand for safety analyses of sustained strategies? Is it always per-protocol, or is there a "as-initiated" intermediate? (Open.)
- **Forward dead-link backfill**: per Decision A's hybrid-ingest order, several `[[wiki/...]]` wikilinks in the Connections section are currently dead and will resolve as Phase 1 progresses. Track at next lint pass.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-09: Figure-fidelity fixes from the vault-wide confirming audit (AI-side figure QC) — corrected figure-caption attribution to credit co-author Robins (4 captions). Substantive layer unchanged → status `audit-passed` preserved. Verification ladder: L3.
- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 8 fixes applied: restored "In statistical terms," opening in p. 307 quote (CH22-D2-01); "parallels" -> "is equivalent to" for initiator-comparison claim (CH22-D5-01); added provenance note that identification conditions are drawn from Part III not stated by Ch 22 (CH22-D3-01); removed fabricated "60-month mortality" table header (CH22-D7-01); page ref "(p. 320)" -> "(pp. 319-320)" for straddling quote (CH22-D6-02); "common claim" -> "common argument" per source wording (CH22-D4-01); split conflated ITT/per-protocol adjustment reasons in Analysis plan (CH22-D3-02); "non-compliance" -> "noncompliance" in verbatim quote per source spelling (NEW-1). Status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-12 — Cross-model check-triage-fix gate (`/cross-verify`, v2.4 `audit-passed → ai-verified`; verifier codex(gpt-5.5), 93k extract; middle source region needed sub-chunking after a persistent transient refusal — whole page still genuinely GPT-verified across 4 codex calls). 1 genuine fidelity error caught + fixed: §Methods overstated ITT emulability — "A true ITT effect cannot be emulated observationally" → "can rarely be emulated" to match the source's "Emulating an intention-to-treat effect is rarely possible" (p.313–314; negation/modal-strength). Round 2 (targeted re-run of the fix region): fix held (verifier now VERIFIED); the "comparison of initiators is equivalent to a modified ITT (Fine Point 22.2)" re-flag refuted (matches source margin note verbatim — the prior CH22-D5-01 fix). 0 confirmed → converged → promoted ai-verified. Report: `_meta/audit-reports/2026-06-12-xmodel-hernan-2020-what-if-ch22-target-trial-emulation.md`. Verification ladder: cross-model gate.
- 2026-06-21 — [hardening-sweep] (full-80 batch2, audit-only — status stays ai-verified; beyond-cosmetic edits → queued for stale-reverify): 3 confirmed fixes, all PDF-confirmed: (1) §Quotes mid-sentence quote-start capitalised in brackets per house-style — "Causal inference…"→"[C]ausal inference…" (source p.305 reads "…causal inference from observational data…" lowercase mid-sentence, after "As discussed in Part I,"); (2) §Methods quote restored dropped tail — "no matter what happens"→"no matter what happens to the individual" (source p.311); (3) §Methods constructed-RCT 2×2 totals row de-labelled — "| Total | 1000 | 1000 |"→"| | 1000 | 1000 |" (source Fine Point 22.7, p.321, leaves the totals row unlabelled). One visual finder candidate refuted: n=8000 IS source-stated ("the 8000 individuals in the observational study", p.321). Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch2.md`.
- 2026-07-08 — [backlink] Orphan cure for the new comparison page `wiki/comparisons/itt-vs-per-protocol.md` (page-5, cross-verified same day): the `## Common confusions` "ITT (TTE) vs per-protocol (TTE)" bullet gained an inbound pointer to it (lint check 4). Beyond-cosmetic vault-apparatus edit only — no source claim / quote / number / attribution changed → queued stale-reverify and resolved same day via the link-integrity track. Status stays `cross-verified` per 'staleness is flagged, not demoted'.

</details>
