---
title: "What If — Chapter 19: Time-varying treatments"
type: source
tags: [textbook-chapter, hernan-robins, what-if, causal-inference, time-varying-treatment, treatment-strategies, sequential-exchangeability, g-methods, SWIG, dynamic-treatment-regime, confounding, IPW]
created: 2026-06-01
last_updated: 2026-12-27
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-10
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(GPT-6)
cross_model_verified_on: 2026-12-23
sources: [hernan2020causalinferencewhat]
citation_key: hernan2020causalinferencewhat
study_design: textbook-chapter
paradigm: Robins
estimand: ATE
url: https://miguelhernan.org/whatifbook
chapter_pages: "255-266"
chapter_pdf_pages: "1-12"
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-23 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://miguelhernan.org/whatifbook)

# What If — Chapter 19: Time-varying treatments

## TL;DR

Chapter 19 opens Part III by extending the causal inference framework from time-fixed treatments (Parts I-II) to **time-varying treatments**, where treatment `A_k` may change at every time `k = 0, 1, ..., K`. The average causal effect is now defined as the contrast between mean counterfactual outcomes under two **treatment strategies** (for two static strategies, `E[Y^{\bar{a}}] - E[Y^{\bar{a}'}]`), where a strategy is a rule assigning treatment at each time point (deterministic static strategies fix the same value for everyone; **dynamic strategies** condition on evolving covariate history). The chapter formalizes **sequential exchangeability** (`Y^g \perp\!\!\!\perp A_k | \bar{A}_{k-1} = g(\bar{A}_{k-2}, \bar{L}_{k-1}), \bar{L}_k` for all strategies `g` and `k`), the time-varying generalization of conditional exchangeability, and shows via **SWIGs** (Single World Intervention Graphs) that identification of `E[Y^g]` depends on the causal diagram: under Figure 19.5 (no unmeasured confounding), all strategies are identified; under Figure 19.6 (unmeasured `W_0`, a cause shared by `A_0` and `L_1`), only static strategies are identified; under Figure 19.11 (`L_1 \to Y` direct arrow added), no strategies are identified. The chapter also defines **time-varying confounders** (covariates `\bar{L}_k` needed to block backdoor paths at several or all times `k`) and closes with the statement that most adjustment methods may still result in biased estimates even if all confounders were correctly measured and modeled; why g-methods are the appropriate approach is left to the next chapter. A general counterfactual theory to compare treatment strategies was first articulated by Robins (1986, 1987, 1997a) (p. 256 margin).

## Background

Parts I and II of *What If* restricted attention to **time-fixed treatments** (a single treatment variable `A` determined at one time point) to introduce basic causal inference concepts and methods. However, "many causal questions involve treatments that vary over time" (p. 255), including medical treatments, lifestyle habits, employment status, marital status, and occupational exposures. Part III extends the material to **time-varying treatments**, treatments that "may take different values for a single individual over time" (p. 255).

The chapter is explicit about its difficulty: "Though we have done our best to simplify those concepts (if you don't believe us, check out the causal inference literature), this is still one of the most technical chapters in the book. Unfortunately, further simplification would result in too much loss of rigor. But if you made it this far, you are qualified to understand this chapter" (p. 255).

The running example throughout is a 5-year (**K + 1 = 60** month) follow-up study of individuals infected with **HIV**, where `A_k` takes value 1 if the individual receives **antiretroviral therapy** in month `k` and 0 otherwise, with outcome `Y` measuring health status at the end of follow-up (higher values = better health) (p. 255-256). The time-varying covariate `L_k` is **CD4 cell count** (cells/`\mu`L), taking value 1 when the count is low (bad prognosis) and 0 otherwise (p. 256). At time zero, all individuals have high CD4 cell count (`L_0 = 0`) and no one received treatment before the study (`A_{-1} = 0`) (p. 255-256).

Two simplifying assumptions are stated at the outset (p. 255 margin): (i) no individuals were lost to follow-up or died during the period, and (ii) all variables were perfectly measured.

The chapter's key conceptual contribution is that **the average causal effect of a time-varying treatment is not uniquely defined** (p. 256) because causal contrasts must be defined with respect to specific treatment strategies, and the possible static strategies for a dichotomous treatment, which the chapter counts as `2^K` [sic, see Results], "do not exhaust all possible treatment strategies" (p. 256).

## Methods

The chapter introduces six conceptual building blocks, organized across six sections (19.1-19.6).

**(1) Redefining the causal effect for time-varying treatments (19.1, p. 255-256).** With a time-fixed treatment, the average causal effect is `E[Y^{a=1}] - E[Y^{a=0}]`. With time-varying treatment `\bar{A} = (A_0, A_1, ..., A_K)`, one cannot define the causal effect at a single time `k` because `E[Y^{a_k=1}] - E[Y^{a_k=0}]` quantifies only the effect of `A_k` at time `k`, "not the effect of the time-varying treatment `A_k` at all times `k` between 0 and 59" (p. 256). Instead, "we will have to define the average causal effect as a contrast between the counterfactual mean outcomes under two treatment strategies that involve treatment at all times between the start (`k = 0`) and the end (`k = K`) of the follow-up" (p. 256).

