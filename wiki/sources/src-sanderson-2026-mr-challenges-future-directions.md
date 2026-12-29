---
title: "Challenges and future directions for Mendelian randomization"
type: source
tags:
  - MR
  - IV
  - instrumental-variable
  - horizontal-pleiotropy
  - exclusion-restriction
  - selection-bias
  - triangulation
  - GWAS
  - lifecourse
  - observational
  - causal-inference
created: 2026-06-16
last_updated: 2026-12-29
status: cross-verified
sources:
  - sanderson2026challengesfuturedirections
citation_key: sanderson2026challengesfuturedirections
study_design: commentary
doi: 10.1038/s41588-026-02546-6
paradigm: hybrid
audit_scope: facts-only
audited_on: 2026-06-16
audited_by: opus-confirming-ci-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1038/s41588-026-02546-6](https://doi.org/10.1038/s41588-026-02546-6)

# Challenges and future directions for Mendelian randomization

## TL;DR

A *Nature Genetics* **Perspective** (Sanderson, Levin, Walker, … Hemani, Davies) on the challenges and future directions for **Mendelian randomization (MR)** — the use of randomly inherited genetic variants as **instrumental variables (IVs)** to estimate causal effects of exposures on outcomes, which can overcome unmeasured confounding. It opens with a bibliometric analysis (abstracts of 10,126 "Mendelian randomization" studies; exponential growth, especially since 2019, driven primarily by public GWAS summary statistics) and argues the field does **not fully realize the potential of the data and techniques to empirically examine the reliability of its assumptions**. Core thesis: MR rests on three IV assumptions — **relevance, independence, exclusion restriction** — plus a fourth needed to interpret the effect estimate as a causal **estimand**; assessing these can be **statistical** (imposing assumptions on the same variant–exposure/variant–outcome associations, e.g. pleiotropy-robust estimators) or **empirical** (negative controls, family-based data, cell/animal evidence), and the authors urge integrating empirical evidence and **evidence triangulation** with designs carrying orthogonal biases. It distinguishes **internal validity** (assumptions hold) from **external validity** (the estimated *lifetime* genetic effect vs the real-world intervention of interest), and surveys future challenges: ancestry diversity, selection/collider bias, multiple-exposure (multivariable) MR, lifecourse effects, and molecular-phenotype (proteomic, cis/trans) instruments.

## Background

MR has evolved from a niche methodology to a widely adopted research approach. By leveraging the random inheritance of alleles as instrumental variables, it can overcome bias from unmeasured confounding of exposures and outcomes — a key limitation of other observational designs — and has clarified questions hard to address by RCTs or other means (e.g., it helped refute detrimental effects of C-reactive protein and protective effects of HDL cholesterol on coronary heart disease, and clarified the direction of causation between educational attainment and myopia). A **bibliometric analysis** of 10,126 abstracts containing "Mendelian randomization" shows the article count rising exponentially, **especially since 2019**, primarily due to the increased availability of **GWAS summary statistics**; categorizing 9,271 manuscripts (24,298 exposure–outcome pairs, 2003–2024) shows studies span nearly all trait categories, with molecular exposures and cardiometabolic/cancer/nervous-system outcomes overrepresented. The authors flag credibility concerns — abstracts reporting "statistically significant" effects grew faster than null-consistent ones (suggesting selective reporting / **p-hacking**, to which summary-level MR is especially susceptible because data are readily available and analyses easy to automate), and **paper mills / AI-generated papers** — leading some to describe a **credibility crisis**; similar problems in other open-access health datasets have led to calls for preregistration, which would require published analysis plans.

## Methods

The paper is a Perspective (with an embedded bibliometric review), not a primary causal analysis; its "methods" are the conceptual framework for assessing MR's assumptions.

**The IV assumptions (Box 2).** MR depends on three core instrumental-variable conditions, illustrated with DAGs:
- **Relevance** — the genetic variants must be associated with the exposure (assessed via F-statistics / conditional F-statistics for weak instruments).
- **Independence** — no uncontrolled common cause of the variant and the outcome (assessed via within-family studies, phenome-wide approaches, negative-control exposures/outcomes).
- **Exclusion restriction** — the variant's effect on the outcome is mediated **solely** through the exposure (can be violated by **horizontal pleiotropy**; assessed via consistency of estimates across estimators that down-weight/exclude outliers, multivariable MR, negative-control subpopulations).
A **fourth** assumption is required to interpret the estimate — typically as the **average causal effect of the exposure across the population** — linking the statistical model to an interpretable estimand. Together these underpin **gene–environment equivalence**: that changing the exposure via genetic variation has the same effect as changing it by an environmental intervention.

**Statistical vs empirical assessment of assumptions.** Two broad approaches: **statistical** approaches impose different assumptions on the *same* variant–exposure/variant–outcome associations (e.g., the family of median estimators), but because they share the underlying data their estimates are **not orthogonal/independent** (e.g., IVW and weighted-median estimates from the same data are not independent), which can give unwarranted confidence when methods rely on similar assumptions. **Empirical** approaches bring in evidence from a wider range of study designs (variant phenome-wide associations to detect pleiotropy, family-based data to assess independence, cell/animal studies for relevance) — currently under-used but promising for assessing assumption plausibility on a case-by-case basis.

## Identification

MR's identifying assumptions are the three IV conditions plus the estimand-interpretation assumption (above); no single recipe applies to every study, so the authors stress **case-by-case assessment using all available information**.

**Internal vs external validity (Box 3).** Bias must be defined relative to the causal effect of interest. **Internal validity** can be compromised when the IV assumptions are violated (e.g., weak instruments can bias toward the phenotypic association in individual-level data and toward the null in summary-data studies; population structure or horizontal pleiotropy can bias the estimate). **External validity** depends on whether the MR estimate reflects the **real-world causal contrast of interest**: MR generally estimates the effect of a *lifetime* difference in the exposure (small genetic perturbations from conception onward), which may differ from the effect of a *temporally restricted* intervention (e.g., bariatric surgery acting on BMI at a specific age). So an MR study using BMI variants is **not** an externally valid estimate of the effect of bariatric surgery, but **can** be an unbiased estimate of the lifetime effect of differences in BMI — provided the IV assumptions hold. Assessing MR bias therefore requires **stating the real-world estimand of interest** and assessing the plausibility of the assumptions needed to estimate it.

**Evidence triangulation.** Integrating approaches with **independent forms of bias** yields more robust conclusions; the authors advocate building triangulation frameworks that combine MR with RCTs, cellular/animal models, other natural experiments, and well-conducted observational studies, with emerging examples in drug-target prioritization.

## Results

The bibliometric review (Fig. 2) maps the field: MR can be conducted with **individual-level** data (one-sample) or **summary-level** data (two-sample), the latter now dominant because summary statistics are easy to share, combine across studies (increasing effective sample size), and integrate via tools such as OpenGWAS + TwoSampleMR / MendelianRandomization packages — broadening scope but also enabling automation-driven p-hacking. Across 9,271 manuscripts, studies cover nearly all exposure–outcome category combinations, with a particular focus on molecular exposures (reflecting MR's role in drug-target prioritization) and overrepresentation of cardiometabolic/cancer/nervous-system outcomes.

**Future challenges and opportunities** (the bulk of the Perspective):
- **Diversity of samples** — most GWAS/MR use European-ancestry data; cross-ancestry work can both improve mechanistic understanding and risk spurious differential estimates (via differential LD, allele frequencies, sample sizes). The **ALDH2 / alcohol / blood-pressure** example shows how population-specific genetic variation (the p.Glu504Lys variant, carried by ~20% of East Asians, rare in Europeans) plus a credible negative-control population (low-alcohol-consuming East Asian women) can provide evidence about an environmental exposure's effects.
- **Selection bias** — large volunteer biobanks are unrepresentative; summary-data MR typically does not directly control selection/collider bias, though individual-level studies can use inverse-probability weights or g-estimation when the selection mechanism is known. Analyzing disease *progression* induces collider/selection bias.
- **Inclusion of multiple traits** — multivariable MR estimates effects of several correlated exposures but needs large samples and sufficient genetic separation; new methods are needed for complex causal networks.
- **Effects across the lifecourse** — exploiting age-varying genetic effects to estimate age-specific exposure effects (e.g., childhood vs adulthood BMI on breast cancer), limited by understanding of how variants associate with exposures over life.
- **Molecular phenotypes (Box 4)** — proteomic/pQTL instruments; **cis** variants (proximal, typically with larger effects, likely more specific) preferred over **trans**; challenges include few independent cis variants, measurement error, tissue specificity, and a lack of agreed standards for drug-target studies.

## Figures

The boxes are recorded here by caption (Convention 11).

### Figure 1 (p.986) — individual- vs summary-level MR
![Figure 1](../source-figures/sanderson-2026-mr-challenges-future-directions/curated/fig-01-page-3.png)

*Individual- and summary-level Mendelian randomization.* Panels a–d contrast individual-level MR (requires genetic g, exposure x, outcome y in the same samples; MR estimates can be compared against multivariable-adjusted phenotypic associations) with summary-level MR (variant–exposure and variant–outcome associations from the same or different datasets; βxy = Δy/Δx = (Δy/Δg)/(Δx/Δg)); instruments typically selected at P < 5×10⁻⁸. Source: Sanderson et al. (2026), Fig. 1, p.986.

*Figure from Sanderson et al. (2026), [original source](https://doi.org/10.1038/s41588-026-02546-6). © its authors or publisher; not covered by this repository's licence.*

### Figure 2 (p.987) — categorizing MR exposures and outcomes
![Figure 2](../source-figures/sanderson-2026-mr-challenges-future-directions/curated/fig-02-page-4.png)

*Categorizing exposures and outcomes used in MR studies.* A bibliographic review of exposures and outcomes reported in MR studies 2003–2024 (n = 9,271 manuscripts; 24,298 exposure–outcome pairs); point sizes = number of studies per exposure–outcome pair; marginal bar plots = studies per exposure (top) and outcome (right); particularly large numbers for molecular exposures and circulatory outcomes. Source: Sanderson et al. (2026), Fig. 2, p.987.

*Figure from Sanderson et al. (2026), [original source](https://doi.org/10.1038/s41588-026-02546-6). © its authors or publisher; not covered by this repository's licence.*

**Boxes 1–5**
Box 1 (p.985) glossary of MR terms (bias, causal effect, estimand, exposure, gene–environment equivalence, IVs, one-/two-sample, individual-/summary-level analyses, outcome); Box 2 (p.988) assessing the three IV assumptions, with DAGs (relevance / independence / exclusion restriction); Box 3 (p.989) what bias means in MR (internal vs external validity); Box 4 (p.990) plausibility of IV assumptions for the proteome; Box 5 (p.990) plausibility of IV assumptions for air pollution. Source: Sanderson et al. (2026).

## Limitations

- A forward-looking Perspective: it catalogs challenges and proposes directions rather than delivering a definitive protocol — the authors note that the approaches to assessing the assumptions "do not yield a straightforward list of methods or approaches to apply to each study," requiring case-by-case judgment.
- The bibliometric analysis is descriptive (abstract text-mining), with the caveats inherent to such scientometric reviews.
- Several proposed remedies (empirical assumption assessment, ancestrally diverse biobanks, lifecourse and molecular methods) depend on data and methods that are **not yet widely available or standardized**.

## Connections

- [src-sanderson-2022-mendelian-randomization-primer](src-sanderson-2022-mendelian-randomization-primer.md) — this paper's ref 3 (Sanderson et al. 2022, *Nat Rev Methods Primers*), the MR primer by the same lead author; the methodological foundation this Perspective looks beyond.
- [src-shapland-2024-quantitative-evidence-triangulation](src-shapland-2024-quantitative-evidence-triangulation.md) — ref 39 (Shapland et al. 2024); the quantitative triangulation framework the paper cites for integrating evidence with orthogonal biases.
- [src-dahabreh-2024-causal-inference-effects-of-interventions-observational-studies-medical-journals](src-dahabreh-2024-causal-inference-effects-of-interventions-observational-studies-medical-journals.md) — ref 35 (Dahabreh & Bibbins-Domingo 2024), cited in the triangulation discussion.
- [src-shi-2021-mr-repeated-measures-smm](src-shi-2021-mr-repeated-measures-smm.md) — ref 72 (Shi et al., *Epidemiology* 2022;33:84–94, repeated measures of a time-varying exposure via structural mean models), cited for lifecourse/time-varying MR.
- The negative-control cluster — [src-lipsitch-2010-negative-controls](src-lipsitch-2010-negative-controls.md) and the Flanders/Weisskopf NC pages — the paper repeatedly invokes **negative-control exposures/outcomes/subpopulations** as an *empirical* tool for assessing the independence and exclusion-restriction assumptions.
- The triangulation cluster — related vault pages [src-lawlor-2017-triangulation-aetiological-epidemiology](src-lawlor-2017-triangulation-aetiological-epidemiology.md) and [src-gutierrez-2025-evidence-triangulation](src-gutierrez-2025-evidence-triangulation.md) (navigational cross-links; **neither is cited in *this* paper** — Lawlor appears only as a co-author of ref 33, and Gutiérrez not at all) — connect thematically to the paper's **evidence-triangulation** thesis, whose own references include Van Hooijdonk et al. (ref 37) and Munafò, Higgins & Davey Smith (ref 38).
- Referenced in prose (no page yet): **Davies, Holmes & Davey Smith 2018** (reading MR studies, BMJ, ref 1) and **Walker et al. 2024** (reading/conducting IV studies, BMJ, ref 4); **Angrist, Imbens & Rubin 1996** (IV identification, ref 95); **Pearl 2022** (*Causality*, ref 94); **Hernán & Robins 2024** (*What If*, ref 56); **Sanderson, Richardson, Hemani & Davey Smith 2021** (negative-control outcomes in MR for population stratification, ref 90); **Burgess et al. 2024** (the MR credibility crisis, ref 13).

## Common confusions

Per CLAUDE.md Disambiguation Dictionary (Tier 1 Q4):

- **Exclusion restriction vs no horizontal pleiotropy** (cf. Disambiguation "Exclusion restriction vs No horizontal pleiotropy") — the paper frames horizontal pleiotropy (a variant directly affecting two traits) as a possible **violation of the third IV condition, the exclusion restriction** (Box 2). The two are tightly linked but not identical: the exclusion restriction is the *identifying assumption* (the variant affects the outcome only through the exposure); "no horizontal pleiotropy" is the *biological condition* under which it holds.
- **Estimand vs estimator vs estimate** (cf. Disambiguation "Estimand vs Estimator vs Estimate") — the paper's internal-vs-external-validity argument is fundamentally an **estimand** distinction: the *estimand of interest* (the real-world causal contrast, e.g. a time-limited intervention) may differ from what MR *estimates* (the lifetime effect of genetic differences in the exposure). Bias must be "defined relative to the causal effect of interest" — i.e., one must first state the estimand, then assess whether the chosen estimators/data can identify it.

## Quotes

> "The bias of any estimate must be defined relative to the causal effect of interest"

> "Thus, assessing the potential bias of Mendelian randomization estimates requires stating both the real-world causal estimand of interest and assessing the plausibility of the assumptions required to estimate that effect."

## Open Questions

- This is a *Nature Genetics* **Perspective** (a forward-looking field review with an embedded bibliometric analysis), hence `study_design: commentary` — the closest enum value for an opinion/review piece (it is not a primary MR analysis, RCT, or methods-development paper, though it contains an original scientometric review).
- `paradigm: hybrid` reflects the paper's blend of **graphical** reasoning (the IV-assumption DAGs in Box 2) and **counterfactual / potential-outcome** framing of causal effects, estimands, and the lifetime-vs-intervention contrast; a broad Perspective does not commit to a single paradigm, so the tag is a hedged inference.
- `estimand` is intentionally **omitted**: the Perspective *discusses* the MR estimand (the lifetime average causal effect of the exposure, and the internal/external-validity gap) at length but does not itself estimate a specific effect; the lifetime-ATE concept is described in prose rather than tagged.
- The bibliometric figures (10,126 abstracts; n = 9,271 manuscripts; 24,298 exposure–outcome pairs; the ~20% ALDH2 carrier frequency in East Asians; the 8 air-pollution variants with F > 10) are transcribed from the readable text; the DAGs (Box 2) and Figures 1–2 are images recorded by caption.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-21 — [hardening-sweep] (full-80 batch5, audit-only — status stays ai-verified): clean (0 confirmed). All three blind finders (visual / structural / ref-provenance) returned no candidates; the main-agent ch7-lesson spot-check (multi-year-cite + frontmatter classification) found no raw→wiki fidelity error. No fix; status unchanged. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch5.md`.

</details>
