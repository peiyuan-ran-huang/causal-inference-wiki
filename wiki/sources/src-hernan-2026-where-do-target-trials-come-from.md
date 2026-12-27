---
title: "Where Do Target Trials Come From? Specifying the Protocol of a Target Trial When Repurposing Data for Causal Inference"
type: source
tags:
  - TTE
  - target-trial-emulation
  - prespecification
  - observational
  - causal-inference
  - estimand
  - protocol
  - index-trial
  - data-driven-adaptation
  - selective-reporting
  - transparency
  - reproducibility
created: 2026-07-20
last_updated: 2026-12-26
status: cross-verified
sources:
  - hernan2026wheretargettrials
citation_key: hernan2026wheretargettrials
study_design: methods-paper
doi: 10.1097/EDE.0000000000001951
pmid: 41921517
audit_scope: facts-only
audited_on: 2026-07-20
audited_by: CI-wiki-audit-v0.1
cross_model_verified_by: codex(gpt-5.6-sol)
cross_model_verified_on: 2026-07-20
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-07-20 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-26, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1097/EDE.0000000000001951](https://doi.org/10.1097/EDE.0000000000001951) · [PubMed 41921517](https://pubmed.ncbi.nlm.nih.gov/41921517/)

# Where Do Target Trials Come From? Specifying the Protocol of a Target Trial When Repurposing Data for Causal Inference

## TL;DR

When observational data are *repurposed* for causal inference, the target trial protocol cannot generally be written down in advance: it is arrived at by iteratively adapting an initial hypothetical trial (the **index trial**, which operationalizes the original causal question) to what the data turn out to contain. The final causal question therefore depends jointly on the original question and on the available data. Because full prespecification of the *protocol* is generally infeasible, the authors argue that transparency should be sought by *documenting the adaptation process* — index-trial protocol, each data-driven adaptation, and the argument defending it. This is not a rejection of prespecification as such: the paper's own closing position is that the rules guiding the adaptive process would ideally be prespecified.

## Background

In the target trial framework, investigators may translate a causal question into the protocol of a hypothetical randomized trial and then attempt to emulate that trial by mapping the observational data onto each protocol component; this makes the causal estimand explicit and prevents common design-related biases ([src-hernan-2025-target-trial-framework-why-when](src-hernan-2025-target-trial-framework-why-when.md), the paper's reference 1).

The paper's starting observation is presentational rather than technical: when describing applications of the framework, *"it often appears as though investigators knew the protocol of the target trial from the start of the investigation"* (p. 282). In practice, the authors say, the protocol typically has to be developed iteratively until it is fully specified. The paper sets out to describe that process and to draw out its consequences for prespecification, permissible data inspection, and reporting.

## Methods

This is a conceptual methods paper (journal section: *Review Article*); it reports no data, no analysis, and no numerical results. Its argument is carried by two worked hypothetical examples.

The process begins by declaring a causal question and proposing the protocol of a hypothetical trial — the **index trial** — that closely matches it. Importantly for how the term is read elsewhere, the paper notes that the index trial *"may be proposed based on background knowledge or based on the design of an actual ongoing or completed trial"* (p. 283).

### Running example 1 — adaptation of the protocol to what the data contain

An investigator wants to compare three treatment strategies on the risk of ischemic stroke, and specifies an initial protocol *before* having access to the data. Three components are then successively revised as the data are examined:

| Protocol component | Index trial (original question) | Target trial (after adaptation) | What the data constrained |
|---|---|---|---|
| Treatment strategies | Three strategies A, B and C | Only A and B | Nobody in the population received strategy C |
| Eligibility criterion | "glomerular filtration rate (GFR) >60 mL/min/1.73 m²" | "no history of stage 3 or higher chronic kidney disease" | No GFR determinations; only an indicator of stage 3+ chronic kidney disease |
| Outcome | Incident diagnosis of ischemic stroke | Any stroke | Available information cannot distinguish ischemic stroke from other types |

The paper is explicit that each revision is a decision, not an automatic substitution: at each step the investigators must judge whether the original component is essential to them or whether the modified question is still of interest. The choice is presented as conditional rather than prescribed: if the causal question "revolves mostly around treatment C", *"we may conclude that the target trial emulation cannot proceed"* and decide to search for another database in which some individuals do receive treatment C; if, on the other hand, a causal question not involving C is still of interest, the protocol can be modified to compare A and B (pp. 282–283). Separately, the paper notes that where the data-fitting modifications are unacceptable — because the resulting estimand no longer answers a question of sufficient interest to decision makers — investigators may look for another data source *or collect novel data* that contain the required information (p. 283).

The authors also note a consequence of this constraint for the *character* of the resulting trial: when routinely collected health data are used, the target trial is generally a trial with pragmatic features, in which for example the assigned strategies are known to both participants and investigators and do not include a placebo (p. 283).

### Running example 2 — adaptation reaching the identifying assumptions

Treatments A and B are used interchangeably among people with normal blood pressure, but among people with high blood pressure A is given preferentially to those with the highest values. *If* high blood pressure increases the risk of stroke, these differences *may lead to* confounded effect estimates in unadjusted comparisons, so the investigators propose adjusting for baseline blood pressure. They then learn the dataset holds only an *indicator* of high blood pressure, not measurements, so that adjustment is unavailable; they may instead restrict the analysis to individuals with normal blood pressure, if they believe there is no confounding by blood pressure in that group.

The point the authors draw is that the identifying assumption is here purchased by a change to the causal question: the assumption of no unmeasured confounding by blood pressure *is justified by adding the new eligibility criterion "no high blood pressure," which changes the causal question* (p. 283). The iterative character of specification therefore extends to the choice of identifying assumptions, which may in turn drive further modification of the estimand.

### Two purposes of eligibility criteria

The second example is used to separate what the authors call *"at least two purposes"* eligibility criteria serve in observational emulations: (1) specifying the target population of interest, and (2) improving comparability between treatment groups. The authors state that the second purpose *does not apply to randomized trials*, because baseline comparability there is expected by virtue of randomized assignment. They add that in both randomized trials and their emulations, eligibility criteria may serve further purposes such as selecting populations with better retention or treatment adherence (p. 283).

### Know your data

The paper devotes a named section to data familiarity. Because investigators repurposing observational data have no control over the data generation process, *"the data largely determine the protocol of the target trial"* (p. 284), and complete specification of an emulatable protocol is *"usually not possible without knowledge about the data that will be used to emulate it"* (p. 284). The authors add that prior familiarity *"may shorten the iterative process"*, but that *"regardless of when it was acquired, knowledge about the existing data is required"* (p. 284). Assessing whether a dataset is fit for the question therefore requires understanding how the data were generated, collected and assembled: with electronic medical records this means knowing clinical workflows (which the authors note *"probably vary over time and across settings"*), idiosyncratic coding practices, and database software versions. Their worked example is a diagnostic code — is a *"stroke"* code recorded when a physician confirmed the diagnosis, or when one suspected it and ordered a test? They add a further prompt: is it possible that some diagnoses were not coded but entered instead as free text in the physician's notes, so that the information needs separate retrieval? (p. 284).

### What may be inspected

The paper proposes a graded, but explicitly unsettled, position on permissible data examination:

- **Uncontroversial** — acquiring information about the structure of the dataset (e.g., a data dictionary describing variables, coding and completeness).
- **Typically acceptable** — exclusively examining the distribution of potential eligibility criteria.
- **Unacceptable** — obtaining treatment–outcome associations, *if* investigators end up designing target trials around the strongest associations.
- **Proposed partial safeguards** — an outcome-blind approach (decisions made on a dataset without outcome data), which the paper presents not as its own proposal but as *"A longstanding recommendation"*, citing its reference 12; or alternatively a treatment-blind approach (some decisions made on a dataset without data on treatment). The paper gives the cost of the outcome-blind approach explicitly (outcome data are themselves important, for learning event frequencies, including outcomes with more information, and identifying outcome predictors as candidate adjustment variables) and notes that both may be impractical in complex databases with multiple proxies of outcome and treatment.

The authors do not present this as settled practice: they state that a consensus still *needs to be developed* about acceptable forms of data inspection and about their practical implementation and reporting (p. 286).

## Identification

Identification is treated here as something that the specification process can *shape*. The paper's substantive identification content is:

- **No unmeasured confounding** (by blood pressure) is the identifying assumption worked through in example 2. Critically, it is not established by better adjustment but by narrowing the population (restriction to normal blood pressure, if the investigators believe that there is no confounding by blood pressure in that group), so the assumption is made plausible at the cost of changing the estimand ([conditional-exchangeability](../assumptions/conditional-exchangeability.md)).
- The paper states that the iterative nature of specification-emulation **extends to the choice of identifying assumptions**, which may then lead to additional modification of the causal estimand (p. 283). The assumption set may thus change after the data have been inspected.
- Where the analysis targets a **per-protocol** effect, the authors note that examination of the data may guide the choice of adjustment variables and adjustment procedures; they place this alongside analyses of randomized trials that do not follow the intention-to-treat principle, and intention-to-treat analyses with substantial loss to follow-up requiring adjustment for potential selection bias (p. 285). The source attaches a safeguard to exactly this passage: *"In all these cases, prespecification of the rules that will be used to adapt the analysis to the data help preserve the validity of the statistical inferences"* (p. 285; "help" as printed). This is the analysis-level instance of the paper's two-level position on prespecification.

The paper does not state or derive formal identification conditions (no positivity/consistency/exchangeability triad is set out, and no counterfactual notation or causal diagram appears).

## Results

No empirical results: the paper reports no data, no estimates, and no numerical findings. Its conclusions are conceptual, and the load-bearing ones are:

1. The protocol of an emulatable target trial is constrained by the available data, so the final causal question depends on both the original question and the data.
2. Full prespecification of an emulated target trial protocol is generally infeasible.
3. Because data-driven adaptations are a feature of protocol development, it may be preferable **not** to call them "protocol amendments", a term that may suggest *to some* that a mistake was made and needs fixing.
4. Insisting on prespecification might turn out to be counterproductive, and ineffective at preventing selective reporting, if it pressures investigators to, *intentionally or unintentionally*, conceal data exploration that preceded specification.
5. Different investigators using the same data can be expected to specify different target trials, and investigators may specify alternative protocols deliberately, to gauge the sensitivity of estimates to the data-driven compromises.
6. Prespecification of the *protocol* is held to be not generally possible; prespecification of the *process* is not ruled out. Having argued that the protocol cannot generally be prespecified, the paper's penultimate sentence states that *"Ideally, the rules that guide this adaptive process would be prespecified"* (p. 286). The position is therefore two-level, and the paper is not anti-prespecification as such — the claim about protocol prespecification is primarily one of feasibility rather than of desirability, with one normative corollary, stated in item 4 above: insisting on prespecification might be counterproductive if it leads investigators to conceal prior data exploration.

One approach that the paper proposes for reporting is to describe (1) the components of the index trial protocol, (2) the data-driven adaptations that produced the target trial protocol, and (3) the arguments used in defense of each adaptation — with future expansions of TTE reporting guidelines suggested as a possible vehicle (p. 285).

## Figures

### Figure 1 (page 284)
![Figure 1](../source-figures/hernan-2026-where-do-target-trials-come-from/raw/fig-01-page-3.png)

*Figure 1. The protocol of the index trial posing the original causal question is adapted to the available data until it becomes the protocol of the emulatable target trial posing a modified causal question. Source: Hernán et al. (2026), Where Do Target Trials Come From?, p. 284.*

*Figure from Hernán et al. (2026), [original source](https://doi.org/10.1097/EDE.0000000000001951). © its authors or publisher; not covered by this repository's licence.*

> **Figure content beyond the caption** (wiki-side reading of the figure image, not source prose — flagged per the caption-provenance convention): the diagram shows the index trial on the left opening out through a wedge labelled "Adaptations to data" — the wedge is narrow at the index trial and fans out to the right — to a *set* of target trials: "Target trial #1" labelled **Main analysis**, with "Target trial #2", "Target trial #3", "…" braced as **Sensitivity analyses**, along a left-to-right axis labelled "Emulatability (as judged by investigators)". The one-to-many structure and the emulatability axis are carried by the figure, not by its caption. The body text that investigators "may specify alternative trial protocols to gauge the sensitivity of the effect estimates to the required data-driven compromises" (p. 284) grounds the *one-to-many* reading only. What is figure-only is the placing of the index trial and of the target trials along an axis of emulatability (the target trials stand one below the other, not in an order along that axis); emulatability as a property judged by investigators is itself stated in prose — "investigators may argue over whether a particular target trial is emulatable" (p. 283).

## Limitations

The authors do not include a limitations section. The following are limits and open problems **stated in the paper's own voice**:

- The permissible-inspection boundary is unresolved: a consensus "needs to be developed" about acceptable forms of data inspection and their implementation and reporting (p. 286).
- Outcome-blind or treatment-blind examination "may only be adequate for emulations that can be done with simple datasets", and setting aside outcome or treatment information "may not be practical" in complex databases with multiple proxies of outcome and treatment (p. 285).
- Validation studies of data quality are "uncommon because they are resource-intensive and time-consuming", and privacy considerations sometimes prevent linkage to other data sources (p. 284).
- Preplanning all necessary modifications may be harder for observational emulations than for adaptive randomized trials, because of the absence of an experimental setting, often complex treatment strategies, and dependence on the team's prior familiarity with the data (p. 285).
- Even with prespecified adaptation rules, "it may not be possible to foresee—and therefore pre-specify procedures to handle—all possible situations that may arise during a complex data analysis"; during the adaptive process of specification, the meaning of "post hoc" analyses can become blurry (p. 285).

## Connections

- [src-hernan-2025-target-trial-framework-why-when](src-hernan-2025-target-trial-framework-why-when.md) (extends) — the paper's reference 1, from the same group and published the previous year (Ann Intern Med 2025;178:402–407); that paper argues why and when the framework helps, this one addresses where the protocol being emulated comes from. (The vault has not established that no intervening paper from this group sits between them, so *immediate predecessor* is not asserted.)
- [src-hernan-2020-what-if-ch22-target-trial-emulation](src-hernan-2020-what-if-ch22-target-trial-emulation.md) — textbook treatment of target trial emulation.
- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) — earlier statement of emulating a target trial with large observational databases.
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) — framework statement in JAMA.
- [src-cashin-2025-target-statement-transparent-reporting-tte](src-cashin-2025-target-statement-transparent-reporting-tte.md) — the TARGET reporting statement. Related but **not** identical to this paper's reference 5, which is the earlier *guideline-development protocol* (Hansford et al., BMJ Open 2023;13:e074626; vault page [src-hansford-2023-target-guideline-development-protocol](src-hansford-2023-target-guideline-development-protocol.md)) — note it is also a different paper from the vault's [src-hansford-2023-reporting-observational-studies-emulating-rcts](src-hansford-2023-reporting-observational-studies-emulating-rcts.md), which is the JAMA Network Open systematic review of reporting practice. The relation is complementary rather than opposed: TARGET governs what a completed emulation must *disclose*, while this paper concerns when in the research process the protocol can be *fixed* — and it suggests that future expansions of TTE reporting guidelines could help structure the reporting of adaptations (p. 285).
- [itt-vs-per-protocol](../comparisons/itt-vs-per-protocol.md) — a per-protocol effect, and intention-to-treat analyses with substantial loss to follow-up that require adjustment for potential selection bias, are named in the paper's discussion of analyses whose specification also depends on data knowledge.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — the no-unmeasured-confounding assumption at issue in example 2.
- [confounding](../concepts/confounding.md) — confounding by blood pressure drives the second example.
- [selection-bias](../concepts/selection-bias.md) — named by the paper in connection with intention-to-treat analyses having substantial loss to follow-up.

## Common confusions

- **Estimand vs Estimator vs Estimate** ([Disambiguation row 12](../../_meta/constitution/disambiguation-dictionary.md#row-12)) — this paper is mainly about how an *estimand* comes to be settled on; it applies similar considerations to the specification of the data analysis (p. 285). Its claim that "the data constrain the investigators' options when specifying the causal estimand" is a claim about the estimand, and should not be read as a claim about estimator choice.
- **Identifiability vs Identifying assumption** ([Disambiguation row 14](../../_meta/constitution/disambiguation-dictionary.md#row-14)) — example 2 turns on an *identifying assumption* (no unmeasured confounding by blood pressure) being made defensible through restriction. The paper does not argue about identifiability as a joint property of an assumption-set and the observed-data distribution.
- **ITT vs Per-protocol** ([Disambiguation row 4](../../_meta/constitution/disambiguation-dictionary.md#row-4)) — both are mentioned, but only in passing (intention-to-treat for analyses with substantial loss to follow-up), as instances where analysis specification may depend on data knowledge. Neither is this paper's estimand; the paper takes no position on which to prefer.
- **Conditional exchangeability vs No unmeasured confounding** ([Disambiguation row 1](../../_meta/constitution/disambiguation-dictionary.md#row-1)) — the paper uses the "no unmeasured confounding" phrasing; per the Dictionary these are operationally equivalent under potential outcomes and alias to the same canonical page.

An additional distinction this paper itself introduces, and which is easy to lose — now **Disambiguation Dictionary row 27** (Index trial vs Target trial), added in schema v2.11 (2026-07-22) and hosted by the [target-trial-emulation](../methods/target-trial-emulation.md) method page's `## Common confusions`: the **index trial** (hypothetical trial matching the *original* causal question) versus the **target trial** (hypothetical, *emulatable* trial posing the *modified* causal question). These are not synonyms, and the paper's main argument is about the passage from the first to the second.

**Scope flag** — "index trial" carries a *different referent* elsewhere in this vault. On pages where an emulation is compared against a real trial ([src-matthews-2024-benchmarking-swedeheart-reduce-ami](src-matthews-2024-benchmarking-swedeheart-reduce-ami.md), where it is a defined term of art, and in passing at [src-wang-2026-concordance-tte-rct-meta-analysis](src-wang-2026-concordance-tte-rct-meta-analysis.md), [src-islam-2026-concordance-discordance-rct-emulated](src-islam-2026-concordance-discordance-rct-emulated.md) and [src-hansford-2026-design-related-biases-target-trial-framework](src-hansford-2026-design-related-biases-target-trial-framework.md)) the index trial is an **actual conducted RCT** whose result an emulation is benchmarked against; here it is a **hypothetical trial**. The senses touch where this paper notes the index trial may be proposed "based on the design of an actual ongoing or completed trial" (p. 283, quoted in `## Methods` above) — but even then the index trial is the hypothetical trial, not the real trial. Disambiguate by asking whether the source registers, enrols, or reports the index trial. Disambiguation **row 27** (Index trial vs Target trial) is scoped to *this* paper's hypothetical sense.

## Quotes

> prespecification of an emulatable target trial protocol is not generally possible because adaptations are expected after inspecting the data (p. 282)

> The protocol of the target trial that we can emulate is constrained by the observational data that we have access to. (p. 283)

> In contrast, investigators repurposing preexisting observational data to emulate a target trial have no control over the data generation process. In this case, the data largely determine the protocol of the target trial. (p. 284)

> Prespecification of protocols of randomized trials is a highly desirable practical approach, but prespecification of protocols of emulated target trials is generally infeasible. (p. 285)

> However, obtaining treatment-outcome associations is unacceptable if investigators end up designing target trials around the strongest associations—a practice that would lead to selective reporting of results with biased postselection inferences. (p. 285)

> That is, we cannot know whether a dataset is "fit-for-purpose" until we examine it. (p. 286)

> Importantly, because those data-driven adaptations are a feature of the process of development of the target trial protocol, it may be preferable not to characterize them as protocol amendments, which might suggest to some that a mistake was made and needs to be fixed. (p. 286)

> In summary, let us encourage investigators to explain where they started, where they ended, and why they did what they did. (p. 286)

## Open Questions

- The paper leaves the permissible-inspection boundary explicitly open, and this is its most consequential gap for practice: three rungs are named — "uncontroversial" (data dictionary), "typically acceptable" (distribution of potential eligibility criteria), and "unacceptable" (treatment–outcome associations, where design follows the strongest associations) — but the ground between the second and third is not adjudicated. What would a workable operational rule look like for a vault-relevant setting such as CPRD?
- The authors point to reference 9 (Weckstein et al., Epidemiology 2025;36:791–801) as "a recent proposal to operationalize" prespecified adaptation rules. Not yet in this vault; worth acquiring if the adaptive-prespecification thread is pursued.
- If different investigators using the same data are expected to specify different target trials, how should a reader compare two published emulations of nominally the same question? The paper raises the multiplicity but does not offer a comparison criterion.
- **Resolved (source-side typo, do not propagate):** the source's reference 12 is printed as "Rosenbaum PR, Rubin DB. The central role of the propensity score in observational studies for causal effects. Biometrika. 1984;70:41–55." The canonical record (Crossref, `10.1093/biomet/70.1.41`, checked 2026-07-20) gives **1983**;70(1):41–55 — volume and page range match exactly, so this is the same paper and the year as printed in the source is an error. Cite it as 1983. The paper is not in `references.bib`.

## Personal Notes

