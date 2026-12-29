---
title: "STA 640 — Chapter 1: Background and potential outcome framework"
type: source
tags: [slides, STA640, fan-li, duke, potential-outcomes, SUTVA, ATE, ATT, confounding, unconfoundedness, propensity-score, ignorability]
created: 2026-06-24
last_updated: 2026-12-28
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-25
audited_by: opus-confirming-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-25
sources: [li2024sta640causalinference]
citation_key: li2024sta640causalinference
study_design: textbook-chapter
paradigm: Rubin
estimand: ATE
url: https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html
deck_chapter: "1"
deck_title: "Background and Potential Outcome Framework"
deck_pages: 42
deck_authored: 2024-01-12
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-25 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-28, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html)

# STA 640 — Chapter 1: Background and potential outcome framework

## TL;DR

The opening lecture of Fan Li's Duke **STA 640 (Causal Inference)** introduces the **potential outcome (Neyman-Rubin) framework** as the course's primary language. It frames causal analysis as **counterfactual prediction** distinct from association ("association does not imply causation"); isolates **confounding** (common cause) as the central obstacle, illustrated by Simpson's paradox (kidney stones), the smoking–lung-cancer debate, and the Cornfield inequality; defines potential outcomes $`Y_i(0), Y_i(1)`$ and the **fundamental problem of causal inference** (at most one potential outcome per unit is observed — a missing-data problem); lays out the estimand zoo (ITE, CATE, ATE, ATT, ATC; risk difference / ratio / odds ratio for binary outcomes); states **SUTVA**, the **assignment mechanism**, and **unconfoundedness / ignorability** (with the **propensity score**) as the key identifying machinery; and previews the course as (mostly) organized by the **classification of assignment mechanisms** (randomized → observational → natural / quasi-experiments). The class focuses on the potential outcome framework and draws DAGs only occasionally, for simple illustration.

## Background

This is Chapter 1 of STA 640, a graduate causal-inference course by Fan Li (Department of Statistical Science, Duke University). The deck sets the course's scope and philosophy before any methods. It opens with causality in ancient Greek philosophy (Democritus, Aristotle) and then narrows: "In this class we focus on measuring the effects of causes — a place where statistics, which is concerned with measurement, has most contributions to make" (slide 3).

The motivating argument (slides 3–5): the research questions that motivate most studies in statistics-based sciences are causal in nature, but standard statistical analysis infers *associations* among variables (supporting prediction), whereas causal analysis is "one step further: it is about counterfactual prediction, predict what would have happened to the same units/subjects had they were [sic] exposed to a different (counterfactual) condition" (slide 4). Making the leap from association to causation requires **causal assumptions** — structural and/or modeling. Causal inference is then framed as a three-part program (slide 5): (1) build a framework and define causal effects under general scenarios; (2) specify assumptions under which one can identify causation from association; (3) assess sensitivity to those assumptions and find ways to mitigate.

**Paradigm note:** the deck is explicitly potential-outcome-primary. Slide 16 names two frameworks — "[t]he potential outcome framework, also known as the counterfactual framework, or the Neyman-Rubin Causal Model (Neyman, 1923; Rubin, 1974; Imbens and Rubin, 2015; Hernan and Robins, 2020)" and "[t]he causal diagram framework (Pearl, 2009)" — observes that the two are mathematically connected (Richardson and Robins, 2013), and states: "This class focuses on the potential outcome framework, and will occasionally draw directed acyclic graphs (DAGs) for simple illustration." The notation, the assignment-mechanism machinery, ignorability, the propensity score, and SUTVA are all Rubin-paradigm; DAGs appear only as illustration. Hence `paradigm: Rubin`.

## Methods

