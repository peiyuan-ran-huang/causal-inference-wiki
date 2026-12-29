---
title: "STA 640 — Chapter 6.1: Instrumental variables"
type: source
tags: [slides, STA640, fan-li, duke, instrumental-variables, IV, LATE, CACE, noncompliance, exclusion-restriction, monotonicity, 2SLS, ITT, MR]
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
estimand: [ITT, LATE]
url: https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html
deck_chapter: "6.1"
deck_title: "Instrumental Variables"
deck_pages: 45
deck_authored: 2026-03-18
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-25 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html)

# STA 640 — Chapter 6.1: Instrumental variables

## TL;DR

**Instrumental variables (IV)** is a main method for handling **unmeasured confounding** — a "natural experiment" using a variable $`Z`$ that (i) influences treatment, (ii) is independent of unmeasured confounders, and (iii) has **no direct effect on the outcome** except through treatment. The deck gives both traditions. *Econometric:* for $`Y = \beta_0 + \beta_1 D + \varepsilon`$ with $`D`$ endogenous, the IV estimator is the covariance ratio $`\hat\beta_{1,\text{iv}} = \widehat{\mathrm{Cov}}(Y, Z)/\widehat{\mathrm{Cov}}(D, Z)`$, which for a binary IV is the **Wald estimator** $`(\bar Y_1 - \bar Y_0)/(\bar D_1 - \bar D_0)`$, equal to indirect least squares ($`\hat\pi_{11}/\hat\pi_{21}`$) and **two-stage least squares (2SLS)** — with warnings about **forbidden regressions** in nonlinear models (with a quadratic outcome model, separate first-stage fits; with a logistic first stage for a binary treatment, **2SRI** two-stage residual inclusion, not 2SPS — Terza et al., 2008). *Potential outcomes (Angrist, Imbens and Rubin, 1996):* under **A1 SUTVA, A2 relevance, A3 randomized IV, A4 exclusion restriction, A5 monotonicity**, the population divides into **compliance types** by $`S = (D(0), D(1))`$ — complier, never-taker, always-taker, defier (monotonicity rules out defiers). The **intention-to-treat (ITT)** estimand $`\tau^{ITT} = \mathbb{E}[Y(1) - Y(0)]`$ (effect of *assignment* — effectiveness) is estimated by an analysis that preserves the randomization, while the **complier average causal effect (CACE)** / **local average treatment effect (LATE)** (Imbens and Angrist, 1994) $`\tau^{\text{CACE}} = \mathbb{E}[Y(1) - Y(0) \mid S = c]`$ is the effect of assignment among compliers, read as their *treatment-received* effect (efficacy) under a further exclusion restriction (slide 29), and is **identified** as $`\tau^{\text{CACE}} = \tau^{ITT}_Y / \tau^{ITT}_D = \frac{\mathbb{E}(Y \mid Z=1) - \mathbb{E}(Y \mid Z=0)}{\mathbb{E}(D \mid Z=1) - \mathbb{E}(D \mid Z=0)}`$ — the IV estimand as a **ratio of two ITT effects**. Naive per-protocol and as-treated analyses are both **invalid**. Worked on the Sommer–Zeger vitamin-A example (estimated CACE $`= -0.00323`$). The deck closes with the latent-index equivalence (Vytlacil, 2002), complications (conditionally-valid IVs, heterogeneous effects, clustered 2SLS), and **sources of instruments** (quarter of birth, tobacco tax, distance to specialty care, and **Mendelian randomization** with its weak-instrument / pleiotropy caveats).

## Background

This is Chapter 6.1 of STA 640 (Fan Li, Duke), on a main method for handling **unmeasured confounding**, the major challenge in causal inference (slide 2). IV serves to "extract variation in the treatment that is free of the unmeasured confounders" and uses it to identify the causal effect. It originated in economics (usually attributed to Philip G. Wright and/or his son Sewall, 1928), became central to econometrics, and — in landmark 1990s papers by **Angrist, Imbens and Rubin** — was connected to the **potential-outcomes** framework; in statistics it was later extended to **principal stratification** (Frangakis and Rubin, 2002, Chapter 6.2). A classic IV is McClellan et al. (1994): the effect of cardiac catheterization for patients suffering a heart attack, instrumented by the **differential distance**, how much farther the patient lives from the nearest hospital that performs it than from the nearest that does not (largely random, but it affects whether a patient gets the treatment and thus the outcome). The slides print no authoring date and no course URL, so the `deck_authored` and `url` values in the frontmatter are not verified against the deck. What this page says of other chapters and decks of the course is a cross-reference of the vault; the deck names none of them.

