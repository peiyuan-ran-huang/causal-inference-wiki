---
title: "Simulations and directed acyclic graphs explained why assortative mating biases the prenatal negative control design"
type: source
tags:
  - negative-control-exposures
  - parental-comparison
  - assortative-mating
  - collider-bias
  - selection-bias
  - DAG
  - simulation
  - prenatal
  - ALSPAC
  - observational
created: 2026-10-06
last_updated: 2026-11-16
status: cross-verified
audit_scope: facts-only
audited_on: 2026-11-16
audited_by: CI-wiki-audit-v0.25
cross_model_verified_by: codex(gpt-6.1-sol)
cross_model_verified_on: 2026-11-16
sources:
  - madley-dowd2020simulationsdirectedacyclic
citation_key: madley-dowd2020simulationsdirectedacyclic
study_design: methods-paper
doi: 10.1016/j.jclinepi.2019.10.008
paradigm: Pearl
drafted_by: claude(claude-opus-5-5)
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-11-16 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1016/j.jclinepi.2019.10.008](https://doi.org/10.1016/j.jclinepi.2019.10.008)

# Simulations and directed acyclic graphs explained why assortative mating biases the prenatal negative control design

Madley-Dowd P, Rai D, Zammit S, Heron J. *J Clin Epidemiol* 2020;118:9–17 (accepted 29 October 2019; published online 2 November 2019). Open access, CC BY. Supplementary material: Appendices A–E (one file).

## TL;DR

In the prenatal negative control design (maternal exposure = exposure of interest; paternal exposure = negative control exposure), assortative mating makes the two parental exposures correlated. Using DAGs and a simulation study, the authors show that the paternal-only model (Model 2) is then biased (p. 11) and, where there is an independent effect of paternal smoking in pregnancy on the outcome, the maternal-only and paternal-only models (Models 1 and 2) are biased by each other (p. 14), so the maternal–paternal difference shrinks toward zero, whereas the mutually adjusted model (Model 3) did not suffer from such bias in the simulations. They conclude that interpretation should rest on Model 3, while noting that mutual adjustment will not resolve every issue of the design (for example, nonlinear combinatory effects of the two exposures, and confounders that are unadjusted or poorly measured; imbalanced confounder adjustment may also bias the comparison but was not tested) and that it costs precision when assortative mating is strong.

## Background

The paper restricts itself to negative control **exposures** ("negative exposure"), not negative control outcomes (p. 9). In the prenatal version of the design, the association of maternal exposure with an offspring outcome (the association of interest, **AOI**) is compared with the association of the paternal exposure with the same outcome (the negative control association, **NCA**); a substantially more extreme AOI than NCA "provides evidence in favor of the association being causal", which requires that the AOI and NCA share similar confounding structures (pp. 9–10). Smoking, alcohol use, caffeine use and BMI have all been suggested to be correlated within couples as a result of positive assortative mating (p. 10).

Three models are usually run (p. 10): **Model 1** (maternal exposure only), **Model 2** (paternal exposure only) and **Model 3** (both, mutually adjusted). Estimates are compared between Models 1 and 2 and within Model 3. The authors state that the value of comparing within Model 3 over comparing estimates between Models 1 and 2 had been mentioned briefly, in the appendices of Lipsitch et al.'s description of the design (ref 1) and in Davey Smith's letter on that article (ref 4), and that why it matters "has not been adequately demonstrated or discussed in the literature so far" (p. 10). The paper's aim is to explain that, with DAGs and a simulation (pp. 10–11).

Positive assortative mating is defined as the tendency to mate with a partner who has the same value of a characteristic; negative assortative mating as a preference for a differing value (p. 10). Within-couple similarity can arise (1) from selection on the characteristic itself or (2) from selection on its determinants (e.g., age, education, psychiatric and personality traits); the authors state that "[e]valuation of the evidence of the nature of exposure characteristics being similar between parents is beyond the scope of this study" (p. 10), but expect their work to show that the impact of (1) and (2) is similar in the negative control setting (p. 10).

## Methods

**Motivating example (p. 11).** Maternal smoking during pregnancy (exposure, M), paternal smoking during pregnancy (negative exposure, P), offspring IQ score (outcome, Y). C_M and C_P are maternal- and paternal-specific confounder sets. Mate selection on the exposure is S_exp; mate selection on confounders is S_C. Because a couple who have had a child "have selected each other", the selection variable is treated as controlled on (drawn boxed), and S_exp and S_C are colliders, so conditioning on them correlates the parents' exposures and confounders. For simplicity the DAGs assume paternal smoking has no causal effect on the outcome.

**DAG arguments (Fig. 1, pp. 11–12).**

- *Fig. 1A* (selection on the exposure, confounding ignored): one path, P → [S_exp] ← M → Y, biases the paternal coefficient in Model 2; Model 3 closes it. M has no backdoor path, so the maternal coefficient is unbiased in Models 1 and 3.
- *Fig. 1B* (selection on confounders; the association of C_M with M and with Y is assumed equivalent to that of C_P with P and with Y): M and P share some backdoor paths through C_M → Y and C_P → Y, but P has an additional one, P ← C_P → [S_C] ← C_M → M → Y, so Model 2's NCA carries extra bias that Model 1's AOI does not. Mutual adjustment closes the additional paths, after which M and P have the same backdoor paths again and the biasing of AOI and NCA is equivalent in Model 3.
- *Fig. 1C* (both kinds of selection): P has both extra paths (via S_C and via S_exp); mutual adjustment closes both.

**Simulation, part 1 (pp. 12–13).** Motivated by Fig. 1A, so only the P → [S_exp] ← M → Y "backdoor path" (p. 12) exists (confounder paths ignored).

- Binary M and binary P with assortative mating; each pair falls into one of four smoking combinations. Maternal smoking prevalence fixed at 24% (to mimic ALSPAC); paternal prevalence allowed to vary with the degree of assortment.
- Assortative mating quantified by the pair sexual isolation index (I_PSI; formula in Appendix A), which ranges from −1 to 1; values between 0 and 0.8 were studied (Table 1); negative assortative mating (I_PSI < 0) was not considered.
- Continuous outcome ("IQ score"): normal with mean 0 and variance 1 for children unexposed to maternal smoking, mean μ_M true and variance 1 for exposed; μ_M true varied from −5 to 5 in increments of 1; no paternal effect.
- Three linear regression models (Models 1–3). Difference between β_M and β_P computed between Models 1 and 2 and within Model 3, with bootstrap CIs (1,000 replications).
- 1,000 simulations; sample sizes 100, 1,000 and 10,000. Average bias of β_M and β_P and its Monte-Carlo standard error via Stata `simsum`; average difference and average CI bounds across simulations.
- A binary-outcome repetition is reported in Appendix B (findings "did not differ substantially", p. 12).

**Simulation, part 2 (p. 12).** Paternal smoking given an independent effect on the outcome (normal outcomes, variance 1): mean 0 (neither parent smokes), μ_m true (mother only), 2 (father only), μ_m true + 2 (both); μ_m true again −5 to 5 in increments of 1. This corresponds to Fig. 1A with an added P → Y arrow (p. 14).

**Supplement (Appendices A–E).**

- *A*: the I_PSI formula, computed from the four cell frequencies of the maternal × paternal smoking table, with each stage of the calculation tabulated (Table A2) for the five assortment levels.
- *B*: binary outcome with prevalence close to 10%; designed maternal smoking odds ratio (DMOR) 0.5 to 3 in 0.25 increments; logistic models; sample sizes 1 000 and 10 000 only, because samples of 100 "led to model convergence issues"; the difference is reported as a ratio of ORs (true value equals the DMOR, since the paternal OR is 1).
- *C*: Supplementary Fig. C1 (the part-2 analogue of Fig. 3).
- *D*: a planned (not executed) applied example in ALSPAC, maternal smoking in pregnancy and offspring intellectual disability, with "partner" substituted for "paternal" because not all partners are the biological father; "[i]t has been argued that when the exposure is a behaviour, such as smoking, whether the partner is the biological father is not important", while "[w]here the exposure is biological, such as BMI, non-paternity may be of greater relevance" (Appendix D). Binary and continuous smoking at 18 weeks' gestation; confounders captured in pregnancy (parental age, education, social class, financial difficulties, antenatal depression, alcohol use, child parity); a fourth, mutually adjusted model with a maternal × partner interaction term, compared with Model 3 by a likelihood ratio test, to detect nonlinear combinatory effects. Where maternal and partner confounders correlate highly, the maternal value may proxy for the partner's; "[w]here there is low correlation between maternal and partner confounding variables and both are important predictors of the outcome, both should be included in the set of adjustment variables" (Appendix D); because more mothers than partners participate, a complete-case sample "may decrease substantially" when both maternal and partner confounders are included (Appendix D). Fig. D1 is the DAG.
- *E*: part 1 repeated (continuous outcome only; not repeated for the binary exposure "due to the potential for non-collapsibility to influence our findings", Appendix E) with error added to the paternal (negative) exposure only: (1) random error, (2) over-reporting of assortative mating, (3) over-reporting among maternal smokers only; error quantities 5%, 10% and 20%.

Note: the supplement's title page carries a different working title, "Mutual adjustment reduces assortative mating bias in the negative control design assessing a prenatal exposure".

## Identification

As the paper states it, the design's logic is comparative: an important assumption is "that the confounding structure of the AOI is equivalent or shared with that of the NCA" (p. 15), so that residual confounding should bias both associations equally and a substantially more extreme AOI than NCA is taken as evidence in favour of the association being causal via an in utero mechanism (pp. 9–10). The paper notes that the paternal exposure may itself have an in utero effect, such as "passive smoking or smoking-related changes in sperm quality" in its smoking and offspring depression example, but cites Davey Smith (ref 3) for the argument that "associations arising by such different mechanisms are unlikely to be equal in magnitude to that of the association with the maternal exposure" (p. 10).

The paper's contribution is to show, by reasoning on DAGs, how assortative mating breaks the equivalence for the **separate** models: conditioning on mate selection (a collider) opens paths into the paternal (and, when P has its own effect, the maternal) coefficient through the other parent's exposure. Within **Model 3** each exposure is adjusted for the other, which blocks the pathway that runs via the other parent's exposure (p. 15).

What mutual adjustment does **not** handle, per the authors:

- confounders that have not been accounted for in models or have not been well measured "will still lead to bias" (p. 15); part 2 states mutual adjustment can again eliminate the assortative-mating bias "but not bias by unadjusted confounding structures" (p. 14);
- nonlinear combinatory effects of the two exposures (p. 15).

The authors also raise, as, "[t]o our knowledge" (p. 15), untested, the possibility that adjusting for maternal but not paternal confounders "may result in the NCA containing more bias than the AOI" (p. 15).

Measurement error was not part of the DAGs or the main simulation (p. 16). In Appendix E, none of the three simulated types of error in the negative exposure influenced the mutually adjusted models, and the authors conclude that mutual adjustment "appears to reduce bias occurring in such a way"; they note that considering error only in the negative exposure assumes that "maternal report of maternal behaviour is measured with less error than maternal report of paternal behaviour" (Appendix E). The main text cites ref 40 for measurement error in the exposure or negative exposure leading to biased effect estimates (p. 16).

The authors also caution that the design "cannot be used to infer causality on its own" and that causality can only be asserted through triangulation across approaches (p. 16). They suggest a literature review before carrying out a negative control study, to assess whether the exposure, negative exposure and relevant determinant variables may be involved in mate selection (p. 16).

## Results

**Table 1 (p. 13). Frequency of observations in each maternal × paternal smoking category (%), and the I_PSI value.** (Column headers as printed; the fourth column is numbered "3)" in the source.)

| 1) No parent smokes | 2) Mother only smokes | 3) Father only smokes | 3) Both parents smoke | I_PSI value (quantity of assortative mating) |
|---|---|---|---|---|
| 38.0 | 12.0 | 38.0 | 12.0 | 0.0 |
| 45.6 | 9.6 | 30.4 | 14.4 | 0.2 |
| 53.2 | 7.2 | 22.8 | 16.8 | 0.4 |
| 60.8 | 4.8 | 15.2 | 19.2 | 0.6 |
| 68.4 | 2.4 | 7.6 | 21.6 | 0.8 |