**(2) Treatment strategies (19.2, p. 256-257).** A **treatment strategy** (also called a plan, policy, protocol, or regime) "is a rule to assign treatment at each time `k` of follow-up" (p. 256). Two fundamental types:

- **Static treatment strategies**: treatment does not depend on covariates (p. 257). A deterministic static strategy gives everyone the same treatment sequence `\bar{a} = (a_0, a_1, ..., a_K)`; a random strategy can also be static (Fine Point 19.1, p. 257). Example: "always treat" `\bar{a} = \bar{1}`, "never treat" `\bar{a} = \bar{0}`. The average causal effect comparing them is `E[Y^{\bar{a}=\bar{1}}] - E[Y^{\bar{a}=\bar{0}}]` (p. 256).
- **Dynamic treatment strategies**: the treatment assigned at time `k` depends on the individual's evolving covariate history `\bar{L}_k`. Example: "do not treat while `L_k = 0`, start treatment when `L_k = 1` and treat continuously after that time" (p. 256). Formally, a deterministic dynamic strategy is a rule `g = [g_0(\bar{a}_{-1}, l_0), ..., g_K(\bar{a}_{K-1}, \bar{l}_K)]` where `g_k(\bar{a}_{k-1}, \bar{l}_k)` specifies the treatment at time `k` (Fine Point 19.1, p. 257).

The chapter also defines **random treatment strategies** that assign a probability rather than a deterministic value (p. 257) and the **optimal treatment strategy** as the strategy `g` maximizing `E[Y^g]` when higher values of the outcome are better (p. 257). See Young et al. (2014) for a taxonomy of treatment strategies (p. 257).

**(3) Sequentially randomized experiments (19.3, p. 257-259).** Three causal diagrams (Figures 19.1-19.3) summarize three situations for time-varying treatments, all showing `A_k` (treatment), `L_k` (measured covariates), `U_k` (unmeasured covariates), and `Y` (outcome):

- **Figure 19.1**: no arrows from `\bar{L}_k` or `\bar{U}_k` into `A_k`. Could represent a randomized experiment in which treatment at each time `k` is randomly assigned with a probability that depends only on prior treatment history (p. 258).
- **Figure 19.2**: arrows from `\bar{L}_k` into `A_k` but not from `\bar{U}_k` (treatment depends on prior treatment and measured covariates, not on unmeasured ones).
- **Figure 19.3**: arrows from both `\bar{L}_k` and `\bar{U}_k` into `A_k` (treatment depends on unmeasured variables too).

A **sequentially randomized experiment** is one in which "treatment is randomly assigned at each time `k` to each individual" (p. 259), with an assignment probability that depends "only on the values of their prior covariate history `\bar{L}_k` and treatment history `\bar{A}_{k-1}`" (p. 260). Figures 19.1 and 19.2 can represent sequentially randomized experiments; Figure 19.3 cannot (because unmeasured `U` affects treatment assignment). In observational studies, "it is impossible to show empirically whether an observational study is represented by the causal diagram in either Figure 19.2 or Figure 19.3" (p. 259).

**(4) Sequential exchangeability (19.4, p. 259-261).** The chapter defines sequential exchangeability for `Y^g` under any strategy `g` as:

`Y^g \perp\!\!\!\perp A_k | \bar{A}_{k-1} = g(\bar{A}_{k-2}, \bar{L}_{k-1}), \bar{L}_k` for all strategies `g` and `k = 0, 1, ..., K`

This holds in any causal graph with "no arrows from the unmeasured variables `U` into the treatment variables `A`" (like Figure 19.2) and in sequentially randomized experiments (p. 260). The margin note (p. 260) states that for static strategies, unconditional sequential exchangeability implies that "association is causation," i.e., `E[Y^{\bar{a}}] = E[Y | \bar{A} = \bar{a}]`.

Under sequential exchangeability, positivity, and consistency, "we can identify the mean counterfactual outcome `E[Y^g]` under a strategy of interest `g` as long as we use methods that appropriately adjust for treatment and covariate history `(\bar{A}_{k-1}, \bar{L}_k)`, such as the g-formula (standardization), IP weighting, and g-estimation" (p. 260).

**(5) Identifiability under some but not all treatment strategies (19.5, p. 261-264).** Using SWIGs (introduced in Ch 7), the chapter shows that different causal diagrams allow identification of different sets of strategies:

