---
title: "Collider"
type: concept
tags: [collider, DAG, d-separation, common-effect, collider-stratification, collider-bias, selection-bias, confounding, M-bias, conditioning]
created: 2026-07-01
last_updated: 2026-07-07
status: cross-verified
audit_scope: facts-only
audited_on: 2026-07-01
audited_by: opus-confirming-ci-audit-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-07-01
sources: [hernan2020causalinferencewhat, munafo2017colliderscopewhen, griffith2020colliderbiasundermines, day2016robustexamplecollider, westreich2013table2fallacy]
paradigm: Pearl
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-07-01 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-07-07, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

# Collider

## TL;DR

A **collider** is a variable on a path in a causal DAG at which two arrowheads meet — a **common effect** of the two variables on that path, written $`A \to C \leftarrow Y`$ (Hernán & Robins 2020, Ch 6, §6.2). Griffith et al. (2020) give the compact definition: "A collider is most simply defined as a variable that is influenced by two other variables, for example when a risk factor and an outcome both affect the likelihood of being sampled (they 'collide' in a Directed Acyclic Graph, Fig. 1a)." (p. 2). Unlike a common cause, a collider **blocks** the path it sits on, so its two causes are marginally independent through that path; but **conditioning on a collider — or on a descendant of it — opens the path**, inducing a noncausal association between its causes (Hernán & Robins 2020, Ch 6, §6.3, Figures 6.7–6.8; d-separation rules of Fine Point 6.1, attributed to Pearl 1995). Hernán & Robins state the mechanism directly: "[T]wo causes of a given effect generally become associated once we stratify on the common effect." (p. 81, §6.3). Conditioning on a collider is the structural engine of **selection bias**, which is defined as "the bias resulting from conditioning on the common effect of two variables, one of which is either the treatment or associated with the treatment, and the other is either the outcome or associated with the outcome." (Hernán & Robins 2020, Ch 8, §8.1 margin, attributed to Hernán, Hernández-Díaz & Robins 2004) — and of the bias created when a collider is instead **adjusted for as a covariate** in a regression (Day et al. 2016; Westreich & Greenland 2013). Collider conditioning does **not** always produce bias: it induces association in at least one stratum, but "[c]ollider stratification is not always a source of selection bias." (Hernán & Robins 2020, Ch 8, §8.6).

## Definition (graph-theoretic)

On a specified path between two variables in a causal DAG, a **collider** is a node at which two arrowheads meet — the node is a direct effect of its two neighbours on that path (Hernán & Robins 2020, Ch 6, §6.2). The canonical two-cause structure is

```math
A \to C \leftarrow Y,
```

in which $`C`$ is the common effect of $`A`$ and $`Y`$. More generally the two colliding arrows can originate not in the treatment and outcome themselves but in a variable *associated with* the treatment and a variable *associated with* the outcome, which is the form the concept takes in selection bias (Hernán & Robins 2020, Ch 8, §8.1).

"Collider" is a **path-relative** label. Because the definition is stated relative to a path (Ch 6, §6.2), the same variable may be a collider on one path and a non-collider (mediator, confounder, or ancestor) on another; the structural role, not the variable in isolation, determines its behaviour — the point that drives the Table 2 Fallacy, where covariates in a single model carry different structural roles (Westreich & Greenland 2013), and the M-bias example, where an apparent covariate is in fact a collider (Hernán & Robins 2020, Ch 7, §7.3).

## Why conditioning on a collider induces association

Two facts follow from the **d-separation** rules (Hernán & Robins 2020, Ch 6, Fine Point 6.1, attributed to Pearl 1995):

1. **An unconditioned collider blocks its path.** In $`A \to C \leftarrow Y`$ with nothing conditioned on, $`A`$ and $`Y`$ are marginally independent *through this path* — association does not flow past the collision of the two arrowheads (Ch 6, §6.2; the marginal-independence rule for $`A \to L \leftarrow Y`$).
2. **Conditioning on the collider, or on any descendant of it, unblocks the path.** Restricting to, stratifying on, or adjusting for $`C`$ (or a descendant $`S`$ with $`C \to S`$) opens $`A \to C \leftarrow Y`$, so that $`A`$ and $`Y`$ become conditionally associated even when neither causes the other (Ch 6, §6.3, Figures 6.7–6.8). Rule 4 of the d-separation criterion makes the descendant case explicit: a collider with a descendant that has been conditioned on does not block the path (Ch 6, Fine Point 6.1).

