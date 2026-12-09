---
title: "Treatment-confounder feedback"
type: concept
tags: [treatment-confounder-feedback, time-varying-treatment, time-varying-confounder, collider, selection-bias, confounding, g-methods, sequential-exchangeability, DAG, ATE]
created: 2026-07-02
last_updated: 2026-10-15
status: cross-verified
audit_scope: facts-only
audited_on: 2026-07-02
audited_by: opus-confirming-ci-audit-wf-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-07-02
sources: [hernan2020causalinferencewhat]
paradigm: hybrid
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-07-02 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-10-15, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

# Treatment-confounder feedback

## TL;DR

**Treatment-confounder feedback** is the structural configuration — central to time-varying-treatment settings — in which a time-varying confounder $`L_k`$ both (i) **affects** subsequent treatment $`A_k`$ and (ii) is **itself affected by** prior treatment $`A_{k-1}`$: "the confounder affects the treatment and the treatment affects the confounder. There is treatment-confounder feedback" (Hernán & Robins 2020, Ch 20, §20.1, p. 267). Its defining consequence is that **traditional adjustment methods — stratification, outcome regression, matching — cannot validly estimate the effect of a time-varying treatment strategy**, even when every confounder is measured and sequential exchangeability holds: "even if we had all the information required to validly estimate the average causal effect of any treatment strategy, we would be generally unable to do so" (Ch 20, §20.1, p. 267). The mechanism is **collider bias**: because $`L_1`$ is a common effect of prior treatment $`A_0`$ and an unmeasured cause $`U_1`$, conditioning on $`L_1`$ opens the noncausal path $`A_0 \to L_1 \leftarrow U_1 \to Y`$, so "stratification eliminates confounding for $`A_1`$ at the cost of introducing selection bias for $`A_0`$" (Ch 20, §20.3, p. 272). The effect remains *identified* (sequential exchangeability + positivity + consistency all hold); what fails is *estimation* by conventional methods — the resolution is **g-methods** (Ch 20, §20.4, p. 274; implemented for time-varying treatments in Ch 21).

## Definition

The setting is a **time-varying treatment** $`\bar{A} = (A_0, A_1, \ldots, A_K)`$ whose value may change at each time $`k`$, with time-varying covariates $`\bar{L}_k`$ and outcome $`Y`$ (Hernán & Robins 2020, Ch 19, §19.1). A covariate $`L_k`$ is a **time-varying confounder** when it is needed at time $`k`$ to block backdoor paths from $`A_k`$ to $`Y`$ (Ch 19, §19.6). Treatment-confounder feedback is the *additional* structure in which that confounder is caught in a two-way loop with treatment over time:

- **$`L_k \to A_k`$** — the confounder influences the treatment decision (e.g., CD4 cell count drives the choice to give antiretroviral therapy).
- **$`A_{k-1} \to L_k`$** — prior treatment influences the future confounder (e.g., past therapy raises future CD4 count).

Feedback is what distinguishes this from ordinary time-varying confounding. In **time-varying confounding *without* feedback** (Figure 20.2), $`L_k`$ is still a time-varying confounder but is *not* affected by prior treatment — the arrows from $`A_{k-1}`$ into future $`L_k`$ and $`U_k`$ are absent (Ch 20, §20.1, p. 267). A single acyclic causal diagram can represent the apparent cycle by elaborating it in discrete time — $`A_{k-1} \to L_k \to A_k \to L_{k+1} \to \cdots`$ — so "feedback" does not require a graphical cycle (Ch 20, Fine Point 20.1, p. 268).

## Why traditional adjustment fails: collider bias

Traditional confounder-adjustment methods work by **conditioning** on the confounder $`L_1`$ (stratifying, or entering it in a regression). Under treatment-confounder feedback that conditioning backfires, because $`L_1`$ is a **collider**: it is a common effect of prior treatment $`A_0`$ (via $`A_0 \to L_1`$) and an unmeasured cause $`U_1`$ of the outcome (via $`U_1 \to L_1`$ and $`U_1 \to Y`$). Conditioning on the collider $`L_1`$ opens the previously-blocked noncausal path $`A_0 \to L_1 \leftarrow U_1 \to Y`$ (Figure 20.5), inducing a spurious association between past treatment $`A_0`$ and $`Y`$ within levels of $`L_1`$ (Ch 20, §20.3, p. 271; see [collider](collider.md), [d-separation](d-separation.md), and the [collider-stratification-bias](../pitfalls/collider-stratification-bias.md) instance). Intuitively, among those with a low CD4 count ($`L_1 = 1`$), being on treatment ($`A_0 = 1`$) becomes a marker for severe immunosuppression — a high value of the unmeasured $`U_1`$ — so within a stratum of $`L_1`$ the past treatment $`A_0`$ carries outcome information it should not (Ch 20, §20.3, pp. 271–272).

