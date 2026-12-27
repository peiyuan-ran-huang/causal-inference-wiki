---
title: "Integrating multiple lines of evidence to assess the effects of maternal BMI on pregnancy and perinatal outcomes"
type: source
tags:
  - triangulation
  - MR
  - paternal-negative-control
  - negative-control-exposure
  - pleiotropy
  - meta-analysis
  - pregnancy
  - perinatal
  - BMI
  - observational
created: 2026-11-20
last_updated: 2026-11-21
status: cross-verified
audit_scope: facts-only
audited_on: 2026-11-21
audited_by: CI-wiki-audit-v0.25
cross_model_verified_by: codex(gpt-6.2-sol)
cross_model_verified_on: 2026-11-21
sources:
  - borges2024integratingmultiplelines
citation_key: borges2024integratingmultiplelines
study_design: observational
doi: 10.1186/s12916-023-03167-0
pmid: "38281920"
drafted_by: claude(claude-opus-5-5)
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-11-21 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1186/s12916-023-03167-0](https://doi.org/10.1186/s12916-023-03167-0) · [PubMed 38281920](https://pubmed.ncbi.nlm.nih.gov/38281920/)

# Integrating multiple lines of evidence to assess the effects of maternal BMI on pregnancy and perinatal outcomes

Borges MC, Clayton GL, Freathy RM, Felix JF, Fernández-Sanlés A, Soares AG, Kilpi F, Yang Q, McEachan RRC, Richmond RC, Liu X, Skotte L, Irizar A, Hattersley AT, Bodinier B, Scholtens DM, Nohr EA, Bond TA, Hayes MG, West J, Tyrrell J, Wright J, Bouchard L, Murcia M, Bustamante M, Chadeau-Hyam M, Jarvelin M-R, Vrijheid M, Perron P, Magnus P, Gaillard R, Jaddoe VWV, Lowe WL Jr, Feenstra B, Hivert M-F, Sørensen TIA, Håberg SE, Serbert S, Magnus M, Lawlor DA. *BMC Medicine* 2024;22:32 (received 29 March 2023; accepted 9 November 2023). Open access, CC BY 4.0. PMID 38281920. Borges and Clayton are joint first authors (p. 1). The PDF prints page numbers as "Page N of 14", which equal the PDF page index; locators below use them. Supplementary material: Additional file 1 (Supplementary methods, .docx), Additional file 2 (Supplementary tables, .xlsx) and Additional file 3 (Supplementary figures, .docx). This page draws on the main article; from the supplements it uses only Additional file 3's list of figures and the sheet names of Additional file 2, recorded where used.

## TL;DR

Using data from up to 446,526 women of European ancestry in 14 studies of the MR-PREG collaboration (p. 2), the authors related maternal pre-/early-pregnancy BMI to 20 binary pregnancy and perinatal outcomes (plus four continuous birth traits) with three approaches that have different sources of bias: multivariable regression, two-sample Mendelian randomisation (97 BMI SNPs, inverse variance weighted), and paternal BMI as a negative control exposure (pp. 2-7; Fig. 1). They conclude that their findings "support a causal role for maternal pre-/early-pregnancy BMI on 14 out of 20 adverse pregnancy and perinatal outcomes" (p. 2): higher odds of hypertensive disorders of pregnancy (HDP), gestational hypertension (GH), preeclampsia (PE), gestational diabetes (GDM), pre-labour membrane rupture, induction of labour, caesarean section, large-for-gestational age (LGA), high birthweight, low Apgar score at 1 min and NICU admission, and lower odds of maternal anaemia, small-for-gestational age (SGA) and breastfeeding initiation (p. 10). The findings did not support a relation with perinatal depression; for miscarriage, stillbirth and preterm birth (PTB) the approaches disagreed, and for low birthweight and low Apgar score at 5 min the Mendelian randomisation estimates were too imprecise (p. 10).

## Background

Higher maternal pre-pregnancy BMI is associated with a range of adverse pregnancy and perinatal outcomes, but "whether these associations are causal remains unclear" (p. 1). Trials in pregnancy face ethical and logistical challenges, so most evidence is from conventional observational studies, which "may be confounded by unmeasured or inaccurately measured maternal characteristics, such as socioeconomic position, age, parity, ethnicity, smoking, and alcohol intake" (p. 2). The authors place the study in a triangulation framework (refs 13, 14): findings that agree across approaches with different strengths and limitations support more credible causal inference, while disagreement "could decrease confidence in previous findings or highlight specifics of future research needs" (p. 2). Multivariable regression "might be biased by residual confounding"; Mendelian randomisation is "less prone to such form of confounding but may be biased by weak instruments or unbalanced horizontal pleiotropy" (refs 15, 16); a paternal-BMI negative control can reveal bias because "paternal BMI is unlikely to affect these outcomes, but may be associated with unmeasured confounders in a similar way to maternal BMI" (Fig. 1; refs 17, 18) (all p. 2).

## Methods

**Participants (p. 2; Table 1, p. 4).** Up to 446,526 women in 14 studies in Europe and North America (MR-PREG collaboration, ref 22). Inclusion: information on at least one outcome, singleton birth, no severe known congenital anomaly in the baby, and European ancestry ("since most studies included participants of European descent only or predominantly", p. 2). Table 1 lists ALSPAC, BiB, DNBC-GOYA, DNBC-PTB (controls), EFSOCH, FinnGen (release 8), GEN-3G, Generation R, HAPO, INMA, MoBa, NFBC1966, NFBC1986 and UK Biobank; the maximum number of mothers per study (with data on at least one outcome) ranges from 356 (NFBC1966) to 190,879 (FinnGen) (Table 1; p. 7). Mean maternal BMI ranged from 23.0 to 28.5 kg/m² and mean maternal age from 25 to 31 years across studies (p. 7). Studies marked in Table 1 also contributed Mendelian randomisation analyses adjusted for offspring genotype (ALSPAC, BiB, DNBC-GOYA, DNBC-PTB, EFSOCH, HAPO, MoBa).

**Exposure (p. 2).** Maternal BMI from measured or self-reported weight and height. Weight was collected before pregnancy in eight studies, before 20 weeks of gestation in three, and between 24 and 32 weeks in one (HAPO, Table 1); FinnGen and UK Biobank had no pre- or early-pregnancy BMI and contributed only to Mendelian randomisation (pp. 2, 4).

**Outcomes (p. 3; Table 2, p. 5).** Twenty binary outcomes selected a priori "based on clinical relevance and consensus amongst the study team" (p. 3): miscarriage, stillbirth, HDP, GH, PE, GDM, maternal anaemia, perinatal depression, pre-labour membrane rupture, induction of labour, caesarean section, PTB, LGA, SGA, low birthweight, high birthweight, low Apgar score after 1 min, low Apgar score after 5 min, NICU admission and breastfeeding initiation. Additional analyses examined four continuous traits: birthweight, birth length, ponderal index at birth and gestational age at birth. Related traits were included to maximise the number of contributing cohorts (p. 3). Miscarriage and stillbirth in the index pregnancy were used in the multivariable regression and paternal negative control analyses, and miscarriage and stillbirth in previous pregnancies in the Mendelian randomisation analysis (Table 2, footnote a).

**Covariables (p. 3).** A priori potential confounders: maternal age, parity, education, smoking during pregnancy and alcohol use during pregnancy; offspring sex was added "to improve statistical efficiency given its strong association with some outcomes" (p. 3).

**Effect scale (p. 3).** Odds ratios per SD increase in maternal BMI for binary outcomes; analyses in Stata 17 or R 4.2.1; code at github.com/gc13313/matbmi_preg (pp. 3-4).

**Multivariable regression (p. 4).** Logistic regression with (1) maternal age and offspring sex, and (2) additionally maternal education, parity, smoking and alcohol use during pregnancy where available; model 2 (fully adjusted) is the main analysis. Linear regression for continuous outcomes. Study-specific results pooled by fixed-effect (inverse-variance weighted) meta-analysis "assuming that there is one true effect size underlying all included studies", with DerSimonian and Laird random-effects meta-analysis as a sensitivity analysis (p. 4).

**Two-sample Mendelian randomisation (pp. 4-7; Fig. 2).** 97 SNPs "previously reported to be strongly associated with BMI (P < 5x10−8)" from the GIANT GWAS meta-analysis (ref 62) (p. 4), chosen because, unlike more recent BMI GWAS, its cohorts were largely independent of the included studies, "avoiding potential biases due to sample overlap" (p. 5). SNP-BMI associations from the GIANT meta-analyses of European females (up to 171,977 women; about 0.5% of participants were also in this study) (p. 5). SNP-outcome associations from each contributing study (logistic or linear regression, additive model), meta-analysed per SNP by inverse-variance weighted fixed effects (random effects as sensitivity) (p. 6). For Generation R and INMA only 32 SNPs from an earlier GIANT GWAS (ref 63) were available, of which 12 overlapped with the 97 and were included (Fig. 2 caption, p. 6). Instrument strength by mean F-statistic and total R²; the correlation of SNP-BMI estimates between non-pregnant (GIANT) and pregnant women was also examined (pp. 5-6). Main estimator: IVW. Sensitivity analyses: study-level leave-one-out; between-SNP heterogeneity (Cochran's Q) and directional pleiotropy (MR-Egger intercept); MR-Egger, weighted median and weighted mode; and, for offspring outcomes, IVW repeated with SNP-outcome associations adjusted for offspring genotype, to explore whether IVW estimates "might be biased by genetic confounding" from the foetus inheriting maternal BMI variants (pp. 6-7).

**Paternal negative control (p. 7).** Paternal BMI as a negative control exposure, to explore whether maternal associations "could be explained by residual confounding due to shared familial environment influencing BMI in both partners" (refs 18, 74). Paternal BMI from ALSPAC (N = 2821-6952; father-reported weight and height in the first trimester), Generation R (N = 596-911; measured in the first trimester) and MoBa (N = 39,243-57,170; reported by the mother at 15 weeks). Paternal models were adjusted, where available, for paternal age, number of children, education, smoking and alcohol intake "around the time of their partners' pregnancy", and for the partner's BMI, because of the maternal-paternal BMI correlation "due to assortative mating or shared lifestyle" (refs 74, 75; correlation coefficients 0.17 in ALSPAC to 0.24 in MoBa). Mutually adjusted maternal and paternal estimates were then contrasted; the maternal estimates in this comparison were additionally adjusted for paternal BMI and paternal confounders and restricted to studies with both parents' BMI, so they differ from the main multivariable estimates (p. 7).

## Identification

There is no single identification argument: the paper triangulates three approaches whose key assumptions differ, and states that results agreeing across approaches "strengthen the evidence" (p. 10). Each approach's assumptions, as the paper states them:

- **Multivariable regression**: Fig. 1 marks the confounders with a box for "the assumption of the method that all confounders were accurately adjusted for in the analyses" (p. 3, caption); its stated limitation is that "[b]ias may result due to unobserved confounding or reverse causation" (Fig. 1). The Discussion names "no unmeasured confounding in multivariable regression" (p. 10).
- **Mendelian randomisation**: the "core Mendelian randomisation assumption that any effect of SNPs on the outcomes is fully mediated by maternal BMI" (p. 7), probed with heterogeneity, pleiotropy-robust estimators and offspring-genotype adjustment; the Discussion names "no confounding or horizontal pleiotropy in Mendelian randomisation" (p. 10). Fig. 1 lists bias "if genetic instruments are weak or related to APPOs independently of maternal BMI". Sample overlap was limited by the choice of GWAS (p. 5).
- **Paternal negative control**: paternal BMI "cannot cause APPOs" (Fig. 1, Intuition box), and maternal and paternal analyses share comparable sources of bias; the Discussion names "similar confounding, selection and measurement error between paternal and maternal BMI analyses" (p. 10). Similar maternal and paternal estimates indicate that maternal BMI "is unlikely to be a cause of pregnancy and perinatal outcomes via intrauterine mechanisms assuming comparable sources of biases", while maternal-specific or stronger maternal associations "would support a causal effect of maternal BMI" (p. 7).

The authors add that these assumptions "are often not possible to verify" (p. 10). Linearity of the BMI effect is assumed in all analyses (p. 11; see Limitations).

## Results

**Instruments (p. 9).** For the 97 SNPs with female-specific GIANT data, total R² 2.7% and mean F-statistic 36. SNP-BMI estimates from GIANT females and from the participating cohorts (pre-/early-pregnancy) correlated at r = 0.67 (Additional file 3: Supplementary Fig. 2).

**Case numbers (p. 7; Table 2, p. 5).** Cases ranged from 107 (miscarriage in the index pregnancy) to 78,472 (breastfeeding initiation). Table 2's sample sizes, as printed (N, N cases, % cases): miscarriage, index pregnancy 91,757, 107, 0.12%; miscarriage, previous pregnancies 376,434, 70,181, 15.71%; stillbirth, index 91,942, 292, 0.32%; stillbirth, previous 174,440, 4613, 2.58%; HDP 416,803, 26,867, 6.06%; GH 406,103, 17,607, 4.16%; PE 401,184, 9827, 2.39%; GDM 446,526, 14,338, 3.11%; maternal anaemia 92,002, 2425, 2.57%; perinatal depression 113,614, 9320, 7.58%; pre-labour rupture of membranes 249,265, 19,339, 7.20%; induction of labour 114,075, 17,351, 13.20%; caesarean section 204,093, 27,967, 12.05%; PTB 261,473, 14,090, 5.11%; LGA 118,667, 12,386, 9.45%; SGA 118,667, 8958, 7.02%; low birthweight 247,716, 14,964, 5.70%; high birthweight 239,460, 8142, 3.29%; low Apgar at 1 min 98,868, 5760, 5.51%; low Apgar at 5 min 99,434, 1167, 1.16%; NICU admission 93,522, 8262, 8.12%; breastfeeding initiation 94,116, 78,472, 45.47%. Continuous outcomes: birthweight 326,537; birth length 95,649; ponderal index 95,562; gestational age 118,723. (Transcribed from the page render; see Limitations for an arithmetic note on the % column.)

**Main estimates, binary outcomes (Figs. 3 and 4, p. 8).** Odds ratios per 1-SD increment in BMI, with 95% CI and the number of studies, transcribed from page renders of the figures (the values are printed in the figure images, not in the PDF text layer). Panel A: fully adjusted multivariable regression (MVR) and IVW Mendelian randomisation (MR). Panel B: mutually adjusted maternal MVR and the paternal negative control (PNC), each adjusted for the other parent's BMI.

| Outcome | A: MVR (studies) | A: MR (studies) | B: maternal MVR (studies) | B: PNC (studies) |
|---|---|---|---|---|
| Miscarriage | 1.49 [1.27; 1.74] (2) | 0.99 [0.94; 1.05] (4) | 1.44 [1.19; 1.73] (2) | 1.05 [0.83; 1.33] (2) |
| Stillbirth | 1.40 [1.26; 1.55] (2) | 1.02 [0.85; 1.23] (3) | 1.38 [1.23; 1.54] (2) | 1.04 [0.91; 1.19] (2) |
| Hypertensive disorders of pregnancy | 1.66 [1.63; 1.69] (7) | 1.58 [1.40; 1.79] (9) | 1.65 [1.61; 1.69] (3) | 1.03 [1.01; 1.06] (3) |
| Gestational hypertension | 1.67 [1.63; 1.70] (7) | 1.59 [1.38; 1.83] (9) | 1.66 [1.61; 1.70] (2) | 1.01 [0.98; 1.04] (2) |
| Pre-eclampsia | 1.60 [1.55; 1.66] (8) | 1.47 [1.24; 1.75] (10) | 1.59 [1.53; 1.66] (3) | 1.08 [1.04; 1.13] (3) |
| Gestational diabetes | 1.69 [1.61; 1.78] (8) | 1.47 [1.19; 1.81] (10) | 1.71 [1.59; 1.84] (2) | 1.09 [1.00; 1.20] (2) |
| Maternal anaemia | 0.80 [0.76; 0.84] (2) | 0.80 [0.62; 1.04] (2) | 0.80 [0.75; 0.85] (2) | 1.01 [0.95; 1.07] (2) |
| Perinatal depression | 1.02 [0.98; 1.05] (2) | 0.98 [0.83; 1.15] (3) | 1.02 [0.98; 1.07] (2) | 1.01 [0.96; 1.06] (2) |
| Pre-labour rupture of membranes | 1.12 [1.10; 1.15] (3) | 1.12 [1.00; 1.25] (4) | 1.13 [1.10; 1.16] (2) | 1.00 [0.98; 1.03] (2) |
| Induction of labour | 1.31 [1.28; 1.34] (7) | 1.36 [1.22; 1.53] (8) | 1.29 [1.26; 1.32] (3) | 1.04 [1.02; 1.07] (3) |
| Caesarean section | 1.33 [1.30; 1.35] (10) | 1.12 [1.02; 1.24] (12) | 1.31 [1.28; 1.34] (3) | 1.04 [1.01; 1.07] (3) |
| Preterm birth | 1.08 [1.05; 1.12] (10) | 0.91 [0.81; 1.02] (12) | 1.09 [1.04; 1.14] (2) | 1.05 [1.00; 1.09] (2) |
| Small for gestational age | 0.79 [0.77; 0.82] (11) | 0.76 [0.64; 0.91] (12) | 0.79 [0.76; 0.82] (3) | 0.98 [0.94; 1.01] (3) |
| Large for gestational age | 1.46 [1.43; 1.49] (11) | 1.51 [1.27; 1.81] (12) | 1.45 [1.41; 1.49] (3) | 1.03 [1.00; 1.06] (3) |
| Low birth weight | 0.83 [0.78; 0.89] (11) | 0.80 [0.59; 1.09] (12) | 0.82 [0.73; 0.92] (3) | 0.97 [0.87; 1.07] (3) |
| High birth weight | 1.46 [1.42; 1.50] (11) | 1.63 [1.29; 2.07] (12) | 1.48 [1.42; 1.54] (3) | 1.07 [1.02; 1.11] (3) |
| Low Apgar score at 1 minute | 1.24 [1.20; 1.27] (8) | 1.17 [0.97; 1.41] (8) | 1.24 [1.19; 1.28] (3) | 1.00 [0.96; 1.04] (3) |
| Low Apgar score at 5 minutes | 1.16 [1.09; 1.23] (8) | 1.20 [0.81; 1.78] (8) | 1.09 [1.00; 1.18] (3) | 1.02 [0.94; 1.12] (3) |
| NICU admission | 1.21 [1.18; 1.24] (6) | 1.29 [1.09; 1.52] (6) | 1.20 [1.17; 1.24] (2) | 1.02 [0.99; 1.06] (2) |
| Breastfeeding initiation | 0.92 [0.90; 0.94] (4) | 0.80 [0.70; 0.92] (4) | 0.92 [0.89; 0.94] (2) | 0.98 [0.96; 1.01] (2) |

The abstract's worked example: gestational hypertension, multivariable regression "OR = 1.67; 95% CI = 1.63, 1.70 per standard unit in BMI", Mendelian randomisation "OR = 1.59; 95% CI = 1.38, 1.83", and paternal BMI "OR = 1.01; 95% CI = 0.98, 1.04" (p. 1).

**As the authors summarise them (pp. 7-9).**

- Multivariable regression: maternal BMI was associated with 19 of the 20 binary outcomes; higher BMI with higher risk of miscarriage, stillbirth, HDP, GH, PE, GDM, pre-labour membrane rupture, induction of labour, caesarean section, PTB, LGA, high birthweight, low Apgar at 1 and at 5 min, and NICU admission, and with lower likelihood of maternal anaemia, an SGA or low-birthweight baby and breastfeeding initiation; "little evidence" for perinatal depression. Higher BMI was associated with higher birthweight, birth length and ponderal index (Additional file 3: Supplementary Fig. 1).
- Mendelian randomisation agreed with multivariable regression for HDP, GH, PE, GDM, pre-labour membrane rupture, induction of labour, caesarean section, LGA, high birthweight, low Apgar at 1 min, NICU admission, lower risk of maternal anaemia and of an SGA baby, lower odds of breastfeeding initiation, and no association with perinatal depression; it "did not provide support for a positive association of maternal BMI with miscarriage, stillbirth, and PTB". Confidence intervals were wider "As expected, given the lower statistical power" and included the null for some outcomes; for low Apgar at 5 min and low birthweight agreement was unclear "given the substantial uncertainty" in the Mendelian randomisation estimates. Most continuous outcomes agreed.
- Paternal negative control "supported the role of maternal BMI on stillbirth, HDP, GH, PE, GDM, maternal anaemia, pre-labour membrane rupture, induction of labour, caesarean section, SGA, LGA, high birthweight, low Apgar score at 1 min, NICU admission, and breastfeeding initiation"; the paternal association with perinatal depression was close to the null; for miscarriage, PTB, low birthweight and low Apgar at 5 min the results were "imprecise and/or more similar in direction and magnitude between paternal and maternal BMI analyses". Continuous results were strongly attenuated for paternal BMI for birthweight and length (Additional file 3: Supplementary Fig. 3).

**Sensitivity analyses (pp. 9-10).** Overall, multivariable results were consistent across studies, with random-effects meta-analysis and with minimally adjusted models; between-study heterogeneity was substantial (Cochran's Q p < 0.05) for GDM, maternal anaemia, low Apgar at 1 min, gestational age and birthweight. Overall, Mendelian randomisation results were not driven by any one study (leave-one-out), "although in some cases removing one study resulted in attenuation and substantial imprecision of effect estimates, such as for GDM when removing FinnGen and for delivery outcomes when removing MoBa" (p. 9). Substantial SNP heterogeneity in the IVW analyses for 11 of 20 binary and 1 of 4 continuous outcomes, but "no clear evidence of directional pleiotropy as evidenced by the MR-Egger intercept test (except for GDM and gestational age)" (p. 9); results were generally consistent across Mendelian randomisation methods, with imprecise MR-Egger estimates for some outcomes. Offspring-genotype-adjusted estimates were more imprecise (smaller sample size), but overall their point estimates were not substantially different from the main analyses, with a few exceptions such as pre-labour rupture of membranes, LGA and high birthweight, where they were attenuated (p. 9). Paternal negative control findings were consistent across studies and models, and multivariable results were similar when stratified by BMI taken pre-pregnancy versus during pregnancy (pp. 9-10).

**Conclusion (pp. 10-11).** The findings "are compatible with higher maternal BMI being causally related to 14 out of 20 pregnancy and perinatal outcomes" (p. 10); the authors "did not find supportive evidence for a relation of maternal BMI with perinatal depression" (p. 10) and, "[f]or other outcomes, evidence is uncertain" owing to inconsistency across approaches (miscarriage, stillbirth, PTB) or imprecision of the Mendelian randomisation estimates (low birthweight, low Apgar at 5 min) (p. 10). The authors call for "development and testing of pre-conception interventions to support women maintaining a healthy BMI" (p. 11). The Discussion compares the findings with earlier multivariable regression studies (refs 10, 76-79), earlier Mendelian randomisation studies of birthweight and GDM (refs 4, 27, 80, 81) and systematic reviews of diet and physical activity trials in pregnancy (refs 82-84), noting that those trials aimed at managing gestational weight gain rather than pre-pregnancy weight reduction, with "a modest mean difference of − 0.7 to − 1.2 kg" between arms (p. 10).

## Figures

### Fig. 1 (page 3)
![Fig. 1](../source-figures/borges-2024-maternal-bmi-pregnancy-perinatal-outcomes-triangulation/raw/fig-03-page-3.png)

*Fig. 1 Overview of the three analytical approaches used to investigate the effect of maternal body mass index on adverse pregnancy and perinatal outcomes. A brief description of each approach is presented in the context of exploring the effect of maternal BMI on APPOs' risk. Given each approach has different strengths and limitations, findings that agree across approaches are likely to be more credible. The description of each approach is simplified for illustration purposes. An extensive description of assumptions and sources of bias for each approach has been reported previously (e.g. [17-21]). The box around the confounders in the multivariable regression reflects the assumption of the method that all confounders were accurately adjusted for in the analyses. BMI, body mass index; APPOs, adverse pregnancy and perinatal outcomes. Source: Borges, Clayton, Freathy, Felix, Fernández-Sanlés, Soares, Kilpi, Yang, McEachan, Richmond, Liu, Skotte, Irizar, Hattersley, Bodinier, Scholtens, Nohr, Bond, Hayes, West, Tyrrell, Wright, Bouchard, Murcia, Bustamante, Chadeau-Hyam, Jarvelin, Vrijheid, Perron, Magnus, Gaillard, Jaddoe, Lowe, Feenstra, Hivert, Sørensen, Håberg, Serbert, Magnus & Lawlor (2024), BMC Med 22:32, doi:10.1186/s12916-023-03167-0, p. 3.*

*Figure from Borges et al. (2024), [original source](https://doi.org/10.1186/s12916-023-03167-0). Reproduced under CC BY 4.0.*

### Fig. 2 (page 6)
![Fig. 2](../source-figures/borges-2024-maternal-bmi-pregnancy-perinatal-outcomes-triangulation/raw/fig-04-page-6.png)

*Fig. 2 Overview of the two-sample Mendelian randomisation analyses framework. We selected 97 SNPs as instruments for maternal BMI from a genome-wide association studies (GWAS) metanalysis conducted by the Genetic Investigation of ANthropometric Traits (GIANT) consortium [62, 63], including 339,226 males and females. For the selected SNPs, we extracted summary data for the SNP-BMI associations from the GIANT GWAS metanalyses of European ancestry females (N = 171,977) and SNP-outcomes associations from European ancestry females from the MR-PREG collaboration (N range = 92,002 to 446,526). After harmonising SNP-BMI and SNP-outcomes' summary data, two-sample MR analyses were carried out using the inverse variance weighted (IVW) method, and a series of sensitivity analyses was performed to assess the plausibility of the core Mendelian randomisation assumptions as specified in the figure. For two studies (Generation R and INMA), summary data was only available to us for 32 SNPs reported in an earlier GIANT BMI GWAS [63], of which 12 SNPs overlapped with the 97 selected SNPs and were included in our metanalyses. Source: Borges, Clayton, Freathy, Felix, Fernández-Sanlés, Soares, Kilpi, Yang, McEachan, Richmond, Liu, Skotte, Irizar, Hattersley, Bodinier, Scholtens, Nohr, Bond, Hayes, West, Tyrrell, Wright, Bouchard, Murcia, Bustamante, Chadeau-Hyam, Jarvelin, Vrijheid, Perron, Magnus, Gaillard, Jaddoe, Lowe, Feenstra, Hivert, Sørensen, Håberg, Serbert, Magnus & Lawlor (2024), BMC Med 22:32, doi:10.1186/s12916-023-03167-0, p. 6.*

*Figure from Borges et al. (2024), [original source](https://doi.org/10.1186/s12916-023-03167-0). Reproduced under CC BY 4.0.*

### Fig. 3 (page 8)
![Fig. 3](../source-figures/borges-2024-maternal-bmi-pregnancy-perinatal-outcomes-triangulation/raw/fig-05-page-8.png)

*Fig. 3 Comparison of A adjusted multivariable regression and main Mendelian randomisation estimates and B mutually adjusted multivariable regression estimates and paternal negative control (exposure, paternal body mass index)-for the association of maternal body mass index with binary outcomes (Part 1). Paternal BMI was used as a negative control exposure to explore the potential presence, direction, and magnitude of bias in multivariable estimates for associations of maternal BMI with outcomes.. Results are expressed as odds ratios per SD unit of maternal BMI and paternal BMI for 'Multivariable regression' and 'Paternal negative control', respectively. Multivariable regression results were adjusted for paternal BMI, maternal age, parity, education, smoking during pregnancy, alcohol use during pregnancy, and offspring sex where available. Paternal negative control results were adjusted for maternal BMI, paternal age, number of children (ALSPAC only), paternal education, paternal smoking, paternal alcohol use, and offspring sex. BMI, body mass index; NICU, neonatal intensive care unit. Source: Borges, Clayton, Freathy, Felix, Fernández-Sanlés, Soares, Kilpi, Yang, McEachan, Richmond, Liu, Skotte, Irizar, Hattersley, Bodinier, Scholtens, Nohr, Bond, Hayes, West, Tyrrell, Wright, Bouchard, Murcia, Bustamante, Chadeau-Hyam, Jarvelin, Vrijheid, Perron, Magnus, Gaillard, Jaddoe, Lowe, Feenstra, Hivert, Sørensen, Håberg, Serbert, Magnus & Lawlor (2024), BMC Med 22:32, doi:10.1186/s12916-023-03167-0, p. 8.*

*Figure from Borges et al. (2024), [original source](https://doi.org/10.1186/s12916-023-03167-0). Reproduced under CC BY 4.0.*

### Fig. 4 (page 8)
![Fig. 4](../source-figures/borges-2024-maternal-bmi-pregnancy-perinatal-outcomes-triangulation/raw/fig-06-page-8.png)

*Fig. 4 Comparison of A adjusted multivariable regression and main Mendelian randomisation estimates and B mutually adjusted multivariable regression estimates and paternal negative control (exposure, paternal body mass index)-for the association of maternal body mass index with binary outcomes (Part 2). The rest of the caption is word for word that of Fig. 3. Source: Borges, Clayton, Freathy, Felix, Fernández-Sanlés, Soares, Kilpi, Yang, McEachan, Richmond, Liu, Skotte, Irizar, Hattersley, Bodinier, Scholtens, Nohr, Bond, Hayes, West, Tyrrell, Wright, Bouchard, Murcia, Bustamante, Chadeau-Hyam, Jarvelin, Vrijheid, Perron, Magnus, Gaillard, Jaddoe, Lowe, Feenstra, Hivert, Sørensen, Håberg, Serbert, Magnus & Lawlor (2024), BMC Med 22:32, doi:10.1186/s12916-023-03167-0, p. 8.*

*Figure from Borges et al. (2024), [original source](https://doi.org/10.1186/s12916-023-03167-0). Reproduced under CC BY 4.0.*

<!-- Captions are transcribed from the PDF text layer (Docling recorded no caption for any figure: caption_tier null for all six manifest entries). In the Fig. 3 and Fig. 4 captions the source prints an em dash before "for the association" and a doubled full stop after "with outcomes"; the dash is written here as a hyphen and the doubled full stop is kept as printed. Docling ground truth (raw/) holds 6 items: these 4 figures plus 2 page-1 items, fig-01-page-1 (a "Check for updates" badge) and fig-02-page-1 (the BMC logo), both non-substantive, preserved in raw/ and excluded from this view. Figure-label inventory: 4 labelled figures in the text layer vs 4 figures extracted. Docling also reported 4 tables, not copied into the manifest (wrapper v0.7 limitation); Tables 1 and 2 are summarised in ## Methods and ## Results from the page renders (pp. 4-5). The odds ratios in Figs. 3 and 4 are printed only inside the figure images; the ## Results table was transcribed from 330-dpi renders of p. 8. Supplementary figures 1-16 (Additional file 3) were not viewed. The Fig. 1 box texts quoted in ## Identification ("unobserved confounding or reverse causation", "if genetic instruments are weak or related to APPOs independently of maternal BMI", "cannot cause APPOs") are printed inside the figure image, not in the text layer, and were read from fig-03-page-3.png. -->

## Limitations

As stated by the authors (pp. 10-11):

- Statistical power varied across outcomes, "as some outcomes have lower prevalence and/or were not collected in all cohorts" (p. 10).
- Outcome definitions could not always be harmonised: GDM data were "notably variable across studies (e.g. from self-report to medical records-derived information)", and index miscarriage "is poorly captured in birth cohorts during the early pregnancy period" (p. 10).
- Although pre-pregnancy BMI was the interest, "only maternal weight reflecting early-/mid-pregnancy was available in four studies" (pp. 10-11).
- The analyses "assumed a linear effects of BMI, which may not be the case for some outcomes like PTB" (p. 11, as printed), and were restricted to women of European ancestry "given most studies had scarce data on women from other ancestries" (p. 11); this "reduces the risk of confounding by ethnicity or population structure" but "may limit the generalisability to other populations of pregnant women" (p. 11).
- The credibility of each approach "relies on the plausibility of assumptions that are often not possible to verify" (p. 10; see Identification).

Recorded as printed, not reconciled:

- Table 2 footnote b gives proteinuria for pre-eclampsia as "at least 30 g/Dl" (p. 5), as printed.
- Wiki-side arithmetic, not a source claim: for all 22 binary rows of Table 2, the printed % cases equals N cases / (N + N cases); for 20 of them it differs from N cases / N, while the two index-pregnancy rows (miscarriage, stillbirth) round to the same value under both (for example breastfeeding initiation: 78,472 / (94,116 + 78,472) = 45.47%, whereas 78,472 / 94,116 = 83.38%). Table 2, its footnotes and the p. 5 text do not say whether N counts non-cases or all women (the supplements were not searched); the Methods' "up to 446,526 women" (p. 2) equals the GDM row's printed N.
- The text cites heterogeneity results as "Additional file 3: Supplementary table 4" (p. 9), but Additional file 3 holds supplementary figures 1-16 (its own list of figures), while Additional file 2's sheet names include "tableS4_MV_heterogeneity".
- The third-last author is printed "Sylvain Serbert" in the byline (p. 1), while the paper's own reference list names "Sebert S" among the co-authors of a cohort profile (p. 13); the byline spelling is kept here as printed.

## Connections

- [src-lawlor-2017-triangulation-aetiological-epidemiology](src-lawlor-2017-triangulation-aetiological-epidemiology.md) (uses) (ref 13): the triangulation framework the paper adopts (p. 2). The paper cites it as Int J Epidemiol 2016;45(6):1866-86, the same article (doi:10.1093/ije/dyw314) under the vault's 2017 citation key.
- [src-lipsitch-2010-negative-controls](src-lipsitch-2010-negative-controls.md) (uses) (ref 17): cited for negative control designs (p. 2) and in Fig. 1's caption.
- [src-madley-dowd-2020-assortative-mating-prenatal-negative-control](src-madley-dowd-2020-assortative-mating-prenatal-negative-control.md) (ref 75): cited for adjusting paternal estimates for the partner's BMI because of "assortative mating or shared lifestyle" (p. 7).
- [src-davey-smith-2003-mendelian-randomization](src-davey-smith-2003-mendelian-randomization.md) (ref 20) and [src-sanderson-2022-mendelian-randomization-primer](src-sanderson-2022-mendelian-randomization-primer.md) (ref 21): cited in Fig. 1's caption among the descriptions of assumptions and sources of bias (refs 17-21).
- [src-sharp-2026-parental-prenatal-influences-child-health-multicohort](src-sharp-2026-parental-prenatal-influences-child-health-multicohort.md): a vault page applying a related triangulation with a parental (co-parent) negative control to child outcomes; not cited by this paper (published later).
- [instrumental-variable-estimation](../methods/instrumental-variable-estimation.md): Mendelian randomisation is an instrumental-variable design; this paper's IVW estimate combines SNP-exposure and SNP-outcome summary data.
- [confounding](../concepts/confounding.md): residual confounding by shared familial environment is what the paternal negative control is designed to detect.

## Common confusions

- **Index versus previous pregnancy for miscarriage and stillbirth**: the multivariable and paternal negative control analyses used miscarriage and stillbirth in the index pregnancy, but the Mendelian randomisation analysis used those reported in previous pregnancies (Table 2, footnote a), so the disagreement for these outcomes compares estimates on different outcome definitions as well as different methods.
- **Main versus negative-control maternal estimates**: the maternal estimates in panel B of Figs. 3-4 are additionally adjusted for paternal BMI and paternal confounders and come from 2-3 studies; they "differ from the multivariable regression estimates used in the main analysis" (p. 7), which panel A shows.
- **A negative control exposure is not a paternal effect estimate**: paternal BMI is used because it is assumed not to cause the outcomes; a paternal association is read as a signal of bias, not as an effect of the father's BMI (Fig. 1), and is contrasted with the maternal one: "[s]imilar estimates between maternal and paternal BMI analyses indicate maternal BMI is unlikely to be a cause of pregnancy and perinatal outcomes via intrauterine mechanisms assuming comparable sources of biases", while "associations that are specific or stronger in the maternal compared to the paternal BMI analyses would support a causal effect of maternal BMI" (p. 7).
- **Offspring-genotype adjustment versus pleiotropy checks**: adjusting SNP-outcome associations for offspring genotype explores whether IVW estimates "might be biased" by the fetus inheriting maternal BMI variants (genetic confounding of offspring outcomes), whereas Cochran's Q, the MR-Egger intercept and the robust estimators probe invalid instruments; both belong to one series of sensitivity analyses "to explore the plausibility of the core Mendelian randomisation assumption that any effect of SNPs on the outcomes is fully mediated by maternal BMI" (p. 7), within which they target different threats (pp. 6-7).
- **"[C]ompatible with" versus established**: the Discussion says the findings "are compatible with" a causal relation for 14 outcomes (p. 10), the abstract that they "support a causal role" (p. 2); for five of the other six outcomes the evidence is described as uncertain (inconsistent across approaches, or imprecise), and for perinatal depression the findings "did not support a relation" (p. 1); neither is stated as evidence of no effect.

## Quotes

> The use of negative control designs, such as using paternal BMI as a negative control exposure, can reveal bias in associations of maternal BMI with adverse pregnancy and perinatal outcomes since paternal BMI is unlikely to affect these outcomes, but may be associated with unmeasured confounders in a similar way to maternal BMI (Fig. 1) [17, 18]. (p. 2)

> Similar estimates between maternal and paternal BMI analyses indicate maternal BMI is unlikely to be a cause of pregnancy and perinatal outcomes via intrauterine mechanisms assuming comparable sources of biases. Conversely, associations that are specific or stronger in the maternal compared to the paternal BMI analyses would support a causal effect of maternal BMI. (p. 7)

> The credibility of findings from each approach relies on the plausibility of assumptions that are often not possible to verify, such as no unmeasured confounding in multivariable regression, similar confounding, selection and measurement error between paternal and maternal BMI analyses, and no confounding or horizontal pleiotropy in Mendelian randomisation. (p. 10)

> Our findings support a causal role for maternal pre-/early-pregnancy BMI on 14 out of 20 adverse pregnancy and perinatal outcomes. (p. 2)

## Open Questions

- What SD of BMI defines the "per SD" scale, and is it the same for the GIANT-based Mendelian randomisation estimates (SNP-BMI from non-pregnant women) and the cohort-based multivariable estimates? Neither the main text nor Additional file 1 gives the value (both searched for "SD" and "standard deviation"; Additional file 2 not searched).
- Does Table 2's N count non-cases (as the % column's arithmetic would imply) or all women contributing to each outcome?
- For miscarriage and stillbirth, how much of the multivariable-versus-Mendelian-randomisation disagreement reflects the different outcome definitions (index versus previous pregnancies) rather than confounding in the multivariable estimates?
- The paternal negative control rests on 2-3 studies per outcome; how would its conclusions for outcomes such as GDM (PNC 1.09 [1.00; 1.20]) or pre-eclampsia (PNC 1.08 [1.04; 1.13]) change with more studies?

## Personal Notes

<!-- User's reflection zone. AI does not read or write this section (Convention 7). -->


