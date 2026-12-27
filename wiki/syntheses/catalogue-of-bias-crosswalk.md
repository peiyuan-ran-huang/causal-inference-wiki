---
title: "Catalogue of Bias: crosswalk from 83 names to structures"
type: synthesis
tags: [synthesis, catalogue-of-bias, bias, confounding, selection-bias, measurement-bias, terminology]
created: 2026-12-24
last_updated: 2026-12-26
status: draft
sources: [catalogueofbias2026, hernan2020causalinferencewhat, mansournia2017biasesrandomizedtrials, acton2023coreconceptspharmacoepidemiology, hernan2025structuraldescriptionbiases, griffith2020colliderbiasundermines, hutcheon2010randommeasurementerror, sanderson2022mendelianrandomization, nunez2025detectionbiasrole, mesinovic2026causalgraphneural]
drafted_by: claude(claude-opus-5-6)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

# Catalogue of Bias: crosswalk from 83 names to structures

## TL;DR

The Catalogue of Bias lists 83 entries by name (as stored on 2026-12-24). This page sets them against the causal structures under which this vault sorts biases: confounding, selection and measurement. A class is given only where an entry of the Catalogue or a page of this vault states it, and the table says which. That is so for 35 of the 83: six confounding, ten selection, twelve measurement, five with two classes, and two that belong to none of the three according to Mansournia et al. (2017). Where only an entry states the class, the word is the Catalogue's and need not mean this vault's structure. For the other 48 the class is not stated. That does not mean that they have no structure.

## Background

The Catalogue goes by names. Each entry stands under the name of a bias, of a group of biases (such as reporting biases) or under another term (such as lack of blinding); those on confounding, confounding by indication and collider bias show causal diagrams as pictures (group 1, sheets 1, 5 and 6; group 3, sheets 6 to 8). This vault sorts by structure: confounding comes from a common cause of treatment and outcome, and selection bias from conditioning on a common effect ([selection-bias](../concepts/selection-bias.md)). Measurement bias has no single causal structure of its own and is described by how the errors behave ([src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams](../sources/src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams.md)).

The two orders answer different questions. A name says where in a study something goes wrong; a structure says which path creates the distortion, and so which remedy can work. One name can cover two structures, and one structure can have many names.

## Sources surveyed

- The ten group pages on the Catalogue of Bias, linked in the tables below. The grouping is this vault's own; the Catalogue's index page, which is not in the stored files, appears to list the entries alphabetically.
- [src-hernan-2020-what-if-ch7-confounding](../sources/src-hernan-2020-what-if-ch7-confounding.md), [src-hernan-2020-what-if-ch8-selection-bias](../sources/src-hernan-2020-what-if-ch8-selection-bias.md) and [src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams](../sources/src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams.md): the three structures and the named biases placed under them.
- [src-mansournia-2017-biases-randomized-trials](../sources/src-mansournia-2017-biases-randomized-trials.md): maps five of the six domains of the Cochrane tool for trials to epidemiologic terms; one of the five, reporting bias, it calls nonstructural.
- [src-acton-2023-core-concepts-pharmacoepidemiology-biases](../sources/src-acton-2023-core-concepts-pharmacoepidemiology-biases.md), [src-hernan-2025-structural-description-immortal-time-biases](../sources/src-hernan-2025-structural-description-immortal-time-biases.md), [src-griffith-2020-collider-bias-covid](../sources/src-griffith-2020-collider-bias-covid.md) and [src-hutcheon-2010-random-measurement-error-regression-dilution](../sources/src-hutcheon-2010-random-measurement-error-regression-dilution.md): single biases.

## Analysis

How to read the tables:

- **Who states it.** "Entry" is the entry itself, as reported on the group page. Words in quotation marks are quoted, the rest is reworded. A link is a source, concept or pitfall page of this vault. Where the two differ on the class, both are given, except for reporting biases (see "Not stated and none of these" below).
- **How firmly.** Where the source says only that a bias can or may take a form, the class is given and the table keeps that wording. Misclassification is counted as measurement, because What If defines it as measurement error of discrete variables ([src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams](../sources/src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams.md)).
- **Not stated** means that neither the entries nor the pages used here name a class. It is not a judgement by this page. Where an entry names a wider bias, that is noted.
- **Page of this vault** is a page outside the Catalogue group that treats the bias or at least names it. 31 entries have one, 52 have none. A page that uses another or a closely related name is counted (loss to follow-up, for attrition bias; healthy adherer bias, for adherence bias). A page that names only a form of the bias (p-hacking, for data-dredging bias) or mentions the matter without a name for it (selective reporting of positive results) is not.

