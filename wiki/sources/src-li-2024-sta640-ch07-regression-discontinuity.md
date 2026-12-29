---
title: "STA 640 — Chapter 7: Regression discontinuity designs"
type: source
tags: [slides, STA640, fan-li, duke, regression-discontinuity, RDD, sharp-RD, fuzzy-RD, running-variable, LATE, CACE, local-randomization, bandwidth, ATE]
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
estimand: [ATE, LATE]
url: https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html
deck_chapter: "7"
deck_title: "Regression Discontinuity Designs"
deck_pages: 48
deck_authored: 2024-03-28
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-25 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html)

# STA 640 — Chapter 7: Regression discontinuity designs

## TL;DR

A **regression discontinuity design (RDD)** is a **quasi-experiment** in which treatment status changes **discontinuously** at a threshold $`s_0`$ of a pre-treatment **running (forcing) variable** $`S`$ (e.g. an eligibility test score or income cutoff); units **just above vs. just below** the cutoff are arguably comparable, so that, under the assumptions below, their outcome difference identifies the **causal effect at the threshold** (Thistlethwaite and Campbell, 1960). Two types: **sharp RD (SRD)** — treatment is a deterministic step function of $`S`$, in this deck $`Z = \mathbf{1}(S \le s_0)`$ (a $`0`$–$`1`$ jump) — and **fuzzy RD (FRD)** — the treatment *probability* jumps, but not by a full $`0`$–$`1`$ jump (the cutoff acts as an **encouragement**, with self-selection). Two analytic **frameworks**: the **continuity-based** approach (dominant until recently) and the **local-randomization** approach (closer to potential outcomes; Mattei and Mealli, 2016) — empirically similar (Mattei and Mealli, 2018). *Continuity:* under **Assumption 1 (continuity of $`\mathbb{E}[Y(z) \mid S]`$)** the SRD estimand is $`\tau^{\text{true}}_{RD} = \lim_{s\uparrow s_0}\mathbb{E}[Y \mid S=s] - \lim_{s\downarrow s_0}\mathbb{E}[Y \mid S=s]`$, estimated as $`\hat f_+(s_0) - \hat f_-(s_0)`$ (printed with the opposite sign of the estimand; see the note on signs below) from **local linear regressions** on each side (Fan and Gijbels, 1996), with a **bias–variance bandwidth** trade-off (optimal choice: Imbens and Kalyanaraman, 2012; R package `rdrobust`). SRD **completely violates overlap** (zero overlap in treatment probability at the cutoff), and continuity is checked **indirectly** through the continuity of pre-treatment covariates; the **McCrary (2008) density test** looks for **manipulation** (bunching) of the running variable. The **FRD estimand** is the *ratio* of jumps, $`\tau_{FRD} = \dfrac{\lim_{\uparrow}\mathbb{E}[Y\mid S] - \lim_{\downarrow}\mathbb{E}[Y\mid S]}{\lim_{\uparrow}\mathbb{E}[D\mid S] - \lim_{\downarrow}\mathbb{E}[D\mid S]}`$, which under **monotonicity** + continuity equals the **CACE/LATE at the cutoff** $`\tau_{CACE}(s_0)`$ — FRD is **analogous to an IV / randomized experiment with noncompliance at the cutoff** (Hahn, Todd and van der Klaauw, 2001). Worked on the **Italian university grants** study (Li, Mattei and Mealli, 2015), analyzed as FRD via **principal stratification**.

## Background