The result is a bias **trade-off rather than a clean fix**: conditioning on $`L_1`$ does remove $`L_1`$'s confounding of the later treatment $`A_1`$, but at the price of a new selection bias for the earlier treatment $`A_0`$ — "stratification eliminates confounding for $`A_1`$ at the cost of introducing selection bias for $`A_0`$" (Ch 20, §20.3, p. 272); the net bias depends on the relative magnitude of the confounding removed and the selection bias created (Ch 20, §20.3, p. 272). The same failure arises in observational studies where $`L_1`$ and $`A_0`$ share an unmeasured cause $`W_0`$ (Figure 20.6), and it is **not** repaired by switching to outcome regression, because "regression is a conventional stratification-based method itself" (Ch 20, §20.4, p. 273–274). A similar argument applies to matching.

A subtlety (Fine Point 20.2): the bias occurs even when the confounder is **not** on a causal pathway from treatment to outcome, so the familiar time-fixed maxim that variables on a causal pathway cannot be confounders is inaccurate for time-varying treatments (Ch 20, Fine Point 20.2, p. 272).

## The numerical demonstration

Chapter 20 makes the failure concrete with a hypothetical **sequentially randomized trial of 32,000 individuals** with HIV at two time points, constructed so that the sharp null holds — treatment has **no** causal effect on any individual's $`Y`$ — and all identifiability conditions hold by design (Ch 20, §20.2, p. 268–269). Because the data are constructed under the sharp null, the true effect of comparing "always treat" to "never treat" is exactly **0** (sequential randomization makes that effect *identifiable*, not zero). Yet:

- an **unadjusted** comparison of "always treat" versus "never treat" yields $`54.7 - 68.0 = -13.3`$ (biased by the unaddressed confounding of $`A_1`$ by $`L_1`$);
- **stratifying on $`L_1`$** yields $`76 - 84 = -8`$ in the $`L_1 = 0`$ stratum and $`44 - 52 = -8`$ in the $`L_1 = 1`$ stratum — the *same* $`-8`$ in both strata, so no weighted average of the stratum-specific estimates can recover the correct value of 0 (Ch 20, §20.2, p. 271).

Both non-null estimates are artefacts: the $`-13.3`$ is residual confounding, and the $`-8`$ is the collider-induced selection bias created by the adjustment itself (Ch 20, §20.2–§20.3, pp. 270–272).

## Identification holds; estimation fails

Treatment-confounder feedback is a clean illustration that **identification is necessary but not sufficient** (see the Disambiguation Dictionary, identification vs estimation). In the worked trial the effect is *identified*: sequential exchangeability $`Y^g \perp\!\!\!\perp A_k \mid \bar{A}_{k-1}, \bar{L}_k`$, positivity, and consistency all hold (Ch 19, §19.4; Ch 20, §20.2, p. 269). What fails is the *estimation method*: stratification, regression, and matching cannot recover the identified effect because they condition on a feedback confounder. Chapter 19 states the point in advance — "even if all confounders were correctly measured and modeled, most adjustment methods may still result in biased estimates when comparing treatment strategies" (Ch 19, §19.6, pp. 265–266).

## Resolution: g-methods

The prescription is explicit: "G-methods are needed to appropriately adjust for time-varying confounders in the presence of treatment-confounder feedback" (Ch 20, §20.4, p. 274). The g-methods — the g-formula (standardization), [IP weighting](../methods/ip-weighting.md) of marginal structural models, and g-estimation of structural nested models — succeed precisely because they adjust for the treatment and covariate **history** *without* conditioning on the feedback confounder in the biasing way (Ch 19, §19.4, p. 261). Chapter 21 implements all three on the *same* 32,000-individual example and recovers the correct null estimate of **0** where the traditional methods failed (Ch 21, §21.1, §21.2, §21.4): the g-formula standardizes to the confounder distribution $`f(l_1 \mid a_0)`$, IP weighting builds a pseudo-population by weighting on the product over time of inverse treatment probabilities, and g-estimation fits one blip function per time point. (One caveat specific to the parametric g-formula — the *g-null paradox* — is that when $`L_k`$ has any discrete components, the non-saturated parametric models the g-formula requires cannot all be correctly specified, so model misspecification biases it even under the sharp null; IP weighting of marginal structural mean models and g-estimation do not share this flaw; Ch 21, Technical Point 21.3, p. 286.)

