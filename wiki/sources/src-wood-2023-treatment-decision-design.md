---
title: "Treatments for pregestational chronic conditions during pregnancy: emulating a target trial with a treatment decision design"
type: source
tags:
  - TTE
  - pregnancy
  - perinatal
  - pharmacoepidemiology
  - treatment-decision-design
  - new-user-design
  - prevalent-user-bias
  - immortal-time-bias
  - selection-bias
  - time-zero
  - healthcare-databases
  - competing-events
  - ITT
  - per-protocol
  - causal-inference
  - observational
created: 2026-06-16
last_updated: 2026-12-27
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-16
audited_by: opus-confirming-ci-audit-v1
cross_model_verified_by: codex(GPT-6)
cross_model_verified_on: 2026-12-27
sources:
  - wood2023treatmentspregestationalchronic
citation_key: wood2023treatmentspregestationalchronic
study_design: methods-paper
arxiv_id: 2305.13540
doi: 10.48550/arXiv.2305.13540
paradigm: Robins
estimand: [ITT, per-protocol]
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-27 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.48550/arXiv.2305.13540](https://doi.org/10.48550/arXiv.2305.13540)

# Treatments for pregestational chronic conditions during pregnancy: emulating a target trial with a treatment decision design

**Wood ME, Latour CD, Petito LC.** Preprint, *arXiv*:2305.13540 [stat.AP], May 2023. doi:10.48550/arXiv.2305.13540
*(arXiv preprint; not peer-reviewed at time of ingest. Affiliations: UNC Chapel Hill (Wood, Latour); Northwestern Feinberg (Petito). arXiv id, category, date, DOI and the publication status stated above are from the ingest record; the pinned PDF does not print them, and they were not re-checked against arXiv at the 2026-11-08 cross-verify.)*

## TL;DR

A methods/framework paper arguing that observational studies of **pharmacotherapy for pre-existing ("pregestational") chronic conditions in early pregnancy** can be exposed to two avoidable biases — **prevalent user bias** (studies that mix long-term/prevalent users with new initiators in the "treated" group, "introducing prevalent user bias") and **immortal time bias** (anchoring eligibility, treatment assignment, and start of follow-up at the last menstrual period (LMP) or conception, before the pregnancy is actually observed in the data, which "may result in immortal time bias"; Abstract). The proposed remedy is to **emulate a target trial using a treatment decision design (TDD)**, in which "time zero" is anchored at a **clinical encounter where treatment decisions may occur** — e.g., a preconception counseling visit or the first prenatal care visit — rather than at a purely biological landmark. The argument is illustrated with (a) a causal-DAG identification analysis of early vs late vs joint treatment effects under selection, and (b) two target-trial protocols and their database emulations, based on the pragmatic **"Stop or Go?"** (antidepressant continuation for depression) and **CHAP** (antihypertensive treatment for mild-to-moderate chronic hypertension) trials.

## Background

An increasing number of pregnancies are complicated by chronic conditions, many of which require management with medications, yet pregnant people are routinely excluded from the randomized trials used to evaluate drug safety/efficacy, so clinical guidelines rest "almost entirely" on observational data (p. 3). The paper isolates two especially problematic features of such studies when the target is treatment of a *pre-existing* chronic condition early in pregnancy:

1. **Combining prevalent and new users.** Studies that include prevalent (long-term) users will tend to under-represent people who already experienced a side effect or non-response and over-represent those for whom the drug worked — overestimating benefit and underestimating harm (**prevalent user bias**, p. 4). The **new user design** (Ray 2003, ref 12) was proposed to limit this by enrolling treatment-naïve people and counting only initiators as "treated", and it shares with target trial emulation an emphasis on aligning eligibility, treatment initiation, and start of follow-up at time zero. But new user designs are rarely used in studies of medication safety in pregnancy because (i) new initiation of a chronic-condition drug is "relatively rare in early pregnancy", limiting the data available even in large data sources; (ii) physicians and patients "may be more concerned" with whether to *discontinue / switch / continue / otherwise modify* an existing regimen — "a question that is not necessarily addressed via a new-user design, constituting misalignment of the estimand and the study design" (p. 4); and (iii) some researchers argue that "the fetus and the pregnancy are new users", an argument that requires assuming **no unmeasured common causes of the treatment (continuation) decision and the outcome**, which is often violated in studies focused on chronic conditions in pregnancy (pp. 4-5; Figure 1 example: prevalent users of second-generation antipsychotics such as olanzapine may be at lower risk for metabolic outcomes because people who had a metabolic adverse event at initiation of treatment before pregnancy are more likely to have discontinued).

2. **Choice of time zero.** Failing to align treatment assignment with eligibility and the start of follow-up (a misaligned study baseline, or "time zero") may result in bias due to the presence of immortal time and/or selection on post-exposure variables (p. 5). Crucially, in routinely collected data, "pregnancies do not enter the cohort at LMP, but at the first healthcare encounter at which the pregnancy was registered or known" (p. 7) — so any pregnancy time before contact with the healthcare system is effectively **immortal**, and the observed sample is inherently selected. The paper cites that, in the US, "about 15% of pregnant people initiated prenatal care after the 12th week of gestation, and 11% received no prenatal care at all" (p. 8, attributed to Branum & Ahrens 2017, ref 26), next to its statement that the timing of pregnancy recognition and prenatal care initiation is highly variable.

The paper says that "[t]he current work has many parallels to previous investigations on live birth bias" (p. 11; refs 5, 33). It situates itself relative to recent pregnancy-TTE work on time zero (Hernández-Díaz et al., ref 18; Caniglia et al., ref 19; Schnitzer et al., ref 20; Chiu et al., ref 21), noting these are substantial improvements but may have important limitations for questions on treatment for *pregestational* conditions, especially on treatment effects in early pregnancy (pp. 5-6).

## Methods

This is a methods/framework paper: no primary data analysis. Its substantive content is (a) the identification analysis (Figure 3, see *Identification*), (b) a catalogue of candidate time-zero anchors (Figure 2; LMP, conception, delivery/end-of-pregnancy, trimester/viability limits — biologically meaningful but not necessarily tied to a clinical encounter — versus preconception counseling, positive pregnancy test, and prenatal care initiation), and (c) two target-trial protocols with database emulations (Tables 1-2).

**The treatment decision design (TDD).** Anchoring time zero at a prenatal care encounter operationalizes the **treatment decision design** (Brookhart 2015, ref 10), "a variation on the new user design" (p. 10). Unlike the new user design, the TDD does *not* require assembling a cohort of non-users and anchoring assignment on initiation; instead it anchors treatment-group assignment at "a time point when a decision would be made, such as following the results of a lab test" (p. 10). Pregnancy is well suited to this because there are multiple clinically meaningful decision points (periconceptional encounters, first prenatal care visit). Anchoring on a recorded encounter also gives "some assurance that later selection events would be captured" (p. 10).

### Target-trial protocol 1 — based on the "Stop or Go?" trial (Table 1)

The "Stop or Go?" pragmatic RCT (Molenaar et al., ref 27) recruited pregnant people on SSRI treatment for a depressive disorder in remission/recovery and randomized them to continue the SSRI with usual prenatal care or discontinue (taper) and attend weekly cognitive therapy.

| # | Component | Target trial | Emulation in administrative data |
|---|---|---|---|
| 1 | Eligibility | Pregnant individuals **5 weeks 0 days – 15 weeks 6 days' gestation** (the source prints superscript days, 5⁰–15⁶; 5⁰ᐟ⁷–15⁶ᐟ⁷ is this page's rendering; see Figures note) with a singleton pregnancy; current use of exactly one SSRI for depressive disorder in remission/recovered; standard psychiatric exclusions (no history of mania/hypomania, bipolar disorder, suicidality, serious self-harm, any psychotic disorder, current alcohol/drug misuse, or other predominant anxiety/personality disorders needing psychotherapy >2×/month); no current severe medical condition | Same, except conditions assessed via structured data (e.g., diagnosis codes) |
| 2 | Treatment strategies | (1) **STOP** — discontinue SSRI via a 4-week tapering-off protocol under guidance of a psychiatrist + ≥8 weekly preventive cognitive-therapy sessions; (2) **GO** — continue SSRI with monitored usual care | Same, except pharmaco-treatment assessed via structured prescription data (orders/fills); discontinuation expected to be captured by 4 weeks after assignment (p. 9, not in the table) |
| 3 | Assignment | Random (equal allocation), stratified by number of prior depressive episodes; patients/providers unblinded | Assume the two arms are exchangeable after adjustment for a priori identified baseline confounders |
| 4 | Follow-up | Begins at a prenatal care visit within 5⁰ᐟ⁷–15⁶ᐟ⁷ weeks when treatment is assigned; continues to the earliest of 12 weeks post-partum, pregnancy loss, or loss to follow-up (60 days without healthcare contact) | Same, except begins at the **first** prenatal care visit in that window |
| 5 | Outcome | Maternal depressive-episode relapse or recurrence during pregnancy through 12 weeks post-partum (binary) | Same, except conditions assessed via structured data (e.g., diagnosis codes) |
| 6 | Causal contrast | Intention-to-treat effect; per-protocol effect | Per-protocol effect, including the observational analogue of the ITT effect |
| 7 | Analysis plan | ITT analysis; per-protocol analysis = IPW (baseline covariates) logistic regression with censoring at protocol deviation, weights from baseline + time-varying post-baseline covariates; pregnancy loss treated as a competing event | Same, except per-protocol uses an expanded data set with 2 replicates (1 per strategy) for each eligible individual per the **clone-censor-weight** approach |

