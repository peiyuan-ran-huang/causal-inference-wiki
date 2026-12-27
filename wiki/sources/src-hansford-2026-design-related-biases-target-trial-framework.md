---
title: "Identifying and avoiding design related biases in observational studies using the target trial framework"
type: source
tags:
  - causal-inference
  - observational
  - TTE
  - target-trial-emulation
  - immortal-time-bias
  - selection-bias
  - prevalent-user-bias
  - clone-censor-weight
  - methods-paper
  - ITT
  - per-protocol
created: 2026-06-02
last_updated: 2026-12-27
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-10
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-6)
cross_model_verified_on: 2026-12-27
sources:
  - hansford2026identifyingavoidingdesign
citation_key: hansford2026identifyingavoidingdesign
study_design: methods-paper
doi: 10.1136/bmjmed-2024-001280
pmid: 41737145 # not printed in the article PDF; not checked by the cross-model gate
paradigm: hybrid
estimand: ITT
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-27 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1136/bmjmed-2024-001280](https://doi.org/10.1136/bmjmed-2024-001280) · [PubMed 41737145](https://pubmed.ncbi.nlm.nih.gov/41737145/)

# Identifying and avoiding design related biases in observational studies using the target trial framework

## TL;DR
A research-methods-and-reporting article (Hansford, Islam, Lee, Dickerman, Cashin; *BMJ Medicine* 2026) explaining how common **design-related biases** — biases introduced by investigators' decisions when analysing observational data, distinct from **data-related biases** like confounding — arise from the **misalignment of three timepoints** that a well-designed randomised trial naturally aligns: eligibility ascertainment, treatment strategy assignment, and start of follow-up ("time zero"). The two headline design-related biases are **prevalent user bias** (a selection bias, also called depletion of susceptibles) and **immortal time** (introduced when information measured *after* the start of follow-up is used to define eligibility or to classify individuals into treatment strategies). Conceptualising the observational analysis as an explicit **target trial emulation** can help avoid these biases, letting investigators focus on data-related biases the framework does not directly address. Avoidance tools include new-user / look-back eligibility (prevalent user bias), and — for treatment strategies indistinguishable at baseline — the **clone-censor-weight** method or **redefining the treatment strategies**, the heading under which the article also presents **sequential trial emulation** (immortal time). Target trial emulation does **not** eliminate confounding or measurement error, which still require careful measurement, adjustment, and unverifiable assumptions.

## Background
Randomised trials are the preferred approach to estimate the causal effects of medical interventions, but conducting them is often infeasible — for long-term safety and effectiveness questions, for identifying subgroups who benefit or are harmed most, or when timely evidence is needed for decision making. Routinely collected observational data (electronic health records, claims) are increasingly available and frequently used where trials are unavailable. Clinicians and policymakers are often hesitant to rely on observational evidence because of confounding concerns, yet design-related biases can explain discrepancies between observational and trial findings "sometimes even more so than confounding." These biases are introduced when an observational study is designed in a way that deviates from the design principles of a randomised trial.

A well-designed randomised trial follows participants from the time of randomisation (treatment strategy assignment), immediately after eligibility criteria are met, giving a clear **time zero**. In observational longitudinal data, the timing of eligibility, treatment strategy assignment, and start of follow-up are **not naturally aligned**, and analysts must define these timepoints retrospectively — the choice of these timepoints is where errors commonly occur. The scale of the problem is substantial: in a cross-sectional study of **200 observational studies of drug interventions**, Yaacoub et al. highlighted that **over 75%** were subject to at least one avoidable design-related bias caused by misalignment of time zero.

**Key terms (glossary, Table 1, transcribed inline per the tables-inline ingest pattern):**

| Term | Definition (verbatim) |
|---|---|
| Target trial | Hypothetical randomised trial that would be conducted to answer the question of interest, with respect to the variables available in the observational data. |
| Target trial emulation | Process of mapping the analysis of observational data to the components of the target trial (eligibility criteria, treatment strategies, assignment procedures, follow-up, outcomes, causal contrast, data analysis plan) with specification of the assumptions necessary for causal inference. |
| Time zero | Time at which follow-up begins, which should align with the time of eligibility ascertainment and treatment strategy assignment. |
| Design related bias | Biases introduced by investigator decisions about the design of an observational study, often occurring when investigators deviate from the design principles of a randomised trial. |
| Selection bias | Systematic inclusion or exclusion of individuals into an analysis resulting in a biased treatment effect estimate. |
| Misclassification of treatment assignment | Errors when classifying individuals into a treatment strategy caused by the use of information that emerges after the beginning of follow-up to assign individuals to a treatment strategy. This scenario often occurs when baseline information alone is insufficient to classify individuals into a treatment strategy. |
| Clone-censor-weight method | Analytical approach where the study dataset is replicated (cloned), and replicates (clones) are assigned to each treatment strategy with compatible data at baseline and are censored when they deviate from their assigned strategy; inverse probability weights are then applied to overcome biases introduced by the censoring. This approach is used to handle scenarios in which baseline information alone is insufficient to classify individuals into a treatment strategy. |
| Sequential trial emulation | Analytical approach where a series of hypothetical target trials are conceptualised and emulated where individuals who are eligible at multiple times are included at each time of eligibility. This approach is used to handle scenarios where individuals may meet the eligibility criteria at multiple times over follow-up and is more statistically efficient than selecting only one of those times as time zero. |

## Methods
This is a **research-methods-and-reporting** (explanatory / guidance) article, not an empirical study — there is no dataset or analysis of its own. The article does **not** specify and emulate a single target trial; instead it uses the target trial protocol as a **diagnostic scaffold** to locate where design-related biases enter an observational analysis and how the framework can help avoid them. The two-step emulation logic it relies on is: (1) **specify** the hypothetical pragmatic target trial that would answer the question of interest, using only variables available in the observational data (a detailed description of the causal question / estimand); then (2) **map** each protocol component to the observational data and apply appropriate analytical techniques to adjust for confounding.

The critical target-trial protocol components the article enumerates are: **eligibility criteria, treatment strategies, treatment assignment, outcomes, follow-up, and causal contrasts of interest** (e.g., the intention-to-treat effect), **as well as any identifying assumptions and the data analysis plan**. The common design-related biases are framed as failures to align eligibility ascertainment, treatment strategy assignment, and start of follow-up across these components; the article organises its exposition around two such biases (prevalent user bias and immortal time), each illustrated with a figure, followed by the target-trial-framework solutions, with published worked examples in both parts, and then by a brief treatment of confounding adjustment and a note on transparent reporting. The `paradigm: hybrid` tag is this wiki's own classification; the article does not state a paradigm.

## Identification
The article's central identification message is a **separation of two bias classes**:

- **Design-related biases** (selection bias from prevalent users; immortal time from post-baseline information used for eligibility or treatment-strategy classification) are the ones the framework **can help avoid** — chiefly by aligning eligibility, assignment, and start of follow-up so there is a single coherent time zero, as in a well-designed trial where "there is a clear 'time zero'" and the gaps between these features are negligible.
- **Data-related biases** (confounding, measurement error) are **not directly addressed by the framework** and "must be dealt with through careful measurement and adjustment for key variables via appropriate analytical techniques in combination with unverifiable assumptions."

For confounding adjustment, the article catalogues: modelling the probability of treatment (e.g., inverse probability of treatment weighting), the probability of the outcome (e.g., multivariable outcome regression, the g-formula), or both (doubly robust approaches such as targeted maximum likelihood estimation and augmented inverse probability weighting). It flags an important scope limit of matching, which is often on the propensity score: it "may be used to adjust for time-fixed confounding for point interventions but **not for time-varying confounding for sustained intervention strategies**"; the article says that time-varying confounding should be managed by appropriate methods, such as inverse probability weighting, when necessary. It also notes that an **active comparator** (e.g., another drug rather than no treatment) may reduce the magnitude of confounding by indication.

When treatment strategies are **indistinguishable at baseline** (e.g., the effect of treatment *timing*, such as "start treatment within six months of diagnosis or after six months"), aligning eligibility ascertainment, assignment, and start of follow-up is "more complex" (p. 5). The clone-censor-weight approach addresses this: cloning replicates each individual into every baseline-compatible strategy, artificial **censoring** stops follow-up when observed behaviour deviates from the assigned strategy, and because, if adherence is differential (non-random) between the treatment strategies, that censoring may induce selection bias, **inverse probability weights** are applied as a third step to adjust for it.

The article also stresses that target-trial **specification retains value even when full emulation is impossible**: where data on all the variables needed to emulate the target trial are unavailable, "still specifying the target trial can help readers understand these limitations" (ref 45). Separately, the TARGET reporting guideline, "although not the intention, ... may help improve study conduct by serving as an educational tool and clarifying key methodological issues to be resolved by investigators."

## Results
The article's substantive content is a catalogue of two design-related biases, the framework solutions, and published worked examples whose quantitative results demonstrate the size of the problem.

**Prevalent user bias (selection bias / depletion of susceptibles).** Studies that include prevalent users — individuals already taking treatment for some time before the start of follow-up, who remained alive and event-free until then — are prone to selection bias, because individuals who experience outcomes during treatment before the start of follow-up are systematically excluded (Figure 1, adapted from Fu et al.). The article's example is hormone replacement therapy (HRT) and coronary heart disease: Grodstein et al. compared women using hormone therapy (prevalent users) with non-users and suggested a *reduced* risk of coronary heart disease, conflicting with a later randomised trial that showed an *increased* risk for those assigned to initiate hormone therapy compared with placebo. Using the **same data**, Hernán et al. adhered more closely to trial principles by comparing **initiators with non-initiators** and recovered a similarly increased risk, consistent with the trial. *Avoidance:* apply new-user / look-back ("incident user") eligibility criteria in both the target trial and its emulation, restricting entry to individuals who have not used the treatment for a defined period.

**Immortal time.** Immortal time is a period included in the analysis during which individuals cannot experience the outcome owing to study-design choices. It arises in two main ways:

- *Using post-assignment information to define eligibility (selection bias):* e.g., a study comparing unilateral with staged bilateral total knee replacement included only participants who provided follow-up data at 12 months after surgery, biasing the estimate if response rates differ by intervention and if response and the outcome have common causes (Figure 2).
- *Misclassification of treatment assignment:* when individuals are classified into a strategy other than the one they should have been assigned to, which often occurs when strategies cannot be distinguished at time zero. In a study comparing surgery versus no surgery for lung cancer in elderly people, a six-month grace period was needed for surgery to occur; classifying individuals who had surgery within six months to the surgery strategy means all of them survived to surgery, so pre-surgery deaths are misattributed to no surgery — up to six months of immortal time for the surgery strategy (Figure 3).

The magnitude can be large. **Kuehne et al.** systematically applied different designs to estimate the effect of LOT2 chemotherapy for ovarian cancer: the naive approach subject to immortal time gave a hazard ratio of **0.56 (95% CI 0.49 to 0.64)**, whereas emulating the design of an index trial gave **1.12 (0.96 to 1.28)**, compatible with the trial.

**Framework solutions for immortal time.** The article describes two approaches for strategies indistinguishable at baseline, each under its own heading (it also names the plug-in g formula without describing it):

1. **Clone-censor-weight** (Figure 4): clone, censor at deviation, and apply inverse probability of censoring weights. Applied by **Boyne et al.** to short vs longer adjuvant chemotherapy for colon cancer (benchmarked against the IDEA trial): the naive approach using post-baseline achieved-duration to classify individuals suggested shorter durations substantially worsened survival, **hazard ratio 3.33 (95% CI 1.04 to 10.65)**; with cloning, censoring, and weighting the estimate was **0.96 (95% CI 0.43 to 2.14)**, compatible with the **trial hazard ratio 0.96 (95% CI 0.85 to 1.08)**.
2. **Redefining the treatment strategies** so they are distinguishable at baseline (e.g., reformulating "surgery within six months" as "surgery at baseline"), which avoids immortal time due to treatment-strategy misclassification but changes the causal question.

   Under this second heading (p. 6) the article also introduces **sequential trial emulation** (Figure 5): conceptualise a sequence of nested trials, each initiated at a calendar period (e.g., each week) that becomes its time zero, then pool across trials. (In principle, using only a single eligible time, such as the first or a random eligible time, would be unbiased since it relies only on baseline information to classify individuals into a treatment strategy, but it could lose a large amount of information and so give less precise estimates; a sequence of nested trials could be more efficient.) **Dickerman et al.** reframed the statins-and-cancer analysis this way. Earlier observational analyses had reported a much lower cancer risk among statin users (odds ratio for lung cancer **0.23 (95% CI 0.20 to 0.26)**, comparing long term (>4 years) statin users with non-users) — flawed by both immortal time and prevalent-user inclusion. Classifying individuals as statin initiators vs non-initiators using baseline information at each sequential trial found a **null effect, hazard ratio 1.02 (95% CI 0.99 to 1.05)**, consistent with meta-analyses of randomised trials. Sequential trial emulation may, however, become computationally intensive in large datasets.

**Confounding and transparent reporting.** Because the framework does not remove data-related biases, the article briefly reviews confounding-adjustment methods (see the Identification section above) and emphasises that the design-related issues it describes are easier to assess when authors explicitly report their analysis as a target trial emulation — pointing to the **TARGET** reporting guideline (the Group B sibling page), which "was not designed to be, and should not be, used as a tool to assess risk of bias or quality of a study."

## Figures

The text layer labels five figures (Figure 1–5); all five were extracted with tier-1 captions. (Docling also over-extracted five sub-threshold page-1 fragments — author ORCID-iD icons and journal marks, `fig-01`…`fig-05`, null captions — which remain in `raw/` and the manifest as ground truth but are omitted here as non-substantive.)

### Figure 1 (page 2)
![Figure 1](../source-figures/hansford-2026-design-related-biases-target-trial-framework/raw/fig-06-page-2.png)

*Figure 1 | Graphical depiction of prevalent user bias. Blue lines=treatment; dashed lines=no treatment; red crosses=people who died, experienced the outcome of interest, or were lost to follow-up; yellow line=start of follow-up (ie, time zero). Depletion of susceptibles occurs when individuals who experience outcomes during treatment before the start of follow-up are systematically excluded. Figure adapted from Fu et al²⁴. Source: Hansford et al. (2026), BMJ Medicine, p.2.*

*Figure from Hansford et al. (2026), [original source](https://doi.org/10.1136/bmjmed-2024-001280). © its authors or publisher; not covered by this repository's licence.*

### Figure 2 (page 3)
![Figure 2](../source-figures/hansford-2026-design-related-biases-target-trial-framework/raw/fig-07-page-3.png)

*Figure 2 | Immortal time due to selection bias. Immortal time can arise when eligibility criteria (eg, 12 month follow-up response) are applied after treatment assignment (eg, unilateral v bilateral total knee replacement (TKR)) and the start of follow-up, thereby creating a period of immortal time between baseline and eligibility ascertainment where the outcome cannot occur for included individuals (ie, everyone who is included in the analysis must have survived and not dropped out of the study, and is therefore "immortal"). This example also includes bias due to misclassification of treatment assignment (see Errors in classifying individuals into treatment strategies, below). Source: Hansford et al. (2026), BMJ Medicine, p.3.*

*Figure from Hansford et al. (2026), [original source](https://doi.org/10.1136/bmjmed-2024-001280). © its authors or publisher; not covered by this repository's licence.*

### Figure 3 (page 4)
![Figure 3](../source-figures/hansford-2026-design-related-biases-target-trial-framework/raw/fig-08-page-4.png)

*Figure 3 | Immortal time created due to misclassification of treatment assignment. This scenario can arise when treatment strategies (eg, surgery within six months or no surgery) are assigned using information after the start of follow-up (eg, cancer diagnosis), which can result in events being misattributed to one of the treatment groups (eg, early deaths marked by blue arrows in the figure are misattributed to the strategy of no surgery). Source: Hansford et al. (2026), BMJ Medicine, p.4.*

*Figure from Hansford et al. (2026), [original source](https://doi.org/10.1136/bmjmed-2024-001280). © its authors or publisher; not covered by this repository's licence.*

### Figure 4 (page 5)
![Figure 4](../source-figures/hansford-2026-design-related-biases-target-trial-framework/raw/fig-09-page-5.png)

*Figure 4 | Illustration of clone-censor-weight approach. Red arrows=deviation from treatment strategies leading to censoring (eg, when individuals classified to receive no surgery, end up receiving surgery, or when individuals classified to surgery within a certain grace period strategy do not receive surgery by the end of the grace period). Source: Hansford et al. (2026), BMJ Medicine, p.5.*

*Figure from Hansford et al. (2026), [original source](https://doi.org/10.1136/bmjmed-2024-001280). © its authors or publisher; not covered by this repository's licence.*

### Figure 5 (page 6)
![Figure 5](../source-figures/hansford-2026-design-related-biases-target-trial-framework/raw/fig-10-page-6.png)

*Figure 5 | Emulation of sequential trials. Each target trial recruits each week (or other relevant time period, where follow-up begins (time zero)), where investigators classify individuals into the treatment strategy their data is compatible with during that week, and then follows individuals for 12 months. Source: Hansford et al. (2026), BMJ Medicine, p.6.*

*Figure from Hansford et al. (2026), [original source](https://doi.org/10.1136/bmjmed-2024-001280). © its authors or publisher; not covered by this repository's licence.*

### Table 1 (page 2)
![Table 1](../source-figures/hansford-2026-design-related-biases-target-trial-framework/curated/table-1-page-2.png)

*Table 1 | Key terms that relate to design related biases and target trial emulation. Source: Hansford et al. (2026), BMJ Medicine, p.2.*

*Table from Hansford et al. (2026), [original source](https://doi.org/10.1136/bmjmed-2024-001280). © its authors or publisher; not covered by this repository's licence.*

## Limitations
The article itself flags several scope caveats rather than empirical limitations (it has no data of its own):

- **Predicting bias magnitude and direction is challenging** ("While desirable, predicting the magnitude and direction of these design related biases is challenging"); the article offers structure to help readers *assess the potential direction* of bias in their own context, not to quantify it.
- The framework **does not eliminate data-related biases** (confounding, measurement error), which remain dependent on careful measurement, adjustment, and unverifiable assumptions.
- Coverage is focused on **two** design-related biases (prevalent user bias and immortal time); confounding control is only **briefly** discussed, with further reading referenced.
- Some avoidance designs are hard to use: designs for when prevalent users are of interest (its refs 47-48 are on **prevalent new-user designs**) "can be challenging to apply and interpret", and **sequential trial emulation** "may become computationally intensive in large datasets."
- The **plug-in g-formula** is named as another available approach to avoid immortal time but is "not described in this article", with further reading referenced elsewhere.

## Connections
- [src-cashin-2025-target-statement-transparent-reporting-tte](src-cashin-2025-target-statement-transparent-reporting-tte.md) — the Group B sibling: the **TARGET Statement** reporting guideline, developed by a group overlapping this article's authors (HJH, HL and AGC lead its development; NI and BAD are consortium members, per the competing-interests statement), which operationalises transparent reporting of the emulations this article teaches investigators to design well; this article cites TARGET (refs 22, 37, 75, 76).
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) (depends-on) — the target trial **framework** (Hernán, Wang & Leaf, *JAMA* 2022) that this article applies to diagnose and avoid design-related biases.
- [src-hernan-2020-what-if-ch22-target-trial-emulation](src-hernan-2020-what-if-ch22-target-trial-emulation.md) — the *What If* textbook treatment of target trial emulation; shared two-step specify-then-emulate logic.
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) (uses) — prevalent user bias and one immortal-time variant are **selection biases**; this wiki reads the structural account of selection bias as background to the article's design-bias taxonomy; the article does not cite this chapter for it.
- [src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments](src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments.md) (uses) — the clone-censor-weight and sequential-trial approaches are read by this wiki as related to g-methods for **sustained treatment strategies** (the article uses 'sustained intervention strategies' only when discussing time-varying confounding, not in describing these two approaches); the textbook develops the underlying machinery.
- [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) (uses) — inverse probability weighting (the third clone-censor-weight step, and the article's example of an appropriate method for managing time-varying confounding when necessary).
- [immortal-time-bias](../pitfalls/immortal-time-bias.md) (contradicts) — one of the two central pitfalls this article anatomises and shows how to avoid. (Verb `contradicts` denotes the article opposing/correcting the bias, not a knowledge conflict.)
- [prevalent-user-bias](../pitfalls/prevalent-user-bias.md) · [clone-censor-weight](../methods/clone-censor-weight.md) · [sequential-trial-emulation](../methods/sequential-trial-emulation.md) · [target-trial-emulation](../methods/target-trial-emulation.md) — the related pitfall + methods pages.
- [intention-to-treat](../estimands/intention-to-treat.md) · [per-protocol](../estimands/per-protocol.md) — the article names the first as its example; the second is this wiki's reading (see the Common confusions section).

## Common confusions
- **Confounding vs Selection bias** (Disambiguation Dictionary) — the article's own distinction is between design-related and data-related biases. **Design-related biases** (prevalent user bias and immortal time, both introduced by investigators' design choices) are conceptually and operationally separate from **confounding** (a data-related bias from common causes of treatment and outcome; the common-cause description is this wiki's gloss, and the article does not define confounding). Within the design-related group the bias *type* still varies: prevalent user bias and the eligibility-based variant of immortal time are *selection biases*, while the other immortal-time variant is a *misclassification of treatment assignment* (see Results) — both are nonetheless design-related, unlike confounding. The framework's value is precisely that, applied correctly, it can help avoid the former so investigators can concentrate on the latter; the two require different remedies (explicit emulation of a target trial vs measurement + adjustment under assumptions).
- **ITT vs Per-protocol** (Disambiguation Dictionary) — the article names the **intention-to-treat effect** as the example causal contrast, but this wiki reads the immortal-time machinery it foregrounds (clone-censor-weight, grace periods) as serving **sustained treatment-strategy effects**, i.e., per-protocol-type questions where adherence over time matters; the article does not use that label. The clone-censor-weight weighting step exists to handle the selection bias that censoring non-adherent clones may induce, which this wiki reads as a sustained-strategy (per-protocol) concern; the article does not say it is specific to that setting.
- **Identification vs Estimation** (Disambiguation Dictionary) — the article itself frames the split as design-related versus data-related biases. Design-related biases "occur because of decisions made by researchers during analyses of observational data" (Abstract): which timepoints define eligibility, assignment, and follow-up. Data-related biases such as confounding are ones the framework "does not eliminate" (Common approaches to handle confounding); for confounding the article names adjustment methods (e.g., inverse probability of treatment weighting, the g formula, doubly robust approaches).

## Quotes
> "Design related biases occur because of decisions made by researchers during analyses of observational data." (Abstract)

> "Conceptualising the analysis of observational data to estimate the causal effects of interventions as an attempt to explicitly emulate a target trial can help avoid design related biases, so that investigators can instead focus on data related biases (eg, confounding, measurement error) not directly addressed by the framework." (Abstract)

> "Although target trial emulation can help to avoid the design related biases outlined above, it does not eliminate data related biases, such as confounding or measurement error." (Common approaches to handle confounding)

## Open Questions
- The **plug-in (parametric) g-formula** is referenced as an alternative to clone-censor-weight for avoiding immortal time but is not described here (refs 58, 59) — a natural future ingest to sit alongside the *What If* g-formula chapters.
- **Prevalent new-user designs** (refs 47, 48) for the case where prevalent users are genuinely of interest (handling depletion of susceptibles) are an emerging but "challenging to apply and interpret" methodological area worth a dedicated page.
- **Design-diagram tools** (Schneeweiss et al., ref 77, *Graphical Depiction of Longitudinal Study Designs*) are suggested for communicating study-design timing — a complementary visualisation convention to consider for the vault's TTE pages.
- The companion **TARGET** guideline ([src-cashin-2025-target-statement-transparent-reporting-tte](src-cashin-2025-target-statement-transparent-reporting-tte.md)) covers transparent reporting; this article covers the upstream design discipline. Together they bracket the design→report lifecycle.

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

<details>
<summary>Maintenance history</summary>

- 2026-06-09 — [fidelity-fix]: Figure 1 caption — restored the dropped reference superscript `Fu et al²⁴` (was `Fu et al.`; the BMJ superscript ref-24 was lost at ingest), confirmed via the PDF span superscript flag (PyMuPDF). `manifest.json` caption synced. Content augmentation; `status` stays `audit-passed`; `last_updated` → 2026-06-09.
- 2026-06-09 — [table-backfill]: Backfilled 1 Docling-detected-but-not-copied table (Table 1 p.2, the key-terms glossary) as a PNG render → `curated/`; added the `## Figures` entry + `manifest.json` `figures[]` entry (Convention 11 v2.3 dropped-table-backfill case). Rendered from the Docling element bbox via PyMuPDF (BOTTOMLEFT→top-left clip); the verbatim caption + term definitions were cross-checked ≥2× (Docling grid + visual render + pdftotext) plus an independent Opus image-correspondence subagent check. Content augmentation — `status` stays `audit-passed`; `last_updated` → 2026-06-09. Verification ladder: L3.
- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 5 fixes applied: H1 separated mis-spliced compound sentence attributing TARGET guideline quote to specification exercise; H2 restored truncated Figure 2 caption parenthetical cross-reference; H3 corrected manifest idx 5-9 attribution to 'Hansford et al. (2026), BMJ Medicine'; H4 restored dropped concessive clause 'While desirable,' in Limitations quote; H6 changed 'found' to 'highlighted' matching source verb. `status` unchanged (`audit-passed`); `audited_on`/`audited_by` refreshed.
- 2026-06-10 — [residual-fix]: confirming-audit residual R1 applied — `manifest.json` idx 0–4 attribution unified to 'Hansford et al. (2026), BMJ Medicine, p.1' (matching the idx 5–10 post-H3 format). Also fixed the pre-existing section-order deviation noted by the confirming audit: `## Figures` moved to follow `## Results` per the source template order. `status` unchanged (`audit-passed`); `last_updated`/`audited_on` → 2026-06-10.
- 2026-06-21 — [hardening-sweep] (full-80 batch4, audit-only — status stays ai-verified; beyond-cosmetic edit → queued for stale-reverify): 1 confirmed verbatim-fidelity fix — §Background Key-terms Table 1 (header labelled "Definition (verbatim)") "Sequential trial emulation" row restored to the source's exact wording: removed an inserted comma after "emulated", "Used when individuals may meet" → "This approach is used to handle scenarios where individuals may meet", "; more statistically efficient" → "and is more statistically efficient" (source Table 1, p.2). Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch4.md`.
- 2026-06-23 — [H4 cross-page-consistency-sweep] (ADR 0010, audit-only — status stays ai-verified; beyond-cosmetic edit → stale-reverify queued + GPT cross-verify converged): §Common confusions immortal-time classification tightened. The wiki-voice summary blanket-labelled "prevalent user bias and immortal time, both selection-type biases", over-generalizing the page's OWN two-variant account (§Results: eligibility = selection / misclassification) and the source's own subsection headings ("…to define eligibility (selection bias)" / "Errors in classifying… (misclassification bias)"). Restored: prevalent user bias + the eligibility-based immortal-time variant = selection biases; the treatment-assignment variant = misclassification. Independently source-verified (red-line 2) vs the Docling source extract; focused GPT `/cross-verify` (codex, MODEL=GPT-5) converged round 1 — all 5 edit claims VERIFIED, 0 main-agent-confirmed mismatch (2 codex NOT-IN-SOURCE flags = excerpt-scope artifacts on pre-existing confounding-framing claims already cross-verified 2026-06-22). `cross_model_verified_on` / `last_updated` → 2026-06-23. Reports: `_meta/audit-reports/2026-06-23-cross-page-consistency-sweep.md` + `_meta/audit-reports/2026-06-23-xmodel-hansford-2026-h4-immortal-time.md`.

</details>