### Group 1: confounding and treatment choice

Group page, to which the sheet numbers refer: [src-catalogue-of-bias-2026-g01-confounding-and-treatment-choice](../sources/src-catalogue-of-bias-2026-g01-confounding-and-treatment-choice.md)

| Entry | What goes wrong | Structural class | Who states it | Page of this vault |
|---|---|---|---|---|
| Confounding | Outside factor distorts the association | confounding | entry, sheet 1; [confounding](../concepts/confounding.md) | [confounding](../concepts/confounding.md) |
| Confounding by indication | Reason for treatment may cause the outcome | confounding | entry, sheet 5; [confounding](../concepts/confounding.md) | [confounding](../concepts/confounding.md) |
| Channelling bias | Prognosis steers which treatment is given | confounding or selection | confounding: [src-hernan-2020-what-if-ch7-confounding](../sources/src-hernan-2020-what-if-ch7-confounding.md); selection: entry, sheet 10 | [confounding](../concepts/confounding.md) |
| Healthy user bias | Users are healthier or more health-conscious | confounding or selection | confounding: [src-acton-2023-core-concepts-pharmacoepidemiology-biases](../sources/src-acton-2023-core-concepts-pharmacoepidemiology-biases.md), as a term sometimes placed under confounding by indication; selection: entry, sheet 15, "related to but distinct from other forms of selection bias", which also speaks of residual confounding, sheet 14 | [src-acton-2023-core-concepts-pharmacoepidemiology-biases](../sources/src-acton-2023-core-concepts-pharmacoepidemiology-biases.md) |
| Sick quitter bias | Former users counted among never-users | measurement | entry, sheet 19: misclassification; the entry also names reverse causation | [src-sanderson-2022-mendelian-randomization-primer](../sources/src-sanderson-2022-mendelian-randomization-primer.md) |
| Adherence bias | People who adhere differ in outcome risk | confounding | entry, sheet 23: "a confounding factor" (see "Confounding" below) | [src-acton-2023-core-concepts-pharmacoepidemiology-biases](../sources/src-acton-2023-core-concepts-pharmacoepidemiology-biases.md) |
| Compliance bias | As adherence bias, which supersedes it | confounding | entry, sheet 27: "a confounding factor" (see "Confounding" below) | [src-acton-2023-core-concepts-pharmacoepidemiology-biases](../sources/src-acton-2023-core-concepts-pharmacoepidemiology-biases.md) |

### Group 2: time and comparison group

Group page, to which the sheet numbers refer: [src-catalogue-of-bias-2026-g02-time-and-comparison-group](../sources/src-catalogue-of-bias-2026-g02-time-and-comparison-group.md)

| Entry | What goes wrong | Structural class | Who states it | Page of this vault |
|---|---|---|---|---|
| Immortal time bias | Follow-up time without possible events is mishandled | selection or measurement | both routes: [src-hernan-2025-structural-description-immortal-time-biases](../sources/src-hernan-2025-structural-description-immortal-time-biases.md); misclassified or excluded time: entry, sheet 1 | [immortal-time-bias](../pitfalls/immortal-time-bias.md) |
| Starting time bias | No common starting time is identified | measurement | entry, sheet 6, in words of Sackett: may lead to misclassification; the entry relates it to selection bias and says that it could be an example of chronological bias | none |
| Chronological bias | Early and late recruits differ | confounding | entry, sheet 8: associations can be confounded, if the time of recruitment is related to the outcome or to another cause of it | none |
| Non-contemporaneous control bias | Groups come from different periods | not stated | - | none |
| Lead time bias | Earlier diagnosis lengthens apparent survival | selection | length time entry, sheet 21, reporting Cucchetti et al. on their example of surveillance for hepatocellular carcinoma: "lead time bias can be viewed as a selection bias" that occurs when patients diagnosed at screening appointments are analysed separately from those whose cancer was detected because of symptoms; the title of that study, as the entry lists it, speaks of length time bias (sheet 22) | none |
| Length time bias | Screening preferentially finds slowly progressing disease | not stated | entry, sheet 19: "a preferential selection of people" | none |
| Stage migration bias | New staging shifts patients between stages | not stated | - | none |
| Sticky diagnosis bias | Deaths wrongly attributed to an earlier diagnosis | measurement | entry, sheet 27: a form of misclassification bias | none |

