---
title: "What If — Chapter 13: Standardization and the parametric g-formula"
type: source
tags: [textbook-chapter, hernan-robins, what-if, causal-inference, g-formula, standardization, doubly-robust, AIPW, TMLE]
created: 2026-05-07
last_updated: 2026-06-12
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-09
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources: [hernan2020causalinferencewhat]
citation_key: hernan2020causalinferencewhat
study_design: textbook-chapter
paradigm: Robins
estimand: ATE
url: https://miguelhernan.org/whatifbook
chapter_pages: "175-186"
chapter_pdf_pages: "184-195"
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://miguelhernan.org/whatifbook)

# What If — Chapter 13: Standardization and the parametric g-formula

## TL;DR

Chapter 13 introduces **parametric standardization** as the second working tool of Part II (after IP weighting in Ch 12) for the same NHEFS smoking-cessation/weight-gain example. Standardization fits an outcome model `E[Y|A,C=0,L]`, predicts counterfactual outcomes for each individual under treatment and no-treatment scenarios, and averages over the empirical distribution of `L`. The chapter calls this the **plug-in g-formula estimator** and, when fit parametrically, the **parametric g-formula** — a method first described by Robins (1986). Headline estimate: quitting smoking increases body weight by **3.5 kg (95% CI: 2.6, 4.5)** at the end of §13.3 (and §13.4 then notes this matches the IP-weighted estimate to one decimal place). §13.4 then introduces **doubly-robust estimation** (Fine Point 13.2 plug-in form; Technical Point 13.2 augmented IP-weighted form / AIPW; Technical Point 13.3 connection to TMLE). §13.5 closes Part II with three classes of validity threat: identifiability conditions, measurement error, and model misspecification.

## Background

Part II of *What If* is organised around the same causal question as Ch 12 — the average causal effect of smoking cessation on weight gain — using NHEFS data on **1629** cigarette smokers aged 25–74 (1566 uncensored at the 1982 follow-up; 403 quitters / 1163 non-quitters who were also uncensored). Ch 2 introduced standardization as a **nonparametric** tool (computing within-stratum means and re-weighting by `Pr[L=l]` from a small contingency table). Ch 13 extends it to the high-dimensional `L` of the smoking example (9 covariates, some continuous → "millions of strata"), where nonparametric stratum-specific estimates are infeasible, by replacing the within-stratum nonparametric mean with a parametric outcome model.

The chapter situates standardization as the methodological twin of IP weighting from Ch 12: both rest on the same identifiability conditions (conditional exchangeability, positivity, consistency given `L`), but they place modelling assumptions on different objects — IP weighting models the **treatment** distribution `Pr[A=a,C=0|L]`; standardization models the **outcome** conditional mean `E[Y|A,C=0,L]` (p. 179).

## Methods

**Treatment, outcome, covariates, censoring** (p. 175, identical to Ch 12):

- `A = 1` if reported having quit smoking before the 1982 follow-up; `A = 0` otherwise.
- `Y` = weight change (kg) from baseline (1971–75) to 1982 follow-up.
- `C = 0` if uncensored (weight measured at follow-up); `C = 1` otherwise.
- `L` = 9 baseline covariates: sex, age, race, education (5 categories), intensity of smoking (cigarettes/day), duration of smoking (years), physical activity (3 categories), recreational exercise (3 categories), baseline weight (kg).

**Standardization estimand** (§13.1, p. 175):

The chapter targets `E[Y^{a=1,c=0}] − E[Y^{a=0,c=0}]`, the difference in mean weight gain that would have been observed if everybody had been treated and uncensored versus untreated and uncensored. This is the same estimand as Ch 12.

**4-step plug-in procedure for the standardized mean** (§13.3, p. 178; demonstrated first on the toy 20-row Table 2.2 dataset, then applied to NHEFS):

1. **Expansion of dataset** — copy the analytic dataset three times (3 blocks of `n` rows each). Block 1 = original data. Block 2 = set `A = 0` for all individuals (and delete `Y`). Block 3 = set `A = 1` for all individuals (and delete `Y`).
2. **Outcome modelling** — fit a regression model for `E[Y|A,C=0,L]` using only block 1 (where `Y` is observed). For NHEFS: linear regression with `A`, the 9 covariates, **linear and quadratic terms** for the four (quasi-)continuous covariates (age, weight, intensity, duration), and a **product term `A × intensity`** (p. 177, code Program 13.1). Blocks 2 and 3 contribute no parameter estimates because their `Y` is missing.
3. **Prediction** — use the fitted model to predict `Y` for every row in blocks 2 and 3. Block 2 yields predicted counterfactual outcomes under `A = 0`; block 3 under `A = 1`.
4. **Standardization by averaging** — compute the average predicted value across block 2 (= standardized mean in untreated) and across block 3 (= standardized mean in treated). The empirical distribution of `L` does the standardizing because every individual contributes one row per block, so re-weighting by `Pr[L = l]` happens implicitly.

