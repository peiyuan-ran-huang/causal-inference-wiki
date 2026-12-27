---
title: "Causal analyses of existing databases: no power calculations required"
type: source
tags:
  - precision
  - statistical-power
  - meta-analysis
  - significance-testing
  - observational
  - database-research
  - pharmacoepidemiology
  - vaccine-safety
  - research-ethics
  - commentary
created: 2026-07-20
last_updated: 2026-12-27
status: cross-verified
sources:
  - hernan2022causalanalysesexisting
citation_key: hernan2022causalanalysesexisting
study_design: commentary
doi: 10.1016/j.jclinepi.2021.08.028
pmid: 34461211
pmc: PMC8882204
paradigm: Robins
audit_scope: facts-only
audited_on: 2026-07-20
audited_by: CI-wiki-audit-v0.1
cross_model_verified_by: codex(gpt-5.4)
cross_model_verified_on: 2026-07-20
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-07-20 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1016/j.jclinepi.2021.08.028](https://doi.org/10.1016/j.jclinepi.2021.08.028) · [PubMed 34461211](https://pubmed.ncbi.nlm.nih.gov/34461211/)

# Causal analyses of existing databases: no power calculations required

Hernán MA. Causal analyses of existing databases: no power calculations required. *Journal of Clinical Epidemiology*. 2022;144:203-205. doi:10.1016/j.jclinepi.2021.08.028

> **Source-version provenance (read before citing page numbers).** This page was built from the **NIH author-accepted manuscript** (AAM) deposited at PMC8882204, not from the typeset version of record (VOR). The AAM carries running headers reading `Page 2`, `Page 3`, and `Page 4`; the first page bears the HHS Public Access banner instead and carries **no** literal page marker, so `AAM p. 1` locators below are inferred from the pagination sequence rather than read off a marker (each has been checked against the page break). The VOR occupies journal pages 203-205. Because the two paginations do not correspond one-to-one and no VOR copy was consulted, **every page locator in this page is an AAM page (written `AAM p. N`), never a VOR page**. Cite the article as 2022;144:203-205 (per the AAM's own header and CrossRef), but do NOT convert an `AAM p. N` locator into a VOR page number without checking the typeset article. Verbatim quotes below are verbatim *from the AAM*; the AAM's publisher disclaimer states the manuscript "will undergo copyediting, typesetting, and review of the resulting proof before it is published in its final form", so VOR wording may differ.

## TL;DR

Hernán (2022) argues that requiring a statistical-power calculation before granting data access or funding for a causal analysis of an *existing* database is misguided. The argument turns on a conceptual point -- causal effects are numerical quantities to be estimated, not binary signals to be "detected" -- and a practical one: the remedy for imprecise observational estimates is to conduct *more* such analyses and meta-analyze them, not to suppress each one individually. The ethical case for power calculations before a randomized trial that may place participants at risk holds, on the paper's account, in the absence of coordination across trials -- but it does not transfer to analyses of data that have already been collected.

## Background

Observational databases are often used to answer causal questions; electronic health records have long served as a data source for investigations of the effects of medical interventions such as treatments (ref [1], Jick et al. 1980) and vaccines (ref [2], Walker et al. 1987). Before being granted access to data or funding, researchers may be required to prove that the analysis will be sufficiently informative -- a requirement typically articulated as "show that the statistical power of your analysis will be high" (AAM pp. 1-2). Analyses expected to have low power, and hence to generate imprecise estimates, "will not receive the green light" (AAM p. 2). The paper's thesis is that this restrictive attitude toward observational analyses is misguided.

## Methods

This is a conceptual commentary, not an empirical study. The argument proceeds in three movements.

**1. A hypothetical example (AAM p. 2).** Suppose a new COVID-19 vaccine is suspected of causing severe thrombosis in about 1 per million individuals, the suspicion having arisen from reports of unusual thrombotic events among young vaccinees. Pre-approval trials of the vaccine were too small to detect rare adverse events, so large well-designed observational studies are needed. Colleagues with access to the health records of all 6 million people in a health plan decline to conduct the study: "Because you cannot detect such a small increase in risk in a population of 6 million. The study would have very low power."

Hernán's response is terminological before it is statistical: "Detect? Power? Not the right words in this setting. The goal of this analysis is not to 'detect' a causal effect, but to quantify it as unbiasedly and precisely as possible. Causal effects are not binary signals that are either detected or undetected; causal effects are numerical quantities that need to be estimated" (refs [3,4]) (AAM p. 2).

**2. What an imprecise estimate actually licenses (AAM p. 2).** Supposing the analysis is conducted, the paper posits an estimated effect and reads off its interpretation, then shows how pooling changes that interpretation. The illustrative numbers are given in `## Results` below; note they are *hypothetical*, not empirical findings.

The rhetorical pivot is a paired question: "Have we detected an effect? No. Have we not detected an effect? No." (ref [5]) (AAM p. 2). What the analysis has done instead is "identify a range of values of the effect that are very compatible with the data". Because the range is wide, the estimate is "only weakly informative (all we can say is that large harmful effects are much more compatible with the data than preventive effects)". Saying the study is "(grossly) underpowered" is demoted to a paraphrase of that conclusion: "One less direct way to state this conclusion is saying that our study is (grossly) underpowered."

Given the rarity of the event under study, the paper notes that "the 95% confidence interval of almost every observational study will be quite wide" -- from which it draws its central inference: "The solution cannot be refusing to carry out each of those observational analyses with imprecise estimates, but rather to encourage the conduct of many such observational analyses. After several studies become available, we can meta-analyze them and provide a more precise pooled effect estimate" (ref [6], Cochrane Handbook Ch 10) (AAM p. 2).

**3. Observational analyses, randomized trials, and simulation studies (AAM p. 3).** Four further points are made:

- *What a legitimate refusal would look like.* "Refusing to conduct an observational study because 'it'll be underpowered' prevents the accumulation of scientific evidence." The justification to withhold an observational analysis of pre-existing data "cannot be that our estimates will be imprecise, but rather that the question is not important enough, that we are devoting our resources to other important questions, or that no additional evidence is expected from other research groups." Since investigators have no control over whether other groups will conduct their own analyses, "the best we can do is to conduct our own."
- *Coordination.* Where several groups are likely to estimate effects, efforts should ideally be coordinated so results can be easily pooled. As with randomized trials (ref [7], Woodcock & LaVange 2017 on master protocols), investigators "can agree on a master protocol that defines the event of interest (e.g., thrombosis), the eligibility criteria (e.g., age 20–65, no prior comorbidities), the choice of measures (e.g., 28-day risks)…" -- the source's trailing ellipsis marks the list as explicitly open.
- *Observational studies as interim evidence.* Immediately after the coordination proposal the paper adds: "In fact, we can sometimes view our observational studies as provisional evidence while waiting for the results of randomized trials with a coordinated design." Pooled observational estimates are therefore positioned as provisional rather than terminal where coordinated trials are in prospect.
- *The ethical asymmetry.* Randomized trials, unlike observational studies, "are subject to ethical constraints on human experimentation." Individuals invited to participate "need the guarantee that their (possibly risky) participation will produce usable scientific evidence", and because a trial's investigators cannot ensure that others will run similar trials, "the trial must be designed to provide informative results on its own." The paper then restates that requirement in its own preferred vocabulary: "This requirement is usually articulated as 'the trial is adequately powered', though it'd be better articulated as 'the trial will produce estimates with a guaranteed level of precision'." Hence "in the absence of coordination across trials, there is a strong ethical argument for power—or, better, precision—calculations before conducting a randomized trial which may place patients at risk. This ethical argument is not transferable to observational analyses of existing databases." (The superscript reference marker on "precision" in that sentence is ref [8], Rothman & Greenland 2018.)

A separate pragmatic argument closes the section: "truly exact calculations (as opposed to textbook exercises) are impossible when adjustments for measurement error, selection bias, and confounding are required, especially in complex settings with time-varying treatments and confounders." In those cases complex simulation studies would be needed to obtain approximate estimates of precision, "or skip them when designing realistic simulations would take longer than doing the observational analyses" (AAM p. 3).

## Identification

The paper does not develop identification conditions; it *assumes them away*, and says so, resting the worked example on a stated simplifying assumption rather than on argued identification. In setting up the example it stipulates: "(For simplicity, we assume that the analysis is unbiased, e.g., all confounders, if any, are adjusted for, and there is no selection bias and no measurement error.)" (AAM p. 2).

This stipulation is load-bearing for how the paper should be read: the argument is that **imprecision is an estimation-stage problem, not a reason to refuse the analysis**, and its worked example is advanced under an explicit assumption that the identification-stage problems have been solved. The paper's own pragmatic argument separately acknowledges the difficulty of the identification-side adjustments (measurement error, selection bias, confounding, time-varying treatments and confounders) when it explains why exact precision calculations are infeasible (AAM p. 3).

<!-- wiki-voice editorial note (NOT a claim of the source) -->
> **Editorial note (wiki voice, not in the source).** The paper does not discuss what happens when the unbiasedness stipulation fails. Read against the Disambiguation Dictionary's *Identification vs Estimation* row, the natural corollary is that pooling addresses sampling variability only: meta-analyzing several studies that share a common structural bias narrows the interval around the biased quantity rather than recovering the estimand. This corollary is the vault's inference from the paper's own framing, not something Hernán asserts here.

## Results

**This is a conceptual commentary: it reports no empirical results.** There is no study population, no data analysis, and no estimated effect from real data. The numerical values below are *hypothetical figures constructed to illustrate the argument* and must never be cited as findings about COVID-19 vaccines and thrombosis.

Within the hypothetical example (AAM p. 2):

| Scenario | Effect measure | Point estimate | 95% interval | Paper's stated interpretation |
|---|---|---|---|---|
| Single study (6 million people) | Risk ratio | 5.0 | 0.58 to 43 | "Anything between a 42% lower risk and a 43-fold higher risk of thrombosis after vaccination is very compatible with our data." |
| Pooled across 4 studies (three additional groups, each ~6 million, with similar results) | Risk ratio (pooled) | not stated | 1.7 to 14.7 | "Anything between a 70% increased risk and a 15-fold higher risk of thrombosis after vaccination is very compatible with our data." |

The paper writes "95% confidence or compatibility interval" at first use (AAM p. 2), signalling the compatibility-interval reading of the interval that its interpretations then follow. The pooled point estimate is not reported; only the pooled interval is given. The paper's assessment of the pooled result is that it "would be precise enough to guide vaccination policy, especially if alternative vaccines are available" (AAM p. 2).

The magnitude named in the example -- the vaccine is "suspected of causing severe thrombosis in about 1 per million individuals" -- is a stipulated *suspicion* within the scenario, not an estimate and not a stipulated truth.

<!-- no figures extracted; this source is text-only or figure-extract was skipped -->
## Limitations

The paper contains no formal limitations section. The following caveats are stated within the argument itself:

- **The claim is scoped to *existing* data.** The title restricts the subject to "Causal analyses of existing databases"; the abstract and the ethical-asymmetry paragraph of the third section both restrict the conclusion to "observational analyses of existing databases" (AAM pp. 1, 3). The paper explicitly affirms the ethical argument for power or precision calculations before a randomized trial that may place patients at risk; it argues only that this argument does not transfer.
- **Refusal can still be legitimate on other grounds.** The paper lists three admissible reasons to withhold an analysis -- the question is not important enough, resources are committed to other important questions, or no additional evidence is expected from other research groups (AAM p. 3). The argument is therefore conditional on the causal question being important, a qualifier repeated in both the abstract ("If a causal question is important") and the conclusion ("for an important causal question").
- **The pooling remedy depends on others acting.** The paper concedes "we have no control over whether other research groups will conduct their observational analyses" (AAM p. 3); the meta-analytic solution is thus a collective outcome that no single investigator can guarantee.
- **Coordination is presented as an ideal, not a routine.** Master-protocol agreement across groups is described with "we would ideally coordinate our efforts" (AAM p. 3).
- **Exact precision calculations are held to be infeasible, not merely unnecessary.** The pragmatic argument concedes that where one *did* want a pre-analysis precision calculation and adjustments for measurement error, selection bias, and confounding are required, "truly exact calculations ... are impossible" and simulation-based approximation may cost more time than the analysis itself (AAM p. 3).
- **Pooled observational evidence may be provisional, not terminal.** The paper writes that "we can sometimes view our observational studies as provisional evidence while waiting for the results of randomized trials with a coordinated design" (AAM p. 3). The meta-analytic remedy is therefore not presented as a general substitute for coordinated trials where such trials are in prospect.
- **The worked example assumes away all bias.** As noted in `## Identification`, the illustrative numbers presuppose no confounding, no selection bias, and no measurement error (AAM p. 2) -- conditions the paper does not claim are typical.

<!-- wiki-voice editorial note (NOT a claim of the source) -->
> **Editorial note (wiki voice, not in the source).** The paper does not raise publication bias or selective reporting, although its remedy depends on their absence: pooling the observational analyses that happen to reach publication recovers the estimand only if publication is unrelated to the estimates obtained. Hernán's "publish your estimate, encourage others to do the same" is addressed to investigators and does not by itself bind editors. This caveat is the vault's addition, not the paper's.

## Connections

- [src-hernan-2016-does-water-kill](src-hernan-2016-does-water-kill.md) (grounds) -- cited here as ref [4]; its annotation in this paper's reference list states that it "emphasizes that the goal of data analysis for causal inference is to quantify causal effects as validly and precisely as possible, rather than to identify whether something is 'a cause.'" That is the premise this commentary applies to the power-calculation requirement.
- [src-hernan-2018-c-word-scientific-euphemisms](src-hernan-2018-c-word-scientific-euphemisms.md) -- same author, same genre of terminological critique: there, euphemisms that obscure causal intent; here, "detect" and "power" as the wrong vocabulary for an estimation problem.
- [src-hernan-2018-c-word-more-we-discuss](src-hernan-2018-c-word-more-we-discuss.md) -- companion piece to the above in the same exchange.
- [src-labrecque-2026-how-and-when-to-use-causal-and-associational-language](src-labrecque-2026-how-and-when-to-use-causal-and-associational-language.md) -- shares the concern that the language used to report an analysis misrepresents what was estimated; this paper targets detection-vs-estimation language specifically.
- [src-lawlor-2017-triangulation-aetiological-epidemiology](src-lawlor-2017-triangulation-aetiological-epidemiology.md) -- an alternative account of how evidence accumulates across studies; note the contrast, since triangulation deliberately combines studies with *differing* bias structures whereas this paper's remedy is meta-analytic pooling of like with like.
- [src-gutierrez-2025-evidence-triangulation](src-gutierrez-2025-evidence-triangulation.md) -- as above, on evidence accumulation across designs.
- [src-shapland-2024-quantitative-evidence-triangulation](src-shapland-2024-quantitative-evidence-triangulation.md) -- as above; quantitative framework for combining evidence.
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) -- **a different paper by the same first author in the same year**; see `## Common confusions`. Related in that the master-protocol coordination proposed here (shared event definition, eligibility criteria, and measures) is the multi-database analogue of specifying a single target-trial protocol.

## Common confusions

- **Estimand vs Estimator vs Estimate** (Disambiguation Dictionary) -- the estimand leg of this three-way distinction is the paper's central lever; it does not separate estimator from estimate. The framing in which one "detect"s an effect treats the causal effect as a binary signal; the paper insists that "causal effects are numerical quantities that need to be estimated" (AAM p. 2). Once the effect is understood as an estimand, a wide interval is a statement about how precisely a particular sample located that fixed quantity, not evidence that the quantity is absent -- which is why the paper can answer "No" to both "Have we detected an effect?" and "Have we not detected an effect?".
- **Identification vs Estimation** (Disambiguation Dictionary) -- the dictionary's rule that "a parameter can be identified yet poorly estimated (small sample)" is precisely this paper's situation. By stipulating that the analysis in its worked example is unbiased (AAM p. 2), the paper places that example on the estimation side of the hinge: identification is granted, and the only remaining question is sampling variability. This is also the reason, on the vault's reading, that the paper's argument does not license ignoring confounding -- pooling addresses variance, not identification failure (see the editorial note in `## Identification`).
- **Not to be confused with the same author's target-trial-emulation paper of the same year.** [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) is a distinct article with a distinct DOI and a distinct thesis (it is also multi-authored -- Hernán, Wang & Leaf -- whereas this commentary is single-authored). The two overlap only at one point, noted in `## Connections`: the master protocol proposed here is the multi-database analogue of a single target-trial protocol. When citing "Hernán 2022" in this vault, disambiguate by DOI (`10.1016/j.jclinepi.2021.08.028` for this commentary).

## Quotes

> Observational databases are often used to study causal questions. Before being granted access to data or funding, researchers may need to prove that "the statistical power of their analysis will be high". Analyses expected to have low power, and hence result in imprecise estimates, will not be approved. This restrictive attitude towards observational analyses is misguided. (Abstract, AAM p. 1)

> A key misunderstanding is the belief that the goal of a causal analysis is to "detect" an effect. Causal effects are not binary signals that are either detected or undetected; causal effects are numerical quantities that need to be estimated. (Abstract, AAM p. 1)

> Detect? Power? Not the right words in this setting. The goal of this analysis is not to "detect" a causal effect, but to quantify it as unbiasedly and precisely as possible. (AAM p. 2)

> Have we detected an effect? No. Have we not detected an effect? No. What we have done is to identify a range of values of the effect that are very compatible with the data. (AAM p. 2)

> The solution cannot be refusing to carry out each of those observational analyses with imprecise estimates, but rather to encourage the conduct of many such observational analyses. (AAM p. 2)

> It is preferable to have multiple studies with imprecise estimates than having no study at all. (Abstract, AAM p. 1)

> The justification to withhold an observational analysis of pre-existing data cannot be that our estimates will be imprecise, but rather that the question is not important enough, that we are devoting our resources to other important questions, or that no additional evidence is expected from other research groups. (AAM p. 3)

> Thus, in the absence of coordination across trials, there is a strong ethical argument for power—or, better, precision—calculations before conducting a randomized trial which may place patients at risk. This ethical argument is not transferable to observational analyses of existing databases. (AAM p. 3)

> In summary, for an important causal question, analyze your data no matter how imprecise you expect your estimate to be, publish your estimate, encourage others to do the same, and then meta-analyze. The alternative is an unanswered question. (Conclusion, AAM p. 3)

## Open Questions

- The paper's remedy presumes that the studies to be pooled are unbiased, or at least not biased in a shared direction. What safeguards distinguish a meta-analysis that genuinely increases precision from one that narrows a confidence interval around a common structural bias? The paper does not address this, and it is the point at which the triangulation literature ([src-lawlor-2017-triangulation-aetiological-epidemiology](src-lawlor-2017-triangulation-aetiological-epidemiology.md)) takes a different route.
- If pre-analysis power calculations are the wrong gate for database studies, what should funders and data custodians ask for instead? The paper implies the criterion should be the importance of the causal question rather than the expected width of the interval, but it does not operationalize how importance would be assessed or adjudicated.
- The master-protocol proposal (shared event definition, eligibility criteria, and measures) resembles a target-trial protocol specified once and emulated in several databases. How does that interact with the finding that target-trial protocols are typically adapted iteratively to whatever data are actually available (a question taken up directly in [src-hernan-2026-where-do-target-trials-come-from](src-hernan-2026-where-do-target-trials-come-from.md))?
- The paper's publication-side corollary -- "publish your estimate" -- assumes journals will accept imprecise null-compatible results. Whether editorial practice supports this is left open.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->


