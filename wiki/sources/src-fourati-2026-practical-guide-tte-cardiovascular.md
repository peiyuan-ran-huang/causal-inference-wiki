---
title: "A practical guide to target trial emulation: connecting randomized trials and real-world data in cardiovascular research"
type: source
tags:
  - TTE
  - target-trial-emulation
  - cardiovascular-prevention
  - real-world-data
  - observational
  - causal-inference
  - propensity-score
  - IPTW
  - IPCW
  - g-computation
  - g-estimation
  - ATE
  - ATT
  - ITT
  - per-protocol
  - time-zero
  - immortal-time-bias
  - prevalent-user-bias
  - negative-control
  - competing-risks
  - missing-data
  - sequential-trial-emulation
  - pharmacoepidemiology
created: 2026-07-25
last_updated: 2026-11-28
status: cross-verified
sources:
  - fourati2026practicalguidetarget
citation_key: fourati2026practicalguidetarget
study_design: methods-paper
doi: 10.1093/eurjpc/zwag267
pmid: 42175748
paradigm: Robins
estimand: [ATE, ATT, ITT, per-protocol]
audit_scope: facts-only
audited_on: 2026-07-26
audited_by: CI-wiki-audit-v0.2
cross_model_verified_by: codex(gpt-6)
cross_model_verified_on: 2026-11-28
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-11-28 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1093/eurjpc/zwag267](https://doi.org/10.1093/eurjpc/zwag267) · [PubMed 42175748](https://pubmed.ncbi.nlm.nih.gov/42175748/)

# A practical guide to target trial emulation: connecting randomized trials and real-world data in cardiovascular research

## TL;DR

A cardiology-facing practical guide to [target trial emulation](../methods/target-trial-emulation.md), written for clinical readers rather than methodologists. Its organising claim is that **target trial emulation (TTE) is a design-first discipline, not an analytical technique**: the target trial protocol fixes the causal question, and while "statistical methods are important", within the TTE framework they are "explicitly subordinated to the target trial design" (pp. 10–11). Around that claim it assembles four things the vault's existing Hernán-group TTE pages do not carry in one place — a clinician's glossary of the methodological vocabulary (Table 1), a **method-selection rule keyed to estimand and treatment strategy** rather than to statistical preference (Table 5), a **fully worked seven-component protocol** for a real cardiovascular question (Table 4, beta-blocker discontinuation after acute coronary syndrome), and a treatment of **negative control analyses as design diagnostics** within TTE. The paper is explicit that it does not claim TTE solves observational inference: it "does not eliminate residual confounding and should be viewed as complementary to, rather than a substitute for, randomized evidence" (Abstract, p. 1).

## Background

The paper's motivating problem is the mismatch between the growth of real-world data (RWD) and the reliability of the analyses run on it. Randomized controlled trials "remain the cornerstone of causal inference in clinical epidemiology" (p. 2), but long follow-up, large sample sizes, ethical constraints, cost, and rapidly evolving therapeutic strategies often make randomization "impractical or impossible"; and once a drug is approved for an indication, trials are infrequently conducted to evaluate potential benefits beyond that original scope (p. 2). Meanwhile RWD — electronic health records, administrative databases, disease registries, integrated health data warehouses — has expanded intensely over the last decade (p. 2).

The authors locate the failure specifically in **design**, not only in confounding. Confounding, selection bias, and measurement error are "well-recognized threats, but equally important are biases introduced by inappropriate study design"; in cardiovascular research, misalignment of eligibility criteria, treatment initiation, and follow-up, together with poorly defined causal estimands, "have repeatedly led to spurious findings", and avoidable design biases such as immortal time bias or prevalent user bias "can generate treatment effects that exceed those plausibly attributable to residual confounding" (p. 2). This is the same design-over-adjustment argument the vault already carries from [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) and [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md), restated for a cardiology readership.

Two uptake statistics motivate the guide, both attributed to prior literature rather than generated here. A scoping review is cited for "[t]he growth of TTE in cardiovascular research" — a rise "from fewer than 20 publications per year prior to 2018 to over 200 per year by 2022" (p. 3, the paper's reference 24). Against that growth, a systematic review of "188 observational studies explicitly designed to emulate a target trial found that one quarter did not fully specify the target trial protocol" (p. 3, the paper's reference 25 — this is [src-hansford-2023-reporting-observational-studies-emulating-rcts](src-hansford-2023-reporting-observational-studies-emulating-rcts.md), already in the vault). The authors position their guide as extending prior overviews — the paper cites "[s]everal", **including** a nephrology-oriented practical guide and a reporting-practice systematic review — by focusing on cardiovascular prevention, providing a fully worked protocol example, and addressing comparative selection of analytical methods and the use of negative controls as design diagnostics, "elements not covered in prior overviews" (p. 3).

## Methods

This is a narrative review / educational article (journal section: *CLINICAL PRACTICE/EDUCATION — Public health*). It reports no primary data and no new analysis; its content is a protocol framework, five exhibit tables, three figures, and a set of worked illustrations drawn from published cardiovascular TTE studies. Table 2 summarises "10 representative original TTE studies published between 2020 and 2026 in high-impact cardiovascular journals" (p. 3).

### The seven protocol components — and how this paper partitions them

The paper's core structure is "the 7 key components" of the target trial protocol (p. 3). **An important reading caution: the paper presents the protocol components in four places and partitions them differently in each.** This is a presentational inconsistency internal to the source, recorded here rather than silently harmonised:

| Where | How the seven are partitioned |
|---|---|
| Abstract (p. 1) | eligibility criteria · treatment strategies · assignment procedures · **time zero definition** · outcomes · estimand · statistical analysis plan — *follow-up is not named as a component* |
| Figure 1 + the numbered body list (pp. 5–10) | eligibility criteria · treatment strategies · assignment procedures · **time zero (T0) and follow-up** *(merged, component 4)* · outcomes · causal estimand · statistical analysis plan |
| Table 3 (p. 8) | lists **eight** rows — eligibility criteria · treatment strategies · assignment procedure · **time zero** · **follow-up** *(separate rows)* · outcome definition · causal estimand · statistical analysis plan |
| Table 4 (pp. 9–10) | eligibility criteria · treatment strategies · **treatment assignment and time zero (T0)** *(merged, component 3)* · follow-up period · outcomes · causal contrast (estimand) · statistical analysis plan |

The elements drawn on across the four are: eligibility, treatment strategies, assignment, time zero, follow-up, outcome, causal estimand, analysis plan — with the Abstract omitting follow-up, Table 3 listing all eight separately, and the body list and Table 4 each merging a different pair to reach seven. Relative to the Hernán–Robins component list carried on [target-trial-emulation](../methods/target-trial-emulation.md) (eligibility criteria, treatment strategies, treatment assignment, start and end of follow-up, outcome, causal contrast, analysis plan), this paper **names time zero as its own component** rather than leaving it implicit in "start of follow-up"; whether that is a genuine refinement or a presentational choice is left open at § Open Questions. See § Common confusions.

The body's own numbered treatment (pp. 5–10) runs:

1. **Eligibility criteria** define the population in which the causal effect is to be estimated, and in cardiometabolic disease often correspond to "a clinically meaningful decision point". Eligibility "should be defined using information available at baseline, without conditioning on future events or measurements" — conditioning on a follow-up diagnostic test "implicitly conditions inclusion on a future event", excluding by design those who experience early events, die, or disengage from care, and thereby shifting the causal question from "What is the effect of initiating treatment at baseline?" to "What is the effect among patients who survive and remain under observation long enough to be assessed?" (p. 5).
2. **Treatment strategies** are "the central objects of comparison", to be formulated as clearly specified, actionable clinical decisions. Vague exposure definitions such as "ever use" or "current use" "do not correspond to well-defined strategies and are therefore difficult to interpret causally" (pp. 5, 7) — the pitfall the vault records at [vague-intervention](../pitfalls/vague-intervention.md). Explicit specification also requires defining permissible deviations (discontinuation for intolerance, switching after adverse events). Worked example of an adequate definition: "initiation of a sodium–glucose cotransporter-2 inhibitor within 14 days of eligibility, vs. initiation of a dipeptidyl peptidase-4 inhibitor" (p. 7).
3. **Assignment procedures** describe how individuals would be allocated in the hypothetical trial; in observational emulation, assignment "must be approximated analytically by adjusting for confounders that influence treatment choice at baseline" (p. 7). Critically: propensity-score methods "do not define the causal question but serve to implement the assignment mechanism specified by the target trial protocol", so method choice "should therefore be guided by the estimand of interest rather than by statistical convention" (p. 8).
4. **Time zero (T0) and follow-up.** T0 "marks the moment at which eligibility is satisfied, treatment strategy is assigned, and follow-up begins"; in observational cardiovascular studies, misalignment of these elements is "a common source of bias, particularly immortal time bias and selection bias" (p. 8).
5. **Outcomes** must be defined consistently with the target trial, including method and timing of ascertainment; in cardiovascular prevention they are often time-to-event and may involve competing risks such as non-cardiovascular death, and should avoid reliance on post-baseline information that could induce selection bias (p. 10).
6. **The causal estimand** specifies the exact effect targeted, which in TTE "typically involves distinguishing between the effect of initiating a treatment strategy at baseline and the effect of adhering to a strategy over time". This distinction "determines whether adjustment for time-varying confounding is required" (p. 10).
7. **The statistical analysis plan** specifies how the emulation is implemented — confounding-control methods, handling of censoring and competing risks, effect scale. "While statistical methods are important, within the TTE framework they are explicitly subordinated to the target trial design. A well-specified protocol constrains the analysis and reduces the risk of data-driven or post hoc analytic decisions" (pp. 10–11).

### The worked protocol (Table 4)

Table 4 gives a side-by-side hypothetical-RCT vs observational-emulation specification for **discontinuation vs continuation of beta-blockers 12 months after acute coronary syndrome (ACS) in patients with preserved or mildly reduced left ventricular ejection fraction**, based on the paper's reference 28 (Johner et al. 2025, *Eur J Prev Cardiol*). Selected specifications, as stated in the table (pp. 9–10):

- **Eligibility** — adults hospitalized for ACS (STEMI or NSTEMI); LVEF ≥40% on echocardiography at discharge; receiving beta-blocker therapy at hospital discharge; no prior heart failure diagnosis; no mandatory beta-blocker indication other than ACS. Emulated in the SPUM-ACS prospective Swiss cohort.
- **Treatment assignment and T0** — "T0 = 12-month follow-up visit"; new-user design, with patients who discontinued before 12 months excluded "to avoid prevalent-user bias and immortal time bias"; IPTW used to balance groups at T0.
- **Follow-up** — from T0 until first MACE, death, loss to follow-up, or end of study; censored at treatment switch, withdrawal, loss to follow-up, or administrative end; "Median follow-up approximately 3 years"; vital status via registry linkage.
- **Outcomes** — primary MACE, a composite of all-cause death, non-fatal MI, unstable angina, or stroke. Cardiovascular death was not separately available, so "all-cause death used as a conservative proxy"; competing risks handled with Fine–Gray models for non-fatal outcomes. The table’s key-methodological-considerations column conditions that judgment: "When cardiovascular death is unavailable, all-cause death is an acceptable proxy in populations with low non-cardiovascular mortality" (p. 9).
- **Causal contrast** — both ITT ("all patients analysed as assigned at T0, weighted by IPTW") and per-protocol ("patients censored at treatment switch … reweighted by IPCW to correct for informative censoring"). The table's own gloss: "ITT estimates the effect of the treatment decision; PP estimates the biological effect of treatment adherence. Both are clinically meaningful."
- **Analysis plan** — IPTW using a propensity score with covariates listed as age, sex, ACS type, LVEF, angina severity, hypertension, diabetes, prior MI, antithrombotic therapy, lipid-lowering therapy, ACE inhibitor/ARB; stabilized weights; SMD <0.10 as balance target; Fine–Gray models for non-fatal competing-risk outcomes; sensitivity analyses with complete-case and multiple imputation. Covariate selection "should be guided by a DAG to include confounders and exclude colliders and instruments"; "Balance diagnostics (SMD, weight distribution) must be reported"; "EPV ≥10 recommended for both the propensity score and outcome models".

> **Count note (source-internal, not a wiki correction):** the body describes Johner et al. as "balancing 12 baseline covariates including ACS type, LVEF, comorbidities, and concurrent medications" (p. 13), whereas Table 4's enumerated covariate list names eleven items. The two are not obviously reconcilable from this paper alone (the body's "12" is a claim about the cited study, not about Table 4). Reported as stated; no count is asserted here.