**Part 1, no paternal effect (pp. 12–13; Figs. 2 and 3).**

- The maternal coefficient is unbiased in Models 1 and 3 at all levels of assortative mating, for positive and negative μ_M true (Fig. 2A, n = 10,000).
- The paternal coefficient is unbiased in Model 3, but Model 2 shows increasing absolute bias as assortative mating increases; no bias at I_PSI = 0 (Fig. 2B).
- A designed increase in the outcome from maternal smoking produced positive bias in Model 2's paternal coefficient; a designed decrease produced negative bias. Hence the Model 1 vs Model 2 difference is smaller than the true difference under assortative mating, and "tended toward 0" as assortment increased; the within-Model-3 difference "was unaffected by assortative mating and accurately estimated the true difference" (p. 13; Fig. 3).
- Collinearity cost: as assortment increases, the CI for the within-Model-3 difference widens, especially at small n; for small effects this "could lead to the conclusion of a null difference when one in fact does exist" (p. 13; Fig. 3, row 2, column 1: n = 100, true difference 1).

**Part 2, paternal effect present (p. 14; Fig. 4; Supplementary Fig. C1).**

- Without mutual adjustment the paternal effect now biases the maternal coefficient, increasingly with assortment; the bias in maternal β is the same for a true maternal effect of −5 as of +5, and the bias in paternal β appears unchanged from the no-paternal-effect data. The authors take this to suggest that the size and direction of each coefficient's bias depend on the other coefficient's effect size, not its own.
- Models with mutual adjustment show no bias for either estimate in any setting.
- The pattern for the maternal–paternal difference is very similar to part 1 (Fig. C1 vs Fig. 3).

