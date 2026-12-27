---
title: "Catalogue of Bias, group 1: confounding and treatment choice"
type: source
tags: [textbook-chapter, catalogue-of-bias, bias, confounding, confounding-by-indication, channelling-bias, healthy-user-bias, sick-quitter-bias, adherence-bias, observational]
created: 2026-12-24
last_updated: 2026-12-27
status: cross-verified
audit_scope: facts-only
audited_on: 2026-12-24
audited_by: CI-wiki-audit-v0.25
cross_model_verified_by: codex(GPT-6)
cross_model_verified_on: 2026-12-27
sources: [catalogueofbias2026]
citation_key: catalogueofbias2026
study_design: textbook-chapter
url: https://catalogofbias.org/biases/
licence: "CC BY 4.0 as stated on the site's terms page, which under another heading restricts reuse (see Background)"
captured_on: 2026-12-24
drafted_by: claude(claude-opus-5-6)
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-27 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://catalogofbias.org/biases/)

# Catalogue of Bias, group 1: confounding and treatment choice

## TL;DR

Seven entries of the Catalogue of Bias on distortions that arise because people who take, choose, keep to or give up an exposure differ from those who do not: confounding, confounding by indication, channelling bias, healthy user bias, sick quitter bias, adherence bias and compliance bias. The remedies they name include randomisation, comparison groups with similar patterns of care, separate groups for never, former and current users, and statistical adjustment; two entries say that unknown confounders cannot be controlled. The Catalogue marks compliance bias as superseded by adherence bias.

## Background

