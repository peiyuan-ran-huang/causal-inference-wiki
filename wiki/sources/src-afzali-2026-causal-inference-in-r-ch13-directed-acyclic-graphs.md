---
title: "Causal Inference in R — Chapter 13: Directed acyclic graphs"
type: source
tags: [textbook-chapter, afzali, causal-inference-in-r, DAG, backdoor-criterion, collider, confounding, do-calculus, structural-causal-model, dagitty, ggdag, E-value, R, observational, simulation, code]
created: 2026-11-16
last_updated: 2026-11-16
status: draft
sources: [afzali2026causalinferenceinr]
citation_key: afzali2026causalinferenceinr
study_design: textbook-chapter
paradigm: Pearl
estimand: ATE
url: https://kamran-afzali.github.io/Bookdown_Causality/
source_commit: a17343fa22ca73210e2796a7d3d28a63033e5679
book_chapter: "13"
data_provenance: simulated
licence: unverified
drafted_by: claude(claude-opus-5-5)
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://kamran-afzali.github.io/Bookdown_Causality/)

# Causal Inference in R — Chapter 13: Directed acyclic graphs

## TL;DR

Chapter 13 of Kamran Afzali's *Causal Inference in R* presents directed acyclic graphs (DAGs) as a language for stating causal assumptions: structural equations, the causal Markov assumption, the do-operator, chains, forks and colliders, path blocking, the backdoor criterion and the adjustment formula (§Introduction (L9–29)). Its R code (six executable `{r}` chunks) declares a statin–mortality graph in `dagitty`, asks for adjustment sets, paths and implied independencies, simulates 5000 patients with `set.seed(456)`, compares four logistic models (naive, age-only, a hand-written minimal sufficient set and an over-adjusted set, in the code's labels) with the generating coefficient, computes an E-value and runs two independence tests (§Implementing DAG Analysis in Healthcare Research to §Testable Implications and DAG Validation (L31–306)). Every number in the chapter is a simulated illustration; the source holds no run outputs. Read against the chapter's own rules, the code's graph contains a directed cycle, its hand-written "minimal sufficient" set leaves a backdoor path open, and one of its two "implied" independencies contradicts an edge of its own graph (see Limitations).

## Background

The chapter is chapter 13 of the 14 chapters of a bookdown book whose R Markdown sources were copied byte-identical from the author's repository at the evidence version recorded in `source_commit` (backlog entry `queue_order: 8`; `docs/adr/0020-rmd-chapter-source-ingest-adaptation.md`). The book key's year, 2026, is the repository's last-push date, not a stated publication date (ADR 0020, decision b). This page cites the `.Rmd` file only; the rendered website is not the evidence version.

The motivating question (§Introduction (L5)) is whether a diabetes screening programme reduces cardiovascular complications or only attracts healthier patients (a framing example, not the simulation). The chapter's thesis is that DAGs do not discover causal relationships from data but "make our causal assumptions explicit, testable, and actionable" (L11), and that the same association can arise from different causal structures (L9).

The file has no reference list and cites no author or year (searched L1–330 for a "References" heading, "et al", four-digit years, "Pearl", "Robins", "Rubin" and "VanderWeele": no hit). The E-value is computed without attribution (L243–252).

**Paradigm note.** The chapter's apparatus is structural: structural equations $`V = f_V(Pa(V), U_V)`$ (L17), the causal Markov factorisation (L19), the do-operator (L21) and the backdoor criterion (L27). It uses no potential-outcome notation (searched for "potential outcome": no hit). `paradigm: Pearl` is assigned on that apparatus; the chapter itself names no paradigm or author (mantra gate run, clean).

**Estimand note.** The prose defines the causal effect as the interventional distribution $`P(Y | do(X = x))`$ (L21), identified by the adjustment formula (L27), which is the basis for `estimand: ATE`. The code, however, targets a conditional odds ratio: it compares adjusted logistic-regression odds ratios with `true_or <- exp(-0.6)`, the coefficient of a model that conditions on age, SES, exercise and severity (L136–137, L206). Because the chapter's prose estimand and its code's target differ, the label is hedged and `confidence_in_my_understanding` is set to `low` under the mantra rule (the estimand is a substance item).

