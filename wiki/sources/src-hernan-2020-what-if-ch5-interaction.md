---
title: "What If — Chapter 5: Interaction"
type: source
tags: [textbook, hernan-robins, what-if, ch5, interaction, joint-intervention, sufficient-component-cause, synergism, antagonism, additive-scale, multiplicative-scale, monotonicity, compositional-epistasis, ATE]
created: 2026-05-12
last_updated: 2026-06-19
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-09
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources: [hernan2020causalinferencewhat]
citation_key: hernan2020causalinferencewhat
study_design: textbook-chapter
paradigm: hybrid
estimand: ATE
url: https://miguelhernan.org/whatifbook
chapter_pages: "61-74"
chapter_pdf_pages: "70-83"
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://miguelhernan.org/whatifbook)

# What If — Chapter 5: Interaction

## TL;DR

Chapter 5 introduces **interaction** as a causal concept distinct from effect modification (Chapter 4). Where effect modification asks how the effect of treatment $`A`$ varies across levels of a non-intervened variable $`V`$ (using counterfactuals $`Y^a`$), **interaction asks how the effect of $`A`$ changes under a joint intervention that also sets a second treatment $`E`$** — and so works with joint counterfactuals $`Y^{a, e}`$. The chapter formalises additive interaction (the causal risk difference for $`A`$ when $`E=1`$ differs from that when $`E=0`$: $`\Pr[Y^{a=1,e=1}=1] - \Pr[Y^{a=0,e=1}=1] \ne \Pr[Y^{a=1,e=0}=1] - \Pr[Y^{a=0,e=0}=1]`$) and multiplicative interaction (analogous condition on risk ratios), and shows by simple algebra that $`A`$ and $`E`$ have **equal status** in the definition (Technical Point 5.1). Identification requires exchangeability, positivity, and consistency for the **joint treatment** $`(A, E)`$ with four levels — viewable equivalently as a single combined treatment $`AE`$ with four values, so the identification machinery of Chapters 2–4 applies directly. When $`E`$ is marginally randomised, interaction and effect modification by $`E`$ coincide; when $`E`$'s exchangeability is not assumed, only effect modification by $`E`$ (not interaction with $`E`$) can be assessed (the surrogate-vs-causal-modifier distinction from §4.2 instantiates this). §5.3 enumerates the **16 counterfactual response types** for two dichotomous treatments (Miettinen 1982), identifies six "no-interaction" types (1, 4, 6, 11, 13, 16), and partitions the remaining ten types into Greenland and Poole's (1988) three recoding-invariant equivalence classes; additive interaction implies the existence of at least one individual in one of these classes (or a perfect cancellation of opposite-sign deviations). §5.4–§5.6 develop the **sufficient-component-cause (SCC)** framework — Rothman's "causal pies" — with three sufficient causes for one treatment ($`U_0`$, $`A=1 \wedge U_1=1`$, $`A=0 \wedge U_2=1`$) and **nine sufficient causes for two treatments** (Greenland and Poole 1988). A **sufficient cause interaction** between $`A`$ and $`E`$ exists when both treatments appear in the same sufficient cause: **synergism** when $`A=1`$ and $`E=1`$ are co-present (or equivalent recodings), **antagonism** when $`A=1`$ and $`E=0`$ (or $`A=0`$ and $`E=1`$) are co-present (Rothman 1976). Fine Point 5.1 + Technical Point 5.2 derive empirical sufficient conditions for synergism: the strong inequality $`\Pr[Y^{a=1,e=1}=1] - (\Pr[Y^{a=0,e=1}=1] + \Pr[Y^{a=1,e=0}=1]) > 0`$ unconditionally, OR the weaker inequality $`\Pr[Y^{a=1,e=1}=1] - \Pr[Y^{a=0,e=1}=1] > \Pr[Y^{a=1,e=0}=1] - \Pr[Y^{a=0,e=0}=1]`$ under monotonic effects of both $`A`$ and $`E`$ (VanderWeele and Robins 2007a, 2008). Fine Point 5.3 cautions that "biologic interaction" (a synonym for sufficient cause interaction; Rothman et al. 1980) does not necessarily imply physical/biochemical interaction — the two-deleterious-allele protein-deficiency example shows synergism without physical contact between $`A`$ and $`E`$. §5.6 contrasts the two frameworks: **counterfactuals** answer "what happens?" (effect of a chosen intervention); **SCC** answers "how does it happen?" (mechanisms producing a given effect). For estimating average causal effects of hypothetical interventions, the counterfactual framework is "the natural one"; SCC is pedagogically valuable for understanding background-factor dependence of effect magnitude but is deterministic, coding-dependent, dichotomous-bounded, and rarely tractable in real data (VanderWeele 2010b extends to 3-level treatments; VanderWeele and Robins 2012 to stochastic counterfactuals + stochastic sufficient causes). Fine Point 5.4 closes with the **attributable-fraction paradox** — the excess fractions for $`A`$ and $`E`$ separately can sum to >100% (e.g., 75% + 50%) because individuals whose outcome would be prevented by withholding either treatment are double-counted (Zeus example); phenylketonuria illustrates the same effect ("100% genetic and 100% environmental").

## Background

Chapter 5 sits between Chapter 4 (effect modification: variation of the effect of $`A`$ across levels of $`V`$, with $`V`$ not under intervention) and Chapter 6 (causal-graph representation; §6.6 develops the structural-graphical formalisation of effect modification and interaction). The chapter opens with the running pedestrian-looking-up randomised experiment from Chapter 1 — extended to a $`2 \times 2`$ factorial design jointly randomising both "look up" ($`A`$) and "stand dressed vs naked" ($`E`$) — and reframes the question: rather than asking how the effect of $`A`$ varies across levels of a passive characteristic $`V`$, ask whether the **effect of $`A`$ when $`E`$ is set to one value differs from the effect of $`A`$ when $`E`$ is set to a different value**. The shift is from $`Y^a`$ to $`Y^{a, e}`$: counterfactuals indexed by the joint intervention on both treatments.

The motivation framing is policy-mechanistic: "When joint interventions on two or more treatments are feasible, the identification of interaction allows one to implement the most effective interventions. Thus understanding the concept of interaction is key for causal inference" (chapter intro). The chapter is in two halves: **§5.1–§5.3** develop interaction within the counterfactual framework (extending Chapters 1–4 mechanics from $`Y^a`$ to $`Y^{a, e}`$); **§5.4–§5.6** develop interaction within the **sufficient-component-cause (SCC)** framework (Rothman 1976; Greenland and Poole 1988; VanderWeele and Robins 2007a, 2008), and contrast the two frameworks. Chapter 5 is also the first place in *What If* where two simultaneous treatments are considered formally; subsequent chapters in Part I (Chapters 6–10) return to single-treatment causal effects, and multi-treatment machinery is taken up again in **Part III** for time-varying treatments.

**Paradigm note (low confidence — see frontmatter)**: Ch 5 is tagged `paradigm: hybrid` consistent with ch2 / ch3 / ch4 / ch11. The counterfactual half (§5.1–§5.3) is built on the Rubin-school potential-outcomes apparatus extended to joint counterfactuals $`Y^{a, e}`$ — exchangeability, positivity, consistency for the joint treatment $`(A, E)`$; standardisation / IP weighting conditional on measured covariates (Robins-school identification machinery) is invoked in §5.2 for observational identification. The SCC half (§5.4–§5.6) descends from Rothman's epidemiologic tradition (Rothman 1976; Rothman et al. 1980), is conceptually independent of any one causal paradigm, but is mapped into the counterfactual apparatus via Fine Point 5.2 (the response-type-to-SCC correspondence via background factors $`U_0, U_1, U_2`$ and their multi-treatment extensions). Pearl-school structural-causal-graph machinery is **referenced as forward** (next-chapter forward in §5.6 closing: "Some apparently alternative frameworks — causal diagrams, decision theory — are essentially equivalent to the counterfactual framework, as described in the next chapter") but not deployed inside Ch 5 itself. The five-question mantra (CLAUDE.md §Workflow) caps `confidence_in_my_understanding` at `low` because (i) the chapter is paradigm-spanning by design (counterfactual + SCC, not paradigm-specific), (ii) the `hybrid` tag remains a vault-wide convention judgment call (deferred to Phase 1 per ch3 Gate #2 / ch11 Gate #3 / ch4 deferral pattern), and (iii) `chapter-manifest.yaml` does not pre-classify paradigm for chapter 5 specifically. Consistent with prior calibration chapters, paradigm classification is best resolved at Phase 1 vault-wide review.

**Estimand note (low confidence)**: The chapter's primary estimand is the **average causal effect of a joint intervention** on $`(A, E)`$, expressed via the four counterfactual risks $`\Pr[Y^{a, e} = 1]`$ for $`(a, e) \in \{0, 1\}^2`$. From these four risks, additive interaction is the contrast of two causal risk differences (Tier 2 ATE-on-RD-scale flavour), multiplicative interaction is the contrast of two causal risk ratios (ATE-on-RR-scale flavour). The vault `estimand` enum (`ATE / ATT / CATE / LATE / ITT / per-protocol / NDE / NIE / CDE / TCE`) covers ATE explicitly; "average causal effect of a joint intervention" maps cleanly onto **ATE** with the treatment variable redefined as the combined $`AE`$ with four levels. The page is tagged `estimand: ATE` because the chapter's four-risk machinery is fundamentally an ATE on the combined-treatment scale; CATE-by-$`E`$ and CATE-by-$`A`$ slices emerge naturally as the within-stratum contrasts that define interaction. Hedging via `confidence_in_my_understanding: low` is consistent with the Gate-deferral pattern.

## Methods

Ch 5 is methodological pedagogy on **two definitions of interaction** (counterfactual; sufficient-component-cause) and their identification, plus an enumeration of counterfactual response types and a comparison of the two frameworks. The substance is the conceptual apparatus, not original empirics.

