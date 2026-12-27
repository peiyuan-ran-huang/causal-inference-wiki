---
title: "What If — Chapter 3: Observational studies"
type: source
tags: [textbook, hernan-robins, what-if, ch3, observational, exchangeability, positivity, consistency, identifiability, TTE]
created: 2026-05-12
last_updated: 2026-12-14
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-09
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-6)
cross_model_verified_on: 2026-12-14
sources: [hernan2020causalinferencewhat]
citation_key: hernan2020causalinferencewhat
study_design: textbook-chapter
paradigm: hybrid
estimand: ATE
url: https://miguelhernan.org/whatifbook
chapter_pages: "27-46"
chapter_pdf_pages: "36-55"
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-14 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://miguelhernan.org/whatifbook)

# What If — Chapter 3: Observational studies

## TL;DR

Chapter 3 lays out the three identifiability conditions — **exchangeability**, **positivity**, **consistency** — under which an observational study can be analyzed *as if* it were a conditionally randomized experiment, so that Ch 2's standardization and IP weighting can identify the average causal effect. Conditional exchangeability $`Y^a \perp\!\!\!\perp A | L`$ cannot be empirically verified and rests on expert knowledge; positivity $`\Pr[A=a|L=l] > 0`$ for all $`l`$ with $`\Pr[L=l] \neq 0`$ can in principle be checked from data; consistency $`Y = Y^A`$ requires both (a) sufficiently well-defined interventions $`a`$ and (b) a linkage between counterfactuals and observed data. The chapter closes by introducing the **target trial** framework — the hypothetical randomized experiment whose protocol the observational analysis attempts to emulate — which is later expanded in Ch 22.

## Background

Chapter 3 continues Chapters 1 and 2's program: Chapter 1 defined the counterfactual outcome $`Y^a`$ and the average causal effect (per the Ch 1 source page); Chapter 2 showed that randomization (marginal or conditional) yields exchangeability by design, and that standardization and IP weighting identify the causal effect under conditional exchangeability + positivity. Chapter 3 asks: when randomization is unavailable, under what conditions can observational data still identify causal effects? The chapter's strategy is to view the observational study as a (would-be) conditionally randomized experiment whose treatment-assignment probabilities are not decided by the investigators but depend only on measured covariates $`L`$. It introduces the three identifiability conditions, distinguishes those that can be empirically checked (positivity) from those that cannot (exchangeability, consistency-as-well-defined-intervention), and finishes by giving these conditions a unified procedural reading via the **target trial**. The 20-person Zeus heart-transplant vignette continues from Ch 2; Table 3.1 is the same data as Table 2.2 but reinterpreted as observational.

**Paradigm note (low confidence — see frontmatter)**: Like Ch 2, Ch 3 straddles paradigms. The chapter uses Hernán-Robins terminology (conditional exchangeability $`Y^a \perp\!\!\!\perp A | L`$, identifiability conditions, target trial) and cites Robins (1986) for the time-varying extension of the target trial concept. It also cites Rubin (1974, 1978) for extending Neyman's theory to observational studies, and Rosenbaum and Rubin (1983) for naming the combination of exchangeability and positivity **weak ignorability** (full exchangeability + positivity = **strong ignorability**) — these are sidebar attributions made by the chapter, not the chapter's own labels. The DNDE (deterministic no-direct-effect) interventions discussion (§3.4, §3.6, Technical Point 3.3) cites Pearl (2009), Schwartz et al. (2016), and Glymour and Spiegelman (2016) for the view that "the causal effect of A on Y" is well-defined in settings in which many experts would not recognize the existence of DNDE interventions (p.43, margin), noting these as alternative views; the chapter itself holds that quantitative causal inference for non-interventions requires DNDE interventions to exist (p.43). The `chapter-manifest.yaml` tagged this chapter `hybrid`; this page adopts the same tag. The five-question mantra hard gate (CLAUDE.md § Workflow) caps `confidence_in_my_understanding` at `low` because (a) the chapter cites Rubin, Rosenbaum-Rubin, Robins, Pearl, Holland, Stalnaker, Lewis, and Greenland in sidebars and Fine Points without declaring a primary paradigm, (b) the `hybrid` label is itself a judgment, (c) several conceptual moves (DNDE interventions, the well-defined-intervention component of consistency) are presented as Hernán-Robins-style elaborations of ideas attributed to other authors.

**Estimand note (low confidence)**: The chapter's primary worked estimand is again the **marginal causal risk ratio** $`\Pr[Y^{a=1}=1] / \Pr[Y^{a=0}=1]`$, identified via standardization or IP weighting under the three identifiability conditions. For a binary outcome this is the **ATE** on the risk-ratio scale. Fine Point 3.5 introduces the **attributable fraction** as a distinct effect measure (excess fraction = $`(\Pr[Y=1] - \Pr[Y^{a=0}=1])/\Pr[Y=1]`$; etiologic fraction is a different version of the attributable fraction that can only be computed in randomized experiments under strong assumptions). The frontmatter records ATE as the primary estimand; attributable-fraction estimands are discussed under §Methods and §Limitations.

