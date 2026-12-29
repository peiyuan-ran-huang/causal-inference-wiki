---
title: "The Role of Assignment in Defining and Identifying Causal Effects in Randomized Trials"
type: source
tags:
  - RCT
  - per-protocol
  - ITT
  - ATE
  - assignment
  - exclusion-restriction
  - SWIG
  - DAG
  - identification
  - estimand
  - positivity
  - consistency
  - confounding
  - collider
  - g-formula
  - treatment-confounder-feedback
  - adherence
  - blinding
  - methods-paper
created: 2026-09-22
last_updated: 2026-12-29
status: cross-verified
sources:
  - dahabreh2026roleassignmentdefining
citation_key: dahabreh2026roleassignmentdefining
study_design: methods-paper
paradigm: Robins
estimand:
  - per-protocol
  - ATE
doi: 10.1097/EDE.0000000000002034
pmid: 42573193
audit_scope: facts-only
audited_on: 2026-09-22
audited_by: CI-wiki-audit-v0.11
cross_model_verified_by: codex(gpt-5.6-sol)
cross_model_verified_on: 2026-09-22
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-09-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1097/EDE.0000000000002034](https://doi.org/10.1097/EDE.0000000000002034) · [PubMed 42573193](https://pubmed.ncbi.nlm.nih.gov/42573193/)

# The Role of Assignment in Defining and Identifying Causal Effects in Randomized Trials

## TL;DR

Dahabreh, Ung, Hernán and Chiu argue **by example** that the **per-protocol effect** and the **effect of the treatment strategy** are two different causal estimands in a randomized trial, and that the difference survives randomization. The per-protocol effect is a contrast of counterfactuals under **joint** intervention on assignment and treatment, `E[Y^{z=1,a=1} - Y^{z=0,a=0}]`; the effect of treatment is a contrast under intervention on **treatment alone**, `E[Y^{a=1} - Y^{a=0}]`, leaving assignment "at its natural value under the trial's assignment regime" (p. 3). Three things follow, and the paper keeps them separate throughout. (i) **Definition**: because the per-protocol effect carries a superscript `z`, it "encompasses both the effect of following a treatment strategy and any potential effect of the process by which the strategy is assigned" (p. 1), so it is **potentially** trial-specific — the paper's own hedge is "all three estimands are **potentially** trial-specific" (p. 3), and the p. 1 sentence is likewise modal: "the per-protocol effect of the same treatment strategies may vary between trials with different assignment processes (e.g., blinded vs. nonblinded …)" (p. 1). (ii) **Equality**: the two are "guaranteed to be equal" (p. 7) only when assignment "affects the outcome only through treatment" — that inflection is the Conclusion's, on p. 8; p. 7 prints the same condition as "assignment **must affect** the outcome only through treatment", which is where the necessity ("only when") comes from — i.e. under an exclusion restriction; the paper is careful that failure of the guarantee is not failure of numerical agreement — the estimands are "generally distinct (even though their numerical values may coincide in a particular population)" (p. 7). (iii) **Identification**: in some structures **both** estimands require information on assignment `Z`, "even when assignment is randomized" (p. 7), because conditioning on the postassignment covariates `X` opens a collider path that only `Z` blocks. The practical target is the trial whose assignment process differs materially from routine practice — blinding being the paper's running example.

This page covers the **main article** (8 pp.) and the **full eAppendix** (eAppendix 1-8, 24 pp. incl. Web Tables 1-2 and eFigures 1-8).

## Background

The paper opens against an **interpretation in circulation**, not against a technique. The per-protocol effect "is often defined as the effect of receiving the assigned treatment strategies as specified in the trial protocol" (p. 1, refs 1-2 = Hernán & Hernández-Díaz 2012; Hernán & Robins 2017), but it "is sometimes interpreted as reflecting the effect of the treatment strategy itself, regardless of assignment" (Abstract). The paper's claim is that the second reading does not follow from the first: "Here, we argue by example that this is not necessarily the case."

Two mechanisms are given by which assignment can reach the outcome other than through the received treatment, and the paper offers them as distinct cases rather than as one. First, **awareness**: "in randomized trials without "blinded" assignment, trial participants are aware of the treatment strategy they were assigned to, which may influence the outcome through pathways that are separate from the treatment strategy itself" (p. 1). Second, and stated to survive blinding, **the stochastic character of assignment itself**: "Certain aspects of the assignment process, such as its stochastic nature, may also independently influence the outcome even when participants are blinded to the assigned treatments" (p. 1). The applied consequence is a transportability-flavoured one the paper states without using identification language for it: the interpretation of trial results matters "when the process of recommending treatments in practice is materially different from the process of assigning treatments in experimental settings; for example, blinding and randomization are not commonly used when making treatment recommendations in clinical practice" (p. 1, ref 3).

Scope is set narrowly and said to be so: "point (time-fixed) treatments and an outcome measured at the end of follow-up" (p. 1), with binary assignment and binary treatment (p. 2). Generalization is asserted, not demonstrated: the arguments "readily generalize to strategies that require treatment to be sustained over time, and to cases in which treatment assignment and the received treatment strategy have more than two levels" (p. 2).

## Methods

This is a **methods paper with no data** — the article states "No datasets are used in this paper" (p. 1). What stands in for a Methods section is a causal model, a data structure, and a set of simplifying assumptions.

**Data structure** (p. 2). Trial data are modelled "as a simple random sample from an (infinite) population underlying the trial" (refs 7-8). Collected for each participant: assignment to the treatment strategy `Z`; **postassignment covariates** `X`, "measured after treatment assignment but before receiving treatment"; the received treatment `A`; and the outcome at end of study `Y` ("continuous, count, or binary"). The model additionally includes **unmeasured** covariates `U`.

The role given to `X` is deliberately triple, and it is what makes the paper's structures bite: the postassignment covariates "reflect factors that may be affected by assignment, may influence adherence to the assigned strategy, and may be common causes of treatment and the outcome" (p. 2). The paper's empirical warrant for such variables existing is that they "may be collected in trials with a delay between randomization and the first administration of treatment, or trials where the health status of study participants can change over short periods of time" (p. 2).

Baseline (preassignment) covariates are **deliberately excluded** from the exposition, with a stated reason: such data "are not necessary to identify the intention-to-treat effect in trials that are marginally randomized at baseline", and "in our examples, baseline covariate data are also not necessary to identify the per-protocol effect or the effect of the treatment strategy" (p. 2).

**Causal model** (p. 2). The authors "adopt a finest fully randomized causally interpretable structured tree graph causal model" (refs 4, 14 = Robins 1986; Richardson & Robins 2013), in which "counterfactuals induced by intervening on any variable are considered well-defined, and consistency holds for all these interventions." The counterfactuals the arguments actually invoke are enumerated: `X^z`, `A^z`, `Y^z` (intervention on assignment); `Y^{z,a}` (joint intervention); and `Y^a` (intervention on treatment alone). A temporal-ordering restriction is imposed on the covariates: "by the temporal ordering of the variables, `X^{z,a} = X^z` for all `z` and `a`" (p. 2).

**Simplifying assumptions** (p. 2), three, each with the paper's own qualifier preserved:

1. **No losses to follow-up** — "even though the issues we discuss also apply to studies with incomplete follow-up or other reasons for censoring."
2. **Trial-participation effects not considered** — the paper's own wording is that "we do not consider the effects of trial participation because our goal is to learn about the population of trial participants", which is a **scope decision, not an assumption that the effect is zero**; generalizability and transportability "arise when using trials to learn about clinically relevant target populations, but we defer these issues to future work" (refs 9-10). The paper lists it among its "simplifying assumptions" while wording it as a non-consideration, and both are preserved here.
3. **Positivity of the joint distribution of `(Z, X, A)`** — "such that the joint density `f(Z = z, X = x, A = a) > 0` for all `z, x, a` values." The paper immediately marks this as **stronger than needed**: "This positivity condition is stronger than necessary for many of the identification results we provide below, but it does considerably simplify the presentation." The worked case for the slack is nonadherence outside the randomized set: the results "also apply when participants may receive a treatment that has zero probability of being assigned in the trial, as may occur when nonadherent trial participants seek treatments outside the set of treatment strategies randomized in the trial." Weaker conditions are given in eAppendix 5 (transcribed under § Identification).

**Graphical apparatus**. Interventions are represented with **single world intervention graphs** (SWIGs, ref 14), one SWIG per intervention: on `Z` (panel B), jointly on `Z` and `A` (panel C), and on `A` alone (panel D). Identification results in the main text use **g-formula (nested expectation) expressions** (ref 4); "in eAppendix 4 … we provide equivalent weighting reexpressions of the identifying functionals" (p. 4).

## Identification

### The three estimands, as defined

| Estimand | Definition (verbatim form) | Intervention |
|---|---|---|
| **Intention-to-treat effect** | `E[Y^{z=1} - Y^{z=0}]` | assignment only, "without separate intervention on treatment" (p. 3) |
| **Per-protocol effect** | `E[Y^{z=1,a=1} - Y^{z=0,a=0}]` | **joint**, "to set assignment `Z` to `z` and treatment `A` to the assigned treatment `a = z`" (p. 3) |
| **Effect of treatment** | `E[Y^{a=1} - Y^{a=0}]` | treatment only, "leaving assignment at its natural value under the trial's assignment regime" (p. 3) |

The paper's own name for the third is "the effect of the treatment strategy", shortened to "the effect of treatment" "because, in our time-fixed setting, the treatment strategy is fully implemented at the time of its receipt" (p. 3). **The mapping of that third estimand onto this vault's `ATE` enum value is this page's**, not the paper's — Dahabreh et al. never write "average treatment effect" or "ATE"; the frontmatter tag records the enum slot for a marginal counterfactual contrast setting `A` for the whole trial population.

**All three are *potentially* trial-specific** — the paper's own hedge: "We note that all three estimands are potentially trial-specific because each depends on the type of assignment" (p. 3). For ITT and per-protocol this is visible in the notation ("both of which include the superscript `z` indicating intervention on assignment"); for the effect of treatment the paper makes it explicit by rewriting the components (p. 3):

`E[Y^a] = E[Y^{Z,a}] = ∑_z E[Y^{Z,a}|Z = z] Pr[Z = z] = ∑_z E[Y^{z,a}|Z = z] Pr[Z = z]`

which "reminds us that the potential outcomes under intervention on treatment can potentially depend on the assignment process and its effect on the outcome, as they occur in the population under study" (p. 3).

### Consistency conditions actually invoked

The model assumes consistency "for all possible interventions", but the arguments "explicitly invoke only a subset" (p. 2): if `Z = z`, then `X^z = X`, `A^z = A`, and `Y^z = Y`; if `A = a`, then `Y^a = Y`; and if `Z = z` and `A = a`, then `Y^{z,a} = Y`.

### The identifying functionals

**Seven** mean functionals and **four** effect contrasts appear across the article and eAppendix, inventoried below. Four of the means (`γ`, `φ`, `χ`, `ψ`) and all four contrasts are introduced in the main text; the remaining three means (`ρ`, `θ`, `μ`) appear only in the eAppendix, defined in the Web Table 2 footnote and derived in eAppendix 3. All are transcribed in the source's own notation.

| Functional | Definition | Where |
|---|---|---|
| `γ(z)` | `E[Y \| Z = z]`, for `z = 0, 1` | main text, p. 4 |
| `δγ` | `≡ γ(z = 1) - γ(z = 0)` | main text, p. 4 |
| `φ(z, a)` | `E[E[Y \| Z, X, A = a] \| Z = z]`, for `z = 0, 1` and `a = 0, 1` | main text, p. 4 |
| `δφ` | `≡ φ(z = 1, a = 1) - φ(z = 0, a = 0)` | main text, p. 4 |
| `χ(a)` | `E[E[Y \| Z, X, A = a]]`, for `a = 0, 1` | main text, p. 4 |
| `δχ` | `≡ χ(a = 1) - χ(a = 0)` | main text, p. 4 |
| `ψ(a)` | `E[E[Y \| X, A = a]]`, with `a = 0, 1` | main text, p. 5 |
| `δψ` | `= ψ(a = 1) - ψ(a = 0)` | main text, p. 5 |
| `ρ(z, a)` | `E[Y \| Z = z, A = a]` | Web Table 2 footnote; eApp 3 |
| `θ(a)` | `E[E[Y \| Z, A = a]]` | Web Table 2 footnote; eApp 3 |
| `μ(a)` | `E[Y \| A = a]` | Web Table 2 footnote; eApp 3 |

The discriminating feature, and the paper's point: **`φ` and `χ` condition on `Z`; `ψ` does not.** `ψ` "and `δψ` do not involve adjustment for (conditioning on) assignment" (p. 6), which is why, **among the three functionals the main text develops**, the availability of `ψ` is what decides whether an analysis of the effect of treatment needs the assignment variable.

`ψ` is **not** the only assignment-free route in the paper, and reading it as such gets DAG 8 wrong. Of the seven means, exactly two omit `Z` — `ψ(a)` and `μ(a)` — and of the eAppendix's three additional means only `μ` is one of them, since `ρ(z, a)` and `θ(a)` both condition on `Z`: under DAG 8, `E[Y^a]` is identified with `μ(a) = E[Y \| A = a]`, which involves neither `Z` nor `X` — while `ψ` fails there, because "because `Y^a ⊥̸⊥ A\|X`, `E[Y^a]` cannot be identified with `ψ(a)`" (eApp 3, p. 15). The general statement of when assignment may be omitted is eAppendix 6's, transcribed below, and it is phrased in terms of blocking the open `A`-`Y` path rather than in terms of any one functional.

### Conditional independencies, by intervention

Read off the SWIGs (main text pp. 4-5; derivations eAppendix 1-3):

- Panel B (set `Z` to `z`): `Y^z ⊥⊥ Z` → identifies `E[Y^z]` with `γ(z)`.
- Panel C (set `Z` to `z` and `A` to `a`): `Y^{z,a} ⊥⊥ Z` **and** `Y^{z,a} ⊥⊥ A^z | (X^z, Z)` → identifies `E[Y^{z,a}]` with `φ(z, a)`. eAppendix 3 records that these hold for **DAGs 1 through 8**, because "the DAGs (panel A) of Figures 2 through 8 are subgraphs of DAG 1".
- Panel D (set `A` to `a`): `Y^a ⊥⊥ A | (Z, X)` → identifies `E[Y^a]` with `χ(a)`. Also holds for DAGs 1 through 8.
- Panel D in the subset of structures that remove `Z → X` or `Z → A` (DAGs 2, 3, 4 and 6 — Figure 2D is the main text's instance): the **additional** condition `Y^a ⊥⊥ A \| X` → identifies `E[Y^a]` with `ψ(a)`. eAppendix 3 attaches this to the **edge removal**, not to the exclusion restriction: "First, consider when the edge `Z → X` or `Z → A` is removed (i.e., DAGs in Figures 2, 3, 4, and 6). The SWIGs under intervention to set treatment `A` to `a` encode an additional independence condition: `Y^a ⊥⊥ A\|X`" (p. 13). The two conditions are genuinely independent of one another: **DAG 5 satisfies the exclusion restriction and still fails `Y^a ⊥⊥ A\|X`** (Web Table 1, row 5), so the exclusion restriction alone does not deliver `ψ`.

Each derivation in eAppendix 3 is annotated step by step; the `φ(z, a)` chain, for instance, runs "the first step follows from `Y^{z,a} ⊥⊥ Z`; the second from the law of total expectation; the third from `Y^{z,a} ⊥⊥ A^z | (Z = z, X^z)`; the fourth from consistency; the fifth from properties of conditional expectation, because `Z` takes only a finite number of finite values; the last is the definition of `φ(z, a)`; and all quantities are well-defined under the positivity condition" (eApp 3, p. 12).

### The exclusion restriction, and what it buys

Under Figure 2 the removal of `Z → X` and `X → Y` "represents an exclusion restriction assumption by eliminating the `Z → X → Y` path, so that assignment `Z` does not affect the outcome except through treatment `A`" (p. 5). Its counterfactual content is stated directly: `Y^{z,a} = Y^a`, hence `E[Y^{z,a}] = E[Y^a]` (p. 5, refs 17, 19, 20).

The paper is careful about the **logical direction** of removing arrows: "given that we removed arrows from the DAG in Figure 1 to obtain the DAG in Figure 2, any independencies implied by d-separation in the DAG in Figure 1 also hold under the DAG in Figure 2 (removing arrows cannot invalidate independencies that already held)" (p. 5).

### Positivity, relaxed (eAppendix 5)

The main text's joint-positivity condition is stronger than several results need. eAppendix 5 gives the per-functional conditions verbatim (p. 17):

| Result needed | Positivity condition |
|---|---|
| `φ(z, a)` only (not `χ` or `ψ`) | `f(z) ≠ 0`, "which should hold by randomization"; and for each `x` with `f(X = x \| Z = z) ≠ 0`, `f(A = a \| Z = z, X = x) > 0` |
| `χ(a)` (not `ψ`) | for each `(z, x)` with `f(Z = z, X = x) ≠ 0`, `f(A = a \| Z = z, X = x) > 0` |
| `ψ(a)` | for each `x` with `f(X = x) ≠ 0`, `f(A = a \| X = x) > 0` — "this positivity condition does not involve assignment `Z`" |
| `ρ(z, a)` | `f(Z = z, A = a) > 0` for the `(z, a)` values under consideration |
| `θ(a)` | `f(A = a \| Z = z) > 0` for the `a` values under consideration "and for `z` values assigned in the trial" |
| `μ(a)` | `f(A = a) > 0` for the `a` values under consideration |

Two qualifiers the appendix attaches and that are easy to drop. The `φ` conditions are needed "for each `(z, a)` combination needed in the analysis", and "[u]sually analyses are only undertaken for `(z, a)` pairs with `z = a`, in which case the required positivity conditions can be narrowed down further". And the `χ` condition is flagged as "subtly different" from the `φ` ones — the `φ` version conditions the covariate support on `Z = z`, the `χ` version does not.

### When assignment may be omitted (eAppendix 6)

eAppendix 6 is the paper's direct answer to "do I need the `Z` variable in my analysis?", partitioned into three cases (pp. 18-19). The governing criterion is stated once, in general form: "when `Z` is necessary to block the open path between treatment `A` and outcome `Y`, then assignment `Z` variable will be needed for identification of both `E[Y^{z,a}]` and `E[Y^a]`, regardless of whether the exclusion restriction holds or not."

1. **`Z` needed for both estimands — DAGs 1, 5, and 7.** Either "`Z` is confounder for treatment `A` given covariates `X` (e.g., DAGs 1 and 5)" or "`Z` is confounder for treatment `A` irrespective of adjustment of `X` (e.g., DAG 7)", so "adjusting for `Z` is necessary for identification of `E[Y^a]`". Then the per-protocol side splits by exclusion restriction: when it holds (DAG 5) the two effects coincide so `Z` is needed for `E[Y^{z,a}]` too; when it fails (DAGs 1 and 7) "`Z` is also necessary for identification of the per-protocol effect **to meet the consistency condition**."
2. **`Z` not needed for the effect of treatment but needed for the per-protocol effect — heading says DAG 4.** "When exclusion restriction does not hold and `Z` is not a confounder for treatment (e.g., when covariate `X` is sufficient to adjust for confounding for treatment `A`, like in DAG 3), then identification of `E[Y^a]` does not require assignment variable `Z`. However, because exclusion restriction does not hold, `Z` is necessary for identification of the per-protocol effect to meet the consistency condition." **Fidelity caveat — see § Limitations**: the heading names DAG 4 and the parenthetical names DAG 3; both are transcribed as printed and neither is corrected here.
3. **`Z` needed for neither — DAGs 2, 3, 6, and 8.** "When exclusion restriction holds and `Z` is not a confounder (e.g., when `X` is sufficient to adjust for confounding for treatment `A` like in DAGs 2, 3, and 6, or there is no open backdoor path between treatment and outcome, like DAG 8), then assignment `Z` is not needed."

Note the **two different reasons** `Z` can be required, which the appendix keeps apart and which a reader is apt to merge: `Z` may be needed as a **confounder** (to block an open `A`-`Y` path, a statement about `E[Y^a]`), or needed **to meet the consistency condition** (because the per-protocol estimand's counterfactual carries a `z` superscript at all). Case 2 is precisely the case where the first reason is absent and the second is not.

### Testable implications (eAppendix 8)

"Several of the causal structures we have considered in this paper impose testable restrictions on the law of their underlying data, thereby offering the possibility, with caveats, of falsifying different independencies according to the rules of [d-separation](../concepts/d-separation.md)" (eApp 8, p. 21). Two equalities are named: under structures 2, 3, 5, 6, and 8, "the absence of the exclusion restriction (for the effect of assignment `Z` on outcome `Y`) can be interrogated by testing the equality `φ(z, a) = χ(a)`"; and under Figures 2, 3, 4, and 6, "the conditional independence `Y ⊥⊥ A|X` may be interrogated by testing the equality `χ(a) = ψ(a)`." **Both clauses are transcribed exactly as printed; see § Limitations for two wording items.**

The appendix attaches an unusually strong caution, preserved with its own force: formal testing of conditional independencies "remains controversial", for "the absence of universally well-performing testing procedures", "the need to formally account for the long and often complex series of causal and statistical assumptions that underlie the entire data generating process", and "the usual pitfalls surrounding null hypothesis testing (including pre-testing)". Its recommendation: "perhaps a cautious approach is to treat formal falsification testing as an opportunity to rethink causal assumptions, and to view any testing results as non-definitive."

## Results

The paper reports **no data and no estimates** — "No datasets are used in this paper" (p. 1). Its results are identification results, given below. There are **no numbered Tables in the main article**; the two tabulations are Web Tables 1 and 2 in the eAppendix.

### Figure ↔ DAG numbering is not the identity map

This is the single easiest thing to conflate, because the main text is indexed by **Figure** number and the Web Tables are indexed by **DAG** number. From the figure captions and from "also presented in Figures 3 and 4 (causal structures #7 and #8 in the eAppendix; …)" (p. 6):

| Main text | eAppendix | Obtained from DAG 1 by removing |
|---|---|---|
| **Figure 1** | eFigure 1 / DAG 1 | — (the base structure) |
| **Figure 2** | eFigure 2 / DAG 2 | `Z → X` and `X → Y` |
| **Figure 3** | eFigure **7** / DAG **7** | `X → A` |
| **Figure 4** | eFigure **8** / DAG **8** | `X → A` and `X → Y` |

DAGs 3-6 appear **only** in the eAppendix (eFigures 3-6, Web Table 1).

### Example causal structure #1 (Figure 1)

The base DAG's edge set, read off the published figure (verified against the page image, not only the text layer): `Z → X`, `Z → A`, `X → A`, `X → Y`, `A → Y`, `U → X`, `U → Y`. The paper's own four stated features (pp. 3-4 — items 1-2 print on p. 3, item 3 begins on p. 3 and runs over the page break, item 4 is wholly on p. 4):

1. `Z` and `Y` "do not share any common causes, measured or unmeasured, reflecting the marginally randomized design of the trial."
2. `Z` reaches `Y` "through postassignment covariates `X` and through treatment `A`"; the paths named are `Z → X → Y`, `Z → A → Y`, and `Z → X → A → Y`.
3. `U` are "common causes of treatment `A` and the outcome `Y`, but their effect on `A` is entirely mediated by `X`" — "there is an open path (fork) `A ← X ← U → Y`, but `U → X → A` is the only open directed path from `U` to `A`, and there is no path from `U` to `A` that does not intersect `X`". The paper flags this as load-bearing and common: "an assumption similar to this is often necessary to identify per-protocol effects, e.g., using [g-methods](../methods/g-methods.md)" (ref 17).
4. **No direct `Z → Y` path** — "there are no effects of assignment `Z` on the outcome that are not mediated by the received treatment `A` or the measured postassignment covariates `X`".

**Identification under Figure 1**: `E[Y^z]` with `γ(z)`; `E[Y^{z,a}]` with `φ(z, a)`; `E[Y^a]` with `χ(a)`. Hence ITT with `δγ`, per-protocol with `δφ`, effect of treatment with `δχ`.

**Are they the same?** No, and the reasoning is stated as a lack of warrant rather than a proof of difference: "The DAG in Figure 1A has a directed path from assignment `Z` to the outcome `Y` that does not intersect with treatment `A`, that is, the `Z → X → Y` path. Because of this path, we have no reason to believe that `Y^{z,a}` is equal to `Y^a`" — so "we do not, in general, expect the per-protocol effect … and the effect of treatment … to be equal and, consequently, we do not expect the corresponding identifying observed data functionals, `δφ` and `δχ`, to be equal" (p. 4).

**Why assignment is still needed under randomization.** Both `φ` and `χ` condition on `Z`, so "a trial analysis aiming to estimate either of these effects requires information on treatment assignment, **even if assignment is blinded**, in addition to information on the postassignment covariates" (p. 4). The mechanism is a collider: "conditioning on `X` (which is needed because `X` is a common cause of `A` and `Y`) opens the `A ← Z → X ← U → Y` path because `X` is a [collider](../concepts/collider.md) on that path. Conditioning on `Z` is therefore necessary to block this noncausal path from `A` to `Y`."

The paper names the structure: "the causal structure presented here is one typical of [treatment-confounder feedback](../concepts/treatment-confounder-feedback.md)" (p. 4, refs 4, 17, 18). And it explains why the **g-formula** rather than a conditional contrast: "because `X` is affected by `Z`, interpreting a contrast conditional on `X` as the total effect of assignment would "remove" the part of that effect mediated through `X`. The g-formula avoids this problem by averaging the conditional outcome mean over the distribution of `X` given `Z = z`, thereby retaining the contribution of assignment `Z = z` that operates through `X` when estimating `E[Y^{z,a}]`" (p. 4).

### Example causal structure #2 (Figure 2)

Figure 1 minus `Z → X` and `X → Y`. Remaining edges, read off the published figure: `Z → A`, `X → A`, `A → Y`, `U → X`, `U → Y`.

A structural aside the paper marks "in passing": Figure 2, unlike Figure 1, "does not necessarily impose a temporal ordering between `Z` and `X` because, under the DAG in Figure 2, `X` could also denote baseline covariates" (p. 5).

Under Figure 2: `E[Y^{z,a}] = E[Y^a]`, and all three functionals coincide —

`φ(z, a) = χ(a) = ψ(a)`, for `z = 0, 1` and `a = 0, 1`; and `δφ = δχ = δψ`.

The practical payoff is the `ψ` column: a trial analysis under this structure "does not require information on assignment to estimate the effect of treatment", because "`Z` is no longer a confounder of the effect of treatment `A` on the outcome `Y`, after conditioning on `X`" (p. 6).

The paper then notes that these equalities are **not** merely bookkeeping: "the equality among different observed data functionals … are restrictions on the law (distribution) of the observed data. In other words, our causal assumptions have testable implications that may be useful as falsification tests for some of the identifiability assumptions" (p. 6, pointing to eAppendix 8).

### Web Table 1 — DAGs 1 through 6

Transcribed from the eAppendix page image (p. 2 of the supplement). Column headers verbatim; the `pdftotext` layout extract wraps two of them, so the image is the authority here.

| # | `Y^{z,a} = Y^a` | `Y^{z,a} ⊥⊥ Z` and `Y^{z,a} ⊥⊥ A^z\|(Z, X^z)` | `Y^a ⊥⊥ A\|X` | `Y^a ⊥⊥ A\|(Z, X)` | `E[Y^{z,a}]` | `E[Y^a]` |
|---|---|---|---|---|---|---|
| 1 | **no** | yes | **no** | yes | `φ(z, a)` | `χ(a)` |
| 2 | yes | yes | yes | yes | `φ(z, a) = χ(a) = ψ(a)` † | `φ(z, a) = χ(a) = ψ(a)` † |
| 3 | yes | yes | yes | yes | `φ(z, a) = χ(a) = ψ(a)` † | `φ(z, a) = χ(a) = ψ(a)` † |
| 4 | **no** | yes | yes | yes | `φ(z, a)` | `χ(a) = ψ(a)` |
| 5 | yes | yes | **no** | yes | `φ(z, a) = χ(a)` † | `φ(z, a) = χ(a)` † |
| 6 | yes | yes | yes | yes | `φ(z, a) = χ(a) = ψ(a)` † | `φ(z, a) = χ(a) = ψ(a)` † |

Footnote, verbatim: "The observed data functionals used in the last two columns of the table are defined as follows: `φ(z, a) ≡ E[E[Y\|Z, X, A = a]\|Z = z]`; `χ(a) ≡ E[E[Y\|Z, X, A = a]]`; `ψ(a) ≡ E[E[Y\|X, A = a]]`."

† **Transcription note, not a source feature**: in the published table these rows print as a **single cell spanning** the `E[Y^{z,a}]` and `E[Y^a]` columns, which is exactly the claim that the two means are equal. Markdown has no column span, so the expression is repeated in both columns; the repetition carries the same content as the source's span and adds nothing to it. Rows 1 and 4 are **not** daggered because the source prints them as two separate cells.

Reading the table: **column 3 is the decisive one for whether assignment can be dropped.** `Y^a ⊥⊥ A|X` fails exactly at DAGs 1 and 5, and those are exactly the two rows where `ψ(a)` is absent. **Column 1 is decisive for whether the two estimands coincide** — the exclusion restriction fails exactly at DAGs 1 and 4. DAG 4 is therefore the interesting mixed case: the effect of treatment is identifiable **without** `Z` (`χ = ψ`), while the per-protocol effect is not the same estimand and still needs `Z`.

### Web Table 2 — DAGs 7 and 8

Caption, verbatim: these are "causal structures that remove `X → A` from DAGs 1 and 5 (DAG 7 and 8, respectively)". Transcribed from the supplement page image (p. 3); the layout extract splits the two rightmost cells across lines and is misleading there.

| # | `Y^{z,a} = Y^a` | `Y^{z,a} ⊥⊥ Z` and `Y^{z,a} ⊥⊥ A^z\|(Z, X^z)` | `Y^{z,a} ⊥⊥ A^z\|Z` | `Y^a ⊥⊥ A` | `Y^a ⊥⊥ A\|Z` | `Y^a ⊥⊥ A\|(Z, X)` | `E[Y^{z,a}]` | `E[Y^a]` |
|---|---|---|---|---|---|---|---|---|
| 7 | **no** | yes | yes | **no** | yes | yes | `φ(z, a) = ρ(z, a)` | `χ(a) = θ(a)` |
| 8 | yes | yes | yes | yes | yes | yes | `φ(z, a) = ρ(z, a) = χ(a) = θ(a) = μ(a)` † | `φ(z, a) = ρ(z, a) = χ(a) = θ(a) = μ(a)` † |

Footnote, verbatim: "`φ(z, a) ≡ E[E[Y\|Z, X, A = a]\|Z = z]`; `χ(a) ≡ E[E[Y\|Z, X, A = a]]`; `ρ(z, a) ≡ E[Y\|Z = z, A = a]`; `θ(a) ≡ E[E[Y\|Z, A = a]]`; `μ(a) ≡ E[Y\|A = a]`."

† Same transcription note as Web Table 1: row 8 prints in the source as one cell spanning both outcome columns; row 7 prints as two separate cells and is not daggered.

The row-7 and row-8 equalities are derived independently in eAppendix 3 (pp. 14-15), which is a useful cross-check on the transcription above: `E[Y^{z,a}] = φ(z, a) = ρ(z, a)` and `E[Y^a] = χ(a) = θ(a)` for DAGs 7 and 8; and for DAG 8 additionally `μ(a)`, since removing `X → Y` there yields `Y^a ⊥⊥ A`.

**One result is stated as a surprise and is worth carrying to the reading group.** For DAG 8, eAppendix 3 closes: "Interestingly, because `Y^a ⊥̸⊥ A|X`, `E[Y^a]` cannot be identified with `ψ(a)`" (p. 15). The main text puts the same point in applied terms for Figure 4: "the effect of treatment can be identified without adjustment for either assignment `Z` or the postassignment variables `X`; however, if investigators decide to condition on `X`, then adjustment for `Z` becomes necessary for identification. This phenomenon serves as a reminder of the fact that whether a variable (here, assignment `Z`) is a confounder is relative to what other variables are included in the analysis (here, the postassignment variables `X`)" (p. 6, ref 21 = Greenland & Robins 1986).

### Additional causal structures, and the direct-effect case

Two summary claims are made about the eAppendix structures (p. 6). First, the estimands "are not expected to be the same whenever a directed path can be traced from assignment to the outcome that does not pass through treatment (i.e., when the exclusion restriction does not hold, as was the case in the DAG in Figure 1A)". Second, identification and estimation "require information on assignment whenever assignment operates as a confounder of the effect of treatment on the outcome, conditional on other observed covariates included in the analysis" (pointing to eAppendix 6).

A scope-negative the paper states about **itself**, and which bounds the eight structures above: "all results in this paper were obtained for causal structures that do not have a direct effect of assignment on the outcome that is not mediated by observed variables" (pp. 6-7). eAppendix 7 is the deliberate exception and is treated immediately below. Adding a direct `Z → Y` arrow "would violate the exclusion restriction and would also render assignment a confounder of the effect of treatment on the outcome, even after conditioning on measured postbaseline variables", so the two estimands "would not be equal" and identification "would require conditioning on assignment, in addition to conditioning on the measured postbaseline covariates" (p. 7 — the preceding sentence begins on p. 6 and runs over the page break; worked in eAppendix 7). eAppendix 7 confirms the functionals are unchanged in that case: `E[Y^z]` by `E[Y|Z = z]`, `E[Y^{z,a}]` by `φ(z, a)`, `E[Y^a]` by `χ(a)` — "These results are the same as in causal structure #1" (p. 20).

### Weighting re-expressions (eAppendix 4)

Given "[f]or completeness" and explicitly **not** load-bearing: "These weighting results are not needed for our identification arguments but may be useful to readers familiar with the extensive literature on using weighting methods to estimate per-protocol effects or effects of treatment" (p. 16). `ρ(z, a)`, `θ(a)` and `μ(a)` are excluded because they "only involve conditioning on low-dimensional random variables". The three given, in [inverse-probability](../methods/ip-weighting.md) form:

- `φ(z, a) = (1 / Pr[Z = z]) · E[ I(Z = z, A = a) Y / Pr[A = a | Z, X] ]`
- `χ(a) = E[ I(A = a) Y / Pr[A = a | Z, X] ]`
- `ψ(a) = E[ I(A = a) Y / Pr[A = a | X] ]`

These "hold under the positivity condition given in the main text (as well as the weaker positivity conditions given in the next section of this Supplement)" (p. 16).

## Figures

### FIGURE 1 (page 3)
![FIGURE 1](../source-figures/dahabreh-2026-role-of-assignment-in-randomized-trials/raw/fig-01-page-3.png)

*FIGURE 1. Causal structure for a hypothetical trial. A, Directed acyclic graph; (B) single world intervention graph (SWIG) under intervention to set assignment Z to z; (C) SWIG under intervention to set assignment Z to z and treatment A to a; and (D) SWIG under intervention to set treatment A to a (This figure corresponds to the causal structure in eFigure 1; https://links.lww.com/EDE/C380.). Source: Dahabreh, Ung, Hernán & Chiu (2026), The Role of Assignment in Defining and Identifying Causal Effects in Randomized Trials, Epidemiology, p. 3.*

*Figure from Dahabreh et al. (2026), [original source](https://doi.org/10.1097/EDE.0000000000002034). © its authors or publisher; not covered by this repository's licence.*

### FIGURE 2 (page 5)
![FIGURE 2](../source-figures/dahabreh-2026-role-of-assignment-in-randomized-trials/raw/fig-02-page-5.png)

*FIGURE 2. Causal structure for a hypothetical trial obtained from the DAG in Figure 1 by removing the Z → X and X → Y arrows. A, Directed acyclic graph; (B) single world intervention graph (SWIG) under intervention to set assignment Z to z; (C) SWIG under intervention to set assignment Z to z and treatment A to a; and (D) SWIG under intervention to set treatment A to a (This figure corresponds to the causal structure in eFigure 2; https://links.lww.com/EDE/C380.). Source: Dahabreh, Ung, Hernán & Chiu (2026), The Role of Assignment in Defining and Identifying Causal Effects in Randomized Trials, Epidemiology, p. 5.*

*Figure from Dahabreh et al. (2026), [original source](https://doi.org/10.1097/EDE.0000000000002034). © its authors or publisher; not covered by this repository's licence.*

### FIGURE 3 (page 6)
![FIGURE 3](../source-figures/dahabreh-2026-role-of-assignment-in-randomized-trials/raw/fig-03-page-6.png)

*FIGURE 3. Causal structure for a hypothetical trial obtained from the DAG in Figure 1 by removing the X → A arrow. A, Directed acyclic graph; (B) SWIG under intervention to set assignment Z to z; (C) single world intervention graph (SWIG) under intervention to set assignment Z to z and treatment A to a; and (D) SWIG under intervention to set treatment A to a (This figure corresponds to the causal structure in eFigure 7; https://links.lww.com/EDE/C380.). Source: Dahabreh, Ung, Hernán & Chiu (2026), The Role of Assignment in Defining and Identifying Causal Effects in Randomized Trials, Epidemiology, p. 6.*

*Figure from Dahabreh et al. (2026), [original source](https://doi.org/10.1097/EDE.0000000000002034). © its authors or publisher; not covered by this repository's licence.*

### FIGURE 4 (page 7)
![FIGURE 4](../source-figures/dahabreh-2026-role-of-assignment-in-randomized-trials/raw/fig-04-page-7.png)

*FIGURE 4. Causal structure for a hypothetical trial obtained from the DAG in Figure 1 by removing the X → A and X → Y arrows. A, Directed acyclic graph; (B) single world intervention graph (SWIG) under intervention to set assignment Z to z; (C) SWIG under intervention to set assignment Z to z and treatment A to a; and (D) SWIG under intervention to set treatment A to a (This figure corresponds to the causal structure in eFigure 8; https://links.lww.com/EDE/C380.). Source: Dahabreh, Ung, Hernán & Chiu (2026), The Role of Assignment in Defining and Identifying Causal Effects in Randomized Trials, Epidemiology, p. 7.*

*Figure from Dahabreh et al. (2026), [original source](https://doi.org/10.1097/EDE.0000000000002034). © its authors or publisher; not covered by this repository's licence.*

<!-- Stage 1 (raw/) per Convention 11; 4 of 4 figure labels extracted (Docling manifest `figures[]` length 4 vs 4 distinct `FIGURE N` labels in the text layer — no shortfall). All four captions are caption_tier 1 / caption_quality high. The FIGURE 4 caption was re-transcribed on 2026-09-22 after a confirming audit found it had dropped the source's panel-B expansion "single world intervention graph (SWIG)"; all four are now byte-checked against the PDF text layer, which is the authority wherever it and the manifest's `caption` field differ. The manifest's heuristic per-figure `attribution` field carries first-author-only ("Dahabreh (2026), Role Of Assignment In Randomized Trials"); the attributions written above are the complete four-author form Convention 11 requires and supersede it for display purposes. The eAppendix's eFigures 1-8 and Web Tables 1-2 are NOT in this manifest (the sidecar was run on the main PDF only); Web Tables 1-2 are transcribed inline in § Results. The manifest's other `extraction_caveats` entry records that the extraction-time `docling --version` probe timed out, so that probe recorded no version; it bears on extraction reproducibility, not on figure fidelity — all four captions are caption_tier 1 and were re-read against the page images. -->

## Limitations

The article states **no limitations section of its own**. What follows is split into (a) scope restrictions the authors impose and flag, and (b) fidelity caveats about the source text that this page records without adjudicating.

### Scope restrictions the paper states

1. **Point treatments only.** "Though we focused on time-fixed treatments, our results extend naturally to trials examining the effects of sustained treatment strategies" (p. 7) — asserted, not shown. The paper immediately raises the cost: analyses of such trials "require detailed background knowledge about more complex causal structures to determine if assignment only affects the outcome through the treatment strategies of interest", and the equality of per-protocol effects with the effects of sustained strategies is asserted **when** that assumption holds — "[w]hen this strong assumption holds, per-protocol effects are equal to the effects of sustained treatment strategies". The paper states a sufficient condition; it does not say the equality holds **only** then. The phrase "this strong assumption" is the paper's own.
2. **No censoring, no competing events.** Losses to follow-up are assumed away (p. 2), and the Discussion defers the rest: these considerations "merit further discussion when dealing with more complex data generating mechanisms such as those involving censoring or competing events (or other, so-called "intercurrent events")" (pp. 7-8 — the sentence begins on p. 7 and runs over the page break, and the superscript markers 24,25 print on p. 8; refs 24-25 = the ICH E9(R1) addendum documents).
3. **No trial-participation / transportability layer.** Deferred "to future work" (p. 2, refs 9-10). The Discussion's applied warning stays at the level of interpretation rather than identification: estimates from trials whose assignment differs from practice "may not apply to clinical practice", and — on the source's own condition, "when assignment influences the outcome through paths that do not intersect treatment" — both effect estimates "should be viewed as pertaining to the particular experimental context (including the assignment processes) where the data are generated"; whether they are "relevant to other populations with different assignment processes should be considered on a case-by-case basis" (p. 7).
4. **No direct `Z → Y` effect in any of the eight structures of Figures 1-4 / eFigures 1-8** — "all results in this paper were obtained for causal structures that do not have a direct effect of assignment on the outcome that is not mediated by observed variables" (pp. 6-7). This is a restriction on those eight, **not** on the paper as a whole: eAppendix 7 (printed p. 20) deliberately adds the direct edge to causal structure #1 and works the identification through. See § Results.
5. **Observational analyses are named only as future work**: "Future work may consider the implications of our findings for observational analyses emulating [target trials](../methods/target-trial-emulation.md)" (p. 8).

Scope-negatives on terminology, checked over both full text layers, with firing positive controls confirming the sweep was not silently returning zero (the control counts and the exact normalization they depend on are recorded in the audit report rather than here — they are apparatus, and they are not extractor-independent, whereas the negatives below are 0 under every normalization tried): the paper **never** uses `SUTVA`, `interference`, `monotonicity`, `complier`, "local average treatment effect", "measurement error", or "competing event" (the last appears only as "competing events", plural, in the Discussion — counted separately). Instrumental variables are mentioned once **in the body prose** — the term also appears in the titles of refs 19, 22 and 23 — as an adjacent context where the considerations are "relevant" (p. 7, refs 22-23), with no IV estimator developed. Residual, stated rather than waved away: a text-layer sweep cannot see text drawn as vector paths, and nothing done here excludes that.

### Fidelity caveats about the source text

These are recorded **as printed**, verified against the original page images (annotations disabled) rather than the text extract alone, and **not corrected on this page**. None is adjudicated as an error here.

- **eAppendix 6, item 2 heading vs body (printed p. 18).** The heading reads "(DAG **4**)"; the parenthetical inside the paragraph reads "like in DAG **3**". Both were confirmed on the rendered page, so this is not an extraction artifact. Evidence a reader may weigh, offered without a verdict: the item's own description — exclusion restriction fails, `Z` is not a confounder for treatment, `E[Y^a]` identifiable without `Z` — matches Web Table 1 **row 4** (`Y^{z,a} = Y^a`: no; `Y^a ⊥⊥ A|X`: yes; `E[Y^a] = χ(a) = ψ(a)`), whereas row 3 has the exclusion restriction holding. What DAG 3 does share with DAG 4 is the property the parenthetical actually names, that `X` suffices to adjust for confounding of `A`.
- **eAppendix 8, notation (printed p. 21).** The clause reads "the conditional independence `Y ⊥⊥ A|X`", with **no counterfactual superscript** on `Y`. Everywhere else the relevant condition is written `Y^a ⊥⊥ A|X` (eAppendix 3, and Web Table 1's third column header). Transcribed as printed in § Identification; where this page states the condition in its own voice it uses the eAppendix 3 form.
- **eAppendix 8, wording (printed p. 21).** "[U]nder causal structures 2, 3, 5, 6, and 8, **the absence of** the exclusion restriction … can be interrogated by testing the equality `φ(z, a) = χ(a)`." Those are exactly the structures in which the exclusion restriction **holds**. The sentence is readable as intended, though what a failure of the equality would impugn is the **joint** set of assumptions underlying the data-generating process rather than the exclusion restriction specifically — eAppendix 8's own caution says so, naming "the long and often complex series of causal and statistical assumptions that underlie the entire data generating process" and calling results "non-definitive". What remains is that the phrasing puts "the absence of" where a reader expects the restriction itself. Recorded as a source wording feature.
- **Reference 22 page range (p. 8).** Angrist, Imbens & Rubin 1996 is printed as "J Am Stat Assoc. 1996;91:468–455" — an inverted range, and the dash is the en-dash the source prints (U+2013), not a hyphen. Noted because this page cites the reference list; not corrected.
- **Production artifact (p. 1).** The published PDF carries the line "Authorship has been removed for the peer review process." in the front-matter column immediately **after** the competing-interests paragraph and immediately **before** "No datasets are used in this paper.", while the byline and affiliations are fully present. Noted so a later reader does not treat it as evidence about authorship.

### Limitations of this page's own coverage

The figures reproduced in § Figures are the **main article's** four; the eAppendix's eFigures 1-8 were read for structure but are not extracted into the manifest. Web Tables 1 and 2 are transcribed from the supplement page images; their DAG thumbnails were read visually and are consistent with the edge-removal descriptions given in the captions and in eAppendix 3, but this page does not independently re-derive any of the identification results — it reports the paper's.

**Version note.** The PDF read is the **ahead-of-print** version: the running heads print "Volume XXX, Number 00" and the article line prints "2026;XXX: 00–00". Its folios are nonetheless printed and run **1 through 8**, and every `(p. N)` locator on this page — including the four figure attributions at pp. 3, 5, 6 and 7 — refers to those folios. The `doi` and `pmid` in the frontmatter identify the publication.

## Connections

- [itt-vs-per-protocol](../comparisons/itt-vs-per-protocol.md) (extends) — the comparison page treats ITT versus per-protocol as the live contrast. This source adds a **third** estimand to that pair (the effect of the treatment strategy, `E[Y^a]`). **This page's reading**, not a sentence the paper writes: the per-protocol effect sits nearer the ITT effect than the usual gloss suggests, in the narrow and checkable sense that both are defined with an intervention on assignment (both carry the `z` superscript) while the effect of treatment is not. What the paper itself asserts is the weaker and sufficient point that the per-protocol effect "encompasses both the effect of following a treatment strategy and any potential effect of the process by which the strategy is assigned" (p. 1). A reader arriving from that page should not carry over an equation of "per-protocol effect" with "effect of the treatment itself".
- [consistency](../assumptions/consistency.md) (assumes) — invoked in a named subset (p. 2, transcribed in § Identification), and load-bearing in an unusual place: eAppendix 6 gives "to meet the consistency condition" as the reason `Z` is needed for the per-protocol effect even where `Z` is not a confounder.
- [positivity](../assumptions/positivity.md) (assumes) — stated in a deliberately strong joint form in the main text and relaxed per-functional in eAppendix 5.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — the paper works entirely in the counterfactual-independence vocabulary (`Y^a ⊥⊥ A|(Z, X)` and the rest) and **does not** use the phrase "conditional exchangeability" or "no unmeasured confounding" as a named assumption; the mapping onto that page is this page's.
- [g-methods](../methods/g-methods.md) (uses) — identification results are given as g-formula (nested expectation) expressions (p. 4, ref 4), and the paper explains why a conditional contrast on `X` will not do (§ Results).
- [ip-weighting](../methods/ip-weighting.md) (uses) — eAppendix 4's weighting re-expressions, offered "[f]or completeness" and explicitly not needed for the identification arguments.
- [treatment-confounder-feedback](../concepts/treatment-confounder-feedback.md) (grounds) — named by the paper as the structure type of Figure 1 (p. 4, refs 4, 17, 18).
- [collider](../concepts/collider.md) (grounds) — `X` is the collider on `A ← Z → X ← U → Y`; conditioning on `X` opens it, conditioning additionally on `Z` blocks it.
- [d-separation](../concepts/d-separation.md) (uses) — both for the subgraph argument (removing arrows cannot invalidate independencies, p. 5) and for eAppendix 8's falsification discussion.
- [dag](../concepts/dag.md) (uses) — DAGs plus SWIGs are the whole graphical apparatus.
- [confounding](../concepts/confounding.md) (defines) — the paper's closing move on Figure 4 is a worked instance of confounder-relativity, cited to Greenland & Robins 1986 (ref 21).
- [instrumental-variable-estimation](../methods/instrumental-variable-estimation.md) (signalled-by) — named once as an adjacent context ("including when using instrumental variables", p. 7, refs 22-23). No IV estimator is developed; the link records the pointer, not a method the paper uses.
- [target-trial-emulation](../methods/target-trial-emulation.md) (signalled-by) — named once, and only as future work: "Future work may consider the implications of our findings for observational analyses emulating target trials" (p. 8). The paper draws **no** conclusion about emulation, and none is asserted here. What the pointer records is that the paper's results are indexed on a variable, assignment `Z`, whose observational counterpart is not settled by this source; see § Open Questions for the question, stated as a question.
- [overadjustment](../pitfalls/overadjustment.md) — plain link, **no contradiction asserted**. Checked against that page rather than assumed: its two overadjustment routes are adjustment for a **mediator** of `A → Y` and adjustment for an **instrument**, and its confounder criterion (from *What If* Ch 7 §7.2) admits measured **non-descendants of `A`** that block backdoor paths. `X` here is a descendant of `Z` but **not** of `A`, and it is a common cause of `A` and `Y`, and **this page does not adjudicate which of that page's routes, if any, this structure instantiates**. What the paper itself says about conditioning on `X` is on p. 4: when assignment and treatment are jointly intervened on, "conditioning on X is necessary to identify the effect of treatment A on outcome Y", but "conditioning on X without also conditioning on Z opens the noncausal path A ← Z → X ← U → Y", and interpreting a contrast conditional on `X` "as the total effect of assignment would "remove" the part of that effect mediated through X" — which is why the identification results are given as g-formula expressions "when estimating E[Y^{z,a}]" (p. 4). The live hazard in this source is the **collider** opening, which that page explicitly files under [collider-bias](../pitfalls/collider-bias.md) instead; this source's remedy is to condition *additionally* on `Z`, not to drop `X`.
- [src-dahabreh-2024-causal-inference-effects-of-interventions-observational-studies-medical-journals](src-dahabreh-2024-causal-inference-effects-of-interventions-observational-studies-medical-journals.md) — same first author; that page is a reporting-and-interpretation guide, this one an identification-theory note. No conflict detected.

## Common confusions

- **Estimand | Estimator / Estimate** (Dictionary row 12). This paper is an unusually clean worked instance, because it keeps a **third** object separate from both: the *estimand* (`E[Y^{z=1,a=1} - Y^{z=0,a=0}]`), the *identifying observed data functional* (`δφ`), and the estimator that would be fitted to a finite sample. The paper defines the middle object explicitly: "identifying observed data functionals – that is, functions of the observed data that map onto the various causal estimands of interest, provided specific conditions are met" (p. 3). Its negative claim is stated at **both** levels and the two are not the same claim: the estimands "are not equal", **and** "their corresponding identifying observed data functionals are not the same" (Abstract). Both fragments sit inside the Abstract's "where"-clause and so describe the structures the paper examines; the Abstract's own central negative is the weaker "Here, we argue by example that this is **not necessarily** the case" — a denial of the universal, not a universal denial ("this is never the case"), which is the stronger claim the paper does **not** make.
- **Identification | Estimation** (Dictionary row 13). The paper stays on the identification side throughout — infinite population, no sampling variability, no standard errors — while repeatedly drawing an *estimation* consequence ("a trial analysis aiming to estimate either of these effects requires information on treatment assignment", p. 4). The row's discriminator applies directly: whether `Z` must be *recorded in the dataset* is an identification fact, so **in the structures that require `Z`** (DAGs 1, 5 and 7 for both estimands; DAG 4 for the per-protocol effect alone — eAppendix 6) a blinded trial that discards assignment data cannot recover the effect at any sample size. The restriction is essential: under DAGs 2, 3, 6 and 8 assignment is not needed at all, so no such failure arises.
- **Confounding (absolute) | Confounder (relative)** (Dictionary row 20). The paper works this row out explicitly and cites Greenland & Robins 1986 for it (the paper's ref 21; the Dictionary row itself carries a different citation): under Figure 4, "whether a variable (here, assignment `Z`) is a confounder is relative to what other variables are included in the analysis (here, the postassignment variables `X`)" (p. 6). Assignment is *not* a confounder if `X` is left out, and *is* one once `X` is conditioned on — the same variable, two roles, decided by the adjustment set.
- **Collider (role) | Confounder (role)** (Dictionary row 18). `X` in Figure 1 carries both roles on different paths simultaneously: a common cause of `A` and `Y` (so a confounder that must be adjusted for), and a collider on `A ← Z → X ← U → Y` (so adjusting for it opens a noncausal path). The row's "the role is path-relative" is not an abstraction here — it is why the analysis needs `Z` as well as `X`.
- **ITT (TTE) | Per-protocol (TTE)** (Dictionary row 4). The row says per-protocol "estimates the effect under sustained adherence". This source sharpens what that quantity is in a **point-treatment** trial: a joint intervention setting `a = z`, which therefore retains every effect of assignment not routed through the received treatment. The gloss "the effect of the treatment itself" is the reading the paper is written against.
- **Exclusion restriction (IV) | No horizontal pleiotropy (MR)** (Dictionary row 3). The row's general form ("instrument affects outcome only through exposure") is exactly what the paper imposes on `Z`, and it names it as such (p. 5). What the paper adds to the row is the **estimand-defining** consequence, which the IV framing tends to obscure: the exclusion restriction is not only an identification condition here, it is the condition under which the per-protocol effect and the effect of treatment are **guaranteed** to be equal. Guarantee is not coincidence, and the paper keeps them apart: without it the two are "generally distinct (even though their numerical values may coincide in a particular population)" (p. 7).
- **d-separation (graphical) | Statistical independence (distributional)** (Dictionary row 9). eAppendix 8 crosses the row deliberately and then warns about the crossing: d-separation in the DAG implies restrictions "on the law of their underlying data", which can in principle be tested — but "formal testing of conditional independencies remains controversial" and results should be viewed "as non-definitive". The graphical claim and the testable distributional claim are not interchangeable, and the appendix says so.
- **Exposure effect | Intervention effect** (Dictionary row 28). Recorded as a pointer rather than a claim about the paper: all three of the paper's estimands are exposure-effect-class contrasts (the variable is set for the whole population), and none is anchored to an observed natural-course distribution, so the paper never enters the row's second column. The `Y^a` estimand's phrase "leaving assignment at its natural value" is about **assignment** being left natural, not the treatment — a reader scanning for "natural value" may mis-file it under this row.
- **Over-adjustment (for a mediator) | Collider bias** (Dictionary row 17). The row's two failures are structurally opposite — adjusting for a mediator **removes** a genuine path, adjusting for a collider **opens** a blocked one — and this paper instantiates **both in one variable**: conditioning on the postassignment covariate `X` in Figure 1 removes the portion of the assignment effect mediated through it **and** opens the noncausal path `A ← Z → X ← U → Y` (p. 4). The page does not adjudicate which of the row's routes the structure is "really" an instance of, because the paper does not: the row is cited for the distinction, not for a verdict. Row 24's routing rule sends the sample-selection variant elsewhere, so `collider-stratification-bias` is deliberately not linked.
- **As-treated analysis | As-treated estimand** (Dictionary row 29). The row separates a **quantity** defined by treatment received from the **procedure** that naively compares by treatment received, and its *tell* — ask whether the speaker is naming a quantity or a procedure — is the discipline this paper applies throughout: its third estimand, the effect of the treatment strategy `E[Y^{a=1} - Y^{a=0}]`, is defined by an intervention on **treatment** with assignment left at its natural value, and the paper never conflates it with any analysis that would estimate it. Cited for that separation only: **this page does not claim `E[Y^a]` and the row's as-treated estimand are the same object** — the row's quantity is framed over treatment *sequences* actually taken in a time-varying setting, whereas this paper is point-treatment throughout, and the row itself warns that validly estimating an as-treated estimand does not deliver the per-protocol effect, which is exactly the kind of non-equality this paper argues for.

## Quotes

> In randomized trials, the per-protocol effect is defined as the effect of being assigned a treatment strategy and receiving treatment according to the assigned strategy; therefore, it encompasses the effect of the treatment strategy and any effect of assignment that does not operate through the received treatment. (Abstract, p. 1)

> Certain aspects of the assignment process, such as its stochastic nature, may also independently influence the outcome even when participants are blinded to the assigned treatments. Therefore, the per-protocol effect of the same treatment strategies may vary between trials with different assignment processes (e.g., blinded vs. nonblinded, or if participants have knowledge of the randomness in the assignment process or not). (p. 1)

> We may also be interested in a different estimand, that is, the effect of the treatment strategy without intervention on assignment (or, in other words, leaving assignment at its natural value under the trial's assignment regime). (p. 3)

> Because of this path, we have no reason to believe that Y^{z,a} is equal to Y^a, reflecting the effect of assignment on the outcome not mediated by treatment. (p. 4)

> A practical implication of this observation is that under this causal structure, a trial analysis aiming to estimate either of these effects requires information on treatment assignment, even if assignment is blinded, in addition to information on the postassignment covariates. (p. 4)

> Specifically, conditioning on X (which is needed because X is a common cause of A and Y) opens the A ← Z → X ← U → Y path because X is a collider on that path. Conditioning on Z is therefore necessary to block this noncausal path from A to Y. (p. 4)

> Moreover, because X is affected by Z, interpreting a contrast conditional on X as the total effect of assignment would "remove" the part of that effect mediated through X. The g-formula avoids this problem by averaging the conditional outcome mean over the distribution of X given Z = z, thereby retaining the contribution of assignment Z = z that operates through X when estimating E[Y^{z,a}]. (p. 4)

> This phenomenon serves as a reminder of the fact that whether a variable (here, assignment Z) is a confounder is relative to what other variables are included in the analysis (here, the postassignment variables X). (p. 6)

> When assignment may affect the outcome through paths that do not intersect treatment, the two estimands are generally distinct (even though their numerical values may coincide in a particular population). (p. 7)

> We argued that the definition of per-protocol effects depends on treatment assignment and that the per-protocol effect is guaranteed to equal the effect of treatment when assignment affects the outcome only through treatment. (Conclusion, p. 8)

> This positivity condition is stronger than necessary for many of the identification results we provide below, but it does considerably simplify the presentation. (p. 2)

> In general, when Z is necessary to block the open path between treatment A and outcome Y, then assignment Z variable will be needed for identification of both E[Y^{z,a}] and E[Y^a], regardless of whether the exclusion restriction holds or not. (eAppendix 6, p. 18)

> Interestingly, because Y^a ⊥̸⊥ A|X, E[Y^a] cannot be identified with ψ(a). (eAppendix 3, p. 15)

> Given these challenges, perhaps a cautious approach is to treat formal falsification testing as an opportunity to rethink causal assumptions, and to view any testing results as non-definitive. (eAppendix 8, p. 21)

## Open Questions

1. **Does the argument survive the move to sustained strategies?** The paper asserts that results "extend naturally" to sustained treatment strategies (p. 7) and **does state the condition in its sustained form** — analyses of such trials "require detailed background knowledge about more complex causal structures to determine if assignment only affects the outcome through the treatment strategies of interest", and "[w]hen this strong assumption holds, per-protocol effects are equal to the effects of sustained treatment strategies" (p. 7). What is absent is a **derivation**, not the condition: no SWIG, no functional, and no sustained analogue of Web Tables 1-2 is given, and the paper's own "this strong assumption" and "more complex causal structures" mark the gap. Whether the eAppendix 6 partition (when `Z` may be omitted) has a sustained counterpart is therefore open.
2. **What does this imply for target trial emulation?** Named as future work (p. 8) and left entirely open by the paper, which states no position. The question this page would put, flagged as **this page's and not the source's**: the paper's identification results are indexed on an assignment variable `Z` that is a trial-design object. What plays the role of `Z` in an emulation, whether anything does, and whether the structures in which `Z` is required for identification are common in practice, are all unaddressed here — and the answer is not obviously "nothing", since a routine-care analogue of assignment (a prescribing decision, an index date) may be recorded. The paper's own framing ("the per-protocol effect of the same treatment strategies may vary between trials with different assignment processes") also leaves open whether an emulated quantity would be *less* policy-relevant or *more*. No claim of impossibility is made or implied.
3. **How would one know the exclusion restriction holds?** eAppendix 8 offers `φ(z, a) = χ(a)` as an interrogable equality, then argues at length that conditional-independence testing is controversial and non-definitive. What background knowledge, short of testing, would license the restriction in a blinded trial is not discussed — and the paper's own second mechanism (the stochastic nature of assignment affecting outcomes even under blinding, p. 1) is a reason to doubt it there specifically.
4. **The trial-reporting consequence.** If both estimands can require assignment information, should trial datasets and reporting guidelines treat the assignment variable as mandatory to retain even for per-protocol analyses in blinded trials? The paper states the implication ("requires information on treatment assignment, even if assignment is blinded") but makes no reporting recommendation.
5. **Relation to the "related article" in the same issue.** The Editor's Note (p. 1) records that "A related article appears in this issue"; this page has not identified or read it, so any dialogue between the two is unassessed.

## Personal Notes

<!-- User's zone. AI does not read or write here (Convention 7, Dual-track). -->


