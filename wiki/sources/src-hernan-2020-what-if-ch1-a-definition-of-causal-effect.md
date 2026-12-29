---
title: "What If — Chapter 1: A definition of causal effect"
type: source
tags: [textbook, hernan-robins, what-if, ch1, counterfactual, potential-outcomes]
created: 2026-05-02
last_updated: 2026-12-29
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-09
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources: [hernan2020causalinferencewhat]
citation_key: hernan2020causalinferencewhat
study_design: textbook-chapter
paradigm: Rubin
estimand: ATE
url: https://miguelhernan.org/whatifbook
chapter_pages: "3-12"
chapter_pdf_pages: "12-21"
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://miguelhernan.org/whatifbook)

# What If — Chapter 1: A definition of causal effect

## TL;DR

Foundational chapter that introduces the formal definition of an **individual causal effect** via potential outcomes (treatment $`A`$ has a causal effect on individual $`i`$ iff $`Y_i^{a=1} \neq Y_i^{a=0}`$) and the **average causal effect** in a population via counterfactual risks ($`\Pr[Y^{a=1}=1] \neq \Pr[Y^{a=0}=1]`$). Demonstrates association ≠ causation through the recurring 20-person Zeus heart-transplant vignette, where causal risk ratio = 1 (no average causal effect, although 12 of the 20 have an individual causal effect, p.6) but the associational risk in the treated (7/13) exceeds that in the untreated (3/7).

## Background

This is the first substantive chapter of *Causal Inference: What If* (Hernán & Robins 2020). The authors explicitly frame the chapter as **notation rather than insight**: the goal is to formalize causal intuition the reader already possesses, not to teach a new concept. The chapter sets the stage for the entire book by establishing potential-outcomes notation that subsequent chapters extend (Ch 2: randomized experiments; Ch 3: observational studies and identifiability; Ch 4: effect modification; later: g-methods).

**Paradigm note (low confidence — see frontmatter)**: This chapter primarily teaches Rubin's potential-outcomes framework — $`Y^{a=1}`$, $`Y^{a=0}`$, individual causal effect, average causal effect via counterfactual risks. It does not introduce do-calculus / DAGs (rules out Pearl) or g-methods (deferred to Part II). However, the chapter's separation of *interference* into a distinct conceptual unit (Fine Point 1.1) and its eventual decomposition of consistency away from no-interference reflects the **Hernán-Robins stylistic convention** rather than Rubin's umbrella SUTVA. The vault's existing TTE source page (Hernán 2022) is tagged `paradigm: Robins` because TTE is a Hernán-Robins construct; this chapter is tagged `Rubin` because the chapter's *content* is Rubin pedagogy even though the *authors and decomposition style* are Hernán-Robins. Confidence is downgraded to `low` per the five-question mantra hard gate (CLAUDE.md § Workflow).

## Methods

For a textbook chapter, this section captures the conceptual apparatus rather than empirical methodology.

**Notation introduced**:
- Treatment: $`A`$ (random variable; $`a`$ denotes a specific value, e.g., $`a=1`$ heart transplant, $`a=0`$ no transplant)
- Outcome: $`Y`$ (e.g., $`Y=1`$ death within 5 days, $`Y=0`$ survival)
- Counterfactual / potential outcome: $`Y^a`$ — outcome individual would have had under treatment value $`a`$. The notation $`Y^{a=1}`$ and $`Y^{a=0}`$ refers to the two specific potential outcomes for binary treatment. Abbreviation $`Y_i^a`$ refers to individual $`i`$'s counterfactual.

**Definitions**:
- **Individual causal effect**: treatment $`A`$ has a causal effect on individual $`i`$'s outcome $`Y`$ iff $`Y_i^{a=1} \neq Y_i^{a=0}`$.
- **Average causal effect** in the population: $`\Pr[Y^{a=1}=1] \neq \Pr[Y^{a=0}=1]`$ — equivalently, the causal null hypothesis is $`\Pr[Y^{a=1}=1] = \Pr[Y^{a=0}=1]`$.
- **Causal null** can be written equivalently as: (i) risk difference = 0, (ii) risk ratio = 1, (iii) odds ratio = 1.