For a teaching deck, this section captures the framework and notation (Fan Li's convention).

**Basic setup (slide 17).** Unit $`i`$ = the person/place/thing a treatment operates on at a particular time; a **target population**, i.e., a well-defined population of units whose outcomes are to be compared; **data** = a random sample of $`N`$ units. Treatment $`Z_i \in \{0,1\}`$ (binary for illustration), with generic level $`z`$. Each unit has a vector of $`p`$ covariates $`X_i = (X_{i1}, \dots, X_{ip})`$ and an observed outcome $`Y_i^{\text{obs}}`$ (later simply $`Y_i`$).

**Potential outcomes and causal effect (slide 18).** Each unit has two potential outcomes $`Y_i(0), Y_i(1)`$ — the values of its outcome (hypothetically) under control or treatment (this notation implicitly relies on SUTVA). A **causal effect** compares the potential outcomes under treatment and control for the same unit or a common set of units:
- **Individual causal effect (ITE):** $`Y_i(1) - Y_i(0)`$.
- **Average treatment effect (ATE):** $`\tau = \mathbb{E}[Y_i(1) - Y_i(0)]`$ — the ITE averaged over a target population.

**Estimands (slide 24)** — functions of potential outcomes:
- ITE: $`\tau_i = Y_i(1) - Y_i(0)`$.
- Conditional ATE (CATE): $`\tau(x) = \mathbb{E}[Y_i(1) - Y_i(0) \mid X = x]`$. (The deck flags: "ITE and CATE are different estimands, but often conflated in the literature.")
- ATE: $`\tau = \mathbb{E}[Y_i(1) - Y_i(0)] = \mathbb{E}_x[\tau(x)]`$.
- ATE for the treated (ATT): $`\tau = \mathbb{E}[Y_i(1) - Y_i(0) \mid Z_i = 1]`$.
- ATE for the controls (ATC): $`\tau = \mathbb{E}[Y_i(1) - Y_i(0) \mid Z_i = 0]`$.

(The slide reuses the symbol $`\tau`$ for ATE, ATT, and ATC without distinguishing subscripts.)

**Ratio estimands (slide 25).** ITE in ratio $`r_i = Y_i(1)/Y_i(0)`$; population ratio $`r = \mathbb{E}[Y_i(1)]/\mathbb{E}[Y_i(0)]`$; relative causal effect / lift $`l = \mathbb{E}[Y_i(1) - Y_i(0)]/\mathbb{E}[Y_i(0)]`$. The deck cautions that "ratio is not an average of individual causal effect unless the effect is homogeneous." Continuous outcomes are common in theoretical literature and social-science applications; binary outcomes are more common in medical and health studies.

**Binary-outcome estimands (slide 26).** With $`\mu_1 = \Pr(Y_i(1) = 1)`$ and $`\mu_0 = \Pr(Y_i(0) = 1)`$ (the "causal risks"), three causal estimands:
- Causal risk difference (equivalent to ATE): $`\tau_{RD} = \mu_1 - \mu_0`$.
- Causal risk ratio: $`\tau_{RR} = \mu_1 / \mu_0`$.
- Causal odds ratio: $`\tau_{OR} = \dfrac{\mu_1/(1-\mu_1)}{\mu_0/(1-\mu_0)}`$.

These differ from their **observed** counterparts. With $`m_1 = \Pr(Y^{\text{obs}} = 1 \mid Z = 1)`$ and $`m_0 = \Pr(Y^{\text{obs}} = 1 \mid Z = 0)`$: observed RD $`m_1 - m_0`$, observed RR $`m_1/m_0`$, observed OR $`\dfrac{m_1/(1-m_1)}{m_0/(1-m_0)}`$. Take-home question (slide 26): why are causal and observed estimands different?

**Estimand vs estimator (slide 28).** Estimand = the target quantity, a function of potential outcomes (usually a Greek letter); estimator = a function (statistic) of observed data (usually hatted). For the same estimand there can be multiple estimators; desirable properties are unbiasedness / consistency and efficiency (low variance). When there is confounding, the observed data in one treatment arm is biased for the corresponding potential outcomes: $`\mathbb{E}[Y(z)] \neq \mathbb{E}[Y \mid Z = z]`$.

**Two overarching methods + three modes of inference (slide 37).** Methods: **imputation** (impute the missing potential outcomes — model-based or matching-based) and **weighting** (weight the observed data, often by functions of the propensity score, to represent a target population). Modes: frequentist; Bayesian; Fisherian randomization (combining randomization tests with Bayesian methods, unique to randomized experiments).

## Identification

**SUTVA (Assumption 1; Rubin, 1980) (slide 21).** The Stable Unit Treatment Value Assumption has two parts: (1) **no interference**, and (2) **no different versions of a treatment** (also known as consistency; Cole and Frangakis, 2009). Under SUTVA each unit has only two potential outcomes $`Y_i(1), Y_i(0)`$, with $`Y_i = Y_i(1)`$ if $`Z_i = 1`$ and $`Y_i = Y_i(0)`$ if $`Z_i = 0`$; equivalently
```math
Y_i^{\text{obs}} \equiv Y_i = Z_i Y_i(1) + (1 - Z_i) Y_i(0) = Y_i(Z_i).
```
SUTVA connects the intervention we see ($`Z`$) with the causal intervention of interest ($`z`$). "Seems trivial, actually very strong assumptions."
- **Interference (slide 22):** the potential outcome $`Y_i(\cdot)`$ for an individual depends on what treatment others receive (vaccination, advertising, infectious diseases, social networks, agricultural experiments). Under interference, causal inference requires other assumptions (e.g., Rosenbaum, 2007; Hudgens and Halloran, 2008), a hot topic lately.
- **Multiple versions of treatment (slide 23):** an action $`z`$ may lack a single clear meaning because it has many versions (dose, surgeon, treatment history, standard of care).

**The fundamental problem of causal inference (Holland, 1986, JASA) (slide 19).** We can observe at most one of the potential outcomes for each unit; the other(s) are missing / counterfactual. So under the potential outcome framework, causal inference is essentially a **missing-data problem**, and identifying causal effects from observed data requires assumptions (structural and/or stochastic). Multiple units are necessary but, by themselves, do not solve the problem (slide 20).

**The assignment mechanism (Rubin, 1978) (slide 30).** The probabilistic rule that decides which unit gets which treatment, $`\Pr(Z_i = 1 \mid X_i, Y_i(0), Y_i(1))`$. "The key identifying assumptions in causal inference are on the assignment mechanism." (The perfect-doctor example, slides 29–30, shows why the simple difference-in-means fails — see §Results.)

**Unconfounded / ignorable assignment (slides 31–33).** An assignment is **unconfounded** if the mechanism does not depend on the potential outcomes (only on pre-treatment covariates):
```math
\Pr(Z_i = 1 \mid X_i, Y_i(0), Y_i(1)) = \Pr(Z_i = 1 \mid X_i), \quad\text{i.e.}\quad Z_i \perp\!\!\!\perp \{Y_i(0), Y_i(1)\} \mid X_i
```
(Phil Dawid's conditional-independence notation). $`\Pr(Z_i = 1 \mid X_i)`$ is the **propensity score** (Rosenbaum and Rubin, 1983). Unconfoundedness is often also called **ignorability**, mirroring the missing-data-mechanism terminology (Rubin, 1976); the "ignorability" meaning is clearest under Bayesian inference, where the assignment mechanism drops out of the data likelihood when estimating causal effects. The deck asks whether the assignment is unconfounded in three settings (slide 32): in randomized experiments — yes, and it is known and controlled by investigators; in the perfect-doctor example — no, because it depends on both $`Y(1)`$ and $`Y(0)`$; in the smoking / lung-cancer study (as in most observational studies) — unknown and uncontrolled, so one must make often-strong assumptions about the mechanism.

**Why unconfoundedness matters (slide 34).** It bridges potential outcomes $`Y(z)`$ and observed outcomes $`Y(Z)`$, identifying the former (counterfactual) from the latter (factual):
```math
\Pr(Y_i(z) \mid X_i) = \Pr(Y_i(z) \mid X_i, Z_i) = \Pr(Y_i(z) \mid X_i, Z_i = z) = \Pr(Y_i^{\text{obs}} \mid X_i, Z_i = z).
```
So the distribution of the counterfactual $`Y_i(z)`$ is identified by the factual outcomes observed in treatment arm $`Z = z`$. The deck flags that this proof implicitly relies on a second key, often-overlooked assumption: **overlap** (details later in the course).

**Three integral components of the PO framework (Rubin, 1978) (slide 35).** (1) Potential outcomes corresponding to the levels of a treatment or manipulation — "no causation without manipulation": a "cause" must be (hypothetically) manipulable, so gender, time, and age are not well-defined causes under the framework; (2) assignment mechanisms; (3) a (Bayesian) model for the science (the potential outcomes and covariates). The framework is rooted in Fisher's (1918, 1925) and Neyman's (1923) work on randomized experiments, extended by Rubin (1974, 1978) and others to nonrandomized studies.

**Course organization by assignment mechanism (slides 36, 38).** The material is (mostly) organized by the classification of assignment mechanisms: **randomized experiments** (mechanism known, controlled, and random — stronger than unconfounded); **observational studies** (mechanism unknown and uncontrolled, but often assumed unconfounded conditional on observed covariates or unobserved quantities — cross-sectional, longitudinal / sequentially ignorable, and panel data, the last often under different assumptions than unconfoundedness); **natural / quasi-experiments** (usually involving some unconfoundedness assumption — instrumental variables, principal stratification [latent ignorable], regression discontinuity [local randomized]). A broad parallel with missing-data mechanisms (Ding and Li, 2018): completely randomized ↔ missing completely at random (MCAR); observational with unmeasured confounding ↔ missing not at random (MNAR); ignorable assignment ↔ missing at random (MAR).

## Results

The deck has no original empirical results; it uses illustrative examples (numbers transcribed verbatim).

**Three types of bias (slide 7; Hernán and Robins, 2020):** confounding bias, selection (sample) bias, and measurement bias — all with strong connections to missing data. The course mostly addresses confounding bias and, if time allows, selection bias; both are germane to observational studies but also arise in randomized trials.

**Confounding (slide 8).** Confounding (or common cause) is the main complication between association and causation, shown with two DAGs: (i) a causal relationship $`A \to B`$; (ii) confounding by a common cause, $`C \to A`$ and $`C \to B`$. Everyday examples (slide 9): ice-cream consumption and number of people who drown (confounder: temperature); and "no smell" complaints about Yankee Candle in Amazon reviews vs. time (a COVID-19-era example).

**Simpson's paradox — kidney-stone treatment (slide 11; Charig et al., BMJ, 1986).** An extreme example of confounding, in which the confounder reverses the sign of the treatment–outcome correlation. Success rates of two treatments for kidney stones — Treatment A (open surgery) vs. Treatment B (small puncture):

| Stone size | Treatment A | Treatment B |
|---|---|---|
| Small stones | 93% (81/87) | 87% (234/270) |
| Large stones | 73% (192/263) | 69% (55/80) |
| Both | 78% (273/350) | 83% (289/350) |

Treatment A has the higher success rate within **both** subgroups, yet Treatment B has the higher rate **overall** — the confounder is the severity (size) of the case. (Slide 12: Simpson's paradox, a.k.a. the Yule-Simpson effect — K. Pearson et al., 1899; Yule, 1903; Simpson, 1951 — is mathematically about conditioning, a special case of the ecological fallacy, and "may or may not be due to confounding"; another well-known instance is the Berkeley graduate-admissions gender-bias example, Bickel et al., *Science*.)

**Smoking and lung cancer (slides 13–15).** The historical motivating example. Doll and Hill (1950, BMJ) ran a case-control study of lung cancer; the smoking–cancer risk ratio (≈ odds ratio) is roughly 9 even after adjusting for observed covariates:
```math
\text{RR}^{\text{obs}}_{ZY} = \frac{\Pr(Y = 1 \mid Z = 1)}{\Pr(Y = 1 \mid Z = 0)} \approx 9.
```
Does smoking cause lung cancer? Fisher (1957, BMJ) argued for a "common cause" (Reichenbach, 1956): cigarette-smoking and lung cancer, though not mutually causative, are both influenced by a common cause — in this case the individual genotype (association does not imply causation). **Cornfield inequality (Cornfield et al., 1959, JNCI):** assuming Fisher is right, the smoking–gene association must satisfy
```math
\text{RR}_{ZU} \geq \text{RR}_{ZY} \approx 9,
```
where $`U`$ is the genetic factor (a common cause of smoking $`Z`$ and lung cancer $`Y`$). Such a genetic confounder is too strong to be realistic, so, the deck concludes, the association must be due to causation. The deck notes this example is revisited later (under sensitivity analysis).

**Perfect doctor (slide 29).** A doctor assigns treatment using knowledge of *both* potential outcomes. Potential outcomes and the resulting observed data for 8 units (under each unit, only the potential outcome matching its $`Z`$ is observed):

| $`Y(0)`$ | $`Y(1)`$ | $`Z`$ | $`Y^{\text{obs}}`$ |
|---:|---:|:---:|---:|
| 13 | 14 | 1 | 14 |
| 6 | 0 | 0 | 6 |
| 4 | 1 | 0 | 4 |
| 5 | 2 | 0 | 5 |
| 6 | 3 | 0 | 6 |
| 6 | 1 | 0 | 6 |
| 8 | 10 | 1 | 10 |
| 8 | 9 | 1 | 9 |

**True averages:** $`\overline{Y(0)} = 7`$, $`\overline{Y(1)} = 5`$ (so the true average effect is $`5 - 7 = -2`$: on average the treatment is harmful). **Observed averages:** $`\overline{Y^{\text{obs}}} = 5.4`$ among the controls ($`Z = 0`$) and $`11`$ among the treated ($`Z = 1`$), a naive difference of $`11 - 5.4 = +5.6`$ — the *opposite* sign. The simple difference-in-means is invalid because the assignment mechanism depends on both $`Y(0)`$ and $`Y(1)`$ (slide 30).

## Figures

> The pictures from the slides and labs of this lecture course are not shown in this public edition, because they are teaching material of the course and carry no open licence that we found. The captions are kept, and the originals can be seen through the [course page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html).

This lecture deck's figures are pedagogically illustrative rather than original data figures: the two confounding DAGs (slide 8: $`A \to B`$; and $`C \to A`$, $`C \to B`$), a COVID-19 example screenshot (slide 10), portraits of Sir Austin Bradford Hill (slide 13) and Sir Ronald Aylmer Fisher (slide 14), and the Cornfield common-cause DAG (slide 15: $`U \to Z`$, $`U \to Y`$). The pedagogically essential numeric tables (Simpson's kidney-stone, slide 11; perfect doctor, slide 29) are transcribed verbatim under §Results, and the small illustrative DAG structures are reproduced inline. Slides 9 and 12 also carry figures.

### Slide 8
*STA 640, Chapter 1, slide 8. Slide title: "Confounding".* (figure not shown)

### Slide 9
*STA 640, Chapter 1, slide 9. Slide title: "Examples of Confounding". The slide gives no source.* (figure not shown)

### Slide 12
*STA 640, Chapter 1, slide 12. Slide title: "Simpson's paradox or Yule-Simpson effect".* (figure not shown)

### Slide 15
*STA 640, Chapter 1, slide 15. Slide title: "Cornfield Inequality for Smoking and Lung Cancer".* (figure not shown)

## Limitations

As an introductory deck, scope limits are intrinsic and partly explicit:

- **Binary-treatment focus** — "for illustration we will mostly focus on binary treatments" (slide 6); non-binary treatments are deferred to later chapters in the course (see §Connections for the batch decks that develop them — slide 6 itself names no chapter).
- **Identification rests on unverifiable assumptions** — in most observational studies the assignment mechanism is usually "unknown and uncontrolled," requiring "often strong" assumptions (slide 32); unconfoundedness itself is generally untestable.
- **Overlap deferred** — the identification proof (slide 34) names overlap as a second key assumption ("more details later").
- **SUTVA is strong** — "[s]eems trivial, actually very strong assumptions"; both interference and multiple versions of treatment break the two-potential-outcome setup (slides 21–23).
- **No causation without manipulation** — gender, time, and age are excluded as well-defined causes under the PO framework (slide 35); a known restriction of the Rubin paradigm.
- **Methods previewed, not developed** — propensity-score weighting, IV, principal stratification, regression discontinuity, sensitivity analysis, and longitudinal / Bayesian methods are introduced only in outline (slides 5, 36–37) and developed in later chapters.

## Connections

Companion vault pages already present (the deck's concepts map onto the *What If* chapters and the method / assumption pages):

- [src-hernan-2020-what-if-ch1-a-definition-of-causal-effect](src-hernan-2020-what-if-ch1-a-definition-of-causal-effect.md) — the same potential-outcome foundations (counterfactual outcome, average causal effect); STA 640 writes $`Y_i(z)`$ where *What If* writes $`Y^a`$.
- [src-hernan-2020-what-if-ch3-observational-studies](src-hernan-2020-what-if-ch3-observational-studies.md) — the observational-study identifiability conditions; STA 640's "unconfounded / ignorable assignment" is the Rubin-paradigm counterpart of *What If*'s conditional exchangeability.
- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) — confounding as the central obstacle (common-cause DAGs; Simpson's paradox).
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) — the "selection (sample) bias" among the deck's three bias types (slide 7).
- [src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores](src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores.md) — the propensity score introduced here, $`\Pr(Z_i = 1 \mid X_i)`$ (Rosenbaum and Rubin, 1983).
- [consistency](../assumptions/consistency.md) — SUTVA's "no different versions of a treatment" component (a.k.a. consistency; Cole and Frangakis, 2009, is cited on slide 21).
- [ip-weighting](../methods/ip-weighting.md) — the "weighting" overarching method (slide 37), weighting observed data, often by functions of the propensity score.
- [vague-intervention](../pitfalls/vague-intervention.md) — "no causation without manipulation" and the multiple-versions-of-treatment problem (slides 23, 35).
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) — STA 640's unconfoundedness / ignorability is the Rubin-side formulation of the conditional-exchangeability assumption.

Forward-references in prose:

- Later STA 640 decks in this batch develop the methods this deck previews — Chapter 2 (randomized experiments; Fisher / Neyman), Chapter 3.1–3.6 (observational studies: outcome regression, propensity score, stratification / matching, PS weighting, doubly robust, non-binary treatment), Chapter 5 (sensitivity analysis — revisits the Cornfield example), Chapter 6.1–6.2 (instrumental variables; principal stratification), Chapter 7 (regression discontinuity), and Chapter 9 (longitudinal / time-varying treatments).
- The estimand zoo (ITE / CATE / ATE / ATT / ATC; causal risk difference / ratio / odds ratio) should seed future `wiki/estimands/` pages.

## Common confusions

Per CLAUDE.md § Disambiguation Dictionary (Tier 1 Q4):

- **ATE vs ATT** — the deck defines both (slide 24): ATE $`= \mathbb{E}[Y(1) - Y(0)]`$ over the whole population; ATT $`= \mathbb{E}[Y(1) - Y(0) \mid Z = 1]`$ over the treated only (ATC over the controls). Distinct estimands: effect homogeneity (a constant individual effect, $`\tau_i \equiv c`$) is *sufficient* for all three to coincide — each is an average of the individual effect, and averaging a constant returns that constant, immediate from the slide-24 definitions. It is not *necessary*, however: the precise, weaker coincidence condition is developed in [ate-vs-att-vs-ato](../comparisons/ate-vs-att-vs-ato.md).
- **Estimand vs estimator vs estimate** — slide 28 explicitly contrasts the estimand (target quantity, a function of potential outcomes) with the estimator (a statistic of observed data); for one estimand there can be multiple estimators.
- **Confounding vs selection bias** — slide 7's three bias types place confounding and selection (sample) bias as distinct mechanisms (the course mostly addresses confounding).
- **Conditional vs marginal effect measure** — CATE $`\tau(x) = \mathbb{E}[Y(1) - Y(0) \mid X = x]`$ vs. ATE $`\tau = \mathbb{E}_x[\tau(x)]`$ (slide 24).
- **Identification vs estimation** — slides 28 and 34 separate identifying the counterfactual distribution (a property given the assumptions) from estimating it from data.

Deck-internal confusions worth flagging:

- **ITE vs CATE** — "different estimands, but often conflated in the literature" (slide 24, verbatim).
- **Unconfoundedness = ignorability** — the deck notes that unconfoundedness is often also called ignorability (slide 33), with ignorability echoing the missing-data-mechanism terminology (Rubin, 1976).
- **Causal vs observed estimands** — slide 26's take-home question asks why the causal RD / RR / OR (functions of $`\mu_1, \mu_0`$) are different from the observed RD / RR / OR (functions of $`m_1, m_0`$).
- **Simpson's paradox vs confounding** — slide 12: Simpson's paradox is mathematically about conditioning and "may or may not be due to confounding"; it is a special case of the ecological fallacy, not a synonym for confounding.

## Quotes

> "In this class we focus on measuring the effects of causes — a place where statistics, which is concerned with measurement, has most contributions to make." (slide 3)

> "Causal analysis is one step further: it is about counterfactual prediction, predict what would have happened to the same units/subjects had they were [sic] exposed to a different (counterfactual) condition." (slide 4)

> "This class focuses on the potential outcome framework, and will occasionally draw directed acyclic graphs (DAGs) for simple illustration." (slide 16)

> Rubin, on the "causes of effects" (Li and Mealli, "A Conversation with Donald B. Rubin," *Statistical Science*, 2014, p. 446; quoted on slide 40): "You can't talk sensibly about the cause of an event; you can talk about 'but for that cause (and there can be many `but for's), what would have happened?' All these questions can be addressed hypothetically. But the cause? The notion is meaningless to me."

## Open Questions

- **Notation consistency across the batch** — this deck reuses the symbol $`\tau`$ for ATE, ATT, and ATC without subscripts (slide 24). Track whether later STA 640 decks adopt consistent subscripts (e.g., $`\tau_{\text{ATT}}`$) so the wiki notation stays unambiguous across pages.
- **Where overlap is formalized** — overlap is named but deferred (slide 34). Which later chapter formalizes it (likely Chapter 3.2 propensity score or 3.4 PS weighting)? Cross-check at those ingests.
- **Deck-internal citation-year discrepancies (faithfully preserved, not corrected)** — two examples cite a year in the slide body that differs from the deck's own reference list: the smoking example is attributed to "Doll and Hill (1950, BMJ)" in the body (the 1950 case-control lung-cancer study), while the reference list gives Doll and Hill (1954) (the doctors-cohort mortality study) — two distinct real papers; and the Berkeley admissions example prints "Bickel et al., *Science*, 1976" in the body while the reference list gives Bickel et al. (1975). Separately, slide 22 misspells the interference author's surname as "Hollaran"; this page uses the correct published spelling "Halloran" (M. E. Halloran) — an unambiguous same-author typo correction (unlike the year discrepancies above, which may point to genuinely distinct papers). Recorded for the cross-verify gate; resolve only if the source itself is judged erroneous (do not silently "fix").
- **Figure handling for the slide batch** — whether to run Docling figure extraction (decorative portraits / illustrative DAGs) or skip it for slide decks is unresolved; raised at the ingest checkpoint.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- **2026-07-08** — `## Common confusions` "ATE vs ATT" bullet: sharpened the coincidence gloss from "coincide **only** under effect homogeneity" (a necessity overclaim) to assert only the slide-24-grounded **sufficient** direction — a constant individual effect ($`\tau_i \equiv c`$) makes ATE/ATT/ATC coincide, elementary from the estimand definitions and needing no propensity-score machinery — explicitly marked *not necessary*, with a cross-reference to [ate-vs-att-vs-ato](../comparisons/ate-vs-att-vs-ato.md) for the precise weaker condition ($`E[\tau(X)\mid e(X)]`$ constant, a Chapter-3.4 result kept off this Chapter-1 page). Closes the latent inter-page precision note surfaced (out of scope) during the page-6 (`ate-vs-att-vs-ato`) cross-verify. Beyond-cosmetic content edit on a `cross-verified` page → queued stale-reverify and resolved same-day: Gate 1 cold-Opus-4.8 confirming audit (confirmed, 0 findings; read the deck slides 24–25 directly) + Gate 2 codex(`gpt-5.5`) cross-model source-fidelity gate (CLEAN, 0 MISMATCH; the 3 NOT-IN-SOURCE — the sufficiency logical-consequence, its negation, and the cross-reference — all adjudicated benign per the [ate-vs-att-vs-ato](../comparisons/ate-vs-att-vs-ato.md) downstream-sharpening pattern). Page stays `cross-verified` per 'staleness is flagged, not demoted'. Report `_meta/audit-reports/2026-07-08-li-2024-sta640-ch01-gloss-sharpen-stale-r1.md`.

</details>
