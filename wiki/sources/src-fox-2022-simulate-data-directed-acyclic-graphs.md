---
title: "Illustrating How to Simulate Data From Directed Acyclic Graphs to Understand Epidemiologic Concepts"
type: source
tags:
  - DAG
  - simulation
  - data-generating-mechanism
  - confounding
  - collider
  - M-bias
  - mediation
  - selection-bias
  - teaching
  - epidemiologic-methods
  - risk-difference
created: 2026-06-21
last_updated: 2026-12-28
status: cross-verified
sources:
  - fox2022illustratinghowsimulate
citation_key: fox2022illustratinghowsimulate
study_design: methods-paper
paradigm: Pearl
doi: 10.1093/aje/kwac041
audit_scope: facts-only
audited_on: 2026-06-21
audited_by: opus-confirming-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-23
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-23 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-28, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1093/aje/kwac041](https://doi.org/10.1093/aje/kwac041)

# Illustrating How to Simulate Data From Directed Acyclic Graphs to Understand Epidemiologic Concepts

## TL;DR

Fox et al. present a 7-step procedure for building Monte Carlo simulations directly from causal DAGs (draw the DAG, specify node distributions, define arrow strengths (here as risk differences), write structural equations, code the simulation, verify against inputs, interpret) and work through three pedagogical examples: (1) a simple mediation chain X->M->Y, (2) M-bias (collider stratification bias from adjusting for a collider M), and (3) conditioning on a child or parent of a collider. Code is provided in R, SAS, and Stata.

## Background

Simulations can enable researchers to better understand epidemiologic concepts beyond what they could learn solely from theory or data analysis, yet simulation is not always taught in epidemiology methods courses. Causal directed acyclic graphs (DAGs) (Greenland, Pearl, and Robins 1999 (ref 2); Hernan, Hernandez-Diaz, Werler, et al. 2002 (ref 3); Hernan and Robins 2020 (ref 6)), by contrast, often are. The paper bridges this gap by showing how to translate a DAG into a fully specified simulation, using binary variables and Bernoulli distributions on the additive (risk difference) scale. The approach complements earlier work by Rudolph, Fox, and Naimi (2021, ref 1) on simulation as a teaching tool, Cole and Hernan (2002, ref 4) on mediation, Hernan, Hernandez-Diaz, and Robins (2004, ref 5) on selection bias, Cole et al. (2010, ref 7) and Liu et al. (2012, ref 8) on collider conditioning and M-bias, and Duan et al. (2021, ref 9) on DAG-based simulation packages in R.

## Methods

The paper proposes a general 7-step procedure for DAG-to-simulation translation:

1. **Draw the DAG** based on the research question. DAGs are nonparametric, so additional distributional and effect-size assumptions are needed.
2. **Specify a probability distribution for each node** (variable). For binary variables, this means specifying the "reference" probability: the probability of the variable equaling 1 when all parent nodes take the reference value of zero.
3. **Define the strength of each arrow** on the scale of interest. The paper focuses on the additive scale and uses risk differences, assuming no effect modification on the additive scale (i.e., the risk difference for each arrow does not depend on the level of other variables).
4. **Write structural equations** for each node combining the reference probability and the risk differences from each parent arrow.
5. **Code the simulation**: take n random draws from the relevant distribution for each variable using the structural equations. Start with exogenous variables (no parents) and proceed to endogenous variables in topological order. Repeat j times and summarize.
6. **Verify** (model verification, ref 14): compare the generated data with the DAG to ensure that no coding errors have occurred, for example by checking simulated regression coefficients against the input parameters.
7. **Interpret the results**.

All three worked examples use binary (0/1) variables drawn from Bernoulli distributions, samples of 10,000 observations, and 1,000 replications. Verification is performed by fitting linear regression models to recover the input risk differences and intercepts. Code is provided in SAS (Web Appendix 1), R (Web Appendix 2), and Stata (Web Appendix 3). The paper notes that different software packages use different pseudo-random number generators and results may differ slightly across packages; presented results were produced in SAS.

**Example 1 (mediation, Figure 1)**: X->M->Y, all binary. P(X=1) = 0.3; P(M=1|X=0) = 0.2, RD(X->M) = 0.4; P(Y=1|M=0) = 0.1, RD(M->Y) = 0.3. The total effect of X on Y on the additive scale is the product of the two risk differences: 0.4 x 0.3 = 0.12. The simulation recovers this (mean RD for X->Y = 0.1198, SD = 0.0088). The paper also demonstrates that this product rule does not hold on the multiplicative (risk ratio) scale: RR(X->M) = 3, RR(M->Y) = 4, but the simulated RR(X->Y) from a log-linear model is exp(0.5470) = 1.73, not 3 x 4 = 12.

**Example 2 (M-bias, Figure 2)**: An M-bias DAG with B->X, B->M, C->M, C->Y, X->Y, where M is a collider of B and C. The crude effect of X on Y is unbiased (all noncausal paths are blocked by the collider M). Adjusting for M opens the collider path and introduces bias. Under moderate effect sizes (Figure 2B): crude mean RD(X->Y) = 0.1002 (SD 0.0103), M-adjusted mean RD = 0.0974 (SD 0.0103) -- small bias. Under more extreme effect sizes (Figure 2C): M-adjusted mean RD = 0.0490 (SD 0.0096) -- substantial bias.

**Example 3 (child/parent of a collider, Figure 3)**: Extends the extreme M-bias DAG (Figure 2C) by adding a variable Z that is either a child (Figure 3A) or a parent (Figure 3B) of the collider M. True RD(X->Y) = 0.1. When Z is a child of M (Figure 3A): adjusting for M yields mean RD = 0.0494 (SD 0.0099); adjusting for Z yields mean RD = 0.0879 (SD 0.00988) -- bias is attenuated but not eliminated. When Z is a parent of M (Figure 3B): adjusting for M yields mean RD = 0.0709 (SD 0.0098); adjusting for Z yields mean RD = 0.0997 (SD 0.0097) -- showing no bias (Z is a parent, not a child, of the collider M; see Identification).

## Identification

This is a methods/teaching paper that uses DAGs and simulation to illustrate identification concepts rather than presenting a novel identification strategy. The paper implicitly demonstrates that:

- **Confounding adjustment via the backdoor criterion**: In Example 2, the crude association between X and Y is unbiased because all noncausal paths are blocked by the collider M. Adjusting for M violates this by opening the collider path.
- **Collider stratification bias (M-bias)**: Conditioning on a collider (or a descendant of a collider) can introduce bias where none existed. The magnitude of bias depends on the effect sizes: it is larger with more extreme risk differences for B->X and C->Y (Figure 2C).
- **Mediation and total effect decomposition**: Example 1 illustrates the total effect through a mediator, showing the additive-scale product rule for risk differences does not extend to the multiplicative scale.

The paper does not formally state identifying assumptions (exchangeability, positivity, consistency) but operates within a framework where these are satisfied by construction in the simulation (the data-generating mechanism is fully known and controlled).

## Results

Key quantitative results from the simulations (based on 1,000 replications of 10,000 observations each unless marked as first run; results produced in SAS):

**Example 1 (Figure 1, mediation)**:
- Mean beta for X->M: 0.3996 (specified: 0.4); mean intercept: 0.20001 (specified: 0.2)
- Mean beta for M->Y: 0.3004 (specified: 0.3); mean intercept: 0.099872 (specified: 0.1)
- Mean total effect RD(X->Y): 0.1198 (SD 0.0088); expected: 0.4 x 0.3 = 0.12
- Log-linear model RR(X->Y) from first run: exp(0.5470) = 1.73 (not 3 x 4 = 12)

**Example 2 (Figure 2, M-bias)**:
- Figure 2B (moderate): crude mean RD(X->Y) = 0.1002 (SD 0.0103); M-adjusted mean RD = 0.0974 (SD 0.0103)
- Figure 2C (extreme): M-adjusted mean RD(X->Y) = 0.0490 (SD 0.0096)
- Verification: linear regression relating C to M gives a mean beta for C of 0.2000 (specified: 0.2)

**Example 3 (Figure 3, child/parent of collider)**:
- Figure 3A (Z child of M): crude mean RD(X->Y) = 0.1001; M-adjusted = 0.0494 (SD 0.0099); Z-adjusted = 0.0879 (SD 0.00988)
- Figure 3B (Z parent of M): crude mean RD(X->Y) = 0.09969 (SD 0.0097); M-adjusted = 0.0709 (SD 0.0098); Z-adjusted = 0.0997 (SD 0.0097)

## Figures

### Figure 1 (p. 1302)
![Figure 1](../source-figures/fox-2022-simulate-data-directed-acyclic-graphs/curated/fig-01-page-3.png)

Causal directed acyclic graph illustrating the effect of X on Y mediated through M. Panel A shows the DAG structure (X->M->Y) with risk differences labeled. Panel B adds reference probabilities: P(X=1) = 0.3, P(M=1|X=0) = 0.2, P(Y=1|M=0) = 0.1.

*Figure from Fox et al. (2022), [original source](https://doi.org/10.1093/aje/kwac041). © its authors or publisher; not covered by this repository's licence.*

**Table 1** (p. 1303). Crude two-by-two tables for the first simulated data set for a simulation relating X to Y, X to M, and M to Y (Example 1). Three sub-tables showing cell counts, risks, and risk differences.

### Figure 2 (p. 1304)
![Figure 2](../source-figures/fox-2022-simulate-data-directed-acyclic-graphs/curated/fig-02-page-5.png)

Causal directed acyclic graphs illustrating a structure in which adjusting for variable M would lead to collider stratification bias (or M bias) for the effect of X on Y in general (A) and with different effect sizes (B and C). Panel A shows the abstract M-bias structure (B->X, B->M, C->M, C->Y); panels B and C add X->Y. Panels B and C annotate with specific probabilities and risk differences.

*Figure from Fox et al. (2022), [original source](https://doi.org/10.1093/aje/kwac041). © its authors or publisher; not covered by this repository's licence.*

**Table 2** (p. 1305). Crude two-by-two table relating X to Y, and stratified by M, for the first simulated data set represented by Figure 2B from the first run of the simulation. Shows crude RD = 0.108, M=1 stratum RD = 0.113, M=0 stratum RD = 0.106.

### Figure 3 (p. 1305)
![Figure 3](../source-figures/fox-2022-simulate-data-directed-acyclic-graphs/curated/fig-03-page-6.png)

Causal directed acyclic graph illustrating a structure with a child of M (A) and a parent of M (B). Extends the extreme M-bias DAG (Figure 2C) with an additional variable Z.

*Figure from Fox et al. (2022), [original source](https://doi.org/10.1093/aje/kwac041). © its authors or publisher; not covered by this repository's licence.*

### Web Figure 1 (supplement)
![Web Figure 1](../source-figures/fox-2022-simulate-data-directed-acyclic-graphs/curated/web-fig-01-suppl-page-37.png)

General steps for simulating data from a DAG, illustrated using the data-generating process from Figure 2B. A flowchart summarizing the 7-step procedure.

*Figure from Fox et al. (2022), [original source](https://doi.org/10.1093/aje/kwac041). © its authors or publisher; not covered by this repository's licence.*

## Limitations

Limits stated by the paper or visible from its scope:

- All examples use binary variables with Bernoulli distributions and effects on the additive (risk difference) scale with no effect modification. Extensions to continuous variables, other distributions, and other effect scales (e.g., log-linear models for risk ratios) are mentioned but not fully developed.
- The effect sizes and probabilities are pedagogical -- not meant to replicate any specific data set.
- Different software packages use different pseudo-random number generators, so exact replication across R, SAS, and Stata is not guaranteed even with the same seed values.
- The paper notes that linear probability models for binary outcomes "may be subject to other challenges that may be avoided with the use of other approaches (16) (e.g., marginal standardization)" (pp. 1302-1303) and require the robust variance estimator or another variance estimation approach for valid standard errors.
- The constraint that Bernoulli trial probabilities must fall in [0, 1] means some parameter combinations require adjusting reference probabilities (explicitly done for Figures 2C and 3).
- The paper does not address time-varying treatments, continuous exposures, survival outcomes, or high-dimensional DAGs.

## Connections

- [src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects](src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects.md) (uses) -- the paper's entire framework builds on causal DAGs as formalized in Hernan and Robins (2020) Chapter 6 and Greenland-Pearl-Robins (1999)
- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) (uses) -- Example 2 (M-bias) illustrates confounding concepts: the collider M meets a traditional "confounder" definition but adjusting for it introduces bias rather than removing it
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) (uses) -- Examples 2 and 3 directly illustrate collider stratification bias (selection bias from conditioning on a common effect)
- [src-hernan-2020-what-if-ch23-causal-mediation](src-hernan-2020-what-if-ch23-causal-mediation.md) (uses) -- Example 1 illustrates mediation (total effect through a single mediator)
- [src-nance-2024-roadmap-simulations](src-nance-2024-roadmap-simulations.md) (uses) -- Nance et al. (2024) extend simulation-from-DAG methodology to the Causal Roadmap framework with plasmode simulations for real-data applications; Fox et al. provide the foundational pedagogical approach
- [src-munafo-2017-collider-scope](src-munafo-2017-collider-scope.md) (uses) -- Munafo et al. (2017) characterize when collider bias substantially influences observed associations; Fox et al.'s Examples 2-3 provide simulation-based quantification of this
- [src-westreich-2013-table-2-fallacy](src-westreich-2013-table-2-fallacy.md) (uses) -- the Table 2 fallacy relates to the broader issue of inappropriate conditioning; Fox et al.'s M-bias example illustrates a specific instance where a variable meeting traditional confounder criteria should not be adjusted for

## Common confusions

This paper's content touches on several concepts frequently confused in the epidemiologic literature:

- **d-separation vs statistical independence** (Disambiguation Dictionary): Example 2 uses the DAG to determine which paths are blocked (d-separated), and the simulation shows the bias of the effect estimate when adjustment for M opens one. d-separation is the graphical criterion; statistical independence is a property of the generated data. The causal Markov assumption links the two.

- **Confounding vs selection bias** (Disambiguation Dictionary): Example 2 directly illustrates this distinction. The M variable in the M-bias DAG meets a traditional non-graphical "confounder" definition (associated with both exposure and outcome, not on the causal pathway) yet adjusting for it introduces *selection bias* (collider stratification), not confounding removal. This is a scenario where the structural (DAG-based) approach to confounding diverges from one traditional definition of a confounder.

- **Estimand vs estimator vs estimate** (editorial mapping, not the paper's own framing): the paper's simulation framework implicitly operates at the estimand level (the true risk difference is known by construction) and the estimation level (the regression coefficients are estimates of these known parameters), making the three-way distinction concrete. The verification step (Step 6) is essentially checking that the estimator (linear regression) recovers the estimand (the structural parameter) in expectation.

## Quotes

> "Simulation methods are a powerful set of tools that can allow researchers to better characterize phenomena from the real world. As such, the ability to simulate data represents a critical set of skills that epidemiologists should use to better understand epidemiologic concepts and ensure that they have the tools to continue to self-teach even when their formal instruction ends." (p. 1300)

> "As DAGs are nonparametric, we will need additional assumptions about relevant distributions and effect sizes to turn the DAG into a simulation." (p. 1301)

> "If the simulation is designed to understand some structural phenomenon (e.g., systematic error such as confounding bias or selection bias due to conditioning on a collider), then a very large sample size (say 1 million observations) could be used to help to ensure that the results observed are not due to random variation, since random error should approach zero as sample size approaches infinity whereas systematic errors do not." (p. 1301)

> "despite M meeting one traditional definition of a confounder (i.e., it is associated with both the exposure and the outcome through common causes B and C and not on the causal pathway from X to Y (6)), no variables need to be controlled for because all noncausal paths from X to Y are blocked by the collider M." (p. 1303)

> "DAGs are useful for understanding structural biases but not necessarily for predicting the magnitude of expected bias. As such, the act of coding a simulation can be very helpful for understanding how the simulation is working, and varying parameters can help understand the strength and magnitude of relationships and biases." (p. 1306)

## Personal Notes

_(user reflection space -- not AI-written)_

## Open Questions

- How does the approach extend to time-varying treatments and confounders, where the DAG has a temporal structure and the simulation must respect the time-ordering of variables?
- What are the implications of assuming no effect modification on the additive scale (Step 3)? How would the simulation framework change if interaction terms were introduced?
- Can this DAG-to-simulation approach be generalized to continuous exposures and outcomes using normal or other distributions, and how would verification (Step 6) change for non-linear models?
- The paper notes the risk-ratio product rule fails for the total effect through a mediator. Under what scale and structural conditions does a simple product rule hold for total effects through a chain?

## Wiki Log

- _Audit history before this log (reconstructed):_ ingested via `/ingest` (final close-out batch, vault 80→92) → AI confirming substantive audit (`audit-passed`, `audited_by: opus-confirming-audit-v1`) → original cross-model check-triage-fix converged → `ai-verified` (verifier codex(gpt-5.5); report `_meta/audit-reports/2026-06-21-xmodel-fox-2022-simulate-data-directed-acyclic-graphs.md`). Dates per frontmatter `created` / `audited_on` / `cross_model_verified_on`.
- 2026-06-23 [hardening-sweep + stale-reverify]: H1 inward-hardening ADR-0009 3-finder sweep (red-line 2 main-agent independent re-verification vs raw PDF extract). 1 finder fix (§Limitations page-locator "(p. 1302)" → "(pp. 1302-1303)" — the quoted span straddles the page break; quote text byte-faithful). Re-converged round 1 CLEAN (0 main-agent-confirmed). Reports `_meta/audit-reports/2026-06-23-hardening-sweep-fox-2022-simulate-data-directed-acyclic-graphs.md` + `2026-06-23-xmodel-fox-2022-simulate-data-directed-acyclic-graphs.md`. `cross_model_verified_on` → 2026-06-23. Stays `ai-verified`.

<!--
## __ingest_review

Tier 1 light review (8 questions):

1. **Source-grounding**: YES -- every claim traces to the paper (Fox et al. 2022) or its cited references. All simulation parameters, results, and methodological descriptions come from the paper's text, figures, tables, and supplement.

2. **Out-of-source**: YES -- the page does not introduce knowledge outside the cited sources. The Common Confusions section contains editorial mappings to the Disambiguation Dictionary, explicitly framed as editorial rather than the paper's own claims.

3. **Term-drift**: YES -- terminology is consistent with the Disambiguation Dictionary. "Collider stratification bias" and "M bias" are used as in the paper. "d-separation" and "statistical independence" are distinguished per the dictionary.

4. **Common confusions**: YES -- the page cites d-separation vs statistical independence, Confounding vs selection bias, and Estimand vs estimator vs estimate from the Disambiguation Dictionary.

5. **Quantitative fidelity**: YES -- all numbers copied verbatim from the paper: simulation parameters (probabilities, risk differences), simulation results (means, SDs), table values (cell counts, risks, risk differences). Cross-checked against both PDF and text extract.

6. **Negation & qualification fidelity**: YES -- "not meant to replicate any specific data set" (p. 1302), "are not guaranteed to obtain identical results" (p. 1301), "simply multiplying the risks ratios...would not yield the correct risk ratio" (p. 1303) all preserved with original force.

7. **Causal vs associational language**: YES -- the paper's causal language ("causes", "causal effect", "causal directed acyclic graphs") is preserved. No associational language has been silently upgraded.

8. **Cross-page conflict**: NO conflicts detected with existing canonical pages. The M-bias illustration is consistent with the ch8 selection-bias page and the ch7 confounding page.
-->
