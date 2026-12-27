---
title: "Total Event Analysis in Cardiovascular Outcome Trials: Approaches and Interpretation"
type: source
tags: [survival, recurrent-events, RCT, cardiovascular]
created: 2026-11-24
last_updated: 2026-11-24
status: draft
sources: [murphy2026totaleventanalysis]
citation_key: murphy2026totaleventanalysis
doi: 10.1161/CIRCULATIONAHA.126.078514
pmid: "42258578"
study_design: commentary
drafted_by: codex(unreported)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1161/CIRCULATIONAHA.126.078514](https://doi.org/10.1161/CIRCULATIONAHA.126.078514) · [PubMed 42258578](https://pubmed.ncbi.nlm.nih.gov/42258578/)

# Total Event Analysis in Cardiovascular Outcome Trials: Approaches and Interpretation

## TL;DR

Murphy and Bellavia explain how total-event analyses capture cardiovascular events that occur after a participant's first nonfatal event. The choice of model determines whose later events contribute, whether timing matters, and how the analysis handles correlation within patients. The authors recommend reporting absolute event counts and events prevented alongside relative effects (pp. 1789–1791).

## Background

Cardiovascular trials commonly combine cardiovascular death, myocardial infarction (MI), and stroke in a composite endpoint. Time-to-first-event analysis uses the first qualifying event. Patients who have a nonfatal first event can experience further events during follow-up. Counting those events can better describe burden for patients and health systems, particularly in heart failure and trials with long follow-up (p. 1789).

## Methods

This perspective compares five approaches covering event counts, event-order-specific Cox models, and counting-process models. It emphasizes three problems for interpretation (pp. 1789–1791).

- **Within-patient correlation.** An MI may be followed by an elevated risk of cardiovascular death. Event history can affect who enters the later-event risk sets.
- **Between-patient heterogeneity.** A small subgroup may account for many rehospitalizations. Negative binomial overdispersion partly accommodates variation across patients. LWYY addresses within-patient correlation in variance estimation. Underlying differences in patient risk remain relevant to interpretation.
- **Event definition.** Counting closely spaced MI and cardiovascular death as two events or a single event can change the results. The authors recommend sensitivity analyses across reasonable definitions.

## Identification

The authors distinguish two uses of event order in randomized trials (p. 1790). In Wei–Lin–Weissfeld (WLW), each event-order analysis starts with all randomized participants eligible for that order, which preserves the randomized comparison in the authors' account. In Prentice–Williams–Peterson (PWP), entry into the risk set for the next event depends on experiencing the previous event. The resulting comparison is conditional on a post-randomization outcome and is susceptible to selection. The authors present this as a risk-set choice that should follow the clinical question.

## Results

The table on p. 1790 summarizes model properties. This is a commentary and the examples below are illustrative.

| Approach | What the model uses | Main interpretation issue |
| --- | --- | --- |
| Negative binomial | Counts all observed events and reports rates and rate ratios. Overdispersion accommodates variability in event rates across patients. | Event timing is lost, and the table lists a constant-rate assumption. The authors suggest this approach when overall burden matters and follow-up is similar across groups. A few patients with many events can influence the result. |
| Wei–Lin–Weissfeld (WLW) | Fits marginal Cox models by event order and combines order-specific hazard ratios into a summary. | Sparse higher-order events can require truncating the set of orders analyzed. Earlier events can dominate the summary. |
| Prentice–Williams–Peterson (PWP) | Uses sequential, conditional Cox risk sets. Patients enter the next risk set after the preceding event. | The comparison describes progression conditional on previous events. Selection can limit generalizability and bias interpretation of a randomized treatment comparison. |
| Andersen–Gill (AG) | Uses a counting process on a common time scale from randomization. It incorporates event timing and varying follow-up. | The authors describe the basic model as assuming within-patient independence and a subsequent-event rate unaffected by a previous event. Ignoring within-patient correlation can understate variance. |
| Lin–Wei–Yang–Ying (LWYY) | Uses robust variance estimation to account for within-patient event correlation in the counting-process framework. | Differences in underlying event risk are outside the variance adjustment. Patients with many events can still exert substantial influence. |

The table also mentions the win ratio and joint frailty models as options for particular settings (p. 1790).

For the count-based example, the authors compare **6 events during the first week** of a year-long trial with **6 events evenly spaced** over the same period. Both patients contribute the same event count (p. 1790). They also give a hypothetical comparison in which a time-to-first-event hazard ratio and a total-event negative binomial rate ratio are numerically equal, while including recurrent events shows twice the between-arm difference in absolute event counts (p. 1791).

<!-- no figures extracted; this source is text-only or figure-extract was skipped -->
## Limitations

The authors leave the choice of total events as a primary trial analysis outside the scope of the commentary (p. 1791). Their comparisons highlight three practical limitations: rare higher-order events, sensitivity to which closely spaced events count separately, and concentration of events in patients with high underlying risk (pp. 1789–1791).

## Connections

- [selection-bias](../concepts/selection-bias.md) provides context for the potential bias when the PWP risk set conditions on a post-randomization event.
- [src-buhler-2025-multistate-utility-estimands](src-buhler-2025-multistate-utility-estimands.md) covers a related question about accounting for outcomes over follow-up and uses utility-weighted time in disease states.

## Common confusions

- **First-event hazard ratio and total-event rate ratio.** The former concerns time to the first qualifying event. The latter reflects the count of observed events, including recurrences, per unit of follow-up. Equal numerical values can conceal different absolute differences between arms (p. 1791).
- **Within-patient dependence and between-patient heterogeneity.** Robust variance in LWYY addresses the former for inference. Concentration of events in patients with high underlying risk remains an interpretation issue (pp. 1790–1791).

## Quotes

> “Defining what constitutes a unique event can also be challenging” (p. 1789).

## Open Questions

- When is total-event analysis suitable as the primary efficacy analysis?
- What treatment contrast is most useful when death precludes further nonfatal events?

## Personal Notes


<!--
Q1 yes — The introduction, methods comparison and closing examples trace to pp. 1789–1791.
Q2 yes — The draft labels both numerical examples as illustrative. The terminal-event question is open.
Q3 yes — Event counts, rates and hazards are named by analysis scale. The PWP risk set is conditional on an observed previous event.
Q4 yes — The draft separates first-event and total-event summaries, and within-patient dependence and between-patient heterogeneity.
Q5 yes — All five table rows and the two illustrative comparisons were checked against the journal PDF.
Q6 yes — Sparse later events, the recommendation to compare event definitions, and the scope of the primary-analysis question are preserved.
Q7 yes — The randomized comparison and the post-randomization selected comparison are described separately without upgrading either to an identified universal effect.
Q8 yes — No substantive conflict with the checked wiki pages. The linked multistate paper asks a different outcome-summary question.
-->