**Reference example**: 20-person family-of-Zeus heart-transplant vignette, presented as Tables 1.1 (counterfactual / hypothetical) and 1.2 (real-world / observed). The vignette recurs throughout subsequent chapters.

## Identification

Besides consistency (below), two assumption-adjacent concepts are introduced explicitly here:

1. **No interference (Fine Point 1.1, p.5)** — the counterfactual $`Y_i^a`$ is well defined only if individual $`i`$'s counterfactual outcome under treatment value $`a`$ does not depend on other individuals' treatment values. The chapter notes interference is common in studies that deal with contagious agents or educational programs.
2. **Deterministic vs nondeterministic counterfactuals (§1.4, p.9-10)** — the chapter notes a second source of random error beyond sampling: counterfactual outcomes themselves may be stochastic (e.g., Zeus has a 90% chance of dying if treated and a 10% chance of dying if untreated, versus the deterministic case of 100% and 0%). The chapter assumes deterministic counterfactuals (p.9); Technical Point 1.2 treats the nondeterministic case.

Consistency is formally introduced in this chapter (p.4, "The equality $`Y = Y^A`$ is referred to as *consistency*") and further disambiguated from estimator-consistency in a sidebar (p.9, see Common confusions). Exchangeability and positivity are not mentioned in Chapter 1; all three assumptions are formalized together in Ch 3.

## Results

Verbatim numbers from the chapter's two worked examples.

**Zeus 20-person example** (§1.2, §1.3, §1.5):
- Causal risk under treatment: $`\Pr[Y^{a=1}=1] = 10/20 = 0.5`$
- Causal risk under no treatment: $`\Pr[Y^{a=0}=1] = 10/20 = 0.5`$
- Causal risk difference: $`0.5 - 0.5 = 0`$
- Causal risk ratio: $`0.5 / 0.5 = 1`$ → **no average causal effect**
- Associational risk in the treated (those who actually received transplant): $`7/13`$
- Associational risk in the untreated: $`3/7`$
- Source verbatim (p.12): "the mortality risk in the treated (7/13) was greater than that in the untreated (3/7)" — i.e., association exists despite zero average causal effect.

**Number-needed-to-treat example (Fine Point 1.2, p.8)**:
- Hypothetical population of 100 million patients
- 20 million would die within 5 years if treated ($`a=1`$); 30 million would die if untreated ($`a=0`$)
- Causal risk difference: $`\Pr[Y^{a=1}=1] - \Pr[Y^{a=0}=1] = 0.2 - 0.3 = -0.1`$
- Number needed to treat: $`\text{NNT} = -1 / (\Pr[Y^{a=1}=1] - \Pr[Y^{a=0}=1]) = 10`$ (one needs to treat 10 patients to save 1 life)
- NNT introduced by Laupacis, Sackett, and Roberts (1988) per chapter citation.

## Figures

