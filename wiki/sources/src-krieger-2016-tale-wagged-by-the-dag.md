---
title: "The Tale Wagged by the DAG: Broadening the Scope of Causal Inference and Explanation for Epidemiology"
type: source
tags:
  - DAG
  - causal-inference
  - triangulation
  - counterfactual
  - causal-pluralism
  - collider-bias
  - inference-to-the-best-explanation
created: 2026-06-07
last_updated: 2026-12-29
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-10
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources:
  - krieger2016talewaggeddag
citation_key: krieger2016talewaggeddag
study_design: commentary
doi: 10.1093/ije/dyw114
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1093/ije/dyw114](https://doi.org/10.1093/ije/dyw114)

# The Tale Wagged by the DAG: Broadening the Scope of Causal Inference and Explanation for Epidemiology

## TL;DR
Krieger & Davey Smith (2016) argue that the counterfactual/DAG framework should not monopolize causal inference in epidemiology, proposing instead a pluralist approach grounded in Peter Lipton's "inference to the best explanation" (IBE) and systematic causal triangulation across study designs with uncorrelated biases. They illustrate through three examples (pellagra, the birthweight paradox, racism and health) how exclusive reliance on DAG-encoded reasoning can narrow permissible causal questions and lead to erroneous inference.

## Background
By 2015, the phrase "causal inference" in epidemiology had become nearly synonymous with counterfactual and potential outcome reasoning, with formal representation via directed acyclic graphs (DAGs) and Bayesian causal nets. Before 1990, not one article in the Web of Science was indexed with "causal AND inference AND epidemiology"; by end of 2015, 558 such articles existed, half published during or after 2010 (p. 1787). This dominance contrasted with vibrant debates about causation, evidence, and explanation in philosophy, history of science, and diverse social sciences. The authors note that the philosophical literature recognises five families of "standard view" on causality: "regularity, counterfactual, probabilistic, process/mechanist and agency/interventionist" (p. 1790, citing Reiss 2012, p. 769), and that "evidential pluralism" -- evidence of varied kinds that "can bear on a causal hypothesis and strengthen it" (p. 1790, citing Reiss 2009, p. 27). Prior epidemiological engagement with causal reasoning is traced through Morris (1957), Susser (1973), and mid-20th century debates over tobacco.

## Methods
This is a conceptual essay (commentary), not an empirical study. Its argumentative structure proceeds in three stages:

1. **Conceptual clarification**: The authors establish the case for causal pluralism, drawing on philosophy of science (five families of causality views, evidential pluralism, inference to the best explanation) and emphasising that causal questions may depend on "spatiotemporal scale and level" (p. 1790).

2. **Introduction of IBE**: They present Peter Lipton's "inference to the best explanation" framework as a guide for epidemiological reasoning. IBE's essence is to "think through inferential problems in causal rather than logical terms" and employ a "two-stage mechanism involving the generation of candidate hypotheses and then selection from among them" (p. 1792, citing Lipton 2004, p. 208). Criteria for the "loveliest" (not merely "likeliest") explanation include "scope, precision, mechanism, unification and simplicity" (p. 1794, citing Lipton 2007, p. 423).

3. **Three empirical illustrations**: pellagra aetiology, the birthweight paradox (smoking and infant mortality), and racism and health -- each demonstrating how DAG-encoded reasoning alone proves insufficient or misleading.

## Identification
The paper does not apply a specific identification strategy. Rather, it discusses how identification assumptions can be inadequate or misleading when the underlying causal conceptualization is wrong:

- **Collider bias**: The birthweight paradox section discusses how DAG-based analyses concluded the paradox was due to collider bias (conditioning on birthweight, an intermediate), but an alternative biological explanation exists -- that low-birthweight infants unexposed to smoking may have experienced harms (e.g., "stochastic semi-disasters") unrelated to and much worse than those imposed by smoking (p. 1797). The DAGs for collider bias and for heterogeneity of low-birthweight phenotypes "have a similar structure" (p. 1797, citing VanderWeele et al. 2012), so a DAG alone cannot adjudicate between them.

- **Manipulability and counterfactuals**: The paper challenges the premise that if an exposure "cannot be 'manipulated' (and, in effect, be randomized in principle, if not in actuality), it cannot produce 'causal effects'" (p. 1788). The pellagra example demonstrates that "whether or not people had the technology to isolate and manipulate levels of Vitamin B3, its absence and presence still produced causal effects" (pp. 1796-1797).

- **Triangulation as identification strategy**: Rather than relying on a single identification framework, the authors advocate that "epidemiologists should employ diverse study designs, each involving different and unrelated potential biases, and test our hypotheses in different populations and in different historical periods, to see if results are robust to the confounding structures encountered and the analytical methods used" (Key Messages, p. 1788). Textbox 3 provides concrete triangulation examples for smoking and birthweight using eight different approaches (observational studies, cross-contextual comparisons, negative control studies, within-sibship studies, children of twins, Mendelian randomization, non-genetic IVs, and RCTs), each with distinct assumptions.

## Results
This is a normative commentary; there are no empirical effect estimates. The principal claims:

- **Narrowing of permissible causes**: The counterfactual framework, especially when coupled with the manipulability criterion, can limit "who and what may be deemed a 'cause'" (p. 1787). This is demonstrated with the racism-and-health example, where treating "race" as an immutable individual attribute (rather than addressing racism as a structural determinant) "starts at the wrong level, and uses DAGs to bark up the wrong tree and indeed miss the forest entirely" (p. 1800).

- **DAGs cannot discern between competing causal structures**: The pellagra example shows that the two leading hypotheses (germ theory vs contaminated food) "involved the same causal elements, but the arrows pointed in entirely opposite directions" (p. 1796). Goldberger's nutritional deficiency hypothesis "used the same three key variables ('orphans', 'institutions', 'pellagra') employed in the two dominant rival hypotheses ('germ' and 'contamination') but utterly transformed understanding of the causal relationships at play by introducing into the equation what was then a new way of thinking about aetiology: disease arising from deficiency, not excess" (p. 1796).

- **A DAG cannot reveal omitted variables**: "Nor can a DAG provide insight into what omitted variables might be important or whether a variable is even conceptualized appropriately (as per the pellagra example); only use of relevant scientific theories (including epidemiological theories of disease distribution) can aid conceptualizing the phenomena that co-produce the hypothesized causal relationships" (p. 1800).

- **Racism vs race**: Epidemiological evidence supports the hypothesis that "modification of race relations causes changes in the population distributions of health" (p. 1800). The "relevant counterfactual pertains to racism, not 'race'" (p. 1800), citing studies on the beneficial impact of the abolition of Jim Crow in the mid 1960s on US Black/White inequities in infant mortality rates.

- **IBE as alternative**: The framework of inference to the best explanation, with its criteria of scope, precision, mechanism, unification, and simplicity, provides a more flexible and historically-informed approach than counterfactual reasoning alone.

## Figures

Two figures were extracted from the source PDF via per-page Docling (`extract-figures.py`, Docling 2.94.0; whole-PDF Docling OOM'd on this 22-page PDF, so figure pages 3 and 6 were split out with pypdf and run single-page). Both images were visually verified against their captions. Figure 1 is a two-panel figure (the printed caption seems to have the panels reversed: read by eye, the bars of B add up to the 558 articles of p. 1787, while A reaches about 2,800 in 2015 alone; this wiki's observation) that Docling extracted as two separate panel images; they were vertically stacked into one image to match the source's single-figure presentation. Captions were transcribed from the PDF text layer (watermark sidebar text stripped; the Web-of-Science query "TS = (...)" mojibake "=" restored).

### Figure 1 (page 3)
![Figure 1](../source-figures/krieger-2016-tale-wagged-by-the-dag/raw/fig-01-page-3.png)

*Figure 1. (A) Number of published articles and (B) number of citations indexed by the Web of Science, through December 31, 2015, using the search phrase: TS = ( (causal AND inference) AND epidemiology); search conducted on January 28, 2016. Source: Krieger & Davey Smith (2016), International Journal of Epidemiology.*

*Figure from Krieger and Davey Smith (2016), [original source](https://doi.org/10.1093/ije/dyw114). © its authors or publisher; not covered by this repository's licence.*

### Figure 2 (page 6)
![Figure 2](../source-figures/krieger-2016-tale-wagged-by-the-dag/raw/fig-02-page-6.png)

*Figure 2. "We Have Met the Enemy and He is PowerPoint": image included in New York Times front page article (April 26, 2010) (reprinted with permission from the New York Times, granted on March 24, 2016). Source: Krieger & Davey Smith (2016), International Journal of Epidemiology.*

*Figure from Krieger and Davey Smith (2016), [original source](https://doi.org/10.1093/ije/dyw114). © its authors or publisher; not covered by this repository's licence.*

## Limitations
Limits of the argument, stated by the authors unless marked otherwise:

- They "deliberately have not offered one prescription for how epidemiologists can best infer causation. No such prescription exists" (p. 1802). IBE, like any framework, does not provide algorithmic certainty.
- They do not "suggest that some approaches (e.g. use of DAGs where appropriate) be ruled out of court and banished to the dog-house" (p. 1802). Their argument is against exclusivity, not against DAGs per se.
- IBE relies on abductive/defeasible reasoning, which "does not and cannot afford the same pristine certainty provided by deductive reasoning" (pp. 1791-1792).
- The paper notes that "[n]o single study, however beautifully designed, can unequivocally demonstrate causation" (p. 1803).
- (This wiki's remark) The paper does not provide a formal operationalization of IBE for epidemiological practice; it is a conceptual advocacy piece rather than a methodological toolkit.

## Connections
- [collider](../concepts/collider.md) (depends-on) -- the birthweight paradox section critically examines collider bias as an explanation
- [triangulation](../concepts/triangulation.md) (uses) -- causal triangulation is the paper's primary methodological recommendation
- mendelian-randomization -- MR is cited as one of eight triangulation approaches for smoking and birthweight (Textbox 3)
- [instrumental-variable-estimation](../methods/instrumental-variable-estimation.md) -- non-genetic IVs (e.g., cigarette taxes) cited as a triangulation approach
- negative-controls -- negative control studies cited as a triangulation approach
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) -- the "no unmeasured confounding" assumption is discussed in Textbox 3
- counterfactual -- the paper critiques the dominance of counterfactual reasoning
- [dag](../concepts/dag.md) -- DAGs are the primary target of the paper's critique (not their use, but their exclusive privileging)
- [src-hernan-2020-what-if-ch3-observational-studies](src-hernan-2020-what-if-ch3-observational-studies.md) -- Hernán & Robins's *Causal Inference* (cited as ref 7, forthcoming 2016; later published as *What If*, 2020) is a leading proponent of the counterfactual approach the paper critiques
- [selection-bias](../concepts/selection-bias.md) -- collider/selection bias is a central example in the birthweight paradox discussion

## Common confusions
- **Confounding vs Selection bias** (Disambiguation Dictionary) -- the birthweight paradox section is relevant to this distinction, though it does not draw it: the apparent protective effect of maternal smoking for low-birthweight infant mortality was attributed to collider bias, which the paper describes as "introduction of confounding by an unmeasured factor due to stratifying or conditioning on an intermediate factor (in this case birthweight)" (p. 1797). The paper argues that even after recognising the collider structure, a deeper biological explanation (heterogeneity of low-birthweight phenotypes) may be needed.
- **d-separation vs Statistical independence** (Disambiguation Dictionary) -- the paper's argument about DAG underdetermination is adjacent to this distinction: "profoundly different causal pathways can result in two distinct groups nevertheless exhibiting the same state -- and a DAG, by itself, cannot resolve which hypothesized pathways, if any, are correct" (p. 1797). The paper's point is about causal model underdetermination, rather than specifically about the Markov/faithfulness assumptions linking d-separation to statistical independence, but the underlying tension -- that graphical structure alone does not uniquely determine the data-generating process -- is related.

## Quotes
> "In our view, no one causal approach should drive the questions asked or delimit what counts as useful evidence. Robust causal inference instead comprises a complex narrative, created by scientists appraising, from diverse perspectives, different strands of evidence produced by myriad methods." (p. 1789)

> "DAGs can of course be useful, but should not alone wag the causal tale." (p. 1789)

> "Causes do not cease being causes if they are challenging to study or to address." (p. 1800)

> "Any approach to causal inference that cannot help us answer the kinds of prevention-oriented questions that Morris' posed, that cannot brook analysis of inequitable social relations as a cause of population health and health inequities and that cannot conceive how to address the causal epidemiological implications of the planetary crisis of global climate change is inadequate -- and if it restricts what questions can be asked, it is wrong." (p. 1803)

## Open Questions
- How does the IBE framework interact with modern developments in causal inference (e.g., target trial emulation, which Hernán & Robins continued to develop after this paper)? Does TTE's emphasis on well-defined interventions address or sidestep Krieger & Davey Smith's concerns about the manipulability criterion?
- The paper advocates causal triangulation but does not formalise how to weigh discordant evidence across study designs. What decision rules, if any, govern when triangulated evidence points in different directions?
- The "ecosocial theory" framework (Krieger) is invoked as a complement to IBE for structural determinants of health. How does ecosocial theory map onto the DAG formalism, if at all?

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

<details>
<summary>Maintenance history</summary>

- 2026-06-07 — [figures-backfill]: Extracted figures from the source PDF via per-page Docling (whole-PDF Docling OOM'd with `std::bad_alloc` on this 22-page PDF under memory pressure, per the batch-8 large-PDF precedent; figure pages 3 and 6 were split out with pypdf and run through `extract-figures.py` 2.94.0 single-page). Added the `## Figures` section + `figures_manifest:`. Figure 1 is a two-panel figure (A: number of published articles; B: number of citations) that Docling extracted as two separate panel images; they were vertically stacked into one `Figure 1` image with Pillow to match the source's single-figure presentation. Figure 2 is the New York Times "We Have Met the Enemy and He is PowerPoint" image. Captions were transcribed from the PDF text layer (watermark sidebar text stripped; Web-of-Science query "TS = (...)" mojibake "=" restored). Both images visually verified against captions. Content augmentation only — `status` stays `audit-passed` (`audit_scope`/`audited_on`/`audited_by` preserved); `last_updated` set to 2026-06-07.
- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 7 fixes applied: KR16-D6-01 page ref p.1789->p.1787 for "who and what" quote; KR16-D6-02 page ref p.1797->p.1796 for Goldberger quote; KR16-D6-03 replaced normative "is essential" with verbatim descriptive quote from source; KR16-D7-01 restored space in Figure 1 caption search phrase per PDF; KR16-D6-04 corrected anachronistic "What If" to "Causal Inference (forthcoming 2016)"; NEW-1 page ref p.1791->p.1790 for "spatiotemporal scale and level"; NEW-2 page ref p.1793->p.1794 for Lipton "loveliest" criteria. Status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-12 — Cross-model check-triage-fix gate (`/cross-verify`, v2.4 `audit-passed → ai-verified`; verifier codex(gpt-5.5), 131k extract → 3 chunks). 2 page-locator errors caught + fixed (residuals the prior page-ref pass missed): the Conclusion quotes "We deliberately have not offered one prescription… No such prescription exists" and "…ruled out of court and banished to the dog-house" were cited p.1803 → corrected to **p.1802** (both sit before the source's "1803" running-header; the page's third conclusion quote "No single study…", which IS on p.1803, was correctly cited and not flagged). Round 2 (chunk2 re-run): VERDICT=CLEAN, both fixes held; 0 confirmed → converged → promoted ai-verified. Quote-4 ASCII apostrophe/em-dash + title-cap resolved-in-favour. FLAGGED to user (not changed): the Lipton "scope, precision, mechanism…" criteria cite "Lipton 2007 p.423" — author+page match but the year is not first-party-verifiable from the text extract (source uses two ref numbers, 42/76, for the p.423 quotation). Report: `_meta/audit-reports/2026-06-12-xmodel-krieger-2016-tale-wagged-by-the-dag.md`. Verification ladder: cross-model gate.
- 2026-06-12 — [citation-fix, post-cross-verify]: Resolved the **FLAGGED** Lipton citation-year question from the same-day cross-verify entry above (user-approved). The "scope, precision, mechanism, unification and simplicity" criteria (Background §2) cited "Lipton **2007**, p. 423" → corrected to "Lipton **2004**, p. 423". First-party verification against the source reference list (raw PDF, not in the truncated text extract the cross-model verifier saw): the p.423 quotation carries superscript reference **42**, and reference 42 is "Lipton P. Inference to the Best Explanation. 2nd edn. London: Routledge, **2004**" — the same work the page already cites correctly as "Lipton 2004, p. 208" for the adjacent IBE quote. "2007" was a conflation with Lipton's death year (the source gives "Peter Lipton (1954–2007)"). Content fix on an `ai-verified` page (v2.4 edit-accountability rule): page stays `ai-verified`; appended to `cross-verify-queue.md` as `stale-reverify`; `last_updated` already 2026-06-12 (= `cross_model_verified_on`, so lint 21 not date-flagged).
- 2026-06-12 — [citation-correction, cross-verify round 1 (stale-reverify)]: **RETRACTS the conclusion of the 2026-06-12 [citation-fix] entry above.** The cross-model gate (`/cross-verify`, verifier codex(gpt-5.5), whole-extract feed so body + reference list were co-located) showed the ORIGINAL "Lipton **2007**, p. 423" was CORRECT — the prior fix (2007→2004) was a regression and is hereby reverted (2004→2007). Ground truth: the p.1794 "scope, precision, mechanism, unification and simplicity" quotation carries superscript reference **76**, and reference 76 is "Lipton P. Précis of Inference to the Best Explanation. 2nd edn. Philos Phenom Res **2007**;74:421-23" (p.423 ∈ pp.421-23). The prior fix misread the superscript as 42 (= the 2004 *book*, ref 42, which has no p.423) and manufactured a "death-year conflation" rationale; the "2007" is a genuine publication year. The page separately and correctly cites "Lipton 2004, p. 208" (ref 42, the book) for the two-stage-mechanism quote at p.1792 — that one was untouched. Same round also corrected a residual locator the prior ingest/confirm/first-verify cycles missed: the manipulability quote "cannot be 'manipulated'… it cannot produce 'causal effects'" was cited p.1789 → **p.1788** (p.1788 running head precedes it, p.1789 head follows in the source). Two REFUTED codex false-positives (558→p.1787 correct; Figure 2 "PowerPoint" correct — codex conflated ref 74 "power point"). Report: `_meta/audit-reports/2026-06-12-xmodel-krieger-2016-tale-wagged-by-the-dag-stale-r1.md`. Page stays `ai-verified`; round 2 (full re-run) pending for convergence before the `stale-reverify` queue line is resolved.
- 2026-06-12 — [cross-verify round 2, stale-reverify cycle]: CONVERGED (0 confirmed). Verifier codex(gpt-5.5) re-ran the full page after the C1/C2 fixes and independently re-confirmed the p.1794 "scope, precision…" quote carries ref 76 = Lipton 2007 (the lone round-2 codex flag was a source-internal inconsistency — Table 1 p.1795 attaches the same quote to ref 42/2004 — not a wiki error, since the page cites the p.1794 main-text instance; REFUTED). Figure 1 "TS =" extraction-suspect resolved-in-favour by blind visual adjudication (fresh opus subagent, PDF p.3: the printed character is "=", legibility clear). `stale-reverify` queue line resolved; page remains `ai-verified`, `cross_model_verified_on` 2026-06-12 (same-day, unchanged). Report: `_meta/audit-reports/2026-06-12-xmodel-krieger-2016-tale-wagged-by-the-dag-stale-r2.md`.
- 2026-06-21 [hardening-sweep]: clean (0 confirmed fidelity findings; F1/F2/F3 finders clean + main-agent multi-year-cite spot-check = 0 hits; Lipton ref-76 2007 locus re-confirmed stable). (report _meta/audit-reports/2026-06-21-hardening-sweep-krieger-2016.md)
- 2026-06-22 — Cross-model re-verify (option-B spot-check sample; `/cross-verify`, verifier codex(gpt-5.5)). §Limitations quote fidelity: the word "not" sat **inside** the verbatim quote marks ("not suggest that some approaches…") but the source reads "Nor, of course, do we suggest…"; the opening quote mark was moved after "not" so the quoted span ("suggest that some approaches… banished to the dog-house") is verbatim, with the negation carried by the paraphrase ("They do not …"). Round-2 full re-run reconverged (0 confirmed; residual flags — em-dash/curly typography and the §Limitations "no single study…" lowercased embedded quote — all REFUTED). Report: `_meta/audit-reports/2026-06-22-reverify-b-option-b.md`. Page stays `ai-verified`.
<!--
Tier 1 light review (2026-06-07):
Q1 source-grounding: yes -- all claims trace to krieger2016talewaggeddag; page numbers provided for key assertions
Q2 out-of-source (no LLM filler): yes -- no outside knowledge introduced; final limitation bullet (no formal operationalization) is a characterization of the paper's own scope, not external judgment
Q3 term-drift vs Disambiguation Dictionary: yes -- terminology consistent; "collider bias" used as in the source, "selection bias" distinguished from "confounding" per dictionary
Q4 common-confusions cited: yes -- Confounding vs Selection bias and d-separation vs Statistical independence both cited with paper-specific relevance
Q5 quantitative fidelity (verbatim numbers): yes -- article counts (558 articles, half after 2010) and page counts for cited philosophical tomes copied verbatim; no effect estimates to transcribe (commentary)
Q6 negation/qualification fidelity: yes -- "does not and cannot afford the same pristine certainty" preserved; "no one causal approach should" preserved; "do not suggest that some approaches be ruled out" preserved
Q7 causal-vs-associational language preserved: yes -- the paper's causal language ("causal effects", "causes") preserved where used; "associated with" preserved where used (e.g., Textbox 3 observational studies)
Q8 cross-page conflict with a canonical page: no -- no canonical pages contradict this commentary's normative claims (no canonical pages on IBE or causal pluralism exist yet)
-->

</details>