**Why this works** (p. 178): the weighted mean `Σ_l E[Y|A=a,C=0,L=l] · Pr[L=l]` equals the double expectation `E[E[Y|A=a,C=0,L]]`. Averaging predicted values over all individuals is a Monte-Carlo evaluation of the outer expectation under the empirical distribution of `L`. No explicit estimate of `Pr[L=l]` is needed (p. 181, side margin: Robins' generalization to time-varying treatments is named the **g-computation algorithm formula**, abbreviated **g-formula**; the book avoids "g-computation" because it is "frequently confused with g-estimation" of Ch 14).

**Bootstrap for the 95% CI** (Technical Point 13.1, p. 180): 1000 nonparametric bootstrap samples of size `n = 1629` (with replacement); compute the standardized mean difference in each; take the standard deviation of the 1000 estimates as the SE estimate; form a Wald 95% CI as `estimate ± 1.96 × SE` under normal approximation. Published applications are commonly based on only 200–500 bootstrap samples; "bag of little bootstraps" (Kleiner et al. 2014) is referenced as a faster alternative for very large datasets.

## Identification

Standardization shares the **three standard identifiability conditions** with IP weighting (stated here in Hernán-Robins notation; see CLAUDE § Disambiguation Dictionary for the alternative phrasing in the Rubin paradigm):

- **Conditional exchangeability**: `Y^{a,c=0} ⫫ (A,C) | L` — quitters and non-quitters are exchangeable conditional on the 9 measured covariates `L` (§13.5, p. 182, references Fine Point 14.2 as a forward reference when discussing validity of this assumption).
- **Positivity**: `Pr[A=a,C=0|L=l] > 0` for all `l` with `Pr[L=l] > 0`. Fine Point 13.1 (p. 176) clarifies the differential impact of positivity violations on IP weighting versus standardization — see Limitations item 2 for detail.
- **Consistency**: well-defined treatment-version (the chapter explicitly notes, p. 182, that there are "multiple versions" of both quitting (progressive vs abrupt) and not-quitting (intensity-changing); the analysis estimates an effect under a "somewhat vague hypothetical intervention" that randomly assigns versions with their actual frequencies in the study population).

The chapter explicitly refers to Technical Point 2.3 (p. 176, side margin) for the proof that, under conditional exchangeability + positivity + consistency, the standardized mean equals the counterfactual mean `E[Y^{a,c=0}]`. The censoring extension is described as "trivial: just replace `A = a` by `(A = a, C = 0)` in the proof and definitions" (p. 176, side margin).

## Results

Worked example on the NHEFS sample (n = 1629; 1566 uncensored; 403 uncensored treated, 1163 uncensored untreated):

- **Predicted counterfactual mean weight gains** (averaging predicted values across blocks 2 and 3 of the expanded dataset):
  - Standardized mean in the untreated `Σ_l E[Y|A=0,C=0,L=l] · Pr[L=l] = 1.66 kg` (p. 179).
  - Standardized mean in the treated `Σ_l E[Y|A=1,C=0,L=l] · Pr[L=l] = 5.18 kg` (p. 179).
- **Estimated average causal effect**: `5.18 − 1.66 = 3.5 kg` (rounded to one decimal place) (p. 179).
- **95% confidence interval** (1000 nonparametric bootstrap samples, normal-approximation Wald): "(2.6, 4.5)" verbatim at the end of §13.3 (p. 179) — but §13.5 (p. 181) restates the same headline as `3.5 kg (95% confidence interval: 2.5, 4.5)`. The lower bound differs across sections: **2.6 in §13.3 vs 2.5 in §13.5** — this discrepancy is internal to the textbook (likely a rounding/edition inconsistency); both values are preserved here verbatim per Tier 1 Q5 quantitative-fidelity rule.
- **Sanity check on the outcome model** (p. 177): the mean of predicted weight-gain values across the original sample (block 1) was `2.6 kg`, equal to the observed mean — a basic calibration check. Predicted values ranged from `−41.3` to `48.5` kg across covariate combinations. The chapter offers a specific case as illustration: an individual with covariate profile `{non-quitter, male, white, age 26, college dropout, 15 cigarettes/day, 12 years of smoking habit, moderate exercise, very active, weight 112 kg}` (the "individual with unique identifier 24770" in NHEFS) had a predicted mean weight gain of `0.34 kg`.
- **Counterfactual means under universal scenarios** (§13.5, p. 181): `5.2 kg` mean weight gain if everybody had quit smoking; `1.7 kg` if nobody had quit. The difference rounds to the headline 3.5 kg.

The §13.4 conclusion (p. 180, after the Technical Point 13.1 box): "After rounding to one decimal place, the estimated weight gain due to smoking cessation was 3.5 kg regardless of whether we fit a model for treatment `A` (IP weighting) or for the outcome `Y` (standardization)."

**Doubly-robust extensions** (§13.4 + Fine Point 13.2 + Technical Points 13.2–13.3):

- **Doubly-robust plug-in estimator** (Fine Point 13.2, p. 182; Bang and Robins 2005): fits a single outcome regression with an extra covariate `R`, where `R = W^A` if `A = 1` and `R = −W^A` if `A = 0`, and `W^A = 1 / f(A|L)`. The estimator is consistent for the ATE under exchangeability + positivity if **either** the treatment model **or** the outcome model is correctly specified.
- **Augmented IP-weighted (AIPW) estimator** (Technical Point 13.2, p. 184; Robins et al. 1994; Robins and Ritov 1997): writes the doubly-robust estimator as a Horvitz-Thompson IP-weighted estimator corrected by a function of the outcome model. Has the **second-order bias** property — the bias depends on the *product* of estimation errors in the treatment and outcome models — which licenses the use of **machine-learning estimators** for both nuisance models in high-dimensional settings (Ch 18 forward reference).
- **Connection to TMLE** (Technical Point 13.3, p. 185): the doubly-robust plug-in estimator is a **targeted minimum loss-based estimator (TMLE)**, also known as a **targeted maximum likelihood estimator** (p. 185 verbatim synonym), in the nomenclature later introduced by van der Laan and Rubin (2006), via the score equation jointly cited to (Robins 1999; Bang and Robins 2005; Scharfstein et al. 1999), with `{I(A=1) − I(A=0)} / f(A|L)` as the "clever covariate". A 2-clever-covariate variant (Scharfstein et al. 1999; Bang and Robins 2005) gives doubly-robust plug-in estimators of `E[Y^{a=1}]` and `E[Y^{a=0}]` separately, not just of the contrast.

## Figures

### Second block — All untreated (page 4)
*[Figure omitted from the reader edition; see the original source.]* Second block: All untreated
*"Second block: All untreated" — un-numbered margin table (§13.3 g-formula worked example). Source: Hernán & Robins (2020), What If Ch13 Standardization And The Parametric G-Formula, p.4.*

### Third block — All treated (page 4)
*[Figure omitted from the reader edition; see the original source.]* Third block: All treated
*"Third block: All treated" — un-numbered margin table (§13.3 g-formula worked example). Source: Hernán & Robins (2020), What If Ch13 Standardization And The Parametric G-Formula, p.4.*

## Limitations

§13.5 (pp. 181–183) frames the validity threats explicitly under three classes (verbatim chapter taxonomy, not wiki-author synthesis):

1. **Identifiability conditions** (Ch 3): conditional exchangeability, positivity, and consistency must hold. The chapter flags concrete concerns — unmeasured confounding (Ch 7) or selection bias (Ch 8, Fine Point 12.2) breaks exchangeability; the small subgroups in NHEFS pose positivity concerns (cf. Ch 12 Fine Point 12.2's "4 white women aged 66, none quit"); the "multiple versions" of quitting and not-quitting weaken consistency to a vague hypothetical intervention.
2. **Measurement** (Ch 9): all variables (`A`, `Y`, `L`) must be correctly measured. "In practice, some degree of mismeasurement of most variables is unavoidable" (p. 182).
3. **Model misspecification** (Ch 11): all parametric models in the analysis must be correctly specified. The chapter notes that misspecification has effects similar to confounder mismeasurement — for example, if the true functional form of age in the treatment model is a complex polynomial rather than the parabola used, IP weighting "would not fully adjust for confounding" (pp. 182-183).

The chapter foregrounds two structural caveats that cut across these classes:

- **Structural positivity** (Fine Point 13.1, p. 176): when `Pr[A=a|L=l] = 0` and `Pr[L=l] > 0`, both IP weighting and standardization are formally undefined. Standardization can extrapolate via parametric smoothing across the empty stratum, but this introduces bias that nominal 95% CIs will not cover. The standard error of the treatment effect is generally smaller for standardization than for IP weighting under positivity violations, but "the difference in the biases may swamp the differences in standard errors" (p. 176).
- **Empirical untestability of identifying assumptions** (p. 182–183): "These conditions are not empirically testable because we lack of data on the distribution of the counterfactual outcomes." The chapter prescribes sensitivity analyses to explore robustness — citing negative outcome controls (Technical Point 7.5), g-estimation (Fine Point 14.2), selection-bias sensitivity (Fine Point 12.1), model-misspecification sensitivity (§11.5), quantitative bias analysis (Fine Point 10.2), and IV (Ch 16) as alternative-assumption analyses. Proximal causal inference (Technical Point 7.3) and the front-door criterion (Technical Point 7.4) are noted as alternative identification strategies under unmeasured confounding.

A methodological caveat on dependence on intervention specification (cited from Hernán 2016, p. 182 side margin): the numerical estimate depends on the exact intervention being emulated — important when estimates are used to guide policy or clinical decisions.

## Connections

Wikilinks to related vault pages (typed-verb syntax per v1.2 where the starter set fits cleanly; bare wikilinks otherwise; some targets are forward-looking and not yet authored):

Primary methods:

- standardization-g-formula (uses) — primary method this chapter operationalizes; identical to "plug-in g-formula estimator" in this chapter's vocabulary
- parametric-g-formula (uses) — when the conditional means are estimated parametrically
- [ip-weighting](../methods/ip-weighting.md) — sister method from Ch 12; §13.4 explicitly recommends using both: "Often there is no need to choose between IP weighting and the parametric g-formula. When both methods can be used to estimate a causal effect, just use both methods." (verb dropped: v1.2 starter set lacks a "complements" verb; recapitulates Ch 12 / Ch 22 verb-fix; flag for Phase 1 verb-set review at 30-paper boundary)
- doubly-robust-estimation (uses) — Fine Point 13.2 + Technical Points 13.2–13.3
- augmented-ip-weighting (uses) — AIPW estimator (Technical Point 13.2, Robins et al. 1994)
- tmle (uses) — targeted minimum loss-based estimator (Technical Point 13.3, van der Laan and Rubin 2006); plug-in form is TMLE with a clever-covariate construction
- bootstrap — Technical Point 13.1, used here for variance estimation (verb omitted: bootstrap is a tool *applied alongside* the substantive estimator, not a treatment dependency)
- g-estimation — Ch 14 forward reference; chapter explicitly distinguishes "g-formula" vocabulary from "g-estimation"

Identifying assumptions:

- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — `Y^{a,c=0} ⫫ (A,C) | L`
- [positivity](../assumptions/positivity.md) (assumes) — `Pr[A=a,C=0|L]>0`; structural variant defined in Fine Point 13.1
- [consistency](../assumptions/consistency.md) (assumes) — well-defined treatment-version

Concepts:

- empirical-distribution (uses) — averaging predicted values over the sample replaces explicit estimation of `Pr[L=l]`
- structural-positivity — Fine Point 13.1 distinguishes structural from random positivity violations and their differential impact on IPW vs standardization
- [confounding](../concepts/confounding.md) (uses)
- [selection-bias](../concepts/selection-bias.md) (uses) — listed in §13.5 as a Ch-8 cross-reference within the identifiability class

Pitfalls:

- positivity-violations — both structural (Fine Point 13.1) and the resulting bias in standardization's parametric extrapolation
- model-misspecification — §13.5 third validity class
- intervention-specification-ambiguity — Hernán 2016 citation, p. 182; estimates depend on the precise hypothetical intervention

Sister chapters:

- [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) — IP weighting twin; same NHEFS example, same identifiability conditions, complementary modelling target
- [src-hernan-2020-what-if-ch22-target-trial-emulation](src-hernan-2020-what-if-ch22-target-trial-emulation.md) — TTE chapter where standardization and IPW are deployed within a target-trial framework
- [src-hernan-2020-what-if-ch1-a-definition-of-causal-effect](src-hernan-2020-what-if-ch1-a-definition-of-causal-effect.md) — counterfactual / potential-outcome foundations

## Common confusions

Three rows from the vault Disambiguation Dictionary apply directly to this chapter, and three further confusions surface for which there is no Dictionary row yet (candidates for future expansion):

**Existing rows applied:**

- **Conditional exchangeability (Hernán-Robins) vs No unmeasured confounding (Rubin)** — §13.1 (p. 175) invokes conditional exchangeability and positivity given `L` in prose; in Hernán-Robins notation the assumption is `Y^{a,c=0} ⫫ (A,C) | L` (the formal `⫫` independence statement is the wiki canonical form, not a typesetting in §13.1 itself). Operationally equivalent to Rubin's "no unmeasured confounding"; the wiki canonical page is `[[wiki/assumptions/conditional-exchangeability]]`.
- **Confounding vs Selection bias** — §13.5 explicitly enumerates them as separate threats inside the first validity class (Ch 7 vs Ch 8 cross-references); the Ch 12 IP-weighting machinery treats them with separate weights `W^A` and `W^C`.
- **ATE vs ATT** — §13.4 (p. 181) notes that standardization can also estimate "average causal effects in either the entire population or a subset of it"; the worked example targets the ATE (everybody quits vs nobody quits in the full study population), but a subset analysis (e.g., interest in an effect-modification-by-sex contrast computing standardized means within sex-strata) targets a CATE / subgroup-specific contrast. The chapter does not develop ATT explicitly here.

**Confusions surfaced by Ch 13 that are not yet Disambiguation Dictionary rows** (candidates for future Dictionary expansion):

- **Standardization vs IP weighting** — the central methodological contrast of §13.4. Both share identifiability conditions but model different objects; both equal each other only in the unmodelled (purely nonparametric) limit; their biases under model misspecification have different magnitudes and directions, which is precisely what makes their *agreement* (3.5 kg in this example) reassuring against gross misspecification while *disagreement* would alert to model-specification problems.
- **g-formula vs g-computation vs g-estimation** — the side margin on p. 181 explicitly addresses this: "g-formula" and "g-computation" are synonymous (both refer to Robins' 1986 method); the book uses only "g-formula" because "g-computation" is "frequently confused with g-estimation" (Ch 14). Worth a Disambiguation Dictionary row alongside the existing IV/MR exclusion-restriction one.
- **Doubly-robust plug-in estimator vs Augmented IP-weighted (AIPW) estimator vs TMLE** — three names for closely related (but technically distinct) estimators: Fine Point 13.2 plug-in; Technical Point 13.2 AIPW; Technical Point 13.3 algebraically connects them and identifies the plug-in form as a TMLE (van der Laan and Rubin 2006). These are *not* synonyms — the choice of "clever covariate" / IP-weight correction differs — but they share the second-order-bias property that licenses ML nuisance estimation.

## Quotes

> "The standardized mean is a weighted average of the conditional means `E[Y|A = a, C = 0, L = l]`. … Fortunately, we do not need to estimate `Pr[L = l]`. We only need to estimate `E[Y|A = a, C = 0, L = l]` for the `l` value of each individual `i` in the study, and then compute the average `(1/n) Σᵢ E[Y|A = a, C = 0, Lᵢ]` …" (p. 178)

> "Both IP weighting and standardization are estimators of the g-formula, a general method for causal inference first described in 1986. … We say that standardization is a plug-in g-formula estimator because it simply replaces the conditional mean outcome in the g-formula by its estimates. When, like in this chapter, those estimates come from parametric models, we refer to the method as the parametric g-formula." (p. 181)

> "Often there is no need to choose between IP weighting and the parametric g-formula. When both methods can be used to estimate a causal effect, just use both methods. Also, whenever possible, use doubly robust methods that combine models for treatment and for outcome in the same estimator." (p. 181)

> "But the misspecification of the treatment model (IP weighting) and the outcome model (standardization) will not generally result in the same magnitude and direction of bias in the effect estimate. … Large differences between the IP weighted and standardized estimate will alert us to the presence of serious model misspecification in at least one of the estimates. Small differences do not guarantee absence of serious model misspecification, but will be reassuring …" (pp. 179-180)

> "These conditions are not empirically testable because we lack of data on the distribution of the counterfactual outcomes. Therefore, in practice, we make the assumption that the above conditions are approximately met. Our assumption needs to be supported by expert knowledge …" (p. 183)

> "A healthy skepticism of causal inferences drawn from observational data is necessary. To be productive, this skepticism needs to be grounded on expert knowledge about the validity of our assumptions. … We only take our effect estimates as seriously as we take the conditions that are needed to endow them with a causal interpretation." (p. 183)

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

## Open Questions

1. The "g-formula vs g-computation vs g-estimation" clarification (p. 181 side margin) is a textbook-canonical disambiguation that does not yet have a row in the vault Disambiguation Dictionary. Worth proposing as an addition during the next constitution amendment cycle (would need a v1.3 changelog entry per CLAUDE.md §Conventions rule 5).
2. The §13.4 doubly-robust pedagogy (Fine Point 13.2 + TPs 13.2–13.3) packs three closely-related estimator families into a few pages; an authored `[[wiki/methods/doubly-robust-estimation]]` synthesis page should disambiguate plug-in vs AIPW vs TMLE explicitly, with the algebraic identity from TP 13.3 worked through and the second-order-bias property foregrounded as the licence for ML-based nuisance estimation.
3. The internal CI-lower-bound discrepancy `2.6 vs 2.5` between §13.3 and §13.5 is preserved verbatim in Results above. I have not located errata for the November-2025-printing of the textbook to confirm which value is canonical. The 0.1 kg discrepancy is consistent with a single rounding step at the displayed precision — likely a typesetting variation across sections rather than a substantive estimate change (Wald back-calculation from each CI implies slightly different SE estimates, ≈0.48 vs ≈0.51, but no underlying SE is reported by the chapter). Worth a margin note when this page is re-cited in any downstream synthesis.
4. The "bag of little bootstraps" (Kleiner et al. 2014) reference in TP 13.1 is signalled as a computational alternative to the standard bootstrap for very large datasets but is not developed in this chapter. Worth a `[[wiki/methods/bag-of-little-bootstraps]]` page when wiki coverage of bootstrap variance estimation deepens.
5. The "multiple versions of treatment" remark on p. 182 — quitting progressively vs abruptly; not-quitting with intensity-changing vs not — is the cleanest exposition in *What If* of the **vague-intervention** consistency caveat that is now a major theme in target-trial-emulation methodological writing. Cross-reference candidate to [intervention-specification-ambiguity](../syntheses/intervention-specification-ambiguity.md) or to a dedicated pitfall page.

<details>
<summary>Maintenance history</summary>

- 2026-06-09 — [table-backfill]: Backfilled 2 Docling-detected-but-not-copied tables (the un-numbered "Second block: All untreated" and "Third block: All treated" margin tables of the §13.3 g-formula expanded dataset, p.4) as PNG renders → `curated/`; created the `## Figures` section (was an empty placeholder) and added `manifest.json` `figures[]` entries (Convention 11 v2.3 dropped-table-backfill case). Rendered from the Docling element bbox via PyMuPDF (BOTTOMLEFT→top-left clip); each cell cross-checked ≥2× (Docling grid + visual render + pdftotext) plus an independent Opus image-correspondence subagent check per table (which confirmed both blocks are un-numbered, with A set to 0 / 1 and outcomes shown as "."). Content augmentation — `status` stays `audit-passed`; `last_updated` → 2026-06-09. Verification ladder: L3.
- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 5 fixes applied: CH13-D3-01 doubly-robust R covariate restored to source piecewise notation; CH13-D6-01 conditional-exchangeability reference contextualized to §13.5; CH13-D3-02 "outcome distribution" corrected to "outcome conditional mean"; CH13-D4-01 SE comparison phrasing aligned to source wording; CH13-D3-03 restored "later introduced" chronological qualifier; CH13-D3-04 bootstrap sample count phrasing restored "only" qualifier. 1 cosmetic finding (CH13-D7-01, Hernan accent) noted as vault-wide, no action. status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-21 — [hardening-sweep] (full-80 batch1, audit-only — status stays ai-verified): clean. 1 visual candidate (AIPW "(Technical Point 13.2, Robins et al. 1994)") triaged → refuted: TP 13.2 is correctly where the AIPW estimator is discussed (extract: "the augmented IP weighted estimator, is discussed in Technical Point 13.2") and Robins et al. 1994 is the correct attribution; the citation text printing in TP 13.3 does not make the location+attribution parenthetical wrong. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch1.md`.

</details>

