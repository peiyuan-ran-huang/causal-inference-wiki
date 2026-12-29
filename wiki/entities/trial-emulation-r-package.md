---
title: "TrialEmulation (R package)"
type: entity
tags: [TTE, target-trial-emulation, sequential-trial-emulation, ITT, per-protocol, MSM, IPTW, IPCW, software, R, survival-analysis, observational]
created: 2026-07-25
last_updated: 2026-12-29
status: cross-verified
sources: [gravestock2023trialemulationcausalanalysis, keogh2023causalinferencesurvival, limozin2025inferenceproceduressequential, fourati2026practicalguidetarget, danaei2013observationaldatacomparative, danaei2013hypotheticalmidlifeinterventions]
audit_scope: facts-only
audited_on: 2026-07-25
audited_by: CI-wiki-audit-v0.2
cross_model_verified_by: codex(gpt-5.6-sol)
cross_model_verified_on: 2026-09-18
software_version: "0.0.4.11"
version_date: 2026-04-10
doi: 10.32614/CRAN.package.TrialEmulation
url: https://CRAN.R-project.org/package=TrialEmulation
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-09-18 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

# TrialEmulation (R package)

> **Schema status of the three version fields.** `software_version`, `version_date` and `docs_snapshot`
> are **Layer 2 REQUIRED** on this page as of schema **v2.13** (2026-07-25): the constitution's `entity`
> block now requires the version triple on any entity page whose `tags` include `software`, with the
> per-field rules in [schema-layer-2](../../_meta/constitution/schema-layer-2.md) § entity software version
> triple and the rationale in [changelog](../../_meta/constitution/changelog.md) v2.13. Lint check 1 enforces
> `version_date` and `docs_snapshot` as ✗-on-missing and `software_version` as ⚠-on-missing (the ⚠ tier
> exists because a product with no publisher-designated release identifier legitimately omits it — not this package's
> case). This page carried all three from creation, so the bump required no data change here.

## TL;DR

**TrialEmulation** is an R package on CRAN that implements **sequential target trial emulation** for
observational time-to-event data: it expands a person-period dataset into a sequence of nested
emulated trials, fits inverse-probability weight models for treatment switching and for informative
censoring, fits a **marginal structural model** to the expanded data, and predicts marginal cumulative
incidences under treatment and non-treatment. Its own one-line self-description is *"Causal Analysis of
Observational Time-to-Event Data"*, and the Description field states that it "[i]mplements target trial
emulation methods to apply randomized clinical trial design and analysis in an observational setting.
Using marginal structural models, it can estimate intention-to-treat and per-protocol effects in
emulated trials using electronic health records." The package is therefore **estimation machinery for
one particular emulation design** — the sequence-of-trials/MSM route — and not a general
[target trial emulation](../methods/target-trial-emulation.md) toolkit: it presupposes that eligibility,
time zero, strategies and the causal contrast have already been settled at the protocol stage, and it
supplies none of that reasoning. It ships **two interfaces** that coexist: the older function-based
route (`initiators()` / `data_preparation()` / `trial_msm()`, badged `[Stable]`) and a newer S4
pipe-able route (`trial_sequence()` and its `set_*` methods, badged `[Experimental]`, and introduced in
version 0.0.4.0 per the Tier B changelog). The two use **different spellings for the same estimand
vocabulary**, which is the
thing a reader moving between its documentation surfaces can easily get wrong.

**This page is a software-entity record, not a methods page.** The methodology it operationalizes lives
on [target trial emulation](../methods/target-trial-emulation.md), [g-methods](../methods/g-methods.md) and
[ip-weighting](../methods/ip-weighting.md); the choice between ITT and per-protocol is decided on
[itt-vs-per-protocol](../comparisons/itt-vs-per-protocol.md). **Confidence is `low` and that is evidenced, not merely
cautious** — see § Provenance and verification status: the package has never been executed in this
vault, and two working notes written from the summarised web captures while building this record
turned out to be factually wrong against the reference manual.

## Identity and release metadata

All rows below are from the **Tier A** CRAN reference manual for version 0.0.4.11 (build date
7 May 2026), corroborated by the CRAN index capture where the two overlap — **except the two rows
tagged *(Tier B)***, which the manual does not carry at all. It has no DOI field, and its `URL` field
holds only the two project URLs (recorded separately below), never the CRAN canonical form; for those
two rows the CRAN index capture is the sole source in this snapshot, not a corroborating one.

| Field | Value |
|---|---|
| Package | `TrialEmulation` |
| Title | Causal Analysis of Observational Time-to-Event Data |
| Version | 0.0.4.11 |
| `Date/Publication` | 2026-04-10 08:10:13 UTC |
| Repository | CRAN |
| DOI *(Tier B)* | `10.32614/CRAN.package.TrialEmulation` — CRAN index capture; independently attested in `references.bib` |
| Canonical URL *(Tier B)* | `https://CRAN.R-project.org/package=TrialEmulation` — CRAN index capture |
| Project URLs | `https://causal-lda.github.io/TrialEmulation/`, `https://github.com/Causal-LDA/TrialEmulation` |
| BugReports | `https://github.com/Causal-LDA/TrialEmulation/issues` |
| License | Apache License (≥ 2) |
| Depends | R (≥ 4.1.0) |
| Imports | broom (≥ 0.7.10), checkmate, data.table (≥ 1.9.8), DBI, duckdb, formula.tools, lifecycle, lmtest, methods, mvtnorm, Rcpp, sandwich |
| Suggests | knitr, parsnip, rmarkdown, rpart, testthat (≥ 3.0.0), withr |
| LinkingTo / NeedsCompilation | Rcpp / yes |
| Language | en-GB |
| Maintainer | Isaac Gravestock |