The Catalogue of Bias is a website of short entries on biases, written by the Catalogue of Bias Collaboration and named authors (<https://catalogofbias.org/biases/>). Its index page, which is not in the PDF, appears to list the entries alphabetically. The grouping into ten themes, this group included, was made for this vault and is not the Catalogue's.

This page was made from the seven entry pages as printed on 2026-12-24. The year 2026 in the page name and the citation key is the year of that capture; each entry has a year of its own, given in the table under `## Results`. The entries are shortened and reworded here. Every printed entry ends with the line "All Rights Reserved. (c) 2017 Centre for Evidence-Based Medicine - cebm.net". The site's terms page (<https://catalogofbias.org/terms-and-conditions/>, read on 2026-12-24) says "This work is licensed under a Creative Commons Attribution 4.0 International License."; under another heading it allows only a small share for personal, non-commercial use, unless a licence agreement expressly permits more in writing, and it does not say which statement prevails. The terms page is not part of the PDF behind this page, so this account of it was not checked in cross-model verification.

## Methods

The entries are narrative reference texts. All seven follow the same plan: a definition, a background, an example, the impact, preventive steps and a list of sources; compliance bias adds a notice that it has been superseded. None describes how its examples were searched for or chosen.

On this page "sheet" means the page number of the group's PDF file. Each entry is reported under the same five headings: what goes wrong, how it comes about, an example, what is known of the size or impact, and what prevents it.

## Identification

The entries state no formal identification conditions. The confounding entry describes a factor that is independently associated with both exposure and outcome, and its figure caption says that the confounder makes the exposure more likely and in some way independently modifies the outcome (sheet 1). The healthy user entry says that drawing a causal diagram at the design stage can help clarify where "unmeasured health behaviours or conditioning on adherence may introduce bias" (sheets 16, 17). No entry of this group writes out a causal diagram in its text; the confounding and confounding by indication entries show causal diagrams as pictures (sheets 1, 5, 6).

## Results

| Entry | Authors as printed, after the Collaboration | Year | Address | Sheets |
|---|---|---|---|---|
| Confounding | Aronson JK, Bankhead C, Nunan D | 2018 | https://catalogofbias.org/biases/confounding/ | 1-4 |
| Confounding by indication | Aronson JK, Bankhead C, Mahtani KR, Nunan D | 2018 | https://catalogofbias.org/biases/confounding-by-indication/ | 5-9 |
| Channelling bias | McFadden, EC, Woodward, KJ, Rickard, L | 2026 | https://catalogofbias.org/biases/channelling-bias/ | 10-13 |
| Healthy user bias | Wu AD, Knight E, Yang X | 2026 | https://catalogofbias.org/biases/healthy-user-bias/ | 14-18 |
| Sick quitter bias | Livingstone-Banks, J., Butler, A. | 2026 | https://catalogofbias.org/biases/sick-quitter-bias/ | 19-22 |
| Adherence bias | Spencer EA, Heneghan C, and Aronson JK | 2023 | https://catalogofbias.org/biases/adherence-bias/ | 23-26 |
| Compliance bias | Spencer EA, Heneghan C | 2018 | https://catalogofbias.org/biases/compliance-bias/ | 27-29 |

The addresses given for channelling bias and compliance bias are not printed in the PDF and follow the pattern of the others; for compliance bias the PDF prints www.catalogueofbiases.org/biases/compliancebias (sheet 27).

### Confounding

- **What goes wrong**: an association between exposure and outcome is distorted because some factor is independently associated with both; it can suggest an association where none exists or mask a true one (sheet 1).
- **How it comes about**: it is common in observational studies, which are not randomised to give equivalent groups. It can also occur in randomised studies, especially but not only poorly designed ones, for example when chance puts more elderly people in one arm and age itself bears on the outcome (sheet 1).
- **Example**: digoxin users had increased death rates in retrospective non-randomised studies, even after adjustment, but not in a randomised study (sheet 2).
- **Size or impact**: in a review of statins and Parkinson's disease by Bykov and colleagues, six of 10 studies, not adjusted for cholesterol, together gave a relative risk of 0.75 (95% CI 0.60–0.92); in the four that adjusted, according to the entry, the beneficial effect fell and the point estimate shifted to a non-significant harmful effect (sheet 3). The relative risk printed for that shift is left out here, because the study's abstract in PubMed, which is outside the PDF and was not cross-model verified, appears to give it only after one study was excluded.
- **Prevention**: randomisation is the best way to reduce the risk but may not be enough; stratification, statistical adjustment and propensity scores can help. The entry's metformin example shows how hard adequate control is: a study with propensity scores found a lower cancer risk in users, but the randomised trial evidence, as far as it goes, gives no convincing sign of any effect. Unknown confounders cannot be taken into account, but a very large observed effect can outweigh the combined effects of plausible ones (sheets 2, 3).

### Confounding by indication

- **What goes wrong**: an outcome that seems to follow from an exposure may in fact be caused by the indication for that exposure, or by some factor associated with the indication; in some cases the indication may mask the outcome (sheet 5).
- **How it comes about**: treatment is given for a reason, and that reason bears on the outcome. The entry calls it very common in observational studies; the apparent risk can go up or down (sheet 5).
- **Example**: an observational study suggested that children given paracetamol were more likely to develop asthma later, but an association of fever or infection with later asthma may have confounded this; recall bias could also have played a part (sheets 5, 6).
- **Size or impact**: Remschmidt and colleagues found some form of it in 17 of 23 observational studies (74%) of influenza vaccine. In twelve studies of all-cause mortality, adjusting for confounders increased the vaccine's beneficial effect by 12% (95% CI 7–17%) (sheets 6, 7). Unless adequate adjustment was made "for the people who were less well when they received the vaccine", the entry says, "vaccine effectiveness may have been underestimated" (sheets 6, 7).
- **Prevention**: include several indications for the same exposure and analyse them separately; a consistent result across them speaks for the exposure, "since it is unlikely that each different indication would cause the same outcome" (sheet 7). Known confounders related to the indication can be controlled statistically, unknown ones cannot (sheet 8).

### Channelling bias

- **What goes wrong**: patients with particular prognostic characteristics are preferentially given one treatment rather than another, which distorts the comparison of the treatments (sheet 10).
- **How it comes about**: choice follows perceived risk, prognosis, prescriber preference, safety concerns, marketing or caution after marketing. Even when treatments have similar indications, younger or apparently healthier patients may get the newer drug, older or more vulnerable ones the established drug, and higher-risk ones an alternative or experimental treatment after intolerance or failure of standard ones (sheet 10).
- **Example**: meloxicam was often prescribed to patients considered at higher risk of gastrointestinal events. After adjustment for baseline risk factors, its apparent excess risk was attenuated, and COX-2 inhibitors were associated with a lower risk (sheets 10, 11).
- **Size or impact**: no figure is given. Li et al. are reported to show that accounting for patient characteristics and choice of comparator substantially altered estimates of cardiovascular risk with testosterone replacement therapy. The entry says that the effect estimates were attenuated after adjustment, and that this demonstrated how channelling bias can exaggerate observed treatment effects in observational research (sheet 11).
- **Prevention**: active-comparator new-user designs, matching, restriction, propensity scores and similar methods may reduce it but are unlikely to remove it fully. Random allocation largely prevents it, although selective enrolment before randomisation, or differences in patient populations between clusters in cluster randomised trials, may still introduce it (sheets 11, 12). The entry does not say how selective enrolment would do this, while [selection-bias](../concepts/selection-bias.md) says that selection before treatment assignment does not bias a randomised trial. Trial protocols should minimise opportunities for clinicians to influence treatment allocation, or changes after randomisation from the treatment a patient was randomised to receive, particularly in unblinded studies (sheet 12).

### Healthy user bias

- **What goes wrong**: people who use an intervention are healthier, more health-conscious or more engaged with healthcare than non-users, so part or all of an apparent effect belongs to those differences (sheet 14). The reverse pattern can also occur, when a comparison includes people whose earlier unhealthy behaviours raise their baseline risk, such as former cigarette smokers who now vape compared with people who never smoked cigarettes. Risk may then be wrongly attributed to the exposure rather than to the earlier behaviours (sheets 14, 15).
- **How it comes about**: healthier people are more likely to start (healthy initiator effect), and those who stay adherent tend to be healthier than those who stop (healthy adherer effect). Such traits are often poorly recorded, so substantial residual confounding frequently remains (sheet 14).
- **Example**: in a cohort of 72,527 seniors, influenza vaccination went with fewer deaths and fewer hospital stays for pneumonia or influenza even before the vaccine could have any biological effect (sheets 15, 16).
- **Size or impact**: among more than 20,000 new statin users, Brookhart et al. found that adherent patients were substantially more likely to receive preventive services such as vaccination, for which the entry sees no biological mechanism (sheet 16).
- **Prevention**: new-user and active-comparator designs, adjustment for measured confounders, and the inclusion of markers of frailty and function can help reduce it. Periods in which no effect is expected, sensitivity analyses and negative controls can help show whether bias remains, and a causal diagram where "unmeasured health behaviours or conditioning on adherence may introduce bias". Well-conducted randomised controlled trials remain the most robust way (sheets 16, 17).

### Sick quitter bias

- **What goes wrong**: people who gave up an exposure, often because of poor health, are grouped with the never-exposed; the comparison group then looks less healthy and the harm among current users smaller (sheet 19).
- **How it comes about**: exposure is assessed only once, former users are not told apart from never-users, or reverse causation is ignored. The entry calls the grouping a misclassification; it can yield J-shaped curves that imply protection at low doses (sheet 19).
- **Example**: in 36,250 males, Renaud et al. found lower all-cause mortality only with daily wine intake (22-32 g of alcohol; 0.67; 95% CI 0.58-0.77), but did not separate former drinkers from lifelong abstainers (sheets 19, 20).
- **Size or impact**: Sarich et al. found that more than 70% of systematic reviews and meta-analyses on alcohol and all-cause mortality had not excluded former drinkers from the reference group. In a meta-analysis of 27 studies by Zhao et al., the increase in prostate cancer risk with low-volume alcohol was 23% without the studies that had the bias, 8% with them (sheet 20).
- **Prevention**: analyse never, former and current users separately, measure exposure repeatedly, and address reverse causation (sheets 20, 21).

### Adherence bias

- **What goes wrong**: participants who keep to a protocol or intervention differ from those who do not, and the difference relates to the outcome (sheet 23).
- **How it comes about**: Sackett described it in 1979 as compliance bias. Adherence may go with characteristics that may affect the risk of the outcome; the entry calls adherence a confounding factor in assessing the effect of the intervention (sheet 23).
- **Example**: among 3169 women given placebo in the Fracture Intervention Trial, 82% had high adherence; they lost less bone at the hip, and their adjusted hazard ratio for hip fracture against poor adherers was 0.67 (95% CI 0.30-1.45) (sheet 24).
- **Size or impact**: the entry says little is known about the size of this potential effect. In the Coronary Drug Project (long-term treatment of coronary heart disease), good adherers to clofibrate were "patients who took 80% or more of the protocol prescription during the five-year follow-up period" (sheet 24). Five-year mortality of good and poor adherers was 15% and 25% on clofibrate, and 15% and 28% on placebo (sheets 24, 25). The entry also says that adherence to prescribed treatment "has been shown to reduce adverse outcomes" in COPD and ulcerative colitis research, and that it is therefore important to account for adherence when investigating the effects of an intervention (sheet 24).
- **Prevention**: encourage adherence, for example with reminders, try to collect data on it, and add exploratory analyses of non-adherence to the intention-to-treat analysis; the exploratory analyses "will help inform the minimum degrees of adherence that should be necessary when assessing the outcome of interest" (sheet 25).

### Compliance bias

The entry carries a notice that it has been superseded by adherence bias as of 18 July 2023 (sheet 27). It covers the same ground in fewer words.

- **What goes wrong**: participants who comply with an intervention differ from those who do not in ways that can systematically affect the outcome (sheet 27).
- **How it comes about**: as in the adherence entry, with Sackett's definition of 1979 as the starting point; compliance is called a confounding factor (sheet 27).
- **Example**: the same placebo group, 3,169 women, 82% with high compliance, adjusted hazard ratio for hip fracture 0.67 (95% CI 0.30-1.45) (sheet 27).
- **Size or impact**: the same trial of clofibrate, with the same definition of good adherers to it, here with one decimal: five-year mortality of good and poor adherers 15.0 and 24.6% on clofibrate, 15.1 and 28.3% on placebo (sheet 28). This entry too says that adherence to prescribed treatment reduces adverse outcomes (sheet 28).
- **Prevention**: try to collect data on compliance, include the intention-to-treat analysis, and where possible add exploratory analyses of non-compliance, which "would help inform the levels of compliance that affect the outcome of interest" (sheet 28).

## Figures

Two of the seven entries show pictures: confounding, one causal diagram of the principle (sheet 1), and confounding by indication, one causal diagram of the principle and one of the paracetamol example (sheets 5, 6). They were not copied, and nothing that only a picture shows is stated on this page.

## Limitations

- The studies named above were not read for this page. Their results are given as the entries report them.
- The entries are short. They report selected studies, among them systematic reviews, but do not themselves review the evidence on how large or how frequent a bias is.
- This page shortens. Of the examples it leaves out, the confounding entry also discusses hormone replacement therapy and antidepressants in pregnancy, the confounding by indication entry two drug studies, the channelling entry hand surgery, and the healthy user entry hormone therapy.

Slips and tensions in the entries, named here and not corrected:

- **Direction in the influenza passage.** The confounding by indication entry says that, in some studies, vaccine uptake was "less likely in patients with chronic diseases", who had a higher baseline risk, and that, unless adequate adjustment was made "for the people who were less well when they received the vaccine", vaccine effectiveness "may have been underestimated" (sheets 6, 7). It then calls an overestimate "[t]he opposite effect", which can occur when vaccinated participants have "a lower prevalence of comorbidities" than participants who are not vaccinated (sheet 7). The first passage thus speaks of less well people among the vaccinated, but also of lower uptake among patients with chronic diseases, which is the pattern given for the opposite direction; the entry does not explain how the two fit together.
- **Healthy user and volunteer bias.** The confounding by indication entry calls "healthy vaccinee bias" (vaccinated participants with a lower prevalence of comorbidities) an example of volunteer bias (sheet 7). The healthy user entry uses influenza vaccination as an example of healthy user bias and separates that from volunteer bias, which "concerns who elects to participate in a study" (sheets 14, 15).
- **Healthier, yet more person-time with chronic conditions.** The healthy user entry says that vaccinated seniors accounted for more person-time "among those with chronic conditions (except dementia)" and, in the same sentence, that "they were generally healthier" (sheets 15, 16). It does not explain how the two fit together.
- **Two spellings of an author.** The sick quitter entry reports a meta-analysis of "Zhao et al." and, in the next sentence, a result of "Zhou et al." (sheet 20). Its source list holds only Zhao (sheet 22).
- **A garbled reference.** The sick quitter entry prints the Renaud reference as "1999;1591865- 1870" (sheet 22).
- **A sentence that breaks off.** The compliance entry prints "the authors found results in the placebo group, (15.1 per cent mortality for good adherers vs 28.3% for poor adherers." without a closing bracket or a verb that says how they compare (sheet 28).
- **Threshold of the same placebo study.** The adherence entry prints "greater than 80% adherence" (sheet 24), the compliance entry "80% or more" (sheet 27).
- **Small slips.** The channelling entry prints "NSIADs" for the anti-inflammatory drugs (sheet 10) and a reference number, "MacDonald et al. [2]", although its source list is not numbered (sheets 11, 13).

## Connections

- [confounding](../concepts/confounding.md): the structural account (a common cause of treatment and outcome) of what the first entry defines by association and the second by the indication; that page also names confounding by indication and channeling as instances of this structure.
- [selection-bias](../concepts/selection-bias.md): the structural meaning of the term under which two entries of this group place their bias (see `## Common confusions`).
- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md): the textbook chapter behind the structural account.
- [src-acton-2023-core-concepts-pharmacoepidemiology-biases](src-acton-2023-core-concepts-pharmacoepidemiology-biases.md): defines confounding by indication, channeling bias, healthy user bias and healthy adherer bias, with a worked drug example.
- [src-lipsitch-2010-negative-controls](src-lipsitch-2010-negative-controls.md): works through influenza vaccination in elderly people, where protection before the season points to confounding, the argument that the healthy user entry also uses.
- [src-sanderson-2022-mendelian-randomization-primer](src-sanderson-2022-mendelian-randomization-primer.md): names "sick quitters" as one possible reason for the J-shaped curve of alcohol and cardiovascular disease.
- [src-smith-2021-itt-per-protocol-as-treated](src-smith-2021-itt-per-protocol-as-treated.md): explains why analyses by treatment received have to adjust for confounders related to adherence.
- [itt-vs-per-protocol](../comparisons/itt-vs-per-protocol.md): compares the effect of being assigned to a strategy with the effect of keeping to it, the contrast in which non-adherence matters.
- [propensity-score](../methods/propensity-score.md): the method that the confounding and channelling entries name as a way to reduce bias (sheets 3, 11). The confounding by indication entry mentions it only in an example in which, despite matching on the score, a high risk of confounding by indication plausibly remained (sheet 6). The linked page states that the score balances measured covariates.

