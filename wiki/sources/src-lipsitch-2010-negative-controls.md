---
title: "Negative controls: a tool for detecting confounding and bias in observational studies"
type: source
tags:
  - negative-controls
  - negative-control-outcome
  - negative-control-exposure
  - confounding
  - selection-bias
  - recall-bias
  - U-comparability
  - DAG
  - observational
  - causal-inference
created: 2026-06-16
last_updated: 2026-12-28
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-16
audited_by: opus-confirming-ci-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources:
  - lipsitch2010negativecontrolstool
citation_key: lipsitch2010negativecontrolstool
study_design: methods-paper
doi: 10.1097/EDE.0b013e3181d61eeb
paradigm: hybrid
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-28, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1097/EDE.0b013e3181d61eeb](https://doi.org/10.1097/EDE.0b013e3181d61eeb)

# Negative controls: a tool for detecting confounding and bias in observational studies

**Lipsitch M, Tchetgen Tchetgen E, Cohen T.** *Epidemiology* 2010;21(3):383–388. doi:10.1097/EDE.0b013e3181d61eeb. (Harvard School of Public Health; Brigham & Women's Hospital.) Submitted 19 March 2009; accepted 12 October 2009.

> **Notes on classification.** `paradigm: hybrid` — the paper reasons with **directed acyclic graphs** (Figs 1–3: A, Y, measured confounders L, uncontrolled confounders U, negative-control variables N/B, instrument Z) in the **structural-bias** tradition (it builds on Hernán, Hernández-Díaz & Robins's structural approach to selection bias, ref 1), blending Pearl-style DAGs with the Hernán–Robins structural framing rather than committing to a single paradigm. `estimand` omitted: this is a **bias-detection** methods paper about validating an A→Y causal claim, not about estimating a particular estimand (Convention 2). Later work on negative controls (e.g. the [src-nunez-2025-detection-bias-negative-control-outcomes](src-nunez-2025-detection-bias-negative-control-outcomes.md) page) cites this paper.

## TL;DR

Noncausal associations between an exposure A and outcome Y threaten causal inference in observational studies; they fall into three categories (besides chance): **mismeasurement** (e.g., recall bias), **confounding**, and **biased selection**. Borrowing a routine precaution from laboratory biology — the **negative control**, an experiment rerun under conditions where it *should* produce a null result, to check that it does — the paper defines analogous **negative controls for epidemiology**. There are two types: a **negative control exposure (B)** and a **negative control outcome (N)**. The central design criterion is **U-comparability**: an ideal NC outcome N should share the **same incoming arrows (common causes) as Y** except that A does not cause N, so that — if N and Y are perfectly U-comparable and N is not caused by A — an **A–N association signals bias** in A–Y, while a **null A–N** implies A–Y is not likely biased through the examined pathways (symmetrically for an NC exposure B vs A). A key contrast: an **instrumental variable** is connected *causally* to A but free of the confounding connections to Y from which A suffers, whereas a **negative control** is connected to A (or Y) through *all the confounding routes but not causally*. Illustrated with the influenza-vaccine-in-the-elderly, multiple-sclerosis-recall, and immortal-time-bias examples. A **properly selected** negative control is a "**sensitive, but blunt, tool**": its failure flags bias but does not identify the form, and the magnitude of bias due to uncontrolled confounding cannot generally be read off the magnitude of the control association.

## Background

Epidemiologists must separate the causal effect of A on Y from associations due to other mechanisms; noncausal associations are classed (besides chance) as **mismeasurement (e.g., recall bias)**, **confounding**, and **biased selection** of individuals into the analysis (ref 1, Hernán–Hernández-Díaz–Robins). Experimental biology prevents many such associations through the manipulation of experimental conditions, yet biologists still routinely run **negative controls** to rule out noncausal interpretations. The paper transplants this practice to epidemiology, defining when negative controls can detect confounding and arguing by example that they can also aid in detecting other errors.

## Methods

### Negative controls in experimental biology

Two general approaches address threats to causal inference: (1) **eliminate/adjust** unwanted differences (design + analysis: identical conditions, replication, matching/adjustment; in clinical trials, randomization + replication + adjustment for measured confounders); and (2) **negative controls** — rerun the experiment under conditions expected to give a **null** result and verify it does. Using the worked example of a cytokine hypothesised to enhance neutrophil killing of bacteria, three NC design strategies are:
- **Leave out an essential ingredient** (no neutrophils → bacterial counts should be equal with/without cytokine);
- **Inactivate the (hypothesised) active ingredient** (neutralising antibody to the cytokine → no killing if the cytokine is responsible);
- **Check for an effect impossible by the hypothesised mechanism** (use a bacterial species impervious to neutrophils → no difference).

### Negative controls in epidemiology — examples

- **Confounding (influenza vaccine in the elderly; Jackson et al, ref 7)**: observational studies show flu vaccination associated with large reductions in pneumonia/influenza hospitalization **and all-cause mortality** — both **nonspecific** outcomes with unknown, time-varying influenza contributions. Two negative-control-outcome checks: (i) **timing** — the "protection" was greatest **before**, intermediate **during**, and least **after** influenza season (a causal effect should be most prominent during the season), which the investigators took as evidence that confounding accounts for a substantial part of the "protection" (formally similar to the "leave-out-an-essential-ingredient" control, since influenza is essential to the causal pathway); (ii) **injury/trauma hospitalization** as an irrelevant outcome — vaccination was also "protective" against it, interpreted as evidence that some of the protection was due to inadequately controlled confounding (formally similar to the "check-for-an-effect-impossible-by-the-hypothesized-mechanism" approach). The check was prompted by a suspicion that uncontrolled confounding had exaggerated the apparent benefit.
- **Recall bias (multiple sclerosis; Zaadstra et al, ref 9)**: a recalled history of 5 different viral infections was positively associated with MS; **"probe variables"** (broken limbs, tonsillectomy, concussions — not plausibly MS-related) served as **negative control exposures**; their associations with MS were comparable in magnitude to the infections except one (infectious mononucleosis), implicating **recall bias** for the rest.
- **Selection bias / immortal time bias (nasal corticosteroids & asthma; Suissa & Ernst, ref 10)**: a single annual corticosteroid dose — too low to have a plausible biologic effect — was used as a **negative control exposure**; it was still "protective", suggesting that the earlier reported benefit was distorted by **immortal time bias** (a form of selection bias).

### U-comparability — the selection criterion

- **Negative control outcome N** (Fig 2): N should ideally have the **same incoming arrows as Y, except that A does not cause N**. To the extent the set of unobserved common causes (U) of A and Y overlaps with those of A and N, **N is "U-comparable" to Y**. If N and Y are **perfectly U-comparable** and N is not caused by A: an **A–N association**, analyzed by the same procedure as A–Y, **indicates bias** in A–Y; a **null A–N** implies A–Y is not likely biased through the examined pathways. In practice N is only **approximately** U-comparable, **at best** — so an A–N association may instead reflect a confounder U₂ of A–N that does not confound A–Y (false positive), and a null A–N may miss bias if N shares only *some* of the A–Y confounders (false negative). It would also be beneficial for the **L–N relationship** to be as similar as possible, quantitatively, to the **L–Y** relationship (to detect residual confounding by measured L / analytic errors).
- **Negative control exposure B** (Fig 3): the common causes of A and Y should be as nearly identical as possible to the common causes of B and Y; to that extent **B is "U-comparable" to A**. If B is **perfectly** U-comparable to A and does not cause Y, a B–Y association, analyzed with the same model as A–Y, indicates bias in A–Y and a null B–Y implies A–Y is unbiased (subject to the same approximate-comparability caveats; the source's sentence here literally reads "a null finding of A-N", an apparent carry-over typo from the symmetric negative-control-outcome paragraph — the intended notation in the exposure case is B–Y). Hypothetical example (the authors were not aware of a real one for confounding): tetanus booster receipt as an NC exposure for influenza-vaccine studies (since tetanus does not cause pneumonia).

## Identification

The conditions under which a negative control **detects confounding** of A–Y: a NC outcome N (or exposure B) must be **U-comparable** to Y (or A) — having the *same set of unobserved common causes* with A (or with Y) — and **lack the causal effect in question** (a NC outcome is not caused by A; a NC exposure does not cause Y). Under **perfect** U-comparability and with the same analysis as for A–Y, the NC association is a valid test: presence ⇒ bias in A–Y; absence ⇒ A–Y not likely biased through the examined pathways. The paper precisely characterises detection of the **existence and direction** of bias due to uncontrolled **confounding**; it argues by example that negative controls can also flag **recall bias (reverse causation)** and **selection bias**, but notes that recall bias has a different causal structure from confounding (its requirements are not outlined). Crucially, detection requires correct **subject-matter assumptions** that the chosen control is truly non-causal and U-comparable; wrong assumptions may make the NC analysis misleading.

## Results

As a methods/commentary paper, the "results" are the framework's outputs:
1. A typology of negative controls — **exposure controls** and **outcome controls** — with two of the three biology-derived design strategies mapped to an epidemiologic example.
2. The **U-comparability** criterion (Figs 2–3) and its analytic basis (eAppendices 1–2).
3. The **negative-control-vs-instrumental-variable** contrast (p. 387; Fig 3 shows Z and B): an **instrumental variable Z** is connected *causally* to A but **free of the confounding connections to Y from which A suffers**; a **negative control outcome** is connected to A through **all possible confounding routes but not causally**; a **negative control exposure** is connected to Y through all confounding routes but not causally. (The paper draws this as a "useful contrast"; negative controls and instruments are structural counterparts, defined by inverted relations to the confounding structure.)
4. The relation to **Hill's specificity-of-association** guideline (Hill 1965, ref 19; Weiss 2002, ref 22): the paper *suggests* that informative specificity tests are those meeting the criteria it outlines for negative control exposures or outcomes (i.e., U-comparable controls).

## Figures

Causal diagrams (DAGs).

### Figure 1 (p.384) — the confounded A→Y structure
![Figure 1](../source-figures/lipsitch-2010-negative-controls/curated/fig-01-page-2.png)

*Causal diagram for the effect of an exposure of interest (A) on an outcome of interest (Y), with confounders L (assumed measured) and U (assumed uncontrolled) that cause both A and Y. The dashed line between L and U indicates that either may cause the other, and they may share common causes.* Source: Lipsitch et al. (2010), p.384.

*Figure from Lipsitch et al. (2010), [original source](https://doi.org/10.1097/EDE.0b013e3181d61eeb). © its authors or publisher; not covered by this repository's licence.*

### Figure 2 (p.386) — ideal negative control outcome
![Figure 2](../source-figures/lipsitch-2010-negative-controls/curated/fig-02-page-4.png)

*Causal diagram showing an ideal negative control outcome N for use in evaluating studies of the causal relationship between exposure A and outcome Y. N should ideally have the same incoming arrows as Y, except that A does not cause N; to the extent this criterion is met, N is called U-comparable to Y.* Source: Lipsitch et al. (2010), p.386.

*Figure from Lipsitch et al. (2010), [original source](https://doi.org/10.1097/EDE.0b013e3181d61eeb). © its authors or publisher; not covered by this repository's licence.*

### Figure 3 (p.387) — ideal negative control exposure (vs instrument)
![Figure 3](../source-figures/lipsitch-2010-negative-controls/curated/fig-03-page-5.png)

*Causal diagram showing an ideal negative control exposure B for use in evaluating studies of the causal relationship between exposure A and outcome Y. B should ideally have the same incoming arrows as A; to the extent this criterion is met, B is called U-comparable to A. Z is an instrumental variable of the A-Y relationship and is depicted to illustrate the difference between an instrumental variable and a negative control variable.* Source: Lipsitch et al. (2010), p.387.

*Figure from Lipsitch et al. (2010), [original source](https://doi.org/10.1097/EDE.0b013e3181d61eeb). © its authors or publisher; not covered by this repository's licence.*

(eAppendix 1: analytic basis for a U-comparable NC outcome; eAppendix 2: NC exposure; eAppendix 3: why the magnitude of bias cannot generally be inferred from the magnitude of the control association.)

## Limitations

Author-stated caveats:

1. **Only approximate U-comparability in practice** — a real NC outcome N (or exposure B) is at best approximately U-comparable, so (a) an A–N (or B–Y) association can be a **false positive** (driven by a confounder U₂ of A–N (or B–Y) that does not confound A–Y), and (b) a null A–N (or B–Y) can be a **false negative** (missing bias when the control shares only some of the A–Y confounders).
2. **Blunt instrument** — "[a] properly selected negative control is a sensitive, but blunt, tool": a control "failure" does **not** identify *which* form of bias is operating.
3. **Magnitude not directly recoverable** — the **magnitude** of bias due to uncontrolled confounding cannot generally be inferred from the magnitude of a detected non-null control association without extra, science-based assumptions (eAppendix 3).
4. **Assumption-dependence** — choosing negative controls requires correct subject-matter assumptions; if the supposed non-causal/U-comparable relationship is wrong, the analysis may be misleading.
5. **Scope** — the conditions for detecting **confounding** are characterised precisely, but detection of recall bias (reverse causation) and selection bias is argued only by example (recall bias has a different causal structure, and its requirements are not outlined). Potential benefits must be weighed against the **cost** of measuring extra variables and the possibility that the assumptions behind the controls are faulty.

## Connections

- [src-nunez-2025-detection-bias-negative-control-outcomes](src-nunez-2025-detection-bias-negative-control-outcomes.md) — Núñez & Matthews (2025) cite this paper (their ref 13) and specialise the **negative-control-outcome** idea to **detection bias** in pragmatic trials / target-trial emulations, adding the shared-determinants-of-ascertainment condition.
- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) — the confounding structure (L, U) that negative controls are designed to probe.
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) — selection bias (incl. immortal-time bias in the corticosteroid example) as a second target of negative controls; the structural-selection-bias framing (Hernán–Hernández-Díaz–Robins, ref 1) this paper builds on.
- [src-hernan-2020-what-if-ch16-instrumental-variable-estimation](src-hernan-2020-what-if-ch16-instrumental-variable-estimation.md) — the **instrumental variable** the paper contrasts with negative controls (an IV is causally connected to A but free of the confounding connections to Y from which A suffers; a negative control is connected through confounding but not causally).
- [src-munafo-2017-collider-scope](src-munafo-2017-collider-scope.md) — collider/selection bias, a structural cousin of the biases negative controls detect.
- Referenced in prose (no page yet): **Hernán, Hernández-Díaz & Robins 2004** "A structural approach to selection bias" (ref 1); **Jackson et al. 2006** influenza-vaccine NC outcomes (ref 7); **Suissa & Ernst 2005** immortal-time-bias (ref 10); **Hernán & Robins 2006** "Instruments for causal inference: an epidemiologist's dream?" (ref 14); **Hill 1965** specificity (ref 19); **Weiss 2002** specificity (ref 22). Papers of the wiki on negative control exposures that cite this one: [src-smith-2012-negative-control-exposures](src-smith-2012-negative-control-exposures.md) and the reply [src-lipsitch-2012-negative-control-exposures](src-lipsitch-2012-negative-control-exposures.md), [src-weisskopf-2016-imperfect-negative-control-exposures](src-weisskopf-2016-imperfect-negative-control-exposures.md) (imperfect NCs), [src-flanders-2022-negative-control-identifiability](src-flanders-2022-negative-control-identifiability.md) and [src-flanders-2023-negative-control-bounds](src-flanders-2023-negative-control-bounds.md).

## Common confusions

Per CLAUDE.md Disambiguation Dictionary (Tier 1 Q4 mandatory):

- **Confounding vs Selection bias** — the paper classes noncausal A–Y associations as mismeasurement, **confounding**, and **selection bias**, and gives an example of negative controls used to detect each (influenza-vaccine = confounding; corticosteroid immortal-time = selection bias; MS-recall = mismeasurement/recall bias). It precisely characterises the conditions for detecting **confounding**; recall bias has a **different causal structure** (reverse causation). A single negative control's "failure" does not reveal which mechanism is at play.
- **Negative control vs Instrumental variable** *(in-paper structural distinction, not a Disambiguation Dictionary row)* — both are auxiliary variables defined by their relation to the A–Y confounding structure, but with **opposite requirements** (the paper draws this as a "useful contrast"): an **IV** is connected *causally* to A and is **free of** the confounding routes to Y from which A suffers; a **negative control** is connected to A (or Y) through **all the confounding routes but not causally** (it is used to *detect* bias). A negative control therefore does not meet the requirements of an instrument, nor an instrument those of a negative control.

## Quotes

> "We distinguish 2 types of negative controls (exposure controls and outcome controls), describe examples of each type from the epidemiologic literature, and identify the conditions for the use of such negative controls to detect confounding." (Abstract)

> "The essential purpose of a negative control is to reproduce a condition that cannot involve the hypothesized causal mechanism but is very likely to involve the same sources of bias that may have been present in the original association." (Choice of Negative Controls)

> "If N and Y are perfectly U-comparable and N is not caused by A, then a null finding of A-N implies that the A-Y association is not likely biased by the pathways examined through this negative control." (Choice of Negative Controls)

> "An instrumental variable is any variable that is connected causally to A but free of any of the confounding connections to Y from which A suffers. In contrast, a negative control outcome is connected to A through all possible confounding routes but not causally. Similarly, a negative control exposure is connected to Y through all possible confounding routes but not causally." (Choice of Negative Controls)

> "A properly selected negative control is a sensitive, but blunt, tool to probe the credibility of a study. The 'failure' of a negative control—the finding of an association that is judged not to be plausibly causal—does not identify what form of bias is operating." (Discussion)

## Open Questions

1. U-comparability is defined relative to the **unobserved** common causes U — which are, by construction, unmeasured. How can an investigator argue convincingly that a candidate control is U-comparable (rather than merely L-comparable on measured confounders), and is there a sensitivity-analysis framework for *partial* U-comparability?
2. The paper precisely characterises detection of **confounding** but only sketches detection of recall bias and selection bias. What are the formal causal conditions under which a negative control detects **selection bias** (vs confounding), given their different DAG structures — and can a single control distinguish which is operating?
3. eAppendix 3 argues the *magnitude* of bias cannot generally be inferred from the magnitude of the control association without extra assumptions. What minimal, scientifically grounded assumptions (e.g., on the U–N vs U–Y arrow strengths) license a *quantitative* bias correction — the direction later taken by proximal/negative-control causal inference?
4. The negative-control-vs-instrumental-variable duality suggests a unifying structural account. Can the same variable sometimes serve as both (under different assumptions), and how does the choice between "use it to identify" vs "use it to detect bias" depend on confidence in the exclusion/no-cause assumption?

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-21 — [hardening-sweep] (full-80 batch5, audit-only — status stays ai-verified): 2 figure page-locator fixes. §Figures Figure 2 (heading + Source) p.385 → p.386 and Figure 3 p.386 → p.387 — both off-by-one, confirmed via the PDF running-header footers (Fig 2 caption sits between the "385" and "386" footers → p.386; Fig 3 between "386" and "387" → p.387; Figure 1's p.384 is correct, unchanged). 1 finder candidate refuted: the §Quotes single-quoted 'failure' is correct nested-quote typography (the source's double-quoted "failure" nests as single inside the wiki's outer double-quote blockquote). Beyond-cosmetic (numeric) → page appended to `cross-verify-queue.md` (stale-reverify); GPT /cross-verify deferred to the end-of-run phase. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch5.md`.

</details>