## Methods

### The method as the chapter states it (prose, L13–29)

- **DAG** (L13): nodes are variables and directed edges are direct causal effects; "acyclic" prohibits "feedback loops where a variable causes itself through any sequence of causal pathways".
- **Structural causal model** (L17): $`V = f_V(Pa(V), U_V)`$, with $`Pa(V)`$ the parents and $`U_V`$ unobserved factors.
- **Causal Markov assumption** (L19): $`V \perp ND(V) | Pa(V)`$, giving the factorisation $`P(V_1, \ldots, V_n) = \prod_{i=1}^{n} P(V_i | Pa(V_i))`$.
- **Intervention** (L21): conditioning on $`X = x`$ differs from $`do(X = x)`$, which severs "all incoming causal arrows to $`X`$"; the effect is defined by $`P(Y | do(X = x))`$, not $`P(Y | X = x)`$. The chapter names this "the do-calculus" (L21).
- **Chains, forks, colliders** (L23–25): conditioning on a mediator blocks a chain; conditioning on a common cause blocks a fork; conditioning on a common effect "induces spurious association", which the chapter calls "collider bias or selection bias" (L25).
- **Path blocking and the backdoor criterion** (L27): a path is blocked if it contains a conditioned non-collider, or a collider that is not conditioned on and has no conditioned descendant. $`Z`$ satisfies the backdoor criterion if it blocks every path entering $`X`$ through an arrow into $`X`$ and "contains no descendants of $`X`$"; then $`P(Y | do(X = x)) = \sum_z P(Y | X = x, Z = z) P(Z = z)`$ (L27).
- **Worked prose example** (L29): medication $`X`$, events $`Y`$, severity $`S`$, age $`A`$, SES $`E`$, with arrows $`A \rightarrow S`$, $`A \rightarrow Y`$, $`E \rightarrow X`$, $`E \rightarrow Y`$, $`S \rightarrow X`$, $`X \rightarrow Y`$; the chapter suggests adjusting for age and SES and notes that severity could also mediate "if medication works by modifying disease progression", which none of the listed arrows encodes.

### The code, chunk by chunk

The chapter has six R code fences, all executable `{r}` chunks (L35, L108, L165, L217, L239, L278), none labelled. No package version is stated anywhere in the file, and no chunk installs packages. Nothing on this page was obtained by running the code (ADR 0020, decision a). The only seed is `set.seed(456)` in chunk 1 (L44); the simulated draws are in chunk 2, and every later chunk depends on `dag`, `data` and the fitted models.

**Chunk 1: the graph and its dagitty queries** (§Implementing DAG Analysis in Healthcare Research > chunk 1 (L35–102)). Loads `dagitty`, `ggdag`, `ggplot2`, `dplyr` and `broom` (L37–41) and sets `set.seed(456)` (L44).

- `dag <- dagitty('dag {` (L49) with seven nodes, `Statins` marked `exposure` and `Mortality` marked `outcome` (L55–56), and 14 edges (L58–71): `Age -> Severity`, `Age -> Mortality`, `Age -> Cholesterol`, `SES -> Exercise`, `SES -> Statins`, `SES -> Mortality`, `Exercise -> Cholesterol`, `Exercise -> Mortality`, `Cholesterol -> Severity`, `Cholesterol -> Statins`, `Severity -> Statins`, `Severity -> Mortality`, `Statins -> Mortality`, `Statins -> Cholesterol`.
- Read from the code: `Cholesterol -> Statins` (L67) and `Statins -> Cholesterol` (L71) together form a directed cycle, as does `Statins -> Cholesterol -> Severity -> Statins` (L71, L66, L68); a graph with a cycle is not acyclic in the chapter's own sense (L13). The graph also has no direct `Age -> Statins` edge.
- `ggdag(dag)` with `theme_dag()` (L75–78); `adjustmentSets(dag, exposure = "Statins", outcome = "Mortality")` printed set by set (L84–88); `paths(dag, from = "Statins", to = "Mortality")` (L91–93); the first up to five of `impliedConditionalIndependencies(dag)` (L96–101). The file holds none of these outputs, so what `dagitty` returns for this cyclic graph cannot be read from it.