**Supplement.**

- *Appendix B (binary outcome)*: the maternal coefficient is unbiased in the maternal-only and mutually adjusted models; the paternal-only model shows increasing absolute bias; the separate-model ratio of ORs tends toward 1 as assortment increases; the Model-3 ratio is not influenced, but its CI widens, more noticeably at smaller n.
- *Appendix E (error in the negative exposure)*: none of the error types influenced the mutually adjusted models. Random error (type 1) reduced bias in the paternal-only model at higher assortment, more so with more error (the authors consider this likely due to reduced maternal–paternal correlation). Types 2 and 3 gave bias greater than without error, present even with no assortative mating, converging toward the no-error bias as assortment increased. The appendix discussion phrases the conclusion as mutual adjustment "appears to reduce bias occurring in such a way".

## Figures

### Fig. 1 (page 3)
![Fig. 1](../source-figures/madley-dowd-2020-assortative-mating-prenatal-negative-control/raw/fig-03-page-3.png)

*Fig. 1. Directed acyclic graphs of the associations between variables in a negative control design with assortative behaviors. Refer to the text for descriptions of what (A), (B), and (C) represent. M is maternal smoking during pregnancy, P is paternal smoking during pregnancy, and Y is the offspring outcome. C_M and C_P are maternal- and paternal-specific confounders, respectively. S_C and S_exp are variables indicating mate selection based on confounding variables and on the exposure variable. S_C and S_exp are collider variables that when controlled for (such as when a couple have a child) induce correlation between the maternal and paternal confounders/exposures. Source: Madley-Dowd, Rai, Zammit & Heron (2020), J Clin Epidemiol 118:9–17, doi:10.1016/j.jclinepi.2019.10.008, p. 11.*

