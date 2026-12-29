---
title: "Effects of intergenerational exposure interventions on adolescent outcomes: An application of inverse probability weighting to longitudinal pre-birth cohort data"
type: source
tags:
  - IPW
  - MSM
  - representative-interventions
  - time-varying-treatment
  - g-methods
  - ATE
  - pregnancy
  - perinatal
  - birth-cohort
  - censoring
  - treatment-confounder-feedback
  - causal-inference
  - observational
created: 2026-06-16
last_updated: 2026-12-29
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-16
audited_by: opus-confirming-ci-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources:
  - chiu2020effectsintergenerationalexposure
citation_key: chiu2020effectsintergenerationalexposure
study_design: methods-paper
doi: 10.1111/ppe.12646
paradigm: Robins
estimand: ATE
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1111/ppe.12646](https://doi.org/10.1111/ppe.12646)

# Effects of intergenerational exposure interventions on adolescent outcomes: An application of inverse probability weighting to longitudinal pre-birth cohort data

**Chiu Y-H, Rifas-Shiman SL, Kleinman K, Oken E, Young JG.** *Paediatric and Perinatal Epidemiology.* 2020;34(3):366-375. doi:10.1111/ppe.12646

## TL;DR

A **methodology article** illustrating, step by step, how to use **inverse probability (IP) weighting of a marginal structural model (MSM)** to estimate the effect of *time-varying, multi-level* exposure interventions — sugar-sweetened-beverage (SSB) consumption from pregnancy through early childhood — on **early-adolescent BMI z-score**, using the Project Viva pre-birth cohort. The exposure contrast is a **representative intervention** (Young et al. 2019): maintaining daily SSB consumption at or below 0.5 servings/day vs above 0.5 across six intervals. Standard multivariable regression fails here because time-varying confounders (e.g., newborn size) are themselves affected by prior exposure (treatment-confounder feedback); g-methods may recover the effect. The headline estimate is a **−0.94 (95% CI −1.52, −0.08)** lower mean adolescent BMI z-score under the lower-SSB intervention, an effect **mostly explained by the childhood window**. The paper is explicitly framed as a reusable resource (with annotated SAS code).

## Background

Many paediatric causal questions concern effects of time-varying continuous (multi-level) pre- and postnatal exposures on later offspring outcomes. SSB consumption is associated with weight gain in childhood/adulthood, and randomised SSB-reduction trials in 4-11-year-olds and adolescents show short-term weight loss; developmental-programming hypotheses motivate asking whether reducing SSB in specific early-life windows lowers adolescent BMI. Randomised trials are costly and slow, so pre-birth cohorts (e.g., Project Viva) are an alternative. The key methodological problem: **standard multivariable regression "may fail to have a causal interpretation when time-varying confounders are, themselves, affected by past exposure"** — e.g., newborn size is a confounder for the childhood-SSB→adolescent-adiposity effect but is itself affected by prenatal exposure. **g-methods** ("g" for generalised; parametric g-computation, IP weighting, doubly robust methods) may recover time-varying effects in this setting. Few resources had focused on g-methods for (pre-)birth cohorts with multi-level exposures — the gap this paper fills.

## Methods

### Causal question and target estimand
The effect on mean early-adolescent BMI z-score of different time-varying interventions on SSB consumption (mother's through pregnancy, offspring's through childhood). The contrast is a **representative intervention** (a class that maintains a multi-level exposure within a pre-specified range over time; Young et al. 2019): intervention 1 = "maintain daily SSB consumption at or below x servings/day", intervention 2 = "maintain above x", with x = 0.5 for the primary analysis (chosen because most children consumed < 1 serving/day; higher cut-offs cause near-positivity violations). Under a representative intervention, exposure is assigned by "randomly drawing a value from the distribution of SSB servings on that day in the observed study population amongst those who previously maintained SSB at or below x ... and have the same measured confounder and SSB history as that individual." The **average causal effect** is $`E[Y^{\bar{r}=(1,\ldots,1)}] - E[Y^{\bar{r}=(0,\ldots,0)}]`$ — a population mean-difference contrast (hence `estimand: ATE`); all interventions implicitly also eliminate censoring.

### Target trial framing (§2.2)
Ideally a trial would recruit a large random sample of mothers at conception, randomise half to intervention 1 and half to 2, with perfect adherence and no censoring; the causal effect is the between-arm mean BMI z-score difference. To identify *sensitivity periods*, two extra arms apply the intervention-1 rule in pregnancy then intervention-2 in childhood and vice versa.

### Observational data: Project Viva
Project Viva enrolled **2670** pregnant women (Eastern Massachusetts, 1999-2002) at the first obstetric visit; maternal diet via a 140-item FFQ in early and mid-late pregnancy; follow-up at birth, infancy, early childhood (median 3.2 y), mid-childhood (7.7 y), and early adolescence (median 12.9 y); BMI z-scores via CDC growth charts. The analytic **baseline sample = n = 1584** (those eligible at first prenatal visit, completing the early-pregnancy FFQ ≤ 24 weeks, with complete baseline exposure/confounder data).

### IP-weighted estimation algorithm (§2.5, four steps)
1. **Dataset construction**: intervals $`k = 0,\ldots,K{+}1`$ with $`K = 5`$ ($`k=0`$ early-pregnancy FFQ, $`k=1`$ late-pregnancy, $`k=2{-}5`$ the 3/4/5/6-year questionnaires); $`A_k`$ = SSB servings/day; $`L_k`$ = interval-$`k`$ confounders (Table 1); $`R_k = \mathbb{1}(A_k \le x)`$; $`C_{k+1}`$ = censoring indicator. Wide format; assumed temporal order $`(C_k, L_k, A_k)`$.
2. **Weight computation**: a stabilised **exposure weight** $`W^r_i`$ (denominator = probability of the participant's exposure-range $`R_k`$ given uncensored history, exposure history $`\bar A_{i,k-1}`$ and confounder history $`\bar L_{i,k}`$; numerator conditions instead on range-history $`\bar R_{i,k-1}`$ and a baseline-confounder subset $`V`$ — chosen as all of $`L_0`$) and a **censoring weight** $`W^c_i`$ (probability of remaining uncensored). Overall $`W_i = W^r_i \times W^c_i`$; weights truncated at the 99th percentile; censored participants get weight 0 (but contribute to weight estimation up to censoring). Unbiasedness requires only correct denominator models.
3. **Weighted outcome regression**: fit a weighted linear regression of $`Y`$ (adolescent BMI z-score) on functions of $`R_0,\ldots,R_5`$ and $`V`$ (the prose on p. 370 prints R1 through R5; equation (4) runs from k = 0 to 5), recovering the MSM coefficients $`\beta`$ for $`E[Y^{\bar{r}} \mid V]`$.
4. **Estimating means/differences**: the sum $`\hat\beta_1+\cdots+\hat\beta_6`$ estimates the all-intervals contrast; window-specific effects sum the relevant $`\beta`$'s (pregnancy = $`\hat\beta_1+\hat\beta_2`$; early childhood = $`\hat\beta_3+\hat\beta_4+\hat\beta_5+\hat\beta_6`$). 95% CIs via **non-parametric bootstrap (500 resamples)**.

IP-weighted estimates were compared against two unweighted linear regressions (baseline-only; baseline + post-baseline). Annotated SAS code is in the supplement.

## Identification

The causal interpretation requires (stated explicitly, §2.4 / §2.5.4 / §4.4):
- **No unmeasured confounding and no selection bias due to censoring, given measured covariates** (i.e., sequential **exchangeability**) — the no-unmeasured-confounding part is encoded in the Figure-1 DAG by the absence of an arrow from the unmeasured risk factor $`U`$ into SSB exposure at any time; the authors call this "a strong assumption in Project Viva" that "reasonably fails."
- **Positivity** — sufficient support for the interventions (the reason x = 0.5 rather than a higher cut-off, which would cause near-positivity violations).
- **Consistency**.
- **Correctly specified weight-denominator models and the MSM**, and **no measurement error**.

Crucially, even if no-unmeasured-confounding held, **multivariable-regression coefficients on time-varying SSB would still lack a causal interpretation** because of treatment-confounder feedback (newborn size both confounds the childhood-exposure effect and is affected by prenatal exposure) — motivating the g-method.

## Results

All estimates are differences in mean adolescent BMI z-score (95% CI by 500-sample bootstrap). Over follow-up, **75% of subjects were censored** in the primary analysis.

| Contrast (maintain ≤ 0.5 vs > 0.5 servings/day) | Δ mean BMI z-score (95% CI) |
|---|---|
| Pregnancy **and** early childhood (3-6 y) — **primary** | **−0.94 (−1.52, −0.08)** |
| Through pregnancy only (childhood range fixed) | −0.05 (−0.34, 0.23) |
| Through early childhood only (pregnancy range fixed) | −0.89 (−1.46, −0.11) |

The all-intervals effect is therefore **mostly explained by the childhood window** (pregnancy-only ≈ null). Per-interval MSM beta coefficients (Table 3 note a): **0.09** (early pregnancy), **−0.14** (late pregnancy), **−0.50** (age 3), **−0.03** (age 4), **−0.36** (age 5), **−0.001** (age 6).

**Sensitivity analyses** (Table 3) were "largely unchanged ... except for the choice of time interval length": wider intervals (pregnancy, 3-4 y, 5-6 y) substantially attenuated the all-intervals estimate to **−0.33 (−0.67, 0.01)**; using 75th-percentile cut-offs (0.83 / 0.79 / 0.21 / 0.43 servings/day across windows) gave **−0.71 (−1.33, −0.04)**. Other sensitivity analyses (confounder-set additions, weight-model splines, censoring definitions, livebirth restriction) stayed close to primary.

**Versus standard regression** (Table 4): the IP-weighted primary estimate (−0.94) was substantially larger in magnitude than standard regression adjusting for baseline covariates only (**−0.41 (−0.86, 0.03)**) or for baseline + post-baseline covariates (**−0.51 (−0.92, −0.10)**) — i.e., standard regression *attenuated* the effect.

## Figures

The text layer labels one figure (Figure 1, page 4) — a pure-vector causal DAG Docling silently skipped (only the TABLE 1 image was captured on p.4, among 23 mostly-fragment extractions). It was rendered via pdftocairo and added as `raw/fig-24-page-4.png` (manifest idx 23, backfill), visually verified against the source PDF. Key values of Tables 3-4 are given above; supplementary e-materials hold annotated SAS code.

### Figure 1 (page 4) — causal DAG (Project Viva, simplified)
![Figure 1](../source-figures/chiu-2020-intergenerational-exposure-interventions/raw/fig-24-page-4.png)

*A causal directed acyclic graph encoding the assumed data-generating mechanism: SSB$`_\text{pregnancy}`$ → Newborn size → SSB$`_\text{child}`$ → BMI$`_\text{adolescence}`$, with baseline covariates and an unmeasured outcome risk factor $`U`$; no-unmeasured-confounding holds by the absence of an arrow from $`U`$ into SSB exposure. Newborn size is the prototypical treatment-affected time-varying confounder.*

*Figure from Chiu et al. (2020), [original source](https://doi.org/10.1111/ppe.12646). © its authors or publisher; not covered by this repository's licence.*

### Tables 1-4 (key values of Tables 3-4 given above)
*Table 1 = per-interval confounder choices $`L_k`$; Table 2 = baseline characteristics of the 1584 participants; Table 3 = IP-weighted estimates + sensitivity analyses; Table 4 = standard-regression vs IP-weighted comparison. Key values of Tables 3-4 are given in Results above.*

## Limitations

Author-stated (§4.3 *Limitations of the data*; the 75% is from §3, the interval-length sensitivity from §3/§4.1, the pregnancy-loss point from Supplemental Materials 2, its count of 46 from §2.5.1):

1. **No unmeasured confounding and selection bias "reasonably fails"** — for example, only limited diet measures at 4-6 years were available in Project Viva.
2. **Exposure measurement error** — SSB consumption was self-reported and aggregated over year-long intervals, failing to capture within-interval exposure and confounder changes.
3. **High attrition / censoring** — 75% censored; few participants consistently returned questionnaires, which motivated limiting interventions to *early childhood* (not through adolescence).
4. **Sensitivity analysis for assumption violations is underdeveloped** for cohorts like Project Viva under realistically complex DAGs.
5. **Interval-length sensitivity** — the estimate is materially sensitive to measurement-interval length (wider intervals attenuate).
6. **Pregnancy loss treated as censoring** — 46 women had no later covariate measurements because of pregnancy loss. Treating fetal loss as censoring gives the estimates "the problematic interpretation" of effects under an additional intervention that "eliminates fetal loss"; the supplement calls such interventions "ill-defined (violating the required consistency assumption)".

## Connections

- [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) — IP weighting and MSMs, the core machinery applied here
- [src-hernan-2020-what-if-ch19-time-varying-treatments](src-hernan-2020-what-if-ch19-time-varying-treatments.md) — time-varying treatments and treatment-confounder feedback (the reason standard regression fails)
- [src-hernan-2020-what-if-ch20-treatment-confounder-feedback](src-hernan-2020-what-if-ch20-treatment-confounder-feedback.md) — treatment-confounder feedback (newborn size as exposure-affected confounder)
- [src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments](src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments.md) — g-methods for time-varying treatments
- [src-young-2014-natural-value-of-treatment-interventions](src-young-2014-natural-value-of-treatment-interventions.md) — generalized (natural-value / representative) interventions and the g-formula; Young is a co-author and the representative-interventions estimand traces to the Young-Robins-Hernán line
- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) — the target-trial framing (§2.2) the analysis is motivated by
- [ip-weighting](../methods/ip-weighting.md) (uses) — the estimator applied; this is a worked multi-level-exposure application
- [consistency](../assumptions/consistency.md) (assumes) — a stated identifying assumption
- Assumption: [positivity](../assumptions/positivity.md) (assumes) — drives the x = 0.5 cut-off choice
- Assumption (page not yet created): sequential-exchangeability (assumes) — no unmeasured confounding/selection given measured covariates
- [src-young-2018-ipw-representative-interventions](src-young-2018-ipw-representative-interventions.md) — Young JG, Logan RW, Robins JM, Hernán MA (2019) *JASA* "Inverse probability weighted estimation of risk under representative interventions in observational studies" (ref 25) — defines the representative-intervention estimand class used here.
- Related source (in this batch): Chiu et al. (2021) "Estimating the effect of nutritional interventions using observational data" (paper #6) — same author, the generalizing nutrition-TTE methods companion

## Common confusions

Per CLAUDE.md Disambiguation Dictionary (Tier 1 Q4 mandatory):

- **Estimand vs Estimator vs Estimate** — In this paper's analysis: the **estimand** (the counterfactual mean contrast $`E[Y^{\bar r=1}]-E[Y^{\bar r=0}]`$ under the representative intervention, parameterized by the MSM), the **estimator** (IP-weighting of the MSM), and the **estimate** (−0.94).
- **Conditional exchangeability vs No unmeasured confounding** — the paper uses both interchangeably: "no unmeasured confounding and selection bias ... given measured covariates (ie exchangeability)" (§2.4), the Hernán-Robins reading where the (sequential) exchangeability statement *is* the no-unmeasured-confounding assumption.
- **Conditional vs Marginal effect measure** — the target is a **marginal** structural model: $`E[Y^{\bar r}]`$ is a population (marginal) counterfactual mean, not a covariate-conditional effect. The paper notes population-level and $`V`$-conditional effects coincide here only because the MSM has no $`r_k \times V`$ interactions and linear models are collapsible — so the marginal/conditional coincidence here is condition-specific, not the general case.

## Quotes

> "multivariable regression may fail to have a causal interpretation when time-varying confounders are, themselves, affected by past exposure." (p. 367)

> "weighting can create a pseudo-population in which an individual's exposure range (at or below, vs above, x) at each time is independent of past measured covariates." (p. 368, on IP weighting)

> "The estimated difference in mean BMI z-score under interventions maintaining SSB consumption at or below (vs above) 0.5 servings/day from pregnancy to 6 years was −0.94 (95% confidence interval [CI] −1.52, −0.08)." (p. 366, Abstract)

> "Under assumptions that include no unmeasured confounding and selection bias, and no model misspecification, results of this IP weighting application are in line with a lower mean BMI z-score in early adolescence under interventions ensuring lower, vs greater, SSB consumption in early life." (p. 366, Abstract)

## Open Questions

1. The estimate is materially sensitive to measurement-interval length (−0.94 → −0.33 for wider intervals). How should interval length be chosen principally, given the trade-off between within-interval exposure/confounder resolution and information loss / sample size?
2. With 75% censoring, how robust is the IP-censoring-weight adjustment to violations of no-selection-bias-given-measured-covariates, and would a doubly robust (AIPW/TMLE) estimator materially change the estimate or its precision?
3. The representative-intervention estimand (Young et al. 2019) "randomly draws" exposure from the observed conditional distribution — how does its interpretation and policy relevance compare to a deterministic threshold intervention (cf. the natural-value / threshold interventions of Young, Hernán & Robins 2014, paper #1)?
4. How sensitive is the "effect mostly in childhood" conclusion to the strong no-unmeasured-confounding assumption the authors themselves flag as failing (limited 4-6-year diet measures)?

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-21 — [hardening-sweep] (full-80 batch3, audit-only — status stays ai-verified; beyond-cosmetic edit → queued for stale-reverify): 1 confirmed section-xref fix — §Limitations header "Author-stated (§4.3, §4.4)" corrected: items 1–4 are stated in §4.3 (*Limitations of the data*, incl. the 75%-attrition item on book p.374); §4.4 is *Interpretation* and contains no limitations; the interval-length-sensitivity item (5) is drawn from §3 Results / §4.1 Principal findings. PDF-confirmed (book p.373–374). Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch3.md`.

</details>