**Chunk 2: simulated data** (§Implementing DAG Analysis in Healthcare Research > chunk 2 (L108–157)). `n <- 5000` (L110). The design values (simulated illustration, seed 456 from chunk 1):

- `age <- rnorm(n, mean = 65, sd = 10)`, truncated to 40–90 (L113–114); `ses <- rnorm(n, mean = 0, sd = 1)` (L116).
- `exercise <- rbinom(n, 1, plogis(-0.5 + 0.6 * ses))` (L119).
- `cholesterol <- 200 + 0.5 * age - 20 * exercise + rnorm(n, 0, 30)` (L122), before treatment.
- `severity <- plogis(-5 + 0.04 * age + 0.01 * cholesterol)` (L125), a probability used directly as a continuous variable, not a draw.
- `statin_prob <- plogis(-2 + 0.3 * ses + 0.01 * cholesterol + 2 * severity)` and `statins <- rbinom(n, 1, statin_prob)` (L128–129).
- `cholesterol_treated <- cholesterol - 40 * statins + rnorm(n, 0, 10)` (L132), commented "Cholesterol reduction from statins (feedback)" (L131).
- `mortality_prob <- plogis(-3 + 0.04 * age - 0.3 * ses - 0.4 * exercise +` `2 * severity - 0.6 * statins)` and `mortality <- rbinom(n, 1, mortality_prob)` (L136–138). The comment at L135 reads "True causal effect of statins: hazard ratio ~0.75 (25% reduction)"; the model is logistic, and chunk 3 takes the truth as `exp(-0.6)` (L206), which is about 0.55 (computed for this page), not 0.75.
- `data` keeps `cholesterol = cholesterol_treated` (L145), so the analysis data hold only post-treatment cholesterol.
- Read from the code: the simulation has two cholesterol variables, before and after treatment, where the graph has one `Cholesterol` node; that is where the graph's cycle comes from. Severity is computed from pre-treatment cholesterol before statins are drawn (L125–129), so in the simulation statins do not affect severity, and mortality does not depend on cholesterol at all (L136–137).
- Output (L151–156): sample size, statin users, overall mortality and mortality by statin use. No values in the source.

**Chunk 3: four models** (§Comparing Analytical Strategies > chunk 3 (L165–209)). Each is `glm(..., family = binomial())` with the odds ratio `exp(coef(...)["statins"])` and `exp(confint(...)["statins", ])`:

1. Naive: `mortality ~ statins` (L168), labelled "Confounded estimate".
2. Age only: `mortality ~ statins + age` (L177), "Partially controls confounding".
3. "Minimal Sufficient Adjustment": `mortality ~ statins + age + ses + severity` (L186), labelled "Valid causal estimate" (L193).
4. "Over-Adjusted Model (including post-treatment cholesterol)": `mortality ~ statins + age + ses + severity + cholesterol + exercise` (L196).

- `true_or <- exp(-0.6)` (L206), commented "The coefficient we used in data generation".
- L208 prints "Best estimate achieved by: Minimal Sufficient Adjustment" as a fixed string, with no comparison of the four estimates against `true_or`.
- The set in model 3 is written by hand; it is not taken from the `adjustmentSets()` result of chunk 1.
- Read against the chapter's backdoor criterion (L27): in both the graph and the simulation, the path `Statins <- Cholesterol <- Exercise -> Mortality` (graph edges L67, L64, L65; simulation L128, L122, L136) enters statins through an arrow and contains no variable of {age, SES, severity}, so model 3's set leaves it open; model 4 includes `exercise`. In the graph as written, severity is also a descendant of statins (`Statins -> Cholesterol -> Severity`), which the criterion excludes.

**Chunk 4: adjustment-set plot** (§Visualizing Causal Structures for Communication > chunk 4 (L217–231)). `tidy_dag <- dag %>%` `tidy_dagitty() %>%` `node_status()` (L218–220), not used afterwards; `ggdag_adjustment_set(dag, exposure = "Statins", outcome = "Mortality",` with `shadow = TRUE` (L223–224), subtitled "Green = must adjust, Red = exposure/outcome, Gray = not required" (L227).

