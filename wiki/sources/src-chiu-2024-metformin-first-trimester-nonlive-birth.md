---
title: "Metformin use in the first trimester of pregnancy and risk for nonlive birth and congenital malformations: emulating a target trial using real-world data"
type: source
tags:
  - TTE
  - target-trial-emulation
  - per-protocol
  - pharmacoepidemiology
  - pregnancy
  - metformin
  - immortal-time-bias
  - competing-events
  - cloning
  - congenital-malformations
created: 2026-07-01
last_updated: 2026-12-27
status: cross-verified
sources:
  - chiu2024metforminusefirst
citation_key: chiu2024metforminusefirst
study_design: TTE
paradigm: Robins
doi: 10.7326/M23-2038
estimand: per-protocol
audit_scope: facts-only
audited_on: 2026-07-01
audited_by: confirming-CI-audit-opus
cross_model_verified_by: codex(GPT-6)
cross_model_verified_on: 2026-11-18
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-11-18 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.7326/M23-2038](https://doi.org/10.7326/M23-2038)

# Metformin use in the first trimester of pregnancy and risk for nonlive birth and congenital malformations: emulating a target trial using real-world data

## TL;DR
Chiu et al. (*Annals of Internal Medicine*, 2024) emulate two target trials in U.S. Medicaid claims (2000–2018) to estimate the teratogenic effect of continuing metformin (adding insulin) versus switching to insulin monotherapy in the first trimester, among women with pregestational type 2 diabetes who were on metformin monotherapy before pregnancy (the primary, strict-eligibility trial; a second, broader-eligibility trial adds women who were untreated or treated with metformin, insulin, or their combinations). Under a per-protocol contrast estimated by cloning, censoring, and standardization, continuing metformin plus insulin resulted in little to no increased risk for nonlive birth (risk ratio, 1.02 [95% CI, 1.01 to 1.04]); for live birth with congenital malformations the risk ratio was 0.72 (CI, 0.51 to 1.09), and the authors state that, under conventional statistical criteria, anything between a 49% decrease and a 9% increase in malformation risk was highly compatible with their data. The paper doubles as a methods demonstration: explicitly emulating a target trial, with cloning because of the grace period, avoids the immortal-time bias that can arise in conventional exposure-classification analyses (without cloning, the risk ratio for nonlive birth was 0.94 [CI, 0.89 to 0.98]).

## Background
Women with type 2 diabetes on metformin monotherapy who become pregnant face a decision about whether to continue metformin alone or switch to insulin (with or without metformin), yet there is little evidence on metformin safety in early pregnancy. Metformin could plausibly be teratogenic by crossing the placenta; alternatively, combining it with insulin may improve glycemic control, and poor glycemic control is itself a risk factor for cardiac and central-nervous-system malformations. Because pregnant women are typically excluded from preapproval randomized trials, no direct evidence of the safety of diabetes medications during pregnancy exists before a drug is approved; postapproval trials of metformin added to insulin mostly randomized participants between 10 and 34 gestational weeks — too late to assess teratogenic effects, as most organogenesis had already occurred. Clinical guidelines recommend discontinuing noninsulin antidiabetics and switching to insulin when pregnancy is planned or recognized, but roughly 40% of U.S. women with type 2 diabetes continue noninsulin antidiabetics (mostly metformin), partly because about half of pregnancies are unplanned. In the absence of randomized trials to estimate the risk for teratogenicity for metformin, the authors use observational data to emulate a periconceptional target trial.

## Methods
A **target trial emulation** following the target-trial protocol approach the authors cite to Hernán and colleagues (refs 21–23, including Hernán & Robins 2016): the authors first specify a hypothetical pragmatic trial, then describe its emulation in the U.S. Medicaid Analytic eXtract–Transformed Medicaid Statistical Information System Analytic Files (MAX), 2000 to 2018 (Table 1). The seven protocol components:

- **Eligibility criteria** — Pregnant women aged 15 to 55 years with pregestational type 2 diabetes, identified within 90 days of last menstrual period (LMP), receiving metformin alone before LMP (≥1 metformin prescription and no other antidiabetic prescriptions in the 180 days before LMP), who had not refilled metformin from LMP to enrollment, with full Medicaid benefits for ≥180 days before an LMP between July 2000 and January 2018. Emulation adds a restriction to women with continuous insurance coverage through end of pregnancy (needed because pregnancies are identified from codes indicating delivery or end of pregnancy).
- **Treatment strategies** — Two strategies: **insulin monotherapy** (discontinue metformin and initiate insulin, but no other antidiabetics, within 90 days of LMP) versus **insulin plus metformin** (continue metformin and add insulin, but no other antidiabetics, within 90 days of LMP). After 90 days, therapies may be adjusted as clinically indicated.
- **Treatment assignment** — In the target trial, eligible women are randomly assigned to a strategy and are aware of their assignment. The emulation assumes randomization within levels of baseline covariates (age, diabetic complications, obesity, hyperglycemia, hypoglycemia, hypertension, hyperlipidemia).
- **Follow-up** — Starts at treatment assignment and ends at 90 days after birth (to allow malformation detection), nonlive birth, loss to follow-up (end of insurance eligibility), or 31 December 2018, whichever occurs first. For the emulation, Table 1 says "[s]ame as in the target trial, except no loss to follow-up" (p. 15).
- **Outcome** — Three outcomes, motivated by early pregnancy losses being a **competing event** for nonchromosomal fetal malformations: (1) **nonlive birth** (a composite of stillbirths, terminations, and miscarriages); (2) **live birth with nonchromosomal major congenital malformations**; and (3) **major congenital malformations among those with live births**. Malformations are ascertained for live-born infants only (the pathology report is rarely recorded in claims for pregnancy losses), via ≥2 diagnostic codes or a diagnostic code plus a corrective surgical procedure.
- **Causal contrast (estimand)** — Because an intention-to-treat effect may underestimate potential adverse effects such as teratogenicity, the **primary causal contrast is the per-protocol effect** (the effect had all persons adhered to their assigned strategy), not the intention-to-treat effect.
- **Analysis plan** — Risks are compared via ratios and differences. The probability of live birth is estimated by the Kaplan–Meier method to account for loss to follow-up; the risk for live birth with congenital malformations is the product of the probability of live birth and the risk for malformations among live births. Kaplan–Meier probabilities are estimated via separate pooled logistic models per group (indicators of week of pregnancy plus baseline covariates), and risk estimates are **standardized** to the baseline covariates. Data are censored when women deviate from their assigned strategy by 90 days post-LMP. Percentile-based 95% CIs come from nonparametric bootstrapping with 500 samples.

**Emulation via cloning.** Because eligible women cannot be assigned to a unique strategy at baseline under a grace period (strategies may not be identifiable until 90 days post-LMP), each eligible person is **cloned (duplicated)** and one clone assigned to each strategy; clones are then **censored** if and when their data become incompatible with their assigned strategy by 90 days post-LMP (Appendix Figure). Table 1 names the cloned population only for "the analysis for estimating risk for nonlive birth" (p. 15). Two protocol modifications were required by the claims data: restricting to women with continuous coverage through delivery, and requiring successful mother–infant linkage to evaluate neonatal outcomes.

**Two target trials and a conventional-analysis bridge.** A **strict-eligibility** trial requires metformin monotherapy before pregnancy; a **broader-eligibility** trial adds women with type 2 diabetes who were untreated or treated with metformin, insulin, or their combinations (with prepregnancy treatment added as a baseline covariate). For comparison, the authors also run conventional "metformin exposed" vs "metformin unexposed" analyses among all pregnant women with live births that do not explicitly emulate a target trial (p. 6), and show a stepwise sequence of eligibility/treatment-strategy modifications that transforms the conventional analysis into the target-trial emulation. To quantify the immortal-time bias prevented by cloning, they repeat the strict-eligibility analysis with no cloning.

## Identification
In the wiki's framing (not the authors' wording), the per-protocol effect is identified under the standard causal-inference conditions, implemented here through censoring-at-deviation plus standardization rather than IP weighting. The paper states its exchangeability-type assumptions explicitly (below); positivity and consistency are the wiki's addition of the standard conditions, not stated by the authors:
- **Conditional exchangeability / no unmeasured confounding** for treatment strategy and for adherence, given the baseline covariates. For assignment, Table 1 says "[w]e assume randomization within levels of the following baseline covariates" (p. 15). For censoring, the paper states: "This approach assumes that adjustment for baseline covariates is sufficient to adjust for potential bias due to censoring at both protocol deviation and loss to follow-up." (Wiki note, not the authors': this is a strong assumption, because adherence/deviation is a post-baseline process and only baseline covariates are adjusted for.)
- **Positivity** (wiki addition) — both strategies must be possible within covariate strata.
- **Consistency / well-defined treatment strategies** (wiki addition as an identification condition) — the two strategies are operationalized as specific dispensing patterns within 90 days of LMP.
- Two **emulation-specific selection (censoring) assumptions**, each stated as "within levels of baseline covariates": (a) women who disenrolled from insurance and those who remained enrolled have the same outcome risk; (b) among live births, deliveries with and without a successful mother–infant linkage have the same outcome risk.
- **Competing-events handling** — early pregnancy losses are a competing event for nonchromosomal malformations and late pregnancy losses prevent their diagnosis, motivating the joint "live birth with congenital malformations" outcome (which combines teratogenicity and pregnancy losses) alongside the conditional "malformations among live births".

## Results
**Cohort (strict eligibility; Figure 1).** Of 5 467 484 pregnancies (women 15–55 years, LMP July 2000–January 2018, continuous enrollment), 79 436 had pregestational type 2 diabetes; 26 600 had ≥1 metformin dispensing within 180 days before LMP; **12 489** eligible women had type 2 diabetes on metformin monotherapy before LMP. After cloning and censoring by 90 days post-LMP, **850** were in the insulin monotherapy group and **1557** in the insulin plus metformin group; by end of the grace period **670** (insulin monotherapy) and **1286** (insulin plus metformin) remained pregnant (Table 3 stricter-eligibility n = 1956 = 670 + 1286). Women receiving insulin plus metformin were more likely to be White or Asian and less likely to be Black or Hispanic; other baseline characteristics were similar (Table 2). The number of successfully linked mother–infant pairs was **1240** under stricter eligibility and **5177** under broader eligibility.

**Primary results — strict eligibility (Table 3), per-protocol, standardized:**
- **Nonlive birth**: 32.7% (95% CI, 31.4 to 33.9) under insulin monotherapy (reference) versus 34.3% (33.4 to 35.1) under insulin plus metformin; risk difference 1.6% (0.5 to 2.8); **risk ratio 1.02 (1.01 to 1.04)**.
- **Live birth with major congenital malformations**: 8.0% (5.7 to 10.2) versus 5.7% (4.5 to 7.3); risk difference −2.3% (−4.9 to 0.5); **risk ratio 0.72 (0.51 to 1.09)**.
- **Major congenital malformations among live births**: 11.8% (8.2 to 15.4) versus 8.7% (6.8 to 10.9); risk difference −3.2% (−7.1 to 1.2); **risk ratio 0.73 (0.51 to 1.14)**. Cardiac malformations were the most frequent class in both groups.

**Broader eligibility (Table 3; n = 8528):**
- Nonlive birth: 30.9% (30.4 to 31.3) versus 31.2% (30.8 to 31.6); risk difference −0.3% (−0.6 to 0.0); risk ratio 1.00 (0.99 to 1.00).
- Live birth with major congenital malformations: 7.1% (6.2 to 8.2) versus 6.0% (4.7 to 7.3); risk difference −1.1% (−2.5 to 0.3); risk ratio 0.84 (0.66 to 1.04).
- Major congenital malformations among live births: 10.3% (8.9 to 11.8) versus 8.7% (6.9 to 10.7); risk difference −1.5% (−3.6 to 0.5); risk ratio 0.85 (0.68 to 1.05).

**Conventional versus target-trial approaches (Figure 2; outcome = malformations among live births).** Estimated risk ratios were sensitive to eligibility, treatment groups, and analytic approach:
- All pregnant women with live births, metformin vs no metformin (N = 2 231 823): 1.99 (1.88 to 2.11) unadjusted; 1.29 (1.21 to 1.39) after adjustment for covariates and type 2 diabetes status.
- Women with pregestational type 2 diabetes, metformin vs no metformin (N = 31 515): 1.25 (1.15 to 1.37) unadjusted; 1.18 (1.06 to 1.31) adjusted (with pre-LMP treatment).
- Pregestational type 2 diabetes, metformin alone vs insulin alone (N = 9864): 0.71 (0.62 to 0.81) unadjusted; 0.73 (0.62 to 0.86) adjusted.
- Pregestational type 2 diabetes, metformin plus insulin vs insulin alone (N = 6749): 0.89 (0.74 to 1.04) unadjusted; 0.89 (0.71 to 1.11) adjusted (Figure 2 prints the adjusted lower bound as 0.72).
- Target-trial emulation, broader eligibility, metformin plus insulin vs insulin (N = 5177): 0.92 (0.77 to 1.10) unadjusted; 0.85 (0.68 to 1.05) adjusted.
- Target-trial emulation, strict eligibility, metformin plus insulin vs insulin (N = 1240): 0.77 (0.55 to 1.09) without adjustment; 0.73 (0.51 to 1.14) with adjustment.

**Immortal-time-bias demonstration.** When emulating the strict-eligibility target trial **with no cloning**, the estimated risk ratio of nonlive birth was **0.94 (0.89 to 0.98)** — an apparently protective estimate — versus 1.02 (1.01 to 1.04) in the cloned (properly time-aligned) analysis; the naive analysis is biased because women classified as metformin-plus-insulin users would need to carry a pregnancy longer to fill two prescriptions ("immortal time").

**Printed values that disagree with other printed values (wiki note, not the authors').** This page transcribes the values as printed; the following do not agree with other values the paper prints. (1) Strict eligibility, nonlive birth: the risk ratio is printed as 1.02 (1.01 to 1.04) (Abstract, p. 2; Results, p. 7; Table 3, p. 17), while the two printed risks, 34.3% and 32.7%, give a ratio of about 1.05; the printed risk difference, 1.6%, agrees with the risks. (2) Broader eligibility, nonlive birth: the risk difference is printed as −0.3% (−0.6 to 0.0) (Table 3, p. 17), while the printed risks, 31.2% under insulin plus metformin and 30.9% under insulin monotherapy (reference), differ by +0.3 percentage points; the risk ratio is printed as 1.00 (0.99 to 1.00) (Table 3, p. 17), while the same two printed risks give a ratio of about 1.01. (3) Metformin versus no metformin in all pregnant women with live births after adjustment: the Results give a risk ratio of 1.29 (1.21 to 1.39) (p. 8; Figure 2, p. 14), while the Discussion gives 1.25 (1.15 to 1.37) "even after adjustment for confounders and diabetes status" (pp. 8-9), the values Figure 2 prints for women with type 2 diabetes without adjustment.

## Figures

### Figure 1 (p. 13)
![Figure 1](../source-figures/chiu-2024-metformin-first-trimester-nonlive-birth/curated/fig-01-page-13.png)

*Figure 1. Flow chart of eligible individuals of the target trial restricted to metformin users before pregnancy, an US healthcare claims databases for public insured individuals (2000-2018).*

*Figure from Chiu et al. (2024), [original source](https://doi.org/10.7326/M23-2038). © its authors or publisher; not covered by this repository's licence.*

<!-- Figure 1 (flow chart of eligible individuals, strict-eligibility target trial restricted to metformin users before pregnancy, US claims 2000-2018): cascade 5,467,484 (women 15-55, LMP Jul 2000-Jan 2018, continuous enrollment LMP-180d to delivery) -> 79,436 pregestational type 2 diabetes -> 26,600 (>=1 metformin dispensing within 180d before LMP) -> 12,489 eligible (metformin monotherapy before LMP; excluded: insulin dispensing within 180d before LMP n=3709, non-metformin antidiabetic dispensing in past 180d before LMP n=10,402). Cloning n=12,489 per arm. Insulin-only dispensing LMP to LMP+90d n=850 -> remained pregnant at end of grace period n=670. Insulin+metformin dispensing LMP to LMP+90d n=1557 -> remained pregnant at end of grace period n=1286. The cascade and arm counts (5,467,484; 79,436; 26,600; 12,489; 850; 1557; 670; 1286) are transcribed into ## Results; the exclusion counts (n=3709, n=10,402) appear only in the picture and in this comment; the per-clone censoring counts (n=1287, 5373, 3422 on each arm) and the miscarriage-by-90-days counts (n=180 insulin only; n=271 insulin plus metformin) are not transcribed. Source: Chiu et al. (2024), Ann Intern Med 177(7):862-870, Figure 1. -->

### Figure 2 (p. 14)
![Figure 2](../source-figures/chiu-2024-metformin-first-trimester-nonlive-birth/curated/fig-02-page-14.png)

*Figure 2. Comparison of estimated risk ratio of congenital malformations among live births using different analytic approaches, starting from conventional analyses that did not attempt to emulate a target trial to our target trial emulation, the Medicaid Analytic eXtract, July 2000-January 2018.*

*Figure from Chiu et al. (2024), [original source](https://doi.org/10.7326/M23-2038). © its authors or publisher; not covered by this repository's licence.*

<!-- Figure 2 (forest plot: comparison of estimated risk ratio of congenital malformations among live births across analytic approaches, from conventional analyses to target trial emulation; x-axis risk ratio 0.5-2.0, log scale; error bars = 95% CI; "Not from TTE" vs "TTE" bracket grouping). All twelve point estimates + CIs + N per row transcribed into ## Results (Conventional versus target-trial approaches). Source: Chiu et al. (2024), Ann Intern Med 177(7):862-870, Figure 2. -->

<!-- Table 1 (protocol of the strict-eligibility target trial + emulation, 7 components) transcribed into ## Methods; Table 2 (baseline characteristics by treatment group and eligibility criterion) partially transcribed (mean age 29.7/31.0 strict; race/ethnicity balance noted); Table 3 (estimated risk + risk difference + risk ratio for the 3 outcomes x 2 eligibility criteria) fully transcribed into ## Results — text-layer extraction of Table 3 was column-scrambled and was corrected against the rendered page image. -->

### Appendix Figure 1 (supplement, p. 1)
![Appendix Figure 1](../source-figures/chiu-2024-metformin-first-trimester-nonlive-birth/curated/appendix-fig-01-page-1.png)

*Appendix Figure 1. Illustration of the cloning and artificial censoring for the target trial emulation comparing insulin monotherapy with insulin plus metformin strategies.*

*Figure from Chiu et al. (2024), [original source](https://doi.org/10.7326/M23-2038). © its authors or publisher; not covered by this repository's licence.*

<!-- Supplement: a separate "Appendix Figure" (Chiu - 2024 - metformin first trimester, nonlive birth outcomes - Suppl (appendix figure).pdf) depicts the cloning-and-censoring emulation of the grace period; shown above. Supplement Tables 1-3 (malformation code list, baseline-covariate code list, broader-eligibility specification) reside in a .docx supplement that could not be text-extracted (per the ingest record; not verifiable against the pinned PDFs). -->

## Limitations
The authors state (abstract): "Possible residual confounding by glycemic control and body mass index." In the Discussion, four limitations:
- First, some **residual confounding** may remain because some potential confounders (e.g., hyperglycemia, obesity) may be mismeasured by ICD codes and others (e.g., glycemic control) are unavailable; however, the magnitude is limited by strict eligibility and by comparing treatment strategies that are used in groups with balanced glycemic control in clinical practice (ref 42), and — because insulin plus metformin is typically given to patients with obesity (higher malformation risk) — further adjustment would arguably reduce the relative risk for insulin plus metformin versus insulin alone.
- Second, some women in the insulin-alone group may be using remaining supplies of metformin dispensed before LMP, but the proportion is expected to be too small to induce much bias.
- Third, malformations were ascertained during the 90 days after delivery, which may underestimate malformation frequency; however, most major congenital malformations are diagnosed within 3 months after birth, and the relative risk remains unbiased if, as expected, diagnosis specificity is high and sensitivity is nondifferential between strategies.
- Fourth, the authors emulated a **pragmatic** target trial without primary data collection or outcome adjudication; the quality of both the pragmatic trial and its emulation depends on the quality of routinely recorded health-care data.

## Connections
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) (uses) — the target-trial-emulation framework this study instantiates (specify protocol → emulate → estimate).
- [src-hernan-2020-what-if-ch22-target-trial-emulation](src-hernan-2020-what-if-ch22-target-trial-emulation.md) (uses) — Hernán & Robins' textbook treatment of target trial emulation, including grace periods and per-protocol effects.
- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) — cited here (ref 21, with refs 22 and 23) for the target trial whose protocol the authors specify.
- [src-hernandez-diaz-2022-emulating-target-trial-pregnancy](src-hernandez-diaz-2022-emulating-target-trial-pregnancy.md) — cited here (ref 24); companion pregnancy target-trial emulation by overlapping authors (Hernández-Díaz, Huybrechts, Chiu), COVID-19 vaccination initiated during pregnancy, proposed there as sequential weekly trials with matched controls (neither a grace period nor cloning appears in that paper).
- [src-chiodo-2023-tte-perinatal-pharmacoepidemiology](src-chiodo-2023-tte-perinatal-pharmacoepidemiology.md) — methodological companion on emulating target trials specifically in perinatal pharmacoepidemiology (challenges this paper confronts).
- [src-wood-2023-treatment-decision-design](src-wood-2023-treatment-decision-design.md) — target trial for treatments of pregestational chronic conditions in pregnancy (a treatment-decision-design sibling; a Wood algorithm identifies pregestational type 2 diabetes here, ref 33).
- [src-leonard-2025-labetalol-nifedipine-pregnancy](src-leonard-2025-labetalol-nifedipine-pregnancy.md) — pregnancy pharmacoepidemiology target-trial sibling (antihypertensives).
- [src-ditosto-2026-antihypertensive-gestational-hypertension-botswana](src-ditosto-2026-antihypertensive-gestational-hypertension-botswana.md) — pregnancy target-trial sibling (a series of emulated trials for antihypertensives).
- [src-fu-2026-time-zero-alignment-target-trial](src-fu-2026-time-zero-alignment-target-trial.md) — aligning eligibility and treatment assignment at time zero; the grace-period-plus-cloning design here is one solution to the time-zero-alignment problem that prevents immortal time.
- [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md) (uses) — the standardization machinery used to adjust for baseline covariates.
- [src-hernan-2020-what-if-ch17-causal-survival-analysis](src-hernan-2020-what-if-ch17-causal-survival-analysis.md) (uses) — Kaplan–Meier survival estimation (used here to account for loss to follow-up, which that chapter defers to Part III).
- [src-chiu-2022-well-defined-interventions-nutritional](src-chiu-2022-well-defined-interventions-nutritional.md) — same first author (Chiu); in the wiki's reading, the "well-defined intervention" discipline that the two explicit treatment strategies follow (that paper is not cited here).
- [positivity](../assumptions/positivity.md) (assumes) — both strategies possible within covariate strata.
- [consistency](../assumptions/consistency.md) (assumes) — the two dispensing-defined strategies are well-defined interventions.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — no unmeasured confounding (for strategy and for adherence/censoring) given baseline covariates.
- [vague-intervention](../pitfalls/vague-intervention.md) — the paper's use of two operationally specific strategies is the counter to ill-defined "metformin exposed" vs "metformin unexposed".
- [src-yland-2024-metformin-pregnancy-pregestational-t2dm](src-yland-2024-metformin-pregnancy-pregestational-t2dm.md) — batch sibling on metformin in pregnancy (perinatal outcomes in pregestational type 2 diabetes).

## Common confusions
- **ITT (TTE) vs Per-protocol (TTE)** (Disambiguation Dictionary) — this paper is a clean illustration of *why the choice matters for safety*. In general (Disambiguation Dictionary framing, not this paper's statement), ITT preserves randomization-style analysis (everyone analyzed as assigned regardless of adherence), while the per-protocol effect estimates the effect under sustained adherence and generally requires g-methods or adjustment for time-varying confounding by adherence; this paper instead assumes that adjustment for baseline covariates suffices for censoring at protocol deviation and loss to follow-up. The authors choose the per-protocol effect because "an intention-to-treat effect may underestimate potential adverse effects (such as teratogenicity)". They operationalize the per-protocol effect by censoring clones at deviation and standardizing to baseline covariates.
- **Confounding vs Selection bias** (Disambiguation Dictionary) — the emulation's two extra assumptions (restricting to continuous insurance coverage; requiring mother–infant linkage) are *selection* mechanisms (conditioning on staying enrolled / on successful linkage), handled here by assuming they are independent of the outcome within covariate strata (in the wiki's reading, not by confounder adjustment per se). In the wiki's reading, the immortal-time artifact removed by cloning is a design-induced bias (classification on treatment information not available at time zero), distinct from confounding.

## Quotes
*(Page numbers refer to the PMC author-manuscript pagination of this PDF, which runs pages 2–17; the version of record is Ann Intern Med. 2024;177(7):862–870.)*

> "To evaluate the teratogenicity of metformin use in the first trimester of pregnancy." (Abstract — Objective, p. 2)

> "Because an intention-to-treat effect may underestimate potential adverse effects (such as teratogenicity) (27, 28), our primary causal contrast of interest is the per protocol effect, that is, the effect if all persons had adhered to their assigned treatment strategy (29)." (Methods — Causal Contrasts, p. 4)

> "Under conventional statistical criteria, anything between a 49% decrease and a 9% increase in risk for congenital malformations was highly compatible with our data." (Abstract — Conclusion, p. 2)

> "By explicitly emulating a target trial, we avoided design-induced biases when estimating the risk for nonlive birth. Specifically, we avoided the 'immortal time' that can arise in conventional analyses that classify women on the basis of treatment information that was not available at time zero." (Discussion, p. 9)

## Open Questions
- The primary estimand is the per-protocol effect under the assumption that baseline-covariate adjustment suffices to control censoring-at-deviation bias; adherence/deviation is a post-baseline process, so how sensitive are the estimates to time-varying confounding of adherence that IP-weighted per-protocol analyses would additionally address?
- Results derive from U.S. Medicaid (publicly insured) 2000–2018 with ICD-coded confounders and no glycemic-control measure — how far do they generalize to other populations and to metformin monotherapy (rather than metformin plus insulin) in early pregnancy?
- The authors suggest current guidelines to switch from metformin to insulin before pregnancy "may require reconsideration" — what additional triangulating evidence (other databases, designs, or the broader-eligibility trial) would be needed before guideline change?

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->


