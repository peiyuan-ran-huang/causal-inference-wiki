---
title: Assimilative causal inference
type: source
tags: [causal-discovery, time-series, bayesian-data-assimilation]
created: 2026-11-22
last_updated: 2026-12-29
status: draft
sources: [andreou2026assimilativecausalinference]
citation_key: andreou2026assimilativecausalinference
doi: "10.1038/s41467-026-68568-0"
pmid: "41571682"
study_design: methods-paper
drafted_by: codex(unreported)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1038/s41467-026-68568-0](https://doi.org/10.1038/s41467-026-68568-0) · [PubMed 41571682](https://pubmed.ncbi.nlm.nih.gov/41571682/)

# Assimilative causal inference

## TL;DR

Assimilative causal inference (ACI) uses a stochastic dynamical model and a single observed trajectory to infer time-varying influence from a candidate cause to an observed process. At each time, it compares two posterior distributions for the candidate state. One uses measurements up to that time and the other also uses future measurements. The authors use their divergence to define a causal link and use lagged versions of the comparison to quantify how long the influence persists (main article, Methods, pp. 5–7).

## Background

Andreou, Chen and Bollt study nonlinear systems in which a causal link can strengthen, weaken or reverse as the state evolves. Their approach uses Bayesian data assimilation to infer candidate causes from observed consequences. The Methods contrast this inverse problem with the paper's account of predictive causality, which asks whether the history of a candidate cause improves prediction of the target process (main article, pp. 1–2 and 5).

## Methods

- **Forecast and analysis.** The model evolves the observed process $`x`$ and the candidate cause $`y`$ jointly. A model forecast supplies the prior for $`y(t)`$. Assimilating $`x`$ gives a filter posterior $`p_t^f=p(y(t)\mid x(s\le t))`$ and a smoother posterior $`p_t^s=p(y(t)\mid x(s\le T))`$. The ACI measure is $`D_{\mathrm{KL}}(p_t^s\Vert p_t^f)`$, in that order. The paper classifies $`y(t)`$ as a cause of subsequent $`x`$ under ACI when the divergence is positive (main article, p. 5, Eqs. 3 and 5–7).
- **Causal influence range (CIR).** A lagged smoother uses $`x`$ only through $`T'\in[t,T]`$. For a chosen threshold, the subjective CIR is the last lag $`T'-t`$ at which the complete smoother still diverges from the lagged smoother by more than the threshold. The objective CIR averages these durations over thresholds, using the normalization in Eq. 9 so that the result has units of time. It measures forward influence from $`y(t)`$ even though inference about $`y(t)`$ uses later $`x`$. The supplement gives the general formulation and an efficient implementation (main article, pp. 5–6, Eqs. 8–9, and Supplementary Information, Sections 1.5 and 2.2–2.3).
- **Conditional ACI.** To assess $`y`$ in relation to target $`x_A`$ in the presence of observed $`x_B`$, the method retains $`x_B`$ in the model forecast and sends the uncertainty of its marginal observational likelihood to infinity in the analysis step. It uses the resulting filter and smoother posteriors in the same divergence comparison. For explicit governing equations, the authors give a reduced-system shortcut that uses observed $`x_B`$ as prescribed forcing (main article, pp. 6–7, and Supplementary Information, Section 1.4).

## Identification

The inference is relative to the specified dynamics and observation model. Supplementary Information Section 1.2.1 gives the regularity setup and identifies two conditions for its partially observed diffusion model. The diffusion coefficients of $`x`$ depend on $`t`$ and $`x`$, and the sum of the row-based Gramians of the observational noise feedback matrices is invertible. The supplement gives sufficient conditions for nil ACI and nil conditional ACI in conditional Gaussian nonlinear systems in Theorems 3.1 and 3.2. The unconditional result uses zero coupling from $`y`$ in the drift of $`x`$ and zero shared-noise cross term. These theorem conditions specify when the diagnostic vanishes in that model class (Supplementary Information, Sections 1.2.1 and 3.1–3.2).

## Results

- **Nonlinear dyad.** Only $`x`$ is observed. When $`-d_x+\gamma y`$ becomes positive, the model produces anti-damping in $`x`$. The reported ACI from $`y`$ to $`x`$ is strongest around the onset and peak of extreme events. It falls as $`x`$ decays, and the objective CIR whiskers show a longer influence during the triggering phase (main article, pp. 2–3, Eq. 1a and Fig. 1).
- **Simulated ENSO.** In the six-state El Niño–Southern Oscillation model, Fig. 2 shows conditional ACI and CIR for three candidate drivers of Eastern Pacific sea-surface temperature. The Central Pacific temperature has the strongest ACI around Eastern Pacific El Niño events and the longest reported influence range. Western Pacific thermocline depth has intermediate ranges, while the atmospheric wind contribution has the shortest ranges (main article, pp. 3–4, Fig. 2).
- **Supplementary case studies.** Section 4.2 studies a noisy predator–prey model. Section 4.3.3 applies the same ENSO model to reanalysis observations, with daily wind-burst amplitudes and monthly values for the other variables interpolated onto a common grid. The authors report qualitatively similar links during selected Eastern and Central Pacific El Niño and La Niña episodes. They present this as preliminary evidence of robustness to noisy observations, moderate model error and numerical discretization (Supplementary Information, Sections 4.2 and 4.3.3, Supplementary Figs. 7–8).

## Figures

- Fig. 1 (p. 3) shows the nonlinear dyad, forward CIR whiskers and ACI values over time.
- Fig. 2 (p. 4) shows the simulated ENSO temperature anomalies and conditional ACI and CIR for three candidate drivers.
- Fig. 3 (p. 6) diagrams the filter and smoother, conditional ACI and the threshold averaging that defines objective CIR.
- Supplementary Figs. 7–8 show the ENSO reanalysis examples in Section 4.3.3.

### Figure 1 (p. 3)
![Figure 1](../source-figures/andreou-2026-assimilative-causal-inference/curated/fig-01-page-3.png)

*Figure 1. ACI values and CIRs from y to x at each time instant t for the nonlinear dyad model (1).*

*Figure from Andreou et al. (2026), [original source](https://doi.org/10.1038/s41467-026-68568-0). Reproduced under CC BY-NC-ND 4.0.*

### Figure 2 (p. 4)
![Figure 2](../source-figures/andreou-2026-assimilative-causal-inference/curated/fig-02-page-4.png)

*Figure 2. Conditional ACI values and CIRs of the stochastic conceptual model for the ENSO diversity with $`T_E`$ as the effect variable over a six-year model-simulated period (where EEP EN and MEP EN stand for extreme and moderate EP El Niños, respectively, and LN for La Niña).*

*Figure from Andreou et al. (2026), [original source](https://doi.org/10.1038/s41467-026-68568-0). Reproduced under CC BY-NC-ND 4.0.*

### Figure 3 (p. 6)
![Figure 3](../source-figures/andreou-2026-assimilative-causal-inference/curated/fig-03-page-6.png)

*Figure 3. The ACI framework.*

*Figure from Andreou et al. (2026), [original source](https://doi.org/10.1038/s41467-026-68568-0). Reproduced under CC BY-NC-ND 4.0.*

### Supplementary Figure 7 (supplement, PDF p. 29)
![Supplementary Figure 7](../source-figures/andreou-2026-assimilative-causal-inference/curated/suppl-fig-07-suppl-page-29.png)

*Supplementary Figure 7. Conditional ACI values and CCIRs for some real-world EP events; Similar to Supplementary Figure 5 but the observations are collected from real-world data.*

*Figure from Andreou et al. (2026), [original source](https://doi.org/10.1038/s41467-026-68568-0). Reproduced under CC BY-NC-ND 4.0.*

### Supplementary Figure 8 (supplement, PDF p. 29)
![Supplementary Figure 8](../source-figures/andreou-2026-assimilative-causal-inference/curated/suppl-fig-08-suppl-page-29.png)

*Supplementary Figure 8. Conditional ACI values and CCIRs for some real-world CP events; Similar to Supplementary Figure 6 but the observations are collected from real-world data.*

*Figure from Andreou et al. (2026), [original source](https://doi.org/10.1038/s41467-026-68568-0). Reproduced under CC BY-NC-ND 4.0.*

## Limitations

- The main case studies use the same governing equations and long-run statistical behavior for the simulation and ACI forecast model. The reanalysis demonstration relaxes the perfect-model setup in one application. The authors identify a systematic evaluation of model error and observational noise as future work (main article, pp. 2–5, and Supplementary Information, Section 4.3.3).
- The main derivation presents continuously observed time series and states a noise-free observation assumption. The discussion proposes an extension using discrete-time data assimilation and identifies causal detection between measurement times as an open problem (main article, pp. 4–5).
- The discussion proposes ensemble assimilation for larger models and notes the potential for sampling and approximation errors. The numerical examples illustrate the method in specific dynamical systems (main article, pp. 3–4).

## Connections

- [dag](../concepts/dag.md) provides a graph-based point of comparison. ACI reports a time-indexed link within the assumed dynamical model.
- [confounding](../concepts/confounding.md) provides vocabulary for the ancillary variables that motivate the paper's conditional construction (main article, pp. 6–7).
- The authors provide [MATLAB code for the analyses and figures](https://github.com/marandmath/ACI_code) in the article's Code availability statement (p. 7).

## Common confusions

- **Filtering and smoothing.** Both estimate the state $`y(t)`$ at the same time $`t`$. The smoother additionally conditions on later observations of $`x`$. ACI uses their relative entropy, which can reflect changes in posterior location as well as dispersion (main article, p. 5).
- **Conditioning and intervention.** Conditional ACI changes the assimilation likelihood for $`x_B`$. A [controlled-direct-effect](../estimands/controlled-direct-effect.md) instead contrasts outcomes across exposure interventions with the mediator set to a fixed value (main article, pp. 6–7, for the ACI construction).
- **Influence magnitude and duration.** ACI measures posterior divergence at a fixed $`t`$. CIR estimates the temporal extent of the influence from that time (main article, pp. 5–6).

## Quotes

> "ACI requires only a single time series but assumes access to a dynamical model"
> — Discussion, p. 4.

## Open Questions

- How sensitive are the direction and range of the inferred links to misspecification of the drift, shared noise or observation model?
- How much does interpolation affect conditional ACI when observations have irregular and variable-specific sampling intervals?

## Personal Notes

<!--
## __ingest_review

Q1 Source-grounding: yes. Main and supplementary locators identify the scientific claims.
Q2 Out-of-source material: yes. The examples, formula and qualifications follow the article and supplement. Wiki connections are labelled as comparisons.
Q3 Term drift: yes. Filter, smoother, conditional ACI and CIR retain the authors' meanings.
Q4 Common confusions: yes. The page separates posterior conditioning from an intervention and divergence from duration.
Q5 Quantitative fidelity: yes. Checked the six-state model, the printed equation labels and the daily/monthly observation schedule.
Q6 Negation and qualifications: yes. The identification conditions are scoped to the stated model, and robustness claims remain preliminary.
Q7 Causal and associational wording: yes. The causal terminology is attributed to the diagnostic within the assumed dynamics.
Q8 Canonical conflict: yes (check passed). No conflict found in the related indexed material on DAGs, confounding and controlled direct effects.
-->
