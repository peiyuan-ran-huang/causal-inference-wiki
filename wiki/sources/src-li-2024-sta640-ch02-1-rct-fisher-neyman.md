---
title: "STA 640 — Chapter 2.1: Randomized experiments — Fisher's and Neyman's modes of inference"
type: source
tags: [slides, STA640, fan-li, duke, RCT, randomization-inference, sharp-null, fisher, neyman, ATE, PATE, variance-estimation]
created: 2026-06-25
last_updated: 2026-12-26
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
deck_chapter: "2.1"
deck_title: "Randomized Experiments: Fisher's and Neyman's Mode of Inference"
deck_pages: 28
deck_authored: 2024-01-16
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-25 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-26, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html)

# STA 640 — Chapter 2.1: Randomized experiments — Fisher's and Neyman's modes of inference

## TL;DR

This deck treats the simplest assignment mechanism — **randomized experiments** — where the assignment rule is *known and controlled* by the investigator, so unconfoundedness holds **by design** and causal effects are nonparametrically identified ($`\Pr(Y_i(z)) = \Pr(Y_i \mid Z_i = z)`$). It lays out a **taxonomy of randomized designs** (Bernoulli, completely randomized, stratified / block, paired, cluster), then develops the two classical modes of inference. **Fisher's randomization (permutation) test** asks whether a **sharp null** (e.g., $`H_0: Y_i(1) = Y_i(0)`$ for *every* unit) is consistent with the data, using the assignment mechanism as the *only* source of randomness; it is *exact* (no asymptotics), works for any test statistic, and is illustrated on the GAIN job-training example (observed difference-in-means $`325.6`$; exact $`p = 8/20 = 0.40`$). **Neyman's repeated-sampling approach** instead targets the **average treatment effect**, proposing the **difference-in-means** $`\hat{\tau}^{\text{unadj}} = \bar{Y}_1 - \bar{Y}_0`$ as an unbiased estimator of the population ATE (PATE), deriving its sampling variance $`\mathbb{V}[\hat{\tau}^{\text{unadj}}] = S_0^2/N_0 + S_1^2/N_1 - S_{01}^2/\tilde{N}`$, and noting that the cross-term $`S_{01}^2`$ (which involves both potential outcomes at once) is **not estimable**, so Neyman drops it — yielding the **Neyman variance** $`S_0^2/N_0 + S_1^2/N_1`$, which is right for a sample from an infinitely large super-population and too large for a finite one unless the effect is constant, and a normal-approximation confidence interval.

## Background

This is Chapter 2.1 of STA 640 (Fan Li, Department of Statistical Science, Duke University). Chapter 1 introduced the potential-outcome framework and organized the whole course by the **classification of assignment mechanisms**; Chapter 2 takes the *simplest* such mechanism — **randomization**. The slides print no authoring date and no course URL, so the `deck_authored` and `url` values in the frontmatter are not verified against the deck. What this page says of other chapters and decks of the course is a cross-reference of the vault; the deck names none of them.

**Role of randomization (slides 2–3).** In randomized experiments the assignment mechanism is *known and controlled by investigators*. Randomization balances **observed** covariates, **unobserved** covariates, and the **potential outcomes** themselves — i.e., it guarantees **ignorability / unconfoundedness** (Rubin, 1978), $`Z \perp\!\!\!\perp (Y(0), Y(1))`$. (Terminology note from slide 2: *covariates*, *pretreatment variables*, and *baseline characteristics* are used interchangeably in the literature, all referring to variables measured before treatment.) Consequently unconfoundedness holds **by design, without conditioning on covariates**, causal effects are **nonparametrically identified**, and — within the potential-outcome framework, under its assumptions — *association does imply causation*:
```math
\Pr(Y_i(z)) = \Pr(Y_i \mid Z_i = z), \quad z = 0, 1; \qquad \text{ATE} \equiv \mathbb{E}[Y_i(1) - Y_i(0)] = \mathbb{E}[Y_i \mid Z_i = 1] - \mathbb{E}[Y_i \mid Z_i = 0].
```
Randomization also ensures **model-free validity** for model-based statistics (developed later, in Chapter 2.2).

## Methods

