---
title: "Collider bias undermines our understanding of COVID-19 disease risk and severity"
type: source
tags:
  - collider-bias
  - selection-bias
  - COVID-19
  - sampling-bias
  - DAG
  - UK-Biobank
  - IPW
  - index-event-bias
  - observational
created: 2026-07-01
last_updated: 2026-12-27
status: cross-verified
audit_scope: facts-only
audited_on: 2026-07-01
audited_by: confirming-CI-audit-opus
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-07-01
sources:
  - griffith2020colliderbiasundermines
citation_key: griffith2020colliderbiasundermines
study_design: methods-paper
doi: 10.1038/s41467-020-19478-2
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-07-01 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1038/s41467-020-19478-2](https://doi.org/10.1038/s41467-020-19478-2)

# Collider bias undermines our understanding of COVID-19 disease risk and severity

## TL;DR
Griffith et al. (*Nature Communications*, 2020) argue that observational COVID-19 studies drawn from non-representative samples — hospitalised patients, people tested for active infection, or app volunteers — are especially vulnerable to **collider bias**: when a risk factor and an outcome (or their causes) both influence the probability of being sampled, conditioning on sample membership induces spurious associations that are properties of the sample, not of the individuals in it. Analysing UK Biobank, they show that of 486,967 participants, the 1410 with COVID-19 test data were highly non-random (811 of 2556 characteristics, 32%, were associated with being tested at false discovery rate < 0.05), and a simulation shows that plausible selection parameters can generate 2-fold artefactual protective or risk associations under the null hypothesis of no causal effect. They conclude the optimal remedy is appropriate sampling at the design stage, with sensitivity analyses (bounds/parameter searches, inverse probability weighting, negative controls) as partial mitigations for existing studies.

## Background
Numerous observational studies have sought risk factors for SARS-CoV-2 infection and COVID-19 disease severity — age, sex, occupation, smoking, ACE-inhibitor use — using data sampled from hospitalised patients, people tested for active infection, or people who volunteered to participate. The authors argue that although confounding is well understood and routinely addressed, collider bias (also referred to as selection bias, sampling bias, ascertainment bias, or Berkson's paradox) is seldom addressed, yet has major implications for many published COVID-19 studies. A collider is defined as a variable influenced by two other variables; conditioning on it — by restricting analysis to a selected sample, or by adjusting for it in a model — can distort the association between those two variables, and even between two variables that do not directly influence the collider but are each influenced by factors that also influence sample selection (M-bias, Fig. 1b). Because the induced associations are properties of the *sample* rather than the individuals that comprise it, they fail to generalise beyond the sample and can make causal inference inaccurate even within the sample — the feature the authors use to distinguish collider bias from the broader class of selection bias (which may leave within-sample effects valid while limiting generalisability).

## Methods
This is a methodological / illustrative paper (conceptual DAG-based argument + one applied phenome scan + one simulation), not a hypothesis-testing aetiological study. Its structure combines graphical exposition of collider-bias mechanisms with two empirical demonstrations and a survey of mitigation methods.

**Conceptual apparatus.** Collider bias is presented graphically (Fig. 1, Fig. 2). Three COVID-19 sampling frames are analysed as collider structures: (a) sampling conditional on voluntary participation (e.g., symptom-tracker apps; Fig. 2a); (b) sampling conditional on being tested for active infection (Fig. 2b); and (c) prognosis conditional on hospitalisation and/or a positive test, which the paper identifies as a special case termed "index event bias" (Fig. 2c). The paper stresses that collider bias arises not only at the point of sampling but also from statistical modelling choices — adjusting for a covariate is appropriate when it is a common cause (confounder) of risk factor and outcome, but conditioning on a common consequence (collider) can *induce* rather than reduce bias.

**Empirical demonstration 1 — UK Biobank phenome scan (Box 3; Methods "Factors influencing testing in the UK Biobank").** UK Biobank phenotypes were processed with the PHESANT pipeline and filtered to quantitative traits or case-control traits with at least 10,000 cases; sex, genotype chip and the first 40 genetic principal components were added, giving 2556 traits in total. A binary "tested" variable (whether an individual had been tested for COVID-19 within UK Biobank) was generated, and logistic regression was performed for each of the 2556 traits against it. Conducted under UK Biobank Resource applications 8786 and 15,825.

**Empirical demonstration 2 — smoking sensitivity analysis (Fig. 4; Methods "Sensitivity analysis of the effect of smoking on COVID-19 infection").** A selection model `P(S = 1 | A, Y) = β0 + βA·A + βY·Y + βAY·AY` is assumed for a binary exposure A and binary outcome Y, and the expected odds ratio in the selected sample is derived under the null hypothesis of no association in the unselected sample. To mimic the reported protective association of smoking on COVID-19 infection (Miyara et al.), a general-population smoking prevalence of 0.27 and a sample prevalence of 0.05 fix βA at 0.22; the remaining parameters (β0, βY, βAY) are then varied. Computed with the AscRtain R package.

**Mitigation methods surveyed.** For *nested* samples (key variables measured only in a subset of an otherwise representative super-sample; tested individuals within UK Biobank come close to this, though the cohort is itself non-randomly sampled), inverse probability weighting; for *non-nested* samples (only the study sample observed), bounds and parameter searches (the AscRtain web app), negative-control analyses, and correlation analyses among factors expected to be unrelated. The paper notes it is generally not possible to prove any method has overcome collider bias, so sensitivity analyses are central.

## Identification
The paper is about *bias* (a failure of identification), not identification of a specific causal effect. The structural mechanism is conditioning on a collider: sample selection S is a common effect of the risk factor A and the outcome Y (or of their causes), giving A → S ← Y. Restricting analysis to the selected sample conditions on S, opening a non-causal path between A and Y and inducing an association that need not exist in the target population. Crucially, this induced association is a property of the sample rather than the individuals, so — unlike ordinary selection bias, which can leave within-sample effects valid — collider bias can make causal inference inaccurate even within the sample.

The direction of the induced association is model-dependent (Fig. 2a): where the causes act supra-multiplicatively on selection they become positively associated in the sample, sub-multiplicatively they become negatively correlated, and exactly multiplicatively they remain unassociated. For index event bias (Fig. 2c), conditioning on infection when studying disease progression can make a genuine risk factor for infection falsely appear protective for severe progression, because once infection is conditioned upon, all factors for infection become correlated with each other.

Recovering the causal effect requires modelling the selection mechanism. Inverse probability weighting can do so in nested samples, but only under (i) a correctly specified sample-selection model that includes all relevant selection predictors in the right functional form, and (ii) a non-zero probability of selection for every individual in the target population; the authors state that neither assumption is testable using the observed data alone, and that during the pandemic the sampling fractions (COVID-19 status among untested participants) are unknown, so weights cannot be calculated without strong, currently untestable assumptions.

## Results
**UK Biobank ascertainment (Box 3).** Of 486,967 UK Biobank participants, 1410 had COVID-19 testing data at the time of analysis. Of 2556 characteristics examined for association with being tested, 811 (32%) reached a false discovery rate < 0.05, indicating very large enrichment for association over the null (Fig. 3 is the corresponding Q-Q plot of −log10 p-values across the 2556 hypothesis tests). Associated traits spanned frailty, medications used, genetic principal components, air pollution, socio-economic status, hypertension and other cardiovascular traits, anthropometric, psychological, behavioural and nutritional measures; the first genetic principal component (a marker of ancestry) was among the strongest associations with being tested.

**Smoking simulation (Fig. 4).** Under the null hypothesis of no causal effect, fixing βA = 0.22 (from a general-population smoking prevalence of 0.27 vs 0.05 in the sample) and varying the remaining selection parameters, 40% of all parameter combinations produced an artefactual 2-fold association — an apparent risk effect with OR > 2 (blue region) or an apparent protective effect with OR < 0.5 (red region) — operating through this simple model of bias alone. In the figure the OR < 0.5 (protective) region corresponds to baseline inclusion probabilities β0 ≈ 0.30–0.35 and the OR > 2 (risk) region to β0 ≈ 0.375–0.450, over βAY ∈ [−0.10, 0.10] (x-axis) and βY ∈ [−0.3, 0.2] (y-axis).

**ACE-inhibitor vignette (Box 2).** In a COVID-19 symptom-tracker app study, people reporting ACE-inhibitor use were about twice as likely to self-report COVID-19 infection based on symptoms even after adjusting for age, BMI, sex, diabetes and heart disease; this had attenuated from an odds ratio greater than four in an earlier, smaller and likely more selected data freeze, and the direction of the effect reversed, and use appeared mildly protective, when the analysis was restricted to individuals actually tested for COVID-19 — volatility for which the authors call differing sample selection across subsets the simplest explanation, with parameter-search sensitivity analyses finding non-random sampling sufficient to explain the association. Because both taking ACE-inhibitors and having COVID-19 symptoms could influence whether a person signs up to or contributes data to the app, conditioning on app participation can induce a spurious association between them (Fig. 2a). The authors distinguish this from index event bias (Fig. 2c), which they invoke for a separate point: were ACE-inhibitor use truly to increase infection risk, disease-progression studies that condition on infection (e.g., the report that ACE-i/ARB use appears protective against severe symptoms conditional on already being infected) could themselves be distorted. The vignette illustrates collider bias arising from sample selection, not a claim about the drug's effect.

## Figures

### Figure 1 (p. 3)
![Figure 1](../source-figures/griffith-2020-collider-bias-covid/curated/fig-01-page-3.png)

*Figure 1. Illustrative example of collider bias.*

*Figure from Griffith et al. (2020), [original source](https://doi.org/10.1038/s41467-020-19478-2). Reproduced under CC BY 4.0.*

### Figure 2 (p. 4)
![Figure 2](../source-figures/griffith-2020-collider-bias-covid/curated/fig-02-page-4.png)

*Figure 2. Collider bias induced by conditioning on a collider in three scenarios relating to COVID-19 analysis.*

*Figure from Griffith et al. (2020), [original source](https://doi.org/10.1038/s41467-020-19478-2). Reproduced under CC BY 4.0.*

### Figure 3 (p. 6)
![Figure 3](../source-figures/griffith-2020-collider-bias-covid/curated/fig-03-page-6.png)

*Figure 3. Quantile-Quantile plot of −log10 p-values for factors influencing being tested for COVID-19 in UK Biobank.*

*Figure from Griffith et al. (2020), [original source](https://doi.org/10.1038/s41467-020-19478-2). Reproduced under CC BY 4.0.*

### Figure 4 (p. 8)
![Figure 4](../source-figures/griffith-2020-collider-bias-covid/curated/fig-04-page-8.png)

*Figure 4. Example of large associations induced by collider bias under the null hypothesis of no causal relationship, using scenarios similar to those reported for the observed protective association of smoking on COVID-19 infection.*

*Figure from Griffith et al. (2020), [original source](https://doi.org/10.1038/s41467-020-19478-2). Reproduced under CC BY 4.0.*

## Limitations
The paper has no dedicated limitations section, but states its own caveats throughout. Its central methodological caveat is that the mitigation methods it surveys all rely on untestable assumptions: as with confounding bias, it is generally not possible to prove that any method has overcome collider bias, so sensitivity analyses are crucial. Comparing sample and population distributions is only a descriptive check and does not definitively prove the absence of collider bias, because factors influencing selection may be unmeasured or may interact and go undetected when comparing marginal distributions. Inverse probability weighting requires a correctly specified selection model and known sampling fractions, which are unavailable when the COVID-19 prevalence among untested participants is unknown; it also assumes every individual has a non-zero selection probability. The bounds and parameter-search approaches do not represent an exhaustive set of models that could give rise to bias, nor do they necessarily prove whether collider bias influences the results. Finally, the UK Biobank demonstration is drawn from a cohort that is itself already a non-random sample of the UK population, which further complicates the matter.

## Connections
- [src-day-2016-collider-bias-gwas](src-day-2016-collider-bias-gwas.md) — sibling collider-bias demonstration; Day et al. induce collider bias via **covariate adjustment** (conditioning on height inside a regression), whereas Griffith et al. focus on collider bias via **sample selection / ascertainment** (both are instances of conditioning on a collider).
- [src-munafo-2017-collider-scope](src-munafo-2017-collider-scope.md) — "Collider scope: when selection bias can substantially influence observed associations"; the general selection-bias treatment that this COVID-19 paper repeatedly cites (its ref 16) and applies to pandemic data.
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) — Hernán & Robins' structural treatment of selection bias as conditioning on a common effect; the general framework this paper instantiates (cf. Hernán, "selection bias without colliders", the paper's ref 17).
- [collider](../concepts/collider.md) — the central concept (conditioning on a common effect of two variables induces their association).

## Common confusions
- **Confounding vs Selection bias** (Disambiguation Dictionary) — the entire paper turns on this distinction. Confounding arises from a shared *cause* of exposure and outcome (an open backdoor path) and is correctly handled by conditioning on the common cause; collider bias, a form of selection bias, arises from conditioning on a shared *effect* (a collider) and is *created* — not removed — by such conditioning. The paper draws out two practical consequences: (i) whether to adjust for a covariate depends on whether it is a common cause (adjust) or a common consequence (do not adjust) of risk factor and outcome, so "collider bias can also be introduced when making statistical adjustments for variables that lie on the causal pathway between risk factor and outcome"; and (ii) whereas some selection bias only limits the generalisability of otherwise-valid within-sample effects, collider bias makes causal inference "inaccurate even within the sample". Index event bias (Fig. 2c) is presented as a special case of collider bias rather than a separate phenomenon.

## Quotes
> "Collider bias can induce associations between two or more variables which affect the likelihood of an individual being sampled, distorting associations between these variables in the sample." (p. 1)

> "While collider bias should be explored in existing studies, the optimal way to mitigate the problem is to use appropriate sampling strategies at the study design stage." (p. 1)

> "A collider is most simply defined as a variable that is influenced by two other variables, for example when a risk factor and an outcome both affect the likelihood of being sampled (they 'collide' in a Directed Acyclic Graph, Fig. 1a)." (p. 2)

> "Collider bias, therefore, causes associations to fail to generalise beyond the sample and for causal inferences to be inaccurate even within the sample. It is this second characteristic which distinguishes collider bias within the more general concept of selection bias." (p. 2)

> "We examined 2556 different characteristics for association with whether or not a UK Biobank participant had been tested for COVID-19. There was very large enrichment for associations (Fig. 3), with 811 of the phenotypes (32%) giving rise to a false discovery rate < 0.05." (p. 7)

> "Calculating over this parameter space, 40% of all possible combinations lead to an artefactual 2-fold protective or risk association operating through this simple model of bias alone. It is important to disclose this level of uncertainty when publishing observational estimates." (p. 8)

> "As with confounding bias, it is generally not possible to prove that any of the methods has overcome collider bias. Therefore, sensitivity analyses are crucial in examining the robustness of conclusions to plausible selection mechanisms". (p. 6)

## Open Questions
- The UK Biobank analysis shows that selection into COVID-19 testing is highly non-random, but the sampling fractions (COVID-19 status among untested participants) are unknowable during a live pandemic, so inverse probability weights cannot be calculated without strong untestable assumptions. What sampling or design strategies could make selection-corrected estimation feasible in real time?
- The simulation shows 40% of plausible parameter combinations yield a 2-fold artefactual association under the null. For a given published COVID-19 observational estimate (e.g., smoking, ACE-inhibitors), how should a reader weigh the possibility that the finding is entirely a collider artefact against the possibility that it is a real effect, when both are compatible with the observed data?

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

<!--
Tier 1 light review (2026-07-01):
Q1 source-grounding: yes — every claim traces to Griffith et al. 2020 (Nat Commun 11:5749, https://doi.org/10.1038/s41467-020-19478-2); no external sources introduced.
Q2 out-of-source (no LLM filler): yes — the collider/DAG framing, three sampling frames, M-bias, index event bias, IPW/bounds/negative-control/correlation mitigations, and both empirical demonstrations are the paper's own; the "positivity-for-selection" label was deliberately NOT used — the non-zero-selection-probability assumption is stated in the paper's own terms.
Q3 term-drift vs Disambiguation Dictionary: yes — collider bias / selection bias / confounding / index event bias used consistently with the dictionary.
Q4 common-confusions cited: yes — Confounding vs Selection bias row, with the paper-specific common-cause-vs-common-consequence and within-sample-invalidity nuances.
Q5 quantitative fidelity: yes — all numbers verbatim: 486,967; 1410; 2556; 811 (32%); FDR < 0.05; smoking prevalence 0.27 / 0.05; βA = 0.22; 40%; OR > 2 (blue) / OR < 0.5 (red); β0 ≈ 0.30–0.35 and 0.375–0.450; βAY ∈ [−0.10, 0.10]; βY ∈ [−0.3, 0.2]; ≥10,000 cases; first 40 genetic principal components; UK Biobank applications 8786 and 15,825; ACE-i "twice as likely" / "odds ratio greater than four". Box 3 (p.7) and Fig. 4 (p.8) numbers were independently confirmed against the rendered page images; the text layer was clean for these values (no superscript/sign garbling), so no image-vs-text discrepancy had to be resolved.
Q6 negation/qualification fidelity: yes — "generally not possible to prove", "does not definitively prove the absence", "cannot be calculated without strong assumptions that are currently untestable", "under the null hypothesis of no causal effect", "in the marginal case of no interactions", and the supra-/sub-/exactly-multiplicative direction rule preserved with original force.
Q7 causal vs associational language: yes — the paper's "induce", "distort", "spurious", "artefactual", "falsely appearing to be protective" preserved; the smoking and ACE-i findings framed as possible collider artefacts, NOT as real protective effects; "associated with" not upgraded to causal.
Q8 cross-page conflict with a canonical page: no — consistent with sibling collider pages day2016 and munafo2017; no canonical page contradicted.
8/8 pass, 0 flagged.

Five-question mantra:
- study_design = methods-paper: mantra-triggered (frontmatter classification). candidates = methods-paper / observational / commentary. authority = the paper itself + its Nature Communications article type. The paper is a Nature Communications research Article whose PURPOSE is methodological — illustrating collider-bias mechanisms in COVID-19 research and surveying detection/mitigation methods — supported by an illustrative UK Biobank phenome scan and a simulation, not a primary aetiological estimate of any exposure→outcome effect. Classified methods-paper, matching the sibling collider demonstrations day2016 and munafo2017 (both methods-paper). Defensible alternative "observational" (it does analyse UK Biobank data) noted; rejected because the analysis is illustrative of the methodological point, not a hypothesis-testing observational study. Confidence: medium.
- paradigm: OMITTED. Collider bias spans the Pearl graphical paradigm (the paper's DAGs, Fig. 1/2, conditioning on a collider) and the Robins/Greenland structural-selection-bias tradition (it cites Greenland-Robins-Pearl 1999 causal diagrams, Hernán 2017 "selection bias without colliders", and index event bias); the paper does not self-identify a paradigm label. Per the mantra (no clean single answer) + Convention 2 (paradigm is RECOMMENDED post-MVI, not REQUIRED — omit uncertain fields rather than force), the field is omitted, matching the exemplar day2016. A defensible alternative "hybrid" (or "Pearl", given the DAG-centric exposition) is noted here.
- estimand: OMITTED — the paper demonstrates a bias under the null hypothesis of no causal effect and makes no estimand claim.
- No independent author/school attribution or negative assertion by me requiring further hedging; "index event bias is a special case of collider bias" is the paper's own statement (its refs 16, 104, 105), reported as such.
-->
