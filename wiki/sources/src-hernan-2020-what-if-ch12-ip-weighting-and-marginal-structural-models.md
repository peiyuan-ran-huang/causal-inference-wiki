---
title: "What If — Chapter 12: IP weighting and marginal structural models"
type: source
tags: [textbook-chapter, hernan-robins, what-if, causal-inference, IPW, MSM, g-methods]
created: 2026-05-06
last_updated: 2026-12-14
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-10
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-6)
cross_model_verified_on: 2026-12-14
sources: [hernan2020causalinferencewhat]
citation_key: hernan2020causalinferencewhat
study_design: textbook-chapter
paradigm: Robins
estimand: ATE
url: https://miguelhernan.org/whatifbook
chapter_pages: "163-174"
chapter_pdf_pages: "172-183"
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-14 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://miguelhernan.org/whatifbook)

# What If — Chapter 12: IP weighting and marginal structural models

## TL;DR

Chapter 12 introduces parametric IP weighting and marginal structural models (MSMs) as the working example for Part II's causal question — the average causal effect of smoking cessation on weight gain in NHEFS data. The chapter develops nonstabilized vs stabilized IP weights, MSMs for dichotomous and continuous treatments (plus a marginal structural logistic for a dichotomous outcome), effect modification within MSMs, and IP weighting for censoring. The headline estimate is that quitting smoking increases body weight by 3.4 kg (95% CI 2.4–4.5) before adjustment for censoring, and 3.5 kg (95% CI 2.5–4.5) after.

## Background

Part II of *What If* is organised around one causal question — the average causal effect of smoking cessation on weight gain — using data from 1566 NHEFS smokers aged 25–74 with a baseline visit (1971–75) and a follow-up visit (1982). Chapter 2 introduced IP weighting as a nonparametric method. Chapter 12 extends it to high-dimensional confounding by replacing the nonparametric stratum-counts with a parametric model for the propensity score `Pr[A=1|L]`.

Without adjustment, quitters gained `Ê[Y|A=1] = 4.5` kg vs `Ê[Y|A=0] = 2.0` kg in non-quitters — an associational difference of 2.5 (95% CI 1.7–3.4) that is expected to differ from the causal contrast `E[Y^{a=1}] - E[Y^{a=0}]` if quitters and non-quitters differ on characteristics that affect weight gain; they differ on age, sex, race, education, baseline weight, and smoking intensity (Table 12.1, p. 163). The 9 baseline covariates `L` are assumed sufficient to adjust for confounding.

## Methods

**Treatment, outcome, covariates** (pp. 163–164):

- `A = 1` if reported having quit smoking before the 1982 follow-up; `A = 0` otherwise.
- `Y` = body weight (kg) at follow-up minus body weight at baseline.
- `L` = vector of 9 baseline covariates: sex (0: male, 1: female), age (years), race (0: white, 1: other), education (5 categories), intensity and duration of smoking (cigarettes/day; years), physical activity in daily life (3 categories), recreational exercise (3 categories), weight (kg).

**Parametric IP weighting** (§12.2, pp. 164–166): a logistic regression for `Pr[A=1|L]` with linear and quadratic terms for the (quasi-)continuous covariates age, weight, intensity and duration of smoking, and no product terms. The estimated nonstabilized weights `W^A = 1/f(A|L)` ranged from 1.05 to 16.7 with mean 2.00. The IP-weighted (saturated) mean model `E[Y|A] = θ₀ + θ₁A` was fit by weighted least squares (§12.6, p. 172, later notes that the model actually fit was `E[Y|A, C = 0] = θ₀ + θ₁A`, restricted to individuals with `C = 0`); `θ̂₁ = 3.4` kg with conservative 95% CI 2.4–4.5 from the robust variance estimator.

**Stabilized IP weights** (§12.3, pp. 167–168): `SW^A = f(A)/f(A|L)`. The numerator `f(A)` is `Pr[A=1]` for quitters and `1 − Pr[A=1]` for non-quitters; `Pr[A=1]` was estimated nonparametrically as `403/1566` (equivalently, by a saturated intercept-only logistic model; p. 168). Stabilized weights ranged from 0.33 to 4.30 with mean 1.00; the point estimate was identical (`θ̂₁ = 3.4`, 95% CI 2.4–4.5) because the outcome model is saturated. Stabilized weights yield narrower CIs only when the IP-weighted model is *not* saturated.

