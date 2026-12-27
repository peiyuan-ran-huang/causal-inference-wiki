---
title: "Counterfactual Prediction Is Not Only for Causal Inference"
type: source
tags:
  - counterfactual-prediction
  - prediction
  - causal-inference
  - target-trial
  - IPW
  - g-formula
  - transportability
created: 2026-06-07
last_updated: 2026-07-02
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-09
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources:
  - dickerman2020counterfactualpredictionnot
citation_key: dickerman2020counterfactualpredictionnot
study_design: commentary
doi: 10.1007/s10654-020-00659-8
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-07-02, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1007/s10654-020-00659-8](https://doi.org/10.1007/s10654-020-00659-8)

# Counterfactual Prediction Is Not Only for Causal Inference

## TL;DR
Dickerman & Hernán (2020) argue that counterfactual prediction is not limited to causal inference (contrasting two or more interventions) but also serves a distinct purpose: predicting outcomes under a single hypothetical intervention to produce predictions transportable across settings with different treatment patterns. Valid counterfactual prediction requires the same data, methods, and assumptions as causal inference, framed as a one-arm target trial.

## Background
Clinical researchers generate and analyze health data for three classes of tasks: description, prediction, and counterfactual prediction (per Hernán, Hsu & Healy 2019). Causal inference is a common goal of counterfactual prediction, involving comparison of outcome distributions under two or more hypothetical interventions. Van Geloven and colleagues (2020) in the same issue of the *European Journal of Epidemiology* highlight the difference between (factual) prediction and counterfactual prediction, and this commentary highlights that counterfactual prediction also encompasses prediction under a single hypothetical intervention, where the primary goal is not decision-making between interventions but mapping inputs to outputs in hypothetical scenarios that differ from the observed world. Schulam & Saria (2017) and Sperrin et al. (2018) are cited as prior work making a similar distinction.

## Methods
This is a commentary (3-page editorial). Its argumentative structure proceeds as follows:

1. **Taxonomy**: distinguishes three data-analysis tasks (description, prediction, counterfactual prediction) and positions causal inference as one application of counterfactual prediction, not the only one.
2. **Motivating example**: uses heart-failure prognosis to show how a prediction algorithm trained in a setting where heart transplants are widely available can fail when deployed in a setting with limited access, because post-baseline treatment (heart transplant) allocated based on disease severity reverses predictor-outcome associations across settings.
3. **Estimand classification**: proposes that any estimand whose definition includes a "what if" question is a counterfactual estimand, and any estimand without a "what if" question is a factual estimand. All counterfactual estimands can be defined in terms of a (hypothetical) one-arm target trial.
4. **When counterfactual prediction is needed**: effective treatments exist and differ across settings; treatment is allocated based on a risk factor for the outcome; treatment patterns may change over time ("victims of their own success").
5. **Requirements and trade-offs**: counterfactual prediction requires the same data, methods, and assumptions as causal inference (including sequential exchangeability), making it riskier than factual prediction but more transportable.

## Identification
The paper discusses the following identifying assumptions in the context of counterfactual prediction (not as formal derivations, but as requirements):

- **Sequential exchangeability**: "the validity of the estimates will depend on unverifiable assumptions such as sequential exchangeability of the treated and the untreated given the measured confounders" (p. 616). This is named as required for valid counterfactual prediction via IPW or the g-formula.
- **No unverifiable assumptions for factual prediction**: the paper contrasts that factual prediction requires only high-quality data on eligibility criteria, baseline predictors, and outcome(s) over follow-up, and no unverifiable assumptions, whereas counterfactual prediction necessarily involves unverifiable conditions.

The paper does not provide formal identification proofs; these are cited as established requirements from the causal inference literature.

## Results
This is a commentary with no empirical results. The key normative claims are:

- **Counterfactual prediction serves prediction goals, not only causal inference**: "But counterfactual prediction can also be used to predict the outcome distribution under a single hypothetical intervention. Then the primary goal is not to make decisions between different interventions, but simply to map the inputs to the outputs in hypothetical (counter to the fact) scenarios that differ from the observed world" (p. 615).
- **Estimand classification**: "Any estimand whose definition includes a 'what if' question is a counterfactual estimand for counterfactual prediction. Analogously, any estimand whose definition does not include a 'what if' question [...] is a factual estimand for factual prediction" (p. 615). The estimand for a prediction task is defined in terms of observed variables, whereas the estimand for a counterfactual prediction task necessarily involves counterfactual (or potential) outcomes.
- **All counterfactual estimands can be framed as one-arm target trials**: "All estimands for counterfactual prediction are based on hypothetical interventions or treatment policies, and can therefore be defined in terms of a (hypothetical) target trial with a single arm" (p. 615).
- **Transportability advantage**: factual prediction is only relevant when treatment patterns are effectively constant across settings. When effective treatments exist and are differentially distributed, counterfactual prediction is needed for transportability but comes at the cost of relying on unverifiable assumptions.
- **"Victims of their own success"**: prediction models deployed in clinical practice identify high-risk individuals, which often prompts action to reduce that risk, thereby disrupting predictor-outcome associations and degrading model performance (prediction models become "victims of their own success"); a model for counterfactual risks provides a natural solution, as its performance may be robust over time even when model deployment influences behaviors that affect risk.
- **Heart-failure example**: an algorithm developed where heart transplants are widely available determines that severe disease is associated with lower risk of death; deployed in a setting with limited transplant access, it fails because severe disease is then associated with higher risk of death. This reversal occurs because treatment (heart transplant) is allocated based on disease severity (a risk factor for the outcome).
- **Pneumonia-asthma-ICU example**: Caruana et al. found that policies that admitted individuals who presented to the hospital with pneumonia and had a history of asthma directly to the intensive care unit resulted in an unexpected inverse association between asthma and death (ref [8] in source).
- **Time-fixed vs time-varying treatments**: treatment-pattern reversal may be problematic not only for time-fixed treatments, when treatment is allocated at baseline based on baseline prognostic factors, but also for time-varying treatments, when treatment is allocated over follow-up based on prognostic factors that evolve over time.
- **Risk trade-off**: "why not always do counterfactual prediction? Because it is riskier than factual prediction" (p. 616) -- counterfactual prediction allows deployment across settings with different treatment patterns "but only if we are willing to make assumptions whose validity cannot be verified" (p. 616).
- **Data requirements for counterfactual prediction**: high-quality data on eligibility criteria, baseline predictors, outcome of interest, treatment, and confounders throughout the entire follow-up period; IPW or the g-formula can then be applied to the data to generate predictions had everyone received a certain treatment policy.
- **Data requirements for factual prediction**: only high-quality data on eligibility criteria, baseline predictors, and outcome(s) over follow-up, and no unverifiable assumptions.
- **Validation asymmetry**: for factual prediction, data can evaluate prediction accuracy (e.g., training/validation split); for counterfactual prediction, accuracy cannot be evaluated from the data because predictions depend on unverifiable assumptions.

<!-- no figures extracted; this source is text-only or figure-extract was skipped -->
## Limitations
The authors do not state explicit limitations (the paper is a 3-page commentary). Implicit limitations include:

- The commentary does not provide formal identification results or estimation procedures; it references these from the broader causal inference literature.
- The heart-failure example is illustrative and stylized, not based on empirical data analysis.
- The relationship between the authors' counterfactual/factual estimand classification and the ICH E9(R1) addendum's estimand framework (which van Geloven et al. use) is noted as potentially unclear: "This simple classification is not always clear in the addendum to the ICH E9 guideline" (p. 616).

## Connections
- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) — the target trial framework is invoked to define all counterfactual estimands as one-arm target trials.
- [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) (uses) — IPW named as a method for generating counterfactual predictions.
- [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md) (uses) — g-formula named as a method for generating counterfactual predictions.
- [src-hernan-2020-what-if-ch3-observational-studies](src-hernan-2020-what-if-ch3-observational-studies.md) (depends-on) — sequential exchangeability as the identifying assumption for valid counterfactual prediction.
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) — the heart-failure example illustrates how post-baseline treatment allocated based on disease severity reverses predictor-outcome associations across settings.
- counterfactual-prediction — the core concept this commentary defines (forward-ref).
- transportability — the practical motivation for counterfactual prediction (forward-ref).
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — sequential exchangeability named as required for valid counterfactual prediction.