**Authorship and funding.** Isaac Gravestock [aut, cre] (ORCID 0000-0003-0283-2065); **Li Su** [aut];
Roonak Rezvani [aut] (ORCID 0000-0001-5580-5058), whom the manual additionally annotates *"Original
package author"*; Julia Moesch [aut]; **Medical Research Council (MRC)** [fnd]; **F. Hoffmann-La Roche
AG** [cph, fnd]. Two things follow that matter for how this page connects to the rest of the vault.
First, the copyright holder is a pharmaceutical company and the maintainer's address is a Roche one,
while funding is credited to the MRC **and** to Roche, which carries both `[cph]` and `[fnd]` — a joint
industry/public-funder provenance worth stating plainly on a methods-adjacent tool. Second, **Li Su is simultaneously a package author and a co-author of
[src-limozin-2025-inference-procedures-sequential-trial-emulation](../sources/src-limozin-2025-inference-procedures-sequential-trial-emulation.md)**, the vault's
cross-verified source on inference procedures for sequential trial emulation; that shared authorship is
the substantive reason this package and the vault's sequential-emulation methodology sit in the same
line of work. (The authorship overlap is Tier A on the package side and read directly off the vault
source page on the other; it is *not* inferred from any web summary.)

**Version-vs-documentation dating.** Two different dates attach to this record and must not be merged.
`version_date: 2026-04-10` is the CRAN `Date/Publication` of release 0.0.4.11 — the version the page
describes. The reference manual carries its own build date of **7 May 2026**, which is a property of the
*documentation snapshot* (`docs_snapshot`), not of the release. A manual can be rebuilt without a new
release, so the manual date is never a substitute for the publication date.

**Anchoring channel** (required by the v2.13 coherence rule when a snapshot spans more than one
channel). `docs_snapshot` holds captures from three surfaces: the **CRAN reference manual for
0.0.4.11**, the **CRAN index page** for the package, and the **pkgdown project site** (its NEWS changelog and three
articles). The CRAN manual is the anchor — it is the capture that
is itself pinned to release 0.0.4.11, and both `software_version` and `version_date` are read from
that channel. The CRAN index capture is also version-bearing (it carries the same version and
publication date) but is not the anchor: it is a registry surface that always describes the *current*
release, so it corroborates here only because 0.0.4.11 was current at capture. It is nonetheless the
sole in-snapshot source for the two § Identity rows tagged *(Tier B)*. The pkgdown pages are a
*mutable* surface: they document the project's current state rather than a named release, so a
statement that rests on them alone, such as the release history, is marked *Tier B*. That is
exactly why this page's Tier A / Tier B split treats the manual as quotable ground truth and the web
captures as unverified until checked against it.

**Why the `references.bib` entry says 2023.** The Better BibTeX citekey
`gravestock2023trialemulationcausalanalysis` and the `year = 2023` field record the package's **first
CRAN release, 0.0.3.2 on 2023-08-25** (*Tier B*, from the NEWS changelog capture — the reference manual
carries no version history; independently confirmed against CRAN's own source archive, where that
tarball is the oldest listed), while `pages = {0.0.4.11}` records the version being cited.
The entry is a version-stamped CRAN software record, not a self-contradiction, and must **not** be
"corrected" — `references.bib` is auto-exported by Better BibTeX and hand edits are overwritten.

## The two interfaces

The package contains two complete, coexisting analysis routes. Version 0.0.4.0 (CRAN release
2024-11-29 — *Tier B*, from the NEWS changelog capture; the reference manual carries no version history
and mentions neither the number nor the date) added the second without removing the first, so both
appear in the current manual.

**Older function-based route — badged `[Stable]`.** `data_preparation()` performs expansion and weight
fitting; `trial_msm()` fits the outcome model; `initiators()` is the one-call wrapper described by the
manual as *"A wrapper function to perform data preparation and model fitting in a sequence of emulated
target trials"*. `case_control_sampling_trials()` provides case-control sampling from the expanded data.
Marginal cumulative incidences come from `predict()`, whose `[Stable]` documentation topic is titled
`predict_marginal` — see the note below, because that topic is **not** exclusive to this route.

**Newer S4 route — badged `[Experimental]`.** `trial_sequence(estimand)` constructs an estimand-specific
object, which is then piped through `set_data()` → `set_switch_weight_model()` /
`set_censor_weight_model()` → `calculate_weights()` → `set_outcome_model()` →
`set_expansion_options()` → `expand_trials()` → `load_expanded_data()` → `fit_msm()`, with `predict()`
methods for inference. The estimand string selects an S4 **class** (`trial_sequence_ITT`,
`trial_sequence_PP`, `trial_sequence_AT`) on which the `set_*` generics then dispatch, so the choice of
estimand is structural rather than a runtime flag.

The lifecycle split is worth stating explicitly because it inverts the usual expectation: the **newer**
interface is the experimental one. Each of these eleven S4 entry points — `trial_sequence`,
`calculate_weights`, `expand_trials`, `fit_msm`, `set_outcome_model`, `set_switch_weight_model`,
`set_censor_weight_model`, `set_expansion_options`, `save_to_datatable`, `save_to_duckdb`,
`show_weight_models` — carries an `[Experimental]` badge in the manual, as do `set_data` and
`load_expanded_data`. The claim is scoped to that enumeration and **not** to everything in the pipeline
above, because `predict()` appears there too and is documented under the `[Stable]` `predict_marginal`
topic, alongside `data_preparation` and `initiators`. A reader choosing the modern-looking pipeline is
choosing the less settled API for its expansion and weighting stages.

