---
title: "STA 640 — Chapter 3.6: Non-binary treatments"
type: source
tags: [slides, STA640, fan-li, duke, observational, multiple-treatments, generalized-propensity-score, GPS, dose-response, overlap-weights, continuous-treatment, ordinal-treatment, ATE]
created: 2026-06-25
last_updated: 2026-12-27
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-25
audited_by: opus-confirming-audit-v1
cross_model_verified_by: codex(GPT-6)
cross_model_verified_on: 2026-12-24
sources: [li2024sta640causalinference]
citation_key: li2024sta640causalinference
study_design: textbook-chapter
paradigm: Rubin
estimand: ATE
url: https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html
deck_chapter: "3.6"
deck_title: "Non-binary Treatments"
deck_pages: 63
deck_authored: 2024-02-20
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-24 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html)

# STA 640 — Chapter 3.6: Non-binary treatments

## TL;DR

This deck (Chapter 3.6) generalizes the propensity-score machinery from binary to **non-binary treatments** — **nominal** (unordered categories), **ordinal** (ordered levels/doses), and **continuous** treatments. The unifying device is the **generalized propensity score (GPS)** (Imbens, 2000): for $`J`$ nominal treatments, $`e_j(x) \equiv \Pr(Z_i = j \mid X_i = x)`$ (each unit has $`J`$ GPSs summing to 1), and for continuous treatments the conditional **density** $`r(t, x) = f_{T|X}(t \mid x)`$ (Hirano and Imbens, 2004). The most common estimands are **pairwise** comparisons $`\tau_{j,k} = \mathbb{E}[Y(j) - Y(k)]`$ (Lechner, 2001), the ATE being **transitive** while subpopulation ATTs generally are not. The GPS is a **balancing score** $`\mathbf{1}\{Z=j\} \perp\!\!\!\perp X \mid e_j(X)`$, and under **weak unconfoundedness** $`Y(j) \perp\!\!\!\perp \mathbf{1}\{Z=j\} \mid X`$ (Imbens, 2000, weaker than the *joint* strong unconfoundedness) it reduces dimension — though, crucially, in general **no single scalar score** makes all potential outcomes jointly independent of the treatment, so the binary PS's full convenience does not carry over. The deck's research contribution (Li and Li, 2019) extends the **balancing-weights** framework to $`J`$ treatments and derives the **generalized overlap weights** $`w_j(X) \propto \frac{1/e_j(X)}{\sum_{l=1}^J 1/e_l(X)}`$ (from the tilting function that is the harmonic mean of the propensities, proportional to $`e(1-e)`$ for $`J=2`$), which under homoscedasticity minimize the total asymptotic variance across all pairwise comparisons, are **strictly bounded between 0 and 1**, and target the **pairwise ATO** (clinical-equipoise) population — in a simulation outperforming IPW with and without trimming, even under lack of overlap; overlap is *much* harder to satisfy with many treatments. Parallel GPS-based **matching** (Yang et al., 2016) and **subclassification** (Huang et al., 2005) are covered, plus **ordinal** treatments (proportional-odds GPS, the **p-function** / single balancing scalar) and **continuous** treatments (the causal **dose-response function** $`\mu(t) = \mathbb{E}[Y(t)]`$; regression and IPW on the GPS; the **global-vs-local overlap** problem and the **incremental treatment effect** of Rothenhäusler and Yu, 2019). Practical guide: continuous-treatment causal inference is hard (extrapolation-reliant, overlap near-impossible) — **coarsen a continuous treatment to ordinal categories.**

## Background

This is Chapter 3.6 of STA 640 (Fan Li, Duke), extending the propensity-score methods of the earlier Chapter 3 decks (weighting, matching, subclassification; defined for a binary $`Z`$) to treatments that are **nominal categorical** (e.g. comparing several physicians or three medications — no ordering), **ordinal** (scales like never/sometimes/always; doses low/medium/high), or **continuous** (which can always be discretized into ordinal doses). The motivating difficulty throughout: **overlap is much harder to satisfy** with multiple treatments, and the scalar-propensity-score convenience of the binary case does not fully transfer. The slides print no authoring date and no course URL, so the `deck_authored` and `url` values in the frontmatter are not verified against the deck.