This is Chapter 7 of STA 640 (Fan Li, Duke). RDD exploits a threshold, often an **artificial, pre-fixed** one, in a pre-treatment running variable to compare units with similar values of that variable but different treatment levels: students just above vs. just below an exam-score cutoff for an educational program, or a family-income cutoff for financial aid, are arguably "comparable in their background" (slide 3). First introduced by **Thistlethwaite and Campbell (1960)** in psychology, RDD has regained popularity since the 1990s, especially in economics (reviews: Imbens and Lemieux, 2008; Lee and Lemieux, 2010). The running example is the **Italian state-university grants** for low-income students: eligibility depends on a family-income/asset measure falling below a threshold (e.g. €15,000), but the grant also requires a **voluntary application**: with the whole sample it is a **fuzzy** RD, with self-selection, and restricted to those who applied it is a sharp one (slide 25; the deck goes on with the fuzzy one). The slides print no authoring date and no course URL, so the `deck_authored` and `url` values in the frontmatter are not verified against the deck. What this page says of other chapters and decks of the course is a cross-reference of the vault; the deck names none of them.

## Methods

Notation: running variable $`S`$, threshold $`s_0`$, outcome $`Y`$, treatment received $`D`$; in SRD the treatment indicator is $`Z = \mathbf{1}(S \le s_0)`$ (treatment for those *below* the cutoff, as in the grant example among those who applied, slide 25).

**Sharp vs fuzzy (slides 4–8).** RDD = a discontinuous change in $`\Pr(D=1 \mid S)`$ at $`s_0`$: $`\Pr(D=1 \mid S = s_0^+) \neq \Pr(D=1 \mid S = s_0^-)`$. **SRD:** a deterministic step ($`\Pr = 0`$ on one side, $`1`$ on the other). **FRD:** a monotone function of $`S`$ with a jump smaller than $`0`$–$`1`$; the side of the cutoff is an **encouragement/incentive**, and treatment receipt also depends on individual choice (possible confounding by self-selection) — the observed outcome function is a *weighted average* of the $`\mathbb{E}[Y(1) \mid S]`$ and $`\mathbb{E}[Y(0) \mid S]`$ curves. FRD is related to **instrumental variables** (Hahn, Todd and van der Klaauw, 2001).

**Two frameworks (slides 9, 30).** *Continuity-based* (dominant until recently) and *local-randomization* (find a neighborhood of the cutoff where randomization is plausible and proceed as in an RCT — closer to potential outcomes, easier to extend; Mattei and Mealli, 2016, in the reference list, slide 48). Empirically they differ little (Mattei and Mealli, 2018).