## Methods

For a textbook chapter, this section captures the conceptual apparatus.

**Notation extended from Ch 1–2**:
- $`L`$ — measured pre-treatment covariate (same as Ch 2).
- $`U`$ — unmeasured covariate (e.g., the smoking example in §3.2); unmeasured variables cannot be used for standardization or IP weighting, so the causal effect cannot be identified when $`L`$ is insufficient to achieve conditional exchangeability.
- $`Y^A`$ — the counterfactual $`Y^a`$ evaluated at the individual's actual treatment value $`A`$; consistency states $`Y = Y^A`$.
- $`Y^{a_0, a_1, a_2, a_3}`$ — joint counterfactual under sequential intervention components (used in §3.4 to distinguish a precisely specified heart transplant from a "pragmatic" heart transplant).
- DNDE intervention $`X`$ — a deterministic no-direct-effect intervention that changes the value of $`A`$ to $`a`$ for every individual without affecting $`Y`$ except through $`A`$; introduced in §3.4 to make sense of causal effects for non-intervention variables (genotype, blood pressure, socioeconomic status).
- Recursive substitution (Technical Point 3.2) — one-step-ahead counterfactuals $`L, A^l, M^{l,a}, Y^{l,a,m}`$ used to build all other well-defined counterfactuals as functions of the one-step-ahead set; "[a]ll other factuals and well-defined counterfactuals can be built from (i.e., are functions of) the one step ahead counterfactuals via 'recursive substitution'".

**Three identifiability conditions (§3.1)** — an observational study can be conceptualized as a conditionally randomized experiment if:

1. The treatment values under comparison correspond to **well-defined interventions** (consistency, condition introduced in Ch 1 and developed here in §3.4–§3.5).
2. The conditional probability of receiving every treatment value, though not decided by the investigators, depends only on measured covariates $`L`$ (**exchangeability**, condition extended from Ch 2 in §3.2).
3. The probability of receiving every treatment value conditional on $`L`$ is greater than zero (**positivity**, condition formalized in §3.3 and Technical Point 3.1).

The chapter states that these conditions are "often heroic, which explains why causal inferences from observational studies are viewed with suspicion" (p.28). When the analogy with conditional randomization breaks down, the chapter points to instrumental variable methods (Ch 16) as a different identifiability route.

**Exchangeability in observational studies (§3.2)** — extends the conditional-exchangeability statement $`Y^a \perp\!\!\!\perp A | L`$ from Ch 2 to the observational setting. Critically, **conditional exchangeability cannot be empirically verified**: the chapter's sidebar (p.31) gives the operational reason — "To verify conditional exchangeability, one needs to confirm that $`\Pr[Y^a = 1|A = a, L = l] = \Pr[Y^a = 1|A \neq a, L = l]`$. But this is logically impossible because, for individuals who do not receive treatment $`a`$ ($`A \neq a`$) the value of $`Y^a`$ is unknown and so the right hand side cannot be empirically evaluated." The chapter uses an unmeasured-smoker example ($`U = 1`$ vs $`U = 0`$ within stratum $`L = 1`$) to show how conditional exchangeability can fail despite measurement of $`L`$: in the example, doctors prefer to transplant hearts into nonsmokers, and smoking is an important outcome predictor (p.30). The chapter states the general condition: conditional exchangeability given $`L`$ will not hold if there exist unmeasured independent predictors $`U`$ of the outcome such that the probability of receiving treatment $`A`$ depends on $`U`$ within strata of $`L`$ (p.31).

**Positivity (§3.3, Technical Point 3.1)** — formally $`\Pr[A = a | L = l] > 0`$ for all $`l`$ with $`\Pr[L = l] \neq 0`$ in the population of interest. Sometimes called the **experimental treatment assumption**. Two scope refinements: (a) positivity is needed only for $`l`$ values that occur in the population of interest (one need not require positivity in $`L = 0`$ if the analysis is restricted to $`L = 1`$); (b) positivity is needed only for $`L`$ variables required for exchangeability — "having blue eyes" is not an independent predictor of the outcome $`Y`$ conditional on $`L`$ and $`A`$, and was not even used to assign treatment, so positivity need not hold for it (p.32). Technical Point 3.1 explains the asymmetric behavior of standardization vs IP weighting under positivity failure: the standardized mean is **undefined** when $`\Pr[A = a | L = l] = 0`$ for some $`l`$ with $`\Pr[L = l] \neq 0`$; the IP weighted mean $`E[I(A=a)Y/f(A|L)]`$ is **always defined** (denominator $`f[A|L]`$ is never zero) but is a **biased estimate** of $`E[Y^a]`$ even under exchangeability when positivity fails. Under exchangeability the IPW expression equals $`E[Y^a | L \in Q(a)] \Pr[L \in Q(a)]`$, where $`Q(a) = \{l : \Pr(A=a|L=l) > 0\}`$. The IPW contrast under binary $`A`$ with positivity failure is "a contrast between two different groups" and has no causal interpretation.