- **Figure 19.5** (simplified 19.2, no `W_0`): sequential exchangeability for `Y^g` holds under all static and dynamic strategies. The SWIG in Figure 19.7 confirms this via d-separation for static strategies, the SWIG in Figure 19.9 for dynamic ones.
- **Figure 19.6** (adds `W_0`, a direct cause of both `A_0` and `L_1`): **static** sequential exchangeability holds (confirmed via SWIG Figure 19.8), so all static strategies are identified. But sequential exchangeability for dynamic strategies fails (SWIG Figure 19.10 shows an open path `A_0 \leftarrow W_0 \to L_1^g \to g_1(L_1^g) \to Y^g`), so dynamic strategies are **not** identified (p. 264).
- **Figure 19.11** (adds `L_1 \to Y` direct arrow to Figure 19.6): SWIG Figure 19.12 shows neither sequential nor static sequential exchangeability holds, so **no** strategies can be validly estimated (p. 264).

Fine Point 19.2 (p. 264) explains why arrows from intervention nodes in SWIGs must be included: although `a` is a constant in the counterfactual world, including arrows from `a` keeps track of which variables are directly affected by `A` in the original DAG. Richardson and Robins (2013) showed that, for a random strategy that assigns a random treatment value `A_0^{+,g}` from a distribution that possibly depends on `L_0`, a necessary condition for identifiability by the g-formula is `Y^g \perp\!\!\!\perp A_1^g | A_0, A_0^{+,g}, L_0, L_1^g` (p. 264).

