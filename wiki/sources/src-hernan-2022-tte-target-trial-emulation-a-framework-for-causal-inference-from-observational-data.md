---
title: "Target Trial Emulation: A Framework for Causal Inference From Observational Data"
type: source
tags:
  - TTE
  - causal-inference
  - observational
  - methods-paper
  - ITT
  - IPW
  - immortal-time-bias
  - confounding
  - JAMA-guide
created: 2026-04-30
last_updated: 2026-12-29
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-09
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-6.1-sol)
cross_model_verified_on: 2026-11-11
sources:
  - hernan2022targettrialemulation
citation_key: hernan2022targettrialemulation
study_design: methods-paper
paradigm: Robins
estimand: ITT
doi: 10.1001/jama.2022.21383
pmid: 36508210
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-11-11 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1001/jama.2022.21383](https://doi.org/10.1001/jama.2022.21383) · [PubMed 36508210](https://pubmed.ncbi.nlm.nih.gov/36508210/)

# Target Trial Emulation: A Framework for Causal Inference From Observational Data

**Hernán MA, Wang W, Leaf DE.** *JAMA.* 2022;328(24):2446-2447. doi:10.1001/jama.2022.21383
JAMA Guide to Statistics and Methods. Published Online: December 12, 2022.

## TL;DR

A short JAMA Guide-to-Statistics-and-Methods piece defining target trial emulation (TTE) as a 2-step process: (1) articulate the causal question as the protocol of a hypothetical randomized trial (the *target trial*), and (2) emulate that protocol's components using observational data, with confounding adjustment substituting for randomization. The framework's primary value is preventing failures of *time-zero alignment*, *immortal time bias*, and *selection bias from depleted susceptibles in current-user analyses* — biases that, on this page's reading, confounding adjustment alone does not address (the paper: a correct emulation "eliminates other common sources of bias so attention can be focused on confounding", p. 2446). Illustrated with the Gupta et al 2021 STOP-COVID tocilizumab study.

## Background

Randomized controlled trials (RCTs) support causal inference for three reasons (paper, p. 2446): (1) randomization makes the treatment groups expected to be prognostically comparable; (2) the start of follow-up (*time zero*) is unambiguous (= time of randomization); (3) treatment assignment at time zero is unambiguous. The paper notes that synchronizing time zero with eligibility and treatment assignment has often been violated in observational analyses (p. 2447); that observational analyses fail on (2) and (3) even when they handle confounding correctly is this page's synthesis, not the paper's claim.

The paper motivates TTE through a paradigmatic failure: estrogen-plus-progestin hormone therapy. An RCT found *increased* coronary heart disease risk among postmenopausal women assigned to estrogen plus progestin hormone therapy compared with placebo, while observational analyses had previously failed to detect this elevated risk. The authors locate the bias's source not primarily in confounding (users and nonusers having different prognostic factors) but in design: observational analyses compared *current users* (women already on therapy for some time) with nonusers, implicitly setting time zero long after therapy initiation. This (a) meant early coronary events were ignored, and (b) selectively retained a population partly depleted of women susceptible to heart disease (paper, p. 2446; refs 5-6). When the RCT and observational data were re-analyzed under harmonized time-zero rules, the effect estimates aligned.

The paper attributes this discrepancy mostly to the current-user comparison, which both a randomized trial and an analysis of observational data emulating the target trial would avoid, rather than to differing prognostic factors (p. 2446). Page note: the paper gives this as a single example and does not generalize it to other observational–RCT discrepancies.

## Methods

This paper is itself the methods paper — the "Methods" section here describes the framework being proposed, with the worked example showing its application.

### The 2-step TTE process (paper, p. 2446)

1. **Articulate the causal question** as the protocol of a hypothetical randomized trial that would answer it. The hypothetical RCT becomes the *target trial*.
2. **Emulate the components of that protocol** using the observational data: identify eligible individuals, assign them to a treatment strategy compatible with their data, follow them up from assignment (*time zero*) until outcome or end of follow-up, and conduct the same analysis as the corresponding target trial, with the addition of *baseline confounder adjustment* in place of randomization.

### Hernán-Robins 7-component protocol

The paper specifies the protocol elements that define the causal estimand plus the analysis plan (paper, p. 2446 — explicit list of 6 estimands-defining components + analysis plan):

| # | Component | Worked example (Gupta et al 2021 STOP-COVID) |
|---|---|---|
| 1 | Eligibility criteria | Adults with laboratory-confirmed COVID-19 admitted to an ICU from March 4 to May 10, 2020 |
| 2 | Treatment strategies | Initiation vs no initiation of tocilizumab within 2 days following ICU admission |
| 3 | Treatment assignment | Random in target trial; in emulation, treatment assignment synchronized with eligibility at time zero without using later information (p. 2447); individuals classified by whether they started tocilizumab in the first 2 days after ICU admission (p. 2447), with not-yet-treated patients eligible for cloning into both groups during the window (p. 2446) |
| 4 | Start and end of follow-up | Start = ICU admission (time zero); end = first of in-hospital death, discharge, or June 12, 2020 |
| 5 | Outcomes | 30-day mortality |
| 6 | Causal contrasts | Intention-to-treat (ITT) analysis comparing mortality between groups |
| 7 | Analysis plan | Inverse probability weighting (IPW) for measured baseline confounders |

(Attribution: the 6+1 component structure traces to the Hernán-Robins big-data TTE framework; the explicit "7 key components" count is, per the wiki's reading of ref 1, stated in Hernán & Robins 2016 (Table 1; this paper's ref 1; not verifiable from this paper); this paper lists 6 estimand-defining elements + the analysis plan. Five-question mantra for *paradigm: Robins*: candidates Rubin/Pearl/Robins/hybrid → authority = paper text + author affiliation [CAUSALab, Harvard Chan] + ref 1 [Hernán & Robins 2016 AJE big-data TTE paper] → cheap check = paper frames causal inference as "the comparison of outcomes under different courses of action" (p. 2446), which this page reads as a potential-outcomes framing in prose (the paper uses no potential-outcome notation), IPW for confounding, immortal-time-bias framing, and explicitly cites Hernán-Robins lineage → independent verification = author affiliation independent of textual content → confidence: high.)

