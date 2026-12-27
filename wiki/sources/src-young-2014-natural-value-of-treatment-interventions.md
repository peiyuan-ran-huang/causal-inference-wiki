---
title: "Identification, Estimation and Approximation of Risk under Interventions that Depend on the Natural Value of Treatment Using Observational Data"
type: source
tags:
  - g-formula
  - extended-g-formula
  - random-dynamic-regimes
  - natural-value-of-treatment
  - threshold-intervention
  - dynamic-treatment-regime
  - IPW
  - time-varying-treatment
  - positivity
  - survival-analysis
  - g-methods
  - causal-inference
  - observational
created: 2026-06-16
last_updated: 2026-12-26
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-16
audited_by: opus-confirming-ci-audit-v1
cross_model_verified_by: codex(gpt-6)
cross_model_verified_on: 2026-12-26
sources:
  - young2014identificationestimationapproximation
citation_key: young2014identificationestimationapproximation
study_design: methods-paper
doi: 10.1515/em-2012-0001
paradigm: Robins
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-26 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1515/em-2012-0001](https://doi.org/10.1515/em-2012-0001)

# Identification, Estimation and Approximation of Risk under Interventions that Depend on the Natural Value of Treatment Using Observational Data

**Young JG, Hernán MA, Robins JM.** *Epidemiologic Methods.* 2014;3(1):1-19. doi:10.1515/em-2012-0001

## TL;DR

Proves that the **extended g-formula** — which, when well-defined and under a condition of Richardson & Robins (2013), identifies the counterfactual risk under a hypothetical intervention that depends on the *natural value of treatment* (the value treatment would take at time $`k`$ were the intervention discontinued right before $`k`$; the prototypical case is a **threshold intervention** such as: if natural exercise by the end of day $`k`$ is < 30 min, set it to 30 min, otherwise do not intervene) — is **algebraically equivalent to the ordinary (non-extended) g-formula** associated with a particular **random dynamic regime** that does *not* depend on the natural value of treatment. Given the identifying condition of Richardson & Robins (2013), this equivalence immediately yields (1) a **sufficient positivity condition** guaranteeing the extended g-formula is well-defined, and (2) **semi-parametric (e.g. IPW) alternatives** to the parametric extended g-formula. Finally, because natural-value interventions are generally not physically implementable, the paper defines an **intention-based plausible approximation** plus an untestable "natural value of treatment assumption" under which the approximation is exact.

## Background

The **extended g-formula** was introduced by Robins et al. (2004) to estimate, from observational data, the risk of failure under hypothetical interventions in which a subject's treatment at time $`k`$ is "assigned based on the natural value of treatment at $`k`$; that is, the value of treatment that would have been observed at $`k`$ were the intervention discontinued right before $`k`$" (p. 1, Abstract). Several authors have applied the **parametric** extended g-formula to estimate long-term risk under time-varying lifestyle interventions: Taubman et al. (2009) estimated the 20-year risk of coronary heart disease (CHD) in the Nurses' Health Study under the threshold intervention "If a subject's natural value of exercise by the end of day $`k`$ is less than 30 minutes, set her exercise on day $`k`$ to exactly 30 minutes; otherwise, do not intervene on her on that day" (p. 1); see also Lajous et al. (2013), Danaei et al. (2013), and García-Aymerich et al. (2014). Taubman et al. (2008) named this special case a **threshold intervention** (Section 1).

Non-parametrically, the extended g-formula differs from the (non-extended) g-formula of Robins (1986) by including two extra ingredients: "(i) a specific user-supplied intervention density that depends on the natural value of treatment at each $`k`$ and (ii) the density of natural treatment itself at each $`k`$ conditional on past measured confounders" (Section 1).

A recent prior result is that of **Richardson & Robins (2013)**, who "defined a condition such that the extended g-formula non-parametrically identifies risk under an intervention that depends on the natural value of treatment ... provided this expression is well-defined" (Section 1). This paper *complements* that result: it does not re-derive identification but instead establishes an algebraic equivalence that supplies the missing **positivity** condition (so that "well-defined" is guaranteed) and the missing **semi-parametric estimators**. Prior to this work, "there has been no consideration of the limits on physical implementation of interventions that depend on the natural value of treatment" (Section 1), which motivates the approximation in Section 6.

## Methods

### Target estimand

The target is the **counterfactual cumulative risk of failure by the end of follow-up $`K+1`$** that would have been observed had all subjects followed a hypothetical treatment regime, estimated from observational data (Section 2). The regimes of interest are *generalized*: they may be deterministic or random, static or dynamic, and — in Section 4 — may depend on the natural value of treatment. Because the paper foregrounds identification/estimation of the **risk under a single (possibly dynamic, threshold-type) regime** rather than a single labeled contrast of two static regimes, the `estimand` frontmatter enum is intentionally **omitted**: the quantity does not map cleanly to `ATE`/`ATT`/etc.

### Data structure (Section 2)

For each subject (i.i.d., subscript $`i`$ suppressed) and each follow-up time $`k = 0, \ldots, K{+}1`$:
- $`D_k`$ = indicator of failure (e.g. CHD) by $`k`$;
- $`L_k`$ = vector of measured confounders at the start of $`k`$ (e.g. smoking, BMI, diet);
- $`A_k`$ = treatment observed during $`k`$ (e.g. daily minutes of exercise).

Within each $`k`$, $`D_k`$ precedes $`(L_k, A_k)`$. Overbars denote history ($`\bar{A}_k = (A_0, \ldots, A_k)`$). In most conditioning events the paper prints the survival history $`\bar{D}_k = 0`$; this page writes $`D_k = 0`$, the same event, since failure is permanent. For simplicity the paper assumes no loss to follow-up, no competing risks, and perfect measurement, and sets $`L_k = A_k = 0`$ once $`D_k = 1`$ (Section 2).

### Classification of interventions not depending on the natural value (Section 2)

A regime not depending on the natural value is a rule assigning treatment at $`k`$ as an independent draw from an **intervention density** $`f^{int}(a_k \mid \bar{l}_k, \bar{a}_{k-1}, D_k = 0)`$ that may, at most, depend on $`(\bar{a}_{k-1}, \bar{l}_k)`$ (Robins 1986). Regimes are classified along two axes:
- **deterministic** (the density takes only 0/1) vs **random**;
- **static** ($`a^g_k`$, or for a random regime the intervention density, does not depend on any component of $`\bar{l}_k`$) vs **dynamic**.

This yields four prototypes, all illustrated with daily-exercise examples (Section 2): deterministic-static (set exercise to 30 min every day), deterministic-dynamic (if BMI at the start of the day is $`\geq 25`$ set exercise to 30 min, else 60 min), random-static, and random-dynamic. Treatment assignment under any such regime is conditional on surviving to $`k`$ (the event $`D_k = 0`$).

### Interventions depending on the natural value (Section 4)

The **natural value of treatment** $`A^*_k`$ is the value treatment would take at $`k`$ were the intervention discontinued right before $`k`$. In an observational study (no intervention is made), $`A^*_k`$ equals the observed $`A_k`$. Interventions that may also depend on $`A^*_k`$ are represented by a density $`f^d(a_k \mid a^*_k, \bar{l}_k, \bar{a}_{k-1}, D_k = 0)`$. The Taubman threshold intervention is eq. [5]:

```math
\text{If } a^*_k \le 30:\; f^d = 1 \text{ iff } a_k = 30;\qquad \text{If } a^*_k > 30:\; f^d = 1 \text{ iff } a_k = a^*_k.
```

### The g-formula and the extended g-formula

The (non-extended) **g-formula** [3] for risk by $`K+1`$ under any $`f^{int}`$ (Robins 1986; proof in the appendix of Young et al. 2011, following Lemma 4.2 of Robins 1986; in the last factor the paper prints $`\bar{l}_{j-1}`$, while Section 2 defines this density with $`\bar{l}_j`$):

```math
\sum_{\bar{a}_K} \sum_{\bar{l}_K} \sum_{k=0}^{K} \Pr[D_{k+1}{=}1 \mid \bar{L}_k{=}\bar{l}_k, \bar{A}_k{=}\bar{a}_k, D_k{=}0] \prod_{j=0}^{k} \Big\{ \Pr[D_j{=}0 \mid \bar{L}_{j-1}{=}\bar{l}_{j-1}, \bar{A}_{j-1}{=}\bar{a}_{j-1}, D_{j-1}{=}0]\, f(l_j \mid \bar{l}_{j-1}, \bar{a}_{j-1}, D_j{=}0)\, f^{int}(a_j \mid \bar{l}_{j-1}, \bar{a}_{j-1}, D_j{=}0) \Big\}
```

The **extended g-formula** [6] (Robins et al. 2004) for an intervention density $`f^d`$ adds the **natural-treatment density** $`f(a^*_j \mid \bar{l}_j, \bar{a}_{j-1}, D_j{=}0)`$ and replaces $`f^{int}`$ by $`f^d`$:

```math
\sum_{\bar{a}_K} \sum_{\bar{a}^*_K} \sum_{\bar{l}_K} \sum_{k=0}^{K} \Pr[D_{k+1}{=}1 \mid \ldots] \prod_{j=0}^{k} \Big\{ \Pr[D_j{=}0 \mid \ldots]\, f^d(a_j \mid a^*_j, \bar{l}_j, \bar{a}_{j-1}, D_j{=}0)\, f(a^*_j \mid \bar{l}_j, \bar{a}_{j-1}, D_j{=}0)\, f(l_j \mid \bar{l}_{j-1}, \bar{a}_{j-1}, D_j{=}0) \Big\}
```

### The central equivalence result (Section 4)

The paper's core contribution. Define the **implied intervention density** [7] by marginalizing the user-supplied $`f^d`$ over the observational density of the natural treatment $`A^*_k = A_k`$:

```math
f^{int}(a_k \mid \bar{l}_k, \bar{a}_{k-1}, D_k{=}0) = \sum_{a^*_k} f^d(a_k \mid a^*_k, \bar{l}_k, \bar{a}_{k-1}, D_k{=}0)\, f^{obs}(a^*_k \mid \bar{l}_k, \bar{a}_{k-1}, D_k{=}0)
```

For this implied $`f^{int}`$, the extended g-formula [6] **equals** the (non-extended) g-formula [3] — because $`A^*_k`$ is absent from the conditioning set of the outcome probabilities. This **implied rule is a random dynamic regime** (for the threshold rule [8] below, since $`f^{obs}`$ is generally a non-degenerate density). For the Taubman threshold $`f^d`$ of eq. [5], the marginalization [7] evaluates to eq. [8]: $`f^{int} = \Pr^{obs}(A_k \le a_k \mid \cdot)`$ if $`a_k = 30`$, $`f^{int} = f^{obs}(a_k \mid \cdot)`$ if $`a_k > 30`$, and $`0`$ if $`a_k < 30`$.

### Estimation (Section 5)

**Parametric (5.1):** the parametric (extended) g-formula (Robins 1986; Robins et al. 2004; Taubman et al. 2009) parametrically models each component density and uses Monte Carlo simulation over generated histories. Its 5-step algorithm sets baseline confounders and natural treatment to the observed sample values (no density is modelled there), generates them at each later time, assigns treatment under the rule of interest, computes the discrete failure hazard, and averages the cumulative failure probability by $`K+1`$ over generated histories (a SAS macro is at `www.hsph.harvard.edu/causal/software`). The algorithm "effectively ignores" the marginalization [7]: it generates $`A^*_k`$ at each $`k`$ regardless of whether the explicit intervention depends on it.

**Semi-parametric / IPW (5.2):** following Cain et al. (2010), an IPW risk estimator solves the estimating equation [10] $`\sum_{i=1}^{n}\sum_{k=0}^{K} U_{i,k}(\psi, \hat{\alpha}) = 0`$ with $`U_{i,k}(\psi, \hat{\alpha}) = (D_{i,k+1} - \lambda(k, \psi))(1 - D_{i,k}) W_{i,k}(\hat{\alpha})`$ and weights [11]

```math
W_{i,k}(\alpha) = \frac{\prod_{j=0}^{k} f^{int}(A_{i,j} \mid \bar{L}_{i,j}, \bar{A}_{i,j-1}, D_j{=}0)}{\prod_{j=0}^{k} f^{obs}(A_{i,j} \mid \bar{L}_{i,j}, \bar{A}_{i,j-1}, D_j{=}0; \alpha)}
```

where $`\lambda(k, \psi)`$ is a flexible hazard function. If the treatment model is correctly specified and some $`\psi_0`$ satisfies the weighted hazard relation [12], the g-formula [3] equals [14] $`\sum_{k=0}^{K} \lambda(k, \psi_0) \prod_{j=0}^{k-1}(1 - \lambda(j, \psi_0))`$; the IPW estimate $`\hat{\psi}`$ is plugged into [14]. A Cox marginal structural model can borrow information across regimes when few subjects follow the target regime (Robins 2000). Crucially, to extend IPW to an explicit $`f^d`$ intervention one **must** substitute the marginalization [7] for $`f^{int}`$ in the numerator — "semi-parametric methods cannot 'ignore'" the marginalization the way the parametric algorithm does. The paper also relates this to the estimators of Díaz Muñoz & van der Laan (2011, 2012; the latter for a shift of the treatment density) and Haneuse & Rotnitzky (2013), whose regimes might be read as implied random dynamic regimes.

## Identification

The three **g-specific identifying conditions** (Section 3), stated for each deterministic regime $`g \in \mathcal{G}`$ and each $`k = 0, \ldots, K`$:

1. **Consistency:** if $`\bar{A}_{k+1} = \bar{A}^g_{k+1}`$, then $`\bar{D}_{k+1} = \bar{D}^g_{k+1}`$ and $`\bar{L}_{k+1} = \bar{L}^g_{k+1}`$.
2. **Exchangeability** [1] (sequential): $`(D^g_{k+1}, \ldots, D^g_{K+1}) \perp\!\!\!\perp A_k \mid \bar{L}_k = \bar{l}_k, \bar{A}_{k-1} = \bar{a}^g_{k-1}, D_k = 0`$. This "encodes the assumption that the measured history $`(\bar{L}_k, \bar{A}_{k-1})`$ is sufficient to control confounding for the effect of treatment at $`k`$ on future outcomes. It is often referred to as the assumption of no unmeasured confounding" (Section 3).
3. **Positivity** [2]: if $`f_{\bar{A}_{k-1}, \bar{L}_k, D_k}(\bar{a}^g_{k-1}, \bar{l}_k, 0) \neq 0`$, then the observed treatment density $`f^{obs}(a^g_k \mid \bar{l}_k, \bar{a}^g_{k-1}, D_k = 0) > 0`$ with probability 1.

For a given $`f^{int}`$, these need hold only for the subset of deterministic regimes $`g`$ that receive non-zero weight in the weighted-average representation (Appendix A).

**For interventions depending on the natural value**, Richardson & Robins (2013) give a separate condition sufficient for identification, informally "the assumption that $`A^*_k`$ is not a confounder and has no effect on the outcome except through future treatment" (Section 4). This condition is **generally more stringent** than the exchangeability [1] needed for the implied random dynamic regime [7] — under the null, an exception, the two are equivalent (Section 4; see also Richardson & Robins 2013 §5.6 and Appendix B).

**Key identification corollary:** because [6] equals [3] evaluated at the implied $`f^{int}`$, the *single* positivity condition [2] for the implied regime guarantees that **both** g-formulas are well-defined. This is the paper's promised *sufficient positivity condition* for the extended g-formula. Notably, the naive reading that positivity must fail for a threshold intervention (no subject who exercised < 30 min is "following" the intervention) is dissolved: given appropriate identification conditions, one need not observe subjects literally following the natural-value intervention, only subjects following the *implied random dynamic regime* [7] (Conclusions).

## Results

This is a theoretical/methods paper; its "results" are the propositions above, with worked examples in Appendices A (numerical) and B (identification).

**Main analytic results.** (i) Algebraic equivalence of the extended g-formula [6] and the non-extended g-formula [3] evaluated at the implied density [7]; (ii) a sufficient positivity condition [2] for the extended g-formula; (iii) semi-parametric (IPW) estimators of risk under natural-value interventions; (iv) a plausible intention-based approximation [15] with an untestable exactness assumption.

**Numerical example (Appendix A).** A hypothetical sequentially randomized trial with $`K = 1`$, all binary $`(A_0, L_1, A_1)`$, no failures before end of follow-up, and a single baseline covariate value $`L_0 = l_0`$ (depicted as a structural tree graph, Figure 1). Overall survival is $`\tfrac{52}{100}`$ (52 of 100 at-risk subjects have $`D_2 = 0`$). This is shown to equal the weighted average $`\sum_{g \in \mathcal{G}} \mathrm{wt}(g)\,\text{“Pr”}[D^g_2 = 0]`$ over the deterministic regimes that can be followed in the trial. For the contributing subset $`(g_1, \ldots, g_6)`$ the weights are

```math
\mathrm{wt}(g_1) = \tfrac{1}{5},\;\; \mathrm{wt}(g_2) = \tfrac{9}{40},\;\; \mathrm{wt}(g_3) = \tfrac{3}{40},\;\; \mathrm{wt}(g_4) = \tfrac{1}{5},\;\; \mathrm{wt}(g_5) = \tfrac{3}{40},\;\; \mathrm{wt}(g_6) = \tfrac{9}{40}
```

which sum to 1. The deterministic-regime survival probabilities include $`\text{“Pr”}[D^{g_1}_2 = 0] = \tfrac{5}{8}`$ and $`\text{“Pr”}[D^{g_2}_2 = 0] = \tfrac{1}{2}`$ (regimes that allow an unobserved treatment/covariate pattern, e.g. $`g_7 = (0,0)`$, contribute zero weight).

**Approximation (Section 6).** Since once a subject has exercised < 30 min by the end of day $`k`$ she cannot then have exercised 30 min, natural-value interventions are generally not implementable. Let $`X_k`$ be the subject's stated *intended* treatment on day $`k`$, measured at the start of that day. The plausible approximation $`f^d(a_k \mid x_k, \bar{l}_k, \bar{a}_{k-1}, D_k = 0)`$ applies the same rule with $`X_k`$ in place of $`A^*_k`$; [15] writes it out for the threshold rule [5]. Under the **natural value of treatment assumption** (under any intervention and for all $`k`$, every subject's intended value equals what her behavior would be were the intention-based intervention discontinued right before $`k`$), the approximation is *exact*; given further that intention has no direct effect on the outcome except through future treatment, the risks under the two rules coincide, and all identification/estimation results of Sections 4 and 5 carry over. The observational-data implication is eq. [16]: if $`X_k = x_k`$ and $`A^*_k = a^*_k`$ then $`x_k = a^*_k`$. When [16] fails, $`f^d(a_k \mid x_k, \cdot)`$ is simply a deterministic dynamic regime $`g`$ (with $`L_k`$ augmented by $`X_k`$), identified by the deterministic g-formula [4] given the assumptions of Section 3 for that $`g`$; when [16] holds, positivity [2] necessarily fails for that $`g`$ (since $`a^g_k \ge 30`$, $`f^{obs}(a^g_k \mid \bar{x}_k, \bar{l}_k, \bar{a}^g_{k-1}, D_k = 0) = 0`$ whenever $`x_k < 30`$).

