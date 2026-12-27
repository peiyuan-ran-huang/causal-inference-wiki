---
title: "Specification of estimands for complex disease processes using multistate models and utility functions"
type: source
tags: [estimands, multistate, survival, RCT, censoring, noninferiority]
created: 2026-11-24
last_updated: 2026-12-27
status: draft
sources: [buhler2025specificationestimandscomplex]
citation_key: buhler2025specificationestimandscomplex
doi: 10.1002/sim.70269
pmid: "41085252"
study_design: methods-paper
drafted_by: codex(unreported)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1002/sim.70269](https://doi.org/10.1002/sim.70269) · [PubMed 41085252](https://pubmed.ncbi.nlm.nih.gov/41085252/)

# Specification of estimands for complex disease processes using multistate models and utility functions

## TL;DR

Bühler, Cook and Lawless specify a treatment-arm contrast in mean cumulative utility over a fixed horizon. It weights the time participants spend in each disease state by a prespecified utility. The authors estimate state occupancy with Aalen–Johansen and use the infinitesimal jackknife for uncertainty, illustrating the method with simulated illness–death processes and a reanalysis of the PREPAReS platelet trial.

## Background

Participants in a clinical trial may experience several types of nonfatal, recurrent or terminal events, and the relative importance of those events may differ. The authors use multistate models to describe the ensuing trajectories and compare ways to turn those trajectories into a trial endpoint. A time-to-first-event composite counts components equally when defining the first event (§§1–2).

## Methods

- **Rank-based estimands (§2).** The win ratio compares pairwise win and loss probabilities under a rule for ordering paths. Desirability of outcome ranking (DOOR) defines score categories and compares their distributions across arms. Restricted mean time in favor of treatment (RMT-IF) compares time spent with one member of a cross-arm pair in a more favorable state than the other, using the ordering of the states.
- **Utility-based estimand (§3.1, Eqs. 3.1–3.4).** Let $`Z(t)`$ be the state at time $`t`$, $`𝒮`$ the state space and $`S_k(τ)=∫_0^τ I(Z(t)=k) dt`$ the time spent in state $`k`$ through horizon $`τ`$. For time-invariant utilities $`u_k`$, individual cumulative utility is $`U(τ)=∑_{k∈𝒮} u_kS_k(τ)`$. With $`p_k(t| x)=P(Z(t)=k| X=x)`$ and $`X=1`$ for the experimental arm, the estimand is

```math
θ_U(τ)=μ(τ| X=1)-μ(τ| X=0)
=∑_{k∈𝒮}u_k∫_0^τ [p_k(t| 1)-p_k(t| 0)] dt.
```

The cumulative utility uses the time unit of the study when utilities are unitless.
- **Estimation and inference (§3.2 and Appendix A).** Integrate the arm-specific Aalen–Johansen state occupancy estimates and take their utility-weighted arm difference. The infinitesimal jackknife (IJK) propagates subject-level influence values through integration and weighting, including covariance across states. The superiority example tests $`H_0:θ_U(τ)≤ 0`$ against $`H_1:θ_U(τ)>0`$. Supplement §§S2–S3 work through the variance recursion and illustrate the use of influence values from R's survival package.
- **Simulation (§3.3 and Supplement §S4).** Data came from a three-state illness–death process under homogeneous Markov or gamma-frailty mixed-Markov specifications, with $`n=100`$, $`250`$ or $`1000`$. The process is Markov conditional on the frailty in the mixed model and history-dependent marginally. States have utilities $`1`$, $`0.5`$ and $`0`$. Tables 1–4 report bias, empirical and estimated standard errors, one-sided interval coverage and rejection rates across $`10 000`$ runs per setting.
- **PREPAReS reanalysis (§4).** The source reports 127 participants randomized at Canadian sites and 16 exclusions for bleeding at randomization. The analysis used 52 standard-platelet recipients and 59 pathogen-reduced platelet recipients. The model distinguishes no or grade 1 bleeding, grade 2 bleeding, grades 3–4 bleeding and death. With a 42-day horizon, the authors compare means for different ordered utility scores and illustrate a non-inferiority margin of 8 utility-weighted days. They base the margin on 20% of an anticipated control mean of 40.

## Identification

The authors state that the Aalen–Johansen occupancy estimators are consistent for Markov and non-Markov processes provided censoring is only state-dependent (§3.1). This is a condition for recovering the arm-specific occupancy distributions. In the PREPAReS reanalysis, the authors assume participants who recovered from thrombocytopenia occupied state 0 for the remainder of follow-up. They censor other early withdrawals (§4, p. 11). Death is the absorbing state and has utility zero in that analysis. These choices determine which trajectories contribute to the 42-day utility outcome.

## Results

- **Simulation (§3.3.2, Tables 1–4).** Empirical type I error was compatible with the nominal 5% level in most settings. The authors report some inflation with small samples and high censoring, illustrated by $`n=100`$ with a censoring probability of $`0.4`$ in Table 1. For $`n=100`$ and frailty variance $`0.8`$, the authors report that average estimated standard errors were smaller than the empirical standard errors (Table 4). Power increased with the treatment effect and sample size, and declined with censoring for fixed effect and sample size.
- **Trial example (§4, Table 5).** With $`(u_0,u_1,u_2,u_3)=(1,0.7,0.3,0)`$, the standard arm mean was 39.280 (IJK SE 0.996) and the pathogen-reduced arm mean was 38.822 (IJK SE 1.182). The arm difference was −0.458 (IJK SE 1.545). Table 5 gives the one-sided 95% CI as [−3.000,42]. Its lower limit exceeded −8, the authors' illustrative non-inferiority boundary.
- **Appendix B.** Table B1 gives the restricted mean time in each state for each arm. The paper reports low mortality in both arms and small differences in the restricted mean times. The occupancy and transition plots help relate those state-level results to the overall utility contrast.

**Table 5 (p. 15).** Arm means, IJK standard errors and 95% intervals at 42 days, as printed. PR denotes pathogen-reduced platelets.

| $`u_2`$ | $`u_1`$ | Standard mean | Standard SE | PR mean | PR SE | PR minus standard | Contrast SE | 95% CI |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.1 | 0.9 | 39.787 | 0.993 | 39.189 | 1.236 | −0.598 | 1.586 | [−3.206,42] |
| 0.1 | 0.7 | 39.265 | 1.002 | 38.696 | 1.228 | −0.569 | 1.585 | [−3.177,42] |
| 0.1 | 0.5 | 38.743 | 1.023 | 38.203 | 1.227 | −0.540 | 1.598 | [−3.168,42] |
| 0.1 | 0.2 | 37.959 | 1.072 | 37.463 | 1.239 | −0.496 | 1.638 | [−3.191,42] |
| 0.3 | 0.9 | 39.802 | 0.986 | 39.315 | 1.190 | −0.487 | 1.545 | [−3.029,42] |
| 0.3 | 0.7 | 39.280 | 0.996 | 38.822 | 1.182 | −0.458 | 1.545 | [−3.000,42] |
| 0.3 | 0.5 | 38.758 | 1.016 | 38.329 | 1.181 | −0.429 | 1.558 | [−2.992,42] |
| 0.3 | 0.4 | 38.766 | 1.013 | 38.392 | 1.162 | −0.374 | 1.541 | [−2.909,42] |

The two final rows print higher arm means at $`u_1=0.4`$ than at $`u_1=0.5`$ with $`u_2`$ fixed at $`0.3`$. This conflicts with the direction stated in §4 and with the nonnegative occupancy weight in Eqs. 3.1–3.3 when the other utilities are fixed. The table retains the published values.

## Figures

- **Article PDF.** Figure 1 (p. 3) illustrates four multistate structures. Figures 2–3 (p. 14) show the PREPAReS state model and arm-specific cumulative utility. Figure 4 (p. 15) shows the utility difference and non-inferiority margin. Figures B1–B2 (p. 21) show cumulative transition intensities. Figures B3–B4 (p. 22) show state occupancy.
- **Data S1.** Figure S1 (p. 4) gives the extended illness–death model. Figures S2–S4 (pp. 10–12) show transition intensities, occupancy probabilities and cumulative utility for the simulation settings.

### Figure 1 (p. 3)
![Figure 1](../source-figures/buhler-2025-multistate-utility-estimands/curated/fig-01-page-3.png)

*Figure 1. Illustrative multistate diagrams for disease processes.*

*Figure from Bühler et al. (2025), [original source](https://doi.org/10.1002/sim.70269). Reproduced under CC BY-NC.*

### Figure 2 (p. 14)
![Figure 2](../source-figures/buhler-2025-multistate-utility-estimands/curated/fig-02-page-14.png)

*Figure 2. A multistate model for bleeding severity, recovery from thrombocytopenia (i.e., no bleeding) and death in the PREPAReS trial reported on by van Meer et al. [57]*

*Figure from Bühler et al. (2025), [original source](https://doi.org/10.1002/sim.70269). Reproduced under CC BY-NC.*

### Figure 3 (p. 14)
![Figure 3](../source-figures/buhler-2025-multistate-utility-estimands/curated/fig-03-page-14.png)

*Figure 3. Nonparametric Aalen–Johansen estimates of the expected cumulative utility score $`\mu(t|X)`$ and 95% confidence intervals (dashed black and red lines) for different utility scores $`(u_1, u_2) \in \{(0.9, 0.1), (0.9, 0.3), (0.7, 0.1), (0.7, 0.3)\}`$; $`u_0 = 1`$, $`u_3 = 0`$.*

*Figure from Bühler et al. (2025), [original source](https://doi.org/10.1002/sim.70269). Reproduced under CC BY-NC.*

### Figure 4 (p. 15)
![Figure 4](../source-figures/buhler-2025-multistate-utility-estimands/curated/fig-04-page-15.png)

*Figure 4. Plots of $`\hat{\theta}_U(t) = \hat{\mu}(t|X = 1) - \hat{\mu}(t|X = 0)`$ for $`(u_1, u_2) = (0.9, 0.1)`$ (left panel) and $`(0.7, 0.3)`$ (right panel); the dashed black line represents the lower 95% pointwise confidence band of $`\hat{\theta}_U(t)`$, the red line represents the non-inferiority margin of $`-8`$.*

*Figure from Bühler et al. (2025), [original source](https://doi.org/10.1002/sim.70269). Reproduced under CC BY-NC.*

### Figure B1 (p. 21)
![Figure B1](../source-figures/buhler-2025-multistate-utility-estimands/curated/fig-b1-page-21.png)

*Figure B1. Nonparametric Nelson–Aalen estimates of the cumulative intensity functions for transitions out of states 0 (left panel), 1 (middle panel), and 2 (right panel) by platelet type.*

*Figure from Bühler et al. (2025), [original source](https://doi.org/10.1002/sim.70269). Reproduced under CC BY-NC.*

### Figure B2 (p. 21)
![Figure B2](../source-figures/buhler-2025-multistate-utility-estimands/curated/fig-b2-page-21.png)

*Figure B2. Nonparametric Nelson–Aalen estimates of the cumulative intensity functions for transitions out of state 0 by platelet type.*

*Figure from Bühler et al. (2025), [original source](https://doi.org/10.1002/sim.70269). Reproduced under CC BY-NC.*

### Figure B3 (p. 22)
![Figure B3](../source-figures/buhler-2025-multistate-utility-estimands/curated/fig-b3-page-22.png)

*Figure B3. Nonparametric Aalen–Johansen estimates of the state occupancy probabilities $`p_k(t)`$ and pointwise 95% confidence intervals by platelet type; CIs were calculated based on the infinitesimal jackknife SEs for $`\hat{p}_k(t)`$ [42].*

*Figure from Bühler et al. (2025), [original source](https://doi.org/10.1002/sim.70269). Reproduced under CC BY-NC.*

### Figure B4 (p. 22)
![Figure B4](../source-figures/buhler-2025-multistate-utility-estimands/curated/fig-b4-page-22.png)

*Figure B4. Stacked plots of the nonparametric Aalen–Johansen estimates of the state occupancy probabilities for states 0, 1, 2 and 3 by platelet type.*

*Figure from Bühler et al. (2025), [original source](https://doi.org/10.1002/sim.70269). Reproduced under CC BY-NC.*

### Figure S1 (supplement, PDF p. 4)
![Figure S1](../source-figures/buhler-2025-multistate-utility-estimands/curated/fig-s1-suppl-page-4.png)

*Figure S1. Multistate diagram of a four-state illness-death process.*

*Figure from Bühler et al. (2025), [original source](https://doi.org/10.1002/sim.70269). Reproduced under CC BY-NC.*

### Figure S2 (supplement, PDF p. 10)
![Figure S2](../source-figures/buhler-2025-multistate-utility-estimands/curated/fig-s2-suppl-page-10.png)

*Figure S2. Plots of the conditional baseline intensity functions $`\lambda_{kl0}`$ and the marginal baseline intensity functions (3.12) for transitions $`(k, l) \in \{(0, 1), (0, 2), (1, 2)\}`$.*

*Figure from Bühler et al. (2025), [original source](https://doi.org/10.1002/sim.70269). Reproduced under CC BY-NC.*

### Figure S3 (supplement, PDF p. 11)
![Figure S3](../source-figures/buhler-2025-multistate-utility-estimands/curated/fig-s3-suppl-page-11.png)

*Figure S3. Plots of $`p_k(t|X)`$ and $`\mu(t|X) = E(U(t)|X)`$ over time when the true illness-death process is either Markov (left panels) or mixed-Markov (middle and right panels) with $`\exp(\gamma_{01}) = 0.75`$, $`\exp(\gamma_{02}) = 0.9`$ and $`\exp(\gamma_{12}) = 1`$, $`k = 0, 1, 2`$ and $`X = 0, 1`$; $`\tau = 1`$, $`\pi_T = 0.6`$, $`\pi_T^1 = 0.9`$, $`\pi_D = 0.2`$, $`\phi = 0.5, 0.8`$, $`u_0 = 1`$, $`u_1 = 0.5`$, $`u_2 = 0`$.*

*Figure from Bühler et al. (2025), [original source](https://doi.org/10.1002/sim.70269). Reproduced under CC BY-NC.*

### Figure S4 (supplement, PDF p. 12)
![Figure S4](../source-figures/buhler-2025-multistate-utility-estimands/curated/fig-s4-suppl-page-12.png)

*Figure S4. Plots of $`p_k(t|X)`$ and $`\mu(t|X) = E(U(t)|X)`$ over time when the true illness-death process is either Markov (left panels) or mixed-Markov (middle and right panels) with $`\exp(\gamma_{01}) = 0.75`$, $`\exp(\gamma_{02}) = 0.9`$ and $`\exp(\gamma_{12}) = 1`$, $`k = 0, 1, 2`$ and $`X = 0, 1`$; $`\tau = 1`$, $`\pi_T = 0.6`$, $`\pi_T^1 = 0.7`$, $`\pi_D = 0.4`$, $`\phi = 0.5, 0.8`$, $`u_0 = 1`$, $`u_1 = 0.5`$, $`u_2 = 0`$.*

*Figure from Bühler et al. (2025), [original source](https://doi.org/10.1002/sim.70269). Reproduced under CC BY-NC.*

## Limitations

Utility choices require clinical or patient input and should be specified alongside the state model when planning a trial (§5). The simulation results support the stated use of IJK inference in moderate to large samples, with more caution at small sample sizes and high censoring. The PREPAReS analysis uses a subset of the original trial and an illustrative utility scale and margin. The authors discuss individual-specific utilities and instantaneous costs or effects as extensions (§5).

## Connections

- [censoring](../concepts/censoring.md) — the observation process determines when a participant is no longer under follow-up.
- [censoring-vs-competing-events](../comparisons/censoring-vs-competing-events.md) — in the platelet example, death is a modeled outcome state. Other early withdrawals can terminate observation.

## Common confusions

- **Win ratio, RMT-IF and utility difference.** The win ratio counts which member of a pair has the better trajectory under the chosen rule. RMT-IF accumulates pairwise time in which one state ranks above the other. The utility contrast weights each arm's mean time in each state by cardinal utility scores.
- **Treatment effect on utility and effect on a transition.** The arm contrast summarizes time across all modeled states. The transition intensities and occupancy curves in Appendix B describe how the overall contrast arises.
- **Pointwise and simultaneous inference.** The intervals in Figures 3–4 are described as pointwise. The non-inferiority result at day 42 uses the stated margin and the interval for that horizon.

## Quotes

> "tests should be defined in terms of the primary target estimands." (p. 7, §3.2)

## Open Questions

- Can the authors or a correction clarify the two final utility combinations and means in Table 5?
- How should utility scores be elicited and prespecified when patients value the modeled states differently (§5)?

## Personal Notes


<!--
Q1 yes — Main §§1–5, Appendices A–B and Supplement §§S1–S4 ground the scientific content.
Q2 yes — The case example and ranges are scoped to the reported reanalysis and simulations.
Q3 yes — The endpoint definitions distinguish ordinal rankings, utility weights, and observation from death.
Q4 yes — The distinctions among pairwise wins, RMT-IF and the utility contrast are explicit.
Q5 yes — Table 5 values checked against the p. 15 render. The conflicting final rows are transcribed as printed.
Q6 yes — The censoring condition, post-recovery assumption, illustrative margin, and small-sample caveats are retained.
Q7 yes — The platelet contrast is scoped to the randomized reanalysis and its analysis choices.
Q8 yes — No conflict found with the linked censoring and competing-event pages' indexed scope. The Table 5 discrepancy is internal to the source.
-->
