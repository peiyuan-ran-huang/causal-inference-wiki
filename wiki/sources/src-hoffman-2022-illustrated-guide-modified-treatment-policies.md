---
title: "An Illustrated Guide to Modified Treatment Policies, Part 1: Introduction and Motivation"
type: source
tags:
  - MTP
  - LMTP
  - causal-inference
  - potential-outcomes
  - positivity
  - time-varying-confounding
  - observational
created: 2026-06-25
last_updated: 2026-12-27
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-26
audited_by: opus-confirming-ci-audit-wf-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-26
sources:
  - hoffman2022illustratedmtp
citation_key: hoffman2022illustratedmtp
study_design: methods-paper
url: https://www.khstats.com/blog/lmtp/lmtp.html
paradigm: hybrid
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-26 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://www.khstats.com/blog/lmtp/lmtp.html)

# An Illustrated Guide to Modified Treatment Policies, Part 1: Introduction and Motivation

## TL;DR
Part 1 of an **illustrated tutorial** (Katherine Hoffman, khstats.com, April 7, 2022) introducing **Modified Treatment Policies (MTPs)** — "hypothetical interventions which depend on the observed value of treatment, possibly in addition to baseline characteristics" — and their longitudinal generalisation, **Longitudinal Modified Treatment Policies (LMTPs)**, with a corresponding `R` package `lmtp`. The motivation is built around a **static → dynamic → modified** trichotomy of interventions, illustrated on U.S. air-pollution (AQI) data: MTPs are presented as solving three recurring problems of *static* interventions — (1) positivity violations, (2) unrealistic interventions, and (3) the inability of static/dynamic interventions to depend on the *observed* exposure. This Part 1 is motivation only; formal identification and estimation are not covered, and a fuller explanation of time-dependent confounders and worked examples with `R` code are deferred to later posts.

## Background
The post "review[s] causal inference at a high level." It situates MTPs within the **potential outcomes framework**, "which asks questions of what would happen in a hypothetical world in which we could manipulate exposures and then compare outcomes for the same observations under different exposures." Binary-exposure questions typically take the form "what would happen if everyone had received the exposure compared to if no one had received the exposure?"; multi-level/continuous-exposure questions often compare "*this much*" vs "*that much*" of the exposure. Designs that compare all observations under two (or more) specific exposure levels are called **static interventions**.

MTPs are framed as "a collection of methods for **defining** and **operationalizing** interesting **causal inference questions**," whose unifying theme is that they "allow us to study hypothetical interventions, or treatment policies, that are **extremely flexible**," enabling "more realistic scientific questions in both cross-sectional and longitudinal settings, with multivariate, categorical, or continuous exposures."