> The figures of this book are not shown in this public edition, out of respect for the copyright of its authors and publisher. The captions are kept, and the figures can be seen in [the book itself](https://miguelhernan.org/whatifbook).

### Figure 1.1 (page 11)
*Figure 1.1. Source: Hernán & Robins (2020), What If Ch1 A Definition Of Causal Effect, p.11.* (figure not shown)

### Table 1.1 (page 5)
*Table 1.1. Source: Hernán & Robins (2020), What If Ch1 A Definition Of Causal Effect, p.5.* (figure not shown)

### Table 1.2 (page 10)
*Table 1.2. Source: Hernán & Robins (2020), What If Ch1 A Definition Of Causal Effect, p.10.* (figure not shown)

## Limitations

- **Author-stated scope (p.3)**: "Since you already understand the definition of causal effect and the difference between association and causation, do not expect to gain deep conceptual insights from this chapter. Rather, the purpose of this chapter is to introduce mathematical notation that formalizes the causal intuition that you already possess."
- **Foreshadowed gap (p.12)**: "Causal inference requires data like the hypothetical data in Table 1.1, but all we can ever expect to have is real world data like those in Table 1.2. The question is then under which conditions real world data can be used for causal inference. The next chapter provides one answer: conduct a randomized experiment."
- The chapter does NOT cover: identifying assumptions formally (Ch 3), effect modification (Ch 4), interaction (Ch 5), graphical models (Ch 6), confounding (Ch 7), selection bias (Ch 8), measurement bias (Ch 9), random variability beyond a brief mention (Ch 10), or any modeling / estimation machinery (Part II).

## Connections

This chapter establishes the foundational notation that downstream wiki pages will cite. Forward-references in prose (no wikilinks until target pages exist):

- **Counterfactual / potential outcomes**: future `wiki/concepts/counterfactual.md` and `wiki/concepts/potential-outcomes.md` should anchor on the formal definition introduced here ($`Y_i^{a=1} \neq Y_i^{a=0}`$).
- **ATE estimand**: [ate](../estimands/ate.md)
- **Interference assumption**: future `wiki/assumptions/no-interference.md` (already referenced from `[[wiki/sources/src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data]]` Connections) should cross-link Fine Point 1.1 here as the canonical pedagogical source.
- **Consistency**: future `wiki/assumptions/consistency.md` should record the chapter's terminology disambiguation (estimator-consistency vs counterfactual-consistency, see Common confusions).
- **Confounding** (Ch 7 forward): the chapter foreshadows confounding: the discrepancy between causation and association "would not be surprising if those who received heart transplants were, on average, sicker than those who did not receive a transplant" (p.12).

Companion vault page already present:
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) — Hernán, Wang, Leaf 2022 TTE paper applies the foundations introduced here to target trial emulation; the TTE construct itself is anchored on the counterfactual framework formalized in this chapter and its sequel (Ch 3.6 introduces "the target trial").

## Common confusions

Per CLAUDE.md § Disambiguation Dictionary cross-reference (Tier 1 Q4 mandatory):

- **Disambig row 2 (ATE vs ATT)** — Chapter 1 introduces the **ATE** ($`\Pr[Y^{a=1}=1] - \Pr[Y^{a=0}=1]`$ over the population), but does NOT discuss ATT (the same contrast restricted to the treated). The vault's TTE source page tags `estimand: ITT` precisely because ITT is a different estimand from ATE; readers should not equate "average causal effect" with any specific estimable quantity outside the population-level definition introduced here.
- **Disambig row 7 (Confounding vs Selection bias)** — The chapter's heart-transplant vignette (a discrepancy that "would not be surprising if those who received heart transplants were, on average, sicker", p.12) foreshadows **confounding** (a shared cause of treatment and outcome), not selection bias. The chapter explicitly punts the formalization to Ch 7.

Chapter-internal terminology disambiguation (the chapter itself flags this; should seed a future Disambiguation Dictionary row):

- **Consistency (estimator) vs Consistency (counterfactual)** — From p.9 sidebar: "Caution: the term 'consistency' when applied to estimators has a different meaning from that which it has when applied to counterfactual outcomes." Estimator consistency = convergence to the true parameter as $`n \to \infty`$ (statistical property). Counterfactual consistency = the observed outcome under treatment value $`a`$ equals $`Y^a`$ for individuals receiving $`a`$ (causal identification assumption, formalized in Ch 3.4-3.5). When the future `wiki/assumptions/consistency.md` is authored, this should be added as a new row to CLAUDE.md § Disambiguation Dictionary. Note: this is **distinct** from the SUTVA-decomposition row TODO surfaced in [qc-trio-l4] R3 in `wiki/log.md` (which addresses Rubin SUTVA vs Hernán-Robins consistency + no-interference decomposition). Both rows would land on the same future page (`wiki/assumptions/consistency.md`) but address different confusions.

## Quotes

> "Since you already understand the definition of causal effect and the difference between association and causation, do not expect to gain deep conceptual insights from this chapter. Rather, the purpose of this chapter is to introduce mathematical notation that formalizes the causal intuition that you already possess." (p.3)

