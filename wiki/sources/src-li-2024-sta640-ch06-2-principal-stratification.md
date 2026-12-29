---
title: "STA 640 — Chapter 6.2: Post-treatment confounding — principal stratification"
type: source
tags: [slides, STA640, fan-li, duke, principal-stratification, post-treatment-confounding, noncompliance, truncation-by-death, CACE, SACE, principal-score, mixture-model, surrogate-endpoint, LATE]
created: 2026-06-25
last_updated: 2026-12-27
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
estimand: LATE
url: https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html
deck_chapter: "6.2"
deck_title: "Post-treatment confounding: Principal Stratification"
deck_pages: 56
deck_authored: 2024-03-26
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-25 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html)

# STA 640 — Chapter 6.2: Post-treatment confounding — principal stratification

## TL;DR

When an intermediate variable $`D`$ lies on the causal path $`Z \to D \to Y`$, **adjusting for it like a pre-treatment covariate biases the effect** (Rosenbaum, 1984) — the problem of **post-treatment confounding**. **Principal stratification** (Frangakis and Rubin, 2002) — the generalization of the IV/compliance-type approach (Angrist, Imbens and Rubin, 1996) to *all* post-treatment confounding — addresses it by cross-classifying units on the **joint potential values of the intermediate** $`S = (D(0), D(1))`$ (four strata for binary $`D`$: $`S_{00}, S_{10}, S_{01}, S_{11}`$). Because **$`S`$ is not affected by assignment, it is effectively a pre-treatment variable**, so comparing $`Y(1)`$ vs $`Y(0)`$ *within a stratum* is a well-defined **principal causal effect (PCE)** $`\tau^{PCE} = \mathbb{E}[Y(1) - Y(0) \mid S = (d_0, d_1)]`$. The same machinery covers **noncompliance** (the complier PCE = CACE), **truncation/censoring by death** (the effect is well-defined only on the **always-survivors**, the SACE), and **selection bias in cluster-randomized trials** (Li et al., 2022). The **central challenge** is that principal strata are **latent** (the fundamental problem of causal inference), so the observed $`(Z, D)`$ cells are *mixtures* and **extra assumptions** (monotonicity, exclusion restriction, principal ignorability) are needed; estimation inherently involves **latent mixture models** (slide 17), which the moment-based route does not use and the principal score bypasses. Estimation routes: **moment-based** (2SLS for CACE under monotonicity+ER, in the simplest case of binary treatment, one binary intermediate and no covariates; nonparametric bounds without one or both); the **mixture model** (specify an **S-model** $`\Pr(S \mid X)`$ and a **Y-model** $`\Pr(Y(z) \mid S, X)`$; estimate by **EM** or **Bayesian MCMC** — Imbens and Rubin, 1997 — with PCEs, from the Bayesian perspective, "always identified" under ignorability and proper priors but possibly **weakly identified**); and the **principal score** (Jo and Stuart, 2009; $`e_s(X) = \Pr(S = s \mid X)`$), which under unconfoundedness, monotonicity and **principal ignorability** ($`Y(z) \perp\!\!\!\perp S \mid X`$) **bypasses the mixture model** via weighting (Ding and Lu, 2017; Jiang et al., 2022). Software: the R package **`PStrata`** (Liu and Li, 2023). The framework also unifies **mediation / direct-and-indirect effects** and **surrogate endpoints** (principal surrogates).

## Background

This is Chapter 6.2 of STA 640 (Fan Li, Duke), turning from pre-treatment confounding (Chapters 3–5) to **post-treatment confounding**: an intermediate variable $`D`$ on the path $`Z \to D \to Y`$ ("endogenous" selection problems in economics). The warning is **Rosenbaum (1984)**: adjusting for a post-treatment $`D`$ the way one adjusts for pre-treatment $`X`$ produces biased causal effects. (The slides print no authoring date and no course URL, so the `deck_authored` and `url` values in the frontmatter are not verified against the deck.) The deck motivates the framework with three settings that look different but share this feature:
- **Noncompliance** (a special case): assigned $`Z`$, actual treatment $`D`$; the $`(Z=1, D=d)`$ units usually differ from $`(Z=0, D=d)`$ units, so a direct comparison is biased (Chapter 6.1).
- **Selection bias in cluster-randomized trials** (Li et al., 2022; the reference list on slide 56 prints 2021): treatment assigned at cluster level, units often recruited *after* assignment (open-label), which risks selection bias if one treatment has an obvious or perceived advantage (slide 4); the recruited treated group $`(Z=1, D=1)`$, with $`D`$ for recruitment, differs from the recruited control group $`(Z=0, D=1)`$ — post-assignment self-selection breaks randomization.
- **Censoring / truncation by death** (Zhang and Rubin, 2003): a quality-of-life outcome two years post-randomization is **undefined** for those who die first; if treatment affects survival, the survived treated differ from the survived controls.

