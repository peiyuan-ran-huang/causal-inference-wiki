---
title: "Core concepts in pharmacoepidemiology: Key biases arising in pharmacoepidemiologic studies"
type: source
tags:
  - pharmacoepidemiology
  - bias
  - confounding-by-indication
  - channeling-bias
  - healthy-user-bias
  - healthy-adherer-bias
  - protopathic-bias
  - prevalent-user-bias
  - immortal-time-bias
  - misclassification-bias
  - missing-data
  - loss-to-follow-up
  - depletion-of-susceptibles
  - new-user-design
  - reverse-causality
  - negative-control
  - target-trial
  - observational
  - RWE
created: 2026-07-01
last_updated: 2026-12-27
status: cross-verified
sources:
  - acton2023coreconceptspharmacoepidemiology
citation_key: acton2023coreconceptspharmacoepidemiology
study_design: methods-paper
doi: 10.1002/pds.5547
audit_scope: facts-only
audited_on: 2026-07-01
audited_by: confirming-CI-audit-opus
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-07-01
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-07-01 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1002/pds.5547](https://doi.org/10.1002/pds.5547)

# Core concepts in pharmacoepidemiology: Key biases arising in pharmacoepidemiologic studies

**Acton EK, Willis AW, Hennessy S.** *Pharmacoepidemiology and Drug Safety.* 2023;32(1):9–18. doi:10.1002/pds.5547

## TL;DR

An educational tutorial proposing "a simple taxonomy for researchers to use as a starting point when thinking through some of the most pervasive biases in pharmacoepidemiology." Biases are stratified by whether they are best assessed with respect to the **study population** (confounding by indication, channeling bias, healthy user bias, protopathic bias), the **study design** (prevalent user bias, immortal time bias), or the **data source** (misclassification bias, missing data / loss to follow up). For each bias the paper gives a definition and a curated list of recommended references. Its case examples are built around a running type 2 diabetes / metformin cohort scenario: channeling, healthy user, protopathic, prevalent user and immortal time bias each have one that shows how the bias can distort a result, while the data-source biases share one set-up that ends in open questions; two summary tables catalogue the definitions (Table 1) and mitigation methods (Table 2).

## Background

Pharmacoepidemiology has "an increasingly important role in informing and improving clinical practice, drug regulation, and health policy", so unrecognized biases can have major real-world implications when findings are translated into practice (Abstract; §1). The paper frames its motivation around the growing use of **real-world evidence**: following the 2016 passage of the 21st Century Cures Act in the United States, there has been a particular push toward using real-world evidence to guide regulatory decision-making, with the FDA defining real-world evidence as "clinical evidence regarding the usage and potential benefits or risks of a medical product derived from analysis of real-world data" (§1, ref 1).

The paper adopts a broad definition of **bias** (§1, quoting ref 2, *A Dictionary of Epidemiology*): "an error in the conception and design of a study–or in the collection, analysis, interpretation, reporting, publication, or review of data–leading to results or conclusions that are systematically (as opposed to randomly) different from truth." Because research consumers (newscasters, hospital administrators, community leaders, social workers, politicians) "cannot and should not be expected to recognize these biases", the paper argues it is imperative that trained pharmacoepidemiology researchers be skilled at identifying and mitigating sources of bias before findings are released (§1).

## Methods

This is a **tutorial / narrative review**, not a systematic review or an empirical study. Its methodological "approach" is:

- **A three-part taxonomy.** Biases for a given exposure/outcome association are stratified "according to those best considered with respect to study population, study design, and data source" (§2). The taxonomy is presented as "a starting point" (Abstract) — the paper explicitly notes "there can be noteworthy differences in the sources and implications of biases depending on the clinical area, design, and data source for a given study", which are stated to be "beyond the scope of this review" (§2).
- **Two summary tables.** Table 1 gives each bias's definition plus a curated reference list; Table 2 gives an "abbreviated overview of potential methods and references for mitigating these biases" (§2). Recommended references "were specifically selected on the basis of their utility and applicability as guides" for trainees, early-career pharmacoepidemiologists, and experts reviewing core concepts (§2).
- **A running clinical example.** The paper supposes the reader is "designing or assessing retrospective cohort studies focused on the treatment of type 2 diabetes, specifically the oral antidiabetes drug metformin" (§2), and builds its case examples on it. The channeling and data-source examples compare a hypothetical drug ("BetterMetformin") with metformin, and the prevalent-user example compares another ("SameAsMetformin") with metformin; the healthy-user and immortal-time examples study metformin use and cancer, and the protopathic example studies insulin initiation among metformin users.
- **Complementary methodological standards.** Beyond its own taxonomy, the paper advises use of three established standards: (1) the **GRACE** (Good ReseArch for Comparative Effectiveness) Principles; (2) the **GPP** (Guidelines for Good Pharmacoepidemiology Practice) from ISPE; and (3) the **ENCePP** Guide on Methodological Standards in Pharmacoepidemiology (§2, refs 3–5).

## Identification

The paper is a pragmatic biases tutorial and does **not** frame its content in formal potential-outcomes / identification-assumption vocabulary (no explicit "exchangeability", "positivity", "consistency", or DAG notation; its figures are lists of examples and conceptual timelines, not causal diagrams). The identification-relevant threats the catalogued biases pose, as the paper itself describes them, are:

- **Confounding by indication (and its sub-forms channeling and healthy user bias)** threatens the comparability of the groups compared (in channeling, users of two drugs with similar indications): the outcome risk is affected by the drug's therapeutic indication "or the factors associated with that condition, regardless of whether the drug has a true effect on the outcome" (§3.1). This is a common-cause (confounding) mechanism. Among the references of Table 2 the paper lists one titled "A most stubborn bias: no adjustment method fully resolves confounding by indication in observational studies" (ref 51); the judgement is that title's, and the paper's own text does not repeat it.
- **Protopathic bias** threatens the temporal ordering of exposure and outcome; the paper labels it "a subset of reverse causality", arising when an early (pre-diagnosis) manifestation of the outcome triggers the drug (§3.2).
- **Immortal time bias and prevalent user bias** are **time-related design biases**. For prevalent user bias the paper names two concerns: an initial spike of the outcome after the start of the drug, which leaves the less susceptible on it, and observation that begins after the drug or its comparator was started, so that early outcomes among susceptible users may be captured inconsistently (§4.1). For immortal time bias the paper points to the **target trial**: understanding how the bias can be introduced "may be simplified by thinking about the observational study's design in contrast with the target trial (i.e., the hypothetical pragmatic randomized trial that the observational study seeks to emulate)" (§4.2, ref 41), and, per Hernán et al. (ref 42), the bias "may be introduced when the observational study fails to properly emulate the target trial's alignment of the start of follow-up, eligibility, and treatment assignment" (§4.2).
- **Misclassification bias and missing data / loss to follow up** threaten the validity of the measured exposure, outcome, and confounder data; misclassification and missingness "may be differential or non-differential between study groups" (§5.1).

*(The mapping of these paper-described mechanisms onto standard identification vocabulary is editorial; the source does not itself use that vocabulary.)*

## Results

The paper's substantive content is the catalogue of eight key biases (grouped into three taxonomy tiers), each with a definition, plus the Table 2 mitigation methods. For the biases of the first two tiers the paper also describes how they can distort a result and gives case examples (confounding by indication itself is exemplified through channeling and healthy user bias); for the data-source biases it gives one shared set-up and asks what would happen to the findings, without naming a direction (§5.1).

### Tier 1 — biases associated with the study population

**Confounding by indication** — Definition (ref 6): occurs "when the underlying diagnosis or other clinical features that affect the use of a certain drug are also related to the outcome under study." Concerns of it arise "when the risk of the outcome is affected by the condition for which the drug of interest is being given (i.e., the therapeutic indication for the drug), or the factors associated with that condition, regardless of whether the drug has a true effect on the outcome" (§3.1). The paper notes it is "frequently used synonymously or sub-categorized into a number of terms, including channeling bias and healthy user bias" (§3.1).

**Channeling bias** — Definition (refs 12,13): occurs "when interventions having similar indications are differentially prescribed to groups of patients at varying levels of risk or with prognostic differences." The predictions quoted below are those for its example study, BetterMetformin against metformin. For a comparison of a new with an established drug with similar indications, the paper identifies **three intersecting occurrences that tend to yield drug channeling (i.e., preferential prescribing)** (Figure 1):
1. When the newer drug is purported to be **safer**, it may be preferentially prescribed to those at higher risk of adverse outcomes → if risk factors are not accounted for, the study "will likely overestimate the relative risk" of the adverse outcome (e.g., lactic acidosis) for the new drug, "because of confounding by patients' baseline risk for such adverse outcomes" (§3.1).
2. When the newer drug is purported to be **more effective**, it may be preferentially prescribed to those with worse disease severity → if that severity is not taken into account, the study "will likely underestimate the relative effectiveness" of the new drug (e.g., in lowering HbA1c), "due to confounding by patients' baseline disease severity." Preferential prescribing may also occur by functional status and/or comorbidity profile (overlapping with **confounding by frailty**), but "the direction of such channeling … is highly circumstance-dependent" (§3.1).
3. When a newer drug is available, it may be preferentially prescribed to those who were **intolerant or not fully responsive** to the older drug → if these differences are not measured and taken into account, the study "will likely overestimate the relative risk" of the adverse outcome and "underestimate the relative effectiveness" of the new drug (§3.1).

**Healthy user bias** — Definition (refs 18,19): "the propensity for patients who receive one preventive therapy to also seek other preventive services or partake in other healthy behaviors." A key subtype is **healthy adherer bias** (ref 18): "when patients who adhere to preventive therapy are more likely to engage in other healthy behaviors than their non-adherent counterparts." Classic examples of preventive medications prone to this bias include statins, hormone replacement therapy, and vitamins; the paper treats metformin as a preventative treatment for type 2 diabetes. Net effect: "healthy user bias yields an overestimation of the beneficial effects of the preventative treatment"; the ways in which it "will affect a specific study should be carefully considered within the context of the specific outcome and population of interest" (§3.1). Worked example: a study finds a strong protective association between metformin and incident cancer; running the same investigation with **receipt of an influenza vaccination as a negative control outcome** also shows a strong association with metformin use — yet "there is no known biological mechanism by which taking metformin causes vaccinations, suggesting some form of confounding" (§3.1). The paper notes healthy user bias is "made exceptionally challenging" to account for "by the poor capture or lack of capture of health-related behaviors in most healthcare databases, particularly administrative claims databases" (§3.1).

**Protopathic bias** — Definition (ref 6): "interpreting a factor to be a result of an exposure when it is in fact a determinant of the exposure, and can occur when an early sign of the disease under study led to the prescription of the drug under study." Described as "a subset of reverse causality", it "should be a concern when a drug/outcome association is demonstrated for an outcome with early (pre-diagnosis) manifestations that may trigger the use of that drug", yielding "a spurious increase in the apparent association between the initiation of the drug and the diagnosis of the outcome" (§3.2). Worked example: new initiation of insulin appears to increase pancreatic-cancer risk, with the excess risk "primarily observed in the months immediately following insulin initiation" — but the biologic mechanisms that have been postulated "would be expected to result in a progressively increasing risk", so the temporal distribution suggests some underlying bias may contribute to the association; disturbances in glucose homeostasis may be an early manifestation of undiagnosed pancreatic cancer that triggered the insulin (§3.2). The paper adds that protopathic bias "may be more of an issue when using healthcare data, because the timing of the outcome's occurrence rather than its diagnosis can be particularly challenging to define within such data" (§3.2).

### Tier 2 — biases associated with the study design

**Prevalent user bias** — Definition (ref 32): systematic distortion "associated with 'the extent that time-dependent risk can result in the early attrition of those individuals most susceptible to the event and in the follow-up of low-risk individuals.'" One of the central issues is **depletion of susceptibles**. It should be a concern when (the paper lists two circumstances and does not say whether one is enough) (1) drug initiation "is followed by an initial spike in outcome occurrence and possibly subsequent drug discontinuation among susceptible individuals … leaving only those who are less susceptible to the outcome remaining on the drug over time"; (2) "[s]ome or all study observation periods begin after the initiation of the drug of interest or its comparator (i.e., study includes prevalent drug users)" (§4.1). Because there are "disproportionately more new users of newer drugs … and more long-time users of the older drug", including prevalent users leads to "a spurious overestimation of the comparative risk of adverse outcomes with the newer versus the older drug, with the bias mitigated or resolved when only incident users of both drugs are assessed" (§4.1). Important qualification: "even for studies that only evaluate incident drug users, the temporal variation in hazard from depletion of susceptibles can still bias specific measures of effect if duration of use varies by drug and there is not appropriate accounting for this duration" (§4.1). Graphically, depletion of susceptibles appears as "an early peak" in an instantaneous risk / hazard function, and as "a rapid increase and subsequent stabilization" in a cumulative incidence function (§4.1). Worked example: with lactic acidosis requiring hospitalization as the outcome, a cohort mixing incident and prevalent users finds a substantially higher risk for the newer drug (SameAsMetformin) than metformin, but "when the cohort is limited to only incident users, an equivalent risk of lactic acidosis is demonstrated" (§4.1).

**Immortal time bias** — Definition (ref 35): systematic distortion "resulting from the misclassification or exclusion of immortal time, 'a period of follow-up during which, by design, death or the study outcome cannot occur.'" It should be a concern when the answer is "yes" to any of the questions posed by **Levesque et al.** (ref 35) in their bias-identification framework (§4.2):
- "Was treatment status determined after the start of follow-up or defined using follow-up time?"
- "Was the start of follow-up different for the treated and untreated (or comparator) group relative to the date of diagnosis?"
- "Were the treatment groups identified hierarchically (one group before the other)?"
- "Were subjects excluded on the basis of treatment identified during follow-up?"
- "Was a time fixed analysis used?"

Directional effect: "the misclassification of unexposed immortal time (during which there could not have been outcome occurrence or death) as exposed time will always favor the drug exposure, yielding a spurious underestimation of its association with the outcome" (§4.2). Spurious protective associations can also arise "from exclusion or misclassification of immortal time through a number of other mechanisms", "with the magnitude of bias proportional to the amount of misclassified or excluded immortal time" (§4.2). Worked example: study follow-up begins on the date of diabetes diagnosis and metformin exposure status "for the entire study" is defined by "at least 1 prescription for metformin during follow-up"; this finds a substantial protective association between metformin and cancer, but "when metformin is re-assessed as a time dependent rather than time fixed exposure, the protective association disappears" (§4.2). The paper connects the bias to the **target trial** framework (§4.2, refs 41–42; see §Identification).

### Tier 3 — biases associated with the data source

**Misclassification bias** (exposure / outcome / confounder) — Definitions (§5.1): **Exposure** misclassification bias (ref 6) is "the error resulting from classifying study subjects as exposed when they truly are unexposed, or vice versa"; **outcome** misclassification bias is "the error resulting from classifying study subjects as having the outcome when they truly did not have the outcome, or vice versa"; **confounder** misclassification bias is "the error resulting from classifying study subjects as having the confounding factor when they truly did not have the confounding factor, or vice versa." The paper stresses that misclassification "may be differential or non-differential between study groups" (§5.1).

**Missing data / loss to follow up** — Definition (ref 43): "the unavailable information in a study which can result from subjects that are not able to be followed for the duration of the study (loss to follow up), as well as multiple other factors including 'failure to attend medical appointments, lack of measurements, failure to send or retrieve questionnaires, and inaccurate transfer of data from paper registration to an electronic database.'" Because misclassification bias, missing data, loss to follow up and their implications "are highly specific to the study question and data source", the paper does not explore its example in detail: it sets one up (BetterMetformin against metformin, with lactic acidosis requiring hospitalization as the outcome) and asks what would happen to the findings under differential and non-differential uncaptured nonadherence, surveillance, and database turnover, to spur consideration of the mechanisms (§5.1).

### Mitigation methods (Table 2)

The paper's companion table lists methods for mitigating the biases of each tier (entries as printed, apart from capitals):

- **Study population** (confounding by indication / channeling bias / healthy user bias): alternate study design selection and construction; G-estimation; instrumental variables; marginal structural models; matching; multivariable regression; propensity scores; restriction methods; standardization; stratification.
- **Protopathic bias**: lag-time approach; restricting analyses (only including populations at low risk of protopathic bias for a given exposure/outcome of interest).
- **Prevalent user bias**: new-user design; prevalent new-user design.
- **Immortal time bias**: alternate analytic approach (i.e., Mantel-Byar/time varying exposure method, landmark method, etc.); alternate study design selection and construction (i.e., active comparator new-user design, prevalent new-user design, etc.).
- **Misclassification bias**: Bayesian bias analysis; modified maximum likelihood; multiple imputation for measurement error; probabilistic bias analysis; propensity score calibration; regression calibration; simple bias analysis.
- **Missing data / loss to follow up**: complete case analysis; inverse probability weighting; missing indicator method; multiple imputation; sensitivity analyses incorporating worst case and best case scenarios; single value imputation.

## Figures

### Figure 1 (author manuscript, p. 15)
![Figure 1](../source-figures/acton-2023-core-concepts-pharmacoepidemiology-biases/curated/fig-01-page-15.png)

*Figure 1. Examples of potential channeling when comparing a new drug to an older drug with the same indication*

*Figure from Acton et al. (2023), [original source](https://doi.org/10.1002/pds.5547). © its authors or publisher; not covered by this repository's licence.*

### Figure 2 (author manuscript, p. 16)
![Figure 2](../source-figures/acton-2023-core-concepts-pharmacoepidemiology-biases/curated/fig-02-page-16.png)

*Figure 2. Select examples of behaviors that may contribute to healthy user biases (including healthy adherer bias)*

*Figure from Acton et al. (2023), [original source](https://doi.org/10.1002/pds.5547). © its authors or publisher; not covered by this repository's licence.*

### Figure 3 (author manuscript, p. 17)
![Figure 3](../source-figures/acton-2023-core-concepts-pharmacoepidemiology-biases/curated/fig-03-page-17.png)

*Figure 3. Timeline of outcome manifestation and drug exposure yielding potential for protopathic bias.*

*Figure from Acton et al. (2023), [original source](https://doi.org/10.1002/pds.5547). © its authors or publisher; not covered by this repository's licence.*

### Figure 4 (author manuscript, p. 18)
![Figure 4](../source-figures/acton-2023-core-concepts-pharmacoepidemiology-biases/curated/fig-04-page-18.png)

*Figure 4. Timeline for depletion of susceptibles relative to study start yielding potential for prevalent user bias.*

*Figure from Acton et al. (2023), [original source](https://doi.org/10.1002/pds.5547). © its authors or publisher; not covered by this repository's licence.*

### Figure 5 (author manuscript, p. 19)
![Figure 5](../source-figures/acton-2023-core-concepts-pharmacoepidemiology-biases/curated/fig-05-page-19.png)

*Figure 5. Timeline for immortal time yielding potential for bias.*

*Figure from Acton et al. (2023), [original source](https://doi.org/10.1002/pds.5547). © its authors or publisher; not covered by this repository's licence.*

<!-- The source also contains Table 1 (definitions) and Table 2 (mitigation methods). No worked numeric results are present in the paper; case examples are qualitative. -->

## Limitations

Author-stated scope limits and inherent constraints:

1. **Explicitly a "starting point", not exhaustive.** The taxonomy is offered "as a starting point when thinking through some of the most pervasive biases" (Abstract); clinical-area-, design-, and data-source-specific differences in bias sources and implications are "beyond the scope of this review" (§2).
2. **Curated, not systematic, reference lists.** References in Tables 1–2 were "specifically selected on the basis of their utility and applicability as guides" for trainees, early-career pharmacoepidemiologists, and experts reviewing core concepts (§2) — a curation, not a comprehensive bibliography.
3. **No case example worked out for the data-source biases.** Because misclassification bias, missing data, loss to follow up and their implications "are highly specific to the study question and data source, detailed exploration of a single case example for these concepts would be of lesser value" (§5.1).
4. **Case examples are hypothetical.** The illustrative scenarios are imagined studies, some of them with an invented new drug ("BetterMetformin", "SameAsMetformin") compared with metformin, within a single running type 2 diabetes / metformin setting rather than real study data.

## Connections

Related source pages (existing in vault):

- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) — Hernán & Robins 2016 (ref 41), the target-trial-emulation framing the paper invokes to explain immortal time bias.
- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) — the structural (common-cause) account of confounding underlying "confounding by indication".
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) — the structural account of selection / time-related distortion, adjacent to prevalent-user and immortal time bias.
- [src-chiodo-2023-tte-perinatal-pharmacoepidemiology](src-chiodo-2023-tte-perinatal-pharmacoepidemiology.md) — a pharmacoepidemiology review covering immortal time bias and prevalent-user bias / depletion of susceptibles with TTE-based mitigations.
- [src-hansford-2026-design-related-biases-target-trial-framework](src-hansford-2026-design-related-biases-target-trial-framework.md) — design-related biases (immortal time, prevalent-user) analysed within the target-trial framework.
- [src-caniglia-2023-sequence-target-trials-immortal-time](src-caniglia-2023-sequence-target-trials-immortal-time.md) — sequential target trials as an immortal-time-bias mitigation.
- [src-hernan-2025-structural-description-immortal-time-biases](src-hernan-2025-structural-description-immortal-time-biases.md) — structural description of immortal time biases.

Related source pages:

- [src-hernan-2025-target-trial-framework-why-when](src-hernan-2025-target-trial-framework-why-when.md) — target-trial framework (why/when).
- [src-huybrechts-2025-modern-evidence-generation-pregnancy](src-huybrechts-2025-modern-evidence-generation-pregnancy.md) — modern evidence generation in pregnancy pharmacoepidemiology.

Assumptions / concepts / methods / pitfalls:

- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) — the comparability condition that confounding by indication (and its sub-forms) violates when it is not accounted for.
- [ip-weighting](../methods/ip-weighting.md) — inverse probability weighting, listed (for missing data) among the Table 2 mitigation methods.
- [confounding](../concepts/confounding.md) — common-cause structure of confounding by indication.
- [selection-bias](../concepts/selection-bias.md) — structural counterpart to the time-related/design biases.
- [immortal-time-bias](../pitfalls/immortal-time-bias.md) — the design-tier bias catalogued here.
- [prevalent-user-bias](../pitfalls/prevalent-user-bias.md) — depletion-of-susceptibles pitfall.
- confounding-by-indication — forward-link (page not yet created).
- protopathic-bias — forward-link; reverse-causality pitfall (page not yet created).
- healthy-user-bias — forward-link (page not yet created).

## Common confusions

Per CLAUDE.md §Disambiguation Dictionary (Tier 1 Q4 mandatory):

- **Confounding vs Selection bias** ([Disambiguation row 7](../../_meta/constitution/disambiguation-dictionary.md#row-7)) — the paper's three-tier taxonomy cuts across this structural distinction. "Confounding by indication" is a **confounding** mechanism: the indication, or another clinical feature that affects the use of the drug, is a common cause of drug use and outcome. "Prevalent user bias" (depletion of susceptibles) and "immortal time bias" are **time-related / design** distortions rather than common-cause confounding: the first is closer to selection bias (attrition of susceptibles), the second results from the misclassification or exclusion of immortal time, and "misclassification bias" is a distinct measurement mechanism. The paper's own tiering (population / design / data source) is a pragmatic, not a structural (common-cause vs common-effect), partition — so a bias's tier does not by itself tell you which structural remedy applies.
- **Conditional exchangeability vs No unmeasured confounding** ([Disambiguation row 1](../../_meta/constitution/disambiguation-dictionary.md#row-1)) — wiki-side reading, since the paper uses neither term: confounding by indication breaks the condition when the clinical features that drive prescribing and are related to the outcome are not measured and taken into account. The paper's predictions for channeling carry a condition of this kind (in the third, "if these differences are not measured and taken into account", §3.1). Its remark on poor capture in administrative claims databases concerns health-related behaviors, in the discussion of healthy user bias (§3.1), not indication or severity.
- **Within-source term relationships** — the paper flags that **confounding by indication** is "frequently used synonymously or sub-categorized" into **channeling bias** and **healthy user bias** (§3.1), that **healthy adherer bias** is a subtype of **healthy user bias** (§3.1), and that **protopathic bias** is "a subset of reverse causality" (§3.2); immortal time bias is distinguished as arising from either the *misclassification* **or** the *exclusion* of immortal time (§4.2). Of the first of these usages the paper itself says "often confusingly" (§3.1).

## Quotes

Verbatim quotes are cited by the paper's numbered sections; the PMC author-manuscript pagination (labelled Pages 2–21) differs from the journal pagination (32(1):9–18), so section references are used in preference to page numbers.

> "an error in the conception and design of a study–or in the collection, analysis, interpretation, reporting, publication, or review of data–leading to results or conclusions that are systematically (as opposed to randomly) different from truth." (§1, defining bias, quoting ref 2)

> "Confounding by indication occurs 'when the underlying diagnosis or other clinical features that affect the use of a certain drug are also related to the outcome under study.'" (§3.1, ref 6)

> "confounding by indication is frequently used synonymously or sub-categorized into a number of terms, including channeling bias and healthy user bias." (§3.1)

> "there is no known biological mechanism by which taking metformin causes vaccinations, suggesting some form of confounding." (§3.1, healthy-user negative-control example)

> "protopathic bias (a subset of reverse causality) should be a concern when a drug/outcome association is demonstrated for an outcome with early (pre-diagnosis) manifestations that may trigger the use of that drug." (§3.2)

> "the misclassification of unexposed immortal time (during which there could not have been outcome occurrence or death) as exposed time will always favor the drug exposure, yielding a spurious underestimation of its association with the outcome." (§4.2)

> "understanding how immortal time bias can be introduced may be simplified by thinking about the observational study's design in contrast with the target trial (i.e., the hypothetical pragmatic randomized trial that the observational study seeks to emulate)." (§4.2, ref 41)

> "This will lead to a spurious overestimation of the comparative risk of adverse outcomes with the newer versus the older drug, with the bias mitigated or resolved when only incident users of both drugs are assessed." (§4.1, prevalent user bias)

## Open Questions

1. The paper's tiering is pragmatic (population / design / data source), whereas the structural literature (Hernán-Robins) classifies by common cause vs common effect. Would a structural cross-map (which of these eight biases are confounding, selection, or measurement biases) add value as a synthesis page, or does it risk over-formalising a deliberately introductory taxonomy?
2. Table 2 groups confounding by indication, channeling bias, and healthy user bias under one shared mitigation-method list (g-estimation, MSM, IPW, propensity scores, matching, IV, restriction, standardization, stratification). Which of these are actually effective specifically against *unmeasured* confounding by indication (vs measured confounding), given the paper's own "most stubborn bias" caveat?
3. The paper connects immortal time bias to the target trial only for that one bias. To what extent do the *other* design/population biases (prevalent-user, channeling) also reduce to target-trial specification failures (eligibility / assignment / time-zero misalignment)?
4. How do the "new-user design" and "prevalent new-user design" (Table 2, prevalent user bias) trade off internal validity against generalisability and sample size in practice?



## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

