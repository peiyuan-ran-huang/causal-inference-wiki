---
title: "A Robust Example of Collider Bias in a Genetic Association Study"
type: source
tags:
  - collider-bias
  - selection-bias
  - GWAS
  - UK-Biobank
  - genetic-association
  - DAG
  - covariate-adjustment
created: 2026-07-01
last_updated: 2026-12-27
status: cross-verified
audit_scope: facts-only
audited_on: 2026-07-01
audited_by: confirming-CI-audit-opus
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-07-01
sources:
  - day2016robustexamplecollider
citation_key: day2016robustexamplecollider
study_design: methods-paper
doi: 10.1016/j.ajhg.2015.12.019
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-07-01 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1016/j.ajhg.2015.12.019](https://doi.org/10.1016/j.ajhg.2015.12.019)

# A Robust Example of Collider Bias in a Genetic Association Study

## TL;DR
Day et al. (*American Journal of Human Genetics*, 2016), in a Letter to the Editor, provide a deliberately-constructed "robust example" of collider bias: because both sex and autosomal height-associated variants causally influence height, adjusting for height (a collider) in a genome-wide association study (GWAS) of sex induces spurious, biologically-implausible genome-wide-significant associations between height variants and sex — 222/694 known height SNPs in UK Biobank. This demonstrates that collider bias can create *completely spurious* genetic associations, not merely modify the magnitude of existing effects.

## Background
"Collider bias" (which the authors note is also referred to as the "reversal paradox") describes the artificial association created between two exposures (A and B) when a shared outcome (X) is included in the model as a covariate. A prior paper by Aschard et al. (2015) had described the potential for collider bias when adjusting for heritable covariates in genetic association studies; however, in their examples the authors acknowledged they could not exclude the possibility of a true biological explanation for the genetic association seen only in the adjusted model. Furthermore, the extent to which this bias could create a *completely* spurious genetic association, rather than just modify the magnitude of an effect, remained unclear. Day et al. set out to definitively illustrate collider bias by deliberately inducing it to generate a biologically-implausible SNP-phenotype association.

## Methods
This is a methodological demonstration rather than a hypothesis-testing study; the "method" is a deliberate collider construction, applied to real cohort data.

**The deliberate collider structure**:
- **A = sex**; **B = autosomal genetic determinants of adult height**; **X = height** (the collider). Both A and B have causal effects on height (X), but A and B are themselves implausibly correlated (there is no plausible biological reason autosomal height variants should associate with sex). The authors theorised that adjusting for height as a covariate would induce false-positive associations between (only) autosomal height-associated variants and sex.

**Data and analysis**:
- A sample of **142,630 individuals of white European ancestry** from the UK Biobank study.
- A GWAS for sex using a linear mixed model (citing Loh et al., 2015) with standard quality-control metrics.
- Two regression models compared: the univariate model (`sex ~ SNP`) versus the height-adjusted model (`sex ~ SNP + height`).

## Identification
The paper is about *bias* (mis-identification), not identification of a causal effect. Its structural logic is graphical: A → X ← B is a collider at X, and A and B are (marginally) independent. Conditioning on the collider X — here by **including height as a covariate in the regression** — opens the non-causal path A – X – B and induces an association between sex (A) and the height variants (B). Because the height variants (B) are the terms tested against sex (A), this induced association manifests as spurious SNP-sex associations.

A key structural point of this example: the collider bias arises from **covariate adjustment** (including the collider in the regression model), not from sample selection. It is therefore a sibling mechanism to selection-induced collider bias (cf. [src-munafo-2017-collider-scope](src-munafo-2017-collider-scope.md), where the same collider structure is conditioned on via study *participation*). The demonstration also inverts the naive intuition that "adjusting for more covariates reduces bias": adjusting for a collider *introduces* bias.

## Results
**Univariate model (`sex ~ SNP`)** — as expected, no SNP reached genome-wide significance, and test statistics for 694/697 (3 missing) previously identified height SNPs conformed to a null distribution (P<sub>min</sub> = 1.4 × 10⁻³; p < 0.05 for 27 SNPs, ~35 expected by chance).

**Height-adjusted model (`sex ~ SNP + height`)** — 222/694 height SNPs reached genome-wide significance for association with sex; overall the authors identified over 200 spurious genome-wide-significant associations. Each height-increasing allele exhibited the expected negative correlation with sex (i.e., lower probability of being male), given the two causal exposures were aligned to be positively associated with height.

**Three strongest signals** (from the GIANT height GWAS meta-analysis), showing an apparent robust association with sex only in the height-adjusted model:
- ZBTB38-rs724016: P<sub>unadj</sub> = 0.05, P<sub>adj</sub> = 7 × 10⁻⁹⁰
- GDF5-rs143384: P<sub>unadj</sub> = 0.13, P<sub>adj</sub> = 7 × 10⁻⁷¹
- HMGA2-rs8756: P<sub>unadj</sub> = 0.99, P<sub>adj</sub> = 3 × 10⁻³⁴

**Proportionality of the bias** — among the 694 height-associated SNPs, the beta estimates for sex adjusted for height were almost perfectly correlated with the beta estimates for height adjusted for sex within the UK Biobank sample (Figure 1B, R² = 0.9259). The proportionality between the SNP betas of the two models (after normalising phenotypes to the same variance) was roughly equal to the phenotypic correlation (r) of the two exposures (A and B). Outside the known height loci, there were no SNPs at genome-wide significance for sex-adjusted-for-height that did not also exhibit strong evidence for association with height alone (P<sub>max</sub> = 6 × 10⁻⁷). The authors take their findings to suggest that collider bias is only a concern when a SNP is significantly associated with the collider phenotype in a univariate model, and state that "[t]he extent of this collider bias is almost perfectly inversely related to the strength of the exposure-collider association."

## Figures

### Figure 1 (p. 392)
![Figure 1](../source-figures/day-2016-collider-bias-gwas/curated/fig-01-page-1.png)

*Figure 1. Induced Collider Bias between Genetic Variants, Height, and Sex*

*Figure from Day et al. (2016), [original source](https://doi.org/10.1016/j.ajhg.2015.12.019). © its authors or publisher; not covered by this repository's licence.*

<!-- Figure 1 (3-panel: (A) schematic collider DAG of Height-Associated SNPs (B) → Height ("Collider", X) ← Sex (A); (B) scatter of sex-adjusted-for-height SNP betas vs height SNP betas, R² = 0.9259; (C) Q-Q plot of genome-wide autosomal test statistics for sex ~ SNP (blue) vs sex ~ SNP + height (red)) is present in the source. The key figure value (R² = 0.9259) is transcribed into ## Results above. -->

## Limitations
The Letter contains no formal limitations section. By design, it is a deliberately-constructed extreme example: the two exposures (sex; autosomal height variants) are "themselves implausibly correlated" (p. 392), so that the induced association is biologically implausible. It is therefore a clean *illustration* of collider bias rather than an estimate of how frequently unrecognised collider bias distorts real genetic analyses that adjust for heritable covariates. The demonstration also rests on a single cohort (UK Biobank).

## Connections
- [src-munafo-2017-collider-scope](src-munafo-2017-collider-scope.md) — sibling demonstration of collider bias in genetic epidemiology; Munafò et al. induce it via sample *selection*/participation, whereas Day et al. induce it via *covariate adjustment* (both are instances of conditioning on a collider).
- [src-griffith-2020-collider-bias-covid](src-griffith-2020-collider-bias-covid.md) — collider bias arising from selective sampling in COVID-19 studies (a second applied illustration of the same structural mechanism).
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) — Hernán & Robins' structural treatment of selection/collider bias; provides the general framework this example instantiates.
- [collider](../concepts/collider.md) — the central concept (conditioning on a common effect of two variables induces their association).

## Common confusions
- **Confounding vs Selection bias** (Disambiguation Dictionary) — Day et al.'s collider bias belongs to the *selection-bias* family in the structural sense (conditioning on a shared effect / collider), which is mechanistically distinct from confounding (a shared cause opening a backdoor path). This paper sharpens a further within-family nuance: the "conditioning" here is **covariate adjustment** (including the collider height in the regression), not sample selection. This is why adjusting for an additional variable can *increase* rather than decrease bias — the opposite of the intuition that motivates confounder adjustment. The two biases also require different remediation: confounding is addressed by adjusting for common causes, whereas collider bias is *created* by adjusting for the collider and is avoided by not conditioning on the collider (or by carefully modelling the selection/adjustment mechanism).

## Quotes
> "'Collider bias' (also referred to as the 'reversal paradox') describes the artificial association created between two exposures (A and B) when a shared outcome (X) is included in the model as a covariate" (p. 392)

> "By applying this model to data from the UK Biobank study, we identified over 200 spurious genome-wide significant associations, illustrating the danger of collider bias in genetic association studies." (p. 392)

> "In summary, we have demonstrated that adjusting for causally associated covariates can create apparently highly robust, but actually biologically spurious, associations. The extent of this collider bias is almost perfectly inversely related to the strength of the exposure-collider association." (p. 393)

> "These findings are consistent with what might be expected in the presence of collider bias, suggesting that collider bias is only a concern when a SNP is significantly associated with the collider phenotype in a univariate model." (p. 393)

## Open Questions
- The example is deliberately extreme (sex and autosomal height variants are known to be causally independent). How frequently does unrecognised collider bias via covariate adjustment distort real GWAS or association analyses that routinely adjust for heritable covariates (e.g., BMI-adjusted or height-adjusted phenotypes)?
- The authors note bias appears only for SNPs associated with the collider in univariate models. How should this guide covariate-selection heuristics in practice — is checking the unadjusted SNP-covariate association a sufficient safeguard?

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

<!--
Tier 1 light review (2026-07-01):
Q1 source-grounding: yes — every claim traces to Day et al. 2016 (AJHG 98:392-393); no external sources introduced.
Q2 out-of-source (no LLM filler): yes — the A/B/X collider framing and the "covariate-adjustment vs selection" distinction are the paper's own framing (Figure 1 schematic) plus the standard collider definition; "linear mixed model" left un-named (paper cites Loh 2015 without naming BOLT-LMM) to avoid over-specification.
Q3 term-drift vs Disambiguation Dictionary: yes — collider bias / selection bias / confounding used consistently with the dictionary.
Q4 common-confusions cited: yes — Confounding vs Selection bias row, with the paper-specific covariate-adjustment nuance.
Q5 quantitative fidelity: yes — all numbers verbatim; scientific notation restored from the rendered PDF page images (the text layer collapses "1.4 3 103" → the true P_min = 1.4 × 10⁻³, and "7 3 1090/1071/1034" → 7 × 10⁻⁹⁰ / 7 × 10⁻⁷¹ / 3 × 10⁻³⁴; P_max = 6 × 10⁻⁷). 142,630; 694/697 (3 missing); 27 SNPs; ~35 expected; 222/694; over 200; R² = 0.9259 all verbatim.
Q6 negation/qualification fidelity: yes — "could not exclude", "remains unclear", "almost perfectly", "only a concern when", "roughly equal" preserved.
Q7 causal vs associational language: yes — the paper's "causal effects on height", "induce", "spurious association" preserved; "associated with" not upgraded to causal.
Q8 cross-page conflict with a canonical page: no — no canonical page contradicted; munafo-2017 and What-If ch8 are consistent siblings.
8/8 pass, 0 flagged.

Five-question mantra (Step 8 audit):
- study_design = methods-paper: mantra-triggered (frontmatter classification). candidates = methods-paper / commentary / observational. This is a "Letter to the Editor" (commentary format) that presents ORIGINAL empirical analysis to illustrate a methodological point; it does not propose a new method but demonstrates a bias structure with real data. Classified methods-paper (methodological demonstration, consistent with the sibling munafo2017 collider demonstration also tagged methods-paper). Confidence: medium; defensible alternative "commentary" noted here.
- paradigm: OMITTED. Collider bias spans the Pearl graphical paradigm (DAG conditioning) and the Robins structural-bias paradigm (Hernán-Robins Ch8); the Letter does not self-identify a paradigm and uses only a simple schematic DAG. Per the mantra (no clean single answer) + Convention 2 (omit uncertain RECOMMENDED fields; post-MVI paradigm is RECOMMENDED not REQUIRED), the field is omitted rather than forced. The sibling munafo2017 also omits paradigm.
- estimand: OMITTED — the paper demonstrates a bias, makes no estimand claim.
- No author/school attribution or negative assertion claims requiring hedging beyond the above.
-->
