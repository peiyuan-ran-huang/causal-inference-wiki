---
title: "Reflection on modern methods: trial emulation in the presence of immortal-time bias. Assessing the benefit of major surgery for elderly lung cancer patients using observational data"
type: source
tags:
  - TTE
  - IPCW
  - CCW
  - immortal-time-bias
  - per-protocol
  - target-trial-emulation
  - observational
  - lung-cancer
  - NSCLC
  - survival-analysis
  - RMST
  - cloning
  - elderly
created: 2026-07-19
last_updated: 2026-12-26
status: cross-verified
sources:
  - maringe2020reflectionmodernmethods
citation_key: maringe2020reflectionmodernmethods
study_design: TTE
paradigm: Robins
estimand: per-protocol
doi: 10.1093/ije/dyaa057
pmid: 32386426
audit_scope: facts-only
audited_on: 2026-07-19
audited_by: CI-wiki-audit-v0.1
cross_model_verified_by: codex(gpt-6.1-sol)
cross_model_verified_on: 2026-11-17
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-11-17 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-26, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1093/ije/dyaa057](https://doi.org/10.1093/ije/dyaa057) · [PubMed 32386426](https://pubmed.ncbi.nlm.nih.gov/32386426/)

# Reflection on modern methods: trial emulation in the presence of immortal-time bias

## TL;DR

An *International Journal of Epidemiology* "Reflection on modern methods" (Education Corner) step-by-step tutorial for emulating a target trial from observational data **when immortal-time bias is a concern**, using Hernán's patient-**cloning** strategy with **inverse-probability-of-censoring weighting (IPCW)**. It is illustrated by estimating the per-protocol effect of surgery within 6 months of diagnosis on 1-year survival among 70–89-year-old patients with early-stage non-small-cell lung cancer (NSCLC). A naïve Kaplan–Meier analysis severely overestimated the benefit of surgery (22.4% difference in 1-year survival); an unweighted analysis of the cloned data that ignored informative censoring gave 17.3%; and the IPCW-weighted analysis gave a smaller but still positive benefit (11.4%). The paper ships R and Stata code plus a toy dataset for an easier implementation of the method.

## Background

Randomised controlled trials (RCTs) are the gold standard for evaluating an intervention's efficacy but often have limited external validity: older or comorbid patients are frequently ineligible, so randomised evidence in these groups is scarce (the paper notes the median age at NSCLC diagnosis in England is 73.5 years, yet more than half of patients in randomised trials were diagnosed under age 60). Observational data can fill this gap but pose several challenges, among them:

1. **Confounding** from the absence of randomisation — clinicians adapt treatment to patient characteristics, so treatment groups are likely to differ on them; if these unbalanced measured characteristics are also prognostic for the outcome, not accounting for them leads to confounding bias.
2. **Immortal-time bias** — often overlooked in practice. Non-pharmacological treatments such as surgery are unlikely to be received on the day of diagnosis, and treatment is more likely to be received among patients with longer survival (surgery is observed only for patients who survived up to the planned surgery date). This artificially inflates the apparent benefit of surgery when the control and treatment groups are defined at time zero while using the surgery status observed later in time. Immortal-time bias usually arises when the start of follow-up and treatment initiation do not coincide.

Traditionally both issues were addressed with multivariable regression modelling treatment as a **time-updated covariate** (a *conditional* effect). Maringe et al. instead build on the emulated-trial **cloning** strategy proposed by Hernán (their refs 9 and 10) for estimating *marginal* effects: two exact copies (clones) of each patient are created, one allocated to each arm, so the arms are identical at baseline; a clone is then censored when the treatment actually received is no longer compatible with its arm's strategy. This usually induces **informative censoring** (selection bias over time), which is addressed with inverse-probability-of-censoring weights (Robins et al.'s marginal-structural-model machinery, their ref 11). The authors' motivation is that implementation details were scarce: the two founding papers had been cited over 160 times, yet to their knowledge only two articles had reported use of the cloning approach.

## Methods

The emulated-trial workflow has **five steps**: (i) specify the target trial and inclusion criteria (design stage); (ii) cloning; (iii) define censoring and survival times per clone; (iv) estimate the censoring weights (steps (ii)–(iv) are the practical implementation of the design); and (v) estimate the causal contrast (statistical analysis). Non-parametric bootstrap is applied over steps (ii)–(v).

