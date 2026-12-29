---
title: "Why use methods that require proportional hazards?"
type: source
tags: [proportional-hazards, hazard-ratio, survival-analysis, causal-inference, RCT, competing-events, absolute-risk, noncollapsibility]
created: 2026-06-20
last_updated: 2026-12-29
status: cross-verified
sources: [stensrud2025whyusemethods]
citation_key: stensrud2025whyusemethods
study_design: commentary
paradigm: Robins
estimand: ATE
doi: 10.1093/aje/kwae361
pmid: 39756420
audit_scope: facts-only
audited_on: 2026-06-20
audited_by: opus-confirming-ci-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1093/aje/kwae361](https://doi.org/10.1093/aje/kwae361) · [PubMed 39756420](https://pubmed.ncbi.nlm.nih.gov/39756420/)

# Why use methods that require proportional hazards?

## TL;DR

An invited *American Journal of Epidemiology* commentary (the third turn of an exchange) by Mats J. Stensrud and Miguel A. Hernán arguing that the **proportional hazards (PH) assumption is both implausible and unnecessary** in most medical studies — particularly randomized trials — so survival-analysis methods that do **not** rely on PH are typically the preferred course of action. Two theses: (1) PH is **unreasonable** — the hazard ratio is generally not constant once treatment effects change over time or disease susceptibility varies across individuals (depletion of susceptibles), so one should speak of *time-varying* hazard ratios; (2) PH is **unnecessary** — cumulative-incidence / survival curves (hence absolute risks) can be estimated without it (Kaplan-Meier; a Cox model with time-varying coefficients plus a Breslow estimator; pooled logistic regression), and the baseline hazard is rarely hard to estimate for most diseases. An appendix shows that, for a binary treatment, the single hazard ratio output by a Cox model is a **convex (weighted-average) combination of the time-varying hazard ratios**, with weights that cannot be known before the study and that can vary across studies.

## Background

This commentary is one turn in a published exchange:

- Stensrud & Hernán (2020, *JAMA*; ref 1) argued that **testing for proportional hazards is futile** in survival analyses of randomized trials.
- Sjölander & Dickman (2024, *Am J Epidemiol*; ref 2) replied that assumptions are generally needed in data analysis and that the authors were unfairly singling out the PH assumption.
- The present commentary (2025) responds, expanding two arguments against PH: it is **not reasonable** ("so why consider it?") and **not needed** ("so why make it?").

An editor's note records that the opinions are the authors' own and do not necessarily reflect the views of the journal.

## Methods

This is a methodological commentary, not an empirical study; its structure is two theses plus a mathematical appendix.

**Thesis 1 — Assuming proportional hazards is unreasonable.** Proportional hazards across treatment groups means the hazard ratio is *constant throughout the study period*. The authors' earlier work (refs 1, 3, 4) illustrated, with several examples, why the hazard ratio is not expected to be constant whenever treatment effects change over time or whenever disease susceptibility varies between individuals — hence one must talk about the (time-varying) hazard ratios rather than "the" hazard ratio. Sjölander & Dickman's counter — that hazard ratios would be approximately equal if a time-varying causal effect were "canceled out" by a differential depletion of susceptibles of similar magnitude in the opposite direction — is granted as *mathematically correct* but dismissed as *very unlikely to occur in practice* across the entire follow-up; and even then a constant hazard ratio could not be given a causal interpretation. A single hazard ratio estimated from a Cox model with treatment as the only covariate is a **weighted average of the time-varying hazard ratios** (characterized in the Appendix, in response to recent claims by Vansteelandt et al., ref 5); interpreting this time-averaged hazard ratio requires specifying the period over which the time-varying ratios are averaged.

**Thesis 2 — Assuming proportional hazards is unnecessary.** The "thirsty" analogy: given a choice between a glass *known with certainty* to be full of water and one merely *assumed* full, why choose the latter? The main analysis goal is to construct survival curves per treatment group and compare survival probabilities (or their complements, the risks of death) at any follow-up time. These can be estimated **nonparametrically** (Kaplan-Meier) or **(semi-)parametrically** via hazard models — a Cox model with time-varying coefficients combined with a Breslow estimator (refs 7, 8), or a pooled logistic regression model (ref 9, *Causal Inference: What If* Ch 17). Hazard models also handle competing events for time-fixed treatments (refs 10-12) and time-varying covariates for confounding and selection bias from loss to follow-up, with tutorials in R (ref 13) and Stata (ref 14), and the `gfoRmula` package in R and python (ref 15) for time-varying treatments. The claimed advantage of PH — estimating a time-averaged hazard ratio without estimating the baseline hazard — carries a high price: that ratio is not readily interpretable and does not yield the survival curves and absolute risks decision-makers need; and the baseline hazard is rarely problematic for most diseases, being estimable by assumption-free (nonparametric) methods or flexible functional forms (e.g., parametric cubic splines, machine-learning algorithms).

**Appendix — Hazard ratios when the Cox model is misspecified.** A derivation (binary treatment) re-expressing the integral equation of Vansteelandt et al. (ref 5), who claimed that the weighted-average statement is not, in general, correct, to show that the partial-likelihood limit is a weighted average of the time-varying hazard ratios (see `## Results`).

## Identification

The commentary's claim is that the **time-averaged hazard ratio from a PH Cox model is not readily interpretable** (p. 1505). Even in the unlikely event that the hazard ratio were approximately constant through an offsetting cancellation, "the constant hazard ratio could not be endowed with a causal interpretation, because its magnitude would conflate the causal effect with the selection bias resulting from the depletion of susceptibles" (p. 1504). By contrast, **survival / cumulative-incidence contrasts (absolute risks)** are estimable without invoking PH. The Appendix characterizes the average: the Cox hazard ratio is a convex combination of time-varying hazard ratios whose **weights are unknowable before the study starts and can vary across studies**.

## Results

This source reports no empirical data; its quantitative content is one illustrative example and one mathematical result.

**COVID-19 mRNA vaccine illustration (2020 randomized trials; Polack et al., ref 6).** The vaccine prevented symptomatic COVID-19, but its effect "did not manifest until about 10 or 12 days after randomization." Trajectory of the hazard ratio:

- 1 on the first few days, then moving progressively away from 1: **0.9, 0.8, 0.7, 0.6 …** as time went by;
- after several weeks and a second dose, **approximately 0.1**;
- later studies indicated that, after a few months, the effect wanes and the hazard ratio starts to rise again: **0.2, 0.3, 0.4 …**

Because the trial analyses excluded the first few weeks of follow-up (when hazard ratios were 1 or starting to move away from 1) and could not include the months after the trials stopped (when hazard ratios were again moving toward 1), the estimated vaccine effectiveness was **higher** than it would have been had all available follow-up been used, or had the trials been of longer duration.

**Appendix result (binary treatment).** Letting $`\theta>0`$ be the limit to which the partial-likelihood estimator of the hazard ratio converges, and $`\lambda_1(t)>0`$, $`\lambda_0(t)>0`$ the hazard functions under treatment and control for $`t\in[0,\tau]`$, the integral equation from Vansteelandt et al. (ref 5) is re-expressed as

```math
\theta = \int_0^\tau \frac{g(\theta,t)}{\int_0^\tau g(\theta,s)\,ds}\,\frac{\lambda_1(t)}{\lambda_0(t)}\,dt,
```

where $`g(\theta,t) = \lambda_0(t)\,f(\theta,t)`$, $`\;f(\theta,t) = \dfrac{w(t,1)\cdot w(t,0)}{\theta\,w(t,1)+w(t,0)}`$, and $`\;w(t,a) = P(T>t,\,C>t \mid A=a)\cdot P(A=a)`$.

Since the weights $`\dfrac{g(\theta,t)}{\int_0^\tau g(\theta,s)\,ds} > 0`$, $`\theta`$ is a **convex combination** of the time-varying hazard ratios $`\lambda_1(t)/\lambda_0(t)`$ over $`t\in[0,\tau]`$ — hence bounded by their maximum and minimum over time. Because the weights are a function of $`\theta`$ itself and of the probabilities of surviving and being censored under either treatment, (1) **it is impossible to know the weights before the study start**, and (2) **their magnitude can vary substantially between studies**.

<!-- no figures extracted; this source is text-only (an invited commentary with a mathematical appendix; no figures or data tables) -->
## Limitations

Author-stated scope conditions and caveats:

- The Appendix proof is **restricted to the setting with treatment as the only covariate** in the Cox model. With additional covariates, the Cox output is only *claimed* to be approximately a weighted average of the time-varying hazard ratios *conditional on covariates*, under certain conditions (refs 17, 18); the weights again remain unknown and depend nontrivially on the censoring distribution.
- An additional complication is **noncollapsibility** (refs 19, 20): the marginal hazard ratios are not simply (weighted) averages over the conditional hazard ratios derived from models with additional covariates.
- The cancellation scenario by which the hazard ratio could appear constant (a time-varying effect offset by depletion of susceptibles) is acknowledged as mathematically possible, though judged "very unlikely to occur in practice."

## Connections

- [src-hernan-2020-what-if-ch17-causal-survival-analysis](src-hernan-2020-what-if-ch17-causal-survival-analysis.md) — the companion textbook chapter (Hernán co-authors both). The commentary's constructive alternative to a PH model — estimate survival / cumulative-incidence curves via Kaplan-Meier, a Cox model with time-varying coefficients plus a Breslow estimator, or pooled logistic regression — is the toolkit developed in *What If* Ch 17, which the paper cites (ref 9) for the pooled-logistic implementation ("a few lines of code").
- Referenced in prose (not ingested as pages): the exchange itself — **Stensrud & Hernán 2020**, "Why test for proportional hazards?" *JAMA* 2020;323(14):1401-1402 (ref 1, the commentary this paper expands); **Sjölander & Dickman 2024**, "Why test for proportional hazards—or any other model assumptions?" *Am J Epidemiol* 2024;193(6):926-927 (ref 2, the reply being answered); **Hernán 2010**, "The hazards of hazard ratios," *Epidemiology* 2010;21(1):13-15 (ref 3); **Vansteelandt et al. 2022**, "Assumption-lean Cox regression," *J Am Stat Assoc* 2022;119(545):475-484 (ref 5, whose claim the Appendix addresses); **McGrath et al. 2020**, the `gfoRmula` R/python package, *Patterns* 2020;1(3):100008 (ref 15); **Young, Stensrud, Tchetgen Tchetgen et al. 2020** and **Stensrud et al. 2021/2022** on competing events and separable effects (refs 10-12).

## Common confusions

Per CLAUDE.md Disambiguation Dictionary (Tier 1 Q4):

- **Conditional effect measure vs marginal effect measure** — the Appendix's closing caveat that "the marginal hazard ratios are not simply (weighted) averages over the conditional hazard ratios" is the **noncollapsibility** of the hazard ratio: on non-collapsible scales, marginal and conditional effect measures can differ even absent effect modification (Greenland-Robins-Pearl 1999). The commentary's preferred targets — absolute risks / survival differences — sit on collapsible scales, sidestepping this complication.
- Related distinction the commentary turns on (not yet a Disambiguation row): **"the" (time-averaged, constant) hazard ratio vs the time-varying hazard ratios** — a single Cox hazard ratio is a weighted average of the latter, so "the hazard ratio" is well defined only once an averaging period is specified.

## Quotes

> "We disagree for 2 reasons: (1) The assumption of proportional hazards is not reasonable, so why consider it? (2) The assumption of proportional hazards is not needed, so why make it?" (p. 1504)

> "even if the hazard ratios were approximately constant due to some surprising cancellation, the constant hazard ratio could not be endowed with a causal interpretation, because its magnitude would conflate the causal effect with the selection bias resulting from the depletion of susceptibles." (p. 1504)

> "We have a choice between methods to estimate cumulative incidence curves that are correct even if the hazard ratio is not constant and a method (estimating a time-averaged hazard ratio using a proportional hazards model) that is only correct if the hazard ratio is constant." (p. 1505)

> "In summary, the proportional hazards assumption is generally superfluous." (p. 1505)

> "Decision-makers (eg, clinicians, patients) hardly ever formulate their questions in terms of 'the' hazard ratio. Rather, they are interested in absolute risks." (p. 1505)

## Open Questions

- The Appendix proves the convex-combination (weighted-average) characterization only for **binary treatment with treatment as the sole covariate**, addressing Vansteelandt et al. (2022)'s claim that the weighted-average interpretation is "not, in general, correct." The general multi-covariate case is left as a "claimed" approximation under unspecified "certain conditions" (refs 17, 18) — how restrictive are those conditions?
- Candidate Disambiguation Dictionary additions surfaced by this page (not added here — adding a row requires a schema version bump per Convention 5): "**'the' (time-averaged / constant) hazard ratio vs time-varying hazard ratios**" and "**relative (hazard-ratio) vs absolute (risk / survival-curve) effect summaries**."

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- _Audit history before this log (reconstructed from frontmatter):_ ingested via `/ingest` → AI confirming substantive + CI audit (`audit-passed`, `audited_by: opus-confirming-ci-audit-v1`) → cross-model check-triage-fix converged → `ai-verified` (`cross_model_verified_by: codex(gpt-5.5)`). Dates per frontmatter `created` / `audited_on` / `cross_model_verified_on`.
- 2026-06-21 [hardening-sweep]: full-80 leg ADR-0009 3-finder Opus sweep (Batch 6 FINAL, indices [60,72]; red-line 2 main-agent independent re-verification vs source extract). **Swept clean — 0 confirmed findings** (all 5 checkable refs match the source list; COVID HR trajectory, "10 or 12 days", page range 1504–1506, "no figures" all verified). No change; stays `ai-verified`. Report `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch6.md`.
- 2026-06-23 [wiki-log-harmonization]: this `## Wiki Log` section created (H2, ADR 0010) — back-filling the pre-existing audit trail. Audit-infra write (ADR 0009 Q-ops 9 — no stale-reverify); no content change.

</details>


