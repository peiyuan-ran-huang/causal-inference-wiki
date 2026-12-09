---
title: "Triangulation in Aetiological Epidemiology"
type: source
tags:
  - triangulation
  - causal-inference
  - MR
  - IV
  - RCT
  - confounding
  - methods-paper
  - negative-control
created: 2026-06-07
last_updated: 2026-06-11
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-09
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources:
  - lawlor2017triangulationaetiologicalepidemiology
citation_key: lawlor2017triangulationaetiologicalepidemiology
study_design: methods-paper
doi: 10.1093/ije/dyw314
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1093/ije/dyw314](https://doi.org/10.1093/ije/dyw314)

# Triangulation in Aetiological Epidemiology

## TL;DR
Lawlor, Tilling & Davey Smith propose a definition and minimum criteria for triangulation in aetiological epidemiology: integrating results from multiple approaches with different and unrelated key sources of potential bias to strengthen causal inferences, with emphasis on making the expected direction of bias explicit for each approach and accounting for differences in duration and timing of exposure.

## Background
Aetiological epidemiology seeks to understand what causes differing levels of disease in populations, but there is considerable debate about the circumstances under which causality can be tested or assumed. Well-conducted RCTs provide the best causal evidence for treatment effectiveness, but are not always feasible or ethical (e.g., for exposures such as breastfeeding, alcohol consumption, smoking, or circumstances influencing social justice). The cost of developing and trialling interventions highlights the importance of obtaining the best causal evidence about exposures before proceeding to intervention development.

The term "triangulation" has been used in quantitative surveying since at least the 1600s to describe calculating a distance that is difficult (or impossible) to measure from two or more easier-to-measure distances. Its more recent use in qualitative and quantitative research has been criticized for lacking clear definitions or criteria. The authors argue that the meaning in aetiological epidemiology is analogous to the original surveying use: there is a measure that cannot be easily obtained (an unbiased causal effect estimate), and you estimate it from different locations (different approaches with different sources of bias).

Other methods of integrating evidence (independent replication, meta-analysis, systematic reviews) compare results from the same study design under the assumption that all are unbiased and estimating the same underlying causal effect. Triangulation differs by integrating data from methodologically different approaches with different biases, exploiting these differences to draw qualitative conclusions. This has features in common with Austin Bradford Hill's concept of "consistency" (results "repeatedly observed by different persons, in different places, circumstances and times").

## Methods
This is a methods/framework paper (IJE Original article) that proposes a definition, criteria, and practical framework for triangulation rather than reporting empirical analyses. The paper's methodological contribution is structured as:

1. **Definition**: "The practice of strengthening causal inferences by integrating results from several different approaches, where each approach has different (and assumed to be largely unrelated) key sources of potential bias."

2. **Minimum criteria** for triangulation in aetiological epidemiology (five criteria):
   - (i) Results from at least two, but ideally more, different approaches with differing and unrelated key sources of potential biases are compared.
   - (ii) The different approaches address the same underlying causal question.
   - (iii) For each approach, the duration and timing of exposure it assesses is taken into account when comparing results.
   - (iv) For each approach, the key sources of bias are explicitly acknowledged when comparing results.
   - (v) For each approach, the expected direction of all key sources of potential bias are made explicit where feasible, and ideally within the set of approaches being compared there are approaches with potential biases in opposite directions.

3. **Catalogue of approaches**: Table 1 summarizes several "conventional" and additional aetiological approaches (RCTs, multivariable regression in observational data, cross-context comparisons, different control groups in case-control studies, natural experiments, within-sibship comparisons, IV analyses including IV of intermediates in RCTs, genetic IVs/MR, non-genetic IVs, and exposure and outcome negative control studies), with descriptions, assumptions, and key sources of bias for each.

4. **Distinction from sensitivity analysis**: Applying different statistical methods (stratifying, propensity scores, IPW, g-computation, parametric g-formula) to the same dataset is not triangulation as defined in this paper, because these share the same key sources of bias (same measurement error, same residual confounding from the same unobserved confounders). Finding similar results from multiple such methods and concluding this is the correct causal answer "would be clearly wrong; the similar answer is likely to be the (residually) confounded answer."

5. **Three illustrative examples** applying the triangulation framework to real aetiological questions (see Results).

## Identification
The paper does not identify a single set of identifying assumptions for triangulation itself (as it is a meta-methodological framework, not a single estimation approach). Instead, it catalogues the identifying assumptions of the constituent approaches and emphasizes that triangulation's strength comes from the assumptions being different and unrelated across approaches.

Key assumptions discussed for the constituent approaches include:

- **RCTs**: Intervention groups are similar except for the intervention (randomization); key sources of bias include lack of concealment, failure to maintain original randomized status, lack of blinding, and differential loss to follow-up.
- **Multivariable regression in observational data**: No residual confounding (all confounders accurately measured and controlled for); no selection bias; non-differential misclassification. Key bias: unmeasured or poorly measured confounders, reverse causality, differential misclassification.
- **IV analyses (including MR)**: IV is robustly associated with exposure; IV is not associated with confounders of the exposure-outcome association; the exclusion restriction criterion (IV is not related to the outcome other than via its association with the exposure). The paper discusses at length how violation of the exclusion restriction through horizontal pleiotropy is likely to be the main source of bias in MR, and how MR-Egger and the weighted median estimator can be used as sensitivity analyses.
- **Within-sibship comparisons**: Little or no individual-level confounding; controls for observed and unobserved shared (familial) confounding. Key bias: individual confounding when siblings are raised in different environments; bias due to misclassification is amplified compared with studies of unrelated individuals.
- **Negative control studies**: Key sources of bias (confounders, misclassification, other biases) are the same for the real and negative control exposures/outcomes; the negative control exposure does not have a causal effect on the real outcome (or vice versa).
- **Cross-context comparisons**: Confounders are different between the populations being compared; results are not due to true differences in causal effects between populations. Key bias: confounders are in fact the same, or there are differential sources of bias beyond confounding structure differences.
- **Natural experiments**: Populations are similar except for the naturally or quasi-randomized exposure. Key bias: populations differ on confounding characteristics; ecological fallacy if population-level associations are interpreted as individual-level.

The paper emphasizes that triangulation is most powerful when the key sources of bias of the different approaches would predict findings in opposite directions if caused by bias, because convergent results then strongly support a causal interpretation.

## Results
The paper's results are its normative framework and three illustrative examples.

**Key normative claims**:

- Triangulation currently provides mostly a qualitative assessment of the strength of evidence regarding causality; methods for quantitative pooling across approaches with different biases could be developed but are beyond the paper's scope.
- Where results from different approaches fulfilling the criteria point to the same conclusion, this strengthens causal inference. "Pointing to the same conclusion does not mean that the results are statistically consistent and could be pooled."
- Where results point to different causal answers, understanding the key sources of bias can direct researchers to what further research is needed.
- Some approaches contain built-in comparisons expected to produce bias in different directions (cross-context comparisons, different control groups, negative control studies), making them particularly useful in triangulation.

**Example 1 (effect of lower SBP on CHD risk)**: Three approaches (multivariable regression in prospective cohorts, IV of intermediate in RCTs of antihypertensives, two-sample MR) all pointed in the same direction of lower SBP causing reduced odds of CHD. Magnitudes differed: greatest for MR, intermediate for prospective cohorts, least for RCTs. Expected direction of key biases (residual confounding in cohorts, combined SBP/DBP effect attributed to SBP alone in RCTs) would exaggerate effects in the RCT and cohort approaches relative to MR, yet MR showed the largest effect. When differences in exposure duration were accounted for (mean 13.2 years in cohorts, 4.6 years in RCTs, whole life ~54.9 years in MR), the three sets of results became broadly consistent, supporting the conclusion that "lower SBP causally reduces CHD risk and the greater duration of exposure to lower SBP, the greater the CHD risk reduction."

**Example 2 (effect of maternal gestational glucose on offspring birthweight)**: Four approaches compared (multivariable regression in pregnancy cohorts, cross-context comparison between White British and Pakistani women in the Born in Bradford study, MR, and IV of intermediate in an RCT). All showed positive associations of maternal fasting glucose with birthweight. Effect magnitudes from the IV RCT (>300 g per 1 mmol/l) and MR (>300 g per 1 mmol/l) were stronger than the fully adjusted multivariable analyses (~115 g per 1 mmol/l). The cross-context comparison suggested residual confounding in the European multivariable approach (Pakistani women, in whom confounding structures differed, showed a weaker association). When plotted against estimated cumulative exposure duration, results provided some support for a cumulative duration effect, with the RCT result appearing as an outlier (likely exaggerating the effect due to assumptions about change in glucose in the control arm). The authors would suggest that "our triangulation effort highlights the need for additional evidence."

**Example 3 (effect of having been breastfed on later BMI)**: Five approaches compared (meta-analysis of prospective cohort studies, cross-context comparison between UK and LMIC cohorts, within-sibship comparisons, RCT of breastfeeding promotion, and a negative outcome control study using home invasion by mice and pigeons as negative control outcomes in the ALSPAC cohort). The meta-analysis showed an inverse association that attenuated with adjustment for confounders and showed evidence of publication bias. Cross-context comparisons showed an inverse association in the UK but not in LMICs where SEP-breastfeeding confounding was absent or reversed. Within-sibship analyses were too imprecise to be informative. The RCT showed no effect on BMI at ages 6.5 or 11.5 years. The negative control study showed that breastfeeding was inversely associated with reported home invasion by pigeons (same direction and magnitude as obesity), suggesting the breastfeeding-obesity association was due to residual confounding. Conclusion: "with the exception of the within-sibling analyses, which were too small to provide reliable estimates, all of the approaches in this example point to no meaningful causal association between having been breastfed and later BMI."

## Figures

Three figures were extracted from the source PDF via per-page Docling (`extract-figures.py`, Docling 2.94.0; whole-PDF Docling OOM'd on this 21-page PDF, so figure pages 8, 12 and 14 were split out with pypdf and run single-page). All three captions auto-matched at Tier 1 and all three images were visually verified against their captions. Figure 1's full multi-panel legend (the panel-by-panel walkthrough of the three IV assumptions) was transcribed verbatim from the source PDF (page 8) on 2026-06-09 and cross-checked across two independent text extractions (pdftotext + PyMuPDF); Figures 2 and 3 reproduce the complete legends (watermark sidebar text stripped; the "1 − risk ratio" minus sign restored in Figure 2).

### Figure 1 (page 8)
*[Figure omitted from the reader edition; see the original source.]* Figure 1
*Figure 1. Illustrative example of instrumental variable analyses in RCTs and Mendelian randomization studies to answer aetiological questions of the effect of a risk factor (LDLc) on an outcome (CHD). The figure shows directed acyclic graphs (DAGs) of instrumental variable (IV) analyses to test the causal effect of low-density lipoprotein cholesterol (LDLc) on coronary heart disease (CHD). In a and b, the IV is randomization to receiving a statin or not (i.e. this is an example of IV analyses to test an intermediate in an RCT); statins are 3-hydroxy-3-methylglutaryl-coenzyme (HMG-CoA) reductase inhibitors. In (c) and (d), the IV is genetic variants in the HMGCR gene (i.e. this is an MR study); these variants mimic HMG-CoA reductase inhibition. In (e) and (f) the IV is genetic variants (MR) that are independent of those in the HMGCR genes. The three key assumptions of IV analyses are illustrated in (a), (c) and (e), that the: (i) IV ‘Z’ (randomization to statins in a and genetic variants related to LDLc in (c) and (e) is (or is plausibly) robustly related to the risk factor (LDLc in all figures); (ii) IV is not related to confounders (shown by letter C in all figures) for the risk factor-outcome association (shown by the lack of an arrow from C to Z in all figures); (iii) IV only affects the outcome ‘Y’ (CHD) through its effect on the risk factor ‘X’ (LDLc). This last assumption is known as the exclusion restriction criteria. In the RCT of statins example, we know that assumption (i) is true, and if the RCT is well conducted then assumption (ii) will be true. If, however, statins are directly (independently of LDLc) related to other factors which then affect CHD, assumption (iii) will be violated and the estimated causal effect a biased estimate of the true effect of LDLc. There is some evidence that statins do relate to a wide range of other lipids and fatty acids in addition to LDLc,⁴⁶ though whether these are caused by the statins independent of LDLc and affect CHD is currently unknown. If they do (as shown as an illustrative example in (b) then the estimate of the LDLc effect on CHD is likely to be biased (what is assumed to be the effect of LDLc on CHD will be the combined effect of LDLc and other lipids/fatty acids on CHD). In the MR example of variants in the HMGCR gene, we know that assumption (i) is correct and there is evidence that assumption (ii) is also this is likely to be true.⁴⁴ As with the RCT example, in MR we are often most worried about violation of assumption (iii), due to genuine (horizontal) pleiotropy in MR³⁵–³⁸–i.e. that variants in HMGCR influence other factors independently of LDLc which in turn (independently of LDLc) affect CHD (d). As these variants are mimicking the action of statins, then any pleiotropy is likely to be similar to that seen for statins⁴⁶ (d). By contrast, (e) and (f) show the use of genetic variants that are unrelated to HMGCR. Although there may still be violation of the exclusion restriction criteria (due to genuine pleiotropy) with these variants, it is unlikely to be related to violation of the exclusion restriction criteria in an RCT of statins because the variants have been selected on the basis that their actions are on a different path from those of statins. Source: Lawlor, Tilling & Davey Smith (2017), International Journal of Epidemiology.*

### Figure 2 (page 12)
*[Figure omitted from the reader edition; see the original source.]* Figure 2
*Figure 2. Triangulation of effect of systolic blood pressure on CHD risk from three approaches (RCT, multivariable regression and MR). Both graphs show the effect of exposure to 10 mmHg lower systolic blood pressure (SBP) on risk of coronary heart disease (CHD). In (a), squares represent the effect estimate for the association between 10 mmHg lower systolic blood pressure (SBP) and the risk of CHD; horizontal lines represent 95% confidence intervals (CI). The relative risk ratios (RRR) and their 95% CI are given for each approach on the righthand side of the graph. The P-values to the right of the RRR values (P diff) are testing the null hypothesis that results from the different approaches and are consistent with results from the first MR study (reference study). In (b), squares represent the proportional risk reduction (1 − risk ratio) of CHD per 10 mmHg lower SBP plotted against the estimated mean length of exposure to 10 mmHg lower SBP; vertical lines represent 1 standard error (SE) above and below the point estimate of proportional risk reduction. Results are plotted against the estimated duration of exposure to lower SBP for each approach. Reproduced from reference 53 with permission. Source: Lawlor, Tilling & Davey Smith (2017), International Journal of Epidemiology.*

### Figure 3 (page 14)
*[Figure omitted from the reader edition; see the original source.]* Figure 3
*Figure 3. Results for triangulation across different approaches to determine the effect of maternal circulating pregnancy glucose on birthweight. a: Difference in mean birthweight (g) per 1 mmol/l greater fasting glucose. b: Difference in mean birthweight (g) per 1 mmol/l greater fasting glucose against the cumulative number of weeks of exposure (in completed gestational weeks) to 1 mmol/l greater fasting glucose. In (a), the effects are shown of 1 mmol/l maternal gestational fasting glucose on difference in mean birthweight in grams (g) from different approaches. MV, multivariable regression in prospective pregnancy cohorts; Euro, European-origin mother-offspring pairs; W Brit, White British mother-offspring pairs; minimal adjust, adjusted for infant sex and gestational age only; full adjust, fuller adjustment with additional adjustment for maternal age, BMI, parity, education and receipt of income support. In (b), the estimates are shown of the fuller adjusted MV analyses in White British (WB) and Pakistani (P) mother-offspring pairs, together with the IV analyses in the RCT and MR approaches, plotted against estimated length of cumulative exposure to fasting glucose for each approach in completed gestational weeks. The mean length of exposure in the MV of White British and Pakistani pairs is the same (13 weeks), but in order to visualize both they have been separated to 12.5 and 13.5 weeks. The regression line is forced through zero and shows that the RCT result appears to be an outlier (exaggerating the effect of glucose on birthweight). Source: Lawlor, Tilling & Davey Smith (2017), International Journal of Epidemiology.*

## Limitations
The authors state several limitations of the paper and the triangulation framework:

- The paper does not consider how to pool data in a triangulation framework to produce a quantified causal effect estimate. "Pooling of data (as in meta-analyses) assumes that all studies give unbiased estimates of the same underlying causal effect," and since triangulation explicitly involves approaches with expected biases, "simple pooling would not be appropriate." Methods for obtaining plausible bounds of causal effects could be developed but are beyond the paper's scope.
- The paper does not consider effect modification beyond modification by age when considering timing of exposure.
- Increased use of triangulation is likely to require multidisciplinary collaboration, more extensive data sharing, and additional resources compared with applying just one approach.
- Some approaches might be considered a form of triangulation within themselves (e.g., cross-context comparisons with many different populations, MR with multiple genetic instruments acting through different mechanisms), but these are "really a way of testing the extent to which the key sources of bias within those approaches are minimized, rather than triangulation."
- Table 1 could not include every possible approach; the approaches selected are those the authors believe are "sufficiently different that they are likely to have different key sources of bias."
- The examples were "specifically chosen to be somewhat 'messy' rather than proof of principle" to illustrate opportunities and challenges.

## Connections
- triangulation (defines) — this paper provides the formal definition and criteria for triangulation in aetiological epidemiology.
- mendelian-randomization — MR (genetic IV analyses) is discussed extensively as one of the key approaches in triangulation, with detailed treatment of the exclusion restriction criterion, horizontal pleiotropy, MR-Egger, and weighted median estimator sensitivity analyses.
- instrumental-variables (uses) — IV analyses (genetic and non-genetic IVs, IV of intermediates in RCTs) form three of the approaches catalogued in Table 1.
- negative-controls — exposure and outcome negative control studies are described as approaches in Table 1 and used in Example 3 (breastfeeding-BMI).
- ipw — mentioned as a statistical method for controlling for observed confounders, explicitly distinguished from triangulation (same data, same confounders).
- exclusion-restriction (assumes) — the exclusion restriction criterion is discussed as the main source of potential bias in IV analyses, including MR.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) — residual confounding (violation of exchangeability) is the key source of bias in multivariable regression in observational data.
- residual-confounding — residual confounding as a key source of bias in conventional observational approaches is central to the paper's argument for triangulation.
- [collider-bias](../pitfalls/collider-bias.md) — selection bias through conditioning is discussed as a distinct source of bias from confounding.
- [src-dahabreh-2024-causal-inference-effects-of-interventions-observational-studies-medical-journals](src-dahabreh-2024-causal-inference-effects-of-interventions-observational-studies-medical-journals.md) — Dahabreh & Bibbins-Domingo (2024) cite triangulation (Q6) as one means of evaluating whether a causal interpretation is tenable; this paper provides the formal framework.

## Common confusions
- **Confounding vs Selection bias** (Disambiguation Dictionary) — the paper's Table 1 systematically separates confounding from other sources of bias (e.g., selection bias through differential loss to follow-up in RCTs, collider-conditioning in case-control studies) for each approach. The triangulation framework depends on correctly identifying the key source of bias in each approach, which requires distinguishing confounding (shared cause of exposure and outcome) from selection bias (conditioning on a shared effect).
- **Exclusion restriction (IV) vs No horizontal pleiotropy (MR)** (Disambiguation Dictionary) — the paper discusses the exclusion restriction criterion across three IV-based approaches (IV of intermediates in RCTs, genetic IVs/MR, non-genetic IVs) and notes that violation of exclusion restriction through "genuine (also known as horizontal) pleiotropy" is "likely to be the main source of bias" in MR. Figure 1 (DAGs a-f) illustrates how two apparently different approaches (RCT of statins as IV and MR using HMGCR variants) can share the same source of exclusion-restriction violation, making them inappropriate to triangulate, whereas MR using genetic variants independent of HMGCR would have unrelated sources of potential bias and be appropriate to include.
- **Conditional exchangeability vs No unmeasured confounding** (Disambiguation Dictionary) — the paper uses the "no residual confounding" formulation when describing multivariable regression assumptions (Table 1: "No residual confounding (all confounders are accurately measured and controlled for)"), which is operationally equivalent to conditional exchangeability in the potential-outcomes framework.

## Quotes
> "The practice of strengthening causal inferences by integrating results from several different approaches, where each approach has different (and assumed to be largely unrelated) key sources of potential bias." (p. 1867-1868)

> "Finding similar results from the application of each of them to a dataset and concluding that this similar answer is likely to be the correct causal answer would be clearly wrong; the similar answer is likely to be the (residually) confounded answer." (p. 1868)

> "Pointing to the same conclusion does not mean that the results are statistically consistent and could be pooled; currently triangulation will mostly provide a qualitative assessment of the strength of evidence regarding causality." (p. 1867)

> "In conclusion, we believe that triangulation has considerable potential to improve causal inference in aetiological epidemiology, which will be enhanced with increased data access and multidisciplinary collaborative work." (p. 1883)

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

## Open Questions
- How should results be quantitatively combined in a triangulation framework to produce plausible bounds of causal effects, given that simple meta-analytic pooling is inappropriate? The authors acknowledge this as beyond the paper's scope.
- Can triangulation address effect modification systematically, beyond duration/timing of exposure? The paper does not consider this.
- How does this framework relate to the IARC monograph process, which the authors note "has some similarities to triangulation" but is "not explicit about using a triangulation approach"?
- How should the framework handle situations where the expected direction of bias cannot be determined a priori for one or more approaches?

<details>
<summary>Maintenance history</summary>

- 2026-06-07 — [figures-backfill]: Extracted 3 figures from the source PDF via per-page Docling (whole-PDF Docling OOM'd with `std::bad_alloc` on this 21-page PDF, so figure pages 8, 12 and 14 were split with pypdf and run through `extract-figures.py` 2.94.0 single-page — the batch-8 large-PDF precedent). Added the `## Figures` section + `figures_manifest:`. Figure 1 (six-panel IV/MR DAGs, LDLc→CHD), Figure 2 (SBP→CHD triangulation forest plot + exposure-duration plot), and Figure 3 (maternal glucose→birthweight triangulation) were all visually verified against their captions. Figure 1's full ~2,500-word legend was abridged to its title (verbatim) to avoid error-prone transcription of heavily-artefacted multi-column legend text; Figures 2 and 3 carry the complete legends (watermark stripped, Figure 2 minus-sign restored). Content augmentation only — `status` stays `audit-passed` (`audit_scope`/`audited_on`/`audited_by` preserved); `last_updated` set to 2026-06-07.

- 2026-06-09 — [fidelity-fix]: Figure 1 — replaced the title-only caption with the full multi-panel legend, transcribed verbatim from the source PDF (page 8) and cross-checked word-for-word across two independent extractions (pdftotext + PyMuPDF). Curly quotes, the reference superscripts (⁴⁴/⁴⁶/³⁵–³⁸) and the en-dash before “i.e.” are preserved; fi/fl ligatures and line-break hyphenation were normalized. `manifest.json` caption synced. Content augmentation; `status` stays `audit-passed`; `last_updated` → 2026-06-09.

- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 3 fixes applied: F01 restored “(or impossible)” in Background triangulation definition; F02 restored “stratifying” in Methods sensitivity-analysis list; F04 removed spurious “[w]e” bracket in Quotes (original is lowercase “we”). 2 cosmetic manifest fixes: F05 added terminal period to Figure 2 caption; F06 added terminal period to Figure 3 caption. F06 wiki-page portion already correct (drift). F07 (attribution year) and F08 (hedge preserved) confirmed no-fix-needed. NEW-1 final_fix identical to current text, no actionable change. `status` unchanged (`audit-passed`); `audited_on`/`audited_by` refreshed.

- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 1 fix applied: NEW-1 restored conditional hedge “would suggest” in Example 2 (was “suggest”, PDF p.1880 reads “we would suggest”). status unchanged (audit-passed); audited_on/audited_by refreshed.

- 2026-06-11 — [cross-verify]: cross-model check-triage-fix gate (codex GPT-5.5, tier-1 genuine cross-model). Round 1 flagged 1 confirmed page-citation error — the conclusion blockquote cited the source page as 1884, but the sentence is on article p. 1883 (running-header check + blind visual PDF adjudication); corrected to 1883. 4 EXTRACTION-SUSPECT items all resolved-in-favour by blind visual PDF adjudication (wiki is source-faithful): Table 1 outcome-negative-control "As above" cells (–layout interleave); Fig 2 "1 − risk ratio" (source en-dash vs minus glyph — canonical content identical); Example 2 ">300 g"/"~115 g" (extract "$" was a tilde garble; digits + symbols match source); Fig 1 legend "assumption (ii) is also this is likely to be true" (the published PDF itself carries this awkward wording, so the verbatim transcription is correct). Attribution-year ambiguity re-noted (print issue Vol 45 = 2016 vs Advance Access 20 Jan 2017 / © 2017) — prior Fable audit F07 already adjudicated no-fix (citation_key year 2017 = advance-access year). Re-running round 2 for convergence before the audit-passed → ai-verified promotion.

- 2026-06-21 — [hardening-sweep] (full-80 batch5, audit-only — status stays ai-verified): clean. 2 finder candidates triaged → both refuted: (1) §Identification/§Connections prose uses "exclusion restriction criterion" (singular) where the source uses "criteria" — but the wiki prose is paraphrase (grammatical normalization), and the verbatim Figure 1 caption correctly preserves the source's "criteria"; not a quote-fidelity error. (2) The participant count "109 797" the finder flagged lives only inside the `## __ingest_review` HTML comment (the original Tier 1 review note), not in any reader-facing content — a historical review-log artifact (the source has 119,797 in Table 2 and ~109,790 in Fig 2a); left unedited to preserve the audit record, noted in the report. No content change. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch5.md`.

</details>

