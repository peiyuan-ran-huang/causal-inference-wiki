---
title: "Biases in randomized trials: a conversation between trialists and epidemiologists"
type: source
tags:
  - causal-inference
  - RCT
  - ITT
  - per-protocol
  - DAG
  - confounding
  - selection-bias
  - measurement-bias
  - adherence
  - attrition
  - g-methods
  - commentary
created: 2026-06-25
last_updated: 2026-12-27
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-26
audited_by: opus-confirming-ci-audit-wf-v1
cross_model_verified_by: codex(gpt-6.2-sol)
cross_model_verified_on: 2026-11-20
sources:
  - mansournia2017biasesrandomizedtrials
citation_key: mansournia2017biasesrandomizedtrials
study_design: commentary
doi: 10.1097/EDE.0000000000000564
paradigm: hybrid
estimand: [ITT, per-protocol]
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-11-20 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1097/EDE.0000000000000564](https://doi.org/10.1097/EDE.0000000000000564)

# Biases in randomized trials: a conversation between trialists and epidemiologists

## TL;DR
A pedagogical methods commentary (Mansournia, Higgins, Sterne & Hernán; *Epidemiology* 2017) that **translates the bias domains of the Cochrane Risk of Bias Tool for RCTs into the epidemiologic vocabulary** of confounding, selection bias, and measurement bias, using **causal diagrams** as the shared language. Core thesis: many biases have a *similar structure* in randomized and observational studies, and **risk of bias cannot be assessed without first stating the inferential goal** — the **intention-to-treat (ITT) effect** (the effect of treatment *assignment*) or the **per-protocol effect** (the effect under full *adherence*). Whether a given Cochrane domain biases an estimate depends on which of these two effects is targeted; for example, "performance bias" *cannot* bias an ITT analysis whose goal is the ITT effect, but *can* bias a per-protocol or as-treated analysis. The "conversation" of the title is this terminology bridge between the two communities — not a literal scripted dialogue.

## Background
Randomized controlled trials (RCTs) and observational studies are both used to assess the **causal effects** of medical interventions. By definition treatment strategies are randomly assigned in RCTs but not in observational studies; randomization, which "prevents bias due to noncomparability between groups," is "exploited in full" when the analysis follows the **intention-to-treat principle**. A further difference between *some* RCTs and observational studies is **masking (blinding)** of participants and personnel, achievable via a placebo indistinguishable from the active treatment. Masking prevents differential care during follow-up, accounts for nonspecific (placebo) effects, may facilitate blinding of outcome assessors, and may improve adherence; it is sometimes *not feasible* (e.g., surgical trials) and may not even be *desirable* (e.g., pragmatic trials whose goal is estimating effects in real-world conditions). An ITT analysis is "not feasible if trial participants are lost to follow-up" and has disadvantages in safety and noninferiority trials.

Discussions of RCTs vs observational studies can be complicated by **different terminology**. Trialists often use the Cochrane taxonomy (selection bias, performance bias, detection bias, attrition bias, reporting bias, and "other" bias); epidemiologists tend to use **confounding, selection bias, and measurement (information) bias**. Causal diagrams — directed acyclic graphs (DAGs) of variables (nodes) and arrows (directed edges), where an absent arrow from A to B means A has no direct causal effect on B — have been used extensively to represent biases, and provide "a mathematically rigorous yet intuitive tool for deducing the statistical independencies implied by the lack of causal arrows." For simplicity the paper focuses on **individually randomized** (not cluster), **parallel-group** (not crossover) trials comparing **two time-fixed treatment strategies**.

## Methods
This is a **conceptual / pedagogical commentary** with no empirical data of its own. Its method is to **use causal diagrams to show the structure of most of the biases named in the Cochrane Risk of Bias Tool**, which covers six domains of bias, and to map five of those domains to the corresponding epidemiologic terms in a table; reporting bias is classed as nonstructural, with no diagram. The diagrams are drawn **under the causal null hypothesis**, unless otherwise specified, because all of these biases can occur under the null — and "[a]ny causal structure that results in bias under the null will also cause bias under the alternative that treatment has an effect on the outcome, but the converse is not true." The definition of bias is "the same as in Chapter 10 of Reference [1]" (Hernán & Robins, *Causal Inference*) "under either a randomization model or a correct population model."

The argument is built on two causal targets, defined first:

- **Intention-to-treat (ITT) effect** = the effect of treatment **assignment** (or allocation). In the running example, HIV-positive individuals are assigned to either initiating a new treatment (`Z = 1`) or continuing their existing treatment (`Z = 0`), followed until death or end of follow-up at 5 years; the outcome `Y` is 5-year mortality (1: yes, 0: no). The ITT effect is **unbiasedly estimated** by an ITT analysis comparing the mean outcome between those assigned `Z = 1` and `Z = 0` (e.g., on the risk-difference scale, the difference of risks across the assigned groups).
- The **magnitude of the ITT effect depends on adherence.** Two RCTs with identical eligibility comparing the same two strategies can yield *different* ITT effects even if the treatment effect itself is identical: in one RCT only half of those assigned to the new treatment (`Z = 1`) actually take it (`A = 1`); in the other, all do. (In both, those assigned `Z = 0` cannot take the new treatment because it is unavailable outside the study, so `Z = 0` implies `A = 0`.) The ITT effect is "closer to the null in the first RCT" if treatment goes the same direction for all patients, and "more beneficial in the first" if adherers tend to be those for whom treatment is beneficial and non-adherers those for whom it is harmful.
- **Per-protocol effect** = "the causal effect that would have been observed if all patients had adhered to the protocol of the RCT." Valid estimation under imperfect adherence "generally requires untestable assumptions." Two common estimation approaches: an **"as-treated" analysis** — comparing those who took `A = 1` vs `A = 0` regardless of assignment, e.g. `Pr[Y=1|A=1] − Pr[Y=1|A=0]`; and a **"per-protocol" analysis** — comparing `A = 1` among `Z = 1` vs `A = 0` among `Z = 0`, e.g. `Pr[Y=1|A=1, Z=1] − Pr[Y=1|A=0, Z=0]`. **Neither approach is generally valid** for the per-protocol effect; g-estimation and instrumental-variable methods "can sometimes be used to estimate some form of per-protocol effects even in the presence of unmeasured confounders in Figure 1C, D." The per-protocol effect "may be of greater interest to patients and their clinicians than the intention-to-treat effect."

## Identification
The paper's identifying logic is structural: each structural Cochrane bias domain (selection, performance, detection, attrition) is given a DAG (reporting bias is nonstructural), and whether it threatens the **ITT effect** vs the **per-protocol effect** is read off the graph. The three recurring epidemiologic structures are:

- **Confounding** — a *common cause* `L` (e.g., CD4 count, viral load) of assignment `Z` and outcome `Y` (an `L → Z` arrow, which may be due to improperly randomized or insufficiently concealed allocation). This biases the ITT effect; it is removed by appropriate randomization / concealment of the allocation sequence, or by **adjustment for `L`**. A distinct variant is **chance confounding** (a.k.a. allocation or accidental bias): random imbalance in prognostic factors even under *perfect* randomization, addressed by frequentist confidence intervals and mitigated by adjusting for measured imbalanced factors — and, unlike structural confounding, "expected to become smaller as sample size increases."
- **Selection bias** — conditioning on a *common effect* (collider). When recruitment depends on knowledge of assignment, selection `S` into the trial is a common effect of `Z` and `L`; restricting the analysis to `S = 1` **may bias both** ITT and per-protocol analyses, "even if both effects are truly null." When *adherence* depends on prognostic factors, the per-protocol population `S` (`S = 1` if `Z = A`) is a collider — but this does not bias the ITT estimate and will generally bias the estimate of a naïve **per-protocol** analysis, and "only arises when there is confounding of the effect of `A` due to common causes `U_A` of `A` and `Y`." Censoring `C` (loss to follow-up) is the same structure: conditioning on the collider `C` opens the path `Z → C ← L → Y`.
- **Measurement bias** — a mismeasured outcome `Y*` driven by both the true outcome `Y` and the assignment `Z` (or received treatment `A`), making the measurement error *differential*. Removed by masking outcome assessors (deleting the `Z → Y*` or `A → Y*` arrow).

Identification of the **per-protocol** effect is the harder problem throughout: an as-treated analysis is "effectively observational" and is confounded in the presence of common causes of `A` and `Y`; valid per-protocol estimation under imperfect adherence "generally requires untestable assumptions," and in trials with **time-varying treatments and attrition** generally requires **Robins's g-methods** (g-formula, inverse-probability weighting, g-estimation) "to properly adjust for time-varying confounding and selection bias."

## Results
The paper's central deliverable is a translation table (transcribed verbatim below, the source's only table — a methodologically critical artifact) mapping five of the Cochrane tool's six domains (all but "other bias") to their epidemiologic terms and stating whether each biases the ITT vs the per-protocol effect:

**TABLE. Translation of Cochrane Bias in Randomized Trials Domains into Common Epidemiologic Terms**

| Cochrane Bias Domain | Epidemiologic Term | Bias in Intention-to-treat Effect | Bias in Per-protocol Effect |
|---|---|---|---|
| Selection bias | Confounding or selection bias | Yes | Yes |
| Performance bias | Biased direct effect or confounding | No | Yes |
| Detection bias | Measurement bias | Yes | Yes |
| Attrition bias | Selection bias | Yes | Yes |
| Reporting bias | Nonstructural bias that cannot be represented in our causal diagrams | Yes | Yes |

Domain-by-domain (the structure underlying each row):

- **Selection bias (Cochrane) → confounding *or* selection bias.** Cochrane defines it as the result of "systematic differences between baseline characteristics of the groups that are compared." At least three mechanisms when comparing randomized groups `Z = 1` / `Z = 0`: (i) assignment influenced by knowledge of treatment → `L` a common cause of `Z` and `Y` (Fig 1A) = epidemiologic **confounding** (plus chance confounding); (ii) recruitment influenced by knowledge of treatment → conditioning on selection `S`, a common effect of `Z` and `L` (Fig 1B) = epidemiologic **selection bias**, which may bias both ITT and per-protocol analyses; (iii) adherence influenced by prognostic factors → may result in an imbalance between `A = 1` / `A = 0` but not `Z = 1` / `Z = 0` (Fig 1C), which does *not* bias ITT but will generally bias a naïve per-protocol analysis, and "is not addressed by the Cochrane Risk of Bias Tool." An **as-treated** analysis comparing the non-randomized groups `A = 1` / `A = 0` is effectively observational and confounded by common causes of `A` and `Y` (Fig 1D).
- **Performance bias (Cochrane) → biased direct effect *or* confounding.** Cochrane defines it as the result of "systematic differences between groups in the care that is provided, or in exposure to factors other than the interventions of interest." For the **ITT** effect (Fig 2A), forbidden interventions `O` (e.g., intensive monitoring/treatment of cardiovascular risk factors) are *mediators* of the `Z → O → Y` pathway; because the ITT effect is the effect of assignment and "naturally incorporates the effects of deviations from protocol, including the interventions `O`," in an ITT analysis whose goal is the ITT effect "**performance bias cannot occur**." For departures from protocol that arise only because of the trial context, the authors suggest it "might be more appropriate" to describe what Cochrane labels performance bias in ITT analyses as an **external-validity (generalizability / transportability) issue** — the ITT effect "is not generalizable or transportable to other settings rather than saying that it is 'biased'"; another possible reason for the label is that the implicit research question may be about a *different estimand* (an ITT effect "where the only deviation in protocol is non-adherence," which is "neither intention-to-treat effect nor per-protocol effect"). For the **per-protocol** effect, performance bias *can* arise: as a **biased direct effect** when `O` is affected by received treatment (Fig 2B — per-protocol/as-treated yield a biased direct effect "whether they do or do not adjust for `O`"; adjusting for `O` but not its confounders `U_O` will generally result in selection bias because `O` is a collider), or as **confounding** when `O` confounds the `A → Y` effect (Fig 2C); with time-varying `A` and `O` both can occur simultaneously.
- **Detection bias (Cochrane) → measurement bias.** "[S]ystematic differences between groups in how outcomes are determined" (also observer / ascertainment / assessment bias). Knowledge of assigned strategy influences outcome assessment, so the measured `Y*` depends on both `Y` and `Z` (Fig 3A); the ITT estimate of `Z` on `Y*` is biased for the ITT effect of `Z` on `Y` — "differential" measurement error. Avoided by masking outcome assessors.
- **Attrition bias (Cochrane) → selection bias.** "[S]ystematic differences between groups in withdrawals from a study" — differential loss to follow-up (e.g., drop out) or other forms of exclusion from the analysis. With censoring `C` driven by both `Z` (knowledge of assignment) and `L` (worse prognosis more likely excluded), conditioning on the collider `C` opens the path `Z → C ← L → Y` "even under the null," biasing the ITT estimate (Fig 4A). The per-protocol effect is also subject to attrition bias, directly (if `A` affects `C`, Fig 4B) or indirectly (if `Z` is a common cause of `A` and `C`, Fig 4C). Masking removes the `Z → C` arrow; adjustment for `L` also adjusts for the selection bias.
- **Reporting bias (Cochrane) → nonstructural.** "[S]ystematic differences between reported and unreported findings." Outcome reporting bias may occur because statistically significant estimates are more likely reported, pushing the published average away from the null and biasing meta-analyses and systematic reviews; a similar bias, "stepwise selection," results in inflated estimates for weak effects, sometimes known as **testimation** (estimation after testing) bias. It applies to both ITT and per-protocol effects, is "negligible when treatment has a strong effect on the outcome or the trial size is very large," and — not being a structural bias — "cannot be generally represented using the causal diagrams."

