---
title: "What If — Chapter 2: Randomized experiments"
type: source
tags: [textbook, hernan-robins, what-if, ch2, randomization, exchangeability, standardization, IPW]
created: 2026-05-12
last_updated: 2026-12-29
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-10
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(GPT-6)
cross_model_verified_on: 2026-12-29
sources: [hernan2020causalinferencewhat]
citation_key: hernan2020causalinferencewhat
study_design: textbook-chapter
paradigm: hybrid
estimand: ATE
url: https://miguelhernan.org/whatifbook
chapter_pages: "13-26"
chapter_pdf_pages: "22-35"
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-29 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://miguelhernan.org/whatifbook)

# What If — Chapter 2: Randomized experiments

## TL;DR

Chapter 2 introduces randomization — both **marginal** (single coin, single randomization probability for everyone) and **conditional** (randomization probability depends on a measured covariate $`L`$) — as the mechanism that is expected to produce **exchangeability** of treated and untreated groups (under conditional randomization, within levels of $`L`$). It then presents the two analytic methods that exploit exchangeability to compute average causal effects from observed data: **standardization** ($`\Pr[Y^a=1] = \sum_l \Pr[Y=1|L=l, A=a]\Pr[L=l]`$) and **inverse probability weighting** ($`W^A = 1/f[A|L]`$). Technical Point 2.3 proves the two methods are mathematically equivalent under positivity. The chapter closes by motivating Ch 3 (observational studies): real randomized experiments are often unethical, impractical, or untimely.

## Background

Chapter 2 directly continues Chapter 1's question: Chapter 1 established that one needs the counterfactual data in Table 1.1 to compute causal effects, but real-world data look like Table 1.2 (only one potential outcome observed per individual). Chapter 2 provides one answer: under marginal randomization, the observed-data quantity $`\Pr[Y=1|A=a]`$ identifies the counterfactual quantity $`\Pr[Y^a=1]`$. The chapter motivates this by contrasting marginal vs conditional randomization, then derives two analytic procedures (standardization and IPW) that operationalize the conditional-randomization case. It anchors on the **20-person Zeus heart-transplant vignette** introduced in Ch 1 (now Table 2.1 + Table 2.2).

**Paradigm note (low confidence — see frontmatter)**: This chapter straddles paradigms. The exchangeability statements $`Y^a \perp\!\!\!\perp A`$ and $`Y^a \perp\!\!\!\perp A | L`$ are Rubin potential-outcomes-style; the IP weighting machinery is Robins-developed (Horvitz-Thompson 1952 cited for survey-sampling origins; Robins 1986/1987 cited for the FRCISTG representation in Figure 2.1); standardization has roots in epidemiology / demography and precedes the parametric g-formula (Ch 13). The `chapter-manifest.yaml` tentatively tagged this chapter `hybrid` (2026-05-03); this page adopts the same tag. The five-question mantra hard gate (CLAUDE.md § Workflow) downgrades `confidence_in_my_understanding` to `low` because (a) multiple plausible paradigm candidates exist (Rubin via $`Y^a \perp\!\!\!\perp A`$; Robins via IPW/FRCISTG), (b) the chapter does not declare a paradigm explicitly, (c) the hybrid label is itself a judgment call rather than a direct citation.

**Estimand note (low confidence)**: The chapter's primary worked estimand is the **marginal causal risk ratio** $`\Pr[Y^{a=1}=1] / \Pr[Y^{a=0}=1]`$ — for a binary outcome, this is the **ATE** on the risk-ratio scale. Stratum-specific causal risk ratios ($`\Pr[Y^{a=1}=1|L=l] / \Pr[Y^{a=0}=1|L=l]`$) are also computed; these correspond to **CATE** estimands. The frontmatter `estimand` field records ATE as the primary estimand.

## Methods

For a textbook chapter, this section captures the conceptual apparatus.

**Notation extended from Ch 1**:
- $`L`$ — measured pre-treatment covariate (e.g., $`L=1`$ critical condition, $`L=0`$ noncritical)
- $`f[a|l]`$ — conditional probability density of $`A`$ at value $`a`$ given $`L=l`$; for discrete $`A`$ and $`L`$, $`f[a|l] = \Pr[A=a|L=l]`$
- $`W^A = 1/f[A|L]`$ — inverse probability (IP) weight; an individual with observed treatment $`A`$ and covariate $`L`$ receives weight equal to the reciprocal of the conditional probability of receiving the treatment level she actually received
- $`I(A=a)`$ — indicator function, 1 if $`A=a`$ and 0 otherwise