**Marginal structural models** (§12.4, pp. 169–171): the saturated MSM `E[Y^a] = β₀ + β₁a` was estimated for the dichotomous treatment. For a continuous treatment "change in smoking intensity" (in the n=1162 subset who smoked ≤25 cigarettes/day at baseline), the non-saturated MSM `E[Y^a] = β₀ + β₁a + β₂a²` was estimated, requiring estimation of the conditional density `f(A|L)` (assumed Gaussian with constant variance). Estimates were `β̂₀ = 2.005`, `β̂₁ = -0.109`, `β̂₂ = 0.003`. A marginal structural logistic for death by 1992 returned causal odds ratio `exp(θ̂₁) = 1.0` (95% CI 0.8–1.4).

**Effect modification within MSMs** (§12.5, pp. 171–172): adding sex `V` to the model gives `E[Y^a|V] = β₀ + β₁a + β₂Va + β₃V`. With `V` the only effect-modifier candidate, `SW^A(V) = f(A|V)/f(A|L)` typically yields narrower CIs than `SW^A`. Conditioning on the full `L`, the stabilized weights `SW^A(L)` equal 1 and IP weighting is unnecessary: under conditional exchangeability the model is then the unweighted outcome regression, a "faux marginal structural model".

**IP weights for censoring** (§12.6, pp. 172–174): `W^{A,C} = W^A · W^C` with `W^C = 1/Pr[C=0|L,A]` for uncensored individuals (`W^C = 0` for censored). Stabilized variant `SW^{A,C} = SW^A · SW^C` had range 0.35–4.09, mean 1.00; estimated `θ̂₁ = 3.5` kg (95% CI 2.5–4.5).

## Identification

Identification of `E[Y^{a=1}] - E[Y^{a=0}]` via IP weighting rests on three standard identifiability conditions (stated here in Hernán-Robins notation; conditional exchangeability has a Hernán-Robins phrasing whose Rubin alternative "no unmeasured confounding" is documented in vault `CLAUDE.md` § Disambiguation Dictionary; pseudo-population properties underlying IP weighting are established in Technical Point 2.3):

1. **Conditional exchangeability** `Y^a ⫫ A | L` for both `a = 0, 1` — the 9 measured baseline covariates are sufficient to adjust for confounding (p. 164).
2. **Positivity** — `Pr[A = a | L = l] > 0` for every `l` with `Pr[L = l] > 0` (the standard formulation from Chapter 3; this chapter states the condition in words, Fine Point 12.2). The chapter explicitly notes a structural vs random violation distinction (Fine Point 12.2, p. 169): structural zeroes preclude population-level inference; random zeroes can be smoothed over with parametric models, with the effective assumption of random nonpositivity.
3. **Consistency** — invoked by the chapter (pp. 171, 173) without restating it; the general condition from Chapter 3 (see [consistency](../assumptions/consistency.md)) is that the version of treatment received determines the observed outcome.

For the censoring extension (§12.6, p. 173), identification of `E[Y^{a, c=0}]` additionally requires joint exchangeability `Y^{a, c=0} ⫫ (A, C) | L` and joint positivity for `(A=a, C=0)`. The chapter flags that conditional independence may fail when components of `L` are themselves affected by `A` (Figure 8.4; Part III provides alternative exchangeability conditions for this case (see p. 173)).

Variance is conservatively bounded via the robust variance estimator standardly available for GEE-style models; alternatives are nonparametric bootstrap or analytic derivation (p. 166).

## Results

Verbatim point estimates and 95% confidence intervals from the chapter:

| Estimator | Estimate (kg) | 95% CI | Section |
|---|---|---|---|
| Crude associational difference `E[Y\|A=1] - E[Y\|A=0]` | 2.5 | 1.7, 3.4 | §12.1 (p. 163) |
| IP-weighted (nonstabilized `W^A`) `θ̂₁` | 3.4 | 2.4, 4.5 | §12.2 (p. 166) |
| IP-weighted (stabilized `SW^A`) `θ̂₁` | 3.4 | 2.4, 4.5 | §12.3 (p. 168) |
| Continuous treatment MSM, `E[Y^{a=20}] - E[Y^{a=0}]` | -1.1 | (not reported in chapter as CI; component CIs: 2.0 [1.4, 2.6] and 0.9 [-1.7, 3.5]) | §12.4 (p. 171) |
| Marginal structural logistic, causal OR for death `exp(θ̂₁)` | 1.0 (odds ratio, no unit) | 0.8, 1.4 | §12.4 (p. 171) |
| Effect-modification by sex `θ̂₂` | (not reported as point) | -2.2, 1.9 | §12.5 (p. 172) |
| IP-weighted (`SW^{A,C}` adjusting for censoring) `θ̂₁` | 3.5 | 2.5, 4.5 | §12.6 (p. 174) |

Weight summary statistics:

| Weight | Range | Mean |
|---|---|---|
| `W^A` (nonstabilized) | 1.05 – 16.7 | 2.00 |
| `SW^A` (stabilized) | 0.33 – 4.30 | 1.00 |
| `SW^A` (continuous treatment) | 0.19 – 5.10 | 1.00 |
| `SW^{A,C}` (joint with censoring) | 0.35 – 4.09 | 1.00 |

Censoring imbalance: 5.8% of quitters vs 3.2% of non-quitters censored; mean baseline weight 76.6 kg in censored vs 70.8 kg in uncensored (p. 173).

## Figures

