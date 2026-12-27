---
title: "Bridging disconnected networks of first and second lines of biologic therapies in rheumatoid arthritis with registry data: Bayesian evidence synthesis with target trial emulation"
type: source
tags: [TTE, NMA, RCT, IPW, bayesian, evidence-synthesis, rheumatoid-arthritis]
created: 2026-11-24
last_updated: 2026-12-27
status: draft
sources: [bujkiewicz2022bridgingdisconnectednetworks]
citation_key: bujkiewicz2022bridgingdisconnectednetworks
doi: 10.1016/j.jclinepi.2022.06.011
pmid: "35850425"
study_design: TTE
estimand: per-protocol
drafted_by: codex(unreported)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1016/j.jclinepi.2022.06.011](https://doi.org/10.1016/j.jclinepi.2022.06.011) · [PubMed 35850425](https://pubmed.ncbi.nlm.nih.gov/35850425/)

# Bridging disconnected networks of first and second lines of biologic therapies in rheumatoid arthritis with registry data: Bayesian evidence synthesis with target trial emulation

## TL;DR

Bujkiewicz et al. used six emulated trials of two-line treatment sequences from a rheumatoid arthritis registry to connect first- and second-line evidence in a Bayesian bivariate network meta-analysis (NMA). Joint modelling narrowed credible intervals for many second-line contrasts. An additional exchangeability assumption across biologic therapies enabled a second-line prediction for abatacept, which had first-line evidence only in the assembled networks.

## Background

The randomized controlled trials (RCTs) in the analysis provided evidence on one line of biologic therapy at a time. Second-line RCT evidence covered golimumab and rituximab, each compared with methotrexate. The British Society for Rheumatology Biologics Register for Rheumatoid Arthritis (BSRBR-RA) followed patients across both lines and supplied paired line-specific comparisons. The study asks whether such comparisons can support evidence synthesis across treatment lines and inform a second-line effect when the therapy was studied only in the first line (pp. 172–175, Fig. 2).

## Methods

**Registry emulations (§2.2 and Supplement B)**

- **Eligibility criteria.** Adults aged 18 years or older with rheumatoid arthritis (RA). The authors excluded patients with a biologic disease-modifying antirheumatic drug (DMARD) before registry entry.
- **Treatment strategies.** Each arm comprised a recorded sequence of two therapies. The analysis excluded switches from a first-line biologic to no therapy or to a treatment other than a biologic DMARD or methotrexate.
- **Assignment procedure.** The authors grouped patients by observed sequence and paired sequence arms by size and choice of contrast, requiring different treatments between arms in each line. When methotrexate or rituximab occurred in a comparison, the authors designated them as control or experimental treatment, respectively. Figure 1 illustrates arm pairing. Supplement B, Table B1 lists the actual sequences and covariates.
- **Follow-up period.** The protocol required data 24 weeks after initiation of each line. The start of the second line varied with the timing of switching, typically after inadequate response or adverse reactions.
- **Outcome.** The registry used a relaxed ACR20 definition. A response required at least 20% improvement in at least one tender or swollen joint-count component and in at least one of the other five ACR components. The register did not capture patient pain or physician global assessment (§2.2.5).
- **Causal contrast.** The authors describe the contrast in each registry emulation as per-protocol (§2.2.6). The synthesis estimates line-specific odds ratios (ORs) for response.
- **Analysis plan.** The authors compared baseline covariate distributions and used inverse probability weighting with propensity scores (IPW-PS) to adjust responder numbers for age, gender, disease duration, rheumatoid factor seropositivity and 28-joint disease activity score (DAS-28). Supplement B, Figure B1 shows these covariates alongside biologic therapy and ACR20 response.

**Evidence synthesis (§§2.1, 2.3 and Supplement C)**

- The RCT extraction drew on literature references in Supplement A. The authors grouped the specified placebo and methotrexate control arms as a methotrexate node and ignored methotrexate in the biologic arm when defining the biologic treatment nodes.
- The univariate models synthesize second-line estimates from RCTs alone, the registry alone, or the combination. The registry and combined analyses compare IPW-PS-adjusted and unadjusted inputs. Table 1 gives direct evidence and fixed- and random-effects estimates for RCTs alone.
- The standard bivariate model jointly estimates the two lines. It uses independent binomial likelihoods for responder counts within studies, motivated by a BSRBR-RA bootstrap analysis that found near-zero within-study correlation on the log-OR scale. The study-level true contrasts follow a bivariate normal model with between-study heterogeneity and correlation and a covariance matrix shared across treatment contrasts. Within each line, the network consistency equation expresses a contrast as the difference between the two treatments' effects relative to a common reference (Supplement C, equations 1–2).
- The model for prediction adds a hierarchy for absolute log-odds parameters for the biologic therapies across the two lines, using exchangeability across biologics and correlation between lines. Relative effects are differences from the reference treatment's line-specific parameter. Methotrexate is outside the across-biologic exchangeability distribution (Supplement C, equation 3).

## Identification

- **Registry emulation.** The authors assume no unmeasured confounding conditional on the measured prognostic factors at baseline or treatment initiation (§2.2.3). Their weighted analysis is based on patients observed to receive the included sequences. Table B1 describes measured characteristics of the matched arms.
- **Synthesis.** The authors combine registry and RCT evidence on equal terms in the model and impose within-line network consistency. They acknowledge the equivalence assumption given differences in outcome measurement and concomitant methotrexate (§4).
- **Prediction.** The standard model borrows through correlation of study-level relative effects across lines. Predicting effects for a therapy with only first-line observations additionally depends on exchangeability of the biologic therapies' absolute-effect parameters. These assumptions operate at the synthesis level, separately from conditional exchangeability of patients in the registry.

## Results

The source reports 19,410 individuals in BSRBR-RA, including 15,636 with recorded biologic treatment. The Results report 12,657 individuals who received first-line biologic therapy at registration, 112,983 follow-up observations and an average of 8.93 per individual. The authors emulated six trials. The main Methods and Results report 20 RCTs (18 first-line and two second-line). The abstract reports 21 RCTs and Supplement A has 20 numbered references. The paper does not reconcile those counts (pp. 171–175, Supplement A).

**Emulated sequence arms.** The two arms within each trial use the order in Supplement B, Table B1. The arrow indicates first to second line, and the numbers in parentheses are reported arm sizes.

| Trial | Sequence arm 1 ($`n`$) | Sequence arm 2 ($`n`$) |
| --- | --- | --- |
| 1 | ADA → IFX (103) | IFX → RTX (158) |
| 2 | ETA → IFX (163) | ADA → RTX (234) |
| 3 | ETA → RTX (280) | IFX → ADA (485) |
| 4 | IFX → ETA (739) | ETA → MTX (534) |
| 5 | ETA → ADA (524) | ADA → MTX (778) |
| 6 | ADA → ETA (630) | IFX → MTX (1212) |

**Second-line response compared with methotrexate.** ORs and 95% credible intervals (CrIs) below use the reported table values. All four columns use IPW-PS-adjusted registry data. A dash denotes an estimate unavailable in the specified analysis.

| Treatment vs MTX | Univariate, registry only (Table 2) | Univariate, RCTs + registry (Table 3) | Standard bivariate (Table 4) | Bivariate with biologic exchangeability (Table 4) |
| --- | --- | --- | --- | --- |
| ADA | 3.04 (0.31, 11.7) | 5.03 (0.59, 19.4) | 4.1 (0.57, 15.3) | 2.96 (1.51, 5.29) |
| ETA | 3.94 (0.89, 11.7) | 4.26 (0.71, 14.4) | 3.81 (0.87, 11.1) | 3.07 (1.72, 5.18) |
| IFX | 10.37 (0.08, 25.5) | 10.3 (0.45, 47.1) | 7.64 (0.3, 36.2) | 3.13 (1.38, 6.31) |
| GOL | — | 5.1 (0.3, 22.8) | 4.92 (0.32, 21.7) | 3.03 (1.38, 5.78) |
| ABT | — | — | — | 3.37 (1.08, 7.81) |
| RTX | 2.87 (0.06, 10.5) | 3.86 (0.45, 14.9) | 4.4 (0.49, 17.3) | 3.09 (1.55, 5.83) |

ADA = adalimumab, ETA = etanercept, IFX = infliximab, GOL = golimumab, ABT = abatacept, RTX = rituximab, MTX = methotrexate.

- In Table 1, direct RCT estimates against methotrexate were 2.62 (95% confidence interval 1.64, 4.19) for golimumab and 4.68 (3.08, 7.1) for rituximab. The corresponding fixed-effects NMA ORs were 2.73 (95% CrI 1.68, 4.31) and 4.84 (3.14, 7.25). Random-effects NMA gave 6.41 (0.21, 33.4) and 11.34 (0.37, 59.4).
- Adding registry data to the random-effects RCT analysis reduced the CrI width for rituximab vs methotrexate by 76% as reported in the text (p. 175). Relative to the registry-only analysis, the combined univariate analysis increased the reported between-study standard deviation from 0.7 (0.14, 1.81) to 0.93 (0.37, 1.86) for the adjusted inputs (p. 176).
- The standard bivariate analysis estimated the between-study correlation as $`-0.3`$ (95% CrI $`-0.94`$ to $`0.66`$). The authors interpreted this as weak borrowing across lines. The reported heterogeneity estimates were 0.91 (0.36, 1.84) for the second line and 0.93 (0.65, 1.35) for the first line (p. 176).
- Replacing the normal distribution in Supplement C equation 3 with a $`t`$ distribution gave broadly similar results and widened uncertainty for second-line abatacept. The authors caution that exchangeability across biologics may smooth differences between their effects (p. 176).

## Figures

- **Fig. 1 (p. 174, PDF p. 4).** Schematic of pairing two-line sequence arms by size and by treatment differences in both lines.
- **Fig. 2 (p. 174, PDF p. 4).** Separate first- and second-line networks for RCTs (A), registry emulations (B), and combined evidence (C). Abatacept appears only in the first-line networks. Supplement B, Table B2 lists the contrasts by evidence source and line.
- **Tables 1–4 (pp. 175–176, PDF pp. 5–6).** Second-line NMA results, with results by methotrexate reference and model summarized above. Supplement B contains two design tables and the confounding diagram (Figure B1). Supplement C contains the model specifications.

### Figure 1 (p. 174)
![Figure 1](../source-figures/bujkiewicz-2022-bayesian-nma-tte/curated/fig-01-page-4.png)

*Figure 1. Schematic diagram representing the process of matching sequence treatment arms.*

*Figure from Bujkiewicz et al. (2022), [original source](https://doi.org/10.1016/j.jclinepi.2022.06.011). Reproduced under CC BY 4.0.*

### Figure 2 (p. 174)
![Figure 2](../source-figures/bujkiewicz-2022-bayesian-nma-tte/curated/fig-02-page-4.png)

*Figure 2. Network diagram for (A) the RCT data, (B) BSRBR-RA data, and (C) combined data; first-line treatments (left) and second-line treatments (right).*

*Figure from Bujkiewicz et al. (2022), [original source](https://doi.org/10.1016/j.jclinepi.2022.06.011). Reproduced under CC BY 4.0.*

## Limitations

- The authors emphasize that the estimates illustrate the method and advise against their clinical interpretation. The RCT networks were sparse, and combining methotrexate-containing arms simplified treatment definitions. Concomitant methotrexate varied and the registry used a relaxed ACR20 definition with 28-joint counts (§4).
- Only the six paired registry emulations contributed to estimating the between-study correlation, which was imprecise. The authors discuss down-weighting registry evidence or modelling differences between designs as possible extensions (§4).
- The reported eligibility and arm formation select recorded switchers with an included second treatment. The application leaves open how to define a common switch rule and handle evolving response or toxicity in a prospective analysis of an entire two-line policy.

## Connections

- [target-trial-emulation](../methods/target-trial-emulation.md) (uses) to specify the protocol for the registry component.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) conditional on the measured registry covariates.
- [per-protocol](../estimands/per-protocol.md) for the stated causal contrast in the registry emulations.

## Common confusions

- A registry emulation provides line-specific contrasts in linked patients. The bivariate NMA uses these paired data to borrow information between lines. A predicted abatacept contrast for the second line depends on the model's additional across-biologic exchangeability.
- Pairing sequence arms by size and treatment contrast is a design step. Propensity-score weighting adjusts the comparisons for measured patient characteristics. Neither the similar measured characteristics nor agreement between adjusted and unadjusted estimates establishes the absence of unmeasured confounding.
- The exploratory within-study correlation informed the likelihood choice. The between-study correlation controls borrowing across lines in the standard bivariate model. The additional hierarchy introduces a separate correlation for absolute effects across biologics.

## Quotes

> We estimated the per-protocol effect in all emulated trials. (p. 173, §2.2.6)

## Open Questions

- How sensitive is the second-line prediction to modelling the outcome definition and study design separately for registry and randomized evidence?
- How would a protocol with explicit alternative switching rules and measurements of time-varying confounders change the target contrast?

## Personal Notes

<details>
<summary>AI ingest self-check</summary>

Q1 Source-grounding: yes. Article and supplement locators supplied.
Q2 Out-of-source: yes. Author analyses and open methodological questions are distinguished.
Q3 Term-drift: yes. IPW-PS, per-protocol and exchangeability each have their scoped usage.
Q4 Common confusions: yes. Arm pairing, weighting and the correlation levels are distinguished.
Q5 Quantitative fidelity: yes. Arm sizes and table values were checked. Trial counts are attributed by location.
Q6 Negation and qualification: yes. Registry outcome, sparse evidence and predicted effects retain source qualifications.
Q7 Causal language: yes. The authors' stated contrast is scoped to the emulations and the clinical caveat is retained.
Q8 Cross-page conflict: yes. No conflict found in the linked method, assumption and estimand pages.

</details>