### Group 3: selection of participants

Group page, to which the sheet numbers refer: [src-catalogue-of-bias-2026-g03-selection-of-participants](../sources/src-catalogue-of-bias-2026-g03-selection-of-participants.md)

| Entry | What goes wrong | Structural class | Who states it | Page of this vault |
|---|---|---|---|---|
| Selection bias | Study groups differ from the target population | selection | entry, sheet 1; [selection-bias](../concepts/selection-bias.md), in a narrower sense | [selection-bias](../concepts/selection-bias.md) |
| Collider bias | A common effect is controlled for | selection | [collider-bias](../pitfalls/collider-bias.md), which also covers adjustment; entry, sheet 6: selection bias can sometimes be a form of it | [collider-bias](../pitfalls/collider-bias.md) |
| Admission rate bias | Hospital admission distorts an exposure-disease relation | selection | [src-hernan-2020-what-if-ch8-selection-bias](../sources/src-hernan-2020-what-if-ch8-selection-bias.md), for case-control biases credited to Berkson; the entry also calls its bias Berkson's bias | [selection-bias](../concepts/selection-bias.md) |
| Prevalence-incidence (Neyman) bias | Severe or mild cases are missed | selection | [src-hernan-2020-what-if-ch8-selection-bias](../sources/src-hernan-2020-what-if-ch8-selection-bias.md), as incidence-prevalence bias | [selection-bias](../concepts/selection-bias.md) |
| Referral filter bias | Referral concentrates rarer, more complex or worse cases | not stated | - | none |
| Centripetal bias | Reputation attracts particular patients | not stated | - | none |
| Popularity bias | Publicity changes who seeks care | selection | entry, sheet 21 | none |
| Diagnostic access bias | Access to diagnostic tests is unequal | not stated | entry, sheet 25: advises a sensitivity analysis of whether unequal access confounds the results | none |
| Sampling bias | Sampling leaves out or over-includes groups | selection | entry, sheet 27; [src-griffith-2020-collider-bias-covid](../sources/src-griffith-2020-collider-bias-covid.md), as another name of collider bias | [src-griffith-2020-collider-bias-covid](../sources/src-griffith-2020-collider-bias-covid.md) |
| Volunteer bias | Volunteers differ from the target population | selection | [src-hernan-2020-what-if-ch8-selection-bias](../sources/src-hernan-2020-what-if-ch8-selection-bias.md) | [selection-bias](../concepts/selection-bias.md) |
| Non-response bias | Responders differ from non-responders | selection | [src-hernan-2020-what-if-ch8-selection-bias](../sources/src-hernan-2020-what-if-ch8-selection-bias.md) | [selection-bias](../concepts/selection-bias.md) |

### Group 4: conduct of trials

Group page, to which the sheet numbers refer: [src-catalogue-of-bias-2026-g04-conduct-of-trials](../sources/src-catalogue-of-bias-2026-g04-conduct-of-trials.md)

| Entry | What goes wrong | Structural class | Who states it | Page of this vault |
|---|---|---|---|---|
| Allocation bias | Allocation differs systematically between groups | confounding or selection | both: [src-mansournia-2017-biases-randomized-trials](../sources/src-mansournia-2017-biases-randomized-trials.md), under the Cochrane term selection bias: confounding when prognosis influences assignment, selection when knowledge of the assigned treatment influences recruitment; selection also: blinding entry, sheet 8 | [src-mansournia-2017-biases-randomized-trials](../sources/src-mansournia-2017-biases-randomized-trials.md) |
| Lack of blinding | Knowing the intervention can influence the results | not stated | - | [src-mansournia-2017-biases-randomized-trials](../sources/src-mansournia-2017-biases-randomized-trials.md) |
| Performance bias | Groups receive different additional care | confounding | [src-mansournia-2017-biases-randomized-trials](../sources/src-mansournia-2017-biases-randomized-trials.md): confounding or a biased direct effect; no bias of the intention-to-treat effect | [src-mansournia-2017-biases-randomized-trials](../sources/src-mansournia-2017-biases-randomized-trials.md) |
| Detection bias | Outcomes are determined differently between groups | measurement | [src-mansournia-2017-biases-randomized-trials](../sources/src-mansournia-2017-biases-randomized-trials.md) | [src-nunez-2025-detection-bias-negative-control-outcomes](../sources/src-nunez-2025-detection-bias-negative-control-outcomes.md) |
| Attrition bias | Groups lose participants unequally | selection | [src-mansournia-2017-biases-randomized-trials](../sources/src-mansournia-2017-biases-randomized-trials.md); [src-hernan-2020-what-if-ch8-selection-bias](../sources/src-hernan-2020-what-if-ch8-selection-bias.md) | [selection-bias](../concepts/selection-bias.md) |
| Hawthorne effect | People who know they are observed change behaviour | not stated | - | none |
| Early stopping bias | Stopping early on interim results distorts the estimate | not stated | - | none |
| Wrong sample size bias | Too few or too many participants | not stated | - | none |