## Practical consequences

- **Adjusting for past treatment.** Adding a direct arrow $`A_0 \to A_1`$ creates further biasing paths through $`L_1`$, so sequential exchangeability at time $`k`$ generally requires conditioning on the treatment history $`\bar{A}_{k-1}`$, not only on covariates (Ch 20, §20.5, p. 274). For a time-fixed treatment this motivates the **new-user design** — restricting the analysis to individuals who had not used treatment in the past (Ch 20, §20.5, p. 275).
- **Mismeasured past treatment.** Because past treatment must be conditioned on, mismeasuring it matters: "contrary to a widespread belief, mismeasurement of treatment—even if the measurement error is independent and non-differential—may cause bias under the null" (Ch 20, §20.5, p. 275).

## Paradigm note

This page records `paradigm: hybrid`, matching its primary grounding chapter (What If Ch 20, `paradigm: hybrid`). The classification is genuinely blended: the *problem* of treatment-confounder feedback and its *solution* (g-methods for time-varying treatments) are Robins-school — the general counterfactual theory of treatment strategies was first articulated by Robins (1986, 1987, 1997a) (Ch 19, §19.1, p. 256), and the two implementing chapters (Ch 19 and Ch 21) both carry `paradigm: Robins` — while the *structural explanation* of why traditional adjustment fails is read off a DAG using Pearl-school d-separation / collider reasoning. Because the paradigm tag is a judgment rather than a first-party self-description, `confidence_in_my_understanding` is capped at `low` per the five-question mantra hard gate (CLAUDE.md § Workflow rules).

## Connections

- [src-hernan-2020-what-if-ch20-treatment-confounder-feedback](../sources/src-hernan-2020-what-if-ch20-treatment-confounder-feedback.md) (defines) — the concept, the collider mechanism (Figure 20.5), the 32,000-individual demonstration, the confounding/selection-bias trade-off, and the g-method prescription.
- [src-hernan-2020-what-if-ch19-time-varying-treatments](../sources/src-hernan-2020-what-if-ch19-time-varying-treatments.md) (grounds) — the time-varying-treatment setting: treatment strategies, sequential exchangeability, and the definition of a time-varying confounder that feedback builds on.
- [src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments](../sources/src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments.md) (grounds) — the resolution: the g-formula, IP weighting of marginal structural models, and g-estimation of structural nested models recover the null on the same example.
- [collider](collider.md) — the structural role $`L_1`$ plays; conditioning on this common effect is what opens the biasing path.
- [d-separation](d-separation.md) — the blocking/opening rules that make conditioning on the collider $`L_1`$ open $`A_0 \to L_1 \leftarrow U_1 \to Y`$.
- [collider-stratification-bias](../pitfalls/collider-stratification-bias.md) — the general pitfall this concept instantiates in the time-varying setting.
- [selection-bias](selection-bias.md) — the bias *introduced* by adjusting; [confounding](confounding.md) — the bias being *adjusted for*; feedback entangles the two.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (grounds) — sequential exchangeability is its time-varying generalization; feedback shows it can hold yet leave traditional estimation biased.
- [ip-weighting](../methods/ip-weighting.md) — the concrete g-method whose time-varying extension resolves the feedback problem.
- [g-methods](../methods/g-methods.md) — the umbrella class of methods that resolves feedback.

Forward-references in prose (target pages not yet authored; no wikilinks until they exist): a **sequential-exchangeability** concept page, a **time-varying-confounder** concept page, and a **treatment-strategy** concept page.

## Common confusions

Related distinctions:

- **Confounding vs Selection bias (Disambiguation row 7).** Ordinarily these are distinct failure modes with opposite remedies — control the confounder, do not control the collider. Treatment-confounder feedback is the setting where they become **entangled**: the very act of controlling the time-varying confounder $`L_1`$ (to remove its confounding of $`A_1`$) conditions on a collider and thereby *creates* selection bias for $`A_0`$ (Hernán & Robins 2020, Ch 20, §20.3, p. 272). The two biases are not additive alternatives here; adjusting one induces the other.
- **Identification vs Estimation (Disambiguation row 13).** The feedback example separates them cleanly: the effect of "always treat" versus "never treat" is *identified* (sequential exchangeability + positivity + consistency hold), yet traditional *estimators* return biased answers. Writing "the effect cannot be estimated here" conflates the two — the effect is identified; only the *conventional* estimators fail, and g-methods estimate it correctly (Ch 20, §20.2–§20.4).
- **Time-varying confounding vs Treatment-confounder feedback (Disambiguation row 40).** Not every time-varying confounder involves feedback. Time-varying confounding can exist *without* feedback when $`L_k`$ is not affected by prior treatment (Figure 20.2), and traditional adjustment is not defeated by the collider mechanism in that case. Feedback is the *additional* structure ($`A_{k-1} \to L_k`$) that makes conditioning on $`L_1`$ open a collider path (Ch 20, §20.1, p. 267).

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md § Conventions rule 7 Dual-track. -->