## Methods

Notation: assignment $`Z`$, binary intermediate $`D`$ with potential values $`D(0), D(1)`$, outcome $`Y`$ with $`Y(0), Y(1)`$, covariates $`X`$.

**Principal stratification (slides 6–7; Frangakis and Rubin, 2002).** The principal stratum is $`S = (D(0), D(1))`$, giving four groups for binary $`D`$:
```math
S_{00} = \{D(0)=0, D(1)=0\},\ S_{10} = \{D(0)=1, D(1)=0\},\ S_{01} = \{D(0)=0, D(1)=1\},\ S_{11} = \{D(0)=1, D(1)=1\}.
```
**Key property:** $`S`$ is **not affected by assignment**, so it behaves as a **pre-treatment** variable; therefore the within-stratum contrast is a well-defined **principal causal effect (PCE)**:
```math
\tau^{PCE} = \mathbb{E}[Y_i(1) - Y_i(0) \mid S_i = (d_0, d_1)], \qquad d_0, d_1 \in \{0, 1\}.
```

**The three settings as PCEs (slides 8–14).**
- *Noncompliance:* $`D(z)`$ = treatment received; $`S_{01}`$ = compliers, $`S_{00}`$ = never-takers, $`S_{11}`$ = always-takers, $`S_{10}`$ = defiers; the PCE for compliers is the **CACE** $`= \mathbb{E}[Y(1) - Y(0) \mid D(0)=0, D(1)=1]`$.
- *Truncation by death:* $`D(z)`$ = survival; the PCE is well-defined **only for the always-survivors** $`S_{11}`$ — the **SACE** (survivor average causal effect; the deck's slide-10 gloss writes "Survival Average Causal Effect") $`= \mathbb{E}[Y(1) - Y(0) \mid D(0)=1, D(1)=1]`$. For $`S_{10}/S_{01}`$ the QoL contrast assumes that one knows "how to trade off a particular QOL and being dead"; for $`S_{00}`$ there is no QoL to compare. (Same structure: job-training on wages among the employed, education on test scores among graduates, etc.)
- *Selection bias in CRT:* $`D(z)`$ = recruitment; the recruited treated $`(Z=1, D=1)`$ are **always-recruited + compliant-recruited**, the recruited controls $`(Z=0, D=1)`$ (slide 4; slide 14 prints $`Z=1`$ here too) only **always-recruited** (with no defiant-recruited, slide 13) — non-comparable, so a naive ITT on the recruited sample can be biased. With the recruited sample alone, only the effect among the recruited, $`\mathbb{E}[Y(1) - Y(0) \mid D = 1]`$, can be estimated; the overall effect needs **extra data on unrecruited units** (standard covariate adjustment is inadequate). The deck quotes Hernán and Robins (p.103): *"Randomization protects against confounding, but not against selection bias when the selection occurs after the randomization"*.

**Central challenge & assumptions (slides 15–17).** Principal strata are **latent** (the fundamental problem of causal inference), so the observed $`(Z, D)`$ cells are *mixtures*: $`(0,0) = \{C, NT\}`$, $`(0,1) = \{AT, D\}`$, $`(1,0) = \{NT, D\}`$, $`(1,1) = \{C, AT\}`$. Identification needs **Assumption 1 — unconfoundedness** $`\{Y(0), Y(1), D(0), D(1)\} \perp\!\!\!\perp Z \mid X`$ (ignorability), which gives equal stratum proportions across arms (within cells of $`X`$) and **latent ignorability** $`\{Y(0), Y(1)\} \perp\!\!\!\perp Z \mid D(0), D(1), X`$; **monotonicity** reduces some of the mixtures to one component, but generally not enough to identify all PCEs, and the **exclusion restriction** equates outcome densities across arms within the never-takers and within the always-takers (slide 22) — estimation inherently involves **latent mixture models**.

**Estimation — moment-based (slide 18).** In the simplest case (binary $`Z`$, binary $`D`$, no covariates) under monotonicity + ER, a moment/2SLS estimator of the CACE is available (Angrist et al., 2002) with large-sample variance; without ER and/or monotonicity, one can instead find **nonparametric bounds** (e.g., Grilli and Mealli, 2007), which can often be too wide to be informative. Limitations: ignores the mixture structure (inefficient); hard to extend to covariates/non-binary/truncation.

**Estimation — mixture model (slides 19–27).** Six quantities per unit $`(D(1), D(0), Y(1), Y(0), X, Z)`$, four observed, two unobserved; the latent label $`S = (D(0), D(1))`$ indexes the mixture components. The complete-data likelihood **factorizes** (the deck's stated reason, slide 20: under unconfoundedness, conditioning on $`X`$ — the $`\Pr(X \mid \theta)`$ term drops out) into a **principal-strata model (S-model)** $`\Pr(S \mid X; \theta)`$ and a **stratum-specific outcome model (Y-model)** $`\Pr(Y(z) \mid S, X; \theta)`$, the complete intermediate-data likelihood being, without any constraints, a **product over the four observed cells**, each a two-component mixture. **Monotonicity** ($`\pi_{i,d} = 0`$, no defiers) and **ER** (equality of the stratum-specific outcome densities $`f_{s,0} = f_{s,1}`$ for the relevant strata, the deck's slide-22 symbol $`f`$) simplify it. Fit by the **EM algorithm** (E-step replaces the latent strata by their expectations given the data and the current parameter estimates, M-step maximizes) or the **Bayesian** approach (Imbens and Rubin, 1997): priors + Gibbs/MCMC drawing the missing intermediate ($`D^{mis}`$, the E-step parallel) and the parameters (the M-step parallel). **Weak identifiability:** from the Bayesian view PCEs are *always* identified under ignorability (proper priors → proper posteriors), but some are **weakly identified** (substantial regions of flatness in their posterior distributions), unlike the frequentist none-or-all point identification; inference can be sharpened by monotonicity/ER.

**Estimation — parametric models (slide 31, for the debit-card study).** A **logistic S-model** $`\operatorname{logit}(\Pr(S_i = n \mid X_i = x)) = \alpha_0 + x\cdot\alpha`$ and a **linear Y-model** with stratum-specific intercepts/slopes $`\Pr(Y_i(z) \mid S_i, X_i=x) = \mathbf{1}_{S_i=c}(\beta_{c0} + z\theta_c + x\beta_{c1}) + \mathbf{1}_{S_i=n}(\beta_{n0} + x\beta_{n1}) + \epsilon_i`$, $`\epsilon_i \sim N(0, \sigma^2)`$ (notation as on the slide: the right-hand side is a model of the outcome), where $`\theta_c`$ = **CATE** (the complier effect: slide 29 calls it CACE in words and writes $`\tau^{CATE}`$); the **CATT** (treated-complier effect) is estimated by $`\hat\tau^{CATT} = \dfrac{\sum_i D_i Z_i [Y_i - (\hat\beta_{c0} + X_i \hat\beta_{c1})]}{\sum_i D_i Z_i}`$.

**Estimation — principal score (slides 35–36; Jo and Stuart, 2009).** To **bypass** the hard-to-fit mixture model, define the **principal score** $`e_s(X) = \Pr(S = s \mid X)`$ (the deck's slide-36 symbol $`e_s`$). Under **principal ignorability (PI)** $`Y(z) \perp\!\!\!\perp S \mid X`$ (a strong assumption, parallel to standard ignorability; slide 36 also describes it as strata membership being fully encoded in the covariates), the conditional outcome means are equal across mixture components, and, assuming unconfoundedness and monotonicity as well, **weighting** on the principal score estimates the PCEs without a mixture model (Ding and Lu, 2017; Jiang et al., 2022, multiply robust).

**Software (slide 37).** The R package **`PStrata`** (Liu and Li, 2023) implements common PS settings (noncompliance, truncation by death; continuous/binary/survival outcomes) via a Bayesian mixture model (R interface; C++ turns the R input into Stan code of the likelihood; Stan samples from the posterior) plus the principal-score approach.

**Extensions (slides 32–34, 40–54).** *Extending monotonicity* for multi-valued / multiple intermediates (case-specific assumptions reduce the stratum count — e.g. aspirin switching+discontinuation, $`3\times3 = 9`$ strata reduced to 5; Liu, Wruck and Li, 2024). *Multiple intermediate variables* (the Faenza BSE trial: noncompliance + censoring-by-death; its missing outcomes are not taken up). *Continuous intermediates* (bivariate Gaussian — Jin and Rubin, 2008; Gaussian copula; Dirichlet-process mixture). *Mediation / direct-and-indirect effects* (physical activity → BMI → CVD; smoking → gestation → birth weight). *Surrogate endpoints* — **principal surrogates** (Frangakis and Rubin, 2002): a variable measured after treatment but before the true endpoint occurs (the deck's slide-54 symbol is $`D`$; written $`W`$ here only to avoid clashing with the intermediate $`D`$) is a principal surrogate if its **dissociative effect** (causal effect for strata with $`W(0)=W(1)`$, i.e. $`d_0 = d_1`$) is zero for all $`w`$; its quality is judged by "causal effect predictiveness" (associative vs. dissociative effects).

## Identification

In the deck principal strata are **latent**, so the observed $`(Z, D)`$ cells are mixtures and PCEs are **not** generally point-identified without extra assumptions. The toolkit: (i) **unconfoundedness** equalizes stratum proportions across arms within cells of $`X`$ and, with conditioning on $`X`$, yields the likelihood factorization (S-model × Y-model); (ii) **monotonicity** removes strata (e.g. defiers), collapsing some mixtures to a single component; (iii) **exclusion restriction** equates the outcome distributions of the two assignment arms within the never-takers and within the always-takers (slide 22); (iv) **principal ignorability** makes the potential outcomes independent of strata membership given $`X`$, enabling principal-score weighting together with (i) and (ii) (slide 36 also describes it as strata membership being "fully encoded in covariates", which is more than the stated condition says). From the **Bayesian** angle, PCEs are "always identified" under ignorability (proper priors → proper posteriors) but may be **weakly identified**, which the deck contrasts with the none-or-all point identification of the frequentist paradigm. The unifying message: *which* PCE is the target and *which* assumptions identify it are **setting-specific** (slide 34, besides unconfoundedness and monotonicity: for noncompliance, compliers + ER for noncompliers; for truncation by death, always-survivors + case-dependent assumptions; $`S_{11}`$ & $`S_{01}`$ + extra data for CRT selection bias).

## Results

A teaching deck; the quantitative content is illustrative.

- **CRT selection-bias hypothetical (slide 13; Li et al., 2022).** Three strata (always-recruited, compliant-recruited, never-recruited) under monotonicity + equal proportions, with potential outcomes $`Y(1)/Y(0)`$ = always $`30/10`$, compliant $`25/10`$, never $`20/10`$. **True effects:** always $`\tau^a = 20`$, compliant $`\tau^c = 15`$, never $`\tau^n = 10`$, **overall $`\tau^{\text{overall}} = 15`$** (the equal-proportion average). The recruited treated $`(Z=1)`$ are a mix of always + compliant with mean $`Y(1) = (30+25)/2 = 27.5`$, while the recruited controls $`(Z=0)`$ are only always-recruited with $`Y(0) = 10`$, so a **naive ITT $`\hat\tau = 27.5 - 10 = 17.5`$ — biased** (vs. the true overall $`15`$), because the two recruited arms are not comparable.
- **Debit cards and cash holding (slides 28–31; Mercatanti and Li, 2017).** The effect of *using* (not merely *possessing*) a debit card on cash holding: cards are issued by banks (assignment $`Z`$) but use is an individual choice (post-treatment $`D`$), so the estimand is the **CACE** $`\mathbb{E}[Y(1) - Y(0) \mid S = c]`$ (and the **CATT** for treated compliers; CATT = CACE in a randomized experiment (slide 29), but in observational studies the two are usually different; slide 30, where the second is printed as "CATE"). Identified under monotonicity (no defiers/always-takers, $`D(0) = 0`$ automatic), overlap, unconfoundedness, and exclusion restrictions (slide 30); estimated via the parametric S-model/Y-model above (slide 31).

## Figures

> The pictures from the slides and labs of this lecture course are not shown in this public edition, because they are teaching material of the course and carry no open licence that we found. The captions are kept, and the originals can be seen through the [course page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html).

The figure slides are noted:

- **CRT hypothetical-data table (slide 13)** — the full-data potential outcomes and observed $`(Z=1, Z=0)`$ cell averages, reproduced numerically under §Results.
- **Principal-strata characterization plots (slide 39)** — the probability of each stratum, the average treatment effect within each stratum, and the estimated mean outcomes by arm within each stratum (slide 38: good separation in probabilities ⇒ stronger identification of the strata).
- **Mediation hypothetical-data tables (slides 50–51)** — potential CVD rates by principal stratum (joint potential BMI), with the observed cell averages, illustrating direct vs. indirect effects of physical activity.

### Slide 39
*STA 640, Chapter 6.2, slide 39. Slide title: "Characterize and Visualize Principal Strata: Example". The slide gives no source.* (figure not shown)

## Limitations

- **Post-treatment adjustment is the wrong instinct.** Conditioning on the intermediate $`D`$ as if it were a covariate biases the effect (Rosenbaum, 1984); the whole framework exists to avoid this.
- **Latent strata.** Individual stratum memberships are not observed (slide 15), so estimands are not generally point-identified; results lean on monotonicity, ER, or principal ignorability.
- **Weak identifiability.** Even when "identified" under priors, some PCEs have posteriors with substantial regions of flatness (weakly identified), although some such parameters are still informative (slide 27).
- **Implementation is hard.** Mixture models require substantial statistical and programming expertise and are "often not stable" — a difficulty that prevents wide adoption (slide 35); the principal-score alternative buys tractability at the cost of the strong PI assumption.
- **Setting-specific.** The flexibility (one framework for many problems) makes a **generally applicable algorithm** hard to provide — each setting has its own target strata and assumptions, and implementation is case-dependent (slide 34).
- **Restricted estimands.** Under truncation by death only the always-survivor effect is well-defined; under CRT selection bias the overall effect needs extra data the recruited sample cannot supply.

## Connections

Companion vault pages already present:

- [src-li-2024-sta640-ch06-1-instrumental-variables](src-li-2024-sta640-ch06-1-instrumental-variables.md) (uses) — principal stratification **generalizes** the IV/compliance-type approach (Frangakis and Rubin, 2002, generalizing Angrist, Imbens and Rubin, 1996); the CACE is the noncompliance PCE and the compliance types are the noncompliance principal strata.
- [src-li-2024-sta640-ch02-1-rct-fisher-neyman](src-li-2024-sta640-ch02-1-rct-fisher-neyman.md) and [src-li-2024-sta640-ch02-2-rct-covariate-adjustment](src-li-2024-sta640-ch02-2-rct-covariate-adjustment.md) — randomized experiments, whose **noncompliance / post-assignment selection** is a post-treatment-confounding setting.
- [src-li-2024-sta640-ch05-sensitivity-analysis](src-li-2024-sta640-ch05-sensitivity-analysis.md) — the Mercatanti and Li (2017) debit-card study combines principal stratification with **sensitivity analysis**; slide 47 also lists sensitivity analysis (Schwartz et al., 2012) among the extensions of principal stratification.
- [src-li-2024-sta640-ch03-5-observational-doubly-robust](src-li-2024-sta640-ch03-5-observational-doubly-robust.md) — the *other* Mercatanti and Li debit-card paper (2014, debit cards → household *spending*, doubly-robust) — a companion to this deck's 2017 cash-holding / principal-stratification analysis.
- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) — the confounding/selection-bias distinction the CRT example turns on (the point of the Hernán–Robins quote is made in Chapter 8 of *What If*, on selection bias).

Forward-references in prose:

- Mediation and surrogate-endpoint material connects to the direct/indirect-effects literature (Pearl, 2001 — on slide 52; and the broader VanderWeele mediation literature, an external editorial link not on the deck) and the longitudinal/time-varying chapter; sequential-treatment principal stratification (Ricciardi, Mattei and Mealli, 2020 — the deck slide-47 prints the surname as "Ricardi", a typo for Ricciardi) sits at this boundary.

## Common confusions

Per CLAUDE.md § Disambiguation Dictionary (Tier 1 Q4):

- **Confounding vs selection bias** — the CRT example shows the contrast: randomization protects against *confounding* of the assignment effect, but **post-randomization recruitment** can create *selection bias* (the recruited arms are non-comparable), which randomization does **not** fix. Principal stratification handles the latter by conditioning on the latent recruitment stratum, not on observed recruitment; for the overall effect additional data on unrecruited units are needed (slide 14).
- **ITT vs per-protocol** — under post-treatment confounding the naive ITT on the *selected* sample (e.g. recruited units) can be biased for the overall effect (slide 13, hypothetical example); the PCE is the principled per-stratum effect, not a per-protocol drop.

Deck-internal distinctions worth flagging:

- **Principal stratum vs observed intermediate** — the stratum $`S = (D(0), D(1))`$ is a **latent, pre-treatment** characteristic; conditioning on it is valid, whereas conditioning on the *observed* $`D`$ (post-treatment) is the biasing move (Rosenbaum, 1984). The observed $`(Z, D)`$ cells are mixtures of strata.
- **CACE vs SACE (vs NACE)** — different settings target different principal strata: compliers ($`S_{01}`$, CACE) for noncompliance, always-survivors ($`S_{11}`$, SACE) for truncation by death, never-takers ($`S_{00}`$, NACE) when relevant — the *same* PCE definition applied to a different stratum.
- **Principal stratification vs subgroup analysis** — PS strata are **latent** (defined by joint potential intermediates, not directly observed), so they are *not* pre-specified observed subgroups (Chapter 4.1); identifying effects within them needs methods such as mixture models or principal scores, not simple subsetting.
- **Associative vs dissociative effect (surrogates)** — a principal surrogate's value is judged by the treatment's effect among strata where the surrogate *moves* (associative) vs. where it does not (dissociative, which should be zero), not by mere statistical association with the endpoint.

## Quotes

> "Randomization protects against confounding, but not against selection bias when the selection occurs after the randomization" (slide 14, quoting Hernán and Robins, p.103)

> "Principal stratum membership $`S_i`$ is not affected by treatment assignment ... it can be viewed as a pre-treatment variable" (slide 7, the key property)

## Open Questions

- **Estimand field set to `LATE`.** The deck's general estimand is the **principal causal effect (PCE)** $`\mathbb{E}[Y(1) - Y(0) \mid S]`$, which is *not* a value in the schema `estimand` enum. Its canonical, enum-valid instance is the **CACE = LATE** (the noncompliance PCE that principal stratification generalizes, Frangakis and Rubin, 2002), so `estimand: LATE` is used; the deck's other worked PCEs — **SACE** (survivor average causal effect), **NACE** (never-taker), and the CATT — fall outside the enum and are recorded here. A future `PCE`/`SACE` schema extension would be the precise tag if PS-centred sources recur.
- **Two Mercatanti–Li debit-card papers.** This deck's case study is **Mercatanti and Li (2017, JRSS-C)** — debit cards → *cash holding*, via principal stratification. It is distinct from **Mercatanti and Li (2014, AOAS)** — debit cards → household *spending*, via the doubly-robust estimator (Chapter 3.5). Same authors and topic area, different outcome, year, and method; kept separate to avoid conflation.
- **Ding–Lu (2017) principal-score citation.** The principal-score weighting result is cited in-body as "Ding and[ Lu], 2017" (the slide-36 text is partly elided) and resolves to the reference list (slide 55: **Ding, P. and Lu, J. (2017), JRSS-B**, "Principal stratification analysis using principal scores"); transcribed with the full author pair.
- **Recent (2022–2024) citations.** **Jiang, Yang and Ding (2022)** (multiply robust principal-ignorability estimation), **Liu and Li (2023)** (`PStrata`), and **Liu, Wruck and Li (2024)** (time-to-event PS) are current; all resolve to the slide-55/56 reference list. Consistent with the evolving multi-year deck set.
- **CRT selection-bias paper year (Li et al., deck-internal discrepancy).** The cluster-randomized-trial selection-bias paper (Li F, Tian Z, Bobb J, Papadogeorgou G, Li F, *Clarifying selection bias in cluster randomized trials*, *Clinical Trials*) is cited **in-text as 2022** (slides 4/12/13) but the deck's **reference list (slide 56) dates it 2021** (19(1):33–41). The two reflect the **epub-ahead-of-print (2021) vs. print-volume (2022)** years — *Clinical Trials* volume 19 is the 2022 volume. This page retains **2022** (the print-volume citation year, the deck's in-text form); the discrepancy is recorded here rather than silently resolved.
- **CRT recruitment-indicator symbol (D vs R, deck-internal).** The deck denotes the recruitment indicator as **$`D`$** in its prose slides (slide 4 "recruitment indicator: $`D`$"; slide 12 "$`D_i(z)`$: Recruitment status"; slide 14 "recruited trt group $`Z{=}1, D{=}1`$") but uses **$`R(1)/R(0)`$** in the slide-13 hypothetical-data table header. This page uses **$`D`$** for the CRT recruitment indicator, as the prose slides do.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