**§5.1 Interaction requires a joint intervention**:
- **Setup**: extend the heart-transplant study with a second randomised treatment — vitamins $`E`$ (1 = received, 0 = not received) — administered before transplant $`A`$ (1 = transplant, 0 = no transplant). Four treatment groups: $`(E=1, A=1), (E=1, A=0), (E=0, A=1), (E=0, A=0)`$. Four counterfactual outcomes per individual: $`Y^{a=1, e=1}, Y^{a=1, e=0}, Y^{a=0, e=1}, Y^{a=0, e=0}`$.
- **Joint intervention**: "interventions on two or more treatments". The single-treatment counterfactual $`Y^a`$ corresponds to the joint counterfactual $`Y^{a, E}`$ when $`E`$ takes its observed value $`e`$, i.e., $`Y^a = Y^{a, E}`$; consistency is a special case of this recursive substitution ($`Y = Y^A = Y^{A, E}`$; cf. Technical Point 6.2).
- **Definition (counterfactual)**: there is **interaction between $`A`$ and $`E`$** if the causal effect of $`A`$ on $`Y`$ after a joint intervention setting $`E=1`$ differs from the causal effect of $`A`$ on $`Y`$ after a joint intervention setting $`E=0`$.
- **Additive scale**: interaction iff $`\Pr[Y^{a=1, e=1} = 1] - \Pr[Y^{a=0, e=1} = 1] \ne \Pr[Y^{a=1, e=0} = 1] - \Pr[Y^{a=0, e=0} = 1]`$.
- **Worked example (additive)**: causal RD of $`A`$ when everyone gets vitamins = 0.1; causal RD of $`A`$ when nobody gets vitamins = 0.2. Risk differences differ → additive interaction. By simple algebra, this inequality also implies that the causal RD of $`E`$ when everyone gets transplant differs from the causal RD of $`E`$ when nobody gets transplant — confirming the **equal-status** property of $`A`$ and $`E`$ in the interaction definition.
- **Multiplicative scale** (Technical Point 5.1): interaction iff $`\frac{\Pr[Y^{a=1, e=1} = 1]}{\Pr[Y^{a=0, e=0} = 1]} \ne \frac{\Pr[Y^{a=1, e=0} = 1]}{\Pr[Y^{a=0, e=0} = 1]} \times \frac{\Pr[Y^{a=0, e=1} = 1]}{\Pr[Y^{a=0, e=0} = 1]}`$. Superadditive / subadditive (interaction with strict $`>`$ / $`<`$ symbol); supermultiplicative / submultiplicative analogously.
- **Distinction from effect modification** (key conceptual move of §5.1): effect modification refers to the causal effect of $`A`$ varying across levels of $`V`$ — the definition uses single-intervention counterfactuals $`Y^a`$, treats $`A`$ and $`V`$ as **unequal in status** (only $`A`$ is intervened upon; $`V`$ is a passive marker, not necessarily intervened upon). Interaction refers to the joint causal effect of two treatments $`A`$ and $`E`$ — the definition uses joint counterfactuals $`Y^{a, e}`$, treats $`A`$ and $`E`$ as **equal in status** (both intervened upon).

**§5.2 Identifying interaction**:
- **Requirements**: exchangeability, positivity, and consistency for **both** treatments — or equivalently, for the joint treatment $`(A, E)`$ with four levels.
- **When $`E`$ is marginally randomised**: positivity and consistency hold automatically; exchangeability of $`E=1`$ and $`E=0`$ holds by randomisation. The marginal risk $`\Pr[Y^{a=1, e=1} = 1]`$ equals the conditional risk $`\Pr[Y^{a=1} = 1 \mid E = 1]`$ (and analogously for the other three corners). Substituting into the additive-interaction inequality yields exactly the additive-effect-modification-by-$`E`$ inequality — **"when treatment $`E`$ is randomly assigned, the concepts of interaction and effect modification coincide"** (§5.2). The methods of Chapter 4 for identifying modification of the effect of $`A`$ by $`V`$ apply directly to interaction of $`A`$ and $`E`$ by replacing $`V`$ with $`E`$.
- **When $`E`$ is not assigned by investigators**: the four marginal risks $`\Pr[Y^{a, e} = 1]`$ can be computed under the usual identifying assumptions by **standardisation** or **IP weighting** conditional on the measured covariates — but for **both** treatments. Equivalently, view $`AE`$ as a combined treatment with four levels ($`00, 01, 10, 11`$); the identification of interaction reduces to the identification of the causal effect of a single (four-level) treatment, and the methods of Chapters 2–4 apply with no modification.
- **When exchangeability for $`A`$ but not $`E`$**: one cannot generally assess interaction between $`A`$ and $`E`$, but can still assess **effect modification by $`E`$** (since computing the effect of $`A`$ in each stratum of $`E`$ requires no identifying assumptions on $`E`$). The Chapter 4 surrogate-effect-modifier discussion is the canonical case: nationality $`V`$ modifies the effect of $`A`$ but does not interact with $`A`$ ("no action, no interaction") because $`V`$ is not intervened upon — $`V`$ is a proxy for an unidentified upstream variable that has an effect on $`Y`$ and interacts with $`A`$.
- **Interaction without effect modification of $`A`$ by $`E`$**: logically possible but probably rare; requires dual effects of $`A`$ and exact cancellations (VanderWeele 2009b).
- **Sufficient identification condition**: exchangeability, positivity, consistency for the joint $`(A, E)`$ with four levels — then standardisation or IP weighting estimates the joint effects. **Part III caveat**: this condition is not necessary when the two treatments occur at different times (g-methods).
- **Determinism / dichotomy restriction**: §5.1 / §5.2 do not require deterministic counterfactuals, but the response-types section §5.3 and the sufficient-cause sections §5.4–§5.5 assume both deterministic counterfactuals and dichotomous treatments + outcomes.

**§5.3 Counterfactual response types and interaction**:
- **Single-treatment $`A`$ case (recap of Chapter 1 / Chapter 4)**: four response types — **doomed** ($`Y^{a=0} = Y^{a=1} = 1`$), **immune** ($`Y^{a=0} = Y^{a=1} = 0`$), **helped** ($`Y^{a=0} = 1, Y^{a=1} = 0`$), **hurt** ($`Y^{a=0} = 0, Y^{a=1} = 1`$).
- **Two-treatment $`(A, E)`$ case**: 16 response types (Table 5.2) because each individual has four counterfactual outcomes, one under each of $`(0, 0), (0, 1), (1, 0), (1, 1)`$. Miettinen (1982) enumerated these.
- **Six "no-interaction" types** (1, 4, 6, 11, 13, 16): for these, the causal effect of $`A`$ is the same regardless of $`E`$, and the causal effect of $`E`$ is the same regardless of $`A`$. If every individual in the population is one of these six types, there is no additive interaction between $`A`$ and $`E`$.
  - Type 1: $`Y^{a, e} = 1`$ for all $`(a, e)`$ — doomed-doomed (neither $`A`$ nor $`E`$ matters; survives nothing).
  - Type 16: $`Y^{a, e} = 0`$ for all $`(a, e)`$ — immune-immune (sharp causal null for joint treatment).
  - Type 4: dies only under vitamins (whether or not transplant): $`Y^{a=1, e=1} = Y^{a=0, e=1} = 1`$ and $`Y^{a=1, e=0} = Y^{a=0, e=0} = 0`$.
  - Type 13: dies only under no vitamins: $`Y^{a=1, e=1} = Y^{a=0, e=1} = 0`$ and $`Y^{a=1, e=0} = Y^{a=0, e=0} = 1`$.
  - Type 6: dies only under transplant (whether or not vitamins): $`Y^{a=1, e=1} = Y^{a=1, e=0} = 1`$ and $`Y^{a=0, e=1} = Y^{a=0, e=0} = 0`$.
  - Type 11: dies only under no transplant: $`Y^{a=1, e=1} = Y^{a=1, e=0} = 0`$ and $`Y^{a=0, e=1} = Y^{a=0, e=0} = 1`$.
- **Greenland and Poole (1988) three recoding-invariant equivalence classes** for the remaining 10 types — invariant under switching the "0" and "1" labels of $`A`$ and $`E`$:
  1. **Outcome under only 1 of 4 combinations** (types 8, 12, 14, 15).
  2. **Outcome under 2 of 4 combinations**, with the particularity that the effect of each treatment is exactly the opposite under each level of the other treatment (types 7 and 10).
  3. **Outcome under 3 of 4 combinations** (types 2, 3, 5, 9).
- **Implication**: additive interaction between $`A`$ and $`E`$ implies that at least one individual in the population belongs to one of these three classes — equivalently, for some individuals, the value of their two counterfactual outcomes under $`A = a`$ cannot be determined without knowledge of the value of $`E`$, and vice versa.
- **Absence of additive interaction**: either no individual in the population belongs to one of the three classes, **or** there is perfect cancellation of equal deviations from additivity of opposite sign (e.g., equal proportions of types 7 and 10, or of types 8 and 12). For more on cancellations: Greenland, Lash, and Rothman (2008).

**§5.4 Sufficient causes**:
- **Rothman's sufficient-component-cause (SCC) framework** (Rothman 1976): a **sufficient cause** is a minimal set of conditions that, together, inevitably produce the outcome. Each sufficient cause is represented as a "causal pie" (Figure 5.1) whose components are sections of the pie.
- **Three sufficient causes for a single treatment $`A`$**:
  1. **$`U_0`$**: a set of background factors sufficient to produce the outcome **regardless of treatment status** (the "doomed" mechanism — e.g., pancreatic cancer at start of study).
  2. **$`A = 1 \wedge U_1 = 1`$**: treatment plus the smallest set of background factors $`U_1`$ (e.g., allergy to anesthesia) sufficient for the outcome given treatment.
  3. **$`A = 0 \wedge U_2 = 1`$**: absence of treatment plus the smallest set of background factors $`U_2`$ (e.g., low ejection fraction) sufficient for the outcome given no treatment.
