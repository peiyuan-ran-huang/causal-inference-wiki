---
title: "What If — Chapter 17: Causal survival analysis"
type: source
tags: [textbook-chapter, hernan-robins, what-if, causal-inference, survival-analysis, IPW, g-formula, g-estimation, structural-nested-models, hazard, censoring, AFT, marginal-structural-models, ATE]
created: 2026-06-01
last_updated: 2026-12-24
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-10
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-6)
cross_model_verified_on: 2026-12-24
sources: [hernan2020causalinferencewhat]
citation_key: hernan2020causalinferencewhat
study_design: textbook-chapter
paradigm: Robins
estimand: ATE
url: https://miguelhernan.org/whatifbook
chapter_pages: "227-240"
chapter_pdf_pages: "1-14"
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-24 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://miguelhernan.org/whatifbook)

# What If — Chapter 17: Causal survival analysis

## TL;DR

Chapter 17 extends the three g-methods of Part II (IP weighting, the parametric g-formula, and g-estimation) from the time-fixed weight-gain outcome of Chapters 12-14 to **survival outcomes** — specifically, estimating the causal effect of smoking cessation (`A`) on the time to death (`T`) in the NHEFS cohort. The chapter introduces the distinction between **survival probability**, **risk**, and **hazard** (all functions of the survival time `T`); shows how to estimate hazards parametrically via a logistic model on the person-time data format; explains why **administrative censoring** matters (§17.3); and then applies IP weighting of marginal structural models (§17.4), the parametric g-formula / standardization (§17.5), and g-estimation of structural nested accelerated failure time (AFT) models (§17.6) to the NHEFS example. The findings of the three methods agree: after adjustment for confounders `L` by IP weighting or standardization, **there is little evidence of an effect of smoking cessation on mortality** during the 120-month follow-up — the 120-month survival difference was approximately **0.2%** in size (IP weighting: 80.7% vs 80.5%; standardization: 80.4% vs 80.6%), with 95% confidence intervals crossing zero. The g-estimate `ψ̂` of the AFT parameter `ψ` was **-0.047 (95% CI: -0.223 to 0.333)**, corresponding to a survival time ratio `exp(-ψ̂) = 1.05`.

## Background

Previous chapters estimated causal effects on outcomes measured at a single time point (e.g., weight gain measured in 1982). Chapter 17 shifts to outcomes defined as the **time until an event of interest** — a *survival analysis* (p. 227). The event need not be death: "[t]he term 'survival analysis', or the equivalent term 'failure time analysis', is applied to any analyses about time to an event, where the event may be death, marriage, incarceration, cancer, flu infection, etc." (p. 227). Survival analyses require special techniques because "the failure time of many individuals may occur after the study has ended and is therefore unknown" (p. 227).

The NHEFS example is reconfigured: **1629** cigarette smokers aged 25-74 at baseline who were alive through 1982 are followed from January 1, 1983 to December 31, 1992 (administrative end of follow-up), yielding an administrative censoring time of **120 months** for all individuals (p. 227); "for simplicity" the chapter ignores "the problem described in Fine Point 12.1" (p. 228 margin). Of the 1629 individuals, only **318** died before the end of 1992; the survival time of the remaining **1311** is administratively censored (p. 227). Among those who died, `T` is known for **102** treated (`A = 1`) and **216** untreated (`A = 0`) individuals (p. 228).

Because the mean survival time `E[T]` cannot be computed (most individuals are censored), the chapter defines three alternative measures — all functions of the survival time `T` — that can accommodate administrative censoring: the **survival probability** `Pr[T > k]` (the proportion surviving through month `k`), the **risk** `Pr[T ≤ k]` (= 1 - survival), and the **hazard** `Pr[T = k | T > k - 1]` (the discrete-time conditional probability of event at `k` given survival through `k - 1`) (p. 228-229). The chapter privileges survival/risk over the hazard ratio as a causal effect measure, citing the interpretational problems of hazard ratios described in Fine Point 17.2 (p. 229; the Fine Point is on p. 231).

The chapter focuses on administrative censoring and defers a more detailed consideration of non-administrative censoring (loss to follow-up, dropout) to Part III, "because non-administrative censoring is generally a time-varying process, whereas the time of administrative censoring is fixed at baseline" (p. 228).

## Methods

The chapter applies the three g-methods to the NHEFS survival outcome in turn (§17.4, §17.5, §17.6), preceded by a setup section on hazard-to-survival conversion (§17.2) and a motivation section on why censoring matters (§17.3).

**(1) Person-time data format and hazard estimation (§17.2, p. 229-232).** The dataset is rearranged from the wide format (1629 rows, one per individual) to the **person-time** (or "long") format: one row per person-month, yielding **176,764 rows** (p. 230). A time-varying indicator `D_k` takes value 1 if `T ≤ k` and 0 if `T > k`. The survival at `k` is the product of conditional non-event probabilities:

```math
\Pr[D_k = 0] = \prod_{m=1}^{k} \Pr[D_m = 0 \mid D_{m-1} = 0].
```

Hazards are estimated parametrically by fitting a logistic regression model on the person-time data:

```math
\text{logit } \Pr[D_{k+1} = 1 \mid D_k = 0, A] = \theta_{0,k} + \theta_1 A + \theta_2 A \times k + \theta_3 A \times k^2
```

where `θ_{0,k}` is a time-varying intercept that can be estimated by a flexible function of time such as `θ_0 + θ_4 k + θ_5 k²` (p. 231). One minus the estimated hazard is multiplied over time to obtain estimated survival curves. A **log-rank test** comparing the unadjusted Kaplan-Meier survival curves (Figure 17.1) yielded P-value = **0.005** (p. 229 margin). The unadjusted 120-month survival was **76.2%** among quitters and **82.0%** among non-quitters; the 120-month risk was **23.8%** among quitters and **18.0%** among non-quitters (p. 229).

**(2) Why censoring matters (§17.3, p. 232-234).** When a common administrative censoring time is the only source of censoring (as in the example, where the start of follow-up and the administrative end of follow-up are the same for all individuals), one can estimate `Pr[D_{k+1} = 0 | A = a]` simply from the fraction surviving among those with treatment `a`. With **staggered entry** (different start dates, same administrative end), administrative censoring becomes individual-specific: a time-varying indicator `C_k` records whether individual `i` is censored by time `k`. Under staggered entry with (as if) randomly assigned censoring, the survival `Pr[D_k = 0 | A = a]` is the product of cause-specific conditional probabilities incorporating censoring:

```math
\prod_{m=1}^{k} \Pr[D_m = 0 \mid D_{m-1} = 0, C_m = 0, A = a] \quad \text{for } k < k_{end}.
```

The chapter gives a numerical example showing that naive estimation (the fraction of uncensored survivors) yields **0.405** whereas the true survival is **0.81** (p. 233-234). Often censoring cannot be assumed to be as if randomly assigned, and adjustment for baseline calendar time is then needed; other baseline prognostic factors that are unequally distributed between the treated and the untreated require adjustment as well; the next sections extend the procedure via g-methods.

**(3) IP weighting of marginal structural models (§17.4, p. 234-235).** With survival in the absence of censoring as the goal, the causal contrast of interest is `Pr[D^{a=1}_{k+1} = 0]` vs `Pr[D^{a=0}_{k+1} = 0]` for `k = 0, 2, … k_{end} - 1` (as printed on p. 234; presumably `k = 0, 1, 2, …` is meant). Estimation has two steps. First, compute the stabilized IP weights `SW^A` exactly as in Chapter 12 (logistic model for `Pr[A = 1 | L]`; the weights had **mean 1** and **ranged from 0.33 to 4.21**, p. 235). Second, fit an IP-weighted hazards model on the person-time data:

```math
\text{logit } \Pr[D^a_{k+1} = 0 \mid D^a_k = 0] = \beta_{0,k} + \beta_1 a + \beta_2 a \times k + \beta_3 a \times k^2.
```

Multiply estimated conditional survivals to obtain the counterfactual survival curves (Figure 17.6). The validity requires no misspecification of both the treatment model and the marginal hazards model (p. 235).

**(4) The parametric g-formula / standardization (§17.5, p. 236-237).** Two steps: (a) fit a parametric hazards model including covariates `L` to estimate the conditional hazards `Pr[D_{k+1} = 1 | D_k = 0, L, A = a]` and from these the conditional survival; (b) standardize the conditional survival across all covariate values `l` of `L`, weighted by `Pr[L = l]`. That is, under exchangeability, positivity, and consistency:

```math
\Pr\!\left[D^a_{k+1} = 0\right] = \sum_l \Pr[D_{k+1} = 0 \mid L = l, A = a]\,\Pr[L = l].
```

The procedure "is analogous to the one described in Chapter 13" (p. 236 margin). The resulting survival curves are shown in Figure 17.7. Requires no misspecification of the conditional hazards model (p. 237).

**(5) G-estimation of structural nested models for survival (§17.6, p. 237-240).** The previous methods compare survivals or risks; structural nested models instead model conditional **causal contrasts**, e.g., differences or ratios of covariate-specific means under different treatment levels. For survival outcomes, one cannot estimate survivals or hazards from a structural nested model (p. 237). Three structural nested model classes for survival are introduced:

- **Structural nested cumulative failure time (CFT) models** — in the form for a time-fixed treatment, model the ratio of the counterfactual risk under treatment level `a` to that under level 0, conditional on `A` and `L`; "best used when failure is a rare event" (p. 237; Technical Point 17.2, p. 238).
- **Structural nested cumulative survival time (CST) models** — in the form for a time-fixed treatment, model the same conditional ratio for counterfactual survival probabilities; "best used when survival is rare" (p. 237; Technical Point 17.2).
- **Structural nested accelerated failure time (AFT) models** — model the ratio of counterfactual survival times `T^a_i / T^{a=0}_i = \exp(-\psi_1 a)` if the effect is the same for every individual (with a further term in `a L_i` if it depends on covariates, p. 238), where `ψ₁` measures the expansion or contraction of survival time attributable to treatment (p. 237). If `ψ₁ < 0` treatment increases survival time; if `ψ₁ > 0` treatment decreases it; if `ψ₁ = 0` treatment has no effect (p. 237-238). The negative sign convention preserves the usual interpretation of positive parameters indicating harm and negative parameters indicating benefit (p. 238 margin).

The AFT model used here is rank-preserving (as in Ch 14's pedagogical device). Without administrative censoring, g-estimation would proceed as in Ch 14 §14.5: define candidate counterfactuals `H_i(ψ†) = T_i \exp(ψ† A_i)` and search for `ψ†` that makes `H_i(ψ†)` independent of treatment `A` in a logistic model for treatment that includes `L` (p. 239). However, in survival analysis **administrative censoring** creates a complication: `H_i(ψ†)` cannot be computed for censored individuals with unknown `T_i`. Restricting to uncensored individuals introduces selection bias when treatment affects survival and thus affects who is observed (p. 239). The chapter gives a worked example with 3 individual types and a 60-month experiment (Table 17.1) showing how selective observation of deaths breaks exchangeability (p. 239-240).

The solution is **artificial censoring** (Technical Point 17.3, p. 240): for a dichotomous treatment, define `K(ψ) = \inf\{K \exp(\psi A)\}` (the minimum survival time under no treatment that could possibly correspond to an individual who actually died at time `K`), then define `Δ(ψ)` as an indicator that takes value 0 when an individual is excluded and 1 when included (p. 240). Under conditional exchangeability given `L`, `Δ(ψ)` evaluated at the true value of `ψ` is conditionally independent of treatment given `L`, so that it can replace `H(ψ)` in the estimating equation. The artificial censoring preserves exchangeability at the cost of excluding some uncensored individuals whose counterfactual survival time under the alternative treatment would exceed `K` (p. 240).

This is not a TTE paper, so the 7-component target-trial protocol does not apply; the methodological structure above replaces it.

## Identification

Identification conditions that the chapter states for the g-methods:

- **Conditional exchangeability** `Y^a ⫫ A | L` (where the outcome is now the event indicator `D_k`, or the survival time in the structural AFT model) — assumed from §17.4 on (p. 235 for IPW; p. 236 for g-formula; p. 240, Technical Point 17.3, for g-estimation). Confounding by age is foregrounded: "[o]lder people are more likely to quit smoking and also more likely to die" (p. 234).
- **Positivity** — assumed on p. 235 and p. 236.
- **Consistency** — assumed on p. 235 and p. 236, and used to replace the counterfactual time `T_i^a` by the actual survival time `T_i^A = T_i` in the structural AFT model (p. 238).

Additional survival-specific identification considerations:

- **Censoring as if randomly assigned, or adjustment for what it depends on.** In §17.3 the chapter shows that the fraction of uncensored survivors does not estimate the survival (p. 233-234). If the start of follow-up is as if randomly assigned, the censoring indicator is independent of both treatment and death time (p. 233). Often this cannot be assumed: calendar time may be associated with the outcome, and then "the above procedure will need to be adjusted for baseline calendar time" (p. 234). With a common administrative censoring time as the only source of censoring, as in the NHEFS example, the survival can be estimated simply by the fraction surviving (p. 232).
- **Correct model specification.** The chapter's procedure for IP weighted survival curves requires no misspecification of both the treatment model and the marginal hazards model (p. 235). The parametric g-formula requires no misspecification of the conditional hazards model (p. 237). G-estimation of the structural AFT model uses a logistic model for treatment (p. 239).
- **Selection bias from the hazard ratio** (Fine Point 17.2, p. 231). The hazard ratio at time `k + 1` compares treated and untreated survivors through `k`. Conditioning on survival (a collider `D_1` between `A` and `U`) will generally open the path `A → D_1 ← U → D_2` (Figure 17.3), inducing a non-causal association between `A` and `D_2` among those with `D_1 = 0` — built-in selection bias. In the chapter's words, this "does not happen if the survival curves are the same in the treated and the untreated, i.e., if there are no arrows from `A` into the indicators for the event" (p. 231). The chapter cites Hernán (2010) as describing an example of this problem (p. 231).

## Results

Worked NHEFS example (smoking cessation `A` on time to death `T`, 1629 individuals, 120-month follow-up; "for simplicity" the problem described in Fine Point 12.1 is ignored, p. 228 margin):

**Unadjusted analysis (§17.1-17.2):**

- 120-month survival: **76.2%** among quitters (`A = 1`) vs **82.0%** among non-quitters (`A = 0`) (p. 229).
- 120-month risk: **23.8%** among quitters vs **18.0%** among non-quitters (p. 229).
- Hazard at 120 months: **0%** among quitters (last death at 113 months) vs **1/986 = 0.10%** among non-quitters (p. 229).
- Log-rank test P-value: **0.005** (p. 229 margin).
- The hazard curves between 0 and 120 months "had roughly the shape of a letter M" (p. 229).

**IP weighting of marginal structural models (§17.4):**

- Stabilized weights `SW^A`: mean **1** (as expected), range **0.33 to 4.21** (p. 235).
- 120-month survival estimates: **80.7%** under smoking cessation (`a = 1`) and **80.5%** under no smoking cessation (`a = 0`); difference **0.2%** (95% confidence interval from **-4.1% to 3.7%** based on 500 bootstrap samples) (p. 235).
- The survival curve under treatment was lower than the curve under no treatment for most of the follow-up, but the maximum difference never exceeded **-1.4%** with a 95% confidence interval from **-3.4% to 0.7%** (p. 235; so printed, in the wiki's reading: it was never more than 1.4 percentage points lower).

**Parametric g-formula / standardization (§17.5):**

- 120-month survival estimates: **80.4%** under smoking cessation and **80.6%** under no smoking cessation; difference **0.2%** (95% confidence interval from **-4.6% to 4.1%**) (p. 237; the difference is printed without its sign, 80.4% minus 80.6% is -0.2%).
- The survival curve under treatment was lower during the entire follow-up; maximum difference never exceeded **-2.0%** (95% confidence interval from **-5.6% to 1.8%**) (p. 237; so printed, in the wiki's reading: it was never more than 2.0 percentage points lower).

**G-estimation of structural nested AFT models (§17.6):**

- G-estimate `ψ̂` from the rank-preserving structural AFT model `T^{a=0}_i = T_i \exp(\psi A_i)`: **-0.047** (95% confidence interval: **-0.223 to 0.333**) (p. 240; code: Program 17.5, p. 240 margin).
- Survival time ratio `exp(-ψ̂) = 1.05` "can be interpreted as the median survival time that would have been observed if all individuals in the study had received `a = 1` divided by the median survival time that would have been observed if all individuals in the study had received `a = 0`" (p. 240).
- The 95% CI limits correspond to the values `3.84` (`χ²` with one degree of freedom) of the estimating function (p. 240 margin).

**Substantive conclusion (IP weighting and standardization; the survival time ratio from g-estimation likewise "suggests little effect of smoking cessation `A` on the time to death", p. 240):** "after adjustment for the covariates `L` via IP weighting, we found little evidence of an effect of smoking cessation on mortality at any time during the follow-up" (p. 235). The chapter says the same of standardization, with "via standardization" in place of "via IP weighting" (p. 237).

**Table 17.1 — Illustrative example of selection bias from administrative censoring (§17.6, p. 239):**

|  | Type 1 | Type 2 | Type 3 |
|---|---|---|---|
| `T^{a=0}` | 36 | 72 | 108 |
| `T^{a=1}` | 24 | 48 | 72 |

Three individual types in a 60-month randomized experiment; treatment `A = 1` decreases survival time. Type 3 individuals are always administratively censored; type 2 deaths are observed only if assigned `A = 1` — restricting to uncensored individuals breaks exchangeability.

## Figures

> The figures of this book are not shown in this public edition, out of respect for the copyright of its authors and publisher. The captions are kept, and the figures can be seen in [the book itself](https://miguelhernan.org/whatifbook).

> **Caption provenance** — The source figures in *What If* carry only a bare label (e.g., "Figure 17.1"), with no descriptive caption. The chapter PDF used here prints neither the book's title and authors nor its year (2020, as in the citation key) nor the web address in the frontmatter. Where the italicized text under a figure below goes beyond that label, it is an **editorial description** composed from the diagram and the surrounding body text to aid understanding — not a verbatim source caption. The "Source:" line records where the figure is located in the book.

### Figure 17.1 (page 3)
*Kaplan-Meier survival curves for quitters (`A = 1`, lower dashed curve) and non-quitters (`A = 0`, upper solid curve) over 120 months of follow-up, unadjusted for confounders. The 120-month survival is 76.2% among quitters and 82.0% among non-quitters; log-rank test P-value = 0.005. Confounding by age "makes smoking cessation look bad" (p. 234). Source: Hernán & Robins (2020), What If, Ch 17, p. 229.* (figure not shown)

### Figure 17.2 (page 4)
*Causal diagram for survival analysis: treatment `A` affects event indicators `D_1` and `D_2` at times 1 and 2; unmeasured susceptibility factors `U` also affect `D_1` and `D_2`. The variable `U` represents generally unmeasured factors that increase susceptibility to the event of interest, which may themselves be time-varying (`U_0, U_1, ...`). Source: Hernán & Robins (2020), What If, Ch 17, p. 230.* (figure not shown)

### Figure 17.3 (page 5)
*Causal diagram showing built-in selection bias of hazard ratios: `D_1` is a collider on the path `A → D_1 ← U → D_2`. Conditioning on survival through time 1 (`D_1 = 0`) will generally open the non-causal path `A → D_1 ← U → D_2`, inducing a spurious association between treatment `A` and event `D_2` among survivors — the hazard ratio at time `k + 1` is therefore subject to selection bias. Source: Hernán & Robins (2020), What If, Ch 17, p. 231.* (figure not shown)

### Figure 17.4 (page 6)
*Parametrically estimated survival curves (smoothed via logistic hazards model) for quitters (`A = 1`, lower curve) and non-quitters (`A = 0`, upper curve) over 120 months, unadjusted for confounders. These are smooth versions of the Kaplan-Meier curves in Figure 17.1, obtained by fitting the logistic model for the hazard and multiplying one minus the estimated hazards. Source: Hernán & Robins (2020), What If, Ch 17, p. 232.* (figure not shown)

### Figure 17.5 (page 9)
*Causal diagram for confounded survival analysis: measured confounders `L` affect treatment `A`; unmeasured susceptibility factors `U` affect `L` and the event indicators. Under conditional exchangeability given `L`, positivity and consistency, the survival curves under treatment and under no treatment can be estimated via IP weighting (§17.4) and the parametric g-formula (§17.5). Source: Hernán & Robins (2020), What If, Ch 17, p. 235.* (figure not shown)

### Figure 17.6 (page 9)
*IP-weighted survival curves (marginal structural model) for counterfactual treatment `a = 1` (the lower curve for most of the follow-up) and `a = 0` over 120 months. After adjustment for confounders `L` via stabilized IP weights, the 120-month survival estimates are 80.7% under smoking cessation and 80.5% under no smoking cessation (difference 0.2%, 95% CI -4.1% to 3.7%). Little evidence of a causal effect of smoking cessation on mortality. Source: Hernán & Robins (2020), What If, Ch 17, p. 235.* (figure not shown)

### Figure 17.7 (page 10)
*Standardized (parametric g-formula) survival curves under treatment `a = 1` (lower curve) and `a = 0` (upper curve) over 120 months. After adjustment for confounders `L` via standardization, the 120-month survival estimates are 80.4% under smoking cessation and 80.6% under no smoking cessation (difference 0.2% as printed, without its sign; 95% CI -4.6% to 4.1%). The survival curve under treatment was lower during the entire follow-up but the maximum difference never exceeded -2.0% (so printed). Source: Hernán & Robins (2020), What If, Ch 17, p. 236 (numbers: p. 237).* (figure not shown)

## Limitations

Stated and structural caveats from the chapter:

1. **Hazard ratios are problematic as causal effect measures** (Fine Point 17.2, p. 231). Two properties: first, hazard ratios generally vary over time, and a single reported hazard ratio (usually from a Cox model assuming proportional hazards) is a weighted average that is hard to interpret (p. 231). Second, hazard ratios at `k + 1` compare survivors through `k`, with built-in selection bias when treatment and susceptibility factors `U` both affect survival — conditioning on the collider `D_1` will generally open the non-causal path `A → D_1 ← U → D_2`. In the chapter's example, in which treatment "kills all high-risk individuals by time `k` and has no effects on others", "the hazard ratio at `k + 1` will be less than 1 even though treatment is not beneficial for any individual" (p. 231). The book therefore privileges survival/risk over hazard ratios for causal inference.

2. **No satisfactory solution for competing events among the strategies described** (Fine Point 17.1, p. 228). In survival analyses, a competing event (e.g., death preventing stroke) can be treated as censoring (an attempt to simulate a population in which death from other causes is abolished or independent of the risk factors for stroke — hard to interpret, may not correspond to a meaningful estimand, may introduce selection bias under the null) or not (which sets time to event as infinite for those who die of other causes — hard to interpret, a non-null estimate may arise from a direct effect of treatment on death). Creating a composite event "effectively eliminates the competing events, but fundamentally changes the causal question" (p. 228); the estimate is again hard to interpret, because a non-null one may arise from an effect of treatment on either stroke or death (p. 228). Restricting the inference to the principal stratum of individuals "who would not die regardless of the treatment level they received" targets "a sort of local average effect", which makes both interpretation and valid estimation especially challenging (p. 228). "None of the above strategies provides a satisfactory solution to the problem of competing events" (p. 228). Young et al. (2019) are cited for a detailed description of approaches to handle competing events and their challenges; Stensrud et al. (2020, 2021) are cited separately for proposing an approach based on separable effects (Technical Point 23.3).

3. **Rare-event and model specification requirements for structural nested models** (Technical Point 17.2, p. 238). Structural CFT models require a "rare failure" assumption (for all values of the covariates `L`, the conditional cumulative probability of failure under all treatment values satisfies a particular type of rare failure assumption). CST models are best used when survival is "rare" because log-linear models do not naturally impose an upper limit of 1 on the survival (p. 237). AFT models are "[a] more general option" (p. 237), but their parameters "need to be estimated through search algorithms that are not guaranteed to find a unique solution"; this problem is "exacerbated for models with two or more parameters" `ψ` (p. 240). "As a result, the few published applications of this method tend to use simplistic AFT models that do not allow for the treatment effect to vary across covariate values" (p. 240).

4. **Structural nested models for survival have rarely been used in practice** (p. 240). Two obstacles with graduated severity: "[a] practical obstacle" is "the lack of user-friendly software"; "[a]n even more serious obstacle" is that the search algorithms for structural AFT models "are not guaranteed to find a unique solution" (general property, exacerbated for multiparameter models) (p. 240). The chapter notes this is "unfortunate because subject-matter knowledge (e.g., biological mechanisms) is easier to translate into parameters of structural AFT models than into those of structural hazards models" (p. 240).

5. **Logistic hazard model approximation** (Technical Point 17.1, p. 233). The coefficient of treatment in a logistic model without product terms between treatment and time approximates the log hazard ratio when the hazard at each time `k + 1` is small (rule of thumb: `Pr[D_{k+1} = 1 | D_k = 0, A] < 0.1` for all `k`). This can almost always be guaranteed by a time unit that is short enough (p. 233).

## Connections

Wikilinks to related vault pages (typed-verb syntax per Convention 3 where the starter set fits; bare wikilinks otherwise; the four under "Concepts / pitfalls" had no page yet on 2026-12-23):

Sister chapters (Part II g-methods applied to survival):

- [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) — §17.4 applies IP weighting of marginal structural models to survival; the treatment model and stabilized weight construction are "exactly the same as the one described in Chapter 12" (p. 235)
- [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md) — §17.5 applies the parametric g-formula / standardization to survival; the procedure "is analogous to the one described in Chapter 13" (p. 236 margin)
- [src-hernan-2020-what-if-ch14-g-estimation-of-structural-nested-models](src-hernan-2020-what-if-ch14-g-estimation-of-structural-nested-models.md) — §17.6 extends g-estimation from the structural nested mean model (weight-gain outcome) to the structural nested AFT model (survival outcome); without administrative censoring the g-estimation procedure "would be the same as we described in Section 14.5" (p. 239); with it, the procedure is modified via artificial censoring
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) — selection bias from conditioning on a collider (Fine Point 17.2 on hazard ratios; §17.6 on restriction to uncensored individuals)
- [src-hernan-2020-what-if-ch10-random-variability](src-hernan-2020-what-if-ch10-random-variability.md) — (vault-level cross-reference; ch17 does not explicitly cite ch10) distinction between estimand, estimator, and estimate; the survival difference is the estimate, the counterfactual contrast the estimand
- [src-hernan-2020-what-if-ch11-why-model](src-hernan-2020-what-if-ch11-why-model.md) — motivation for parametric modeling of hazards when nonparametric estimates are unstable (p. 231)
- [src-hernan-2020-what-if-ch1-a-definition-of-causal-effect](src-hernan-2020-what-if-ch1-a-definition-of-causal-effect.md) — counterfactual foundations (counterfactual outcomes, consistency)

Methods:

- [ip-weighting](../methods/ip-weighting.md) (uses) — used in §17.4 to weight the marginal structural hazards model
- [g-estimation](../methods/g-estimation.md) (uses) — used in §17.6 to estimate the structural nested AFT parameter
- [g-estimation](../methods/g-estimation.md) (uses) — AFT, CFT, and CST model classes for survival (§17.6, Technical Point 17.2)
- [g-formula](../methods/g-formula.md) (uses) — used in §17.5 as the parametric g-formula for survival

Identifying assumptions:

- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — assumed from §17.4 on; confounding by age explicitly discussed (p. 234)
- [positivity](../assumptions/positivity.md) (assumes)
- [consistency](../assumptions/consistency.md) (assumes) — used to replace `T_i^a` by `T_i^A = T_i` in the structural AFT model (p. 238)

Concepts / pitfalls:

- rank-preservation — the structural AFT model used in the chapter is rank-preserving (p. 238-239); "one should not generally use methods for causal inference that rely on it" (p. 239)
- selection-bias-hazard-ratio — Fine Point 17.2's built-in selection bias of hazard ratios, a survival-specific instantiation of collider bias
- competing-events — Fine Point 17.1 on competing events in survival analysis
- semiparametric-model — Fine Point 17.3 names the Cox proportional hazards model and the AFT model of Section 17.6 as semiparametric (agnostic about baseline hazard shape, p. 232)

## Common confusions

Four Disambiguation Dictionary rows apply directly, plus one confusion the chapter foregrounds:

**Existing rows applied:**

- **Conditional exchangeability (Hernán-Robins) vs No unmeasured confounding (Rubin)** — conditional exchangeability is assumed for all three g-methods applied to survival, for IP weighting and standardization together with positivity and consistency (p. 235-236, 240). §17.4 explicitly states "Let us assume that the treated (`A = 1`) and the untreated (`A = 0`) are exchangeable within levels of the `L` variables" (p. 235). The identification framework is the same Hernán-Robins conditional exchangeability as in Ch 12-14.
- **Conditional effect measure vs Marginal effect measure** — the chapter separates conditional and marginal survival curves. The g-formula first estimates **conditional** survivals `Pr[D_{k+1} = 0 | L = l, A = a]` within levels of `L`, then **standardizes** (averages) over `L` to obtain the **marginal** counterfactual survival `Pr[D^a_{k+1} = 0]` (p. 236). IP weighting directly targets the marginal quantity. The margin note on p. 236 recalls: "In Chapter 12 we referred to models conditional on all the covariates `L` as faux marginal structural models."
- **Estimand vs Estimator vs Estimate** — in the wiki's reading, the three are as follows. The **estimand** is the counterfactual survival contrast `Pr[D^{a=1}_{k+1} = 0]` vs `Pr[D^{a=0}_{k+1} = 0]` (or the survival time ratio `exp(-ψ)` for the AFT model). The **estimator** is the product of the conditional survivals from the IP-weighted hazards model, the average over `L` of such products in the parametric g-formula, or, for `ψ`, g-estimation. The **estimates** are the specific numbers (80.7% vs 80.5%; ψ̂ = -0.047).
- **Confounding vs Selection bias** — the chapter distinguishes two mechanisms across three contexts: (1) confounding by age motivates the need for g-methods ("Older people are more likely to quit smoking and also more likely to die. This confounding by age makes smoking cessation look bad", p. 234); (2) selection bias from conditioning on the collider `D_1` makes hazard ratios problematic (Fine Point 17.2, p. 231: "This apparent paradox is an example of selection bias due to conditioning on a post-treatment variable"); (3) selection bias from restricting to uncensored individuals breaks exchangeability in g-estimation ("This selection bias (Chapter 8) arises when treatment has a non-null effect on survival time", p. 239).

**Confusion surfaced by Ch 17 (expansion candidate):**

- **Hazard ratio vs survival/risk difference** — the chapter argues (Fine Point 17.2) that hazard ratios are problematic causal effect measures because of built-in selection bias from conditioning on a collider (survival through `k`) when treatment and susceptibility factors both affect survival, and because a single reported hazard ratio is a weighted average of the time-specific ones. The book's survival analyses "privilege survival/risk over hazard" (p. 229). This confusion between the hazard ratio as an effect measure and causal estimands defined on the survival/risk scale is a candidate for a Disambiguation Dictionary row but had no row on 2026-12-24.

## Quotes

> "In previous chapters we have been concerned with causal questions about the treatment effects on outcomes occurring at a particular time point. ... Many causal questions, however, are concerned with treatment effects on the time until the occurrence of an event of interest. ... This is an example of a *survival analysis*." (p. 227)

> "A frequent approach to quantify the treatment effect in survival analyses is to estimate the ratio of the hazards in the treated and the untreated, known as the *hazard ratio*. However, the hazard ratio is problematic for the reasons described in Fine Point 17.2. Therefore, the survival analyses in this book privilege survival/risk over hazard." (p. 229)

> "In our example, the 120-month survival estimates were 80.7% under smoking cessation and 80.5% under no smoking cessation; difference 0.2% (95% confidence interval from −4.1% to 3.7% based on 500 bootstrap samples). ... That is, after adjustment for the covariates `L` via IP weighting, we found little evidence of an effect of smoking cessation on mortality at any time during the follow-up." (p. 235)

> "In our example, the g-estimate `ψ̂` from the rank-preserving structural AFT model `T^{a=0}_i = T_i exp(ψA_i)` was −0.047 (95% confidence interval: −0.223 to 0.333). The number exp(−ψ̂) = 1.05 can be interpreted as the median survival time that would have been observed if all individuals in the study had received `a = 1` divided by the median survival time that would have been observed if all individuals in the study had received `a = 0`. This survival time ratio suggests little effect of smoking cessation `A` on the time to death." (p. 240)

> "As we said in Chapter 14, structural nested models, including AFT models, have rarely been used in practice. A practical obstacle for the implementation of the method is the lack of user-friendly software. An even more serious obstacle in the survival analysis setting is that the parameters of structural AFT models need to be estimated through search algorithms that are not guaranteed to find a unique solution." (p. 240)

## Open Questions

1. The **competing events problem** (Fine Point 17.1) is flagged as unresolved: "none of the above strategies provides a satisfactory solution" (p. 228). The chapter cites Young et al. (2019) for a detailed description of approaches to handle competing events, and Stensrud et al. (2020, 2021) for an approach based on separable effects (Technical Point 23.3). A future `[[wiki/pitfalls/competing-events]]` page should develop the formal framework and its implications for survival causal inference.

2. The **built-in selection bias of hazard ratios** (Fine Point 17.2) raises the question of when, if ever, the hazard ratio is a valid causal effect measure. The chapter's position is that survival/risk should be privileged; a future `[[wiki/pitfalls/selection-bias-hazard-ratio]]` or `[[wiki/comparisons/hazard-ratio-vs-survival-risk]]` page could formalize the conditions under which hazard ratios are interpretable (e.g., when there are no arrows from `A` to the event indicators, per p. 231).

3. The **structural nested AFT model** software gap ("lack of user-friendly software," p. 240) may have been partly addressed since publication. A survey of current R/Stata packages implementing g-estimation for AFT models would be useful for the `[[wiki/methods/g-estimation]]` page.

4. The relationship between **structural CFT, CST, and AFT models** (Technical Point 17.2) and the structural nested mean models of Ch 14 could be unified in a `[[wiki/methods/structural-nested-models]]` page. The chapter notes that for time-varying treatment, the CFT and CST model classes "can be viewed as a special case of the multivariate structural nested mean model (Robins 1994)" (Technical Point 17.2, p. 238).

5. The **artificial censoring** device (Technical Point 17.3) is the key innovation enabling g-estimation in the presence of administrative censoring. Its generalization to non-administrative censoring and time-varying treatments (Part III) is deferred — worth tracking as a forward reference to Ch 21 (the time-varying treatment analogue).

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-09: Figure-fidelity fixes from the vault-wide confirming audit (AI-side figure QC) — added a caption-provenance disclosure note (source figures are bare-label; the italic descriptions are editorial, not verbatim source captions). Substantive layer unchanged → status `audit-passed` preserved. Verification ladder: L3.
- 2026-06-09/10 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 4 fixes applied across multiple passes: (F01) attribution scope restored — "describing this problem" to "describing an example of this problem" per Fine Point 17.2; (F03) qualifier "possibly" restored in Technical Point 17.3 artificial censoring definition; (F04) notation corrected H(psi-dagger) to H(psi) per Technical Point 17.3's true-parameter notation; plural "survival analyses" restored in ## Quotes second block (source p. 229 uses plural). Final confirming re-audit: no deviations found; residual fixes + log consolidation in confirming round. status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-21 — [hardening-sweep] (full-80 batch2, audit-only — status stays ai-verified): clean. 3 blind finders (visual / structural / ref-provenance) returned 0 candidates; main-agent ch7-lesson spot-check confirmed the multi-year cite "Stensrud et al. (2020, 2021)" complete against source p.228 (+ "Young et al. (2019)" single-year), with no section/page cross-ref anomaly. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch2.md`.
- 2026-06-22 [stale-reverify / cross-verify]: full-range cross-verify (re-verify C; verifier codex(gpt-5.5); converged round 3). 3 fidelity fixes: (i) §Results "The survival curves (Figure 17.1) and hazard curves 'had roughly the shape of a letter M'" → "The hazard curves between 0 and 120 months 'had roughly the shape of a letter M'" (source p.229: only the hazard curves; survival curves are monotone and cannot be M-shaped); (ii) §Methods g-method section list "(§17.2, §17.4, §17.5, §17.6)" → "(§17.4, §17.5, §17.6)" — §17.2 ("From hazards to risks") is a hazard-to-survival setup section, not one of the three g-method applications; (iii) §Methods SNAFTM model `T^{a=1}_i / T^{a=0}_i = \exp(-\psi_1 a)` → `T^a_i / T^{a=0}_i = \exp(-\psi_1 a)` (source p.237: "Tia/Tia=0 = exp(−ψ1a)" with general `a`; the specific-a=1 numerator with a general-`a` exponent was internally inconsistent). Report: `_meta/audit-reports/2026-06-22-reverify-c-full-range.md`. Stays ai-verified.

</details>