### Cloning mechanism for ambiguous initiation windows (paper, p. 2446)

When a treatment strategy specifies an initiation window (e.g., the tocilizumab group "could have the drug started within 2 days of ICU admission"), patients not yet treated during the window could plausibly belong to either treatment group. To avoid immortal time bias and respect time-zero alignment, such patients may be *cloned* and represented in both treatment groups until either the window closes or treatment is started. The paper introduces the mechanism by name, citing ref 3 (Yadav & Lewis 2021 *JAMA* 325(7):686-687, on immortal time bias) and ref 4 (Hernán et al 2016 *J Clin Epidemiol*) for the underlying argument; it does not formalize the censoring/weighting machinery.

## Identification

The framework's identifying assumptions, listed as this page's own default-assumption disclosure (Tier 2 Q12); the paper does not name them:

- **Conditional exchangeability** (no unmeasured confounding given measured baseline covariates) — see vault `CLAUDE.md` §Disambiguation Dictionary for the Hernán-Robins ↔ Rubin terminology equivalence.
- **Positivity** — every treatment level has nonzero probability given measured confounders.
- **Consistency** — the observed outcome under treatment level *a* equals the counterfactual outcome *Y(a)* for individuals receiving *a*.
- **No interference** (between units) — each unit's potential outcomes are unaffected by other units' treatment assignments. *Note (wiki framing, not from this paper): combined with consistency above, this decomposition follows the Hernán-Robins convention of separating consistency from no-interference, rather than bundling them under Rubin's SUTVA umbrella; the Hernán-Robins paradigm typically presents them as separate assumptions to keep the consistency requirement explicit.*

The paper's own stance (verbatim, p. 2446):

> Explicit target trial emulation alone cannot eliminate the bias that arises from lack of randomization—confounding from noncomparable treatment groups—even if the observational analysis correctly emulates all other components of the target trial. Thus, a successful target trial emulation requires detailed data not only on treatment and outcome but also confounders.

That is, the framework's claim is **bias decomposition + design correction**, not a substitute for confounding adjustment. The contribution is removing biases (time-zero misalignment, immortal time bias, selection bias from depleted susceptibles in current-user analyses) that, on this page's reading, confounding adjustment alone does not address, leaving confounding as the residual problem to solve with adjustment methods (paper, p. 2446).

## Results

Verbatim quantitative findings from the worked example (Gupta et al 2021 *JAMA Intern Med* 181(1):41-51, ref 2; the paper cites no reference for the reanalysis):

