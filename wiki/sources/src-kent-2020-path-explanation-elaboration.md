---
title: "The Predictive Approaches to Treatment effect Heterogeneity (PATH) Statement: Explanation and Elaboration"
type: source
tags:
  - causal-inference
  - HTE
  - RCT
  - PATH
  - CATE
  - effect-modification
  - subgroup-analysis
  - prediction-model
  - personalized-medicine
  - risk-stratification
created: 2026-06-25
last_updated: 2026-12-27
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-26
audited_by: opus-confirming-ci-audit-wf-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-26
sources:
  - kent2020predictiveapproachestreatmenta
citation_key: kent2020predictiveapproachestreatmenta
study_design: methods-paper
doi: 10.7326/M18-3668
estimand: CATE
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-26 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.7326/M18-3668](https://doi.org/10.7326/M18-3668)

# The Predictive Approaches to Treatment effect Heterogeneity (PATH) Statement: Explanation and Elaboration

## TL;DR
The **Explanation and Elaboration (E&E) companion** to the PATH Statement (Kent et al.; *Annals of Internal Medicine* 2020) — a ~50-page author-manuscript methodological guidance document that explains the *intent and rationale* of each PATH recommendation, and discusses related *considerations, caveats, and reservations*, for **predictive** analysis of heterogeneous treatment effects (HTE) in randomized trials. Its core framing: the goal of predictive HTE analysis is to provide **patient-centered estimates of outcome risks with versus without an intervention, taking all relevant patient attributes into account simultaneously**, to support more personalized decisions than an overall **average treatment effect** alone allows. It distinguishes two analytic strategies — a **"risk modeling"** approach (a multivariable outcome-risk model, taken from external sources or developed on the trial population *without* a treatment term, used to disaggregate trial patients by predicted risk and examine treatment effect across risk strata) and a more flexible but overfitting-prone **"effect modeling"** approach (a model with a treatment term and, potentially, treatment interaction terms). It develops **four sets of guidance**: (1) seven criteria for when risk modeling is likely to identify clinically meaningful HTE; (2) methodological best practices for risk modeling; (3) considerations for translation to clinical practice; (4) caveats for effect modeling. Throughout it stresses that HTE, effect-measure modification, and statistical interaction are **scale-dependent**, that **clinically important HTE is generally judged on the absolute (risk-difference) scale**, and that **prediction does not require demonstrating causal interaction** — controlling for factors that differ between levels of the subgrouping variable is "not necessary for prediction." This page is the E&E; the parent guidance is the separate **PATH Statement** page.

## Background
In medical care, treatment decisions are generally based, implicitly or explicitly, on predictions of comparative outcome risks under alternative treatment conditions. RCTs are described as "widely accepted as the gold standard for determining causal effects" and have provided the primary evidence for these predictions, but the authors note "mounting recognition within Evidence-Based Medicine (EBM) of the limitations of RCTs as tools to guide clinical decision making at the individual patient level." Historically the overall summary result ("average treatment effect") has been the cornerstone of evidence-based decisions, yet there is growing interest in how a treatment's effect can vary across patients — heterogeneity of treatment effect (HTE).

The document situates predictive HTE analysis against the well-documented limitations of conventional **"one-variable-at-a-time" subgroup analyses** (serially dividing the trial population, e.g., male vs female, old vs young): risks of false-negative and false-positive results from low power for statistical interactions, weak prior theory on potential effect modifiers, and multiplicity. Such analyses are also "incongruent with the way clinical decision making occurs at the level of the individual patient," since patients hold multiple attributes simultaneously and may belong to multiple subgroups each potentially yielding different effect estimates.

A terminology distinction is drawn carefully: the authors use **"individualized treatment effect"** (the difference between expected potential outcomes under one intervention versus an alternative) and deliberately **avoid "individual treatment effects,"** because the latter "confusingly suggests that treatment effects can be estimated at the person-level; such effects are inherently unobservable in parallel arms clinical trials." Individualized treatment effects have also been termed **"conditional average treatment effects"** — the averaged effect in a subpopulation conditioned on covariates; for prediction the interest is in the *best* conditional average treatment effect given all available patient characteristics, where "best" maximizes discrimination between future patients who do and do not benefit.

## Methods
This is a **guidance / explanation-and-elaboration document** (no new empirical analysis of its own), developed by the PATH **Technical Expert Panel (TEP)**; it explains the rationale behind each PATH recommendation, accompanied by clinical applications of selected methods, supporting methodological evidence where relevant, and an Appendix glossary of terms. (Consensus for the criteria was defined operationally as a **mean agreement score of ≥ 3**; criteria with mean agreement < 3 were excluded. The Statement prints another rule, a mean rating > 4 with SD ≤ 1; see [src-kent-2020-path-statement](src-kent-2020-path-statement.md).)

**Two distinct predictive HTE approaches.**
- **Risk modeling** — first, a multivariable model predicting the risk of an outcome (usually the primary study outcome) is identified from external sources (an "external model") or developed directly on the trial population *without a term for treatment assignment* (an "internal model"); this model is then applied to disaggregate trial patients to examine **risk-based variation in treatment effects**.
- **Effect modeling** — a model developed on RCT data *with* a treatment-assignment variable and potential treatment-interaction terms. These more flexible approaches "have the potential to improve discrimination of patients who do and do not benefit but are especially vulnerable to overfitting and to false discovery of promising subgroup effects (or require very large databases well powered for the detection of interaction effects)."

**Clarification of terms.** HTE is defined as "non-random variation of treatment effects across levels of a covariate ... as measured on a selected scale, against a clinical outcome"; it corresponds to the epidemiological concept of **effect-measure modification** but applies specifically to treatment effects. HTE, effect-measure modification, and statistical interaction are all **scale-dependent**. The document also separates two uses of HTE/interaction: (1) **causal inferences** (e.g., causal/biological interaction) — which "The PATH guidance does not address" — and (2) inferences for **clinical decision making** (the "predictive" focus). **Clinically important HTE** "occurs when variation in the risk difference across patient subgroups spans a decisionally-important threshold, which depends on treatment burden", and "is generally assessed on the absolute scale, regardless of the scale of the analysis."

**Four sets of guidance (organized as boxes).**
1. **When risk modeling is likely to be of value (seven criteria):** (1) when there is a well-established overall treatment effect (subgroup results from null trials should be interpreted cautiously); (2) when benefits and harms/burdens are finely balanced (decision threshold near the mean population risk maximizes a model's expected utility); (3) when treatments carry non-trivial serious harm/burden (which makes careful patient selection more important; a qualitative interaction, where some benefit and others are harmed, cannot arise with a totally innocuous treatment); (4) when several large, randomized, well-conducted trials of contemporary interventions are available and appropriate for pooling in individual-patient meta-analysis; (5) when substantial, identifiable risk heterogeneity is anticipated (risk heterogeneity is a *model-dependent* property, highest with good discrimination); (6) when there is strong preliminary evidence that a prediction model is clinically useful for treatment selection, or models are already in use for it; (7) when the model's clinical variables are routinely available in care.
   - **Two excluded criteria** (TEP failed to reach consensus, mean agreement < 3, SD > 1): "[w]hen the outcome rate is lower", and "[w]hen the two treatments are clinically very different (e.g., medicine versus surgery)".
2. **Risk modeling methodological practices (Box B):** report RCT results stratified by a risk model when overall results are positive (encouraged); require close integration of clinical and statistical expertise; **when available, apply a high-quality externally developed compatible risk model**; otherwise consider developing an internal model on the *entire* trial population and **avoid modeling on the control arm only** (which "can potentially induce differential model fit on the two trial arms, biasing treatment effect estimates across risk strata, and generally exaggerating HTE"); follow best-practice prediction-model development (citing the **TRIPOD** E&E); report discrimination and calibration (when appropriate), the distribution of predicted risk, and outcome rates plus both relative and absolute risk reduction across risk strata; report important treatment-related harms within each risk stratum; a continuous measure of risk may be used in an interaction term with treatment to test the consistency of the relative effect.
3. **Caveats before moving to clinical practice (Box C):** stress absolute treatment-effect differences across risk groups; pursue external validation/calibration; consider translating risk-based subgroups into models yielding *continuous* treatment-effect predictions to avoid artefactual step-function discontinuities at quantile boundaries.
4. **Effect modeling caveats (Box D):** include multiplicative treatment-by-covariate interaction terms where **highly credible relative effect modifiers** have been identified, the only situation for which the paper recommends them (credibility judged with multidimensional criteria such as the **ICEMAN** tool — five criteria, four about prespecification/prior plausibility and one a low p-value — not p-values alone); **avoid one-variable-at-a-time null-hypothesis testing and stepwise selection** to select single relative effect modifiers; avoid unpenalized maximum-likelihood regression when interaction terms are included (penalization — LASSO, ridge, elastic net, Bayesian penalization — "at least partially addresses the tendency to overfit benefit predictions", and two-stage/data-splitting methods can avoid or mitigate "testimation bias"); and avoid evaluating models that predict treatment benefit by conventional outcome-prediction metrics alone.

## Identification
Although this is a prediction-focused document rather than a causal-identification paper, it draws the prediction-versus-causation boundary explicitly:

- **Prediction does not require showing a causal interaction.** "We also note that controlling for confounding factors (i.e. those factors that differ between levels of the subgrouping variable) is not necessary for prediction." Demonstrating causal interaction "is not necessary for 'predictive' HTE analyses that seek to target therapies to those who most benefit".
- **Attributing a change in the effect to a covariate that is not randomly assigned does require confounding control.** "treatment-by-covariate interactions (on any scale) are generally descriptive measures of association (when the covariate is not randomly assigned, as in a factorial trial), since an interacting covariate may be acting as a proxy for many measured and unmeasured variables. To attribute a change in the treatment effect to the covariate, one would need to control for all differences in these other variables (i.e. observed and unobserved confounders) across levels of the subgrouping factor."
- **The fundamental problem of causal inference for the individual.** Efforts to measure discrimination *for benefit* are "hampered by the fundamental problem of causal inference for the individual" — "individual patient treatment effects are inherently unobservable, as only one of the possible outcomes is observed for each patient". Consequently, evaluating benefit prediction "requires some form of stratification of patients into groups with similar predicted benefit."
- **Sensitivity and specificity for benefit rest on strong unverifiable assumptions.** Estimating sensitivity/specificity for benefit requires assumptions about the joint distribution of observed and unobserved outcomes — e.g., "that no subjects are harmed by treatment", or that "conditional on a set of covariates, the potential outcomes with and without treatment are independent." The C-statistic for benefit rests on an "observed benefit" in matched pairs, whose definition assumes that the two potential outcomes are independent within each patient. Because these are "presumably dependent to some (unknowable) degree," the "observed benefit" carries extra randomness, yielding **conservative** C-statistic estimates.
- **Direct (per-protocol) effects rest on unverifiable assumptions.** As in observational studies, "estimating the direct treatment effect can only be done with methods based on unverifiable assumptions".

## Results
The guidance is illustrated with hypothetical schematics and re-analyzed trial examples (figure/table values reported verbatim):

- **Scale dependence of HTE (Figure 1).** Three hypothetical trials share identical overall results (outcome rates **8.8% versus 6.6%** in control versus treatment) and contain a low-risk group (**75% of patients, Q1–3**) and a high-risk group (**25% of patients, Q4**) with **control event rates of 5% versus 20%** respectively. Depending on the scenario, HTE can be present on the absolute scale only, the relative scale only, or both. The authors arbitrarily set a "decisionally relevant threshold at a 1 percentage point reduction in outcome risk", and note that a statistically significant relative-scale interaction does not imply clinically important HTE, nor does its absence imply clinically important HTE is absent.
- **Diabetes Prevention Program (Figure 2).** For **lifestyle modification**, "a consistent 58% reduction in the hazard of developing diabetes over three years was found across all levels of risk" — a constant relative effect that nonetheless "yields HTE on the absolute scale of potential clinical importance." For **metformin**, "the effects ... are heterogeneous on the both the hazard ratio scale and on the absolute scale."
- **Null trials.** "among 18 null trials in a recent study, risk modeling did not yield clinically informative results on any" — supporting Criterion 1.
- **Risk heterogeneity vs discrimination (Figure 5; 32 trials).** The extreme-quartile risk ratio (EQRR) rises with the C-statistic, most steeply at low outcome rates: "in a trial with an outcome rate of 15%, a predictive model with a c-statistic of 0.80 is anticipated to yield an outcome rate that is 13-fold higher in the high risk quartile compared to the low risk quartile. When the outcome rate is lower (5%), this ratio is expected to be greater than 20-fold for a model with similar discrimination." (Relatedly, for an excluded criterion, "when the outcome rate is 6% overall and the C-statistic is 0.80, the average outcome rate in the lowest risk quartile of patients is anticipated to be approximately 1%.")
- **Value of risk modeling near a decision threshold (Figure 3).** With a control event rate of **25%** and a minimal clinically significant difference (MCSD) of **3 percentage points**, and assuming a constant relative risk reduction: a treatment with a slightly favorable trade-off (relative risk reduction **0.15**, absolute risk difference **3.75%**) has harms outweighing benefits in **almost half the trial population (43%)**, whereas a treatment with an extremely favorable trade-off (relative risk reduction **0.5**, risk difference **12.5%**) remains worthwhile in **virtually the entire population (97%)** — so risk modeling adds most value in the low-benefit condition. (The corresponding body text describes a **C-statistic of 0.75** and a **3.8%** risk difference for the first treatment; the Figure 3 legend gives a C-statistic of **~0.70** and **3.75%**. The two C-statistics differ within the source and are reported as written.)
- **Sample-size cost of subgroup detection.** "The sample size required to detect a subgroup effect is four-fold higher than for a main effect even under favorable conditions ... but will generally be much higher than that" — motivating Criterion 4 (pooling trials in individual-patient meta-analysis).
- **Control event rate drives the absolute effect.** "It is not uncommon for the control event rate to vary between 5- and even 20-fold across risk strata", and because typical effect metrics are non-linearly related contrasts of the same control and treatment event rates, "when the control event rate changes across subgroups, the treatment effect can remain constant on (at most) one scale." (Table 1 lists Absolute Risk Difference = CER − TER, Relative Risk Reduction, and Odds Ratio as functions of the control event rate [CER] and treatment event rate [TER].)
- **RITA-3 worked example (Figure 4).** "The RITA-3 trial (N=1810) tested early intervention versus conservative management of non-ST-elevation acute coronary syndrome." For death or non-fatal myocardial infarction at 5 years, stratified into equal-sized risk quarters with an internally derived model (the highest quarter sub-stratified into halves 4a/4b): "fully half of patients (q1 and q2) receive no treatment benefit from early intervention", while absolute benefit "was very pronounced in the eighth of patients at highest risk (4b)."

The overarching empirical message: because the control event rate will "vary substantially" across the risk strata of a multivariable model, the widespread assumption that harm–benefit trade-offs are "usually similar" for patients meeting trial enrollment criteria is "demonstrably false and potentially harmfully misleading", and presenting overall results without showing how the treatment effect varies across risk strata, and in particular whether changes in the risk difference are clinically important, "may be considered a form of under-reporting of trial results."

## Figures

### Figure 1 (author manuscript, p. 35)
![Figure 1](../source-figures/kent-2020-path-explanation-elaboration/curated/fig-01-page-35.png)

*Figure 1. The Scale Dependence of Heterogeneity of Treatment Effect (HTE)*

*Figure from Kent et al. (2020), [original source](https://doi.org/10.7326/M18-3668). © its authors or publisher; not covered by this repository's licence.*

### Figure 2 (author manuscript, p. 37)
![Figure 2](../source-figures/kent-2020-path-explanation-elaboration/curated/fig-02-page-37.png)

*Figure 2. Effects of Lifestyle Modification and Metormin versus Usual Care in Patients with Prediabetes at Different Risks of Developing Diabetes*

*Figure from Kent et al. (2020), [original source](https://doi.org/10.7326/M18-3668). © its authors or publisher; not covered by this repository's licence.*

### Figure 3 (author manuscript, p. 39)
![Figure 3](../source-figures/kent-2020-path-explanation-elaboration/curated/fig-03-page-39.png)

*Figure 3. The Value of a Risk Modeling Approach is Likely to be Greater when the Average Treatment Effect in a Trial (Treatment A) is Near a Decision Threshold*

*Figure from Kent et al. (2020), [original source](https://doi.org/10.7326/M18-3668). © its authors or publisher; not covered by this repository's licence.*

### Figure 4 (author manuscript, p. 41)
![Figure 4](../source-figures/kent-2020-path-explanation-elaboration/curated/fig-04-page-41.png)

*Figure 4. Schematized and Actual Risk-based Heterogeneous Treatment Effects*

*Figure from Kent et al. (2020), [original source](https://doi.org/10.7326/M18-3668). © its authors or publisher; not covered by this repository's licence.*

### Figure 5 (author manuscript, p. 43)
![Figure 5](../source-figures/kent-2020-path-explanation-elaboration/curated/fig-05-page-43.png)

*Figure 5. Risk heterogeneity increases with higher discrimination – Extreme Quartile Risk Ratio Increases With Increasing C-Statistic, Especially at Low Outcome Rates*

*Figure from Kent et al. (2020), [original source](https://doi.org/10.7326/M18-3668). © its authors or publisher; not covered by this repository's licence.*

### Figure 6 (author manuscript, p. 45)
![Figure 6](../source-figures/kent-2020-path-explanation-elaboration/curated/fig-06-page-45.png)

*Figure 6. Evaluating Model Performance: A Comparison of Conventional Outcome Risk Calibration versus Treatment Effect (Benefit) Calibration*

*Figure from Kent et al. (2020), [original source](https://doi.org/10.7326/M18-3668). © its authors or publisher; not covered by this repository's licence.*

## Limitations
The authors enumerate explicit limitations of the PATH Statement (not of the E&E document per se):

- The guidance "is intended only for binary or time to event models, which account for the vast majority of large phase 3 clinical trials", though "[m]uch of the guidance would nevertheless pertain also to continuous outcomes."
- The complexities of HTE analyses for "increasingly common longitudinal data involving interaction with time are not discussed", and the focus is on "treatments where a decision is made at a particular point in time (corresponding to the trial baseline) rather than dynamic treatment regimens".
- The Statement addresses "subgroup identification and treatment effect estimation rather than ... HTE analyses to inform trial design", and "does not provide advice about performing n-of-1 — or multi-person n-of-1 — trials".
- It "does not address HTE in observational studies (except to stress that methods of debiasing treatment comparisons to support HTE are a research priority)."
- It "does not address the topic of the best estimand for predictive HTE analyses and how to best cope with post-randomization events, including drop out, non-adherence, treatment switching and loss to follow up." It notes that the primary analysis of most trials is "often an intent to treat (ITT) analysis", that the **direct causal effect** (the effect under adherence, estimated by per-protocol or adherence-adjusted analysis) "is often considered the most appropriate estimand for shared decision making in the individual patient", but that estimating it "can only be done with methods based on unverifiable assumptions"; an ITT analysis is "general[ly] felt to yield an unbiased estimate of the treatment policy, though this may be less appropriate for shared decision making."
- Notwithstanding these limits, "the PATH Statement applies to the comparison of treatments as well as the comparison of treatment to no treatment", and is positioned as "a formative first step (along a much longer path)".

## Connections
- [src-kent-2020-path-statement](src-kent-2020-path-statement.md) — the parent **PATH Statement** (the guidance with its numbered recommendations); this page is its **Explanation and Elaboration companion**, a separate publication that gives the intent and rationale of each recommendation, with worked examples and related caveats and reservations. (The page-1 author *order* differs slightly between the Statement and this E&E document — this is expected, not an error.)
- conditional-average-treatment-effect (uses) · effect-modification · heterogeneity-of-treatment-effect · risk-modeling · effect-modification-vs-interaction · subgroup-analysis — *forward-refs* (⚠ MVI-advisory; analytic buckets not yet confirmed-built): the central estimand (individualized = conditional average treatment effect), the effect-modification/HTE concepts, the risk-modeling method, and the subgroup-analysis pitfalls this guidance is built to mitigate.
- [intention-to-treat](../estimands/intention-to-treat.md) · [per-protocol](../estimands/per-protocol.md) — the ITT-vs-per-protocol estimand tension the document flags as an unaddressed open issue for predictive HTE.

## Common confusions
- **Effect modification vs Interaction** (Disambiguation Dictionary) — central to this document. It says that HTE corresponds to the **epidemiological concept of effect-measure modification**, applied to treatment effects (descriptive variation of the treatment effect across covariate levels) and explicitly separates it from **causal/biological interaction**: "Statistical interactions should not be confused with causal interactions" (p. 4). The document calls treatment-by-covariate interactions "generally descriptive measures of association" unless the covariate is randomized, and states that "Establishing causal interaction effects are not necessary to improve the targeting of therapy." This matches the dictionary's rule that effect modification (descriptive; V need not have a causal role) is distinct from interaction (a causal concept defined via joint potential outcomes under intervention on both exposures).
- **Conditional effect measure vs Marginal effect measure** (Disambiguation Dictionary) — predictive HTE analysis estimates **conditional** (risk-stratified / individualized = conditional average treatment effect) effects that can differ from the overall **marginal** average treatment effect. The document calls the assumption that harm-benefit trade-offs are usually similar for patients who meet the enrollment criteria "demonstrably false and potentially harmfully misleading"; behind that lies the conditional-vs-marginal divergence.
- **ITT (TTE) vs Per-protocol (TTE)** (Disambiguation Dictionary) — surfaced in the Limitations: ITT is the usual primary analysis and is "general[ly] felt to yield an unbiased estimate of the treatment policy," whereas the per-protocol / adherence-adjusted **direct causal effect** is "often considered the most appropriate estimand for shared decision making in the individual patient" but is recoverable only "with methods based on unverifiable assumptions". The PATH Statement does not address the choice of estimand for predictive HTE.

## Quotes
> "The goal of predictive HTE analysis is to provide patient-centered estimates of outcome risks with versus without the intervention, taking into account all relevant patient attributes simultaneously, to support more personalized clinical decision making than can be made based only on an overall average treatment effect." (p. 1, Abstract)

> "In this paper, we define the term HTE as non-random variation of treatment effects across levels of a covariate (i.e., a patient attribute or a score comprised of multiple attributes), as measured on a selected scale, against a clinical outcome." (p. 3)

> "Importantly, HTE, effect measure modification, and statistical interaction are all 'scale-dependent' concepts—that is, their presence or absence depends on what scale one selects to measure treatment effect." (p. 3)

> "Statistical interactions should not be confused with causal interactions and statistically significant HTE should also not be conflated with clinically-important HTE." (p. 4)

> "We also note that controlling for confounding factors (i.e. those factors that differ between levels of the subgrouping variable) is not necessary for prediction." (p. 4)

## Open Questions
- The document explicitly names the **best estimand for predictive HTE** (and how to handle post-randomization drop-out, non-adherence, treatment switching, loss to follow-up) as a topic that it does not address — a natural seam to develop against the ITT-vs-per-protocol estimand pages.
- **HTE in observational studies** is declared out of scope "except to stress that methods of debiasing treatment comparisons to support HTE are a research priority" — connects to the broader observational-causal-inference thread of the vault.
- The boundary between **risk modeling** and the separately coined **"risk magnification"** (which assumes a constant relative treatment effect and "may be applied without any data") is flagged by the authors as resting on "a strong assumption that should ideally be examined using randomized data" — a candidate pitfall page.
- The Table 4 "Meta-Research Agenda" lists outstanding methodological questions (optimal penalization for effect modeling, optimal benefit-prediction evaluation metrics, sample-size heuristics for predictive HTE, validating/recalibrating effect models without new trials) that could seed method or open-question pages.

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->


