---
title: "Causal directed acyclic graphs"
type: source
tags:
  - causal-inference
  - DAG
  - confounding
  - collider
  - mediator
  - selection-bias
  - backdoor-path
  - bias
  - methods-paper
created: 2026-06-25
last_updated: 2026-12-27
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-26
audited_by: opus-confirming-ci-audit-wf-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-26
sources:
  - lipsky2022causaldirectedacyclic
citation_key: lipsky2022causaldirectedacyclic
study_design: methods-paper
doi: 10.1001/jama.2022.1816
paradigm: Pearl
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-26 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1001/jama.2022.1816](https://doi.org/10.1001/jama.2022.1816)

# Causal directed acyclic graphs

## TL;DR
A *JAMA* **Guide to Statistics and Methods** primer (Lipsky & Greenland, 2022) introducing **causal directed acyclic graphs (DAGs)** as a tool for communicating researchers' understanding of the potential interplay among variables. A causal DAG encodes assumptions visually — arrows show the direction of hypothesized causal effects, the absence of an arrow asserts no direct causal relationship — and from that picture researchers can deduce which variables must be controlled to minimize bias and which could *introduce* bias if controlled. The primer defines **directed vs nondirected paths**, the **backdoor path** as the source of **confounding**, the **collider** as a variable with two arrows entering it, and **conditioning** as the act of statistical control; its central rule is that conditioning on a confounder *closes* a biasing backdoor path whereas conditioning on a collider *opens* a path. It is illustrated with the causal DAG used by Ramirez et al (2019, *JAMA Pediatrics*) for atopic dermatitis and sleep quality in children.

## Background
The design and interpretation of clinical studies "requires consideration of variables beyond the exposure or treatment of interest and patient outcomes, including decisions about which variables to capture and, of those, which to control for in statistical analyses to minimize bias in estimating treatment effects." Causal DAGs are presented as a useful tool for this purpose and are noted to be "commonly used for mediation analysis." The primer builds on the epidemiologic causal-diagram literature it cites at superscripts 3–5 (Greenland, Pearl & Robins, *Causal diagrams for epidemiologic research*, *Epidemiology* 1999; Greenland & Pearl 2011; Glymour & Greenland 2008).

The motivating worked example is a 2019 article in *JAMA Pediatrics* by Ramirez et al, which studied the association between atopic dermatitis and sleep duration and quality among children and used a causal DAG (its Figure 1) to illustrate potential relationships among demographic and socioeconomic factors, smoking exposure, comorbid asthma, and allergic rhinitis.

## Methods
This is a methodological primer (no empirical analysis of its own); the "methods" are the rules it lays out for constructing and reading a causal DAG.

- **Definition.** "A causal DAG is a graph with arrows that show the direction of hypothesized causal effects." Because causality implies ordering in time from cause to effect, **cycles are not possible** — hence the graph is **directed and acyclic**.
- **Arrows and their absence.** "The lack of an arrow between any 2 variables represents an assumption that there is no direct causal relationship between those variables." Conversely, "the presence of an arrow between 2 variables does not guarantee that a relationship will be observed in the data" because the effect it represents may be negligible.
- **Completeness.** A complete causal DAG includes, for each possible pair of variables along the paths from cause to effect, any variable that has a causal effect on *both* members of the pair; often these additional variables cannot be measured. The DAG "should also include a variable representing selection of patients included in the study."
- **Paths.** A path is a sequence of variables connected by arrows. There are two types: **directed paths** follow the arrow direction from cause to effect (e.g., `E → O` and `E → M → O`, where `M` is an intermediate or mediator), and **nondirected paths** are all other paths from `E` to `O` (e.g., `E ← C → O` and `E → S ← O`).
- **Conditioning.** "Statistical adjustment or control of a variable (eg, by regression or stratification) is an example of conditioning on a variable." Conditioning is not always intentional — if `S` represents loss of patients before study completion, the analysis is *forced* to condition on the resulting selection of patients and must use appropriate analysis methods.
- **Mediators.** Mediators lie on a directed path, so controlling for `M` removes part of the effect of exposure; a researcher may wish to do this to estimate the effect of `E` not mediated through `M`, but "doing so may induce bias if `M` is a collider along another path."

## Identification
The primer's identification logic is graphical: "If the causal DAG is an accurate representation of the potential causal pathways, and the sources of association can be limited to the directed paths from `E` to `O`, the observed association will accurately measure a causal relationship." Stated otherwise, "the observed association between `E` and `O` will provide an unbiased estimate of the effect of `E` on the outcome `O`." Nondirected paths are the potential sources of bias.

- **Backdoor path → confounding.** A nondirected path "such as `E ← C → O` that exits the exposure against the direction of an arrow, is called a backdoor path. Associations transmitted by backdoor paths produce the bias known as confounding; here, `C` is the confounding variable or confounder." Conditioning on a confounder **closes** that backdoor path, eliminating it as a bias source.
- **Collider.** "A nondirected path contains a collider if there is a variable on the path with 2 arrows entering it (ie, the collision), eg, the path `E → S ← O`, where `S` is the collider on the path." Unlike a confounder, "conditioning on a collider (or one of its effects) actually opens the path at that collider; not conditioning on the collider leaves the path closed and avoids bias." Therefore "analyses should avoid controlling for colliders or their potential effects." In the figure's terms, before adjustment the path `E ← C → O` is open and `E → S ← O` is closed; conditioning on `C` closes the confounding path, conditioning on `S` opens the collider path.
- **Closing a path.** To obtain unbiased effect estimates it is necessary to ensure the nondirected paths linking exposure and outcome cannot transmit associations — "this is called closing a path." The method for closing differs depending on whether the source of potential bias is a confounder or a collider.
- **Unmeasured confounders.** There may be an unmeasured variable `U` (e.g., parent atopy) such that there is a confounding path `E ← C ← U → O`. In that case, "if `C` were measured, the path could still be closed by controlling for `C` even though the path contains the unknown `U`."
- **Measurement error / misclassification.** This can be represented by drawing an arrow from each variable to its recorded value (e.g., `C → C*`, where `C*` is the measured value of `C`). If `C` is a confounder, "the weaker the relationship between `C` and `C*`, the less well `C` will have been controlled for when adjusted for `C*`, and the more residual confounding by `C` will be left."

## Results
The single worked application is the Ramirez et al causal DAG, which was used "to identify a minimal set of variables that required statistical control to help ensure an unbiased estimate":

- They **controlled for Child Race and Ethnicity**, a variable along the backdoor path `Atopic Dermatitis ← Child Race and Ethnicity → Sleep`.
- They noted **Child Asthma or Allergic Rhinitis (CAAR) was a collider** and **did not control for it**, thereby avoiding opening nondirected paths such as `Atopic Dermatitis ← Child Race and Ethnicity → CAAR ← Maternal Age at Delivery → Sleep` (two arrows enter CAAR — the collision).
- **However, "CAAR is not a collider on the `Atopic Dermatitis ← Parent Atopy → CAAR → Sleep` path."** Because Parent Atopy is unmeasured (and thus cannot be controlled) and CAAR remained uncontrolled, this nondirected path is a potential source of bias. "The amount of bias left depends on the aggregate strength of association transmitted by any remaining biasing paths (including those not included in the graph)."

Interpretation: by providing a detailed causal DAG, "Ramirez et al made the assumptions of their analysis more explicit and transparent, revealing potential sources of bias that were not controlled in their analysis." Judgements about the validity of the results "should depend on how much bias is left by that control, which in turn depends on how well that control reduced bias sources (eg, poor measurement of a variable limits its control)."

(This primer reports no sample sizes, effect sizes, confidence intervals, or p-values of its own — it is conceptual.)

## Figures

### Figure (p. 1083)
![Figure](../source-figures/lipsky-2022-causal-directed-acyclic-graphs/curated/fig-page-1.png)

*Figure. Example of Directed and Nondirected Paths*

*Figure from Lipsky and Greenland (2022), [original source](https://doi.org/10.1001/jama.2022.1816). © its authors or publisher; not covered by this repository's licence.*

## Limitations
The authors' stated limitations of causal DAGs (verbatim or close paraphrase):

- "Causal DAGs illustrate a particular set of assumptions that may not be correct; however, they afford readers the opportunity to decide which potential effects need to be considered."
- "Causal DAGs do not indicate the magnitude of biases or their interplay with random errors."
- DAGs "can become complex, especially if there are repeated measures, making their interpretation more cumbersome." The authors add that "[t]his complexity, however, reflects real-world concerns about potential sources of bias."

## Connections
- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) — confounding as an open backdoor path; the same bias this primer's DAG apparatus is built to identify and close.
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) (uses) — selection bias via conditioning on a collider (the primer's rule that conditioning on a collider opens the path at that collider, and the loss-to-follow-up example where conditioning is forced).
- *Related analytic pages*: [confounding](../concepts/confounding.md) · [collider](../concepts/collider.md) · [mediator](../concepts/mediator.md) · [backdoor-path](../concepts/backdoor-path.md) · [collider-stratification-bias](../pitfalls/collider-stratification-bias.md) — the core graphical objects and the collider-conditioning pitfall this primer defines.
- *Forward-ref* (⚠ MVI-advisory; page not yet built): [dag](../concepts/dag.md)

## Common confusions
- **Confounding vs Selection bias** (Disambiguation Dictionary) — this primer turns on exactly this distinction. **Confounding** arises from a *shared cause* of exposure and outcome (an open backdoor path `E ← C → O`); it is *removed* by conditioning on the confounder, which **closes** the path. **Selection bias** arises from conditioning on a *shared effect* (a collider `E → S ← O`); here conditioning **opens** the path and may *introduce* the bias — and the primer notes this conditioning is "not always intentional" (e.g., loss to follow-up forces conditioning on selection). The remediation directions are therefore opposite: control the confounder, do *not* control the collider.
- **d-separation vs Statistical independence** (Disambiguation Dictionary) — the primer's notion of "closing a path" so that nondirected paths "cannot transmit associations" is the informal, applied face of the graphical d-separation criterion, but **the source stays informal**: it never uses the terms "d-separation" or "faithfulness," so the formal "d-separation ⇒ statistical independence (under the causal Markov assumption)" link is *not* attributed to this primer — it is supplied by the Disambiguation Dictionary row for the reader's cross-reference.

## Quotes
> "A causal DAG is a graph with arrows that show the direction of hypothesized causal effects" (p. 1083)

> "A nondirected path, such as E ← C → O that exits the exposure against the direction of an arrow, is called a backdoor path. Associations transmitted by backdoor paths produce the bias known as confounding" (p. 1083)

> "conditioning on a collider (or one of its effects) actually opens the path at that collider; not conditioning on the collider leaves the path closed and avoids bias" (p. 1083)

> "Causal DAGs illustrate a particular set of assumptions that may not be correct; however, they afford readers the opportunity to decide which potential effects need to be considered." (p. 1084)

> "Causal DAGs do not indicate the magnitude of biases or their interplay with random errors." (p. 1084)

## Open Questions
- The primer states DAGs "do not indicate the magnitude of biases or their interplay with random errors" — leaving open how this qualitative tool pairs with *quantitative* bias analysis and random-error assessment (a complementary need the source flags but does not develop).
- It notes DAGs "can become complex, especially if there are repeated measures" — the time-varying / repeated-measures setting is named as a cumbersome case but not worked through here.
- The relationship between this graphical (Pearl-paradigm) bias-identification apparatus and the potential-outcomes / exchangeability vocabulary used elsewhere in the vault is a natural cross-paradigm bridge worth a dedicated page.

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

<details>
<summary>Maintenance history</summary>

- 2026-07-03 — [hardening-sweep] W2 Tier-A (ADR-0009, audit-only). 2 CONFIRMED page-locator fixes reverting a 2026-06-26 confirming-audit regression: `## Quotes` blockquote 4 "(p. 1083)" → "(p. 1084)" and blockquote 5 "(pp. 1083–1084)" → "(p. 1084)" — both quoted sentences sit entirely on folio 1084 (the "Limitations of Causal DAGs" section; blockquote 5 spans a column break *within* folio 1084, not a 1083→1084 page break), verified by visual read of both PDF pages; blockquotes 1–3 "(p. 1083)" reconfirmed correct. The frozen `## __ingest_review` note (which recorded the 1084→1083 change) is left as the historical write-time record. Page stays `ai-verified`; queued stale-reverify. Report `_meta/audit-reports/2026-07-03-hardening-sweep-w2-tierA.md`.

</details>

