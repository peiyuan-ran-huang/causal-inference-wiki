---
title: "The Table 2 Fallacy: Presenting and Interpreting Confounder and Modifier Coefficients"
type: source
tags:
  - confounding
  - direct-effects
  - DAG
  - effect-modification
  - mediation-analysis
  - regression-modeling
  - epidemiologic-methods
created: 2026-06-07
last_updated: 2026-12-26
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-10
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources:
  - westreich2013table2fallacy
citation_key: westreich2013table2fallacy
study_design: commentary
doi: 10.1093/aje/kws412
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-26, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1093/aje/kws412](https://doi.org/10.1093/aje/kws412)

# The Table 2 Fallacy: Presenting and Interpreting Confounder and Modifier Coefficients

## TL;DR
Westreich & Greenland (2013) identify the "Table 2 Fallacy": the common practice of presenting adjusted effect estimates for multiple variables (exposure plus confounders) from a single regression model in one table, which implicitly suggests all estimates can be interpreted in the same way. Using causal diagrams, they show that coefficients for different variables in the same model may represent different types of effects (total vs. direct), may have different degrees of confounding, and that effect-measure heterogeneity further complicates interpretation.

## Background
In epidemiologic manuscripts, "Table 1" typically describes demographic and clinical characteristics of study groups, while "Table 2" commonly presents multivariate-adjusted associations with the outcome for variables summarized in Table 1, usually all derived from the same model. For example, in a study of aspirin's impact on stroke risk adjusted for age and sex, Table 2 might present risk, rate, or odds ratios for aspirin, age, and sex -- all derived from the same model. The authors note that this practice "can lead to mistaken interpretations of these estimates" (p. 292) because presenting exposure and confounder effect estimates side-by-side suggests they can be interpreted similarly when they often cannot. A related discussion has been published by VanderWeele and Staudt (ref 2).

## Methods
This is a commentary (not an empirical study). The authors define key terms: "[p]rimary effect" refers to the causal effect of an exposure of primary interest; "secondary effect" refers to the causal effect of a covariate not of primary interest in the initial adjustment model (e.g., a confounder or effect-measure modifier); "total effect" refers to the net of all associations of a variable through all causal pathways to the outcome; and "direct effect" refers to an association after blocking or controlling some of those pathways (refs 3-6). They use logistic models throughout and assume the outcome is uncommon at all covariate levels to avoid complications from noncollapsibility of odds ratios (refs 9, 10).

The argument proceeds through three layers of increasing complexity, each illustrated with causal diagrams:

1. **Same model, different types of effect** (Figure 1) -- even when a model is correctly specified, different coefficients represent different types of causal effects (total vs. controlled direct).
2. **Same model, different degrees of confounding** (Figure 2) -- when an unmeasured covariate U that affects only smoking and stroke exists, the model may validly estimate the primary exposure's total effect while secondary coefficients are confounded.
3. **Interpretation with heterogeneity** (Model 3) -- when product (interaction) terms are included, the interpretation of coefficients depends on whether covariates are viewed as secondary intervention variables or merely as passive stratification factors, and on whether those covariates are themselves confounded.

## Identification
The paper does not conduct an empirical analysis but discusses the identifying assumptions required for valid causal interpretation of regression coefficients:

- **Back-door criterion**: Under Figure 2, as under Figure 1, smoking and age satisfy the back-door criterion for sufficiency for confounding control (refs 4, 5, 7, 13). After conditioning on smoking and age, there are no open paths between HIV and stroke besides the direct arrow from HIV to stroke.
- **Controlled direct effects**: To interpret a covariate coefficient as a direct effect (e.g., the direct effect of smoking after blocking its effect on HIV infection), one must adjust for all confounders of both the exposure-outcome relationship and the mediator-outcome relationship (refs 3, 4, 12).
- **Unmeasured confounding of secondary variables**: Under Figure 2, adjustment for smoking and age suffices to estimate the total effect of HIV on the log odds of stroke (the primary exposure effect) unbiasedly, but the smoking coefficient is confounded by U, and the age coefficient is biased because smoking is a collider on the indirect path from age to smoking to U to stroke, and adjustment for smoking (needed to estimate the HIV effect) opens that path (refs 4, 5). Estimation of the direct effect of age on stroke would require control of HIV, smoking, and U.
- **Collider bias**: Under Figure 2, conditioning on smoking (needed to estimate the HIV effect) opens the indirect path from age to smoking to U to stroke, biasing the age coefficient as an effect measure (refs 4, 5). Smoking is a collider for U and age (ref 17).
- **Positivity**: The Discussion notes that definitions of direct and indirect effects involve combined interventions on both the exposure and mediators, and some combinations "may resemble nothing anyone would consider in reality (25–27), thus violating positivity constraints (28)" (p. 297).

## Results
This paper is a commentary with no empirical effect estimates. Its claims are: (1) presenting adjusted effect estimates for multiple variables from a single model in a single table ("Table 2") implicitly suggests all estimates can be interpreted similarly, which is often not the case; (2) different coefficients in the same model may represent different types of causal effects (total vs. controlled direct); (3) secondary coefficients may be confounded even when the primary exposure estimate is not; (4) effect-measure heterogeneity further complicates interpretation of these coefficients; (5) Table 2 problems can be avoided by limiting the table to primary exposure effect measures under different models, with secondary covariates reported in a footnote; estimates for secondary covariates can be shown from separate models with different covariate subsets (total effects) or, if the direct effects are of interest, from the full model with a note that they are direct effects, which under Figure 2 also requires covariates like U in the model (if, unlike U, they are measured) (pp. 296-297).

## Figures

Two figures were extracted from the source PDF via `extract-figures.py` (Docling 2.94.0); both captions auto-matched at Tier 1 and both images were visually verified against their captions. A third extracted image was the *American Journal of Epidemiology* masthead logo and was dropped during curation (recorded in `manifest.json`).

### Figure 1 (page 2)
![Figure 1](../source-figures/westreich-2013-table-2-fallacy/raw/fig-01-page-2.png)

*Figure 1. Causal diagram for the effect of human immunodeficiency virus (HIV) seroconversion on 10-year stroke risk, with confounding by smoking level and age. Source: Westreich & Greenland (2013), American Journal of Epidemiology.*

*Figure from Westreich and Greenland (2013), [original source](https://doi.org/10.1093/aje/kws412). © its authors or publisher; not covered by this repository's licence.*

### Figure 2 (page 3)
![Figure 2](../source-figures/westreich-2013-table-2-fallacy/raw/fig-02-page-3.png)

*Figure 2. Causal diagram for the effect of human immunodeficiency virus (HIV) seroconversion on 10-year stroke risk, with confounding by smoking level, age, and U. Source: Westreich & Greenland (2013), American Journal of Epidemiology.*

*Figure from Westreich and Greenland (2013), [original source](https://doi.org/10.1093/aje/kws412). © its authors or publisher; not covered by this repository's licence.*

## Limitations
The paper is a commentary offering conceptual clarification rather than an empirical analysis, so the authors do not present a formal limitations section. Several scope boundaries are stated in the text:

- The illustrations use logistic models and assume the outcome is uncommon at all covariate levels to avoid noncollapsibility complications; the authors note that with common outcomes the approximate equality of beta_1 across models 1 and 2 would fail for log-linear rate or logistic risk models with common outcomes (refs 9, 10).
- The proposed separate models for each variable's total effect invite objections: for example, the direct effect of smoking is what is needed for sensitivity analysis for other HIV-stroke analyses without smoking measurements, because confounding by smoking is transmitted only through its effects outside of any effect on HIV (pp. 296-297).
- The Discussion acknowledges that definitions of direct and indirect effects involve combined interventions on both exposure and mediators that may be unethical or infeasible (the direct effect of age requires holding a person's smoking level and HIV status constant as they age, which would be unethical for smokers and infeasible for those HIV negative), raising questions about "the ethics and feasibility of the interventions implicit in the effect definitions" (p. 297).
- The desire for simple estimates in Table 2 may also discourage realistically flexible modeling: spline coding requires recoding a variable into several functions, "the coefficients of which lack simple interpretation" (p. 296); similarly, the use of "black-box" machine learning techniques or many product terms among multiple variables "can improve model fit and validity but does not produce easily interpretable coefficients" (p. 296).

## Connections
- [collider](../concepts/collider.md) — collider bias is central to the Table 2 Fallacy under Figure 2: conditioning on a collider (smoking) opens a non-causal path, biasing the coefficient of age.
- [controlled-direct-effect](../estimands/controlled-direct-effect.md) (uses) — the paper distinguishes controlled direct effects from total effects as a core argument.
- total-effect (uses) — total effect is the comparator to direct effect throughout the argument.
- [collider-bias](../pitfalls/collider-bias.md) (uses) — adjustment for a collider (smoking in Figure 2) biases the estimated direct effect of age if there is no adjustment for U, even when the primary estimate is unconfounded.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — the back-door criterion (a graphical sufficient condition for conditional exchangeability) is invoked for primary exposure estimation.
- [positivity](../assumptions/positivity.md) (assumes) — positivity constraints are discussed in relation to feasibility of direct-effect interventions.
- effect-modification — heterogeneity (effect-measure modification) complicates interpretation of the effect estimates for covariates in Table 2.
- [dag](../concepts/dag.md) (uses) — causal diagrams (DAGs) are the primary analytical tool throughout.
- mediation-analysis — controlled direct effects are a mediation-analysis concept; the paper discusses blocking mediator pathways.

## Common confusions
- **Confounding vs Selection bias** (Disambiguation Dictionary) — under Figure 2, both mechanisms are present in a single model: the primary exposure is unconfounded (confounding properly controlled), while the smoking coefficient is confounded by U and the age coefficient is biased by collider-stratification (selection bias is this wiki's label; the paper says that U "confounds the effects of age given smoking" (p. 295): conditioning on smoking opens the indirect path from age to smoking to U to stroke). The paper illustrates that these two bias sources can coexist within the same regression model, applying to different coefficients.
- **Effect modification vs Interaction** (Disambiguation Dictionary) — the paper explicitly distinguishes two sources of variation in the exposure effect measure across covariate levels: "causal interaction" (variation attributable to effects of a modeled covariate, where intervention on the covariate would change the exposure effect measure) versus "effect heterogeneity" or "effect measure modification" (variation attributable to effects of uncontrolled covariates, "variation without a specified source", where the term "effect measure modification" (or worse, "effect modification") is "problematic because it evokes the more narrow concept of causal interaction") (p. 294). This maps directly onto the dictionary's distinction.
- **Conditional effect measure vs Marginal effect measure** (Disambiguation Dictionary) — the paper's distinction between covariate-specific (conditional) effect estimates within a single model and marginal (standardized) effects across covariates is relevant: the best that can be hoped is that Model 1/2 without product terms "provides roughly unbiased estimates of average exposure effects across covariates and so is not misleading for marginal (standardized) effects" (p. 294-295).

## Quotes
> "By presenting adjusted effect estimates for secondary risk factors alongside the adjusted effect estimate for the primary exposure, Table 2 suggests implicitly that all of these estimates can be interpreted similarly, if not identically. This is often not the case." (p. 293)

> "In particular, $`\beta_1`$ is a total effect; $`\beta_2`$ is a direct effect after blocking smoking's effect on HIV; and $`\beta_3`$ is a direct effect after blocking the effects of age on smoking and HIV. Yet, many readers would interpret all 3 as total effects." (p. 293)

> "We have thus illustrated how a model sufficient for estimating the average effect of the primary study exposure can be insufficient to provide an unbiased estimate of secondary effects." (p. 294)

> "Table 2 problems can be avoided by limiting the table to estimates of the primary exposure effect measures under the different models, with the secondary 'adjustment' covariates reported in a footnote along with how they were categorized or modeled, as is common practice in space-limited presentations." (p. 296)

## Open Questions
- How does the Table 2 Fallacy extend to time-varying treatments, where mediation structure evolves over follow-up and controlled direct effects require marginal structural models or g-estimation?
- What is the practical frequency of the Table 2 Fallacy in contemporary epidemiologic literature -- has it declined since publication of this commentary?
- How should Table 2 be handled in settings with high-dimensional covariate adjustment (e.g., propensity score methods, LASSO), where individual covariate coefficients are not the target but may still be reported?

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

<details>
<summary>Maintenance history</summary>

- 2026-06-07 — [figures-backfill]: Extracted figures from the source PDF via `extract-figures.py` (Docling 2.94.0) into `source-figures/westreich-2013-table-2-fallacy/`; added the `## Figures` section + `figures_manifest:`. Docling returned 3 images; 1 was the AJE journal masthead logo (dropped during curation, recorded in `manifest.json` `curation_note`). The 2 real figures — Figure 1 (causal diagram, confounding by smoking and age) and Figure 2 (same diagram with unmeasured U added) — were kept, auto-captioned at Tier 1, and visually verified against their captions and the PDF. Content augmentation only — `status` stays `audit-passed` (`audit_scope`/`audited_on`/`audited_by` preserved); `last_updated` set to 2026-06-07.
- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 10 fixes applied: restored "sufficiency for" in back-door criterion (W2013-D4-01); expanded collider path to include intermediate smoking node (W2013-D3-01, critical); restored "effect measure modification (or worse, effect modification)" escalation (W2013-D4-02); changed "the exposure" to "an exposure" in primary-effect definition (W2013-D3-02); restored "direct arrow from HIV to stroke" (W2013-D3-03); added "HIV infection" precision (W2013-D3-04); narrowed noncollapsibility scope to beta_1 + added "with common outcomes" (W2013-D4-03); removed editorial "and all variables are unconfounded" co-premise (W2013-D5-01); added "of a variable" in total-effect definition (NEW-2); added "merely as" qualifier for passive stratification factors (NEW-1). status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-10 — Confirming-round residual fixes (2 minor): extended truncated quote 4 to include full sentence ending ", as is common practice in space-limited presentations." (W2013-R1-01); restored outcome-scale specification "on the log odds of stroke" in Identification section total-effect description (W2013-R1-02). audited_on/audited_by refreshed. Round-2 confirming audit residual fix: restored the source's three ratio types "risk, rate, or odds ratios" in the Background aspirin example (W2013-R2-01; PDF p. 292 — wiki had collapsed to "odds ratios", narrowing the paper's intended breadth).
<!--
Tier 1 light review (2026-06-07):
Q1 source-grounding: yes — all claims trace to the Westreich & Greenland 2013 paper; page numbers verified against PDF.
Q2 out-of-source (no LLM filler): yes — no outside knowledge introduced; all conceptual content derives from the paper's text and figures.
Q3 term-drift vs Disambiguation Dictionary: yes — "total effect", "direct effect", "controlled direct effect", "effect-measure modification", "causal interaction", "collider", "back-door criterion" all used consistently with the dictionary and the paper's own definitions.
Q4 common-confusions cited: yes — three Disambiguation Dictionary rows cited: Confounding vs Selection bias, Effect modification vs Interaction, Conditional vs Marginal effect measure.
Q5 quantitative fidelity (verbatim numbers): yes — this is a methods commentary with no empirical effect estimates; the logistic model specifications (Models 1-3) and coefficient interpretations are faithfully reproduced from the text.
Q6 negation/qualification fidelity: yes — key negations preserved: "cannot be interpreted in the same way" (p. 293), "no longer validly represents an effect" (p. 294), "is often not the case" (p. 293).
Q7 causal-vs-associational language preserved: yes — the paper's causal language ("causal effect", "total effect", "direct effect") preserved without downgrade; associational hedging ("may be confounded", "may lead to") preserved without upgrade.
Q8 cross-page conflict with a canonical page: no — no conflicts detected with existing canonical pages.
-->

</details>