The post grounds its motivation in a recurring **pollution / asthma** example and lists prior literature it builds on (transcribed from the post's own "Resources to learn more" list, p. 7–8): Díaz et al., *Nonparametric Causal Effects Based on Longitudinal Modified Treatment Policies* (the recent literature summary and accompanying `R` package); Nick Williams (author of the `lmtp` package); Hernán & Robins, *What If* (longitudinal data and time-dependent confounding, Part III, Chapters 19–21); Robins et al., *Effects of multiple interventions* (a section of *Comparative quantification of health risks*); Haneuse & Rotnitzky, *Estimation of the effect of interventions that modify the received treatment*; Díaz & van der Laan, *Population intervention causal effects based on stochastic interventions*; and Young et al. (2014), *Identification, Estimation and Approximation of Risk under Interventions that Depend on the Natural Value of Treatment Using Observational Data* (which the post notes calls these "interventions which depend on the natural value of treatment").

## Methods
This is an **illustrated methods tutorial** (a blog post), not an empirical study; the "methods" here are conceptual definitions. The argument proceeds through a trichotomy of interventions and the problems that motivate MTPs.

**Static interventions** — setting every unit's hypothetical exposure to the same value. The post identifies three problems with static interventions:

- **Problem #1 — Positivity violations.** A key requirement is the **positivity assumption**: when comparing two exposures (treatments A vs. B), for every covariate combination there must be individuals who sometimes get A and sometimes get B, ensuring "enough 'experimentation' in the dataset that effects can be estimated." Violations are of two kinds: **theoretical** (e.g., a heart-disease drug "never given" to chronic-kidney-disease patients, so the conditional probability of treatment is zero in *all* datasets) and **practical** (small sample / random chance yields few or zero treated observations in some covariate combination — e.g., by chance no women aged 40–60 received the drug, even though doctors *would* prescribe it). "Positivity issues must be addressed, preferably in the planning stage of a study."
- **Problem #2 — Unrealistic interventions.** It is often "not realistic to set everyone's hypothetical exposure to the same value" (e.g., "what would happen if everyone exercised 30 minutes a week?" — no decision-maker could enact this). The post stresses that an unrealistic intervention can occur **without** a positivity violation: even with a large dataset spanning all covariate combinations, evaluating a world where everyone exercises the exact same amount is "still scientifically not meaningful or realistic."
- **Problem #3 — Static and dynamic interventions cannot depend on the observed exposure.** For both static and dynamic interventions, "the hypothetical exposure value is completely determined by each observation's baseline characteristics rather than the observed exposure." Yet many scientific questions concern interventions that "depend on the actual exposure received" (e.g., "what would have happened ... where everyone's AQI exposure was 10% lower than what we observed?").

**Dynamic interventions** — "exposure is assigned based on each observation's covariate history" (e.g., "if a person lives in an urban area, make their AQI exposure 40, and if a person lives in a residential area, make their AQI exposure 20"). Dynamic policies "may reduce positivity violations and lead to a more realistic study," but still cannot answer questions that depend on the observed exposure (Problem #3).

**Modified Treatment Policies (MTPs)** — the resolution: "hypothetical interventions which depend on the observed value of treatment, possibly in addition to baseline characteristics" (e.g., "what if we reduced everyone's AQI exposure by 20%?"). The post states MTPs "solve all three problems mentioned above."

**Longitudinal generalisation (LMTPs)** — MTPs for cross-sectional / point-treatment studies "have actually been generalized to exposures and covariates measured at multiple time points," called **Longitudinal Modified Treatment Policies (LMTPs)**, implemented in the `R` package `lmtp`.

## Identification
The post does not give formal identification proofs (it is an introductory motivation piece); it lists methodological papers as resources (Díaz et al.; Haneuse & Rotnitzky; Díaz & van der Laan; Young et al. 2014). One assumption and one complication relevant to identification are described informally:

- **Positivity** is named as "[a] key requirement for causal inference". The post's central motivating claim is that static interventions frequently violate positivity (theoretically or practically), whereas **MTPs are presented as a way of "getting around positivity issues"** by targeting interventions tied to the observed/naturally-occurring exposure rather than a fixed common value.
- **Time-dependent confounding** is named as the most notable of the "crucial and often-overlooked issues" that longitudinal studies pose: "**Time-dependent confounders are variables which change over time, affect the likelihood of both future exposure and the outcome, and are affected by previous exposure.**" The post's example is weather for the pollution–asthma relationship (hot, humid air both decreases air quality and aggravates asthma). It states — without formal derivation, and deferring detail to "later posts" — that "LMTP (the method and `R` package) **properly accommodates time-dependent confounders.**"

The post describes the intervention conceptually and writes no formal estimand (the counterfactual outcome distribution under a policy that depends on the observed treatment value); nor does the post state the consistency / exchangeability / positivity conditions under which such an estimand would be identified.

## Results
The post presents no empirical analysis. Its central organising contribution is the **static / dynamic / modified** trichotomy, transcribed below from the opening "CAUSAL INTERVENTIONS — DEFINITIONS + EXAMPLES WITH U.S. AIR POLLUTION DATA" infographic (p. 1):

| Intervention type | Definition (set every unit's hypothetical exposure to…) | Air-pollution (AQI) example |
|---|---|---|
| **Static** | …the same value | "What if we set everyone's Air Quality Index (AQI) exposure to 20?" |
| **Dynamic** | …a value that depends on baseline covariates | "What if we set everyone living in a rural area's AQI exposure to 20, and everyone living in an urban area's AQI exposure to 40?" |
| **Modified** | …a value that depends on the naturally occurring value of the exposure | "What if we reduced everyone's AQI exposure by 20% of what was actually observed?" |

The three accompanying U.S. choropleth maps (p. 4–6) contrast "Naturally Observed" AQI against each intervention on a 0–100 AQI colour scale: a static intervention flattens the whole map to AQI 20; a dynamic intervention sets urban counties to AQI 40 and rural counties to AQI 20; an MTP shifts every observation to "an AQI exposure 20% less than what was actually observed."

Other example MTPs the post lists (unrelated to pollution, p. 6):
- "How would recovery rates change if we decreased surgery times for surgeries lasting longer than four hours?"
- "How would diabetes incidence rates change if everyone with a Body Mass Index (BMI) >30 lowered their BMI by 2 units?"
- "How would medical school admission rates change if all students with MCAT scores less than 500 increased their score by 5 points?"

The `lmtp` software is stated to handle (p. 7): Cross-sectional or longitudinal exposures; Binary, categorical, or continuous exposures; Exposures that are dependent on time (i.e. delaying the occurrence of the exposure as an intervention); Multiple exposures; Binary, continuous, or time-to-event outcomes; Informative loss to follow-up / censoring; Competing risks; Survey weights. Corresponding longitudinal questions (p. 7):
- "How would asthma rates change if we reduced two pollutants (fine particulate matter and ozone) by 10% every day for a year?"
- "How would drug overdose numbers change if Naloxone access laws were implemented one year later?"
- "How would length of intubation for intubated COVID-19 patients change if patients who never received steroids were given a standard dose of steroids upon intubation? (Death of other causes is a competing risk and discharge is an informative loss to follow up.)"

## Figures

### Unnumbered figure 1 (print-to-PDF p. 1)
![Unnumbered figure 1](../source-figures/hoffman-2022-illustrated-guide-modified-treatment-policies/curated/unnumbered-fig-01-page-1.png)

*Unnumbered figure 1. Causal interventions: definitions + examples with U.S. air pollution data*

*Figure from Hoffman (2022), [original source](https://www.khstats.com/blog/lmtp/lmtp.html). © its authors or publisher; not covered by this repository's licence.*

### Unnumbered figure 2 (print-to-PDF p. 4)
![Unnumbered figure 2](../source-figures/hoffman-2022-illustrated-guide-modified-treatment-policies/curated/unnumbered-fig-02-page-4.png)

*Unnumbered figure 2. A graphical example of a static intervention on the pollution measurement of Air Quality Index (AQI).*

*Figure from Hoffman (2022), [original source](https://www.khstats.com/blog/lmtp/lmtp.html). © its authors or publisher; not covered by this repository's licence.*

### Unnumbered figure 3 (print-to-PDF p. 5)
![Unnumbered figure 3](../source-figures/hoffman-2022-illustrated-guide-modified-treatment-policies/curated/unnumbered-fig-03-page-5.png)

*Unnumbered figure 3. An example of a naturally observed exposure of AQI in the US (left) and what it would look like under a hypothetical dynamic intervention in which all urban counties have an AQI of 40 and rural counties have an AQI of 20 (right).*

*Figure from Hoffman (2022), [original source](https://www.khstats.com/blog/lmtp/lmtp.html). © its authors or publisher; not covered by this repository's licence.*

### Unnumbered figure 4 (print-to-PDF p. 6)
![Unnumbered figure 4](../source-figures/hoffman-2022-illustrated-guide-modified-treatment-policies/curated/unnumbered-fig-04-page-6.png)

*Unnumbered figure 4. An example of a naturally observed exposure of AQI in the US (left) and what it would look like under a hypothetical modified treatment policy in which all observations have an AQI exposure 20% less than what was actually observed (right).*

*Figure from Hoffman (2022), [original source](https://www.khstats.com/blog/lmtp/lmtp.html). © its authors or publisher; not covered by this repository's licence.*

## Limitations
The post does not contain a formal limitations section; the following are scope statements made by the source itself or read from it (explicit paraphrase):

- **Part 1 is motivation only.** Formal identification and estimation are not covered; a fuller explanation of time-dependent confounders and worked examples with `R` code are deferred: "I will explain time-dependent confounders more in later posts of this series"; "Future posts will walk through examples ... using the `R` package `lmtp`"; "Check back later for posts walking through specific examples and `R` code!"
- **No empirical demonstration.** The pollution maps are illustrative renderings of observed and hypothetical exposure values, not analytic results.
- **Author domain disclaimer.** "Although I don't study pollution, I know it is scientifically impossible for everyone in the US to receive the same air quality exposure" — the running example is pedagogical, not a substantive pollution analysis.
- **Methodological detail is not given**; the post lists primary literature as resources (Díaz et al.; Haneuse & Rotnitzky; Díaz & van der Laan; Young et al. 2014); of these, the post says specifically that the Haneuse & Rotnitzky and Díaz & van der Laan papers "both describe the problem well, contain helpful examples, and make advances in the methodology for MTPs."

## Connections
Established vault pages:
- [src-hernan-2020-what-if-ch3-observational-studies](src-hernan-2020-what-if-ch3-observational-studies.md) — positivity, the assumption the post's **Problem #1** turns on (developed formally in *What If* Ch 3).
- [src-hernan-2020-what-if-ch19-time-varying-treatments](src-hernan-2020-what-if-ch19-time-varying-treatments.md) · [src-hernan-2020-what-if-ch20-treatment-confounder-feedback](src-hernan-2020-what-if-ch20-treatment-confounder-feedback.md) · [src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments](src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments.md) — the longitudinal / time-dependent-confounding setting; the post explicitly cites *What If* "Part III, Chapters 19-21" for longitudinal data and time-dependent confounding (treatment–confounder feedback = the weather-style time-dependent confounder it raises).
- [intervention-specification-ambiguity](../syntheses/intervention-specification-ambiguity.md) — MTPs directly address the post's **Problem #2** (unrealistic interventions): an intervention tied to the *observed* exposure is a route to a more feasible, realistic policy contrast.
- [consistency](../assumptions/consistency.md) (assumes) — well-defined interventions underpin the MTP estimand; an intervention that depends on the observed treatment value must still be well-specified for a consistent counterfactual to exist.
- [ip-weighting](../methods/ip-weighting.md) — IP weighting, the classical g-method for time-varying confounding that the LMTP/TMLE machinery generalises beyond.
- [src-diaz-2023-longitudinal-modified-treatment-policies](src-diaz-2023-longitudinal-modified-treatment-policies.md) — Díaz et al., *Nonparametric Causal Effects Based on Longitudinal Modified Treatment Policies* — the formal methodology this tutorial introduces informally (the post's primary cited resource).

Forward-refs (⚠ MVI-advisory; not-yet-built / concurrent sibling-batch pages, exact slugs TBD):
- `src-williams-ser-lmtp` (not yet on disk; no wikilink until it exists — forward-ref only) — Nick Williams (author of the `lmtp` package); the post links his blog post introducing MTPs (LSAT / law-school-admission example).
- `src-grf-generalized-random-forests` (not yet on disk; no wikilink until it exists — forward-ref only) — `grf`; sibling-batch LMTP-cluster cross-link (flexible nonparametric estimation neighbourhood), **not cited by this post**.
- modified-treatment-policy (uses) · static-dynamic-modified-interventions · [positivity](../assumptions/positivity.md) · potential-outcomes (uses) — the method, the trichotomy, and the framework/assumption pages this source would anchor.

## Common confusions
- **Estimand vs Estimator vs Estimate** (Disambiguation Dictionary) — the post is fundamentally about the **estimand** side: MTPs are described as "methods for defining and operationalizing interesting causal inference questions," i.e. *specifying the target intervention / causal contrast*. Of the software that implements the **estimator** (`lmtp`) the post only lists what it can handle, and it gives no resulting **estimate**; worked examples are deferred to later posts. Readers should not conflate "choosing an MTP" (defining the estimand) with "running `lmtp`" (the estimator).
- **Identification vs Estimation** (Disambiguation Dictionary) — relatedly, Part 1 lives almost entirely on the *question-definition / identification-motivation* side (what intervention is realistic, whether positivity holds), and does not cover *estimation*; worked examples with `R` code are announced for future posts. Theoretical positivity violations are an identification concern (a property of the model + assumptions), while practical ones arise from small samples or chance; neither is an estimation procedure.

(The post's own static / dynamic / modified distinction is a within-tutorial taxonomy rather than a Dictionary row; it is captured in § Results above.)

## Quotes
*Page numbers refer to the print-to-PDF pagination (1–8) of the blog post (the source has no journal pagination). The PDF carries no text layer; quotes below were transcribed verbatim from the rendered image pages. Stylised in-image (handwritten) infographic text is rendered in § Results rather than quoted here.*

> "Modified Treatment Policies are a collection of methods for defining and operationalizing interesting causal inference questions." (p. 2)

> "Study designs like this which compare all observations under two (or more) specific levels of exposure are called static interventions." (p. 2)

> "A key requirement for causal inference is the positivity assumption." (p. 2)

> "Another key limitation with both static and dynamic interventions is that the hypothetical exposure value is completely determined by each observation's baseline characteristics rather than the observed exposure." (p. 5)

> "MTPs describe hypothetical interventions which depend on the observed value of treatment, possibly in addition to baseline characteristics." (p. 5)

> "Time-dependent confounders are variables which change over time, affect the likelihood of both future exposure and the outcome, and are affected by previous exposure." (p. 7)

## Open Questions
- This is **Part 1** (motivation). The promised later posts — covering the formal MTP/LMTP estimand, identification conditions, the estimation procedure, and worked `R` (`lmtp`) examples — are the natural next ingestion targets and would let a dedicated `method` / `estimand` page be written.
- The MTP estimand `E[Y(d)]` (outcome under a policy `d` that depends on the observed treatment) and its identification assumptions are not formally stated here; building those would require the Díaz et al. JASA paper rather than this tutorial.
- How LMTP's accommodation of time-dependent confounders relates to the established g-methods (g-formula, IP weighting, g-estimation; *What If* Part III) is asserted but not developed in Part 1.

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

<details>
<summary>Maintenance history</summary>

- **2026-07-04 — W5 internal-coherence audit (residential vs rural).** A whole-vault coherence pass flagged that § Methods calls the dynamic-intervention low-AQI location a "residential area" while § Results calls it a "rural area". Adjudicated against the source on **two independent surfaces**: (i) the live blog (khstats.com, WebFetch) — the main-text dynamic example says "residential area" (§ Methods quotes it verbatim) and the choropleth-map caption says "rural counties" (§ Results prose follows it); (ii) the source PDF's p. 1 "CAUSAL INTERVENTIONS" infographic (rendered from `raw/webpages/Hoffman - 2022 - An Illustrated Guide to Modified Treatment Policies, Part 1.pdf`) — its DYNAMIC row reads "everyone living in a **rural** area's AQI exposure to 20", which the § Results table transcribes as "rural" faithfully. So the source uses "rural" (infographic + map caption) and "residential" (main-text prose) for the same example; **all three wiki usages are faithful to their respective source loci**. This is a **faithful source-difference, not a wiki-voice contradiction** (per the internal-coherence audit axis) — **no term was changed**. Flag fully resolved, no residual. Audit-only; page stays `ai-verified` (ADR-0006 staleness-only-flag); a stale-reverify row was queued and resolved same-day. Cross-ref: `_meta/audit-reports/2026-07-04-w5-hoffman-residential-rural-coherence.md`.
- 2026-07-22 — Forward-ref link-hygiene edit (beyond-cosmetic, vault-apparatus only): the two `## Connections` "Forward-refs" bullets pointing to not-yet-built source pages (`src-williams-ser-lmtp`, `src-grf-generalized-random-forests`) were converted from live `[[…]]` wikilinks to backticked prose slugs, bringing this page into line with the vault's no-wikilink-until-exists convention and clearing the two lint check-5 hard-dead-link findings (the only genuine hard failures in the 2026-07-22 full sweep). No source-claim change; both papers remain un-ingested (grf is not cited by this post) and the slugs + descriptions are preserved verbatim as prose forward-refs. The analytic-bucket forward-refs on the following line (methods / concepts / positivity) are unchanged. Queued stale-reverify per the v2.4 edit-accountability rule; page stays cross-verified (staleness is flagged, not demoted).

</details>