> "The treatment $`A`$ has a causal effect on an individual's outcome $`Y`$ if $`Y^{a=1} \neq Y^{a=0}`$ for the individual." (p.4)

> "Some authors prefer the term "potential outcomes" to emphasize that, depending on the treatment that is received, either of these two outcomes can be potentially observed. Other authors prefer the term "counterfactual outcomes" to emphasize that these outcomes represent situations that may not actually occur (that is, counter-to-the-fact situations)." (p.4)

> "Caution: the term 'consistency' when applied to estimators has a different meaning from that which it has when applied to counterfactual outcomes." (p.9, sidebar)

> "These radically different definitions explain the well-known adage "association is not causation." In our population, there was association because the mortality risk in the treated (7/13) was greater than that in the untreated (3/7). However, there was no causation because the risk if everybody had been treated (10/20) was the same as the risk if everybody had been untreated." (p.12)

## Open Questions

- **Bridging individual to average causal effect**: the chapter establishes that individual causal effects ($`Y_i^{a=1} \neq Y_i^{a=0}`$) are never observable for any single individual (one of the two potential outcomes is always counterfactual). It then defines average causal effect via counterfactual risks. What is the precise epistemic warrant for this leap? The chapter punts to subsequent chapters (Ch 2-3) for identifiability; track when those are ingested whether the bridge is satisfactorily formalized.
- **Stochastic counterfactuals**: §1.4 notes that counterfactual outcomes can be either deterministic (Zeus has 100% chance of dying if treated) or stochastic (Zeus has 90% chance). When does this distinction materially change identification conditions or estimand interpretation? Technical Point 1.2 promises detail; verify when ingested.
- **Interference scope**: Fine Point 1.1 catalogs interference as common in contagion / education studies but does not provide formal handling. Subsequent chapters' treatment of interference (and the future `wiki/assumptions/no-interference.md` page) should resolve whether the textbook fully separates this from the broader SUTVA package.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-09: Figure-fidelity fixes from the vault-wide confirming audit (AI-side figure QC) — corrected figure-caption attribution to credit co-author Robins (1 caption); removed leftover page-adjacency heuristic annotations from 1 caption. Substantive layer unchanged → status `audit-passed` preserved. Verification ladder: L3.
- 2026-06-09 — [table-backfill]: Backfilled 2 Docling-detected-but-not-copied tables (Table 1.1 p.3, Table 1.2 p.8) as PNG renders → `curated/`; added `## Figures` entries + `manifest.json` `figures[]` entries (Convention 11 v2.3 dropped-table-backfill case). Rendered from the Docling element bbox via PyMuPDF (BOTTOMLEFT→top-left clip); each cell cross-checked ≥2× (Docling grid + visual render + pdftotext) plus an independent Opus image-correspondence subagent check per table. Content augmentation — `status` stays `audit-passed`; `last_updated` → 2026-06-09. Verification ladder: L3.
- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 9 fixes applied: F01 corrected ## Identification claim about consistency/exchangeability/positivity (major); F02 restored missing "situations" in quote (minor); F03 fixed single→double quotes for "potential outcomes"/"counterfactual outcomes" (minor); F04 fixed single→double quotes for "association is not causation" (minor); F05 corrected ## Figures page numbers from PDF-internal to book page numbers (major); F06 removed incorrect "to §1.5" from sidebar attribution (minor); F07 added accent on Hernán in captions and manifest (cosmetic); F08 corrected stochastic-counterfactual parenthetical to include both treated and untreated probabilities (minor); F09 corrected "studies of" to "studies that deal with" per source (cosmetic). status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-21 — [hardening-sweep] (full-80 batch1, audit-only — status stays ai-verified): clean. 3 blind finders (visual / structural / ref-provenance) returned 0 candidates; main-agent ch7-lesson spot-check (multi-year-cite completeness + section cross-refs) found no fidelity error. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch1.md`.

</details>