**Consistency, part 1: well-defined interventions (§3.4)** — counterfactual $`Y^a`$ is well-defined when $`a`$ corresponds to a well-defined intervention. The chapter contrasts two heart-transplant experiments: a **precisely specified** experiment (specifying $`a_0 = 1`$ assignment + $`a_1, a_2, a_3`$ pre-operative, anesthesia, surgical-technique components) versus a **pragmatic** trial (specifying only $`a_0 = 1`$ and observing whatever unfolds — "the values of $`a_1, a_2, a_3`$ for each individual assigned to heart transplant are not specified in advance, but rather they will be the values that naturally occur in the healthcare system"). Both yield well-defined counterfactuals, but the corresponding causal effects $`\Pr[Y^{a=1}=1] - \Pr[Y^{a=0}=1]`$ generally differ, and the first may be less difficult to transport to other populations. **Perfect specification is not generally possible**; "sufficiently well-defined" is the operational standard, decided by expert agreement at a given time in history. Holland's (1986) slogan "no causation without manipulation" is cited; the chapter softens it by noting that sufficiently well-defined interventions need not be currently feasible (genetic-variant effects were considered well-defined before gene-editing technology existed).

**DNDE interventions for non-intervention variables (§3.4 end + §3.6 + Technical Point 3.3)** — for variables $`A`$ that do not correspond to interventions that someone actually implemented (genotype, blood pressure, socioeconomic status), the chapter proposes that $`Y^a`$ is well-defined if there exists some intervention $`X`$ — possibly yet to be discovered — that changes $`A`$ to $`a`$ without directly affecting $`Y`$ except through $`A`$. Formally: $`Y^a`$ and $`Y^{x,a}`$ are well-defined and equal. Experts may accept DNDE interventions for blood-pressure-on-stroke (various antihypertensive medications might qualify as $`X`$; diet and exercise do not because they have other pathways to stroke) but reject them for socioeconomic-status-on-myocardial-infarction. Technical Point 3.3 elaborates a sub-population restriction: for an individual-specific maximum dose $`D^r_{\text{max}}`$ of antihypertensive $`r`$, $`Y^a`$ may be well-defined only for $`a > A^*_{\text{min}} = \min_r A^{r,D^r_{\text{max}}}`$, and the conditional average causal effect $`E[Y^a - Y^{a'} | \min(a, a') > A^*_{\text{min}}]`$ is well-defined but not identifiable from observed data.

**Consistency, part 2: linkage to observed data (§3.5)** — the equality sign in $`Y^a = Y`$ for individuals with $`A = a`$. When the intervention was actually implemented (RCT or observational study where $`A`$ corresponds to a real-world implementation), the linkage is uncontroversial. When the well-defined intervention $`a`$ is precisely specified but the data only record an indicator $`B`$ of whether some-version-of-the-intervention was received, $`Y^{a=1}`$ for an individual with $`B = 1`$ is not necessarily equal to the observed $`Y`$. The chapter recommends using **different letters for the well-defined intervention $`a`$ and the observed variable $`B`$** when these may diverge — using the same letter is reserved for cases in which $`A = a`$ corresponds to the well-defined intervention $`a`$. "The problem of having a well-defined intervention $`a`$ but not having anyone in the population with $`A = a`$ can be viewed as an extreme form of non-positivity."

**Target trial framework (§3.6)** — the unifying procedural reading of the three identifiability conditions. The **target trial** is the hypothetical randomized experiment that an observational analysis can be viewed as an attempt to emulate (p.40). Key components of the trial's protocol (per Hernán & Robins 2016 and Hernán et al. 2025, attribution per chapter sidebar):

- **Eligibility criteria** — selected so all eligible individuals could in principle receive all treatments of interest (otherwise some individual causal effects would not be defined).
- **Interventions** (or, in general, treatment strategies)
- **Assignment** procedure
- **Outcomes**
- **Start and end of follow-up** (Parts I–II of the book restrict to a single time-zero per individual)
- **Causal contrasts**

The chapter notes PICO (Population, Intervention, Comparator, Outcome) as a related but less comprehensive acronym (Richardson et al. 1995, per sidebar). For non-intervention variables $`A`$, the target trial is a trial of the DNDE intervention $`X`$ rather than of $`A`$ directly; without belief in DNDE existence, no target trial can be specified and the causal effect is not well-defined. Fine Point 3.7 records caveats: scaling-up interventions (an intervention in which all $`n`$ individuals receive treatment concurrently) may require structural health-system changes that observational data cannot characterize.

**Attributable fraction (Fine Point 3.5)** — a distinct effect-measure family that compares the **observed** risk with the counterfactual risk under either treatment level. The **excess fraction** is $`(\Pr[Y = 1] - \Pr[Y^{a=0} = 1]) / \Pr[Y = 1]`$. The **etiologic fraction** — the proportion of cases mechanically caused by exposure — is generally different from the excess fraction (in the worked example, the excess fraction is a lower bound on the etiologic fraction) and can only be computed in randomized experiments under strong assumptions (Greenland and Robins 1988; Robins and Greenland 1989, per Fine Point 3.5). The worked ambrosia-vs-nectar example yields excess fraction 0.3/0.4 = 0.75.

