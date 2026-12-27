---
title: "Causal Inference under Multiple Versions of Treatment"
type: source
tags:
  - consistency
  - multiple-versions-of-treatment
  - SUTVA
  - well-defined-intervention
  - counterfactual
  - causal-inference
  - potential-outcomes
  - treatment-variation-irrelevance
  - confounding
  - identification
created: 2026-06-06
last_updated: 2026-12-26
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-10
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources:
  - vanderweele2013causalinferencemultiple
citation_key: vanderweele2013causalinferencemultiple
study_design: methods-paper
doi: 10.1515/jci-2012-0002
paradigm: hybrid
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-26, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1515/jci-2012-0002](https://doi.org/10.1515/jci-2012-0002)

# Causal Inference under Multiple Versions of Treatment

**VanderWeele TJ, Hernán MA.** *Journal of Causal Inference.* 2013;1(1):1-20. doi:10.1515/jci-2012-0002

## TL;DR

Extends the potential outcomes framework to accommodate violations of the "no-multiple-versions-of-treatment" assumption (a component of Rubin's SUTVA). Introduces expanded notation $`Y_j(a, k^a)`$ where $`k^a`$ indexes the version of treatment $`a`$ received, and provides identification results for version-specific effects, effects of treatment on the treated, and overall treatment effects (Propositions 1-3), for effects defined by setting the version of treatment to a prespecified distribution (Propositions 4-7), and for a treatment variable that is a coarsening of the underlying version (Proposition 8). Distinguishes two broad settings: treatment precedes version (e.g., surgery assigned before surgeon is known) and version precedes treatment (e.g., continuous exposure dichotomized into binary treatment). Shows that under certain conditions, multiple versions can be safely ignored, while in others, failure to adjust for treatment-version confounders (covariates $`W`$ that may cause treatment assignment and/or its version, but affect outcome only through treatment or version) can result in bias.

## Background

The standard potential outcomes framework uses notation $`Y_j(a)`$ to denote the counterfactual outcome for individual $`j`$ under treatment $`a`$. This notation implicitly requires the two major components of Rubin's "Stable Unit Treatment Value Assumption" (SUTVA, Rubin [5, 6]): (i) no interference between units (individual $`j`$'s outcome does not depend on other individuals' treatment assignments), and (ii) no multiple versions of treatment (the potential outcome $`Y_j(a)`$ is well-defined and takes on a single value for each treatment level $`a`$); as Rubin articulates it, (ii) itself includes the consistency assumption (p. 3). If different versions of treatment $`a`$ exist (e.g., different surgeons performing surgery, or different exercise regimens all classified as "exercising at least 30 minutes per day"), the no-multiple-versions-of-treatment assumption may be violated.

Prior approaches to handling multiple versions include: (a) redefining treatment to incorporate the version (e.g., treating each surgeon as a separate treatment level), which restores the no-multiple-versions assumption but may not be possible when version is unobserved, or not desirable when the average effect over versions is what is most relevant to a patient or a policy (pp. 1-3); and (b) using causal diagrams to accommodate multiple versions of treatment (discussed elsewhere [8, 9, 10]). The present paper takes an alternative approach: introducing separate notation for treatment ($`A`$) and version ($`K^a`$), with which causal effects can sometimes be defined and identified even when the version each individual received is not observed (p. 3).

The paper notes that SUTVA, which includes the no-multiple-versions-of-treatment assumption, "is important in the interpretation of causal effects even in randomized trials" (p. 3), not only in observational research.

## Methods

### Notation and framework

The paper extends the Rubin potential outcomes notation following Cole and Frangakis [26] and VanderWeele [27]. Let $`A_j`$ denote the treatment and $`Y_j`$ the outcome for individual $`j = 1, \ldots, N`$. Treatment takes values in set $`\mathcal{A}`$, often $`\{0, 1\}`$. For each treatment level $`a`$, there is a set of possible versions $`\mathcal{K}^a = \{1, \ldots, n^a\}`$. The expanded potential outcome is $`Y_j(a, k^a)`$: the outcome individual $`j`$ would have under treatment $`a`$, version $`k^a`$.

For individuals with $`A_j = a`$, $`K_j^a`$ denotes the version actually received. For individuals with $`A_j \neq a`$, $`K_j^a \in \{0\} \cup \mathcal{K}^a`$ with $`K_j^a = 0`$ by convention. The vector $`\mathbf{K}_j = (K_j^a : a \in \mathcal{A})`$ encodes the version for the actually-received treatment (all other entries are 0).

### Two settings distinguished

The paper considers two broad causal orderings (p. 2, 4):

1. **Treatment precedes version**: an individual is first assigned to treatment $`A = a`$, then receives a specific version $`K^a = k^a`$. Example: a patient is assigned to surgery, then a particular surgeon performs it. In this setting, treatment is well-defined before version is specified, but the potential outcome is not fixed by treatment alone.

2. **Version precedes treatment**: the version precedes the treatment variable used in analysis, as when an underlying continuous or fine-grained variable (the "version") is coarsened. Example: a continuous exposure (minutes of exercise) is dichotomized into "exercised $`\geq 30`$ minutes" vs "exercised $`< 30`$ minutes". Here, the dichotomized $`A`$ is a coarsening of the underlying version $`K`$. In the exercise example there may be ambiguity as to whether treatment precedes version or version precedes treatment; under either conceptualization one obtains the same empirical formula for the overall treatment effect (p. 12).

### Treatment variation irrelevance

The no-multiple-versions-of-treatment assumption is formalized as **treatment variation irrelevance** (eq. [1], p. 4):

```math
Y_j(a, k^a) = Y_j(a, k^{\prime a}) = Y_j(a, \bullet) \text{ for all } j, a, \text{ and } k^a, k^{\prime a} \in \mathcal{K}^a
```

When [1] holds, the consistency assumption simplifies to $`Y_j = Y_j(a, \bullet)`$ when $`A_j = a`$ (eq. [2]). VanderWeele (2009) referred to [1] as "treatment variation irrelevance" (which need not imply the consistency assumption [2]).

When treatment variation irrelevance is violated, the consistency assumption requires specification of both treatment and version (eq. [3], p. 4):

```math
Y_j = Y_j(a, k^a) \text{ when } A_j = a \text{ and } K_j^a = k^a
```

### Covariate partition

The paper partitions covariates (potential confounders) into two sets (p. 5-6, Figure 1):

- **$`C`$**: all other covariates, among them those that may cause both treatment $`A`$ and outcome $`Y`$ (treatment-outcome confounders)
- **$`W`$**: covariates that may be causes of treatment $`A`$ or may be, for one or more treatment levels $`a`$, causes of which version $`K^a`$ is administered, but are not causes of $`Y`$ except through either treatment or the version of treatment (treatment-version confounders)

This partition is central: for certain causal effects (version-specific effects, if data on version are available; the effect on the treated, if there is only one version of the control condition), adjustment for $`W`$ is not needed; for the overall treatment effect in an observational study, adjustment for both $`C`$ and $`W`$ is required (if treatment is randomized, treatment and version have no common causes, p. 8).

### Causal effects defined

The paper defines several causal effects under multiple versions (pp. 4-5):

- **Version-specific average causal effect** (eq. [4]): $`E\{Y(a, k^a)\} - E\{Y(a^*, k^{a^*})\}`$, comparing treatment $`a`$ version $`k^a`$ to treatment $`a^*`$ version $`k^{a^*}`$.

- **Conditional version-specific effect** (eq. [5]): $`E\{Y(a, k^a)|S = s\} - E\{Y(a^*, k^{a^*})|S = s\}`$ for subgroups defined by $`S`$.

- **Effect of treatment on the treated** (eq. [6]): $`E\{Y(a, K^a)|A = a\} - E\{Y(0)|A = a\}`$, where $`K^a`$ is the random version actually received by the treated. Requires only one version of the control condition.

- **Overall treatment effect** (eq. [7]): defined by postulating counterfactual versions $`K_j^{a^*}(a^*)`$ for those not receiving $`a^*`$, then comparing $`E\{Y(a, K^a(a))\} - E\{Y(a^*, K^{a^*}(a^*))\}`$.

### Key propositions (treatment-then-version setting)

Eight propositions provide identification formulas under different assumptions (Proposition 8 is for the reverse order). Propositions 1-7 also require that the potential outcomes they use (for Propositions 3 and 6 also the potential versions) are well-defined for the individuals concerned, and positivity is assumed throughout (p. 6):

**Proposition 1** (p. 6): Under the no-unmeasured-confounding assumption (eq. [8]: $`Y(a, k^a) \perp\!\!\!\perp \{A, \mathbf{K}\} | C`$ for all $`a \in \mathcal{A}, k^a \in \mathcal{K}^a`$) and positivity, the version-specific effect is identified as the difference between two standardized means of the form:
```math
E\{Y(a, k^a)\} = \sum_c E(Y | A = a, K^a = k^a, C = c) \, pr(c)
```
Adjustment for treatment-version confounders $`W`$ is not needed for this effect. The proof is "completely isomorphic to the proofs often used for the identification of counterfactuals for controlled direct effects" (p. 7).

**Proposition 2** (p. 7): If there is only one version of the control condition ($`\mathcal{K}^0 = \{1\}`$) and $`Y(0) \perp\!\!\!\perp \{A, K^0\} | C`$, then the effect of treatment on the treated is identified without needing $`W`$:
```math
E\{Y(a, K^a)|A = a\} - E\{Y(0)|A = a\} = E(Y|A = a) - \sum_c E(Y|A = 0, C = c) \, pr(c|A = a)
```

**Proposition 3** (p. 8): Under the assumption $`Y(a) \perp\!\!\!\perp A | \{C, W\}`$ for all $`a`$ (eq. [9]), the overall treatment effect is identified, but adjustment for both $`C`$ and $`W`$ is required:
```math
E\{Y(a)\} = \sum_{c,w} E(Y|A = a, C = c, W = w) \, pr(c, w)
```
Failure to control for $`W`$ can bias the overall treatment effect estimate.

**Propositions 4-7** (pp. 9-11): Define and identify effects of setting the version of treatment to various prespecified distributions (representative regimes, threshold interventions, health-disparities quantities). Propositions 4, 5, and 7 draw on assumption [8] alone; Proposition 6 additionally requires assumption [10] ($`K^a(a) \perp\!\!\!\perp A | \{C, W\}`$ for all $`a`$).

### Version-precedes-treatment setting (Section 5)

**Proposition 8** (p. 12): When treatment $`A`$ is a coarsening of an underlying version variable $`K`$ (e.g., dichotomizing continuous exercise into $`\geq 30`$ vs $`< 30`$ minutes), $`Y(k) \perp\!\!\!\perp K | L`$, and consistency holds for $`K`$ ($`Y(k) = Y`$ when $`K = k`$), the ordinary estimator adjusting for $`L`$ can be interpreted as comparing two randomized interventions, one drawing $`K`$ from the distribution of those with $`A = a`$ and the other from those with $`A = a^*`$, within strata of $`L`$.

### Appendix results (time-dependent confounding)

Propositions 9-11 (Appendix, pp. 17-19) extend the main results to settings where a time-dependent confounder $`Q`$ (an effect of treatment $`A`$) may affect both version $`\mathbf{K}`$ and outcome $`Y`$. Under sequential exchangeability assumptions (eqs. [A1]-[A2]), version-specific effects remain identified but data on both $`K^a`$ and $`Q`$ are needed; Proposition 11 also requires assumption [10]. The overall effect is still identified under [9] without data on version (p. 18).

## Identification

The paper relies on the following identifying assumptions (explicitly stated):

- **No unmeasured confounding / exchangeability** (eq. [8], p. 6): $`Y(a, k^a) \perp\!\!\!\perp \{A, \mathbf{K}\} | C`$ for all $`a \in \mathcal{A}, k^a \in \mathcal{K}^a`$. This is the joint exchangeability of treatment and version given confounders $`C`$. The paper notes this would hold if treatment $`A`$ were randomized (or randomized conditional on $`C`$) and if, conditional on $`A = a`$ (or on $`A = a`$ and $`C = c`$), version $`K^a`$ were also randomized (p. 6). With well-defined potential outcomes and positivity it is sufficient for version-specific effects (Propositions 1, 4) and, if there is only one version of the control condition, for the effect on the treated (Proposition 2), which needs only the weaker condition $`Y(0) \perp\!\!\!\perp \{A, K^0\} | C`$ (p. 7).

- **Exchangeability for overall effects** (eq. [9], p. 8): $`Y(a) \perp\!\!\!\perp A | \{C, W\}`$ for all $`a`$. This requires conditioning on both treatment-outcome confounders ($`C`$) and treatment-version confounders ($`W`$). Sufficient for the overall treatment effect (Proposition 3).

- **Version exchangeability** (eq. [10], p. 9): $`K^a(a) \perp\!\!\!\perp A | \{C, W\}`$ for all $`a`$. Required additionally for Proposition 6 (random-version effect drawing on the distribution of those with A = a* had they received A = a); Propositions 5 and 7 use assumption [8] alone.

- **Positivity**: $`0 < P(A = a, K^a = k^a | C = c) < 1`$ for all $`a`$, $`k^a`$, and $`c`$ (p. 6). For Proposition 3, positivity extends to $`\{C, W\}`$: $`0 < P(A = a | C = c, W = w) < 1`$ (p. 8).

- **Consistency** (eq. [3], p. 4): $`Y_j = Y_j(a, k^a)`$ when $`A_j = a`$ and $`K_j^a = k^a`$. This is the expanded version of consistency that allows for multiple treatment versions.

- **Sequential exchangeability** (Appendix, eqs. [A1]-[A2], p. 17): For time-dependent confounding settings, $`Y(a, k^a) \perp\!\!\!\perp A | C`$ and $`Y(a, k^a) \perp\!\!\!\perp \mathbf{K} | (C, A, Q)`$ replace the joint assumption [8].

The paper explicitly notes that the traditional notation $`Y_j(a)`$ conceals both the no-interference and the no-multiple-versions-of-treatment assumptions (p. 14): "such notation is in general only justified under the assumptions of no-interference and no-multiple-versions-of-treatment."

## Results

This is a theoretical methods paper. The main results are the 8 propositions (text) and 3 appendix propositions (Propositions 9-11), with formal proofs in the Appendix (pp. 14-19).

### Numerical illustration (Appendix, pp. 16-17)

The paper provides a worked numerical example of treatment-version confounding:

| Quantity | Value | Source location |
|---|---|---|
| Treatment | $`A = 1`$ (surgery) vs $`A = 0`$ (no surgery) | p. 16 |
| Versions of surgery | Surgeon 1 ($`k^1 = 1`$) and Surgeon 2 ($`k^1 = 2`$) | p. 16 |
| Versions of control | Single version ($`\mathcal{K}^0 = \{1\}`$) | p. 16 |
| Treatment-version confounder $`W`$ | Binary ($`W = 0`$, $`W = 1`$), two health plans | p. 16 |
| $`P(W = 1)`$ | 0.5 | p. 16 |
| $`P(A = 1 \mid W = 0)`$ | 0.2 | p. 16 |
| $`P(A = 1 \mid W = 1)`$ | 0.6 | p. 16 |
| $`P(W = 1 \mid A = 1)`$ | 3/4 | p. 16 (by Bayes' theorem) |
| $`P(W = 1 \mid A = 0)`$ | 1/3 | p. 16 (by Bayes' theorem) |
| $`P(K^1 = 1 \mid A = 1, W = w)`$ | $`(420 + 300W)/1000`$ | p. 16 |
| $`P(Y = 1 \mid A = 0, W = w)`$ | 1/2 | p. 16 |
| $`P(Y = 1 \mid A = 1, K^1 = k^1, W = w)`$ | $`1/2 + k^1/5`$ | p. 16 |
| Proportion with $`K^1 = 1`$ (population-wide surgery) | 0.57 | p. 16 |
| Proportion with $`K^1 = 2`$ (population-wide surgery) | 0.43 | p. 16 |
| $`P(Y = 1 \mid \text{everyone given surgery})`$ | 0.786 | p. 16 |
| $`P(Y = 1 \mid \text{everyone given no surgery})`$ | 0.5 | p. 16 |
| True overall average causal effect of surgery | $`0.786 - 0.5 = 0.286`$ | p. 16 |
| Biased estimate (not controlling for $`W`$) | 0.271 | p. 17 |
| Correct estimate (controlling for $`W`$) | 0.286 | p. 17 |

The example demonstrates that ignoring the treatment-version confounder $`W`$ produces a biased estimate of the overall treatment effect (0.271 vs true 0.286), even though $`W`$ has no direct effect on $`Y`$ except through treatment and version.

### Empirical illustration (Section 6, p. 13)

The paper illustrates the version-precedes-treatment setting with the Chicago Health, Aging, and Social Relations Study. The estimate can be read as a comparison of two randomized interventions only "under the strong assumption of no unmeasured confounding, which may not be realistic here" (p. 13):

| Quantity | Value | Source location |
|---|---|---|
| Study | Chicago Health, Aging, and Social Relations Study | p. 13 |
| Sample size | 229 older adults | p. 13 |
| Loneliness measure | UCLA-R scale (range 20-80) | p. 13 |
| Depressive symptoms measure | CES-D scale (range 0-60) | p. 13 |
| Dichotomization threshold | Loneliness $`> 35`$ (median) at follow-up 1 | p. 13 |
| Outcome | Depressive symptoms at follow-up 2 | p. 13 |
| Effect estimate (regression coefficient) | 2.44 (95% CI: 0.03, 4.85) | p. 13 |
| Covariates adjusted | Age, gender, ethnicity, marital status, education, psychiatric conditions, psychiatric medications, baseline loneliness, baseline depressive symptoms | p. 13 |

## Figures

Two figures were extracted from the source PDF via `extract-figures.py` (Docling 2.94.0): the main-text causal diagram (Figure 1) and the Appendix Figure. Docling's caption auto-matcher returned null for the Appendix Figure (its label regex requires a digit after "Figure", which "Appendix Figure" lacks), so `manifest.json` records that caption as null wrapper ground truth; the verbatim title below was hand-transcribed from the PDF text layer. Both images were visually verified against their captions.

### Figure 1 (PDF p. 6)
![Figure 1](../source-figures/vanderweele-2013-causal-inference-under-multiple-versions-of-treatment/raw/fig-01-page-6.png)

*Figure 1 Causal diagram illustrating relationships between treatment A, version K, outcome Y, and confounding variables C and W. Source: VanderWeele & Hernán (2013), Journal of Causal Inference.*

*Figure from VanderWeele and Hernan (2013), [original source](https://doi.org/10.1515/jci-2012-0002). © its authors or publisher; not covered by this repository's licence.*

### Appendix Figure (PDF p. 17)
![Appendix Figure](../source-figures/vanderweele-2013-causal-inference-under-multiple-versions-of-treatment/raw/fig-02-page-17.png)

*Appendix Figure. Time-dependent confounding in which an effect, Q, of treatment A, may affect both version K and outcome Y. Source: VanderWeele & Hernán (2013), Journal of Causal Inference.*

*Figure from VanderWeele and Hernan (2013), [original source](https://doi.org/10.1515/jci-2012-0002). © its authors or publisher; not covered by this repository's licence.*

## Limitations

The paper's stated limitations and caveats (paraphrased from Section 5, the Discussion and the Appendix, pp. 12-14, 18; individual source pages noted per item):

1. **In clinical trials, multiple versions generally cannot be eliminated entirely.** "In clinical trials, guidelines are often given to reduce the number or relevance of versions but it is generally not possible to eliminate this problem entirely" (p. 13).

2. **Ambiguous causal statements under multiple versions.** In the version-then-treatment setting, even with adequate confounding control, "the interpretation of the effect estimates are, as noted above, considerably more subtle than is the case with only a single version of treatment" (p. 14). Statements like "treatment is on average better than control" are always relative to "the current policies for assigning versions" (p. 13).

3. **Confounding control may be hard to assess when version precedes treatment.** "[I]f we do not know what the underlying version of treatment $`K`$ is, it may be difficult to assess whether we have indeed controlled for all relevant confounders" (p. 12).

4. **Interventions may not be implementable (same setting).** "[E]ven if we can potentially interpret the effect of treatment in this manner, an intervention corresponding to the treatment effect we are supposedly estimating will often not be possible to realistically implement in practice" (p. 12).

5. **Point treatment only.** The paper assumes point treatment throughout the article and the Appendix. "If treatment is time-varying, then the version of treatment may serve as a confounder for the effect of subsequent treatment and data would then be needed on the version of treatment for the purposes of confounding control. The development of a formal analytic framework for this setting is left to future research" (p. 18).

6. **No-unmeasured-confounding assumption remains** (implicit observation, not explicitly listed as a limitation in the Discussion). All identification results throughout the paper condition on untestable conditional independence assumptions (exchangeability/no-unmeasured-confounding).

## Connections

- Assumption addressed: [consistency](../assumptions/consistency.md) (the paper considers causal inference under violations of the no-multiple-versions-of-treatment assumption, and states consistency assumptions for that setting)
- SUTVA decomposition: the paper decomposes SUTVA into no-interference and no-multiple-versions-of-treatment, compare [src-hernan-2020-what-if-ch1-a-definition-of-causal-effect](src-hernan-2020-what-if-ch1-a-definition-of-causal-effect.md) (no interference) and [src-hernan-2020-what-if-ch3-observational-studies](src-hernan-2020-what-if-ch3-observational-studies.md) (consistency)
- Synthesis: [intervention-specification-ambiguity](../syntheses/intervention-specification-ambiguity.md) (depends-on) (this paper is one of its sources: foundational theory for well-defined interventions and consistency)
- Related concept: well-defined-intervention (the paper formalizes causal effects of a treatment that has multiple versions)
- Confounding partition: [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (the paper uses exchangeability/no-unmeasured-confounding assumptions throughout)
- Positivity: [positivity](../assumptions/positivity.md)
- Direct/indirect effects analogy (Proposition 1): mediation-analysis (proof is "completely isomorphic to the proofs often used for the identification of counterfactuals for controlled direct effects", p. 7)
- Direct/indirect effects analogy (Propositions 5, 6): mediation-analysis (analytic formulas "bear resemblances to those for so-called 'natural direct and indirect effects'" when these are identified; the effects are "much closer to those defined in the direct effects literature by stochastic interventions on the mediator", p. 10)
- Related source: [src-hernan-2020-what-if-ch5-interaction](src-hernan-2020-what-if-ch5-interaction.md) (effect modification vs interaction; this wiki's own link, not made in the paper)
- Partial compliance connection: Jin and Rubin [32] principal stratification approach discussed as an alternative when the effect of different compliance levels is of interest and it is not possible to control for confounders of the version/compliance-outcome relationship (p. 7)

## Common confusions

Per CLAUDE.md Disambiguation Dictionary (Tier 1 Q4 mandatory):

- **Estimand vs Estimator vs Estimate** -- This paper makes the distinction especially sharp: the *estimand* changes depending on whether one targets a version-specific effect (eq. [4]), the overall treatment effect (eq. [7]), or the effect on the treated (eq. [6]). Under multiple versions of treatment, the ordinary *estimator* (outcome differences standardized by confounders) can be interpreted as a causal effect, but only under the correct assumptions and adjustment set. "[M]ultiple versions of treatment still renders ambiguous statements such as 'treatment is on average better than control' since these statements will always be with reference to the current policies for assigning versions" (p. 13).

- **Identification vs Estimation** -- The paper's main results are at the identification level: Propositions 1-8 establish when causal effects are functions of the observed-data distribution under stated assumptions. The numerical example (pp. 16-17) then shows, with given probabilities, that failing to adjust for $`W`$ biases the contrast for an identified *estimand*.

- **Conditional exchangeability (Hernán-Robins) vs No unmeasured confounding (Rubin)** -- The paper uses both terms interchangeably: "no unmeasured confounding assumptions (also sometimes referred to as 'exchangeability' or 'ignorability' assumptions)" (p. 6). Assumption [8] is the joint exchangeability of treatment and version given $`C`$; assumption [9] is the standard exchangeability of treatment given $`\{C, W\}`$.

- **Identifiability vs Identifying assumption** -- The paper distinguishes what is identifiable from which assumptions do the identifying work. The partition of confounders into $`C`$ and $`W`$ determines which identification assumptions are used for which effects: version-specific effects are identified under assumption [8] (joint exchangeability given $`C`$ alone), overall effects under assumption [9] (exchangeability given $`\{C, W\}`$). The identifying assumptions thus differ by target estimand.

## Quotes

> "In this article, we discuss causal inference when there are multiple versions of treatment. The potential outcomes framework, as articulated by Rubin, makes an assumption of no multiple versions of treatment, and here we discuss an extension of this potential outcomes framework to accommodate causal inference under violations of this assumption." (p. 1, Abstract)

> "The assumption of "no multiple versions of treatment" and SUTVA generally are relevant both to experimental and non-experimental studies. Although SUTVA is often only explicitly noted in non-experimental observational research, the assumption is important in the interpretation of causal effects even in randomized trials." (p. 3)

> "For the purposes of identification, we draw a distinction between confounders of the treatment-outcome relationship and the treatment-version relationship." (p. 2)

> "We show that if data are available on version and one is simply interested in causal effects comparing one version to another, then adjustment does not need to be made for treatment-version confounders in the estimation of such causal effects (Proposition 1)." (p. 2)

> "However, under multiple versions of treatment, to estimate overall causal effects for a population, adjustment needs to be made both for treatment-version confounders and for treatment-outcome confounders (Proposition 3), and failure to control for treatment-version confounders can result in bias." (p. 2)

> "First, both the no-interference assumption and the no-multiple-versions-of-treatment assumption are concealed by the notation $`Y_j(a)`$; these two assumptions are often not stated explicitly, but are implicitly assumed to hold when using potential outcomes notation such as $`Y_j(a)`$; such notation is in general only justified under the assumptions of no-interference and no-multiple-versions-of-treatment." (p. 14)

## Open Questions

1. How do the results extend to time-varying treatments where version of treatment at one time point may confound the effect of subsequent treatment? The paper acknowledges this gap: "The development of a formal analytic framework for this setting is left to future research" (p. 18).

2. What is the practical relationship between the treatment-version confounding framework here and the compound treatment / compound intervention framework in Hernán and VanderWeele (2011, Epidemiology) [10] and Petersen (2011, Epidemiology) [8]? The paper notes that further discussion of the DAG-based approach "is given elsewhere" but does not formally compare identification results.

3. When treatment variation irrelevance (eq. [1]) holds for some outcomes but not others (acknowledged on p. 4), what are the implications for multi-outcome studies? The paper notes this possibility but does not develop it.

4. Can sensitivity analysis techniques for unmeasured treatment-version confounding be developed, analogous to VanderWeele and Arah's bias formulas [35] for unmeasured treatment-outcome confounding? The paper suggests this is possible (p. 7, citing [33, 34]) but does not pursue it.

5. How does the partial compliance interpretation (Proposition 1 under the compliance framing, p. 7) relate to principal stratification (Jin and Rubin [32]) when the exchangeability assumption [8] is too strong?

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-06 — [figures-backfill]: Extracted 2 figures from the source PDF via `extract-figures.py` (Docling 2.94.0) into `source-figures/vanderweele-2013-causal-inference-under-multiple-versions-of-treatment/`; added the `## Figures` section + `figures_manifest:`. Figure 1 (main-text causal diagram) auto-captioned at Tier 1; the Appendix Figure caption returned null (Docling's label regex requires a digit after "Figure", which "Appendix Figure" lacks), so `manifest.json` is preserved as wrapper ground truth and the verbatim title was hand-transcribed from the PDF text layer. Both images were visually verified against their captions. Content augmentation only — `status` stays `audit-passed` (`audit_scope`/`audited_on`/`audited_by` preserved); `last_updated` already 2026-06-06.
- 2026-06-09 — [fidelity-fix]: Figure 1 caption label — removed a spurious period; the source reads `Figure 1 Causal diagram…` with no punctuation after the figure number (confirmed via pdftotext + PyMuPDF). Content augmentation; `status` stays `audit-passed`; `last_updated` → 2026-06-09.
- 2026-06-10 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 7 fixes applied: manifest attribution corrected to include co-author Hernan (VDW-D7-01, VDW-D7-02); Quotes section single quotes restored to source double quotes (VDW-D2-01); Background section corrected from 'compound treatments' to source wording and restored omitted reference [9] (VDW-D3-01); Identification section corrected assumption [10] scope from Propositions 5-7 to Proposition 6 only (VDW-D3-02); Connections section replaced abstract summary with source-faithful two-part condition for Jin-Rubin alternative (VDW-D6-01); Limitations section corrected 'main text' to 'article and the Appendix' (VDW-D3-03). Confirming re-audit: all 7 fixes confirmed applied, no deviations found; residual fixes + log consolidation in confirming round. status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-12 — Cross-model check-triage-fix gate (`/cross-verify`, v2.4 `audit-passed → ai-verified`; verifier codex(gpt-5.5), 86k extract → 2 chunks). 1 quote-fidelity error caught + fixed: a `## Quotes` blockquote (p.14) had truncated the source sentence at "potential outcomes notation such as $`Y_j(a)`$." — dropping the substantive concluding clause "such notation is in general only justified under the assumptions of no-interference and no-multiple-versions-of-treatment" and replacing the source's semicolon with a period; restored the full source sentence. Round 2 (chunk2 re-run): VERDICT=CLEAN, fix held; 0 confirmed → converged → promoted ai-verified. Author-citation "VanderWeele TJ, Hernan MA" resolved-in-favour (standard Vancouver abbreviation). Report: `_meta/audit-reports/2026-06-12-xmodel-vanderweele-2013-multiple-versions-of-treatment.md`. Verification ladder: cross-model gate.
- 2026-06-21 — [hardening-sweep] (full-80 batch6, audit-only — status stays ai-verified): seven page-locator fidelity fixes (3 logical loci), each independently re-verified against the source extract by the main agent after a blind audit subagent surfaced them. (1) §Results Numerical illustration — the true-value block (proportions 0.57/0.43; P(Y=1|surgery)=0.786; P(Y=1|no surgery)=0.5; true ACE 0.286) is computed entirely on journal p.16 (above the p.17 running header at the extract boundary), so 5 table-cell locators corrected: "p. 17" → "p. 16" (×3) and "p. 16-17" → "p. 16" (×2). The biased/correct-estimate rows (0.271, 0.286) correctly remain p.17, and the section header "pp. 16-17" is correct (the illustration spans both pages). (2) §Connections (Props 5,6 direct-effects analogy) — both quoted passages ("bear resemblances…" and "much closer…by stochastic interventions on the mediator") sit on p.10 (between the p.10 and p.11 running headers), so "pp. 10-11" → "p. 10". (3) §Limitations header — source scope corrected from "the Discussion, pp. 13-14" to "the Discussion and Appendix, pp. 12-14, 18" (items 3-4 cite p.12, item 5 the Appendix p.18; the per-item inline cites were already correct). All page-locator class (a documented Codex/GPT cross-verify blind spot). Beyond-cosmetic → appended to cross-verify-queue (stale-reverify). `last_updated` deliberately unchanged per the audit-only red-line. (Considered, no-fix: Open Question #4's analogy to "VanderWeele & Arah's bias formulas [35]" is the wiki author's own editorial forward-reference in an Open Question, not a transcription of the source — the paper's own p.7 cite of [33,34] is correctly stated.)

</details>