### Method selection (Table 5)

Table 5 compares four analytical approaches by target estimand — reproduced verbatim in § Results below. The paper frames the rule as "a practical principle" illustrated by its examples: "the analytical method should follow from the treatment strategy" (p. 13): for point-treatment TTE (a single baseline decision such as initiation vs non-initiation), IPTW or propensity-score matching "are generally sufficient and preferred for their transparency and interpretability"; for sustained strategies with time-varying confounding, particularly per-protocol analyses where patients are censored at treatment switch, "g-computation is the recommended approach" — restated more strongly later in the same discussion, "[w]hen the strategy is sustained, dynamic, or involves time-varying confounders, g-computation is required" (p. 13) — though "[i]ts principal limitation is greater reliance on correct specification of the outcome model, and its implementation requires bootstrapping for valid confidence intervals" (p. 12); and where robustness to model misspecification is a priority, doubly robust methods such as augmented IPTW or targeted maximum likelihood estimation "combine propensity score and outcome models, providing valid estimates if either model is correctly specified" (p. 13).

**Software note.** In the analytical-methods section the paper states: "Researchers implementing TTE are referred to the TrialEmulation R package (https://cran.r-project.org/web/packages/TrialEmulation/index.html)" (p. 11). This is a **referral only** — the paper does not use, demonstrate, or benchmark that package. Supplementary File S2 scopes the referral by design type, directing researchers "seeking to implement sequential trial emulation" to that package (Suppl. p. 5), while its own scripts implement a point-treatment pipeline (Script 1) and use `RISCA` for g-computation (Script 4) (Suppl. p. 5; see § Connections). The referred package has its own vault page at [trial-emulation-r-package](../entities/trial-emulation-r-package.md).

