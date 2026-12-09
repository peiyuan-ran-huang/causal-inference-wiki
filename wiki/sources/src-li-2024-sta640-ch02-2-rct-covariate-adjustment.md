---
title: "STA 640 — Chapter 2.2: Randomized experiments — covariate balance and adjustment"
type: source
tags: [slides, STA640, fan-li, duke, RCT, covariate-balance, SMD, ANCOVA, covariate-adjustment, stratification, ATE, efficiency]
created: 2026-06-25
last_updated: 2026-07-24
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
deck_chapter: "2.2"
deck_title: "Randomized Experiments: Covariate Balance and Adjustment"
deck_pages: 56
deck_authored: 2026-02-04
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-25 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-07-24, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html)

# STA 640 — Chapter 2.2: Randomized experiments — covariate balance and adjustment

## TL;DR

Randomization balances baseline covariates *only in expectation*; in any one trial — especially a small one — **chance imbalance** can arise, and a covariate that predicts the outcome (e.g., the baseline value of the outcome) then costs precision and threatens face validity. This deck is about diagnosing and correcting that imbalance. It first defines **balance diagnostics** — two flavours of standardized mean difference (the sample-size-dependent $`d_1`$, which for a continuous covariate is the two-sample $`t`$-statistic, and the scale-free $`d_2`$, a Cohen's-$`d`$ variant with the ad-hoc threshold $`0.1`$; Austin, 2011), plus Love plots, variance ratios and KS statistics. It then gives two routes to better balance. **Balance by design** (Option 1): stratified / block, paired, and re-randomized experiments, with the Fisherian (weighted strata-difference test statistic) and Neymanian (stratified estimator $`\hat{\tau}^{\text{ave}} = \sum_j \frac{N_j}{N}(\bar{Y}_{1,j} - \bar{Y}_{0,j})`$ and its variance) inference adapted to the design. **Balance by analysis** (Option 2): **covariate adjustment by regression (ANCOVA)** — and the deck's central modern message, from **Lin (2013)**: to be *guaranteed* more efficient than the unadjusted difference-in-means (and never worse), use **ANCOVA2** (a *full set of treatment–covariate interactions*) with **centered covariates**, and report **Huber–White (sandwich) standard errors** (HC2/HC3). The deep point is **model-free validity for model-based statistics**: under randomization the adjusted estimator is consistent for the ATE *even if the linear model is wrong* — a property of randomization that does **not** carry over to observational studies. Extensions cover missing covariates (Zhao and Ding, 2024: mean-impute and add missingness indicators), high-dimensional adjustment (Bloniarz et al., 2016: LASSO), and the unifying semiparametric theory (Tsiatis et al., 2008).

## Background

This is Chapter 2.2 of STA 640 (Fan Li, Duke), the second deck on randomized experiments, following the Fisher/Neyman inference of Chapter 2.1.

**Why covariates matter in an RCT (slides 2, 20).** Randomization "should" balance all baseline covariates (observed and unobserved) *on average*, but they may be imbalanced by random chance, and sometimes better balance is desired. Better balance helps in two distinct ways: it gives **more meaningful estimates** of the causal effect (internal validity), and it **increases precision** (reduces estimator variance) *when the covariates are correlated with the outcome* (the outcome is less variable among units with similar covariates). The canonical precision-relevant covariate in a clinical trial is the **baseline value of the outcome itself**. Chance imbalance in such a predictive covariate can *reduce the power* of the unadjusted estimator $`\hat{\tau}^{\text{unadj}}`$ and threaten an experiment's **face validity** (slide 20).

## Methods

For a teaching deck, this section captures the balance machinery and the two correction routes (Fan Li's notation: treatment $`Z_i`$, covariate(s) $`X_i`$, outcome $`Y_i`$, total $`N`$, arm sizes $`N_1, N_0`$).

**Balance diagnostics — standardized mean difference (slides 3–4).** First check covariate balance. The traditional **standardized mean difference (SMD)** comes in two forms (with $`\bar{X}_z`$ the group-$`z`$ covariate mean and $`s_z^2`$ the group-$`z`$ sample variance):
```math
d_1 = \frac{|\bar{X}_1 - \bar{X}_0|}{\sqrt{s_1^2/N_1 + s_0^2/N_0}}, \qquad d_2 = \frac{|\bar{X}_1 - \bar{X}_0|}{\sqrt{(s_1^2 + s_0^2)/2}}.
```
For a continuous covariate, $`d_1`$ is exactly the **two-sample $`t`$-statistic**, so it depends on sample size (the same mean difference yields a larger $`d_1`$ at larger $`N`$) and its threshold comes from a $`t`$/$`z`$ test (e.g., $`1.96`$); with large $`N`$ imbalance is *always* declared. $`d_2`$ (dropping $`N`$ from the denominator) is **scale-free**, a special case of **Cohen's $`d`$**, with the common — but admittedly ad-hoc — threshold $`\mathbf{0.1}`$ (Austin, 2011). More general / multivariate metrics: variance ratios and the Kolmogorov–Smirnov (KS) statistic; always also check higher-order terms and interactions. Balance is reported via the medical "Table 1," SMD boxplots, and **Love plots** (named after Thomas Love).

**Option 1 — balance by design (slides 9–19).** Force better balance *before* analysis.
- **Stratified (block) experiment** — partition units into $`J`$ homogeneous strata on covariate(s), then run a completely randomized trial within each stratum; ideal for important categorical (or discretized) covariates. *Fisherian inference* (slide 13) uses a weighted average of strata-specific differences as the test statistic, $`T = \sum_{j=1}^J \frac{N_j}{N}(\bar{Y}^{\text{obs}}_{1,j} - \bar{Y}^{\text{obs}}_{0,j})`$ (with $`N_j`$ the size of stratum $`j`$); the randomization distribution is built by simulating only randomizations *compatible with the design* (re-randomize within strata). *Neymanian inference* (slide 16): a general stratified estimator $`\hat{\tau} = \sum_j \lambda_j \hat{\tau}_j`$ with $`\mathbb{V}(\hat{\tau}) = \sum_j \lambda_j^2 \mathbb{V}(\hat{\tau}_j)`$; the common choice $`\hat{\tau}^{\text{ave}} = \sum_{j=1}^J \frac{N_j}{N}(\bar{Y}^{\text{obs}}_{1,j} - \bar{Y}^{\text{obs}}_{0,j})`$ has variance $`\mathbb{V}(\hat{\tau}^{\text{ave}}) = \sum_j \frac{N_j^2}{N^2}\left(\frac{s_{1,j}^2}{N_{1,j}} + \frac{s_{0,j}^2}{N_{0,j}}\right)`$. Stratifying "can only help, no harm" and adds power when strata are balanced in size; it is hard to extend to many or continuous covariates.
- **Paired experiment** — a stratified design with $`N_j = 2`$ per stratum (units matched on covariates); the test statistic / estimator is the average of within-pair differences (numerically the same as the difference of treatment-group averages). The randomization test randomizes the *sign* of each pair difference; when within-pair variability is much smaller than across-pair variability, precision gains (hence power and CI width) can be large.
- **Re-randomization** is listed as a third design option (developed elsewhere).

**Option 2 — balance by analysis: covariate adjustment (slides 11, 21–28).** Correct chance imbalance *after* randomization, to improve precision (power) — by regression adjustment, propensity-score weighting (later chapters), or model-based imputation. The **unadjusted estimator** (revisited, slide 22) $`\hat{\tau}^{\text{unadj}} = \bar{Y}_1 - \bar{Y}_0`$ equals the coefficient of $`Z`$ in `lm(Y ~ 1 + Z)`; adjusting for imbalanced covariates can reduce its variance (Fisher, 1935).
- **ANCOVA (slide 23).** Regress the observed $`Y`$ on the treatment indicator $`Z`$, the covariates $`X`$, and possibly interactions $`ZX`$; take the OLS coefficient of $`Z`$ as the adjusted ATE estimator $`\hat{\tau}^{\text{adj}}`$. Two models: **ANCOVA1** (no interactions) `lm(Y ~ Z + X)`; **ANCOVA2** (with interactions) `lm(Y ~ Z + X + ZX)`.
- **Lin (2013) key points (slide 24).** To get an ANCOVA estimator *guaranteed* more efficient than the unadjusted one, you must (1) include a **full set of treatment–covariate interactions** (i.e., use ANCOVA2), and (2) **center $`X`$** (so the OLS coefficient of $`Z`$ is directly the adjusted ATE estimator).
- **OLS covariate-adjusted estimator (slide 26).** Fit `lm(Y ~ X̃)` separately in each arm, with $`\hat{\beta}_1, \hat{\beta}_0`$ the within-arm OLS slopes; then

```math
\hat{\tau}^{\text{adj}} = \left\{\bar{Y}_1 - \hat{\beta}_1'(\bar{X}_1 - \bar{X})\right\} - \left\{\bar{Y}_0 - \hat{\beta}_0'(\bar{X}_0 - \bar{X})\right\},
```

numerically equal to the coefficient of $`Z`$ in `lm(Y ~ Z + X̃ + ZX̃)` with **centered** $`X̃`$. Asymptotically this ANCOVA2 estimator is more efficient than $`\hat{\tau}^{\text{unadj}}`$ and is the most efficient in the semiparametric family of covariate-adjustment estimators (Tsiatis et al., 2008).
- **Variance — Huber–White sandwich (slide 28).** The standard error of $`\hat{\tau}^{\text{adj}}`$ under randomization uses the **Huber–White (heteroscedasticity-consistent) sandwich** estimator $`\hat{\mathbb{V}}_{\text{adj}} = (X'X)^{-1}\big(X'\,\mathrm{diag}(\hat{\varepsilon}_1^2, \dots, \hat{\varepsilon}_N^2)\,X\big)(X'X)^{-1}`$ ($`\hat{\varepsilon}`$ the regression residuals), with HC2/HC3 generally better than HC0; the *traditional* OLS standard error is **not** justified by randomization. (R: `sandwich::vcovHC`.)

**Extensions (slides 29–33).** *Missing covariates* (Zhao and Ding, 2024, slides 30–31): the specific imputation value does not matter — just **mean-impute and include the missingness indicators as predictors**, and $`\hat{\tau}^{\text{adj}}`$ remains asymptotically more efficient than unadjusted, regardless of the covariate's missingness mechanism (MAR/MCAR/MNAR); missing *outcomes* are different — imputation quality matters a lot (Zhao, Ding and Li, 2024). *High-dimensional covariates* (Bloniarz et al., 2016): replace OLS with **LASSO** — specifically post-LASSO (Belloni and Chernozhukov, 2013), run separately by arm — staying consistent and more efficient than the unadjusted estimator. *History* (slide 33): OLS adjustment dates to Laplace (cf. Cochran, 1977); Fisher (1935) proposed ANCOVA in experiments; Freedman (2008a,b) gave an antagonist view (adjustment can *decrease* precision under heterogeneity / non-continuous outcomes); Lin (2013) "re-examined Freedman's critique and provided simple fixes — case closed"; Tsiatis and co-authors reached similar conclusions earlier (Yang and Tsiatis, 2001; Tsiatis et al., 2008).

**Additional (non-lecture) slides 38–56.** Marked by the deck as "additional slides for your interest (won't be covered in lectures)": **cluster randomized experiments** (treatment at the cluster level; difference-in-means still consistent; the randomization test must permute *clusters*, with the weak null often more relevant — Gail et al., 1996; pair-matched designs improve power and can restore near-nominal level — Imai et al., 2009; cluster-level regression on scaled cluster totals can beat individual-level regression — Su and Ding, 2020); and the **general semiparametric theory** of covariate adjustment (Tsiatis et al., 2008), expressing every "reasonable" consistent, asymptotically normal estimator as the unadjusted difference-in-means plus an augmentation term, with ANCOVA1 and ANCOVA2 as special cases (asymptotically equivalent under equal-probability randomization $`\pi = 1/2`$; ANCOVA2 has the smaller asymptotic variance in general, and is asymptotically equivalent to propensity-score weighting). These derivations are summarized rather than transcribed (heavy matrix algebra, supplementary).

## Identification

In a randomized experiment, the ATE is already **identified by design** (Chapter 2.1): $`\tau = \mathbb{E}[Y \mid Z = 1] - \mathbb{E}[Y \mid Z = 0]`$. Covariate adjustment here is therefore about **efficiency, not identification** — it reduces variance, it does not remove bias (there is none to remove asymptotically). The pivotal conceptual point is **"model-free validity for model-based statistics"** (slide 27): under randomization the adjusted estimator $`\hat{\tau}^{\text{adj}}`$ is **consistent for the ATE even if the linear-regression model is wrong** (it has a small, negligible finite-sample bias). The intuition: randomization makes the super-population correlation between the treatment indicator and the covariates exactly zero, so the model misspecification cannot bias the treatment coefficient asymptotically. Crucially, the deck stresses this **only holds under randomization — it is not true in observational studies**, where regression adjustment carries the model's misspecification into the causal estimate. This is exactly the boundary that Chapter 3 onward must confront.

## Results

The deck has no original empirical results; it develops illustrative examples (numbers transcribed verbatim from the rendered slides).

**BestAIR trial (slides 5–6; Zeng et al., 2021, *Statistics in Medicine*).** The Best Apnea Interventions for Research trial — an individually-randomized clinical trial in patients with high cardiovascular-disease risk and obstructive sleep apnea — evaluates the effect of continuous positive airway pressure (CPAP) on health outcomes. **Treatment arm: 83 patients; control arm: 86 patients.** Outcomes: 24-hour systolic blood pressure (SBP) and self-reported daytime sleepiness (Epworth Sleepiness Scale, ESS), both at 6 months. Covariates include patient characteristics and the *baseline* outcomes (usually the most important covariate). The trial shows **marked imbalance** in baseline covariates despite randomization — the motivating small-sample example. (A companion Love plot of SMDs from the Framingham study, slide 8, illustrates the larger, expected imbalance of observational data.)

**Bee-stings stratified experiment (slides 10, 12, 15; Free, 1961, *Animal Behavior*, 9: 193–196).** Does being stung make you more likely to be stung again (do bees leave a chemical attack signal)? Scientists dangled **16** muslin-wrapped cotton balls over a beehive — half previously stung, half fresh — measured the total number of new stingers, and repeated for **nine trials**. Each trial is a separate stratum ($`J = 9`$), since stings vary by trial (hive size, time of day, weather). Fisher's stratified randomization test (slide 15) — with the observed test statistic $`T^{\text{obs}} = 12`$ — gives a **p-value of 0.04**. The slide's "Randomization Distributions" boxplots show that *with blocking* (respecting the stratified design) the observed value sits at the tail, whereas *without blocking* it does not — illustrating that the test must respect the randomization design.

## Figures

This deck's figures are pedagogically illustrative — a Love plot of SMDs (Framingham, slide 8), BestAIR balance displays, and the bee-stings "Randomization Distributions" boxplot (slide 15, with vs. without blocking). The pedagogically essential numbers (BestAIR arm sizes; bee-stings $`T^{\text{obs}} = 12`$, $`p = 0.04`$) are transcribed verbatim under §Results. Per the per-deck figure policy (Convention 11; default skip for slide decks), no bitmap figures are curated for this deck — the boxplot's content is captured in prose under §Results.

## Limitations

The deck is candid about the cost–benefit of adjustment.

- **Regression-adjustment limitations (slide 34).** Adjustment is "an invitation for a fishing expedition" — searching specifications for a 'significant' result. Linear regression's nice properties are justified by randomization, but **other models (logit/probit) are not** (Freedman, 2008b): for **non-continuous (binary/count) outcomes you cannot read the causal estimate off the treatment coefficient of a linear model**, and a GLM may fail to converge for rare outcomes. Propensity-score weighting (later) can bypass these issues; all belong to the same semiparametric class (Tsiatis et al., 2008).
- **Practical verdict (slide 36).** Fan Li's own experience: covariate adjustment in practice *rarely changes the conclusion* of the unadjusted estimator, so it is usually reported only as a **secondary analysis**; the going-the-extra-mile to handle missing data is a real barrier (the BestAIR example).
- **Linear-model caveat on the elegant theory.** The efficiency results (ANCOVA2 optimal, equivalence to PS weighting) are all established *under linear models* (slide 54).
- **Topics not covered (slide 37):** re-randomization, multi-arm (>2) experiments, generalizability / external validity, noncompliance, and interference — all deferred.

## Connections

Companion vault pages already present:

- [src-li-2024-sta640-ch02-1-rct-fisher-neyman](src-li-2024-sta640-ch02-1-rct-fisher-neyman.md) — the immediately preceding deck: this chapter extends Fisher's randomization test and Neyman's repeated-sampling estimator to *stratified / paired* designs and to *covariate-adjusted* estimators.
- [src-li-2024-sta640-ch01-introduction](src-li-2024-sta640-ch01-introduction.md) — Chapter 1's assignment-mechanism framing: covariates may enter the analysis when the mechanism depends on them (block/cluster designs) or to predict the missing potential outcomes.
- [src-hernan-2020-what-if-ch2-randomized-experiments](src-hernan-2020-what-if-ch2-randomized-experiments.md) — the *What If* counterpart on randomized experiments (conditional randomization and stratification as the design-side analogue of adjustment).
- [src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores](src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores.md) — outcome regression and propensity scores; ANCOVA here is the randomized-experiment special case where regression buys efficiency rather than confounding control, and the deck notes ANCOVA2's asymptotic equivalence to PS weighting.
- [src-westreich-2013-table-2-fallacy](src-westreich-2013-table-2-fallacy.md) — a caution adjacent to the deck's "fishing expedition" warning: covariate coefficients in an adjustment model are not themselves interpretable causal effects.

Forward-references in prose (target pages not yet ingested):

- Chapters 3.2–3.4 (propensity score; PS weighting) develop the weighting estimators this deck repeatedly defers to and to which ANCOVA2 is asymptotically equivalent.
- Multi-arm experiments, noncompliance (instrumental variables, Chapter 6.1), and interference are named as deferred STA 640 topics.

## Common confusions

Related distinctions:

- **Identification vs estimation** — the cleanest illustration in the course: in an RCT the ATE is *identified* by randomization, so covariate adjustment operates purely on *estimation* (efficiency), never on identification. Conflating the two leads to the error of thinking RCT adjustment "removes confounding."
- **Estimand vs estimator** — one estimand (the ATE) admits many estimators here (unadjusted difference-in-means, ANCOVA1, ANCOVA2, stratified $`\hat{\tau}^{\text{ave}}`$, LASSO-adjusted), differing in efficiency, not in target.
- **Effect modification vs interaction** — ANCOVA2's *treatment–covariate interaction terms* are included to gain efficiency and guarantee consistency (Lin, 2013), **not** because they estimate effect modification; the interaction is a modelling device, not a claim that the effect varies with $`X`$.

Deck-internal confusions worth flagging:

- **ANCOVA1 vs ANCOVA2** — ANCOVA1 (`Y ~ Z + X`, no interactions) is *not* guaranteed to beat the unadjusted estimator and can do worse (Freedman); ANCOVA2 (`Y ~ Z + X + ZX`, full interactions) with centered $`X`$ is guaranteed at least as efficient (Lin, 2013). They are asymptotically equivalent only under equal-probability randomization ($`\pi = 1/2`$).
- **SMD $`d_1`$ vs $`d_2`$** — $`d_1`$ (pooled-SE denominator) is, for a continuous covariate, the two-sample $`t`$-statistic and grows with $`N`$, so it always flags imbalance in large samples; $`d_2`$ (Cohen's-$`d`$ denominator) is scale- and sample-size-free, with the conventional $`0.1`$ cutoff. Reporting one while interpreting it as the other is a common slip.
- **Balance by design vs by analysis** — stratification/pairing forces balance *before* randomization-respecting inference; covariate adjustment corrects it *after*. The randomization test must always respect the *actual* design (e.g., permute within strata, or permute clusters in a CRT) — using the wrong randomization space invalidates the test.
- **Model-free validity is special to randomization** — the consistency of a *misspecified* adjustment model is a property of randomization, not of regression; the same regression in an observational study inherits its misspecification bias.

## Quotes

> "One does not need to believe in the classical linear model to tolerate or even advocate OLS adjustment, just as one does not need to believe in the Four Noble Truths of Buddhism to entertain the hypothesis that mindfulness meditation has causal effects on mental health." — Winston Lin, *Agnostic notes on regression adjustments to experimental data: Reexamining Freedman's critique* (AOAS, 2013, p. 314; slide 35)

> "Block what you can; randomize what you cannot." — George Box (slide 17, on stratified designs)

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

## Open Questions

- **Su and Ding citation year (faithfully preserved, not corrected)** — the cluster-RCT slide (43) attributes the cluster-level regression result to "Su and Ding (2020)", while the deck's reference list (slide 56) gives **Su F, Ding P. (2021). Model-assisted analyses of cluster-randomized experiments. JRSSB, 83, 994–1015.** Same authors/work, body-vs-reflist year mismatch (likely online-2020 / print-2021). Preserved as written; recorded for the cross-verify gate.
- **Austin (2011) not in the reference list** — the ad-hoc $`d_2 = 0.1`$ threshold is attributed to "Austin, 2011" on slide 4 but the source is not in the deck's reference list (it is the widely-cited Austin balance-diagnostics literature). Noted; not a defect, just an unlisted citation.
- **Belloni and Chernozhukov (2013) and Imai et al. (2009)** — cited in the body (post-LASSO, slide 32; pair-matched CRT, slide 42) but absent from the reference list. Standard references; flagged for completeness, not corrected.
- **Depth of the non-lecture theory (slides 38–56)** — the cluster-RCT and Tsiatis general-semiparametric-theory derivations are summarized at the conceptual level; the heavy sandwich-matrix algebra is represented faithfully in words but not transcribed symbol-by-symbol (the Beamer math is severely garbled in the text layer and the slides are explicitly supplementary). If a later reader needs the exact augmentation-term algebra, consult the rendered slides 45–54 directly.