- **Background factors are not intervenable**: by definition, $`U`$'s cannot be intervened upon and cannot be affected by treatment $`A`$.
- **Distribution-of-effect-modifiers link** (back to Chapter 4 §4.3): the magnitude of the causal effect of $`A`$ depends on the distribution of $`U_1`$ (the modifier of $`A=1`$'s sufficient cause). In a population with 1% $`U_1=1`$ versus 10% $`U_1=1`$ (with $`U_2, U_0`$ distributions held constant), the second population shows a larger average causal effect of transplant because more individuals are susceptible to develop the outcome if treated. **The SCC framework gives a mechanistic interpretation of effect modification by background factors.**
- **Nine sufficient causes for two treatments $`A`$ and $`E`$** (Greenland and Poole 1988 first enumerated): in addition to the three for one treatment, add $`E`$-only sufficient causes ($`E=1`$ alone; $`E=0`$ alone) and four sufficient causes for specific joint combinations:
  1. By treatment $`A`$ alone ($`E`$ irrelevant).
  2. By absence of treatment $`A`$ alone ($`E`$ irrelevant).
  3. By treatment $`E`$ alone ($`A`$ irrelevant).
  4. By absence of treatment $`E`$ alone ($`A`$ irrelevant).
  5. By both treatments $`A`$ and $`E`$.
  6. By treatment $`A`$ and absence of $`E`$.
  7. By treatment $`E`$ and absence of $`A`$.
  8. By absence of both $`A`$ and $`E`$.
  9. By other mechanisms (neither $`A`$ nor $`E`$ matters).
- Each of these sufficient causes includes a set of background factors from $`U_1, \ldots, U_8`$ and $`U_0`$. Figure 5.2 depicts the 9 sufficient-component causes.
- **Not all 9 need exist in all settings**: e.g., if receiving vitamins never kills anyone regardless of transplant, the 3 sufficient causes with component $`E = 1`$ are absent.

**§5.5 Sufficient cause interaction**:
- **Definition (SCC)**: a sufficient cause interaction between $`A`$ and $`E`$ exists in the population if **$`A`$ and $`E`$ occur together in some sufficient cause** — i.e., one of the 9 sufficient causes that includes both $`A`$ (in its present-or-absent form) and $`E`$ (likewise) is non-empty in the population.
- **Synergism**: $`A = 1`$ and $`E = 1`$ present in the same sufficient cause (sufficient cause #5 above).
- **Antagonism**: $`A = 1`$ and $`E = 0`$ in the same sufficient cause (#6), **or** $`A = 0`$ and $`E = 1`$ in the same sufficient cause (#7). Equivalently, antagonism between $`A`$ and $`E`$ = synergism between $`A`$ and not-$`E`$ (or between not-$`A`$ and $`E`$). Rothman (1976) original formulation.
- **Empirical identification of synergism without mechanistic knowledge** (Fine Point 5.1 + Technical Point 5.2):
  - **Unconditional sufficient condition** for the existence of individuals with $`Y^{a=1, e=1} = 1`$ and $`Y^{a=0, e=1} = Y^{a=1, e=0} = 0`$ (types 7 and 8 in Table 5.2): $`\Pr[Y^{a=1, e=1} = 1] - (\Pr[Y^{a=0, e=1} = 1] + \Pr[Y^{a=1, e=0} = 1]) > 0`$, or equivalently $`\Pr[Y^{a=1, e=1} = 1] - \Pr[Y^{a=0, e=1} = 1] > \Pr[Y^{a=1, e=0} = 1]`$. Sufficient but not necessary — may miss most synergism cases.
  - **Weaker sufficient condition under monotonicity** (when receiving $`A`$ and $`E`$ cannot prevent the outcome for any individual): $`\Pr[Y^{a=1, e=1} = 1] - \Pr[Y^{a=0, e=1} = 1] > \Pr[Y^{a=1, e=0} = 1] - \Pr[Y^{a=0, e=0} = 1]`$ — superadditive interaction. Under monotonicity, superadditivity implies the existence of type 8 (type 7 is ruled out by monotonicity). This sufficient-condition-for-synergism-under-monotonic-effects originally reported by Greenland and Rothman; now in Greenland, Lash, and Rothman (2008).
- **Compositional epistasis** (Fine Point 5.1): in genetic research, type 8 = "develops outcome only when receiving both $`E=1`$ and $`A=1`$" is called compositional epistasis. VanderWeele (2010a) reviews empirical tests.
- **VanderWeele and Robins (2007a, 2008)** developed the theory of sufficient cause interaction for 2 and 3 treatments and derived the identifying conditions for synergism.

**§5.6 Counterfactuals or sufficient-component causes?**:
- **SCC framework**: addresses **"how does it happen?"** — sets of actions/events/states that together inevitably produce the outcome; an account of the causes of a particular effect. "Given a particular effect, what are the various events which might have been its cause?"
- **Counterfactual framework**: addresses **"what happens?"** — focuses on one particular cause/intervention and gives an account of the various effects of that cause. "What would have occurred if a particular factor were intervened upon and thus set to a different level than it in fact was?" Does not require detailed knowledge of mechanisms.
- **Verdict for the book's purposes** (estimating average causal effects of hypothetical interventions): "the counterfactual framework is the natural one. The sufficient-component-cause framework is helpful to think about the causal mechanisms at work in bringing about a particular outcome."
- **SCC framework limitations** (§5.6 closing):
  1. **Deterministic** in its classical form.
  2. **Outcome-coding-dependent**: conclusions depend on the coding of the outcome (which value is "1").
  3. **Dichotomous-only**: limited to dichotomous treatments and outcomes (or recodable-as-dichotomous variables). Practically rules out continuous factors and restricts the framework to contexts with a small number of dichotomous factors.
  4. **Data-hungry**: rarely have the large amount of data needed to study the fine distinctions made by SCC.
- **Extensions**: VanderWeele (2010b) — 3-level treatments; VanderWeele and Robins (2012) — stochastic counterfactuals and stochastic sufficient causes.
- **Philosophical lineage**: SCC framework developed by Mackie (1965) — INUS condition for $`Y`$: an **I**nsufficient but **N**ecessary part of a condition which is itself **U**nnecessary but exclusively **S**ufficient for $`Y`$. Counterfactual framework hinted at by Hume (1748).
- **Equivalence claim** (closing): "Some apparently alternative frameworks — causal diagrams, decision theory — are essentially equivalent to the counterfactual framework, as described in the next chapter" (forward to Chapter 6).

**Fine Point 5.1 — More on counterfactual types and interaction**: introduces compositional epistasis (type 8 specifically; both $`A`$ and $`E`$ jointly necessary). The strong sufficient condition $`\Pr[Y^{a=1,e=1}=1] > \Pr[Y^{a=0,e=1}=1] + \Pr[Y^{a=1,e=0}=1]`$ holds in an experiment where $`A`$ and $`E`$ are randomly assigned. References VanderWeele and Robins (2007a, 2008) for general theory; VanderWeele (2010a) for compositional-epistasis empirical tests.

**Fine Point 5.2 — From counterfactuals to sufficient-component causes, and vice versa**: a **mapping table** between response types and background-factor combinations under the single-treatment SCC framework:
- **Doomed** ($`Y^{a=0} = 1, Y^{a=1} = 1`$): $`U_0 = 1`$ **or** $`\{U_1 = 1 \text{ and } U_2 = 1\}`$.
- **Helped** ($`Y^{a=0} = 1, Y^{a=1} = 0`$): $`U_0 = 0`$ and $`U_1 = 0`$ and $`U_2 = 1`$.
- **Hurt** ($`Y^{a=0} = 0, Y^{a=1} = 1`$): $`U_0 = 0`$ and $`U_1 = 1`$ and $`U_2 = 0`$.
- **Immune** ($`Y^{a=0} = 0, Y^{a=1} = 0`$): $`U_0 = 0`$ and $`U_1 = 0`$ and $`U_2 = 0`$.
- **Asymmetry**: a particular combination of component causes corresponds to one and only one counterfactual type, but a particular response type may correspond to several combinations (e.g., the doomed type has many sufficient-cause realisations).
- **Exchangeability in SCC terms**: $`Y^a \perp\!\!\!\perp A`$ holds iff the proportions of (doomed + hurt) and of (doomed + helped) are equal in the treated $`A=1`$ and the untreated $`A=0`$ — equivalently, $`\Pr[U_0 = 1 \text{ or } U_1 = 1 \mid A = 1] = \Pr[U_0 = 1 \text{ or } U_1 = 1 \mid A = 0]`$ and $`\Pr[U_0 = 1 \text{ or } U_2 = 1 \mid A = 1] = \Pr[U_0 = 1 \text{ or } U_2 = 1 \mid A = 0]`$. References: Greenland and Brumback (2002), Flanders (2006), VanderWeele and Hernán (2006); generalisation to 2+ treatments by VanderWeele and Robins (2008).

**Fine Point 5.3 — Biologic interaction**: sufficient-cause interaction is commonly called **biologic interaction** in epidemiology (Rothman et al. 1980). The terminology might suggest a physical/biochemical mechanism, but this is not necessarily so — VanderWeele and Robins (2007a) provide the **two-deleterious-allele counterexample**: alleles $`A`$ and $`E`$ of a gene producing an essential protein; individuals with both mutations ($`A=1, E=1`$) lack the protein and die within a week of birth, while those with one or no mutation survive. There is a sufficient component cause of death including $`A=1`$ and $`E=1`$ — so there is synergism between $`A`$ and $`E`$ in the SCC sense — but the two alleles do not "physically act on each other" in any biological-mechanism sense. Lesson: SCC interaction does not imply physical interaction.

**Fine Point 5.4 — More on the attributable fraction**: the **attributable-fraction paradox** — excess fractions for individual treatments can sum to more than 100%. Example: excess fraction for $`A`$ = 75%; excess fraction for $`E`$ = 50%; sum = 125%. The paradox is resolved by SCC: an individual like Zeus, with background $`U_5 = 1`$ and joint treatment $`A = 1, E = 1`$, would not be a case under either single-treatment withdrawal ($`a = 0`$ or $`e = 0`$). Zeus is counted as a case prevented by intervention setting $`a = 0`$ AND as a case prevented by intervention setting $`e = 0`$ — **double-counted**. The joint-intervention attributable fraction cannot exceed 100%; the single-intervention attributable fractions can sum to more. **Phenylketonuria example**: genetic susceptibility plus dietary phenylalanine. Excess fraction for foods = 100% (all cases preventable by diet change); excess fraction for genes = 100% (all cases preventable if susceptibility genes are replaced). The mental retardation can be seen as either 100% genetic or 100% environmental. References: Rothman, Greenland, and Lash (2008).

**Technical Point 5.1 — Interaction on the additive and multiplicative scales**: the equality $`\Pr[Y^{a=1, e=1} = 1] - \Pr[Y^{a=0, e=1} = 1] = \Pr[Y^{a=1, e=0} = 1] - \Pr[Y^{a=0, e=0} = 1]`$ (i.e., no additive interaction) can be rewritten as $`\Pr[Y^{a=1, e=1} = 1] = \{\Pr[Y^{a=1, e=0} = 1] - \Pr[Y^{a=0, e=0} = 1]\} + \Pr[Y^{a=0, e=1} = 1]`$. Subtracting $`\Pr[Y^{a=0, e=0} = 1]`$ from both sides yields $`\Pr[Y^{a=1, e=1} = 1] - \Pr[Y^{a=0, e=0} = 1] = \{\Pr[Y^{a=1, e=0} = 1] - \Pr[Y^{a=0, e=0} = 1]\} + \{\Pr[Y^{a=0, e=1} = 1] - \Pr[Y^{a=0, e=0} = 1]\}`$ — i.e., the causal risk difference for joint $`(1, 1)`$ vs $`(0, 0)`$ is the sum of the causal RD of $`A`$ in the absence of $`E`$ and the causal RD of $`E`$ in the absence of $`A`$, hence the term **additive**. Superadditive ($`>`$) and subadditive ($`<`$). Multiplicative analogue defined by replacing risk differences with risk ratios.

**Technical Point 5.2 — Monotonicity of causal effects**:
- **Single-treatment monotonicity**: the causal effect of $`A`$ on $`Y`$ is monotonic if $`Y^{a=1} \ge Y^{a=0}`$ for every individual — i.e., no "helped" individuals (treatment cannot prevent the outcome for anyone). Then all counterfactual response types are monotonically nondecreasing in $`a`$.
- **Two-treatment monotonicity**: the causal effects of $`A`$ and $`E`$ on $`Y`$ are monotonic if every individual's $`Y^{a, e}`$ is monotonically nondecreasing in both $`a`$ and $`e`$. Equivalently, the four response types that have $`Y^{a, e} = 0`$ at higher $`a`$ or $`e`$ but $`Y = 1`$ at lower do not exist: no individuals with $`(Y^{a=1,e=1}=0, Y^{a=0,e=1}=1)`$, $`(Y^{a=1,e=1}=0, Y^{a=1,e=0}=1)`$, $`(Y^{a=1,e=0}=0, Y^{a=0,e=0}=1)`$, or $`(Y^{a=0,e=1}=0, Y^{a=0,e=0}=1)`$.
- **Use**: monotonicity is the assumption that licences the weaker sufficient condition for synergism in Fine Point 5.1.

**Technical Point 5.3 — Monotonicity of causal effects and sufficient causes**: when $`A`$ and $`E`$ have monotonic effects, some sufficient causes are guaranteed not to exist. Example: if cigarette smoking ($`A=1`$) never prevents heart disease, and physical inactivity ($`E=1`$) never prevents heart disease, then **no sufficient cause including either $`A=0`$ or $`E=0`$ can be present**. (If a sufficient cause including $`A=0`$ existed, then some individuals with the matching background factors would develop the outcome under $`A=0`$ but not under $`A=1`$ — a "helped" individual, contradicting monotonicity.) Figure 5.3 depicts the SCCs ruled out by monotonicity.

## Identification

Ch 5's identification machinery is **inherited and extended** from Chapters 2-3 (single-treatment exchangeability / positivity / consistency) and Chapter 4 (effect-modification identification under conditional exchangeability for $`A`$, no exchangeability needed for $`V`$). The new identification points specific to Ch 5:

1. **Joint exchangeability, positivity, and consistency for the combined $`(A, E)`$ treatment** (§5.2): identifying interaction requires all three identifying assumptions for **both** treatments — or equivalently, for the combined treatment $`AE`$ with four levels $`(00, 01, 10, 11)`$. Under this condition, standardisation or IP weighting estimates the four marginal counterfactual risks $`\Pr[Y^{a, e} = 1]`$, and the interaction inequality is checkable from those.

2. **Joint exchangeability under marginal randomisation of both treatments**: when $`A`$ and $`E`$ are jointly marginally randomised (factorial RCT), positivity and consistency hold automatically, and unconditional exchangeability of the four treatment combinations holds — interaction is identifiable directly from the observed four-cell joint risks.

3. **Joint conditional exchangeability under observational identification**: when neither treatment is randomised, $`(A, E)`$ jointly conditionally exchangeable given measured covariates $`L`$ — $`Y^{a, e} \perp\!\!\!\perp (A, E) \mid L`$ for all $`(a, e)`$ — suffices for identification via standardisation: $`\Pr[Y^{a, e} = 1] = \sum_l \Pr[Y = 1 \mid A = a, E = e, L = l] \Pr[L = l]`$; or via IP weighting with weights $`1 / f(A, E \mid L)`$.

4. **Asymmetric identification — exchangeability for $`A`$ but not for $`E`$** (§5.2 closing): when exchangeability for $`A`$ holds but not for $`E`$ (e.g., $`A`$ is randomised but $`E`$ is a baseline non-intervened characteristic, or only $`A`$'s confounders are measured), the effect of $`A`$ in strata of $`E`$ can be identified — yielding effect modification by $`E`$ — but the joint counterfactuals $`\Pr[Y^{a, e} = 1]`$ cannot generally be identified, so **interaction with $`E`$** cannot generally be assessed. The Chapter 4 surrogate-effect-modifier scenario is the canonical example.

5. **Distinction between interaction and effect modification at the identification level** (key §5.2 contribution): interaction and effect modification coincide when $`E`$ is randomly assigned (because the conditional risk $`\Pr[Y^a = 1 \mid E = e]`$ then equals the marginal joint risk $`\Pr[Y^{a, e} = 1]`$). When $`E`$ is not randomised, the two diverge: effect modification by $`E`$ is identifiable under exchangeability for $`A`$ alone; interaction requires the stronger exchangeability for both.

6. **Sufficient cause interaction identification without mechanistic knowledge** (§5.5 + Fine Point 5.1): synergism can be empirically identified via the unconditional sufficient condition $`\Pr[Y^{a=1, e=1} = 1] > \Pr[Y^{a=0, e=1} = 1] + \Pr[Y^{a=1, e=0} = 1]`$, or under monotonicity (Technical Point 5.2) via the weaker condition $`\Pr[Y^{a=1, e=1} = 1] - \Pr[Y^{a=0, e=1} = 1] > \Pr[Y^{a=1, e=0} = 1] - \Pr[Y^{a=0, e=0} = 1]`$. Both conditions are sufficient but not necessary — they may not hold even when synergism is present.

7. **Joint identification under different timing** (§5.2 closing): the sufficient identification condition for interaction (exchangeability, positivity, consistency for joint $`(A, E)`$ with four levels) is **not necessary** when $`A`$ and $`E`$ occur at different times. Part III's g-methods provide alternative identifying strategies for time-varying treatments under sequential exchangeability — punted to Part III.

8. **Determinism / dichotomy as scope conditions on §5.3–§5.5**: the response-types enumeration (§5.3) and SCC machinery (§5.4–§5.5) presume deterministic counterfactuals and dichotomous treatments + outcomes. Identification under stochastic or continuous extensions is deferred — VanderWeele (2010b) for 3-level treatments; VanderWeele and Robins (2012) for stochastic counterfactuals + stochastic sufficient causes.

Punted to subsequent chapters / Part III: causal-graph treatment of interaction (Chapter 6 §6.6); time-varying interaction (Part III); high-dimensional sufficient cause analysis (deferred indefinitely; "we may rarely have the large amount of data needed", §5.6 closing).

## Results

A textbook chapter has no original empirical results; the chapter uses the running heart-transplant + vitamins example, two tables (Table 5.1 single-treatment response types, Table 5.2 two-treatment response types — the 16-row enumeration), three figures (Figure 5.1 — three sufficient causes for one treatment; Figure 5.2 — nine sufficient causes for two treatments; Figure 5.3 — SCCs ruled out by monotonicity of effects of $`A`$ and $`E`$), four Fine Points, and three Technical Points to motivate concepts. Verbatim numbers below.

**§5.1 worked example — additive interaction**:
- Causal RD for transplant $`A`$ when everyone receives vitamins ($`e = 1`$): $`\Pr[Y^{a=1, e=1} = 1] - \Pr[Y^{a=0, e=1} = 1] = 0.1`$.
- Causal RD for transplant $`A`$ when nobody receives vitamins ($`e = 0`$): $`\Pr[Y^{a=1, e=0} = 1] - \Pr[Y^{a=0, e=0} = 1] = 0.2`$.
- $`0.1 \ne 0.2`$ → additive interaction between $`A`$ and $`E`$ in the population (specifically, subadditive — the RD of $`A`$ when $`E=1`$ is **less** than the RD when $`E=0`$).
- By algebra (Technical Point 5.1 → §5.1 body): this inequality is equivalent to the causal RD for vitamins $`E`$ when everyone receives transplant differing from the causal RD for vitamins $`E`$ when nobody receives transplant — confirming the equal-status property.

**Table 5.1 — single-treatment response types** (reproduced from Table 1.1 / Table 4.1; canonical Zeus-family ordering):
- Doomed: $`Y^{a=0} = 1, Y^{a=1} = 1`$. (Artemis, Athena, Persephone, Ares — Chapter 1 Table 1.1 assignment.)
- Immune: $`Y^{a=0} = 0, Y^{a=1} = 0`$. (Demeter, Hestia, Hera, Hades.)
- Helped: $`Y^{a=0} = 1, Y^{a=1} = 0`$. (Hebe, Kronos, Poseidon, Apollo, Hermes, Dyonisus.)
- Hurt: $`Y^{a=0} = 0, Y^{a=1} = 1`$. (Rheia, Leto, Aphrodite, Zeus, Hephaestus, Polyphemus.)

**Table 5.2 — two-treatment response types** (16 rows, $`Y^{a, e}`$ values for $`(a, e) \in \{(1,1), (0,1), (1,0), (0,0)\}`$):

| Type | $`Y^{a=1, e=1}`$ | $`Y^{a=0, e=1}`$ | $`Y^{a=1, e=0}`$ | $`Y^{a=0, e=0}`$ |
|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 |
| 2 | 1 | 1 | 1 | 0 |
| 3 | 1 | 1 | 0 | 1 |
| 4 | 1 | 1 | 0 | 0 |
| 5 | 1 | 0 | 1 | 1 |
| 6 | 1 | 0 | 1 | 0 |
| 7 | 1 | 0 | 0 | 1 |
| 8 | 1 | 0 | 0 | 0 |
| 9 | 0 | 1 | 1 | 1 |
| 10 | 0 | 1 | 1 | 0 |
| 11 | 0 | 1 | 0 | 1 |
| 12 | 0 | 1 | 0 | 0 |
| 13 | 0 | 0 | 1 | 1 |
| 14 | 0 | 0 | 1 | 0 |
| 15 | 0 | 0 | 0 | 1 |
| 16 | 0 | 0 | 0 | 0 |

- **Six no-interaction types**: 1, 4, 6, 11, 13, 16. If every individual is one of these, no additive interaction between $`A`$ and $`E`$.
- **Greenland-Poole three recoding-invariant equivalence classes**:
  - Class I (one of four combinations): types 8, 12, 14, 15.
  - Class II (two of four; opposite per-treatment effects): types 7, 10.
  - Class III (three of four): types 2, 3, 5, 9.

**Figure 5.1 — three sufficient causes for one treatment $`A`$** (causal-pie depictions):
- Cause 1: $`A = 1`$ + $`U_1 = 1`$ → outcome.
- Cause 2: $`A = 0`$ + $`U_2 = 1`$ → outcome.
- Cause 3: $`U_0 = 1`$ → outcome (treatment-irrelevant).

**Figure 5.2 — nine sufficient causes for two treatments $`A, E`$** (causal-pies):
- Four single-treatment causes: $`A=1+U_1`$; $`A=0+U_2`$; $`E=1+U_3`$; $`E=0+U_4`$ (using textbook indexing $`U_1, \ldots, U_8`$); plus the $`U_0`$-only treatment-irrelevant cause.
- Four joint-treatment causes: $`A=1 \wedge E=1`$; $`A=1 \wedge E=0`$; $`A=0 \wedge E=1`$; $`A=0 \wedge E=0`$ — each with its associated background-factor index.

**Figure 5.3 — SCCs ruled out under monotonicity of both $`A`$ and $`E`$**: when $`A`$ and $`E`$ have monotonic (nondecreasing) effects, sufficient causes including $`A = 0`$ or $`E = 0`$ are crossed out (cannot exist). Specifically: the $`A=0+U_2`$ cause, the $`E=0+U_4`$ cause, and the three joint causes with at least one $`0`$ component ($`A=1 \wedge E=0`$, $`A=0 \wedge E=1`$, $`A=0 \wedge E=0`$) are eliminated.

**Fine Point 5.1 sufficient condition for types 7+8** (synergism without mechanistic knowledge):
- **Strong condition**: $`\Pr[Y^{a=1, e=1} = 1] - (\Pr[Y^{a=0, e=1} = 1] + \Pr[Y^{a=1, e=0} = 1]) > 0`$.
- **Weak condition under monotonicity**: $`\Pr[Y^{a=1, e=1} = 1] - \Pr[Y^{a=0, e=1} = 1] > \Pr[Y^{a=1, e=0} = 1] - \Pr[Y^{a=0, e=0} = 1]`$.

**Fine Point 5.2 single-treatment SCC ↔ response-type table**:
- Doomed: $`U_0 = 1`$ **or** ($`U_1 = 1`$ and $`U_2 = 1`$).
- Helped: $`U_0 = 0`$ and $`U_1 = 0`$ and $`U_2 = 1`$.
- Hurt: $`U_0 = 0`$ and $`U_1 = 1`$ and $`U_2 = 0`$.
- Immune: $`U_0 = 0`$ and $`U_1 = 0`$ and $`U_2 = 0`$.

**Fine Point 5.4 attributable-fraction paradox**:
- Excess fraction for $`A`$: 75% (per Fine Point 3.5 example).
- Excess fraction for $`E`$: 50% (hypothetical).
- Sum: 125% > 100%. Resolved via double-counting under joint-treatment SCC.
- Phenylketonuria: 100% genetic + 100% environmental (each single-treatment excess fraction is 100%).

## Figures

> **Caption provenance** — The source figures in *What If* carry only a bare label (e.g., "Figure 16.1"), with no descriptive caption. Where the italicized text under a figure below goes beyond that label, it is an **editorial description** composed from the diagram and the surrounding body text to aid understanding — not a verbatim source caption. The "Source:" line records where the figure is located in the book.

### Figure 5.1 panel — sufficient cause: A=1 with U_1 (page 8)
*[Figure omitted from the reader edition; see the original source.]* Figure 5.1 panel: A=1 with U_1
*Figure 5.1 (sufficient cause panel: A=1 with U_1). Source: Hernán & Robins (2020), What If Ch5 Interaction, p.68.*

### Figure 5.1 panel — sufficient cause: A=0 with U_2 (page 8)
*[Figure omitted from the reader edition; see the original source.]* Figure 5.1 panel: A=0 with U_2
*Figure 5.1 (sufficient cause panel: A=0 with U_2). Source: Hernán & Robins (2020), What If Ch5 Interaction, p.68.*

### Figure 5.1 panel — sufficient cause: U_0 (page 8)
*[Figure omitted from the reader edition; see the original source.]* Figure 5.1 panel: U_0
*Figure 5.1 (sufficient cause panel: U_0). Source: Hernán & Robins (2020), What If Ch5 Interaction, p.68.*

### Figure 5.2 (page 9)
*[Figure omitted from the reader edition; see the original source.]* Figure 5.2
*Figure 5.2. Source: Hernán & Robins (2020), What If Ch5 Interaction, p.69.*

### Figure 5.3 (page 13)
*[Figure omitted from the reader edition; see the original source.]* Figure 5.3
*Figure 5.3. Source: Hernán & Robins (2020), What If Ch5 Interaction, p.73.*

### Table 5.1 (page 4)
*[Figure omitted from the reader edition; see the original source.]* Table 5.1
*Table 5.1. Source: Hernán & Robins (2020), What If Ch5 Interaction, p.64.*

### Table 5.2 (page 5)
*[Figure omitted from the reader edition; see the original source.]* Table 5.2
*Table 5.2. Source: Hernán & Robins (2020), What If Ch5 Interaction, p.65.*

### Sufficient-component causes of response types — Fine Point 5.2 (page 10)
*[Figure omitted from the reader edition; see the original source.]* Sufficient-component causes of response types
*Un-numbered table in Fine Point 5.2 ("From counterfactuals to sufficient-component causes, and vice versa"), mapping the four response types (Doomed / Helped / Hurt / Immune) to their sufficient-component-cause representations in $`U_0, U_1, U_2`$. Source: Hernán & Robins (2020), What If Ch5 Interaction, p.70.*

## Limitations

Ch 5 is explicit about the limits of both frameworks it develops.

- **Counterfactual interaction is restricted to intervenable treatments** (§5.1, §5.2): the joint-counterfactual definition requires $`A`$ and $`E`$ to both be intervention-eligible. For surrogate modifiers $`V`$ (e.g., nationality as a marker for surgical quality, per §4.2) — variables we are not willing to make exchangeability / positivity / consistency assumptions about because they cannot be meaningfully intervened on — only effect modification by $`V`$, not interaction with $`V`$, can be assessed.
- **Joint exchangeability is more demanding than single-treatment exchangeability** (§5.2): identifying interaction observationally requires joint conditional exchangeability $`Y^{a, e} \perp\!\!\!\perp (A, E) \mid L`$ — strictly stronger than single-treatment $`Y^a \perp\!\!\!\perp A \mid L`$. Studies adequate for identifying the main effect of $`A`$ may be inadequate for identifying $`A \times E`$ interaction if $`E`$'s confounders are unmeasured.
- **Interaction without effect modification of $`A`$ by $`E`$ is logically possible but probably rare** (§5.2 sidebar) — requires dual effects of $`A`$ and exact cancellations (VanderWeele 2009b).
- **§5.3–§5.5 require deterministic counterfactuals and dichotomous treatments + outcomes** (§5.2 closing): the response-types enumeration and SCC machinery presume deterministic individual-level potential outcomes and binary $`A`$, $`E`$, $`Y`$. Stochastic counterfactuals and non-dichotomous treatments require extensions (VanderWeele 2010b, VanderWeele and Robins 2012).
- **SCC framework is outcome-coding-dependent** (§5.6): the SCCs identified for outcome $`Y = 1`$ are not the same as those for the recoded outcome $`1 - Y`$. The framework is asymmetric in a way the counterfactual framework is not.
- **SCC framework is dichotomous-bounded in classical form** (§5.6): "practically rules out the consideration of any continuous factors" and restricts the framework to a small number of dichotomous factors.
- **SCC framework requires large data for fine distinctions** (§5.6 closing): "we may rarely have the large amount of data needed to study the fine distinctions it makes." This is the principal practical limitation that motivates the chapter's verdict that the counterfactual framework is "the one most often employed."
- **Sufficient cause interaction conditions are sufficient but not necessary** (§5.5 + Fine Point 5.1): the inequality-based synergism conditions may not hold even when synergism is present — the framework can miss real synergism, especially when monotonicity does not hold.
- **Biologic-interaction terminology is misleading** (Fine Point 5.3): sufficient-cause interaction is commonly called "biologic interaction" but this need not imply any physical/biochemical mechanism — the two-allele protein-deficiency example exhibits synergism without physical interaction. Practitioners using the term should be careful.
- **Attributable fractions for single treatments can sum to >100%** (Fine Point 5.4): the single-treatment excess fractions are not additive across treatments under joint SCC — individuals like Zeus with $`U_5 = 1`$ are counted by both $`A`$-withdrawal and $`E`$-withdrawal interventions. "It makes little sense to talk about the fraction of disease attributable to $`A`$ and $`E`$ separately when both may be components of the same sufficient cause." The "100% genetic and 100% environmental" framing for phenylketonuria reflects this.
- **Time-varying joint treatments not addressed** (§5.2 closing): the joint-identifying-condition argument applies when $`A`$ and $`E`$ occur simultaneously; for $`A`$ and $`E`$ at different times, g-methods (Part III) replace standardisation / IP weighting in this chapter, and the joint-exchangeability requirement is weakened to sequential exchangeability.
- **Causal-graph representation of interaction is deferred to Chapter 6 §6.6**: the chapter explicitly notes that §6.6 develops the structural-causal-graph view of effect modification vs interaction.

## Connections

Companion vault pages already present:

- [src-hernan-2020-what-if-ch1-a-definition-of-causal-effect](src-hernan-2020-what-if-ch1-a-definition-of-causal-effect.md) — defines single-treatment counterfactuals $`Y^a`$ and the four response types (doomed/immune/helped/hurt) that Ch 5 §5.3 extends to the two-treatment 16-type enumeration. Ch 5 reuses Chapter 1's Table 1.1 Zeus assignments in §5.3 Table 5.1.
- [src-hernan-2020-what-if-ch2-randomized-experiments](src-hernan-2020-what-if-ch2-randomized-experiments.md) (extends) — Ch 2 defines marginal and conditional randomisation, exchangeability, positivity, consistency; Ch 5 extends these requirements to the joint treatment $`(A, E)`$ (factorial RCT for marginal joint randomisation; conditional joint exchangeability $`Y^{a, e} \perp\!\!\!\perp (A, E) \mid L`$ for observational identification). Ch 2's standardisation and IP weighting apparatus is reused with the four-level combined treatment $`AE`$.
- [src-hernan-2020-what-if-ch3-observational-studies](src-hernan-2020-what-if-ch3-observational-studies.md) (extends) — Ch 3's conditional exchangeability framework is generalised to joint conditional exchangeability in Ch 5 §5.2. Ch 3's distinction between identification assumptions and modelling assumptions remains: Ch 5 assumes correct identification of the four marginal joint risks and asks about their inter-relationships.
- [src-hernan-2020-what-if-ch4-effect-modification](src-hernan-2020-what-if-ch4-effect-modification.md) (extends) — Ch 4 defines effect modification using single-intervention counterfactuals $`Y^a`$ across levels of a non-intervened modifier $`V`$; Ch 5 defines interaction using joint counterfactuals $`Y^{a, e}`$ with both $`A`$ and $`E`$ intervened. The two coincide when $`E`$ is marginally randomised (§5.2); the surrogate-vs-causal-modifier distinction from §4.2 instantiates the asymmetric-exchangeability case where effect modification by $`V`$ exists without interaction with $`V`$ ("no action, no interaction"). Ch 4 Table 4.1's null marginal effect with sex-specific qualitative heterogeneity is the canonical effect-modification-without-interaction motivating example.
- [src-hernan-2020-what-if-ch11-why-model](src-hernan-2020-what-if-ch11-why-model.md) (extends) — Ch 11's parametric vs nonparametric apparatus + bias-variance trade-off frame becomes load-bearing when the four joint risks in §5.2 must be estimated from finite samples via standardisation / IP weighting. Ch 5 introduces the joint-identification machinery as nonparametric (saturated in $`(A, E, L)`$); Part II's chapters extend to parametric models with interaction terms.

Forward-references in prose (target pages not yet ingested):

- **Chapter 6 §6.6 (graphical representation of effect modifiers + interaction)**: [src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects](src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects.md) (forward) — causal-graph treatment of surrogate vs causal modifiers and of interaction. §5.6 closing explicitly invokes Chapter 6 for the equivalence claim "causal diagrams, decision theory — are essentially equivalent to the counterfactual framework."
- **Technical Point 6.2 (recursive substitution and consistency)**: [src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects](src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects.md) (forward) — §5.1 sidebar refers forward to Technical Point 6.2 for the formal treatment of $`Y^a = Y^{a, E}`$ as recursive substitution.
- **Part III (time-varying joint treatments)**: forward — §5.2 closes by noting that joint exchangeability is not necessary when treatments occur at different times; g-methods are developed in Part III.
- **Future `wiki/concepts/interaction.md`**: should anchor on §5.1's joint-counterfactual definition + the equal-status property + the §5.2 interaction-vs-effect-modification asymmetric-exchangeability distinction.
- **Future `wiki/concepts/sufficient-component-cause.md`**: should anchor on §5.4–§5.5 + Rothman (1976) + Greenland and Poole (1988) + Mackie's (1965) INUS condition.
- **Future `wiki/concepts/synergism.md`** (or `wiki/methods/sufficient-cause-synergism-test.md`): should anchor on §5.5 + Fine Point 5.1 + VanderWeele and Robins (2007a, 2008) + the Greenland-Rothman monotonic-effects sufficient condition.
- **Future `wiki/concepts/biologic-interaction.md`** (or merged into `interaction.md` with a §Biologic-interaction caveat): should anchor on Fine Point 5.3 + the VanderWeele-Robins (2007a) two-allele counterexample.
- **Future `wiki/concepts/monotonicity.md`**: should anchor on Technical Point 5.2 (single-treatment + two-treatment definitions) + Technical Point 5.3 (SCCs ruled out under monotonicity).
- **Future `wiki/concepts/compositional-epistasis.md`** (genetic-epidemiology slice): should anchor on Fine Point 5.1 + VanderWeele (2010a).
- **Future `wiki/concepts/joint-counterfactual.md`**: should anchor on §5.1 + the recursive-substitution sidebar + the joint-vs-marginal-counterfactual mapping $`Y^a = Y^{a, E}`$.
- **Future `wiki/concepts/attributable-fraction.md`**: should anchor on Fine Point 3.5 + Fine Point 5.4 + the phenylketonuria example.
- **Future `wiki/methods/factorial-rct.md`**: should anchor on the §5.1 marginally-jointly-randomised setup + the §5.2 "interaction and effect modification coincide" result for factorial designs.
- **Dictionary-expansion candidates** (for `_meta/ingest-pipeline/dictionary-proposals.md`):
  - **Interaction vs effect modification** — a STRONG candidate (the §5.1 / §5.2 distinction is the central conceptual contribution of Ch 5; the two terms are commonly conflated in the literature but the book reserves them carefully — interaction uses joint counterfactuals $`Y^{a, e}`$ with equal-status $`A`$ and $`E`$, effect modification uses single-intervention counterfactuals $`Y^a`$ across $`V`$ levels without intervention on $`V`$).
  - **Counterfactual interaction vs sufficient-cause interaction** — a STRONG candidate (§5.5 / §5.6 distinction; the same word "interaction" denotes two different concepts answering different questions — "what happens?" vs "how does it happen?").
  - **Synergism vs antagonism (SCC framework)** — a MODERATE candidate (§5.5 distinction; synergism = $`A=1`$ and $`E=1`$ co-present in a sufficient cause; antagonism = $`A=1`$ and $`E=0`$ co-present, equivalent to synergism with not-$`E`$).
  - **Biologic interaction vs sufficient-cause interaction vs physical interaction** — a MODERATE candidate (Fine Point 5.3 + the two-allele counterexample; "biologic interaction" is a synonym for sufficient-cause interaction but does not imply physical/biochemical interaction).
  - **Compositional epistasis vs gene-gene interaction** — a WEAK candidate (Fine Point 5.1 + VanderWeele 2010a; technical genetic-epidemiology term that may not warrant a top-level Disambiguation row but should be noted in any future epistasis page).
  - **Joint counterfactual $`Y^{a, e}`$ vs single-intervention counterfactual $`Y^a`$** — a STRONG candidate (§5.1 + the $`Y^a = Y^{a, E}`$ recursive-substitution sidebar; clarifies the relation between Ch 1's $`Y^a`$ and Ch 5's $`Y^{a, e}`$).
  - **Monotonic effects vs no-effect-heterogeneity** — a MODERATE candidate (Technical Point 5.2; monotonicity rules out "helped" individuals but allows hurt-vs-immune-vs-doomed; distinct from sharp null which rules out all heterogeneity).
  - **Attributable fraction sum >100% (single-treatment vs joint)** — a WEAK candidate (Fine Point 5.4; the paradox is resolved by SCC double-counting but may not warrant a top-level Disambiguation row).

## Common confusions

Related distinctions:

- **Disambig row 1 (Conditional exchangeability (Hernán-Robins) vs No unmeasured confounding (Rubin))** — Ch 5 §5.2 invokes joint conditional exchangeability $`Y^{a, e} \perp\!\!\!\perp (A, E) \mid L`$ as the observational identification assumption for interaction (or equivalently, conditional exchangeability for the combined four-level treatment $`AE`$). The Rubin-school equivalent "no unmeasured confounding given $`L`$" applies identically to the joint treatment $`(A, E)`$. Per CLAUDE.md Disambig row 1, these are operationally equivalent under potential outcomes — the joint extension preserves the equivalence.
- **Disambig row 2 (ATE vs ATT)** — Ch 5's primary estimand is the joint ATE expressed via the four marginal risks $`\Pr[Y^{a, e} = 1]`$. ATT-style estimands (effect in the treated under partial joint exchangeability — e.g., $`\Pr[Y^{a=0, e=0} = 1 \mid A=1, E=1]`$) are not developed in Ch 5 but the same partial-exchangeability machinery from Ch 4 Technical Point 4.1 generalises naturally. The chapter does not always use the ATE / CATE acronyms in body — readers must map "the causal effect of $`A`$ when $`E=1`$" to a CATE-by-$`E`$ slice, "the joint effect on the entire population" to ATE on the combined treatment scale, etc.

Chapter-internal terminology disambiguation (should seed future Disambiguation Dictionary rows):

- **Interaction (counterfactual definition) vs effect modification (§5.1 + §5.2)** — Interaction uses joint counterfactuals $`Y^{a, e}`$ with $`A`$ and $`E`$ as equal-status intervention targets and asks whether the effect of $`A`$ depends on the level of $`E`$ under joint intervention. Effect modification uses single-intervention counterfactuals $`Y^a`$ across levels of a non-intervened modifier $`V`$ and asks whether the effect of $`A`$ varies across $`V`$ strata. The two coincide when $`E`$ is marginally randomised; they diverge when exchangeability for $`E`$ is not assumed (e.g., when $`V`$ is a surrogate modifier per §4.2). Conflating the two leads to overclaiming when only modification is identified. **STRONG Dictionary candidate (anchors the central conceptual move of Ch 5).**
- **Counterfactual interaction (§5.1) vs sufficient-cause interaction (§5.5)** — Two different concepts sharing the word "interaction." Counterfactual interaction is a population-level contrast of joint counterfactual risks ($`\Pr[Y^{a, e}=1]`$ patterns); answers "what happens if we intervene jointly on $`A`$ and $`E`$?" Sufficient-cause interaction is the co-presence of $`A`$ and $`E`$ in a single sufficient cause — a mechanism-level statement; answers "how do $`A`$ and $`E`$ co-produce the outcome in some individuals?" The two are related but distinct: counterfactual interaction does not imply sufficient-cause interaction (the four marginal risks may pattern non-additively without any individual whose outcome requires both $`A`$ and $`E`$ jointly); sufficient-cause interaction does not always produce counterfactual interaction (cancellations can hide it). Fine Point 5.1's empirical sufficient condition for synergism is the bridge between the two. **STRONG Dictionary candidate.**
- **Synergism vs antagonism (§5.5)** — Both are forms of sufficient-cause interaction. Synergism: $`A=1`$ and $`E=1`$ co-present in a sufficient cause (treatments work together to produce the outcome). Antagonism: $`A=1`$ and $`E=0`$ co-present, or $`A=0`$ and $`E=1`$ co-present (one treatment plus the absence of the other produces the outcome — equivalently, synergism between one treatment and the absence of the other). The book notes the two are equivalent up to recoding of the absent treatment.
- **Biologic interaction (Rothman et al. 1980 terminology) vs sufficient-cause interaction (§5.5) vs physical/biochemical interaction** — "Biologic interaction" in epidemiologic usage is a synonym for sufficient-cause interaction; it does NOT necessarily imply that the two treatments physically/biochemically act on each other. Fine Point 5.3's two-deleterious-allele example exhibits synergism in the SCC sense without any physical interaction between the two alleles — they both produce the outcome by failing to produce an essential protein. Conflating "biologic interaction" with physical mechanism leads to overinterpretation in biomedical applications. **MODERATE Dictionary candidate.**
- **Joint counterfactual $`Y^{a, e}`$ vs single-intervention counterfactual $`Y^a`$ vs observed $`Y`$ (§5.1 sidebar)** — Three levels: $`Y`$ = observed outcome under the actually-realised joint treatment $`(A, E)`$; $`Y^a`$ = counterfactual under intervention on $`A`$ alone, allowing $`E`$ to take its naturally-occurring (post-$`A`$) value; $`Y^{a, e}`$ = counterfactual under joint intervention setting both $`A`$ and $`E`$. The relation $`Y^a = Y^{a, E}`$ where $`E`$ is the random variable's actual value (recursive substitution) generalises consistency $`Y = Y^A = Y^{A, E}`$. Confusing $`Y^a`$ with $`Y^{a, e}`$ obscures the equal-status property of interaction.
- **Effect modification by $`E`$ vs interaction between $`A`$ and $`E`$ when exchangeability for $`A`$ alone (§5.2 closing)** — When only $`A`$'s exchangeability is assumed (e.g., $`A`$ randomised, $`E`$ baseline non-intervened), the effect of $`A`$ in strata of $`E`$ is identifiable → effect modification by $`E`$ can be assessed. But the joint counterfactuals $`\Pr[Y^{a, e}=1]`$ are not identifiable (would require exchangeability for $`E`$) → interaction with $`E`$ cannot be assessed. The Ch 4 surrogate-modifier scenario (nationality $`V`$) is the canonical case: effect modification by nationality without interaction between transplant and nationality.
- **Sharp causal null (single treatment) vs sharp causal null (joint treatment) (§5.3)** — Single-treatment sharp null: no individual has $`Y^{a=1} \ne Y^{a=0}`$. Joint sharp null: no individual has any two of the four $`Y^{a, e}`$ values differing — equivalently, only types 1 (all 1) and 16 (all 0) in Table 5.2. The joint sharp null is strictly stronger than the single-treatment sharp null for each treatment.
- **Monotonicity (Technical Point 5.2) vs no effect modification (Ch 4) vs sharp null (Ch 1)** — Three different no-heterogeneity-style conditions. Monotonicity: no "helped" individuals (treatment cannot prevent the outcome for any individual) — allows hurt + doomed + immune. No effect modification on a scale: the effect of $`A`$ is the same across all levels of $`V`$ on that scale. Sharp null: the effect of $`A`$ is zero for every individual. Conflating these confuses several distinct identifying assumptions. **MODERATE Dictionary candidate.**
- **Standardisation / IP weighting for joint treatment (§5.2) vs single treatment (Ch 2)** — Methodologically the same operation: $`\sum_l \Pr[Y=1 \mid A=a, E=e, L=l] \Pr[L=l]`$ replaces $`\sum_l \Pr[Y=1 \mid A=a, L=l] \Pr[L=l]`$; IP weights become $`1/f(A, E \mid L)`$ instead of $`1/f(A \mid L)`$. The "view $`AE`$ as a single four-level treatment" reframing makes this equivalence explicit. Conflating "two-treatment" with "two-step" identification (the sequential exchangeability used in Part III for time-varying treatments) is a different error — the Ch 5 framework treats $`A`$ and $`E`$ as occurring at the same time.
- **Attributable fraction for $`A`$ alone vs joint attributable fraction (Fine Point 5.4)** — Single-treatment attributable fractions can exceed 100% in sum across treatments because individuals whose outcome would be prevented by withdrawing either treatment alone are double-counted; the joint attributable fraction (prevention under joint withdrawal) is bounded by 100%. Treating "attributable to genes 100% + attributable to environment 100%" as contradictory misses the SCC-double-counting mechanism (phenylketonuria example).
- **Mackie's INUS condition (§5.6) vs sufficient cause (§5.4)** — Mackie's (1965) **I**nsufficient but **N**ecessary part of a condition which is itself **U**nnecessary but exclusively **S**ufficient for $`Y`$ — formalises the philosophical sense of "cause" implicit in everyday speech. A component of a sufficient cause (e.g., $`A=1`$ within the $`A=1 \wedge U_1=1`$ pie) is an INUS condition for $`Y`$: insufficient alone (needs $`U_1`$), necessary within this sufficient cause, the sufficient cause is unnecessary (other pies can produce $`Y`$), but exclusively sufficient (the pie itself produces $`Y`$). The SCC framework operationalises Mackie's INUS for empirical work; Mackie did not develop the empirical apparatus.

## Quotes

> "There is interaction between two treatments $`A`$ and $`E`$ if the causal effect of $`A`$ on $`Y`$ after a joint intervention that set $`E`$ to 1 differs from the causal effect of $`A`$ on $`Y`$ after a joint intervention that set $`E`$ to 0." (§5.1, p. 61 / pdf 70)

> "$`Y^a`$ corresponding to an intervention on $`A`$ alone is the joint counterfactual $`Y^{a, e}`$ if the observed $`E`$ takes the value $`e`$, i.e., $`Y^a = Y^{a, E}`$. In fact, consistency is a special case of this recursive substitution. Specifically, the observed $`Y = Y^A = Y^{A, E}`$, which is our definition of consistency." (§5.1 sidebar, p. 61 / pdf 70)

> "Treatments $`A`$ and $`E`$ have equal status in the definition of interaction." (§5.1, p. 62 / pdf 71)

> "When treatment $`E`$ is randomly assigned, then the concepts of interaction and effect modification coincide. The methods described in Chapter 4 to identify modification of the effect of $`A`$ by $`V`$ can now be applied to identify interaction of $`A`$ and $`E`$ by simply replacing the effect modifier $`V`$ by the treatment $`E`$." (§5.2, p. 63 / pdf 72)

> "Rather than viewing $`A`$ and $`E`$ as two distinct treatments with two possible levels (1 or 0) each, one can view $`AE`$ as a combined treatment with four possible levels (11, 01, 10, 00). Under this conceptualization, the identification of interaction between two treatments is not different from the identification of the causal effect of one treatment that we have discussed in previous chapters." (§5.2, p. 63 / pdf 72)

> "$`V`$ is a modifier of the effect of $`A`$ on $`Y`$ because $`V`$ is correlated with (e.g., it is a proxy for) an unidentified variable that actually has an effect on $`Y`$ and interacts with $`A`$. Thus there can be modification of the effect of $`A`$ by another variable without interaction between $`A`$ and that variable." (§5.2, p. 64 / pdf 73)

> "A sufficient condition for identifying interaction between two treatments $`A`$ and $`E`$ is that exchangeability, positivity, and consistency are all satisfied for the joint treatment $`(A, E)`$ with the four possible values (0,0), (0,1), (1,0), and (1,1)." (§5.2, p. 64 / pdf 73)

> "The presence of additive interaction between $`A`$ and $`E`$ implies that, for some individuals in the population, the value of their two counterfactual outcomes under $`A=a`$ cannot be determined without knowledge of the value of $`E`$, and vice versa." (§5.3, p. 65 / pdf 74)

> "A sufficient cause interaction between $`A`$ and $`E`$ exists in the population if $`A`$ and $`E`$ occur together in a sufficient cause." (§5.5, p. 69 / pdf 78)

> "There is synergism between treatment $`A`$ and treatment $`E`$ when $`A=1`$ and $`E=1`$ are present in the same sufficient cause, and antagonism between treatment $`A`$ and treatment $`E`$ when $`A=1`$ and $`E=0`$ (or $`A=0`$ and $`E=1`$) are present in the same sufficient cause." (§5.5, p. 70 / pdf 79)

> "The sufficient-component-cause model considers sets of actions, events, or states of nature which together inevitably bring about the outcome under consideration. The model gives an account of the causes of a particular effect. … The potential outcomes or counterfactual model focuses on one particular cause or intervention and gives an account of the various effects of that cause." (§5.6, p. 71 / pdf 80)

> "The counterfactual approach addresses the question 'what happens?' The sufficient-component-cause approach addresses the question 'how does it happen?' For the contents of this book—conditions and methods to estimate the average causal effects of hypothetical interventions—the counterfactual framework is the natural one. The sufficient-component-cause framework is helpful to think about the causal mechanisms at work in bringing about a particular outcome." (§5.6, p. 71 / pdf 80)

> "Though the sufficient-component-cause framework is useful from a pedagogic standpoint, its relevance to actual data analysis is yet to be determined. In its classical form, the sufficient-component-cause framework is deterministic, its conclusions depend on the coding of the outcome, and is by definition limited to dichotomous treatments and outcomes (or to variables that can be recoded as dichotomous variables)." (§5.6, p. 72 / pdf 81)

> "We would say that there is synergism between the alleles $`A`$ and $`E`$ because there exists a sufficient component cause of death that includes $`A=1`$ and $`E=1`$. That is, both alleles work together to produce the outcome. However, it might be argued that they do not physically act on each other and thus that they do not interact in any biological sense." (Fine Point 5.3 — biologic-interaction caveat, p. 71 / pdf 80)

> "The sufficient-component-cause framework shows that it makes little sense to talk about the fraction of disease attributable to $`A`$ and $`E`$ separately when both may be components of the same sufficient cause." (Fine Point 5.4, p. 72 / pdf 81)

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

## Open Questions

- **Operationalising the synergism-without-mechanism inequality in practice**: Fine Point 5.1's strong sufficient condition $`\Pr[Y^{a=1, e=1}=1] > \Pr[Y^{a=0, e=1}=1] + \Pr[Y^{a=1, e=0}=1]`$ requires identifying all four joint counterfactual risks. In a typical observational MR or TTE study, joint exchangeability for $`(A, E)`$ given $`L`$ is rarely defensible — what is the loss when only partial joint exchangeability holds? VanderWeele's later (post-2010) work on "interaction analysis under unmeasured confounding" should be cross-checked at Phase 1.
- **Hazard-ratio analogues for the joint-counterfactual framework**: §5.1–§5.2 develop interaction on the RD and RR scales for binary outcomes. The Cox-model hazard-ratio scale is non-collapsible (cf. Ch 4 Fine Point 4.3 OR-non-collapsibility; Hernán 2010 "the hazards of hazard ratios") and likely has analogous non-additivity / non-multiplicativity problems for interaction. Does Ch 17 (causal survival analysis) develop joint counterfactual machinery for time-to-event outcomes, or is this deferred to literature (Hernán 2010 etc.)?
- **The "interaction without effect modification" rarity claim**: §5.2 sidebar notes that interaction between $`A`$ and $`E`$ without modification of the effect of $`A`$ by $`E`$ is "probably rare" — requires dual effects of $`A`$ and exact cancellations (VanderWeele 2009b). How rare? Is there an empirical estimate of how often this happens in published causal-inference reanalyses, or is the claim purely a-priori (cancellations are measure-zero in continuous-parameter space)?
- **SCC and DAG equivalence**: §5.6 closing claims that "causal diagrams, decision theory — are essentially equivalent to the counterfactual framework, as described in the next chapter" — but the SCC framework is **not** claimed to be equivalent; rather, it answers a different question ("how does it happen?"). Is there a formal statement of where the SCC framework lives in the hierarchy of causal-inference frameworks? Pearl (2000) Causality §1.4 might address this, but I don't recall a clean statement.
- **VanderWeele's later (post-2017) interaction-analysis book**: VanderWeele's "Explanation in Causal Inference: Methods for Mediation and Interaction" (Oxford 2015) is the canonical successor to Ch 5's interaction framework. Cross-link target for `wiki/methods/sufficient-cause-synergism-test.md` once that page exists.
- **The "compositional epistasis" empirical-test discussion in Fine Point 5.1**: VanderWeele (2010a) reviews empirical tests for compositional epistasis (i.e., synergism in the SCC sense applied to genetic alleles). What is the current state of the art in 2026 — has the field largely abandoned this in favor of polygenic-risk-score interaction or gene-environment-interaction-on-the-additive-scale (Knol and VanderWeele 2012)? Cross-check at any GxE epistasis-related ingest.
- **Phenylketonuria and the framing of "100% attributable"**: Fine Point 5.4's phenylketonuria example argues that mental retardation is "100% genetic and 100% environmental" via the SCC double-counting framework. This is conceptually clarifying but is the framing widely adopted in genetic epidemiology / behavioral genetics, or does the field still treat heritability decompositions as additive sums summing to ≤100%? — note for any behavioral-genetics or heritability-decomposition ingest.
- **Robins-school marker density in Ch 5**: Like Ch 4, Ch 5 has comparatively few overt Robins-school markers in the §5.1–§5.3 counterfactual development (joint counterfactual $`Y^{a, e}`$ apparatus is common-ground potential-outcomes theory). The Robins-school markers concentrate in §5.4–§5.5 (Rothman / VanderWeele-Robins / Greenland-Brumback / Greenland-Robins lineage of SCC + synergism-identification work) and §5.6 (the framework-comparison verdict that the counterfactual framework "will likely continue to be the one most often employed" — a methodological-school-positioning statement). Re-visit the `paradigm: hybrid` tag at Phase 1 once the vault-wide convention is settled (Gate-deferral pattern from ch2 / ch3 / ch4 / ch11).
- **Time-varying joint treatments**: §5.2 closing punts time-varying interaction to Part III. The Ch 19 / Ch 20 / Ch 21 chapters in the queue will develop g-methods for time-varying treatments; the joint-counterfactual framework for **interaction** between two time-varying treatments (rather than between two simultaneous treatments) is presumably a strict generalisation that requires sequential rather than joint exchangeability. Cross-check at ch19–ch21 ingest.

<details>
<summary>Maintenance history</summary>

- 2026-06-09: Figure-fidelity fixes from the vault-wide confirming audit (AI-side figure QC) — added a caption-provenance disclosure note (source figures are bare-label; the italic descriptions are editorial, not verbatim source captions); corrected figure-caption attribution to credit co-author Robins (5 captions). Substantive layer unchanged → status `audit-passed` preserved. Verification ladder: L3.
- 2026-06-09 — [table-backfill]: Backfilled 3 Docling-detected-but-not-copied tables (Table 5.1 p.4, Table 5.2 p.5, and the un-numbered Fine Point 5.2 sufficient-component-causes table p.10) as PNG renders → `curated/`; added `## Figures` entries + `manifest.json` `figures[]` entries (Convention 11 v2.3 dropped-table-backfill case). Rendered from the Docling element bbox via PyMuPDF (BOTTOMLEFT→top-left clip); each cell cross-checked ≥2× (Docling grid + visual render + pdftotext) plus an independent Opus image-correspondence subagent check per table (which also confirmed the p.10 table is un-numbered, sitting inside Fine Point 5.2). Content augmentation — `status` stays `audit-passed`; `last_updated` → 2026-06-09. Verification ladder: L3.
- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 2 fixes applied: (1) CH5-D2-001 corrected 'Dionysus' → 'Dyonisus' to match source's idiosyncratic spelling in Table 5.1 helped-type list; (2) CH5-D6-001 corrected quote locator '§5.2, p. 63-64 / pdf 72-73' → '§5.2, p. 64 / pdf 73' as the quoted passage falls entirely on book page 64. status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-12 — Cross-model check-triage-fix gate (`/cross-verify`, v2.4 `audit-passed → ai-verified`; verifier codex(gpt-5.5)). Round 1 caught 2 genuine fidelity errors, both fixed: (1) `## Methods` Fine Point 5.2 line — compositional epistasis "(types 7 and 8 specifically)" → "(type 8 specifically)" to match source ("individuals of type 8, a form of interaction referred to as compositional epistasis", p.67); the synergism-sufficient-condition claim about types 7+8 elsewhere is a separate, correct statement and was left untouched. (2) `## Results` Figure 5.2 enumeration — "Six single-treatment causes" → "Four single-treatment causes" (4 single + the $`U_0`$ cause + 4 joint = the 9 sufficient causes the chapter and page both state). Round 2 (full re-run on the corrected page): both fixes confirmed; the Fine Point 5.2 mapping-table rows, flagged by the verifier off the `-layout`-displaced extract, were confirmed correct by blind visual PDF adjudication (Opus, ch5.pdf p.10) — page carries the canonical de-displaced form. 0 confirmed → converged → promoted ai-verified. Report: `_meta/audit-reports/2026-06-12-xmodel-hernan-2020-what-if-ch5-interaction.md`. Verification ladder: cross-model gate.
- 2026-06-21 — [hardening-sweep] (full-80 batch1, audit-only — status stays ai-verified): clean. 3 blind finders (visual / structural / ref-provenance) returned 0 candidates; main-agent ch7-lesson spot-check (multi-year-cite completeness + section cross-refs) found no fidelity error. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch1.md`.

</details>