A structural payoff highlighted in the Discussion: some biases that carry *different* Cochrane labels share *one* structure — "Figures 1B and 4A are essentially the same apart from the time and reason for confounding."

## Figures

### Figure 1 (p. 55)
![Figure 1](../source-figures/mansournia-2017-biases-randomized-trials/curated/fig-01-page-2.png)

*Figure 1. Cochrane selection bias.*

*Figure from Mansournia et al. (2017), [original source](https://doi.org/10.1097/EDE.0000000000000564). © its authors or publisher; not covered by this repository's licence.*

### Figure 2 (p. 57)
![Figure 2](../source-figures/mansournia-2017-biases-randomized-trials/curated/fig-02-page-4.png)

*Figure 2. Cochrane performance bias.*

*Figure from Mansournia et al. (2017), [original source](https://doi.org/10.1097/EDE.0000000000000564). © its authors or publisher; not covered by this repository's licence.*

### Figure 3 (p. 58)
![Figure 3](../source-figures/mansournia-2017-biases-randomized-trials/curated/fig-03-page-5.png)

*Figure 3. Cochrane detection bias.*

*Figure from Mansournia et al. (2017), [original source](https://doi.org/10.1097/EDE.0000000000000564). © its authors or publisher; not covered by this repository's licence.*

### Figure 4 (p. 58)
![Figure 4](../source-figures/mansournia-2017-biases-randomized-trials/curated/fig-04-page-5.png)

*Figure 4. Cochrane attrition bias.*

*Figure from Mansournia et al. (2017), [original source](https://doi.org/10.1097/EDE.0000000000000564). © its authors or publisher; not covered by this repository's licence.*

## Limitations
The authors state their scope and simplifications explicitly:

- "Our simplistic graphical presentations of the Cochrane selection, performance, detection, and attrition biases cannot possibly cover all possibilities." In particular, **in trials with time-varying treatments and attrition, Robins's g-methods (g-formula, inverse-probability weighting, g-estimation) are generally needed** to properly adjust for time-varying confounding and selection bias when estimating ITT and per-protocol effects.
- Scope is deliberately restricted to **individually randomized, parallel-group** trials comparing **two time-fixed** treatment strategies (cluster, crossover, and time-varying-strategy trials are out of scope).
- **Reporting bias is nonstructural** and therefore cannot be represented with the causal diagrams that carry the rest of the argument.
- Valid estimation of the **per-protocol effect** under imperfect adherence "generally requires untestable assumptions."

## Connections
- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) (uses) — confounding as a common cause `L → Z`, `L → Y`; the structure behind the confounding half of the Cochrane "Selection bias" row (Fig 1A).
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) (uses) — selection bias as collider-conditioning on `S` / `C`; the structure behind the recruitment (Fig 1B) and attrition (Fig 4A) rows.
- [src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams](src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams.md) (uses) — measurement / detection bias via the mismeasured `Y*` (Fig 3).
- [src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects](src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects.md) (depends-on) — the DAG apparatus (nodes, arrows, d-separation) the whole paper relies on.
- [ip-weighting](../methods/ip-weighting.md) (uses) · [src-hernan-2020-what-if-ch14-g-estimation-of-structural-nested-models](src-hernan-2020-what-if-ch14-g-estimation-of-structural-nested-models.md) (uses) · [src-hernan-2020-what-if-ch16-instrumental-variable-estimation](src-hernan-2020-what-if-ch16-instrumental-variable-estimation.md) (uses) — the g-methods the paper names as generally needed with time-varying treatments and attrition, and the g-estimation and IV methods it says can sometimes estimate some form of per-protocol effect despite unmeasured confounding in the paper's Fig 1C, D.
- [src-hernan-2020-what-if-ch22-target-trial-emulation](src-hernan-2020-what-if-ch22-target-trial-emulation.md) — the ITT-vs-per-protocol distinction carried into observational target-trial emulation; the treatment-assignment vs sustained-adherence contrast is shared.
- [intention-to-treat](../estimands/intention-to-treat.md) · [per-protocol](../estimands/per-protocol.md) — the two co-primary estimands this paper is organised around.
- attrition-bias · adherence — *forward-refs* (⚠ MVI-advisory): the loss-to-follow-up pitfall and the adherence concept that drives the ITT/per-protocol gap.

## Common confusions
- **ITT (TTE) vs Per-protocol (TTE)** (Disambiguation Dictionary) — this is the paper's organising distinction. The **ITT effect** is the effect of *assignment* (`Z`), preserves randomization-style analysis, and is unbiasedly estimable by a simple comparison of assigned groups; the **per-protocol effect** is the effect under *sustained adherence*, whose valid estimation under imperfect adherence generally requires untestable assumptions; with time-varying treatments and attrition, g-methods are generally needed (g-estimation and IV can sometimes estimate some form of per-protocol effect despite unmeasured confounding in the paper's Fig 1C, D). The decisive consequence here is that **the same Cochrane domain biases the two effects differently** — "performance bias" is *No* for the ITT effect but *Yes* for the per-protocol effect — so risk-of-bias assessment is undefined until the inferential goal is named.
- **Confounding vs Selection bias** (Disambiguation Dictionary) — the Cochrane label "selection bias" maps to **two structurally distinct** epidemiologic mechanisms: **confounding** (a *common cause* `L` of `Z` and `Y` — an open backdoor path, Fig 1A) and **selection bias** (conditioning on a *common effect* / collider `S`, Fig 1B); the same collider structure also underlies Cochrane attrition bias (`C`, Fig 4A). The paper's structural approach helps to keep these separate, since "the term selection bias is used with different meanings by trialists and epidemiologists."

## Quotes
> "This structural approach clarifies that an explicit description of the inferential goal—the intention-to-treat effect or the per-protocol effect—is necessary to assess risk of bias in the estimates." (p. 54)

> "in an intention-to-treat analysis whose goal is to estimate the intention-to-treat effect, performance bias cannot occur. In epidemiologic terms, there is no confounding or selection bias." (p. 57)

> "making the per-protocol effect the target makes it clear that adjustment for pre- and post randomization confounding is needed, which has implications for the design and analysis of RCTs." (p. 59)

> "The per-protocol effect, which is not affected by differential implementation of the treatment strategies being compared, may often be the ultimate target." (p. 59)

## Open Questions
- The authors pose as "an open question ... whether trialists conducting intention-to-treat analyses are really interested in the intention-to-treat effect," suggesting the **per-protocol effect "may often be the ultimate target."** A dedicated per-protocol-estimand page could develop this against the design/analysis implications (adjustment for pre- *and* post-randomization confounding).
- The paper *names* the g-methods (g-formula, IPW, g-estimation) and IV as the machinery for valid per-protocol estimation under time-varying confounding but does not work an estimation example; the estimation detail lives in the linked What If chapters / methods pages.
- "Reporting bias" sits outside the causal-diagram framework (nonstructural) — how to integrate selective-reporting / testimation bias with the structural account is left open.

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

<details>
<summary>Maintenance history</summary>

- 2026-07-03 — [hardening-sweep] W2 Tier-A (ADR-0009, audit-only). 1 CONFIRMED quote-fidelity fix: `## Results` performance-bias external-validity quote — the source (p.57) reads "the intention-to-treat effect from the trial **is not** generalizable or transportable to other settings rather than saying that it is 'biased'"; the wiki had altered the in-quote wording to a "may 'not be generalizable…'" form. Restored the verbatim "is not" (dropped the "may" lead-in). Page stays `ai-verified`; queued stale-reverify. Report `_meta/audit-reports/2026-07-03-hardening-sweep-w2-tierA.md`.

</details>