**Crossover randomized experiments revisited (Fine Point 3.2)** — extends the Ch 2 Fine Point 2.1 discussion. With randomized assignment to treatment ORDER (rather than to treatment value), the assumption-(iii) (counterfactual under no treatment does not depend on time) can be relaxed; with each order assigned with probability 0.5, under (i) no carryover, (ii) time-invariant individual causal effect, and consistency, $`E[(Y_{i1} - Y_{i0}) A_{i1} + (Y_{i0} - Y_{i1}) A_{i0}]`$ identifies $`E[\alpha_i]`$. The chapter notes that "for the type of treatments and outcomes we study in this book, the assumption of no carryover effect is implausible".

## Identification

Chapter 3 formalizes the three identifying assumptions previewed in Chs 1–2:

1. **Exchangeability** — conditional $`Y^a \perp\!\!\!\perp A | L`$ for all $`a`$ (§3.2). **Cannot be empirically verified** (sidebar p.31, quoted under §Methods). Investigators rely on expert knowledge about which covariates $`L`$ to measure; "no matter how many variables are included in $`L`$, there is no way to test that the assumption is correct, which makes causal inference from observational data a risky task" (p.31).

2. **Positivity** — $`\Pr[A = a | L = l] > 0`$ for all $`l`$ with $`\Pr[L = l] \neq 0`$ in the population of interest (§3.3, Technical Point 3.1). **Can sometimes be empirically verified** (the chapter notes "positivity can sometimes be empirically verified (see Chapter 12)", p.32). Scope refinements: needed only for $`l`$ values present in the population of interest, and only for $`L`$ variables required for exchangeability.

3. **Consistency** — $`Y = Y^A`$ for all individuals with $`A = a`$, with two components:
   - (3a) **Sufficiently well-defined interventions** $`a`$ such that $`Y^a`$ is well-defined (§3.4). For non-intervention variables, this requires the existence of DNDE interventions $`X`$.
   - (3b) **Linkage** $`Y^a = Y`$ for individuals with $`A = a`$ (§3.5). Requires that $`A = a`$ corresponds to the well-defined intervention $`a`$ in the data; the extreme case of having a well-defined intervention $`a`$ but nobody in the population with $`A = a`$ "can be viewed as an extreme form of non-positivity" (p.39).

Fine Point 3.1 sharpens the formal definition: an average causal effect is **nonparametrically identifiable** under a set of assumptions when those assumptions imply the observed-data distribution is compatible with a single value of the effect measure; **nonidentifiable** when compatible with multiple values. For the Table 3.1 data, conditional exchangeability $`Y^a \perp\!\!\!\perp A | L`$ is the identifying assumption that pins the causal risk ratio at exactly 1.

Chapter 3 punts realistic deviations ("alternative scenarios" — including, per later chapters, loss to follow-up, non-adherence, etc.) to Chapters 8 and 9. The target trial framework (§3.6) is the procedural device that unifies the three conditions into a single specification.

## Results

A textbook chapter has no original empirical results in the methods-paper sense; the chapter re-uses Table 3.1 (= Table 2.2 from Ch 2) and a 20-person ambrosia/nectar vignette (Fine Point 3.5) to illustrate conceptual points. Verbatim numbers below.

**Table 3.1 (= Ch 2 Table 2.2, reinterpreted as observational, p.28)**:
- 20 individuals; 13 treated ($`A = 1`$), 7 untreated ($`A = 0`$).
- 12 individuals with $`L = 1`$ (critical condition), 8 with $`L = 0`$ (noncritical).
- Among $`L = 1`$: $`9/12`$ ($`\Pr[A=1|L=1] = 0.75`$) received treatment.
- Among $`L = 0`$: $`4/8`$ ($`\Pr[A=1|L=0] = 0.50`$) received treatment.
- Stratum-specific risks (same as Ch 2): $`\Pr[Y=1|L=0, A=1] = 1/4`$, $`\Pr[Y=1|L=0, A=0] = 1/4`$, $`\Pr[Y=1|L=1, A=1] = 2/3`$, $`\Pr[Y=1|L=1, A=0] = 2/3`$.
- Under conditional exchangeability $`Y^a \perp\!\!\!\perp A | L`$, the standardized causal risk ratio $`= 1`$ (no average causal effect) — same answer as Ch 2 under the conditional-randomization interpretation.
- Imbalance noted in §3.2: 69% treated were in critical condition ($`L = 1`$), versus 43% untreated — "imbalance in the distribution of an independent outcome predictor is not expected to occur in a marginally randomized experiment".