### Sequential trial emulation

Treated as "a special case for time-varying eligibility" (p. 14). Where patients become eligible and treatment decisions are made continuously over calendar time, a fixed-baseline design "introduces two related problems" — later-eligible patients "are either excluded entirely or pooled with earlier patients despite different clinical contexts and calendar-time confounders", and fixing baseline at the start of data collection "creates immortal time for patients who initiate treatment later" (p. 14). Sequential trial emulation "resolves both problems by constructing a series of overlapping 'person-trials', each anchored to its own T0"; all person-trials are pooled and "a discrete-time hazard model, typically pooled logistic regression, is fitted"; propensity-score methods are applied within each person-trial at its own T0; and because the same individual may appear in multiple person-trials, "standard errors must be corrected for within-person clustering using robust variance estimation or bootstrapping" (p. 14). Patients switching from untreated to treated are censored at that point and may reappear in a later person-trial as initiators; if that switching is informative, it "must be addressed using inverse probability of censoring weights (IPCW)" (p. 14). The paper gives explicit appropriateness conditions (i–iii) and states it is "less appropriate when eligibility is defined by a single discrete event (e.g. hospital discharge) or when data are not available at sufficiently fine temporal resolution to define meaningful sequential intervals" (p. 14). The vault's methodological treatments are [src-keogh-2023-sequential-trials-and-msm](src-keogh-2023-sequential-trials-and-msm.md) and [src-limozin-2025-inference-procedures-sequential-trial-emulation](src-limozin-2025-inference-procedures-sequential-trial-emulation.md).

### Negative control analyses

Presented as "an increasingly recognized diagnostic tool in TTE" whose "logic mirrors that of placebo arms or sham procedures in RCTs" (p. 16). Two types are distinguished: a **negative control outcome** shares the confounding structure of the primary outcome but cannot plausibly be affected by the treatment; a **negative control exposure** shares the confounding structure of the treatment but has no plausible causal effect on the primary outcome. Three selection criteria are given, framed as properties of the *ideal* control: "The ideal negative control outcome or exposure should: (i) be influenced by the same measured and unmeasured confounders as the primary analysis; (ii) have no plausible biological pathway through which the treatment could affect it; and (iii) be reliably captured in the available data" (p. 16). The paper states an explicit two-sided limitation, preserved here with its original force: **"a null result does not guarantee the absence of residual confounding"** — a negative control outcome only weakly related to the confounders of interest has low power to detect bias — and conversely a non-null result "requires careful interpretation, as it may reflect an unsuspected biological relationship rather than confounding"; controls "should therefore be pre-specified and their selection justified in the target trial protocol, rather than chosen post hoc from among the available outcomes" (p. 16). The vault's foundational source is [src-lipsitch-2010-negative-controls](src-lipsitch-2010-negative-controls.md) (this paper's reference 21).

## Identification

The paper is explicit that TTE is a design framework layered on the counterfactual framework, not a substitute for identification assumptions. It states that TTE "is grounded in the counterfactual framework of causal inference, in which causal effects are defined as contrasts between potential outcomes under alternative treatment strategies", and that in observational studies baseline exchangeability "does not hold by design and must instead be approximated through careful study design and appropriate analytical adjustment" (p. 3).

The identifying conditions it invokes, in its own vocabulary:

- **Exchangeability** — Table 1 defines it as "Treatment groups are comparable, patients who received treatment A would have had the same outcomes as patients who received treatment B, had their treatments been swapped" (p. 4). Confounders "must be measured prior to T0 to approximate exchangeability between treatment groups" (p. 15). Vault page: [conditional-exchangeability](../assumptions/conditional-exchangeability.md) — note the paper writes bare "exchangeability" (twice "baseline exchangeability") and never "conditional exchangeability"; the vault term makes explicit the conditioning the paper leaves to its "measured prior to T0" requirement.
- **Positivity** — Table 1: "Every eligible patient has a non-zero probability of receiving each treatment strategy" (p. 4). Operationally, "[e]xtreme weights in IPTW analyses signal positivity violations and may indicate that the TTE is not feasible with the available data; in such cases, revisiting the eligibility criteria or comparator definition is preferable to further refinement of the statistical model" (p. 11). Restated in Limitations: violations "can limit the feasibility of TTE", and extreme weights or limited overlap "should be interpreted as signals that the causal question may not be answerable with the available data, rather than as problems to be resolved solely through additional modelling" (p. 18). Vault page: [positivity](../assumptions/positivity.md).
- **Adequate measurement of confounders, correct model specification, and absence of substantial unmeasured confounding** — the three named among the "strong and largely untestable assumptions" on which even a carefully designed TTE relies (p. 17).

The paper does **not** state a consistency / well-defined-intervention assumption under that name; its nearest equivalent is the requirement that treatment strategies be "explicit, actionable clinical interventions" (p. 15). Scope of this negative observation: a full-text read of the article body, Table 1 glossary, and figure captions found no use of "consistency" or "SUTVA" as a named identifying assumption; the DAG-based covariate-selection discussion is where the paper places its structural reasoning instead.