## The estimand vocabulary — the package's sharpest trap

Both interfaces expose **three** estimands, and they **spell the third one differently**.

| | Older interface (`estimand_type`) | S4 interface (`trial_sequence(estimand = …)`) |
|---|---|---|
| Intention-to-treat | `"ITT"` | `"ITT"` |
| Per-protocol | `"PP"` | `"PP"` |
| As-treated | **`"As-Treated"`** | **`"AT"`** |

The older interface's `estimand_type = c("ITT", "PP", "As-Treated")` default appears identically at
`data_preparation`, `initiators` and `trial_msm`, so that interface is internally consistent at three
values with no third divergent surface. The S4 side documents `estimand` as *"either one of "ITT",
"PP", "AT" for intention-to-treat, per-protocol, as-treated estimands respectively, or the name of a
class extending `trial_sequence`"*. **Do not merge the two vocabularies**: the two interfaces enumerate
their own accepted strings, and only the as-treated row actually diverges (`"As-Treated"` versus
`"AT"`), so any statement about "the package's estimands" must name which interface it means and use
that interface's own spelling. What the manual does *not* document is what happens if the other
interface's spelling is passed anyway — it states which strings each interface enumerates, never any
rejection, warning or fallback behaviour — so this page asserts no runtime consequence.

The manual's own definitions of the three (older interface, quoted in § Quotes) are informative about
what the package actually does rather than merely what it is called:

- **ITT** — analyses "where treatment switching after trial baselines are ignored".
- **PP** — analyses "where individuals' follow-ups are artificially censored and inverse probability of
  treatment weighting is applied".
- **As-Treated** — fits "a standard marginal structural model for all possible treatment sequences,
  where individuals' follow-ups are not artificially censored but treatment switching after trial
  baselines are accounted for by applying inverse probability of treatment weighting".

So the three differ in **whether follow-up is artificially censored**, in the **treatment term** of the outcome model (typically `assigned_treatment` for ITT and PP, and `dose`, "the cumulative number of treatments received since the trial baseline", for as-treated; p. 13 of the manual) and in **whether switching is
weighted**, not merely in labelling. Those are the *machinery* differences that follow from the choice
of estimand; the underlying choice itself is what [itt-vs-per-protocol](../comparisons/itt-vs-per-protocol.md) records, and
that page is emphatic that ITT and per-protocol are two different quantities rather than two estimators
of one. As-treated is a third contrast, which that page names as an estimand only under its row 29 (see
§ Common confusions).

### What the manual does and does not say about switching weights and ITT

This is recorded carefully because an earlier working note in this vault got it wrong (see § Provenance
and verification status).

**Documented.** For the **older** interface, treatment-switching weights are tied to the estimand:
`data_preparation`'s returned `switch_models` element is documented as populated *"if `estimand_type`
is "PP" or "As-Treated""* — the manual writes a bare "if" and states nothing about the complementary
case, so the exclusive reading taken here is the conventional one for an R Value-section condition
rather than something the manual asserts — and `estimand_type = "ITT"` is defined as the analysis *"where treatment switching
after trial baselines are ignored"*. Separately, `pool_cense` — the older interface's censoring-model
pooling argument — defaults to `"none"` *"except when `estimand_type = "ITT"` then default is
`"numerator"`"* — so ITT is handled distinctly there too. (The S4 interface's counterpart argument is
named `pool_models` and states the same rule with the S4 spelling `estimand = "ITT"`; the two names
are disjoint across the interfaces and must not be interchanged.)

**Not documented.** The manual states **no restriction** confining `set_switch_weight_model()` to
per-protocol analyses in the S4 interface. The evidence here is structural, not a keyword search: the
entry's Description section contains nothing but the `[Experimental]` badge — no prose whatsoever — while
its Arguments and Value text states no such restriction, and every other occurrence of the name in
the manual is a Contents line, the topic's own heading, a running head, a Usage signature, a worked
example, or an Index alias.
A keyword search would in fact be worthless for this question, and the earlier version of this page
relied on one: the manual's restriction idiom is *"only provides"* / *"only valid when"* / *"only used
for"* (as at the `predict` restriction and at `treatment_var`, *"only used for "as treated"
estimands"*), so searches for phrases like "per-protocol only" or "restrict" return nothing whether or
not a restriction exists — they miss the two restrictions just quoted. What the S4
side actually documents is a **signature list**: a generic `trial_sequence` method taking
`object, numerator, denominator, model_fitter, eligible_wts_0, eligible_wts_1`, plus a
`trial_sequence_ITT` method taking the reduced list without the `eligible_wts_*` arguments — and **no**
`trial_sequence_PP` or `trial_sequence_AT` method for this generic, those classes inheriting the parent.
(For contrast, `set_outcome_model` *does* define all four.) The manual's worked example for switching
weights uses `trial_sequence("PP")`. A "per-protocol only" restriction is asserted by the package's
pkgdown *New Interface* article, which is a **Tier B** summarised capture in this vault and is therefore
**unverified against Tier A**; it is not repeated here as a package-documented fact.

**Do not conflate this with the prediction restriction below**, which is real, first-party and quotable.
The two claims have a similar shape — each limits a function to certain estimands — and blur easily when
read side by side.

## What it computes

