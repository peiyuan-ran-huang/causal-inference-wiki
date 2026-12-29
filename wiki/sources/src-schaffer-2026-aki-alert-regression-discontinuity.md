---
title: "From cutoff to causality: regression discontinuity design for evaluating acute kidney injury e-alerts"
type: source
tags: [regression-discontinuity, quasi-experimental, policy-evaluation, instrumental-variables]
created: 2026-11-23
last_updated: 2026-12-29
status: draft
sources: [schaffer2026cutoffcausalityregression]
citation_key: schaffer2026cutoffcausalityregression
doi: "10.1016/j.kint.2026.02.011"
pmid: "42020065"
study_design: commentary
drafted_by: codex(unreported)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1016/j.kint.2026.02.011](https://doi.org/10.1016/j.kint.2026.02.011) · [PubMed 42020065](https://pubmed.ncbi.nlm.nih.gov/42020065/)

# From cutoff to causality: regression discontinuity design for evaluating acute kidney injury e-alerts

## TL;DR

Schaffer and Tomlinson explain how the threshold for acute kidney injury (AKI) electronic alerts in Wales enables a regression discontinuity design (RDD). When eligibility changes the probability of receiving an alert, a fuzzy RDD uses eligibility as an instrument for receipt and targets a local effect among compliers.

## Background

Andrea L. Schaffer and Laurie A. Tomlinson, *Kidney International* 109(5), 834–837 (May 2026). The commentary uses the clinical investigation by Xie et al. as its worked example. Wales introduced standardized AKI e-alerts in 2014. A before-and-after comparison can misattribute other changes over time to the intervention. The alert rule provides a comparison around a threshold within the same programme. [Publisher](https://doi.org/10.1016/j.kint.2026.02.011) · [PubMed](https://pubmed.ncbi.nlm.nih.gov/42020065/)

## Methods

- **Running variable and cutoff.** The rule uses a 50% increase in creatinine within 7 days. Comparing people close to the cutoff exploits a jump in alert receipt. The commentary uses 49% versus 50% to illustrate why prognosis might otherwise change smoothly across the boundary (pp. 835–836).
- **Treatment and estimand.** Some people past the cutoff did not receive an alert, and some on the other side did. Eligibility can serve as an instrumental variable for receipt in a fuzzy RDD. Its target is the effect of receiving an alert for people near the cutoff whose receipt changes with eligibility. The commentary also describes the local effect of assignment, analogous to an intention-to-treat contrast (p. 836).

## Identification

- **Comparability close to the cutoff.** The authors describe checking whether measured demographic and clinical characteristics change abruptly at the cutoff. Clinical knowledge is still needed to assess whether another intervention or an unmeasured prognostic factor shares the threshold (p. 836).
- **Continuity without the intervention.** In the absence of the alert, the outcome risk should change smoothly over the cutoff. As a diagnostic, Xie et al. plotted outcome rates against the running variable before alert introduction (p. 836).
- **Manipulation.** The authors discuss looking for bunching of creatinine increases just above the cutoff. They consider deliberate manipulation unlikely in this example and acknowledge measurement error (p. 836).

## Results

Schaffer and Tomlinson report that Xie et al. found no evidence of a discontinuity at the 50% threshold for most major outcomes across alert types, settings and patient subgroups. They describe a small increase in hospital coding of AKI. These are the commentary's descriptions of the underlying study (p. 836). The examples of assessed outcomes include mortality, hospital admission and measures of AKI severity (p. 835).

## Figures

**Figure 1 (journal p. 835, PDF p. 2).** Hypothetical RDD with eligibility at a running-variable value of 0 or above. Panel (a) shows a jump in treatment exposure, and panel (b) shows a jump in the outcome. Source: Schaffer and Tomlinson (2026), *From cutoff to causality*, p. 835.

### Figure 1 (p. 835)
![Figure 1](../source-figures/schaffer-2026-aki-alert-regression-discontinuity/curated/fig-01-page-2.png)

*Figure 1. Hypothetical regression discontinuity design where people with a running variable of 0 or above are eligible to be treated, showing the discontinuity in exposure (a) and outcome (b) at the threshold.*

*Figure from Schaffer and Tomlinson (2026), [original source](https://doi.org/10.1016/j.kint.2026.02.011). © its authors or publisher; not covered by this repository's licence.*

## Limitations

The local estimates may generalize poorly to patients with substantially larger creatinine changes. RDD requires precise measurement of the running variable. The authors highlight sensitivity to the model for the running variable and outcome, and to the bandwidth selected on either side of the cutoff (pp. 836–837).

## Connections

- [src-li-2024-sta640-ch07-regression-discontinuity](src-li-2024-sta640-ch07-regression-discontinuity.md) develops the design principles for sharp and fuzzy thresholds.
- [instrumental-variable-estimation](../methods/instrumental-variable-estimation.md) explains the instrumental-variable logic behind the fuzzy contrast.
- [src-margelyte-2024-hpv-vaccine-regression-discontinuity](src-margelyte-2024-hpv-vaccine-regression-discontinuity.md) applies threshold-based assignment to vaccine evaluation.

## Common confusions

- **Eligibility and receipt.** The outcome jump at the cutoff represents the effect of assignment under the identification assumptions. With incomplete uptake, attributing an effect to receipt requires the fuzzy instrumental-variable contrast.
- **A local and a programme-wide effect.** Observations around the eligibility threshold support the local contrast. Applying it to patients well away from the threshold requires additional evidence.

## Quotes

> When all assumptions hold, threshold-based assignment can be considered "as-if random" near the cutoff. (p. 837)

## Open Questions

- How would a second clinical decision at the same creatinine threshold change the interpretation of the estimated effect?
- Which data, design or assumptions would support transport to patients with larger creatinine increases?

## Personal Notes

<!-- User-owned -->


<!--
Q1 yes. Main claims are anchored to the journal commentary and its page locators.
Q2 yes. The Xie study descriptions are attributed to the commentary's account.
Q3 yes. Running variable, fuzzy RDD, eligibility, receipt and local complier effect retain distinct roles.
Q4 yes. The page distinguishes assignment from receipt and local from programme-wide effects.
Q5 yes. The 2014 introduction, 50% within 7 days, and 49% versus 50% example match the PDF.
Q6 yes. Continuity and interpretation retain their conditions, and absence of evidence is reported as such.
Q7 yes. Causal interpretations retain the identifying assumptions and local scope.
Q8 Canonical conflict check: yes. No substantive conflict found with the existing regression-discontinuity and IV references.
-->
