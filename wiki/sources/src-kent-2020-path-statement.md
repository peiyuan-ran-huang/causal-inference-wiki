---
title: "The Predictive Approaches to Treatment effect Heterogeneity (PATH) Statement"
type: source
tags:
  - PATH
  - HTE
  - RCT
  - CATE
  - effect-modification
  - subgroup-analysis
  - risk-modeling
  - prediction-modeling
  - personalized-medicine
  - reporting-guideline
  - EBM
created: 2026-06-25
last_updated: 2026-12-28
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-26
audited_by: opus-confirming-ci-audit-wf-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-26
sources:
  - kent2020predictiveapproachestreatment
citation_key: kent2020predictiveapproachestreatment
study_design: methods-paper
doi: 10.7326/M18-3667
paradigm: Rubin
estimand: CATE
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-26 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-28, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.7326/M18-3667](https://doi.org/10.7326/M18-3667)

# The Predictive Approaches to Treatment effect Heterogeneity (PATH) Statement

## TL;DR
A **consensus guidance / reporting statement** (Kent et al., *Annals of Internal Medicine* 2020) on **predictive (multivariable) approaches to heterogeneity of treatment effects (HTE)** in randomized controlled trials (RCTs). The goal of predictive HTE analysis is to provide **patient-centered estimates of outcome risk with versus without the intervention, taking into account all relevant patient attributes simultaneously** — an alternative to conventional one-variable-at-a-time subgroup analysis. The Statement distinguishes two approaches: a **"risk modeling"** approach (a multivariable model predicts outcome risk and is used to disaggregate trial patients into risk strata, to define risk-based variation in benefit) and an **"effect modeling"** approach (a model built on RCT data with treatment-assignment and treatment-by-covariate interaction terms). It issues **four sets of guidance** (Boxes A–D), recommends focusing on the **absolute risk-difference scale** for clinical decision-making, and is intended to be used alongside its companion **Explanation and Elaboration (E&E)** document.

## Background
Under the paradigm of evidence-based medicine (EBM), the results of RCTs — singly or aggregated in meta-analysis — are the primary evidence used to support treatment decisions. Popular approaches to EBM have encouraged direct application of summary trial results to individuals, "as though all patients meeting trial enrollment criteria are similarly likely to experience the benefits and harms of treatments." Yet trial-enrolled patients typically differ from one another in ways that might be relevant — "in particular they can differ substantially in their risks of the outcome and in the balance of the benefits and harms of treatment" — so there is growing recognition of the limitations of summary RCT results for individualized decision-making, even among trial-eligible patients.

The authors define **HTE** as "non-random variation in the magnitude or direction of a treatment effect across levels of a covariate (i.e. a patient attribute or set of attributes) against a clinical outcome," and stress that because effect can be measured on different scales (e.g., absolute risk difference, relative risk reduction), **HTE is fundamentally a scale-dependent concept** — its presence or absence depends on which scale the effect is measured on.

There is extensive literature on **conventional subgroup analyses** that serially divide the trial population (e.g., male vs female, old vs young) and examine contrasts in relative treatment effects. The Statement notes important limitations of these "one-variable-at-a-time" analyses: "low statistical power, multiplicity, and weak prior theory on relative effect modifiers make subgroup analyses prone to both false negative and false positive results," and they do not provide patient-centered estimates because patients have many attributes simultaneously affecting outcome and benefit. **Predictive HTE approaches are designed to address some of these limitations.** While guidance exists for prediction modeling broadly (e.g., PROGRESS, TRIPOD) and some guidance for HTE analysis (e.g., PCORI Standards for HTE), the authors state that "to our knowledge there are no consensus guidelines that address specific methodologic issues for predictive HTE analysis" — the gap PATH was developed to fill.

## Methods
This is a **consensus guidance statement**, not an empirical study. To develop the PATH criteria and considerations the authors "adopted an approach that combined expert opinion, review of the literature, and simulation studies."

- **Technical Expert Panel (TEP)**: a panel of **16 experts** representing HTE, prediction modeling, clinical trials, guideline development, and a patient advocate (full roster in Appendix Table 1).
- **Literature review**: led by the co-chairs (DMK, ES); a library of methodological and applied articles on predictive HTE analysis was assembled, with additional articles solicited from panelists. An **Evidence Review Committee** (chaired by JBW) conducted a systematic scoping review to identify regression-based predictive HTE methodological studies, with the goal of an annotated bibliography.
- **Consensus process**: a **modified Delphi process**, facilitated through the cloud-based collaborative platform ThinkTank. From **February to June 2018**, the co-chairs convened **five 2-hour webinars and one 4-hour in-person meeting**; **two additional webinars (April and July 2019)** considered alterations in response to reviewer comments. Criteria were scored on 5-point scales for **Agreement, Importance, and Feasibility of assessment**; items with a standard deviation (SD) > 1 and/or mean rating < 4 were prioritized for discussion. **Consensus agreement was defined as a mean rating > 4 and SD ≤ 1 on the 5-point agreement scale** after rounds of discussion and re-rating. Final votes are in Appendix Tables 2–4.

**The two predictive HTE approaches.** Predictive HTE analysis generally comprises two steps: (1) variable and model selection to define the reference class (subgrouping) scheme, and (2) effect estimation across strata of that scheme. The Statement distinguishes:

- **Risk modeling** — a multivariable model predicting the risk of an outcome is **identified from external sources (an "external model") or developed directly on the trial population without a term for treatment assignment (an "internal model")**, then applied to stratify trial patients and examine risk-based variation in treatment effects. It relies on the **mathematical dependency of treatment effect on the control event rate (CER)** (Table 1, transcribed under Results) — an observable proxy for outcome risk. The absolute risk difference (RD), "the most clinically important effect measure," will generally vary across risk strata even when relative risk is constant. The risk-model equation is $`\text{risk} = f(\alpha + \beta_1 x_1 + \dots + \beta_p x_p)`$ (Equation 1). Variation in treatment effect across risk can be tested on the relative scale via an interaction between the **linear predictor of risk** $`lp = \beta_1 x_1 + \dots + \beta_p x_p`$ and treatment: $`\text{risk} = f(\alpha + \beta_{tx}\,tx + \beta_{lp}\,lp + \delta_{lp}\,lp \cdot tx)`$ (Equation 2); when relative effects appear constant across strata, a constant-treatment-effect model $`\text{risk} = f(\alpha + \beta_{tx}\,tx + \beta_1 x_1 + \dots + \beta_p x_p)`$ may suffice (Equation 3, with $`\beta_{tx}`$ a constant risk reduction on the log-hazard or log-odds scale for treated, $`tx=1`$, vs control, $`tx=0`$).
- **Effect modeling** — a regression model developed directly on RCT data with risk predictors, a treatment-assignment variable, and potential treatment-by-covariate **interaction terms**: $`\text{risk} = f(\alpha + \beta_{tx}\,tx + \beta_1 x_1 + \dots + \beta_p x_p + \delta_1 x_1 \cdot tx + \dots + \delta_p x_p \cdot tx)`$ (Equation 4). Because these models include interaction terms, "they are vulnerable to some of the same problems that undermine conventional subgroup analysis (low power, multiplicity, and limited prior knowledge about important effect modifiers)" and "data-driven effect models are prone to bias due to false or exaggerated interaction effects," particularly when significance tests are used to select interaction terms. Methods to address these concerns include **penalization** (shrinking coefficients to avoid overfitting) and a **two-step process** (develop the subgrouping scheme on randomized data, estimate treatment effects on a second dataset). Citing limited practical experience and a lack of robust comparative literature, the TEP **limited methodological recommendations to circumstances where highly credible treatment effect interactions have been identified**, treating data-driven effect modeling only with caveats.

Both approaches "can be used to predict differential absolute treatment effects, i.e., a difference in outcome risks under two alternative treatments" — the most relevant scale for clinical decision-making.

## Identification
This is a guidance statement rather than a causal-identification paper, but it rests on, and is careful to bound, several causal-inference conditions.

- **Within-trial causal validity comes from randomization.** Predictive HTE analysis is framed within RCTs, where randomization supports unbiased estimation of treatment effects; the predictive approach then disaggregates that effect across patient strata. The authors define the predictive target via **potential outcomes** — "the difference between expected potential outcome(s) of interest in a particular patient with one intervention versus an alternative."
- **The target is a conditional/reference-class effect, not the individual treatment effect.** The TEP "recognizes the inherent difficulties and fundamental limitations of using group data to estimate treatment effects in individuals": "individual treatment effects are inherently unobservable (in parallel arms studies)" and "individual patients do not have uniquely identifiable risks." Predictive HTE therefore estimates treatment effects within a subgrouping (reference-class) scheme, not truly individual effects.
- **Endogenous-stratification caveat.** When an internal risk model is used, it should be "developed on the entire trial population without a term for treatment assignment." "Internal models developed only on the control arm (to predict baseline risk, if untreated) are prone to inducing or exaggerating interactions between treatment and risk due to differential fit between the two treatment arms" — "even slight overfitting on the control arm could bias treatment effect estimates across levels of risk."
- **Pre-specification, external validation, scale.** The analysis plan "should be fully specified prior to examining the data"; external validation and calibration of the risk model to the target population are emphasized. Clinically important HTE is to be evaluated on the **absolute risk-difference scale**; the statistical significance of relative-scale effect modification "should not be conflated with the clinical significance of absolute treatment effect estimates."
- **Effect-modifier credibility.** When highly credible relative effect modifiers are incorporated (multiplicative treatment-by-covariate interactions), credibility "should be evaluated using rigorous multidimensional criteria (such as described by the … ICEMAN tool) and should not rely solely on statistical criteria (such as p-value thresholds)."

## Results
The Statement comprises **four sets of guidance** with supporting worked examples.

- **Box A — Consensus criteria for when risk modeling is likely to be of most value (7 criteria).** Risk modeling should generally be applied "when there is a well-established overall treatment effect" (subgroup results from overall-null trials interpreted cautiously). It is also likely to be of most value when benefits and harms are finely balanced; when treatments carry a non-trivial amount of serious harm or burden; when several large, randomized, well-conducted clinical trials of contemporary interventions are available for individual-patient meta-analysis; when substantial, identifiable heterogeneity of risk is anticipated (validated risk models, broad case mix); when there is strong preliminary evidence that a prediction model is clinically useful for treatment selection, or models are in current use for it; and when the model variables are routinely available in clinical care. **Two additional criteria did not reach consensus** (e.g., risk modeling might tend to be more informative when outcome incidence is lower, but the panel was divided on the importance of this criterion).
- **Box B — Consensus guidance on best methodological practices for risk modeling.** Emphasizes applying a high-quality, externally-developed, compatible risk model; if unavailable, considering a model developed on the **entire trial population** while **avoiding modeling on the control arm only**; pre-specifying the analytic plan; reporting model discrimination and calibration; reporting the distribution of predicted risk in each arm; reporting outcome rates and **both relative and absolute risk reduction** across risk strata; reporting **important treatment-related harms within each stratum**; and, to test consistency of the relative effect across risk, a continuous risk measure (e.g., the logit of risk), which may be used in an interaction term.
- **Box C — Caveats and considerations before moving to clinical practice.** Clinical interpretation "should stress differences in the absolute treatment effects across risk groups"; external validation and calibration are important; and clinical implementation may be supported by translating risk-based subgroup analysis into models yielding **continuous** treatment-effect predictions "to avoid artefactual discontinuities in estimation at the quantile boundary of an outcome risk group."
- **Box D — Considerations and caveats in effect modeling.** Highly credible relative effect modifiers should be incorporated via multiplicative treatment-by-covariate interaction terms (credibility via rigorous multidimensional criteria such as ICEMAN, not solely p-values); avoid one-variable-at-a-time null-hypothesis testing or stepwise selection to select single-variable relative effect modifiers; avoid unpenalized maximum-likelihood regression when interaction terms are included; and avoid evaluating benefit-prediction models using only conventional outcome-risk metrics (discrimination and calibration of outcome prediction).

**Worked example — RITA-3 (Figure 1B).** The RITA-3 trial (**N = 1810**) compared an invasive/early-intervention approach to a non-invasive/conservative approach for non-ST-elevation acute coronary syndrome; the outcome was **death or non-fatal myocardial infarction at 5 years**. Stratifying into equal-sized risk quarters using an internally-derived model (the highest-risk quarter sub-stratified into halves, groups 4a and 4b), "the highest risk eighth of patients had an outcome rate approximately **8-fold higher** than patients in the lowest risk quarter." The average summary effect closely reflects the effect in risk quarter 3, "while fully half of patients (q1 and q2) receive no treatment benefit from early intervention," and absolute benefit was very pronounced in the highest-risk eighth (4b). A **statistically significant risk-by-treatment interaction** is seen on the odds-ratio scale (interaction p value from a likelihood-ratio test for adding an interaction between the linear predictor of risk and treatment assignment, **one degree of freedom**). The internal risk model used the following clinical characteristics: age, sex, diabetes, prior MI, smoking status, heart rate, ST depression, angina severity, left bundle branch block, and treatment strategy.

**Schematic example — Figure 1A.** A hypothetical intervention with an **odds ratio of 0.75** (lowering the odds of an outcome by 25%) but an **absolute treatment-related harm of 1%**; at an average risk of **~7%** a well-powered study would detect a positive overall benefit, yet a prediction model with a **C-statistic of 0.75** generates a risk distribution under which examination on the absolute risk-difference scale "reveals harm in the low risk group and very substantial benefit in the high risk group, both of which are obscured by the overall summary results." Baseline risk is logit-normal distributed with **mu = −3 and sigma = 1**.

**Table 1 (methodologically central — treatment effect's dependence on the control event rate, transcribed verbatim):**

| Measure | Definition |
|---|---|
| Absolute Risk Difference | $`\mathrm{CER} - \mathrm{TER}`$ |
| Relative Risk Reduction | $`1 - \mathrm{TER}/\mathrm{CER}`$ |
| Odds Ratio | $`\dfrac{\mathrm{TER}/(1-\mathrm{TER})}{\mathrm{CER}/(1-\mathrm{CER})}`$ |

CER = control event rate; TER = treatment event rate. (Table 1 is the basis of the risk-modeling rationale: because these effect measures are arithmetic functions of CER, the absolute risk difference "will generally vary across risk strata even if the relative risk is the same.")

## Figures

### Figure 1 (author manuscript, p. 19)
![Figure 1](../source-figures/kent-2020-path-statement/curated/fig-01-page-19.png)

*Figure 1. Schematized and Actual Risk-based Heterogeneous Treatment Effects*

*Figure from Kent et al. (2020), [original source](https://doi.org/10.7326/M18-3667). © its authors or publisher; not covered by this repository's licence.*

## Limitations
The authors are explicit about the Statement's scope and bounds:

- **Focused on regression-based prediction in RCTs.** The Statement focuses on modeling strategies that use regression analysis and acknowledges "a wide set of other approaches (e.g., tree methods, machine learning)" and "a broader and evolving tool kit for data-driven approaches" not covered in depth.
- **Limited recommendations for effect modeling.** Because flexible effect-modeling approaches "are vulnerable to overfitting and to false discovery of promising subgroup effects," because practical experience is limited, and because "robust literature comparing the rapidly emerging different approaches is lacking thus far," the TEP confined its guidance on data-driven effect modeling to considerations and caveats rather than firm recommendations.
- **Fundamental limits of group-to-individual inference.** "Individual treatment effects are inherently unobservable (in parallel arms studies) and individual patients do not have uniquely identifiable risks."
- **Dependence on data infrastructure.** Fully realizing the goals "also depends on: (1) increased collaborative efforts to create pooled data substrates … and (2) the implementation of innovative trial designs … that may enrich the heterogeneity of clinical trial populations."
- **Translation challenges not discussed in detail.** Human-factors aspects of model implementation, missing patient characteristics in practice, risk communication, and model transportability are acknowledged, but a detailed discussion is "beyond the scope of this project"; Box C gives caveats and considerations.
- **Observational data uncertainty.** Although observational studies "appear to offer many important advantages … it is not well understood when these data may be sufficiently de-biased for reliable treatment effect or HTE determination" — flagged as a high research priority.

## Connections
- [src-kent-2020-path-explanation-elaboration](src-kent-2020-path-explanation-elaboration.md) — the companion **PATH Explanation and Elaboration (E&E)** document (ref 31; built in this same batch), which "expands the intent of each recommendation; describes the rationale for each; and discusses related analytic considerations, caveats, and reservations." Read together as Statement ↔ E&E. (Note: the page-1 author *order* differs slightly between the Statement and the E&E — e.g., van Klaveren is listed 3rd on the Statement but near the end of the E&E author list — this is **not** an error.)
- [src-hernan-2020-what-if-ch4-effect-modification](src-hernan-2020-what-if-ch4-effect-modification.md) — **effect modification**; the Statement's definition of HTE (non-random variation in a treatment effect across covariate levels) is effect modification in the descriptive sense.
- [src-hernan-2020-what-if-ch5-interaction](src-hernan-2020-what-if-ch5-interaction.md) — **interaction**; the Statement explicitly distinguishes predictive HTE analysis "from HTE analyses with other goals, such as those more focused on causal interaction," and directs readers to the E&E "for a fuller discussion of differing concepts of 'interaction' and HTE."
- [src-hernan-2020-what-if-ch1-a-definition-of-causal-effect](src-hernan-2020-what-if-ch1-a-definition-of-causal-effect.md) (uses) — the potential-outcomes framing ("expected potential outcome(s)") and the unobservability of individual causal effects underlie the Statement's target definition.
- cate · heterogeneity-of-treatment-effect · risk-modeling-hte · endogenous-stratification — *forward-refs* (⚠ MVI-advisory; analytic pages not yet populated): the conditional estimand, the HTE concept, the risk-modeling method, and the control-arm-only endogenous-stratification pitfall the Statement names.

## Common confusions
- **Effect modification vs Interaction** (Disambiguation Dictionary) — central to this Statement. PATH defines HTE as **effect modification** in the descriptive sense (non-random variation in a treatment effect across levels of a covariate / patient-attribute set) and explicitly separates predictive HTE from analyses "more focused on **causal interaction**," directing readers to the E&E for "differing concepts of 'interaction' and HTE." This mirrors the dictionary's distinction (Hernán-Robins Ch 4 effect modification, descriptive, vs Ch 5 interaction, a causal concept defined via joint potential outcomes under intervention on two exposures).
- **Conditional effect measure vs Marginal effect measure** (Disambiguation Dictionary) — a central motivation of the Statement is moving from the **marginal** (population-averaged) summary trial result toward **conditional** (risk-stratified / patient-attribute-specific) treatment-effect estimates. Its emphasis that "HTE is fundamentally a scale dependent concept" also connects to the dictionary's note that conditional and marginal effects coincide on collapsible scales (risk difference, risk ratio) absent effect modification but can diverge on non-collapsible scales (odds ratio).
- **Causal effect modifier vs Surrogate effect modifier** (Disambiguation Dictionary) — relevant but lighter: risk modeling uses **baseline (prognostic) risk** as a multivariable composite modifier of absolute benefit, which need not itself be a *causal* modifier of the relative effect; the Statement's insistence on credibility criteria (ICEMAN) for *relative* effect modifiers, and on the scale-dependence of HTE, reflects this distinction.

## Quotes
> "We define HTE as non-random variation in the magnitude or direction of a treatment effect across levels of a covariate (i.e. a patient attribute or set of attributes) against a clinical outcome." (p. 2)

> "The goal of predictive HTE analysis is to provide individualized predictions of treatment effect, specifically defined by the difference between expected potential outcome(s) of interest in a particular patient with one intervention versus an alternative—taking into account multiple relevant characteristics simultaneously." (p. 3)

> "The primary focus of this effort is the identification of clinically important HTE—i.e. variation in the risk difference across patient subgroups potentially sufficient to span clinically-defined decision thresholds." (p. 3)

> "Risk modeling relies on the mathematical dependency of treatment effect on the control event rate (CER) (Table 1), an observable proxy for outcome risk." (p. 4)

<!-- Page numbers refer to the PMC author-manuscript pagination shown in the PDF (Health Research Alliance Author Manuscript); the journal version is Ann Intern Med. 2020;172(1):35–45. -->

## Open Questions
These are the Statement's own stated future directions / research priorities (not the ingestor's):

- **When can observational data substitute for RCTs?** "It is not well understood when these data may be sufficiently de-biased for reliable treatment effect or HTE determination" — identified as a high research priority.
- **Capturing the benefits of effect modeling without overfitting harms** is described as "an area of intense research interest … and a central challenge for future study."
- **Infrastructure and translation**: research is needed "to better integrate clinical prediction into practice, to understand how to individualize clinical practice guidelines, … to establish new models of data ownership to facilitate data pooling, and to re-engineer the clinical research infrastructure to support substantially larger clinically-integrated trials sufficiently powered to determine HTE."
- **Machine-learning / data-driven approaches**: "As experience grows, we anticipate stronger methodological and evidentiary guidance" for these more flexible modeling methods.

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

<!--
Tier-1 light review (8 questions): yes / no / unsure(reason)
Q1 source-grounding: yes — every claim traces to the Kent et al. 2020 PATH Statement text (PMC author manuscript) and its Tables/Figures/Boxes; companion E&E and What If chapters appear only as Connections wikilinks, not as content sources.
Q2 out-of-source: yes (clean) — no outside knowledge introduced; the CATE estimand label and Rubin paradigm tag are mappings of the source's own potential-outcomes / individualized-treatment-effect language onto the vault enums, flagged below.
Q3 term-drift: yes — terminology consistent with the Disambiguation Dictionary (effect modification vs interaction; conditional vs marginal; causal vs surrogate effect modifier).
Q4 common-confusions: yes — ## Common confusions cites Effect modification vs Interaction, Conditional vs Marginal effect measure, and Causal vs Surrogate effect modifier.
Q5 quantitative-fidelity: yes — N=1810; ~8-fold; OR 0.75; 1% absolute harm; ~7% average risk; C-statistic 0.75; mu=-3/sigma=1; 16 experts; five 2-hour + one 4-hour meeting; two webinars 2019; consensus mean>4 & SD<=1; 1 df; Table 1 (CER-TER; 1-TER/CER; [TER/(1-TER)]/[CER/(1-CER)]) and Table 2 Equations 1-4 copied verbatim from the PDF (text-layer OCR garbled the tables; reconstructed by reading PDF pp. 21-22).
Q6 negation/qualification: yes — preserved "without a term for treatment assignment", "avoid modeling on the control arm only", "should not rely solely on", "should not be conflated with", "inherently unobservable", "did not reach consensus".
Q7 causal-vs-associational: yes — kept the source's potential-outcomes and "treatment effect" language; did not upgrade prediction/prognosis to causation; preserved the distinction between predictive HTE and causal interaction.
Q8 cross-page-conflict: no conflict — consistent with the canonical effect-modification (What If Ch4) and interaction (Ch5) pages and the Disambiguation Dictionary; no ## Knowledge Conflict block needed.
mantra-hedges:
 - estimand: CATE — the paper never writes "CATE"; it uses "HTE" / "differential absolute treatment effect" / "individualized predictions of treatment effect". CATE is the correct enum mapping (treatment effect conditional on patient covariates, E[Y(1)-Y(0)|X]) but is the ingestor's label, not the source's term. confidence capped at medium.
 - paradigm: Rubin — grounded in the source's explicit "expected potential outcome(s)" wording and its invocation of the unobservability of individual treatment effects (fundamental problem of causal inference); flagged as a light/secondary commitment since PATH is primarily a clinical-prediction / EBM guidance document, not a causal-paradigm statement.
 - PMID not asserted — a PubMed title search did not cleanly return the M18-3667 record; only the authoritative DOI (10.7326/M18-3667, confirmed on the PDF) is recorded to avoid an unverified PMID.
 - Page numbers are PMC author-manuscript pages (PDF), not journal pages 35–45 — noted inline in ## Quotes.
audit-fix (blind fresh-context, 2026-06-25): findings C=0/M=0/m=0; applied=0; residual=0.
-->