> The figures of this book are not shown in this public edition, out of respect for the copyright of its authors and publisher. The captions are kept, and the figures can be seen in [the book itself](https://miguelhernan.org/whatifbook).

### Figure 12.1 (page 6)
*Figure 12.1. Source: Hernán & Robins (2020), What If Ch12 Ip Weighting And Marginal Structural Models, p.168.* (figure not shown)

### Table 12.1 (page 1)
*Table 12.1. Source: Hernán & Robins (2020), What If Ch12 Ip Weighting And Marginal Structural Models, p.163.* (figure not shown)

## Limitations

Five limitation themes emerge from the chapter's scattered caveats (wiki-author organization for clarity; the chapter itself does not enumerate them as a numbered list. [Editorial: per [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md), §13.5 of Ch 13 later regroups validity threats under three classes: identifiability conditions, measurement error, and model misspecification.]):

1. **Model misspecification** of `Pr[A=1|L]`: parametric restriction (logistic with linear+quadratic continuous covariates, no product terms) may bias `θ̂₁` (p. 167). Robust-variance CIs are conservative under correct specification but may undercover under misspecification.
2. **Random vs structural positivity violations** (Fine Point 12.2, p. 169): the example has empirical zero cells (4 white women aged 66, none quit). Parametric smoothing implicitly assumes random nonpositivity.
3. **Continuous treatments** (§12.4, p. 170): IP weighting for continuous treatments "will often be dangerous" because "pdfs are generally hard to estimate, particularly when L is high-dimensional with continuous components". The assumed constant variance (homoscedasticity) seemed reasonable after inspecting a residuals plot, and other choices of distribution gave similar estimates (margin note, p. 170). The separate caution that effect estimates may be sensitive to the density model is on p. 171 (see Quotes).
4. **Selection bias from misalignment of treatment and eligibility at start of follow-up** (Fine Point 12.1, p. 164): the example violates a target-trial principle by selecting on respondents to the 1982 survey — an event after treatment start. The authors ignore the issue to keep the analysis simple, noting that "didactic convenience would not be a good excuse to avoid dealing with this bias in real life"; the selection bias can be handled through sensitivity analysis (Hernán et al. 2008, Appendix 3).
5. **Joint exchangeability for censoring** (§12.6, p. 173): when `L` is affected by `A`, conditional independence `Y^{a,c=0} ⫫ (A,C) | L` does not generally hold; the chapter defers the resolution to Part III (alternative exchangeability conditions in Part III).

## Connections

Wikilinks to related vault pages (typed-verb syntax per v1.2 where the starter set fits cleanly; bare wikilinks otherwise; some targets are forward-looking and not yet authored):

- [ip-weighting](../methods/ip-weighting.md) (uses) — primary method this chapter operationalizes
- [marginal-structural-models](../methods/marginal-structural-models.md) (uses) — model class introduced here
- horvitz-thompson-estimator (uses) — for binary `A`, the IP weighted least squares estimate is a modified Horvitz-Thompson estimator, the Hajek estimator (Technical Point 12.1, p. 166)
- hajek-estimator (uses) — the variant the chapter prefers in practice because, unlike the Horvitz-Thompson estimator, it is guaranteed to lie between 0 and 1 for dichotomous Y (Technical Point 12.1, p. 166)
- [g-formula](../methods/g-formula.md) — alternative complementary estimator; per [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md) (its Quotes, p. 181), Ch 13 recommends using both: "Often there is no need to choose between IP weighting and the parametric g-formula. When both methods can be used to estimate a causal effect, just use both methods." (verb dropped per L4 QC: v1.2 starter set lacks a "complements" verb; recapitulates Ch 22 verb-fix; flag for Phase 1 verb-set review at 30-paper boundary)
- [propensity-score](../methods/propensity-score.md) (uses) — `Pr[A=1|L]` is the propensity score (p. 165)
- [g-estimation](../methods/g-estimation.md) — sister g-method, not discussed in this chapter (verb dropped per L4 QC Round 2 — sister-method cross-reference, not a dependency)

Identifying assumptions:

- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — `Y^a ⫫ A | L`
- [positivity](../assumptions/positivity.md) (assumes) — `Pr[A=a|L]>0`
- [consistency](../assumptions/consistency.md) (assumes) — version-of-treatment

Concepts:

- pseudo-population (uses) — IP weighting's mechanism
- [confounding](../concepts/confounding.md) (uses)
- [selection-bias](../concepts/selection-bias.md) (uses) — central to §12.6 censoring extension
- effect-modification (uses) — §12.5

Pitfalls:

- positivity-violations — surfaced via structural vs random distinction (Fine Point 12.2)
- continuous-treatment-density-sensitivity — surfaced via §12.4 caveat
- treatment-eligibility-misalignment — surfaced via Fine Point 12.1, citing Hernán et al. 2016 specifically for the misalignment problem (FP 12.1 separately cites Hernán et al. 2008 Appendix 3 for the example's sensitivity-analysis remedy — see Limitations item 4)

Sister chapters:

- [src-hernan-2020-what-if-ch1-a-definition-of-causal-effect](src-hernan-2020-what-if-ch1-a-definition-of-causal-effect.md)
- [src-hernan-2020-what-if-ch22-target-trial-emulation](src-hernan-2020-what-if-ch22-target-trial-emulation.md)

## Common confusions

Three rows from the vault Disambiguation Dictionary apply directly:

- **Conditional exchangeability (Hernán-Robins) vs No unmeasured confounding (Rubin)** — §12.2 (p. 164) writes the conditional independence as `Y^a ⫫ A | L`, the canonical Hernán-Robins phrasing. Per the Dictionary row (not this chapter), it is operationally equivalent to Rubin's "no unmeasured confounding" but paradigm-distinct in notation; the wiki canonical page is `[[wiki/assumptions/conditional-exchangeability]]`.
- **Propensity score matching (PSM) vs Inverse probability weighting (IPW)** — `Pr[A=1|L]` is named the propensity score in the chapter (margin note, p. 165, with forward reference to Ch 15 for propensity scores). Per the Dictionary row (not this chapter), PSM resamples (matches treated to control on the propensity score); IPW reweights — different mechanics on the same nuisance object.
- **Confounding vs Selection bias** — §12.6 introduces selection bias from censoring as a *distinct* mechanism requiring its own weighting (`W^C`). The chapter explicitly contrasts the two: confounding adjusted via `W^A`, selection bias adjusted via `W^C`; joint adjustment via `W^{A,C}`.

## Quotes

> "The IP weights `W^A = 1/f(A|L)` are referred to as nonstabilized weights, and the IP weights `SW^A = f(A)/f(A|L)` are referred to as stabilized weights. The mean of the stabilized weights is expected to be 1 because the size of the pseudo-population equals that of the study population." (p. 168)

> "Unfortunately, even under the null, selecting only uncensored individuals for the analysis is expected to induce bias when C is either a collider on a pathway between treatment A and the outcome Y, or the descendant of one such collider." (§12.6, p. 172)

> "If the investigator chooses to include all variables L in the marginal structural model, the stabilized weights `SW^A(L)` equal 1 and IP weighting is unnecessary because, under conditional exchangeability, the marginal structural model is then the (unweighted) outcome regression model that serves to fully adjust for all confounding by L (see Chapter 15). For this reason, in a slightly humorous vein, we refer to a marginal structural model that conditions on all variables L needed for exchangeability as a faux marginal structural model." (p. 172)

> "One should be careful when using IP weighting for continuous treatments because the effect estimates may be exquisitely sensitive to the choice of the model or algorithm used to estimate the conditional density `f(A|L)`." (p. 171)

> "Every time we use parametric estimation of IP weights in the presence of zero cells—like we did in estimating `θ̂₁ = 3.4`—, we are effectively assuming random nonpositivity." (p. 169)

## Open Questions

1. The "faux MSM" remark (p. 172) deserves expansion in the future `[[wiki/methods/marginal-structural-models]]` page — it is the cleanest available exposition of the equivalence between full-`L`-conditioning IPTW and ordinary outcome regression.
2. The chapter uses "conservative" robust-variance CIs as default and dismisses analytic / bootstrap alternatives as effort-prohibitive (p. 166). Worth a separate methodological page comparing the three when the wiki reaches that depth.
3. The marginal structural logistic for death (p. 171) reports `OR = 1.0 (0.8, 1.4)` — direction-of-effect language is preserved verbatim ("causal odds ratio"). I did not notice an explicit non-collapsibility caveat for ORs in MSMs at this point in the chapter, but the ingest mantra audit did not perform a full-chapter grep for "collapsib*" so the absence is a hedged observation, not a confirmed gap. Pitfall page candidate: `[[wiki/pitfalls/non-collapsibility-of-odds-ratio]]`.
4. Continuous-treatment caveat (p. 171): the "exquisitely sensitive" warning suggests a sensitivity-analysis pattern worth proceduralizing for the future continuous-treatment IPTW page.
5. Cross-reference to Imai & Ratkovic 2015, Wang & Zubizarreta 2020, Kallus & Santacatterina 2018, Avagyan & Vansteelandt 2021 (p. 171) — the chapter signals these as the active research frontier on stable IP weight estimation. Worth a `[[wiki/syntheses/stable-ip-weight-estimation-2015-2021]]` synthesis page eventually.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-09: Figure-fidelity fixes from the vault-wide confirming audit (AI-side figure QC) — corrected figure-caption attribution to credit co-author Robins (1 caption); removed leftover page-adjacency heuristic annotations from 1 caption. Substantive layer unchanged → status `audit-passed` preserved. Verification ladder: L3.
- 2026-06-09 — [table-backfill]: Backfilled 1 Docling-detected-but-not-copied table (Table 12.1 p.1, baseline characteristics by treatment) as a PNG render → `curated/`; added the `## Figures` entry + `manifest.json` `figures[]` entry (Convention 11 v2.3 dropped-table-backfill case). Rendered from the Docling element bbox via PyMuPDF (BOTTOMLEFT→top-left clip); each numeric cell cross-checked ≥2× (Docling grid + visual render + pdftotext) plus an independent Opus image-correspondence subagent check. Content augmentation — `status` stays `audit-passed`; `last_updated` → 2026-06-09. Verification ladder: L3.
- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 7 fixes applied: replaced editorial "g-methods for time-varying confounding" gloss with source-faithful "alternative exchangeability conditions" in Identification and Limitations (CH12-D3-01); corrected inflated "full identifiability proof" to "pseudo-population properties" for TP 2.3 (CH12-D3-02); replaced "implicit" with "effective" to match source's "effectively assuming" (CH12-D4-01); tagged out-of-source Ch 13 §13.5 cross-reference as [Editorial] (CH12-D3-03); restored closed em-dashes in verbatim quote (CH12-D2-01); added hat notation Ê to sample estimates in Background (CH12-D1-01); corrected manifest figures[0].filename from raw/ to curated/ path to match wiki ## Figures reference and figures[1] convention (CH12-D7-01); residual fixes + log consolidation in confirming round. status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-21 — [hardening-sweep] (full-80 batch1, audit-only — status stays ai-verified): clean. 3 blind finders (visual / structural / ref-provenance) returned 0 candidates; main-agent ch7-lesson spot-check (multi-year-cite completeness + section cross-refs) found no fidelity error. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch1.md`.

</details>
