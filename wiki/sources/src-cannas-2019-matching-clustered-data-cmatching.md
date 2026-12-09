---
title: "Matching with clustered data: the CMatching package in R"
type: source
tags:
  - causal-inference
  - observational
  - matching
  - propensity-score
  - clustered-data
  - multilevel
  - PSM
  - ATT
  - R
  - software
created: 2026-06-25
last_updated: 2026-06-26
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-26
audited_by: opus-confirming-ci-audit-wf-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-26
sources:
  - cannas2019matchingclustereddata
citation_key: cannas2019matchingclustereddata
study_design: methods-paper
doi: 10.32614/RJ-2019-018
paradigm: Rubin
estimand: ATT
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-26 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.32614/RJ-2019-018](https://doi.org/10.32614/RJ-2019-018)

# Matching with clustered data: the CMatching package in R

## TL;DR
A **methods/software paper** (Cannas & Arpino; *The R Journal* 11/01, June 2019) presenting **CMatching**, an R package that adapts greedy (caliper) matching to **clustered / hierarchical observational data**. It implements two algorithms — **within-cluster matching** (`MatchW`, force every match inside the same cluster) and **preferential within-cluster matching** (`MatchPW`, match within-cluster first, then recover unmatched treated units across clusters) — both built as wrappers around the `Match` function of the `Matching` package. The output is a matched dataset plus a model-based **ATT** estimate (the package default estimand) with standard errors adjusted for within-cluster correlation, together with a `CMatchBalance` diagnostics wrapper. The key design rationale: when **cluster-level confounders are unobserved**, within-cluster matching attains exact balance on *all* cluster-level variables (observed and unobserved) by construction, at the cost of dropped (unmatched) treated units; preferential within-cluster trades some of that cluster-level balance for fewer drops. The package is demonstrated on NELS-88 school-clustered data, estimating the effect of doing math homework on math proficiency.

## Background
Causal inference with observational data "usually requires a preliminary stage of analysis corresponding to the design stage of an experimental study," whose aim is to reduce imbalance in the covariate distribution across treated and untreated units before estimating the parameter of interest (Stuart, 2010). Matching can be done directly on the covariates (multivariate matching) or on the **propensity score** — the probability of treatment given the covariates (Rosenbaum and Rubin, 1983) — a one-dimensional summary that "mitigates the difficulty of matching observations in high dimensional spaces." Established propensity-score techniques include stratification, propensity score weighting (PSW), and propensity score matching (PSM).

While matching with **unstructured** data is now a standard tool (Imbens and Rubin, 2016), the increasing availability of **clustered (nested, hierarchical)** observational data poses new challenges: confounders may exist at both the **individual** and the **cluster** level. The authors are explicit that this setting differs from clustered observational data in which a treatment is non-randomly assigned to *all* units in a cluster (the cluster-level-treatment case addressed by Zubizarreta and Keele, 2017); here treatment is assigned at the individual level within clusters. When relevant confounders are observed at both levels, a standard analysis adjusting for all of them is reasonable; the hard case is when **only the cluster label is observed but not the cluster-level variables**. Two extremes are then available: a **pooled** strategy that ignores the clustering (implicitly assuming cluster-level variables are not important confounders), or a **within-cluster** strategy that exploits the cluster labels. Prior proposals include propensity-score weighting for clustered data (Li et al., 2013, who showed analytically and by simulation that accounting for clustering reduces bias "when clusters matter"), multilevel estimation of the propensity score (Arpino and Mealli, 2011), and caliper matching for clustered data (Rickles and Seltzer, 2014; Arpino and Cannas, 2016). CMatching implements the Arpino and Cannas (2016) algorithms, filling a gap the authors note in the existing R matching ecosystem (`Matching`, `MatchIT`, `optmatch`, `quickmatch`, `designmatch`): at the time of writing, none of those packages "offers specific routines for clustered data."

## Methods
The paper works in the **Rubin/Neyman potential-outcomes framework**: for each unit, potential outcomes `Y1`, `Y0` are "the outcome we would observe under assignment to the treatment and control group, respectively" (Holland, 1986), with the observed outcome linked by $`Y = T \cdot Y_1 + (1-T) \cdot Y_0`$. The causal estimands of interest are the **Average Treatment effect** $`ATE = E[Y_1 - Y_0]`$ and, "more often," the **Average Treatment effect on the treated (ATT)** — the analogous contrast restricted to the treated, which is the package default ("default, but the user can choose also other estimands").

**Greedy caliper matching.** A greedy matching procedure (the kind CMatching adapts) proceeds: (1) fix the **caliper** (a maximum allowed matching distance, expressed in standard-deviation units of the covariates or the propensity score); (2) match each treated unit to control unit(s) at minimum covariate distance, provided distance < caliper; (3) measure residual covariate imbalance and count unmatched units (**drops**); (4) judge whether balance and drops are acceptable, otherwise revise. Optimal matching (minimizing the cost globally, order-independent) is contrasted with greedy matching (minimizing locally, step by step, more scalable).

**The two clustered algorithms** modify step 2:
- **Within-cluster matching** (Algorithm 1, `MatchW`): step 2′ — match each treated unit with control unit(s) *in its own group j* at minimum covariate distance (< caliper). This guarantees exact balance on cluster-level covariates but "may result in a large number of unmatched units (drops)," increasing the risk of **bias due to incomplete matching** (Rosenbaum and Rubin, 1985), "in particular when the clusters are small."
- **Preferential within-cluster matching** (Algorithm 2, `MatchPW`): step 2″(a) match within group j; step 2″(b) match each treated unit still unmatched from step (a) with control unit(s) in *some group different from j* (< caliper). This recovers unmatched treated units in a second stage — an intermediate approach between fully pooled and fully within-cluster matching.

**Estimation.** After the matched dataset is built, the ATT and its standard error are estimated from a simple regression model (their equation 1):

```math
Y_{ij} = \alpha_j + T_{ij}\,\beta
```

— a linear regression with **clustered standard errors** to account for within-cluster dependence in the outcome (Arpino and Cannas, 2016). The resulting estimate is the difference of outcome means across treated and controls computed on the matched data, $`\widehat{ATT} := \text{mean}(Y \mid T=1) - \text{mean}(Y \mid T=0)`$. Standard errors use the **cluster bootstrapping** method of Cameron et al. (2011), implemented via the `multiwayvcov` package. The authors stress that SE estimation for PSM in clustered observational studies "is a difficult problem requiring prudence from the researcher": closed formulae exist for weighting estimators (Li et al., 2013), but post-PSM SE estimation relies on approximation (Cafri et al., 2018), modelling assumptions (Arpino and Cannas, 2016), or simulation (Rickles and Seltzer, 2014).

**Package API.** The main function `CMatch` dispatches to `MatchW` / `MatchPW` via a `type` argument (`"within"` / `"pwithin"`) plus a `G` argument for the cluster variable; it is deliberately framed in the `Match`-function style so existing `Matching` users can implement clustered PSM "in a familiar setting." The package's functions (Table 2):

| Function | Description | Input | Output |
|---|---|---|---|
| `CMatch` | Match | X, T, G | A matched dataset |
| `MatchW` | Match within | X, T, G | A matched dataset |
| `MatchPW` | Match preferentially within | X, T, G | A matched dataset |
| `summary.Match` | S3 method for CMatch objects | A matched dataset | General summaries |
| `CMatchBalance` | Balance analysis | A matched dataset | Balance summaries |

`CMatchBalance` is a wrapper of the `Matching` package's `MatchBalance`, offering a large suite of pre/post-matching balance diagnostics (measured globally, not by group). A note on scope: CMatching uses the **same caliper across clusters** — the main difference from `Matchby` (in `Matching`), which exactly matches on a categorical variable and recalculates the caliper within each subset; `MatchW` estimates therefore generally differ from `Matchby`, and unlike `Matchby`, CMatching adjusts standard errors for within-cluster outcome correlation and reports per-cluster statistics (e.g., number of drops).

## Identification
The paper's identification logic is the standard **unconfoundedness / no-unmeasured-confounding** (conditional exchangeability) assumption of the Rubin causal model: in an observational study, matching is used "to balance covariates across treated and control units" so that, conditional on the matched covariates, the relation $`E(Y_k) = E(Y \mid T=k)`$ can be exploited to impute the unobserved potential outcomes. The authors are candid that unconfoundedness is an assumption that the data may not satisfy: in the NELS-88 demonstration they note that potentially important confounders (students' motivation, parents' involvement) are unobserved, so "to make the unconfoundedness assumption more plausible, richer data should be used," and "the following estimates should be interpreted with caution."

The methodological contribution is what within-cluster matching buys for **cluster-level** confounding. By forcing treated and control units into the same cluster, within-cluster matching "guarantees a perfect balance of all other [cluster]-level variables (even unobservable)" not included in the propensity-score model — i.e., it controls for unobserved cluster-level confounders by design. This is the identification advantage when a researcher suspects important but unmeasured cluster-level confounders. Crucially, **preferential** within-cluster matching does *not* inherit this guarantee: because some treated units are matched across clusters, it "is not able to perfectly balance cluster level variables as the within-cluster approach." The choice between the two algorithms is therefore a trade-off between exact unobserved-cluster-confounder control (within-cluster) and fewer dropped treated units (preferential within-cluster); the authors suggest running both and comparing as "a sort of sensitivity analysis."

Two further identification-relevant qualifications: (i) **overlap/positivity** is operationalized through the caliper — units with no within-caliper counterpart are dropped, and incomplete matching can make the matched treated sample non-representative of the original treated population (incomplete-matching bias; Rosenbaum and Rubin, 1985); (ii) within-cluster matching balances cluster-level confounders but does **not** by itself resolve **individual-level** unobserved confounding, which still requires the individual-level covariates / propensity-score model to be adequate.

## Results
The package is illustrated on **NELS-88** data — described by the authors only as "a nationally representative, longitudinal study of 8th graders in 1988 in the US, called NELS-88." The `schools` data shipped with CMatching is a subsample (Kraft and de Leeuw, 1998) of **10 handpicked schools** from the 1003 schools in the full dataset: **260 observations on 19 variables**. The treatment is a binary indicator (1 = at least one hour of math homework per week, 0 otherwise); the outcome is math proficiency on a discrete 0–80 scale. Student-level confounders used: `ses` (a standardised continuous family socio-economic-status measure), `sex` (1 = male, 2 = female), `white` (1 = white, 0 = other); plus one school-level confounder, `public` (1 = public, 0 = private). The sample is "fairly balanced" — **128 treated and 132 control** — but the proportion treated ranges from **20% to 78%** across schools, and one school (code 62821) has **52 treated vs 15 control**, a configuration that makes within-cluster matching harder where controls are scarce.

Propensity scores were estimated by a main-effects logistic regression `glm(T ~ ses + as.factor(sex) + white + public, family=binomial(link="logit"))`. Within-cluster PSM (`CMatch(type="within", ...)`, default settings: 1:1 matching with replacement, caliper = 0.25 SD of the estimated propensity score) gave an **estimated ATT of 5.2353 (SE 2.0677)**; of 128 treated, **119 found a match and 9 were dropped** (overall drop fraction 0.0703); in one school (68448), 5 of 13 treated students were dropped for lack of an in-school control within the caliper. Balance (average absolute standardized mean difference, **asam**) fell from an initial **34** to **6.63** after matching; `public` attained *exact* matching (a consequence of within-cluster matching), `ses` improved markedly, while `white` actually worsened slightly (from 3.31% to 9.75%). Preferential within-cluster PSM matched **all 128 treated (0 drops)**, recovering the 9 within-caliper-failures via across-cluster matches, but left a residual school-level imbalance on `public` of 3.2% (since not all treated were matched within school).

The head-to-head comparison of within vs preferential-within matching, for both propensity-score (PSM) and Mahalanobis (MAH) distance, is the paper's central quantitative result (**Table 3, p. 11**):

| Statistic | PSM within | PSM pwithin | MAH within | MAH pwithin |
|---|---|---|---|---|
| Orig. number of obs. | 260 | 260 | 260 | 260 |
| Orig. number of treated obs. | 128 | 128 | 128 | 128 |
| Matched number of treated obs. | 119 | 128 | 84 | 128 |
| Number of drops | 9 | 0 | 44 | 0 |
| ASAM before | 34.05 | 34.05 | 34.05 | 34.05 |
| ASAM after | 6.63 | 8.13 | 0.47 | 6.31 |
| ATT | 5.24 | 5.18 | 4.25 | 4.34 |
| SE | 2.07 | 2.14 | 2.23 | 1.83 |

*(PSM = propensity score matching; MAH = Mahalanobis matching.)* The estimated ATT and SE for the preferential-within approach are "very similar" to the within-cluster approach. Matching on the covariate space via **Mahalanobis** distance (Rubin, 1980) achieved very good balance (asam after 0.47 for within) but generated a large number of unmatched treated units (**44 drops** for within-cluster), again illustrating the within-cluster drop penalty.

A small **toy dataset** (two clusters; caliper = 2 SD) is used earlier to show the geometry: starting from an unmatched asam of 491, pooled matching is complete but may pair units differing in cluster-level covariates; within-cluster matching guarantees cluster-level balance but is incomplete (one treated unit cannot be matched in its small cluster); preferential within-cluster recovers that unit by an across-cluster match, again completing the matching but at higher residual imbalance than the pooled solution.

The authors conclude that **preferential within-cluster matching** is expected to reduce the number of unmatched units relative to within-cluster matching, while **within-cluster matching** guarantees perfect balance of cluster-level variables (observed and unobserved); the researcher must weigh exact cluster-level balance against fewer drops, and may report both as a sensitivity analysis. They also flag two natural extensions implementable "with some programming effort": matching across more than two hierarchical levels, and multiple-membership data.

## Limitations
Limitations the authors themselves state:
- **Standard-error estimation is hard.** SE estimation after PSM in clustered observational studies is "a difficult problem requiring prudence"; CMatching's model-based, cluster-bootstrapped SEs rest on modelling assumptions / approximation, and in the Summary the authors say they "are willing to improve on standard error calculations for matching estimators with clustered data if new theoretical results in the causal inference literature will become available."
- **Unconfoundedness may not hold.** In the worked example, important confounders (motivation, parental involvement) are unobserved; the authors warn the estimates "should be interpreted with caution" and that richer data would be needed to make the unconfoundedness assumption more plausible. Within-cluster matching addresses only *cluster-level* unobserved confounding, not individual-level.
- **Within-cluster matching drops units.** Forcing within-cluster matches can yield many unmatched treated units (incomplete-matching bias; worse with small clusters or a high treated proportion), reducing effective sample size and inflating standard errors.
- **No single best strategy.** When cluster-level confounders are unobserved, "it is not straightforward to decide which of the matching strategies is the best"; the choice depends on subject-matter judgement about the strength of unobserved cluster-level confounding.
- **Balance is assessed globally.** `CMatchBalance` measures balance overall, not group-by-group — accepted by the authors because the target is the ATT over the whole treated population.

## Connections
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — the unconfoundedness / no-unmeasured-confounding assumption matching is deployed to make more plausible (the paper's core identifying assumption at the individual level).
- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) — confounding (individual- and cluster-level), the bias matching is designed to reduce.
- propensity-score-matching (uses) — propensity score matching (Rosenbaum and Rubin, 1983), the technique CMatching adapts to clustered data. *(forward-ref, ⚠ MVI-advisory)*
- matching · mahalanobis-matching — the general matching / multivariate-distance machinery the package extends. *(forward-refs, ⚠ MVI-advisory)*
- att · ate — the package default estimand (ATT) and the alternative (ATE) it can also target. *(forward-refs, ⚠ MVI-advisory)*
- matching-r-package (depends-on) — the `Matching` package whose `Match` / `MatchBalance` functions CMatching wraps (CMatching is required to run on top of it). *(forward-ref, ⚠ MVI-advisory)*
- **Replication code (supplement — NOT in the vault by design).** The article ships an R script that reproduces the in-paper NELS-88 worked example (within- and preferential-within PSM and Mahalanobis matching, balance diagnostics, Table 3). To acquire: R Journal article page → "Supplementary materials" → `RJ-2019-018.zip` (the replication R script reproducing the worked example): https://journal.r-project.org/archive/2019/RJ-2019-018/index.html — not downloaded here, so the script's internal filename is not asserted.

## Common confusions
- **ATE vs ATT** (Disambiguation Dictionary) — the paper makes this distinction explicit: $`ATE = E[Y_1 - Y_0]`$ over the population vs the **ATT**, the same contrast restricted to the treated, which is CMatching's **default** target ("default, but the user can choose also other estimands"). The summary method reports the number of treated matched/dropped precisely because ATT (a treated-population quantity) is the default; targeting a different estimand changes which units' matching matters.
- **PSM vs IPW** (Disambiguation Dictionary) — this paper is squarely on the **PSM** (resample-by-matching) side of that pair. Its Background situates PSM alongside propensity score weighting (PSW/IPW) as parallel propensity-score techniques, and it repeatedly notes the matching-specific consequence IPW does not share: PSM **discards unmatched units** (drops), whereas weighting retains all units with variable weights — closed-form SEs exist for weighting estimators (Li et al., 2013) but not for PSM, which is why CMatching must fall back on cluster-bootstrapped, model-based SEs.

## Quotes
> "Matching is a well known technique to balance covariates distribution between treated and control units in non-experimental studies." (p. 1)

> "It is important to note that this pooling strategy implicitly assumes that cluster level variables are not important confounders." (p. 1)

> "It is clear that, to make the unconfoundedness assumption more plausible, richer data should be used." (p. 8)

> "within-cluster matching guarantees a perfect balance of school-level variables (both observed and unobserved) while preferential within does not." (p. 11)

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

## Open Questions
- The paper estimates a single estimand (ATT by default) but mentions the user "can choose also other estimands"; the precise menu of supported estimands and how target choice interacts with the clustered matching algorithms is not detailed in the article text.
- Standard-error estimation for clustered PSM is explicitly left open ("we are willing to improve on standard error calculations ... if new theoretical results ... become available") — a candidate to revisit as the clustered-matching SE literature develops.
- Extensions to **more than two hierarchical levels** and to **multiple-membership** data are sketched as implementable "with some programming effort" but not worked through; a dedicated example would clarify the practical recipe.