## Methods

Notation: units $`i = 1, \dots, n`$; nominal treatment $`Z \in \mathcal{Z} = \{1, \dots, J\}`$ (binary is $`J=2`$, $`\mathcal{Z} = \{0,1\}`$); the multinomial indicator $`T_i = (T_{i1}, \dots, T_{iJ})`$ with $`T_{ij} = 1`$ iff $`Z_i = j`$; potential outcomes $`Y_i(j)`$ for $`j \in \mathcal{Z}`$; observed $`Y_i = Y_i(Z_i)`$; pre-treatment covariates $`X`$.

### Nominal treatments

**Estimands — pairwise comparisons (slides 4–5; Lechner, 2001, as printed on slide 4; the deck's reference list has only a Lechner, 2002).** The most common estimands are pairwise: the **ATE** between $`j`$ and $`k`$ for all units, $`\tau_{j,k} = \mathbb{E}[Y(j) - Y(k)]`$ (equivalently the group means $`\mu(j) = \mathbb{E}[Y(j)]`$); the **ATT** between $`j`$ and $`k`$ for units in $`j`$ and $`k`$, $`\tau_{j,k}^{(j,k)} = \mathbb{E}[Y(j) - Y(k) \mid Z \in \{j, k\}]`$; and the ATT for units in $`j`$, $`\tau_{j,k}^{(j)} = \mathbb{E}[Y(j) - Y(k) \mid Z = j]`$. **Transitivity:** the all-units ATE is transitive ($`\tau_{1,3} = \tau_{1,2} + \tau_{2,3}`$), and the referent-fixed ATT is transitive, but the general subpopulation ATT is **not** — because the target population changes across pairwise comparisons.

**Assumptions (slides 6–7).** SUTVA; **overlap** $`0 < \Pr(Z = j \mid X) < 1`$ for all $`j`$ (much harder with many treatments); and unconfoundedness in two versions — **strong** (joint) $`\{Y(1), \dots, Y(J)\} \perp\!\!\!\perp Z \mid X`$, vs. **weak unconfoundedness** (Imbens, 2000) $`Y(j) \perp\!\!\!\perp \mathbf{1}\{Z=j\} \mid X`$ for each $`j`$ separately. Weak unconfoundedness is *weaker* (it requires conditional independence only for each potential outcome, not joint independence) and suffices to identify the group means (slide 12).

**Generalized propensity score (slides 8–11; Imbens, 2000).** The GPS is $`e_j(x) \equiv \Pr(Z_i = j \mid X_i = x)`$; each unit has $`J`$ GPSs $`\mathbf{e} = \{e_1, \dots, e_J\}`$ with $`\sum_{j=1}^J e_j(x) = 1`$ (in practice $`J-1`$ scores are adequate to characterize a unit, "but not fewer"). Its properties: under **strong** unconfoundedness, $`\{Y(1), \dots, Y(J)\} \perp\!\!\!\perp Z \mid (e_1(X), \dots, e_{J-1}(X))`$ — but the balancing score is a **vector** of dimension growing with $`J`$, and, without additional assumptions, *there is in general no scalar function $`b(X)`$ such that* $`(Y(1), \dots, Y(J)) \perp\!\!\!\perp Z \mid b(X)`$, "suggesting that the advantages of the propensity score approach do not carry over to the multiple treatments" (slide 9). For each treatment separately, however, the GPS has the **balancing property** $`\mathbf{1}\{Z = j\} \perp\!\!\!\perp X \mid e_j(X)`$ and, under **weak** unconfoundedness, gives the **dimension reduction** $`Y(j) \perp\!\!\!\perp \mathbf{1}\{Z=j\} \mid e_j(X)`$ (weak unconfoundedness given $`X`$ implies it given the *scalar* $`e_j(X)`$, for each $`j`$). Estimate the GPS by multinomial logistic/probit, pairwise binary PS, or generalized boosted models (McCaffrey et al., 2013, `twang`).

**Weighting (slides 12–26, 31).** Under weak unconfoundedness, $`\mathbb{E}_x\{\mathbb{E}[Y\,\mathbf{1}\{Z_i=j\}/e_j(x)]\} = \mathbb{E}[Y(j)]`$, so the **IPW** group-mean estimator is the weighted average $`\hat{\mathbb{E}}[Y(j)] = \frac{\sum_{i: Z_i=j} Y_i/e_j(X_i)}{\sum_{i: Z_i=j} 1/e_j(X_i)}`$ (Robins et al., 2000; Feng et al., 2012, the year of the reference list; slide 12 prints 2011, and prints the index of the denominator's sum as $`Z_i = j_k`$, presumably a slip for $`Z_i = j`$). IPW is again fragile to extreme weights — worse with multiple treatments — and trimming can lose much of the sample, while optimal trimming yields an ambiguous target population. A possible remedy (**Li and Li, 2019**) extends the **balancing-weights** framework: with a tilting function $`h(X)`$ defining target density $`g(x) \propto f(x)h(x)`$, the balancing weights $`w_j(X) \propto h(X)/e_j(X)`$ balance covariate distributions across all groups. The tilting-function menu generalizes the binary table:

| Target population | $`h(X)`$ | Weights $`\{w_j(X), j \in \mathcal{Z}\}`$ |
|---|---|---|
| Combined | $`1`$ | $`\{1/e_j(X)\}`$ |
| Treated ($`j'`$th group) | $`e_{j'}(X)`$ | $`\{e_{j'}(X)/e_j(X)\}`$ |
| Trimmed combined | $`\mathbf{1}\{X \in C\}`$ | $`\{\mathbf{1}\{X \in C\}/e_j(X)\}`$ |
| Matching | $`\min_{1 \le l \le J}\{e_l(X)\}`$ | $`\{\min_l\{e_l(X)\}/e_j(X)\}`$ |
| Overlap | $`1/\sum_{l=1}^J 1/e_l(X)`$ | $`\big\{\frac{1/e_j(X)}{\sum_{l=1}^J 1/e_l(X)}\big\}`$ |

The **generalized overlap weights** $`w_j(X) \propto \frac{1/e_j(X)}{\sum_{l=1}^J 1/e_l(X)}`$ (slides 20–21: the tilting $`\tilde h(X) \propto 1/\sum_l 1/e_l(X)`$ minimizes the **total asymptotic variance** of the weighting estimators across all pairwise comparisons under homoscedasticity; for $`J=2`$ it is proportional to $`e(1-e)`$) are **strictly bounded between 0 and 1**, robust to extreme propensities, continuously down-weight the tails (a smooth alternative to trimming), and target the **pairwise ATO** (the most-overlap, clinical-equipoise subpopulation), with a tilting function that is maximal where $`e_j(X) = 1/J`$ for all $`j`$. Balance is checked by the (weighted) **population standardized difference (PSD)** and **absolute standardized difference (ASD)**, and a closed-form **sandwich variance** is available for the pairwise ATO estimator when the GPS is estimated by multinomial logistic regression (with the generalized overlap weights *not* giving exact balance when $`J \ge 3`$).

**Matching and subclassification (slides 34–38).** GPS-based **matching** (Yang et al., 2016): match each unit that did not receive $`j`$ on the scalar $`e_j(X)`$, to impute its $`Y_i(j)`$ from the nearest unit receiving $`j`$ — dimension reduction, closed-form variance, but in general less efficient than generalized overlap weights and not robust to extreme GPSs (matching on the whole vector of GPSs "seems to get you right back into the hole", slide 34). **Subclassification** (Huang et al., 2005): subclass into quintiles of each treatment's PS, remove non-overlap, combine subclass estimates, and shrink across levels with a Stein estimator; less prone to extreme GPS but the overlap region often shrinks fast as $`J`$ grows.

### Ordinal treatments (slides 39–43)

Ordinal treatments can be viewed as "in-between" nominal and continuous; estimands are pairwise (especially adjacent-level) comparisons and dose-response functions. All GPS-based nominal methods apply, but ignoring the ordering loses information. A standard model for the GPS is the **proportional-odds (cumulative-logit) model**, $`\operatorname{logit}(\Pr(Z < j \mid X)) = \alpha_j - \beta'X`$ for $`j = 1, \dots, J-1`$ (eq. 1, as printed on slide 40; with levels $`1, \dots, J`$ the event $`Z < 1`$ is empty, so $`Z \le j`$ is presumably meant). The balancing-weights framework applies directly — the estimand is specified by the contrast vector $`a`$ (e.g. quadratic contrasts, weighted average of unit increases, or the cumulative effect of the maximum dose). An alternative is the **p-function** (Imai and van Dyk, 2004): under strong unconfoundedness and model (1) the linear predictor (not the GPS itself) is a **scalar balancing score**, so subclassifying/weighting/matching on that single scalar balances all covariates; given model (1), outcome differences between units with different $`Z`$ but equal $`\beta'X`$ are unbiased for causal effects at that $`\beta'X`$ (Joffe and Rosenbaum, 1999); estimate by subclassing on the p-function, computing within-class effects, and taking their weighted average. The deck also names dichotomizing the treatment at a cutoff: this is subject to loss of information, sensitivity to the choice of cutoff and violation of SUTVA, and is "[n]ot recommended unless for particular reasons" (slide 43).

### Continuous treatments (slides 44–59)

The estimand is the causal **dose-response function (DRF)** $`\mu(t) = \mathbb{E}[Y_i(t)] = \mathbb{E}_x[Y(t) \mid X = x]`$, $`t \in \mathcal{T} = [t_0, t_1]`$ (the second expression is as printed on slide 44; the wiki reads it as the **covariate-averaged** potential-outcome mean — the law of total expectation over $`X`$ — *not* the conditional-on-observed-treatment mean $`\mathbb{E}[Y(t) \mid T = t]`$; the notation switches treatment from $`Z`$ to $`T`$ to emphasize continuity). The **GPS** (Hirano and Imbens, 2004) is the conditional **density** $`r(t, x) = f_{T|X}(t \mid x)`$, evaluated at the observed treatment, $`R = r(T, X)`$; its balancing property, as printed on slide 45, is $`X_i \perp\!\!\!\perp \mathbf{1}\{T_i = t\} \mid r(t, X_i)`$ (in words on slide 49: within strata of the GPS, the "probability" of $`T = t`$ does not depend on the value of $`X`$), and **bias removal** (the theorem of slide 47): if assignment is weakly unconfounded given $`X`$, it is so given the scalar $`r(t, X)`$, with $`\mu(t) = \mathbb{E}[\mathbb{E}\{Y \mid T = t, R = r(t, X)\}]`$.
- **Regression estimation (Hirano and Imbens, 2004; slides 48–52):** (1) estimate the GPS (e.g. $`T \mid X \sim N(\beta_0 + \beta_1 X, \sigma^2)`$) and check overlap and balance (regress each covariate on $`T`$ and the GPS; the $`T`$ coefficient should be insignificant — Imai and van Dyk, 2004; for complex models the slide has a likelihood-ratio test that compares the models $`X \sim T`$ and $`X \sim T + R`$, Flores et al., 2012); (2) model $`\mathbb{E}[Y \mid T = t, R = r]`$ (e.g. a quadratic-in-$`t`$, quadratic-in-GPS, interaction specification); (3) average over units to get $`\mu(t)`$. The parametric specification is often too rigid (Bia et al., 2013); semiparametric local-linear/kernel models (Flores et al., 2012; Newey, 1994) are a more flexible proposal.
- **IPW estimation (slide 53):** Flores et al. (2005) give an expression for $`\mu(t)`$, and Flores et al. (2012) base a GPS-based weighting method on it; normalized/stabilized weights help substantially (Zhao et al., 2020).
- **Global vs. local overlap (slides 56–59).** The DRF is a **global** estimand requiring every unit to be assignable to **any** dose — often implausible (lowest-dose and highest-dose patients may be incomparable), and global overlap is "practically impossible", and DRF estimates are often unstable. A **local overlap** / **local unconfoundedness** version restricts to a small neighbourhood $`[t - \delta, t + \delta)`$ and asks, for every dose $`t`$ (local overlap also for any small $`\delta`$), only that a nonzero-measure region of the covariate space exists in which it holds (slide 57); the corresponding local estimand is the **incremental treatment effect** $`\tau(t) = \mathbb{E}[Y'(t)]`$ (the effect of an infinitesimal shift intervention; Rothenhäusler and Yu, 2019), identifiable, given first-order smoothness of $`Y'(t)`$, as $`\mathbb{E}[Y'(t) \mid T = t, X = x] = \partial_t\,\mathbb{E}(Y \mid T = t, X = x)`$ (the identity printed on slide 58, which is conditional on $`T = t`$ and $`X = x`$) — but **not transitive** (the target population differs at each dose). **Practical guide:** be cautious estimating a full causal DRF (the deck reports from simulations by Zhao et al., 2020, that all PS-based methods are generally biased, slide 55); the instructor's recommendation is to **coarsen a continuous treatment to ordinal categories.**

**Software.** The propensity-score weighting methods for nominal treatments shown before slide 33 (with balance check, diagnostics, closed-form variance) are in the R package **`PSweight`** (Zhou et al., 2020).

## Identification

Identification rests on **SUTVA + overlap + (weak) unconfoundedness**, generalized to $`J`$ treatments. The key identification results are: (i) **weak unconfoundedness** (Imbens, 2000) suffices to identify each group mean $`\mathbb{E}[Y(j)]`$ (joint/strong unconfoundedness is not required); (ii) the GPS is a **balancing score** and reduces $`X`$ to the scalar $`e_j(X)`$ *per treatment* — but, unlike the binary case, there is in general **no single scalar given which all potential outcomes are jointly independent of the treatment** when $`J \ge 3`$; (iii) for continuous treatments, weak unconfoundedness given $`X`$ transfers to the scalar GPS density $`r(t, X)`$ (Hirano and Imbens, 2004), identifying the DRF; (iv) when global overlap fails, **local overlap + local unconfoundedness**, with first-order smoothness of $`Y'(t)`$, identify the **incremental** (infinitesimal-shift) effect instead of the global DRF (Rothenhäusler and Yu, 2019). The wiki's summary: **overlap is the binding constraint** as the treatment space grows.

## Results

A teaching deck; the two tables below come from one simulated example and one case study on survey data.

- **Simulation (slides 27–28).** $`J = 3`$ groups, $`n = 1500`$; true GPS via multinomial logistic, linear outcome model, both adequate-overlap and lack-of-overlap settings. Estimating the three pairwise effects $`\tau_{1,2}, \tau_{1,3}, \tau_{2,3}`$:

  | | Abs. Bias $`\tau_{1,2}`$ | $`\tau_{1,3}`$ | $`\tau_{2,3}`$ | RMSE $`\tau_{1,2}`$ | $`\tau_{1,3}`$ | $`\tau_{2,3}`$ | 95% Cov. $`\tau_{1,2}`$ | $`\tau_{1,3}`$ | $`\tau_{2,3}`$ |
  |---|---|---|---|---|---|---|---|---|---|
  | IPW | 0.19 | 0.02 | 0.17 | 1.04 | 0.61 | 1.16 | 0.79 | 0.88 | 0.91 |
  | IPW (Trim) | 0.03 | 0.01 | 0.01 | 0.38 | 0.28 | 0.47 | 0.93 | 0.90 | 0.91 |
  | Overlap | 0.01 | 0.01 | 0.003 | 0.28 | 0.23 | 0.35 | 0.95 | 0.94 | 0.94 |

  The **generalized overlap weights** give small bias, the largest efficiency (smallest RMSE), and nominal 95% coverage — **even under lack of overlap**, as the slide puts it (it does not say which of the two overlap settings the table shows); IPW shows large RMSE and under-coverage (0.79 for $`\tau_{1,2}`$).
- **Case study — racial disparity in medical expenditure (slides 29–32; Le Cook et al., 2010).** A *descriptive* (race is non-manipulable) multi-group comparison on the 2009 Medical Expenditure Panel Survey (9830 non-Hispanic Whites, 4020 Blacks, 1446 Asians, 5150 Hispanics), GPS by multinomial logistic on 25 covariates. Estimated differences in yearly medical expenditure (dollars), estimate (CI):

  | | White–Asian | White–Black | White–Hispanic |
  |---|---|---|---|
  | IPW | 2402 (530, 4274) | 908 (505, 1311) | 719 (129, 1309) |
  | IPW (Trim) | 1335 (671, 1999) | 1148 (781, 1515) | 1257 (804, 1711) |
  | Overlap | 1160 (660, 1661) | 886 (518, 1253) | 1221 (849, 1593) |

  An extreme weight in IPW: one Asian subject (a 78-year-old woman, BMI 55.4, $`e_{\text{Asian}}(X) \approx 0`$) carries **over 30%** of the Asian weight; the White–Asian IPW estimate (2402) has a very wide CI, while the overlap-weight estimates have narrower CIs than the IPW ones. Optimal trimming excludes 2125 Whites, 44 Asians, and 1001 [the per-group breakdown runs off the slide's lower edge].
- **Other case studies (named, not tabulated):** physician asthma-care profiling via GPS subclassification (Huang et al., 2005; 20 physicians as treatment levels; Morris's 1983 standard errors); and the Job Corps length-of-exposure continuous-treatment study (Flores et al., 2012, earnings outcome).

## Figures

> The pictures from the slides and labs of this lecture course are not shown in this public edition, because they are teaching material of the course and carry no open licence that we found. The captions are kept, and the originals can be seen through the [course page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html).

The figure slides are noted:

- **Optimal-tilting ternary plot (slide 23).** For $`J = 3`$, $`\tilde h(X)`$ plotted over the 2-D probability simplex — peaking at the centroid $`e = (1/3, 1/3, 1/3)`$ (most overlap) and vanishing over the *entire* simplex boundary (not only at the corners but along every edge), since the harmonic mean $`\tilde h(X) \propto 1/\sum_l 1/e_l(X)`$ tends to zero when any component does (the wiki's reading of the formula) — so an edge midpoint such as $`(0, 1/2, 1/2)`$ (with $`e_1 = 0`$) is also zero, not intermediate; $`\tilde h`$ is positive only in the interior.
- **GPS density plots (slides 27, 30).** Simulated GPS densities by treatment group, and the four racial-group estimated-GPS densities (White/Asian/Black/Hispanic) for the case study.
- **Balance plots (slide 31).** Max PSD and max ASD across Unweighted / IPW / IPW-TM / G-MW / G-OW, showing generalized overlap weights do *not* attain exact balance when $`J \ge 3`$ under a multinomial-logistic GPS.
- The two numeric tables (slides 28, 32) are reproduced in full under §Results.

### Slide 23
*STA 640, Chapter 3.6, slide 23. Slide title: "Optimal Tilting Function: Ternary Plot".* (figure not shown)

### Slide 27
*STA 640, Chapter 3.6, slide 27. Slide title: "Simulated Example".* (figure not shown)

### Slide 30
*STA 640, Chapter 3.6, slide 30. Slide title: "Racial Disparity in Medical Expenditure".* (figure not shown)

### Slide 31
*STA 640, Chapter 3.6, slide 31. Slide title: "Racial Disparity in Medical Expenditure".* (figure not shown)

## Limitations

- **Overlap is the binding constraint.** With many treatments, overlap is much harder to satisfy; for continuous treatments, *global* overlap is "practically impossible"; the deck reads the often unstable DRF estimates as evidence that its lack is very common, and names the fewer observations at each treatment level as what makes the estimation much more reliant on extrapolation (slides 6, 56, 59).
- **No single scalar score for all treatments jointly.** When $`J \ge 3`$ there is in general no single scalar given which all potential outcomes are jointly independent of the treatment (slide 9); adjustment uses either the scalar $`e_j(X)`$ for each treatment separately (slide 10) or the vector of GPSs (slide 9), and matching on the whole vector of GPSs brings back the curse of dimensionality (slide 34).
- **IPW is even more fragile.** Extreme weights are exacerbated by multiple treatments; one unit took >30% of a group's weight in the case study (slide 32). Trimming can lose much of the sample, and optimal trimming yields an ambiguous target population.
- **No exact balance from the generalized overlap weights for $`J \ge 3`$.** The generalized overlap weights do not give exact mean balance under a multinomial-logistic GPS once $`J \ge 3`$ (slide 31) — the binary exact-balance theorem does not generalize.
- **Continuous treatments are genuinely hard.** All PS-based DRF estimators are "generally biased", as the deck reports from simulations by Zhao et al. (2020); with local overlap and local estimands the target population changes at each dose, so that interpretation can be tricky, and the incremental treatment effect is not transitive (slides 55, 58–59).

## Connections

Companion vault pages already present:

- [src-li-2024-sta640-ch03-4-observational-ps-weighting](src-li-2024-sta640-ch03-4-observational-ps-weighting.md) (uses) — the binary balancing-weights / overlap-weights framework (attributed on that page to Li, Morgan and Zaslavsky, 2018; not cited in this deck) that this deck generalizes to $`J`$ treatments (Li and Li, 2019); for $`J = 2`$ the generalized tilting function is proportional to $`e(1-e)`$.
- [src-li-2024-sta640-ch03-2-observational-propensity-score](src-li-2024-sta640-ch03-2-observational-propensity-score.md) (uses) — the binary propensity score the GPS generalizes (Imbens, 2000; Hirano and Imbens, 2004).
- [src-li-2024-sta640-ch03-3-observational-stratification-matching](src-li-2024-sta640-ch03-3-observational-stratification-matching.md) — the matching and subclassification this deck extends to GPS (Yang et al., 2016; Huang et al., 2005).
- [src-li-2024-sta640-ch03-5-observational-doubly-robust](src-li-2024-sta640-ch03-5-observational-doubly-robust.md) — the augmentation/efficiency ideas; GPS subclassification is "[a]dvisable to combine with additional outcome regression" (slide 37).
- [ip-weighting](../methods/ip-weighting.md) (uses) — IPW, generalized here to nominal/ordinal/continuous treatments (Robins et al., 2000; Feng et al., 2012; Flores et al., 2012).
- [src-li-2024-sta640-ch03-1-observational-outcome-regression](src-li-2024-sta640-ch03-1-observational-outcome-regression.md) — the strong-ignorability foundation, here split into strong vs. weak unconfoundedness.
- [src-petersen-2010-positivity-assumption-violations](src-petersen-2010-positivity-assumption-violations.md) — the overlap/positivity that becomes the central obstacle as the treatment space grows.

Forward-references in prose:

- The continuous-treatment / incremental-effect material connects to the course's longitudinal time-varying-treatment material (a vault cross-reference; the deck itself names no later chapter) and the marginal-structural-model lineage (Robins et al., 2000) cited for the nominal IPW estimator.

## Common confusions

Per CLAUDE.md § Disambiguation Dictionary (Tier 1 Q4):

- **PSM vs IPW** — both generalize to the GPS, but matching and subclassification group units on the GPS (matching on the vector or on the scalar $`e_j(X)`$) while weighting reweights; the deck calls weighting more convenient than GPS matching, and generalized overlap weights in general more efficient (slides 34–35).
- **ATE vs ATT** — pairwise estimands multiply with $`J`$; the deck stresses that the all-units **ATE is transitive** ($`\tau_{1,3} = \tau_{1,2} + \tau_{2,3}`$) but subpopulation **ATTs generally are not** (the target population changes across comparisons), so a set of pairwise ATTs need not be mutually compatible (slides 5, 17).

Deck-internal distinctions worth flagging:

- **Strong vs weak unconfoundedness** — both are conditional on $`X`$: strong requires *joint* independence of all potential outcomes from $`Z`$; weak requires only the independence of $`Y(j)`$ from $`\mathbf{1}\{Z=j\}`$ for each $`j`$ separately. Weak is sufficient to identify group means and is what the GPS dimension-reduction property rests on (slides 6–7, 10, 12).
- **GPS as probability vs density** — for nominal/ordinal treatments the GPS is a **probability** $`e_j(x) = \Pr(Z=j \mid X=x)`$; for continuous treatments it is a **density** $`r(t, x) = f_{T|X}(t \mid x)`$ (Hirano and Imbens, 2004) — the same balancing idea, a different object (slides 8, 45).
- **Global vs local overlap (and DRF vs incremental effect)** — the global DRF needs every unit assignable to every dose (often implausible); for the local estimand (incremental effect) the deck assumes local overlap and local unconfoundedness (and first-order smoothness of $`Y'(t)`$), but it is non-transitive and re-defines the target population at each dose (slides 56–59).

## Quotes

> "But the point of PS is dim reduction, matching seems to get you right back into the hole." (slide 34, on matching on the vector of GPSs)

> "My practical guide: coarsen continuous trt to ordinal categorical" (slide 59)

> "Generalized overlap weights – small bias, largest efficiency and nominal coverage – even under lack of overlap" (slide 28, the simulation take-home)

## Open Questions

- **Estimand field set to `ATE`.** The deck's reference estimand is the **pairwise ATE** $`\tau_{j,k}`$ (the spine of the nominal-treatment development), so `estimand: ATE` is retained for series consistency. The deck's *highlighted* estimands, however, fall outside the schema `estimand` enum: the **pairwise ATO** (the generalized-overlap-weight target), the causal **dose-response function (DRF)** for continuous treatments, and the **incremental treatment effect** (Rothenhäusler and Yu, 2019). Recorded as candidate schema extensions if non-binary-treatment sources recur (cf. the same ATO-not-in-enum note on ch03.4).
- **Two Li authors — "Li and Li" / "Le Cook."** The generalized-overlap-weights paper is **Li, F. and Li, F. (2019)** (two authors both surnamed Li — Fan Li of Duke and Fan Li of Yale), and the racial-disparity data reference is **Le Cook et al. (2010)** (surname "Le Cook"). Transcribed as the slides give them; flagged because the repeated "Li" and the unusual "Le Cook" are easy to mis-record.
- **Case-study trimming counts cut off (slide 32).** The slide states "Optimal trimming excludes 2125 Whites, 44 Asians, 1001 …" with the remaining per-group counts running off the slide's lower edge; the visible figures are transcribed and the truncation noted rather than guessed.
- **Reference-list year — Lechner pairwise estimands cited as 2001/2002.** The pairwise-estimand and non-transitivity results are cited in-body as "Lechner, 2001" (slides 4, 17), but the slide-60 reference list contains **Lechner, M. (2002)** (Review of Economics and Statistics). The in-text "2001" likely refers to a separate Lechner (2001) paper not in this deck's reference list; transcribed as given and flagged.
- **Further in-text vs reference-list discrepancies (deck-internal).** Consistent with the Lechner flag above: **Bia et al. (2013)** (rigid parametric DRF, slide 52) — the deck's reference list (slide 62) has only **Bia & Mattei (2008)**, *The Stata Journal*; **Flores et al. (2005)** (continuous-treatment IPW, slide 53) — the reflist (slide 63) has **Flores (2007)** (the "2012" half matches Flores et al. 2012, RESTAT); **Morris's method (1983, JASA)** (case-study SEs, slide 38) — no Morris (1983) entry in the reflist (its only 1983 JASA entry is Hansen, Madow & Tepping); and **Feng et al.** is cited "2011" in-body (slides 12, 43) but listed **2012** in the reflist (slide 60) — this page uses the reflist year **2012**. All in-text citations are transcribed as the slide *body* gives them and the mismatches recorded here.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-07-03 — [hardening-sweep] W2 Tier-B (Fable5 engagement plan §4; STA 640 deck cross-check, ADR-0009, audit-only). 1 CONFIRMED structural-label fix in `## Methods`: the generalized-overlap-weights minimum-asymptotic-variance result was labelled "**Theorem**", but the deck (Chap 3.6, slide 20) states it as "**Corollary 1**" ("Under homoscedasticity of residual variance, the ... harmonic mean of the propensities ... gives the smallest asymptotic variance of the weighted estimator"), reserving "Theorem 1" (slide 18, balancing score) and "Theorem 2" (slide 19) for distinct results. Relabelled "Theorem" → "Corollary 1" to match the deck's own formal numbering; the stated content (harmonic-mean tilting minimizes total asymptotic variance under homoscedasticity; $`J=2 \Rightarrow e(1-e)`$) was already faithful. Structural-fidelity correction → beyond-cosmetic; `last_updated`→2026-07-03. Page stays `ai-verified` (ADR-0006: flagged, not demoted); queued stale-reverify. Report `_meta/audit-reports/2026-07-03-hardening-sweep-w2-tierB.md`.

</details>
