---
title: "STA 640 — Chapter 2.2: Randomized experiments — covariate balance and adjustment"
type: source
tags: [slides, STA640, fan-li, duke, RCT, covariate-balance, SMD, ANCOVA, covariate-adjustment, stratification, ATE, efficiency]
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
estimand: ATE
url: https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html
deck_chapter: "2.2"
deck_title: "Randomized Experiments: Covariate Balance and Adjustment"
deck_pages: 56
deck_authored: 2026-02-04
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-25 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html)

# STA 640 — Chapter 2.2: Randomized experiments — covariate balance and adjustment

## TL;DR

Randomization balances baseline covariates *only in expectation*; in any one trial — especially a small one — **chance imbalance** can arise, and imbalance in a covariate that predicts the outcome (e.g., the baseline value of the outcome) can then reduce power and threaten face validity. This deck is about diagnosing and correcting that imbalance. It first defines **balance diagnostics** — two flavours of standardized mean difference (the sample-size-dependent $`d_1`$, which for a continuous covariate is the two-sample $`t`$-statistic, and the scale-free $`d_2`$, a Cohen's-$`d`$ variant with the ad-hoc threshold $`0.1`$; Austin, 2011), plus Love plots, variance ratios and KS statistics. It then gives two routes to better balance. **Balance by design** (Option 1): stratified / block, paired, and re-randomized experiments (the last only named), with the Fisherian (weighted strata-difference test statistic) and Neymanian (stratified estimator $`\hat{\tau}^{\text{ave}} = \sum_j \frac{N_j}{N}(\bar{Y}_{1,j} - \bar{Y}_{0,j})`$ and its variance) inference adapted to the design. **Balance by analysis** (Option 2): **covariate adjustment by regression (ANCOVA)** — with the key points of **Lin (2013)**: to be asymptotically more efficient than the unadjusted difference-in-means, use **ANCOVA2** (a *full set of treatment–covariate interactions*) with **centered covariates**; the standard error to use is the **Huber–White (sandwich)** one (HC2/HC3 often better than HC0). The deck also states **model-free validity for model-based statistics**: under randomization the adjusted estimator is consistent for the ATE *even if the linear model is wrong* — a property of randomization that does **not** carry over to observational studies. Extensions cover missing covariates (Zhao and Ding, 2024: mean-impute and add missingness indicators), high-dimensional adjustment (Bloniarz et al., 2016: LASSO), and the unifying semiparametric theory (Tsiatis et al., 2008).

## Background

This is Chapter 2.2 of STA 640 (Fan Li, Duke). The slides print no authoring date and no course URL, so the `deck_authored` and `url` values in the frontmatter are not verified against the deck. What this page says of other chapters and decks of the course is a cross-reference of the vault; the deck names none of them.

**Why covariates matter in an RCT (slides 2, 20).** Randomization "should" balance all baseline covariates (observed and unobserved) *on average*, but they may be imbalanced by random chance, and sometimes better balance is desired. Better balance helps in two distinct ways: it gives **more meaningful estimates** of the causal effect (internal validity), and it **increases precision** (reduces estimator variance) *when the covariates are correlated with the outcome* (the outcome is less variable among units with similar covariates). An example of such a covariate in a clinical trial is the **baseline value of the outcome itself**. Chance imbalance in such a predictive covariate can *reduce the power* of the unadjusted estimator $`\hat{\tau}^{\text{unadj}}`$ and threaten an experiment's **face validity** (slide 20).

## Methods

For a teaching deck, this section captures the balance machinery and the two correction routes (Fan Li's notation: treatment $`Z_i`$, covariate(s) $`X_i`$, outcome $`Y_i`$, total $`N`$, arm sizes $`N_1, N_0`$).

**Balance diagnostics — standardized mean difference (slides 3–4, 7).** First check covariate balance. The traditional **standardized mean difference (SMD)** comes in two forms (with $`\bar{X}_z`$ the group-$`z`$ covariate mean and $`s_z^2`$ the group-$`z`$ sample variance):
```math
d_1 = \frac{|\bar{X}_1 - \bar{X}_0|}{\sqrt{s_1^2/N_1 + s_0^2/N_0}}, \qquad d_2 = \frac{|\bar{X}_1 - \bar{X}_0|}{\sqrt{(s_1^2 + s_0^2)/2}}.
```
For a continuous covariate, $`d_1`$ is the **two-sample $`t`$-statistic** (its absolute value, as the formula is printed), so it depends on sample size (the same mean difference yields a larger $`d_1`$ at larger $`N`$) and its threshold comes from a $`t`$/$`z`$ test (e.g., $`1.96`$); with a large sample, the slide says, imbalance "will always be declared". $`d_2`$ (dropping $`N`$ from the denominator) is **scale-free**, a special case of **Cohen's $`d`$**, with the common — but admittedly ad-hoc — threshold $`\mathbf{0.1}`$ (Austin, 2011). More general / multivariate metrics: variance ratios and the Kolmogorov–Smirnov (KS) statistic; always also check higher-order terms and interactions. Balance is reported via the medical "Table 1", SMD boxplots, and **Love plots** (named after Thomas Love).

**Option 1 — balance by design (slides 9–19).** Force better balance *before* analysis.
- **Stratified (block) experiment** — partition units into $`J`$ homogeneous strata on covariate(s), then randomize units to treatment groups within each stratum; often used with important categorical (or discretized) covariates. *Fisherian inference* (slide 13) commonly uses a weighted average of strata-specific differences as the test statistic, $`T = \sum_{j=1}^J \frac{N_j}{N}(\bar{Y}^{\text{obs}}_{1,j} - \bar{Y}^{\text{obs}}_{0,j})`$ (with $`N_j`$ the size of stratum $`j`$); the randomization distribution is built by simulating only randomizations *compatible with the design* (re-randomize within strata; slide 14). *Neymanian inference* (slide 16): a general stratified estimator $`\hat{\tau} = \sum_j \lambda_j \hat{\tau}_j`$ with $`\mathbb{V}(\hat{\tau}) = \sum_j \lambda_j^2 \mathbb{V}(\hat{\tau}_j)`$; the common choice $`\hat{\tau}^{\text{ave}} = \sum_{j=1}^J \frac{N_j}{N}(\bar{Y}^{\text{obs}}_{1,j} - \bar{Y}^{\text{obs}}_{0,j})`$ has variance $`\mathbb{V}(\hat{\tau}^{\text{ave}}) = \sum_j \frac{N_j^2}{N^2}\left(\frac{s_{1,j}^2}{N_{1,j}} + \frac{s_{0,j}^2}{N_{0,j}}\right)`$. The verdict of slide 17 is "No harm – can only help"; a more balanced design (similar strata sizes, and similar treatment and control sizes within each stratum) has more power; stratification is hard to extend to many or continuous covariates.
- **Paired experiment** — a stratified design with $`N_j = 2`$ per stratum (units matched on covariates); the test statistic / estimator is the average of within-pair differences (numerically the same as the difference of treatment-group averages). The randomization test randomizes the *sign* of each pair difference; when within-pair variability is much smaller than across-pair variability, precision gains (hence power and CI width) can be large.
- **Re-randomization** is listed as a third design option (slide 11) and, on slide 37, among the important topics not covered.

**Option 2 — balance by analysis: covariate adjustment (slides 11, 21–28).** Correct chance imbalance *after* randomization, to improve precision (power) — by regression adjustment, propensity-score weighting (later chapters), or model-based imputation. The **unadjusted estimator** (revisited, slide 22) $`\hat{\tau}^{\text{unadj}} = \bar{Y}_1 - \bar{Y}_0`$ equals the coefficient of $`Z`$ in `lm(Y ~ 1 + Z)`; adjusting for imbalanced covariates can reduce its variance (Fisher, 1935).
- **ANCOVA (slide 23).** Regress the observed $`Y`$ on the treatment indicator $`Z`$, the covariates $`X`$, and possibly interactions $`ZX`$; take the OLS coefficient of $`Z`$ as the adjusted ATE estimator $`\hat{\tau}^{\text{adj}}`$. Two models: **ANCOVA1** (no interactions) `lm(Y ~ Z + X)`; **ANCOVA2** (with interactions) `lm(Y ~ Z + X + ZX)`.
- **Lin (2013) key points (slide 24).** To get an ANCOVA estimator that is more efficient than the unadjusted one (asymptotically, slide 26), the slide says that one must (1) include a **full set of treatment–covariate interactions** (i.e., use ANCOVA2), and (2) **center $`X`$** (so the OLS coefficient of $`Z`$ is directly the adjusted ATE estimator).
- **OLS covariate-adjusted estimator (slide 26).** Fit `lm(Y ~ X̃)` separately in each arm, with $`\hat{\beta}_1, \hat{\beta}_0`$ the within-arm OLS slopes; then

```math
\hat{\tau}^{\text{adj}} = \left\{\bar{Y}_1 - \hat{\beta}_1'(\bar{X}_1 - \bar{X})\right\} - \left\{\bar{Y}_0 - \hat{\beta}_0'(\bar{X}_0 - \bar{X})\right\},
```

numerically equal to the coefficient of $`Z`$ in `lm(Y ~ Z + X̃ + ZX̃)` with **centered** $`X̃`$. Asymptotically, slide 26 says, this ANCOVA2 estimator is more efficient than $`\hat{\tau}^{\text{unadj}}`$ and is the most efficient in the semiparametric family of covariate-adjustment estimators (the citation on the slide breaks off after "Tsiatis"; slide 34 has Tsiatis et al., 2008, for this class); slide 54 states this for the estimators whose augmentation functions are linear in $`X_i`$.
- **Variance — Huber–White sandwich (slide 28).** The standard error of $`\hat{\tau}^{\text{adj}}`$ under randomization uses the **Huber–White (heteroscedasticity-consistent) sandwich** estimator $`\hat{\mathbb{V}}_{\text{adj}} = (X'X)^{-1}\big(X'\,\mathrm{diag}(\hat{\varepsilon}_1^2, \dots, \hat{\varepsilon}_N^2)\,X\big)(X'X)^{-1}`$ ($`\hat{\varepsilon}`$ the regression residuals; as printed this is a matrix for all coefficients, and the entry for $`Z`$ is the one meant, in the wiki's reading), with HC2/HC3 often better than HC0; the *traditional* OLS standard error is **not** justified by randomization. (R: `sandwich::vcovHC`.)

**Extensions (slides 29–33).** *Missing covariates* (Zhao and Ding, 2024, slides 30–31): the specific imputation value does not matter — just **mean-impute and include the missingness indicators as predictors** (shown for one partially observed covariate, with the model $`Y_i \sim Z_i + X_i R_i^x + R_i^x + Z_i(X_i R_i^x + R_i^x)`$, where $`R_i^x = 1`$ if $`X_i`$ is observed), and $`\hat{\tau}^{\text{adj}}`$ remains asymptotically more efficient than unadjusted, regardless of the covariate's missingness mechanism (MAR/MCAR/MNAR); missing *outcomes* are different — imputation quality matters a lot (Zhao, Ding and Li, 2024). *High-dimensional covariates* (Bloniarz et al., 2016): replace OLS with **LASSO** — specifically post-LASSO (Belloni and Chernozhukov, 2013), run separately by arm — staying consistent and more efficient than the unadjusted estimator. *History* (slide 33): OLS adjustment dates to Laplace (cf. Cochran, 1977); Fisher (1935) proposed ANCOVA in experiments; Freedman (2008a,b) gave an antagonist view (examples where adjustment *decreases* precision: unbalanced experiments with heterogeneity, non-continuous outcomes); Lin (2013) "re-examined Freedman's critique and provided simple fixes – case closed"; Tsiatis and co-authors reached similar conclusions earlier (Yang and Tsiatis, 2001; Tsiatis et al., 2008).

**Additional (non-lecture) slides 38–54.** Marked by the deck as "additional slides for your interest (won't be covered in lectures)": **cluster randomized experiments** (treatment at the cluster level; difference-in-means still consistent; the randomization test must permute *clusters*, with the weak null often more relevant, although the test may have an empirical size exceeding the nominal level when the weak null holds but the sharp null is violated — Gail et al., 1996; a pair-matched design often substantially improves power — Imai et al., 2009 — and its randomization test may have near-nominal level even under the weak null; with a large number of clusters, regression of the scaled cluster total outcome on the scaled cluster total covariate and cluster size is more efficient than regression on individual data — Su and Ding, 2020, as printed on slide 43; 2021 in the reference list); and the **general semiparametric theory** of covariate adjustment (Tsiatis et al., 2008), expressing every "reasonable" consistent, asymptotically normal estimator, exactly or asymptotically, as the unadjusted difference-in-means plus an augmentation term, with ANCOVA1 and ANCOVA2 as special cases (asymptotically equivalent under equal-probability randomization $`\pi = 1/2`$; ANCOVA2 has the smaller asymptotic variance in general, and is asymptotically equivalent to propensity-score weighting; established under linear models, slide 54). These derivations are summarized rather than transcribed (heavy matrix algebra, supplementary).

## Identification

In a randomized experiment, the ATE is already **identified by design** (Chapter 2.1): $`\tau = \mathbb{E}[Y \mid Z = 1] - \mathbb{E}[Y \mid Z = 0]`$. Covariate adjustment here is therefore about **efficiency, not identification** — it can reduce variance, it does not remove bias (there is none to remove asymptotically). The conceptual point is **"Model-free validity for model-based statistics"** (slide 27): under randomization the adjusted estimator $`\hat{\tau}^{\text{adj}}`$ is **consistent for the ATE even if the linear-regression model is wrong** (its finite-sample bias is usually small and negligible). The intuition: randomization makes the super-population correlation between the treatment indicator and the covariates exactly zero, so the model misspecification cannot bias $`\hat{\tau}^{\text{adj}}`$ asymptotically. Crucially, the deck stresses this **only holds under randomization — it is not true in observational studies**.

## Results

The deck has no original empirical results; it develops illustrative examples (numbers transcribed verbatim from the rendered slides).

**BestAIR trial (slides 5–6; Zeng et al., 2021, *Statistics in Medicine*).** The Best Apnea Interventions for Research trial — an individually-randomized clinical trial in patients with high cardiovascular-disease risk and obstructive sleep apnea — evaluates the effect of continuous positive airway pressure (CPAP) on health outcomes. **Treatment arm: 83 patients; control arm: 86 patients.** Outcomes: 24-hour systolic blood pressure (SBP) and self-reported daytime sleepiness (Epworth Sleepiness Scale, ESS), both at 6 months. Covariates include patient characteristics and the *baseline* outcomes (usually the most important covariate). The trial shows **marked imbalance** in baseline covariates despite randomization — the motivating small-sample example. (A companion Love plot of SMDs from the Framingham study, slide 8, illustrates the expected imbalance of observational data.)

**Bee-stings stratified experiment (slides 10, 12, 15; Free, 1961, *Animal Behavior*, 9: 193–196).** Does being stung make you more likely to be stung again (do bees leave a chemical attack signal)? Scientists dangled **16** muslin-wrapped cotton balls over a beehive — half previously stung, half fresh — measured the total number of new stingers, and repeated for **nine trials**. Each trial is a separate stratum ($`J = 9`$), since scientists expect stings to vary by trial (number of bees in the hive, time of day, weather). Fisher's stratified randomization test (slide 15) — with the observed test statistic $`T^{\text{obs}} = 12`$ — gives a **p-value of 0.04**. The slide's "Randomization Distributions" boxplots show that *with blocking* (respecting the stratified design) the observed value lies near the upper end of the distribution, whereas *without blocking* it lies further inside it. The slide does not comment on the figure; slide 14 asks to simulate only randomization schemes that are compatible with the design.

## Figures

> The pictures from the slides and labs of this lecture course are not shown in this public edition, because they are teaching material of the course and carry no open licence that we found. The captions are kept, and the originals can be seen through the [course page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html).

This deck's figures are pedagogically illustrative, among them a Love plot of SMDs (Framingham, slide 8), a BestAIR table of baseline characteristics (slide 5), and the bee-stings "Randomization Distributions" boxplot (slide 15, with vs. without blocking). The pedagogically essential numbers (BestAIR arm sizes; bee-stings $`T^{\text{obs}} = 12`$, $`p = 0.04`$) are transcribed verbatim under §Results.

### Slide 8
*STA 640, Chapter 2.2, slide 8. Slide title: "Love Plot of SMDs in Framingham Study".* (figure not shown)

### Slide 12
*STA 640, Chapter 2.2, slide 12. Slide title: "Stratified Experiments: Bee Stings Example".* (figure not shown)

### Slide 15
*STA 640, Chapter 2.2, slide 15. Slide title: "Bee Stings Example: Fisher's test".* (figure not shown)

## Limitations

The deck sets out limits of adjustment.

- **Regression-adjustment limitations (slide 34).** Adjustment is an "[i]nvitation for a fishing expedition" — searching specifications for a 'significant' result. Linear regression has nice properties justified by randomization, but **other models (e.g., logit or probit) do not** (Freedman, 2008b). For **non-continuous (binary or count) outcomes** the slide says that one "cannot directly use the coefficient of treatment in a linear model as the causal estimate", and a GLM may fail to converge for rare non-continuous outcomes. Propensity-score weighting (later) can bypass these issues; all belong to the same semiparametric class (Tsiatis et al., 2008).
- **Practical verdict (slide 36).** Fan Li's own experience: covariate adjustment in practice *rarely changes the conclusion* of the unadjusted estimator, so it is usually reported only as a **secondary analysis**; missing data in both outcomes and covariates are a barrier in practice (slide 29, the BestAIR example).
- **Linear-model caveat on the elegant theory.** The efficiency results (ANCOVA2 optimal, equivalence to PS weighting) are all established *under linear models* (slide 54).
- **Topics not covered (slide 37):** re-randomization, multi-arm (>2) experiments, generalizability / external validity, noncompliance, and interference; the slide marks multi-arm experiments, generalizability and noncompliance as "later".

## Connections

Companion vault pages already present:

- [src-li-2024-sta640-ch02-1-rct-fisher-neyman](src-li-2024-sta640-ch02-1-rct-fisher-neyman.md) — the immediately preceding deck: this chapter extends Fisher's randomization test and Neyman's repeated-sampling estimator to *stratified / paired* designs and to *covariate-adjusted* estimators.
- [src-li-2024-sta640-ch01-introduction](src-li-2024-sta640-ch01-introduction.md) — Chapter 1's assignment-mechanism framing; slide 36 of the present deck says that covariates may be included in the analysis when the assignment mechanism depends on them in a known way (e.g., block or cluster randomized experiments) or, in model-based inference, to improve the prediction of the missing outcomes.
- [src-hernan-2020-what-if-ch2-randomized-experiments](src-hernan-2020-what-if-ch2-randomized-experiments.md) — the *What If* counterpart on randomized experiments (marginal and conditional randomization).
- [src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores](src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores.md) — outcome regression and propensity scores; ANCOVA here is the randomized-experiment special case where regression buys efficiency rather than confounding control, and the deck notes ANCOVA2's asymptotic equivalence to PS weighting.
- [src-westreich-2013-table-2-fallacy](src-westreich-2013-table-2-fallacy.md) — a caution adjacent to the deck's "fishing expedition" warning: coefficients for different variables in the same model may represent different types of effects (total vs. direct) and may have different degrees of confounding, so they often cannot be interpreted similarly.

Forward-references in prose:

- Chapters 3.2–3.4 (propensity score; PS weighting) develop the weighting estimators this deck repeatedly defers to and to which ANCOVA2 is asymptotically equivalent.
- Multi-arm experiments and noncompliance (instrumental variables, Chapter 6.1) are marked for later in STA 640; interference is listed only as not covered.

## Common confusions

Per CLAUDE.md § Disambiguation Dictionary (Tier 1 Q4):

- **Identification vs estimation** — in an RCT the ATE is *identified* by randomization, so covariate adjustment operates purely on *estimation* (efficiency), never on identification. Conflating the two leads to the error of thinking that RCT adjustment removes confounding.
- **Estimand vs estimator** — one estimand (the ATE) admits many estimators here (unadjusted difference-in-means, ANCOVA1, ANCOVA2, stratified $`\hat{\tau}^{\text{ave}}`$, LASSO-adjusted), differing in efficiency, not in target.
- **Effect modification vs interaction** — ANCOVA2's *treatment–covariate interaction terms* are included for an asymptotic gain in efficiency (Lin, 2013), **not** in order to estimate effect modification; the interaction does let the conditional effect depend on $`X`$, but the coefficient of $`Z`$ is consistent for the ATE with or without the interactions (slides 49-50, $`X`$ centered in ANCOVA2).

Deck-internal confusions worth flagging:

- **ANCOVA1 vs ANCOVA2** — ANCOVA1 (`Y ~ Z + X`, no interactions) is not the model that slide 24 asks for to be more efficient than the unadjusted estimator; slide 33 cites Freedman for examples in which the adjusted estimator loses precision, without naming the model; ANCOVA2 (`Y ~ Z + X + ZX`, full interactions) with centered $`X`$ is asymptotically more efficient than the unadjusted estimator (Lin, 2013; slide 26). ANCOVA1 and ANCOVA2 are asymptotically equivalent under equal-probability randomization ($`\pi = 1/2`$).
- **SMD $`d_1`$ vs $`d_2`$** — $`d_1`$ (standard-error denominator) is, for a continuous covariate, the two-sample $`t`$-statistic and grows with $`N`$ for the same mean difference, so that, in the slide's words, imbalance "will always be declared" with a large sample; $`d_2`$ (Cohen's-$`d`$ denominator) is scale- and sample-size-free, with the conventional $`0.1`$ cutoff.
- **Balance by design vs by analysis** — stratification/pairing forces better balance by the *design*; covariate adjustment corrects imbalance in the *analysis*. The randomization test must always respect the *actual* design (e.g., permute within strata, or permute clusters in a CRT) — using the wrong randomization space may invalidate the test.
- **Model-free validity is special to randomization** — the consistency of the adjusted estimator under a *misspecified* model is a property of randomization, not of regression; the deck says that it does not hold in observational studies.

## Quotes

> "One does not need to believe in the classical linear model to tolerate or even advocate OLS adjustment, just as one does not need to believe in the Four Noble Truths of Buddhism to entertain the hypothesis that mindfulness meditation has causal effects on mental health." — Winston Lin, *Agnostic notes on regression adjustments to experimental data: Reexamining Freedman's critique* (AOAS, 2013, p. 314; slide 35)

> "Block what you can; randomize what you cannot" — George Box (slide 17, on stratified designs)

## Open Questions

- **Su and Ding citation year (faithfully preserved, not corrected)** — the cluster-RCT slide (43) attributes the cluster-level regression result to "Su and Ding (2020)", while the deck's reference list (slide 56) gives **Su F, Ding P. (2021). Model-assisted analyses of cluster-randomized experiments. JRSSB, 83, 994–1015.** Same authors/work, body-vs-reflist year mismatch (likely online-2020 / print-2021). Preserved as written; recorded for the cross-verify gate.
- **Austin (2011) not in the reference list** — the ad-hoc $`d_2 = 0.1`$ threshold is attributed to "Austin, 2011" on slide 4 but the source is not in the deck's reference list (it is the widely-cited Austin balance-diagnostics literature). Noted; not a defect, just an unlisted citation.
- **Belloni and Chernozhukov (2013) and Imai et al. (2009)** — cited in the body (post-LASSO, slide 32; pair-matched CRT, slide 42) but absent from the reference list. Standard references; flagged for completeness, not corrected.
- **Depth of the non-lecture theory (slides 38–56)** — the cluster-RCT and Tsiatis general-semiparametric-theory derivations are summarized at the conceptual level; the heavy sandwich-matrix algebra is represented faithfully in words but not transcribed symbol-by-symbol (the Beamer math is severely garbled in the text layer and the slides are explicitly supplementary). If a later reader needs the exact augmentation-term algebra, consult the rendered slides 45–54 directly.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

