---
title: "What If — Chapter 23: Causal mediation"
type: source
tags: [textbook-chapter, hernan-robins, what-if, causal-inference, mediation, NDE, NIE, CDE, separable-effects, cross-world-counterfactuals, NPSEM-IE, FFRCISTG, mediation-formula, front-door, interventionist-mediation]
created: 2026-06-01
last_updated: 2026-12-27
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-10
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources: [hernan2020causalinferencewhat]
citation_key: hernan2020causalinferencewhat
study_design: textbook-chapter
paradigm: Robins
estimand: NDE
url: https://miguelhernan.org/whatifbook
chapter_pages: "323-331"
chapter_pdf_pages: "1-9"
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://miguelhernan.org/whatifbook)

# What If — Chapter 23: Causal mediation

## TL;DR

Chapter 23 introduces an **interventionist theory of causal mediation** that decomposes treatment `A` into substantively meaningful, separable components `N` and `O` (e.g., nicotine vs non-nicotine components of cigarettes), reframing the mediation question as the effect of interventions on these components. The chapter contrasts this interventionist approach (based on the FFRCISTG model, due to Robins and Richardson 2010, extended by Robins, Richardson, and Shpitser 2022) with the standard approach based on **pure direct effects** and **total indirect effects** (Robins and Greenland 1992; Pearl 2001's "natural" direct/indirect effects), which relies on cross-world counterfactuals under an NPSEM-IE. The key identification tool is the **mediation formula** `Σ_m E[Y|A=1,M=m] Pr[M=m|A=0]`, which under the separable-effects framework equals the **g-formula** for `E[Y^{n=0,o=1}]` under Figure 23.2 (Technical Point 23.2); separately, the **g-formula** under the expanded DAG of Figure 23.7 equals the **front door formula** (Technical Point 23.3) — these are two distinct g-formula equivalences under different DAGs, not a direct mediation-formula-equals-front-door-formula identity. The chapter argues that the interventionist approach is preferable because its identifying assumptions are, in principle, empirically verifiable in future randomized trials in which these components are actually intervened on, and it does not require well-defined interventions on the mediator `M` itself.

## Background

Chapter 23 opens by locating mediation analysis within the book's Part III arc: the preceding chapters estimated the causal effect of a time-varying treatment on an outcome, with the goal of quantifying changes in outcome distributions under different treatment strategies sustained over time. The goal was "not to determine *how* treatment exerted its effect on the outcome" (p. 323). Mediation analysis addresses this "how" question by studying the **causal pathways** through which treatment affects the outcome.

The chapter frames mediation as "a special case of causal inference with time-varying treatments": rather than a single treatment varying over time, mediation involves two different variables, the treatment `A` and the mediator `M`, at different times (p. 323). The motivating example is a randomized trial of **smoking cessation** (`A`) and its effect on **myocardial infarction** (`Y`) at 1 year, with **hypertension** (`M`) measured at 6 months as the putative mediator (p. 323). For simplicity, suppose that no individual experienced the outcome `Y` in the first 6 months (p. 323). The causal diagram (Figure 23.1) depicts `A → M → Y` with a direct arrow `A → Y`, under the assumption that interventions on `M` are sufficiently well defined (p. 323).

The chapter describes a theoretical framework for causal mediation that, "like the rest of the book, is based on hypothetical interventions that can be mapped into a target trial" (p. 323). It explicitly contrasts this with "other approaches to mediation that are based on pure direct effects and total indirect effects," arguing that the interventionist framework "opens the door to empirical verification of the causal estimates, a desirable condition for any scientific endeavor" (p. 323).

## Methods

The chapter proceeds in four sections (§23.1-§23.4), building from the standard (cross-world) mediation framework to the interventionist alternative.

### §23.1 Mediation analysis under attack (p. 323-325)

The standard approach decomposes the total effect of `A` on `Y` into the **pure direct effect** and the **total indirect effect**. Robins and Greenland (1992) introduced these quantities (p. 323, margin).

**Pure direct effect** of `A` on `Y` not through `M`:

```math
E[Y^{a=1, M^{a=0}}] - E[Y^{a=0, M^{a=0}}]
```

This is the average causal effect of `A` on `Y` if, for each individual, `M` had been set to the value it would have taken under `A = 0`, i.e., `M^{a=0}` (p. 323-324). Pearl (2001) referred to the pure direct effect and total indirect effect as the **natural direct effect** and the **natural indirect effect**, respectively (p. 324, margin).

**Total indirect effect**:

```math
E[Y^{a=1, M^{a=1}}] - E[Y^{a=1, M^{a=0}}]
```

The sum of the pure direct effect and the total indirect effect equals, by consistency, the **total effect** `E[Y^{a=1}] - E[Y^{a=0}]` (p. 324).

Both the pure direct effect and the total indirect effect are **cross-world quantities** because they involve counterfactual outcomes indexed by two treatment values (`a = 1` and `a = 0`) "that cannot occur simultaneously for the same individual in the same world" (p. 324).

Under Figure 23.1 (no unmeasured common causes of `M` and `Y`), identification of the mediation effects requires identifying `E[Y^{a=1, M^{a=0}}]`. The **mediation formula** does this (p. 324):

```math
\sum_m E[Y \mid A = 1, M = m] \Pr[M = m \mid A = 0]
```

The proof (Technical Point 23.1, p. 324) requires the **cross-world conditional independence** `Y^{a=1,m} ⫫ M^{a=0}`, which is assumed under an NPSEM-IE but not under an FFRCISTG model (p. 324-325). Because this cross-world independence "is not empirically verifiable in any experiment in which `A` and `M` are randomly assigned singly or jointly" (p. 325), the chapter argues this is one reason for "privileging an FFRCISTG model over an NPSEM-IE" (p. 325). Under an FFRCISTG model, "the pure direct effect and the total indirect effect are not point identified, but sharp bounds can be obtained (Robins and Richardson 2010)" (p. 325, margin).

### §23.2 A defense of mediation analysis (p. 325-327)

To give the cross-world parameter `E[Y^{a=1, M^{a=0}}]` practical importance, the chapter constructs a "nicotine-free cigarettes" story (p. 325; the margin notes that Pearl 2001 provided a similar argument to justify the use of pure direct effects). The investigators decompose treatment `A` into two **separable components**: `N` (nicotine exposure) and `O` (non-nicotine components). Under two "no direct effect" assumptions, (i) `N` does not directly affect `Y` (the entire effect of nicotine on heart disease is through hypertension `M`), and (ii) `O` does not directly affect `M` (non-nicotine components have no effect on hypertension), the counterfactual `E[Y^{n=0, o=1}]` equals `E[Y^{a=1, M^{a=0}}]` and is identified by the mediation formula (p. 325-327).

The expanded causal DAG (Figure 23.2, p. 326) shows `A` splitting deterministically into `N` and `O`, with bold arrows indicating determinism: in the actual trial data, either `A = N = O = 1` (continue smoking) or `A = N = O = 0` (quit). Figure 23.3 (p. 327) shows the associated SWIG.

Technical Point 23.2 (p. 326) proves that the **g-formula** for `E[Y^{n=0, o=1}]` under Figure 23.2 is exactly the mediation formula, even though positivity does not hold (no individual has `N = 0, O = 1`), because the deterministic arrows and no-direct-effect assumptions make the g-formula a function of the observed data distribution of `(A, M, Y)`. Robins et al. (2022) provide an alternative, rigorous proof using the SWIG Markov property (Technical Point 21.12).

This characterization also allows defining and identifying the **separable direct effect** of `N` on `Y`: `E[Y^{n=1, o=1}] - E[Y^{n=0, o=1}]`, which is a controlled direct effect for the separable component `N` and equals the total indirect effect. Analogously, `E[Y^{n=1, o=1}] - E[Y^{n=1, o=0}]` is the pure direct effect (p. 327).

### §23.3 Empirically verifiable mediation (p. 327-329)

The interventional interpretation of `E[Y^{a=1, M^{a=0}}]` is valid only if Figure 23.3 represents an FFRCISTG and the separable-effects story is correct. A critical advantage: this can be **empirically refuted** via a future three-arm randomized trial with arms (1) smoking cessation (`A = N = O = 0`), (2) standard cigarettes (`A = N = O = 1`), and (3) nicotine-free cigarettes (`N = 0, O = 1`) (p. 327).

By randomization, `E[Y | N = 0, O = 1]` in the new trial is expected to equal `E[Y^{n=0, o=1}]`. If the story is correct, this should equal the mediation formula from the earlier trial (the chapter assumes samples large enough to ignore sampling variability, and expects the first two arms to agree across the trials in the absence of temporal trends). If not, one or more assumptions are refuted: (i) no direct effect of `N` on `Y`, (ii) no direct effect of `O` on `M`, or (iii) no unmeasured common cause `U` of `M` and `Y` (p. 327).

Diagnostic checks in the three-arm trial (p. 327-328):
- `E[M | N=0, O=1] - E[M | N=0, O=0] ≠ 0` refutes assumption (ii) (arrow `O → M` should be added)
- `E[Y | N=1, O=1, M=m] - E[Y | N=0, O=1, M=m] ≠ 0` for some `m` refutes assumption (i) or indicates an unmeasured common cause `U` of `M` and `Y` (or both)

Fine Point 23.1 (p. 328) notes that distinguishing (i) from (iii) requires yet another trial (with, say, 8 arms, intervening on `M` as well as `N` and `O`). It also clarifies that Figure 23.2 can have an unmeasured common cause of `M` and `Y` even if Figure 23.1 does not, because "common causes may only be present (i.e., active) under interventions that assign different values of `N` and `O` to each person" (p. 328).

The chapter then asks whether `A` can *always* be decomposed into intervenable components `N'` and `O'` such that Figure 23.2 is an FFRCISTG and the no-direct-effect assumptions hold. The answer is **no**, since otherwise `E[Y^{a=1, M^{a=0}}]` would always be point identified by the mediation formula, violating the sharp bounds in Robins and Richardson (2010) (p. 329, margin).

### §23.4 An interventionist theory of mediation (p. 329-331)

The chapter summarizes the interventionist theory (presented by Robins and Richardson 2010, extended by Robins, Richardson, and Shpitser 2022; further extended to survival analysis by Didelez 2019, Aalen et al. 2020; competing risks by Stensrud et al. 2020, 2021; and settings with interference by Shpitser et al. 2021; p. 329, margin). The separable-effects framework has five key components (p. 330):

1. Treatment `A` can be decomposed into multiple, substantially meaningful, separable components, each of which contributes to the overall effect of treatment and which can, in principle, be independently intervened on
2. The assumptions needed to identify the effects of the separable components are, in principle, empirically verifiable in future randomized trials in which these components are actually intervened on
3. Well-defined interventions on a purported mediator need not exist
4. Enhanced communication with subject-matter experts owing to the substantive specificity of the separable components
5. When the identifying assumptions hold, the identifying g-formula is identical to the mediation formula; however, the identified causal effects refer to interventions on the separable components

Fine Point 23.2 (p. 330) addresses the case of a **surrogate mediator**: when interventions on `M` are not well defined, `M` is not a true mediator but a surrogate for an unknown variable `H` for which well-defined interventions exist (Figures 23.4-23.5). Neither the pure direct effect nor the controlled direct effects based on `M` exist in this case; only the separable-effects framework remains applicable, as long as substantively meaningful separable components `N` and `O` exist and can be intervened on (p. 330).

Technical Point 23.3 (p. 331) connects the interventionist framework to the **front door formula**: under Figure 23.7 (an expanded graph where `N` records BMI `L` reported to the prescribing physician and `O` records the value of `L` used to determine referral to physical therapy and diet counseling), the g-formula for `E[Y^n]` equals the front door formula `Σ_a {Σ_l E[Y|A=a, L=l] Pr[L=l]} Pr[A=a|L=n]`. The substantive causal story implies the expanded graph 23.7 (Stensrud et al., 2023). Wen et al. (2023) independently and concurrently obtained results essentially equivalent to those of this technical point. Fulcher et al. (2020) had earlier shown the front door formula identifies the cross-world counterfactual under the NPSEM-IE model; both Wen et al. and this Technical Point can be seen as interventionist reformulations of Fulcher et al.'s result (p. 331).

The chapter closes by noting that, in practice, causal mediation analyses "are observational analyses that rely on more heroic assumptions than non-mediation analyses" (p. 331). Additional issues arise if there is a measured cause of `M` and `Y` that is a child of `N` and `O` (Robins and Richardson 2010; Robins et al. 2022) (p. 331, margin).

This is not a TTE paper, so the 7-component target-trial protocol does not apply; the methodological structure above replaces it.

## Identification

The identification conditions for causal mediation depend on which framework is adopted:

**Standard (NPSEM-IE) framework — pure direct and total indirect effects:**

- **No unmeasured common causes of `M` and `Y`** — required for identification: "If common causes were present, no direct effects could be identified, including controlled direct effects and the mediation effects, i.e., the pure direct and the total indirect effects" (p. 324).
- **Cross-world conditional independence** `Y^{a=1,m} ⫫ M^{a=0}` — assumed under an NPSEM-IE but NOT under an FFRCISTG model (Technical Point 23.1, p. 324). This is an **unverifiable** assumption: the variables `Y^{a=1,m}` and `M^{a=0}` "cannot be simultaneously observed for the same individual in a single world, and thus their independence is not empirically verifiable in any experiment in which `A` and `M` are randomly assigned singly or jointly" (p. 325).
- **Exchangeability and consistency** — used in the proof of the mediation formula (Technical Point 23.1, p. 324).

**Interventionist (separable effects / FFRCISTG) framework:**

- **No unmeasured common cause `U` of `M` and `Y`** on the expanded graph (assumption iii; p. 327, 329).
- **No direct effect of `N` on `Y`** — the component `N` affects `Y` only through `M` (assumption i; p. 326, encoded as the absence of the arrow `N → Y` in Figure 23.2).
- **No direct effect of `O` on `M`** — the component `O` does not affect `M` (assumption ii; p. 326, encoded as the absence of the arrow `O → M` in Figure 23.2).
- **Exchangeability and consistency** — used in the g-formula derivation (Technical Point 23.2, p. 326).
- **Positivity is a sufficient but not necessary condition** for identification by the g-formula, given exchangeability and consistency: no individual has `(N = 0, O = 1)` in the observed data, but the g-formula is still identified because deterministic arrows and no-direct-effect assumptions make it a function of the observed data distribution (Technical Point 23.2, p. 326).

A key distinction between frameworks: the FFRCISTG assumptions (i), (ii), (iii) are **empirically verifiable** in principle via future randomized trials (§23.3), whereas the NPSEM-IE cross-world independence is not.

## Results

This chapter is primarily theoretical; it presents no NHEFS worked example and no numerical estimates. The results are conceptual:

1. The **mediation formula** `Σ_m E[Y|A=1,M=m] Pr[M=m|A=0]` identifies `E[Y^{a=1, M^{a=0}}]` under the NPSEM-IE (Technical Point 23.1, p. 324).
2. Under the separable-effects FFRCISTG framework, the mediation formula equals the **g-formula** for `E[Y^{n=0, o=1}]` under Figure 23.2 (Technical Point 23.2, p. 326); separately, the **g-formula** equals the **front door formula** under the expanded DAG of Figure 23.7 (Technical Point 23.3, p. 331). These are two distinct g-formula equivalences under different DAGs.
3. The **pure direct effect** (= NDE) `E[Y^{a=1, M^{a=0}}] - E[Y^{a=0, M^{a=0}}]` and **total indirect effect** (= NIE) `E[Y^{a=1, M^{a=1}}] - E[Y^{a=1, M^{a=0}}]` sum to the **total effect** by consistency (p. 324).
4. The **separable direct effect** of `N` on `Y`, `E[Y^{n=1, o=1}] - E[Y^{n=0, o=1}]`, equals the total indirect effect under the no-direct-effect assumptions (p. 327).
5. `E[Y^{a=1, M^{a=0}}]` is **not always** point identified by the mediation formula (otherwise the sharp bounds in Robins and Richardson 2010 would be violated) (p. 329).

## Figures

> The figures of this book are not shown in this public edition, out of respect for the copyright of its authors and publisher. The captions are kept, and the figures can be seen in [the book itself](https://miguelhernan.org/whatifbook).

> **Caption provenance** — The source figures in *What If* carry only a bare label (e.g., "Figure 16.1"), with no descriptive caption. Where the italicized text under a figure below goes beyond that label, it is an **editorial description** composed from the diagram and the surrounding body text to aid understanding — not a verbatim source caption. The "Source:" line records where the figure is located in the book.

### Figure 23.1 (page 1)
*Causal diagram with treatment `A`, mediator `M`, and outcome `Y`. Arrows `A → M → Y` and `A → Y` (direct path). This is the simple mediation DAG under the assumption that interventions on `M` are sufficiently well defined and there are no unmeasured common causes of `M` and `Y`. Source: Hernán & Robins (2020), What If, Ch 23, p. 323.* (figure not shown)

### Figure 23.2 (page 4)
*Expanded causal DAG with separable components `N` (nicotine) and `O` (other components) of treatment `A`. Bold arrows from `A` to `N` and `O` indicate deterministic relationships (in the observed data, `A = N = O`). Arrow `N → M → Y` and `O → Y`; no arrow `N → Y` (assumption i) and no arrow `O → M` (assumption ii). This is the FFRCISTG representation of the separable-effects story. Source: Hernán & Robins (2020), What If, Ch 23, p. 326.* (figure not shown)

### Figure 23.3 (page 5)
*SWIG (Single World Intervention Graph) associated with Figure 23.2, showing the intervention nodes `N|n` and `O|o` and the resulting counterfactual variables `M^{n,o}` and `Y^{n,o}`. Source: Hernán & Robins (2020), What If, Ch 23, p. 327.* (figure not shown)

### Figure 23.5 (page 7)
*Extension of Figure 23.4 with separable components `N` and `O`: `A` splits into `N → H → M` (upward) and `O → Y` (direct), with `H → Y` as well. In contrast to Figure 23.2, `N` and `Y` are not d-separated given `M` and `O` (the path goes through the true mediator `H`). Source: Hernán & Robins (2020), What If, Ch 23, p. 329.* (figure not shown)

### Figure 23.4 (page 7)
*Causal DAG with surrogate mediator: `A -> H -> Y`, `A -> Y` (direct path), and `H -> M`, where `M` is not a true mediator (interventions on `M` are not well defined) but a surrogate for the unknown true mediator `H` for which well-defined interventions exist. Source: Hernán & Robins (2020), What If, Ch 23, p. 329.* (figure not shown)

### Figure 23.6 (page 8)
*Modified version of Figure 9.14 with an additional `L → Y` edge: `L → A → Y` and `L → Y`, with an unmeasured common cause `H` of `L` and `Y`. The total effect of `L` on `Y` is not identified because the contribution of the `L → Y` pathway to the total effect cannot be separated from the confounding effect of `H`. Source: Hernán & Robins (2020), What If, Ch 23, p. 330.* (figure not shown)

### Figure 23.7 (page 8)
*Expanded graph for path-specific effects and the front door formula: `L` splits deterministically into `N` and `O` (bold arrows from `L`); paths `L -> N -> A -> Y` and `O -> Y`, with `H` as an unmeasured common cause of `L` and `Y`. In the observed data, `L = N = O`. The g-formula under this graph equals the front door formula (Technical Point 23.3). Source: Hernán & Robins (2020), What If, Ch 23, p. 330.* (figure not shown)

### Figure 23.8 (page 8)
*SWIG for Figure 23.7, representing an intervention in which a value `n` of BMI different from the truth `L = N` is reported to the physician, but the true value `L = O` is used for referrals. Shows `N|n → A^n → Y^n` with `L` and `H`. Since `L ≡ O` even in the intervened world, `O` is removed and `Y` remains a child of `L`. Source: Hernán & Robins (2020), What If, Ch 23, p. 330.* (figure not shown)

## Limitations

Stated and structural caveats from the chapter:

1. **Cross-world counterfactuals are unverifiable** (p. 324-325). The pure direct effect and total indirect effect are cross-world quantities whose identification under an NPSEM-IE requires the unverifiable assumption `Y^{a=1,m} ⫫ M^{a=0}`. The chapter gives this as one reason for privileging an FFRCISTG model over an NPSEM-IE: "cross-world independencies cannot be verified by any randomized experiment" (p. 325). A margin note adds an exception for the quantity itself: "In some very unusual situations, we could identify the value of this cross-world counterfactual quantity by a crossover trial" (p. 324).
2. **The separable-effects assumptions are strong** (p. 329-331). The no-direct-effect assumptions (i) and (ii) and the no-unmeasured-common-cause assumption (iii) are required for identification. Furthermore, "valid mediation analyses require adjustment for the confounders for the effect of treatment and for the effect of the mediator in addition to other assumptions" discussed in the chapter (p. 331). "In practice, causal mediation analyses are observational analyses that rely on more heroic assumptions than non-mediation analyses" (p. 331).
3. **Treatment decomposition is not always possible** (p. 329). It is not always possible to decompose `A` into intervenable components `N'` and `O'` such that Figure 23.2 is an FFRCISTG and the no-direct-effect assumptions hold; if it were, `E[Y^{a=1, M^{a=0}}]` would always be point identified by the mediation formula, which contradicts the sharp bounds of Robins and Richardson (2010).
4. **Additional complications with measured confounders** (p. 331, margin). "For separable effects, additional issues arise if there is a measured cause of `M` and `Y` that is a child of `N` and `O`" (Robins and Richardson 2010; Robins et al. 2022).
5. **Chapter is theoretical, not practical** (p. 330-331). The chapter reviews "theoretical concepts of mediation" but has "not emphasized the practical aspects of data analyses to estimate pure direct effects and separable direct effects." The causal diagram in Figure 23 "was intended as a teaching device to explore theoretical issues related to mediation in a simplified setting, not as a realistic representation of most studies of causal mediation" (p. 331). No NHEFS worked example is provided, unlike the companion Part II chapters (Ch 12-14).
6. **Surrogate mediator complicates interpretation** (Fine Point 23.2, p. 330). When interventions on `M` are not well defined, `M` is a surrogate for an unknown true mediator `H`, and neither the pure direct effect nor the controlled direct effects based on `M` exist.

## Connections

Wikilinks to related vault pages (typed-verb syntax per Convention 3 where the starter set fits; bare wikilinks otherwise; several targets are forward-looking and not yet authored):

Sibling chapters (Part III mediation context):

- [src-hernan-2020-what-if-ch22-target-trial-emulation](src-hernan-2020-what-if-ch22-target-trial-emulation.md) — the preceding Part III chapter on target trial emulation; Ch 23 shifts from estimating the causal effect to determining how treatment exerted its effect
- [src-hernan-2020-what-if-ch1-a-definition-of-causal-effect](src-hernan-2020-what-if-ch1-a-definition-of-causal-effect.md) — counterfactual foundations (`Y^a`); Ch 23 extends to joint and nested counterfactuals (`Y^{a,m}`, `Y^{a, M^{a'}}`)
- [src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects](src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects.md) -- DAG foundations; Ch 23 builds on the graphical representation of causal effects introduced in Part I
- [src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams](src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams.md) — Section 9.5 on the theory of causal diagrams referenced by Fine Point 23.2; front door formula (Fine Point 9.5) reprised in Technical Point 23.3

Part II g-methods (cross-referenced):

- [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) — marginal structural models; the mediation formula parallels the g-formula structure
- [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md) — the g-formula / standardization that the mediation formula equals under the separable-effects framework (Technical Point 23.2)

Methods (forward-looking page stubs):

- mediation-analysis (uses) — primary methodology this chapter introduces
- separable-effects (uses) — the Robins-Richardson interventionist mediation framework
- [g-formula](../methods/g-formula.md) (uses) — the mediation formula equals the g-formula under the expanded DAG (Technical Point 23.2)

Identifying assumptions:

- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — used in the proof of the mediation formula (Technical Point 23.1)
- [consistency](../assumptions/consistency.md) (assumes) — used to equate `E[Y^{a=1, M^{a=1}}] - E[Y^{a=0, M^{a=0}}]` with the total effect
- [positivity](../assumptions/positivity.md) — not required in its standard form under the separable-effects framework (Technical Point 23.2)

Concepts / estimands / pitfalls:

- natural-direct-effect — the pure direct effect (Pearl 2001's NDE); the primary target of standard mediation
- natural-indirect-effect — the total indirect effect (Pearl 2001's NIE); the complementary decomposition term
- cross-world-counterfactual — the central theoretical concern of this chapter: `Y^{a=1, M^{a=0}}` involves two treatment worlds
- NPSEM-IE — the counterfactual model under which cross-world independencies are assumed (contrasted with FFRCISTG throughout)
- FFRCISTG — the Finest Fully Randomized Causally Interpreted Structured Tree Graph, the counterfactual model privileged by this chapter and the rest of the book
- front-door-criterion — Technical Point 23.3 shows the front door formula is the g-formula under the expanded graph

## Common confusions

Three Disambiguation Dictionary rows apply directly, plus one confusion the chapter foregrounds that has no Dictionary row yet:

**Existing rows applied:**

- **NDE (natural direct effect) vs CDE (controlled direct effect)** — the central distinction of mediation analysis in this chapter and Ch 22. The **pure direct effect** (= NDE) `E[Y^{a=1, M^{a=0}}] - E[Y^{a=0, M^{a=0}}]` allows the mediator `M` to vary as it would naturally for each unit under `A = 0` (a cross-world counterfactual). The **controlled direct effect** `E[Y^{a=1, m}] - E[Y^{a=0, m}]` fixes `M` at a specified level `m` for everyone (introduced in Technical Points 22.1 and 22.2 of the previous chapter). The CDE is identifiable under weaker assumptions and does not require cross-world independencies; the NDE in general requires the NPSEM-IE cross-world independence or the separable-effects framework. The chapter further shows that the **separable direct effect** (of component `N`) is a controlled direct effect for `N` and equals the total indirect effect (= NIE), providing an interventionist reinterpretation of the NIE; analogously, the separable direct effect of `O` (`E[Y^{n=1, o=1}] - E[Y^{n=1, o=0}]`) is the pure direct effect (= NDE) (p. 327).
- **Estimand vs Estimator vs Estimate** — the chapter cleanly separates: the **estimand** is `E[Y^{a=1, M^{a=0}}]` (or equivalently `E[Y^{n=0, o=1}]` under the separable-effects framework), the **estimator** is the mediation formula `Σ_m E[Y|A=1,M=m] Pr[M=m|A=0]`, and the **estimate** would be the numerical value obtained from applying this formula to data. The chapter is explicit that the estimand may or may not be identified depending on the assumed counterfactual model (NPSEM-IE vs FFRCISTG).
- **Conditional exchangeability (Hernán-Robins) vs No unmeasured confounding (Rubin)** — exchangeability and consistency are used in the proof of the mediation formula (Technical Point 23.1, p. 324). The separable-effects framework requires exchangeability for the separable components `N` and `O` given the expanded DAG (Technical Point 23.2).

**Confusion surfaced by Ch 23, not yet a Dictionary row** (candidate for future expansion):

- **Pure/natural direct effect (NPSEM-IE) vs Separable direct effect (FFRCISTG)** — the chapter's core argument is that the standard pure/natural direct effect (a cross-world quantity requiring unverifiable assumptions) should be reinterpreted as a separable direct effect (an interventionist quantity whose assumptions are, in principle, empirically verifiable). Under the no-direct-effect assumptions, `E[Y^{a=1, M^{a=0}}] = E[Y^{n=0, o=1}]` and both are identified by the mediation formula, but the causal interpretations differ: the former references the mediator `M`; the latter references the separable components `N` and `O` (p. 327). Strong candidate for a Disambiguation Dictionary row.

## Quotes

> "Unlike other approaches to mediation that are based on pure direct effects and total indirect effects, an interventionist framework for mediation opens the door to empirical verification of the causal estimates, a desirable condition for any scientific endeavor." (p. 323)

> "We therefore say that `E[Y^{a=1, M^{a=0}}]`, and therefore the pure direct effect, is a cross-world quantity because it involves a counterfactual outcome indexed by two treatment values, `a = 1` and `a = 0`, that cannot occur simultaneously for the same individual in the same world." (p. 324)

> "These cross-world independencies are assumed under an NPSEM-IE but not under an FFRCISTG model. This is one reason for our privileging an FFRCISTG model over an NPSEM-IE: because cross-world independencies cannot be verified by any randomized experiment, we want to use causal inference methods whose results are, in principle, verifiable." (p. 325)

> "In practice, causal mediation analyses are observational analyses that rely on more heroic assumptions than non-mediation analyses." (p. 331)

> "Under an FFRCISTG model, the pure direct effect and the total indirect effect are not point identified, but sharp bounds can be obtained (Robins and Richardson 2010)." (p. 325, margin)

## Open Questions

1. The **pure/natural direct effect vs separable direct effect** distinction is the strongest candidate for a new Disambiguation Dictionary row. The chapter builds an entire interventionist alternative around this contrast, and the conceptual difference (cross-world vs interventionist, unverifiable vs empirically refutable) is precisely the kind of paired confusion the Dictionary is designed to clarify.
2. The connection between the **mediation formula, g-formula, and front door formula** (the g-formula equals the mediation formula under Figure 23.2, and the g-formula equals the front door formula under Figure 23.7, in Technical Points 23.2 and 23.3 — two separate equivalences, not all three mutually identical) deserves a synthesis page that unifies these identification strategies. The three formulas serve different causal questions but share the same functional form under appropriate structural assumptions.
3. How the **separable-effects framework extends to time-varying treatments** (mentioned briefly at p. 330: "the interventionist framework can accommodate multiple separable components of treatment, including those that vary over time") connects back to the Part III machinery of g-methods. The Stensrud et al. (2020, 2021) extensions to survival analysis and competing risks would be natural follow-up source pages.
4. The **surrogate mediator** concept (Fine Point 23.2, p. 330) raises the question of when `M` is a "true" vs "surrogate" mediator in practice. The four possible interpretations of observed independence of `N` and `Y` given `M` and `O` (a-d in Fine Point 23.2) have implications for causal discovery and the faithfulness assumption (Technical Point 10.7).
5. The chapter's emphasis that cross-world counterfactuals are **not empirically verifiable** (even in principle) stands in tension with the broader counterfactual framework used throughout the rest of the book. How does this unverifiability interact with the book's treatment of the FFRCISTG model in Technical Point 6.2 and Technical Point 7.1?

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-09: Figure-fidelity fixes from the vault-wide confirming audit (AI-side figure QC) — Figures 23.4/23.5 raw images were cross-swapped (surrogate-mediator DAG vs the separable-N/O extension); corrected the image links against the PDF; added a caption-provenance disclosure note (source figures are bare-label; the italic descriptions are editorial, not verbatim source captions). Substantive layer unchanged → status `audit-passed` preserved. Verification ladder: L3.
- 2026-06-10 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 8 fixes applied: (CH23-D3-01) "substantively" -> "substantially" in formal bullet list component 1; (CH23-D7-01) Figure 23.4 caption restored missing direct A->Y arrow; (CH23-D6-01) Ch 6 connection bullet removed misattributed Section 9.5/Figure 9.14 refs (belong to Ch 9); (CH23-D7-02) Figure 23.7 caption corrected structural origin L->N->A->Y from misleading N->A->Y; (CH23-D5-01) assumption ii phrasing cleaned from awkward self-correction to source's clean statement; (CH23-D3-04) Figure 23.6 caption restored "to the total effect" omitted phrase; (NEW-1) component 2 restored full PDF wording "assumptions needed to identify the effects of the separable components"; (NEW-2) component 3 "putative" -> "purported" per PDF bullet. Status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-12 — Cross-model check-triage-fix gate (`/cross-verify`, v2.4 `audit-passed → ai-verified`; verifier codex(gpt-5.5), single call, 2 rounds). 1 genuine conceptual conflation caught + fixed in 3 locations (TL;DR, Results, Open Q2): the page implied the **mediation formula equals the front door formula** / "all three formulas identical", but the source (p.326, p.331) presents **two distinct g-formula equivalences under different DAGs** — g-formula ≡ mediation formula under Figure 23.2 (TP 23.2), and g-formula ≡ front door formula under Figure 23.7 (TP 23.3) — never asserting mediation ≡ front-door. Reattributed the front-door equivalence to the g-formula (under Fig 23.7) and distinguished the two DAGs; the page's §Methods already had it right. Round 2 (full re-run): all 3 fixes held, VERDICT=CLEAN, 0 confirmed → converged → promoted ai-verified. Report: `_meta/audit-reports/2026-06-12-xmodel-hernan-2020-what-if-ch23-causal-mediation.md`. Verification ladder: cross-model gate.
- 2026-06-21 — [hardening-sweep] (full-80 batch2, audit-only — status stays ai-verified; beyond-cosmetic edit → queued for stale-reverify): 1 confirmed fix — §Figures Figure 23.5 caption "the path goes through the surrogate mediator `H`" → "the true mediator `H`" (Fine Point 23.2, p.330, states `H` is "the true mediator" for which well-defined interventions exist; `M` is the surrogate). During this batch's bookkeeping-time PDF re-verification I also CAUGHT AND REVERTED a regression introduced earlier in the batch: §formal-list component 1 had been changed "substantially meaningful"→"substantively meaningful" — that was wrong and is reverted to "substantially". The source uses BOTH words in two different sentences (p.330 prose "substantively meaningful"; p.330 bullet-1 "sub-stantially meaningful"); the wiki's numbered list renders the *bullet*, so "substantially" (the 2026-06-10 CH23-D3-01 fix) was already correct (PDF text-layer confirmed). Net change at that locus: none. Three visual finder candidates refuted: Figures 23.4/23.5 are on book p.329 (margin figures), not p.330 — the finder conflated "referenced by Fine Point 23.2 (p.330)" with "located on p.330". Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch2.md`.
- 2026-06-22 — [cross-verify] Stale-reverify GPT /cross-verify gate (verifier codex(gpt-5.5), 2 chunks, 2 rounds) re-verifying the 2026-06-21 hardening-sweep fix. CONVERGED round 2. Round 1 surfaced 1 beyond-sweep fix (re-verified vs source p.326): §Methods TP 23.2 paraphrase `provide a rigorous proof` → `provide an alternative, rigorous proof` (source p.326: "Robins et al. (2022) provide an alternative, rigorous proof using the SWIG Markov property" — the wiki had borrowed the phrase near-verbatim but dropped "alternative,"). Round 2 0 confirmed: codex's "determinism between N, O, and A" is a misread (wiki L73 says the g-formula is "a function of the observed data distribution of `(A, M, Y)`" and the Fig-23.2 caption correctly says `A = N = O`; the source's TP 23.2 "determinism between N, O and L" is faithfully paraphrased); the pure-direct-effect comparator `E[Y^{a=0, M^{a=0}}]` equals the source's `E[Y^{a=0}]` by consistency (the wiki uses the canonical fully-indexed NDE form) REFUTED. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch2.md` §8 (stale-reverify outcome). Stays ai-verified.

</details>