**Marginal randomization (§2.1)** — a single coin (single $`\Pr[A=1]`$) assigns treatment irrespective of covariates. Yields **marginal exchangeability** $`Y^a \perp\!\!\!\perp A`$ for all $`a`$. Under marginal exchangeability, the associational risk equals the counterfactual risk: $`\Pr[Y=1|A=a] = \Pr[Y^a=1]`$. In ideal randomized experiments, "association is causation" (p.15).

**Conditional randomization (§2.2)** — coin probability depends on $`L`$. Yields **conditional exchangeability** $`Y^a \perp\!\!\!\perp A | L`$ for all $`a`$, but generally NOT marginal exchangeability. Chapter notes (p.18): "marginal randomization (design 1) produces both marginal exchangeability and conditional exchangeability, whereas conditional randomization (design 2) produces only conditional exchangeability."

**Standardization (§2.3)** — under conditional exchangeability, the marginal counterfactual risk is identified by

```math
\Pr[Y^a=1] = \sum_l \Pr[Y=1|L=l, A=a] \, \Pr[L=l]
```

The standardized causal risk ratio is the ratio of standardized risks in the treated and the untreated; the standardized mean for treatment level $`a`$ is $`\sum_l E[Y|A=a, L=l] \Pr[L=l]`$ (p.20).

**Inverse probability weighting (§2.4)** — under conditional exchangeability + positivity, weight each individual by $`W^A = 1/f[A|L]`$ to construct a **pseudo-population** in which the treated and untreated are unconditionally exchangeable. The pseudo-population's associational risk ratio equals the original population's causal risk ratio. Technical Point 2.2 gives the formal definition of weights; Technical Point 2.3 proves IP weighting and standardization yield the same answer under positivity.

**Mean exchangeability (Technical Point 2.1)** — the weaker condition $`E[Y^a|A=a'] = E[Y^a]`$ for all $`a, a'`$ is *sufficient* for $`E[Y^a] = E[Y|A=a]`$ (the stronger conditions of full exchangeability and exchangeability are not required). The textbook proof: $`E[Y|A=a] = E[Y^a|A=a]`$ by consistency, then $`E[Y^a|A=a] = E[Y^a]`$ by mean exchangeability. For dichotomous outcomes (as used in Ch 2), mean exchangeability and exchangeability $`Y^a \perp\!\!\!\perp A`$ are equivalent.

**Crossover experiments (Fine Point 2.1)** — sequential within-individual treatment comparison; individual causal effects can be identified if three "very strong assumptions" hold (without them the simple within-person argument is "generally incorrect"): (i) no carryover effect of treatment, (ii) individual causal effect does not depend on time, (iii) counterfactual outcome under no treatment does not depend on time. Because of (i), crossover experiments cannot study irreversible actions on irreversible outcomes (e.g., heart transplant on death).

**Risk periods (Fine Point 2.2)** — the chapter highlights the importance of specifying the risk period; in its example (elderly humans infected with the plague bacteria) the 100-year risk of mortality is 1 regardless of treatment (p.19). A causal effect on mortality means *delayed*, not *prevented*, death.

**FRCISTG (Figure 2.1)** — fully randomized causally interpreted structured tree graph; a tree representation of a conditionally randomized experiment proposed by Robins (1986, 1987). Each branching carries a probability: $`\Pr[L=l]`$, then the conditional probabilities $`\Pr[A=a|L=l]`$ and $`\Pr[Y=y|L=l, A=a]`$. The chapter uses Figure 2.1 (data tree), Figure 2.2 (counterfactual trees under $`a=1`$ and $`a=0`$), and Figure 2.3 (pseudo-population) to derive IPW.

## Identification

Chapter 2 uses three identifying assumptions in the context of randomized experiments (consistency is introduced in Chapter 1):

1. **Exchangeability** — marginal $`Y^a \perp\!\!\!\perp A`$ (under marginal randomization) or conditional $`Y^a \perp\!\!\!\perp A | L`$ (under conditional randomization). The chapter formalizes both in §2.1–§2.2. Mean exchangeability is the operationally-sufficient weaker condition (Technical Point 2.1).
2. **Positivity** — stated without the name in Technical Point 2.2 and named in Technical Point 2.3 ("Assume that $`A`$ is discrete with finite number of values and that $`f[a|l]`$ is positive for all $`l`$ such that $`\Pr[L=l]`$ is nonzero. This positivity condition is guaranteed to hold in conditionally randomized experiments"). Full formalization deferred to Ch 3.
3. **Consistency** — used without being named in the main text, and invoked by name in Technical Points 2.1 and 2.3 and Fine Point 2.1 (the observed $`Y`$ under $`A=a`$ equals $`Y^a`$). The chapter writes $`E[Y^a|A=a] = E[Y|A=a]`$ in the Technical Point 2.1 proof and $`E[Y^a|A=a, L=l] = E[Y|A=a, L=l]`$ in the first Technical Point 2.3 proof, each "by consistency" without further elaboration. Full formalization deferred to Ch 3.