## Methods

Notation: instrument $`Z`$, treatment received $`D`$ ("actual treatment" vs. assignment $`Z`$; the table on slide 34 writes it $`W`$), outcome $`Y`$, covariates $`X`$, unmeasured confounder $`U`$.

### Econometric IV (slides 5–13)

For the linear model $`Y = \beta_0 + \beta_1 D + \varepsilon`$ with $`D`$ **endogenous** ($`\varepsilon \not\perp D`$, so OLS is biased), an IV vector $`Z`$ that satisfies $`\varepsilon \perp Z`$ ($`\dim = K`$, the deck's symbol; $`K > 1`$ over-identified, $`K = 1`$ just-identified) gives, in the just-identified case without covariates (slide 6), the **IV estimator**
```math
\hat\beta_{1,\text{iv}} = \frac{\widehat{\mathrm{Cov}}(Y_i, Z_i)}{\widehat{\mathrm{Cov}}(D_i, Z_i)} = \frac{\frac1N\sum_i (Y_i - \bar Y)(Z_i - \bar Z)}{\frac1N\sum_i (D_i - \bar D)(Z_i - \bar Z)},
```
which for a **binary** IV is the **Wald estimator** $`\hat\beta_{1,\text{iv}} = (\bar Y_1 - \bar Y_0)/(\bar D_1 - \bar D_0)`$ ($`\bar Y_z, \bar D_z`$ the within-$`Z`$ means). Two equivalent interpretations: **indirect least squares (ILS)** — reduced-form regressions $`Y = \pi_{10} + \pi_{11}Z + \nu_1`$, $`D = \pi_{20} + \pi_{21}Z + \nu_2`$ with $`\hat\beta_{1,\text{ils}} = \hat\pi_{11}/\hat\pi_{21}`$ (in an RCT with a binary treatment, the ratio of ITT estimates — Angrist, Imbens and Rubin, 1996); and **two-stage least squares (2SLS)** — Stage 1 regress $`D`$ on $`Z`$ to get $`\hat D`$, Stage 2 regress $`Y`$ on $`\hat D`$. The three coincide: $`\hat\beta_{1,\text{iv}} = \hat\beta_{1,\text{ils}} = \hat\beta_{1,\text{2sls}}`$ (covariates $`X`$ added analogously, with $`\varepsilon \perp (Z, X)`$, not $`\varepsilon \perp Z \mid X`$; slide 9). The 2SLS standard error is **not** the Stage-2 coefficient SE (it must also account for the sampling uncertainty in using $`\hat{\mathbb{E}}(D \mid Z)`$ as an estimate of $`\mathbb{E}(D \mid Z)`$); under homoskedastic IV residuals ($`\varepsilon_i \sim N(0, \sigma_\varepsilon^2)`$), $`\hat\beta_{\text{iv}}`$ is asymptotically normal with the Wooldridge (2002) homoskedastic variance $`\hat\sigma_\varepsilon^2 \big[\sum_i (1, \hat D_i, X_i)(1, \hat D_i, X_i)'\big]^{-1}`$ (the standard OLS-type $`\sigma^2(\tilde X'\tilde X)^{-1}`$ form; slide 10 prints it without the sum over $`i`$).

**Forbidden regressions (slides 11–13).** The IV = ILS = 2SLS equivalence holds under **OLS models in both stages**. With a **nonlinear second stage** (e.g. quadratic $`Y = \beta_0 + \beta_1 D + \beta_2 D^2 + \varepsilon`$) you cannot plug a single $`\hat D`$ into $`(1, \hat D, \hat D^2)`$ — a "forbidden regression" (Jerry Hausman, 1975; Angrist and Pischke, 2009); instead run **separate** first-stage regressions for $`D`$ and $`D^2`$. With a **nonlinear first stage** (binary $`D`$), fitting a logistic first stage and plugging in $`\hat D`$ (**two-stage predictor substitution, 2SPS**) is also forbidden; a correct way is **two-stage residual inclusion (2SRI)** — fit a logistic model of $`D`$ on $`Z`$ and $`X`$, take the residual $`\hat r = D - \hat D`$, then regress $`Y`$ on $`D`$, $`X`$, and $`\hat r`$ (Terza, Basu and Rathouz, 2008): the Stage-2 coefficient of $`D`$ is consistent for $`\beta_1`$ in the linear IV model above, but 2SPS is not.

A key limitation of the 2SLS framing: it is tied to a **specific outcome model** (OLS, homogeneous effects, randomized IV) and is inflexible — motivating a **model-free** potential-outcomes formulation.

### Potential-outcomes IV and the LATE framework (slides 15–35; Angrist, Imbens and Rubin, 1996)

With binary $`Z`$ and $`D`$, define potential outcomes $`D(z)`$ and $`Y(z, d)`$, observing $`D = D(Z)`$, $`Y = Y(Z, D(Z))`$ (slide 21 prints $`Y_i = Y_i(Z_i, Z_i(D_i))`$). The **five assumptions**: **A1 SUTVA**; **A2 relevance** (the IV is correlated with treatment, $`\operatorname{cor}(Z_i, D_i) > 0`$ as slide 16 states it, a positive covariance on slide 24 — with a randomized IV, $`\mathbb{E}[D(1) - D(0)] > 0`$); **A3 randomized IV** $`\{Y(z, d), D(z), X\} \perp\!\!\!\perp Z`$; **A4 exclusion restriction (ER)** — the IV affects $`Y`$ *only* through $`D`$, $`Y(z, d) = Y(z', d)`$, so $`Y(z, d) = Y(d)`$; **A5 monotonicity** $`D_i(1) \geq D_i(0)`$ for all $`i`$.

**Compliance types (slides 22–23).** The latent type $`S = (D(0), D(1))`$ — a baseline characteristic *unchanged* by assignment — takes four values: **never-taker** $`(0,0)`$, **complier** $`(0,1)`$, **defier** $`(1,0)`$, **always-taker** $`(1,1)`$. Observed $`(Z, D)`$ cells are *mixtures*: $`(Z{=}0, D{=}0) = \{C, NT\}`$, $`(Z{=}0, D{=}1) = \{AT, D\}`$, $`(Z{=}1, D{=}0) = \{NT, D\}`$, $`(Z{=}1, D{=}1) = \{C, AT\}`$. **Monotonicity rules out defiers** ($`\pi_D = 0`$); the cells $`(Z{=}0, D{=}1)`$ and $`(Z{=}1, D{=}0)`$ then hold only always-takers and only never-takers, units in the other two can be of either of two types (slide 26).

**ITT (slides 18–20, 23).** The **intention-to-treat** estimand $`\tau^{ITT} = \mathbb{E}[Y(1) - Y(0)]`$ (effect of *assignment* $`Z`$), estimated by $`\frac{\sum Z_iY_i}{\sum Z_i} - \frac{\sum (1-Z_i)Y_i}{\sum(1-Z_i)}`$, is the target of a procedure that **preserves the randomization** and gives a valid estimate of the effect of *assignment* (effectiveness) — but not of *treatment received* (efficacy). The global ITT is a weighted average of type-specific ITTs $`\tau^{ITT} = \pi_{co}\tau_{co} + \pi_{nt}\tau_{nt} + \pi_{at}\tau_{at} + \pi_d\tau_d`$. The naive **per-protocol** (drop non-compliers) and **as-treated** (compare by received treatment) analyses are **both invalid** — per-protocol because compliance is self-selected, as-treated because it breaks randomization. **Effectiveness** (does it help people, population/policy) vs. **efficacy** (does it work, ideal/clinical) are distinct questions.

**CACE / LATE (slides 25, 29).** Under ER, never-takers' and always-takers' ITT effects are zero ($`\tau_{nt} = \tau_{at} = 0`$, since assignment doesn't change their treatment), and under A1–A5 the **complier average causal effect** $`\tau^{\text{CACE}} = \mathbb{E}[Y(1) - Y(0) \mid S = c]`$ (a.k.a. **LATE**, Imbens and Angrist, 1994) is identified:
```math
\tau^{\text{CACE}} = \frac{\tau^{ITT}_Y}{\pi_c} = \frac{\tau^{ITT}_Y}{\tau^{ITT}_D} = \frac{\mathbb{E}(Y \mid Z=1) - \mathbb{E}(Y \mid Z=0)}{\mathbb{E}(D \mid Z=1) - \mathbb{E}(D \mid Z=0)},
```
a **ratio of two causal effects** ($`Z`$ on $`Y`$, and $`Z`$ on $`D`$) — exactly the IV estimand with assignment as the instrument. The global ITT is a **conservative** version of the treatment effect ($`|\tau^{ITT}| < |\tau^{\text{CACE}}|`$ for a non-zero complier effect, since $`0 < \pi_c < 1`$; slide 25 prints $`0 < \tau_c < 1`$ and no absolute values). To read the CACE as the effect of the treatment *received* (efficacy), "another ER assumption is often (implicitly) made": for all compliers, assignment acts only through the treatment received (slide 29).

**Identifying compliance proportions (slides 26–28).** Under monotonicity + randomization, the type proportions are nonparametrically identified: $`\pi_{at} = \Pr(D=1 \mid Z=0)`$, $`\pi_{nt} = 1 - \Pr(D=1 \mid Z=1)`$, $`\pi_c = \Pr(D=1 \mid Z=1) - \Pr(D=1 \mid Z=0)`$, with moment estimators from the $`(Z, D)`$ cell counts. **One-sided** noncompliance (controls have no access, $`\pi_{at} = 0`$) is the special case. The CACE moment estimators follow (slide 30), with SEs asymptotic or bootstrap; **without** monotonicity or ER, one can still obtain nonparametric **bounds**, often too wide to be informative. Some stratum average outcomes are also identified (slides 31–32): both $`\mathbb{E}[Y(0) \mid S]`$ and $`\mathbb{E}[Y(1) \mid S]`$ for compliers, only the treated mean for always-takers and only the untreated mean for never-takers, letting one probe heterogeneity across compliance types and judge how plausible it is that the complier effect is indicative of the effects for the other types.

### Connection to econometric IV and complications (slides 35–42)

**Vytlacil (2002)** proved A1–A5 are equivalent to a nonparametric **latent-index** selection model — in the deck's additive-error form (slide 35) $`D_i^* = \alpha_0 + \alpha_1 Z_i + \varepsilon_{i1}`$ with $`D_i = \mathbf{1}\{D_i^* > 0\}`$ (the slide prints $`D_i^* = \mathbf{1}\{D_i > 0\}`$), and $`Y_i = \beta_0 + \beta_1 D_i + \varepsilon_{i2}`$, $`Z_i \perp (\varepsilon_1, \varepsilon_2)`$ (the index = expected net utility of choosing one treatment over the other) — bridging the LATE and structural traditions. Most IVs used in economics do not come from randomized experiments but are usually *natural experiments*, and estimation is usually by 2SLS (review: Baiocchi, Cheng and Small, 2014). The LATE framework exposes when 2SLS does *or does not* recover the LATE: with a **conditionally-valid IV** and homogeneous effects, 2SLS is generally **biased** for the LATE without stronger assumptions (Blandhol et al., 2025; Słoczyński, 2024); with a conditionally valid IV and **heterogeneous** effects (treatment–covariate interactions in a linear model), interacted 2SLS generally does not recover the (conditional) LATE except when $`\mathbb{E}(ZX) = e(X)X`$ is **linear in $`X`$** (as slide 37 prints it, without defining $`e(X)`$) — iff $`Z`$ is completely randomized or $`X`$ is all-categorical (Zhao, Ding and Li, 2025; Chen, 2025); with **clustered** data, clustered 2SLS (cluster fixed effects in both stages) is consistent for the LATE under homogeneous clusters but estimates a weighted average of cluster-specific LATEs under heterogeneous clusters, where canonical 2SLS has **no causal interpretation** (Zhao, Ding and Li, 2026; cluster-robust SEs, Liang and Zeger, 1986).

**Sources of instruments (slides 39–42).** Economics: **quarter/half of birth** (affects school-entry age → compulsory-schooling years → income), **tobacco tax** (→ price → smoking → health), more in Angrist and Pischke (2008 on slide 39, 2009 in the deck's reference list). Health: randomized-encouragement designs, distance to specialty care (McClellan), calendar time / guideline changes, insurance plan, **preference-based IVs** (regional/hospital/physician practice patterns — but risk a direct effect and clustering), and **Mendelian randomization** — genetic variants as instruments for an exposure (random assortment of alleles, conditional on the parents' genes), with caveats: single-allele effects that are often too small (multiple **weak instruments**), confounding via **population stratification**, **linkage**, and direct effects through **pleiotropy**.

## Identification

IV identifies a causal effect **without** unconfoundedness, instead invoking the instrument's three structural properties (relevance, randomization/ignorability of $`Z`$, exclusion restriction). In the potential-outcomes framing, A1–A5 identify the **CACE/LATE** as the ratio $`\tau^{ITT}_Y/\tau^{ITT}_D`$ — a *local* effect, defined only on the (latent) complier subpopulation, not the full-population ATE. The **ITT** is identified by randomization of $`Z`$ (it needs neither ER nor monotonicity). Key identification facts: monotonicity removes defiers; ER zeroes the never-/always-taker ITT effects; monotonicity with randomization identifies the compliance proportions, and all five assumptions together identify the complier effect. Without ER or monotonicity, one can still obtain bounds, often too wide to be informative. The Vytlacil (2002) equivalence shows this PO identification coincides with a nonparametric version of the econometric latent-index model.

## Results

A teaching deck; one fully-worked empirical example.

- **Vitamin A supplementation (slides 33–34; Sommer and Zeger, 1991).** Effect of vitamin-A supplements on infant mortality in Indonesia; supplements randomized to **villages**, with **one-sided** noncompliance (no control-arm unit received supplements; total $`N = 23{,}682`$). By $`(Z = \text{assignment}, W = \text{supplement received}, Y = \text{survival})`$ cell, the counts are: $`(0,0,\text{died}) = 74`$, $`(0,0,\text{survived}) = 11{,}514`$, $`(1,0,\text{died}) = 34`$, $`(1,0,\text{survived}) = 2385`$, $`(1,1,\text{died}) = 12`$, $`(1,1,\text{survived}) = 9663`$. Then

```math
\hat\tau^{ITT}_Y = \frac{34 + 12}{34 + 12 + 2385 + 9663} - \frac{74}{74 + 11514} = -0.00258, \quad \hat\tau^{ITT}_D = \frac{12 + 9663}{34 + 2385 + 12 + 9663} = 0.79998,
```

```math
\hat\tau^{\text{CACE}} = \hat\tau^{ITT}_Y / \hat\tau^{ITT}_D = -0.00258 / 0.79998 = -0.00323.
```
The ITT statistic is computed on the **mortality** (death-rate) scale (the numerators are the death counts), so the negative signs mean vitamin-A *assignment* lowered infant mortality by ~0.26 percentage points, and, among compliers, by ~0.32 percentage points (the CACE, read as the effect of *receipt* under the further assumption of slide 29); $`\hat\tau^{ITT}_D = 0.80`$ estimates the complier proportion (one-sided, so $`= \Pr(D=1 \mid Z=1)`$).

## Figures

> The pictures from the slides and labs of this lecture course are not shown in this public edition, because they are teaching material of the course and carry no open licence that we found. The captions are kept, and the originals can be seen through the [course page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html).

The figure slides are noted: the IV DAG ($`Z \to D \to Y`$, $`U \to D`$, $`U \to Y`$; slide 3), the Angrist–Pischke (2009, p. 190) "forbidden regression" **text excerpt** (slide 12 — a quoted prose-plus-equations passage, not a diagram), and the compliance-type $`2 \times 2`$ table (slide 22, reproduced in prose under §Methods). The Sommer–Zeger data table (slide 34) is reproduced under §Results.

### Slide 3
*STA 640, Chapter 6.1, slide 3. Slide title: "Instrumental Variables: DAG". The slide gives no source.* (figure not shown)

## Limitations

- **The LATE is local.** The CACE applies only to the **latent complier** subpopulation — a group whose members cannot all be told apart in the data (the type "is not observed on all units", slide 22) and which may not be representative; if the types are found to differ substantially, it is much less plausible that the complier effect is indicative of the effects for the others (slide 32).
- **Dependence on the exclusion restriction and monotonicity.** Without either, one can still obtain nonparametric bounds, but these are often too wide to be informative (slide 30). The IV must be genuinely randomized/ignorable and have no direct outcome path.
- **Weak instruments.** For a binary treatment and IV, the deck requires a positive correlation of the two, "usually the higher correlation the better" (slide 16), and lists Bound, Jaeger and Baker (1995) on weak instruments among its references (slide 43). In Mendelian randomization the effect of a single allele is often too tiny, with multiple weak IVs as a potential problem (slide 42).
- **2SLS is model-tied and fragile.** The econometric 2SLS rests on an OLS, homogeneous-effect, randomized-IV model; under conditionally-valid IVs (with homogeneous or heterogeneous effects) or heterogeneous clusters it generally does **not** recover the LATE without extra conditions (slides 14, 36–38), and nonlinear naive plug-ins are "forbidden".
- **MR-specific threats.** Population stratification, linkage, and pleiotropy can each violate the IV assumptions in Mendelian randomization (slide 42).

## Connections

Companion vault pages already present:

- [src-li-2024-sta640-ch05-sensitivity-analysis](src-li-2024-sta640-ch05-sensitivity-analysis.md) — the alternative when unconfoundedness is doubtful: sensitivity analysis bounds the bias *assuming* confounding, whereas IV *side-steps* unmeasured confounding via a valid instrument.
- [src-li-2024-sta640-ch03-1-observational-outcome-regression](src-li-2024-sta640-ch03-1-observational-outcome-regression.md) — the unconfoundedness whose failure motivates IV; IV needs no unconfoundedness but instead the instrument's exclusion restriction and ignorability.
- [src-li-2024-sta640-ch02-1-rct-fisher-neyman](src-li-2024-sta640-ch02-1-rct-fisher-neyman.md) and [src-li-2024-sta640-ch02-2-rct-covariate-adjustment](src-li-2024-sta640-ch02-2-rct-covariate-adjustment.md) — the randomized assignment that, under noncompliance, *becomes* the instrument; the ITT estimand here is the RCT's assignment effect.
- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) — the unmeasured confounding ($`U \to D`$, $`U \to Y`$) that the IV design is built to overcome.

Forward-references in prose:

- Chapter 6.2 (principal stratification) generalizes the compliance-type / latent-subgroup idea (Frangakis and Rubin, 2002) to general post-treatment confounding; the Mendelian-randomization material connects to the broader instrumental-variable / genetic-epidemiology literature.

## Common confusions

Per CLAUDE.md § Disambiguation Dictionary (Tier 1 Q4):

- **ITT vs Per-protocol** — a point that the deck makes in its "[b]ig aside on noncompliance" (slide 18) and on slide 19: **ITT** (compare by *assignment* $`Z`$, ignoring compliance) preserves randomization and validly estimates the *assignment* effect (effectiveness); **per-protocol** (drop non-compliers) is **invalid** because compliance is self-selected. The IV/CACE recovers the *treatment-received* effect for compliers (under the further exclusion restriction of slide 29) without either naive analysis.
- **Exclusion restriction vs no horizontal pleiotropy** — the IV **exclusion restriction** (the instrument affects $`Y`$ only through $`D`$) is **closely related** to what, in **Mendelian randomization**, is called **no horizontal pleiotropy** (the genetic variant has no outcome path except through the exposure): the latter is the MR-specific instantiation of the general IV exclusion restriction, not a strictly identical condition (the deck has neither the term nor the distinction; slide 16 gives the restriction, slide 42 a "potential direct effect through pleiotropy").

Deck-internal distinctions worth flagging:

- **LATE/CACE vs ATE** — the IV estimand is the **complier-local** effect, not the population ATE; the two coincide, for example, under homogeneous effects (or a constant-effect structural model), but not in general (this wiki's reading; the deck does not compare the two). "IV estimates the LATE" is not "IV estimates the ATE".
- **Effectiveness vs efficacy** — assignment effect (ITT, policy/population level) vs. treatment-received effect (CACE under the further assumption of slide 29, clinical/individual level); randomized experiments are usually designed to study efficacy, but "noncompliance and other complications render this difficult" (slide 20).
- **2SPS vs 2SRI** — with a binary treatment, plugging a logistic-predicted $`\hat D`$ into the second stage (2SPS) is a *forbidden regression* and inconsistent for $`\beta_1`$ of the linear IV model; **2SRI** (include the first-stage residual) is a correct way (slide 13).
- **Compliance type vs observed treatment** — the latent type $`S = (D(0), D(1))`$ is a *baseline* characteristic; the *observed* $`(Z, D)`$ cells are mixtures of types, which monotonicity resolves in part (slides 22, 23, 26).

## Quotes

> "Both approaches [per-protocol and as-treated] are invalid." (slide 18, on naive noncompliance analyses)

> "CACE is a ratio of two causal effects (effect of Z on Y, and Z on D), equivalent to the IV estimand when the random assignment is viewed as an instrument" (slide 29)

> "Effectiveness: the effect of a treatment work [sic] in practice"; "Efficacy: the effect of a treatment in ideal situations" (slide 20; "work" is in the slide verbatim)

## Open Questions

- **Estimand field set to `[ITT, LATE]` (an array).** The deck genuinely **co-primaries two** estimands: the **ITT** (effect of *assignment* — effectiveness, valid under randomization alone) and the **LATE/CACE** (effect for compliers, the IV estimand), with the central identification result $`\tau^{\text{CACE}} = \tau^{ITT}_Y / \tau^{ITT}_D`$ tying them together (slides 19–20, 25, 29). Both are values in the schema `estimand` enum, so a YAML array is used per the v2.6 multiplicity rule; `LATE` is the headline IV estimand and `ITT` its co-developed companion.
- **Vitamin A ITT computed on the mortality scale.** Slide 34's $`\hat\tau^{ITT}_Y = -0.00258`$ uses the **death** (not survival) counts in the numerators, so the displayed statistic is the infant-**mortality** difference even though the data table column is labelled "Survival"; the negative sign correctly indicates a protective effect of vitamin-A assignment. Transcribed verbatim with the scale clarified.
- **Many recent (2024–2026) arXiv / forthcoming citations.** The "complex settings" slides cite **Blandhol et al. (2025)**, **Słoczyński (2024)**, **Chen (2025)**, and **Zhao, Ding and Li (2025, 2026)** — current working papers / forthcoming articles consistent with this deck's 2026-03-18 authoring date (the course is an evolving multi-year deck set). All resolve to the slide-45 reference list; transcribed as given.
- **Notation: assignment vs treatment-received symbols.** The deck uses $`Z`$ for the instrument/assignment and $`D`$ for the treatment received in the noncompliance sections (with $`W`$ for supplement received in the vitamin-A table); the econometric section writes the endogenous treatment as $`D`$ throughout. This page uses $`Z`$ (instrument/assignment) and $`D`$ (treatment received), matching the potential-outcomes slides.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-07-03 — [hardening-sweep] W2 Tier-B (Fable5 engagement plan §4; STA 640 deck cross-check, ADR-0009, audit-only). 1 CONFIRMED provenance fix in `## Results`: the vitamin-A citation "(slides 33–34; Sommer and Zeger, 1991, **Table 23.1**)" carried a table number that appears **nowhere in the deck** (slides 33–34 attribute the data only to "Sommer and Zeger, 1991, Stat in Med", with no table label) and that misattributes an object to the wrong source — Sommer & Zeger (1991) is an 8-page *Statistics in Medicine* paper (10(1):45–52) with no "Table 23.1"; that numbering belongs to the Imbens & Rubin (2015) textbook (Ch 23, IV), which this page does not cite. Removed the spurious ", Table 23.1" so the citation matches what the deck attributes. Out-of-source addition → beyond-cosmetic; `last_updated`→2026-07-03. Page stays `ai-verified` (ADR-0006: flagged, not demoted); queued stale-reverify. Report `_meta/audit-reports/2026-07-03-hardening-sweep-w2-tierB.md`.

</details>