For a teaching deck, this section captures the framework, the design taxonomy, and the two inferential procedures (Fan Li's notation).

**Notation.** Bold font denotes the vector over all units: $`\mathbf{Z} = \{Z_1, \dots, Z_N\}`$, $`\mathbf{Y}(0) = \{Y_1(0), \dots, Y_N(0)\}`$, etc. $`N`$ is the total number of units, with $`N_1`$ treated and $`N_0`$ control ($`N = N_0 + N_1`$).

**Taxonomy of randomized experiments (slides 4–7).**
1. **Bernoulli trials** — for each unit, independently flip a fair coin: $`\Pr(\mathbf{Z} \mid \mathbf{X}, \mathbf{Y}(0), \mathbf{Y}(1)) = (1/2)^N`$, with $`\Pr(Z_i = 1 \mid \cdot) = 1/2`$; the number of possible assignments is $`2^N`$.
2. **Completely randomized experiment** — exactly $`N_1`$ of the $`N`$ units are randomly chosen for treatment ($`N_0 = N - N_1`$): the slide gives the assignment mechanism (for $`\sum_i Z_i = N_1`$, else $`0`$) as follows, with its first binomial corrected here from the printed $`\binom{N_1}{N}`$: $`\binom{N}{N_1}^{-1}\left(\frac{N_1}{N}\right)^{N_1}\left(\frac{N_0}{N}\right)^{N_0}`$, with $`\Pr(Z_i = 1 \mid \cdot) = N_1/N`$; most often $`N_1 = N/2`$. The number of possible assignments is $`\binom{N}{N_1}`$. (See §Open Questions: the slide's expanded form differs from the standard completely-randomized probability $`\binom{N}{N_1}^{-1}`$.)
3. **Stratified (block) randomized experiment** — first partition units into blocks/strata that are similar (e.g., on covariates), then run a completely randomized trial *within* each block (assignments independent across blocks). *"Block what you can; randomize what you cannot"* — George Box.
4. **Paired randomized experiment** — a special case of stratified with exactly 2 units per block; total number of possible assignments $`2^{N/2}`$.
5. **Cluster randomized experiment** — treatment assigned at the cluster level (all units in a cluster get the same treatment; needs additional notation, developed later).

**Fisher's randomization inference (slides 8–10, 16–18).** The fundamental idea: inference based *solely* on the assignment mechanism. The potential outcomes $`\mathbf{Y}(0), \mathbf{Y}(1)`$ are treated as **fixed**; the only randomness comes from the assignment $`\mathbf{Z}`$. R. A. Fisher (1925, 1935) was the first to grasp the importance of randomization for credibly assessing causal effects, and was intent on testing **sharp null hypotheses**.
- A **sharp null hypothesis** is specified with enough precision to **fill in every unit's missing potential outcome** — e.g., $`H_0: Y_i(1) = Y_i(0)`$ for all $`i`$ (no effect for *anyone*). A **test statistic** $`T = t(\mathbf{Y}(1), \mathbf{Y}(0), \mathbf{Z})`$ is a function of the data used to gauge consistency with the null.
- **Three steps:** (1) specify the null; (2) choose the statistic; (3) measure extremeness via the **p-value under the randomization distribution**.
- **Key definitions (slide 16):** the **randomization distribution** is all possible values of the test statistic and their probabilities under the assignment mechanism *assuming the null is true*; the **p-value** is the probability (under the null) of a statistic as extreme or more extreme than observed; a **Fisher interval** is the set of values of the causal quantity whose implied test statistics have p-values inside a researcher-set range — usually read as a set of plausible values of the average causal effect.
- **Choice of statistic (slide 17):** the difference-in-means (labelled "$`t`$ statistic" on the slide) $`T = \frac{1}{n_1}\sum_{i=1}^n Z_i Y_i - \frac{1}{n_0}\sum_{i=1}^n (1 - Z_i) Y_i`$; the **Wilcoxon** statistic on the ranks $`R_i`$ of the $`Y_i`$, $`W = \frac{1}{n_1}\sum_i Z_i R_i - \frac{1}{n_0}\sum_i (1 - Z_i) R_i`$; with a **binary outcome** the test is equivalent to **Fisher's exact test**.
- **Covariate adjustment within the test (slide 18):** if there is chance imbalance in baseline covariates, regress (OLS or otherwise) the $`Y_i`$ on the pretreatment covariates and use the **residuals** in place of $`Y_i`$ (or the ranks of the residuals). Under the sharp null $`Y_i(1) = Y_i(0)`$ for all $`i`$, the covariate and outcome values are all fixed, so the **validity of the randomization test does not rely on the linear-model assumption** (Rosenbaum, 2002, *Statistical Science*).

**Neyman's repeated-sampling approach (slides 20–27).** Rather than test a sharp null, Neyman targets **estimation of the ATE**, in the classic frequentist view: (1) find an *unbiased estimator* of the ATE; (2) obtain its variance and interval estimates by deriving the estimator's distribution under repeated sampling (over the randomization distribution of $`\mathbf{Z}`$).
- **Estimand (slides 21–23).** The ATE — and in a randomized experiment the ATE equals the ATT and the ATC. Two versions: the **Population ATE**, $`\text{PATE} \equiv \mathbb{E}[Y_i(1) - Y_i(0)]`$ (the sample is a simple random sample of size $`N = N_0 + N_1`$ from a much larger super-population), and the **Sample ATE**, $`\text{SATE} = \frac{1}{N}\sum_{i=1}^N \{Y_i(1) - Y_i(0)\} = \bar{Y}(1) - \bar{Y}(0)`$ (the effect *within the study sample*). SATE is often of interest in trials but rarely in observational studies; the theoretical difference between PATE and SATE (Imbens and Rubin, 2015, Ch. 6) matters little in practice, and the deck henceforth focuses on PATE (called simply "ATE").
- **Unbiased estimator (slide 24).** The **difference-in-means** ("unadjusted estimator")

```math
\hat{\tau}^{\text{unadj}} = \sum_{i=1}^N \frac{Z_i Y_i}{N_1} - \sum_{i=1}^N \frac{(1 - Z_i) Y_i}{N_0} = \bar{Y}_1 - \bar{Y}_0, \qquad \mathbb{E}[\hat{\tau}^{\text{unadj}} \mid \mathbf{Y}(0), \mathbf{Y}(1)] = \tau^{\text{PATE}},
```

unbiased over all randomization assignments $`\mathbf{Z}`$ and sampling (the equation stands as slide 24 prints it, conditional on the potential outcomes).
- **Variance (slide 25).** $`\displaystyle \mathbb{V}[\hat{\tau}^{\text{unadj}}] = \frac{S_0^2}{N_0} + \frac{S_1^2}{N_1} - \frac{S_{01}^2}{\tilde{N}}`$, where $`\tilde{N}`$ is the super-population size,

```math
S_z^2 = \frac{1}{N-1}\sum_{i=1}^N (Y_i(z) - \bar{Y}(z))^2,\ z = 0,1; \qquad S_{01}^2 = \frac{1}{N-1}\sum_{i=1}^N (Y_i(1) - Y_i(0) - (\bar{Y}(1) - \bar{Y}(0)))^2.
```

This variance estimator is unbiased when $`\tilde{N}`$ is infinitely large.
- **Sample estimator of the variance (slide 26).** Because both $`Y_i(1)`$ and $`Y_i(0)`$ are never seen together, the cross-term $`S_{01}^2`$ is **not estimable** from data. As Neyman suggested, one usually *ignores* it: $`\mathbb{V}^{\text{Neyman}} = S_0^2/N_0 + S_1^2/N_1`$, with an unbiased estimator obtained by replacing $`S_z`$ by its sample version $`\hat{\mathbb{V}}^{\text{Neyman}} = s_0^2/N_0 + s_1^2/N_1`$, where $`s_z^2 = \frac{1}{N_z - 1}\sum_{i: Z_i = z} (Y_i - \bar{Y}_z)^2`$, $`z = 0,1`$ (the slide prints the sum over $`i: Z_i = 1`$). Dropping the non-negative $`S_{01}^2`$ term makes the Neyman variance **conservative** for the study sample itself or a finite population (it over-estimates the true sampling variance unless the treatment effect is constant); if the units are drawn from an infinitely large super-population, nothing is lost and the estimator is unbiased (slide 25). The word "conservative" is this page's, not the deck's.
- **Confidence interval (slide 27).** Usually based on a normal approximation to the randomization (and sampling) distribution of $`\hat{\tau}^{\text{unadj}}/\sqrt{\mathbb{V}^{\text{Neyman}}}`$ (the slide prints the ratio without the square root): $`\text{CI}^{1-\alpha}(\hat{\tau}) = \left(\hat{\tau}^{\text{unadj}} - z_{1-\alpha/2}\sqrt{\hat{\mathbb{V}}},\ \hat{\tau}^{\text{unadj}} + z_{1-\alpha/2}\sqrt{\hat{\mathbb{V}}}\right)`$, improvable with a $`t`$-distribution.

## Identification

In a randomized experiment, unconfoundedness holds **by design**, not by assumption. Because the investigator controls the assignment rule, the mechanism does not depend on the potential outcomes, so **unconfoundedness / ignorability holds without conditioning on covariates** (slide 3). This makes $`\Pr(Y_i(z)) = \Pr(Y_i \mid Z_i = z)`$ hold nonparametrically (slide 3), so the ATE is identified by the simple contrast of observed means $`\mathbb{E}[Y_i \mid Z_i = 1] - \mathbb{E}[Y_i \mid Z_i = 0]`$. This is the privileged position of randomized experiments over studies where the mechanism is *unknown* and unconfoundedness must be *assumed*. SUTVA (Chapter 1) is still required for the potential-outcome notation to be well defined; what randomization buys is the assignment-mechanism half of identification.

## Results

The deck has no original empirical results; it develops one worked example for Fisher's test, with the numbers transcribed from the rendered slides, except where a recalculation is named.

**Fisher's exact test — GAIN job-training example (slides 11–15; Imbens and Rubin, 2009).** A small subset of a randomized job-training experiment (the Greater Avenues to INdependence, "GAIN", programs); the outcome is *earnings in the first year post-randomization*. For each unit only the potential outcome matching its actual treatment is observed:

| Individual | $`Y_i(0)`$ | $`Y_i(1)`$ | Treatment $`Z_i`$ | Observed $`Y_i`$ |
|---:|:---:|:---:|:---:|---:|
| 1 | 66 | ? | 0 | 66 |
| 2 | 0 | ? | 0 | 0 |
| 3 | 0 | ? | 0 | 0 |
| 4 | ? | 0 | 1 | 0 |
| 5 | ? | 607 | 1 | 607 |
| 6 | ? | 436 | 1 | 436 |

Test the **sharp null** $`H_0: Y_i(0) = Y_i(1)`$ for all $`i = 1, \dots, 6`$; under it, each unit's *unobserved* potential outcome equals its *observed* outcome (the bracketed imputations on slide 12). With three treated and three control units, the difference-in-means test statistic is
```math
T = t(\mathbf{Z}, \mathbf{Y}^{\text{obs}}) = \tfrac{1}{3}\sum_{i=1}^6 Z_i Y_i^{\text{obs}} - \tfrac{1}{3}\sum_{i=1}^6 (1 - Z_i) Y_i^{\text{obs}}.
```
For the observed assignment $`(0,0,0,1,1,1)`$ the value is $`T^{\text{obs}} = \tfrac{1}{3}(0 + 607 + 436) - \tfrac{1}{3}(66 + 0 + 0) = 347.\overline{6} - 22 = 325.\overline{6}`$, printed on the slides as $`\mathbf{325.6}`$. Under the null, $`T`$ is computed for each of the $`\binom{6}{3} = 20`$ assignment vectors (slide 14), which count equally in the p-value of slide 15; the enumerated values are $`\{325.6, 325.6, -79.0, 35.0, 325.6, -79.0, 35.0, -79.0, 35.0, 369.6, 369.6, -35.0, 79.0, -35.0, 79.0, 325.6, -35.0, 79.0, 325.6, 325.6\}`$. Eight of the twenty have $`|T| \geq |T^{\text{obs}}| = 325.6`$ (six values of $`325.6`$ and two of $`369.6`$), so the **exact two-sided p-value is $`\Pr(|T| \geq |T^{\text{obs}}|) = 8/20 = 0.40`$** (slide 15, which asks for values as large in absolute value but prints the formula without the absolute-value signs). The deck adds that here a one-sided and a two-sided test agree, though usually they differ. That holds only for the levels as printed: by the formula, four of them (for $`(0,1,1,1,0,0)`$, $`(1,0,1,1,0,0)`$, $`(1,1,0,1,0,0)`$ and $`(1,1,1,0,0,0)`$) are negative, so the one-sided p-value is $`4/20 = 0.20`$, while the two-sided one stays $`0.40`$ (*wiki-side recalculation*). At $`p = 0.40`$ the observed difference is well within what chance alone could produce under the null of no program effect.

## Figures

This deck is text- and table-based: its pedagogically essential content — the GAIN potential-outcome table (slide 11), the under-$`H_0`$ imputation table (slide 12), and the 20-assignment enumeration with test-statistic levels (slide 14) — is given under §Results (the first table in full, the second as its imputation rule, the third as its list of levels), and the estimator and variance formulae under §Methods. There are no original data figures. Per the per-deck figure policy (Convention 11; default skip for slide decks), no bitmap figures are curated for this deck.

## Limitations

The deck lists pros and cons of the randomization test (slide 19).

- **Pros and cons of the randomization test (slide 19).** *Pros:* exact (no asymptotics needed); works for *any* test statistic (any function of the data, including fitted parameters of any model); handles heavy-tailed data. *Cons:* the **sharp null is restrictive** ("dull"); it was extended to a less restrictive constant-effect null $`H_0: Y_i(1) = Y_i(0) + \tau`$ by Ding et al. (2016), but that is still restrictive; the test is **computationally intensive** in large experiments; it is often **less powerful** than the methods introduced later; it gives **no guidance on choosing the test statistic**; and a **confidence interval is hard to obtain unless the causal effect is constant**.
- **Neyman's conservative variance.** The Neyman variance drops the unidentifiable cross-term $`S_{01}^2`$, because the two potential outcomes are never seen together (slide 26); so for a finite population it is *conservative* except under a constant treatment effect (this page's reading of the formula on slide 25). For a sample from an infinitely large super-population the estimator is unbiased (slide 25).
- **PATE vs SATE subtlety.** The estimand split (population vs sample ATE) carries a genuine theoretical difference (Imbens and Rubin, 2015, Ch. 6) that the deck describes as making "little difference in practice"; it focuses mostly on PATE.
- **Scope.** This deck assumes a *known* assignment mechanism (randomization). The harder problem of an *unknown* mechanism — observational studies, where unconfoundedness must be assumed and defended — is the subject of Chapter 3 onward.

## Connections

Companion vault pages already present:

- [src-li-2024-sta640-ch01-introduction](src-li-2024-sta640-ch01-introduction.md) — the prior deck: this chapter operationalizes Chapter 1's "randomized experiments" branch of the assignment-mechanism taxonomy, where the assignment mechanism is *known and controlled*, so that ignorability is guaranteed rather than assumed.
- [src-hernan-2020-what-if-ch2-randomized-experiments](src-hernan-2020-what-if-ch2-randomized-experiments.md) — the direct *What If* counterpart on randomized experiments (marginal vs conditional randomization; the trial as the benchmark for exchangeability).
- [src-hernan-2020-what-if-ch10-random-variability](src-hernan-2020-what-if-ch10-random-variability.md) — *What If*'s treatment of sampling variability and statistical inference; STA 640's Neyman repeated-sampling variance and confidence interval are a formalization of the same random-error question.
- [src-hernan-2020-what-if-ch3-observational-studies](src-hernan-2020-what-if-ch3-observational-studies.md) — the contrast case: where the assignment mechanism is unknown and "association does imply causation" no longer holds by design (the deck's slide 3 claim is special to randomization).

Forward-references in prose:

- The very next STA 640 deck, Chapter 2.2 (covariate balance and adjustment in randomized experiments), develops the "model-free validity for model-based statistics" previewed on slide 3 and the regression-adjustment idea of slide 18.
- Chapters 3.1–3.6 (observational studies) drop the known-mechanism premise, replacing design-based identification with the *assumed* unconfoundedness of Chapter 1.

## Common confusions

Per CLAUDE.md § Disambiguation Dictionary (Tier 1 Q4):

- **ATE vs ATT** — the deck notes (slide 21) that in a *randomized* experiment the ATE is the same as the ATT and the ATC, and leaves the reason as a question. The reason is that randomization makes the treated, the controls, and the whole sample exchangeable. In observational studies the three generally differ, unless the effect is the same for everybody.
- **Estimand vs estimator vs estimate** — Neyman's setup is the canonical illustration: the ATE is the *estimand*, the difference-in-means $`\hat{\tau}^{\text{unadj}}`$ is an *estimator* (slides 21, 24), and its value in a given sample, such as the $`325.6`$ that slide 13 reports as a test statistic, is an *estimate*.
- **Identification vs estimation** — randomization *identifies* the ATE by design (slide 3); Fisher's *test* of a sharp null and Neyman's *estimation* of the average effect (slides 8, 20) come after that.

Deck-internal confusions worth flagging:

- **Fisher's sharp-null *test* vs Neyman's *estimation* of the average effect** — Fisher tests $`H_0: Y_i(1) = Y_i(0)`$ for *every* unit (a sharp null that fills in all missing potential outcomes), whereas the deck frames Neyman's mode purely as **estimation** of the average treatment effect (unbiased estimator, variance, confidence interval) and poses **no** Neyman null. In standard causal-inference terminology the Neyman target is often set against an implicit *weak (average) null* that the *average* effect is zero — a framing the deck itself does **not** state; the sharp null implies that average null but not conversely, so conflating the two modes is a classic error.
- **PATE vs SATE** — the population ATE (super-population estimand) versus the sample ATE (the effect within the study sample); the deck notes a subtle theoretical difference but "little difference in practice", and uses "ATE" for PATE thereafter (slides 22–23).
- **Randomization-test validity does not need a model** — even when covariate residuals from an OLS fit are used as the test input, the test's validity rests on randomization, *not* on the linear model being correct (slide 18; Rosenbaum, 2002).

## Quotes

> "Block what you can; randomize what you cannot" — George Box (slide 7, on stratified/block designs)

> "RA Fisher was the first to grasp the importance of randomization for credibly assessing causal effects" (slide 8; Fisher, 1925, 1935)

## Open Questions

- **Imbens and Rubin citation year (faithfully preserved, not corrected)** — the GAIN example is attributed in the slide body to "Imbens and Rubin (2009)" (slide 11), but the deck's own reference list (slide 28) lists only **Imbens and Rubin (2015)** (*Causal Inference for Statistics, Social, and Biomedical Sciences*). The 2009 likely refers to an earlier lecture-note / working version of the same material. Preserved as written; recorded for the cross-verify gate, to resolve only if the source is judged erroneous.
- **Completely-randomized assignment-mechanism formula (slide 6; faithfully transcribed, two notes)** — the deck writes the mechanism as $`\binom{N_1}{N}^{-1}\left(\frac{N_1}{N}\right)^{N_1}\left(\frac{N_0}{N}\right)^{N_0}`$ for $`\sum_i Z_i = N_1`$. Two observations, recorded for the cross-verify gate: (i) the binomial is mis-typeset with the subscript order reversed — $`\binom{N_1}{N}`$ ("$`N_1`$ choose $`N`$") — whereas the same slide's *number-of-assignments* line correctly uses $`\binom{N}{N_1}`$ ("$`N`$ choose $`N_1`$"); the page uses the consistent $`\binom{N}{N_1}`$. (ii) The **standard** completely-randomized assignment probability is simply $`\binom{N}{N_1}^{-1}`$ (uniform over the $`\binom{N}{N_1}`$ equally likely allocations); the slide's expanded form carries the extra factors $`\left(\frac{N_1}{N}\right)^{N_1}\left(\frac{N_0}{N}\right)^{N_0}`$, which the deck displays as written. Transcribed as the deck shows it rather than silently replaced by the textbook form.
- **Arm-size notation drift ($`n`$ vs $`N`$)** — the test-statistic slide (17) writes the arm sizes as lowercase $`n_1, n_0`$, while the design and Neyman slides (6, 24–26) use uppercase $`N_1, N_0`$. Same quantities, inconsistent case within the deck. Tracked for cross-batch notation consistency (cf. the Chapter 1 note on the reused symbol $`\tau`$).
- **Sample-variance sum index (slide 26)** — rendered as $`s_z^2 = \frac{1}{N_z - 1}\sum_{i: Z_i = z}(Y_i - \bar{Y}_z)^2`$ with $`z = 0,1`$; transcribed in the mathematically required general form (sum over $`i`$ with $`Z_i = z`$). The slide itself prints the sum over $`i: Z_i = 1`$.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

