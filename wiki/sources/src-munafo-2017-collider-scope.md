---
title: "Collider Scope: When Selection Bias Can Substantially Influence Observed Associations"
type: source
tags:
  - collider-bias
  - selection-bias
  - DAG
  - cohort-studies
  - polygenic-risk-score
  - simulation
  - UK-Biobank
  - ALSPAC
created: 2026-06-07
last_updated: 2026-06-12
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-10
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources:
  - munafo2017colliderscopewhen
citation_key: munafo2017colliderscopewhen
study_design: methods-paper
doi: 10.1093/ije/dyx206
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1093/ije/dyx206](https://doi.org/10.1093/ije/dyx206)

# Collider Scope: When Selection Bias Can Substantially Influence Observed Associations

## TL;DR
Munafo et al. (*International Journal of Epidemiology*, 2018) argue that selection bias in large-scale cross-sectional and cohort studies amounts to conditioning on a collider, and demonstrate through simulations that even modest selection/attrition effects can generate substantially biased estimates of both phenotypic and genotypic associations, particularly when polygenic risk scores are used.

## Background
Large-scale cross-sectional and cohort studies are invaluable for understanding genetic and environmental determinants of health outcomes, but participants may not be representative of the intended study population due to initial selection or attrition over time. It is often argued that representativeness is not necessary in such studies, and that although selection bias will affect prevalence estimates, it should not strongly impact estimates of associations. For genetic variants specifically, where conventional confounding is low, it has been argued that problems associated with lack of representativeness may be modest. The authors challenge this assumption by framing selection bias as a form of collider bias: when two variables (X and Y) independently cause a third variable (Z, i.e., study participation), conditioning on Z (by restricting analysis to the selected sample) can induce a spurious association between X and Y, or distort a true association (biasing it towards or away from the true value) or a true lack of association.

## Methods
The paper combines a conceptual argument (framing selection bias as collider bias using DAGs) with a simulation study and an empirical illustration.

**Simulation study**: The simulation scenario is based loosely on UK Biobank. Data were simulated on an allele score, a phenotype, and an outcome, where both the phenotype and outcome independently influence selection into the study but there is no association between the allele score and outcome in the intended study population (Figure 2). All variables were Normally distributed with a standard deviation of 1. The intended study population sample size was 9 000 000. The authors assumed phenotype and outcome had independent effects (no interaction on the additive scale) on the odds of selection, setting these effects to be equal. Three selection-strength scenarios were examined: a weak association (OR of 1.2 for missingness per 1 SD increase in phenotype/outcome), and two stronger associations (ORs of 1.5 and 1.8). These ORs correspond to differences in mean phenotype/outcome of 0.2 SD, 0.4 SD, and 0.6 SD between participants and non-participants. The correlation between allele score and phenotype was varied between r = 0.05 and r = 0.30, simulating genetic instruments explaining between 0.25% and 9% of phenotypic variance. The baseline risk of selection was controlled to yield a selected sample of approximately 500 000. Each scenario was simulated 100 times. The analysis was an unadjusted regression of outcome on allele score (not adjusting for the phenotype). Simulations were run under both a true null association and a causal effect of the phenotype on the outcome (regression coefficient for outcome on phenotype = 0.1).

**Empirical illustration**: The authors examined associations between a genetic risk score for smoking (ever vs never) and maternal education in ALSPAC (the full birth cohort) versus ARIES (Accessible Resource for Integrated Epigenomics Studies), a selected sub-study of ALSPAC where 1018 mother-offspring pairs were selected based on availability of DNA samples at two time points for the mother (at an antenatal clinic and at a follow-up clinic when their offspring were mean age 15.5 years) and three time points for the offspring (at birth, childhood and adolescence).

## Identification
The paper does not estimate a causal effect per se; rather, it identifies the conditions under which selection bias introduces collider bias into estimated associations. The identification framework is graphical (DAG-based): collider bias arises when conditioning on a common effect (study participation) of two variables that are otherwise independent (or whose true association differs from the observed one). The paper discusses the following structural conditions:

- **Collider structure**: Two variables X and Y independently cause Z (participation). Conditioning on Z = 1 induces a spurious association between X and Y, or biases a true association.
- **Genetic extension**: If genes Gx and Gy cause X and Y respectively, and both X and Y influence participation, then in the selected sample Gx will appear associated with Y (unless X is also controlled for).
- **Exception for binary outcomes under logistic regression**: If Y is binary and logistic regression is used, the odds ratio for the SNP-outcome association may be unbiased even when the outcome causes selection (as in case-control studies) (citing Bartlett et al., 2015).
- **Multiple imputation / IPW as partial remedies**: Where some data are available on all participants (e.g., in the case of attrition), multiple imputation or inverse probability weighting can be used under some assumptions which are untestable given the observed data, to recover unbiased estimates of associations. However, where there is no information on non-participants (e.g., in cross-sectional studies with voluntary participation), these methods cannot be used.

## Results
**Simulation results (Table 1, no causal effect of P on O)**: Effects of selection bias are strongest for stronger independent selection effects and where the allele score is more strongly associated with the phenotype. Even for moderate associations (OR = 1.5 for missingness; r = 0.10, 1% variance explained), 95% CIs contain zero only 89 out of 100 times. At OR = 1.8 and r = 0.15 (2.25% variance), only 9 out of 100 CIs contain zero. At OR = 1.8 and r = 0.20 (4% variance), 0 out of 100 CIs contain zero.

**Simulation results (Table 2, causal effect of P on O, regression coefficient 0.1)**: Results are broadly similar, except that on the whole confidence intervals had lower coverage than for the equivalent null-association scenario. At OR = 1.8 and r = 0.10 (1% variance), only 23 out of 100 CIs contain the true value; at OR = 1.5 and r = 0.30 (9% variance), only 19 out of 100 CIs contain the true value.

**Empirical illustration (Table 3)**: In the full ALSPAC sample, the smoking genetic risk score is associated with ever smoking (N = 7291, OR 1.07, 95% CI 1.02 to 1.12, P = 0.003). Smoking (ever vs never) is strongly associated with being in the ARIES sub-study (N = 13 249, OR 0.59, 95% CI 0.52 to 0.68, P < 0.001), while the smoking genetic risk score is not (N = 7837, OR 1.00, 95% CI 0.93 to 1.07, P = 0.92). Maternal education (degree vs no degree) is also strongly associated with ARIES selection (N = 12 493, OR 1.86, 95% CI 1.58 to 2.19, P < 0.001). In the full ALSPAC sample, the smoking genetic risk score is not associated with maternal education (N = 7046, OR 1.01, 95% CI 0.95 to 1.08, P = 0.74). However, in ARIES, the smoking genetic risk score is associated with maternal education (N = 791, OR 1.20, 95% CI 1.02 to 1.41, P = 0.03), demonstrating that selection into ARIES induced a spurious association.

**Multiple causal scenarios (Figure 3)**: The paper presents six DAG scenarios (panels A-F) illustrating different structural configurations where selection bias would or would not bias SNP-outcome associations. In panels A and B, the SNP is not causally associated with the outcome but selection induces an association. In panels C, D, and E, the SNP is causally associated with the outcome but selection biases the estimate. In panel F, selection biases the phenotype-outcome association but the SNP-outcome association remains unbiased.

## Figures

Three figures were extracted from the source PDF via `extract-figures.py` (Docling 2.94.0); all three captions auto-matched at Tier 1 and all three images were visually verified against their captions. Two further extracted images were journal furniture (the International Epidemiological Association logo and the Oxford University Press crest) and were dropped during curation (recorded in `manifest.json`). In Figure 1's caption, two PDF-extraction artifacts were restored to the true source glyphs ("¼" → "=" in the reproduced Gage et al. title; "Munafo \`" → "Munafò").

### Figure 1 (page 4)
![Figure 1](../source-figures/munafo-2017-collider-scope/raw/fig-01-page-4.png)

*Figure 1. Illustration of collider bias. The basic premise of collider bias is shown. In this example, a bell is sounded whenever either coin come up 'heads'. The result of one coin toss is independent of the other. However, if we hear the bell ring (i.e. we condition on the bell ringing), then if we see a tail on one coin we know there must be a head on the other–the two coin results are no longer independent and a spurious inverse correlation has been induced. Reproduced from Gage SH, Davey Smith G, Ware JJ, Flint J, Munafò MR. G = E: What GWAS can tell us about the environment. PLoS Genet 2016;12: e1005765. Source: Munafo et al. (2018), International Journal of Epidemiology.*

*Figure from Munafò et al. (2017), [original source](https://doi.org/10.1093/ije/dyx206). © its authors or publisher; not covered by this repository's licence.*

### Figure 2 (page 4)
![Figure 2](../source-figures/munafo-2017-collider-scope/raw/fig-02-page-4.png)

*Figure 2. Illustration of selection bias simulation. In the intended study population there is no association between allele score and outcome. Selection into the study (either through voluntary participation at baseline, or attrition over time) induces an association between allele score and outcome (collider bias). Source: Munafo et al. (2018), International Journal of Epidemiology.*

*Figure from Munafò et al. (2017), [original source](https://doi.org/10.1093/ije/dyx206). © its authors or publisher; not covered by this repository's licence.*

### Figure 3 (page 8)
![Figure 3](../source-figures/munafo-2017-collider-scope/raw/fig-03-page-8.png)

*Figure 3. Scenarios where selection bias would occur. A. In truth, the SNP is not causally associated with the outcome; selection will induce an association (which could be positive or negative). B. In truth, the SNP is not causally associated with the outcome; selection will induce an association (which could be positive or negative). C. In truth, the SNP is causally associated with the outcome; selection could make this larger or attenuate it. D. In truth, the SNP is causally associated with the outcome; selection could make this larger or attenuate it. E. In truth, the SNP is causally associated with the outcome; selection will bias this association (which could be positive or negative). F. Note that the association between P and O is biased in the selected sample; however, the association between SNP and O is unbiased in the selected sample. P, Phenotype; O, Outcome; S, Selection; U, Other variables. Source: Munafo et al. (2018), International Journal of Epidemiology.*

*Figure from Munafò et al. (2017), [original source](https://doi.org/10.1093/ije/dyx206). © its authors or publisher; not covered by this repository's licence.*

### Table 1 (page 5)
![Table 1](../source-figures/munafo-2017-collider-scope/curated/table-1-page-5.png)

*Table 1. Results of simulation study showing the selection bias in estimating an association that is null in the intended study population. Source: Munafo et al. (2018), International Journal of Epidemiology.*

*Table from Munafò et al. (2017), [original source](https://doi.org/10.1093/ije/dyx206). © its authors or publisher; not covered by this repository's licence.*

### Table 2 (page 6)
![Table 2](../source-figures/munafo-2017-collider-scope/curated/table-2-page-6.png)

*Table 2. Results of simulation study showing the selection bias in estimating an association that is not null in the intended study population (regression coefficient for outcome on phenotype is 0.1). Source: Munafo et al. (2018), International Journal of Epidemiology.*

*Table from Munafò et al. (2017), [original source](https://doi.org/10.1093/ije/dyx206). © its authors or publisher; not covered by this repository's licence.*

### Table 3 (page 7)
![Table 3](../source-figures/munafo-2017-collider-scope/curated/table-3-page-7.png)

*Table 3. Associations between a genetic risk score for smoking and maternal education, in ALSPAC and ARIES. Source: Munafo et al. (2018), International Journal of Epidemiology.*

*Table from Munafò et al. (2017), [original source](https://doi.org/10.1093/ije/dyx206). © its authors or publisher; not covered by this repository's licence.*

## Limitations
The authors do not include a formal limitations section. However, several limitations are implicit or noted in passing:

- The simulations assume phenotype and outcome have independent, equal effects on selection (no interaction on the additive scale), which may not hold in practice.
- The simulation models only a subset of possible causal structures; the authors note they "have not attempted to outline every possible case here" (p. 234).
- The empirical illustration in ARIES involves a small sample (N = 791 for the genetic risk score-maternal education association), limiting precision.
- The paper notes an exception to collider bias for binary outcomes analyzed with logistic regression (citing Bartlett et al., 2015), but does not explore this in the simulations.

## Connections
- [collider](../concepts/collider.md) — the central concept; collider bias is the mechanism through which selection bias operates in this paper's framework
- [selection-bias](../concepts/selection-bias.md) (depends-on) — this paper's core argument: selection bias is a form of collider bias
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) — Hernán & Robins treatment of selection bias; this paper cites Hernán, Hernandez-Diaz & Robins (2004) structural approach to selection bias
- [ip-weighting](../methods/ip-weighting.md) — discussed as a potential remedy for selection bias when data on non-participants are available
- multiple-imputation — discussed alongside IPW as a remedy for attrition-induced selection bias
- polygenic-risk-score — the paper argues that polygenic risk scores amplify selection bias because they aggregate many variants' associations with participation
- representativeness — the paper challenges the common assumption that representativeness does not matter for association estimates

## Common confusions
- **Confounding vs Selection bias** (Disambiguation Dictionary) — this paper is centrally concerned with their distinction. The authors argue that selection bias is often underappreciated relative to confounding because it is assumed not to affect association estimates (only prevalence). Their key contribution is demonstrating that selection bias, operating through collider structures, can substantially bias associations, including genetic associations where conventional confounding is low. The two biases require different remediation: confounding is addressed by adjusting for common causes of exposure and outcome, whereas selection bias (collider bias) is addressed by understanding and adjusting for the selection mechanism (e.g., via IPW or multiple imputation when data on non-participants are available).

## Quotes
> "it is often assumed that although selection bias will have a strong effect on prevalence estimates, it should not have a strong impact on observed associations between variables. This overlooks the fact that selection can induce collider bias" (p. 227)

> "even for moderate associations between missingness and both phenotype and outcome (OR = 1.5 for both phenotype and outcome) and between allele score and phenotype (r = 0.1, 1% variance explained by allele score) the confidence intervals contain zero only 89% of the time" (p. 230)

> "studies using polygenic scores, genome-wide allelic scores and/or whole-genome genetic correlations are most at risk of producing biased and potentially misleading results where there is reason to believe the actual study sample is not representative of the intended study population, but the mechanism of selection is unknown" (p. 232)

## Open Questions
- How large are empirical selection effects in UK Biobank for specific phenotypes beyond smoking and education? The paper provides illustrative ORs (1.2-1.8) but notes these are estimates, not exhaustive.
- To what extent do the exceptions noted (e.g., logistic regression for binary outcomes preserving unbiased odds ratios under certain conditions) mitigate selection bias concerns in practice?
- How do the six DAG scenarios in Figure 3 map onto real-world GWAS and MR study designs? The paper leaves this largely to the reader.

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

<details>
<summary>Maintenance history</summary>

- 2026-06-07 — [figures-backfill]: Extracted figures from the source PDF via `extract-figures.py` (Docling 2.94.0) into `source-figures/munafo-2017-collider-scope/`; added the `## Figures` section + `figures_manifest:`. Docling returned 5 images; 2 were journal furniture (IEA logo + Oxford University Press crest on page 1, dropped during curation, recorded in `manifest.json` `curation_note`). The 3 real figures — Figure 1 (coin-toss/bell illustration of collider bias), Figure 2 (allele-score → phenotype → outcome selection DAG), and Figure 3 (six scenarios A-F of selection bias) — were kept, auto-captioned at Tier 1, and visually verified against their captions and the PDF. Figure 1's caption had two PDF-extraction artifacts corrected to the true source glyphs ("¼" → "=" in the reproduced Gage et al. title "G = E"; "Munafo \`" → "Munafò"). Content augmentation only — `status` stays `audit-passed` (`audit_scope`/`audited_on`/`audited_by` preserved); `last_updated` set to 2026-06-07.

- 2026-06-09 — [fidelity-fix]: Figure 1 caption — restored the source en-dash `other–the two` (was a hyphen) and the citation spacing `PLoS Genet 2016;12:` (removed a spurious space after the semicolon), both confirmed against the source PDF (PyMuPDF codepoint U+2013). `manifest.json` caption synced. Content augmentation; `status` stays `audit-passed`; `last_updated` → 2026-06-09.
- 2026-06-09 — [table-backfill]: Backfilled 3 Docling-detected-but-not-copied tables (Table 1 p.5, Table 2 p.6, Table 3 p.7 — the simulation-results and ALSPAC/ARIES association tables) as PNG renders → `curated/`; added `## Figures` entries + `manifest.json` `figures[]` entries (Convention 11 v2.3 dropped-table-backfill case). Rendered from the Docling element bbox via PyMuPDF (BOTTOMLEFT→top-left clip); every numeric cell cross-checked ≥2× (Docling grid + visual render + pdftotext) plus an independent Opus image-correspondence subagent check per table — the rendered images preserve the negative signs on regression coefficients / z-scores that the Docling text-grid had dropped. Content augmentation — `status` stays `audit-passed`; `last_updated` → 2026-06-09. Verification ladder: L3.
- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 4 fixes applied: MUN-D1-01 restored "causal effect" and corrected regression-coefficient direction phrasing in Methods; MUN-D6-01 corrected page citation p.233 → p.234 in Limitations; MUN-D5-01 aligned collider-bias description with PDF's "towards or away from any true association" in Background; MUN-D3-01 removed unsourced editorial parenthetical "(vs the nominal 95)" in Results. `status` unchanged (`audit-passed`); `audited_on`/`audited_by` refreshed.
- 2026-06-10 — Spot-audit (false-negative guard, fresh Opus auditor vs raw PDF): 1 minor fixed. Restored the source's hedging qualifier "on the whole" in the Table 2 results summary (PDF p.230) — the page had dropped it, overstating a coverage pattern that does not hold for every cell (e.g., OR 1.2 / r 0.30 has higher coverage than its Table 1 counterpart). `status` unchanged (`audit-passed`); `last_updated`/`audited_on` → 2026-06-10.
- 2026-06-21 — [hardening-sweep] (full-80 batch5, audit-only — status stays ai-verified): clean (0 confirmed). All three blind finders returned no candidates; the main-agent ch7-lesson spot-check found no raw→wiki fidelity error. No fix; status unchanged. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch5.md`.
<!--
Tier 1 light review (2026-06-07):
Q1 source-grounding: yes — all claims trace to Munafo et al. 2018; no external knowledge introduced
Q2 out-of-source (no LLM filler): yes — all content derived from the paper's text, tables, and figures
Q3 term-drift vs Disambiguation Dictionary: yes — "collider bias", "selection bias", "confounding" used consistently with dictionary definitions
Q4 common-confusions cited: yes — Confounding vs Selection bias row cited with paper-specific relevance explained
Q5 quantitative fidelity (verbatim numbers): yes — all ORs, CIs, p-values, sample sizes, simulation parameters copied verbatim from Tables 1-3 and text
Q6 negation/qualification fidelity: no — "under some assumptions which are untestable given the observed data" was collapsed to "under untestable assumptions" (M1, fixed); "here" dropped from "have not attempted to outline every possible case here" (m2, fixed); ARIES time-point specificity lost (m1, fixed)
Q7 causal-vs-associational language preserved: yes — paper's "associated with" preserved; causal language used only where paper uses it (e.g., "independently cause a third variable")
Q8 cross-page conflict with a canonical page: no — no canonical pages on collider bias or selection bias exist yet
-->

</details>