## Common confusions
- **Estimand vs Estimator vs Estimate** (Disambiguation Dictionary) — the paper distinguishes factual estimands (defined in terms of observed variables) from counterfactual estimands (defined in terms of potential outcomes and "what if" questions). This classification operates at the estimand level; conflating estimand with estimator or estimate would obscure the distinction between factual and counterfactual prediction tasks.
- **Identification vs Estimation** (Disambiguation Dictionary) — the paper's central claim rests on the distinction: counterfactual prediction requires identification (under unverifiable assumptions such as sequential exchangeability) whereas factual prediction bypasses identification entirely, needing only observed-data relationships. The validation asymmetry (factual predictions can be evaluated from data; counterfactual predictions cannot) is a direct consequence of this distinction.

## Quotes
> "But counterfactual prediction can also be used to predict the outcome distribution under a single hypothetical intervention. Then the primary goal is not to make decisions between different interventions, but simply to map the inputs to the outputs in hypothetical (counter to the fact) scenarios that differ from the observed world." (p. 615)

> "All estimands for counterfactual prediction are based on hypothetical interventions or treatment policies, and can therefore be defined in terms of a (hypothetical) target trial with a single arm." (p. 615)

> "The question is then, why not always do counterfactual prediction? Because it is riskier than factual prediction." (p. 616)

