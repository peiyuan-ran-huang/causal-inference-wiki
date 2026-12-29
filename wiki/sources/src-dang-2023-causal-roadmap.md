---
title: "A causal roadmap for generating high-quality real-world evidence"
type: source
tags:
  - causal-inference
  - real-world-evidence
  - RWE
  - RWD
  - estimand
  - causal-gap
  - TMLE
  - sensitivity-analysis
  - target-trial-emulation
  - observational
created: 2026-06-16
last_updated: 2026-12-29
status: cross-verified
sources:
  - dang2023causalroadmapgenerating
citation_key: dang2023causalroadmapgenerating
study_design: methods-paper
doi: 10.1017/cts.2023.635
paradigm: hybrid
audit_scope: facts-only
audited_on: 2026-06-16
audited_by: opus-confirming-ci-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1017/cts.2023.635](https://doi.org/10.1017/cts.2023.635)

# A causal roadmap for generating high-quality real-world evidence

## TL;DR

A multi-author methods/dissemination paper (Dang, Gruber, Lee, Dahabreh, Stuart, … van der Laan, Petersen; *Journal of Clinical and Translational Science* 2023;7(1):e212, 1–12) that presents and extends the **Causal Roadmap** — "an explicit, itemized, iterative process that guides investigators to prespecify study design and analysis plans" — for generating high-quality **real-world evidence (RWE)** from **real-world data (RWD)**. The Roadmap is a single, general framework that walks an investigator through **seven steps**: (1) state the causal question, causal model, and **causal estimand**; (2) consider the observed data; (3) assess **identifiability** (and the **causal gap**); (4) define the **statistical estimand**; (5) choose a statistical model and an estimator (e.g., **TMLE** + **super learning**) based on prespecified performance benchmarks; (6) specify a **sensitivity analysis** for the causal gap; and (7) **compare alternative study designs** using **outcome-blind simulations** (the paper's signature extension). It targets clinical/translational researchers (de-emphasising formal mathematics), repeatedly stresses building a **multidisciplinary collaboration**, and is accompanied by three companion case-study papers (Drug Safety and Monitoring/Sentinel; Nifurtimox for Chagas Disease; Semaglutide and Cardiovascular Outcomes). It grew out of the **FIORD** (Forum on the Integration of Observational and Randomized Data) workshop, Washington DC, 17–18 November 2022.

## Background

The 21st century has seen rapid growth in the quality, diversity, and availability of RWD (electronic health records, claims, registries). In 2016 the US Congress passed the **21st Century Cures Act**, mandating FDA guidance on potential regulatory uses of RWE — defined as "clinical evidence about the usage and potential benefits or risks of a medical product derived from analysis of RWD." RWE study designs span a spectrum from randomized trials with RWD-assessed outcomes, through pragmatic trials and externally controlled / hybrid randomized-external-data designs, to fully observational studies. Motivations for RWD include postmarket safety surveillance of rare adverse events, rare-disease/unmet-need settings where it is not practical to randomize enough participants or there is an ethical imperative to minimize the number assigned to the control arm, and timely evidence (e.g., COVID-19 vaccine effectiveness).

The paper's animating problem is that **many proposals for generating RWE lack sufficient detail, and many RWD analyses suffer from implausible assumptions, other methodological flaws, or inappropriate interpretations** — despite a proliferation of guidance documents, submissions to regulatory agencies lack standardization and consistent inclusion of all relevant information. The paper quotes a recent review reporting that "nearly all [reviewed] studies (95%) had at least one avoidable methodological issue known to incur bias." The Causal Roadmap is offered not to replace existing guidance (ICH E9(R1), Target Trial Emulation, PCORI standards, STaRT-RWE, RECORD, Duke-Margolis frameworks, etc.) but as a **unifying framework** that makes the key steps of prespecifying an RWE design and analysis plan explicit and centralised.

## Methods

The paper is a framework exposition (labelled a Review Article), not a primary data analysis; its "methods" are the seven Roadmap steps, depicted in **Fig. 1** and itemised in **Table 4**.

- **Step 1 — Causal question, causal model, causal estimand.**
  - *Step 1a* defines the causal question and the **causal estimand** (a mathematical quantity that answers the question — Table 2 maps it to ICH E9(R1) attributes [population, treatment, variable/endpoint, population summary] and Target-Trial-Emulation protocol components [eligibility, treatment strategies, follow-up, outcome, causal contrast]). The running example: how the 2-year risk of disease progression would differ had all eligible individuals received treatment strategy $`A=1`$ versus $`A=0`$ with no dropout ($`C=0`$), formalised through **potential outcomes** $`Y^{a=1,c=0}`$ and $`Y^{a=0,c=0}`$. The causal estimand is the **causal risk difference (average treatment effect)** $`\Psi^* = P(Y^{a=1,c=0}=1) - P(Y^{a=0,c=0}=1)`$ (the paper writes the *causal* estimand $`\Psi^*`$ with a star, reserving bare $`\Psi`$ for the *statistical* estimand in Step 4).
  - *Step 1b* elaborates the **causal model** describing how the data are/were generated — the type of study, factors affecting the intervention and outcome variables, and variables affected by them (mediators, colliders, outcome-dependent eligibility), with the help of tools such as conceptual models and **causal graphs** (e.g., DAGs or single-world intervention graphs). **Fig. 2** shows basic causal-graph construction; the observed outcome $`Y^\star`$ equals the actual outcome if observed and is missing otherwise.
- **Step 2 — Consider the observed data.** What exposures, outcomes, and covariates are actually measured, how, in which sources, and whether time-zero in the data matches the causal question; assess whether the data are *fit-for-use*.
- **Step 3 — Assess identifiability** (see ## Identification).
- **Step 4 — Define the statistical estimand.** Express the (not directly estimable) causal estimand as a function of the observed-data distribution. For a single time-point intervention and outcome, with characteristics $`W`$ measured only at baseline, the statistical estimand $`\Psi`$ (distinct from the causal estimand $`\Psi^*`$) equal to the causal effect under identification assumptions is the standardised (g-formula) contrast $`\Psi = E_W\!\big(P[Y^\star=1 \mid W, A=1, C=0] - P[Y^\star=1 \mid W, A=0, C=0]\big)`$.
- **Step 5 — Choose a statistical model and estimator.** Prefer **realistic (semi-/non-parametric)** models that encode genuine knowledge without adding unsubstantiated assumptions (linearity, no interactions). Select the estimator on prespecified statistical-performance benchmarks (type I error, 95% CI coverage, statistical bias, precision); the paper highlights **targeted minimum loss-based estimation (TMLE)** combined with **super learning** (Gruber et al. 2022 SAP guidance), and warns that misspecified parametric models carry bias that does *not* shrink with sample size. If multiple estimators are considered, they should be compared using **outcome-blind simulations**.
- **Step 6 — Specify a sensitivity analysis** for the causal gap (its plausible magnitude/direction; negative-control variables; confidence intervals that account for the gap), prespecified *before* estimation to avoid bias from knowing the estimate first. A large enough estimated effect may still give credible evidence that an effect exists, as in the Cornfield et al. 1959 smoking/lung-cancer sensitivity analysis.
- **Step 7 — Compare alternative study designs** (the paper's extension) using outcome-blind simulations scored on causal metrics (CI coverage, type I error, power) and on how each design modifies the medical-product-development process, including a comparison to a randomized trial if feasible. A simulated comparison is not always necessary: one design may be clearly superior.

The paper repeatedly frames each step as benefiting from a **multidisciplinary collaboration** (clinicians, informaticists, statisticians, causal-inference experts).

## Identification

**Step 3** asks whether the observed data (Step 2) plus knowledge of the data-generating process (Step 1b) suffice to answer the causal question (Step 1a). Because the causal estimand is a function of counterfactual outcomes, it cannot be estimated directly; it must be re-expressed as a **statistical estimand** (a function of the observed-data distribution, Step 4). 

The **causal gap** is the paper's central identification concept: "The difference between the true values of the statistical and causal estimands is sometimes referred to as the causal gap" — i.e., the difference between $`\Psi^*`$, the (true) causal estimand, and $`\Psi`$, the (true) statistical estimand. If a causal gap exists, even the *true* value of the statistical estimand does not answer the causal question. **Causal identification assumptions** state what must be true to conclude that the gap is zero. Table 3 lists two:

- **Exchangeability** — generally holds if (1) there are no unmeasured common causes of the treatment-strategy variables and the outcome (informally, no unmeasured confounding) and (2) one has not conditioned on a variable affected by treatment (avoiding collider/selection bias). Weaker versions (mean exchangeability, sequential conditional exchangeability) may suffice.
- **Positivity** — for every combination of measured confounders, individuals with those characteristics have positive probability of following any treatment strategy of interest.

Additional assumptions arise for transport/generalisation (effect-modifier coverage and measurement). The paper stresses an **honest appraisal**: it would be unreasonable to expect all identification assumptions to be exactly true in RWE studies, or even in many traditional randomized trials; documenting Steps 1–3 lets investigators, regulators, and clinicians evaluate evidence quality, and Step 3 aims to specify the design with the *smallest possible causal gap*, with Step 6 sensitivity analyses quantifying a plausible range. When key confounders are unmeasured, studies may appropriately report associations rather than causal effects.

## Results

As a framework paper there are no empirical results; its "outputs" are the structured process and its demonstrations:

- **Table 4** itemises every step as a reporting checklist (1a/1b/2/3/4/5/6/7), recommending that complete RWE reporting include all prespecified Roadmap steps and that *all steps be prespecified before conducting the study*.
- The paper positions the Roadmap as **consistent with and unifying** a wide range of existing guidance (ICH E9(R1), Target Trial Emulation, PCORI Methodology Standards, STaRT-RWE, RECORD, Duke-Margolis, the FDA RWE Framework/guidances, the FDA Complex Innovative Trial Designs program), bringing together potential outcomes, design of non-experimental studies, causal graphs, structural causal models, causal identification, g-formula translation of causal to statistical estimands, and estimation/sensitivity-analysis methods.
- **Three companion papers** (Table 1) demonstrate the Roadmap on concrete use cases: **Drug Safety and Monitoring** (Sentinel System + scalable phenotyping; outcome-blind simulations to guide estimator prespecification, plus ML/NLP for identifiability); **Nifurtimox for Chagas Disease** (randomized trial infeasible; sensitivity analysis and defining the plausible causal gap); and **Semaglutide and Cardiovascular Outcomes** (a hybrid randomized-RWD study; comparing study designs).

## Figures

Tables: fidelity owned by the visual confirming audit; recorded here by caption (Convention 11).

### Figure 1 (p.3) — The Causal Roadmap
![Figure 1](../source-figures/dang-2023-causal-roadmap/curated/fig-01-page-3.png)

*The Causal Roadmap.* A flow diagram of the seven steps (causal question/model/estimand → observed data → identifiability → statistical estimand → statistical model/estimator → sensitivity analysis → compare designs). Caption footnote: the contrast of interest may be additive (e.g., risk difference) or multiplicative (e.g., relative risk). Source: Dang et al. (2023), Fig. 1, p.3.

*Figure from Dang et al. (2023), [original source](https://doi.org/10.1017/cts.2023.635). Reproduced under CC BY 4.0.*

### Figure 2 (p.4) — Basic process for generating a causal graph
![Figure 2](../source-figures/dang-2023-causal-roadmap/curated/fig-02-page-4.png)

*Basic process for generating a causal graph.* Panels build a causal graph for a prospective observational cohort: (a) intervention and outcome variables with the missingness-aware observed outcome $`Y^\star`$; (b) added factors that might influence, or be influenced by, these variables (e.g., age, a biomarker); (c) a factor that is unmeasured or difficult to measure (access to healthcare). Caption: "$`Y^\star`$ is equal to the actual outcome value if it was observed and is missing otherwise." Source: Dang et al. (2023), Fig. 2, p.4.

*Figure from Dang et al. (2023), [original source](https://doi.org/10.1017/cts.2023.635). Reproduced under CC BY 4.0.*

**Tables 1–4**
Table 1 (p.2) the three companion case-study papers and the Roadmap steps each emphasises; Table 2 (p.4) components of a causal question and estimand per ICH E9(R1) and target trial emulation, with this paper's notation ($`W`$, $`A`$, $`C`$, $`Y`$); Table 3 (p.5) examples of identification assumptions (exchangeability, positivity); Table 4 (p.8) the step-by-step checklist for specifying a study design and analysis plan. Source: Dang et al. (2023).

## Limitations

- The paper focuses on intuitive explanations rather than formal mathematical results, for a broad clinical/translational audience; it leaves the specifics of sensitivity-analysis methods to its references and a companion paper ("[t]he specifics of these methods … are beyond the scope of this paper").
- It specifies a *process for defining a study design*, not a full protocol — "The Roadmap does not cover all the steps necessary to write a protocol for running a prospective study."
- Some recommended practices may need specialist help: the paper notes that statistician collaborators can help to prespecify an estimator, and that collaboration with investigators familiar with more complex sensitivity-analysis methods may be required if multiple correlated sources of bias are likely.
- Extensive author conflict-of-interest disclosures (industry employment/consulting) are reported; the work was funded by a philanthropic gift from Novo Nordisk to UC Berkeley (Joint Initiative for Causal Inference).

## Connections

References the page asserts are cited by **this** paper have their reference number verified against the paper's own reference list:

- [src-hernan-2016-using-big-data-to-emulate-a-target-trial](src-hernan-2016-using-big-data-to-emulate-a-target-trial.md) — ref 17 (Hernán & Robins 2016, *Am J Epidemiol*), cited for emulating a target trial from big data.
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) — ref 43 (Hernán, Wang & Leaf 2022, *JAMA*), the Target Trial Emulation framework the Roadmap is "compatible with."
- [src-lipsitch-2010-negative-controls](src-lipsitch-2010-negative-controls.md) — ref 86 (Lipsitch, Tchetgen Tchetgen & Cohen 2010), cited in Step 6 for using negative-control variables to assess causal bias.
- [src-vanderweele-2013-causal-inference-under-multiple-versions-of-treatment](src-vanderweele-2013-causal-inference-under-multiple-versions-of-treatment.md) — ref 107 (VanderWeele & Hernán 2013), cited (Table 2) on different versions of treatment within a treatment strategy.
- [src-petersen-2010-positivity-assumption-violations](src-petersen-2010-positivity-assumption-violations.md) — ref 64 (Petersen, Porter, Gruber, Wang & van der Laan; *Stat Methods Med Res* print 2012), cited on diagnosing and responding to positivity violations (Step 3). *(Vault page slug uses 2010, the online-first year; the paper's reflist gives the 2012 print year.)*
- The **What If** textbook — [src-hernan-2020-what-if-ch3-observational-studies](src-hernan-2020-what-if-ch3-observational-studies.md) and [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) — ref 32 (Hernán & Robins 2020), repeatedly cited for in-depth discussion of identification assumptions, weaker exchangeability conditions, and causal-graph framing.
- **Companion / sibling roadmap paper (NOT cited by this 2023 paper — published later)**: [src-nance-2024-roadmap-simulations](src-nance-2024-roadmap-simulations.md) (Nance, Petersen, Van Der Laan & Balzer 2024, *Epidemiology*), a companion Causal Roadmap paper from the same group that develops the outcome-blind-simulation theme of Steps 5/7 in this paper. A navigational vault cross-link, not a reference in Dang et al. 2023.
- **Author overlap (not a citation)**: Issa J. Dahabreh is a co-author of this paper and author of [src-dahabreh-2024-causal-inference-effects-of-interventions-observational-studies-medical-journals](src-dahabreh-2024-causal-inference-effects-of-interventions-observational-studies-medical-journals.md) (a separate 2024 JAMA piece, not in this reflist).
- Referenced in prose (no vault page yet): **Robins 1986** (g-formula, ref 39); **Richardson & Robins 2013** (SWIGs, ref 51); **Neyman 1923 / Rubin 1990 / Holland 1986** (potential outcomes, refs 44/45/47); **Cornfield et al. 1959** (smoking/lung-cancer sensitivity analysis, ref 91); **Bykov et al. 2022** (95%-pitfalls review, ref 106); **ICH E9(R1)** (ref 41); **van der Laan & Rose, Targeted Learning** (ref 24).

## Common confusions

Per CLAUDE.md Disambiguation Dictionary (Tier 1 Q4):

- **Estimand vs Estimator vs Estimate** (cf. Disambiguation "Estimand vs Estimator vs Estimate") — the Roadmap is built around exactly this layered distinction: the **causal estimand** (Step 1, a function of potential outcomes), the **statistical estimand** (Step 4, a function of the observed-data distribution), the **estimator** (Step 5, the procedure applied to data, e.g., TMLE), and the resulting **estimate** (e.g., "a 5% decrease in risk"). The paper's insistence on "first define mathematically what we aim to estimate" before choosing a tool is the canonical estimand-before-estimator discipline.
- **Identification vs Estimation** (cf. Disambiguation "Identification vs Estimation") — Steps 3–4 concern **identification** (can the causal estimand be written as a function of the observed-data distribution, and what is the **causal gap**?), conceptually prior to and separate from Step 5 **estimation** (choosing a statistically well-behaved estimator). The paper warns against an approach that "starts with a tool (e.g., a regression model) and then asks what problem it can solve" (its example: a hazard ratio from a Cox-regression coefficient does not correspond to a clearly defined causal effect) — a classic conflation of estimation machinery with identified estimands.

## Quotes

> "The Causal Roadmap is an explicit, itemized, iterative process that guides investigators to prespecify study design and analysis plans"

> "The difference between the true values of the statistical and causal estimands is sometimes referred to as the causal gap"

> "nearly all [reviewed] studies (95%) had at least one avoidable methodological issue known to incur bias"
> *(Dang et al. quoting the review by Bykov et al. 2022, ref 106.)*

## Open Questions

- `study_design: commentary` vs `methods-paper`: the article is journal-typed a "Review Article," but its substance is the exposition and **extension** of a methodological framework (the seven-step Roadmap + the outcome-blind-simulation design-comparison step), so `methods-paper` is the closest enum. Hedged inference.
- `paradigm: hybrid` reflects the Roadmap's explicit integration of **potential-outcome / counterfactual** machinery (Neyman–Rubin estimands $`Y^{a,c}`$, refs 44/45/47) with **graphical** causal models (DAGs/SWIGs, Pearl + Robins, refs 39/46/48–51) and **Robins g-methods / targeted learning** for the causal→statistical estimand translation — a deliberately multi-paradigm framework, hence the hedged `hybrid` tag rather than a single school.
- `estimand` is intentionally **omitted**: the Roadmap is **estimand-agnostic** (Table 2 lists the average treatment effect, causal relative risk, and subgroup ATEs as examples); the running illustration is a causal risk difference (ATE), but the framework does not commit to one estimand, so no single value is tagged.
- The pdftotext extract's **math glyph layer is corrupted** (the causal risk difference and statistical estimand render as e.g. `CÃ ¼ PðYa¼1; c¼0 ¼ 1Þ À ...`); the formulas above ($`\Psi^*`$ causal / $`\Psi`$ statistical estimands, $`Y^{a,c}`$, $`Y^\star`$, the $`E_W`$ g-formula contrast) are reconstructed in canonical form and should be confirmed against the intact PDF in the substantive audit. Greek/superscript/missingness-star glyphs are the affected class.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-21 — [hardening-sweep] (full-80 batch3, audit-only — status stays ai-verified; beyond-cosmetic edit → queued for stale-reverify): 1 confirmed attribution fix — §Connections "**Neyman 1923 / Rubin 1974** (potential outcomes, refs 44/45/37)" → "**Neyman 1923 / Rubin 1990 / Holland 1986** (refs 44/45/47)". Per the source reference list ref 44 = Neyman 1923, ref 45 = Rubin **1990** (the *Stat Sci* 1990;5(4):472–480 commentary on Neyman, not Rubin 1974), ref 47 = Holland 1986; the Roadmap cites [44,45]+[47] for potential outcomes (p.3). The old "Rubin 1974/ref 37" conflated ref 45 (Rubin 1990) with ref 37 (Rubin 1974, cited elsewhere for identification) — now consistent with this page's own frontmatter-rationale line ("refs 44/45/47"). The finder caught ref 45≠1974; the main-agent pass additionally caught the 37→47 digit error + the consistency target (ch7-lesson). Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch3.md`.

</details>