### Group 5: measurement by observers and instruments

Group page, to which the sheet numbers refer: [src-catalogue-of-bias-2026-g05-measurement-by-observers-and-instruments](../sources/src-catalogue-of-bias-2026-g05-measurement-by-observers-and-instruments.md)

| Entry | What goes wrong | Structural class | Who states it | Page of this vault |
|---|---|---|---|---|
| Information bias | Information is handled in systematically different ways | measurement | [src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams](../sources/src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams.md) | [src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams](../sources/src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams.md) |
| Misclassification bias | People are put into wrong categories | measurement | [src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams](../sources/src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams.md) | [src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams](../sources/src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams.md) |
| Observer bias | Recorded observations systematically depart from the truth | measurement | [src-mansournia-2017-biases-randomized-trials](../sources/src-mansournia-2017-biases-randomized-trials.md), as another name of detection bias | [src-mansournia-2017-biases-randomized-trials](../sources/src-mansournia-2017-biases-randomized-trials.md) |
| Ascertainment bias | Some people are less likely included | selection or measurement | selection: [src-griffith-2020-collider-bias-covid](../sources/src-griffith-2020-collider-bias-covid.md); measurement: [src-mansournia-2017-biases-randomized-trials](../sources/src-mansournia-2017-biases-randomized-trials.md), as another name of detection bias | [src-griffith-2020-collider-bias-covid](../sources/src-griffith-2020-collider-bias-covid.md) |
| Insensitive measure bias | Outcome measure misses important differences | measurement | entry, sheet 16: can be seen as a subtype of information bias | none |
| End-digit preference bias | Values are rounded to preferred digits | measurement | entry, sheet 21: can misclassify people | none |
| Regression dilution bias | Imprecise exposure measurement weakens the association | measurement | entry, sheet 24: imprecise measurement; [src-hutcheon-2010-random-measurement-error-regression-dilution](../sources/src-hutcheon-2010-random-measurement-error-regression-dilution.md) | [src-hutcheon-2010-random-measurement-error-regression-dilution](../sources/src-hutcheon-2010-random-measurement-error-regression-dilution.md) |
| Repeated peaks bias | Accumulating data are tested repeatedly without adjustment | not stated | entry, sheet 30: can also be a form of data-dredging bias | none |
| Substitution game bias | A surrogate replaces the important endpoint or an exposure | not stated | - | none |

### Group 6: participants' reports and reactions, and how disease comes to light

Group page, to which the sheet numbers refer: [src-catalogue-of-bias-2026-g06-participants-reports-and-reactions](../sources/src-catalogue-of-bias-2026-g06-participants-reports-and-reactions.md)

| Entry | What goes wrong | Structural class | Who states it | Page of this vault |
|---|---|---|---|---|
| Recall bias | Past events are recalled with different accuracy | measurement | [src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams](../sources/src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams.md) | [src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams](../sources/src-hernan-2020-what-if-ch9-measurement-bias-and-noncausal-diagrams.md) |
| Hypothetical bias | Stated and actual behaviour differ | not stated | - | none |
| Unacceptability bias | Unacceptable measurements change response or uptake | not stated | - | none |
| Unacceptable disease bias | Socially unacceptable diseases are under-reported | not stated | entry, sheet 11: a subtype of reporting bias | none |
| Perception bias | Subjective views colour information or interpretation | not stated | - | none |
| Apprehension bias | Worry about observation alters a measurement | not stated | - | none |
| Informed presence bias | Being in the record depends on health | not stated | - | none |
| Unmasking (detection signal) bias | A symptom of an innocent exposure prompts investigation | not stated | - | none |
| Mimicry bias | An innocent exposure causes a benign look-alike disorder | not stated | - | none |

### Group 7: diagnostic accuracy studies

Group page, to which the sheet numbers refer: [src-catalogue-of-bias-2026-g07-diagnostic-accuracy-studies](../sources/src-catalogue-of-bias-2026-g07-diagnostic-accuracy-studies.md)