Its stated identification stance on the estimand choice runs in a single p. 11 paragraph with two halves: an ATE "is conceptually closest to the intention-to-treat effect in RCTs and is often the most relevant for informing treatment initiation decisions, guideline recommendations, or population-level policies", while an ATT "may be appropriate for certain questions, such as evaluating outcomes among treated patients in routine practice", it "implicitly restricts the target population and therefore emulates a different trial" — "estimates targeting the ATT cannot be interpreted as reflecting the effect of assigning treatment in the full eligible population" (p. 11).

## Results

No primary results. The quantitative content is (a) literature statistics, (b) rule-of-thumb thresholds, and (c) numbers quoted from the cited studies. Reproduced verbatim:

**Literature statistics**

| Quantity | As stated | Source in paper |
|---|---|---|
| TTE publication growth — scoped by the source to TTE "in cardiovascular research" | "fewer than 20 publications per year prior to 2018 to over 200 per year by 2022" | p. 3, ref 24 |
| Protocol under-specification | of "188 observational studies explicitly designed to emulate a target trial … one quarter did not fully specify the target trial protocol" | p. 3, ref 25 |
| Studies tabulated | "10 representative original TTE studies published between 2020 and 2026" | p. 3, Table 2 |

**Thresholds and rules of thumb** (p. 11)

- Balance: covariate balance after adjustment "must be verified using standardized mean differences (SMD < 0.10 is the commonly accepted threshold)" (p. 11).
- Events per variable: "A threshold of 10 EPV is widely cited for Cox proportional hazards and logistic regression models, but it is a rule of thumb rather than a formal criterion, and its application requires judgement" (p. 11). Simulation evidence "suggests that this threshold can be relaxed when models include few predictors or when the analytical goal is confounding control rather than prediction"; nevertheless "EPV below 5 is associated with substantially greater risk of bias and unreliable confidence interval coverage", and "the absolute number of outcome events has been shown to be as influential as the EPV ratio itself" (p. 11).
- Suggested feasibility floor, offered as an example rather than a standard: "requiring a minimum of 10–15 outcome events and at least 50 exposed individuals before conducting any weighted or matched analysis, with treatment subgroups failing to meet these criteria reported as descriptive summaries only" (p. 11).

