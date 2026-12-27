---
title: "Concerning the Consistency Assumption in Causal Inference"
type: source
tags:
  - consistency
  - causal-inference
  - counterfactual
  - SUTVA
  - well-defined-intervention
  - treatment-variation
  - noncompliance
  - stochastic-intervention
  - potential-outcomes
created: 2026-06-06
last_updated: 2026-07-02
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-10
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources:
  - vanderweele2009concerningconsistencyassumption
citation_key: vanderweele2009concerningconsistencyassumption
study_design: methods-paper
doi: 10.1097/EDE.0b013e3181bd5638
paradigm: Rubin
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-07-02, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1097/EDE.0b013e3181bd5638](https://doi.org/10.1097/EDE.0b013e3181bd5638)

# Concerning the Consistency Assumption in Causal Inference

VanderWeele TJ. Concerning the Consistency Assumption in Causal Inference. *Epidemiology*. 2009;20(6):880-883. doi:10.1097/EDE.0b013e3181bd5638

## TL;DR

VanderWeele (2009) extends the notation of Cole and Frangakis (2009) for the consistency assumption in causal inference by introducing treatment-variation indices $`k_x`$ and proposing a two-part decomposition: (C1) treatment-variation irrelevance (potential outcomes are the same regardless of the version of treatment received) and (C2) the ordinary consistency assumption (the observed outcome equals the potential outcome under the treatment actually received). The refinement clarifies that the consistency statement is an assumption (not an axiom or definition), sheds light on its relationship to the exchangeability/ignorability assumption, distinguishes between intervention and choice, and shows how stochastic counterfactuals can relax the treatment-variation irrelevance assumption.

## Background

Cole and Frangakis (2009, *Epidemiology* 20:3-5) introduced notation for the consistency assumption in causal inference, defining $`Y_j(x, k)`$ as the potential outcome for individual $`j`$ if exposure $`X`$ is set to value $`x`$ by means $`k`$. They reformulated the consistency assumption as "$`Y_j^{obs} = Y_j(x, k)`$ if $`x = X_j`$, no matter the value of $`k`$." VanderWeele's brief report responds to this work, raising several additional points about the articulation of the consistency assumption, including: (a) that the range of $`k`$ will generally vary with $`x`$ and should be indexed by treatment variations $`k_x`$ specific to each treatment option; (b) that the consistency statement as ordinarily given is in fact an assumption, not an axiom or definition; (c) that the refinement reveals the relationship between the consistency assumption and the exchangeability/ignorability assumption; and (d) that it illuminates the distinction between intervention and choice.

## Methods

This is a conceptual methods paper (brief report) that extends the Cole-Frangakis notation. The key formal contributions are:

**Notation.** VanderWeele indexes treatment variations by $`k_x`$, which may be different for each treatment option $`x`$. For example, in comparing surgery ($`x = 1`$) and chemotherapy ($`x = 0`$) as cancer treatments, the range of treatment variations for surgery (e.g., which specific hospital, surgeon) differs considerably from the range of treatment variations for chemotherapy (e.g., dose). The set of values $`K_x`$ denotes the range of treatment variations for treatment level $`x`$. In addition to specifying the components of $`k_x`$, one might also wish to specify some set of values $`K_x`$ and require $`Y_j^{obs} = Y_j(x, k_x)`$ when $`x = X_j`$ only for $`k_x \in K_x`$, rather than necessarily requiring this consistency condition for all $`k_x`$.

**Two-condition decomposition.** VanderWeele proposes that the consistency assumption be decomposed into two conditions:

- **(C1) Treatment-variation irrelevance**: $`Y_j(x, k_x) = Y_j(x, k_x')`$ for all $`k_x, k_x' \in K_x`$. This requires that for each $`x`$ the potential outcomes $`Y_j(x, k_x)`$ take the same value irrespective of what means $`k_x`$ is used to set $`X`$ to $`x`$, so long as $`k_x \in K_x`$. If (C1) holds, one can define $`Y_j(x) := Y_j(x, k_x)`$ for any $`k_x \in K_x`$.

- **(C2) Consistency assumption**: for some $`k_x \in K_x`$, $`Y_j^{obs} = Y_j(x, k_x)`$ when $`x = X_j`$. This requires that for some $`k_x`$ the potential outcome $`Y_j(x, k_x)`$ is equal to the observed outcome $`Y_j^{obs}`$ when $`x = X_j`$.

If both (C1) and (C2) hold, then for all $`k_x \in K_x`$, $`Y_j(x, k_x)`$ is equal to the observed outcome $`Y_j^{obs}`$ when $`x = X_j`$ -- the ordinary consistency assumption as commonly stated ($`Y_j^{obs} = Y_j(x)`$ when $`x = X_j`$).

**Notation $`Y_j(x)`$ conceals (C1).** VanderWeele notes that "the very use of the notation $`Y_j(x)`$ conceals assumption (C1)" (p. 881) -- the notation presupposes treatment-variation irrelevance. He draws a parallel to a "similar issue" with interference: the notation $`Y_j(x)`$ is also justified only if the outcome for individual $`j`$ does not depend on the treatments received by other individuals (no-interference). Several authors (Hong & Raudenbush 2006; Sobel 2006; Rosenbaum 2007; Hudgens & Halloran 2008; VanderWeele, in press) have relaxed this by introducing notation $`Y_j(x_j, \mathbf{x}_{-j})`$. The no-interference assumption can then be articulated as $`Y_j(x_j, \mathbf{x}_{-j}) = Y_j(x_j, \mathbf{x}'_{-j})`$ for all $`\mathbf{x}_{-j}, \mathbf{x}'_{-j}`$. Most work in causal inference does not formally introduce this notation; the no-interference assumption is simply implicit in the ordinary use of $`Y_j(x)`$. In the case of the consistency assumption, VanderWeele argues that the notation $`Y_j(x)`$ presupposes (C1); the consistency assumption itself, stated as $`Y_j^{obs} = Y_j(x)`$ when $`x = X_j`$, is then the assumption (C2).

**The consistency assumption and noncompliance.** VanderWeele discusses the issue of specifying the set $`K_x`$ in relation to noncompliance (pp. 881-882). Suppose we are interested in a treatment comparison of "once daily intake of 40 mg of buffered aspirin taken in the morning" versus "no aspirin intake," where "morning" is defined as between 5:30 AM and 11:00 AM. The consistency and treatment-variation irrelevance assumptions would then specify $`K_x`$ as those values of $`k_x`$ indicating the aspirin was taken between 5:30 AM and 11:00 AM, and require that (C1) and (C2) hold for all $`k_x \in K_x`$. A distinction can be drawn between the range of $`k_x`$ for which the potential outcomes $`Y_j(x, k_x)`$ can be defined and the range of $`k_x`$ for which we wish to compare treatments: for a particular treatment comparison, (C1) and (C2) are required only for values of $`k_x \in K_x`$ corresponding to the treatment comparison of interest (p. 882).

Similarly, one can define a compliance set $`J_c`$ such that $`j \in J_c`$ indicates that individual $`j`$ in fact obtained treatment $`X_j`$ in a manner inconsistent with the treatment comparison being made; such individuals could be considered cases of "noncompliance" or "nonadherence" (p. 882). For example, individuals actually taking aspirin at 4:00 PM could be considered noncompliant to the treatment "once daily intake of 40 mg of buffered aspirin taken between 5:30 AM and 11:00 AM." Only individuals who either do not take aspirin (control) or who take aspirin between 5:30 AM and 11:00 AM would be included in $`J_c`$, and the consistency assumption (C2) might then be required to hold only for $`j \in J_c`$ (p. 882).

## Identification

The paper's main contribution is to the identification assumptions themselves. The key identifying assumptions discussed are:

1. **Consistency / treatment-variation irrelevance**: the paper's core subject. The decomposition into (C1) and (C2) clarifies what was previously bundled into a single assumption. VanderWeele argues that when researchers in the past made the consistency assumption, two things were being assumed: first, that the notation $`Y_j(x)`$ was justified (i.e., that some range of potential interventions under consideration to set X to x would all yield the same potential outcomes -- assumption C1); and second, that $`Y_j^{obs} = Y_j(x)`$ when $`x = X_j`$ (assumption C2).

2. **Exchangeability / ignorability**: VanderWeele shows that stating the ignorability assumption -- the independence of the potential outcome $`Y_j(x)`$ and actual treatment $`X_j`$, conditional on some set of confounding variables $`Z`$ -- requires assumption (C1) but does not require assumption (C2). Similarly, assumption (C1), but not (C2), would be required for causal effects of the form $`Y_j(1) - Y_j(0)`$ to be well-defined. Importantly, to state the ignorability assumption or to define causal effects such as $`Y_j(1) - Y_j(0)`$, assumption (C1) must hold for values of $`x`$ other than the observed value $`X_j`$; nothing in the formulation of Cole and Frangakis ensures that $`Y_j(x)`$ is well-defined if $`x \neq X_j`$.

3. **No interference**: implicit in the notation $`Y_j(x)`$ and discussed explicitly via the $`Y_j(x_j, \mathbf{x}_{-j})`$ notation. The paper notes the parallel between (C1) (treatment-variation irrelevance) and the no-interference assumption -- both assert invariance of potential outcomes to "nuisance" variation (treatment version vs. others' treatments).

4. **Distinction between intervention and choice**: VanderWeele argues that (C2), at least in some contexts, can help distinguish between choice and intervention. Many analyses of average causal effects seek to understand the impact of intervening to ensure that all individuals in a population received some particular treatment. Assumption (C2) requires that the outcome $`Y_j^{obs}`$ arising from choosing treatment is in fact equal to the outcome $`Y_j(x)`$ arising from an intervention to ensure treatment. In observational settings, the real meaning of assumption (C2) is that the outcome arising from choosing a treatment, the naturally occurring outcome, is in fact equal to the outcome arising from an intervention to ensure treatment. For example, in the evaluation of a job training program, (C2) requires that the outcome if an individual chose to participate in the program is equal to the outcome if there had been an intervention to ensure participation; resentment arising from compulsion might hinder training, violating (C2). VanderWeele notes that on matters of choice, the econometrics literature on causality (refs 7-9) is "certainly ahead of the literature in epidemiology or statistics."

## Results

This is a purely conceptual paper with no empirical data, simulation results, or quantitative estimates. All contributions are formal/notational.

**Stochastic counterfactuals and violations of (C1).** VanderWeele motivates the stochastic counterfactual extension with a drunk driving example (pp. 882-883): consider the effect on mortality of driving under the influence of alcohol, where $`k_x`$ indicates the time an individual starts driving under the influence and $`x`$ denotes the level of intoxication. If driving begins at 12:01 AM, there might be an oncoming driver at a particular turn, leading to a crash and death; if driving begins at 12:02 AM, the road might be empty and no crash would result. In this case, (C1) will not hold -- $`Y_j(x, k_x) \neq Y_j(x, k_x')`$ for some $`k_x, k_x' \in K_x`$ -- because slight differences in the treatment variation (start time) lead to different outcomes (p. 882). To circumvent this violation of (C1), one might introduce stochastic counterfactuals, allowing $`Y_j^{obs}`$ and $`Y_j(x, k_x)`$ to be random variables for each individual $`j`$. Under various potential interventions, the outcome would follow some random distribution, and (C1) and (C2) could be reformulated as equalities in distribution rather than for single values (p. 882).

The paper also gives a job training example: if there were 3 instructors in a job training program ($`K_1 = \{1, 2, 3\}`$) and each trainee were assigned with probability 1/3 to each, then the stochastic potential outcome $`Y_j(1)`$ would take values $`Y_j(1, k_1 = 1)`$, $`Y_j(1, k_1 = 2)`$, or $`Y_j(1, k_1 = 3)`$, each with probability 1/3 (p. 883). In such cases, the stochastic nature of the potential outcomes effectively circumvents the need for (C1), and the consistency assumption for $`Y_j(1)`$ could then simply be stated as $`Y_j(1) = Y_j`$ when $`X_j = 1`$, with $`Y_j(1)`$ and $`Y_j`$ both conceived of as random variables (p. 883).

<!-- no figures extracted; this source is text-only or figure-extract was skipped -->
## Limitations

The paper is a brief report responding to Cole and Frangakis (2009) and does not present formal limitations. Several implicit caveats can be identified from the text:

- The treatment-variation irrelevance assumption (C1) and the consistency assumption (C2), "like almost all assumptions, are at best approximations; in drawing causal inferences we hope that these are reasonable approximations" (p. 882). The paper does not provide formal methods for testing or assessing the plausibility of (C1) or (C2).
- The paper notes that some aspects of treatment variation (e.g., specific hospital, time of treatment initiation) "may be common to the treatments being compared but generally not all will be" (p. 880), implying that the specification of $`K_x`$ requires domain-specific choices about which treatment variations to include.
- The stochastic counterfactual extension (allowing $`Y_j^{obs}`$ and $`Y_j(x, k_x)`$ to be random variables for each individual $`j`$) is described as a way to "help make these assumptions more reasonable in some contexts" (p. 882), but the formal properties of stochastic counterfactuals are deferred to references 15-18; Taubman et al. (ref 19) separately provide data analysis methods for estimating the effects of such hypothetical stochastic interventions (p. 883).

## Connections

- [src-hernan-2020-what-if-ch1-a-definition-of-causal-effect](src-hernan-2020-what-if-ch1-a-definition-of-causal-effect.md) — What If Ch 1 defines potential outcomes $`Y^a`$ and introduces the consistency assumption ($`Y = Y^a`$ when $`A = a`$); VanderWeele's decomposition into (C1) and (C2) is a refinement of this standard statement.
- [src-hernan-2020-what-if-ch2-randomized-experiments](src-hernan-2020-what-if-ch2-randomized-experiments.md) — What If Ch 2 discusses the three identifying conditions (exchangeability, positivity, consistency) in randomized experiments; VanderWeele shows that stating the exchangeability/ignorability assumption itself presupposes (C1).
- [src-hernan-2020-what-if-ch3-observational-studies](src-hernan-2020-what-if-ch3-observational-studies.md) — What If Ch 3 extends the three identifying conditions to observational studies; the consistency assumption discussed there is the bundled (C1)+(C2) that VanderWeele decomposes.
- [consistency](../assumptions/consistency.md) (assumes) — the consistency assumption, the paper's central subject.
- no-interference (assumes) — no-interference / SUTVA component, discussed explicitly via $`Y_j(x_j, \mathbf{x}_{-j})`$ notation (forward-ref).
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — VanderWeele shows that stating the ignorability assumption requires (C1).
- [positivity](../assumptions/positivity.md) (assumes) — mentioned as required alongside consistency and exchangeability.
- well-defined-intervention — the paper's treatment-variation irrelevance (C1) is closely related to the well-defined-intervention requirement (forward-ref).
- stochastic-intervention — stochastic counterfactuals as a way to relax (C1) (forward-ref).
- [intervention-specification-ambiguity](../syntheses/intervention-specification-ambiguity.md) — this paper directly feeds the intervention-specification-ambiguity synthesis (Group B: papers on the consistency assumption, treatment-version specification, and well-defined interventions).

## Common confusions

- **Identifiability vs Identifying assumption** (Disambiguation Dictionary) — the paper's central contribution is to show that the consistency statement is an identifying *assumption* (a specific assumption that supplements the data to achieve identification), not an axiom or definition. VanderWeele explicitly states: "we can better understand how the consistency statement, as ordinarily articulated, is an assumption, and not an axiom or definition" (p. 880). The identifiability of the causal effect depends on this assumption jointly with exchangeability and positivity.
- **Estimand vs Estimator vs Estimate** (Disambiguation Dictionary) — the paper distinguishes between the causal estimand (e.g., $`E[Y|X=1] - E[Y(0)|X=1]`$), which requires (C1) for well-definedness, and the observed data quantities, which require (C2) to link potential outcomes to observations. The paper touches on the estimand-vs-observed-data distinction (p. 881) but does not explicitly discuss estimators or estimates in its formalism.
- **Identification vs Estimation** (Disambiguation Dictionary) — the paper operates entirely at the identification level (what assumptions are needed for the causal effect to be a well-defined function of the observed-data distribution), not at the estimation level. The stochastic counterfactual extension relaxes an identification-level assumption, not an estimation procedure.

## Quotes

> "I would argue that when researchers in the past made the consistency assumption, 2 things were being assumed. First, it was assumed that the notation $`Y_j(x)`$ was justified ie, that some range of potential interventions under consideration to set X to x would all yield the same potential outcomes." (pp. 880-881)

> "The very use of the notation $`Y_j(x)`$ conceals assumption (C1). A similar issue arises in discussions of interference." (p. 881)

> "I would argue that in a number of observational settings this is the real meaning of assumption (C2). In some contexts, (C1) may hold without (C2); similarly, in other contexts, it is also possible that (C2) would hold without (C1)." (p. 881)

> "I propose that (C1) be referred to as the assumption of treatment-variation irrelevance (implying for all practical purposes \"no multiple-versions-of-treatment\") and that if assumption (C1) holds, then (C2) be referred to as the consistency assumption." (p. 881)

> "The treatment-variation irrelevance assumption and the consistency assumption, like almost all assumptions, are at best approximations; in drawing causal inferences we hope that these are reasonable approximations. Perhaps one further extension will help make these assumptions more reasonable in some contexts." (p. 882)

> "On matters of choice, the econometrics literature on causality [...] is certainly ahead of the literature in epidemiology or statistics. However, this may well be due to the fact that exposure to particulate matter, for instance, is not chosen in the same way or with the same intentionality as a job training program." (p. 881)

## Open Questions

- How does VanderWeele's (C1)/(C2) decomposition relate to Hernán and Robins' later treatment in What If (2020), which decomposes SUTVA into consistency + no interference but does not separately name "treatment-variation irrelevance"? Are these the same decomposition under different names, or do they differ in scope?
- The paper notes that (C2) can distinguish between intervention and choice -- does this connect to the "well-defined intervention" debates (Hernán 2016; Schwartz et al. 2016) about whether body mass index, race, or other non-manipulable attributes can have causal effects?
- The stochastic counterfactual extension (allowing potential outcomes to be random variables) is mentioned briefly. How does this relate to the subsequent literature on stochastic interventions (Diaz & van der Laan 2012; Haneuse & Rotnitzky 2013)?
- VanderWeele states that (C1) can hold without (C2) and vice versa. What are concrete, well-known empirical examples where one holds but not the other?
- The paper does not discuss time-varying treatments; how does the (C1)/(C2) decomposition extend to longitudinal settings where treatment is administered at multiple time points?

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 9 fixes applied: Q1 restored verbatim quote ending on consistency-assumption decomposition (critical); Q2 corrected page locator pp. 880-881 (subsumed by Q1); Q3 restored double quotes around nested phrase in blockquote; Q4 added ellipsis bracket for dropped superscript refs; Q5 restored "under the influence" qualifier in drunk-driving example (major); Q6 corrected overstated three-object-distinction claim; Q8 removed spurious double-"are" in limitations blockquote; NEW-1 corrected paraphrase in Identification section to match source phrasing; NEW-2 restored "hypothetical" qualifier for stochastic interventions. status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-10 — Residual fix from confirming re-audit: CF-1 corrected modal verb in Quote 3 blockquote ("could hold" -> "would hold", verbatim per PDF p. 881). audited_on/audited_by refreshed.

</details>