## Common confusions

- **Confounding and selection bias** (Disambiguation Dictionary, "Confounding | Selection bias"). In this vault, confounding comes from a shared cause of exposure and outcome, and selection bias from conditioning on a shared effect. The Catalogue uses the second term more widely: it calls channelling bias "a form of Selection bias" (sheet 10) and writes that healthy user bias is "related to but distinct from other forms of selection bias" (sheet 15), while the same healthy user entry speaks of residual confounding (sheet 14). Acton et al. report that confounding by indication is often used as a synonym for, or divided into, terms that include channeling bias and healthy user bias. The Catalogue's wording is kept here as its own; this page does not reclassify the entries.
- **Confounding as association or as structure.** The Catalogue defines confounding through a factor "independently associated with the exposure and the outcome" (sheet 1), although its figure is a causal diagram whose caption is worded causally: the confounder makes the exposure more likely and in some way independently modifies the outcome (sheet 1). The vault defines confounding through the causal diagram (Disambiguation Dictionary, "Confounding (absolute) | Confounder (relative)"). A chance imbalance in prognostic factors between randomised arms counts as confounding for the Catalogue (sheets 1, 3), but not in the sense of [confounding](../concepts/confounding.md), a bias due to common causes, which randomisation eliminates by design.
- **Adherence, compliance and concordance.** The adherence entry says that "adherence" has replaced the two older terms, and that "compliance" remains right for mandatory systems such as device regulation (sheet 23).
- **Adherence as "a confounding factor".** The adherence and compliance entries call adherence and compliance "a confounding factor in assessing the effect of the intervention" (sheets 23, 27), while the healthy user entry says that a causal diagram can help clarify where "conditioning on adherence may introduce bias" (sheets 16, 17). According to [src-smith-2021-itt-per-protocol-as-treated](src-smith-2021-itt-per-protocol-as-treated.md), in as-treated or per-protocol analyses the patient characteristics associated with both the decision to adhere and the outcome must in principle be measured and accounted for.
- **Healthy user and healthy adherer.** In the healthy user entry the healthy adherer effect is one of two processes behind healthy user bias (sheet 14); the adherence and compliance entries use "healthy adherer" for the effect they describe (sheets 24, 27).

