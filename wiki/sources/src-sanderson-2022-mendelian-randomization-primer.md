---
title: "Mendelian randomization (Nature Reviews Methods Primers)"
type: source
tags:
  - MR
  - IV
  - instrumental-variable
  - causal-inference
  - GWAS
  - SNP
  - pleiotropy
  - two-sample-MR
  - LATE
  - triangulation
  - observational
created: 2026-06-16
last_updated: 2026-12-27
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-16
audited_by: opus-confirming-ci-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources:
  - sanderson2022mendelianrandomization
citation_key: sanderson2022mendelianrandomization
study_design: methods-paper
doi: 10.1038/s43586-021-00092-5
paradigm: hybrid
estimand: LATE
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1038/s43586-021-00092-5](https://doi.org/10.1038/s43586-021-00092-5)

# Mendelian randomization (Nature Reviews Methods Primers)

**Sanderson E, Glymour MM, Holmes MV, Kang H, Morrison J, Munafò MR, Palmer T, Schooling CM, Wallace C, Zhao Q, Davey Smith G.** *Nature Reviews Methods Primers* 2022;2:6. doi:10.1038/s43586-021-00092-5. (Corresponding author: Eleanor Sanderson, MRC Integrative Epidemiology Unit, University of Bristol.)

> **Notes on classification.** `paradigm: hybrid` — MR is an instrumental-variable method that blends paradigms: the IV conditions are expressed with **directed acyclic graphs** (Pearl; Box 2) while the point-estimate interpretation under monotonicity is the **potential-outcomes LATE** of Angrist–Imbens–Rubin (Rubin; ref 2), and the primer cites Hernán & Robins (*What If*, ref 3). `estimand: LATE` — MR's practically-relevant estimand. Box 3 offers two alternative point-estimate-identifying conditions (it describes the resulting quantities in words; the names LATE and ATE are the wiki's), and the primer notes "the assumption of monotonicity is usually relevant for MR estimation": under **monotonicity** the estimand is the effect among those whose exposure is changed by the instrument (**LATE**). The alternative condition, **homogeneity**, instead yields the (population) average causal effect of the exposure (**ATE**) — recorded here as the alternative rather than co-primaried, since the primer privileges monotonicity/LATE (so the field is a scalar, not an `[ATE, LATE]` array).

## TL;DR