**Sharp RD — continuity approach (slides 10–12).** **Assumption 1 (continuity of conditional regression functions):** $`\mathbb{E}[Y(0) \mid S = s]`$ and $`\mathbb{E}[Y(1) \mid S = s]`$ are continuous in $`s`$. Then, with the two limits as slide 10 prints them (they are exchanged; see the note on signs below), $`\mathbb{E}[Y(0) \mid S = s_0] = \lim_{s\uparrow s_0}\mathbb{E}[Y \mid S = s]`$ and $`\mathbb{E}[Y(1) \mid S = s_0] = \lim_{s\downarrow s_0}\mathbb{E}[Y \mid S = s]`$, giving the **SRD estimand** — the ATE **at the threshold**:
```math
\tau^{\text{true}}_{RD} = \lim_{s\uparrow s_0}\mathbb{E}[Y \mid S = s] - \lim_{s\downarrow s_0}\mathbb{E}[Y \mid S = s].
```
**Estimation:** fit nonparametric / **local linear regressions** (Fan and Gijbels, 1996) on each side, $`\hat f_-(s_0), \hat f_+(s_0)`$ (the deck's side-wise $`Y`$-regression lines $`f_\pm`$, slide 11); the point estimate is $`\hat\tau^{\text{true}}_{RD} = \hat f_+(s_0) - \hat f_-(s_0)`$. (*Wiki-side note on signs:* with $`Z = \mathbf{1}(S \le s_0)`$ the treated lie on the left, so the estimand of slide 10, left minus right, is treated minus control; slide 11 prints the estimator the other way round, and slide 10 also exchanges the two one-sided limits given for $`Y(0)`$ and $`Y(1)`$.) **Remarks:** SRD **completely violates overlap** (zero overlap in treatment probability at the cutoff); continuity is **not directly testable** (it involves counterfactuals observed on only one side), but is checked **indirectly** by the continuity of all pre-treatment covariates around the cutoff.

**Manipulation & falsification (slides 13–15).** If subjects **manipulate** the running variable to land just above/below the cutoff, treatment is confounded; this may create a **discontinuity in the density of $`S`$** ("bunching"), and is a concern especially if the cutoff is known in advance. The **McCrary (2008) density test** looks for such a discontinuity (RDD does not *require* a continuous density, but a discontinuity suggests possible manipulation). Also run **falsification tests**: a zero average effect on pre-treatment covariates / pseudo-outcomes (which the treatment cannot affect) around the cutoff; a covariate discontinuity typically casts doubt on the assumptions of the design.

**Bandwidth selection (slide 19).** Inference is impossible at a single point, so a **bandwidth $`h`$** around the cutoff is chosen; in local linear regression this is a **bias–variance trade-off** (smaller $`h`$: less bias, more variance; larger $`h`$: more bias, less variance). The optimal $`h`$ minimizes the MSE of the effect (Imbens and Kalyanaraman, 2012; slide 19); standard errors are asymptotic. R package: **`rdrobust`** (Calonico, Cattaneo, Farrell, Titiunik; slide 23) for local-polynomial estimation, robust CIs, and bandwidth selection.

**Fuzzy RD — continuity approach (slides 20–22).** With $`Z = \mathbf{1}(S \le s_0)`$ the eligibility/assignment and $`D`$ the (post-assignment) treatment received, the **FRD estimand** is the ratio of the outcome jump to the treatment jump:
```math
\tau_{FRD} = \frac{\lim_{s\uparrow s_0}\mathbb{E}[Y \mid S = s] - \lim_{s\downarrow s_0}\mathbb{E}[Y \mid S = s]}{\lim_{s\uparrow s_0}\mathbb{E}[D \mid S = s] - \lim_{s\downarrow s_0}\mathbb{E}[D \mid S = s]}.
```
Under **Assumption 2 (monotonicity:** $`D_i(s)`$ monotone in $`s`$ at $`s_0`$) and continuity, $`\tau_{FRD} = \tau_{CACE}(s_0)`$ — the complier average causal effect **at the cutoff** (Hahn, Todd and van der Klaauw, 2001: FRD ≈ an RCT with noncompliance at the cutoff). **Estimation:** fit local regressions for *both* $`Y`$ and $`D`$ on each side and take the ratio $`\hat\tau_{FRD} = \dfrac{\hat f_+(s_0) - \hat f_-(s_0)}{\hat g_+(s_0) - \hat g_-(s_0)}`$ (the deck's symbols are $`f_\pm`$ for the side-wise $`Y`$-lines and $`g_\pm`$ for the $`D`$-lines, slides 11/21). With linear regressions (within bandwidth $`h`$, slide 22) this is a **two-stage (2SLS) plug-in** with split running-variable terms: form $`L_i = S_i`$ if $`Z_i = 0`$ else $`0`$, and $`R_i = S_i`$ if $`Z_i = 1`$ else $`0`$; **Stage 1** regress $`D \sim 1 + Z + L + R`$ to get fitted $`\hat D`$; **Stage 2** regress $`Y \sim 1 + \hat D + L + R`$, and the coefficient of $`\hat D`$ is the FRD/CACE estimate (eligibility $`Z`$ is the instrument; the two stages are equivalent to a separate regression on each side).

**Local-randomization approach (slides 30–45; Lee and Card, 2008; Cattaneo et al., 2015; Li, Mattei and Mealli, 2015; Mattei and Mealli, 2016).** Treat a neighborhood of the cutoff as a **local randomized experiment** and proceed as in an RCT; the Italian-grants FRD is analyzed via **principal stratification** (compliers vs. never-takers, since not all eligibles apply), with a **probit S-model** for stratum membership and a **probit Y-model** for the outcome, fit by a Bayesian (model-based) approach. Covariate balance in the local window is assessed by **randomization tests** (p-values of difference-in-means) and Bayesian **posterior probabilities of zero mean differences**, across bandwidths.

**Extensions (slide 46).** Multiple running variables (Imbens and Zajonc, 2011; Cattaneo et al., 2016), discrete running variables with rounding (Dong, 2015; Kolesár and Rothe, 2018; Imbens and Wager, 2019), ordinal running variables (e.g. a credit rating; Li et al., 2021, on central-bank corporate-bond purchases, slide 48), and spatial running variables (geographic policy boundaries). Review: Cattaneo, Idrobo and Titiunik (2017).

## Identification

RDD identification rests on a **local** comparison at the threshold, *not* on unconfoundedness over the whole covariate space. The continuity approach identifies the **effect at the cutoff** from the **continuity of the potential-outcome regression functions** (Assumption 1): under it the jump in the observed $`\mathbb{E}[Y \mid S]`$ at $`s_0`$ is the SRD effect. For FRD, **monotonicity** plus continuity identifies the **CACE at the cutoff** as the ratio of the $`Y`$-jump to the $`D`$-jump (the IV logic, localized). The local-randomization view instead **assumes local randomization** (which can be relaxed to local unconfoundedness given covariates), with local overlap and a local SUTVA (slides 31–32), within a subset of units near $`s_0`$, and for sharp RD identifies the average effect in that subset by a difference in means, as in an RCT; for fuzzy RD it further assumes **monotonicity** and the **exclusion restriction**, and the estimand is the effect within a principal stratum, the compliers being the only group that is informative about the effect of receiving the treatment (slide 34). The defining feature throughout: the identified estimand is **local to the threshold** (slides 10, 20) or to the units near it (slide 31).

## Results

A teaching deck with one fully-worked application.

- **Italian university grants → student dropout (slides 24–44; Li, Mattei and Mealli, 2015, *Annals of Applied Statistics*).** Administrative data on first-year students at Florence and Pisa (2004–2006); running variable = a combined family income/asset measure, hard to manipulate; threshold **€15,000**, set by the administration; treatment $`D`$ = receiving the grant ($`D = ZA`$, slide 25: eligible ($`Z`$) *and* applied ($`A`$) — the symbol $`G`$ is reserved in this deck for the principal-stratum label $`G_i = (D_i(0), D_i(1))`$, used in the slide-44 results table); outcome = dropout. Analyzed as **fuzzy RD** via **principal stratification** (posterior medians at the three bandwidths of slide 44: compliers ≈ 38% and never-takers ≈ 62% population-average, ≈ 36% and ≈ 64% sample-average). The estimated **CACE** (effect of *receiving* the grant on dropout, for compliers within the bandwidth $`h`$ around the cutoff), posterior median (2.5% and 97.5% posterior quantiles), is **negative at each bandwidth, and larger in size at larger ones** — population-average / sample-average: $`h=500`$: **−0.116 (−0.253, −0.005) / −0.120 (−0.265, −0.009)**; $`h=1000`$: **−0.132 (−0.242, −0.021) / −0.139 (−0.247, −0.034)**; $`h=1500`$: **−0.153 (−0.256, −0.040) / −0.165 (−0.266, −0.057)**. I.e. the grant **reduces compliers' dropout probability by ≈ 12–17 percentage points**. Covariate-balance randomization tests and posterior probabilities of zero mean differences (slides 41–42) give little evidence against local randomization at the two smallest bandwidths (one category of the major, humanity, has p = .023 at $`h=1000`$, and .034 at $`h=1500`$). The university variable shows imbalance in the randomization test from $`h=1500`$ on (p = .007, and .001 at $`h=2000`$, slide 41); its posterior probability of a zero mean difference falls to 0.69, 0.10 and, at $`h=5000`$, 0.00 (slide 42). Many variables are unbalanced in the "ALL" column of slide 41.

## Figures

> The pictures from the slides and labs of this lecture course are not shown in this public edition, because they are teaching material of the course and carry no open licence that we found. The captions are kept, and the originals can be seen through the [course page](https://www2.stat.duke.edu/~fl35/CausalInferenceClass.html).

Some of the figure slides are noted (slides 5 and 6 also carry figures):

- **Lee (2008) incumbency-advantage RDD (slides 16–18)** — the deck's sharp-RD example (U.S. House elections): covariate-continuity plots against the Democratic vote share, with the threshold at 50% (slide 17; the deck's caption gives Lee (2008), but the reproduced page carries the running head "DO VOTERS AFFECT OR ELECT POLICIES?" and the page number 835, which do not fit the Lee (2008) reference of slide 47), and an outcome-discontinuity plot against the margin of victory, with the threshold at 0 (slide 18).
- **Italian-grants graphical illustration (slide 27)** — application rate (left panel) and dropout rate (right panel) against the running variable, each with points, fitted curves on both sides and a vertical line at the €15,000 threshold; the fitted application rate drops visibly at the threshold, and the dropout panel separates applicants from non-applicants, with two fitted curves below the threshold and one above. (A viewer without the symbol font leaves out points and curves.)
- **Effect against bandwidth (slide 28)** — the treatment effect in the Italian-grants example (fuzzy setting) as a function of $`h`$, with a band, from two separate OLS fits on each side.
- **FRD results table (slide 44)** — the posterior summaries of the stratum proportions and of the CACE by bandwidth; §Results repeats those of the CACE, and the proportions as rounded medians.

### Slide 5
*STA 640, Chapter 7, slide 5. Slide title: "Sharp RD". Source: the header line in the picture, G.W. Imbens, T. Lemieux / Journal of Econometrics 142 (2008) 615-635.* (figure not shown)

### Slide 6
*STA 640, Chapter 7, slide 6. Slide title: "Fuzzy RD". The slide gives no source.* (figure not shown)

### Slide 16
*STA 640, Chapter 7, slide 16. Slide title: "SRD Example: Incumbency advantage in Elections". Source named on the slide: Lee (2008, JOE).* (figure not shown)

### Slide 17
*STA 640, Chapter 7, slide 17. Slide title: "SRD Example: Incumbency advantage in Elections". Caption on the slide: "Continuity of other covariates in Lee (2008)" Source named on the slide: Lee (2008, JOE).* (figure not shown)

### Slide 18
*STA 640, Chapter 7, slide 18. Slide title: "SRD Example: Incumbency advantage in Elections". Caption on the slide: "Discontinuity in outcome in Lee (2008)" Source named on the slide: Lee (2008, JOE).* (figure not shown)

### Slide 27
*STA 640, Chapter 7, slide 27. Slide title: "Graphical Illustration: Italian University Grants".* (figure not shown)

### Slide 28
*STA 640, Chapter 7, slide 28. Slide title: "Example of Fuzzy RD: Italian university grant". Caption on the slide: "treatment effects as a function of $`h`$ for the whole range of $`h`$ in the Italian college aid example (Fuzzy setting)"* (figure not shown)

## Limitations

- **Local, not global.** RDD identifies the effect **only at the threshold** (continuity approach) or in a neighborhood of it (local randomization); the effect for units far from $`s_0`$ is *not* identified (and SRD has **zero overlap** in the treatment probability at the threshold, slide 12).
- **Continuity is untestable directly.** Assumption 1 involves cross-cutoff counterfactuals seen on only one side; it can only be *indirectly* supported (covariate continuity), never verified.
- **Manipulation breaks it.** If subjects manipulate the running variable to land just above or below the cutoff, treatment is confounded, a concern especially if the cutoff is known in advance; the McCrary density test is a diagnostic, not a guarantee (slides 13–14).
- **Bandwidth dependence.** Estimates and their bias/variance depend on $`h`$; results should be shown as a function of $`h`$ (slides 22, 37), and the deck calls the optimal bandwidth "just a starting point" (slide 37).
- **Reading the FRD ratio as a CACE rests on monotonicity and continuity.** Without monotonicity/continuity the ratio estimand need not be the CACE; like IV, the FRD effect is **local to compliers at the cutoff** (slide 20).

## Connections

Companion vault pages already present:

- [src-li-2024-sta640-ch06-1-instrumental-variables](src-li-2024-sta640-ch06-1-instrumental-variables.md) (uses) — **fuzzy RD is related to instrumental variables** (the side of the cutoff can be viewed as an instrument, slide 8; Hahn, Todd and van der Klaauw, 2001; a special case of the noncompliance/IV setting under the local assumptions of slides 33–34). Under monotonicity and continuity $`\tau_{FRD} = \tau_{CACE}(s_0)`$ (slide 20): the complier effect of Chapter 6.1, at the threshold.
- [src-li-2024-sta640-ch06-2-principal-stratification](src-li-2024-sta640-ch06-2-principal-stratification.md) (uses) — the Italian-grants FRD is analyzed via **principal stratification** (Li, Mattei and Mealli, 2015): eligibility is the assignment, receipt of the grant is the intermediate variable measured after it, and compliers and never-takers are the principal strata (slides 33–34, 40).
- [src-li-2024-sta640-ch02-1-rct-fisher-neyman](src-li-2024-sta640-ch02-1-rct-fisher-neyman.md) — the **local-randomization** framework treats a window around the cutoff as a randomized experiment, importing the RCT/Fisher–Neyman machinery.
- [src-li-2024-sta640-ch05-sensitivity-analysis](src-li-2024-sta640-ch05-sensitivity-analysis.md) — the covariate-continuity / pseudo-outcome **falsification tests** are the same family of indirect checks used to probe unconfoundedness.
- [src-li-2024-sta640-ch03-1-observational-outcome-regression](src-li-2024-sta640-ch03-1-observational-outcome-regression.md) — the local linear *outcome regression* on each side of the cutoff is one way of estimating in the continuity approach (slides 11, 21); the overlap problem the deck stresses is the one introduced there.

Forward-references in prose:

- The ordinal-running-variable extension (Li et al., 2021) and spatial/geographic RDD are named on slide 46 without a link to other designs; difference-in-differences, another quasi-experimental design, is the subject of Chapter 8 (this page's own pointer).

## Common confusions

Per CLAUDE.md § Disambiguation Dictionary (Tier 1 Q4):

- **LATE/CACE vs ATE** — the **fuzzy-RD** estimand is, under monotonicity and continuity (slide 20), the **CACE/LATE** at the cutoff (a complier-local, threshold-local effect), while the **sharp-RD** estimand is the **ATE at the threshold** (slide 10). Neither is the population ATE — RDD effects are intrinsically **local**.
- **ITT vs Per-protocol** — in the FRD/grant setting the eligibility indicator $`Z`$ is the assignment (ITT-like), while the grant receipt $`D`$ is the treatment received; under monotonicity and continuity (slide 20) the FRD ratio recovers the *treatment-received* effect for compliers, not a per-protocol drop of non-appliers.

Deck-internal distinctions worth flagging:

- **Sharp vs fuzzy RD** — SRD: treatment is a deterministic $`0`$–$`1`$ step at the cutoff (everyone complies with the eligibility rule); FRD: the treatment *probability* jumps but compliance is imperfect (self-selection), and the estimand is a CACE under monotonicity and continuity (slides 5–8, 20).
- **Continuity vs local-randomization frameworks** — continuity assumes the potential-outcome regression functions are continuous in $`S`$ at $`s_0`$ (an econometric, regression-based identification); local randomization assumes that among units in a *neighborhood* of $`s_0`$ the running variable does not depend on the potential outcomes and covariates (slide 32; a potential-outcomes, RCT-like identification). Different assumptions (local randomization is the stronger one, slide 32), similar empirics (slides 9, 45).
- **Manipulation vs natural sorting** — a discontinuity in the *density* of the running variable (bunching) suggests possible manipulation, which would confound treatment; a continuous density is reassuring but not strictly required (slides 13–14).
- **Running-variable continuity vs covariate continuity** — these are distinct checks, and the deck calls neither a requirement of the design: a discontinuity in the density of $`S`$ suggests possible manipulation (slide 14), and one in the average value of pre-treatment covariates typically casts doubt on the assumptions of the design (slide 15).

## Quotes

> "Sharp RD completely violates the overlap assumption: there is zero overlap in the treatment probability at the threshold" (slide 12)

> "FRD is analogous to randomized experiment with noncompliance at cutoff" (slide 20, on the Hahn–Todd–van der Klaauw IV connection)

## Open Questions

- **Estimand field set to `[ATE, LATE]` (an array of two LOCAL effects).** The deck co-develops two estimands: the **sharp-RD** effect — the **ATE *at the threshold*** $`s_0`$ (slide 10) — and the **fuzzy-RD** effect — the **CACE = LATE *at the threshold*** (slide 20). Both are values in the schema `estimand` enum, so a YAML array is used (v2.6 multiplicity). The defining caveat, recorded here: **both are *local* effects** (at the cutoff in the continuity approach, among units near it in the local-randomization approach, slides 31 and 34), not the population ATE/LATE — a feature the enum cannot express; for the continuity approach the deck is explicit that the estimand is "the causal effect at the threshold" (slide 10).
- **`paradigm: Rubin` (dual framework).** The deck presents *two* frameworks — the **continuity-based** (econometric, nonparametric local regression) and the **local-randomization** (potential-outcomes, with the grant analysis using **principal stratification**, Li, Mattei and Mealli, 2015). The page is framed in potential outcomes throughout ($`Y(0), Y(1)`$, CACE, principal strata), so `paradigm: Rubin` is used; the continuity approach is treated as the estimation/identification layer rather than a separate paradigm (it is not Pearl- or Robins-school, so `hybrid` would mislead).
- **Slide-44 stratum-label inconsistency.** In the FRD results table, the $`h=500`$ and $`h=1000`$ blocks label the two stratum proportions $`\Pr(G_i = c)`$ (compliers) and $`\Pr(G_i = n)`$ (never-takers), but the $`h=1500`$ block labels the first row $`\Pr(G_i = a)`$ — almost certainly a deck typo for $`\Pr(G_i = c)`$ (the value ≈ 0.375 matches the complier proportion of the other bandwidths, and the grant example has no always-takers, slide 40). The CACE estimates (the substantive result) are unaffected; transcribed as given and flagged.
- **Treatment-below-cutoff convention — with an apparent slide-10 labeling inconsistency.** The deck defines $`Z = \mathbf{1}(S \le s_0)`$ (treatment for the running variable *below* the threshold, as in the income-based grant). Its slide-10 derivation, however, labels the left limit $`\lim_{s\uparrow s_0}\mathbb{E}[Y \mid S=s] = \mathbb{E}[Y(0) \mid S=s_0]`$ — written via $`\mathbb{E}[Y(0) \mid Z=0, S=s]`$, i.e. treating the below-cutoff side as **control** ($`Z=0`$), which is the *opposite* ("treatment-above-cutoff", $`Z = \mathbf{1}(S \ge s_0)`$) labeling. §Methods gives the two limits and the estimand as slide 10 prints them ($`\lim_\uparrow = \mathbb{E}[Y(0)]`$ and $`\tau^{\text{true}}_{RD} = \lim_\uparrow - \lim_\downarrow`$); this note flags the deck's internal tension rather than silently resolving it. The estimand — the ATE *at the threshold* — is identified either way; only the side-labeling/sign convention is ambiguous in the deck (which itself notes "or 0-1 reversed").

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

