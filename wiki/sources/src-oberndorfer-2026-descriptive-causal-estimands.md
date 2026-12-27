---
title: "Descriptive estimands, causal estimands, and avoiding the jungle of adjusted associations 'in between'"
type: source
tags: [descriptive-epidemiology, estimands, covariate-adjustment, confounding]
created: 2026-11-22
last_updated: 2026-11-22
status: draft
sources: [oberndorfer2026descriptiveestimandscausal]
citation_key: oberndorfer2026descriptiveestimandscausal
study_design: commentary
doi: 10.1136/jech-2026-226120
pmid: "41741007"
drafted_by: codex(unreported)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1136/jech-2026-226120](https://doi.org/10.1136/jech-2026-226120) · [PubMed 41741007](https://pubmed.ncbi.nlm.nih.gov/41741007/)

# Descriptive estimands, causal estimands, and avoiding the jungle of adjusted associations 'in between'

## TL;DR

Oberndorfer and colleagues ask researchers to specify the quantity that answers their research question before choosing covariates to adjust for. They illustrate how adjustment changes the interpretation of a descriptive contrast and why a causal question still calls for an explicit account of residual confounding when the available covariates are limited (pp. 205–206).

## Background

This JECH editorial takes up the journal's recommendation to state whether a quantitative study aims to describe, predict, or estimate causal effects. It focuses on the interpretation of adjusted associations that sit between a description of observed groups and a causal contrast, using examples from the same issue (p. 205).

## Methods

The authors offer two illustrations of how an estimand translates a research question into a target quantity (p. 205).

- **Causal contrast.** In the editorial's formulation of the Colvin et al. example, the target group is US residents born in the 1950s to 1960s who had never been poor. The question compares the prevalence of impaired cognitive functioning at age 48 under continuous poverty with the prevalence under no poverty in that group. The editorial points to the prevalence ratio in Colvin et al.'s Figure 2.
- **Descriptive contrast.** The Baranyi et al. example compares school absences across 11 years of compulsory schooling (2006/2007 to 2016/2017) for children who actually lived in low- or high-quality housing at age 7. The underlying linked cohort combines Millennium Cohort Study data with the National Pupil Database. The editorial points to the mean total number of sessions missed in each group in Baranyi et al.'s Supplementary Table S2.

## Identification

The causal poverty contrast invokes a hypothetical exposure history. In the housing example, adjusting solely for equivalised household income quintile at age 3 changes the comparison, and the authors question whether that adjustment alone would align with a causal estimand. The editorial describes Baranyi et al.'s actual study as using directed acyclic graphs to select a broader set of potential confounders and acknowledging possible residual confounding (pp. 205–206).

## Results

- In the hypothetical housing analysis, the authors describe the adjusted comparison as giving children in low-quality housing the same equivalised household income at age 3 as children in high-quality housing. They describe the adjusted difference as a weighted average of income-group-specific differences in absences and allow that this adjusted descriptive estimand may be worth estimating. Adding the main caregiver's partnership status is their example of an additional adjustment that needs strong justification when the aim is descriptive (pp. 205–206).
- When data cover only a limited set of potential confounders, the authors recommend preserving the stated causal objective and explaining the data limitation. They cite Colvin et al.'s discussion of unavailable potential confounders, including education quality and health behaviours, and Baranyi et al.'s acknowledgement of possible residual confounding (p. 206).

<!-- no figures extracted; this source is text-only or figure-extract was skipped -->
## Limitations

The income-only and income-plus-partnership adjustments are hypothetical illustrations. The editorial describes possible residual confounding in the cited applications and notes that adjustment choices for social constructs can be complex and contested (pp. 205–206).

## Connections

- [src-hernan-2020-what-if-ch1-a-definition-of-causal-effect](src-hernan-2020-what-if-ch1-a-definition-of-causal-effect.md) — related background on defining causal contrasts.
- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) — related background on the confounding problem raised by the editorial's causal examples.

## Common confusions

- **Estimand and estimate.** The estimand is the target quantity defined by the question. A prevalence ratio or a difference in means calculated from study data is an estimate of the corresponding quantity (p. 205).
- **Observed difference, adjusted descriptive difference, and causal effect.** The first compares groups as observed. An adjusted descriptive comparison summarises differences after accounting for specified covariates. A causal contrast concerns outcomes under alternative exposure strategies for a specified population (p. 205).

## Quotes

> "It might be possible to make a case that such an adjusted descriptive estimand is worth estimating." (p. 205)

## Open Questions

- For the hypothetical income-adjusted housing contrast, what target income distribution would make the weighted average relevant to a particular descriptive question?

## Personal Notes

<!--
## __ingest_review
Q1 Source-grounding: yes. The editorial PDF supports the arguments and both referenced examples.
Q2 Out-of-source: yes. The weighting question is explicitly open and the connections are navigational.
Q3 Term-drift: yes. Estimand, estimate, adjustment, and confounding follow the vault distinctions.
Q4 Common confusions: yes. The page distinguishes the observed contrast, adjusted descriptive contrast, and causal contrast.
Q5 Quantitative fidelity: yes. Ages, birth decades, and schooling period match p. 205. The cited study estimates are represented by their measure and locator.
Q6 Negation and qualifications: yes. The income adjustment is hypothetical, the adjusted descriptive target is conditional on justification, and residual confounding remains possible.
Q7 Causal versus associational language: yes. Counterfactual exposure histories and observed or adjusted descriptive contrasts are separately labelled.
Q8 Absence of cross-page conflict: yes. The index has no canonical entry to which the draft is opposed.
-->