| Entry | What goes wrong | Structural class | Who states it | Page of this vault |
|---|---|---|---|---|
| Verification bias | Not everyone gets the same reference standard | not stated | - | none |
| Partial reference bias | Only some receive the reference standard | not stated | entry, sheet 4: a type of verification bias | none |
| Differential reference bias | Participants receive different reference tests | not stated | entry, sheet 7: a type of verification bias | none |
| Incorporation bias | Index test forms part of the reference test | not stated | entry, sheet 10: a type of verification bias | none |
| Spectrum bias | Test studied in the wrong patient range | not stated | - | none |
| Review biases | Readers know other results or clinical information | measurement | entry, sheet 16: forms of observer bias, which is classed as measurement in group 5 | none |
| Diagnostic suspicion bias | Knowledge of exposure may influence the diagnostic process | not stated | - | none |
| Previous opinion bias | Earlier assessment may influence the next one | not stated | - | none |

### Group 8: reporting and dissemination

Group page, to which the sheet numbers refer: [src-catalogue-of-bias-2026-g08-reporting-and-dissemination](../sources/src-catalogue-of-bias-2026-g08-reporting-and-dissemination.md)

| Entry | What goes wrong | Structural class | Who states it | Page of this vault |
|---|---|---|---|---|
| Reporting biases | Information is selectively disclosed or withheld | none of these | [src-mansournia-2017-biases-randomized-trials](../sources/src-mansournia-2017-biases-randomized-trials.md): nonstructural; but see "Reporting bias" below | [src-mansournia-2017-biases-randomized-trials](../sources/src-mansournia-2017-biases-randomized-trials.md) |
| Publication bias | Publication depends on the findings | not stated | entry, sheet 6: a type of reporting bias | [tte-rct-benchmarking-and-concordance](tte-rct-benchmarking-and-concordance.md) |
| Outcome reporting bias | Prespecified outcomes are reported selectively | none of these | [src-mansournia-2017-biases-randomized-trials](../sources/src-mansournia-2017-biases-randomized-trials.md), under reporting bias | [src-mansournia-2017-biases-randomized-trials](../sources/src-mansournia-2017-biases-randomized-trials.md) |
| Positive results bias | Positive results are preferred for publication | not stated | - | none |
| Spin bias | Results interpreted more or less favourably than justified | not stated | - | none |
| Data-dredging bias | Unplanned tests are presented as planned | not stated | - | none |
| Language bias | Language of publication may depend on findings | not stated | reporting biases entry, sheet 1: a type of reporting bias | none |
| Citation bias | Some findings are cited too often | not stated | reporting biases entry, sheet 1: a type of reporting bias | none |
| One-sided reference bias | Only supporting works are cited | not stated | - | none |
| Hot stuff bias | Fashionable topics may be judged less critically | not stated | - | none |

### Group 9: judgement, rhetoric and influence

Group page, to which the sheet numbers refer: [src-catalogue-of-bias-2026-g09-judgement-rhetoric-and-influence](../sources/src-catalogue-of-bias-2026-g09-judgement-rhetoric-and-influence.md)

| Entry | What goes wrong | Structural class | Who states it | Page of this vault |
|---|---|---|---|---|
| Confirmation bias | Supporting information is sought and used | not stated | - | [triangulation](../concepts/triangulation.md) |
| Availability bias | Most available information is relied on | not stated | - | none |
| Biases of rhetoric | Persuasion replaces reason and evidence | not stated | - | none |
| All's well literature bias | Alternatives to a dominant theory ignored or downplayed | not stated | - | none |
| White hat bias | A cause seen as good distorts research | not stated | - | none |
| Novelty bias | New interventions tend to look better | not stated | entry, sheet 17: may consist of selection, positive results and other biases | none |
| Industry sponsorship bias | Results tend to support the funder's interests | not stated | - | none |

### Group 10: people and prestige

Group page, to which the sheet numbers refer: [src-catalogue-of-bias-2026-g10-people-and-prestige](../sources/src-catalogue-of-bias-2026-g10-people-and-prestige.md)

| Entry | What goes wrong | Structural class | Who states it | Page of this vault |
|---|---|---|---|---|
| Affiliation bias | Affiliations influence judgement of evidence, whatever its merits | not stated | - | none |
| Eminence bias | Personal reputation influences how claims are judged | not stated | - | none |
| Prestige bias | Perceived prestige sways judgement, whatever the evidence's quality | not stated | - | none |
| Nepotism bias | Relatives or close associates favoured over merit | not stated | - | none |
| Editor bias | Editorial decisions are unfair | not stated | - | none |
| Racial bias | Racial or ethnic prejudice influences research | not stated | - | [src-mesinovic-2026-causal-graph-neural-networks-healthcare](../sources/src-mesinovic-2026-causal-graph-neural-networks-healthcare.md) |