In *ideal* randomized experiments (no loss to follow-up, full adherence, single version of treatment, double-blind assignment), conditions 1–3 hold by design. The chapter prints "(see Chapter 9)" after these conditions and adds "Later in this book we consider more realistic randomized experiments" (p.14); in this edition, non-adherence and blinding are treated in §22.1.

## Results

Verbatim numbers from the chapter's worked examples.

**§2.1 (Table 2.1 — 20-person heart transplant vignette — and the "diamond" thought experiment)**:
- 7 of 13 treated died, 3 of 7 untreated died (observed associational risks)
- Pr[Y=1|A=1] = 0.3, Pr[Y=1|A=0] = 0.6 in the larger near-infinite "diamond" thought experiment (§2.1)
- Associational risk ratio = 0.3 / 0.6 = 0.5
- Associational risk difference = 0.3 − 0.6 = −0.3
- Under marginal exchangeability, both equal the causal risk ratio and causal risk difference, respectively: "association is causation."
- Note: in the 20-person Table 2.1, exchangeability $`Y^a \perp\!\!\!\perp A`$ does NOT hold (7/13 > 3/7 for $`\Pr[Y^{a=0}=1|A=1]`$ vs $`\Pr[Y^{a=0}=1|A=0]`$ under hypothetical counterfactual data from Table 1.1), implying the 20-person study was NOT a marginally randomized experiment in this idealized setup.

**Conditional randomized study (§2.2–§2.4, Table 2.2 — extended with covariate $`L`$)**:
- 8 individuals in noncritical condition ($`L=0`$, 40%); 12 in critical condition ($`L=1`$, 60%)
- Design 2: $`\Pr[A=1|L=0] = 4/8 = 0.50`$; $`\Pr[A=1|L=1] = 9/12 = 0.75`$
- Stratum-specific risks: $`\Pr[Y=1|L=0, A=1] = 1/4`$, $`\Pr[Y=1|L=0, A=0] = 1/4`$, $`\Pr[Y=1|L=1, A=1] = 2/3`$, $`\Pr[Y=1|L=1, A=0] = 2/3`$
- Standardized causal risk under treatment: $`\Pr[Y^{a=1}=1] = (1/4)(0.4) + (2/3)(0.6) = 0.1 + 0.4 = 0.5`$
- Standardized causal risk under no treatment: $`\Pr[Y^{a=0}=1] = (1/4)(0.4) + (2/3)(0.6) = 0.5`$
- Causal risk ratio = 0.5 / 0.5 = **1** (no average causal effect)
- IP weighting yields the same result: the pseudo-population has 20 untreated and 20 treated; counterfactual risk under no treatment = 10/20 = 0.5, counterfactual risk under treatment = 10/20 = 0.5, causal risk ratio = 1.
- Sample sizes (Table 2.2): 13 treated, 7 untreated; 9/12 in $`L=1`$ treated, 4/8 in $`L=0`$ treated.

**Marginal-only (incorrect) analysis of Table 2.2 (p.18)**: if one had mistakenly treated Table 2.2 as a marginally randomized study and computed the associational risk ratio, one would obtain $`(7/13) / (3/7) \approx 1.26`$ — different from the standardized causal risk ratio of 1. This illustrates that, under conditional randomization, the average causal effect in the entire population generally needs standardization or IPW; stratification gives stratum-specific effects.

## Figures