**Attributable-fraction ambrosia-vs-nectar example (Fine Point 3.5, p.40)**:
- 20 individuals; 10 received $`A = 1`$ (ambrosia), 10 received $`A = 0`$ (nectar).
- $`7`$ of $`10`$ in $`A = 1`$ became sick; $`1`$ of $`10`$ in $`A = 0`$ became sick → observed risk $`\Pr[Y = 1] = 8/20 = 0.4`$.
- Assumed exchangeability: causal risk ratio $`= 0.7/0.1 = 7`$; causal risk difference $`= 0.7 - 0.1 = 0.6`$.
- Counterfactual risk had all received $`a = 0`$: $`\Pr[Y^{a=0} = 1] = 0.1`$.
- Excess fraction $`= (0.4 - 0.1)/0.4 = 0.3/0.4 = 0.75`$ — "75% of the cases are attributable to treatment $`a = 1`$".
- Etiologic-fraction caveat: under the constructed counterfactual scenario where treatment produces 7 new cases but prevents 1 case, the excess fraction is strictly less than the etiologic fraction; excess is a lower bound.

**Recursive-substitution example (Technical Point 3.2)** — illustrates that joint counterfactuals like $`Y^{a_0=1, a_1, a_2, a_3}`$ in the first heart-transplant experiment vs $`Y^{a_0=1, A_1^{a_0=1}, A_2^{a_0=1}, A_3^{a_0=1}}`$ in the second (pragmatic) experiment can be expressed in terms of one-step-ahead counterfactuals; the second's outcome distribution can be more difficult to transport when the natural values of the components differ between populations, because $`A_i^{a_0=1}`$ values depend on the population's healthcare system.

## Figures