### Where one word has two meanings

- **Confounding.** The Catalogue defines it through a factor associated with exposure and outcome, and also counts a chance imbalance between randomised arms (group 1, sheets 1 and 3). That imbalance is not confounding in the sense of [confounding](../concepts/confounding.md), a bias due to common causes, which randomisation eliminates by design; Mansournia et al. call it chance confounding (see "Allocation bias" below). The adherence and compliance entries call adherence and compliance "a confounding factor", because people who adhere may differ from those who do not in ways that may affect the outcome (group 1, sheets 23 and 27). The healthy user entry says that a causal diagram can help clarify where "conditioning on adherence may introduce bias" (group 1, sheets 16 and 17).
- **Selection bias.** The Catalogue defines it by a systematic difference between the people studied and the population of interest (group 3, sheet 1), and also uses it for channelling bias (group 1, sheet 10) and allocation bias (group 4, sheet 8). Four rows carry the word "selection" on the strength of entries alone: popularity bias and lead time bias, and, beside "confounding", channelling bias and healthy user bias. In this vault selection bias is conditioning on a common effect. In that sense, according to [selection-bias](../concepts/selection-bias.md), selection before treatment assignment, as when volunteers consent before randomisation, does not bias a randomised trial; Mansournia et al. describe a selection bias where recruitment is influenced by knowledge of the assigned treatment (Mansournia et al. 2017 source page, § Results). They also write that "the term selection bias is used with different meanings by trialists and epidemiologists" (Mansournia et al. 2017 source page, § Common confusions).
- **Allocation bias.** In the Catalogue, a systematic difference in how participants are allocated (group 4, sheet 1). For Mansournia et al., another name for chance confounding, a random imbalance (Mansournia et al. 2017 source page, § Identification).
- **Ascertainment bias.** In the Catalogue, some people are more or less likely to be included in the final results; the entry also counts differential recording of outcomes (group 5, sheet 13). Griffith et al. use the term for collider bias, Mansournia et al. for detection bias.
- **Reporting bias.** In group 8, what the parties involved in a study disclose or withhold (sheet 1); in the entry on unacceptable disease, what patients or records report (group 6, sheet 11). The information bias entry counts "reporting bias" among the major types of information bias, without a definition, and lists the entry on reporting biases as related (group 5, sheet 1).

## Connections

- [selection-collider-bias-family](selection-collider-bias-family.md): the mechanism that several of the selection rows share, in depth, with a table of named biases (among them volunteer and non-response bias).
- [confounding](../concepts/confounding.md): confounding as a structure.
- [selection-bias](../concepts/selection-bias.md): selection bias as a structure, with a list of named instances.
- [immortal-time-bias](../pitfalls/immortal-time-bias.md): compares how several sources classify that bias.

## Common confusions

- **Confounding and selection bias** (Disambiguation Dictionary, "Confounding | Selection bias"). Three rows carry both words. For channelling bias and healthy user bias the reason is that the Catalogue says selection where a source page of this vault says confounding; on channelling bias the Dictionary says that the Catalogue's use is not this vault's sense ("Confounding by indication | Channelling (channeling) bias"). Allocation bias can have either structure according to Mansournia et al.: confounding through the assignment, selection through the recruitment.
- **Collider bias by adjustment and by selection** (Disambiguation Dictionary, "Collider bias via covariate adjustment | Collider bias via sample selection"). The row for collider bias stands under selection, but the bias also arises when a common effect is adjusted for.
- **Not stated and none of these.** "None of these" is used only for reporting bias and outcome reporting bias, which Mansournia et al. treat as nonstructural. The information bias entry would put reporting bias under measurement; the table does not follow it, because that entry does not define the term. Publication, language and citation bias, which entries of group 8 call types of reporting bias, are left as not stated, because no page used here gives their class. "Not stated" leaves the question open.

## Open Questions

- Which structure underlies length time bias, stage migration bias and the entries on diagnostic accuracy other than review biases? Neither these entries nor the pages used here say.
- Which of the biases without a page of their own deserve one? Healthy user bias, lead time and length time bias, and early stopping bias are candidates.