**Target-trial protocol (Maringe's illustrative design mapped onto the canonical Hernán–Robins target-trial protocol components; the paper itself frames its own workflow as the five steps above, not as a seven-part protocol):**

- **Eligibility criteria** — stage I or II NSCLC diagnosis, aged 70–89 years at diagnosis, good performance status (levels 0–2), and Charlson's comorbidity index below 2; eligibility assessed at diagnosis. Data came from the National Cancer Registry in England linked to secondary-care administrative records. (71 patients with a surgery recorded prior to diagnosis were excluded.)
- **Treatment strategies** — (a) surgery within 6 months of diagnosis, versus (b) no surgery within 6 months. The 6-month window is a **grace period** during which treatment initiation can occur; it is chosen to reflect clinical practice and is needed to avoid ill-defined interventions.
- **Assignment procedure** — emulated by **cloning**: at baseline (T0 = diagnosis) all patients were assumed equally likely to be offered surgery or not, so each patient was cloned into *both* arms, doubling the dataset. The arms are therefore identical with respect to demographics and clinical characteristics at diagnosis, which removes confounding **at baseline only**.
- **Follow-up period** — starts at T0 = diagnosis. In each arm a clone's follow-up is censored when its treatment is no longer compatible with the arm's strategy (an "artificial" censoring introduced by design): patients who received surgery within 6 months are censored at their time of surgery in the *no-surgery* (control) arm; patients who did not receive surgery within 6 months are censored at 6 months in the *treated* arm.
- **Outcome** — all-cause death within one year following diagnosis (primary). The paper reports both 1-year survival probability and 1-year restricted mean survival time (RMST).
- **Causal contrast (estimand)** — the **per-protocol** effect. Because observational data carry no information on *planned* treatment, the targeted contrast is per-protocol rather than intention-to-treat. It is quantified as the between-arm difference in (i) 1-year survival probability and (ii) RMST over a 1-year window.
- **Analysis plan** — after cloning and defining censoring/survival times, estimate IPCW weights, then fit a **weighted non-parametric Kaplan–Meier** estimator in each arm. The weight models are arm-specific: a multivariable Cox model for the control arm (time-varying weights, since deviation — receiving surgery — can occur at any time in the grace period) and a multivariable logistic regression for the surgery arm (time-fixed weights, since patients can deviate only at the single 6-month point). Weights are the inverse of the predicted individual probabilities of remaining uncensored at each event time; a worked toy calculation for three control-arm patients (A, G, K) is given in the paper's Table 1 (reproduced below). 95% confidence intervals for the differences were obtained by **non-parametric bootstrap with 1000 replicates** over steps (ii)–(v), because model-based standard errors are underestimated by the artificial increase in the number of events. All analyses were run in Stata version 15 and R version 3.5. The authors explicitly **advise against** using a simple Cox proportional-hazards model here: the proportional-hazards assumption is violated by the cloning design, and hazard ratios are not recommended for causal inference.

The grace-period endpoint (6 months) is rendered inconsistently in the source itself — the Figure 2 caption calls it "180 days, 6 months", while the Table 1 footnote calls it "182: end of grace period (∼6 months)" and the Figure 2 data column shows the value 182. Both denote the same 6-month boundary; the values below are quoted as they appear in each specific artifact.

**Table 1 — toy example for the computation of weights in the control arm (patients A, G and K from Figure 2); numeric grid reproduced verbatim, footnote condensed:**

| Patient ID | Arm | T-start | T-stop | Surgery | T-surgery | δ | δ_w | Weight |
|---|---|---|---|---|---|---|---|---|
| K | Control | 0 | 40 | 0 |  | 1 | 0 | 1.00 |
| A | Control | 0 | 40 | 1 | 61 | 0 | 0 | 1.00 |
| A | Control | 40 | 61 | 1 | 61 | 0 | 1 | 1.00 |
| G | Control | 0 | 40 | 0 |  | 0 | 0 | 1.23 |
| G | Control | 40 | 61 | 0 |  | 0 | 0 | 1.35 |
| G | Control | 61 | 182 | 0 |  | 0 | 0 | 1.52 |

*Data are split at each time of event (surgery and death). δ and δ_w are the event status for the analysis and weight models, respectively. 40 = time of death of patient K; 61 = time of treatment of patient A; 182 = end of grace period (∼6 months).*

For comparison the authors also fit a **multivariable Cox model with a time-updated treatment indicator** (predicting survival for the whole cohort as if all had, versus had not, been treated at time zero — a marginal estimate); they note this and delayed-entry models target a *different* estimand (effect of treatment once treated, from the time it is performed) than the emulated trial (which counts the waiting time to treatment as part of the intervention).

## Identification

When using IPCW to correct for the informative censoring introduced by cloning, the paper states that **four assumptions** are required to obtain an unbiased estimate of the causal effect of surgery:

- **(a) No unmeasured confounders** — all covariates associated with *both* treatment assignment and deviation from the protocol are measured.
- **(b) Correct model specification** — the Cox models used to derive the weights are correctly specified (e.g., functional forms for continuous variables, interactions included as necessary, proportional-hazards assumption met).
- **(c) Positivity** — the probability of deviating from the protocol is non-zero at all follow-up times of the grace period and for each patient (so worded on p. 1724; by the paper's own account, artificial censoring in the surgery arm can occur only at 6 months, p. 1722).
- **(d) Consistency** — the observed survival outcome under a treatment strategy is identical to what would have been observed had the patient been assigned to that strategy (the potential outcome).

In the Discussion the authors add that, before causally interpreting the results, it is important to assess the plausibility of these assumptions: positivity usually holds if the inclusion criteria are defined appropriately (they restricted to older NSCLC patients still potentially eligible for surgery, so they believe every included patient had a non-null probability of either receiving surgery or not); consistency requires a well-defined treatment (surgical procedures for NSCLC are usually well standardised); and exchangeability holds at baseline by construction (cloning makes the two arms identical), but **over time the informative censoring introduces confounding**, which can be addressed with censoring weights only if all the confounders are measured — difficult to assess in practice (they note unmeasured factors such as social support and postoperative care may confound the surgery–survival relationship).

## Results

**Patient characteristics.** Selection criteria led to 2309 included patients (after excluding 71 with surgery recorded before diagnosis). Before cloning, defined by observed exposure:

- **1241 patients received surgery within 6 months**; 144 of them (11.6%, representing 123.2 per 1000 person-years) died within a year, with a median survival time of 185 days (IQR 97–283 days).
- **1068 patients did not receive surgery**; 362 of them (33.9%, representing 402.5 per 1000 person-years) died within a year, with a median survival time of 205 days (IQR 122–283 days).

All variables except sex were unbalanced between treatment groups (standardized differences larger than 10%), suggesting confounding at baseline: patients without a surgery record tended to be older and more often diagnosed as an emergency, at stage II, with higher comorbidity index and lower performance status. The median delay to surgery was 29 days (range 0–176 days), and 6.7% (n = 156) of patients, for whom the clinical intention to surgery was unknown, died within 6 months of diagnosis (percentage as printed, pp. 1721 and 1727; the paper does not name its denominator, and 156 of the 2309 included patients would be 6.8%, this page's computation). The Discussion describes the 156 as deaths during the grace period and before receiving surgery (pp. 1727-1728). All 2309 patients were cloned, giving a cloned cohort of N = 4,618 (legend of Figure 3, p. 1725). After weighting, the weighted standardized differences were all within 10% (good balance at 6 months).

**Primary analysis — Table 2 (1-year survival estimates and RMST at 1 year, with 95% CIs; CIs from 1000 bootstrap replicates), values reproduced verbatim:**

| Method | Arm | 1-year survival % (95% CI) | RMST days (95% CI) |
|---|---|---|---|
| **Original cohort — Kaplan–Meier** | Treated: Yes | 88.4 (86.0–90.6) | 340 (320–343) |
|  | Treated: No | 66.0 (62.1–69.7) | 307 (290–312) |
|  | **Difference ᵇ** | **22.4 (18.1–26.9)** | **33 (14–48)** |
| **Time-updated Cox model** | Treated: Yes | 84.7 (82.2–87.1) | 337 (332–342) |
|  | Treated: No | 73.8 (71.3–76.6) | 318 (313–323) |
|  | **Difference ᵈ** | **10.9 (6.6–14.7)** | **19 (12–26)** |
| **Emulated cohort — Kaplan–Meier** (unweighted) | Surgery arm | 84.5 (83.0–86.3) | 333 (329–336) |
|  | No surgery arm | 67.2 (64.4–69.7) | 312 (307–318) |
|  | **Difference ᶜ** | **17.3 (14.6–20.1)** | **21 (17–25)** |
| **Weighted Kaplan–Meier** | Surgery arm | 82.6 (80.4–84.8) | 331 (327–335) |
|  | No surgery arm | 71.2 (67.9–74.5) | 318 (312–325) |
|  | **Difference ᵈ** | **11.4 (7.9–15.3)** | **13 (8–20)** |

Table 2 footnotes: ᵃ the 95% CI were calculated using 1000 bootstrap replicates; ᵇ these differences are prone to both confounding and immortal-time biases; ᶜ these differences are prone to informative censoring; ᵈ these differences account for all types of biases, under the assumptions detailed in method.

Narrative summary of the four estimates:

- **Naïve Kaplan–Meier (original, non-cloned cohort):** 1-year survival 88.4% (treated) vs 66.0% (untreated), a difference of **22.4%** (95% CI 18.1–26.9%) and of **33 days** (95% CI 14–48) in RMST — the abstract rounds this to "22%". These differences are prone to *both* confounding and immortal-time biases.
- **Multivariable Cox with time-updated treatment indicator:** treated vs untreated 1-year survival 84.7% vs 73.8%, difference **10.9%** (95% CI 6.6–14.7%). The paper says that this type of analysis accounts for confounding and immortal-time biases, with adjustment for all measured potential confounders; it targets the effect of surgery "from the time it is performed".
- **Unweighted Kaplan–Meier after cloning (informative censoring ignored):** surgery arm 84.5% vs no-surgery 67.2%, difference **17.3%** (95% CI 14.6–20.1%) — abstract "17%". Early deaths now contribute to both arms (reducing the gap soon after diagnosis), but informative censoring is still ignored.
- **Weighted (IPCW) Kaplan–Meier after cloning:** the difference in 1-year survival decreased to **11.4%** (95% CI 7.9–15.3%) — abstract "11%" — "still showing evidence of a benefit of surgery in older NSCLC patients." Surgery within 6 months of diagnosis explains a gain of **13 days** (95% CI 8–20 days) of life expectancy in the first year — the causal effect of surgery as done in practice (including waiting times) on 1-year survival from diagnosis.

Although the 1-year survival differences are similar for the emulated trial (11.4%) and the time-updated Cox model (10.9%), survival is lower for both groups in the emulated-trial results, which the authors say can be explained by (i) early deaths contributing to both arms in the emulated trial, (ii) possible treatment–covariate interactions not included in the Cox model, and (iii) the two approaches targeting different estimands.

## Figures

### Figure 1 (p. 1721)
![Figure 1](../source-figures/maringe-2020-trial-emulation-immortal-time-bias/raw/fig-03-page-3.png)

*Figure 1 Graphic description of immortal-time bias and possible corrections. Patients A, B, C, D, E with survival patterns and treatment status as defined in Figure 2. Source: Maringe et al. (2020), Int J Epidemiol 49(5):1719–1729, p. 1721.*

*Figure from Maringe et al. (2020), [original source](https://doi.org/10.1093/ije/dyaa057). Reproduced under CC BY-NC 4.0.*

### Figure 2 (p. 1723)
![Figure 2](../source-figures/maringe-2020-trial-emulation-immortal-time-bias/raw/fig-04-page-5.png)

*Figure 2 Definition of the outcome and survival time for each patient in each arm, for both the weight and the analysis models. (The source's full caption then details the 13 patient-record types A–M; Docling extracted this panel without its caption, so the label is transcribed verbatim from the source text.) Source: Maringe et al. (2020), Int J Epidemiol 49(5):1719–1729, p. 1723.*

*Figure from Maringe et al. (2020), [original source](https://doi.org/10.1093/ije/dyaa057). Reproduced under CC BY-NC 4.0.*

### Figure 3 (p. 1725)
![Figure 3](../source-figures/maringe-2020-trial-emulation-immortal-time-bias/raw/fig-05-page-7.png)

*Figure 3 Contrasting one-year survival curves from different estimation methods. Source: Maringe et al. (2020), Int J Epidemiol 49(5):1719–1729, p. 1725.*

*Figure from Maringe et al. (2020), [original source](https://doi.org/10.1093/ije/dyaa057). Reproduced under CC BY-NC 4.0.*

<!-- Docling ground truth (raw/) also holds 2 page-1 decorative graphics (fig-01-page-1.png, fig-02-page-1.png — journal/publisher logos, no figure label) and detected 3 tables. Tables 1 and 2 are transcribed inline in Methods/Results above; the logos and table renders are preserved in raw/ for audit but excluded from this curated view as non-substantive. -->


## Limitations

The authors state several limitations of the illustrative analysis (preserved with explicit paraphrase):

- **Complete-case analysis.** They excluded 10.8% and 13.5% of patients with missing information on stage at diagnosis or performance status, respectively, and did not account for missing data (in order to focus on the trial-emulation issue). Complete-case analysis limits generalizability and is rarely appropriate for estimating marginal effects; under a missing-at-random mechanism, multiple imputation is proposed as an efficient way to address partially observed covariates when using inverse-probability weighting, but multiple imputation combined with the bootstrap required for cloning can be challenging and very computationally intensive (an alternative is a weighted approach with two sets of weights — missingness and censoring — multiplied together, though usually inefficient at moderate sample sizes).
- **Weight-model flexibility.** Censoring weights were estimated with Cox proportional-hazards regression, achieving balance over time (so the Discussion, p. 1727; for the surgery arm the Methods give a logistic regression model, p. 1724); more flexible modelling (e.g. flexible hazard-based regression models) could be considered.
- **Survival estimation.** They used simple Kaplan–Meier survival curves up to 1 year; multivariable flexible time-to-event models could be used. Hazards are likely non-proportional due to the design and cloning, so a Cox proportional-hazards model would be inappropriate; more importantly, the **hazard ratio cannot have a causal interpretation**, being an average of conditional time-specific effects from a cohort changing over time.
- **Variance estimation.** The non-parametric bootstrap for CIs can be computationally intensive for large datasets. Model-based standard errors are limited by an artificial inflation of the number of events (patients dying during the grace period before being exposed — 6.7%, 156 deaths in this example); further methodological work is needed to develop an appropriate variance estimator.
- **Assumption plausibility.** As detailed in the Identification section, it is important to assess the plausibility of the positivity, consistency and (time-varying) exchangeability assumptions before causal interpretation; the confounding introduced by the informative censoring can be addressed with censoring weights only if all the confounders are measured, which is difficult to assess in practice.

## Connections

- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — holds at baseline by cloning, but informative censoring introduces time-varying confounding that IPCW must address.
- [positivity](../assumptions/positivity.md) (assumes) — in the paper's wording, a non-zero probability of deviating from the protocol at all grace-period times and for each patient (see (c) under Identification).
- [consistency](../assumptions/consistency.md) (assumes) — requires a well-defined treatment; surgical procedures for NSCLC are usually well standardised.
- [ip-weighting](../methods/ip-weighting.md) (uses) — inverse-probability-of-censoring weighting (IPCW) is the estimation engine; the weights are the inverse of the predicted probabilities of remaining uncensored.
- [g-methods](../methods/g-methods.md) — IPCW and the emulated-trial machinery sit in the marginal-structural-model / g-methods family.
- [selection-bias](../concepts/selection-bias.md) — the "informative censoring" induced by cloning is selection bias over time.
- [censoring](../concepts/censoring.md) — the artificial (by-design) censoring here is distinct from loss-to-follow-up or administrative censoring.
- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) (grounds) — Hernán & Robins 2016 (Maringe's ref 9), one of the two 2016 papers (with Hernán et al. 2016, Maringe's ref 10) that Maringe et al. credit with introducing the target-trial-emulation / cloning strategy this tutorial operationalizes.
- [src-hernan-2020-what-if-ch22-target-trial-emulation](src-hernan-2020-what-if-ch22-target-trial-emulation.md) — the target-trial-emulation framework chapter.
- [src-hernan-2020-what-if-ch17-causal-survival-analysis](src-hernan-2020-what-if-ch17-causal-survival-analysis.md) — IP-weighting for censoring and causal survival analysis.
- [src-lin-2026-clone-censor-weight-hpv-vaccination](src-lin-2026-clone-censor-weight-hpv-vaccination.md) — a later clone-censor-weight analysis (same method family, HPV-vaccination example).
- [src-caniglia-2023-sequence-target-trials-immortal-time](src-caniglia-2023-sequence-target-trials-immortal-time.md) — a sequence-of-target-trials application avoiding immortal-time bias.
- [src-hernan-2025-structural-description-immortal-time-biases](src-hernan-2025-structural-description-immortal-time-biases.md) — a structural (DAG-based) account of the biases that generate immortal time.
- [src-hansford-2026-design-related-biases-target-trial-framework](src-hansford-2026-design-related-biases-target-trial-framework.md) — cites this paper when cataloguing design-related biases in the target-trial framework.
- [src-wood-2023-treatment-decision-design](src-wood-2023-treatment-decision-design.md) — cites this paper; an alternative (treatment-decision-design) route to the same immortal-time problem.

## Common confusions

- **[itt-vs-per-protocol](../comparisons/itt-vs-per-protocol.md)** (Disambiguation: *ITT vs Per-protocol*) — the paper explicitly contrasts intention-to-treat and per-protocol contrasts and notes that, with observational data (no information on *planned* treatment), the targeted contrast is the **per-protocol** effect. The waiting time to treatment is treated as part of the intervention.
- **Conditional vs marginal effect measure** (Disambiguation: *Conditional vs Marginal effect measure*) — a methodological contrast that the paper draws: multivariable regression with treatment as a **time-updated covariate** has traditionally been used "to estimate conditional effects", whereas the emulated-trial approach is proposed "for the estimation of marginal effects". For comparability, the authors predicted the time-updated Cox model's survival for the whole cohort as if all had and had not been treated at time zero; the difference between the two "gives a marginal estimate". The 1-year survival differences are similar (11.4% vs 10.9%), but survival is lower in both emulated-trial arms; the authors list different target estimands (the effect of treatment once treated, against a strategy whose waiting time to treatment is part of the intervention) as one of three explanations, with early deaths contributing to both arms and possible treatment-covariate interactions not included in the Cox model.
- **[selection-bias](../concepts/selection-bias.md)** / confounding (Disambiguation: *Confounding vs Selection bias*) — cloning removes **confounding** at baseline, but the artificial censoring it induces is a **selection bias** (informative censoring) over time; these are distinct problems handled by distinct devices (cloning vs IPCW).
- **Informative vs non-informative censoring** (Disambiguation: *Informative vs Non-informative censoring*) — the by-design censoring here is **informative** precisely because it depends on characteristics associated with the outcome (the paper notes that, were the surgery decision completely random or based on characteristics not associated with the outcome, the artificial censoring "would be ignorable, and would not bias the results"); it "is not the same as censoring due to loss to follow-up or administrative censoring", is a consequence of the methodology, reflects confounding over time, and, if genuine loss-to-follow-up censoring also occurs, a *second* set of weights can be estimated and multiplied with the censoring weights.
- **[censoring-vs-competing-events](../comparisons/censoring-vs-competing-events.md)** (Disambiguation: *Censoring vs Competing event*) — deaths here are the event of interest, not a competing event; the "censoring" at issue is the protocol-deviation censoring introduced by the emulated-trial design.

## Quotes

> Using observational data, no information is available on the planned treatment, therefore the targeted causal contrast is the per protocol effect. (p. 1722)

> This artificial censoring can be adjusted for by inverse-probability weights in the statistical analysis, which is the main complexity of this approach. It is important to note that this informative censoring is not the same as censoring due to loss to follow-up or administrative censoring. It is instead a consequence of the methodology used and reflects confounding over time. (p. 1726)

> We do not recommend using a simple Cox proportional hazards model to analyse the data. Indeed, the proportional hazard assumption is violated, given the design of the emulated trial with the cloning step and the similarities between arms in the grace period. Most importantly, hazard ratios are not recommended for causal inference. (p. 1724)

> The weighted difference in 1-year survival decreased to 11.4% (95% CI: 7.9–15.3%), still showing evidence of a benefit of surgery in older NSCLC patients. Surgery within 6 months of diagnosis explains a gain of 13 days (95% CI: 8–20 days) of life expectancy, in the first year. (p. 1726)

## Open Questions

- What is an appropriate **variance estimator** in this setting? The authors flag that model-based standard errors are underestimated by the artificial inflation of events (deaths during the grace period before exposure) and that further methodological investigation is needed.
- How should **multiple imputation for missing covariates** be combined with the bootstrap required under cloning, given the computational burden — and how does the two-sets-of-weights alternative (missingness × censoring weights) perform at realistic sample sizes?
- How do the emulated-trial, time-updated-Cox and delayed-entry approaches compare across a wide range of scenarios? The authors note that **simulation studies are needed**; Karim et al. compared emulated sequential trials with marginal structural models under time-updated confounding but did not examine methods to handle immortal-time bias specifically.

## Personal Notes

<!-- User reflection zone. Per Convention 7 (Dual-track), AI does not read or write substantive content here. -->