**Chunk 5: E-value** (§Sensitivity Analysis and Unmeasured Confounding > chunk 5 (L239–270)).

- `observed_or <- minimal_or`; `observed_rr <- observed_or`, commented "Approximate conversion for rare outcomes" (L240–241); `e_value <- observed_rr + sqrt(observed_rr * (observed_rr - 1))` (L244).
- Read from the code: if the estimated odds ratio is below 1, as the design's `- 0.6 * statins` intends, `observed_rr * (observed_rr - 1)` is negative and its square root is not a real number; the chunk has no branch for that case. The file states nothing about how rare the simulated deaths are.
- For comparison it prints the exponentiated coefficients of `glm(statins ~ age + ses + severity, ...)` and of `glm(mortality ~ age + ses + severity, ...)` (L258–266), the latter without `statins`, and ends with the fixed text that a weaker unmeasured confounder leaves "our causal conclusion" robust (L268–269).

**Chunk 6: two independence tests** (§Testable Implications and DAG Validation > chunk 6 (L278–306)).

- Test 1, "Exercise ⊥ Age | SES": the p-value of `age` in `glm(exercise ~ age + ses, ...)` (L285–290), "PASS" if above 0.05.
- Test 2, "Mortality ⊥ SES | {Age, Severity, Statins, Exercise}": the p-value of `ses` in `glm(mortality ~ ses + age + severity + statins + exercise, ...)` (L293–299), "PASS" if above 0.05.
- Read from the code: the graph contains `SES -> Mortality` (L63) and the simulation contains `- 0.3 * ses` in the mortality expression (L136), so the graph does not imply Test 2's independence.

## Identification

The chapter's identification rule is the backdoor criterion with the adjustment formula (§Introduction (L27)), resting on the structural model and the causal Markov assumption (L17–19). In prose it adds that DAGs "cannot prove causal relationships from observational data alone" (§Practical Guidance for Healthcare Applications (L318)) and that "[n]o DAG includes all variables that truly exist in nature" (§Sensitivity Analysis and Unmeasured Confounding (L237)). The chapter does not name exchangeability, positivity, consistency or SUTVA in this file (searched L1–330 for "exchangeab", "positivity", "consistency" and "SUTVA": no hit).

In the simulation, statins depend on SES, pre-treatment cholesterol and severity (L128); pre-treatment cholesterol depends on age and exercise (L122). All of these are generated and observed except pre-treatment cholesterol, which the analysis data do not keep (L145).

## Results

The `.Rmd` holds no outputs, and no number on this page comes from running the code. What the chapter states about its simulation (simulated illustration, seed 456, n = 5000):

- **Crude reversal**: "statin users actually have higher observed mortality rates than non-users despite statins reducing mortality causally", because "sicker patients receive statins more frequently" (L159).
- **Model comparison** (L211): the naive analysis "suggests statins increase mortality"; age-only adjustment "remains confounded"; the minimal set "successfully recovers an unbiased estimate close to the true causal effect"; over-adjustment "introduces bias by conditioning on a mediator".
- **Conclusion** (L324): DAG analysis "identified the minimal set of variables requiring adjustment, and explained why over-adjustment creates new biases".

No printed estimate stands behind any of these. Read against the code (see Methods), the "minimal" set leaves the path through exercise open, and model 4's post-treatment cholesterol is on no directed path from statins to mortality in the simulation, though it is in the graph (through `Cholesterol -> Severity`). No clinical conclusion follows (ADR 0020, decision f).

## Figures

No figure is extracted: the source is an `.Rmd` file with no rendered outputs (ADR 0020, decision d; precedent: the prose-only `## Figures` of [src-li-2024-sta640-ch01-introduction](src-li-2024-sta640-ch01-introduction.md)). The chunks would produce:

- Chunk 1 (L35–102): a `ggdag` drawing of the seven-node graph titled "Causal Structure: Statin Treatment and Mortality", plus printed adjustment sets, paths and implied independencies.
- Chunks 2, 3, 5 and 6: console text only.
- Chunk 4 (L217–231): a `ggdag_adjustment_set` plot titled "Variables Required for Valid Causal Inference".

## Limitations

The chapter's own cautions, paraphrased:

- DAGs encode assumptions and cannot discover structure from data "without strong assumptions" (L11, L318).
- Unmeasured variables always exist; sensitivity analysis asks how strong one would have to be (L237, L272).
- Passing independence tests does not prove a DAG, "multiple DAGs can imply the same independence statements" (L308).
- Draw the DAG from clinical knowledge before seeing data, keep it focused, document assumptions, and compare plausible alternative DAGs (L312–316).

Recorded from the file itself (source-internal points, as printed):

- **The graph is cyclic.** `Cholesterol -> Statins` (L67) with `Statins -> Cholesterol` (L71), and `Statins -> Cholesterol -> Severity -> Statins`, contradict "acyclic" as the chapter defines it (L13); the comment at L131 calls the statin effect on cholesterol "feedback".
- **The "minimal sufficient" set is not sufficient by the chapter's own criterion.** `Statins <- Cholesterol <- Exercise -> Mortality` stays open given {age, SES, severity} in both the graph and the simulation; in the graph, severity is also a descendant of statins (L27's exclusion).
- **Test 2 contradicts the graph.** The tested independence of mortality and SES given age, severity, statins and exercise (L292–299) is ruled out by `SES -> Mortality` (L63) and by `- 0.3 * ses` (L136).
- **Truth stated two ways.** The comment says "hazard ratio ~0.75" (L135); the code's truth is the conditional odds ratio `exp(-0.6)` (L206), from a model that includes exercise, which models 2 and 3 do not.
- **Fixed verdicts.** "Valid causal estimate" (L193), "Best estimate achieved by: Minimal Sufficient Adjustment" (L208) and the robustness conclusion (L268–269) are printed as fixed text, whatever the estimates are.
- **E-value formula.** Applied to an odds ratio below 1 the expression at L244 takes the square root of a negative number; the chunk treats the odds ratio as a risk ratio "for rare outcomes" (L241) without checking rarity.
- **Over-adjustment label.** In the simulation, post-treatment cholesterol does not enter the mortality expression (L136–137), so it is not a mediator of the statin effect there, although the prose calls it one (L211).
- **Severity** is a probability from `plogis` used as a covariate (L125), not a measured or drawn disease state.
- **Packages.** `broom` is loaded (L41) but none of `tidy(`, `glance` or `augment` is called; `tidy_dag` is created and not used (L218–220). No package version is stated.
- **Real-data check** (decision f): a search of the file for `lalonde`, `nhefs`, `url(`, `download`, `read.`, `read_`, `load(`, `data(`, `fread` and `readRDS` found no hit; all data come from chunk 2's seeded draws.

## Connections

- [backdoor-path](../concepts/backdoor-path.md): the vault's backdoor-path page; this chapter's backdoor criterion (L27).
- [collider](../concepts/collider.md) and [collider-bias](../pitfalls/collider-bias.md): the chapter's collider structure and "collider bias or selection bias" (L25).
- [confounder-vs-mediator-vs-collider](../comparisons/confounder-vs-mediator-vs-collider.md): the chapter's chains, forks and colliders (L23–25) and its severity-as-confounder-and-mediator discussion (L29, L104).
- [selection-collider-bias-family](../syntheses/selection-collider-bias-family.md): the vault's synthesis on selection and collider bias, which the chapter treats as one name (L25).
- [src-afzali-2026-causal-inference-in-r-ch11-g-computation](src-afzali-2026-causal-inference-in-r-ch11-g-computation.md): chapter 11 of the same book, which says G-computation rests on "the potential outcomes framework and Pearl's do-calculus" (11-G_Estimation.Rmd L13); this chapter does not refer to it.

## Common confusions