*Figure from Madley-Dowd et al. (2020), [original source](https://doi.org/10.1016/j.jclinepi.2019.10.008). Reproduced under CC BY.*

### Fig. 2 (page 5)
![Fig. 2](../source-figures/madley-dowd-2020-assortative-mating-prenatal-negative-control/raw/fig-04-page-5.png)

*Fig. 2. Plots of bias against quantity of assortative behavior for continuous outcome data for (A) the maternal coefficient and (B) the paternal coefficient. Error bars are 95% Monte-Carlo CIs across simulations. Sample size for data shown is 10,000. Note the large difference in Y-axis scale between the two plots. Source: Madley-Dowd, Rai, Zammit & Heron (2020), J Clin Epidemiol 118:9–17, doi:10.1016/j.jclinepi.2019.10.008, p. 13.*

*Figure from Madley-Dowd et al. (2020), [original source](https://doi.org/10.1016/j.jclinepi.2019.10.008). Reproduced under CC BY.*

### Fig. 3 (page 6)
![Fig. 3](../source-figures/madley-dowd-2020-assortative-mating-prenatal-negative-control/raw/fig-05-page-6.png)

*Fig. 3. Plot of the mean difference across simulations of maternal and paternal β coefficients against the quantity of assortative mating. 95% confidence bands are the mean lower and upper CI for the difference, produced using bootstrapping. We present the difference between the coefficients of the maternal and paternal only models (red band) and the mutually adjusted model (blue band) for sample sizes of 100, 1,000, and 10,000. (For interpretation of the references to color in this figure legend, the reader is referred to the Web version of this article.) Source: Madley-Dowd, Rai, Zammit & Heron (2020), J Clin Epidemiol 118:9–17, doi:10.1016/j.jclinepi.2019.10.008, p. 14.*

*Figure from Madley-Dowd et al. (2020), [original source](https://doi.org/10.1016/j.jclinepi.2019.10.008). Reproduced under CC BY.*

### Fig. 4 (page 7)
![Fig. 4](../source-figures/madley-dowd-2020-assortative-mating-prenatal-negative-control/raw/fig-06-page-7.png)

*Fig. 4. Plots of bias against quantity of assortative mating for continuous outcome data with a maternal and paternal effect for (A) the maternal coefficient and (B) the paternal coefficient. Error bars are 95% Monte-Carlo CIs across simulations. Sample size for data shown is 10,000. Source: Madley-Dowd, Rai, Zammit & Heron (2020), J Clin Epidemiol 118:9–17, doi:10.1016/j.jclinepi.2019.10.008, p. 15.*

*Figure from Madley-Dowd et al. (2020), [original source](https://doi.org/10.1016/j.jclinepi.2019.10.008). Reproduced under CC BY.*

<!-- Page numbering: each heading's "(page N)" is the PDF page index from manifest.json (page_no); each caption's "p. NN" is the printed journal page (journal page = PDF page + 8). Subscripts in the captions (C_M, S_exp, ...) are flattened from the typeset subscripts. Docling ground truth (raw/) also holds 2 page-1 decorative graphics, fig-01-page-1.png (Elsevier logo) and fig-02-page-1.png ("Check for updates" badge), label-less and non-substantive, preserved in raw/ and excluded from this view. Docling also detected 1 table (Table 1), which is not in the manifest (wrapper v0.1 limitation) and is transcribed in ## Results from the page render. Figure-label inventory: 4 labelled figures in the text layer vs 4 labelled figures extracted. The supplement's figures (B1, B2, C1, D1, E1) are embedded images in the supplement and were not extracted. -->

## Limitations

As stated by the authors:

- Confounding variables were not included in the simulations; whether imbalanced adjustment of maternal and paternal confounders influences bias was not tested (p. 15).
- Smoking was simulated as binary, which cannot capture differences in smoking quantity between concordant and discordant couples, so the outcome risk "may therefore not be accurately represented by a model using a simple linear combination of maternal and paternal effect"; mutual adjustment "is not able to resolve nonlinear combinatory effects" (p. 15). Categories of parental concordance (equivalent to an exposure × negative-exposure interaction) may be better, but if those categories differ in confounding structure the design may not be appropriate (p. 15).
- Measurement error was not considered in the DAGs or the main simulation, which the authors call "a pertinent issue" because in some cohorts the mother provides information on both her own and her partner's exposure, and "the latter may suffer more from measurement error" (p. 16); only explored in Appendix E (p. 16).
- Error was considered only in the negative exposure; the authors state that the evidence they cite "does not suggest that the error rate of maternal self-report and maternal report of paternal smoking is equivalent as the 5% error rate for maternal self-report is among non-smokers only", and that "[i]t is also unclear whether those who self-report with error are the same individuals who would report with error for their partners" (Appendix E). They also suggest that assortment of behaviours "may influence the error in the negative exposure" and that "exposure discordant couples may be more likely to rely on maternal report of paternal behaviours", describing these patterns as "speculative" and stating that "further research is required" (Appendix E).
- Strong assortment inflates the standard errors of the Model-3 coefficients, especially at small n, making the AOI–NCA difference more ambiguous (p. 15).

Page note (not an author-stated limitation): the applied ALSPAC example (Appendix D) is a described plan, with no results reported.

## Connections

- [src-lipsitch-2010-negative-controls](src-lipsitch-2010-negative-controls.md) (ref 1): the epidemiological framing of negative controls; per this paper, its appendices briefly mention the value of comparing estimates within the mutually adjusted model over comparing estimates between Models 1 and 2 (p. 10).
- [src-smith-2012-negative-control-exposures](src-smith-2012-negative-control-exposures.md) (ref 4, cited together with the authors' reply): Davey Smith's letter to the editor on Lipsitch et al.'s article (p. 10); this paper cites it, with ref 1, as a brief prior mention of the value of comparing estimates within Model 3 over comparing estimates between Models 1 and 2 (p. 10), and alone for the earlier suggestion that estimates from different modelling approaches are influenced differently by assortative mating.
- [src-lipsitch-2012-negative-control-exposures](src-lipsitch-2012-negative-control-exposures.md): the authors' reply that ref 4's citation string includes ("author reply 351-2").
- [src-davey-smith-2003-mendelian-randomization](src-davey-smith-2003-mendelian-randomization.md) (ref 43): cited, with other MR papers, as one of the approaches for triangulating prenatal-exposure evidence.
- [collider](../concepts/collider.md) (uses) / [collider-bias](../pitfalls/collider-bias.md): mate selection (S_exp, S_C) is the collider.
- [selection-bias](../concepts/selection-bias.md): the bias mechanism here is selection (mate choice) conditioning, not common-cause confounding of each association.
- [backdoor-path](../concepts/backdoor-path.md) / [d-separation](../concepts/d-separation.md): which "backdoor paths" (the paper's term, p. 11) each model leaves open.
- [src-weisskopf-2016-imperfect-negative-control-exposures](src-weisskopf-2016-imperfect-negative-control-exposures.md): related vault page on negative control exposures that are not perfectly null; not cited by this paper.
- [src-lawlor-2017-triangulation-aetiological-epidemiology](src-lawlor-2017-triangulation-aetiological-epidemiology.md): the vault's triangulation source; this paper calls for triangulation (p. 16) but does not cite that article.
- [src-sharp-2026-parental-prenatal-influences-child-health-multicohort](src-sharp-2026-parental-prenatal-influences-child-health-multicohort.md): a multicohort study of prenatal influences on child health, which, per the Sharp 2026 source page, cites this paper (its ref 39).

## Common confusions

- **Negative control exposure vs negative control outcome**: the paper deals only with negative control exposures (the paternal exposure replaces the maternal one) and explicitly sets negative control outcomes aside (p. 9).
- **Assortative-mating bias vs confounding**: the bias here does not come from a common cause of each parent's exposure and the outcome; it comes from conditioning on mate selection (S_exp and S_C are "collider variables", p. 11), which links the two parents' exposures (and confounders). Mutual adjustment closes the collider-opened path that runs through the other parent's exposure; under selection on confounders, the collider paths through the confounders remain open (pp. 11–12), and confounding that is unadjusted or not well measured still biases the estimates (pp. 14–15).
- **Between-model vs within-model comparison**: a maternal-versus-paternal comparison can mean comparing Model 1 with Model 2 (each exposure alone) or comparing the two coefficients inside Model 3. Under assortative mating only the latter is unbiased in this paper's simulations.
- **Bias vs precision**: in the simulations Model 3 removes the assortative-mating bias but loses precision as the parental exposures become collinear (p. 13).

## Quotes

> Mutual adjustment for maternal and paternal exposure prevents bias from assortative mating influencing the conclusions of a negative control design. (p. 9)

> The effect estimate of one exposure is biased by the "other" exposure (i.e., the effect size of the AOI leads to bias in the effect estimate of the NCA and vice versa). (p. 14)

> An alternative approach to dealing with assortative mating has been suggested in which the father's association is modeled only in families where the mother does not smoke [39]. A possible pitfall of this approach is that it may change the distribution of confounding factors across levels of maternal and paternal smoking behavior in the data set used for analysis, leading to bias even after mutual adjustment. As the AOI and NCA would no longer share the same confounding structure the two associations would be biased to different extents by confounders and so comparison of the two may not be useful. We would argue that mutual adjustment in a dataset that includes all families is a better strategy as it maintains equivalent confounding structures while blocking backdoor paths resulting from assortative mating. (p. 15)

> Mutual adjustment is not able to resolve nonlinear combinatory effects of exposure and negative exposure. (p. 15)

> When performing a negative control study in the presence of assortative mating, the estimates used for interpretation should be those of the mutually adjusted model, although this will not resolve all issues of the negative control design. (p. 16)

> It is important to remember that the negative control design cannot be used to infer causality on its own. (p. 16)

## Open Questions

- The simulations ignore confounders; how much bias does adjusting for maternal confounders only (using them as proxies for the partner's, as Appendix D says may be done where maternal and partner confounders correlate highly) leave in the NCA relative to the AOI? The authors flag this, "[t]o our knowledge" (p. 15), as untested.
- How should the AOI–NCA difference be interpreted when Model 3's CI is wide because of strong assortment: is there a decision rule beyond "more ambiguous"?
- Do the results carry over to continuous exposures and to exposures with nonlinear joint effects, where, in the authors' words, "[i]t may be better to use categories of smoking concordance between parents (equivalent to using an interaction term between exposure and negative exposure)" (p. 15)?

## Personal Notes

<!-- User's reflection zone. AI does not read or write this section (Convention 7). -->

<!--
## __ingest_review

Tier 1 light review (2026-10-06, drafted_by claude(claude-opus-5-5), ingest-only session):

1. Source-grounding: yes. Every claim cites a journal page of the main article or a named supplement appendix; sources: holds the one citation_key.
2. Out-of-source: yes. Connections entries that the paper does not cite (Weisskopf 2016, Lawlor 2017, the vault concept pages) are labelled as vault links, and "not cited by this paper" is stated where relevant.
3. Term-drift: yes. Terms follow the Disambiguation Dictionary; the bias is described as collider/selection-induced, kept distinct from confounding (row "Confounding vs Selection bias").
4. Common confusions: yes. Section present; row citations not required on source pages (v2.23).
5. Quantitative fidelity: yes. Table 1, 24%, I_PSI 0-0.8 and -1 to 1, mu range -5..5 step 1, 1,000 simulations, 1,000 bootstrap replications, n = 100/1,000/10,000, paternal effect 2, DMOR 0.5-3 step 0.25, error 5/10/20%, main-text numbers checked against page renders (PDF pp. 1-8); supplement numbers from the markitdown conversion of the docx. Table 1's duplicated "3)" header kept as printed.
6. Negation & qualification fidelity: yes. "but not bias by unadjusted confounding structures", "not able to resolve", "has not been tested", "cannot be used to infer causality on its own", Appendix E's "appears to reduce" all kept.
7. Causal vs associational language: yes. The paper's own causal/bias wording kept; no upgrade of the applied example (not executed).
8. Cross-page conflict: no conflict found with existing negative-control pages (Lipsitch 2010, Smith 2012, Lipsitch 2012, Weisskopf 2016); no ## Knowledge Conflict block.

Mantra (frontmatter paradigm: Pearl): candidates Pearl / hybrid (sibling negative-control pages carry hybrid). Scope evidence: the full main text (PDF pp. 1-8) and the whole supplement were read; the identification argument is entirely backdoor paths and colliders on DAGs (citing Pearl 2000, ref 34); no potential-outcome notation, no counterfactual estimand and no g-method appears anywhere. The siblings' hybrid reflects Lipsitch et al.'s formal framework, which this paper does not use. Classification held at Pearl; flag for the audit session if it prefers vault-wide consistency with the siblings.
No estimand field: the paper makes no specific estimand claim (regression coefficients in simulated data).
-->
