---
title: "Concordance between target trial emulation and randomised controlled trials: systematic review and meta-analysis"
type: source
tags:
  - TTE
  - RCT
  - RWE
  - target-trial-emulation
  - concordance
  - meta-analysis
  - systematic-review
  - observational
  - pharmacoepidemiology
  - benchmarking
  - confounding
created: 2026-06-25
last_updated: 2026-11-17
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-26
audited_by: opus-confirming-ci-audit-wf-v1
cross_model_verified_by: codex(gpt-6.1-sol)
cross_model_verified_on: 2026-11-17
sources:
  - wang2026concordancetargettrial
citation_key: wang2026concordancetargettrial
study_design: methods-paper
doi: 10.1136/bmj-2025-086810
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-11-17 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1136/bmj-2025-086810](https://doi.org/10.1136/bmj-2025-086810)

# Concordance between target trial emulation and randomised controlled trials: systematic review and meta-analysis

## TL;DR
A **systematic review and meta-analysis** (Wang et al.; *The BMJ* 2026; the vault has no `systematic-review` study-design enum, so this is tagged `methods-paper`) of **107 target trial emulation (TTE)–randomised controlled trial (RCT) pairs** drawn from **50 published benchmarking emulations**, quantifying how closely TTEs reproduce the effect estimates of the RCTs they emulate. Across all 107 pairs the authors found **moderate concordance** — Pearson correlation coefficient **0.59 (95% CI 0.45 to 0.70)**, standardised difference agreement **79% (85/107)**, and a summary **ratio of ratios of 0.96 (95% CI 0.92 to 1.01; I²=36%)** — i.e., **no significant systematic difference overall**, but with substantial between-pair heterogeneity. Agreement was markedly higher in the **63 (59%) pairs meeting "close emulation" criteria** (Pearson **0.83**, standardised difference agreement **87% (55/63)**). Of 21 predefined design features, **nine** significantly influenced concordance; poorer concordance was associated with **imbalanced baseline characteristics, treatment started in hospital, and lower outcome-emulation quality**. The authors conclude TTEs achieve moderate concordance that "could be improved by better emulation design," while stating that **well-conducted RCTs remain the gold standard** for establishing causal treatment effects.

## Background
The RCT is considered the strongest form of evidence for evaluating the effectiveness of health interventions, but RCTs are sometimes not feasible owing to ethical, logistical, or resource constraints, so causal inferences are often drawn from observational data. Target trial emulation helps investigators "clearly specify the causal estimand and avoid design related biases (for example, immortal time bias and other selection biases)," and a pragmatic workflow benchmarks an emulation against a high-quality RCT to assess concordance before extending the protocolised design to underrepresented populations (older adults, multimorbidity, pregnancy).

The authors situate their work against prior empirical concordance evidence. A **2023 systematic review of 200 emulation studies** described inconsistent reporting, with **only 58% of emulations fully describing their protocol details**. In **RCT-DUPLICATE**, Wang and colleagues used three US healthcare claims databases to emulate **32 highly selected RCTs**, finding **strong correlation (Pearson's r=0.82)**; in a post hoc analysis restricted to **16 RCTs with closer emulation**, concordance was higher (**r=0.93**). A subsequent secondary analysis by **Heyard and colleagues** of **29 of these 32 pairs** identified **three** of Wang's eight candidate design factors as major sources of discordance: **treatment started in hospital, discontinuation of some baseline treatments at randomisation, and delayed onset of drug effects**. The authors note these earlier findings were based on the **same three claims databases** and a highly selected set of drug-only trials, so whether the concordance patterns generalise across diverse data sources, intervention types, and clinical domains "remains unclear." This review aims to assess concordance comprehensively and quantitatively, and to identify study features that systematically influence emulation success.

## Methods
This is a **PRISMA-reported systematic review and meta-analysis**, prospectively registered (**PROSPERO CRD42024619811**).

- **Searches.** Medline, EMBASE, Scopus, PsycINFO, and Web of Science, for observational studies published **1 January 2010 to 1 October 2025**, using terms such as "emulat* trial" and "target trial"; restricted to English-language articles (full strategy in supplementary appendix 1).
- **Eligibility.** Included observational studies that **explicitly aimed (in the abstract and/or methods) to emulate a benchmarking target RCT of a health intervention**, defined as the use of drugs, surgical procedures, or medical devices, with no restriction on therapeutic area, region, or data source. **Excluded**: emulations of **hypothetical** trials or that did not specify the RCT being emulated; behavioural, lifestyle, policy, financial, or educational interventions; and studies not reporting a ratio outcome as a primary or secondary metric.
- **Screening and extraction.** Two reviewers (CW and DT) independently screened titles/abstracts then full texts, resolving disagreements by consensus. For each pair they extracted study domain, target population, intervention, comparator, and main outcomes, and assessed **six "close emulation" criteria** adapted from Wang/Heyard (comparator-emulation quality, outcome-emulation quality, no mixing of randomisation and discontinuation of baseline maintenance therapy, no start of follow-up in hospital, no selective run-in to one arm, no delayed treatment effect), plus two baseline-comparability characteristics (absolute difference in mean age; difference in sex distribution) and **10 exploratory study-level design features** which, together with three further intervention/control features (dose titration, type of intervention, placebo control), make up the **21 predefined emulation design features** (Table 1).
- **Risk of bias.** RCTs assessed with the **Cochrane RoB 2** tool (five domains); TTEs assessed with **ROBINS-I** (seven domains).
- **Agreement metrics.** Eight published metrics. The **four binary** metrics: standardised difference agreement (SDA; standardised difference <1.96), estimate agreement (EA; TTE point estimate within the RCT 95% CI), full agreement for statistical significance (FASS; estimates and CIs on the same side of the null), and partial agreement for statistical significance (PASS; meeting pre-specified non-inferiority criteria). The **four continuous** metrics: Pearson coefficient, intraclass correlation coefficient (ICC), relative per-cent deviation of the ratio point estimate, and **ratio of ratios** (RCT as reference; **ratio of ratios >1.0** = TTE found higher odds of the outcome than the RCT, **<1.0** = lower odds). To enable pooling, effect estimates for favourable outcomes (e.g., survival) were converted to unfavourable ones (e.g., mortality).
- **Analysis.** Data were cleaned and analysed in **R version 4.2.0**. A **multilevel (two-level) random-effects model** using the **`metafor`** package incorporated random intercepts at the **study level** and **pair level** to account for clustering and non-independence. The authors used **leave-one-out cross-validation**, subgroup meta-analyses across design strata, **linear mixed-effects models** on the log ratio between TTE and RCT estimates with **Benjamini-Hochberg FDR and Bonferroni** multiple-comparison adjustments, **Bland-Altman plots**, and several sensitivity analyses (excluding outliers, excluding TTEs that used randomised-trial datasets, excluding high-risk-of-bias pairs, excluding RCT-DUPLICATE pairs, excluding pairs with >20% sex-proportion differences, excluding risk-ratio studies, and study-independent subsets retaining one pair per study).

## Identification
Although this is a meta-analysis rather than a primary causal analysis, its inferential logic rests on **benchmarking**: an observational emulation is validated against the known result of the RCT it emulates, so the comparison's interpretability depends on the emulation and the index RCT **targeting the same causal estimand in the same target population**. The authors are explicit that, in benchmarking, "the ideal contrast is an emulation and an index randomised controlled trial that target the same causal estimand and the same target population"; discrepancies in who is studied (e.g., older or sicker patients, or a different sex distribution) "can lead to effect modification or residual confounding that distorts the comparison."

The central interpretive claim is that observed TTE–RCT discrepancies are **primarily driven by misalignment in trial-defining elements** — eligibility, time zero, treatment strategies, comparator conditions, and outcome definitions — rather than by an intrinsic inability of observational analysis to recover valid effects. Misalignment can introduce **immortal time bias, depletion of susceptibles, and misclassification**, "sometimes exaggerating or even reversing effects relative to trials." The authors distinguish **replication** emulations (which aim to reproduce the index trial in the same population) from **population-extension** emulations (which intentionally target a different population, so that different eligibility "is by design, not a flaw", and any discordance "may be explained by differences in the target population or residual bias in the observational study"). They also caution that concordance is **not** proof of unconfoundedness: most TTEs carried "some concerns" risk of bias owing especially to deviations from intended interventions and residual confounding, and residual confounding may persist despite multilevel modelling (e.g., from overlapping database and trial data influencing outcome ascertainment). The estimand category (ATT vs ATE) of the included studies was treated only as a moderator and was **not** associated with greater concordance.

## Results
**Search yield and sample.** After de-duplication, **7332 unique records** were screened, and **50 studies** (yielding **107 TTE-RCT pairs**) were included. Most full-text exclusions (**445/541; 82%**) were for hypothetical-trial emulations.

**Pair characteristics.** The vast majority (**100; 93%**) of the 107 pairs examined **drug** interventions, with more than half in **cardiology (43; 40%)** or **oncology (20; 19%)**. **Mortality** was the most commonly assessed outcome (**30; 28%**), followed by **major adverse cardiovascular events (MACE) (29; 27%)**. The data source was **claims data** in about half of pairs (**50; 47%**). To emulate randomisation, **matching** was used in **53 (50%)** and **weighting** in **28 (26%)**. Patients in TTEs were on average slightly older and slightly more often male than in the RCTs. Of the 50 studies, **17 (34%)** publicly registered their protocol and **16 (32%)** followed published reporting guidelines — STROBE (n=11), ISPOR (n=3), both STROBE and ISPOR (n=1), or RECORD (n=1). By the "close emulation" criteria, roughly two-thirds of comparator and outcome emulations were rated **good**.

**Risk of bias.** Most TTEs were rated as having **some concerns (40/50; 80%)**, owing especially to deviations from intended interventions and residual confounding; a minority (**six; 12%**) were judged **low risk** and **four (8%)** **serious risk**. Among the RCTs, **45/80 (56%)** were at low risk of bias and the remaining **35 (44%)** had some concerns (chiefly from open-label designs and lack of outcome-assessor blinding).

**Concordance (all pairs).** Most pairs met one or more binary agreement metrics: **standardised difference agreement 85/107 (79%)**, **estimate agreement 82/107 (77%)**, **full agreement for statistical significance 53/107 (50%)**, and **partial agreement for statistical significance 20/41 (49%)**. The **Pearson coefficient was 0.59 (95% CI 0.45 to 0.70)** and the **ICC was 0.56 (95% CI 0.42 to 0.68)**, consistent with moderate correlation. TTE effect estimates were more often **lower (60/107; 56%)** than higher (47/107; 44%) than the corresponding RCT, and in **79/107 (74%)** of pairs the percentage deviation of the estimate was **below 20%**. The overall **pooled ratio of ratios was 0.96 (95% CI 0.92 to 1.01)**, with moderate heterogeneity (**I²=36%; P=0.10**); **92/107 (86.0%)** of pairs fell within the predefined concordance range (ratio of ratios **0.70 to 1.43**), and the Bland-Altman plot showed **93.5% (100/107)** of pairs within the 95% limits of agreement. The **MERINO study (number 17)** was an outlier (mortality assessed at 25 days rather than the RCT's 30 days, owing to follow-up limitations).

**Agreement metrics by emulation closeness (Table 3, transcribed verbatim):**

| Metric | All (n=107) | Close emulation (n=63) | Study-independent all (n=50) | Study-independent close emulation (n=34) |
|---|---|---|---|---|
| SDA | 85 (79) | 55 (87) | 44 (88) | 32 (94) |
| EA | 82 (77) | 50 (79) | 42 (84) | 29 (85) |
| FASS | 53 (50) | 36 (57) | 25 (50) | 17 (50) |
| PASS | 20/41 (49) | 9/28 (32) | 8/11 (73) | 5/8 (63) |
| Pearson (95% CI) | 0.59 (0.45 to 0.70) | 0.83 (0.73 to 0.89) | 0.64 (0.45 to 0.78) | 0.87 (0.75 to 0.93) |
| ICC (95% CI) | 0.56 (0.42 to 0.68) | 0.82 (0.72 to 0.89) | 0.56 (0.34 to 0.73) | 0.87 (0.76 to 0.93) |

*(SDA = standardised difference agreement; EA = estimate agreement; FASS = full agreement for statistical significance; PASS = partial agreement for statistical significance; ICC = intraclass correlation coefficient. Values are numbers (percentages) unless stated otherwise. Close emulation was met in 63/107 (59%) pairs.)*

**Design features associated with concordance.** In univariate linear mixed-effects regression of differences in log ratios, meeting the close-emulation criteria was associated with better concordance (coefficient **−0.121, 95% CI −0.205 to −0.037; P=0.005**). In multivariable stepwise regression (supplementary table D), **closer outcome emulation** and **treatment not started in hospital** were retained as associated with concordance (**R²=0.092**, i.e., ~9% of variance explained). Of the 21 predefined features, the authors report identifying **nine** that significantly influenced concordance. Features **not** associated with greater concordance (heterogeneity remaining moderate to substantial) included the **estimand category (ATE vs ATT)**, reporting use of any guideline, protocol registration, the corresponding trial design (non-inferiority vs superiority), and the design characteristics.

**Subgroup analyses.** Compared with RCTs, TTEs **consistently underestimated** the effects for **venous thromboembolism (VTE)** (ratio of ratios **0.76, 95% CI 0.58 to 1.00; I²=40%; n=9; P=0.05**) and **MACE** (**0.91, 0.86 to 0.96; I²=32%; n=29; P<0.001**), but **overestimated** **respiratory** outcomes (**1.20, 1.03 to 1.40; I²=40%; n=5; P=0.02**). TTEs based on **claims data** tended to **underestimate** treatment effects (**0.90, 0.82 to 0.99; I²=38%; n=50; P=0.03**). Among data architectures, emulations using linked data, registries, randomised-trial datasets, and multicountry databases showed higher concordance than those based on standalone claims/EHR data.

**Sensitivity analyses.** Results were robust: the pooled ratio of ratios **varied little, from 0.95 to 1.03**, with all corresponding 95% CIs including the null value of 1.0; heterogeneity varied from **9% to 47%**. In the study-independent minimum-standardised-difference subset, pooled estimates remained consistent (**1.01 to 1.03**) with substantially lower heterogeneity (**I²=9–13%**). Leave-one-out cross-validation showed the overall Pearson coefficient was stable, the exception being removal of the MERINO study, which "significantly enhanced the correlation coefficient."

**Comparison with prior literature.** The findings echo and extend earlier meta-epidemiological work: a comprehensive review (Toews/Anglemyer) found only a small difference between observational and RCT estimates (**pooled ratio of ratios 1.08, 95% CI 0.96 to 1.22**), with **23/34 (68%)** comparisons directionally consistent; a covid-19-treatment study found **78%** of observational studies agreed with RCT meta-analyses; whereas Hemkens and colleagues, examining routinely collected data published **before** the corresponding trials, found observational studies markedly **overestimated** effects (16 comparisons; ratio of ratios for mortality **1.31, 95% CI 1.03 to 1.65; I²=0%**). One review reported immortal time bias in **57%** of observational studies and depletion of susceptibles in **44%**. The lower overall correlation here (Pearson **0.59 versus 0.82** in RCT-DUPLICATE) is attributed to broader inclusion of diverse clinical areas and data sources. In two emulations using US Veterans Affairs and Medicare data, the male proportion was **98.8% in the TTE versus 66% in the RCT**, producing poor emulation performance (standardised difference **=2.28 and 2.17; both >1.96**).

## Limitations
The authors state several limitations:

- Their assessment of "emulation quality" relied on **predefined criteria and the information reported in each study**, so some relevant biases may not have been captured by the checklist.
- Despite multilevel modelling, **residual confounding may persist** owing to specific factors (for example, overlapping database and trial) that may systematically influence outcome ascertainment.
- They **excluded two eligible emulation studies** that reported only **continuous** outcomes, as their effect measures were not directly comparable with ratio-based metrics.
- Owing to the distribution and limited size of the available sample, they were **unable to do multilevel subgroup analyses across multiple emulation features** simultaneously; several subgroups were small (e.g., respiratory n=5).
- **Selective reporting** is an important consideration: only **34% (17/50)** of TTE studies reported a publicly accessible protocol or registration, which is **not directly analogous to trial registration** and cannot rule out selective non-publication, particularly as all included benchmarking emulations were conducted **after** publication of the index RCT.

## Connections
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) (uses) — the target trial **framework** whose real-world performance this review empirically evaluates; concordance is offered as evidence on "the utility and scope" of TTE across settings.
- [src-pearce-2023-tte-gold-standard-observational-studies](src-pearce-2023-tte-gold-standard-observational-studies.md) — the **critical counterpoint**: Pearce & Vandenbroucke argue TTE is not the universal gold standard and that confounding may be intractable. This review is a productive juxtaposition — it finds **moderate** concordance (driven by trial-element alignment) and likewise affirms that "[w]ell conducted randomised controlled trials remain the gold standard," but reads observed discrepancies as misalignment artefacts "rather than an inherent inability of observational analyses to be valid." (Not a flat contradiction; the two examine different question classes — benchmarking emulations of existing RCTs here, vs intractable-confounding settings such as vaccinated-vs-unvaccinated in Pearce.)
- [src-cashin-2025-target-statement-transparent-reporting-tte](src-cashin-2025-target-statement-transparent-reporting-tte.md) (depends-on) — the **TARGET** reporting statement (this review's ref 72), which the authors say their design-feature findings **complement**; they note only 16/50 (32%) of their included studies and 22% in Hansford used any guidance.
- [src-hansford-2023-reporting-observational-studies-emulating-rcts](src-hansford-2023-reporting-observational-studies-emulating-rcts.md) — the related reporting review of emulation studies (cited twice, as refs 7 and 84), cited for the 22%-used-guidance figure and the inconsistent-reporting backdrop.
- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) — confounding and residual confounding, a key bias the authors caution persists despite multilevel modelling.
- [src-islam-2026-concordance-discordance-rct-emulated](src-islam-2026-concordance-discordance-rct-emulated.md) — the companion editorial accompanying this review.
- [target-trial-emulation](../methods/target-trial-emulation.md) · [immortal-time-bias](../pitfalls/immortal-time-bias.md) · meta-analysis — *forward-refs* (⚠ MVI-advisory; analytic pages not yet populated): the method under evaluation, a design-related bias the framework aims to avoid, and the pooling approach used here.

## Common confusions
- **ATE vs ATT** (Disambiguation Dictionary) — the review extracted the **estimand (ATT or ATE)** of each included emulation as one of its 21 design features and found that the estimand **category was not associated with greater concordance** (heterogeneity remained moderate to substantial). ATE and ATT are **different estimands** (`E[Y(1)−Y(0)]` over the whole population vs restricted to the treated), so this null does **not** imply the two estimands are interchangeable — only that, in this benchmarking dataset, whether a study targeted ATE or ATT did not predict how well its estimate matched the RCT.
- **Confounding vs Selection bias** (Disambiguation Dictionary) — the review attributes TTE–RCT discrepancies to **two distinct mechanisms** that the dictionary keeps separate: **residual confounding** (a shared-cause / open-backdoor problem the authors flag as persisting despite multilevel adjustment) and **selection-type and misclassification biases** introduced at time zero by misalignment of trial-defining elements (immortal time bias, depletion of susceptibles, misclassification). Treatment started in hospital and outcome misclassification are selection/measurement problems, not confounding; conflating them would obscure that they require different remedies (better time-zero alignment and outcome ascertainment vs better confounder control).

## Quotes
> "Among 107 target trial emulation-randomised controlled trial pairs, the Pearson correlation coefficient was 0.59 (95% confidence interval (CI) 0.45 to 0.70), standardised difference agreement was 79% (85/107), and summary ratio of ratios was 0.96 (95% CI 0.92 to 1.01; I2=36%)." (p. 1)

> "This convergence of evidence strengthens the case that, when the goal is to compare an emulation with an existing randomised controlled trial, observed discrepancies are primarily driven by misalignment in trial defining elements, rather than an inherent inability of observational analyses to be valid." (p. 12)

> "Well conducted randomised controlled trials remain the gold standard for establishing causal treatment effects." (p. 13)

> "Current target trial emulations achieve moderate concordance when replicating corresponding target randomised controlled trials." (p. 13)

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

## Open Questions
- The estimand category (ATE vs ATT) was **not** associated with concordance — is this true robustness, or limited power given small/uneven strata? The authors flag that larger, more diverse datasets are needed for "more granular exploration of effect modifiers."
- The outcome-specific direction of discordance (VTE and MACE **underestimated**, respiratory **overestimated**) is attributed to outcome misclassification, missingness, and time-varying treatment effects — mechanisms that remain to be tested directly rather than inferred.
- The authors call for future work quantifying **how adherence to TARGET checklist items relates to reporting consistency and reproducibility**, and for pre-registration of TTE protocols akin to trial registration.
- How does the companion editorial (batch item #13) frame the policy reading of "moderate concordance" — as cautious optimism for observational evidence, or as a caution against over-reliance?