The induced association is a purely structural artifact of the conditioning, not evidence of a causal relation between $`A`$ and $`Y`$. Munafò et al. (2018) give an intuitive illustration (their Figure 1): a bell is sounded whenever either of two independently-tossed coins comes up heads; the two coin results are independent, but once one conditions on hearing the bell, seeing a tail on one coin implies a head on the other, so a spurious inverse correlation is induced. This is bias *under the null* — it appears even when $`A`$ has no effect on $`Y`$ (Hernán & Robins 2020, Ch 8, §8.1).

## Two ways one conditions on a collider

The same structural mechanism is triggered by two operationally distinct actions:

- **Sample restriction / selection.** Analysing only a subset defined by a collider (a stratum of study participation, survival, testing, or follow-up) conditions on that collider. This is the sense in which **selection bias is structurally collider bias**: when a risk factor and an outcome (or their causes) both influence the probability of being sampled, restricting to the sample opens the collider path (Munafò et al. 2018; Griffith et al. 2020). Munafò et al. (2018) emphasise that this is often overlooked: "it is often assumed that although selection bias will have a strong effect on prevalence estimates, it should not have a strong impact on observed associations between variables. This overlooks the fact that selection can induce collider bias" (p. 227).
- **Covariate adjustment.** Including a collider as a covariate in a regression model conditions on it just as sample restriction does. Day et al. (2016) name this form directly: "'Collider bias' (also referred to as the 'reversal paradox') describes the artificial association created between two exposures (A and B) when a shared outcome (X) is included in the model as a covariate" (p. 392). This is why adjustment is not universally protective — adjusting for the wrong variable can *introduce* bias rather than remove it (Hernán & Robins 2020, Ch 7, §7.3, M-bias example).

Griffith et al. (2020) note that collider bias has a feature beyond ordinary non-representativeness: "Collider bias, therefore, causes associations to fail to generalise beyond the sample and for causal inferences to be inaccurate even within the sample. It is this second characteristic which distinguishes collider bias within the more general concept of selection bias." (p. 2).

## Collider stratification is not always biasing

Conditioning on a collider induces association between its causes in **at least one** stratum, but not necessarily in every stratum. Hernán & Robins (2020, Ch 8, §8.6) show, using an augmented DAG with deterministic cause-specific outcome nodes, that two marginally-independent causes can remain conditionally independent within a particular stratum of their common effect (a multiplicative-survival structure, Technical Point 8.2): "In other words, it is theoretically possible that selection on a common effect does not result in selection bias when the analysis is restricted to a single level of the common effect. Collider stratification is not always a source of selection bias." (§8.6). The magnitude and direction of any induced bias depend on the strength of the collider–cause associations and on whether the causes combine through an "or" versus an "and" mechanism (Ch 8, Fine Point 8.2). A standard DAG shows *that* a collider path is open, not *how strong* the resulting bias is.

## Worked illustrations

All grounded in the vault's `sources:` source pages:

- **Selection under the null (simulation).** Munafò et al. (2018) simulate an allele score, a phenotype, and an outcome where the phenotype and outcome each independently influence the probability of selection while the allele score has no true association with the outcome; restricting to the selected sample induces a spurious allele-score–outcome association, and even modest selection (odds ratio 1.5 per SD, allele score explaining 1% of phenotypic variance) leaves 95% confidence intervals covering the null "only 89% of the time" (p. 230).
- **Adjustment producing spurious genetic associations.** Day et al. (2016) construct a GWAS of sex adjusting for height: because both sex and height-associated variants cause height, height is a collider, and adjusting for it manufactures biologically implausible associations — "By applying this model to data from the UK Biobank study, we identified over 200 spurious genome-wide significant associations, illustrating the danger of collider bias in genetic association studies." (p. 392). The concern is greatest where the variant is strongly associated with the collider phenotype.
- **Selection in observational COVID-19 studies.** Griffith et al. (2020) show that samples of tested, hospitalised, or app-volunteer individuals are highly non-random (of 2556 characteristics examined for association with being tested in UK Biobank, "811 of the phenotypes (32%) giving rise to a false discovery rate < 0.05", p. 7) and that plausible selection can generate two-fold artefactual associations under the null.
- **The Table 2 Fallacy.** Westreich & Greenland (2013) show that adjusting for a collider (e.g., smoking as a common effect in their Figure 2) biases the *secondary* coefficients in a multivariable model even when the *primary* exposure effect is unconfounded: "We have thus illustrated how a model sufficient for estimating the average effect of the primary study exposure can be insufficient to provide an unbiased estimate of secondary effects." (p. 294).

## Paradigm note

This page records `paradigm: Pearl` because the collider — as a graph object with an associated blocking/opening rule read off the DAG topology — belongs to the graphical (causal-diagram / d-separation) apparatus that Hernán & Robins repeatedly attribute to Pearl (1995) and Spirtes et al. (2000) for the representation of structural bias (Hernán & Robins 2020, Ch 6 Fine Point 6.1; Ch 8 §8.1 Background). The label is a classification judgment rather than a first-party self-description by a single source, and the surrounding treatment is genuinely blended — the *diagnosis* of collider bias is graph-theoretic (Pearl-school), while the *remedies* the same chapters develop (IP weighting for selection, censoring recast as a joint intervention, the counterfactual $`Y^{a,c=0}`$) are Robins-school; the constituent What If source pages themselves carry `paradigm: hybrid`. Per the five-question mantra hard gate (CLAUDE.md § Workflow rules), because the paradigm tag is a judgment, `confidence_in_my_understanding` is capped at `low`.

## Connections

- [src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects](../sources/src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects.md) (defines) — the graph-theoretic definition (node where two arrowheads meet), the marginal-independence rule for $`A \to C \leftarrow Y`$, Figures 6.7–6.8 (conditioning on a collider / its descendant opens the path), and the d-separation rules (Fine Point 6.1).
- [src-hernan-2020-what-if-ch8-selection-bias](../sources/src-hernan-2020-what-if-ch8-selection-bias.md) — the general structural definition of selection bias as conditioning on a common effect, the §8.6 result that collider stratification is not always biasing, and the adjustment machinery (IP weighting for selection).
- [src-hernan-2020-what-if-ch7-confounding](../sources/src-hernan-2020-what-if-ch7-confounding.md) — the M-bias example (Figure 7.4) and a second collider-adjustment configuration (Figure 7.7), where conditioning on a collider with no confounding present *introduces* bias, showing that adjustment is not universally protective.
- [src-munafo-2017-collider-scope](../sources/src-munafo-2017-collider-scope.md) — selection bias framed as collider bias; the coin-and-bell illustration (Figure 1) and the simulation showing modest selection substantially biases association estimates.
- [src-day-2016-collider-bias-gwas](../sources/src-day-2016-collider-bias-gwas.md) — the covariate-adjustment form ("reversal paradox"); a GWAS of sex adjusting for height yields over 200 spurious genome-wide-significant associations.
- [src-griffith-2020-collider-bias-covid](../sources/src-griffith-2020-collider-bias-covid.md) — collider bias via sample selection in observational COVID-19 studies; the within-sample inaccuracy that distinguishes collider bias within selection bias.
- [src-westreich-2013-table-2-fallacy](../sources/src-westreich-2013-table-2-fallacy.md) — adjusting for a collider biases secondary coefficients in a multivariable model even when the primary exposure estimate is unconfounded.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) — both confounding and selection bias are failures of exchangeability; collider conditioning is the selection-bias route to non-exchangeability (Hernán & Robins 2020, Ch 8, §8.3).
- [ip-weighting](../methods/ip-weighting.md) — the adjustment method used to recover unbiased effects under selection (collider) bias when the selection mechanism is modelled (Hernán & Robins 2020, Ch 8, §8.5).
- [confounding](confounding.md) — the contrasting common-cause structure.
- [d-separation](d-separation.md) — the path-blocking criterion this page relies on.
- [selection-bias](selection-bias.md) — the broader class of which collider conditioning is the structural core.
- [mediator](mediator.md) — the non-collider role a variable takes when arrowheads do not meet.
- [collider-stratification-bias](../pitfalls/collider-stratification-bias.md) — the failure-mode counterpart (the sample-selection/stratification route).

