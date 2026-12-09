---
title: "Causality — Chapter 10: The actual cause"
type: source
tags: [counterfactuals, attribution, sustenance, preemption, overdetermination]
created: 2026-11-25
last_updated: 2026-11-25
status: draft
sources: [pearl2009causalitymodelsreasoning]
citation_key: pearl2009causalitymodelsreasoning
study_design: textbook-chapter
paradigm: Pearl
doi: 10.1017/CBO9780511803161.012
isbn: "9780521895606"
url: https://doi.org/10.1017/CBO9780511803161.012
book_edition: 2
chapter: 10
book_pages: [309, 330]
drafted_by: codex(unreported)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1017/CBO9780511803161.012](https://doi.org/10.1017/CBO9780511803161.012)

# Causality — Chapter 10: The actual cause

## TL;DR

Pearl uses causal beams to ask whether a candidate event sustains an observed outcome when selected parts of a structural model are held fixed. The second-edition postscript uses a vote-counting example to motivate the wider contingencies in Halpern and Pearl's 2005 definition (pp. 317–320, 329–330).

## Background

A single-event claim concerns a specific episode. A type-level claim concerns a class of episodes. The structural functions describe the mechanisms shared across contexts $`u`$. Evidence $`e`$ about the episode narrows uncertainty about which context occurred by updating $`P(u)`$ to $`P(u\mid e)`$ (pp. 309–311).

In the circuit in Figure 10.1, both switches can turn on the light, but one disables the other pathway when it is on. The reduced input–output relation hides this asymmetry. Preemption and simultaneous overdetermination both challenge a simple but-for test. Pearl discusses the dependence chains and quasi-dependence that Lewis used to address these cases, and uses examples to show why logical INUS and NESS criteria need structural information (pp. 311–316).

## Methods

- **Sustenance (Definition 10.2.1).** Fix the actual context $`u`$, where $`X(u)=x`$ and $`Y(u)=y`$. Relative to a set $`W`$, sustenance requires $`Y_{x,w}(u)=y`$ for every $`w`$, and $`Y_{x',w'}(u)\ne y`$ for some $`x'\ne x`$ and some $`w'`$. The first test preserves the outcome as the contingency varies. The second test shows dependence on $`X`$ at one such setting (Eq. 10.5, p. 317).
- **Causal beams (Definitions 10.3.1–10.3.2).** For each equation, select parent variables $`S`$ whose actual values suffice for the actual child value under any assignment to its complementary parent set $`\bar S`$. Form a projected equation by fixing $`\bar S`$ using its values in context $`u`$ under an admissible intervention on $`W\subseteq\bar S`$. The projection must be responsive to variation in $`S`$ as specified by Definition 10.3.1. The definition restricts overlap with other equations' sustaining sets and requires consistent contingency assignments. Its examples use minimal $`S`$, while footnote 6 allows nonminimal choices. A natural beam uses $`W=\varnothing`$ in every equation, so the frozen values are the actual ones (Eqs. 10.6–10.7, pp. 318–319).
- **Beam-based actual and contributory causes (Definitions 10.3.3–10.3.4).** For the actual events at issue, look for a beam with $`Y_x=y`$ and $`Y_{x'}\ne y`$ for some $`x'\ne x`$. Actual cause requires a natural beam passing both tests. Contributory cause requires a beam passing both tests and no natural beam passing both. Pearl discusses removing extraneous variables from multivariable causes and testing falsification of a Boolean outcome event in the remarks on p. 320 (Eqs. 10.8–10.9, pp. 319–320).
- **Halpern–Pearl refinement (Definition 10.4.2).** AC1 requires the candidate and outcome to occur. AC2 partitions $`V`$ into $`Z`$ and $`W`$ with $`X\subseteq Z`$. AC2(a) asks for an alternative $`x'`$ and contingency $`w`$ under which the outcome differs. AC2(b) restores $`x`$ and requires the actual outcome for every subset of $`W`$ set to its contingency values and every subset of $`Z`$ set to its actual values. For AC3, apply minimality to the candidate $`X`$: no proper subset may satisfy AC1 and AC2. See the transcription discrepancy below (p. 330).

## Identification

A case attribution is relative to the mechanisms, the represented variables and the context. Restricting or expanding the admissible interventions can change whether the tested dependence is present. A probability of actual causation also needs a distribution on the uncertain contexts and evidence with positive probability. Let $`U_{xy}`$ be the contexts qualifying under the actual-cause test and $`U_e`$ the contexts compatible with $`e`$. The chapter computes $`P(U_{xy}\cap U_e)/P(U_e)`$, equivalently the posterior mass of the qualifying contexts (Definition 10.3.5 and Eq. 10.11, p. 320). The worked examples evaluate specified models.

## Results

- **Preemption and uncertainty.** The two paths in the desert-traveler example reduce to a symmetric disjunction at the outcome, but the intermediate equations distinguish them. With $`X=P=1`$, the natural beam in context $`u=1`$ gives $`(Y_x,Y_{x'})=(1,0)`$ and $`(Y_p,Y_{p'})=(1,1)`$. Context $`u=0`$ gives $`(1,1)`$ and $`(1,0)`$, respectively. Therefore the probabilities that $`x`$ and $`p`$ were actual causes are $`P(u=1\mid e)`$ and $`P(u=0\mid e)`$, respectively. The chapter reports 100% for the $`x`$ attribution when the example's evidence excludes $`u=0`$ (Eqs. 10.1–10.2 and 10.14–10.16, pp. 312, 322–324).
- **Simultaneous overdetermination.** For $`E=A_1\lor A_2`$ with both inputs true, Pearl calls each input contributory under the beam criterion. Fixing the other input at its actual value leaves $`E`$ unchanged. Fixing it at false allows the counterfactual test to pass (pp. 320–321).
- **Single mechanisms.** With $`y=xz\lor rh\lor t`$ and all inputs true, $`x`$ is contributory. If $`x=z=1`$ and $`r=t=0`$, the actual values of the other inputs allow a natural beam and $`x`$ qualifies as an actual cause. In the equivalent Boolean expressions (10.12)–(10.13), at $`X=Z=H=1`$, changing $`X`$ alone or $`H`$ alone changes $`Y`$ from false to true. The model's single-mechanism representation permits rewriting the equation without changing this test (pp. 321–322).
- **Path switching and temporal preemption.** In Figure 10.6, the active light pathway differs between states $`X=1`$ and $`X=0`$. Each switch position qualifies in its own context under the natural-beam test, even though the full circuit keeps the room lit in either position. In Figure 10.7, time-indexed equations distinguish the earlier process reaching the house from the later one. Pearl's natural-beam analysis attributes the observed house-state sequence to fire $`A`$ (Example 10.3.6 and §10.3.5, pp. 324–327).
- **Voting with a tally.** For two favorable votes, inserting $`M=V_1+V_2`$ between the votes and the decision $`Y=\mathbf{1}\{M\ge 1\}`$ changes the beam classification. Each vote affects $`M`$ at the actual context, which blocks the contingency that made the other vote contributory in the direct disjunction. Under AC2, for candidate $`V_1=1`$ take $`W=\{V_2\}`$ and set $`V_2=0`$. With that contingency $`V_1=0`$ makes the measure fail. Restoring $`V_1=1`$ keeps it passing under the subset tests even if $`M`$ changes (Example 10.4.1 and Definition 10.4.2, pp. 329–330).

## Figures

### Figure 10.1 (printed p. 311, PDF p. 3)
*[Figure omitted from the reader edition; see the original source.]* Figure 10.1
*The circuit's first switch can preempt the pathway through the second. Source: Pearl (2009), Causality, Ch. 10, printed p. 311.*

### Figure 10.2 (printed p. 312, PDF p. 4)
*[Figure omitted from the reader edition; see the original source.]* Figure 10.2
*The desert-traveler model separates two intermediate mechanisms. Source: Pearl (2009), Causality, Ch. 10, printed p. 312.*

### Figure 10.3 (printed p. 323, PDF p. 15)
*[Figure omitted from the reader edition; see the original source.]* Figure 10.3
*The probabilistic desert-traveler model includes the uncertain context $`u`$. Source: Pearl (2009), Causality, Ch. 10, printed p. 323.*

### Figure 10.4 (printed p. 324, PDF p. 16)
*[Figure omitted from the reader edition; see the original source.]* Figures 10.4 and 10.5
*Natural beams at $`u=1`$ (Figure 10.4, upper) and $`u=0`$ (Figure 10.5, lower). The raw export also includes Eq. (10.16). Source: Pearl (2009), Causality, Ch. 10, printed p. 324.*

### Figure 10.6 (printed p. 325, PDF p. 17)
*[Figure omitted from the reader edition; see the original source.]* Figure 10.6
*The two natural beams route light through different paths. Source: Pearl (2009), Causality, Ch. 10, printed p. 325.*

### Figure 10.7 (printed p. 326, PDF p. 18)
*[Figure omitted from the reader edition; see the original source.]* Figure 10.7
*The full time-indexed causal diagram and the natural beam for the observed fire sequence. Source: Pearl (2009), Causality, Ch. 10, printed p. 326.*

### Figure 10.8 (printed p. 329, PDF p. 21)
*[Figure omitted from the reader edition; see the original source.]* Figure 10.8
*The voting-machine graph represents the tally as an intermediate variable. Source: Pearl (2009), Causality, Ch. 10, printed p. 329.*

## Limitations

- **Scope of explanation (author's discussion, pp. 327–328).** A factor can sustain an observed outcome but be a poor explanation for how to produce or prevent it. Pearl uses the match-and-oxygen example to distinguish the test of actual cause from the pragmatic question the explanation is meant to answer.
- **Contingency and variable choice (postscript, pp. 329–330).** Adding an explicit tally changes the earlier beam classifications. The wider 2005 definition still leaves the issue of excluding unreasonable contingencies. Pearl discusses normality as a way to constrain that choice.
- **Printed discrepancies.** Definition 10.3.5 (p. 320) points to Definition 10.3.2 for actual cause, while that label defines a natural beam and Definition 10.3.3 defines actual cause. Example 10.3.6 labels the switch states $`1`$ and $`0`$, while the surrounding prose uses positions 1 and 2 (pp. 324–325). The draft uses the state labels from Figure 10.6 and applies the test relative to each state. On p. 326 the setup places fire $`A`$ at $`x^*+2`$, but the later test sentence uses $`x^*-2`$ for $`A`$. Figure 10.7 and the parent discussion on p. 327 align with the setup. The summary above follows the figure and that discussion.
- **Printed AC3 (p. 330).** The chapter prints "W is minimal" and immediately refers to subsets of $`X`$. The original 2005 paper's Definition 3.1 applies minimality to $`X`$, the candidate cause. The draft uses the original condition. [Halpern and Pearl, 2005, Definition 3.1](https://ftp.cs.ucla.edu/pub/stat_ser/r266-part1.pdf).
- **Source copy.** Cambridge Core chapter PDF, printed pp. 309–330 (PDF pp. 1–22). Exact printing is unconfirmed. The supplied July 2020 author errata was searched across all 47 pages for a Chapter 10 entry. The neighboring reproduced pages are printed pp. 308 and 339. [Author's errata](https://bayes.cs.ucla.edu/BOOK-09/causality2-errata-updated-july2020.pdf).

## Connections

- [src-pearl-2009-causality-ch7-structure-based-counterfactuals](src-pearl-2009-causality-ch7-structure-based-counterfactuals.md) (uses) — structural equations, interventions and context-specific counterfactuals.
- [src-pearl-2009-causality-ch9-probability-of-causation](src-pearl-2009-causality-ch9-probability-of-causation.md) (extends) — the necessity and sufficiency questions are the starting point for the chapter's process-sensitive tests.

## Common confusions

- **Context versus contingency.** $`u`$ fixes background conditions. A contingency changes selected structural assignments while keeping $`u`$ fixed.
- **Natural versus nonnatural beam.** A natural beam freezes excluded inputs at their actual values. An admissible nonnatural beam can freeze some at values generated by a contingency. For contributory cause the dependence has to be absent from every natural beam that meets the factual-outcome test.
- **Input–output equivalence versus structural equivalence.** Two models can agree on the reduced outcome relation while assigning different roles to intermediate paths. Rewriting one mechanism by an equivalent expression preserves the Boolean example's test.
- **Beam versus postscript criteria.** The postscript uses AC1–AC3. Its AC2(b) protects the outcome under subset restorations, allowing the count to move in the voting example.

## Quotes

> "actual causation requires information beyond that of necessity and sufficiency" (p. 309).

## Personal Notes

## Open Questions

- How should a modeler rank candidate contingencies by normality for a particular attribution question?
- Which choices of intermediate variables affect the attribution, and which preserve it?

<details>
<summary>AI ingest self-check</summary>

- Q1 yes. Chapter claims are grounded in printed page, figure or equation locators. The AC3 source comparison is explicitly attributed.
- Q2 yes. The abstract examples, probabilities and scope qualifiers are grounded in the chapter. The 2005 primary comparison checks the cited AC3 condition.
- Q3 yes. The draft distinguishes context-specific counterfactual attribution, outcome equivalence and population effects.
- Q4 yes. Context and structural contingency, beam variants, input–output and structural equivalence, and the postscript test are distinguished.
- Q5 yes. Settings, response pairs, figure locators and the conditional 100% example were checked.
- Q6 yes. The existential and universal tests, the role of actual values and the subset checks are explicit.
- Q7 yes. Causal classifications are qualified by their structural model and criterion.
- Q8 yes. No canonical row was found in the current index.

</details>