**Expansion.** `expand_trials()` returns the object *"with a data set containing the full sequence of
target trials"*, stored per `set_expansion_options()`, which takes a `chunk_size` argument — glossed
there only as the number of patients per expansion iteration (paraphrased, not quoted: the `-layout`
extraction interleaves the argument name into the middle of that sentence). The older interface
documents a large-data rationale for its own `chunk_size`, but conditionally on a `separate_files`
argument that the S4 route does not have, so it is not carried across here. Three storage
back-ends are selectable
through that same call — `save_to_datatable()` (in memory, and argument-free), `save_to_csv(path)` and
`save_to_duckdb(path)`, the two file-based back-ends taking only a `path` (the shipped
`vignette_switch_data` example of an expanded dataset is on the order of 1.9 million rows from a
vignette-scale input).

**Weights.** `set_switch_weight_model()` and `set_censor_weight_model()` specify numerator and
denominator models for stabilised inverse-probability weights — treatment-switching weights and
informative-censoring weights respectively — and `calculate_weights()` fits them.
`set_censor_weight_model()` takes a `censor_event` column and a `pool_models` argument with values
`"none"`, `"numerator"` and `"both"`, controlling whether censoring models are pooled across those
treated and untreated at the immediately previous visit. `show_weight_models()` prints the fitted
weight-model summaries — reading the topic's title ("Show Weight Model Summaries") against its own
Value line, which says more narrowly *"Prints summaries of the censoring models"*. A worked example
elsewhere in the manual (under `weight_model_data_indices`) calls it after only a *switch* weight model
has been set. This page takes the broader reading, on the title plus that example; the narrower Value
line is recorded here so the divergence stays visible, but the reading is a choice, not a refusal to
choose. The `eligible_wts_0` / `eligible_wts_1` arguments exist to **exclude
structurally-deterministic observations** from the weight models — the manual's own example is that if
it is assumed an individual will stay on treatment for at least 2 visits, *"the first 2 visits after
treatment initiation by definition have a probability of staying on the treatment of 1.0 and should
thus be excluded from the weight models for those who are on treatment at the immediately previous
visit"*. The trailing clause is the scope: the exclusion is arm-specific rather than global, with
`eligible_wts_0` the mirror case.

**Outcome model.** `set_outcome_model()` specifies the time-to-event MSM. Two design points are stated
outright: for ITT and PP the treatment variable is not user-specified because it *"is automatically
defined as `assigned_treatment`"*; and *"the modelling of "time" is specified in this model"*, via
separate `followup_time_terms` and `trial_period_terms` (both defaulting to a quadratic). That second
point is specific to sequential trials — follow-up time *within* a trial and the trial's own start
period are distinct time axes, and the model has an argument for each (p. 33 of the manual).