| Quantity | Value | Source location |
|---|---|---|
| Cohort | 3924 individuals from 68 US hospitals | p. 2446-2447 |
| Tocilizumab group | 433 individuals | p. 2447 |
| 30-day mortality risk (tocilizumab) | 27.5% | p. 2447 |
| 30-day mortality risk (control) | 37.1% | p. 2447 |
| Hazard ratio (TTE-emulated analysis) | 0.71 [95% CI, 0.56-0.92] | p. 2447 |
| Hazard ratio (re-analysis without TTE discipline) | 0.91 (95% CI, 0.79-1.06) | p. 2447 |
| Replication | Later replicated in a large, randomized trial of critically ill patients with COVID-19 (Gordon et al 2021 *NEJM* 384(16):1491-1502, ref 8 [REMAP-CAP Investigators]) | p. 2447 |

The contrast between HR=0.71 (TTE-disciplined) and HR=0.91 (naive ever-vs-never comparison without time-zero synchronization or careful confounding adjustment at time zero) is the paper's central empirical illustration of *why* the framework matters: the same data yield substantively different estimates depending on whether the analysis emulates the target trial: time zero synchronized with eligibility and treatment assignment, and adequate confounding adjustment at time zero.

<!-- no figures extracted; this source is text-only or figure-extract was skipped -->
## Limitations

The paper's stated limitations (p. 2446-2447, faithful summary):

1. **Confounding remains the residual problem.** TTE alone cannot eliminate confounding from non-comparable treatment groups, even if every other component of the target trial is correctly emulated. Successful TTE *requires* detailed confounder data.
2. **Insufficient confounder data in routinely-collected sources.** Some routinely collected data sources (eg, administrative claims databases) may have reasonably detailed treatment/outcome data but insufficient data on clinical factors that require adjustment.
3. **Cannot emulate trials of novel treatments.** Observational data only contains treatments actually used in clinical practice, restricting TTE to existing interventions.
4. **Necessarily pragmatic.** Emulated target trials cannot include blinded treatment assignment (e.g., placebo control) and blinded outcome ascertainment, since these are absent from routine clinical practice.

## Connections

- Method root: `[[wiki/methods/target-trial-emulation]]`
- Identifying assumptions: `[[wiki/assumptions/conditional-exchangeability]]`, `[[wiki/assumptions/positivity]]`, [consistency](../assumptions/consistency.md), `[[wiki/assumptions/no-interference]]`
- Pitfalls TTE addresses: `[[wiki/pitfalls/immortal-time-bias]]`, `[[wiki/concepts/time-zero]]`, `[[wiki/pitfalls/prevalent-user-bias]]`
- Confounding-adjustment methods: [ip-weighting](../methods/ip-weighting.md), `[[wiki/methods/g-formula]]`, `[[wiki/methods/propensity-score]]`
- Estimands: `[[wiki/estimands/intention-to-treat]]`, `[[wiki/estimands/per-protocol]]`
- Related sources: Hernán & Robins 2016 *AJE* 183(8):758-764 (the canonical big-data TTE paper, ref 1); Hernán et al 2016 *JCE* 79:70-75 (specifying target trial prevents immortal time bias, ref 4); Gupta et al 2021 *JAMA Intern Med* 181(1):41-51 (the worked example, ref 2)

## Common confusions

Per CLAUDE.md §Disambiguation Dictionary (Tier 1 Q4 mandatory):

- **ITT (TTE) vs Per-protocol (TTE)** — (General background, not from this paper: ITT analyzes everyone in the original treatment-group assignment regardless of subsequent adherence; per-protocol estimates the effect under sustained adherence.) In the Gupta worked example the **ITT** analysis belongs to the protocol of the target trial ("An intention-to-treat analysis would compare the mortality between groups", paper p. 2447); the emulation then classifies individuals by whether they did or did not start tocilizumab in the first 2 days after ICU admission (p. 2447). (General background, not from this paper: per-protocol analysis would require g-methods or IV adjustment for time-varying confounding by adherence.) A per-protocol analysis is not pursued in the worked example.
- **Conditional exchangeability (Hernán-Robins) vs No unmeasured confounding (Rubin)** — (wiki framing, not from this paper: the two are operationally equivalent under potential outcomes, and this page reads the paper as working in the Hernán-Robins paradigm); this paper never explicitly names the assumption. Page-level alias goes to the Hernán-Robins canonical name.
- **Confounding vs Selection bias** — the paper grants that differing prognostic factors between users and nonusers are a plausible explanation, then states "Instead, the bias resulted mostly from comparing women who had been using hormone therapy for some time (current users) with nonusers"; that comparison both ignored early coronary events and induced *selection bias* from depleted susceptibles. Treating the example as a pure confounding-adjustment problem would miss the design-level diagnosis the paper is making.