## Common confusions

Related distinctions:

- **Confounding vs Selection bias (Disambiguation row 7).** Both are failures of exchangeability, but they have opposite structural signatures: confounding is an *open backdoor path through a common cause* ($`A \leftarrow U \to Y`$), whereas collider bias is *conditioning on a common effect* ($`A \to C \leftarrow Y`$). Hernán & Robins (2020) adopt this as a clear-cut classification: "We refer to biases due to the presence of common causes as 'confounding' and to those due to conditioning on common effects as 'selection bias.'" (§8.3). A practical asymmetry follows: randomization removes confounding but not selection bias arising after randomization, because conditioning on a post-randomization collider still opens a noncausal path (Ch 8, §8.3).
- **d-separation vs Statistical independence (Disambiguation row 9).** "Collider blocks the path" is a statement about **d-separation** — a topological property of the graph. Under the causal Markov assumption, d-separation implies *statistical* independence (Pearl's 1988 theorem); the converse — inferring, from an *open* (d-connected) collider path, that a statistical association will actually appear in the data — requires the separate **faithfulness** assumption (Hernán & Robins 2020, Ch 6, Fine Point 6.2). So an unconditioned collider's *blocking* yields independence under the Markov assumption alone, whereas the association that a conditioned-on collider induces between $`A`$ and $`Y`$ is the faithfulness-mediated consequence of the opened path.
- **Collider vs confounder (same variable, different structural role; Disambiguation row 18).** A variable is not a collider or a confounder *in itself* — the role is defined relative to a path. On $`A \to C \leftarrow Y`$, $`C`$ is a collider that should generally *not* be conditioned on; a variable that is a *common cause* on some path is a confounder that *should* be adjusted for on that path. The Table 2 Fallacy (Westreich & Greenland 2013) and the M-bias structure (Hernán & Robins 2020, Ch 7, §7.3) are the two canonical demonstrations that treating "any covariate" as adjustment-worthy conflates these roles. The full three-role decision framework — one blocking rule, three conditioning verdicts, compound cases — is laid out head-to-head in [confounder-vs-mediator-vs-collider](../comparisons/confounder-vs-mediator-vs-collider.md).

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md § Conventions rule 7 Dual-track. -->

## Open Questions

Synthesis-gaps — what the surveyed sources leave open for this definitional anchor:

- **When is adjustment safe?** The sources establish that adjusting for a collider introduces bias (Day et al. 2016; Hernán & Robins 2020, Ch 7 M-bias) and that adjusting for a confounder removes it, but a general, operational rule for deciding whether a given pre-treatment covariate is a collider, a confounder, or both (on different paths) requires the full DAG, which is rarely known with certainty. The surveyed sources do not provide a model-free diagnostic.
- **Quantifying collider bias.** Munafò et al. (2018) and Griffith et al. (2020) show plausible selection can generate large artefactual associations, and Hernán & Robins (2020, Fine Point 8.2) tie magnitude to collider-path strength and interaction mechanism, but a standard DAG is silent on magnitude and direction — sufficient-cause DAGs are needed even to sign the bias. A general sensitivity-analysis framework across sample-selection and covariate-adjustment forms is not unified in the surveyed sources.
- **Remedies compared.** IP weighting, multiple imputation, bounds, and negative controls are each raised as partial mitigations (Hernán & Robins 2020, Ch 8, §8.5; Munafò et al. 2018; Griffith et al. 2020), all resting on untestable assumptions about the selection mechanism; a head-to-head comparison for realistic collider structures is left open (Griffith et al. 2020 conclude appropriate sampling at the design stage is the optimal remedy).

<details>
<summary>Maintenance history</summary>

- 2026-07-01 — Page created (AI-authored under the user-authorized option-C task; first `wiki/concepts/` page, resolving the highest-demand dangling wikilink target — `[[wiki/concepts/collider]]`, referenced by 13 source pages: day-2016, griffith-2020, munafo-2017, What If ch7/ch8/ch9, krieger-2016, lipsky-2022, westreich-2013, tomova-2022 ×2, gutierrez-2025, hernan-2018). All claims grounded in the five `sources:` entries via their **ai-verified** source pages (What If Ch 6 / Ch 7 / Ch 8; Munafò et al. 2018; Day et al. 2016; Griffith et al. 2020; Westreich & Greenland 2013); every verbatim quote copied from those pages' `## Quotes` blocks; source-page-vs-paper-object citations follow the non-source quote-provenance convention. `status: draft` pending fresh-spawn confirming CI-audit + cross-model verification before promotion.
- 2026-07-01 — Promoted draft → audit-passed. Dual blind cold-opus confirming CI-audit (two independent fresh-spawn auditors, parallel; non-source provenance-chain track vs the 7 ai-verified grounding source pages). Both **0 Critical**; each 1 Major — the §6.2/§6.3 locator conflation (collider definition + marginal-independence rule live in §6.2, conditioning-opens results in §6.3) and the row-9 faithfulness precision error (d-separation ⇒ independence rests on the causal Markov assumption alone; faithfulness is the converse, needed for open-path ⇒ observed association) — plus Minors (Fig 7.7 M-bias over-extension, §8.1 quote fragment, Munafò selection-direction wording), all fixed. Out-of-source (Tier-1 Q2) check clean; all 13 verbatim quotes traced to source pages' `## Quotes` blocks; `paradigm: Pearl` endorsed by both auditors as defensible for a collider concept page. `audit_scope: facts-only`, `audited_by: opus-confirming-ci-audit-v1`. Report: `_meta/audit-reports/2026-07-01-confirming-collider-concept-page.md`.
- 2026-07-01 (promotion) — `audit-passed → ai-verified`. GPT cross-model check-triage-fix gate via `codex(gpt-5.5)` (non-source provenance-chain track — source-truth bundle of the 7 ai-verified grounding pages, 192 KB, 7/7 source-page banners confirmed, no truncation). Round 1 **CONVERGED**: verified=86 mismatch=0 not-in-source=4 (all 4 adjudicated benign — vault operational apparatus [mantra/Disambiguation pointers] + faithful grounded cross-source synthesis, none an out-of-source fabrication). `cross_model_verified_by: codex(gpt-5.5)` / `cross_model_verified_on: 2026-07-01`. Report: `_meta/audit-reports/2026-07-01-xmodel-collider-concept-page.md`. Per the non-source track (positivity.md precedent), NOT queued in `cross-verify-queue.md` (that queue is the source-page→PDF GPT work-list; this page's grounding source pages are already ai-verified). `index.md` row synced. Mental-model layer (→ `reviewed`) remains the user's.
- 2026-07-07 — W6 batch stale-reverify (queue row, codex(gpt-5.5) Run A): 1 CONFIRMED locator fix in the W6-added `## Common confusions` row-9 bullet — the faithfulness clause's trailing locator "(Ch 6, Fine Point 6.1)" → "(Ch 6, Fine Point 6.2)" (dictionary row 9 + the ch6 source page anchor faithfulness at Fine Point 6.2; Fine Point 6.1 carries the d-separation rules / Pearl-1988 theorem — the page's other 6.1 citations are correct and untouched). Fix folded into the same open queue-row cycle; page stays `cross-verified` per 'staleness is flagged, not demoted'.
- 2026-07-07 — Backlink edit (vault-apparatus only): the `## Common confusions` row-18 bullet gained a pointer to the new sibling comparison page [confounder-vs-mediator-vs-collider](../comparisons/confounder-vs-mediator-vs-collider.md) (cross-verified 2026-07-07). No claim/quote/number/attribution change; stale-reverify row queued and resolved same-day per the W4-pilot link-integrity precedent; page stays `cross-verified` per 'staleness is flagged, not demoted'.

</details>