> "When doing counterfactual prediction, one cannot use the data to evaluate the accuracy of the predictions, precisely because they depend on unverifiable assumptions." (p. 616)

## Open Questions
- How does the factual-vs-counterfactual estimand classification relate to the ICH E9(R1) addendum's estimand framework? The authors note the distinction "is not always clear" in the addendum.
- What are the practical criteria for deciding when treatment-pattern variation is large enough to warrant counterfactual prediction over factual prediction (the "only weakly effective or only a small proportion of individuals is treated" threshold)?
- How does the "victims of their own success" phenomenon interact with model recalibration approaches -- can recalibration recover factual prediction performance, or does it fundamentally require counterfactual framing?

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

<details>
<summary>Maintenance history</summary>

- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 9 fixes applied: DK-D6-01/02 accent on Hernán (TL;DR + Background); DK-D3-01 restored "(hypothetical)" qualifier; DK-D3-03 restored counterfactual subjunctive "had everyone received"; DK-D3-04 "outcome(s)" + "and no" (Results factual-prediction bullet); DK-D2-01/02 restored omitted opening words in two block quotes; NEW-1 restored "outcome(s) over follow-up, and no" (Identification section); NEW-2 restored "But" in embedded Results quote. 2 cosmetic fixes skipped as no-change-needed (DK-D3-02 item-4 split, DK-D8-01 title case). status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-21 — [hardening-sweep] (full-80 batch3, audit-only — status stays ai-verified): clean. 3 blind finders returned 0 candidates; main-agent ch7-lesson spot-check found 0 multi-year citations and no section cross-ref anomaly (3-page commentary). Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch3.md`.
<!--
Tier 1 light review (2026-06-07):
Q1 source-grounding: yes — all claims trace to the 3-page commentary text.
Q2 out-of-source (no LLM filler): no — post-audit correction: "collider-like structure" gloss in ## Connections and Dahabreh & Bibbins-Domingo (2024) connection were out-of-source; both removed.
Q3 term-drift vs Disambiguation Dictionary: yes — terminology (counterfactual prediction, estimand, sequential exchangeability, g-formula, IPW, target trial) consistent with dictionary entries.
Q4 common-confusions cited: yes — two Disambiguation Dictionary rows cited (Estimand vs Estimator vs Estimate; Identification vs Estimation), both directly relevant.
Q5 quantitative fidelity (verbatim numbers): yes — no quantitative results in this commentary; the paper contains no empirical numbers to transcribe. NIH grant numbers (K99 CA248335, R37 AI102634) faithfully omitted as non-analytic.
Q6 negation/qualification fidelity: yes — key qualifications preserved ("not only", "riskier than", "cannot use the data to evaluate", "only if we are willing to make assumptions whose validity cannot be verified").
Q7 causal-vs-associational language preserved: yes — the paper's own causal language ("counterfactual prediction", "hypothetical intervention", "causal inference") preserved; associational language ("associated with a lower risk of death", "associated with a higher risk of death") in the heart-failure example preserved without upgrade.
Q8 cross-page conflict with a canonical page: no — no contradictions with existing canonical pages detected.
-->

</details>
