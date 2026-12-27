---
title: "Estimating causal effects of physical activity and sedentary behaviours on the development of type 2 diabetes in at-risk children from childhood to late adolescence: an analysis of the QUALITY cohort"
type: source
tags:
  - MSM
  - IPTW
  - IPCW
  - g-methods
  - time-varying-confounding
  - continuous-exposure
  - covariate-balancing-propensity-score
  - multiple-imputation
  - type-2-diabetes
  - physical-activity
  - sedentary-behaviour
  - children
  - QUALITY
  - cohort
  - observational
created: 2026-10-07
last_updated: 2026-10-18
status: cross-verified
audit_scope: facts-only
audited_on: 2026-10-18
audited_by: CI-wiki-audit-v0.21
cross_model_verified_by: codex(gpt-6)
cross_model_verified_on: 2026-10-18
sources:
  - harnois-leblanc2023estimatingcausaleffects
citation_key: harnois-leblanc2023estimatingcausaleffects
study_design: observational
doi: 10.1016/s2352-4642(22)00278-4
paradigm: Robins
estimand: ATE
drafted_by: claude(claude-opus-5-5)
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-10-18 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1016/s2352-4642(22)00278-4](https://doi.org/10.1016/s2352-4642%2822%2900278-4)

# Estimating causal effects of physical activity and sedentary behaviours on the development of type 2 diabetes in at-risk children from childhood to late adolescence: an analysis of the QUALITY cohort

Harnois-Leblanc S, Sylvestre M-P, Van Hulst A, Barnett TA, Mathieu M-È, Mesidor M, McGrath JJ, Tremblay A, Drapeau V, Paradis G, Henderson M. *Lancet Child & Adolescent Health* 2023;7:37–46 (published online 7 November 2022). Locators are the printed page numbers (pp. 37–46; PDF page = printed page − 36). The journal prints decimals with a middle dot (e.g. 5·6%); numbers outside quotation marks are transcribed here with a decimal point. Appendix 2 (DAG at one time point, assessment of the causal presuppositions, weight diagnostics, missing data) is not in `raw/`; it is cited only where the main text reports its content.

## TL;DR

In the QUALITY cohort of 630 Québec children of western European descent with a parental history of obesity, evaluated at ages 8–10, 10–12 and 15–17 years, the authors estimate average treatment effects (ATEs) of accelerometer-measured moderate-to-vigorous physical activity (MVPA) and sedentary time, and of reported screen time, on OGTT-derived insulin sensitivity (Matsuda-ISI), first- and second-phase insulin secretion, and fasting and 2 h glucose, using longitudinal marginal structural models (LMSMs) with inverse probability of treatment weighting (IPTW, covariate balancing propensity scores for continuous exposures) and inverse probability of censoring weighting (IPCW), for point-in-time and cumulative exposure definitions. With cumulative exposure (multiply imputed data), each additional 10 min/day of MVPA gave 5.6% (95% CI 2.8 to 8.5) higher insulin sensitivity and −3.8% (−7.1 to −0.5) second-phase insulin secretion; each additional hour/day of sedentary time −8.2% (−12.3 to −3.9) and of screen time −6.4% (−10.1 to −2.5) insulin sensitivity, with fasting glucose 0.03 mmol/L (0.003 to 0.05) and 0.02 mmol/L (0.01 to 0.03) higher. The authors conclude that "Using modern causal inference approaches strengthened the evidence of MVPA and sedentary behaviours as key drivers of development of type 2 diabetes in at-risk children and adolescents" (abstract, p. 37).

## Background

Insulin sensitivity and β-cell insulin secretion are the two key elements of youth type 2 diabetes pathophysiology (p. 37; the paper's following account of the hyperbolic relationship and of β-cell exhaustion cites ref 5, p. 37, and ref 6, p. 38). Randomised trials of physical activity in children mostly enrolled children with obesity, "were limited to 12 months of follow-up, and occurred in a controlled setting" (p. 38, ref 9), and trials "spanning from childhood to adolescence would be unfeasible in terms of resources required and are clinically impracticable" (p. 39). Earlier cohort studies had 2–7 years of follow-up and did not account for diet (p. 39, refs 11–14); "traditional regression models do not properly account for time-varying confounding", since confounders "can be affected by previous exposure (eg, adiposity affected by previous physical activity levels) and outcome (eg, children with prediabetes will be encouraged to improve their lifestyle habits)" (p. 39). The authors therefore use LMSMs (ref 15), described as a method that "emulates repeated randomised controlled experiments from observational studies relative to measured confounders, potentiating the estimation of causal effects under explicit assumptions" (p. 39).

## Methods

**Population (p. 39).** QUALITY recruited children aged 8–10 of western European descent with at least one biological parent with obesity (BMI ≥30 kg/m², or waist circumference >102 cm in men or >88 cm in women) through school-based sampling within 75 km of three urban centres; exclusions were type 2 diabetes at entry, medication affecting glucose metabolism, or inability to take part in most measurements. Evaluations at 8–10 (baseline), 10–12 (first follow-up) and 15–17 years (second follow-up).

**Outcomes (p. 39).** A 2 h OGTT (1.75 g glucose/kg, maximum 75 g) after a 12 h fast; continuous fasting and 2 h glucose; insulin sensitivity by the Matsuda-ISI; first-phase insulin secretion as the insulin-to-glucose AUC ratio over the first 30 min, second-phase over 120 min.

**Exposures (pp. 39–40).** MVPA and sedentary time by accelerometry (7 days after the visit; valid if worn ≥10 h/day on 4 days; sedentary 0–100 and MVPA >2296 counts/min). At the second follow-up the accelerometer was worn overnight and a validated algorithm separated sedentary time from sleep. Leisure screen time by interviewer-administered questions (weighted weekday/weekend average); at 15–17 years social media use was added and 29% subtracted for reported media multitasking (15% and 20% in sensitivity analyses).

**Covariates (p. 40).** Body fat percentage by DXA, BMI Z score, Tanner stage, sleep duration, VO2 peak, energy intake and Diet Quality Index-International (24 h recalls at baseline and second follow-up only; baseline values carried forward to the first follow-up, with "An implicit assumption ... that energy intake and diet quality did not change substantially between 8–10 years and 10–12 years", p. 40), household income, parental diabetes, living context and parental BMI.

**Estimand (p. 40).** "We define the average treatment effect as the difference in average outcome levels by increments of 10 min per day for MVPA, and 1 h per day for sedentary time or screen time from 8–10 years to 15–17 years of age" (p. 40). Two definitions: point-in-time, "the effect of the exposure level at a given time t on the outcome variable at time t"; and cumulative, "the effect of the average of the exposure levels up to time t on the outcome variable at time t" (p. 40).

**LMSM with IPTW and IPCW (pp. 40–42).** Stabilised IPTW for each continuous exposure at each cycle by the covariate balancing propensity score method (ref 25): denominator the predicted exposure density given confounders and previous exposure and outcome levels, numerator the marginal exposure density. Confounders: sex and parental diabetes (fixed); age, pubertal stage, body fat percentage, screen time, VO2 peak, sleep duration, energy intake, Diet Quality Index-International and family income (time varying); for the insulin-secretion outcomes, Matsuda-ISI was added via penalised regression splines. IPCW from a logistic (covariate balancing) model of censoring on age, sex, BMI Z score, valid accelerometry, distance to the research centre, family income, parents living together, and parents' age, BMI and physical activity. The LMSM is a GEE regression weighted by the product of treatment and censoring weights (independence working correlation, robust SEs), identity link for glucose and log link for insulin indices (exponentiated coefficients × 100% = percentage change per unit). Example point-in-time model for MVPA and fasting glucose: FG_t = β_0 + β_A,t A_PA,t + ε, weight = sw_PA,t × cw_t (subscripts as in the defining text that follows the equation, p. 41; the printed subscripts are small, and their separator is read here as a comma), where β_A,t is "the average treatment effect" (p. 41). Missing data in children who completed their visit were multiply imputed (amelia II, ten datasets) assuming missing at random, pooled by Rubin's rule. R 4.1.1 (geepack, cbps, amelia).

## Identification

"Causal presuppositions—namely, consistency, exchangeability (ie, absence of confounding), positivity, and temporality—were proposed for the causal interpretation of the average treatment effect in observational studies" (p. 41), with a summary assessment in appendix 2. The DAG (Figure 1, p. 41) encodes: each variable affected by its previous level; physical activity affecting glycaemia at the same time point; glycaemia affecting physical activity at the next time point; confounders affecting physical activity and glycaemia at the same time point; and physical activity affecting later confounders (dashed arrows). Because confounders such as adiposity, other lifestyle habits and fitness "could be influenced by previous physical activity levels and be on the causal pathway between the exposure and outcome", "using traditional multivariable regression models adjusting for confounders affected by previous exposures would underestimate the associations" (p. 40); LMSMs are "a method developed to account for confounders appropriately in such contexts" (p. 40, ref 15). Weight distributions, empirical positivity and covariate balance are reported in appendix 2.

"We considered causal presuppositions and did not identify major threats. However, we cannot confirm whether the presuppositions are truly met, notably for exchangeability, where unknown confounders and residual confounding remain possible even if we accounted for a large number of potential confounders" (p. 45). The DAG sets confounders "at the same timepoint as the exposure instead of the previous timepoint because of the small number of evaluation cycles" (p. 45). Physical activity and sedentary time were measured after the blood sampling; causal interpretation "relies on the assumption that MVPA and sedentary time measurements reflect the usual levels of participants", on which basis reverse causation is argued unlikely because participants "were not informed of their glycaemia until well after the period of accelerometer wear"; "If that assumption does not hold, point-in-time estimates for MVPA and sedentary time should be interpreted as contemporaneous associations" (p. 45).

The paper does not use the term target trial.

## Results

**Population (pp. 42–43; Table 1, Figure 2).** 630 children at baseline (July 2005–December 2008), 564 at the first follow-up (July 2007–March 2011) and 377 at the second (September 2012–May 2016). Baseline mean age 9.6 years (SD 0.9); 287 (46%) girls; 310 (49%) with overweight or obesity; Diet Quality Index-International mean 60.4 (SD 7.3) out of 100; median energy intake 1674 kcal (IQR 1421–1953). Over 7 years MVPA fell by a mean of 24 min/day (SD 26), sedentary time rose by 273 min/day (124) and screen time by 1.7 h/day (2.8). Accelerometry was missing for 95 (15%), 146 (26%) and 53 (14%) participants at the three cycles.

**Table 2, insulin sensitivity and secretion (p. 43; render checked).** ATE (95% CI), percentage change per 10 min/day MVPA or per 1 h/day sedentary or screen time; * = significant at 5% (two-sided) as marked by the table.

| Exposure, definition | Insulin sensitivity, complete case | Insulin sensitivity, multiply imputed | First-phase secretion, complete case | First-phase secretion, multiply imputed | Second-phase secretion, complete case | Second-phase secretion, multiply imputed |
|---|---|---|---|---|---|---|
| MVPA, point-in-time | 4.4% (1.5 to 7.4)* | 3.9% (1.6 to 6.2)* | −1.4% (−4.7 to 2.1) | −0.9% (−3.9 to 2.1) | −0.5% (−5.3 to 4.6) | −1.1% (−4.2 to 2.1) |
| MVPA, cumulative | 5.1% (2.7 to 7.5)* | 5.6% (2.8 to 8.5)* | −2.4% (−6.0 to 1.3) | −3.7% (−7.2 to 0.03) | −2.1% (−6.9 to 2.9) | −3.8% (−7.1 to −0.5)* |
| Sedentary time, point-in-time | −3.4% (−8.0 to 1.3) | −4.2% (−6.9 to −1.3)* | 1.0% (−1.2 to 3.2) | −0.2% (−2.1 to 1.7) | 3.0% (0.7 to 5.3)* | 1.9% (0.1 to 3.7)* |
| Sedentary time, cumulative | −8.5% (−13.2 to −3.5)* | −8.2% (−12.3 to −3.9)* | 5.8% (1.2 to 10.6)* | 2.5% (−1.8 to 7.1) | 8.6% (4.8 to 12.5)* | 5.9% (1.9 to 10.1)* |
| Screen time, point-in-time | −2.1% (−4.8 to 0.7) | −3.4% (−5.6 to −1.0)* | 2.3% (0.4 to 4.3)* | 1.1% (−1.1 to 3.4) | 2.2% (0.2 to 4.2)* | 1.3% (−2.1 to 4.7) |
| Screen time, cumulative | −2.6% (−5.6 to 0.5) | −6.4% (−10.1 to −2.5)* | 2.0% (−0.7 to 4.9) | 6.6% (0.2 to 13.5)* | 2.0% (−1.0 to 5.2) | 7.0% (−0.1 to 14.7) |

The secretion columns are "adjusted for insulin sensitivity".

**Table 3, glucose (p. 43; render checked).** ATE (95% CI), mmol/L.

| Exposure, definition | Fasting, complete case | Fasting, multiply imputed | 2 h, complete case | 2 h, multiply imputed |
|---|---|---|---|---|
| MVPA, point-in-time | 0.002 (−0.02 to 0.02) | −0.005 (−0.02 to 0.01) | −0.05 (−0.11 to 0.02) | −0.04 (−0.09 to 0.01) |
| MVPA, cumulative | 0.004 (−0.01 to 0.02) | 0.01 (−0.02 to 0.03) | −0.05 (−0.11 to −0.001)* | −0.03 (−0.08 to 0.02) |
| Sedentary time, point-in-time | 0.01 (0.001 to 0.03)* | 0.01 (0.001 to 0.03)* | 0.02 (−0.02 to 0.07) | 0.02 (−0.01 to 0.06) |
| Sedentary time, cumulative | 0.04 (0.01 to 0.07)* | 0.03 (0.003 to 0.05)* | 0.05 (−0.03 to 0.12) | 0.04 (−0.03 to 0.11) |
| Screen time, point-in-time | 0.003 (−0.01 to 0.02) | 0.005 (−0.01 to 0.02) | −0.02 (−0.07 to 0.03) | −0.02 (−0.07 to 0.03) |
| Screen time, cumulative | 0.01 (−0.003 to 0.03) | 0.02 (0.01 to 0.03)* | −0.01 (−0.08 to 0.06) | −0.01 (−0.06 to 0.05) |

**Text (p. 43).** The headline estimates are the multiply imputed cumulative-exposure results. "Overall, MVPA seemed to be beneficial, and sedentary time and screen time deleterious, to insulin sensitivity and insulin secretory requirements" (p. 43). "The magnitude of average treatment effects suggested a greater effect of cumulative exposures compared with point-in-time exposures" (p. 43) (e.g. MVPA on insulin sensitivity 5.6% vs 3.9%). Sensitivity analyses (multitasking adjustments of −15% and −20%, BMI Z score instead of body fat, parental BMI instead of parental diabetes) "did not modify conclusions (data not shown in full)" (p. 43); complete-case cumulative estimates for insulin sensitivity ranged from 4.8% (2.0 to 7.6) to 5.1% (2.7 to 7.5) per 10 min MVPA, −8.5% (−13.2 to −3.5) to −10.9% (−14.6 to −6.9) per hour of sedentary time, and −2.6% (−5.1 to −0.1) to −4.1% (−6.8 to −1.3) per hour of screen time.

**Discussion (pp. 44–45).** Sedentary and screen time "were associated with higher fasting glycaemia. In both cases, average treatment effects did not appear clinically meaningful" (p. 44). MVPA was associated with lower insulin secretory requirements "independently of cardiorespiratory fitness" (p. 44), and its estimated effect was greater on second-phase than first-phase secretion.

## Figures

### Figure 1 (page 5)
![Figure 1](../source-figures/harnois-leblanc-2023-physical-activity-sedentary-t2d-quality/raw/fig-02-page-5.png)

*Figure 1: Directed acyclic graph on the longitudinal relationship between physical activity and glycaemia, illustrating time-varying relations between variables. The figure shows the longitudinal association between physical activity and glycaemia from age 8–10 years to 15–17 years. We assume a similar directed acyclic graph for the other exposure–outcome model combinations. Source: Harnois-Leblanc, Sylvestre, Van Hulst, Barnett, Mathieu, Mesidor, McGrath, Tremblay, Drapeau, Paradis & Henderson (2023), Lancet Child & Adolescent Health 7:37–46, doi:10.1016/S2352-4642(22)00278-4, p. 41.*

*Figure from Harnois-Leblanc et al. (2023), [original source](https://doi.org/10.1016/s2352-4642%2822%2900278-4). © its authors or publisher; not covered by this repository's licence.*

### Figure 2 (page 6)
![Figure 2](../source-figures/harnois-leblanc-2023-physical-activity-sedentary-t2d-quality/raw/fig-03-page-6.png)

*Figure 2: Trajectories of MVPA (A), sedentary time (B), and screen time (C) from baseline (age 8–10 years) to second follow-up (age 15–17 years). Data points indicate means and error bars indicate SDs. MPVA=moderate-to-vigorous physical activity. Source: Harnois-Leblanc, Sylvestre, Van Hulst, Barnett, Mathieu, Mesidor, McGrath, Tremblay, Drapeau, Paradis & Henderson (2023), Lancet Child & Adolescent Health 7:37–46, doi:10.1016/S2352-4642(22)00278-4, p. 42.*

*Figure from Harnois-Leblanc et al. (2023), [original source](https://doi.org/10.1016/s2352-4642%2822%2900278-4). © its authors or publisher; not covered by this repository's licence.*

<!-- Page numbering: the heading's "(page N)" is the manifest page_no, i.e. the PDF page index; captions and body locators use the printed page (printed = PDF index + 36). Docling ground truth (raw/) holds 3 crops: fig-01 (page 1) is the journal's access/CrossMark icons, publisher furniture with no caption, excluded here; fig-02 is Figure 1 and fig-03 is Figure 2 (both Tier-1 captions). Figure 1's caption here is its first two sentences plus the title, from the PDF text layer (the manifest caption joins "graph" and "on" and stops at the title); the full caption continues with the arrow-by-arrow description summarised in ## Identification. Figure 2's caption is transcribed as printed, including "MPVA". Figure 2 plotted values were not transcribed. Tables 2-3 checked against the PDF p. 7 render (the text layer is column-scrambled); Table 1 values only as the text states them. Figure-label inventory: 2 article figure labels (Figures 1-2) and 3 table labels; 2 article figures extracted, no shortfall. -->

## Limitations

As stated by the authors (pp. 44–45):

- "Although we used IPCW, high attrition in the last evaluation cycle (40%) remains an important limitation of the study" (p. 45).
- Accelerometry cannot distinguish activity types; only MVPA was examined, so the findings "do not necessarily extend to the effect of light-intensity activities" (p. 45); light-intensity activity was not adjusted for (multicollinearity), and because it correlates with sedentary time (r = −0.53 to −0.75), the sedentary-time estimate "could be capturing in part the effect of increasing light-intensity physical activity" (p. 45).
- Exchangeability cannot be confirmed; confounders are set at the same time point as the exposure.
- Point-in-time estimates relate exposure and outcome at the same time point, and physical activity and sedentary time were measured after blood sampling; causal interpretation "relies on the assumption that MVPA and sedentary time measurements reflect the usual levels of participants" (p. 45).
- Multiple imputation assumes data missing at random, which "cannot be verified" (p. 45).

Source-internal differences and wording, recorded as printed: the abstract and Results describe the cumulative screen-time estimate for second-phase insulin secretion, 7.0% (−0.1 to 14.7), as "increased second-phase insulin secretion", while Table 2 does not mark it significant and its CI includes 0; the abstract and Results headline values are the multiply imputed column without saying so (the Results cite Table 2, which has both); Figure 2's caption abbreviates MVPA as "MPVA"; the paper speaks of "average treatment effects" throughout, while the Discussion also uses "were associated with" and "linked to" for the same estimates.

## Connections

- [ip-weighting](../methods/ip-weighting.md) (uses) / [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md): IPTW and IPCW for marginal structural models (ref 15, Robins, Hernán and Brumback 2000).
- [g-methods](../methods/g-methods.md) / [src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments](src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments.md): MSMs for time-varying exposures with treatment-confounder feedback.
- [treatment-confounder-feedback](../concepts/treatment-confounder-feedback.md): confounders such as adiposity affected by previous physical activity, and glycaemia affecting later physical activity (Figure 1).
- [src-danaei-2013-hypothetical-midlife-interventions-type-2-diabetes](src-danaei-2013-hypothetical-midlife-interventions-type-2-diabetes.md): lifestyle and type 2 diabetes with a g-method (parametric g-formula) in adult women; not cited by this paper.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes): "exchangeability (ie, absence of confounding)".
- [positivity](../assumptions/positivity.md) (assumes): empirical positivity assessed in appendix 2.
- [consistency](../assumptions/consistency.md) (assumes): listed among the causal presuppositions.
- [dag](../concepts/dag.md): Figure 1.

## Common confusions

- **ATE for a continuous exposure**: the "average treatment effect" here is the MSM coefficient, a difference in mean outcome (or percentage change on the log scale) per 10 min/day or 1 h/day increment.
- **Point-in-time vs cumulative exposure**: the first relates exposure at time t to the outcome at t; the second the average exposure up to t; cumulative estimates were generally larger.
- **IPTW vs IPCW**: treatment weights address confounding, censoring weights informative attrition; the LMSM uses their product.
- **Multiple imputation vs IPCW**: IPCW handles children lost to follow-up, while imputation handles missing items among children who attended their visit.

## Quotes

> We estimated average treatment effects of MVPA, sedentary time, and screen time on markers of type 2 diabetes using longitudinal marginal structural models with time-varying exposures, outcomes, and confounders from the ages of 8–10 to 15–17 years and inverse probability of treatment and censoring weighting. (Abstract, p. 37)

> Yet traditional regression models do not properly account for time-varying confounding that affects associations between lifestyle habits and the development of type 2 diabetes in the longitudinal setting. (p. 39)

> This method emulates repeated randomised controlled experiments from observational studies relative to measured confounders, potentiating the estimation of causal effects under explicit assumptions. (p. 39)

> We considered causal presuppositions and did not identify major threats. However, we cannot confirm whether the presuppositions are truly met, notably for exchangeability, where unknown confounders and residual confounding remain possible even if we accounted for a large number of potential confounders. (p. 45)

## Open Questions

- With confounders measured at the same time point as the exposure, can adiposity at time t be both a confounder and a mediator of exposure at t, as the DAG's dashed arrows suggest for the next time point?
- How sensitive is the cumulative sedentary-time estimate to the change in accelerometer protocol (overnight wear and sleep algorithm) at 15–17 years?
- Why do complete-case and imputed results diverge for cumulative screen time on insulin sensitivity (−2.6% vs −6.4%)?

## Personal Notes

<!-- User's reflection zone. AI does not read or write this section (Convention 7). -->

<!--
## __ingest_review

Tier 1 light review (2026-10-07, drafted_by claude(claude-opus-5-5), ingest-only session):

1. Source-grounding: yes. Claims cite printed pages, Tables 2-3 and Figures 1-2; appendix content only as the text reports it; sources: holds the one citation_key.
2. Out-of-source: yes. Connections not cited by the paper are labelled (Danaei 2013); ref 15 named; method and concept links reflect the paper's own method and DAG.
3. Term-drift: yes. Checked against "Conditional exchangeability vs No unmeasured confounding" (the paper writes "exchangeability (ie, absence of confounding)"; kept as printed), "Confounding vs Selection bias" (IPTW vs IPCW), "Estimand vs Estimator vs Estimate" (ATE defined as a per-increment difference; MSM coefficient as estimator), "Conditional vs Marginal effect measure". "Causal presuppositions" kept as the paper's term.
4. Common confusions: yes. Section present; row citations not required on source pages (v2.23).
5. Quantitative fidelity: yes. Abstract and text numbers checked against pdftotext -enc UTF-8 output (middle dot normalised to decimal point outside quotations); Tables 2-3 checked against the PDF p. 7 render. Wording differences recorded as printed in ## Limitations.
6. Negation & qualification fidelity: yes. Kept: "did not identify major threats", "cannot confirm", "remain possible", "did not appear clinically meaningful", "do not necessarily extend", "cannot be verified", "did not modify conclusions (data not shown in full)", "unlikely", "should be interpreted as contemporaneous associations".
7. Causal vs associational language: yes. The paper's "average treatment effects", "causal effects" and "were associated with" kept where each is used; the screen-time "increased" wording recorded as printed with the table's CI.
8. Cross-page conflict: no conflict with an existing canonical page; no ## Knowledge Conflict block.

Frontmatter (mantra):
- study_design observational: longitudinal cohort analysed with LMSMs; no target trial wording (0 hits); the paper calls the method one that "emulates repeated randomised controlled experiments", without a target trial protocol, so TTE is a weak alternative.
- paradigm Robins: marginal structural models with IPTW/IPCW (ref 15 Robins, Hernán and Brumback 2000) for time-varying confounding; the paper also uses a DAG (Figure 1), so hybrid is the alternative.
- estimand ATE: named by the paper and defined as the difference in average outcome per exposure increment (p. 40); it is a dose-response MSM parameter for a continuous exposure rather than a binary-treatment ATE, recorded in ## Common confusions; the audit may judge whether the enum value fits.
-->
