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
last_updated: 2026-12-27
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-26
audited_by: opus-confirming-ci-audit-wf-v1
cross_model_verified_by: codex(GPT-6)
cross_model_verified_on: 2026-12-22
sources:
  - wang2026concordancetargettrial
citation_key: wang2026concordancetargettrial
study_design: methods-paper
doi: 10.1136/bmj-2025-086810
correction_doi: 10.1136/bmj-2026-100303
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1136/bmj-2025-086810](https://doi.org/10.1136/bmj-2025-086810)

# Concordance between target trial emulation and randomised controlled trials: systematic review and meta-analysis

> **Version note.** The article (first published 19 May 2026) was corrected on 22 July 2026 (BMJ 2026;394:e100303, doi 10.1136/bmj-2026-100303). One pair (RESONATE-2, No 50 in the first version; the pairs after it now carry numbers one lower) was excluded, data extraction or transcription errors were corrected, the analyses were re-run and the supplementary appendix was replaced; the notice says that "[t]he main conclusions are unchanged". **This page reports the corrected article.** A source that gives, for all pairs together, 107 pairs from 50 studies, a Pearson coefficient of 0.59 or a ratio of ratios of 0.96 is using the first version. The details of the correction notice given here (date, citation, doi, list of changes and quoted sentence) and the first version's count of 50 studies have not been checked in the cross-model gate, which read only the corrected article and its supplement.

## TL;DR
A **systematic review and meta-analysis** (Wang et al.; *The BMJ* 2026; the vault has no `systematic-review` study-design enum, so this is tagged `methods-paper`) of **106 target trial emulation (TTE)–randomised controlled trial (RCT) pairs** drawn from **49 published benchmarking studies**, quantifying how closely TTEs reproduce the effect estimates of the RCTs they emulate. Across all 106 pairs the authors found **moderate concordance** — Pearson correlation coefficient **0.58 (95% CI 0.43 to 0.69)**, standardised difference agreement **79% (84/106)**, and a summary **ratio of ratios of 0.97 (95% CI 0.92 to 1.03; I²=42%)** — i.e., **no significant systematic difference overall**, but with substantial between-pair heterogeneity. Agreement was markedly higher in the **62 (58%) pairs meeting "close emulation" criteria** (Pearson **0.83**, standardised difference agreement **87% (54/62)**). In exploratory univariate regression, the abstract associates poorer concordance with **imbalanced baseline population characteristics** (differences in age and sex between the emulated cohort and the trial), **delayed treatment effect, and lower outcome-emulation quality**. The authors conclude TTEs achieve moderate concordance that "could be improved by better emulation design," while stating that **well-conducted RCTs remain the gold standard** for establishing causal treatment effects.

## Background
The RCT is considered the strongest form of evidence for evaluating the effectiveness of health interventions, but RCTs are sometimes not feasible owing to ethical, logistical, or resource constraints, so causal inferences are often drawn from observational data. Target trial emulation helps investigators "clearly specify the causal estimand and avoid design related biases (for example, immortal time bias and other selection biases)," and a pragmatic workflow benchmarks an emulation against a high-quality RCT to assess concordance before extending the protocolised design to underrepresented populations (older adults, multimorbidity, pregnancy).

The authors situate their work against prior empirical concordance evidence. A **2023 systematic review of 200 emulation studies** described inconsistent reporting, with **only 58% of emulations fully describing their protocol details**. In **RCT-DUPLICATE**, Wang and colleagues used three US healthcare claims databases to emulate **32 highly selected RCTs**, finding **strong correlation (Pearson's r=0.82)**; in a post hoc analysis restricted to **16 RCTs with closer emulation**, concordance was higher (**r=0.93**). A subsequent secondary analysis by **Heyard and colleagues** of **29 of these 32 pairs** identified **three** of Wang's eight candidate design factors as major sources of discordance: **treatment started in hospital, discontinuation of some baseline treatments at randomisation, and delayed onset of drug effects**. The authors note these earlier findings were based on the **same three claims databases** and a highly selected set of drug-only trials, so whether the concordance patterns generalise across diverse data sources, intervention types, and clinical domains "remains unclear." This review aims to assess concordance comprehensively and quantitatively, and to identify study features that systematically influence emulation success.

## Methods
This is a **PRISMA-reported systematic review and meta-analysis**, prospectively registered (**PROSPERO CRD42024619811**).

- **Searches.** Medline, EMBASE, Scopus, PsycINFO, and Web of Science, for observational studies published **1 January 2010 to 1 October 2025**, using terms such as "emulat* trial" and "target trial"; restricted to English-language articles (full strategy in supplementary appendix 1).
- **Eligibility.** Included observational studies that **explicitly aimed (in the abstract and/or methods) to emulate a benchmarking target RCT of a health intervention**, defined as the use of drugs, surgical procedures, or medical devices, with no restriction on therapeutic area, region, or data source. **Excluded**: emulations of **hypothetical** trials or that did not specify the RCT being emulated; behavioural, lifestyle, policy, financial, or educational interventions; and studies not reporting a ratio outcome as a primary or secondary metric.
- **Screening and extraction.** Two reviewers (CW and DT) independently screened titles/abstracts then full texts, resolving disagreements by consensus. For each pair they extracted study domain, target population, intervention, comparator, and main outcomes, and assessed **six "close emulation" criteria** adapted from Wang/Heyard (comparator-emulation quality, outcome-emulation quality, no mixing of randomisation and discontinuation of baseline maintenance therapy, no start of follow-up in hospital, no selective run-in to one arm, no delayed treatment effect), plus two baseline-comparability characteristics (absolute difference in mean age; difference in sex distribution) and **10 exploratory study-level design features** which, together with three further intervention/control features (dose titration, type of intervention, placebo control), make up the **21 predefined emulation design features** (Table 1).
- **Risk of bias.** RCTs assessed with the **Cochrane RoB 2** tool (five domains); TTEs assessed with **ROBINS-I** (seven domains).
- **Effect measures.** Ratio-type measures were extracted (for example, hazard ratio, risk ratio or odds ratio), so the type of measure varies across pairs.
- **Agreement metrics.** Eight published metrics. The **four binary** metrics: standardised difference agreement (SDA; standardised difference <1.96), estimate agreement (EA; TTE point estimate within the RCT 95% CI), full agreement for statistical significance (FASS; estimates and CIs on the same side of the null), and partial agreement for statistical significance (PASS; meeting pre-specified non-inferiority criteria). The **four continuous** metrics: Pearson coefficient, intraclass correlation coefficient (ICC), relative per-cent deviation of the ratio point estimate, and **ratio of ratios** (RCT as reference; **ratio of ratios >1.0** = TTE found higher odds of the outcome than the RCT, **<1.0** = lower odds). To enable pooling, effect estimates for favourable outcomes (e.g., survival) were converted to unfavourable ones (e.g., mortality).
- **Analysis.** Data were cleaned and analysed in **R version 4.2.0**. A **multilevel (two-level) random-effects model** using the **`metafor`** package incorporated random intercepts at the **study level** and **pair level** to account for clustering and non-independence. The authors used **leave-one-out cross-validation**, subgroup meta-analyses across design strata, **linear mixed-effects models** on the log ratio between TTE and RCT estimates with **Benjamini-Hochberg FDR and Bonferroni** multiple-comparison adjustments, **Bland-Altman plots**, and several sensitivity analyses (excluding outliers, excluding TTEs that used randomised-trial datasets, excluding high-risk-of-bias pairs, excluding RCT-DUPLICATE pairs, excluding pairs with >20% sex-proportion differences, excluding risk-ratio studies, and study-independent subsets retaining one pair per study, the one with the minimum standardised difference or, in a sensitivity analysis, the maximum).

## Identification
Although this is a meta-analysis rather than a primary causal analysis, its inferential logic rests on **benchmarking**: an observational emulation is validated against the known result of the RCT it emulates, so the comparison's interpretability depends on the emulation and the index RCT **targeting the same causal estimand in the same target population**. The authors are explicit that, in benchmarking, "the ideal contrast is an emulation and an index randomised controlled trial that target the same causal estimand and the same target population"; discrepancies in who is studied (e.g., older or sicker patients, or a different sex distribution) "can lead to effect modification or residual confounding that distorts the comparison."

The central interpretive claim is that observed TTE–RCT discrepancies are **primarily driven by misalignment in trial-defining elements** rather than by an intrinsic inability of observational analysis to recover valid effects. Three biases are named in a remark about earlier meta-epidemiological studies, not about the emulations in this review: those studies compare "heterogeneous observational designs, in which key trial defining elements (for example, the estimand, treatment strategies, and time zero) are often implicit or variably implemented", and "[s]uch misalignment can introduce immortal time bias, depletion of susceptibles, and misclassification, sometimes exaggerating or even reversing effects relative to trials". For emulations meant to match an index trial, the Discussion treats three challenges: eligibility criteria and target population; treatment initiation and timing, including time zero (where treatment started in hospital can bring in "immortal time or selection biases"); and fidelity in treatment strategies, comparator conditions and outcome definitions. The authors distinguish **replication** emulations (which aim to reproduce the index trial in the same population) from **population-extension** emulations (which intentionally target a different population, so that different eligibility "is by design, not a flaw", and any discordance "may be explained by differences in the target population or residual bias in the observational study"). Most TTEs carried "some concerns" risk of bias owing especially to deviations from intended interventions and residual confounding, and residual confounding may persist despite multilevel modelling (e.g., from overlapping database and trial data influencing outcome ascertainment). The estimand category (ATT vs ATE) of the included studies was treated only as a moderator and was **not** associated with greater concordance.

## Results
**Search yield and sample.** After de-duplication, **7332 unique records** were screened, and **49 studies** (yielding **106 TTE-RCT pairs**) were included. Most full-text exclusions (**446/541; 82%**, as the text prints it; Fig 1 prints 542) were for hypothetical-trial emulations.

**Pair characteristics.** The vast majority (**99; 93%**) of the 106 pairs examined **drug** interventions, with more than half in **cardiology (43; 41%)** or **oncology (19; 18%)**. **Mortality** and **major adverse cardiovascular events (MACE)** were the most commonly assessed outcomes (**both 29; 27%**). The data source was **claims data** in about half of pairs (**50; 47%**). To emulate randomisation, **matching** was used in **53 (50%)** and **weighting** in **28 (26%)** (as the text prints it; Table 2 prints 29, 27%). Patients in TTEs were on average slightly older and slightly more often male than in the RCTs. Of the 49 studies, **17 (35%)** publicly registered their protocol and **16 (33%)** followed published reporting guidelines — STROBE (n=11), ISPOR (n=3), both STROBE and ISPOR (n=1), or RECORD (n=1). By the "close emulation" criteria, roughly two-thirds of comparator and outcome emulations were rated **good**.

**Risk of bias.** Most TTEs were rated as having **some concerns (39/49; 80%)**, owing especially to deviations from intended interventions and residual confounding; a minority (**six; 12%**) were judged **low risk** and **four (8%)** **serious risk**. Among the RCTs, **45/80 (56%)** were at low risk of bias and the remaining **34 (43%)** had some concerns (chiefly from open-label designs and lack of outcome-assessor blinding); the two counts are given as printed and do not add up to 80.

**Concordance (all pairs).** Most pairs met one or more binary agreement metrics: **standardised difference agreement 84/106 (79%)**, **estimate agreement 73/106 (69%)**, **full agreement for statistical significance 53/106 (50%)**, and **partial agreement for statistical significance 20/41 (49%)**. The **Pearson coefficient was 0.58 (95% CI 0.43 to 0.69)** and the **ICC was 0.54 (95% CI 0.39 to 0.66)**, consistent with moderate correlation. TTE effect estimates were more often **lower (60/106; 57%)** than higher (44/106; 42%) than the corresponding RCT (supplementary table B prints equal estimates for the other two pairs, No 4 and 34; the legend of Fig 2 prints 46 instead of 44), and in **63/106 (59%)** of pairs the percentage deviation of the estimate was **below 20%**. The overall **pooled ratio of ratios was 0.97 (95% CI 0.92 to 1.03)**, with moderate heterogeneity (**I²=42%**); **88/106 (83.0%)** of pairs fell within the predefined concordance range (ratio of ratios **0.70 to 1.43**; the Methods call 0.70 an "arbitrary threshold"), and the Bland-Altman plot showed **92% (98/106)** of pairs within the 95% limits of agreement (Fig 3), with no clear trends in the differences over the range of average ratios. The **MERINO study (number 17)** was an outlier (mortality assessed at 25 days rather than the RCT's 30 days, owing to follow-up limitations).

**Agreement metrics by emulation closeness (Table 3; values as printed, headings and notes shortened):**

| Metric | All (n=106) | Close emulation (n=62) | Study-independent all (n=49) | Study-independent close emulation (n=33) |
|---|---|---|---|---|
| SDA | 84 (79) | 54 (87) | 43 (88) | 31 (94) |
| EA | 73 (69) | 49 (79) | 39 (80) | 29 (88) |
| FASS | 53 (50) | 36 (58) | 25 (51) | 17 (52) |
| PASS | 20/41 (49) | 9/28 (32) | 8/11 (73) | 5/8 (63) |
| Pearson (95% CI) | 0.58 (0.43 to 0.69) | 0.83 (0.73 to 0.89) | 0.64 (0.44 to 0.78) | 0.87 (0.75 to 0.93) |
| ICC (95% CI) | 0.54 (0.39 to 0.66) | 0.81 (0.70 to 0.88) | 0.54 (0.31 to 0.71) | 0.87 (0.76 to 0.93) |

*(SDA = standardised difference agreement; EA = estimate agreement; FASS = full agreement for statistical significance; PASS = partial agreement for statistical significance; ICC = intraclass correlation coefficient. Values are numbers (percentages) unless stated otherwise. Close emulation was met in 62/106 (58%) pairs.)*

**Design features associated with concordance.** In univariate linear mixed-effects regression of differences in log ratios, meeting the close-emulation criteria was associated with better concordance (coefficient **−0.132, 95% CI −0.220 to −0.044; P=0.004**; 0.007 after false discovery rate and 0.094 after Bonferroni correction), and so was the absence of a **delayed treatment effect** (**−0.171, −0.326 to −0.017; P=0.03**; 0.052 and 0.723). Every other univariate coefficient in Table 4 has an interval that includes 0, among them good outcome emulation (P=0.07), sex proportion difference ≤20% (P=0.07), smaller difference in age (P=0.09) and treatment not started in hospital (P=0.11); the abstract nevertheless lists baseline population characteristics and outcome emulation quality, with delayed effect, as associated with concordance. In multivariable stepwise regression (supplementary table D), **delayed treatment effect**, **difference in percentage of sex** and **treatment not started in hospital** were retained (**R²=0.104**, i.e., ~10% of variance explained), and only the absence of a delayed treatment effect is called significantly associated with concordance. The Discussion still describes trials whose treatment was initiated in hospital as "prone to discordant results when emulated". Of the 21 predefined features, the authors report identifying "several key characteristics" that significantly influenced concordance. Features **not** associated with greater concordance (heterogeneity remaining moderate to substantial) included the **estimand category (ATE vs ATT)**, reporting use of any guideline, protocol registration, the corresponding trial design (non-inferiority vs superiority), and the design characteristics.

**Subgroup analyses.** Compared with RCTs, TTEs **consistently underestimated** the effects for **venous thromboembolism (VTE)** (ratio of ratios **0.76, 95% CI 0.58 to 1.00; I²=40%; n=9; P=0.05**) and **MACE** (**0.91, 0.85 to 0.98; I²=35%; n=29; P=0.02**), but **overestimated** **respiratory** outcomes (**1.20, 1.03 to 1.40; I²=40%; n=5; P=0.02**). TTEs based on **claims data** tended to **underestimate** treatment effects (**0.89, 0.81 to 0.98; I²=39%; n=50; P=0.02**). The authors' "underestimated" stands for a ratio of ratios below 1; by the definition in § Methods the emulation's ratio is then lower than the trial's, which for a protective treatment is a larger benefit, not a smaller one (the wiki's reading). By effect measure, "risk ratio based analyses and hazard ratio based analyses yielded comparable results". Among data architectures, emulations using linked data, registries, randomised-trial datasets, and multicountry databases showed higher concordance than those based on standalone claims/EHR data.

**Sensitivity analyses.** Results were robust: the pooled ratio of ratios **varied little, from 0.95 to 1.01**, with all corresponding 95% CIs including the null value of 1.0; heterogeneity varied from **5% to 54%**. **RCT-DUPLICATE supplies 29 of the 106 pairs** (No 53-81); without them the pooled ratio of ratios was 0.97 (0.91 to 1.04; I²=45%; 77 pairs) (Table 5). In the study-independent minimum-standardised-difference subset, pooled estimates remained consistent (**0.99 to 1.01**) with substantially lower heterogeneity (**I²=5–23%**). Leave-one-out cross-validation showed the overall Pearson coefficient was stable, the exception being removal of the MERINO study, which "significantly enhanced the correlation coefficient."

**Single pairs and overlap (Figs 5 and 6; supplementary tables A and B).** Counted by trial name, RCT-DUPLICATE supplies 4 of the 9 venous thromboembolism pairs, 13 of the 29 MACE pairs, 29 of the 50 claims-data pairs and all 5 respiratory pairs, so the respiratory result is RCT-DUPLICATE's alone. Its CAROLINA pair is No 80 and its PRONOUNCE pair No 81. REDUCE-AMI (No 45, MACE) is not one of them; it is the emulation of Matthews et al. 2024 (supplement ref 31), with an RCT estimate of 0.96 (0.79 to 1.16), a TTE estimate of 0.86 (0.64 to 1.23), a standardised difference of 0.57, all three agreement marks as printed, the one for statistical significance although both intervals include 1 (supplementary table B, p. 11), and a ratio of ratios of 0.90 (0.61 to 1.31) (Fig 5, p. 11).

**Comparison with prior literature.** The findings echo and extend earlier meta-epidemiological work: a comprehensive review (Toews/Anglemyer) found only a small difference between observational and RCT estimates (**pooled ratio of ratios 1.08, 95% CI 0.96 to 1.22**), with **23/34 (68%)** comparisons directionally consistent; a covid-19-treatment study found **78%** of observational studies agreed with RCT meta-analyses; whereas Hemkens and colleagues, examining routinely collected data published **before** the corresponding trials, found that observational studies "tended to markedly overestimate treatment effects" (16 comparisons; ratio of ratios for mortality **1.31, 95% CI 1.03 to 1.65; I²=0%**). The review does not say which way that ratio is oriented. The authors describe these earlier meta-epidemiological studies as "broad comparisons across heterogeneous observational designs", whereas the review is limited to explicitly reported emulations, "a protocolised approach". One review reported immortal time bias in **57%** of observational studies and depletion of susceptibles in **44%**. The lower overall correlation here (Pearson **0.58 versus 0.82** in RCT-DUPLICATE) is attributed to broader inclusion of diverse clinical areas and data sources. In two emulations using US Veterans Affairs and Medicare data, the male proportion was **98.8% in the TTE versus 66% in the RCT**, producing poor emulation performance (standardised difference **=2.28 and 2.17; both >1.96**, as the Discussion prints them; the replaced supplementary table B gives 2.09 and 2.24 for these two pairs, No 7 and 8).

## Figures

### Figure 1 (p. 4)
![Figure 1](../source-figures/wang-2026-concordance-tte-rct-meta-analysis/curated/fig-01-page-4.png)

*Figure 1. Study flow diagram.*

*Figure from Wang et al. (2026), [original source](https://doi.org/10.1136/bmj-2025-086810). Reproduced under CC BY 4.0.*

### Figure 2 (p. 7)
![Figure 2](../source-figures/wang-2026-concordance-tte-rct-meta-analysis/curated/fig-02-page-7.png)

*Figure 2. Ratios estimated in target trial emulations and randomised controlled trials.*

*Figure from Wang et al. (2026), [original source](https://doi.org/10.1136/bmj-2025-086810). Reproduced under CC BY 4.0.*

### Figure 3 (p. 8)
![Figure 3](../source-figures/wang-2026-concordance-tte-rct-meta-analysis/curated/fig-03-page-8.png)

*Figure 3. Bland-Altman plot of log ratios in 106 target trial emulation-randomised controlled trial pairs.*

*Figure from Wang et al. (2026), [original source](https://doi.org/10.1136/bmj-2025-086810). Reproduced under CC BY 4.0.*

### Figure 4 (p. 10)
![Figure 4](../source-figures/wang-2026-concordance-tte-rct-meta-analysis/curated/fig-04-page-10.png)

*Figure 4. Subgroup forest plots of ratio of ratios for outcomes, data sources, and disease domain.*

*Figure from Wang et al. (2026), [original source](https://doi.org/10.1136/bmj-2025-086810). Reproduced under CC BY 4.0.*

### Figure 5 (p. 11)
![Figure 5](../source-figures/wang-2026-concordance-tte-rct-meta-analysis/curated/fig-05-page-11.png)

*Figure 5. Forest plot of ratio of ratios for venous thromboembolism and major adverse cardiovascular events.*

*Figure from Wang et al. (2026), [original source](https://doi.org/10.1136/bmj-2025-086810). Reproduced under CC BY 4.0.*

### Figure 6 (p. 12)
![Figure 6](../source-figures/wang-2026-concordance-tte-rct-meta-analysis/curated/fig-06-page-12.png)

*Figure 6. Forest plot of ratio of ratios for mortality and respiratory outcomes.*

*Figure from Wang et al. (2026), [original source](https://doi.org/10.1136/bmj-2025-086810). Reproduced under CC BY 4.0.*

### Figure 7 (p. 13)
![Figure 7](../source-figures/wang-2026-concordance-tte-rct-meta-analysis/curated/fig-07-page-13.png)

*Figure 7. Forest plot of ratio of ratios for stroke, other outcomes, and overall.*

*Figure from Wang et al. (2026), [original source](https://doi.org/10.1136/bmj-2025-086810). Reproduced under CC BY 4.0.*

## Limitations
The authors state several limitations:

- Their assessment of "emulation quality" relied on **predefined criteria and the information reported in each study**, so some relevant biases may not have been captured by the checklist.
- Despite multilevel modelling, **residual confounding may persist** owing to specific factors (for example, overlapping database and trial) that may systematically influence outcome ascertainment.
- They **excluded two eligible emulation studies** that reported only **continuous** outcomes, as their effect measures were not directly comparable with ratio-based metrics.
- Owing to the distribution and limited size of the available sample, they were **unable to do multilevel subgroup analyses across multiple emulation features** simultaneously; several subgroups were small (e.g., respiratory n=5).
- **Selective reporting** is an important consideration: only **35% (17/49)** of TTE studies reported a publicly accessible protocol or registration, which is **not directly analogous to trial registration** and cannot rule out selective non-publication, particularly as all included benchmarking emulations were conducted **after** publication of the index RCT.

## Connections
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) (uses) — the target trial **framework** whose real-world performance this review empirically evaluates; concordance is offered as evidence on "the utility and scope" of TTE across settings.
- [src-pearce-2023-tte-gold-standard-observational-studies](src-pearce-2023-tte-gold-standard-observational-studies.md) — the **critical counterpoint**: Pearce & Vandenbroucke argue TTE is not the universal gold standard and that confounding may be intractable. This review is a productive juxtaposition — it finds **moderate** concordance and likewise affirms that "[w]ell conducted randomised controlled trials remain the gold standard," but reads observed discrepancies as misalignment artefacts "rather than an inherent inability of observational analyses to be valid." (Not a flat contradiction; the two examine different question classes — benchmarking emulations of existing RCTs here, vs intractable-confounding settings such as vaccinated-vs-unvaccinated in Pearce.)
- [src-cashin-2025-target-statement-transparent-reporting-tte](src-cashin-2025-target-statement-transparent-reporting-tte.md) (depends-on) — the **TARGET** reporting statement (this review's ref 71), which the authors say their design-feature findings **complement**; they note only 16/49 (33%) of their included studies and 22% in Hansford used any guidance.
- [src-hansford-2023-reporting-observational-studies-emulating-rcts](src-hansford-2023-reporting-observational-studies-emulating-rcts.md) — the related reporting review of emulation studies (cited twice, as refs 7 and 83), cited for the 22%-used-guidance figure and the inconsistent-reporting backdrop.
- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) — confounding and residual confounding, a key bias the authors caution may persist despite multilevel modelling.
- [src-islam-2026-concordance-discordance-rct-emulated](src-islam-2026-concordance-discordance-rct-emulated.md) — the companion editorial accompanying this review; it relays the figures of the first version (see the version note).
- [target-trial-emulation](../methods/target-trial-emulation.md) · [immortal-time-bias](../pitfalls/immortal-time-bias.md) · meta-analysis — *forward-refs* in part (⚠ MVI-advisory; no page yet for meta-analysis): the method under evaluation, a design-related bias the framework aims to avoid, and the pooling approach used here.

## Common confusions
- **ATE vs ATT** (Disambiguation Dictionary) — the review extracted the **estimand (ATT or ATE)** of each included emulation as one of its 21 design features and found that the estimand **category was not associated with greater concordance** (heterogeneity remained moderate to substantial). ATE and ATT are **different estimands** (`E[Y(1)−Y(0)]` over the whole population vs restricted to the treated), so this null does **not** imply the two estimands are interchangeable — only that, in this benchmarking dataset, whether a study targeted ATE or ATT did not predict how well its estimate matched the RCT.
- **Confounding vs Selection bias** (Disambiguation Dictionary) — the review names problems on both sides of a line that the dictionary draws: **residual confounding** (a shared-cause / open-backdoor problem that the authors say may persist despite multilevel adjustment) and **selection-type and measurement problems**: emulations that see treatment started in hospital only from discharge may introduce "immortal time or selection biases", and poorly captured outcomes raise misclassification. (Depletion of susceptibles is named only for the heterogeneous designs of earlier meta-epidemiological studies; see § Identification.) Treatment starts in hospital that the data miss, and outcome misclassification, are selection/measurement problems, not confounding; conflating them would obscure that they require different remedies (better time-zero alignment and outcome ascertainment vs better confounder control).

## Quotes
> "Among 106 target trial emulation-randomised controlled trial pairs, the Pearson correlation coefficient was 0.58 (95% confidence interval (CI) 0.43 to 0.69), standardised difference agreement was 79% (84/106), and summary ratio of ratios was 0.97 (95% CI 0.92 to 1.03; I2=42%)." (p. 1)

> "This convergence of evidence strengthens the case that, when the goal is to compare an emulation with an existing randomised controlled trial, observed discrepancies are primarily driven by misalignment in trial defining elements, rather than an inherent inability of observational analyses to be valid." (pp. 14-15)

> "Well conducted randomised controlled trials remain the gold standard for establishing causal treatment effects." (p. 15)

> "Current target trial emulations achieve moderate concordance when replicating corresponding target randomised controlled trials." (p. 16)

## Open Questions
- The estimand category (ATE vs ATT) was **not** associated with concordance — is this true robustness, or limited power given small/uneven strata? The authors flag that larger, more diverse datasets are needed for "more granular exploration of effect modifiers."
- The outcome-specific direction of discordance (VTE and MACE **underestimated**, respiratory **overestimated**) is attributed to outcome misclassification, missingness, and time-varying treatment effects — mechanisms that remain to be tested directly rather than inferred.
- The authors call for future work quantifying **how adherence to TARGET checklist items relates to reporting consistency and reproducibility**, and for pre-registration of TTE protocols akin to trial registration.
- How does the companion editorial (batch item #13) frame the policy reading of "moderate concordance" — as cautious optimism for observational evidence, or as a caution against over-reliance?

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

<!--
Tier-1 light review (8 questions): yes / no / unsure(reason)
Q1 source-grounding: yes — every claim traces to wang2026concordancetargettrial (main text + 37pp web-appendix supplement); no external literature introduced beyond what the paper itself cites (RCT-DUPLICATE, Heyard, Anglemyer/Toews, Hemkens, TARGET) and those are reported as the paper reports them.
Q2 out-of-source: yes — no LLM filler; "methods-paper vs systematic-review" enum note is a vault-schema housekeeping statement, not a content claim about the paper.
Q3 term-drift: yes — TTE/RCT/RWE/ratio-of-ratios/standardised-difference-agreement/ATE/ATT used consistently with the Disambiguation Dictionary; ATE vs ATT and Confounding vs Selection bias kept distinct.
Q4 common-confusions: yes — ## Common confusions cites two Disambiguation Dictionary rows (ATE vs ATT; Confounding vs Selection bias), both grounded in the paper's own content.
Q5 quantitative-fidelity: yes — 107 pairs; 50 studies; Pearson 0.59 (0.45–0.70); SDA 79% (85/107); EA 82/107 (77%); FASS 53/107 (50%); PASS 20/41 (49%); pooled RoR 0.96 (0.92–1.01; I²=36%; P=0.10); close-emulation 63/107 (59%), Pearson 0.83 (0.73–0.89), SDA 87% (55/63); Table 3 transcribed verbatim; subgroup RoRs (VTE 0.76, MACE 0.91, respiratory 1.20, claims 0.90) with CIs/I²/n/P; risk-of-bias 40/50, 6, 4, 45/80; regression −0.121 (−0.205 to −0.037), P=0.005; R²=0.092; VA/Medicare male 98.8% vs 66%, SD 2.28/2.17; 7332 records; 445/541 (82%) exclusions — all copied exactly. The forest-plot/Table-2 source extract had column-misalignment artefacts; I therefore used only the clean prose/abstract/Table-3 values and avoided transcribing the displaced subgroup forest-plot table cells.
Q6 negation/qualification: yes — "no significant systematic difference overall," "not associated with," "rather than an inherent inability," "cannot rule out selective non-publication," "by design, not a flaw," and the gold-standard qualifier preserved with original force.
Q7 causal-vs-associational: yes — meta-analytic comparisons reported as "concordance/agreement" and regression findings as "associated with"; the source's "causal estimand"/"establishing causal treatment effects" preserved without upgrade or downgrade; concordance is not framed as proof of validity.
Q8 cross-page-conflict: no — the tension with the ai-verified (not canonical) Pearce commentary is surfaced in ## Connections as a productive juxtaposition; Tier-1 Q8 fires only on contradicting a CANONICAL page, so no ## Knowledge Conflict block inserted.
mantra-hedges: (1) paradigm field OMITTED — the paper is an empirical concordance SR/MA, not a paradigm-advancing methods exposition; though TTE belongs to the Hernán-Robins (Robins) tradition, force-fitting a paradigm enum would over-classify (mirrors the Pearce TTE-commentary exemplar, which also omits paradigm). (2) estimand field OMITTED — the review's own target is "concordance / ratio of ratios," not an enum estimand; ATE/ATT appear only as a non-significant study-level moderator, so neither a scalar nor a [ATE, ATT] array is warranted. (3) "nine key characteristics" reported verbatim from the paper's own count; the paper enumerates specific significant features piecemeal but I did not independently re-derive the nine. (4) companion-editorial wikilink slug (src-islam-2026-editorial-tte-rct-concordance) is a provisional guess marked MVI-advisory.
audit-fix (blind fresh-context, 2026-06-25): findings C=0/M=0/m=2; applied=2; residual=0.
-->