- **Collider bias vs selection bias**: the chapter uses the two names for one phenomenon (L25). The vault keeps confounding and selection bias apart by mechanism (Disambiguation Dictionary, Confounding vs Selection bias) and treats collider bias via adjustment and via sample selection as one mechanism with two conditioning actions (Collider bias via covariate adjustment vs via sample selection); the chapter's restriction example (L25) is the selection route.
- **Over-adjustment for a mediator vs collider bias**: the chapter's model 4 is labelled over-adjustment for a mediator (L201, L211); the vault distinguishes the two as structurally opposite (Disambiguation Dictionary, Over-adjustment vs Collider bias). In this simulation the adjusted post-treatment cholesterol is a descendant of statins that is on no directed path from statins to mortality (L132, L136).
- **Confounder vs mediator**: severity is called both (L29, L104); in the simulation it is a confounder only, since it is computed before statins (L125–129), while in the graph it is also downstream of statins through cholesterol (L71, L66).
- **Conditioning vs intervening**: $`P(Y | X = x)`$ vs $`P(Y | do(X = x))`$ (L21).
- **Conditional odds ratio vs the interventional effect**: the code's truth `exp(-0.6)` (L206) is a coefficient of a model with four covariates, while the prose effect is $`P(Y | do(X = x))`$ (L21).
- **d-separation vs statistical independence**: the chapter tests graph-implied independencies with regression p-values and a 0.05 cut-off (L285–299); the vault separates the graphical and distributional notions (Disambiguation Dictionary, d-separation vs Statistical independence).

## Quotes

> "The power of DAGs lies not in their ability to discover causal relationships from data—no purely statistical method can do this reliably without strong assumptions—but in their capacity to make our causal assumptions explicit, testable, and actionable." (§Introduction (L11))

> "The 'acyclic' constraint prohibits feedback loops where a variable causes itself through any sequence of causal pathways, ensuring the graph represents a coherent temporal ordering of events." (§Introduction (L13); the source's double quotes around acyclic shown as single)

> "While passing all tests doesn't prove the DAG is correct (multiple DAGs can imply the same independence statements), failures definitively indicate misspecification requiring careful reconsideration of assumed causal relationships." (§Testable Implications and DAG Validation (L308))

> "Recognize that DAGs represent assumptions rather than discoveries." (§Practical Guidance for Healthcare Applications (L318))

Code excerpts (short, verbatim; chunk locators as above):

> `Cholesterol -> Statins` ... `Statins -> Cholesterol` (§Implementing DAG Analysis in Healthcare Research > chunk 1 (L67–71))

> `cholesterol_treated <- cholesterol - 40 * statins + rnorm(n, 0, 10)` (§Implementing DAG Analysis in Healthcare Research > chunk 2 (L132))

> `minimal_model <- glm(mortality ~ statins + age + ses + severity,` (§Comparing Analytical Strategies > chunk 3 (L186))

## Open Questions

- Was the graph meant to have separate pre- and post-treatment cholesterol nodes, as the simulation does (L122, L132)?
- What does `adjustmentSets()` return for this graph (L84)? The file holds no output.
- Should model 3 include exercise (or pre-treatment cholesterol) to block `Statins <- Cholesterol <- Exercise -> Mortality`?
- How should the E-value be computed for a protective odds ratio (L244)?
- Which package versions does the code assume? None is stated.

## Personal Notes


<!--
Tier 1 light review, ingest 2026-11-16, claude(claude-opus-5-5): 8 questions -> 8/8 pass, 0 flagged.
Q1 source-grounding: yes. Every claim cites a line of 13-DAG.Rmd; Connections cite existing vault pages by link.
Q2 out-of-source: yes. The cycle, the open backdoor path and the Test 2 contradiction are read from the chapter's own graph and data under the chapter's own backdoor rule (L27); the E-value point is arithmetic on the printed expression, stated conditionally; no dagitty behaviour is asserted.
Q3 term-drift: yes. Checked before commit against the Disambiguation Dictionary rows Confounding vs Selection bias, Over-adjustment vs Collider bias, Collider bias via adjustment vs via selection, d-separation vs Statistical independence, Mediator vs Confounder; the chapter's wording is kept and the distinguishing notes added in ## Common confusions.
Q4 common confusions: yes. Six entries.
Q5 quantitative fidelity: yes. Every design value and line number re-read against the .Rmd; the one computed number (exp(-0.6) about 0.55) is marked as computed for this page.
Q6 negation and qualification: yes. "cannot prove", "doesn't prove", "without strong assumptions" kept; negative assertions carry their search scope.
Q7 causal vs associational: yes. "effect" means the effect built into the simulation; no clinical conclusion is drawn.
Q8 cross-page conflict: yes (no conflict with a canonical page found).
-->