**RCT-DUPLICATE concordance** (p. 18, the paper's references 47 and 48)

- First series: "In a first series of 10 prospectively designed emulations of cardiovascular outcome trials, TTE-derived estimates were consistent with the corresponding RCT in 8 of 10 cases, with 9 of 10 meeting at least one pre-specified agreement criterion."
- Second series: "A subsequent series of 32 emulations found an overall correlation of r = 0.82 between TTE and RCT estimates, rising to r = 0.93 in emulations where the original trial design could be closely replicated, and falling to r = 0.53 when key design elements could not be faithfully reproduced." (The 32-emulation study is [src-wang-2023-rct-duplicate-32-trials](src-wang-2023-rct-duplicate-32-trials.md) in the vault.)
- Three contributors to discordance are identified: "design emulation differences, unavoidable gaps between the original RCT protocol and what RWD can support; residual confounding from unmeasured baseline characteristics; and chance", and "[t]hese contributors are difficult to disentangle in practice."
- The paper also names when concordance degrades: discordance "is more likely when the emulated trial is explanatory in design, uses an inappropriate active comparator, or involves outcomes or adherence patterns not captured in routine data" (p. 18).

**Table 5 — comparison of four analytical approaches** (p. 13, reproduced verbatim)

| Method | Principle | Target estimand | Key strengths | When to prefer in TTE |
|---|---|---|---|---|
| IPTW | Models treatment probability; reweights population | ATE | Transparent; widely implemented; natural for ITT | Point-treatment TTE; ITT analyses; large samples |
| PS matching | Matches on treatment probability; selects subset | ATT | Intuitive; directly comparable matched pairs | When interest is in effect among treated; smaller samples |
| G-computation | Models outcome; standardizes over covariates | ATE or ATT | Handles time-varying confounding; robust to near-positivity violations | Per-protocol analyses; sustained/dynamic strategies; time-varying confounders |
| G-estimation | Estimates structural nested model parameters | Per-protocol effect | Handles complex dynamic strategies; effect modification | Dynamic treatment rules; dose-response; treatment switching |

**Numbers quoted from cited studies** (Tables 1 and 2, and p. 17 — these are the cited studies' results, not this paper's). Each Table 2 row quoted below also carries a paired *Key limitations* cell in the source that is **not** reproduced here; see § Open Questions

- RAMP-HT hypertension programme evaluation (ref 18): monthly person-trials "yielding 337 990 person-trials across a 7-year observation period" (Table 1, p. 5); enrolment "occurred progressively from 2012 to 2018" (p. 17).
- Treat-to-target LDL-C g-formula study (ref 16): the intervention is "associated with significant reductions" in CVD ("ARR −2.3%, NNT 115"), all-cause mortality (NNT 95) and atherosclerotic CVD (NNT 104); 29-year prospective cohort (Table 2, p. 7).
- Early coronary assessment in heart failure (ref 35): "Early coronary assessment associated with 16% lower hazard of all-cause mortality (HR 0.84, 95% CI 0.72–0.97)" (Table 2, p. 7).
- Beta-blocker discontinuation (ref 28): "No significant increase in MACE with beta-blocker discontinuation in patients with preserved or mildly reduced LVEF" (Table 2, p. 6). *Reported as the source states it; per vault convention this page does not restate the finding in significance language elsewhere.*

## Figures

### Graphical abstract (page 2)
![Graphical abstract](../source-figures/fourati-2026-practical-guide-tte-cardiovascular/raw/fig-03-page-3.png)

*Graphical abstract: "STEP BY STEP APPROACH FOR TARGET TRIAL EMULATION". Source: Fourati, Vergonjeanne, Gellé & Magne (2026), A practical guide to target trial emulation, p. 2.*

*Figure from Fourati et al. (2026), [original source](https://doi.org/10.1093/eurjpc/zwag267). © its authors or publisher; not covered by this repository's licence.*

> **Figure content beyond the caption** (wiki-side reading of the figure image, not source prose — flagged per the caption-provenance convention): the graphical abstract carries a **seven-STEP implementation sequence** that is distinct from, and cross-mapped onto, the seven protocol *components*. Steps: 1 clinically meaningful decision point *(carries a red-italic "(Key component …)" annotation in the same style as the others, occluded by the STEP-arrow band in the published figure and not fully legible, so the components it names are not read here)*; 2 T0 definition, align eligibility, treatment assignment, and follow-up *(annotated "Key component 1 / 2 / 4")*; 3 choose the appropriate emulation design *(box body, previously not read here: "e.g. Active comparator new-user designs, clone-censor-weight approaches, etc.")*; 4 emulate treatment assignment and assess balance *(annotated "Key component 3")*; 5 estimate effects using clinically interpretable measures *(annotated "Key component 7")*; 6 diagnostics and sensitivity analyses; 7 interpret results in light of the emulated target trial. This step→component mapping is figure-only; the body text presents the steps and the components as separate sequences without tabulating the correspondence. The graphic contains several spelling slips in the original ("presente", "sujects", "définition", "Faisability"), preserved here only as a note that the wording above is a reading of the image, not a verbatim transcription.

### Figure 1 (page 8)
![Figure 1](../source-figures/fourati-2026-practical-guide-tte-cardiovascular/raw/fig-04-page-9.png)

*Figure 1 Conceptual framework of target trial emulation. Source: Fourati, Vergonjeanne, Gellé & Magne (2026), A practical guide to target trial emulation, p. 8.*

*Figure from Fourati et al. (2026), [original source](https://doi.org/10.1093/eurjpc/zwag267). © its authors or publisher; not covered by this repository's licence.*

> **Figure content beyond the caption**: the published caption is a bare title; the substance is in the image. It renders the seven components along a wave, numbered 1–7, with the merged form of component 4 — "**4. Time zero (T0) and follow-up**" — confirming the Figure-1 partition recorded in § Methods. Components 1–5 each carry ✓/✗ annotations, while 6 and 7 are named without them: 1 Eligibility Criteria (✓ baseline information, ✗ avoid selection bias); 2 Treatment strategies (✗ avoid vague exposure definitions, ✓ specify treatment discontinuation or switching); 3 Assignment procedures (✓ adjusting for baseline confounders); 4 Time zero and follow-up (✓ "T0: Align eligibility, treatment, and follow-up", ✗ "Misalignment: Immortal Time bias"); 5 Outcomes (✗ avoid competing risks); 6 Causal estimand; 7 Statistical analysis plan.

### Figure 2 (page 10)
![Figure 2](../source-figures/fourati-2026-practical-guide-tte-cardiovascular/raw/fig-05-page-11.png)

*Figure 2 Time zero alignment and avoidable design biases. Source: Fourati, Vergonjeanne, Gellé & Magne (2026), A practical guide to target trial emulation, p. 10.*

*Figure from Fourati et al. (2026), [original source](https://doi.org/10.1093/eurjpc/zwag267). © its authors or publisher; not covered by this repository's licence.*

> **Figure content beyond the caption**: again a bare-title caption. The image contrasts four timelines: (a) **RCT** — "Randomization = T0", follow-up starts at randomization, giving "Automatic T0 alignment"; (b) **Misaligned T0 → Immortal Time Bias** — follow-up starts before treatment initiation, so the interval requires survival before treatment, yielding an "Artificial survival advantage"; (c) **Misaligned T0 → Selection Bias** — eligibility assessed earlier but follow-up starts after treatment initiation, so early events are excluded, yielding a "healthier cohort"; (d) **Proper T0 Alignment (Observational Study)** — eligibility assessed, treatment strategy assigned, and follow-up all begin at T0, giving "No immortal time / No selection bias / Valid causal comparison". The two-directional framing (misalignment can produce *either* immortal time bias *or* selection bias depending on which way the timelines slip) is carried by the figure and by the body text at p. 14.

### Figure 3 (page 12)
![Figure 3](../source-figures/fourati-2026-practical-guide-tte-cardiovascular/raw/fig-06-page-13.png)

*Figure 3 Directed acyclic graph for the emulation of a randomized trial of beta-blocker discontinuation after acute coronary syndrome with preserved or mildly reduced left ventricular ejection fraction. The directed acyclic graph depicts the assumed causal relationships between baseline confounders (light blue nodes), the treatment decision at time zero (T0; beta-blocker discontinuation vs. continuation at 12 months post-discharge), and the primary outcome (major adverse cardiovascular events). Variables included in the propensity score model are those that are common causes of treatment assignment and outcome (i.e. confounders). Heart rate at T0 is shown as a potential mediator on the causal pathway from beta-blocker use to major adverse cardiovascular events and should not be included in the adjustment set. Unmeasured confounders (U; dashed nodes), including frailty, symptom burden, and physician preference, represent residual sources of bias that propensity score methods cannot address. The figure was redrawn from the original DAGitty output to improve graphical consistency with the visual style of the manuscript; the original DAGitty model code (version 3.0; dagitty.net), allowing direct reproduction and adaptation of the causal structure, is provided in Supplementary material online, File S1. Source: Fourati, Vergonjeanne, Gellé & Magne (2026), A practical guide to target trial emulation, p. 12.*

*Figure from Fourati et al. (2026), [original source](https://doi.org/10.1093/eurjpc/zwag267). © its authors or publisher; not covered by this repository's licence.*

> **Figure content beyond the caption**: the DAG's node set, readable from the image and corroborated by the Supplementary File S1 DAGitty code, is — grouped below by the figure's own colour key, which the code corroborates for node membership and for the exposure, outcome and latent (unmeasured) roles (Suppl. p. 3), but not for the measured-confounder or mediator role labels — measured confounders (light blue): ACS type (STEMI/NSTEMI), LVEF at discharge, Lipid-lowering therapy, Age, sex, Angina severity (CCS), ACE-i / ARB, Hypertension, Antithrombotic therapy, Prior MI, Diabetes; mediator (red, "do not adjust"): Heart rate at T0; unmeasured confounders (dashed): Frailty / Symptom burden, Healthcare utilisation, Physician preference; exposure: BB discontinuation (T); outcome: MACE (Y). The figure legend's four-way colour key (measured confounder / mediator–do not adjust / unmeasured confounder / treatment–outcome) is image-only. This DAG is the paper's concrete instance of the mediator-vs-confounder adjustment rule — see [overadjustment](../pitfalls/overadjustment.md) and [mediator](../concepts/mediator.md).

> **Extraction note** (Convention 11): the Docling sidecar extracted six image regions; two of them (`fig-01-page-2.png`, `fig-02-page-2.png`) are journal furniture — the ESC society logo and an ORCID glyph with an affiliation marker — visually verified and therefore **deliberately excluded** from this section. The four content figures above are the complete set. Manifest `page_no` values are PDF page indices and run one ahead of the printed journal page (the PDF carries a prepended cover page); the headings and attributions above use the **printed** page. Manifest caveats also record that Docling extracted 8 tables not copied into the manifest (wrapper v0.1 limitation), that its own version probe timed out, and that its auto-generated `attribution` strings are first-author heuristics — the attributions written above name all four authors, per Convention 11.

## Limitations

Stated by the authors, in their own terms:

- **TTE cannot overcome the fundamental limitations of observational data.** "Unmeasured or poorly measured confounding remains a major threat, particularly for factors that influence both treatment choice and outcomes but are not routinely captured in structured data. Measurement error and misclassification of exposures, outcomes, and covariates may further bias estimates" (p. 18).
- **Missing data.** MCAR/MAR/MNAR are distinguished, with the consequence depending on which variables are affected: "Missing baseline confounders compromise exchangeability; missing outcome data may induce informative censoring; and missing exposure information may prevent correct treatment assignment or T0 definition" (p. 18). "Complete-case analysis is rarely appropriate, as it assumes MCAR and risks selection bias." Multiple imputation is "the preferred approach for baseline covariates missing under MAR, and should be performed prior to propensity score estimation, incorporating treatment, outcome, and all relevant covariates" (p. 18).
- **Positivity violations.** Violations of the positivity assumption "can limit the feasibility of TTE"; in such situations extreme weights or limited overlap "should be interpreted as signals that the causal question may not be answerable with the available data, rather than as problems to be resolved solely through additional modelling" (p. 18; quoted in § Identification).
- **Non-emulable trial features.** "TTE cannot reproduce key features of randomized trials such as blinding, protocol-driven follow-up, or systematic outcome adjudication. These differences should be considered when comparing TTE results with randomized evidence" (p. 18). Earlier stated positively: TTE "most closely corresponds to the emulation of pragmatic, open-label trials embedded in routine clinical practice" (p. 3).
- **Credibility is not certainty.** "Even a carefully designed TTE relies on strong and largely untestable assumptions, including adequate measurement of confounders, correct model specification, and absence of substantial unmeasured confounding" (p. 17). In cardiovascular research specifically, the paper names "factors such as frailty, symptom burden, clinician judgment, or patient preferences that may be incompletely captured in routine data", so estimates "should be interpreted as the best approximation achievable given the available data, rather than as definitive causal effects equivalent to those obtained from RCTs" (p. 17).
- **A TTE estimate is not an adherence effect by default.** Results "should not be interpreted as effects of perfect or sustained adherence unless a per-protocol estimand has been explicitly defined and analysed using appropriate methods to address time-varying confounding" (p. 17).
- **The 'trial-like' structure can itself mislead.** "The 'trial-like' structure of TTE can mislead readers into overconfidence" (p. 17).
- **Interpretive pitfalls** (p. 18): results "should not be interpreted as definitive evidence of efficacy in the absence of randomized data, especially when effect estimates differ markedly from prior trial evidence"; generalization beyond the target-trial population requires caution; and "selective emphasis on statistically significant findings without adequate discussion of assumptions and limitations risks overstating clinical implications".
- **"TTE should not be used to selectively challenge randomized evidence without careful justification"** (p. 18).

Limitations of the review *as a review* are not stated by the authors. Two are visible from the text and are recorded here as wiki-side observations, not as source claims: the seven-component partition is inconsistent across the paper's own exhibits (§ Methods), and the software referral (p. 11) is made without any stated evaluation criteria.

## Connections

- [target-trial-emulation](../methods/target-trial-emulation.md) (extends) — applies the TTE method to cardiovascular prevention and adds a named time-zero component, a method-selection rule, and negative-control diagnostics.
- [ip-weighting](../methods/ip-weighting.md) (uses) — IPTW is what the paper reports as the dominant approach in published cardiovascular TTE, and what it prefers for point-treatment ITT analyses targeting the ATE (two distinct axes — see § Common confusions); IPCW for informative censoring in per-protocol analyses.
- [g-methods](../methods/g-methods.md) (uses) — g-computation and g-estimation are two of the four compared approaches (Table 5).
- [positivity](../assumptions/positivity.md) (assumes) — invoked by name, with extreme weights and limited overlap read as feasibility signals.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — the paper's "exchangeability", approximated by baseline confounder adjustment in place of randomization.
- [selection-bias](../concepts/selection-bias.md) — one of the two named consequences of T0 misalignment (Figure 2).
- [censoring](../concepts/censoring.md) — censoring rules and informative censoring at treatment switch, handled by IPCW.
- [mediator](../concepts/mediator.md) — Figure 3 marks heart rate at T0 as a mediator that "should not be included in the adjustment set".
- [overadjustment](../pitfalls/overadjustment.md) — "Inclusion of post-baseline variables without a clear causal rationale may induce bias through overadjustment or collider stratification" (p. 15).
- [vague-intervention](../pitfalls/vague-intervention.md) — "ever use" / "current use" as the paper's canonical ill-defined exposure.
- [trial-emulation-r-package](../entities/trial-emulation-r-package.md) — the software this paper refers readers to (p. 11), scoped by Supplementary File S2 (Suppl. p. 5) to researchers implementing sequential trial emulation; a referral only, not a use or benchmark.

**Comparison pages this paper feeds directly.** Each of the vault's six comparison pages has a counterpart exhibit or passage here, so this source is a cardiology-facing applied witness for all six:

- [ipw-vs-g-formula-vs-g-estimation](../comparisons/ipw-vs-g-formula-vs-g-estimation.md) — Table 5 is this paper's own version of exactly that three-way comparison, adding a fourth row (PS matching) and a "When to prefer in TTE" column keyed to treatment-strategy type.
- [psm-vs-ipw](../comparisons/psm-vs-ipw.md) — the ATE-vs-ATT default alignment (IPTW → ATE, matching → ATT) as stated at p. 11.
- [ate-vs-att-vs-ato](../comparisons/ate-vs-att-vs-ato.md) — the paper's dedicated estimand section. Note it treats only ATE and ATT; the **overlap-weight / ATO** option is not discussed as an estimand, though Table 1 defines "Overlap" as a covariate-distribution property and the paper's reference 13 is the overlap-weights paper (Li, Thomas & Li 2019).
- [itt-vs-per-protocol](../comparisons/itt-vs-per-protocol.md) — Table 4 component 6, with the decision/adherence gloss and the IPCW requirement.
- [censoring-vs-competing-events](../comparisons/censoring-vs-competing-events.md) — competing risks handled by Fine–Gray, kept distinct from censoring at treatment switch handled by IPCW.
- [confounder-vs-mediator-vs-collider](../comparisons/confounder-vs-mediator-vs-collider.md) — Figure 3 works two of the three roles (measured confounders adjusted, heart rate at T0 as mediator not adjusted). It marks **no collider role**: its legend runs to four keys and no node is designated a collider. The collider limb of the comparison comes from the body text instead (p. 15).
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) — the paper's reference 6, its estimand-definition anchor.
- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) — the paper's reference 14, cited for the design-first framing.
- [src-hansford-2023-reporting-observational-studies-emulating-rcts](src-hansford-2023-reporting-observational-studies-emulating-rcts.md) — the paper's reference 25, source of the one-quarter-of-188-studies under-specification statistic.
- [src-wang-2023-rct-duplicate-32-trials](src-wang-2023-rct-duplicate-32-trials.md) — the paper's reference 48, source of the r = 0.82 / 0.93 / 0.53 concordance figures.
- [src-lipsitch-2010-negative-controls](src-lipsitch-2010-negative-controls.md) — the paper's reference 21, its Table 1 key reference for negative control analysis.
- [src-petersen-2010-positivity-assumption-violations](src-petersen-2010-positivity-assumption-violations.md) — the paper's reference 8, cited for positivity diagnosis. *Note: the paper cites it as "Stat Methods Med Res 2012;21:31–54" (print year); the vault slug uses 2010 (online-first year). A CrossRef check made outside the cross-model gate (not re-verified by it) confirms one paper, doi 10.1177/0962280210386207, online 2010-10-28 / print 2012.*
- [src-keogh-2023-sequential-trials-and-msm](src-keogh-2023-sequential-trials-and-msm.md) — vault methodology for the sequential-trial design this paper introduces at clinician level.
- [src-limozin-2025-inference-procedures-sequential-trial-emulation](src-limozin-2025-inference-procedures-sequential-trial-emulation.md) — inference procedures for that design.
- [src-maringe-2020-trial-emulation-immortal-time-bias](src-maringe-2020-trial-emulation-immortal-time-bias.md) — the clone-censor-weight/IPCW tutorial for the immortal-time problem this paper describes; the paper lists clone-censor-weight among emulation designs (p. 15).
- [src-smith-2021-itt-per-protocol-as-treated](src-smith-2021-itt-per-protocol-as-treated.md) — the ITT / per-protocol / as-treated estimand distinction.
- [src-fu-2026-time-zero-alignment-target-trial](src-fu-2026-time-zero-alignment-target-trial.md) — time-zero alignment, this paper's component 4.

**Supplementary materials.** Two files accompany the paper (p. 19, "Supplementary material is available at *European Journal of Preventive Cardiology*"), staged locally at `raw/papers/Fourati - 2026 - practical guide to target trial emulation - Suppl.docx`. **File S1** is the DAGitty source code (version 3.0, dagitty.net) for the Figure 3 DAG, allowing direct reproduction and adaptation. **File S2** is "four annotated R scripts covering IPTW-weighted Cox and logistic regression, competing risks modelling, and g-computation using the RISCA package" (p. 11); S2 itself records the RISCA version, "Foucher Y, version 1.0.7" (CRAN; Suppl. p. 5), and gives TrialEmulation no version. Availability is noted here rather than transcribed; no numbers are taken from the scripts. File S1 is a candidate for a `dag`-type page should one be wanted later.

**Pagination note.** The staged copy is the **advance article** — "European Journal of Preventive Cardiology (2026) **00**, 1–20", accepted 13 May 2026, online publish-ahead-of-print 23 May 2026, every page's margin download notice giving an `/advance-article/` URL. Frontmatter records doi and pmid but no volume/issue/pages, and **every `(p. N)` locator on this page is advance-article pagination that will renumber on issue assignment** — the same hazard flagged for Petersen 2010 above. The pmid is not printed in the article or its supplement; a PubMed check made outside the cross-model gate (not re-verified by it) confirms that PMID 42175748 is this article, doi 10.1093/eurjpc/zwag267.

## Common confusions

- **ATE vs ATT** (Disambiguation Dictionary row *ATE | ATT*). This paper makes the pair the centre of its estimand section and gives the operational consequence sharply: the choice "is not a technical detail but a substantive decision that determines which hypothetical trial is being emulated", and "estimates targeting the ATT cannot be interpreted as reflecting the effect of assigning treatment in the full eligible population" (p. 11). It also ties each to a method by default — IPTW "naturally aligned with estimation of the ATE", PS matching "naturally estimates the ATT" (p. 11). Note this is the *population* axis (ATE vs ATT) and it is orthogonal to the *contrast* axis in the next bullet (ITT vs per-protocol): one analysis carries a value on each, so "ITT/ATE" is a pairing of two choices, not one — as the paper itself pairs them in Table 2’s Johner row (p. 6) and in Table 5 (p. 13).
- **ITT vs per-protocol** (row *ITT (TTE) | Per-protocol (TTE)*). Table 4's causal-contrast row states both, with the paper's gloss that ITT "estimates the effect of the treatment decision" while PP "estimates the biological effect of treatment adherence" and requires IPCW "to avoid selection bias from non-random censoring at treatment switch" (p. 9). Consistent with the dictionary rule that per-protocol requires machinery for time-varying confounding by adherence. Source-internal variance, flagged rather than harmonised: Table 1's own gloss makes per-protocol an analysis "restricted to patients who adhered" (p. 5) — the adherer-restricted form the dictionary rule excludes — though its example column does add IPCW; this page follows Table 4.
- **Propensity score matching vs IPW** (row *Propensity score matching (PSM) | Inverse probability weighting (IPW)*). Table 5 is this paper's version of the distinction, adding the estimand consequence (ATT vs ATE) that the dictionary rule states mechanically (matching resamples and discards unmatched units; IPW reweights and retains all).
- **Estimand vs estimator vs estimate** (row *Estimand | Estimator / Estimate*). The paper's design-vs-analysis argument is this distinction in applied dress: propensity score-based methods "do not define the causal question but serve to implement the assignment mechanism specified by the target trial protocol" (p. 8), and "[t]he choice of analytical method does not alter the causal question" (p. 11).
- **Confounding vs selection bias** (row *Confounding | Selection bias*). Figure 2 and the eligibility discussion are worked instances: conditioning eligibility on post-baseline information "introduces selection bias and weakens the emulation" (p. 5).
- **Over-adjustment for a mediator vs collider bias** (row *Over-adjustment (for a mediator) | Collider bias*). The paper names both together in its p. 15 covariate-selection prose ("controlling for mediators or colliders"; post-baseline variables "may induce bias through overadjustment or collider stratification"), but only the mediator half has a worked instance: Figure 3 marks heart rate at T0 as the mediator not to be adjusted for. The figure itself marks **no collider role**: its legend runs to four keys (measured confounder, mediator–do not adjust, unmeasured confounder, treatment/outcome) and no node is designated a collider. The dictionary rule's structural asymmetry (collider conditioning *adds* a path; mediator adjustment *removes* one) is not stated by this paper, which groups the two together as adjustment errors.
- **Censoring vs competing event** and **informative vs non-informative censoring** (rows of those names). The paper treats competing risks (non-cardiovascular death) as requiring explicit modelling — Fine–Gray in the worked example — rather than as ordinary censoring, and separately treats informative censoring at treatment switch as an IPCW problem. It does not raise the well-defined-removing-intervention issue that the dictionary rule uses to separate the two concepts.
- **Sequential trial emulation vs clone-censor-weight** (row *Sequential trial emulation | Clone-censor-weight*). The paper presents both as emulation-design options in adjacent sentences (p. 15), separating them by indication only — clone-censor-weight is named once there and once more in the graphical abstract's STEP 3 box (p. 2), and is never defined at either site. The dictionary rule turns on what gets multiplied — sequential trial emulation multiplies the *trials* (a fresh person-trial at each eligible T0), clone-censor-weight multiplies the *person* — and records that the two are not mutually exclusive. This page's § Methods carries the sequential design only, following the paper.
- **Mediator vs confounder** (row *Mediator | Confounder*). Figure 3 is the paper's worked instance: confounders are the common causes of treatment and outcome that belong in the propensity score model, while heart rate at T0 is "shown as a potential mediator on the causal pathway" from treatment to outcome and "should not be included in the adjustment set" (p. 12). The paper states the operative instruction as covariate selection "guided by a DAG to include confounders and exclude colliders and instruments" (p. 9), without using the descendant terminology the dictionary rule uses to separate the two roles — though p. 15 gives an informal rendering of the same split: "It is essential to distinguish baseline confounders from variables on the causal pathway".
- **This paper's own seven-component count** (page-specific, not yet a dictionary row). Readers comparing this guide against [target-trial-emulation](../methods/target-trial-emulation.md) should not treat "seven components" as a fixed list: neither the count nor the partition is stable across this paper's own exhibits (Table 3 lists eight rows), nor between this paper and the Hernán–Robins formulation. See the § Methods table. The most visible difference is that time zero is named as its own component; whether that is a substantive refinement is left open at § Open Questions.

## Quotes

> "Target trial emulation is grounded in the counterfactual framework of causal inference, in which causal effects are defined as contrasts between potential outcomes under alternative treatment strategies." (p. 3)

> "A defining contribution of TTE is its explicit shift from a statistical- and modelling-centred perspective to a design-first approach." (p. 3)

> "Importantly, TTE does not aim to reproduce all operational features of RCTs. Elements such as blinding, placebo control, or protocol-driven visits are typically not emulable using RWD." (p. 3)

> "Importantly, within TTE, these methods do not define the causal question but serve to implement the assignment mechanism specified by the target trial protocol. The choice of approach should therefore be guided by the estimand of interest rather than by statistical convention." (p. 8)

> "While statistical methods are important, within the TTE framework they are explicitly subordinated to the target trial design. A well-specified protocol constrains the analysis and reduces the risk of data-driven or post hoc analytic decisions." (pp. 10–11)

> "Researchers implementing TTE are referred to the TrialEmulation R package (https://cran.r-project.org/web/packages/TrialEmulation/index.html)." (p. 11)

> "Within TTE, this choice is not a technical detail but a substantive decision that determines which hypothetical trial is being emulated." (p. 11)

> "Extreme weights in IPTW analyses signal positivity violations and may indicate that the TTE is not feasible with the available data; in such cases, revisiting the eligibility criteria or comparator definition is preferable to further refinement of the statistical model." (p. 11)

> "An important limitation of negative controls is that a null result does not guarantee the absence of residual confounding: a negative control outcome that is only weakly related to the confounders of interest will have low power to detect bias." (p. 16)

> "The 'trial-like' structure of TTE can mislead readers into overconfidence." (p. 17)

> "Target trial emulation improves credibility by reducing avoidable design biases and by making key assumptions explicit. However, improved credibility should not be conflated with certainty." (p. 17)

> "Ultimately, the value of TTE will depend less on methodological sophistication than on conceptual clarity, clinical relevance, and intellectual honesty in interpretation, qualities that remain essential regardless of the data source or analytical approach." (p. 19)

## Open Questions

- The paper refers readers to the TrialEmulation R package (p. 11) without stating selection criteria or a comparison against alternatives. Supplementary File S2 narrows the question without closing it: it scopes the referral to researchers "seeking to implement sequential trial emulation" and names the package's developer, methods citation and capabilities — a fitness-for-purpose rationale, but still no selection standard against competing packages. What made this the package to name? Worth revisiting once [trial-emulation-r-package](../entities/trial-emulation-r-package.md) is built out.
- Is the elevation of time zero to a named protocol component a genuine refinement of the Hernán–Robins list, or a pedagogical repackaging for clinical readers? The paper does not argue the point explicitly; it simply lists T0 as a component.
- This paper cites one work by Danaei — its reference 10, Danaei, Tavakkoli & Hernán 2012, *Am J Epidemiol* 175:250–262, on prevalent-user bias. Three distinct Danaei papers are nonetheless in this vault's orbit (the other two being the SMMR sequential-trial paper the TrialEmulation package names, and `danaei2013hypotheticalmidlifeinterventions`). Those two now have source pages (status `draft`), [src-danaei-2013-observational-emulation-statin-trials-chd](src-danaei-2013-observational-emulation-statin-trials-chd.md) and [src-danaei-2013-hypothetical-midlife-interventions-type-2-diabetes](src-danaei-2013-hypothetical-midlife-interventions-type-2-diabetes.md); the 2012 *Am J Epidemiol* paper still has none. Worth deciding whether the prevalent-user-bias anchor should be ingested — see `_meta/ingest-pipeline/backlog.yml` batch_8 `open_questions`.
- Table 2's "Key limitations" column attributes limitations to ten cited studies in compressed form. Those attributions have not been checked against the ten original papers; they are recorded on this page only where quoted as this paper's characterisation.

## Personal Notes