> The figures of this book are not shown in this public edition, out of respect for the copyright of its authors and publisher. The captions are kept, and the figures can be seen in [the book itself](https://miguelhernan.org/whatifbook).

### Figure 2.1 (page 9)
*Figure 2.1. Source: Hernán & Robins (2020), What If Ch2 Randomized Experiments, p.21.* (figure not shown)

### Figure 2.2 (page 9)
*Figure 2.2. Source: Hernán & Robins (2020), What If Ch2 Randomized Experiments, p.21.* (figure not shown)

### Figure 2.3 (page 10)
*Figure 2.3. Source: Hernán & Robins (2020), What If Ch2 Randomized Experiments, p.22.* (figure not shown)

### Table 2.1 (page 2)
*Table 2.1. Source: Hernán & Robins (2020), What If Ch2 Randomized Experiments, p.14.* (figure not shown)

### Table 2.2 (page 5)
*Table 2.2. Source: Hernán & Robins (2020), What If Ch2 Randomized Experiments, p.17.* (figure not shown)

## Limitations

- **Sample size disclaimer (p.16)**: "a twenty-person study is too small to reach definite conclusions. Random fluctuations arising from sampling variability could explain almost anything." The chapter sidesteps this by stipulating that each individual represents 1 billion identical individuals; random variability is deferred to Ch 10.
- **Ideal-randomized-experiment scope (p.14)**: "We will assume that this was an ideal randomized experiment in all other respects: no loss to follow-up, full adherence to the assigned treatment over the duration of the study, a single version of treatment, and double blind assignment (see Chapter 9). Ideal randomized experiments are unrealistic but useful to introduce some key concepts for causal inference."
- **Crossover experiments cannot handle irreversible outcomes (Fine Point 2.1)**: the no-carryover assumption rules out heart-transplant-on-death-type studies.
- **Continuous-treatment caveat (Technical Point 2.3 end)**: when $`A`$ is continuous, $`E[I(A=a)Y/f(A|L)]`$ is no longer equal to $`\sum_l E[Y|A=a, L=l]\Pr[L=l]`$ and is biased for $`E[Y^a]`$ even under exchangeability; if $`f(a|l)`$ is still taken to be $`\Pr[A=a|L=l]`$, positivity fails. Ch 12.4 generalizes IPW to continuous treatments.
- **Author-stated punt to observational studies (pp.23–24)**: "[R]andomized experiments are often unethical, impractical, or untimely…Frequently, conducting an observational study is the least bad option." Closing sentence motivates Ch 3.

## Connections

Companion vault pages already present:

- [src-hernan-2020-what-if-ch1-a-definition-of-causal-effect](src-hernan-2020-what-if-ch1-a-definition-of-causal-effect.md) — Ch 1 introduces $`Y^a`$ notation and the 20-person Zeus vignette that Ch 2 extends with covariate $`L`$.
- [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) (uses) — Ch 12 develops IP weighting (introduced here in §2.4) into marginal structural models; this chapter is the conceptual precursor.
- [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md) (uses) — Ch 13 extends standardization (introduced here in §2.3) to the parametric g-formula; this chapter is the conceptual precursor.
- [conditional-exchangeability-cross-paradigm](../syntheses/conditional-exchangeability-cross-paradigm.md) — vault synthesis page on conditional exchangeability; this chapter is one of its foundational sources.

Forward-references in prose (target pages marked "future" not yet ingested):

- **Marginal vs conditional exchangeability**: `wiki/assumptions/conditional-exchangeability.md` (already aliased per CLAUDE.md § Disambiguation Dictionary row 1) should anchor on §2.1–§2.2 of this chapter as a Hernán-Robins-canonical pedagogical source.
- **Positivity**: `wiki/assumptions/positivity.md` should cite Technical Point 2.3's explicit statement ("positivity condition is guaranteed to hold in conditionally randomized experiments") plus Ch 3's full formalization.
- **Standardization**: [g-formula](../methods/g-formula.md) anchors on §2.3 as the introductory formula and Ch 13 for parametric extension.
- **IP weighting**: `wiki/methods/ip-weighting.md` should anchor on §2.4 + Technical Point 2.2 (IP weight definition) for introduction; Ch 12 for marginal structural model machinery.
- **FRCISTG**: future `wiki/concepts/frcistg.md` should cite Figure 2.1 here and Robins (1986, 1987) as primary sources.
- **Mean exchangeability**: future `wiki/concepts/mean-exchangeability.md` should anchor on Technical Point 2.1.
- **Crossover experiments**: future `wiki/methods/crossover-experiments.md` should anchor on Fine Point 2.1; cross-link with Fine Point 3.2 (in Ch 3).

## Common confusions

Per CLAUDE.md § Disambiguation Dictionary cross-reference (Tier 1 Q4 mandatory):

- **Disambig row 1 (Conditional exchangeability (Hernán-Robins) vs No unmeasured confounding (Rubin))** — Ch 2 formalizes the Hernán-Robins side: $`Y^a \perp\!\!\!\perp A | L`$ for all $`a`$ (§2.2, p.18). The vault's Dictionary pairs this with "no unmeasured confounding", which it labels Rubin's, as operationally equivalent under potential outcomes; this chapter does not use that phrase or make that attribution. The vault aliases both to the same canonical page (`wiki/assumptions/conditional-exchangeability.md`). Readers should not treat the two as distinct assumptions.
- **Disambig row 5 (Propensity score matching vs Inverse probability weighting)** — Ch 2 introduces IPW (§2.4) but not PSM. Both use the propensity score $`\Pr[A=1|L=l]`$ (for a dichotomous treatment) but with different mechanics: PSM resamples (matches treated to control units on the score), while IPW reweights (multiplies each unit's contribution by $`1/f[A|L]`$). PSM discards unmatched units; IPW retains all units but with variable weights. The chapter does not discuss PSM; users seeking the comparison should consult Ch 15 (deferred — propensity scores chapter).

Chapter-internal terminology disambiguation (should seed future Disambiguation Dictionary rows):

- **Marginal exchangeability $`Y^a \perp\!\!\!\perp A`$ vs conditional exchangeability $`Y^a \perp\!\!\!\perp A | L`$** — §2.2 explicitly contrasts these: marginal randomization yields both; conditional randomization yields *only* the conditional form. Confusing the two leads to using the wrong analytic method (the associational risk ratio under conditional randomization is generally biased for the causal risk ratio; standardization or IPW is generally needed for the average effect in the entire population, stratification for stratum-specific effects).
- **$`Y^a \perp\!\!\!\perp A`$ vs $`Y \perp\!\!\!\perp A`$ (p.15 caution box)** — independence between the *counterfactual* outcome and treatment ≠ independence between the *observed* outcome and treatment. "Suppose there is a causal effect on some individuals so that $`Y^{a=1} \neq Y^{a=0}`$. Since $`Y = Y^A`$, then $`Y^a`$ with $`a`$ evaluated at the observed treatment $`A`$ is the observed $`Y^A`$, which depends on $`A`$, and thus will not be independent of $`A`$." (p.15) Confusing these obscures what randomization actually guarantees.
- **Standardization vs IP weighting** — Technical Point 2.3 proves equivalence under positivity; both can be viewed as building a counterfactual tree using different probability decompositions (standardization uses $`\Pr[L]`$ and $`\Pr[Y|A,L]`$; IPW uses $`\Pr[A|L]`$). Operationally distinct procedures, mathematically the same answer.
- **Full vs mean exchangeability (Technical Point 2.1)** — mean exchangeability $`E[Y^a|A=a'] = E[Y^a]`$ is the operationally-sufficient weaker condition for identifying $`E[Y^a]`$ from observed data. Full exchangeability ($`Y^\mathcal{A} \perp\!\!\!\perp A`$, joint independence of all counterfactuals) implies exchangeability ($`Y^a \perp\!\!\!\perp A`$ for each $`a`$), which in turn implies but is not implied by mean exchangeability. For dichotomous outcomes, exchangeability and mean exchangeability coincide.

## Quotes

> "Randomization is so highly valued because it is expected to produce exchangeability. When the treated and the untreated are exchangeable, we sometimes say that treatment is exogenous, and thus exogeneity is commonly used as a synonym for exchangeability." (p.14)

> "In ideal randomized experiments, association is causation." (p.15)

> "[M]arginal randomization (design 1) produces both marginal exchangeability and conditional exchangeability, whereas conditional randomization (design 2) produces only conditional exchangeability." (p.18)

> "When, as here, a counterfactual quantity can be expressed as a function of the distribution (i.e., the probabilities) of the observed data, we say that the counterfactual quantity is identified (or identifiable); otherwise, we say it is unidentified." (p.20)

> "Informally, the pseudo-population is created by weighting each individual in the population by the inverse of the conditional probability of receiving the treatment level that she indeed received." (p.23)

> "Because both standardization and IP weighting simulate what would have been observed if the variable (or variables in the vector) $`L`$ had not been used to decide the probability of treatment, we often say that these methods adjust for $`L`$. In a slight abuse of language we sometimes say that these methods control for $`L`$, but this 'analytic control' is quite different from the 'physical control' in a randomized experiment." (p.23)

> "Why not finish this book here? We have a study design (an ideal randomized experiment) that, when combined with the appropriate analytic method (standardization or IP weighting), allows us to compute average causal effects. Unfortunately, randomized experiments are often unethical, impractical, or untimely [...] Frequently, conducting an observational study is the least bad option." (pp.23–24)

## Open Questions

- **Positivity formalization deferred**: Technical Point 2.3 asserts "positivity condition is guaranteed to hold in conditionally randomized experiments" but does not formalize what positivity means in general (i.e., for observational data where $`f[a|l]`$ may be 0 in some strata). Ch 3 should resolve this; verify when ingested.
- **Mean vs full exchangeability operational utility**: Technical Point 2.1 establishes mean exchangeability as the operationally-sufficient condition. When does this distinction matter practically? For continuous outcomes, $`Y^a \perp\!\!\!\perp A`$ may fail in variance but hold in mean — the chapter notes this but does not explore consequences for inference.
- **Standardization-IPW equivalence under model misspecification**: Technical Point 2.3 proves equivalence using true conditional densities $`f[a|l]`$. In practice, both methods estimate $`f[a|l]`$ (IPW) or $`E[Y|A,L]`$ (standardization) from finite data, often using parametric models. Are they still equivalent under model misspecification? The chapter is silent; this is a key topic in Ch 12–13 (parametric IPW + g-formula) and Ch 18 (doubly-robust estimation).
- **FRCISTG nomenclature**: Robins (1986, 1987) introduced FRCISTG; the chapter pokes fun at the acronym. Has the FRCISTG framework been superseded or extended (e.g., by SWIGs, mentioned in §7 confounding sneak peek)? Track at Ch 7 ingest.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-09: Figure-fidelity fixes from the vault-wide confirming audit (AI-side figure QC) — corrected figure-caption attribution to credit co-author Robins (3 captions). Substantive layer unchanged → status `audit-passed` preserved. Verification ladder: L3.
- 2026-06-09 — [table-backfill]: Backfilled 2 Docling-detected-but-not-copied tables (Table 2.1 p.2, Table 2.2 p.5) as PNG renders → `curated/`; added `## Figures` entries + `manifest.json` `figures[]` entries (Convention 11 v2.3 dropped-table-backfill case). Rendered from the Docling element bbox via PyMuPDF (BOTTOMLEFT→top-left clip); each cell cross-checked ≥2× (Docling grid + visual render + pdftotext) plus an independent Opus image-correspondence subagent check per table. Content augmentation — `status` stays `audit-passed`; `last_updated` → 2026-06-09. Verification ladder: L3.
- 2026-06-10 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 8 fixes applied: CH2-D6-01 page ref p.17->p.16 (sample size disclaimer); CH2-D6-02 page ref p.24->pp.23-24 (observational studies punt); CH2-D3-01 removed editorial interpolation "(not necessary)" from mean exchangeability; CH2-D3-02 clarified Fine Point 3.2 cross-link phrasing; CH2-D2-01 expanded closing composite quote with context and editorial-omission bracket; NEW-1 page ref p.15->p.14 (exogeneity quote); NEW-2 page ref p.16->p.15 (association is causation quote); NEW-3 page refs p.16->p.15 (caution box + margin note). status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-21 — [hardening-sweep] (full-80 batch1, audit-only — status stays ai-verified): clean. 1 visual candidate ("associational" vs source "causal risk ratio" for the 1.26 Table 2.2 figure) triaged → refuted: the page paraphrases (not quotes), and 7/13÷3/7 is literally the crude/associational ratio, which the source calls "causal" only inside a marginal-randomization hypothetical where the two coincide; the number 1.26 is verbatim. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch1.md`.
- 2026-06-22 [stale-reverify / cross-verify]: full-range cross-verify (re-verify C; verifier codex(gpt-5.5); converged round 2). 2 fidelity fixes (Technical Point 2.1 exchangeability hierarchy): (i) §Methods "mean exchangeability and full exchangeability $`Y^a \perp\!\!\!\perp A`$ are equivalent" → "mean exchangeability and exchangeability $`Y^a \perp\!\!\!\perp A`$ are equivalent" — full exchangeability is the *joint* $`Y^\mathcal{A} \perp\!\!\!\perp A`$; it is *exchangeability* (not full) that coincides with mean exchangeability for dichotomous outcomes; (ii) §Common-confusions corrected the full/plain/mean hierarchy: full ($`Y^\mathcal{A} \perp\!\!\!\perp A`$) ⟹ exchangeability ($`Y^a \perp\!\!\!\perp A`$) ⟹ mean; "for dichotomous outcomes, exchangeability and mean exchangeability coincide" (source p.15, lines 111–127). Report: `_meta/audit-reports/2026-06-22-reverify-c-full-range.md`. Stays ai-verified.

</details>
