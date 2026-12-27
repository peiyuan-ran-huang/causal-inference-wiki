---
title: "Estimated causal effects of complementary feeding behaviors on early childhood diet quality in a US cohort"
type: source
tags:
  - IPW
  - MSM
  - ATE
  - selection-bias
  - censoring
  - effect-modification
  - complementary-feeding
  - diet-quality
  - child-nutrition
  - Project-Viva
  - cohort
  - observational
created: 2026-10-07
last_updated: 2026-10-20
status: cross-verified
audit_scope: facts-only
audited_on: 2026-10-19
audited_by: CI-wiki-audit-v0.21
cross_model_verified_by: codex(gpt-6.1-sol)
cross_model_verified_on: 2026-10-20
sources:
  - switkowski2022estimatedcausaleffects
citation_key: switkowski2022estimatedcausaleffects
study_design: observational
doi: 10.1093/ajcn/nqac003
paradigm: Robins
estimand: ATE
drafted_by: claude(claude-opus-5-5)
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-10-20 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1093/ajcn/nqac003](https://doi.org/10.1093/ajcn/nqac003)

# Estimated causal effects of complementary feeding behaviors on early childhood diet quality in a US cohort

Switkowski KM, Aris IM, Gingras V, Oken E, Young JG. *American Journal of Clinical Nutrition* (*Am J Clin Nutr*) 2022;115:1105–1114 (received 18 August 2021, accepted 10 January 2022, first published online 14 January 2022). Locators are the printed page numbers (pp. 1105–1114; PDF page = printed page − 1104). Supplemental Tables 1–5, Supplemental Methods and Supplemental Figures 1–3 are not in `raw/`; they are cited only where the main text reports their content.

## TL;DR

Among 1041 children in the Boston-area Project Viva prebirth cohort, the authors estimate average treatment effects (ATEs) of three complementary feeding (CF) behaviours reported at 1 year on the Youth Healthy Eating Index (YHEI) score in early childhood (median age 3.1 y), using inverse probability (IP) weighting of marginal structural models (MSMs) to adjust for confounding and for selection bias from censored outcomes, with effect modification by child sex and breastfeeding at 6 months. The ATE of delayed (≥12 mo) vs early sweets and fruit juice was 4.5 points (95% CI: 1.0, 7.4) among breastfeeding children; continued vs ceased offering of refused foods 5.4 points (0.8, 9.1) among females; and early (<12 mo) vs late flavor/texture variety 1.7 points (0.3, 3.2) overall and 2.8 points (0.7, 5.1) among the formula-fed. The authors conclude these behaviours "may all result in higher childhood diet quality" and that effects "may depend on child sex and infant breastfeeding status" (abstract, p. 1105).

## Background

Dietary habits track from early childhood into adolescence and adulthood (refs 2, 3), and CF "is arguably the most important opportunity to override innate preferences and shape children's future dietary habits" (p. 1105). The authors' earlier Project Viva work "suggested" that patterns of CF behaviours "may have persistent associations with diet quality" (p. 1106) but "had descriptive rather than causal goals, and therefore did not adjust for confounding" (p. 1106, ref 19). "To our knowledge, there have been no randomized trials of CF behavior interventions examining long-term outcomes, and these may be difficult to implement in practice. In the absence of such trials, well-designed and appropriately analyzed observational studies are needed to provide evidence-based guidance on causal effects" (p. 1106, ref 20).

## Methods

**Population (pp. 1106–1107; Figure 1).** Project Viva recruited mothers in 1999–2002 at their first obstetric visit in eastern Massachusetts. Of 2128 children, 1041 had mother-reported CF data from the 1-year questionnaire and complete covariate data; 894 of these had early-childhood dietary data, and 147 were censored (no outcome).

**Exposures (p. 1107).** From a mailed questionnaire at ∼1 y (median 1.1 y): (1) "delayed sweets/fruit juice" = 1 if both sweets and fruit juice were introduced at or after 12 mo and the child drank no fruit juice at questionnaire completion, 0 otherwise ("early sweets/fruit juice"); (2) "continued offering" = 1 if the mother agreed or strongly agreed that "If my child refuses to eat a new food, I continue to offer it to him/her at other times", 0 if she disagreed ("ceased offering"); (3) "early flavor/texture variety" = 1 if ≥2 of fish, eggs and peanut butter were introduced before 12 mo, 0 otherwise ("late variety"). Because ≤1% introduced each before 6 mo, exposure 3 "effectively represents introduction between 6 and 12 mo" (p. 1107).

**Outcome (p. 1107).** YHEI total score from a validated FFQ in early childhood (median age 3.1 y; IQR 3.0–3.2), with 1 "time" taken as 1 serving; 10 of the 13 YHEI components were available and the multivitamin component was omitted, giving 9 components and a 0–80 range (higher = healthier).

**Covariates (p. 1107).** Restricted to factors measured before the exposure period and "expected to be associated both with CF practices and with dietary quality in childhood" (p. 1107): child sex, maternal education, prepregnancy BMI, pregnancy diet quality (AHEI-P), household income at enrollment, and breastfeeding status at 6 mo; in each analysis, the CF behaviours other than the exposure were also treated as confounders (p. 1108). A sensitivity analysis adjusting for child race or ethnicity "found no difference in results" (pp. 1107–1108).

**IP weighting of MSMs (pp. 1108–1109).** IP weighting of MSMs is described as "an approach to estimating average treatment effects (ATEs) in observational data which generally relies on more realistic assumptions than multivariable linear regression in settings where adjustment for a high-dimensional set of confounders is needed" (p. 1108): linear regression with no interaction terms "presumes no effect modification by any of the confounders", whereas "IP-weighted estimates do not require a model for the outcome conditional on exposure and all the assumed confounders" (p. 1108). Logistic models for the propensity score (specific to each exposure) and for the censoring process gave stabilized weights whose denominator is the product of the probability of the received exposure given covariates and the probability of remaining uncensored given exposure and covariates, with numerators from sample proportions; a weighted linear regression of YHEI on the exposure alone gave "the IP-weighted estimate of the ATE in the study population under no unmeasured confounding and the other assumptions aforementioned" (p. 1109). All 1041 participants entered the weight models, but the 147 censored received a final weight of 0, so 894 entered the weighted regression. Effect modification by sex and breastfeeding at 6 mo: the weighted outcome model included the modifier and its product term with exposure, and the weight numerator was conditional on the modifier. 95% CIs from a nonparametric percentile bootstrap with 500 samples. Covariate balance before and after weighting by standardized differences and variance ratios (covbal, Stata 17).

## Identification

"As in any analysis of observational data, we require assumptions to interpret our IP-weighted estimates in terms of ATEs in the study population and within subgroups of interest" (p. 1108): (1) conditional exchangeability, "or no unmeasured confounding: the 2 exposure groups are exchangeable (exposure is independent of potential outcomes) conditional on measured covariates"; (2) positivity; (3) consistency; and (4) no interference (p. 1108, ref 36). IP-weighted estimates also "require correct specification of a model for 1) probability of exposure, conditional on covariates (a so-called 'propensity score'); and 2) probability of censoring, conditional on covariates and exposure ('censoring process')" (p. 1108, refs 34, 35).

**DAG (p. 1108; Figure 2).** Figure 2 is "a causal directed acyclic graph representing an assumption on the underlying causal structure of dependencies between measured variables in Project Viva and possible unmeasured common causes U. The assumption of no unmeasured confounding is represented by the absence of an arrow from U into outcome Y" (p. 1108). Nodes: A exposures, U unmeasured variables, L covariates, V effect modifiers (infant feeding), Y outcomes.

As an "intuitive justification" of the procedure, "provided the assumptions outlined so far hold", the weighting reweights exposed and uncensored individuals "to represent the distribution of outcomes had everyone been exposed and uncensored" (p. 1109). After weighting there was "no evidence of imbalance between the groups for any of the exposures"; weight means were close to 1 and distributions fairly symmetric, which is "expected when the weight denominator models reasonably fit the data and in the absence of near positivity violations" (p. 1109, refs 42, 43). The main text (pp. 1105–1114) does not use the term target trial; the online supplement was not available to check.

## Results

**Exposure prevalence and outcome (pp. 1109–1110; Table 1).** Of 1041 participants, 11.5% delayed sweets and fruit juice, 92.7% continued offering refused foods and 31.7% introduced flavor/texture variety early; 14.1% were censored. YHEI total scores ranged from 21.4 to 76.5, mean ± SD 52.8 ± 9.2. Unweighted means: delayed vs early sweets/juice 56.1 vs 52.4; continued vs ceased offering 53.1 vs 49.5; early vs late variety 53.5 vs 52.5. Before weighting, standardized differences and variance ratios showed "meaningful imbalance" in most covariates for ≥1 exposure (p. 1109).

**Tables 2–4 (pp. 1111–1112; renders checked).** βs (95% CIs), YHEI points; the linear regression model has no covariate adjustment; the IP-weighted MSM uses stabilized weights adjusted for censoring and confounding.

| Exposure and model | Full sample | Males | Females | Not breastfeeding at 6 mo | Fully or partially breastfeeding at 6 mo |
|---|---|---|---|---|---|
| Delayed sweets and fruit juice, n (%) | 108 (12.1) | 51 (11.9) | 57 (12.3) | 37 (9.1) | 71 (14.6) |
| Linear regression | 3.7 (1.9, 5.5) | 2.2 (−0.5, 4.9) | 5.0 (2.5, 7.6) | 1.1 (−1.9, 4.1) | 4.2 (2.0, 6.4) |
| IP-weighted MSM | 2.4 (−0.6, 5.3) | 1.6 (−2.0, 5.2) | 3.3 (−1.0, 8.3) | −0.1 (−4.2, 4.4) | 4.5 (1.0, 7.4) |
| Continues to offer refused foods, n (%) | 831 (93.0) | 399 (93.0) | 432 (92.9) | 369 (90.9) | 462 (94.7) |
| Linear regression | 3.6 (1.3, 6.0) | 1.1 (−2.3, 4.5) | 5.9 (2.7, 9.2) | 2.2 (−0.8, 5.2) | 3.9 (0.4, 7.4) |
| IP-weighted MSM | 2.9 (−0.2, 6.0) | 0.7 (−4.2, 5.4) | 5.4 (0.8, 9.1) | 1.2 (−2.6, 5.4) | 4.2 (−1.6, 9.2) |
| Flavor/texture variety <12 mo, n (%) | 291 (32.6) | 145 (33.8) | 146 (31.4) | 133 (32.8) | 158 (32.4) |
| Linear regression | 1.0 (−0.3, 2.3) | 1.7 (−0.1, 3.5) | 0.5 (−1.3, 2.3) | 2.2 (0.4, 4.0) | 0.1 (−1.6, 1.8) |
| IP-weighted MSM | 1.7 (0.3, 3.2) | 2.2 (0.2, 4.8) | 1.3 (−0.8, 3.3) | 2.8 (0.7, 5.1) | 0.9 (−1.0, 2.8) |

Interaction terms (pp. 1109–1111): delayed sweets × feeding method 4.7 (95% CI: −0.8, 10.3); continued offering × sex 4.7 (−2.3, 11.1) and × infant feeding 3.0 (−4.3, 10.1); early variety × sex −1.0 (−4.2, 2.0) and × feeding method −2.0 (−4.9, 0.9).

**Secondary component analyses (pp. 1109–1111).** Delayed sweets/fruit juice: ATE on the YHEI snack component 1.3 points (0.6, 1.9), "indicating lower consumption of snack foods" (p. 1109), and, among breastfeeding children only, a higher meat-ratio component; no evidence of an effect on whole grains, vegetables, whole fruits, nonnutritive drinks, dairy or fast food. Continued offering: higher whole-grain and fruit components among females only and higher dairy among non-breastfeeding children. Early variety: higher vegetable and whole-fruit components, and among non-breastfeeding children an ATE on the meat-ratio component of 0.9 points (95% CI: 0.1, 1.6) (p. 1111). The many tests in these analyses mean "the overall chance of a type I error could be much higher than the usual 5% and results should be interpreted with caution" (p. 1113).

**Discussion (pp. 1111–1113).** The results "suggest that delaying introduction of sweets and fruit juice, continued offering of initially refused foods, and introducing flavor/texture variety before 1 y may all lead to higher diet quality ∼2 y later, with potential effect modification by child sex or infant breastfeeding status" (p. 1111). The 2020–2025 Dietary Guidelines for Americans include all three behaviours (ref 44). Several YHEI components were unrelated to the exposures, "suggesting that our results are not explained by general parental nutrition knowledge or persistence of family dietary practices" (p. 1113).

## Figures

### FIGURE 1 (page 2)
![FIGURE 1](../source-figures/switkowski-2022-complementary-feeding-diet-quality-ipw/raw/fig-02-page-2.png)

*FIGURE 1 Overall flow of participant involvement in Project Viva from enrollment through early childhood. The flow of sample selection for this study is shown on the right side of the figure (gray shading). Source: Switkowski, Aris, Gingras, Oken & Young (2022), American Journal of Clinical Nutrition 115:1105–1114, doi:10.1093/ajcn/nqac003, p. 1106.*

*Figure from Switkowski et al. (2022), [original source](https://doi.org/10.1093/ajcn/nqac003). © its authors or publisher; not covered by this repository's licence.*

### FIGURE 2 (page 4)
![FIGURE 2](../source-figures/switkowski-2022-complementary-feeding-diet-quality-ipw/raw/fig-03-page-4.png)

*FIGURE 2 Directed acyclic graph depicting an assumption on the causal structure of dependence between the exposures, outcomes, and covariates. A represents observed exposures, U represents unmeasured variables, L represents covariates, V represents effect modifiers, and Y represents outcomes. Infant feeding (full/partial breastfeeding compared with formula feeding, represented by V) is included here as a potential effect modifier of the relation of interest between CF practices (exposure, represented by A) and child diet quality in early childhood (outcome, represented by Y). CF, complementary feeding; YHEI, Youth Healthy Eating Index. Source: Switkowski, Aris, Gingras, Oken & Young (2022), American Journal of Clinical Nutrition 115:1105–1114, doi:10.1093/ajcn/nqac003, p. 1108.*

*Figure from Switkowski et al. (2022), [original source](https://doi.org/10.1093/ajcn/nqac003). © its authors or publisher; not covered by this repository's licence.*

<!-- Page numbering: the heading's "(page N)" is the manifest page_no, i.e. the PDF page index; captions and body locators use the printed page (printed = PDF index + 1104). Docling ground truth (raw/) holds 3 crops: fig-01 (page 1) is the ASN logo, publisher furniture with no caption, excluded here; fig-02 is FIGURE 1 and fig-03 is FIGURE 2 (both Tier-1 captions). FIGURE 1, from the crop: 2670 enrolled; 2128 live births; 1697 with data in infancy (median 6.3 mo); 1303 with data at 1 y (median age 1.1 y); 1361 with data in early childhood (median age 3.1 y); 1041 with complete data on covariates and CF behaviours; 147 censored (no early childhood dietary data); 894 with complete covariate/exposure data and dietary data. FIGURE 2, from the crop: U has arrows into baseline covariates L (child sex; household income; maternal education, BMI and diet quality during pregnancy), infant feeding V and CF practices A, and none into Y. The crop's top-left corner carries a cut running-header fragment ("8 ... Switkowski et al."), part of the printed page header. Tables 2-4 checked against the PDF pp. 7-8 renders. Figure-label inventory: 2 article figure labels (FIGURE 1-2) plus Supplemental Figures 1-3 (online only) and 4 table labels (the "Table 5" hit is Supplemental Table 5); 2 article figures extracted, no shortfall. -->


## Limitations

As stated by the authors (p. 1113):

- Possible unmeasured confounding, e.g. by family cultural background, "which would affect the assumption of conditional exchangeability"; socioeconomic status and access to health information and nutritious food affect both CF and later food selection.
- Exposure data from a mailed questionnaire, with complete exposure and covariate data "on about half of our cohort"; high proportions of high-income households and college-educated mothers may limit generalizability.
- Many statistical tests in the component analyses.
- Mother-reported CF behaviours and child diet; the FFQ did not specify portion sizes, so child intake is "subject to measurement error, yet our FFQ should rank participants accurately" (p. 1113), and the authors were "not able to accurately estimate or account for total energy intake" (p. 1113).
- The authors could examine timing of introduction but not the impact of frequency of exposure to sweet tastes or flavor/texture variety, and could not control for frequency; variability in frequency within exposed groups "likely attenuated our estimates".
- A randomized trial of CF behaviours "would improve our ability to provide clear recommendations" (p. 1113).

Source-internal differences and wording, recorded as printed: the abstract and text speak of estimated ATEs and causal effects, while the titles of Tables 2–4 read "Estimated association of …", and the Discussion uses "was associated with" for the same estimates; the abstract rounds the exposure prevalences to 12%, 93% and 32% of mothers, while Table 1 gives 11.5%, 92.7% and 31.7% of the 1041 and Tables 2–4 give 12.1%, 93.0% and 32.6% of the 894; the Covariates paragraph cites ref 36 (Hernán and Robins, *Causal inference: what if*) for the infant breastfeeding status obtained "from the 6-mo interview".

## Connections

- [ip-weighting](../methods/ip-weighting.md) (uses) / [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md): IP weighting of MSMs (ref 36 is *Causal inference: what if*; ref 33 Robins, Hernán and Brumback 2000).
- [src-chiu-2020-intergenerational-exposure-interventions](src-chiu-2020-intergenerational-exposure-interventions.md): ref 37, an application of IP weighting to longitudinal pre-birth cohort data by the same group (Young).
- [src-aris-2021-separating-algorithms-questions](src-aris-2021-separating-algorithms-questions.md): ref 38, the same group's causal analysis of birth cohort studies (early BMI rebound).
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes): stated as no unmeasured confounding, represented in Figure 2 by the absence of an arrow from U into Y.
- [positivity](../assumptions/positivity.md) (assumes): assessed through weight distributions.
- [consistency](../assumptions/consistency.md) (assumes): stated with no interference.
- [selection-bias](../concepts/selection-bias.md): IP weighting for censoring adjusts for selection bias due to missing outcomes.
- [dag](../concepts/dag.md): Figure 2.

## Common confusions

- **ATE vs subgroup ATEs**: the overall estimate is a marginal ATE in the study population; the sex- and feeding-specific estimates come from an MSM with exposure-by-modifier terms and weights whose numerators condition on the modifier.
- **Unweighted regression vs IP-weighted MSM**: Tables 2–4 report both; the "Linear regression model" row has no covariate adjustment, so it is a crude contrast, not the covariate-adjusted multivariable linear regression that the Methods contrast with IP weighting (p. 1108); the main text reports no such adjusted regression estimates (the supplement was not available to check).
- **Censoring weight vs exposure weight**: the 147 children without outcome data enter the weight models but receive a weight of 0 in the outcome regression; the censoring weight addresses selection bias, the exposure weight confounding.
- **Effect modification vs interaction**: the subgroup differences are reported as interaction-term coefficients from a model with one exposure, i.e. effect modification by sex or feeding, not the joint effect of two interventions.

## Quotes

> We estimated effects of 3 CF behaviors on early childhood diet quality using inverse probability (IP) weighting of marginal structural models (MSMs). (Abstract, p. 1105)

> In the absence of such trials, well-designed and appropriately analyzed observational studies are needed to provide evidence-based guidance on causal effects (p. 1106)

> As in any analysis of observational data, we require assumptions to interpret our IP-weighted estimates in terms of ATEs in the study population and within subgroups of interest. (p. 1108)

> The assumption of no unmeasured confounding is represented by the absence of an arrow from U into outcome Y (p. 1108)

> Delayed introduction of sweets/juice, continued offering of refused foods, and early flavor/texture variety may all result in higher childhood diet quality. (Abstract, p. 1105)

## Open Questions

- The interaction-term CIs all include 0 (e.g. 4.7, −0.8 to 10.3); how much weight should the subgroup-specific ATEs carry?
- Is the 1-year questionnaire exposure (reported after the fact) a well-defined intervention, e.g. "continued offering" measured as agreement with an attitude statement?
- Would the effects persist to later childhood, as the authors propose to examine?

## Personal Notes

<!-- User's reflection zone. AI does not read or write this section (Convention 7). -->

<!--
## __ingest_review

Tier 1 light review (2026-10-07, drafted_by claude(claude-opus-5-5), ingest-only session):

1. Source-grounding: yes. Claims cite printed pages, Tables 1-4 and Figures 1-2; supplementary content cited only as the text reports it; sources: holds the one citation_key.
2. Out-of-source: yes. Connections to refs 33, 36, 37, 38 are named as refs; concept-page links are the paper's own assumptions and Figure 2.
3. Term-drift: yes. Checked against "Conditional exchangeability vs No unmeasured confounding" (the paper equates them: "conditional exchangeability, or no unmeasured confounding"; kept as printed), "PSM vs IPW", "Confounding vs Selection bias" (separate exposure and censoring weights), "Effect modification vs Interaction", "Conditional vs Marginal effect measure", "SUTVA (the compound) vs Consistency + no-interference" (listed separately as assumptions 3 and 4).
4. Common confusions: yes. Section present; row citations not required on source pages (v2.23).
5. Quantitative fidelity: yes. Abstract and text numbers checked against pdftotext -enc UTF-8 output; Tables 2-4 checked against the PDF pp. 7-8 renders; Table 1 values only as the text states them plus the overall row. Wording and rounding differences recorded as printed in ## Limitations.
6. Negation & qualification fidelity: yes. Kept: "may all result", "may depend", "did not adjust for confounding", "no randomized trials", "may be difficult", "found no difference in results", "no evidence of imbalance", "no evidence for an effect", "could be much higher", "likely attenuated".
7. Causal vs associational language: yes. The paper's "ATE", "effects" and "may all lead to" kept for its estimates; the tables' "Estimated association" and the Discussion's "was associated with" recorded as printed, not upgraded or downgraded.
8. Cross-page conflict: no conflict with an existing canonical page; no ## Knowledge Conflict block.

Frontmatter (mantra):
- study_design observational: a prebirth cohort analysed with IP weighting of MSMs for point exposures; no target trial wording (0 hits) or protocol.
- paradigm Robins: IP weighting of marginal structural models (refs 33 Robins, Hernán and Brumback 2000; 35 Robins 1998; 36 Hernán and Robins 2020), matching the vault's classification of ref 37 (Chiu 2020, same group). The paper also uses potential-outcome definitions and a causal DAG (Figure 2), so hybrid is the alternative; Robins kept because the estimator and the assumption list follow the Hernán-Robins framework.
- estimand ATE: named by the paper ("We estimated average treatment effects (ATEs)", abstract; "estimate of the ATE in the study population", p. 1109). The subgroup estimates are ATEs within strata of sex and feeding (conditional on the modifier), recorded in ## Common confusions rather than as a second enum value.
-->