## Figures

The text layer labels three figures (Figure 1–3); all three were extracted by Docling with tier-1 captions over the full page range (`extraction_caveats: []`, no over-extraction). Captions below are de-corrupted against the source PDF — the Docling text layer renders the CID-font math as mojibake (e.g. `K ¼ 1` → $`K = 1`$; `ðA_0, L_1, A_1Þ` → $`(A_0, L_1, A_1)`$; `Gða--Þ` → $`\mathcal{G}(\bar{a})`$).

### Figure 1 (page 13)
![Figure 1](../source-figures/young-2014-natural-value-of-treatment-interventions/raw/fig-01-page-13.png)

*Figure 1 | A hypothetical sequentially randomized trial for $`K = 1`$ and all binary $`(A_0, L_1, A_1)`$.*

*Figure from Young et al. (2014), [original source](https://doi.org/10.1515/em-2012-0001). © its authors or publisher; not covered by this repository's licence.*

A structural tree graph (Robins 1986) for the Appendix A numerical example, with branch counts ($`L_0 = l_0`$: 100; $`A_0 = 0`$: 40, $`A_0 = 1`$: 60; ...) from which the intervention density in Appendix A is read.

### Figure 2 (page 15)
![Figure 2](../source-figures/young-2014-natural-value-of-treatment-interventions/raw/fig-02-page-15.png)

*Figure 2 | (i) A causal DAG representing underlying data generating assumptions for a simple time-varying observed data structure. (ii) A SWIG $`\mathcal{G}(\bar{a})`$ based on a transformation of the causal DAG in (i).*

*Figure from Young et al. (2014), [original source](https://doi.org/10.1515/em-2012-0001). © its authors or publisher; not covered by this repository's licence.*

### Figure 3 (page 17)
![Figure 3](../source-figures/young-2014-natural-value-of-treatment-interventions/raw/fig-03-page-17.png)

*Figure 3 | (i) A SWIG $`\mathcal{G}(g)`$ under which the intervention $`g`$ does not depend on the history of the natural value of treatment. (ii) A SWIG $`\mathcal{G}(g)`$ under which the intervention $`g`$ does depend on some function of this history.*

*Figure from Young et al. (2014), [original source](https://doi.org/10.1515/em-2012-0001). © its authors or publisher; not covered by this repository's licence.*

## Limitations

Stated by the authors:

1. **Implementability of natural-value interventions.** "Such interventions are generally not plausible in practice" (Section 6) — the motivation for the intention-based approximation, which the paper shows to be exact under an **untestable** "natural value of treatment assumption".
2. **Stringency of the identifying condition.** The Richardson & Robins (2013) condition for natural-value interventions is generally stricter than the exchangeability [1] needed for the implied random dynamic regime [7]; under the null the two are equivalent (Section 4).
3. **Parametric g-formula vulnerabilities.** May be subject to bias from model misspecification and the **g-null paradox** (Robins & Wasserman 1997) (Section 5.2) — a key motivation for the semi-parametric alternatives.
4. **Practical positivity violations.** Practical violations may influence the performance of the estimators (Petersen et al. 2012; Section 5.2).
5. **Simplifying assumptions of the data structure.** No loss to follow-up, no competing risks, perfect measurement (Section 2) — relaxations are outside the paper's scope.

## Connections

- [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md) (uses) — the parametric g-formula, which Robins et al. (2004) and Taubman et al. (2009) extended to natural-value interventions; this paper shows that the g-formula behind the extended form equals a non-extended one for a random dynamic regime
- [src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments](src-hernan-2020-what-if-ch21-g-methods-for-time-varying-treatments.md) — textbook treatment of g-methods for time-varying treatments (the machinery of this paper)
- [src-hernan-2020-what-if-ch19-time-varying-treatments](src-hernan-2020-what-if-ch19-time-varying-treatments.md) — time-varying treatments and treatment strategies/regimes
- [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) — IP weighting, the basis of the Section 5.2 semi-parametric estimator, and MSMs, an option there when few subjects follow the regime
- [ip-weighting](../methods/ip-weighting.md) (uses) — the IPW risk estimator (Cain et al. 2010) extended here to implied random dynamic regimes
- [consistency](../assumptions/consistency.md) (assumes) — the consistency identifying condition (Section 3)
- [intervention-specification-ambiguity](../syntheses/intervention-specification-ambiguity.md) — natural-value / threshold interventions bear directly on whether a hypothetical intervention is well-defined and implementable
- [vague-intervention](../pitfalls/vague-intervention.md) (contradicts) — the interventions here are precisely specified but generally not implementable as stated; the intention-based approximation is one response to the implementability gap
- Assumption: [positivity](../assumptions/positivity.md) (assumes) — the sufficient positivity condition is the paper's headline corollary
- Assumption (page not yet created): sequential-exchangeability (assumes) — the exchangeability condition [1], stated for each time $`k`$
- Related source (not yet ingested): Richardson & Robins (2013) — the identifying condition this paper complements
- Related source (not yet ingested): Cain et al. (2010) — the IPW estimator under dynamic regimes adapted in Section 5.2
- [src-chiu-2021-estimating-effect-nutritional-interventions](src-chiu-2021-estimating-effect-nutritional-interventions.md) — Chiu et al. (2021) "Estimating the effect of nutritional interventions using observational data: the American Heart Association's 2020 Dietary Goals and mortality"; applies threshold interventions in nutrition

## Common confusions

Per CLAUDE.md Disambiguation Dictionary (Tier 1 Q4 mandatory):

- **Identification vs Estimation** — The paper's title and structure literally separate the two: **identification** (Sections 3-4: when can observational data recover the counterfactual risk — the equivalence and positivity results) versus **estimation** (Section 5: parametric vs semi-parametric/IPW procedures, given identification). The equivalence [6]=[3] is algebraic. For *identification* it gives a sufficient positivity condition (for the formula to be well-defined), while identification of the risk under a natural-value intervention rests in this paper on the condition of Richardson & Robins (2013); for *estimation* it opens the way to semi-parametric alternatives such as the IPW machinery. Confusing them would, e.g., misread the g-null paradox (an estimation problem of the parametric procedure) as an identification failure.
- **Identifiability vs Identifying assumption** — The Richardson & Robins (2013) condition is an *identifying assumption* (a substantive premise; informally, $`A^*_k`$ is not a confounder and has no effect on the outcome except through future treatment); *identifiability* is the resulting property that the extended g-formula recovers the target risk once that assumption holds, provided the expression is well-defined.
- **Conditional exchangeability vs No unmeasured confounding** — The paper labels condition [1] "Exchangeability", without the word "conditional"; it is a (sequential) independence statement conditional on the measured history, and is "often referred to as the assumption of no unmeasured confounding" (Section 3).

## Quotes

> "we complement this result by showing that the extended g-formula associated with an intervention depending on the natural value of treatment is algebraically equivalent to the (non-extended) g-formula associated with a particular random dynamic regime that does not depend on this value." (p. 1, Abstract)

> "a subject's treatment at time $`k`$ is assigned based on the natural value of treatment at $`k`$; that is, the value of treatment that would have been observed at $`k`$ were the intervention discontinued right before $`k`$." (p. 1, Abstract)

> "once we observe that a subject has exercised 20 minutes by the end of day $`k`$ we cannot subsequently intervene and make her exercise any more (or any fewer) minutes by the end of that day." (Section 1)

> "This positivity result, coupled with the results of Richardson and Robins (2013), now provides a formal causal framework for previously published applications of the parametric extended g-formula to estimate risk under threshold interventions in observational studies." (Section 7, Conclusions)

> "The assumption of positivity is often informally described as the assumption that there are at least some subjects in the observational study who are observed to follow the hypothetical intervention of interest within every possible level of the "past"." (Section 7, Conclusions)

## Open Questions

1. How does the intention-based approximation (Section 6) perform empirically — i.e., how sensitive are risk estimates to violations of the untestable "natural value of treatment assumption"?
2. How does this 2014 equivalence relate to the later **modified treatment policy / LMTP** literature (Díaz, Williams, Hoffman, Schenck; Haneuse & Rotnitzky stochastic interventions)? The implied-density construction [7] reads as a precursor to longitudinal modified treatment policies.
3. In high-dimensional settings the implied density [7] requires estimating $`f^{obs}(a^*_k \mid \cdot)`$; how does estimation error in this observed-treatment density propagate into the IPW weights [11], and how does it interact with practical positivity violations?
4. Under what realistic data-generating mechanisms is the Richardson & Robins (2013) condition (more stringent than sequential exchangeability) plausible, given $`A^*_k`$ is, in observational data, identical to the observed $`A_k`$?

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- _Audit history before this log (reconstructed from frontmatter):_ ingested via `/ingest` → AI confirming substantive + CI audit (`audit-passed`, `audited_by: opus-confirming-ci-audit-v1`) → cross-model check-triage-fix converged → `ai-verified` (`cross_model_verified_by: codex(gpt-5.5)`). Dates per frontmatter `created` / `audited_on` / `cross_model_verified_on`.
- 2026-06-21 [hardening-sweep]: full-80 leg ADR-0009 3-finder Opus sweep (Batch 6 FINAL; red-line 2; large page → blind-subagent thorough audit). **Swept clean — 0 confirmed findings** (all 3 figure locators [PDF p.13/15/17], Appendix-A weights [1/5, 9/40, 3/40], survival values [52/100, 5/8, 1/2], g-formula conditioning sets, all 5 quotes, every ref attribution verified clean). No change; stays `ai-verified`. Report `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch6.md`.
- 2026-06-23 [wiki-log-harmonization]: this `## Wiki Log` section created (H2, ADR 0010) — back-filling the pre-existing audit trail. Audit-infra write (ADR 0009 Q-ops 9 — no stale-reverify); no content change.

</details>
