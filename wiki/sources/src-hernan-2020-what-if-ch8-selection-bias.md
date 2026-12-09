---
title: "What If — Chapter 8: Selection bias"
type: source
tags: [textbook, hernan-robins, what-if, ch8, selection-bias, collider, collider-stratification, conditioning-on-common-effect, censoring, informative-censoring, differential-loss-to-follow-up, missing-data, healthy-worker-bias, volunteer-bias, self-selection, case-control, m-bias, d-separation, IPW, standardization, hazard-ratio, noncollapsibility, simpsons-paradox, exchangeability, ATE]
created: 2026-05-27
last_updated: 2026-07-02
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-10
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources: [hernan2020causalinferencewhat]
citation_key: hernan2020causalinferencewhat
study_design: textbook-chapter
paradigm: hybrid
estimand: ATE
url: https://miguelhernan.org/whatifbook
chapter_pages: "109-124"
chapter_pdf_pages: "118-133"
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-07-02, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://miguelhernan.org/whatifbook)

# What If — Chapter 8: Selection bias

## TL;DR

Chapter 8 develops a **structural definition of selection bias** — the bias induced by the procedure that selects individuals into the analysis — and shows that, structurally, it is **bias due to conditioning on a common effect (a collider)** of two variables, one of which is the treatment $`A`$ or a cause of treatment, and the other the outcome $`Y`$ or a cause of the outcome; per Hernán-Robins's attribution to [Pearl (1995)](../concepts/collider.md) and Spirtes et al. (2000) for the causal-diagram representation, and to Hernán, Hernández-Díaz, and Robins (2004) for the general structural definition. This contrasts with confounding ([Chapter 7](src-hernan-2020-what-if-ch7-confounding.md)), which is bias due to a **common cause** (open backdoor path); both are forms of lack of [exchangeability](../assumptions/conditional-exchangeability.md) between the treated and the untreated, and both produce **bias under the null** — bias even when $`A`$ has no effect on $`Y`$ (§8.1, building on §6.5). A defining asymmetry: **randomization protects against confounding but NOT against selection bias when selection occurs after randomization** (e.g., differential loss to follow-up), whereas selection occurring *before* treatment assignment (e.g., trial volunteers consenting before randomization) does not bias a randomized trial (§8.3). §8.1 represents the structure with causal diagrams: Figure 8.1 (folic-acid $`A`$ → cardiac malformation $`Y`$, common effect $`C`$ = fetal death, study conditioned on survival $`C=0`$ opens the collider path $`A \to C \leftarrow Y`$); Figure 8.2 (conditioning on $`S`$, a descendant of collider $`C`$, also opens the path); Figures 8.3–8.6 (differential loss to follow-up in an HIV/antiretroviral example where censoring $`C`$ is a common effect of treatment $`A`$ and a cause $`U`$ of the outcome, with $`L`$ a mediator taken as unmeasured in §8.1 — its measured-data role is deferred to §8.5 — and $`W`$ a common cause producing M-bias variants). §8.2 catalogs the named biases sharing this collider structure: **differential loss to follow-up / informative censoring, missing-data / nonresponse bias, healthy-worker bias, self-selection / volunteer bias, and selection affected by pre-study treatment** (per Hernán-Robins's attribution to Berkson 1955 for self-selection structure and Robins-Hernán-Rotnitzky 2007 for pre-study-treatment selection); Fine Point 8.1 represents **case-control selection bias** (estrogen $`A`$ → coronary heart disease $`Y`$, selection $`C`$, with $`Y \to C`$ the defining case-oversampling feature, and "inappropriate control selection" inducing $`A \to C`$ when controls are oversampled among hip-fracture patients; per Hernán-Robins's attribution to Berkson 1946 and Hernán-Hernández-Díaz-Robins 2004). A margin note records cross-disciplinary synonyms for **conditional exchangeability** — "weak ignorability" / "ignorable treatment assignment" (per Hernán-Robins's attribution to Rosenbaum and Rubin 1983, Rosenbaum 2002), "selection on observables" (Barnow-Cain-Goldberger 1980), and "no omitted variable bias" / "exogeneity" (Imbens 2004). §8.3 argues the structural classification (confounding = common cause; selection bias = common effect) is "clear-cut" even though statisticians and econometricians often use "selection bias" for both; the firefighters example (Figure 8.7) shows a structurally pure selection-bias case (no common cause of $`A`$ and $`Y`$, but conditioning on becoming a firefighter $`C`$ requires adjusting for parental SES $`L`$), illustrating that the structural label does not always change the analysis but does guide method choice, study design, and communication. The chapter notes Simpson's paradox (per Hernán-Robins's attribution to Simpson 1951) arose from conflating common causes with common effects, that Blyth (1972) misrepresented it as extreme confounding, and that Hernán-Clayton-Keiding (2011) clarify the causal structure. §8.4 reframes **censoring as a joint intervention**: in a marginally randomized wasabi trial where the causal risk ratio is 1, conditioning on the uncensored yields a biased associational risk ratio of $`(4/9)/(11/22) = 0.89`$; the remedy is to define the causal contrast on the counterfactual $`Y^{a,c=0}`$ ("had everybody been treated $`a`$ and remained uncensored $`c=0`$") and treat censoring $`C`$ as a second treatment, so eliminating selection bias for $`A`$ becomes adjusting for confounding for $`C`$ along the backdoor path $`C \leftarrow L \leftarrow U \to Y`$ (blockable by measured $`L`$). Technical Point 8.1 derives the **built-in selection bias of the hazard ratio**: conditioning on survival to time 1 ($`Y_1 = 0`$) is collider-conditioning on a common effect of treatment $`A`$ and an unmeasured frailty $`U`$, so even with no direct effect of $`A`$ on $`Y_2`$ the time-2 hazard ratio exceeds 1 while the time-1 hazard ratio is below 1 ("the hazards have crossed"); this also displays the **noncollapsibility** of the hazard ratio (per Hernán-Robins's attribution to Greenland 1996b). §8.5 gives the adjustment machinery: **IP weighting** with selection weights $`W^C = 1/\Pr[C=0 \mid A, L]`$ (worked on the Figure 8.10 tree: $`\Pr[C=0 \mid L=1, A=1] = 4/20 = 0.2`$, so the 4 uncensored receive weight 5, reconstructing a pseudo-population of the original size with nobody censored and pseudo-population risk ratio 1), valid under three identifiability conditions — exchangeability (measured $`A, L`$ block all backdoor paths between $`C`$ and $`Y`$), positivity ($`\Pr[C=0 \mid A, L] > 0`$, required only for being uncensored), and consistency (well-defined censoring intervention — problematic when censoring is a competing event such as death); the product weight $`W^A W^C`$ adjusts for confounding and selection bias simultaneously (Chapter 12 / Part III). Crucially, **stratification on $`L`$ is NOT a valid substitute for IP weighting** under Figures 8.4 and 8.6 (where conditioning on $`L`$ opens the collider path $`A \to L \leftarrow U \to Y`$), even though it works under Figures 8.3 and 8.5 — "the first time we discuss a situation in which stratification cannot be used to validly compute the causal effect of treatment, even if the three conditions … hold" (foreshadowing time-varying treatments in Part III). §8.6 establishes that **collider stratification is not always biasing**: conditioning on a collider always induces association between its causes in at least one stratum, but Figure 8.13's augmented DAG with deterministic cause-specific mortality nodes ($`Y_A`$, $`Y_E`$, $`Y_O`$) shows $`A`$ and $`E`$ can remain conditionally independent given $`Y=0`$ (a multiplicative survival model, Technical Point 8.2; per Hernán-Robins's attribution to Hernán-Hernández-Díaz-Robins 2004 for augmented DAGs and VanderWeele-Robins 2007c for the sufficient-cause extension); Fine Point 8.2 ties the direction of bias to the "or" vs "and" interaction mechanism between causes and cites Greenland (2003) on the magnitude of collider-stratification bias under the null.

## Background

Chapter 8 is the **selection-bias half** of the structural-bias pair that opens the second part of *What If* Part I (Hernán-Robins 2020): [Chapter 7](src-hernan-2020-what-if-ch7-confounding.md) treats bias from common causes (confounding), Chapter 8 treats bias from conditioning on common effects (selection bias). Both instantiate the two structural sources of non-exchangeability enumerated in [ch6 §6.5](src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects.md). The opening "looking up to the sky" pedestrian vignette frames selection bias as an association manufactured purely by the selection process (consent-conditioned analysis), arising "regardless of whether one's looking up actually makes others look up" — i.e., bias under the null even in a randomized experiment, the feature that distinguishes selection bias from confounding (which randomization eliminates).

The chapter's intellectual roots are explicitly dual. The **graph-theoretic representation** of selection bias is attributed by Hernán-Robins to Pearl (1995) and Spirtes et al. (2000) ("used causal diagrams to describe the structure of bias resulting from selection of individuals"); the **general structural definition** (conditioning on a common effect of a treatment-related and an outcome-related variable) is attributed to Hernán, Hernández-Díaz, and Robins (2004); and the **adjustment machinery** (censoring-as-joint-intervention, IP weighting for selection, the counterfactual $`Y^{a,c=0}`$) is Robins-school, continuous with the IP-weighting and g-method apparatus of Chapters 2–5 and Part III. The structure-of-bias-due-to-pre-study-treatment is attributed to Robins, Hernán, and Rotnitzky (2007), and self-selection-bias structure to Berkson (1955).

**Paradigm note (low confidence — see frontmatter)**: Chapter 8 is tagged `paradigm: hybrid`, consistent with the ch2–ch7 / ch11 pattern and departing from the vault `chapter-manifest.yaml` provisional `paradigm_tentative: Pearl` ("selection-bias collider structure — Pearl-paradigm-dominant"). The chapter is genuinely paradigm-blended: the *structural diagnosis* of selection bias (collider, d-separation, conditioning on a common effect) is graph-theoretic and attributed by Hernán-Robins to Pearl (1995) and Spirtes et al. (2000), but the *remedy* — recasting censoring as a joint intervention, the counterfactual contrast $`\Pr[Y^{a=1,c=0}=1]`$ vs $`\Pr[Y^{a=0,c=0}=1]`$, and IP weighting with selection weights $`W^C`$ — is Robins-school counterfactual machinery. The manifest itself flags that "paradigm_tentative is initial inference only — to be revisited per chapter at Tier 2 review". The five-question mantra (CLAUDE.md §Workflow) caps `confidence_in_my_understanding` at `low` because (i) the chapter is materially blended (Pearl structure + Robins adjustment), arguably more clearly hybrid than ch7 given the heavy IP-weighting content; (ii) the `hybrid` tag remains a vault-wide convention judgment call (deferred to Phase 1 per the ch2–ch7 continuation); and (iii) the manifest's `paradigm_tentative` is itself flagged as pre-Tier-2 inference. The decision to depart from the manifest's `Pearl` tentative classification and inherit ch7's `hybrid` is recorded here for Tier 2 review.

**Estimand note (low confidence)**: Chapter 8 does not estimate a particular effect; like ch7 it develops identification machinery. Its causal target is the **average causal effect under no censoring** — $`\Pr[Y^{a=1,c=0}=1]`$ vs $`\Pr[Y^{a=0,c=0}=1]`$ (§8.4) — i.e., the ATE on the counterfactual where the selection/censoring process has been intervened away. The page is tagged `estimand: ATE` accordingly. The §8.5 IP-weighting target is the marginal (pseudo-population) risk ratio $`\Pr[Y^{a=1,c=0}=1]/\Pr[Y^{a=0,c=0}=1]`$; the within-$`L`$-stratum conditional effects appear in the stratification discussion but are explicitly shown to be valid only under a subset of the diagrams (Figures 8.3, 8.5, not 8.4, 8.6). Hedging via `confidence_in_my_understanding: low` follows the Gate-deferral pattern.

## Methods

Chapter 8 is a methodological / conceptual chapter rather than an empirical study; this section describes the **structural diagnosis** of selection bias the chapter develops and the **adjustment machinery** it introduces.

### The structure of selection bias (§8.1)

Selection bias is the bias arising from the procedure by which individuals are selected into the analysis. Structurally, it is induced by **conditioning on a collider** $`C`$ — a common effect of two variables, one of which is the treatment $`A`$ (or a cause of $`A`$) and the other the outcome $`Y`$ (or a cause of $`Y`$). Conditioning on $`C`$ (or on a descendant of $`C`$) opens a noncausal path between $`A`$ and $`Y`$, so the associational risk ratio $`\Pr[Y=1 \mid A=1, C=0]/\Pr[Y=1 \mid A=0, C=0]`$ does not equal the causal risk ratio even when the latter is 1.

- **Figure 8.1** — folic-acid supplement $`A`$ (given to pregnant women) → fetal cardiac malformation $`Y`$; common effect $`C`$ = death before birth (malformation increases mortality, $`Y \to C`$; folic acid decreases mortality via other malformations, $`A \to C`$). Restricting to fetuses surviving to birth conditions on $`C=0`$ (box around $`C`$), opening the collider path $`A \to C \leftarrow Y`$.
- **Figure 8.2** — adds $`S`$ = parental grief, a descendant of $`C`$. Conditioning on $`S`$ (restricting to nongrieving parents) also opens $`A \to C \leftarrow Y`$, because conditioning on a descendant of a collider opens the collider path (ch6 result).
- **Figures 8.3–8.6** — differential loss to follow-up. An HIV/antiretroviral study (treatment $`A`$, 3-year death $`Y`$, no $`A \to Y`$ arrow drawn) with unmeasured immunosuppression $`U`$ (a cause of $`Y`$ and, via symptoms/CD4/viral-load $`L`$ — "could or could not be measured", taken as unmeasured in §8.1 — of censoring $`C`$), and $`A \to C`$ (treatment side effects cause dropout). By d-separation, conditioning on the collider $`C=0`$ opens $`A \to C \leftarrow L \leftarrow U \to Y`$. Figure 8.4 adds a direct effect $`A \to L`$; Figures 8.5 and 8.6 add a common cause $`W`$ of $`A`$ and another variable (attendance attitudes / symptom-reporting threshold), producing **M-bias** variants.

The chapter's **general structural definition** (margin, §8.1): selection bias is "the bias resulting from conditioning on the common effect of two variables, one of which is either the treatment or associated with the treatment, and the other is either the outcome or associated with the outcome" (per Hernán-Robins's attribution to Hernán, Hernández-Díaz, and Robins 2004).

### Taxonomy of selection biases (§8.2 + Fine Point 8.1)

All share the collider structure of Figures 8.1–8.6:

- **Differential loss to follow-up** (informative censoring) — $`C`$ = censoring; the bias of §8.1.
- **Missing-data / nonresponse bias** — $`C`$ = missing outcome data for any reason (reluctance, missed visits), not only dropout.
- **Healthy-worker bias** — occupational exposure $`A`$ → mortality $`Y`$; $`U`$ = true health status drives both $`Y`$ and being at work $`C`$; restricting to those at work conditions on $`C=0`$.
- **Self-selection / volunteer bias** — $`C`$ = agreement to participate (e.g., smoking $`A`$, CHD $`Y`$, family history $`U`$, healthy lifestyle $`W`$); restricting to volunteers ($`C=0`$) can bias (per Hernán-Robins's attribution to Berkson 1955).
- **Selection affected by pre-study treatment** — treatment $`A`$ occurring before study entry affects selection $`C`$; a generalization of self-selection bias, and possibly accompanied by unmeasured confounding for the pre-study component (per Hernán-Robins's attribution to Robins, Hernán, and Rotnitzky 2007).
- **Case-control selection bias** (Fine Point 8.1) — estrogen $`A`$ → CHD $`Y`$, selection $`C`$; $`Y \to C`$ (cases preferentially selected, the defining feature). "Inappropriate control selection" bias: oversampling hip-fracture patients as controls makes the protective treatment $`A`$ cause selection ($`A \to C`$), so the $`A`$-$`Y`$ odds ratio conditional on $`C=0`$ exceeds the population causal odds ratio. Other case-control biases (per Hernán-Robins's attribution to Berkson 1946) and incidence-prevalence bias are representable by Figure 8.1 or modifications (per Hernán-Robins's attribution to Hernán-Hernández-Díaz-Robins 2004).

A margin note records cross-disciplinary synonyms for **conditional exchangeability**: "weak ignorability" / "ignorable treatment assignment" in statistics (per Hernán-Robins's attribution to Rosenbaum and Rubin 1983, Rosenbaum 2002), "selection on observables" in social science (Barnow, Cain, and Goldberger 1980), "no omitted variable bias" / "exogeneity" in econometrics (Imbens 2004).

### Selection bias vs confounding (§8.3)

Two distinct causal structures lead to lack of exchangeability: (1) **common causes** of $`A`$ and $`Y`$ → confounding; (2) **conditioning on common effects** of $`A`$ and $`Y`$ (or of their causes) → selection bias. The chapter adopts this **structural classification** as "clear-cut", noting it may not coincide with traditional discipline-specific terminology (statisticians/econometricians often call both "selection bias"; social scientists call unmeasured confounding "selection on unobservables").

The key practical asymmetry: **randomization protects against confounding but not against selection bias arising after randomization** (loss to follow-up, dropout); selection *before* treatment assignment (e.g., trial volunteers consenting before randomization) does not bias a randomized trial, because treatment cannot cause prior agreement to participate and randomization precludes a common cause of treatment and any other variable (so Figures 8.3–8.6 cannot represent volunteer bias in an RCT).

The **firefighters example (Figure 8.7)** is structurally pure selection bias: physical activity $`A`$, heart disease $`Y`$ (assume $`A`$ does not cause $`Y`$), parental SES $`L`$ (affects becoming a firefighter $`C`$ and, via childhood diet, $`Y`$), attraction to physical activity $`U`$ (affects $`C`$ and $`A`$). There is **no common cause of $`A`$ and $`Y`$** (no confounding), but restricting to firefighters ($`C=0`$) conditions on a common effect of a cause of $`A`$ ($`U`$) and a cause of $`Y`$ ($`L`$), inducing selection bias; the analyst must adjust for $`L`$ regardless of nomenclature. The example shows the structural classification does not always change the analysis, but the chapter argues four advantages of the structural approach: it guides method choice (e.g., detecting when stratification-based confounding adjustment would *introduce* selection bias in longitudinal data → g-methods preferred; Part III), aids study design (collect joint risk factors for $`Y`$ and the selection variable $`C`$), explains why a variable behaves as a "confounder" in some studies but not others (selection on pre-treatment variables), and improves communication. The chapter also distinguishes the **two "healthy-worker bias" meanings**: conditioning on $`C`$ (Figures 8.3–8.6, selection bias) vs comparing workers to the general population (Figure 7.1 structure, where health status $`L`$ is a common cause → confounding).

Simpson's paradox is cited (per Hernán-Robins's attribution to Simpson 1951) as a consequence of ignoring the common-cause / common-effect distinction; Blyth (1972) is recorded as having misrepresented it as extreme confounding, with Hernán-Clayton-Keiding (2011) clarifying the structure.

### Censoring as a joint intervention (§8.4)

Because selection bias would vanish if everybody remained uncensored ($`C=0`$), the causal contrast is redefined on the counterfactual $`Y^{a,c=0}`$ — the outcome had the individual received treatment $`a`$ and remained uncensored. The contrast of interest becomes $`\Pr[Y^{a=1,c=0}=1]`$ vs $`\Pr[Y^{a=0,c=0}=1]`$. Censoring $`C`$ is thereby treated as **a second treatment**: eliminating selection bias for $`A`$ requires adjusting for confounding for $`C`$ (blocking the backdoor path $`C \leftarrow L \leftarrow U \to Y`$ with measured $`L`$). This requires the identifiability conditions (exchangeability, positivity, consistency) to hold for $`C`$ as well as for $`A`$, using methods identical to those for estimating the effect of $`C`$.

**Technical Point 8.1 — built-in selection bias of the hazard ratio.** A randomized heart-transplant trial (Figure 8.8): $`A \to Y_1`$ (transplant decreases death at time 1), no $`A \to Y_2`$ (no direct effect at time 2), unmeasured haplotype $`U`$ decreasing death risk at all times. The associational risk ratios $`\text{aRR}_{AY_1}`$ and $`\text{aRR}_{AY_2}`$ are unbiased (no confounding). But the time-2 **hazard** ratio conditions on survival past time 1 ($`Y_1=0`$), which is collider-conditioning on a common effect of $`A`$ and $`U`$: treated survivors are less likely to carry the protective $`U`$, so conditional on $`Y_1=0`$, $`A`$ is associated with higher time-2 mortality. Hence the hazard ratio at time 1 is $`<1`$ but at time 2 is $`>1`$ — "the hazards have crossed" — and the time-2 hazard ratio is a biased estimate of the (null) direct effect, via the opened path $`A \to Y_1 \leftarrow U \to Y_2`$. The unmeasured cause $`U`$, marginally unassociated with treatment, is a **frailty**. The conditional hazard ratio $`\text{aRR}_{AY_2 \mid Y_1=0, U}`$ equals 1 within strata of $`U`$ (path blocked by the non-collider $`U`$); its differing from the unconditional $`\text{aRR}_{AY_2 \mid Y_1=0}`$ despite $`U \perp A`$ displays the **noncollapsibility** of the hazard ratio (per Hernán-Robins's attribution to Greenland 1996b). Because $`U`$ is unobserved, the direct effect cannot be determined from data.

### How to adjust for selection bias (§8.5)

**IP weighting.** Each selected (uncensored) individual receives weight $`W^C = 1/\Pr[C=0 \mid A, L]`$, the inverse probability of being uncensored, so she accounts for herself and for like individuals (same $`A`$, $`L`$) who were censored. This builds a pseudo-population the size of the original study but with nobody censored, in which the associational risk ratio equals the causal risk ratio $`\Pr[Y^{a=1,c=0}=1]/\Pr[Y^{a=0,c=0}=1]`$. When both confounding and selection bias exist, the **product weight $`W^A W^C`$** (with $`W^A = 1/f(A \mid L)`$) adjusts for both simultaneously (under assumptions in Chapter 12 and Part III).

The pseudo-population effect equals the original-population effect under three **identifiability conditions**:

1. **Exchangeability** — the average outcome in the uncensored equals the unobserved average in the censored with the same $`A`$, $`L`$; satisfied if $`A`$ and $`L`$ block all backdoor paths between $`C`$ and $`Y`$ (untestable).
2. **Positivity** — $`\Pr[C=0 \mid A, L] > 0`$ for all $`A`$, $`L`$ (required only for being uncensored, not censored, since we reconstruct a pseudo-population with nobody censored).
3. **Consistency** — well-defined censoring intervention; problematic when censoring is a **competing event** (e.g., death from other causes when estimating an Alzheimer's effect), where it is unclear what intervention would remove just one cause of death without affecting others.

**Stratification is not always a valid substitute.** Stratifying on $`L`$ (estimating the conditional effect within $`L=l`$) yields unbiased conditional effects under Figures 8.3 and 8.5 (conditioning on $`L`$ blocks the backdoor $`C`$-$`Y`$ path), but **not under Figures 8.4 and 8.6**: there, conditioning on $`L`$ opens the collider path $`A \to L \leftarrow U \to Y`$, biasing the conditional risk ratio. IP weighting works under all of Figures 8.3–8.6 because it reweights rather than conditions on $`L`$. The chapter flags this as "the first time we discuss a situation in which stratification cannot be used to validly compute the causal effect of treatment, even if the three conditions of exchangeability, positivity, and consistency hold" — foreshadowing time-varying treatments (Part III).

### Selection without bias (§8.6 + Technical Point 8.2)

Conditioning on a collider always induces association between its causes in **at least one** stratum, but not necessarily in all. Figure 8.12 (surgery $`A`$, haplotype $`E`$, death $`Y`$): $`A`$ and $`E`$ are marginally independent but associated conditional on $`Y`$. Figure 8.13 augments this with deterministic cause-specific mortality nodes — $`Y_A`$ (tumor death), $`Y_E`$ (heart-attack death), $`Y_O`$ (other) — where $`Y=0 \Leftrightarrow Y_A=Y_E=Y_O=0`$. By d-separation, conditioning on survival $`Y=0`$ implies conditioning on all three non-colliders, **blocking** the $`A`$-$`E`$ path, so $`A`$ and $`E`$ are conditionally independent given $`Y=0`$; but $`Y=1`$ is compatible with 7 unmeasured event combinations, so $`A`$ and $`E`$ are associated given $`Y=1`$. This corresponds to a **multiplicative survival model** $`\Pr[Y=0 \mid E=e, A=a] = g(e)h(a)`$ (Technical Point 8.2 — no $`A`$-$`E`$ interaction on the multiplicative scale for $`Y=0`$). The augmented-DAG device (per Hernán-Robins's attribution to Hernán-Hernández-Díaz-Robins 2004, extended to sufficient causes by VanderWeele-Robins 2007c) represents both the conditional independence given $`Y=0`$ and the dependence given $`Y=1`$. Conclusion: **collider stratification is not always a source of selection bias**.

**Fine Point 8.2 — strength and direction.** The direction of the conditional association between two marginally independent causes within strata of their common effect depends on how they interact: an **"or" mechanism** (either cause sufficient) yields a *negative* association among $`Y=1`$; an **"and" mechanism** (both required) yields a *positive* association. A standard DAG (Figure 8.12) cannot distinguish them; sufficient-cause DAGs (VanderWeele-Robins 2007c) can. Magnitude matters too — large selection bias requires strong collider-treatment and collider-outcome associations (per Hernán-Robins's attribution to Greenland 2003 on collider-stratification bias under the null).

## Identification

Chapter 8 establishes the identification result for causal effects in the presence of selection / censoring:

**Selection-adjusted identification (IP weighting, §8.5).** Under exchangeability, positivity, and consistency for the censoring process $`C`$ (in addition to those for $`A`$), the counterfactual risk had nobody been censored is identified by inverse-probability-of-selection weighting: each uncensored individual ($`C=0`$) receives weight $`W^C = 1/\Pr[C=0 \mid A, L]`$, and (when also adjusting for confounding) the product weight $`W^A W^C = \frac{1}{f(A \mid L)} \cdot \frac{1}{\Pr[C=0 \mid A, L]}`$, creating a pseudo-population in which the associational risk ratio equals the causal risk ratio $`\Pr[Y^{a=1,c=0}=1]/\Pr[Y^{a=0,c=0}=1]`$ (§8.5 margin note). The identification assumptions are:

1. **Exchangeability for censoring**: measured $`A`$ and $`L`$ block all backdoor paths between $`C`$ and $`Y`$ (the selection-bias analogue of conditional exchangeability for treatment; untestable).
2. **Positivity for being uncensored**: $`\Pr[C=0 \mid A, L] > 0`$ for all $`A, L`$ in the support.
3. **Consistency / well-defined censoring intervention**: meaningful when censoring is loss to follow-up or nonresponse, but not when censoring is a competing event.
4. (When also adjusting for confounding) **exchangeability, positivity, consistency for treatment $`A`$** per [Chapter 7](src-hernan-2020-what-if-ch7-confounding.md).

**Identification by stratification (partial).** Stratification on $`L`$ identifies the conditional (within-$`L`$) effect *only* under the subset of structures in which conditioning on $`L`$ does not open a collider path — Figures 8.3 and 8.5, but not 8.4 and 8.6. This non-equivalence between IP weighting and stratification is the chapter's central methodological result and the entry point to g-methods for time-varying treatments (Part III).

## Results

Chapter 8 is methodological / conceptual and reports no empirical effect estimates from a real study; its "results" are the structural propositions and the worked **wasabi randomized-trial** example used to make selection bias concrete. The numbers below are the textbook's didactic worked example (preserved verbatim for fidelity), not empirical findings.

**Wasabi trial setup (§8.4).** A marginally randomized trial of wasabi intake on 1-year risk of death: 60 participants, 30 assigned to wasabi ($`A=1`$), 30 to no wasabi ($`A=0`$).

- After 1 year, **17 deaths in each group** → associational risk ratio $`\Pr[Y=1 \mid A=1]/\Pr[Y=1 \mid A=0] = 1`$; by randomization the causal risk ratio is also 1.
- Censoring ($`C=1`$) was higher among heart-disease ($`L=1`$) patients and among the wasabi group ($`A=1`$). Only **9 in the wasabi group and 22 in the other group remained uncensored**.
- Among the uncensored, **4 deaths in the wasabi group and 11 in the other group** were observed → associational risk ratio among the uncensored $`(4/9)/(11/22) = 0.89`$.
- The uncensored risk ratio $`0.89 \neq 1`$ (the population causal risk ratio): **selection bias due to conditioning on the common effect $`C`$.**

**IP-weighting worked example (§8.5, Figure 8.10 tree).** Of the 60 individuals, 40 had heart disease ($`L=1`$) and 20 did not ($`L=0`$); all had a 50/50 chance of $`A=1`$, so 10 in the $`L=0`$ group and 20 in the $`L=1`$ group received treatment. At the bottom branch (heart disease $`L=1`$, wasabi $`A=1`$, $`n=20`$): 4 remained uncensored, 16 lost → $`\Pr[C=0 \mid L=1, A=1] = 4/20 = 0.2`$. The 16 censored receive zero weight; the 4 uncensored each receive weight $`1/0.2 = 5`$, replacing the 20 originals with 5 copies of each of the 4 uncensored. Repeating over all branches reconstructs a pseudo-population of the original size with nobody censored, in which the associational risk ratio is **1** — equal to $`\Pr[Y^{a=1,c=0}=1]/\Pr[Y^{a=0,c=0}=1]`$, the risk ratio that would have been computed had nobody been censored.

The substantive structural "results" are: (1) selection bias = conditioning on a collider (§8.1); (2) the structural confounding-vs-selection-bias dichotomy (§8.3); (3) censoring reframable as a joint intervention with IP-weighting adjustment (§8.4–§8.5); (4) stratification ≠ IP weighting under Figures 8.4/8.6 (§8.5); (5) collider stratification is not always biasing (§8.6).

## Figures

### Figure 8.1 (page 1)
*[Figure omitted from the reader edition; see the original source.]* Figure 8.1
*Figure 8.1. Source: Hernán & Robins (2020), What If Ch8 Selection Bias, p.109.*

### Figure 8.2 (page 2)
*[Figure omitted from the reader edition; see the original source.]* Figure 8.2
*Figure 8.2. Source: Hernán & Robins (2020), What If Ch8 Selection Bias, p.110.*

### Figure 8.3 (page 2)
*[Figure omitted from the reader edition; see the original source.]* Figure 8.3
*Figure 8.3. Source: Hernán & Robins (2020), What If Ch8 Selection Bias, p.110.*

### Figure 8.4 (page 2)
*[Figure omitted from the reader edition; see the original source.]* Figure 8.4
*Figure 8.4. Source: Hernán & Robins (2020), What If Ch8 Selection Bias, p.110.*

### Figure 8.5 (page 2)
*[Figure omitted from the reader edition; see the original source.]* Figure 8.5
*Figure 8.5. Source: Hernán & Robins (2020), What If Ch8 Selection Bias, p.110.*

### Figure 8.6 (page 2)
*[Figure omitted from the reader edition; see the original source.]* Figure 8.6
*Figure 8.6. Source: Hernán & Robins (2020), What If Ch8 Selection Bias, p.110.*

### Figure 8.7 (page 5)
*[Figure omitted from the reader edition; see the original source.]* Figure 8.7
*Figure 8.7. Source: Hernán & Robins (2020), What If Ch8 Selection Bias, p.113.*

### Figure 8.8 (page 6)
*[Figure omitted from the reader edition; see the original source.]* Figure 8.8
*Figure 8.8. Source: Hernán & Robins (2020), What If Ch8 Selection Bias, p.114.*

### Figure 8.9 (page 6)
*[Figure omitted from the reader edition; see the original source.]* Figure 8.9
*Figure 8.9. Source: Hernán & Robins (2020), What If Ch8 Selection Bias, p.114.*

### Figure 8.10 (page 10)
*[Figure omitted from the reader edition; see the original source.]* Figure 8.10
*Figure 8.10. Source: Hernán & Robins (2020), What If Ch8 Selection Bias, p.118.*

### Figure 8.11 (page 11)
*[Figure omitted from the reader edition; see the original source.]* Figure 8.11
*Figure 8.11. Source: Hernán & Robins (2020), What If Ch8 Selection Bias, p.119.*

### Figure 8.12 (page 12)
*[Figure omitted from the reader edition; see the original source.]* Figure 8.12
*Figure 8.12. Source: Hernán & Robins (2020), What If Ch8 Selection Bias, p.120.*

### Figure 8.13 (page 12)
*[Figure omitted from the reader edition; see the original source.]* Figure 8.13
*Figure 8.13. Source: Hernán & Robins (2020), What If Ch8 Selection Bias, p.120.*

### Figure 8.14 (page 13)
*[Figure omitted from the reader edition; see the original source.]* Figure 8.14
*Figure 8.14. Source: Hernán & Robins (2020), What If Ch8 Selection Bias, p.121.*

### Figure 8.15 (page 13)
*[Figure omitted from the reader edition; see the original source.]* Figure 8.15
*Figure 8.15. Source: Hernán & Robins (2020), What If Ch8 Selection Bias, p.121.*

### Figure 8.16 (page 13)
*[Figure omitted from the reader edition; see the original source.]* Figure 8.16
*Figure 8.16. Source: Hernán & Robins (2020), What If Ch8 Selection Bias, p.121.*

## Limitations

Chapter 8 acknowledges several limitations of the structural framework and the adjustment methods it develops:

1. **Selection-bias adjustment rests on an untestable exchangeability assumption** (§8.5): one can never be sure that all factors jointly predicting selection $`C`$ and outcome $`Y`$ were measured in $`L`$, so the causal interpretation of IP-weighted selection adjustment depends on an untestable assumption (the selection analogue of no-unmeasured-confounding).
2. **Consistency fails for competing events** (§8.5): when censoring is defined as the occurrence of a competing event (e.g., death from other causes), the well-defined-intervention requirement of consistency is violated — it is unclear, even conceptually, what intervention would remove just one cause of death without affecting others, so the IP-weighting target may be ill-defined.
3. **Stratification cannot validly substitute for IP weighting in general** (§8.5): under Figures 8.4 and 8.6, conditioning on $`L`$ opens a collider path, so stratification gives biased conditional effects even when exchangeability, positivity, and consistency all hold — the first instance in the book of a structure where stratification fails despite the three conditions.
4. **Selection bias is not "all or nothing"** (§8.6, Fine Point 8.2): the magnitude and direction of bias depend on the strength of the collider-treatment and collider-outcome associations and on the interaction mechanism ("or" vs "and"); weak collider paths may induce negligible bias, and a standard DAG cannot reveal direction without sufficient-cause structure.
5. **The structural classification does not always change the analysis** (§8.3, firefighters): when the same variable $`L`$ must be adjusted for regardless of whether the bias is labeled confounding or selection bias, the distinction is moot for the immediate analysis (though it still informs design and method choice).
6. **Confounding (Chapter 7) and measurement bias (Chapter 9) are out of scope** here; selection bias is only one of the structural biases, and a real study may suffer several simultaneously.

## Connections

Concepts this chapter grounds or that ground it:

- [selection-bias](../concepts/selection-bias.md) — chapter's central topic.
- [collider](../concepts/collider.md) — the structural signature of selection bias (conditioning on a common effect).
- [d-separation](../concepts/d-separation.md) — Chapter 6 prerequisite; used to read collider-path opening off Figures 8.1–8.6, 8.8, 8.13.
- [confounding](../concepts/confounding.md) — the contrasting structural bias (common cause); §8.3 dichotomy.
- [censoring](../concepts/censoring.md) — §8.4 reframes censoring as a joint intervention.

Assumptions:

- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — selection adjustment requires exchangeability for the censoring process $`C`$ given $`A, L`$.
- [positivity](../assumptions/positivity.md) (assumes) — $`\Pr[C=0 \mid A, L] > 0`$ (for being uncensored).
- [consistency](../assumptions/consistency.md) (assumes) — well-defined censoring intervention (fails for competing events).

Methods:

- [ip-weighting](../methods/ip-weighting.md) — §8.5 selection weights $`W^C = 1/\Pr[C=0 \mid A, L]`$; product weight $`W^A W^C`$.
- standardization-g-formula — §8.5 alternative to IP weighting for selection adjustment.

Estimands:

- ate — chapter's identification target, $`\Pr[Y^{a=1,c=0}=1]`$ vs $`\Pr[Y^{a=0,c=0}=1]`$.

Related source pages:

- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) — the confounding (common-cause) counterpart; §8.3 dichotomy and firefighters example explicitly contrast the two.
- [src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects](src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects.md) — d-separation and collider machinery prerequisite (§6.5 two structural sources of bias).
- [src-hernan-2020-what-if-ch5-interaction](src-hernan-2020-what-if-ch5-interaction.md) — interaction ("or"/"and" mechanisms, Fine Point 8.2) connection.
- [src-hernan-2020-what-if-ch2-randomized-experiments](src-hernan-2020-what-if-ch2-randomized-experiments.md) — randomization eliminates confounding but not post-randomization selection bias (§8.3).

## Common confusions

Related distinctions:

- **Confounding vs selection bias** (Disambiguation row 7) — the chapter's central distinction: confounding arises from a **common cause** (open backdoor path, $`A \leftarrow U \to Y`$; Chapter 7), selection bias from **conditioning on a common effect** (collider, $`A \to C \leftarrow Y`$ or its generalisations; this chapter). Both are exchangeability violations and both produce bias under the null, but only confounding is eliminated by randomization; selection bias can arise in RCTs whenever selection occurs after randomization (§8.3). The firefighters example (Figure 8.7) is a structurally pure selection-bias case with no common cause of $`A`$ and $`Y`$.
- **Conditional vs marginal effect measure** (Disambiguation row 11) — §8.5 turns on this: IP weighting targets the **marginal** (pseudo-population) effect and is valid under all of Figures 8.3–8.6; stratification targets the **conditional** (within-$`L`$) effect and is valid only under Figures 8.3 and 8.5, failing under 8.4 and 8.6 where conditioning on $`L`$ opens a collider path. The two are not interchangeable in the presence of selection.
- **d-separation vs statistical independence** (Disambiguation row 9) — the chapter reads selection bias off the graph via d-separation (conditioning on collider $`C`$ opens $`A \to C \leftarrow L \leftarrow U \to Y`$), a purely topological criterion; the resulting *statistical* association between $`A`$ and $`Y`$ follows under faithfulness. Figure 8.13's augmented DAG shows d-separation predicting conditional independence of $`A`$ and $`E`$ given $`Y=0`$ (path blocked by non-colliders) but dependence given $`Y=1`$.
- **Selection bias vs confounding for the censoring effect** (§8.4) — selection bias for the effect of *treatment* $`A`$ is recast as *confounding* for the effect of *censoring* $`C`$ (backdoor path $`C \leftarrow L \leftarrow U \to Y`$). The same backdoor machinery of Chapter 7 is applied, but to $`C`$ rather than $`A`$.
- **Two meanings of "healthy-worker bias"** (§8.3) — (a) conditioning on being at work $`C`$ (Figures 8.3–8.6, **selection bias**); (b) comparing workers to the general population where health status $`L`$ is a common cause (Figure 7.1 structure, **confounding**). The same name denotes two different structures.
- **Collider stratification vs selection bias** (§8.6) — conditioning on a collider always induces association in at least one stratum, but *not necessarily* in every stratum; under a multiplicative survival model (Figure 8.13 / Technical Point 8.2) the causes remain conditionally independent in the survival stratum. So "collider stratification" is necessary but not sufficient for selection bias.
- **Hazard ratio vs risk ratio (built-in selection bias)** (Technical Point 8.1) — the risk ratio at each time is unbiased under randomization, but the time-2 **hazard ratio** is biased because it conditions on survival to time 1 (a collider between $`A`$ and frailty $`U`$); the hazards "cross". This is also an instance of the **noncollapsibility** of the hazard ratio.

## Quotes

Direct verbatim quotes (page numbers refer to the book; pdf-page mapping per `chapter-manifest.yaml` offset = +9):

> "An association created as a result of the process by which individuals are selected into the analysis is referred to as selection bias. Unlike confounding, this type of bias is not due to the presence of common causes of treatment and outcome, and can arise in both randomized experiments and observational studies." — §8 intro

> "More generally, selection bias can be defined as the bias resulting from conditioning on the common effect of two variables, one of which is either the treatment or associated with the treatment, and the other is either the outcome or associated with the outcome." — §8.1 margin (per Hernán-Robins's attribution to Hernán, Hernández-Díaz, and Robins 2004)

> "We refer to biases due to the presence of common causes as 'confounding' and to those due to conditioning on common effects as 'selection bias.' This structural definition provides a clear-cut classification of confounding and selection bias, even though it might not coincide perfectly with the traditional terminology of some disciplines." — §8.3

> "The risk ratio of 0.89 in the uncensored differs from the causal risk ratio of 1 in the entire population: There is selection bias due to conditioning on the common effect C." — §8.4 (wasabi trial)

> "This is the first time we discuss a situation in which stratification cannot be used to validly compute the causal effect of treatment, even if the three conditions of exchangeability, positivity, and consistency hold." — §8.5

> "In other words, it is theoretically possible that selection on a common effect does not result in selection bias when the analysis is restricted to a single level of the common effect. Collider stratification is not always a source of selection bias." — §8.6

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

## Open Questions

- **Q1**: The chapter establishes that stratification on $`L`$ fails under Figures 8.4 and 8.6 (where $`A \to L`$ or $`W \to L`$ makes $`L`$ a collider on the $`A`$-$`U`$-$`Y`$ path) but works under Figures 8.3 and 8.5. In a real analysis where the analyst is unsure whether the true structure has an $`A \to L`$ arrow, what is the prudent default — IP weighting (valid across all four) at the cost of weight instability, or stratification (simpler, but invalid under two of the four)?
- **Q2**: §8.4 treats censoring $`C`$ as a joint-intervention "second treatment". How does this reframing extend to the time-varying censoring of Part III (Chapters 12, 17, 21), and should the ch8 page's $`Y^{a,c=0}`$ notation be reconciled with the time-indexed censoring notation introduced later? Track when those chapters are ingested.
- **Q3**: Technical Point 8.1's "built-in selection bias of the hazard ratio" is a frequently-cited result with direct clinical-trial-reporting implications (hazard ratios crossing 1 over time as an artifact, not a biological effect). Is this worth a dedicated pitfalls page rather than living only inside the ch8 source page? Defer to Tier 2 / user judgment.
- **Q4**: Is the manifest's `paradigm_tentative: Pearl` or this page's `paradigm: hybrid` the better Tier-2 promotion target? Argument for hybrid: the structural diagnosis is Pearl/Spirtes graph-theory but the adjustment (IP weighting, $`Y^{a,c=0}`$, censoring-as-treatment) is Robins-school, arguably making ch8 more clearly hybrid than ch7. Argument for Pearl: the headline contribution (selection bias = collider conditioning) is graph-theoretic. Defer to Tier 2.
- **Q5**: Forward-references to be sequenced in the ingest queue so cross-chapter wikilinks resolve: Chapter 12 (IP weighting for time-varying treatments/censoring), Part III (Chapters 20–21, g-methods and stratification-induced selection bias), Chapter 9 (measurement bias, the third structural bias). Concept pages [selection-bias](../concepts/selection-bias.md), [collider](../concepts/collider.md), [censoring](../concepts/censoring.md) have since been authored and now resolve.


<details>
<summary>Maintenance history</summary>

- 2026-05-30: Figure backfill — Docling had **bundled Figures 8.2–8.6** (p.2/book p.110, a left-column cluster of pure-vector DAGs) into ONE image mislabelled "Figure 8.2"; 8.3–8.6 had no manifest entry (silent miss — lint check 18 only verifies section≤manifest, not manifest≥actual). Re-rasterised each individually via pdftocairo 300 DPI + Pillow autotrim, replacing the bundle; `## Figures` renumbered 12 → 16 in figure order; manifest `source_pdf` corrected from a stale worktree path; `extraction_caveats` records the 5 backfilled figures. Substantive layer unchanged → `audit-passed` preserved. Detection: new `check-figure-completeness.py`. Verification ladder: L3 (`/auto-run` figure-backfill).
- 2026-06-09: Figure-fidelity fixes from the vault-wide confirming audit (AI-side figure QC) — corrected figure-caption attribution to credit co-author Robins (16 captions); removed leftover page-adjacency heuristic annotations from 3 captions. Substantive layer unchanged → status `audit-passed` preserved. Verification ladder: L3.
- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 1 fix applied: CH8-D3-01 (major) replaced a fabricated Horvitz-Thompson-style displayed formula in ## Identification with a prose-level identification statement matching the chapter's own level of formality — ch8 presents IP weighting via prose and worked examples, not a formal expectation/indicator-function estimand expression. Clean confirming re-audit: no further deviations found; residual fixes (wiki-log consolidation) applied in confirming round. status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-12 — Cross-model check-triage-fix gate (`/cross-verify`, v2.4 `audit-passed → ai-verified`; verifier codex(gpt-5.5), 69k extract → 2 chunks). Round 1 caught 1 genuine fidelity error (2-location), fixed: the §8.1 HIV/antiretroviral Figures 8.3–8.6 description called covariate $`L`$ (symptoms/CD4/viral-load) "measured", but the source explicitly takes $`L`$ as **unmeasured** in §8.1 (extract: "all included in L, which could or could not be measured. The role of L, when measured, in data analysis is discussed in Section 8.5; in this section, we take L to be unmeasured."). Corrected TL;DR and §Methods to "taken as unmeasured in §8.1 (measured-data role deferred to §8.5)"; the page's separate, correct §8.5 measured-$`L`$ statements (IP-weighting/stratification) were left untouched. Substantive, not cosmetic — §8.1's point is that unmeasured-$`L`$ selection bias is unremovable. Round 2 (full both-chunk re-run): both VERDICT=CLEAN, fix confirmed; 0 confirmed → converged → promoted ai-verified. Report: `_meta/audit-reports/2026-06-12-xmodel-hernan-2020-what-if-ch8-selection-bias.md`. Verification ladder: cross-model gate.
- 2026-06-21 — [hardening-sweep] (full-80 batch1, audit-only — status stays ai-verified): clean. 3 blind finders (visual / structural / ref-provenance) returned 0 candidates; main-agent ch7-lesson spot-check (multi-year-cite completeness + section cross-refs) found no fidelity error. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch1.md`.

</details>