Mendelian randomization (MR) uses **genetic variation as an instrumental variable (IV)** to estimate the causal effect of a modifiable exposure on an outcome **in the presence of unobserved confounding**. A genetic variant (usually a SNP) is treated as "a naturally occurring form of randomization" (p. 2): because alleles are randomly allocated at conception (Mendel's laws), genetically defined groups should differ in the exposure but be unrelated to the confounders that bias conventional observational associations — the genetic analogue of randomization in an RCT. Valid MR rests on **three IV conditions** (Box 2): (1) **relevance** — the variant is associated with the exposure; (2) **exchangeability** — no confounders of the variant and the outcome; (3) **exclusion restriction** — the variant affects the outcome only through the exposure. Only relevance can be formally tested; the other two can be *disproved* but not confirmed, so a battery of **sensitivity analyses** is run. Estimating the *size* of the effect needs a **fourth, point-estimate-identifying condition** (homogeneity → ATE, or monotonicity → LATE). The primer covers individual-level (2SLS) and **two-sample summary-data** (IVW) estimation, the threat of **pleiotropy** (variants affecting several phenotypes; an exclusion-restriction violation when they reach the outcome through other paths) and pleiotropy-robust methods (MR-Egger, weighted median/mode, MR-PRESSO, …), extensions (multivariable, bidirectional, mediation, non-linear, colocalization), five applications, and limitations (instrument–outcome confounding from population stratification / dynastic effects / assortative mating; selection bias; canalization). Because MR's assumptions differ from those of other designs, MR can be used as part of a **triangulation** of evidence.

## Background

MR addresses causal questions about whether modifiable exposures (e.g., BMI, circulating CRP) influence health, developmental or social outcomes. Its statistical basis is generally **instrumental-variable analysis** — first proposed a century ago — which uses an instrument related to the exposure but not to the outcome (except via the exposure) to estimate causal effects under unobserved confounding. IV analysis applies to any source of exogenous variation in an exposure (RCT randomization, natural experiments); **MR is the case where the instrument is genetic variation** and the phenotype it influences is the exposure of interest. The rationale parallels an RCT: random allocation of alleles ≈ random treatment assignment (Fig. 1), so genetically defined groups should be exchangeable with respect to confounders (Box 1, drawing on Mendel's laws of segregation and independent assortment). The primer limits this parallel: most MR uses unrelated individuals, and there the similarity of the allele groups "is not guaranteed as it is in a well-conducted RCT" (p. 3). A key difference: **MR estimates the *lifetime* effect** of the (genetically influenced) exposure, whereas an RCT estimates the effect of an intervention over the trial timeframe — so MR estimates can be larger than those of a trial (Box 4, p. 7). What "lifetime effect" means depends on the exposure (Box 4, p. 7): if the variants are associated with it to the same extent across the life course, it is the effect of a level one unit higher at every time point; if not, as for BMI, it is the effect of being on a trajectory that is one unit higher at the time the exposure was measured.

The worked example of the section "Experimentation" is **lowering circulating CRP → systolic blood pressure (SBP)**: in an RCT, randomization to a CRP-lowering drug is the instrument; in MR, a variant that lowers CRP is the instrument (Fig. 2). The intention-to-treat / G–Y contrast (Eq. 1) tests *whether* there is an effect; dividing it by the G–X effect gives the **Wald ratio estimator** (Eq. 3), which gives the *size* of the effect only under a further condition (Box 3).

## Methods

### The IV conditions (Box 2 — required for a valid test)

Required for any IV estimate (RCT or MR) to be a valid test of the null that the exposure has no effect on the outcome:

1. **IV condition 1 — relevance**: the IV is associated with the exposure.
2. **IV condition 2 — exchangeability**: there are no causes of the IV that also influence the outcome through mechanisms other than the exposure of interest (no confounders of the IV and the outcome).
3. **IV condition 3 — the exclusion restriction**: the IV does not affect the outcome other than through the exposure and does not affect any other trait that has a downstream effect on the outcome.

Only condition 1 can be **formally tested**; conditions 2 and 3 can be **disproved** or assessed via sensitivity analyses but cannot be demonstrated to be true. (Selection bias is treated separately.)

### Point-estimate-identifying conditions (Box 3 — the "fourth IV condition")

The three IV conditions suffice to *test* for a causal effect but not to *point-estimate* its size, because the effect may differ across people. A fourth condition is needed, with two common choices:

- **Homogeneity**: either (a) the exposure→outcome effect is the same for everyone (→ interpretation: "the causal effect of the exposure on the outcome"), or (b) the effect does not depend on the value of the instrument (→ interpretation: "the population average of the causal effect"). → **ATE**.
- **Monotonicity**: the direction of the variant→exposure effect is the same for everyone (→ interpretation: the effect among those whose exposure is changed by the instrument; in MR, the average effect of exposure differences attributable to the variants). → **LATE**. "Which assumption is most relevant will depend on the particular estimation; however, the assumption of monotonicity is usually relevant for MR estimation."

Most MR methods additionally assume the exposure→outcome relationship is **linear** (non-linear MR being the exception). The inference from MR that intervening on the exposure would change the outcome also relies on **gene–environment equivalence** — that a change in exposure via genetic variation has the same downstream effect as a change via environmental/pharmacological manipulation (Box 4; the consistency criterion).

### Data and estimation

- **Data**: individual-level (genotype + phenotypes per person) or **summary data** (variant–exposure and variant–outcome associations, often from GWAS). **Two-sample MR** takes the variant–exposure and variant–outcome associations from *different* samples (assumed to be from the same underlying population or, more narrowly, to share the same variant–exposure association), which has dramatically broadened MR's scope.
- **Instrument selection**: variants robustly associated with the exposure, commonly GWAS hits at **P < 5.0 × 10⁻⁸**. Pitfalls: **winner's curse**, **weak instrument bias** (biases toward the confounded/observational estimate with many weak instruments), sample overlap.
- **Individual-level estimation**: usually **two-stage least squares (2SLS)** — regress exposure on the variant(s) (Eq. 4), then regress outcome on the predicted exposure (Eq. 5); standard errors need correction. Variants can be combined into a (weighted/unweighted) **allele score**.
- **Assessing condition 1**: the **first-stage F statistic** should be reported; **F > 10** is a conventional threshold for a strong instrument, but "should not be used as a rigid rule" and F < 10 does not preclude use (it flags weak-instrument bias as a concern).
- **Summary-data estimation**: **inverse-variance weighting (IVW)** is a meta-analysis of the per-variant Wald ratios (βₗ = Γₗ/πₗ), weighted by inverse variance; equivalently a zero-intercept regression of variant–outcome on variant–exposure associations, weighted by the inverse variance of the variant–outcome association. IVW assumes the variants are independent (usually by LD pruning, though methods that take LD into account exist); the data must also be harmonized.

### Pleiotropy and robust methods

**Pleiotropy** (a variant affecting multiple phenotypes) is the central threat — horizontal pleiotropy that reaches the outcome outside the exposure violates IV condition 3 (Fig. 3 distinguishes horizontal-with-bias, horizontal-no-bias, confounding by LD, **vertical/mediated pleiotropy** [does not bias], misspecification of the primary phenotype, and **correlated pleiotropy**). None of the methods described is robust to all types of pleiotropy; each imposes different assumptions and many have lower power (wider CIs), so a few, selected for the plausibility of their assumptions in the application in question, should be run *alongside* IVW as sensitivity analyses (as a minimum usually weighted median + weighted mode, or suitable alternatives). Approaches (Table 1):
- **Outlier removal**: weighted median, weighted mode, MR-LASSO. Outliers can be looked for in radial MR and leave-one-out plots; the traditional scatter plot can limit their identification (Fig. 4).
- **Outlier adjustment**: MR-TRYX, **MR-PRESSO**, MR-Robust, MR-RAPS, MR-GRAPPLE, MR-CAUSE.
- **Adjustment for specific pleiotropy**: **MR-Egger** (assumes the **InSIDE** condition — pleiotropic effects independent of variant–exposure strength; the condition does not hold under correlated pleiotropy), **multivariable MR** (pleiotropic paths operate through known, modelled phenotypes).
- Outside Table 1: **over-identification tests** (e.g., Sargan) check whether multiple IVs give consistent estimates, when there are more IVs than exposures and each IV estimates the same causal effect; for a binary or categorical exposure, **IV inequalities** can reveal extreme violations of the conditions, and they also give non-parametric bounds that hold without the fourth condition.

### Extensions

**Multivariable MR** (multiple exposures; conditions MVIV1–MVIV3; gives direct effects and supports mediation), **bidirectional MR** (direction of effect; interpret cautiously), **MR mediation** (network/two-step MR), **non-linear MR** (dose–response, e.g., J-shaped BMI–mortality), and **colocalization** (whether two traits share a causal variant in a region; checks for IV-condition-2 violations from LD of the form in Fig. 6a).

## Identification

MR identifies a causal effect of the exposure on the outcome when, for the chosen genetic instrument(s): (1) **relevance** holds (testable); (2) **exchangeability** holds — no variant–outcome confounding (threatened by population stratification, dynastic effects, assortative mating, and transmission ratio distortion — Box 5); (3) the **exclusion restriction** holds — no pathway to the outcome outside the exposure, as horizontal pleiotropy (Fig. 3a) or a misspecified primary phenotype can open (the primer describes LD confounding as analogous to pleiotropy, p. 7, and as a violation of condition 2, p. 12); and (4) a **point-estimate-identifying condition** holds (homogeneity → ATE, or monotonicity → LATE) for the *size* of the effect. Most estimation methods add linearity, and the inference to a change of the exposure by other means relies on gene–environment equivalence. Conditions 2 and 3 cannot be proved, only sometimes disproved; the validity of the instrument is supported by **failure to disprove** them across sensitivity analyses and confidence in the causal interpretation by **triangulation** with designs whose sources of bias are unrelated to those of MR.

## Results

As a primer, the "results" are the framework's components and five worked **applications**:

1. **Estimation when trials are unfeasible — alcohol & CVD**: conventional studies show a J-shaped alcohol–CVD curve (possibly confounding, or reverse causation by "sick quitters"); an RCT was terminated after concerns about its design and about influence from the alcohol industry. MR (using variants in *ALDH2* and *ADH1B*, where a variant of large effect is prevalent only in East Asian populations, with non-drinking women as a negative control) found **strong evidence of** a dose–response relationship of alcohol with **stroke** risk and **no strong evidence of** a protective or detrimental effect on CHD — assuming no selection bias, this does not support a protective effect of moderate drinking.
2. **Cholesterol & CHD**: observational studies linked higher **HDL-C** to lower CHD risk; MR using diverse variants showed **no protective effect** of HDL-C on CHD, concordant with HDL-raising RCTs published alongside, which also failed — the observational association was likely confounding.
3. **Testing causation across the life course**: separate instruments for **childhood vs adult body size** (295 and 557 independent SNPs, respectively) in UK Biobank; **multivariable MR** showed only **adult** body size had an independent effect on CHD and T2D (suggesting that the childhood relationship was mediated through adult size), whereas the inverse relationship with breast cancer was stronger for early-life size.
4. **Health-care costs**: genetically predicted **BMI → hospital costs** (Dixon et al.); higher BMI increased costs, with little evidence for non-linearity.
5. **Treatment-response factors**: a **drug-target MR** at the *HMGCR* locus (statin mimic) found no reliable polygenic effect-modifier of LDL-cholesterol statin response (one variant near *GRM7* of possible interest) — illustrating agnostic pharmacogenetic interaction testing without confounding by indication.

**Reproducibility**: the primer recommends the **STROBE-MR** reporting guidelines, **triangulation** with methods having different biases, and open data/code (GWAS summary data, e.g., OpenGWAS; many packages on GitHub/CRAN).

## Figures

### Figure 1 (p.4) — overview of MR vs RCT
![Figure 1](../source-figures/sanderson-2022-mendelian-randomization-primer/curated/fig-01-page-4.png)

*An overview of MR studies. This overview compares and contrasts the parallels between Mendelian randomization (MR) and randomized controlled trials (RCTs)…* (MR randomization = random allocation of alleles, originally between-sibling; the inference relies on gene–environment equivalence.) Source: Sanderson et al. (2022), p.4.

*Figure from Sanderson et al. (2022), [original source](https://doi.org/10.1038/s43586-021-00092-5). © its authors or publisher; not covered by this repository's licence.*

### Figure 2 (p.4) — RCT vs IV estimation (CRP→SBP)
![Figure 2](../source-figures/sanderson-2022-mendelian-randomization-primer/curated/fig-02-page-4.png)

*Illustration of a randomized control study and instrumental variable estimation.* (Panel a: RCT randomizing to CRP-lowering medication; panel b: MR using a variant associated with lower CRP; red arrows = causal effect of interest; U = confounders.) Source: Sanderson et al. (2022), p.4.

*Figure from Sanderson et al. (2022), [original source](https://doi.org/10.1038/s43586-021-00092-5). © its authors or publisher; not covered by this repository's licence.*

### Figure 3 (p.8) — types of pleiotropy
![Figure 3](../source-figures/sanderson-2022-mendelian-randomization-primer/curated/fig-03-page-8.png)

*Types of pleiotropy.* (a,b) horizontal pleiotropy with / without bias; (c) confounding by linkage disequilibrium; (d) vertical/mediated pleiotropy (does not bias); (e) misspecification of the primary phenotype; (f) correlated pleiotropy. "All other settings violate assumptions IV2 or IV3 and can cause meaningful bias in MR estimation." Source: Sanderson et al. (2022), p.8. The primer calls the bias by linkage disequilibrium "analogous to that caused by pleiotropy" (p. 7) and indistinguishable from that of panel a (p. 8), but in the section on colocalization assigns it, Fig. 3c included, to IV condition 2 (p. 12).

*Figure from Sanderson et al. (2022), [original source](https://doi.org/10.1038/s43586-021-00092-5). © its authors or publisher; not covered by this repository's licence.*

### Figure 4 (p.10) — data visualization
![Figure 4](../source-figures/sanderson-2022-mendelian-randomization-primer/curated/fig-04-page-10.png)

*Different visualizations of a summary-data MR analysis* (BMI → CHD example): (a) scatter with IVW line; (b) + weighted mode / weighted median / MR-Egger; (c) radial MR for outliers; (d) leave-one-out. Source: Sanderson et al. (2022), p.10.

*Figure from Sanderson et al. (2022), [original source](https://doi.org/10.1038/s43586-021-00092-5). © its authors or publisher; not covered by this repository's licence.*

### Figure 5 (p. 13)
![Figure 5](../source-figures/sanderson-2022-mendelian-randomization-primer/curated/fig-05-page-13.png)

*Figure 5. Illustration of the multivariable MR model.*

*Figure from Sanderson et al. (2022), [original source](https://doi.org/10.1038/s43586-021-00092-5). © its authors or publisher; not covered by this repository's licence.*

### Figure 6 (p.14) — LD and shared causal variants (colocalization)
![Figure 6](../source-figures/sanderson-2022-mendelian-randomization-primer/curated/fig-06-page-14.png)

*Illustration of variants in linkage disequilibrium and shared causal variants identified by colocalization.* (a) distinct causal variants violating IV2; (b) shared causal variant violating IV2 (so the caption; the title of the panel adds "horizontal pleiotropy", which Fig. 3a gives as a violation of IV3); (c) a situation satisfying the IV assumptions. Source: Sanderson et al. (2022), p.14.

*Figure from Sanderson et al. (2022), [original source](https://doi.org/10.1038/s43586-021-00092-5). © its authors or publisher; not covered by this repository's licence.*

**Tables**
- **Table 1** (p.9) — *List of MR estimation methods* by category (basic; weak-instrument-robust; outlier removal/adjustment; estimation adjustment; environmental control), with the core IV condition that each relaxes (none for the basic methods), for individual-level vs summary data.
- **Table 2** (p.12) — *Summary of selected software packages* (individual-level: AER, OneSampleMR, ivmodel, ivtools, ivonesamplemr, ivreg2, ivregress; summary-level: MendelianRandomization, TwoSampleMR / MR-Base, mrrobust).

## Limitations

Author-stated limitations and optimizations (a partial list — the primer is explicit that current methods cannot easily correct several of these):

1. **Instrument–outcome confounding (IV condition 2 violation)** — though variants are fixed at conception, **population stratification, dynastic effects and assortative mating** (and possibly **transmission ratio distortion**, if an environmental factor drives it and also influences the outcome; Box 5) create population-level variant–outcome associations that bias MR and are hard to correct because they can affect most/all instruments. **Within-family MR** (sibling pairs or parent–offspring trios) can account for dynastic effects and assortative mating and, with sibling pairs, for population stratification, but is data- and power-limited.
2. **Selection bias** — selection into the sample on exposure- and outcome-related factors (heritable participation; survivor selection / competing risks) can induce variant–participation associations and bias MR; not easily corrected; survival bias affects observational studies in similarly aged populations too (so not an obvious explanation for MR-vs-conventional discrepancies).
3. **Canalization** — developmental compensation for genetically induced variation can make the lifetime genetic effect differ from the effect of a later-life exposure change (a gene–environment-equivalence violation).
4. **Lifetime vs intervention effect** — MR estimates the lifetime effect, so estimates can be larger than RCT estimates; for what "lifetime effect" means when the variant–exposure association changes with age, see `## Background`.
5. **Misspecification of the primary phenotype** — as GWAS grow, variants with smaller and smaller effects become "genome-wide significant", and these are increasingly likely to act via upstream phenotypes that might influence the outcome (e.g., adiposity variants, which, used for CRP or vitamin D, "will produce highly misleading results", p. 17); correctable by multivariable MR only if the upstream factor is known.
6. **Generalizability** — most MR relies on available GWAS data, which are considerably biased in how they represent populations by geography and ancestry, which can limit generalizability and exacerbate inequity.
7. **Onset vs progression** — MR usually takes its outcome data from GWAS of disease *onset*; factors causing onset need not affect *progression* (case-only progression designs risk collider bias), so MR less often identifies therapeutic targets.
8. **Quality/quantity of two-sample MR** — two-sample MR is easy to run and its growth raises concern about quality: papers can contain obvious errors, and many only report estimates from open data and software. Guidelines (conduct + STROBE-MR reporting) and triangulation can help.

## Connections

- [src-hernan-2020-what-if-ch16-instrumental-variable-estimation](src-hernan-2020-what-if-ch16-instrumental-variable-estimation.md) — MR **is** an application of instrumental-variable estimation; this chapter develops the IV conditions, the monotonicity/LATE interpretation, and 2SLS that the primer specializes to genetic instruments.
- [src-lawlor-2017-triangulation-aetiological-epidemiology](src-lawlor-2017-triangulation-aetiological-epidemiology.md) — the primer repeatedly frames MR as one arm of **triangulation** (ref 7); MR's distinct assumptions are exactly what make it valuable alongside other designs.
- [src-shapland-2024-quantitative-evidence-triangulation](src-shapland-2024-quantitative-evidence-triangulation.md) — quantitative triangulation framework that includes MR as one of the integrated study designs (uses the Mamluk MR risk-of-bias tool).
- [src-munafo-2017-collider-scope](src-munafo-2017-collider-scope.md) — collider/selection bias is one of the MR limitations (selection bias, survivor bias, case-only progression designs); the primer cites this paper (ref 55) for the last of these (p. 17).
- [src-nunez-2025-detection-bias-negative-control-outcomes](src-nunez-2025-detection-bias-negative-control-outcomes.md) — **negative controls** are used in MR to probe the IV conditions (the alcohol application uses non-drinking women as a negative-control group; a "zero-relevance" point).
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) — selection bias as a structural threat the primer flags for MR (heritable participation, survivor selection).
- Foundational MR (refs 1, 9): [src-davey-smith-2003-mendelian-randomization](src-davey-smith-2003-mendelian-randomization.md) for the 2003 paper; the 2004 paper has no page. *What If* (ref 3) has pages by chapter, see Chapter 16 above.
- Referenced in prose (no page yet): **Angrist, Imbens & Rubin 1996** (LATE/IV, ref 2); **Didelez & Sheehan 2007** (MR as IV, ref 17); **Bowden, Davey Smith & Burgess 2015** (MR-Egger, ref 90); **Verbanck et al. 2018** (MR-PRESSO, ref 86); **STROBE-MR** (Skrivankova et al. 2021, refs 50–51). The batch's other MR papers have pages: [src-sanderson-2026-mr-challenges-future-directions](src-sanderson-2026-mr-challenges-future-directions.md) and [src-shi-2021-mr-repeated-measures-smm](src-shi-2021-mr-repeated-measures-smm.md).

## Common confusions

Per CLAUDE.md Disambiguation Dictionary (Tier 1 Q4 mandatory):

- **Exclusion restriction vs No horizontal pleiotropy** — IV condition 3 (the exclusion restriction: the variant affects the outcome *only* through the exposure) is the formal assumption; horizontal pleiotropy (a variant associated with several phenotypes on different pathways) is an MR-specific *mechanism* by which it can be violated, namely when one of these pathways reaches the outcome outside the exposure. The two are therefore not the same condition. The primer keeps them distinct: vertical/mediated pleiotropy (Fig. 3d) does **not** violate the exclusion restriction, whereas horizontal pleiotropy does when it opens a path to the outcome outside the exposure (Fig. 3a, not 3b). Correlated pleiotropy (Fig. 3f) violates condition 2 or 3 (p. 8). Linkage disequilibrium with a variant that affects the outcome through another pathway is described both as analogous to pleiotropy (p. 7) and as a violation of IV condition 2 (p. 12).
- **Identification vs Estimation** — the **IV conditions** (Box 2) and the point-estimate-identifying condition (Box 3) govern *identification* (whether a causal effect/size is recoverable at all); the **estimators** (Wald ratio, 2SLS, IVW, MR-Egger, weighted median, …) are the *estimation* layer. Consistent estimates across estimators do not by themselves establish identification.
- **ATE vs LATE (estimand depends on the fourth condition)** *(paper-specific estimand distinction, not a Disambiguation Dictionary row; cf. the Dictionary's "ATE vs ATT", a different pair)* — under homogeneity the MR estimand is the (population) average causal effect (ATE); under monotonicity it is the local average effect among those whose exposure is shifted by the instrument (LATE); the primer calls the assumption of monotonicity "usually relevant for MR estimation". Reporting an MR estimate as "the" causal effect without stating which identifying condition is assumed conflates these.

## Quotes

> "Mendelian randomization (MR) is a term that applies to the use of genetic variation to address causal questions about how modifiable exposures influence different outcomes." (Abstract)

> "IV condition 1: relevance. The IV is associated with the exposure." / "IV condition 2: exchangeability. There are no causes of the IV that also influence the outcome through mechanisms other than the exposure of interest (no confounders of the IV and the outcome)." / "IV condition 3: the exclusion restriction. The IV does not affect the outcome other than through the exposure and does not affect any other trait that has a downstream effect on the outcome of interest." (Box 2)

> "Only the first condition can be formally tested. The other two conditions can be disproved and otherwise assessed through a range of sensitivity analyses, but cannot be demonstrated to be true." (Box 2)

> "As a general rule, if the first-stage F statistic is greater than 10, the level of this bias is small… We note that this should not be used as a rigid rule and an F statistic <10 does not indicate that this instrument should not be used, rather that weak instrument bias should be considered as an issue in analysis." (Results — Assessment of IV conditions)

> "[MR] offers a more robust approach to understanding the effect of some modifiable exposures on health outcomes than does much conventional observational epidemiology" (Outlook, quoting Davey Smith & Ebrahim 2003)

## Open Questions

1. The primer states monotonicity is "usually relevant for MR" → a LATE among compliers, but the compliers (those whose exposure is shifted by the variant) are unobserved and variant-specific. How should an MR estimate be communicated to clinicians/policy when the estimand is a LATE over an unidentified, possibly non-representative subgroup?
2. Many pleiotropy-robust methods (MR-Egger, weighted median/mode, MR-PRESSO…) each relax IV3 under different, often untestable, assumptions about the pleiotropy structure; consistency across them "is not a guarantee that results are free from bias." Is there principled guidance for *which* small set to pre-specify for a given exposure–outcome question, beyond the default median+mode?
3. Instrument–outcome confounding from dynastic effects / assortative mating is "not easily corrected" outside within-family designs, which are power-limited. As family GWAS scale up, how much do published two-sample MR estimates shift when re-estimated within-family?
4. MR estimates a *lifetime* effect from conception; canalization and time-varying genetic effects (e.g., childhood vs adult BMI) complicate the interpretation. When can a lifetime MR estimate inform a *later-life intervention* effect, and when (canalization, critical windows) can it not?

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-21 — [hardening-sweep] (full-80 batch5, audit-only — status stays ai-verified): 5 figure/table page-locator fixes, each confirmed against the PDF page footers (heading + caption Source line both corrected): Figure 1 p.3 → p.4; Figure 3 pp.8–9 → p.8 (entirely on p.8); Figure 4 p.9 → p.10; Figure 6 p.13 → p.14; Table 1 pp.8–9 → p.9 (entirely on p.9). Figure 2's p.4 was already correct (rightly not flagged). Beyond-cosmetic (numeric) → page appended to `cross-verify-queue.md` (stale-reverify); GPT /cross-verify deferred to the end-of-run phase. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch5.md`.

</details>
