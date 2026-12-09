---
title: "Separating Algorithms From Questions and Causal Inference With Unmeasured Exposures: An Application to Birth Cohort Studies of Early Body Mass Index Rebound"
type: source
tags:
  - TMLE
  - stochastic-intervention
  - representative-interventions
  - proxy-separation
  - unmeasured-exposure
  - well-defined-intervention
  - g-formula
  - doubly-robust
  - machine-learning
  - SuperLearner
  - ATE
  - life-course
  - causal-inference
  - observational
created: 2026-06-16
last_updated: 2026-07-02
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-16
audited_by: opus-confirming-ci-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources:
  - aris2021separatingalgorithmsquestions
citation_key: aris2021separatingalgorithmsquestions
study_design: methods-paper
doi: 10.1093/aje/kwab029
paradigm: Robins
estimand: ATE
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-07-02, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1093/aje/kwab029](https://doi.org/10.1093/aje/kwab029)

# Separating Algorithms From Questions and Causal Inference With Unmeasured Exposures: An Application to Birth Cohort Studies of Early Body Mass Index Rebound

**Aris IM, Sarvet AL, Stensrud MJ, Neugebauer R, Li L-J, Hivert M-F, Oken E, Young JG.** *American Journal of Epidemiology.* 2021;190(7):1414-1423. doi:10.1093/aje/kwab029

## TL;DR

Observational studies report "adjusted associations" between **early BMI rebound** and later cardiometabolic outcomes without defining a target causal effect — but "early BMI rebound" is **not a well-defined exposure**, and what investigators likely want is the effect of **interventions on the modifiable processes** (diet, physical activity, screen time) that drive it, which are often **unmeasured**. The paper shows how to estimate effects of **stochastic ("proxy representative") interventions** on those unmeasured exposures using only a **proxy** (the rebound indicator), under the usual consistency/exchangeability/positivity assumptions **plus a strong "proxy separation" (coarsening) assumption** — under which the proxy $`R`$ can be plugged into the algorithm *as if* it were the exposure (the g-formula reduces to $`\sum_l E[Y\mid R=r,L=l]\,f(l)`$). Estimation uses **targeted maximum likelihood estimation (TMLE)**, a doubly robust method incorporating machine learning (SuperLearner) for nuisance parameters. In Project Viva (n = 649), the intervention assigning modifiable exposures per the distribution among children *without* (vs *with*) early rebound was **protective for fat mass index (−1.39 units; 95% CI −1.63, −0.72 ≈ 0.40 SD)** but weak/null for blood pressure, insulin resistance, and a composite metabolic risk score. The broader message: **separate the causal question/estimand from the statistical algorithm**.

## Background

BMI normally falls to a childhood nadir then rises again — the **BMI rebound** (typically ages 4-6 y); an **early** rebound (before age 4) is strongly *associated* with later obesity, type 2 diabetes, and metabolic syndrome. But these studies adjust for covariates without defining a causal effect or its assumptions. The conceptual problem (citing Hernán's "Does water kill?" and Hernán-Taubman "Does obesity shorten life?"): **"early BMI rebound" is not a sufficiently well-defined "exposure"** and may not be the effect of interest — rebound arises from modifiable (diet, activity) and non-modifiable (genetics) processes. Investigators reporting adjusted associations may really want effects of interventions on the modifiable processes, which are typically unmeasured/hard to measure. The paper's contribution is a route to estimate such effects using a measured proxy.

## Methods

### The causal question and target trial
The estimand is the contrast of two **stochastic interventions** ("proxy representative interventions") over an early period (baseline at ages 6-12 months, ending approximately 4 years later): on each day $`k`$, assign an individual's modifiable exposures $`A_k`$ (physical activity minutes, screen/TV time, sugar-sweetened-beverage servings) by **randomly drawing from the distribution among children with the same measured baseline covariates $`L`$ and exposure history who did NOT (intervention 1, $`R=1`$) vs DID (intervention 2, $`R=0`$) experience early BMI rebound**. The proxy only *defines* the intervention distributions — there is no intent/guarantee of intervening on the proxy. The target trial would randomize children to intervention 1 vs 2; the effect is the between-arm outcome-mean difference (hence an average causal effect contrast).

### Identification when the exposure is measured (the g-formula)
With $`L, A_K, R, Y`$ measured, under consistency, (conditional-on-$`L`$) exchangeability, and positivity for the stochastic interventions, the counterfactual outcome mean is identified by **Robins' g-formula characterized by a stochastic intervention** (eq 1):

```math
\sum_{a_K}\sum_{l} E[Y\mid A_K=a_K, L=l]\;\prod_{j=0}^{K} f(a_j\mid R=r, a_{j-1}, l)\;f(l)
```

where the intervention density $`f(a_j\mid R=r,\cdot)`$ is the observed exposure distribution among children with proxy status $`R=r`$. The contrast of eq 1 at $`r=1`$ vs $`r=0`$ identifies the proxy-representative-intervention effect. A causal DAG (Figure 1) encodes the exchangeability assumption (no unblocked backdoor paths between each $`A_k`$ and $`Y`$ given past exposure + baseline covariates) — a strong assumption (it requires no arrows from unmeasured $`U_0`$/$`U_1`$ into exposure).

### When the exposure is NOT measured — the proxy separation assumption
The key move. Eq 1 cannot be estimated without the exposures, so add **proxy separation**: *within each covariate level $`L=l`$, if $`A_K = a^r_K`$ then* $`R=r`$ (the proxy is a particular **coarsening** of the exposures). Under proxy separation, eq 1 collapses to

```math
\sum_{l} E[Y\mid R=r, L=l]\,f(l)\quad\text{(eq 2)}
```

i.e., the proxy $`R`$ **acts as the exposure in the algorithm** even though it is not the conceptual exposure (an alternative to the VanderWeele-Hernán "versions of treatment" interpretation). With missing data, a further censoring intervention gives eq 3 (restricting to complete $`L, R`$ and censoring-adjusting for missing $`Y`$). Proxy separation is untestable (paradoxically, if $`A_K`$ were measured to check it, it wouldn't be needed) and, with exchangeability/positivity/consistency, holds "at best approximately."

### Estimation (TMLE, doubly robust, with ML)
The quantity in eq 3 can be estimated by IPW, parametric g-computation, or **TMLE** (primary). TMLE starts from an initial estimate of $`E(Y\mid R=r, L, \delta=0)`$ then "targets" it using estimates of the "propensity score" $`P(R=r\mid L)`$ and the censoring model $`P(\delta=0\mid R=r, L)`$; it is **doubly robust** (consistent if either the outcome model or both treatment+censoring models are correct). Nuisance parameters via **SuperLearner** (ensemble of GLMs, interactions, stepwise, LASSO, Bayesian additive regression trees, GAMs) to avoid parametric reliance. 95% CIs by nonparametric bootstrap (1000 samples); R `tmle`/`SuperLearner`, STATA 16.

### Sample
Project Viva (recruited eastern Massachusetts, April 1999-November 2002). Of 2128 live singleton births → 1183 with an infancy(6-12 mo)→early-childhood(2-3.9 y) BMI decline ≥0.1 units → 1002 with complete baseline covariates → **n = 649** with a later (≥48-month) BMI measurement. BMI rebound = increase ≥0.1 units early childhood→midchildhood (4-8 y). Outcomes in early adolescence (median 12.9 y): fat mass index (FMI), SBP/DBP z-scores, HOMA-IR, and a composite metabolic risk score.

## Identification

The identifying assumptions (stated explicitly), for the stochastic interventions on the *unmeasured* exposures:
- **Consistency** — reasonable here because exposures are defined only in terms of modifiable characteristics (so no problematic multiple versions of treatment).
- **Exchangeability** (conditional on baseline $`L`$) — encoded by the Figure-1 DAG's backdoor criterion; flagged as "quite strong" (requires no unmeasured common cause of exposure and outcome, e.g., $`U_0`$ genes, $`U_1`$ interim weight change).
- **Positivity** — stochastic interventions are *less* susceptible to positivity violations than deterministic ones; no level of $`L`$ where an intervention-possible $`A_K`$ is impossible observationally.
- **Proxy separation** (the extra, untestable coarsening assumption needed because the exposures are unmeasured) — expected to be *more* plausible as the dimension of $`A_k`$ grows (more components that cause/proxy rebound), but at the cost of stronger exchangeability/positivity. Implies the familiar $`P(R=r\mid L)>0`$.
- Plus missing-data exchangeability/positivity/consistency for the "eliminate censoring" intervention.

*(Paradigm `Robins`, five-question mantra: the estimand is a counterfactual mean under a **stochastic intervention**, identified by **Robins' g-formula** (eq 1, the paper's own attribution), under **consistency/exchangeability/positivity**, estimated by **TMLE** — the Robins/targeted-learning lineage; the causal DAG (Figure 1, backdoor) is used in the standard Hernán-Robins manner to justify exchangeability, not as a co-equal Pearl do-calculus framework. Author set includes Young (Robins school) + Neugebauer/Stensrud (targeted-learning). → Robins. Documented because the DAG + Pearl ref 36 + Robins-Richardson ref 35 tooling could superficially suggest hybrid.)*

## Results

Analysis sample n = 649 (243 with early rebound [$`R=0`$], 406 without [$`R=1`$]). Effect = proxy representative intervention $`R=1`$ vs $`R=0`$ (TMLE with SuperLearner, primary):

| Outcome | β (95% CI) | Interpretation |
|---|---|---|
| Fat mass index (units) | **−1.39 (−1.63, −0.72)** | protective (≈ 0.40 SD) |
| SBP z-score (SD) | 0.07 (−0.09, 0.21) | null |
| DBP z-score (SD) | 0.08 (−0.07, 0.17) | null |
| HOMA-IR (units) | −0.09 (−0.20, 0.06) | weak/null |
| Metabolic risk score (SD) | −0.06 (−0.15, 0.04) | weak/null |

TMLE with *parametric* nuisance models gave FMI −1.41 (−1.86, −0.94); parametric g-computation and IPW (with parametric or SuperLearner nuisance estimation) gave similar FMI estimates (≈ −1.2 to −1.45), i.e., results were robust to the estimation algorithm and to doubly-robust-vs-not. (For reference, the unadjusted FMI estimate was −1.72 [−2.26, −1.18] and least-squares regression −1.29 [−1.75, −0.84].) The much stronger FMI effect (−1.39 ≈ 0.40 SD) than for other markers is consistent with prior evidence of disproportionate fat-mass gain in early rebounders; effects on insulin resistance may take longer to develop. No evidence of positivity violations (stabilized-weight distributions).

## Figures

The text layer labels one figure (Figure 1, page 4); Docling extracted it with a tier-1 caption (1 page-1 journal-mark fragment in `raw/` omitted here). Tables 1-3 are transcribed selectively in Methods/Results; Web Appendices 1-8 hold proofs + code.

### Figure 1 (page 4) — causal DAG (data-generating assumption)
*[Figure omitted from the reader edition; see the original source.]* Figure 1
*A time-varying exposure $`A`$ (here $`K=2`$, two exposures), a proxy $`R`$, outcome $`Y`$, baseline covariates $`L`$, an unmeasured baseline characteristic $`U_0`$ (e.g., genes) and interim characteristic $`U_1`$ (e.g., interim weight change). With all solid arrows present, exchangeability requires the dashed ($`U_0/U_1`$→exposure) arrows to be absent; proxy separation may fail by the presence of the red arrow.*

## Limitations

Author-stated (Discussion):

1. **Strong, untestable assumptions** — exchangeability is "quite strong"; **proxy separation** is untestable and "at best holds approximately"; the rebound indicator is "probably mismeasured" (interval measure), so children labeled "early" may have rebounded later — a source of proxy-separation violation.
2. **Single, time-fixed proxy** — the intervention rule depends only on a single rebound indicator + baseline covariates because time-updated exposure measures were unavailable; extensions to time-varying proxies/confounders are in the Web Appendix.
3. **Generalizability** — Project Viva mothers were mostly White and college-educated.
4. **Trade-off with latent-class alternatives** — latent-class trajectory models can "know" rebound timing from interval data, but at the cost of model-misspecification bias and interventions on a possibly-nonexistent latent variable that can never be confirmed in a real trial; the proxy-representative-intervention effect, by contrast, *can* in principle be studied in a real trial.

## Connections

- [src-young-2014-natural-value-of-treatment-interventions](src-young-2014-natural-value-of-treatment-interventions.md) — representative/stochastic interventions defined via the natural value of treatment; this paper's proxy *representative* interventions are in that lineage (Young is a co-author; ref 30 is young2014)
- [src-chiu-2020-intergenerational-exposure-interventions](src-chiu-2020-intergenerational-exposure-interventions.md) — companion Young/Oken Project-Viva application of representative interventions (IPW-MSM); aris2021 is the TMLE / unmeasured-exposure variant
- [src-hernan-2016-does-water-kill](src-hernan-2016-does-water-kill.md) — the well-defined-intervention critique (ref 9) that motivates treating "early BMI rebound" as an ill-defined exposure
- [src-vanderweele-2013-causal-inference-under-multiple-versions-of-treatment](src-vanderweele-2013-causal-inference-under-multiple-versions-of-treatment.md) — "versions of treatment" (ref 15), the interpretation the proxy-separation formulation parallels
- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) — the target-trial framing used to motivate the estimand (ref 31)
- [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md) — the g-formula (eq 1 is a stochastic-intervention g-formula)
- [src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores](src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores.md) — propensity score (here $`P(R\mid L)`$, "operationally a propensity score even though R is not treatment")
- [ip-weighting](../methods/ip-weighting.md) — IPW, one of the estimators (alongside TMLE, g-computation)
- [consistency](../assumptions/consistency.md) (assumes) — consistency (reasonable here as exposures are modifiable)
- [vague-intervention](../pitfalls/vague-intervention.md) (contradicts) — "early BMI rebound" as an ill-defined exposure is exactly the vague-intervention pitfall; the paper's fix is to intervene on well-defined modifiable exposures
- Method (page not yet created): tmle (uses) — targeted maximum likelihood estimation (doubly robust + SuperLearner)
- Assumption: [positivity](../assumptions/positivity.md) (assumes)
- Assumption (page not yet created): sequential-exchangeability (assumes)
- Related source (not yet ingested): van der Laan & Rubin (2006) TMLE (ref 16); Young, Logan, Robins, Hernán (2019) representative interventions (ref 39)

## Common confusions

Related distinctions:

- **Identification vs Estimation** — the paper's title ("Separating Algorithms From Questions") *is* this distinction: the **question/estimand** (effect of stochastic interventions on unmeasured exposures) and its **identification** (proxy separation + exchangeability → g-formula → eq 2/3) are separate from the **estimation algorithm** (TMLE / IPW / g-computation, with ML nuisance models). The same algorithm (regress $`Y`$ on $`R`$ and $`L`$) can answer this causal question *only under* the stated identifying assumptions.
- **Estimand vs Estimator vs Estimate** — $`R`$ (the proxy) is the variable the *estimator* operates on, but the *estimand* is the effect of intervening on the unmeasured exposures $`A_k`$; conflating "the effect of $`R`$" (which is what the algorithm mechanically computes) with the intended estimand is precisely the error the paper warns against.
- **Identifiability vs Identifying assumption** — proxy separation, conditional exchangeability, and positivity are *identifying assumptions* (substantive, mostly untestable premises); under them, the intervention effect becomes *identifiable* from $`(L,R,Y)`$ via eq 2/3. The paper is careful that meeting the assumptions is what licenses interpreting the $`R`$-coefficient causally.

## Quotes

> "An 'effect of early BMI rebound,' with 'early BMI rebound' being the ostensible 'exposure' ('treatment'), is not sufficiently well-defined and may not be the effect of interest." (p. 1414)

> "Under this proxy separation assumption, the proxy acts as the exposure in the analytical procedure even though it is not the conceptual exposure." (p. 1415, Introduction)

> "The function shown in equation 1 is an example of Robins' g-formula, characterized by a particular stochastic intervention." (p. 1416)

> "Note that P(R=r | L) can be operationally referred to as a 'propensity score' even though R is not 'treatment'." (p. 1418)

> "Our results highlight the crucial distinctions between questions, assumptions, and statistical algorithms in causal inference with observational data." (p. 1421, Discussion)

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

## Open Questions

1. How sensitive is the protective FMI estimate to violations of the untestable **proxy separation** assumption (acknowledged likely, given the mismeasured interval rebound indicator), and what would a formal sensitivity analysis (the authors flag one is developable) reveal about its robustness?
2. The claim that proxy separation becomes more plausible as the exposure dimension grows trades off against stronger exchangeability/positivity — is there an optimal proxy/exposure dimensionality, and how would one assess it without measuring $`A_k`$?
3. How does the proxy-representative-intervention interpretation relate formally to the natural-value/representative-intervention estimands of Young, Hernán & Robins 2014 (paper #1) and to the "versions of treatment" framework (VanderWeele-Hernán 2013), beyond the shared coarsening reliance?
4. Given that all estimation algorithms (TMLE/g-computation/IPW, doubly robust or not) gave similar FMI estimates, what does that robustness imply — is the identification assumption (not the estimator) the binding constraint here?

<details>
<summary>Maintenance history</summary>

- 2026-06-21 — [hardening-sweep] (full-80 batch2, audit-only — status stays ai-verified): clean. 3 blind finders (visual / structural / ref-provenance) returned 0 candidates; main-agent ch7-lesson spot-check found 0 multi-year citations and no section/notation cross-ref anomaly. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch2.md`.
- 2026-06-22 [stale-reverify / cross-verify]: full-range cross-verify (re-verify C; verifier codex(gpt-5.5); converged round 2). 1 fidelity fix: §Methods target-trial intervention window "(baseline ~6-12 months to ~age 4)" → "(baseline at ages 6-12 months, ending approximately 4 years later)" — source p.1416 defines the window as beginning at the 6–11.9-month baseline and "ending approximately 4 years later" (K = 4 × 365); "before age 4" is the *early-rebound* definition, conflated with the window endpoint. Adjudicator's "GAMs"/quote-glyph candidates independently confirmed NORMALIZATION_OK (GAMs IS in the source SuperLearner library, Table 3 footnote h; glyphs are ASCII-normalization). Report: `_meta/audit-reports/2026-06-22-reverify-c-full-range.md`. Stays ai-verified.

</details>
