---
title: "The C-Word: Scientific Euphemisms Do Not Improve Causal Inference From Observational Data"
type: source
tags:
  - causal-language
  - causal-inference
  - observational
  - confounding
  - target-trial
  - commentary
created: 2026-06-07
last_updated: 2026-06-11
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-09
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources:
  - hernan2018cwordscientificeuphemisms
citation_key: hernan2018cwordscientificeuphemisms
study_design: commentary
doi: 10.2105/ajph.2018.304337
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.2105/ajph.2018.304337](https://doi.org/10.2105/ajph.2018.304337)

# The C-Word: Scientific Euphemisms Do Not Improve Causal Inference From Observational Data

## TL;DR
Hernán (2018) argues that the widespread proscription against using the word "causal" in observational research is harmful to science: it conflates the associational means of analysis with the causal ends of the research, impedes clear formulation of scientific questions, leads to errors in confounding adjustment and variable selection, and prevents frank methodological discussion. Being explicit about causal goals -- via target trial specification and careful confounder selection -- improves the quality of observational research.

## Background
Many journal editors request that authors of observational studies replace references to causal effects with associational language (e.g., "association," "correlation," "link" instead of "causal effect," "impact," "benefit"). The *AMA Style Insider* blog documented this editorial practice in 2017 for the JAMA Network journals (Ref 1). Hernán notes that this proscription against the "C-word" arises from the truism that observational effect estimates may be confounded, but argues that the truism is logically trivial and does not justify avoiding causal language. The paper builds on Rothman (1986), who argued for boldness in stating causal hypotheses rather than retreating to associational language, and Savitz (1991), who clarified where causal language belongs within an article's structure, cites Hernán (2016), Kaufman (2016), and Robins & Weissman (2016) in support of the argument that the infeasibility of the ideal trial does not undermine the causal framing (Refs 4-6), and introduces the target trial concept via Hernán & Robins (2016, Ref 7).

## Methods
This is a commentary (peer-reviewed editorial in the *American Journal of Public Health*), not an empirical study. The argument proceeds through a running example -- the causal effect of daily wine drinking on 10-year coronary heart disease risk -- and is structured around four claims:

1. **"Association is not causation" is logically trivial**: The statement that an observational effect estimate may be confounded can never be proven wrong, regardless of available data; it is in the same logical category as "You can die in the next five years." Avoiding causal language in response to this truism does not resolve the association-causation tension but "just sweeps it under the rug."
2. **Conflating means and ends is harmful**: The means of observational analysis are necessarily associational (all we can estimate from data are associations), but the ends (goals) of many observational studies are causal. Suppressing causal language makes it impossible to distinguish these, leading to errors.
3. **Explicit causal goals yield better causal questions**: Specifying the causal question via a hypothetical target trial forces investigators to define the intervention, the time period, and the population -- each of which shapes data requirements and analysis design.
4. **Explicit causal goals yield better confounding adjustment**: When the goal is causal, investigators must select adjustment variables using causal knowledge; when the goal is associational or predictive, no such discipline applies, and automatic variable-selection procedures that do not incorporate sufficient subject-matter knowledge "may select variables that introduce bias in the effect estimate" (Refs 9-14).

## Identification
The paper does not present a formal identification analysis but discusses the identifying conditions required for causal inference from observational data:

- **Confounding adjustment**: Hernán argues that adjustment for confounding is "generally necessary" when the goal is causal, but unnecessary when the goal is purely associational. The risk ratio of 0.8 for wine and heart disease in the running example "may be an unbiased measure of the association between wine and heart disease, but a biased (confounded) measure of the causal effect of wine on heart disease" due to socioeconomic status and access to preventive care.
- **Causal structure**: The paper warns that automatic variable-selection procedures "may work for prediction, but not necessarily for causal inference" (Ref 8, Robins & Greenland 1986) because selection algorithms that do not incorporate sufficient subject-matter knowledge "may select variables that introduce bias in the effect estimate" (Refs 9-14), and ignoring causal structure "may lead to apparent paradoxes" (Refs 15-17, birth weight paradox, Simpson's paradox, Berkson's fallacy).
- **Target trial specification**: Defining the causal effect as that which "would have been observed in a hypothetical trial" forces investigators to consider "the intervention of interest and the time period during which it takes place" (p. 617) -- each constraining which confounders must be adjusted for.
- **No guarantee of unconfoundedness**: Hernán acknowledges explicitly that "there is no guarantee that a causal model incorporates all the confounders and therefore there is no guarantee that the parameter estimate for treatment can be causally interpreted, even approximately."

## Results
The paper's deliverable is a normative argument, not empirical findings. The key claims, with illustrative quantitative detail:

- **Running example**: A risk ratio of 0.8 for heart disease comparing one glass of red wine per day versus no alcohol drinking (hypothetical observational data from a very large population, with "tiny" 95% confidence interval). This 0.8 is presented as an unbiased association measure but a potentially confounded causal effect measure.
- **Where causal language belongs**: The term "causal effect" is appropriate in the Title and Introduction (describing the aim), in the Methods (describing which causal effect is being estimated and adjustment strategy), and in the Discussion (providing arguments for and against causal interpretation). "The only part of the article in which the term 'causal effect' has no place is the Results section, which should present the findings without trying to interpret them" (Ref 2, Savitz 1991).
- **Target trial facilitates design**: Different target trials (e.g., 10 years of daily wine drinking from age 55 vs 20 years from age 30) answer different causal questions, require different data, and may require different confounder sets -- so it makes sense to "publish separate articles for various causal questions based on the same data."
- **Confounding is a causal concept**: "Confounding is a causal concept that does not apply to associations. There is no such thing as a 'spurious association' unless we use the term to mean an association that cannot be causally interpreted -- but then the goal of the analysis would be causal, not associational."
- **Confounder coefficients are not causally interpretable**: "The parameters for the confounders cannot be causally interpreted because we do not adjust for the confounders of the confounders, and the adjustment variables may include mediators of the confounder effects, including the treatment itself" (Ref 18, Westreich & Greenland 2013, the Table 2 fallacy).

<!-- no figures extracted; this source is text-only or figure-extract was skipped -->
## Limitations
The paper is a commentary and does not present formal limitations. Two implicit limitations can be noted from the text:

- Hernán acknowledges that being explicit about causal goals does not guarantee valid causal inference: "there is no guarantee that a causal model incorporates all the confounders" -- the argument is that explicitness is a prerequisite for good science, not a sufficient condition.
- The paper does not address how journals should operationalize the shift from proscribing causal language to requiring explicit causal framing, though it implicitly endorses the target trial framework as one operational tool.

## Connections
- [src-dahabreh-2024-causal-inference-effects-of-interventions-observational-studies-medical-journals](src-dahabreh-2024-causal-inference-effects-of-interventions-observational-studies-medical-journals.md) -- Dahabreh & Bibbins-Domingo (2024) propose a 6-question framework for when and how causal language may be used in observational studies, building directly on the argument Hernán makes here.
- [confounding](../concepts/confounding.md) (depends-on) -- confounding is a central concept; the paper argues it is a causal concept inapplicable to purely associational analyses.
- [target-trial-emulation](../methods/target-trial-emulation.md) -- the target trial is presented as the operational tool for sharpening causal questions and guiding confounder selection.
- [collider](../concepts/collider.md) -- the paper warns that automatic variable selection lacking causal knowledge may introduce bias (Refs 9-14) and lead to apparent paradoxes (Refs 15-17, including Berkson's fallacy); collider bias is an underlying mechanism discussed in the cited references.
- table-2-fallacy -- cited (Ref 18, Westreich & Greenland 2013) as an example of misinterpreting confounder coefficients causally.
- [src-hernan-2020-what-if-ch3-observational-studies](src-hernan-2020-what-if-ch3-observational-studies.md) -- foundational text on causal inference in observational studies from the same author.
- [target-trial-emulation](../methods/target-trial-emulation.md) (uses) -- the target trial emulation framework is invoked as an aid for specifying the causal question (Ref 7, Hernán & Robins 2016).

## Common confusions
- **Estimand vs Estimator vs Estimate** (Disambiguation Dictionary) -- the paper's central argument hinges on distinguishing the causal goal (the causal effect, an estimand) from the associational measure computed from data (an estimate of a statistical estimand). Conflating the causal estimand with the association estimate is precisely the confusion that editorial proscription of causal language perpetuates: "the means and ends of much of observational research get hopelessly conflated."
- **Identification vs Estimation** (Disambiguation Dictionary) -- although Hernán does not use these terms explicitly, the paper's structure separates the question of what causal effect we are trying to learn (identification-adjacent: specifying the target trial, selecting confounders) from the mechanics of computing an association from data (estimation). The argument that "the methods used to estimate causal effects are not the same as those used to estimate associations" is a restatement of this distinction.
- **Confounding vs Selection bias** (Disambiguation Dictionary) -- the paper discusses confounding extensively and cites papers on variable-selection-induced bias (Refs 9-14, including Hernán et al. 2004 on selection bias) and apparent paradoxes from ignoring causal structure (Refs 15-17: birth weight paradox, Simpson's paradox, Berkson's fallacy) as examples of what goes wrong when causal structure is ignored, making the confounding-vs-selection-bias distinction practically relevant to the argument.

## Quotes
> "The proscription against the C-word is harmful to science because causal inference is a core task of science, regardless of whether the study is randomized or nonrandomized." (p. 616)

> "Confounding is a causal concept that does not apply to associations. There is no such thing as a 'spurious association' unless we use the term to mean an association that cannot be causally interpreted--but then the goal of the analysis would be causal, not associational." (p. 618)

> "Arguably, the biggest disservice of traditional statistics to science was to make 'causal' into a dirty word,^19 the C-word that researchers have learned to avoid." (p. 618)

> "If your thinking clearly separates association from causation, make sure your writing does too." (p. 618)

## Open Questions
- How has the editorial landscape changed since 2018? Have major journals (JAMA, BMJ, Lancet) adopted explicit policies permitting causal language in observational studies, or does the proscription persist?
- What is the relationship between Hernán's argument here and the subsequent Dahabreh & Bibbins-Domingo (2024) JAMA framework -- did the C-Word commentary directly catalyze JAMA's policy shift?
- The paper cites Rothman (1986) as making a similar argument "more than 30 years ago." What has changed in the methodological toolkit (target trials, DAGs, g-methods) that makes the argument more actionable now than in 1986?

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

<details>
<summary>Maintenance history</summary>

- 2026-06-21 — [hardening-sweep] (full-80 batch4, audit-only — status stays ai-verified; beyond-cosmetic edits → queued for stale-reverify): 2 confirmed page-locator fixes, both PDF-confirmed (printed p.618 = PDF p.3): §Quotes both CONCLUSIONS quotes — "…make 'causal' into a dirty word…" and "If your thinking clearly separates association from causation, make sure your writing does too." — were cited "(p. 619)" but both sit in the CONCLUSIONS section on printed p.618 (p.619 holds only references 10-19). Corrected both to "(p. 618)". Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch4.md`.

<!--
Tier 1 light review (2026-06-07):
Q1 source-grounding: yes (post-audit fix) — after removing out-of-source terms "exchangeability" and "instruments" (C1, M1), all remaining claims trace to hernan2018cwordscientificeuphemisms.
Q2 out-of-source (no LLM filler): yes (post-audit fix) — "exchangeability" (from broader Hernan-Robins framework) and "instruments" (from causal inference curriculum) were removed; remaining content is source-grounded.
Q3 term-drift vs Disambiguation Dictionary: yes — "confounding," "association," "causal effect," "target trial" used consistently with vault terminology.
Q4 common-confusions cited: yes — three Disambiguation Dictionary rows cited (Estimand vs Estimator vs Estimate; Identification vs Estimation; Confounding vs Selection bias).
Q5 quantitative fidelity (verbatim numbers): yes — the only number is the illustrative risk ratio of 0.8 and the hypothetical 20% reduction, both copied verbatim from the paper.
Q6 negation/qualification fidelity: yes — "cannot definitely prove causation" preserved as the paper's characterization of the truism; "there is no guarantee" preserved verbatim; "may be" qualifications retained.
Q7 causal-vs-associational language preserved: yes — the paper's own distinction between causal goals and associational methods is the central argument and is preserved without upgrading or downgrading.
Q8 cross-page conflict with a canonical page: no — no conflict detected with existing canonical pages.
-->
- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 5 fixes applied: (D6-01) corrected Refs 4-6 attribution from "target trial concept" to "infeasibility argument" and added Ref 7 for target trial; (D4-01) restored qualifier "that do not incorporate sufficient subject-matter knowledge" in two locations; (D3-01) corrected Refs 9/15-17 citation grouping to match PDF's two distinct groups; (D3-02) removed out-of-source "collider" attribution, reframed as cited-reference mechanism; (D3-03) distinguished Rothman's and Savitz's specific contributions. 1 structural fix applied: (D9-01) converted non-canonical ## __ingest_review to ## Wiki Log. status unchanged (audit-passed); audited_on/audited_by refreshed.

</details>