## Open Questions

Synthesis-gaps — what the surveyed sources leave open for this definitional anchor:

- **Sizing the net bias.** The trade-off framing (confounding removed vs selection bias created) tells the *direction* of the competing errors but the sources give no general rule for the *magnitude* of the residual when subject-matter knowledge is incomplete; the worked example fixes it by construction (sharp null), not by a sensitivity framework.
- **The non-feedback case worked through.** The collider-bias argument of Chapter 20 depends on the $`A_{k-1} \to L_k`$ feedback arrow, so it no longer applies under time-varying confounding *without* feedback (Figure 20.2); the chapter nonetheless works no numerical example for that case, leaving the boundary between "traditional adjustment is fine" and "g-methods are required" qualitative.
- **Feedback under a non-null effect.** The numerical demonstration is entirely under the sharp null; the chapter states the bias also arises when treatment has a non-null effect (Figure 20.7) but provides no non-null numerical illustration, so the interaction between a real effect and the feedback-induced bias is left unquantified.

<details>
<summary>Maintenance history</summary>

- 2026-07-02 — Page created (AI-authored under the user-authorized definitional-anchor batch; resolves the forward-referenced dangling target `[[wiki/concepts/treatment-confounder-feedback]]`, referenced by What If ch20/ch21 with the `wiki/concepts/` path and by ch19 with a `wiki/pitfalls/` path — the path/type split resolved to `concept` per the user-confirmed taxonomy, with the ch19 `pitfalls/` referrer scheduled for retarget to `concepts/`). All claims grounded in the single `sources:` entry `hernan2020causalinferencewhat` via its **ai-verified** source pages (What If Ch 20 primary; Ch 19 for the time-varying setting / sequential exchangeability; Ch 21 for the g-method resolution); every verbatim quote copied from those pages' `## Quotes` blocks; the 32,000 / −13.3 / −8 / 0 demonstration figures copied verbatim from Ch 20 §20.2–§20.3; source-page-vs-paper-object citations follow the non-source quote-provenance convention. `status: draft` pending fresh-spawn confirming CI-audit + cross-model verification before promotion.
- 2026-07-02 — Promoted `draft → audit-passed → ai-verified` via the non-source two-gate method. **Gate 1** (dual-blind cold-opus confirming audit, fidelity + coherence lenses, workflow `wf_3abded45-a64`): coherence lens clean (0 findings); fidelity lens 0 Critical / 0 Major / 1 Minor — a g-methods §-range locator ("Ch 21, §21.1–§21.3") that mis-covered the doubly-robust §21.3 and omitted g-estimation's §21.4; fixed to the exact three-section enumeration "§21.1, §21.2, §21.4". **Gate 2** (codex(gpt-5.5) source-truth-bundle cross-model gate, grounding = ai-verified What If Ch 20 + Ch 19 + Ch 21): converged over 4 rounds by angle-exhaustion (genuine defects r1=2 → r2=1 → r3=1 → r4=0). Fixes: r1 tightened the g-formula standardization phrasing ("standardizes to the confounder distribution $`f(l_1\mid a_0)`$") and named the g-null-paradox mechanism (non-saturated models cannot all be correctly specified when $`L_k`$ has discrete components, per Technical Point 21.3); r2 disciplined the non-feedback Open Question to the negative claim the source supports (the collider argument depends on the $`A_{k-1}\to L_k`$ arrow); r3 corrected a causal mis-attribution (the true effect is 0 by the **sharp null**, not by sequential randomization, which only makes it identifiable). r4's 5 MISMATCH all adjudicated false-positive / frontmatter-stripped-metadata first-party (incl. verifying every double-quote is a verbatim sub-fragment of the source `## Quotes` blocks). Audit triple + cross_model pair written; `index.md` + `log.md` synced; NOT queued in `cross-verify-queue.md` (grounding sources already ai-verified). Report: `_meta/audit-reports/2026-07-02-treatment-confounder-feedback-concept-gate.md`. Verification ladder: non-source two-gate.

</details>