## Quotes

> "A distortion that modifies an association between an exposure and an outcome because a factor is independently associated with the exposure and the outcome." (Confounding, sheet 1)

> "the outcome may, in fact, be caused by the indication for which the exposure was used, or some factor associated with the indication" (Confounding by indication, sheet 5)

> "it is unlikely that the effects of channelling bias can be fully removed, so results should be interpreted with caution" (Channelling bias, sheet 12)

> "The healthy initiator effect arises when healthier, more health-oriented individuals are more likely to start treatment." (Healthy user bias, sheet 14)

> "This inflates risk in the comparator group and can obscure the health impacts of the exposure." (Sick quitter bias, sheet 19)

> "This means that adherence is a confounding factor in assessing the effect of the intervention." (Adherence bias, sheet 23)

> "Participants compliant with an intervention differ in some way from those not compliant which can systematically affect the outcome of interest." (Compliance bias, sheet 27)

## Open Questions

- Which structure (common cause or common effect) underlies channelling bias and healthy user bias as the Catalogue describes them? The healthy user entry uses both vocabularies, the text of the channelling entry only that of selection; neither draws a diagram.
- How large is the healthy adherer effect? The adherence entry says that little is known about it.

## Personal Notes

<!--
## __ingest_review

- Q1 yes: every statement on an entry carries its sheet; every statement on another page links it
- Q2 yes: the comparison with the vault's structural terms names the pages and Dictionary rows it rests on
- Q3 yes: the Catalogue's wider use of selection bias is set beside the Dictionary's sense and not adopted
- Q4 yes: two Dictionary rows are cited under Common confusions
- Q5 yes: numbers and intervals compared by script with the print, sheet by sheet; reported as the entries give them, the studies were not read
- Q6 yes: hedges compared entry by entry, and once by a second model; its findings were judged and the confirmed ones mended before ingest
- Q7 yes: associations of the reported studies are kept as associations
- Q8 yes: no contradiction of a canonical page; differences in terms are stated under Common confusions
-->