**(6) Time-varying confounding and time-varying confounders (19.6, p. 265-266).** A **time-varying confounder** is a covariate `L_k` needed to block backdoor paths between `A_k` and `Y` at several (or, in the chapter's example, all) times `k`. In that example, at each time `k`, the covariate history `\bar{L}_k` together with treatment history `\bar{A}_{k-1}` is needed to block backdoor paths from `A_k` to `Y` (p. 265-266). Fine Point 19.3 (p. 266) formalizes, in the absence of selection bias: confounding for causal effects involving `E[Y^{\bar{a}}]` exists if `E[Y^{\bar{a}}] \neq E[Y | A = \bar{a}]`; it is solely time-fixed (wholly attributable to baseline covariates) if `E[Y^{\bar{a}} | L_0] = E[Y | A = \bar{a}, L_0]`; time-varying confounding is present if the identifiability conditions hold but `E[Y^{\bar{a}} | L_0] \neq E[Y | A = \bar{a}, L_0]` (p. 266).

The chapter closes with the preview that "Interestingly, even if all confounders were correctly measured and modeled, most adjustment methods may still result in biased estimates when comparing treatment strategies. The next chapter explains why g-methods are the appropriate approach to adjust for time-varying confounders" (p. 265-266).

This is not a TTE paper, so the 7-component target-trial protocol does not apply; the conceptual building-block structure above replaces it.

## Identification

Sequential exchangeability is the central identification condition. The chapter presents three identifiability conditions generalized from Parts I-II to the time-varying setting:

- **Sequential exchangeability** `Y^g \perp\!\!\!\perp A_k | \bar{A}_{k-1} = g(\bar{A}_{k-2}, \bar{L}_{k-1}), \bar{L}_k` for all strategies `g` and `k = 0, 1, ..., K` (p. 260). This is the time-varying generalization of conditional exchangeability `Y^a \perp\!\!\!\perp A | L`. The chapter distinguishes multiple forms (Technical Point 19.3, p. 262, and p. 263): **static sequential exchangeability** (only for static strategies `g = \bar{a}`), **sequential exchangeability** (for all static and dynamic deterministic strategies), **full sequential exchangeability** (the joint independence of all counterfactual outcomes and covariate histories from `A_k` given `\bar{A}_{k-1}` and `\bar{L}_k`, analogous to Technical Point 2.1). The **joint** condition of Technical Point 19.3, `(Y^{\bar{a}}, \underline{L}_{k+1}^{\bar{a}}) \perp\!\!\!\perp A_k | \bar{A}_{k-1} = \bar{a}_{k-1}, \bar{L}_k` for all `\bar{a}`, with the later covariates `\underline{L}_{k+1}^{\bar{a}}` in it, only refers to static strategies `g = \bar{a}`, but is "equivalent to the seemingly stronger" joint condition for all strategies `g`. This does not hold for static sequential exchangeability of `Y^{\bar{a}}` alone: for dynamic strategies, sequential exchangeability "does not follow from the separate independences" of `Y^{\bar{a}}` and of the later covariates (p. 262).
- **Sequential positivity**: `f_{A_k | \bar{A}_{k-1}, \bar{L}_k}(a_k | \bar{a}_{k-1}, \bar{l}_k) > 0` whenever `f_{\bar{A}_{k-1}, \bar{L}_k}(\bar{a}_{k-1}, \bar{l}_k) \neq 0` (Technical Point 19.2, p. 261). The positivity condition needs to hold only for treatment histories compatible with strategy `g` (p. 261).
- **Sequential consistency**: generalized from "If `A = a` for a given individual, then `Y^a = Y`" to "`Y^{\bar{a}} = Y^{\bar{a}^*}` if `\bar{a}^* = \bar{a}`; `Y^{\bar{a}} = Y` if `\bar{A} = \bar{a}`", with the same two statements for the counterfactual covariate history `\bar{L}_k^{\bar{a}}` given the treatment history through `k - 1` (Technical Point 19.2, p. 261). For dynamic strategies, a weaker version suffices: "For any strategy `g`, if `A_k = g_k(\bar{A}_{k-1}, \bar{L}_k)` at each time `k` for a given individual, then `Y^g = Y`" (p. 261).

The chapter's key identification insight is that **which strategies are identified depends on the causal diagram** (19.5). Under Figure 19.2 (measured confounders only), sequential exchangeability holds and `E[Y^g]` is identified for all strategies. Under Figure 19.6 (unmeasured `W_0`), only static strategies are identified. Under Figure 19.11, no strategies are identified. Pearl and Robins (1995) proposed a **generalized backdoor criterion** for static strategies; Robins (1997a) extended the procedure to dynamic strategies (p. 261 margin).

## Results

This chapter is primarily conceptual and notational; it does not present empirical estimates or data analyses. The "results" are the identification conditions and the taxonomy of identifiable strategies under different causal diagrams:

| Causal diagram | Unmeasured confounding structure | Static strategies identified? | Dynamic strategies identified? |
|---|---|---|---|
| Figure 19.1 (no `\bar{L}_k`/`\bar{U}_k` arrows into `A_k`) | None | Yes | Yes |
| Figure 19.2 (covariate arrows into `A_k` from `\bar{L}_k` only, none from `\bar{U}_k`) | No unmeasured confounding | Yes | Yes |
| Figure 19.4 (adds `W_0` with the arrows `W_0 \to A_0` and `W_0 \to L_1`) | `W_0` unmeasured, shared cause of `A_0` and `L_1` | Yes | Not identified for dynamic strategies depending on `L_1` (p. 260) |
| Figure 19.5 (simplified 19.2) | No unmeasured confounding | Yes | Yes |
| Figure 19.6 (adds `W_0` shared with `L_1`) | `W_0` unmeasured, shared cause of `A_0` and `L_1` | Yes | No |
| Figure 19.11 (adds `L_1 \to Y` to 19.6) | `W_0` unmeasured + `L_1` directly causes `Y` | No | No |

Specific numerical examples from the HIV study are hypothetical illustrations, not observed data:

- Treatment assignment probabilities in the sequentially randomized experiment (Figure 19.2): probability **0.4** for untreated individuals with high CD4 (`A_{k-1} = 0, L_k = 1`) [sic — per the `L_k` definition on p. 256, `L_k = 1` is low CD4; the verbal labels on p. 259 appear swapped relative to the coding], **0.8** for untreated with low CD4 (`A_{k-1} = 0, L_k = 0`), **0.5** for previously treated (`A_{k-1} = 1`), regardless of CD4 (p. 259).
- There are **`2^K`** possible static treatment strategies (combinations of `(a_0, a_1, ..., a_K)`) for a dichotomous treatment, and dynamic strategies come on top of these (p. 256), with `K = 59` in the HIV example. [sic: the source prints `2^K` (p. 256); the K + 1 binary entries `a_0, ..., a_K` give `2^{K+1}` combinations]

## Figures

> The figures of this book are not shown in this public edition, out of respect for the copyright of its authors and publisher. The captions are kept, and the figures can be seen in [the book itself](https://miguelhernan.org/whatifbook).

> **Caption provenance** — The source figures in *What If* carry only a bare label (e.g., "Figure 16.1"), with no descriptive caption. Where the italicized text under a figure below goes beyond that label, it is an **editorial description** composed from the diagram and the surrounding body text to aid understanding — not a verbatim source caption. The "Source:" line records where the figure is located in the book.

### Figure 19.1 (page 4)
*Causal diagram for a time-varying treatment with, for the contrast of static strategies, no confounding by measured or unmeasured variables: `L_0`, `A_0`, `L_1`, `A_1`, `Y` shown with `U_0` and `U_1` as unmeasured common causes of `L` and `Y`. No arrows from `\bar{L}_k` or `\bar{U}_k` into `A_k`. Could represent a randomized experiment where treatment assignment at each time depends only on prior treatment history. Source: Hernán & Robins (2020), What If, Ch 19, p. 258.* (figure not shown)

### Figure 19.2 (page 4)
*Causal diagram with arrows from `\bar{L}_k` (measured covariates) into `A_k` but no arrows from `\bar{U}_k` (unmeasured) into `A_k`. Could represent a sequentially randomized experiment or an observational study with no unmeasured confounding for the time-varying treatment. Source: Hernán & Robins (2020), What If, Ch 19, p. 258.* (figure not shown)

### Figure 19.3 (page 4)
*Causal diagram with arrows from both `\bar{L}_k` (measured) and `\bar{U}_k` (unmeasured) into `A_k`. Cannot represent a sequentially randomized experiment because unmeasured variables affect treatment assignment. Represents an observational study with unmeasured confounding. Source: Hernán & Robins (2020), What If, Ch 19, p. 258.* (figure not shown)

### Figure 19.4 (page 6)
*Causal diagram adding an unmeasured variable `W_0` (e.g., an indicator for a scheduled clinic visit at time 0 not recorded in the database) shared by `A_0` and `L_1` (with some error), with `U_1` representing the underlying true CD4 count. Even though `W_0` is unmeasured, the mean counterfactual outcome is still identified under any static strategy `g = \bar{a}` but is not identified under any dynamic strategy depending on `L_1`. Source: Hernán & Robins (2020), What If, Ch 19, p. 260.* (figure not shown)

### Figure 19.5 (page 7)
*Simplified version of Figure 19.2 (omitting the nodes `U_0` and `L_0` and the arrow from `A_0` to `U_1`, and removing the `L_1 \to Y` arrow). Sequential exchangeability holds for `Y^g` under all static and dynamic strategies. Source: Hernán & Robins (2020), What If, Ch 19, p. 261.* (figure not shown)

### Figure 19.6 (page 7)
*Simplified version of Figure 19.4 (with `W_0` as a direct cause of both `A_0` and `L_1`). Differs from Figure 19.5 in that `A_k` and subsequent covariates `L_t` for `t > k` share a cause `W_k`. Static sequential exchangeability holds; sequential exchangeability for dynamic strategies does not. Source: Hernán & Robins (2020), What If, Ch 19, p. 261.* (figure not shown)

### Figure 19.7 (page 8)
*SWIG (Single World Intervention Graph) representing the world of Figure 19.5 under a static strategy `(a_0, a_1)`. Treatment nodes are split: left side = treatment that would be observed after intervening on all previous treatments, right side = assigned value. The outcome `Y^{a_0,a_1}` and covariates `L` are replaced by their counterfactual versions. By d-separation, both `Y^{a_0,a_1} \perp\!\!\!\perp A_0` and `Y^{a_0,a_1} \perp\!\!\!\perp A_1^{a_0} | A_0, L_1^{a_0}` hold, which by consistency gives static sequential exchangeability for `Y^{\bar{a}}`; the seemingly open path `A_1^{a_0} \leftarrow a_0 \to L_1^{a_0} \leftarrow U_1 \to Y^{a_0,a_1}` is blocked because `a_0` is a constant in the counterfactual world (p. 263). Source: Hernán & Robins (2020), What If, Ch 19, p. 262.* (figure not shown)

### Figure 19.8 (page 9)
*SWIG for Figure 19.6 under a static strategy `(a_0, a_1)`. Despite the presence of `W_0`, d-separation shows that static sequential exchangeability holds: `Y^{a_0,a_1} \perp\!\!\!\perp A_0` and `Y^{a_0,a_1} \perp\!\!\!\perp A_1^{a_0} | A_0, L_1^{a_0}`. Source: Hernán & Robins (2020), What If, Ch 19, p. 263.* (figure not shown)

### Figure 19.9 (page 9)
*SWIG for Figure 19.5 under a dynamic strategy `g = [g_0, g_1(L_1)]`. Treatment `A_1` at time 1 is assigned the value `g_1(L_1^g)` depending on the counterfactual covariate `L_1^g`. The SWIG includes an arrow from `L_1^g` to `g_1(L_1^g)` that exists only in the counterfactual world (not in the original DAG). By d-separation, sequential exchangeability for `Y^g` holds. Source: Hernán & Robins (2020), What If, Ch 19, p. 263.* (figure not shown)

### Figure 19.10 (page 9)
*SWIG for Figure 19.6 under a dynamic strategy `g = [g_0, g_1(L_1)]`. The open path `A_0 \leftarrow W_0 \to L_1^g \to g_1(L_1^g) \to Y^g` means `Y^g \perp\!\!\!\perp A_0` does not hold. Sequential exchangeability for `Y^g` fails, so dynamic strategies are not identified under this causal diagram (p. 264). Source: Hernán & Robins (2020), What If, Ch 19, p. 263.* (figure not shown)

### Figure 19.11 (page 10)
*Causal diagram equal to Figure 19.6 except for the addition of an arrow from `L_1` to `Y`. Neither sequential exchangeability for `Y^g` nor static sequential exchangeability for `Y^{\bar{a}}` holds. No treatment strategies can be validly estimated from observational data under this diagram. Source: Hernán & Robins (2020), What If, Ch 19, p. 264.* (figure not shown)

### Figure 19.12 (page 10)
*SWIG for Figure 19.11 under a static strategy. By d-separation, neither `Y^{a_0,a_1} \perp\!\!\!\perp A_0` nor static sequential exchangeability holds, confirming that no strategies are identified. Source: Hernán & Robins (2020), What If, Ch 19, p. 264.* (figure not shown)

## Limitations

Stated and structural caveats from the chapter:

1. **Simplified two-time-point diagrams** (p. 258). The causal diagrams show only `k = 0` and `k = 1` "[f]or simplicity"; the full HIV example runs over monthly treatment times `k = 0, 1, ..., K` with `K = 59` (a 60-month follow-up, outcome at `K + 1 = 60`) (p. 255-256). Perfect adherence to the assigned treatment is also assumed throughout (p. 258).
2. **Loss to follow-up and measurement error provisionally assumed away** (p. 255 margins). The chapter will "provisionally assume that no individuals were lost to follow-up or died during this period, and we will also assume that all variables were perfectly measured." One example departs from this: in Figure 19.4, `L_1` is CD4 cell count measured with some error (p. 260). Elsewhere in the book: censoring in Ch 21 §21.5, measurement bias in Ch 9. (Ch 2 and Ch 9 were not available to the cross-verification, so two targets were not checked there: Technical Point 2.1, named under Sequential exchangeability above, which is the number this chapter itself gives on p. 262, and Ch 9 for measurement bias.)
3. **No empirical data analysis.** Unlike the Part II g-methods chapters (Ch 12-14), Ch 19 is entirely conceptual and notational. There are no NHEFS estimates, no programs, and no confidence intervals. Ch 20 shows why traditional adjustment methods fail, and Ch 21 develops the g-methods.
4. **Sequential exchangeability cannot be empirically verified** (p. 259, 265). "[I]t is impossible to show empirically whether an observational study is represented by the causal diagram in either Figure 19.2 or Figure 19.3" (p. 259). "No form of sequential exchangeability is guaranteed to hold in observational studies" (p. 265).
5. **Fixed-time outcome assumed** (p. 256 margin). The chapter considers "an outcome measured at a fixed time"; however, "the concepts discussed in this chapter also apply to time-varying outcomes and failure time outcomes (see Technical Point 21.8)." (The number is as printed on p. 256; in the Ch 21 text checked, the failure time material is in Technical Point 21.10.)
6. **Most adjustment methods may give biased estimates with time-varying confounders** (p. 265-266). The chapter previews (but does not demonstrate in detail) that "even if all confounders were correctly measured and modeled, most adjustment methods may still result in biased estimates when comparing treatment strategies." The demonstration is deferred to Ch 20.

## Connections

Wikilinks to related vault pages (typed-verb syntax per Convention 3 where the starter set fits; bare wikilinks otherwise; several targets are forward-looking and not yet authored):

Sister chapters (Part III introduction + Part II g-methods triad):

- [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) — IP weighting and marginal structural models; Ch 19 previews that g-methods (IP weighting, standardization, g-estimation) are the appropriate approach to adjust for time-varying confounders (p. 260, 266)
- [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md) — the parametric g-formula; Ch 19 names the g-formula (standardization) as one of the methods that "appropriately adjust for treatment and covariate history" (p. 260)
- [src-hernan-2020-what-if-ch14-g-estimation-of-structural-nested-models](src-hernan-2020-what-if-ch14-g-estimation-of-structural-nested-models.md) — g-estimation; Ch 19 names it as one of the three g-methods for time-varying treatments (p. 260)
- [src-hernan-2020-what-if-ch20-treatment-confounder-feedback](src-hernan-2020-what-if-ch20-treatment-confounder-feedback.md) — forward reference; the next chapter explains "why g-methods are the appropriate approach to adjust for time-varying confounders" (p. 266)
- [src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments](src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments.md) — forward reference; estimation of causal effects of time-varying treatments using g-methods
- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) — backdoor criterion (Ch 7); Ch 19 presents the generalized backdoor criterion for time-varying treatments (Pearl and Robins 1995 for static strategies, extended to dynamic strategies by Robins 1997a; p. 261 margin)
- [src-hernan-2020-what-if-ch1-a-definition-of-causal-effect](src-hernan-2020-what-if-ch1-a-definition-of-causal-effect.md) — counterfactual framework foundations extended here to time-varying settings
- [src-hernan-2020-what-if-ch2-randomized-experiments](src-hernan-2020-what-if-ch2-randomized-experiments.md) — randomized experiments; Ch 19 generalizes to sequentially randomized experiments (p. 259)
- [src-hernan-2020-what-if-ch3-observational-studies](src-hernan-2020-what-if-ch3-observational-studies.md) — observational studies; Ch 19 discusses how observational studies with time-varying treatments map to Figures 19.2/19.3 (p. 259)

Identifying assumptions:

- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — generalized here to **sequential exchangeability** `Y^g \perp\!\!\!\perp A_k | \bar{A}_{k-1} = g(\bar{A}_{k-2}, \bar{L}_{k-1}), \bar{L}_k` for all strategies `g` and `k = 0, 1, ..., K` (p. 260)
- [positivity](../assumptions/positivity.md) (assumes) — generalized to sequential positivity (Technical Point 19.2)
- [consistency](../assumptions/consistency.md) (assumes) — generalized to sequential consistency (Technical Point 19.2)

Concepts / pitfalls:

- treatment-strategy — static, dynamic, deterministic, random treatment strategies (19.2)
- swig — Single World Intervention Graphs used throughout 19.5 to check exchangeability via d-separation
- time-varying-confounder — defined in 19.6 as covariates needed to block backdoor paths at several or all times `k`
- [treatment-confounder-feedback](../concepts/treatment-confounder-feedback.md) — the subject of the next chapter, to which the close of 19.6 points for the reason why g-methods are the appropriate approach
- [conditional-exchangeability-cross-paradigm](../syntheses/conditional-exchangeability-cross-paradigm.md) — sequential exchangeability is the time-varying generalization of conditional exchangeability; this chapter contributes the multi-form taxonomy (static vs full sequential exchangeability, Technical Point 19.3)

## Common confusions

The Disambiguation Dictionary rows below apply, plus one confusion the chapter foregrounds that had no Dictionary row when this page was written:

**Existing rows applied:**

- **Conditional exchangeability (Hernán-Robins) vs No unmeasured confounding (Rubin)** — Ch 19 generalizes conditional exchangeability to **sequential exchangeability** (19.4, p. 260), defined as `Y^g \perp\!\!\!\perp A_k | \bar{A}_{k-1} = g(\bar{A}_{k-2}, \bar{L}_{k-1}), \bar{L}_k` for all strategies `g` and `k`. The chapter distinguishes multiple forms: static sequential exchangeability (sufficient for static strategies only), sequential exchangeability (sufficient for all deterministic strategies), and full sequential exchangeability (Technical Point 19.3). The chapter ties this to unmeasured confounding: sequential exchangeability holds in any causal graph with no arrows from the unmeasured variables `U` into the treatment variables `A` (p. 260), and there is said to be unmeasured confounding when the identifiability conditions do not hold (p. 266). Canonical page: [conditional-exchangeability](../assumptions/conditional-exchangeability.md).
- **Conditional effect measure vs Marginal effect measure** — The chapter defines the average causal effect of a time-varying treatment as a contrast of counterfactual mean outcomes under two strategies (p. 256-257), which is a marginal contrast `E[Y^g] - E[Y^{g'}]`. The identification machinery (19.4-19.5) conditions on `\bar{L}_k` at each time point.
- **Identifiability vs Identifying assumption** — The chapter cleanly demonstrates identifiability as a joint property of assumptions and causal structure: under Figure 19.5, the identifiability conditions (sequential exchangeability + positivity + consistency) identify `E[Y^g]` for all strategies; under Figure 19.6, only the weaker static sequential exchangeability holds, so only static strategies are identified; under Figure 19.11, neither form holds and no strategies are identified. What depends on the causal diagram is which form of sequential exchangeability holds, not whether the conditions suffice where they hold.
- **d-separation (graphical) vs Statistical independence (distributional)** — Section 19.5 reads d-separation from SWIGs and then uses consistency to establish exchangeability (a statistical independence condition). At each SWIG (Figures 19.7-19.10 and 19.12), the chapter applies d-separation (graphical criterion) to determine whether a conditional independence (distributional property) holds or fails — e.g., "by d-separation, both `Y^{a_0,a_1} \perp\!\!\!\perp A_0` and `Y^{a_0,a_1} \perp\!\!\!\perp A_1^{a_0} | A_0, L_1^{a_0}` hold" (p. 263); "By applying d-separation to the SWIG in Figure 19.10, we find that `Y^g \perp\!\!\!\perp A_0` does not hold" (p. 264). In the wiki's own gloss (Disambiguation Dictionary; not stated in this chapter), the causal Markov assumption bridges the two concepts.
- **Identification vs Estimation** — Chapter 19 is about definitions and identification, not estimation: it defines the identification conditions (sequential exchangeability, positivity, consistency) and shows which strategies are identified under different causal diagrams. Estimation with g-methods is left to later chapters: "The next chapter explains why g-methods are the appropriate approach to adjust for time-varying confounders" (p. 266); "Whenever we talk about identification of causal effects, the identifying formula will be the g-formula (see Chapter 21)" (p. 260 margin).

**Confusion surfaced by Ch 19, no Dictionary row when this page was written** (candidate for future expansion):

- **Static vs dynamic treatment strategy** — a static strategy assigns treatment without regard to covariate evolution (if it is deterministic, the same treatment sequence for all individuals); a dynamic strategy tailors treatment to evolving covariates. The distinction is not merely terminological: it has identification consequences (19.5 shows that some causal diagrams identify effects of static but not dynamic strategies). Conflating the two leads to false claims about what is estimable from observational data. Strong candidate for a Disambiguation Dictionary row.

## Quotes

> "So far this book has dealt with fixed treatments which do not vary over time. However, many causal questions involve treatments that vary over time." (p. 255)

> "A general counterfactual theory to compare treatment strategies was first articulated by Robins (1986, 1987, 1997a)." (p. 256, side margin)

> "Unfortunately, it is impossible to show empirically whether an observational study is represented by the causal diagram in either Figure 19.2 or Figure 19.3. Observational studies represented by Figure 19.3 have unmeasured confounding, as we describe later." (p. 259)

> "No form of sequential exchangeability is guaranteed to hold in observational studies. Achieving approximate exchangeability requires expert knowledge, which will guide investigators in the design of their studies to measure as many of the relevant variables `\bar{L}_k` as possible." (p. 265)

> "Interestingly, even if all confounders were correctly measured and modeled, most adjustment methods may still result in biased estimates when comparing treatment strategies. The next chapter explains why g-methods are the appropriate approach to adjust for time-varying confounders." (p. 265-266)

> "Though we have done our best to simplify those concepts (if you don't believe us, check out the causal inference literature), this is still one of the most technical chapters in the book." (p. 255)

## Open Questions

1. The **static vs dynamic treatment strategy** distinction (surfaced by this chapter and formalized in Fine Point 19.1) has direct identification consequences (19.5) but no Disambiguation Dictionary row. Strong candidate for an addition at the next constitution amendment cycle (with a `vN` changelog entry per Convention 5).
2. The **SWIG methodology** (Richardson and Robins 2013) is used extensively in 19.5 to check exchangeability via d-separation, but no dedicated vault page `[[wiki/concepts/swig]]` exists yet. A synthesis page unifying Ch 7 (backdoor criterion via DAGs) and Ch 19 (exchangeability via SWIGs) would clarify when SWIGs add value over standard DAGs.
3. The **generalized backdoor criterion** (Pearl and Robins 1995 for static strategies; Robins 1997a for dynamic strategies, p. 261) and its relationship to d-separation on SWIGs (which "does not directly show the connection between blocking backdoor paths and sequential exchangeability," p. 261) deserves a methods page connecting the DAG-based and SWIG-based identification procedures.
4. The chapter introduces **random treatment strategies** (p. 257) and **modified treatment policies** (Diaz et al. 2021, p. 264) that depend on the natural value of treatment. These are distinct from deterministic static/dynamic strategies and raise additional identification challenges (Richardson and Robins 2013; Robins et al. 2004). A future page on the taxonomy of treatment strategies would unify Fine Point 19.1, the random/modified strategies, and the optimal strategy concept.
5. The relationship between **sequential exchangeability** (sufficient for all strategies) and **static sequential exchangeability** (sufficient for static strategies only) has subtle implications for study design: measuring `W_0`-type variables that are shared causes of treatment and future covariates is necessary for dynamic-strategy identification but not for static-strategy identification. This asymmetry deserves a synthesis with the treatment-confounder feedback material in Ch 20.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-09: Figure-fidelity fixes from the vault-wide confirming audit (AI-side figure QC) — added a caption-provenance disclosure note (source figures are bare-label; the italic descriptions are editorial, not verbatim source captions). Substantive layer unchanged → status `audit-passed` preserved. Verification ladder: L3.
- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 5 fixes applied: corrected subscript A_0^g → A_1^g in Fine Point 19.2 identifiability condition (critical); restored omitted "Interestingly" and corrected page ref in Quotes section quote (major); clarified static-vs-dynamic 2^K strategy count phrasing (minor); restored truncated encouraging sentence in difficulty quote (minor); corrected plural "margins" to singular "margin" (cosmetic). Status unchanged (audit-passed); audited_on/audited_by refreshed. Residual fix in confirming round: restored dropped opening word "Unfortunately," in Quotes section 3rd quote block (minor, CH19-R01).
- 2026-06-21 — [hardening-sweep] (full-80 batch2, audit-only — status stays ai-verified; beyond-cosmetic edits → queued for stale-reverify): 6 confirmed fixes. Five are one page-locator class — the content inside Fine Point 19.1 is wholly on book p.257, not p.258 (PDF-confirmed): §Methods "(Fine Point 19.1, p. 258)"→"(p. 257)", plus the three "(p. 258)"→"(p. 257)" on the random-treatment-strategies / optimal-strategy / "Young et al. (2014)" sentences, plus the §Open-Questions "random treatment strategies (p. 258)"→"(p. 257)". The finders flagged only 2 of these 5; the other 3 were caught by the main-agent ch7-lesson independent pass (finders false-negative on their own class). Sixth: §Limitations cross-ref "(censoring: Technical Point 21.8; …)" → "(censoring: Ch 21 §21.5; …)" — Technical Point 21.8 is the closed-form SNMM estimator, whereas censoring-as-a-time-varying-treatment is §21.5 (verified in the ch21 page). Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch2.md`.
- 2026-06-22 — [cross-verify] Stale-reverify GPT /cross-verify gate (verifier codex(gpt-5.5), 2 chunks, 2 rounds) re-verifying the 2026-06-21 hardening-sweep fixes. CONVERGED round 2. Round 1 surfaced 1 beyond-sweep fix (independently re-verified vs source p.258): §Limitations HIV-example time index clarified — `K = 59 time points` → `monthly treatment times k = 0, 1, ..., K with K = 59 (a 60-month follow-up, outcome at K + 1 = 60)` (source: K = 59 is the final index, K + 1 = 60). Round 2 0 confirmed (the "don't" ASCII-apostrophe quote REFUTED, EXTRACTION-SUSPECT class). Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch2.md` §8 (stale-reverify outcome). Stays ai-verified.

</details>