### Target-trial protocol 2 — based on the CHAP trial (Table 2)

The CHAP pragmatic RCT (Tita et al., ref 28; *NEJM* 2022) randomized pregnant people with mild-to-moderate chronic hypertension to antihypertensive pharmacotherapy versus withholding treatment unless hypertension became severe.

| # | Component | Target trial | Emulation in administrative data |
|---|---|---|---|
| 1 | Eligibility | Pregnant individuals **prior to 23 weeks 0 days' gestation** (23⁰ᐟ⁷) with a non-anomalous singleton detected **before 14 weeks 0 days** (14⁰ᐟ⁷); chronic hypertension diagnosed prior to pregnancy or **before 20 weeks 0 days** (20⁰ᐟ⁷) without preeclampsia/gestational hypertension; exclusions (no severe HTN, secondary cause of chronic HTN, high-risk comorbidities, ruptured membranes, intrauterine growth restriction, or contraindication to common antihypertensives — nifedipine, labetalol) | Same, except conditions assessed via structured data (e.g., diagnosis codes) |
| 2 | Treatment strategies | **Antihypertensive users prior to pregnancy:** (1) continue monotherapy; (2) discontinue, re-initiate if HTN becomes severe. **Non-users prior to pregnancy:** (1) initiate any* antihypertensive monotherapy; (2) withhold unless HTN becomes severe | Same, except pharmaco-treatment assessed via structured prescription data (orders/fills); all medication changes assumed due to side effects |
| 3 | Assignment | Random, **stratified by antihypertensive use prior to pregnancy**; unblinded | Assume the two arms exchangeable after adjustment for a priori identified baseline confounders |
| 4 | Follow-up | Begins at a prenatal care visit between **14 weeks 0 days and 22 weeks 6 days' gestation** (14⁰ᐟ⁷–22⁶ᐟ⁷); continues to the earliest of 6 weeks post-delivery or loss to follow-up (60 days without healthcare contact) | Same, except begins at the **first** prenatal care visit in that window |
| 5 | Outcomes | Composite: preeclampsia with severe features (≤2 weeks after delivery), medically indicated preterm birth (<35 weeks' gestation), placental abruption, or fetal/neonatal death (≤28 days postpartum) | Same, except conditions assessed via structured data (e.g., diagnosis codes) |
| 6 | Causal contrast | Intention-to-treat effect; per-protocol effect | Per-protocol effect, including the observational analog of the ITT effect |
| 7 | Analysis plan | ITT analysis; per-protocol = IPW (baseline covariates) logistic regression with censoring at deviation, weights from baseline + time-varying post-baseline covariates; **all analyses stratified by prior antihypertensive use** | Same, except per-protocol uses an expanded data set with 2 replicates (1 per strategy) for each eligible individual per the clone-censor-weight method |

**Key authored alterations** (to make emulation more tractable, pp. 9-10): (i) **stratified randomization by pre-pregnancy antihypertensive use** in CHAP — the operational expression of the paper's argument that studies "should critically assess whether it is appropriate to combine new and prevalent users in one study" (p. 3): in this emulation the authors expect that combining them would result in prevalent user bias, so "these subpopulations will be analyzed separately" (p. 9); (ii) a **less specific tapering protocol** in "Stop or Go?" (discontinuation expected to be captured by 4 weeks post-assignment) since detailed titration is not recordable in claims; (iii) anchoring each trial's **follow-up at a prenatal visit** satisfying eligibility, where treatment is assigned — the TDD move, reflecting that real trials recruit in early pregnancy, "not at LMP or conception" (p. 10).

## Identification

Figure 3 visualizes candidate data-generating models. The goal is to estimate the average end-of-pregnancy outcome $`Y`$ under interventions on a **time-varying treatment** $`A`$ measured early ($`A_0`$) and later ($`A_1`$) in pregnancy; $`S`$ is a **selection event** (e.g., induced or spontaneous abortion) that is conditioned on (arrows from $`S`$ are drawn dashed), and $`U`$ denotes unmeasured common causes. Three contrasts are of interest (p. 6):

- early-treatment effect $`E[Y^{a_0} - Y^{a_0'}]`$,
- later-treatment effect $`E[Y^{a_1} - Y^{a_1'}]`$,
- joint-intervention effect $`E[Y^{a_0 a_1} - Y^{a_0' a_1'}]`$.

The paper's identification claims, by scenario (as stated; the DAG arrow structure is reconstructed from the Figure 3 caption, not visually inspected — see *Open Questions*):

- **Figure 3A** — $`A_0`$ randomized and affecting $`A_1`$; $`U`$ a common cause of $`S`$ and $`Y`$; treatment affects $`Y`$ but not $`S`$. **All three effects identifiable** ("conditioning on $`S`$ blocks possible backdoor paths through $`U`$", p. 7).
- **Figure 3B** — as 3A, but $`A_0`$ also affects selection $`S`$. **Only the early-treatment effect ($`A_0`$) is identifiable**: because $`S`$ is conditioned on, "a backdoor path is opened from $`A_0`$ to $`U`$ through $`S`$," blocking identification of the later-treatment and joint effects — although the paper notes these effects "may be identifiable if methods for dealing with competing risks are implemented" (p. 7; ref 21).
- **Figure 3C** — $`A_0`$ no longer randomized; $`U`$ is a common cause of $`A_0`$, $`A_1`$, $`S`$, and $`Y`$. Identification of all three effects requires the **additional assumption that all $`U`$ are measured** (ref 23); the paper adds that measuring all $`U`$ is "theoretically possible" but "unlikely to be a plausible assumption" (p. 7).

A central structural point: the **target population differs from the observed data** — the data-generating model includes all pregnancies, but observed data include only pregnancies that survived to be recorded in the healthcare system. This selection opens a backdoor path through any common causes (measured or unmeasured) of $`S`$ and $`Y`$, so "estimated effects of early exposure occurring before a pregnancy is recorded … are likely to be biased," with hard-to-predict magnitude and direction, **even when treatment is randomly assigned** (p. 7). Figure 4 then contrasts five time-zero alignments: 4A (ideal — enrol at LMP); 4B (eligible only if outcome observed — potentially the entire pregnancy is immortal); 4C (prospective identification, eligible only at first contact — immortal time limited to LMP→prenatal-care interval); 4D (align eligibility/follow-up/assignment at first prenatal visit — pre-anchor medication use may be considered baseline history, not estimated exposure); 4E (anchor at a preconception counseling visit). 4D/4E are the TDD-consistent designs.

## Results

A methods paper: the "results" are the framework itself — the two-bias diagnosis, the TDD proposal, the Figure 3 identification taxonomy, the Figure 4 time-zero alignments, and the two worked target-trial protocols (Tables 1-2). There are **no empirical effect estimates**. The quantitative content is structural: the obstetric gestational-age windows in the protocols (5⁰ᐟ⁷–15⁶ᐟ⁷ weeks for "Stop or Go?"; 14⁰ᐟ⁷–22⁶ᐟ⁷ weeks for CHAP), the discontinuation-capture window (4 weeks), the loss-to-follow-up definition (60 days without contact), and the prenatal-care-timing statistics motivating immortal time (≈15% initiate after week 12; 11% none).

## Figures

The text layer labels four figures (Figure 1-4, pages 21-24); Figures 2-4 were extracted with tier-1 captions, and Figure 1 (a vector DAG) was extracted as an uncaptioned image (visually verified — the prevalent-user-bias DAG). One page-21 fragment in `raw/` is omitted here. Tables 1-2 are transcribed inline in Methods.

### Figure 1 (page 21) — prevalent-user-bias DAG
![Figure 1](../source-figures/wood-2023-treatment-decision-design/raw/fig-01-page-21.png)

*Directed acyclic graph showing that including prevalent users of second-generation antipsychotics (e.g., olanzapine) can **underestimate** the effect of exposure on gestational diabetes, as prevalent users are at lower risk for metabolic syndrome, assuming that users susceptible to metabolic effects of the medication will have discontinued or switched their medication.*

*Figure from Wood et al. (2023), [original source](https://doi.org/10.48550/arXiv.2305.13540). © its authors or publisher; not covered by this repository's licence.*

### Figure 2 (page 22) — candidate time-zero landmarks
![Figure 2](../source-figures/wood-2023-treatment-decision-design/raw/fig-02-page-22.png)

*Study-design schematic contrasting typical biological landmarks (LMP, end of pregnancy) with healthcare-encounter landmarks (preconception counseling, positive pregnancy test, prenatal care initiation); time zero (T0) could plausibly be tied to any, depending on the research question.*

*Figure from Wood et al. (2023), [original source](https://doi.org/10.48550/arXiv.2305.13540). © its authors or publisher; not covered by this repository's licence.*

### Figure 3 (page 23) — three data-generating DAGs (A0, A1, S, Y, U)
![Figure 3](../source-figures/wood-2023-treatment-decision-design/raw/fig-03-page-23.png)

*Panel A: randomized early treatment, $`A_0 \to A_1`$, $`A_0 \perp S`$. Panel B: early treatment additionally affects selection and later treatment. Panel C: early treatment not randomized; unmeasured common causes of selection and outcome also affect early and later treatment. Arrows emanating from the selection event $`S`$ are dashed to indicate the dependence it induces.*

*Figure from Wood et al. (2023), [original source](https://doi.org/10.48550/arXiv.2305.13540). © its authors or publisher; not covered by this repository's licence.*

### Figure 4 (page 24) — five time-zero alignments
![Figure 4](../source-figures/wood-2023-treatment-decision-design/raw/fig-04-page-24.png)

*Five scenarios (A-E) for timing of eligibility, treatment assignment, and start of follow-up at LMP / end-of-pregnancy versus prenatal-care-initiation / preconception-counseling, with implications for bias from misaligned time zero (T0).*

*Figure from Wood et al. (2023), [original source](https://doi.org/10.48550/arXiv.2305.13540). © its authors or publisher; not covered by this repository's licence.*

**Tables 1-2** (transcribed inline above in Methods):
*Table 1 = "Stop or Go?" target trial + emulation; Table 2 = CHAP target trial + emulation.*

<!-- DATA-FIDELITY NOTE (inline Tables 1-2, not the figures above): the PDF prints gestational age as weeks with a bare superscript day digit and no "/7" (5⁰-15⁶, 23⁰, 14⁰, 20⁰, 22⁶), and its text layer collapses that notation (e.g., "50", "156"); the "⁰ᐟ⁷" form on this page is the vault's rendering. The gestational windows in the inline tables were reconstructed from this notation and confirmed by cross-extractor spacing (pypdf layout mode preserves the gap "5    0-156"), by every collapsed value having a valid 0-6 day-part, and on renders of PDF pp. 17, 19 and 20 (cross-verify round 3, 2026-11-08). -->

## Limitations

Author-stated (Discussion and Conclusion) and inherent:

1. **Anchoring on prenatal care can lose very-early-pregnancy and pre-pregnancy questions** — studies anchored on initiation of prenatal care "may not allow us to estimate the effects of pre-pregnancy medication regime changes and very early pregnancy exposures, particularly in the data sources often used to conduct these studies, such as insurance claims databases and population-based registries"; some such questions "may need to be framed in terms of a pregnancy-planning or pre-pregnancy cohort, or at minimum, limitations of inferences drawn from pregnancy-only cohorts must be better described" (p. 11).
2. **Systematic exclusion by access to care** — people who initiate prenatal care late, or whose access is limited for economic/social reasons, are systematically excluded under an early-pregnancy/pre-pregnancy anchor; the impact "is likely to vary by region, and particularly by availability and accessibility of affordable health care" (p. 11).
3. **Late-entry interpretation caution** — for studies enrolling after, e.g., gestational week 17, the effects of exposure before enrolment should be interpreted very cautiously, particularly if that exposure may have affected the patient's choice or ability to continue the pregnancy, since by definition those pregnancies survived the first trimester and the pre-entry period is effectively immortal (p. 12).
4. **Unresolved analytic territory** — "to our knowledge, the question of how to include prevalent users of treatments for chronic illness is unresolved, and additional analytic guidance in this topic is needed" (p. 11); "[f]uture work is needed to clarify best analytic practices for treatment effects very early in pregnancy" (p. 13).
5. **Preprint status** — recorded as not peer-reviewed at ingest (status from the ingest record, not printed in the pinned PDF); the protocols are illustrative specifications, not executed analyses.

## Connections

- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) — the big-data TTE paper (Wood ref 9) that the TDD emulation operationalizes for pregnancy
- [src-hernandez-diaz-2022-emulating-target-trial-pregnancy](src-hernandez-diaz-2022-emulating-target-trial-pregnancy.md) — companion pregnancy-TTE framework (Wood ref 18); time-zero / gestational-age-at-enrollment treatment that this paper extends toward *clinical-encounter* anchoring
- [src-chiodo-2023-tte-perinatal-pharmacoepidemiology](src-chiodo-2023-tte-perinatal-pharmacoepidemiology.md) — companion perinatal-pharmacoepi TTE methods piece (same problem space: prevalent vs new users, time zero, competing events)
- treatment-decision-design (depends-on) — the paper's headline design (Brookhart 2015); page not yet created
- new-user-design — the design of which the TDD is a variation; page not yet created
- [ip-weighting](../methods/ip-weighting.md) (uses) — IPW + clone-censor-weight for the per-protocol analysis
- [prevalent-user-bias](../pitfalls/prevalent-user-bias.md) (contradicts) — one of the two biases the TDD targets
- [immortal-time-bias](../pitfalls/immortal-time-bias.md) (contradicts) — the second targeted bias
- [selection-bias](../concepts/selection-bias.md) — only recorded pregnancies are observed, which opens a backdoor path through common causes of $`S`$ and $`Y`$ (p. 7); the paper notes parallels to live birth bias (p. 11) and cites the structural approach of Hernán, Hernández-Díaz and Robins (Wood ref 23) for the assumption that all $`U`$ are measured (p. 7)
- [intention-to-treat](../estimands/intention-to-treat.md) (assumes), [per-protocol](../estimands/per-protocol.md) (assumes) — the two contrasts both protocols specify (the paper does not rank them; "co-primary" is this vault's classification)
- [consistency](../assumptions/consistency.md), [positivity](../assumptions/positivity.md) — standard target-trial identifying assumptions implied by the emulation but **not explicitly named in this preprint** (the paper does explicitly invoke exchangeability — "exchangeable after adjustment for a priori identified baseline confounders" — and "no unmeasured common causes of treatment decisions … and the study outcome", the latter for the argument that the fetus and pregnancy are new users, p. 5)
- Related source (not yet ingested): Brookhart (2015) *AJE* "Counterpoint: The Treatment Decision Design" (ref 10) — the reference the paper cites for the TDD
- Related source (not yet ingested): Hernán & Robins (2017) *NEJM* "Per-Protocol Analyses of Pragmatic Trials" (ref 36) — one of the three references (9, 36, 37) for the clone-censor-weight approach

## Common confusions

Per CLAUDE.md Disambiguation Dictionary (Tier 1 Q4 mandatory):

- **Prevalent user bias vs immortal time bias** — both are diagnosed here but are distinct. *Prevalent user bias* is a **selection/depletion** problem (long-term survivors of a drug tend to over-represent responders), addressed in the CHAP emulation by analyzing new and prevalent users separately. *Immortal time bias* is a **time-alignment** problem (pregnancy time before contact with the healthcare system, when the pregnancy is not yet truly eligible, is effectively immortal, p. 8), addressed by aligning time zero with a real decision point. The paper focuses on them as two sources of bias, but also says that potential biases from combining new and prevalent users are exacerbated when LMP or conception is the anchor for eligibility, treatment assignment, and start of follow-up (p. 3).
- **ITT vs Per-protocol** — both protocols specify both contrasts, unranked. The ITT effect compares groups *as assigned*; the per-protocol effect compares them under sustained adherence, emulated here by censoring at protocol deviation, IPW for adherence/baseline covariates, and the clone-censor-weight expansion. Neither is read off naively from observational data.
- **Conditional exchangeability vs No unmeasured confounding** — the fetus/pregnancy-as-new-user argument is acceptable only under "no unmeasured common causes of treatment decisions (continuation of medication) and the study outcome" (p. 5) — i.e., the no-unmeasured-confounding reading of conditional exchangeability for the continuation decision; the paper argues this is "often violated" in studies focused on chronic conditions in pregnancy.
- **Confounding vs Selection bias** — in the paper, conditioning on an observed/recorded pregnancy is a **selection/collider** problem (a backdoor path through common causes of $`S`$ and $`Y`$), which this vault reads as structurally distinct from confounding of the treatment-outcome relationship; even the estimated effect of a *randomized* $`A_0`$ can be biased by this selection.

## Quotes

> "we suggest emulating a target trial using a treatment decision design, wherein "time zero" is centered around clinical landmarks where treatment decisions may occur, such as the date of preconception counseling or prenatal care initiation." (Abstract)

> "Many current guidelines surrounding pharmacotherapy in pregnancy are based on observational studies that mix these types of users, introducing prevalent user bias." (Abstract)

> "Unlike the new user design, the treatment decision design does not require assembling a cohort of non-users and anchoring treatment assignment upon initiation of a medication. Instead, the treatment decision design is more flexible, anchoring treatment group assigned upon a time point when a decision would be made, such as following the results of a lab test." (p. 10)

> "A trial emulation approach reminds us to evaluate the effect of a treatment decision based only on the information available at the time the decision is made." (p. 12)

> "Thus, estimated effects of early exposure occurring before a pregnancy is recorded in the healthcare system are likely to be biased, and the magnitude and direction of said bias will be difficult to predict, even when treatment is randomly assigned." (p. 7)

## Open Questions

1. The Figure 3 identification claims (which of the three effects are identifiable in panels A/B/C) were taken from the figure caption and surrounding prose rather than from the visually-inspected DAG arrows — the panel-A claim that "conditioning on $`S`$ blocks possible backdoor paths through $`U`$" reads differently from the standard collider intuition and warrants visual confirmation against the rendered figure.
2. The motivating statistic "11% received no prenatal care at all" (attributed to Branum & Ahrens 2017, ref 26) is higher than commonly-cited US "no prenatal care" rates (~1-2%); the underlying figure was not independently verified — confirm against ref 26 before reusing it outside this page's faithful report of Wood et al.'s claim.
3. How does the TDD's clinical-encounter anchoring trade off, in finite-sample bias and efficiency, against Hernández-Díaz et al.'s sequential-trial-emulation-with-weekly-recruitment (which anchors at the gestational week of intervention rather than at an encounter)?
4. For the per-protocol effect under the CHAP "continue vs discontinue / initiate vs withhold" dynamic strategies, which time-varying confounders (e.g., interim blood pressure, severity escalation) are realistically measurable in claims data, and how sensitive are estimates to their omission?

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-21 [hardening-sweep]: 1 confirmed fidelity fix applied (Figure 4 caption "immortal-time bias from misaligned T0" → "bias from misaligned time zero (T0)", de-narrowing to the source's generic bias scope, which covers immortal-time AND selection bias). (report _meta/audit-reports/2026-06-21-hardening-sweep-wood-2023.md)

</details>