**This is also where baseline confounding control lives, and its default is empty.** The manual says in
the same Description *"Any adjustment terms can be specified"*, and the covariate set is the
`adjustment_terms` argument (older interface: `outcome_cov`, *"[a] RHS formula with baseline covariates
to be adjusted for in the marginal structural model for the emulated trials"*). **Both default to
`~1`** — no user-specified adjustment — in every signature the manual documents. This matters more than a
default usually would, because in the sequential-trials-plus-MSM design as
[src-keogh-2023-sequential-trials-and-msm](../sources/src-keogh-2023-sequential-trials-and-msm.md) sets it out the weights are not what
control baseline confounding: the MSM conditions on covariate history at
each trial's start to control confounding, while one type of weight handles the artificial censoring
at a treatment switch and a distinct type handles censoring due to loss to follow-up. Careful weight
models therefore do not replace the covariate set. In the older interface the outcome-model formula is
built from `outcome_cov`, `model_var`, `include_followup_time` and `include_trial_period` (p. 44 of the
manual), so with `outcome_cov` at its default it holds no baseline covariate. In the S4 interface the
*"[a]djustment terms from numerator models of stabilised weights"* *"must be included in the outcome
model"* (slot `stabilised_weights_terms`, p. 41 of the manual), so with `adjustment_terms` at its default
the outcome model is adjusted at most for those terms, and not for covariates that stand only in the
denominator models. That the interface includes the numerator terms automatically is reported by the
package's pkgdown *New Interface* article, which is a **Tier B** summarised capture in this vault, and is
therefore **unverified against Tier A**.

**Fitting and weight modification.** `fit_msm()` fits the marginal structural model over the expanded
data, taking `weight_cols` and an optional `modify_weights` function; the manual demonstrates
user-supplied truncation (a `limit_weight(lower_limit, upper_limit)` closure and a `p99_weight`
variant), and the
older interface exposes the same idea through `analysis_weights = c("asis", "unweighted", "p99",
"weight_limits")`. Robust standard errors come via the `sandwich` dependency.

**Inference.** The `[Stable]` documentation topic `predict_marginal` carries the package's clearest
methodological statement, worth reading in full (§ Quotes): it predicts marginal cumulative incidences under baseline
treatment/non-treatment for ITT or sustained treatment/non-treatment for PP, "[t]he difference between
these cumulative incidences is the estimated causal effect of treatment", and — the restriction —
*"[c]urrently, the `predict` function only provides marginal intention-to-treat and per-protocol
effects, therefore it is only valid when `estimand_type = "ITT"` or `estimand_type = "PP"`"*. So the
as-treated estimand can be *fitted* but not, at this version, turned into a marginal cumulative-incidence
contrast by the supplied predict methods. ("At this version" reads the manual's undated *"Currently"*
as release-bound, which is an inference: the Rd ships with 0.0.4.11 and its title page is stamped with
that version, but the manual itself never binds the hedge to a release.)

The callable documented under that topic is `predict()`, not `predict_marginal()`. The manual's Usage
block gives `predict(object, ...)` with S4 methods for signatures `trial_sequence_ITT` and
`trial_sequence_PP` and an S3 method for class `TE_msm`, and its `object` argument takes output *"from
`trial_msm()` or `initiators()` or `trial_sequence`"* — so the topic **spans both interfaces** rather
than belonging to the older route. The absence of a `trial_sequence_AT` method in that same Usage block
is the S4-side evidence for the restriction quoted above, independent of its older-interface wording.
(The manual documents no `predict_marginal()` call; whether a deprecated exported symbol of that name
survives without a `\usage` entry is not something the manual can settle, and would need the package
itself.) The `predict` methods take `conf_int = TRUE` and
`samples = 100`, i.e. confidence intervals are obtained by sampling rather than in closed form, and
`type = c("cum_inc", "survival")`.

**Shipped example data.** `data_censored` — "data from 89 patients followed for up to 19 periods", a
725 × 12 data frame carrying `id`, `period`, `treatment`, time-varying (`x1`, `x2`) and fixed (`x3`,
`x4`) covariates, `age`/`age_s`, `outcome`, `censored` and `eligible`. `vignette_switch_data` — the
expanded dataset from the *Getting-Started* vignette. `trial_example` and the `te_*_ex` objects are
also documented — the `te_*_ex` objects being exactly two, `te_data_ex` ("Example of a prepared data
object") and `te_model_ex` ("Example of a fitted marginal structural model object"); the remaining
`te_*` entries in the Contents are `-class` topics, not example objects. **Recorded as stated, not reconciled:** the manual describes `vignette_switch_data` as
*"A data frame with 1939053 rows and 7 variables"* and then enumerates thirteen variables (`id`,
`trial_period`, `followup_time`, `outcome`, `treatment`, `assigned_treatment`, `weight`, `catvarA`,
`catvarB`, `catvarC`, `nvarA`, `nvarB`, `nvarC`). This wiki asserts no column count; the discrepancy is
source-internal and would need the package itself to settle.

## Limitations and cautions

- **Design scope, not method scope.** The package implements the sequence-of-trials + MSM route.
  It does not perform, check or record the protocol reasoning that
  [target trial emulation](../methods/target-trial-emulation.md) consists of — eligibility, time-zero
  alignment, strategy definition, causal contrast — and running it cannot rescue a mis-specified target
  trial. The reference manual documents no facility that detects immortal-time or time-zero
  misalignment introduced upstream — a whole-file search of the extract for `immortal`, `time-zero` and
  `time zero` returns nothing across all 2,364 lines, and none of the 42 topics in the manual's Contents
  is a diagnostic *of that kind* (several are summary/print utilities; none inspects study design).
  That is documentation-absence, which is the strongest evidence available here: the
  package has never been run in this vault, so its runtime behaviour is not directly observed.
- **The modern interface is the experimental one** (see § The two interfaces). The 0.0.4.0 entry in the
  NEWS changelog records the interface as still experimental and liable to change — stated here as
  substance rather than quotation, because the only local capture of the changelog is **Tier B** and its
  own header warns that its bullet wording may be condensed. The point does not rest on that capture in any case:
  the `[Experimental]` badges are first-party Tier A throughout.
- **Machine-learning weight estimation is present but actively discouraged by the authors.** The
  `parsnip_model()` entry carries an explicit warning that data-adaptive estimation of
  high-dimensional regressions generally cannot deliver weights estimated at parametric rates, and
  concludes *"we only recommend using `stats_glm_logit()`"* (§ Quotes). This is a methodological
  caution about valid inference for MSM parameters, not a performance note.
- **No as-treated prediction at this version** (§ What it computes → Inference).
- **As-treated estimates depend on the dose–response function.** They are "generally sensitive to the dose–response function" ([src-danaei-2013-observational-emulation-statin-trials-chd](../sources/src-danaei-2013-observational-emulation-statin-trials-chd.md), p. 81).
- **Sandwich-based intervals can be poor in small, sparse data.** In the simulations of [src-limozin-2025-inference-procedures-sequential-trial-emulation](../sources/src-limozin-2025-inference-procedures-sequential-trial-emulation.md) (p. 2029), linearised estimating function (LEF) bootstrap intervals had better coverage than sandwich intervals with small/medium samples, low/medium event rates and low/medium treatment prevalence; with large samples and medium/high event rates the paper recommends sandwich intervals.
- **Identification is entirely the user's problem.** The treatment-switching and
  censoring weights are built from modelled probabilities given measured covariates, and the manual documents no test of any identification
  condition. Whole-file search for `exchangeab`, `positivit`, `propensity`, `confound`, `ignorab`,
  `overlap`, `balance` and `diagnos`: zero occurrences each. Two terms do return hits, neither a test:
  `assum` ×3 is one worked example about an individual staying on treatment, and `consisten` ×1 is the
  `parsnip_model` line about *estimator* consistency (printed `sqrtn`, presumably root-n; see § Quotes),
  not the causal consistency assumption — noted
  because a reader grepping for the assumption would otherwise meet that hit and think the claim
  overstated. The conditions this design needs for the per-protocol effect are enumerated on
  [src-limozin-2025-inference-procedures-sequential-trial-emulation](../sources/src-limozin-2025-inference-procedures-sequential-trial-emulation.md), the vault's
  cross-verified source for this estimation route: no interference, consistency, positivity of
  treatment assignment *and* adherence *and* censoring, and sequential exchangeability (which that
  source names "[s]equentially ignorable" — the Dictionary row-1 alias) for both treatment
  assignment and loss to follow-up. For the consistency of the estimator, not for identification, it
  adds a condition the software equally cannot deliver — the MSM must be correctly specified
  (p. 2012) — which is worth pairing with this page's warning that a converged
  `fit_msm()` is not evidence of an identified effect. See § Common confusions, row 13.
- **Never executed in this vault.** No claim on this page is grounded in a run of the package. All
  behaviour described here is documentation-grounded, and defaults or semantics could differ in practice.

## Connections

- [target-trial-emulation](../methods/target-trial-emulation.md) (uses) — the framework this package operationalizes; the
  protocol-level reasoning (eligibility, time zero, strategies, causal contrast) lives there and is
  presupposed, not provided, by the software. The reciprocal link is on that page.
- [sequential-trial-emulation](../methods/sequential-trial-emulation.md)
- [ip-weighting](../methods/ip-weighting.md) — the estimation machinery the package fits twice over, for treatment
  switching and for informative censoring.
- [g-methods](../methods/g-methods.md) — marginal structural models, the family `fit_msm()` / `trial_msm()`
  implement. Note a label collision: the package calls the MSM specification step
  `set_outcome_model()`, whereas that page reserves "models the outcome" for the g-formula and places
  IP weighting of MSMs on the *treatment*-modelling side.
- [itt-vs-per-protocol](../comparisons/itt-vs-per-protocol.md) — the decision page for the estimand the package's
  `estimand_type` / `estimand` argument selects; note the package adds a third option (as-treated) that
  the comparison page names as an estimand only under its row 29; its two arms are ITT and per-protocol,
  and it warns against the naive as-treated *analysis* (see § Common confusions).
- [src-keogh-2023-sequential-trials-and-msm](../sources/src-keogh-2023-sequential-trials-and-msm.md) — the vault's methodological source for the
  sequential-trials-plus-MSM design this package implements.
- [src-limozin-2025-inference-procedures-sequential-trial-emulation](../sources/src-limozin-2025-inference-procedures-sequential-trial-emulation.md) — the vault's source
  on confidence-interval procedures for sequential trial emulation; co-authored by package author Li Su,
  and cited by the package's pkgdown *Confidence Interval Methods* article (Tier B).
- [src-fourati-2026-practical-guide-tte-cardiovascular](../sources/src-fourati-2026-practical-guide-tte-cardiovascular.md) — refers readers to this package
  by a CRAN URL (p. 11 — the `cran.r-project.org/web/packages/…/index.html` form, not the canonical
  `package=` form recorded in § Identity). A **referral only**: that paper does not use, demonstrate or
  benchmark the package, and its supplementary scripts use `RISCA` for g-computation.

*Link reciprocity.* Four of these links are two-way: `target-trial-emulation` (the true Convention 3
method↔software double link, `uses` ↔ `operationalized-by`), `sequential-trial-emulation` (linked back later),
`itt-vs-per-protocol` (which links this page in its § Common confusions) and the Fourati source page, which carried
forward references to this page from its own ingest and so back-links it in three places. The remaining
four — `ip-weighting`, `g-methods`, `keogh-2023` and `limozin-2025` — are
deliberately one-sided, so that building this page edited no further `cross-verified` page and generated
no further stale-reverify queue entries. Of those four, only `ip-weighting` and `g-methods` fall inside
lint check 3's pair set at all — the other two are source pages, which the
check does not pair with entities. For those two method pages the resulting ⚠ is a **true positive**, not the
person/dataset noise the check's documented limitation describes: this page carries the `software` tag,
so a `method ↔ software` double link is exactly what Convention 3 asks for, and it is genuinely absent.
It is left absent as a deliberate scope decision, not because the warning is spurious.

## Common confusions

Per vault `CLAUDE.md` § Disambiguation Dictionary:

- **Estimand vs Estimator vs Estimate (row 12).** The `estimand_type` / `estimand` argument does not
  merely switch estimator; it changes **which causal quantity** is targeted — ITT ignores post-baseline
  switching, PP artificially censors and reweights, as-treated models all treatment sequences. Reading
  the argument as an estimator option misreports what a run produced.
- **Identification vs Estimation (row 13).** The package is estimation machinery end to end. It supplies
  no identification: it cannot tell whether the covariates entered into its weight models suffice for
  sequential exchangeability, nor whether positivity holds. A converged `fit_msm()` is not evidence of
  an identified effect.
- **ITT vs Per-protocol (row 4).** The package's central switch. Its own definitions make the mechanism
  explicit — switching ignored, versus follow-up artificially censored with inverse-probability
  weighting — and are quoted in § Quotes.
- **The package's `As-Treated` is not the "as-treated analysis" this vault warns about (row 29).** That
  row was added for this pair (schema v2.14, 2026-07-25) and is hosted on
  [itt-vs-per-protocol](../comparisons/itt-vs-per-protocol.md); it is spelled out at length here because this page is where
  the package's argument value makes the distinction operational. [itt-vs-per-protocol](../comparisons/itt-vs-per-protocol.md) uses "as-treated analysis" for comparing by
  treatment *received*, and reports that it is "generally invalid" and "effectively observational" —
  attributing this to Mansournia et al. 2017 and *What If* Fine Point 22.3, and adding that it is not
  generally a valid per-protocol estimate. The two share a target *class* — a contrast defined by
  treatment **received** rather than assigned — so what separates them is not the estimand but the
  **estimator** (row 12): the analysis that page condemns leaves the confounding of received
  treatment by common causes of receipt and outcome unadjusted, whereas the package fits a marginal structural model over all treatment sequences with
  inverse-probability weights for switching. Two consequences, in both directions. That page's
  invalidity verdict is about the unadjusted analysis and does not transfer to this argument value; and
  the package's weighting does not turn `As-Treated` into the per-protocol estimate that page is asking
  for, whose valid routes it gives as censor-at-deviation plus reweighting, the plug-in g-formula, or
  instrumental variables.
- **Conditional vs Marginal effect measure (row 11).** The `predict_marginal` topic is named for the
  distinction: the `predict()` methods documented there standardise the fitted MSM to a target trial
  population to return **marginal** cumulative incidences, rather than reporting the conditional model
  coefficients.
- **Informative vs Non-informative censoring (row 16).** The package's censoring weights exist to handle
  the *informative* case; `set_censor_weight_model()`'s `censor_event` column identifies the event, and
  its `numerator` / `denominator` RHS formulas — which fix *which covariates* the censoring models
  condition on — are what make the assumption operational. (`pool_models` is a separate choice: pooled
  versus separate models for those treated and untreated at the previous visit, not a covariate
  choice.) Fitting these does not establish that censoring is conditionally non-informative given the
  modelled covariates — that remains assumed.
- **PSM vs IPW (row 5).** This package is squarely in the weighting family; the manual documents no
  matching machinery anywhere in its API (whole-file search for `match`, `propensity`, `caliper` and
  `nearest neighb`: zero occurrences each, against positive controls of 237 for `weight` and 106 for
  `censor`, which confirm the search was live).

## Quotes

All quotations are transcribed verbatim from the **Tier A** CRAN reference manual for version 0.0.4.11.
Several are **excerpts**: a block may open or close mid-entry, so an omitted leading or trailing
sentence is a deliberate cut, not a transcription gap. Every span reproduced is token-for-token
faithful to the extract, modulo three declared deviations: `-layout` end-of-line hyphenation is
rejoined; typographic quotes are normalised to ASCII (the extract carries 23 U+2019 apostrophes; this
page, like the rest of the vault, carries none); and where the two-column Arguments layout interleaves
an argument *name* into the middle of its own description, that name is removed to restore the printed
sentence. The last applies to the `trial_sequence` `estimand` quotation below, whose extract line
carries an intruded `estimand` token; the restored reading was checked against a visual render of the
printed page. A word-by-word comparison with the extract will differ on exactly those three classes and
nothing else.

> "Implements target trial emulation methods to apply randomized clinical trial design and analysis in
> an observational setting. Using marginal structural models, it can estimate intention-to-treat and
> per-protocol effects in emulated trials using electronic health records." (Description)

> "estimand_type = "ITT" will perform intention-to-treat analyses, where treatment switching after
> trial baselines are ignored. estimand_type = "PP" will perform per-protocol analyses, where
> individuals' follow-ups are artificially censored and inverse probability of treatment weighting is
> applied. estimand_type = "As-Treated" will fit a standard marginal structural model for all possible
> treatment sequences, where individuals' follow-ups are not artificially censored but treatment
> switching after trial baselines are accounted for by applying inverse probability of treatment
> weighting." (`data_preparation` / `initiators` / `trial_msm`, `estimand_type` argument)

> "The name of the estimand for this analysis, either one of "ITT", "PP", "AT" for intention-to-treat,
> per-protocol, as-treated estimands respectively, or the name of a class extending trial_sequence"
> (`trial_sequence`, `estimand` argument)

> "The time-to-event model for outcome is specified with this method. Any adjustment terms can be
> specified. For ITT and PP estimands the treatment_var is not specified as it is automatically defined
> as assigned_treatment. Importantly, the modelling of "time" is specified in this model with arguments
> for trial start time and follow up time within the trial." (`set_outcome_model`, Description)

> "This function predicts the marginal cumulative incidences when a target trial population receives
> either the treatment or non-treatment at baseline (for an intention-to-treat analysis) or either
> sustained treatment or sustained non-treatment (for a per-protocol analysis). The difference between
> these cumulative incidences is the estimated causal effect of treatment. Currently, the predict
> function only provides marginal intention-to-treat and per-protocol effects, therefore it is only
> valid when estimand_type = "ITT" or estimand_type = "PP"." (`predict_marginal`, Description)

> "Warning: This functionality is experimental and not recommended for use in analyses.
> sqrtn-consistency estimation and valid inference of the parameters in marginal structural models for
> emulated trials generally require that the weights for treatment switching and censoring be estimated
> at parametric rates, which is generally not possible when using data-adaptive estimation of
> high-dimensional regressions. Therefore, we only recommend using stats_glm_logit()."
> (`parsnip_model`, Details)

*Transcription note on the last quotation.* "sqrtn-consistency" is reproduced exactly as the PDF text
layer renders it — **and, checked against a visual render of the page, exactly as the printed manual
renders it too**. The obvious hypothesis, that a `√` radical had collapsed to the letters "sqrt" during
text extraction (the artifact class recorded elsewhere in this vault), is **wrong here**: PDF page 20
prints the token as *sqrtn*-consistency in the surrounding math italic, so the collapse happened
upstream in the package's own documentation build, not in this vault's extraction. The intended reading
is presumably √n- (root-n) consistency, but that is an inference about the authors' source, not about
the manual, which says what it says. Verified 2026-07-25 by rendering the page; recorded because the
prior version of this note asserted the opposite explanation.

## Provenance and verification status

The documentation snapshot lives at `raw/webpages/Gravestock - 2026 - TrialEmulation R package/` and is
split into two fidelity tiers, defined in that folder's `PROVENANCE.md`:

- **Tier A — `reference-manual-v0.0.4.11.txt`**, a mechanical `pdftotext -enc UTF-8 -layout` extraction
  of the CRAN reference manual. Faithful; quotable. **Every claim this page makes about the package is
  grounded here, and every quotation is taken from here**, except where marked otherwise. Three kinds of
  material on this page are legitimately *not* Tier A and are not covered by that sentence: the items
  tagged Tier B in the text; vault apparatus (frontmatter, wikilinks, Dictionary rows, schema and status
  metadata, statements about other pages); and the methodological framing carried by the linked vault
  method pages, which is where an entity page's causal-inference vocabulary should come from.
- **Tier B — the five `.md` captures** of the CRAN index page, the NEWS changelog and the pkgdown
  articles. These were retrieved via WebFetch, which **summarised the article pages despite an
  explicit verbatim request**, so all five are treated as paraphrase. Three of the five — the pkgdown article captures — carry a "DO NOT
  QUOTE FROM THIS FILE" banner; `cran-index.md` and `news.md` instead carry narrower headers claiming
  their *tabular* fields and their version numbers and dates are reliable while their prose is not. The
  blanket rule lives in `PROVENANCE.md`, not in every file header. They are used on this page only for
  (a) version numbers and release dates from NEWS, (b) the two CRAN-registry identifiers tagged Tier B
  in § Identity and the corroboration of the other rows there, and (c) flagged, attributed statements identified as Tier B in the text.

**Two Tier B-derived working notes were found false against Tier A while this page was being written,
and were corrected at source on 2026-07-25** (logged in `wiki/log.md` as `[provenance-correction]`).
One had inverted the S4 signature list for `set_switch_weight_model` **and** attributed a "per-protocol
only" restriction to the manual that the manual does not state; the other had reported the older
interface's `estimand_type` as two-valued when the manual documents three. Both errors would have
propagated onto this page had it been written from the notes rather than re-derived from Tier A. This
is the direct evidential basis for `confidence_in_my_understanding: low`: a documentation surface from
which two false working notes were written in one session, on a package that has never been run here, does not
support a higher rating.

**Known unresolved items**, carried to § Open Questions: the pkgdown *Confidence Interval Methods*
article — Tier B, and pkgdown-only rather than a CRAN-shipped vignette — lists six confidence-interval
methods (sandwich, nonparametric bootstrap, LEF outcome, LEF both, jackknife Wald, jackknife MVN). The
manual itself documents one: simulated draws of the model parameters with the estimated robust covariance
matrix (`conf_int` and `samples`, pp. 21-22), a matrix it takes from the sandwich estimator (p. 44; for the S4 route, p. 37); this
matches the first method on that list. The other five stand **only** in that article and are therefore
described nowhere on this page as package-documented fact.
Relatedly, CRAN ships **three** vignettes (*Extending-TrialEmulation*, *Getting-Started*, *New
Interface*) while the pkgdown site lists **four** articles (*Tier B*, both counts), the extra one being that
confidence-intervals article; both counts are correct for their own surface and must not be collapsed.

**A citation that must not be mis-resolved.** The package Description cites "Danaei et al (2013)
`<doi:10.1177/0962280211403603>`" — a *Statistical Methods in Medical Research* paper. (The manual
gives only the DOI; the journal identification comes from resolving that DOI, recorded in
`PROVENANCE.md`, and is therefore neither Tier A nor Tier B.) This is **not** the vault's existing
`references.bib` entry `danaei2013hypotheticalmidlifeinterventions` (now its own source page,
[src-danaei-2013-hypothetical-midlife-interventions-type-2-diabetes](../sources/src-danaei-2013-hypothetical-midlife-interventions-type-2-diabetes.md)) —
and it is also not the Danaei/Tavakkoli/Hernán 2012 *American Journal of Epidemiology* paper cited as
reference 10 by [src-fourati-2026-practical-guide-tte-cardiovascular](../sources/src-fourati-2026-practical-guide-tte-cardiovascular.md). Three distinct
Danaei items are in play. The SMMR paper, matched by the DOI above, is now ingested as
[src-danaei-2013-observational-emulation-statin-trials-chd](../sources/src-danaei-2013-observational-emulation-statin-trials-chd.md); the 2012
*American Journal of Epidemiology* paper has no source page.

## Open Questions

- Five of the six confidence-interval methods are Tier B only (the sandwich-based one is in the manual, pp. 21-22, 37 and 44). Obtaining them first-party would need a
  verbatim capture of the pkgdown article — worth doing before
  any page in this vault describes the package's inference options as fact.
- Does `set_switch_weight_model()` actually error, warn or silently no-op on a `trial_sequence_ITT`
  object? The manual documents a reduced-argument method for that class and a general return
  value (`@switch_weights` set, p. 36), but nothing specific to ITT. Only the package itself, its code
  read or run, would settle it — and this is precisely the gap that made the false "per-protocol
  only" note plausible enough to write down.
- `vignette_switch_data` is described as having 7 variables but 13 are enumerated. Settling this needs
  the package itself.
- [itt-vs-per-protocol](../comparisons/itt-vs-per-protocol.md) decides between two of the three estimands this package
  exposes and names the third, as-treated, as an estimand only under its row 29.
  Is as-treated worth adding there, or is it better placed on a method page?
- Nothing here is execution-verified. If this package is ever used for real analysis, this page should
  be revisited against observed behaviour rather than documentation.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md § Conventions rule 7 Dual-track. -->