> The figures of this book are not shown in this public edition, out of respect for the copyright of its authors and publisher. The captions are kept, and the figures can be seen in [the book itself](https://miguelhernan.org/whatifbook).

### Figure 3.1 (page 7)
*Figure 3.1. Source: Hernán & Robins (2020), What If Ch3 Observational Studies, p.33.* (figure not shown)

### Table 3.1 (page 2)
*Table 3.1. Source: Hernán & Robins (2020), What If Ch3 Observational Studies, p.28.* (figure not shown)

## Limitations

The chapter is explicit about the limits of the framework it introduces.

- **Identifiability conditions are unverifiable in general (§3.1, §3.2)** — conditional exchangeability cannot be empirically checked (logically impossible per p.31 sidebar). Investigators must rely on expert knowledge; "[t]he validity of causal inferences requires that the investigators' expert knowledge is correct" (p.31).
- **Positivity is sometimes (not always) empirically verifiable (§3.3)** — verifiable for measured $`L`$ ("if Table 3.1 corresponded to data from an observational study, we would conclude that positivity holds for $`L`$ because there are people at all levels of treatment (i.e., $`A = 0`$ and $`A = 1`$) in every level of $`L`$ (i.e., $`L = 0`$ and $`L = 1`$)") (this page's gloss: a check on the observed strata need not establish positivity in the whole population of interest); Ch 12 takes up empirical positivity diagnostics.
- **DNDE existence is an assumption experts may dispute (§3.4, §3.6)** — for non-intervention variables, the existence of DNDE interventions $`X`$ may be debated (the p.43 margin cites Pearl 2009, Schwartz et al. 2016, Glymour and Spiegelman 2016 as authors who regard such effects as well-defined where many experts would not recognize DNDE interventions; the chapter notes these as alternative views without endorsing them). Without DNDE belief, "the counterfactual outcomes $`Y^a`$ are not well defined and the causal effect of $`A`$ is not well defined" (p.43).
- **Ideal-randomized-experiment scope retained (§3.1)** — like Ch 2, Ch 3 assumes full adherence and no loss to follow-up; Chapters 8 and 9 discuss realistic deviations.
- **Positivity failure under standardization vs IP weighting (Technical Point 3.1)** — IPW remains defined under positivity failure but is biased even under exchangeability; each IPW mean then reflects only the sub-population $`L \in Q(a)`$ (scaled by $`\Pr[L \in Q(a)]`$), and the contrast between treatment levels has no causal interpretation.
- **Crossover designs rest on an assumption implausible for the book's typical settings (Fine Point 3.2)** — a crossover experiment can be used to estimate average causal effects if there is no carryover effect, and for the type of treatments and outcomes the book studies that assumption is implausible.
- **Target trial scaling-up limit (Fine Point 3.7)** — observational data may be inadequate to characterize the effect of an intervention that requires system-level redesign (e.g., scaling up the heart-transplant supply); "Hernán et al. (2025) describe other examples in which the components of a target trial components [sic] cannot be directly mapped to observational data" (Fine Point 3.7).
- **Etiologic fraction non-identifiability (Fine Point 3.5)** — the etiologic fraction can only be computed in randomized experiments under strong assumptions and is generally distinct from the excess fraction.

## Connections

Companion vault pages already present:

- [src-hernan-2020-what-if-ch1-a-definition-of-causal-effect](src-hernan-2020-what-if-ch1-a-definition-of-causal-effect.md) — Ch 1 defines $`Y^a`$ and the causal effect $`\Pr[Y^{a=1}=1] - \Pr[Y^{a=0}=1]`$ (per the Ch 1 source page); Ch 3 imports the consistency machinery introduced there and develops both components in §3.4–§3.5.
- [src-hernan-2020-what-if-ch2-randomized-experiments](src-hernan-2020-what-if-ch2-randomized-experiments.md) (supersedes) — Ch 3 extends Ch 2's conditional-randomization framework to observational studies. Not supersession in the page-archival sense (Ch 2 remains canonical for randomized experiments); this `|supersedes` annotation is per `§Source template` typed-verb convention (v1.2 experimental) to signal **conceptual extension within a textbook series**. If a stricter reading of `supersedes` is required (verb is reserved for the page-archival `superseded_by` relation only), drop this verb and use plain `[[wiki/sources/src-hernan-2020-what-if-ch2-randomized-experiments]]` — flag for Phase 1 review.
- [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) (uses) — Ch 12 takes up empirical positivity diagnostics (p. 32's forward pointer) and, per the Ch 12 source page, continuous-treatment IPW.
- [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md) (uses) — Ch 13 develops the parametric g-formula version of the standardization machinery used here (per the Ch 13 source page).
- [src-hernan-2020-what-if-ch22-target-trial-emulation](src-hernan-2020-what-if-ch22-target-trial-emulation.md) — Ch 22 expands the target trial framework introduced in §3.6 (per the Ch 22 source page, Ch 22 lists six protocol components: eligibility criteria, start and end of follow-up, treatment strategies, outcomes of interest, causal contrast, and data analysis plan, p. 313).
- [src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data](src-hernan-2022-tte-target-trial-emulation-a-framework-for-causal-inference-from-observational-data.md) — per the TTE framework source page, the standalone TTE framework paper (Hernán et al. 2022) operationalizes the §3.6 framework, and this chapter and the framework paper share authorship and the same procedural target.
- [conditional-exchangeability-cross-paradigm](../syntheses/conditional-exchangeability-cross-paradigm.md) — vault synthesis page on conditional exchangeability; this chapter is one of its foundational sources for the Hernán-Robins formulation.

Forward-references in prose (target pages not yet ingested):

- **Identifiability conditions as a unit**: future `wiki/concepts/identifiability.md` should anchor on §3.1 + Fine Point 3.1 (formal nonparametric-identifiability definition).
- **Conditional exchangeability**: future `wiki/assumptions/conditional-exchangeability.md` (already aliased to "no unmeasured confounding" per CLAUDE.md § Disambiguation Dictionary row 1) should anchor on §3.2 + the p.31 sidebar's logical-impossibility argument for empirical verification.
- **Positivity**: future `wiki/assumptions/positivity.md` should anchor on §3.3's formal definition + Technical Point 3.1's standardization-vs-IPW divergence under positivity failure + Ch 12 (deferred) for empirical diagnostics.
- **Consistency**: future `wiki/assumptions/consistency.md` should anchor on §3.4 + §3.5's two-component decomposition (well-defined intervention + linkage) and Fine Point 3.3 (protocols open to interpretation as a way well-defined interventions can still admit multiple effects).
- **Target trial**: future `wiki/methods/target-trial.md` (or `wiki/concepts/target-trial.md`) should anchor on §3.6 + Hernán et al. (2025); link to Ch 22 + Hernán et al. (2022) framework paper.
- **Attributable fraction**: future `wiki/estimands/attributable-fraction.md` should anchor on Fine Point 3.5 (excess fraction) and distinguish from etiologic fraction (cite Greenland and Robins 1988; Robins and Greenland 1989).
- **DNDE interventions**: future `wiki/concepts/dnde-interventions.md` (or as a sub-section of `consistency.md`) should anchor on §3.4 end + §3.6 + Technical Point 3.3.
- **Ignorability terminology**: future row in CLAUDE.md § Disambiguation Dictionary or future `wiki/concepts/ignorability.md` should distinguish **weak ignorability** (exchangeability + positivity, Rosenbaum-Rubin 1983) from **strong ignorability** (full exchangeability + positivity); link to conditional-exchangeability cross-paradigm synthesis.

## Common confusions

Per CLAUDE.md § Disambiguation Dictionary cross-reference (Tier 1 Q4 mandatory):

- **Disambig row 1 (Conditional exchangeability (Hernán-Robins) vs No unmeasured confounding (Rubin))** — Ch 3 §3.2 develops the Hernán-Robins side, formalizing it as $`Y^a \perp\!\!\!\perp A | L`$ in the observational setting. The chapter's sidebar (p.28) explicitly bridges to the Rubin terminology by attributing "weak ignorability" (exchangeability + positivity) and "strong ignorability" (full exchangeability + positivity) to Rosenbaum and Rubin (1983). The vault aliases the two sides to the same canonical page (`wiki/assumptions/conditional-exchangeability.md` — future, see Connections).
- **Disambig row 7 (Confounding vs Selection bias)** — Ch 3 §3.2 introduces "independent outcome predictors" and forward-references Ch 7 ("In Chapter 7, we will refer to these type of outcome predictors as confounders"). Selection bias is not discussed in Ch 3; this chapter contributes the **confounding** half of the dichotomy.

Chapter-internal terminology disambiguation (should seed future Disambiguation Dictionary rows):

- **Identifiability vs identification vs identification assumption** — Fine Point 3.1 formalizes nonparametric identifiability (observed-data distribution compatible with a single effect-measure value). The chapter distinguishes the **data** from the **identifying assumption** (e.g., conditional exchangeability) needed to supplement the data. In this page's reading, confusing "the effect is identified" (a property of data + assumptions) with "the effect is identifiable in principle" (a property of the assumptions alone) is a frequent source of imprecision.
- **Three components of identifiability conditions** — §3.1's three numbered conditions are (1) well-defined interventions = consistency, (2) measured-covariate-only treatment probability = exchangeability, (3) non-zero treatment probability = positivity. The labels and the numbered conditions correspond one-to-one but the labels are introduced earlier (Ch 1 for consistency, Ch 2 for exchangeability and positivity); confusing the numbering of §3.1 with the order in which the conditions are taught loses the cross-reference structure.
- **Well-defined intervention vs perfectly specified intervention (§3.4)** — the chapter is explicit that perfect specification is generally impossible; "sufficiently well-defined" is the operational standard, decided by expert agreement at a given time. Treating well-defined as a binary property of the protocol — rather than as a sufficient-vagueness threshold judged by experts — misses the chapter's main move.
- **Two components of consistency (§3.4 vs §3.5)** — (a) well-defined counterfactuals via the specification of the superscript $`a`$, and (b) linkage of counterfactual outcomes to observed outcomes via $`Y = Y^A`$. Treating consistency as a single condition rather than a conjunction of these two components misses the chapter's pedagogical decomposition. The §3.5 case where the well-defined intervention $`a`$ is precisely specified but the data only record an imprecise indicator $`B`$ is the failure mode that motivates this decomposition.
- **DNDE intervention $`X`$ vs the non-intervention variable $`A`$ (§3.4 end, §3.6, Technical Point 3.3)** — the chapter argues that the causal effect of a non-intervention $`A`$ (genotype, blood pressure, SES) can be made well-defined by positing a DNDE intervention $`X`$ that changes $`A`$ to $`a`$ without affecting $`Y`$ except through $`A`$. The effect of $`X`$ on $`Y`$ is what is ultimately well-defined; the effect of $`A`$ is well-defined only as long as $`X`$ exists. Conflating $`A`$ and $`X`$ obscures the conditional nature of the well-definedness claim.
- **Excess fraction vs etiologic fraction (Fine Point 3.5)** — both are "attributable fractions" but answer different questions. Excess fraction counts the proportion of observed cases that would not have occurred under universal $`a = 0`$ (population-attributable, identifiable under exchangeability). Etiologic fraction counts the proportion of cases mechanically caused by exposure (individual-mechanism-attributable, generally non-identifiable). Excess is a lower bound on etiologic in the chapter's worked example.
- **Marginal vs population vs sub-population causal effects under positivity failure (Technical Point 3.1, Technical Point 3.3)** — under positivity failure with binary $`A`$, the IPW contrast compares two different sub-populations ($`Q(1)`$ vs $`Q(0)`$) and has no causal interpretation, rather than estimating the population $`E[Y^a - Y^{a'}]`$. The DNDE-with-individual-max-dose example in Technical Point 3.3 gives a parallel story: the conditional effect $`E[Y^a - Y^{a'} | \min(a, a') > A^*_{\text{min}}]`$ is well-defined but not identifiable from data. Conflating sub-population effects with population effects under non-positivity is a common source of overstated generalization.

## Quotes

> "Causal inference from observational data requires two elements: data and identifiability conditions." (p.28)

> "We will see that these conditions are often heroic, which explains why causal inferences from observational studies are viewed with suspicion." (p.28)

> "To verify conditional exchangeability, one needs to confirm that $`\Pr[Y^a = 1|A = a, L = l] = \Pr[Y^a = 1|A \neq a, L = l]`$. But this is logically impossible because, for individuals who do not receive treatment $`a`$ ($`A \neq a`$) the value of $`Y^a`$ is unknown and so the right hand side cannot be empirically evaluated." (p.31, margin)

> "When analyzing an observational study under conditional exchangeability, we must hope that our expert knowledge guides us correctly to collect enough data so that the assumption is at least approximately true." (p.31)

> "Investigators can use their expert knowledge to enhance the plausibility of the conditional exchangeability assumption. They can measure many relevant variables $`L`$ (e.g., determinants of the treatment that are also independent outcome predictors), rather than only one variable as in Table 3.1, and then assume that conditional exchangeability is approximately true within the strata defined by the combination of all those variables $`L`$." (p.31)

> "[N]o matter how many variables are included in $`L`$, there is no way to test that the assumption is correct, which makes causal inference from observational data a risky task." (p.31)

> "A difference between the conditions of exchangeability and positivity is that positivity can sometimes be empirically verified (see Chapter 12)." (p.32)

> "The problem of having a well-defined intervention $`a`$ but not having anyone in the population with $`A = a`$ can be viewed as an extreme form of non-positivity." (p.39)

> "Achieving consistency may be challenging in observational studies. A good practice is to make our reasoning as transparent as possible, so that others can directly challenge our arguments for consistency and our interpretation of the results." (p.39)

> "Investigators agree that that [sic] a particular intervention $`a`$ is sufficiently well-defined when, for all practical purposes, no meaningful vagueness remains for the counterfactuals $`Y^a`$. Which begs the question 'How do we know that an intervention is sufficiently well-defined for our purposes?' Or, equivalently 'How do we know that no meaningful vagueness remains?' The answer is 'We don't.'" (p.37)

> "[W]hen investigators assume that these three conditions hold, their observational analyses can be viewed as an attempt to emulate some (hypothetical) randomized experiment that would quantify the average causal effect of interest. We refer to that hypothetical experiment as the target experiment or the target trial." (p.40)

> "Anchoring the observational analysis to a target trial makes the causal inference more relevant for decision makers—policy makers, clinicians, regulators, you—by helping them recognize data analyses that imply extreme or impossible interventions." (pp.43–44)

## Open Questions

- **Operational rule for "sufficiently well-defined" interventions**: §3.4 explicitly punts to "expert agreement at a particular time in history" without giving any procedural test. In practice, when does a research team know that the consistency-as-well-defined-intervention condition has been met for a given $`a`$? Is there a publication-protocol checklist or peer-review heuristic the chapter alludes to but doesn't formalize? (Cross-check Ch 22 target-trial protocol; possibly resolved there.)
- **DNDE intervention existence as paradigm divider**: §3.4 and §3.6 cite Pearl (2009), Schwartz et al. (2016), and Glymour and Spiegelman (2016) as taking a different view on whether non-intervention causal effects require a DNDE intervention. The chapter does not adjudicate. Is the disagreement empirically tractable, or purely metaphysical? (Connects to the broader Rubin/Pearl/Robins paradigm-divide question that this chapter declines to engage with directly.)
- **Empirical positivity diagnostics scope**: §3.3 punts empirical positivity verification to Ch 12. What is the operational threshold — e.g., minimum $`\Pr[A = a | L = l]`$, minimum stratum-cell-size — at which one declares positivity "violated" in practice? (Cross-check Ch 12; verify when ingested.)
- **Etiologic vs excess fraction in practice**: Fine Point 3.5 notes etiologic fraction is generally non-identifiable but offers no guidance on when researchers should care about the distinction. In what applied settings (e.g., legal causation, policy attribution, tort law) does the excess–etiologic gap matter? (No direct vault page yet; would seed future `wiki/concepts/attribution.md`.)
- **Target trial scaling-up limit**: Fine Point 3.7 acknowledges observational data may be inadequate for system-redesign interventions but does not propose alternative identification routes. What identification frameworks (e.g., transport / mediation / structural-causal-model-based extrapolation) are available when the target trial's intervention requires structural change the observational data cannot characterize? (Cross-check Ch 22 + Hernán et al. 2025; possibly Ch 19/20 time-varying-treatment chapters.)
- **Crossover assumption (no carryover) in non-pharmacological treatments**: Fine Point 3.2 declares no-carryover implausible for the book's typical treatments (heart transplant, sustained therapy). When is it tenable? Behavioral / digital interventions with washout periods? (Forward-references to Ch 14 g-estimation may matter.)
- **One-step-ahead counterfactual machinery applicability**: Technical Point 3.2's recursive substitution is presented in a single-time-point setting but explicitly generalizes to multi-step. The page should track whether this machinery becomes load-bearing in Ch 19–21 (time-varying treatments) — note for re-visit at those ingests.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-09: Figure-fidelity fixes from the vault-wide confirming audit (AI-side figure QC) — corrected figure-caption attribution to credit co-author Robins (1 caption); removed leftover page-adjacency heuristic annotations from 1 caption. Substantive layer unchanged → status `audit-passed` preserved. Verification ladder: L3.
- 2026-06-09 — [table-backfill]: Backfilled 1 Docling-detected-but-not-copied table (Table 3.1 p.2) as a PNG render → `curated/`; added the `## Figures` entry + `manifest.json` `figures[]` entry (Convention 11 v2.3 dropped-table-backfill case). Rendered from the Docling element bbox via PyMuPDF (BOTTOMLEFT→top-left clip); each cell cross-checked ≥2× (Docling grid + visual render + pdftotext) plus an independent Opus image-correspondence subagent check. Content augmentation — `status` stays `audit-passed`; `last_updated` → 2026-06-09. Verification ladder: L3.
- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 9 fixes applied: CH3-D6-01+NEW-1 p.30→p.31 sidebar page ref (5 instances); CH3-D6-02+CH3-D9-02 "Chapter 9"→"Chapters 8 and 9"; CH3-D3-01+CH3-D4-01 relocated blue-eyes example from notation to positivity with "conditional on L and A" qualifier; CH3-D3-02 marked editorial expansion as such; CH3-D9-01 restored "or, in general," parenthetical for interventions; CH3-D2-01 noted source grammatical redundancy; NEW-2 restored double "that" [sic] in Quotes. status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-21 — [hardening-sweep] (full-80 batch1, audit-only — status stays ai-verified): clean. 3 blind finders (visual / structural / ref-provenance) returned 0 candidates; main-agent ch7-lesson spot-check (multi-year-cite completeness + section cross-refs) found no fidelity error. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch1.md`.

</details>