## Quotes

> "The goal of target trial emulation is to avoid making fundamental errors that can result in erroneous causal conclusions." (p. 2446)

> "Explicit target trial emulation alone cannot eliminate the bias that arises from lack of randomization—confounding from noncomparable treatment groups—even if the observational analysis correctly emulates all other components of the target trial. Thus, a successful target trial emulation requires detailed data not only on treatment and outcome but also confounders." (p. 2446)

> "The successful emulation of this target trial relied on 2 factors. First, the initiation of the 2 treatment strategies was synchronized with the eligibility criteria at time zero of follow-up. ... Second, adequate confounding adjustment was possible because detailed clinical data were collected at each of the participating hospitals." (p. 2447)

> "The key issue for interventions like initiation of tocilizumab is the availability of data on confounders, not the adjustment method." (p. 2447)

> "Target trials emulated with observational data are necessarily pragmatic trials." (p. 2447)

## Open Questions

Methodological questions raised but not answered by this paper (own author additions, traceable to the paper's scope):

- Does the framework apply identically to *time-varying* treatment strategies (e.g., dynamic regimes), versus the point-treatment "initiation" framing of the worked example? Hernán-Robins g-methods literature handles this but the JAMA short piece does not.
- How should the framework handle *continuous* treatment strategies (e.g., dose-finding) within TTE?
- What is the appropriate ITT-vs-per-protocol decision tree for *chronic disease pharmacoepidemiology* (relevant to the JAHA R2 use case in this vault)?
- Does the "cloning" mechanism described in the methodological literature (e.g., Cain et al. 2010; Maringe et al. 2020; the paper's own ref 4, Hernán et al. 2016 *J Clin Epidemiol*) extend the worked example's intuition, or change the bias profile?
- The paper's tocilizumab worked example uses IPW but explicitly notes other adjustment methods (outcome regression, propensity scores) "would have been valid too" (p. 2447). What's the operational rule for choosing between them in practice — is the framework method-agnostic, or are there known failure modes specific to each?

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 9 fixes applied: F01 manifest source_pdf path corrected (missing [Guide] tag); F02 Replication row reworded to match body-text phrasing with trial name bracketed; F03 Limitations "or" -> "and" for blinding clause; F04 date-range phrasing "between...and" -> "from...to"; F05 restored "estrogen plus progestin" specificity; F06 depleted-susceptibles gloss replaced with source-grounded phrasing; F07 "estimand-defining" -> "estimands-defining" (singular/plural); F08 HR bracket style parentheses -> square brackets; F09 added ref 3 (Yadav & Lewis 2021) alongside ref 4 for cloning mechanism. Confirming re-audit surfaced 3 further residuals, fixed in the same pass (evidence independently re-verified against the PDF text layer): R01 sub-clause (a) out-of-source gloss "that occur soon after initiation" replaced with source's "early coronary events were ignored"; R02 naive-reanalysis parenthetical now records both deficiencies the source names (no time-zero synchronization AND no careful confounding adjustment at time zero, p. 2447); R03 "versus placebo" -> "compared with placebo" (source wording, p. 2446). Status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-21 — [hardening-sweep] (full-80 batch4, audit-only — status stays ai-verified): 2 page-locator fixes. (1) §Background bias-decomposition paraphrase page-cite `(paper, p. 2447)` → `(paper, p. 2446)` — the decomposition / confounding-residual material sits on p. 2446 (confirmed against the PDF running-header page numbers). (2) The "necessarily pragmatic trials" quote page-cite narrowed from a 2446–2447 range to `(p. 2447)` (the quote appears on p. 2447 only). Beyond-cosmetic (numeric page tokens) → page appended to `cross-verify-queue.md` (stale-reverify); GPT /cross-verify deferred to the end-of-run stale-reverify phase. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch4.md`.

</details>
