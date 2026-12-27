---
title: "What If — Chapter 7: Confounding"
type: source
tags: [textbook, hernan-robins, what-if, ch7, confounding, backdoor-criterion, exchangeability, conditional-exchangeability, SWIG, FFRCISTG, NPSEM-IE, surrogate-confounder, propensity-score, IPW, standardization, g-formula, g-estimation, difference-in-differences, negative-control, proximal-inference, front-door, IV, ATE]
created: 2026-05-26
last_updated: 2026-12-27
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
chapter_pages: "91-108"
chapter_pdf_pages: "100-117"
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-27, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://miguelhernan.org/whatifbook)

# What If — Chapter 7: Confounding

## TL;DR

Chapter 7 develops a **structural definition of confounding** — the bias due to common causes of treatment $`A`$ and outcome $`Y`$, which result in an **open backdoor path** between $`A`$ and $`Y`$ (i.e., a noncausal path with an arrowhead into $`A`$). The bias from a backdoor path opened by conditioning on a common effect is called selection bias instead (p. 97). The chapter then establishes the central identification correspondence: a set $`L`$ of measured non-descendants of $`A`$ satisfies the **backdoor criterion** (blocks all backdoor paths from $`A`$ to $`Y`$ and contains no descendants of $`A`$) and conditional exchangeability $`Y^a \perp\!\!\!\perp A \mid L`$ holds — bidirectionally under faithfulness + an FFRCISTG causal model; one-directionally (backdoor ⇒ conditional exchangeability) without faithfulness; Hernán-Robins credit the criterion itself to Pearl (1995, 2009). Under the alternative NPSEM-IE model the right-to-left direction can fail — conditional exchangeability can hold even when the backdoor criterion does not (Technical Point 7.1 example: $`A \to L`$, $`A \to Y`$ with no backdoor path but with cross-world counterfactual structure) — and the chapter records explicitly: "In this book we always assume an FFRCISTG model and faithfulness, unless stated otherwise" (Technical Point 7.1). §7.3–§7.4 walk through Figures 7.1–7.7 illustrating backdoor-criterion application: $`L`$ blocks the backdoor path in Figures 7.1–7.3 (so confounding is removable given $`L`$); $`L`$ is a collider in Figure 7.4 and again in Figure 7.7 (so conditioning induces selection bias by opening a previously-blocked collider path — per ch7's own grouping of Figures 7.4 and 7.7 in §7.4 and Technical Point 7.2). Figure 7.11 in Fine Point 7.4 illustrates another failure: no collider path is opened, but conditioning on $`L`$, a descendant of $`A`$, blocks the causal pathway. §7.4 contrasts the **structural approach** (start from the causal DAG, identify common causes, then read sufficient adjustment sets off the diagram) with the **traditional non-graphical approach** that defines a "confounder" by two associational conditions and one on the causal pathway and mandates adjustment for variables meeting them; the latter mis-prescribes adjustment in Figures 7.4 and 7.7 because it defines confounders without sufficient causal knowledge about the sources of confounding. Robins (1997a), further discussed by Greenland-Pearl-Robins (1999), repairs the traditional definition with an exchangeability-anchored condition (Technical Point 7.2); VanderWeele-Shpitser (2013) provide a separate formal definition of confounder (§7.4 sidebar). §7.4 adds that "[g]iven a causal DAG, confounding is an absolute concept whereas confounder is a relative one" — the same variable may be a confounder relative to one adjustment set and not another. On the need for causal knowledge a margin note to §7.4 says that, technically, "investigators do not need structural knowledge. They only need to know a set of variables that guarantees conditional exchangeability" (p. 99). §7.5 introduces **Single-World Intervention Graphs (SWIGs)** — graphs that explicitly include counterfactual nodes by splitting each intervened-on treatment node into its left side (the **natural value of treatment**, inheriting all causal inputs to $`A`$) and its intervened-value right side (the constant $`a`$, inheriting all causal outputs from $`A`$). On the SWIG, under an FFRCISTG model and faithfulness, $`Y^a \perp\!\!\!\perp A \mid L`$ holds iff $`L`$ d-separates $`Y^a`$ from $`A`$ — providing a direct graphical proof of the backdoor correspondence and reconciling the counterfactual and graphical approaches. Per Hernán-Robins, Richardson and Robins (2013) showed that SWIGs overcome some of the shortcomings of earlier twin causal diagrams (Balke and Pearl 1994). §7.6 partitions **confounding-adjustment methods** into (a) **g-methods** ([standardization](../methods/g-formula.md), [IP weighting](../methods/ip-weighting.md), and [g-estimation](../methods/g-estimation.md)) — which deliver population-level or arbitrary-subset causal effects under conditional exchangeability — and (b) **conventional stratification-based methods** (stratification including restriction, and matching) — which deliver within-stratum associations under the same exchangeability assumption; both classes require conditional exchangeability given $`L`$, with g-methods being the methods of choice in settings with time-varying treatments, and therefore time-varying confounders (p. 104; Part III). Methods that do **not** require conditional exchangeability are also surveyed (§7.6, p. 104, and Technical Points 7.3–7.4): **difference-in-differences** with negative outcome controls under additive equi-confounding (Technical Point 7.3; per Hernán-Robins's attribution to Card 1990, Meyer 1995, and Angrist and Krueger 1999 for DID; Abadie 2005 for combining DID with covariate adjustment; Sofer et al. 2016 for equi-confounding generalisation; for general negative-outcome-control introductions, to Lipsitch et al. 2010 and Flanders et al. 2011); **proximal causal inference** with both negative outcome and negative treatment controls, under additional assumptions (Technical Point 7.3; per Hernán-Robins's attribution to Miao et al. 2018 and Cui et al. 2024); **instrumental variable estimation** (Chapter 16 forward-reference); and the **front-door criterion** that identifies $`\Pr[Y^a = 1]`$ via a fully-mediating descendant $`M`$ of $`A`$ that shares no unmeasured causes with $`A`$ or $`Y`$, even when the backdoor adjustment set is unmeasured (Technical Point 7.4; per Hernán-Robins's attribution to Pearl 1995). Fine Point 7.3 introduces **surrogate confounders** — measured proxies for unmeasured common causes — and notes that conditioning on a binary surrogate $`L`$ that is a nondifferentially misclassified version of $`U`$ produces partial blockage of the backdoor path $`A \leftarrow U \to Y`$ under weak conditions (per Hernán-Robins's attribution to Greenland 1980 and Ogburn and VanderWeele 2012). Fine Point 7.1 introduces **signed causal diagrams** for predicting the direction of confounding bias (for Figure 7.1 with dichotomous variables: positive bias when both arrows $`L \to A`$ and $`L \to Y`$ share sign, negative when they differ; the rule may fail in more complex diagrams). Fine Point 7.4 establishes that confounders cannot be descendants of $`A`$ but can be temporally posterior to $`A`$ — topology matters, not time sequence (Rosenbaum 1984 and Robins 1986 §11 are named for non-graphical discussions). The chapter's §7.1 closing paragraph explicitly lists five simplifying assumptions in force throughout: (i) positivity, (ii) consistency, (iii) perfect measurement of all DAG nodes, (iv) no selection nodes / random-sample data (selection nodes are left to Ch 8), and (v) absence of random variability (deferred to Ch 10). Model misspecification is NOT among these five; §7.2 separately supposes that the true causal DAG is known (p. 93). (For the propensity score variant of stratification/matching, see Chapter 15; per Hernán-Robins's attribution to Rosenbaum and Rubin 1983.)

## Background

Chapter 7 is the first chapter of *What If* (Hernán-Robins 2020) in which the graph-theoretic apparatus from Chapter 6 is applied to a specific bias source. The chapter intro defines confounding as "a form of lack of exchangeability between the treated and the untreated" arising from common causes of $`A`$ and $`Y`$; readers of [ch6 §6.5](src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects.md) will recognise this as one of the two causal structures given there for lack of exchangeability (the other — conditioning on a common effect — being Chapter 8's selection bias). The §6.5 cross-reference framing is editorial: ch7 references Figures 6.1 (§7.1) and 6.2 (§7.2) but does not cite §6.5 by name. The opening pedestrians-and-thunderous-noise vignette frames confounding as the practical observational-research problem that distinguishes randomized experiments (where treatment is "assigned by the flip of a coin", so there are no open backdoor paths when assignment is unconditional) from observational studies (where treatment "may be determined by many factors" that may also affect the outcome).

The chapter has two intellectual roots that it weaves together — the **graph-theoretic identification tradition** descending from Pearl (per Hernán-Robins's attribution to Pearl 1995, 2009 for the backdoor criterion) and the **counterfactual-model tradition** descending from Robins (per Hernán-Robins's attribution to Robins 1986, 1987 for FFRCISTG; Robins 1997a, further discussed by Greenland-Pearl-Robins 1999, for the "fix" to the traditional confounder definition). The unifying machinery of the chapter — Single-World Intervention Graphs — unifies the two approaches by explicitly including counterfactual nodes on causal graphs (§7.5); per Hernán-Robins, Richardson and Robins (2013) showed that SWIGs overcome some of the shortcomings of the earlier twin diagrams (Balke and Pearl 1994).

**Paradigm note (low confidence — see frontmatter)**: Chapter 7 is tagged `paradigm: hybrid` consistent with the ch2/ch3/ch4/ch5/ch6/ch11 pattern. The headline new machinery of this chapter — the backdoor criterion (§7.2–§7.3) and SWIGs (§7.5) — is graph-theoretic, with the backdoor criterion proper attributed by Hernán-Robins to Pearl (1995, 2009) (Pearl-paradigm-canonical) and SWIGs attributed by Hernán-Robins to Richardson and Robins (2013) (Robins-school). The underlying counterfactual model is FFRCISTG (per Hernán-Robins's attribution to Robins 1986, 1987), and Technical Point 7.1 makes the FFRCISTG-vs-NPSEM-IE distinction load-bearing for the bidirectionality of the backdoor↔exchangeability correspondence. The vault's `chapter-manifest.yaml` provisionally classifies ch7 as `paradigm_tentative: Pearl` ("backdoor + SWIGs (Richardson) — Pearl-paradigm-dominant"), but the manifest itself flags that "paradigm_tentative is initial inference only — to be revisited per chapter at Tier 2 review". The five-question mantra (CLAUDE.md §Workflow) caps `confidence_in_my_understanding` at `low` because (i) the chapter is genuinely paradigm-blended — backdoor is Pearl-canonical but SWIG is Richardson-Robins, and the textbook's FFRCISTG-vs-NPSEM-IE distinction in Technical Point 7.1 is consequential for which direction of the backdoor correspondence holds, (ii) the `hybrid` tag remains a vault-wide convention judgment call (deferred to Phase 1 per the ch2/ch3/ch11 Gate-deferral pattern and the ch4/ch5/ch6 conservative continuation), and (iii) the chapter-manifest's `paradigm_tentative` is itself flagged as pre-Tier-2 inference. The decision to depart from the manifest's `Pearl` tentative classification and inherit ch6's `hybrid` is recorded here for Tier 2 review.

**Estimand note (low confidence)**: Chapter 7 does not estimate a particular effect — it develops the identification machinery (backdoor criterion + SWIG d-separation reading) that allows subsequent chapters to identify the **average causal effect** $`\Pr[Y^{a=1} = 1] - \Pr[Y^{a=0} = 1]`$ from observational data. The §7.6 partition of adjustment methods is organised around effects in the population or any subset of it (g-methods) vs within-stratum conditional effect (conventional stratification-based methods); §7.2's formula $`\sum_l E[Y \mid L = l, A = 1] \Pr[L = l] - \sum_l E[Y \mid L = l, A = 0] \Pr[L = l]`$ is explicitly an ATE expression under conditional exchangeability. The page is tagged `estimand: ATE` accordingly; CATE-by-$`L`$ targets are implicit in the stratification-based methods discussion. Technical Point 7.3 additionally identifies the **effect in the treated** (ATT, $`E[Y^1 - Y^0 \mid A = 1]`$) via the difference-in-differences formula under additive equi-confounding — a secondary estimand surface within the chapter, subordinate to its primary ATE identification target. Hedging via `confidence_in_my_understanding: low` follows the Gate-deferral pattern.

## Methods

Chapter 7 is a methodological chapter rather than an empirical study; the page's `Methods` section describes the **graphical-and-counterfactual machinery** the chapter develops and the **family of confounding-adjustment estimators** the chapter classifies.

### Definitions (§7.1)

- **Confounding** — the bias for the causal effect of $`A`$ on $`Y`$ due to **common causes** of $`A`$ and $`Y`$ (i.e., presence of a shared ancestor inducing an open backdoor path). Structural definition; depends only on the causal DAG.
- **Backdoor path** (margin sidebar to §7.1) — a noncausal path between $`A`$ and $`Y`$ that remains even after removing all arrows pointing **from** $`A`$ to its descendants; equivalently, a path with an arrowhead **into** $`A`$.
- **Confounding-by-indication** / **channeling** (§7.1 clinical-decision example) — confounding in pharmacoepidemiology where the indication for treatment is itself a risk factor for the disease; "channeling" is often reserved for the bias created by patient risk factors that encourage doctors to use a certain drug within a class.
- **Linkage disequilibrium** / **population stratification** (§7.1 genetic-factors example; the latter term is often reserved for studies in a mixture of ethnic groups) — the genetic-epidemiology realisation of the same Figure-7.3 confounding structure with $`U`$ = ethnicity or other factors that result in linkage of DNA sequences.
- **Reverse causation** (§7.1 lifestyle example) — the special case where the unmeasured common cause $`U`$ is subclinical disease affecting both lifestyle $`A`$ and clinical disease $`Y`$ (ch7 §7.1: "[t]his form of confounding is often referred to as reverse causation when $`L`$ is unknown").

The chapter assumes throughout §7.1–§7.6 that "positivity and consistency hold, that all nodes in the causal diagrams are perfectly measured", that the data are a random sample with no selection nodes, and that random variability is absent (§7.1 closing paragraph); the assumption that the chosen diagram is the true causal DAG is introduced separately in §7.2. Selection nodes and mismeasured nodes are left to Chapters 8 and 9.

### Identification machinery (§7.2–§7.3, §7.5)

**Sufficient set for confounding adjustment.** A set $`L`$ of measured non-descendants of $`A`$ is a *sufficient set for confounding adjustment* when conditioning on $`L`$ blocks all backdoor paths from $`A`$ to $`Y`$ — equivalently, when the treated and untreated are exchangeable within levels of $`L`$ ($`Y^a \perp\!\!\!\perp A \mid L`$).

**Backdoor criterion (Pearl 1995, 2009, per Hernán-Robins's attribution).** A set $`L`$ satisfies the backdoor criterion if (i) all backdoor paths between $`A`$ and $`Y`$ are blocked by conditioning on $`L`$, and (ii) $`L`$ contains no descendants of $`A`$. Under faithfulness, an FFRCISTG model implies the *bidirectional* equivalence: $`Y^a \perp\!\!\!\perp A \mid L`$ ⇔ $`L`$ satisfies the backdoor criterion (Technical Point 7.1). Without faithfulness, only the *forward* direction (backdoor ⇒ exchangeability) is guaranteed under FFRCISTG; separately, under NPSEM-IE, conditional exchangeability can hold even when the backdoor criterion does not (Technical Point 7.1's $`A \to L`$, $`A \to Y`$ example) — i.e., the reverse direction (exchangeability ⇒ backdoor) fails for a distinct, model-level reason.

**SWIG (Single-World Intervention Graph; Richardson-Robins 2013, per Hernán-Robins's attribution).** A graph that depicts the counterfactual world induced by a single intervention $`A = a`$ by splitting the treatment node into a **left side** (the *natural value of treatment*, $`A`$, inheriting all causal inputs) and a **right side** (the constant intervened value $`a`$, inheriting all causal outputs); non-descendants of $`A`$ are, under faithfulness, unaffected by the intervention and retain their factual labels; descendants of $`A`$ become counterfactual (e.g., $`Y^a`$, $`L^a`$). On the SWIG, under an FFRCISTG model and faithfulness, $`Y^a \perp\!\!\!\perp A \mid L`$ iff $`L`$ d-separates $`Y^a`$ from $`A`$ — this is the graphical proof of the backdoor↔exchangeability correspondence. The chapter notes that "[u]nder an FFRCISTG model, it can be shown that d-separation also implies statistical independence on the SWIG" (§7.5 sidebar) and that arrows from $`a`$ to its descendants in the SWIG are a notational convenience for tracking variables directly affected by $`A`$ in the original DAG (§7.5 closing sidebar).

### Structural vs traditional confounder definition (§7.4)

The **traditional non-graphical definition** of a confounder requires (1) association with the treatment, (2) association with the outcome conditional on the treatment (often replaced by "in the untreated"), and (3) not lying on the causal pathway between treatment and outcome. §7.4 shows that this definition mis-prescribes adjustment in Figure 7.4 (where conditioning on $`L`$ opens an M-bias collider path) and Figure 7.7 (where conditioning on $`L`$ opens a collider path, inducing selection bias rather than removing confounding). A follower of the traditional approach might replace condition (2) with the structural condition "(2) it is a cause of the outcome" — but this then fails Figure 7.2, where $`L`$ shares the unmeasured ancestor $`U`$ with $`Y`$ but is not itself a cause of $`Y`$, yet adjustment for $`L`$ does block the backdoor path. Technical Point 7.2 records the repair proposed by Robins (1997a) and further discussed by Greenland-Pearl-Robins (1999): replace condition (3) with an exchangeability-anchored condition that effectively rules out causal-pathway membership; replace conditions (1) and (2) with a condition on the decomposition of $`U`$ into disjoint $`U_1`$ and $`U_2`$, tied to within-stratum independence. VanderWeele and Shpitser (2013) propose a separate formal definition (§7.4 sidebar).

The §7.4 observation — "[g]iven a causal DAG, confounding is an absolute concept whereas confounder is a relative one" — captures why the relative concept "confounder" is intrinsically tied to the chosen adjustment set: $`L`$ may be a confounder when $`U`$ is unmeasured, but cease to be one if $`U`$ is later measured and used to block the same backdoor path.

### Confounding-adjustment methods (§7.6)

The chapter partitions methods for adjusting for measured confounders $`L`$ into two classes, then surveys methods that bypass conditional exchangeability:

**Methods requiring conditional exchangeability given $`L`$**:

- **G-methods** — [standardization](../methods/g-formula.md) (parametric g-formula; Part II), [IP weighting](../methods/ip-weighting.md) (of [marginal structural models](../methods/marginal-structural-models.md); Part II), and [g-estimation](../methods/g-estimation.md) (of nested structural models; Part II). G-methods recover the population-level ATE $`E[Y^{a=1}] - E[Y^{a=0}]`$ or any subset's ATE; the chapter notes (§7.6, p. 104) that in settings with time-varying treatments, and therefore time-varying confounders, g-methods are the methods of choice because conventional stratification-based methods may result in selection bias in that regime (Part III, Ch 20).
- **Conventional stratification-based methods** — stratification (including restriction) and matching; outcome regression is the model-based extension of stratification (Part II). These methods recover within-$`L`$-stratum $`A`$–$`Y`$ associations under conditional exchangeability.
- **Propensity-score variants** — a common variation replaces each individual's $`L`$ with the estimated $`\Pr[A = 1 \mid L]`$ (the [propensity score](../methods/propensity-score.md); per Hernán-Robins's attribution to Rosenbaum and Rubin 1983); Chapter 15 has the full treatment.

The chapter offers a structural intuition for the distinction (§7.6): standardization and IP weighting delete the arrow $`L \to A`$ (IP weighting by creating a pseudo-population in which $`A \perp\!\!\!\perp L`$), whereas conventional methods based on stratification "compute the conditional effect in a subset of the observed population, which is represented by adding a selection box".

**Methods NOT requiring conditional exchangeability**:

- **Difference-in-differences** with a negative outcome control $`C`$: the outcome is measured both pre- and post-treatment, or at least $`C`$ and $`Y`$ are measured on the same scale (Technical Point 7.3; per Hernán-Robins's attribution to Card 1990, Meyer 1995, Angrist and Krueger 1999). Under the additive equi-confounding assumption $`E[Y^0 \mid A = 1] - E[Y^0 \mid A = 0] = E[C \mid A = 1] - E[C \mid A = 0]`$, the effect in the treated is $`E[Y^1 - Y^0 \mid A = 1] = (E[Y \mid A = 1] - E[Y \mid A = 0]) - (E[C \mid A = 1] - E[C \mid A = 0])`$. Sofer et al. (2016) extend to different scales and weaker equi-confounding (per Hernán-Robins's attribution); Abadie (2005) is cited for the combination with adjustment for measured covariates, and Lipsitch et al. (2010) and Flanders et al. (2011) for a general introduction to the use of negative outcome controls to detect confounding (per Hernán-Robins's attribution).
- **Proximal causal inference** with both a negative outcome control $`C`$ and a negative treatment control $`Z`$, when $`U`$, $`C`$, $`Z`$ are discrete and $`C`$, $`Z`$ have at least as many levels as $`U`$ — the causal effect "will quite generally be identified", nonparametrically and in the presence of unmeasured $`U`$, under additional assumptions (Technical Point 7.3; per Hernán-Robins's attribution to Miao et al. 2018 and Cui et al. 2024).
- **Instrumental variable estimation** — Chapter 16 forward-reference.
- **Front-door criterion** (Technical Point 7.4; per Hernán-Robins's attribution to Pearl 1995). When the treatment $`A`$ and outcome $`Y`$ share an unmeasured cause $`U`$, and there is a variable $`M`$ that fully mediates the effect of $`A`$ on $`Y`$ and shares no unmeasured causes with either $`A`$ or $`Y`$, then $`\Pr[Y^a = 1]`$ is identified via the front-door formula $`\sum_m \Pr[M = m \mid A = a] \sum_{a'} \Pr[Y = 1 \mid M = m, A = a'] \Pr[A = a']`$. Technical Point 7.4 gives a proof that reads independencies off a SWIG under the joint intervention setting $`A = a, M = m`$ and off a SWIG under an intervention on $`M`$ alone; it requires well-defined counterfactual outcomes $`Y^m`$ under interventions on $`M`$. The textbook notes that Pearl often uses the term "backdoor formula" for what it itself calls standardization or "the point treatment g-formula" (per Hernán-Robins's attribution to Robins 1986).

The §7.6 statement "[t]he choice of adjustment method will depend on which unverifiable assumptions—either conditional exchangeability or the alternative conditions—are believed more likely to hold in a particular setting" frames the chapter's epistemic stance: all adjustment methods rest on unverifiable assumptions.

### Surrogate confounders (Fine Point 7.3)

When the unmeasured common cause $`U`$ has a measured proxy $`L`$ (e.g., income $`L`$ as proxy for socioeconomic status $`U`$ in the physical-activity-and-cardiovascular-disease example), adjusting for $`L`$ may indirectly adjust for some of the confounding caused by $`U`$ even though $`L`$ is not on the backdoor path $`A \leftarrow U \to Y`$ — Fine Point 7.3 notes that partial blockage of that path occurs for the special case in which $`L`$ is **binary and a nondifferentially misclassified (per ch9) version of $`U`$**, under some weak conditions (per Hernán-Robins's attribution to Greenland 1980 and Ogburn and VanderWeele 2012). The chapter calls measuring as many surrogate confounders as possible and adjusting for all of them "[a] possible strategy" and refers to Chapter 18 for discussion.

### Direction of confounding bias (Fine Point 7.1)

Signed causal diagrams predict the direction of bias from confounding: assign $`+/-`$ to each arrow $`L \to A`$ and $`L \to Y`$ per the sign of the corresponding average causal effect; **same-sign** arrows produce **positive bias** (effect estimate biased upwards without adjustment); **opposite-sign** arrows produce **negative bias**. The heart-transplant + cigarette-smoking worked example supposes that adjustment moves the unadjusted risk ratio upwards, say from $`0.6`$ to $`0.7`$ (i.e., lack of adjustment exaggerated the beneficial average causal effect of heart transplant). The chapter cautions that this simple sign-tracking rule may fail in more complex causal diagrams or when the variables are not dichotomous (Fine Point 7.1; per Hernán-Robins's attribution to VanderWeele, Hernán, and Robins 2008).

### Confounders are NOT descendants but CAN be in the future of treatment (Fine Point 7.4)

The chapter records (Fine Point 7.4, which names Rosenbaum 1984 and Robins 1986 §11 for non-graphical discussions) that what disqualifies $`L`$ as a valid confounding-adjustment variable is being a **descendant of $`A`$ on the causal diagram**, not being **temporally posterior to $`A`$**. Figure 7.11 + the corresponding SWIG (Figure 7.12) make this concrete: a descendant $`L`$ of $`A`$ that blocks all backdoor paths still fails to identify the ATE because conditioning on $`L`$ blocks the causal pathway from $`A`$ to $`Y`$. The SWIG verifies the failure: conditional exchangeability given $`L`$ cannot be read off it (the factual $`L`$ does not appear on the SWIG; only the counterfactual $`L^a`$ does, and $`Y^a \perp\!\!\!\perp A \mid L^a`$ is not the same condition).

## Identification

Chapter 7 establishes the central identification result that the rest of the textbook (Part II onwards) operationalises:

**Backdoor identification theorem (per Hernán-Robins's reading of Pearl 1995, 2009; this direction does not need faithfulness)**: if the analyst can specify a set $`L`$ of measured non-descendants of $`A`$ that blocks all backdoor paths from $`A`$ to $`Y`$, then $`\Pr[Y^a = y]`$ is identified from the observed data distribution by the standardization formula

```math
\Pr[Y^a = y] = \sum_l \Pr[Y = y \mid A = a, L = l] \, \Pr[L = l].
```

Standardization and IP weighting expressions are derived in Chapter 2 (Sections 2.4–2.5); conditional causal effects via stratification and matching in Chapter 4 (Sections 4.4–4.5). Part II develops model-based extensions. The identification assumptions invoked are:

1. **Conditional exchangeability**: $`Y^a \perp\!\!\!\perp A \mid L`$ — operationalised graphically via the backdoor criterion.
2. **Positivity**: $`\Pr[A = a \mid L = l] > 0`$ for all $`l`$ in the support of $`L`$ (assumed throughout the chapter per the end of §7.1).
3. **Consistency**: $`Y = Y^a`$ when $`A = a`$ (assumed throughout per the end of §7.1; [editorial cross-reference: consequences explored in Chapter 3 and Fine Point 6.4 from Chapter 6]).
4. **Faithfulness**: the joint distribution's independencies are exactly those implied by the causal DAG (assumed unless stated otherwise, per Technical Point 7.1; needed for the step from conditional exchangeability to the backdoor criterion, not for the formula above).
5. **FFRCISTG causal model** (vs the more restrictive NPSEM-IE): the underlying counterfactual model assumed by *What If* unless stated otherwise (Technical Point 7.1; per Hernán-Robins's attribution to Robins 1986, 1987; the NPSEM-IE alternative requires cross-world counterfactual independencies that "can never be verified, even in principle, by any randomized experiment").

**Bidirectionality caveat**: under NPSEM-IE, conditional exchangeability can hold even when the backdoor criterion does not (Technical Point 7.1 example: a DAG with arrows $`A \to L`$ and $`A \to Y`$). The book returns to this issue in Chapter 23; it does not affect routine application of the backdoor criterion in this textbook (which assumes FFRCISTG).

**Alternative identification routes** (named in §7.6; all but instrumental variables are set out in Technical Points 7.3–7.4) abandon conditional exchangeability in favour of other unverifiable assumptions: difference-in-differences with negative controls (additive equi-confounding); proximal causal inference (negative outcome and treatment controls); instrumental variables (Chapter 16); front-door criterion (full mediation + no unmeasured shared cause for $`A`$ and $`M`$ or for $`M`$ and $`Y`$).

## Results

Chapter 7 is a methodological / conceptual chapter and reports no empirical effect estimates; results take the form of structural propositions and worked figure-by-figure examples rather than numerical findings.

The substantive "results" of the chapter are the propositions stated and worked through in §7.2–§7.5:

1. **§7.2**: backdoor criterion satisfaction is the graph-language equivalent of conditional exchangeability under faithfulness + FFRCISTG (Technical Point 7.1 states the conditions; §7.5's SWIG argument gives the proof).
2. **§7.3 worked example (Figure 7.4)**: conditioning on an M-bias collider $`L`$ when no confounding exists induces selection bias — adjustment for a non-confounder can introduce bias rather than remove it. Figure 7.7 reinforces the same selection-bias lesson via another collider-class configuration (ch7 §7.4 and Technical Point 7.2 group Figures 7.4 and 7.7 together); Fine Point 7.4 (Figure 7.11) treats another failure, conditioning on a descendant of $`A`$ that blocks the causal pathway without opening a collider path.
3. **§7.4 worked example (Figures 7.1–7.4 and 7.7)**: the traditional non-graphical definition of confounder mandates adjustment for $`L`$ in Figure 7.4 (because $`L`$ is associated with $`A`$ via shared cause $`U_2`$, associated with $`Y`$ given $`A`$ via shared cause $`U_1`$, and not on the $`A`$-$`Y`$ causal pathway) even though structural confounding does not exist. With Figure 7.7, this example carries the chapter's broader argument against association-based confounder definitions.
4. **§7.5 worked example (Figures 7.4 and 7.10)**: marginal exchangeability $`Y^a \perp\!\!\!\perp A`$ holds on the SWIG (all paths between $`Y^a`$ and $`A`$ are blocked without conditioning on $`L`$); conditional exchangeability $`Y^a \perp\!\!\!\perp A \mid L`$ does NOT hold (the path $`Y^a \leftarrow U_1 \to L \leftarrow U_2 \to A`$ is opened when conditioning on the collider $`L`$). This SWIG-level reading directly explains why the marginal $`A`$-$`Y`$ association is causal but the within-$`L`$-stratum association is not.
5. **Fine Point 7.1 worked example (heart transplant + cigarette smoking)**: the unadjusted risk ratio 0.6 moves to, say, 0.7 after adjustment, illustrating negative (downward) bias from opposite-sign $`L \to A`$ and $`L \to Y`$ arrows. This numeric example is for instructional purposes only — Hernán-Robins do not report it as empirical findings, and lint check 5 (quantitative fidelity) need not preserve this as actual results.

The chapter does not have empirical Results in the methodological-paper sense; the substantive "results" are the identification correspondence (§7.2–§7.5) and the methods classification (§7.6).

## Figures

> The figures of this book are not shown in this public edition, out of respect for the copyright of its authors and publisher. The captions are kept, and the figures can be seen in [the book itself](https://miguelhernan.org/whatifbook).

The chapter PDF used here prints none of the book's title, its authors, its year (2020, as in the citation key) or the web address in the frontmatter.

### Figure 7.1 (page 1)
*Figure 7.1. Source: Hernán & Robins (2020), What If Ch7 Confounding, p.91.* (figure not shown)

### Figure 7.2 (page 2)
*Figure 7.2. Source: Hernán & Robins (2020), What If Ch7 Confounding, p.92.* (figure not shown)

### Figure 7.3 (page 2)
*Figure 7.3. Source: Hernán & Robins (2020), What If Ch7 Confounding, p.92.* (figure not shown)

### Figure 7.4 (page 5)
*Figure 7.4. Source: Hernán & Robins (2020), What If Ch7 Confounding, p.95.* (figure not shown)

### Figure 7.5 (page 7)
*Figure 7.5. Source: Hernán & Robins (2020), What If Ch7 Confounding, p.97.* (figure not shown)

### Figure 7.6 (page 7)
*Figure 7.6. Source: Hernán & Robins (2020), What If Ch7 Confounding, p.97.* (figure not shown)

### Figure 7.7 (page 9)
*Figure 7.7. Source: Hernán & Robins (2020), What If Ch7 Confounding, p.99.* (figure not shown)

### Figure 7.8 (page 9)
*Figure 7.8. Source: Hernán & Robins (2020), What If Ch7 Confounding, p.99.* (figure not shown)

### Figure 7.9 (page 12)
*Figure 7.9. Source: Hernán & Robins (2020), What If Ch7 Confounding, p.102.* (figure not shown)

### Figure 7.10 (page 12)
*Figure 7.10. Source: Hernán & Robins (2020), What If Ch7 Confounding, p.102.* (figure not shown)

### Figure 7.11 (page 12)
*Figure 7.11. Source: Hernán & Robins (2020), What If Ch7 Confounding, p.102.* (figure not shown)

### Figure 7.12 (page 13)
*Figure 7.12. Source: Hernán & Robins (2020), What If Ch7 Confounding, p.103.* (figure not shown)

### Figure 7.13 (page 14)
*Figure 7.13. Source: Hernán & Robins (2020), What If Ch7 Confounding, p.104.* (figure not shown)

### Figure 7.14 (page 15)
*Figure 7.14. Source: Hernán & Robins (2020), What If Ch7 Confounding, p.105.* (figure not shown)

### Figure 7.15 (page 15)
*Figure 7.15. Source: Hernán & Robins (2020), What If Ch7 Confounding, p.105.* (figure not shown)

## Limitations

Chapter 7 acknowledges several limitations of the structural framework it develops and the methods it surveys:

1. **Without randomization, identification rests on unverifiable assumptions** (§7.6): conditional exchangeability is unverifiable from observed data alone, and alternative methods (difference-in-differences, IV, proximal, front-door) substitute different unverifiable assumptions rather than dispense with them. Choosing between methods is choosing which assumption to trust in context.
2. **The structural approach requires a priori causal knowledge** (§7.4): the researcher must specify a causal DAG that includes all causes, measured and unmeasured, shared by $`A`$ and $`Y`$ (p. 98) — there is "no guarantee that the researchers' causal DAG is correct", and "it is possible that, contrary to the researchers' beliefs, their chosen set of adjustment variables fails to eliminate confounding or introduces selection bias". The structural approach's two argued advantages are (a) preventing inconsistencies between beliefs and adjustment actions, and (b) making assumptions explicit and therefore criticisable.
3. **The backdoor criterion does not quantify residual confounding** (§7.2 closing): "unmeasured confounding is not an 'all or nothing' issue". An unblocked backdoor path may be weak (e.g., if $`L`$ does not have a large effect on either $`A`$ or $`Y`$) and induce little bias; or several strong backdoor paths may induce bias in opposite directions and result in weak net bias. Signed causal diagrams (Fine Point 7.1) help with direction but not magnitude.
4. **The criticism that inferences "may be incorrect because of potential confounding" is non-informative by itself** (§7.6, p. 104): any observational study's findings *may* be confounded — restating this is a logical statement, not a scientific one. Substantive critique needs something specific, for example contradictory evidence or a named common cause "through which a backdoor path may remain open"; after the latter the burden is again the analyst's, to adjust or, if data on that cause cannot be obtained, to run a sensitivity analysis.
5. **Surrogate confounders can be used to reduce confounding, not to eliminate it** (Fine Point 7.3): adjusting for $`L`$ as a proxy for unmeasured $`U`$ "could never completely eliminate confounding" unless $`L`$ is perfectly correlated with $`U`$.
6. **Difference-in-differences requires additive equi-confounding plus measurement of the outcome both pre- and post-treatment** — or at least that the true outcome $`Y`$ and negative control outcome $`C`$ are measured on the same scale (Technical Point 7.3). Sofer et al. (2016) extensions allow $`Y`$ and $`C`$ to be on different scales and rely on weaker equi-confounding versions, but do not eliminate the equi-confounding family of assumptions entirely.
7. **Selection of individuals into the data (Chapter 8) and measurement error (Chapter 9) are excluded from this chapter's scope** by assumption: the data are a random sample from the population of interest, and all nodes are perfectly measured (§7.1). Selection bias from adjusting for a common effect is treated here (Figures 7.4, 7.5 and 7.7).

## Connections

Concepts on the wiki this chapter [confounding](../concepts/confounding.md) (grounds) or that ground this chapter:

- [confounding](../concepts/confounding.md) — chapter's central topic.
- [d-separation](../concepts/d-separation.md) — Chapter 6 prerequisite; backdoor criterion is a special application.
- faithfulness — Chapter 6 assumption; required for the bidirectional backdoor↔exchangeability correspondence.
- [collider](../concepts/collider.md) — M-bias example in Figure 7.4 + Figure 7.7 illustrates collider stratification bias.
- [propensity-score](../methods/propensity-score.md) — §7.6 sidebar; Chapter 15 full treatment.
- surrogate-confounder — Fine Point 7.3 + Chapter 18 forward-reference.

Assumptions:

- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — backdoor identification rests on $`Y^a \perp\!\!\!\perp A \mid L`$.
- [positivity](../assumptions/positivity.md) (assumes) — §7.1 chapter-intro assumption + Chapter 12 (IP weighting) elaboration.
- [consistency](../assumptions/consistency.md) (assumes) — §7.1 chapter-intro assumption + Chapter 3 + Fine Point 6.4 elaboration.
- faithfulness (assumes) — Chapter 6 + Technical Point 7.1.

Methods:

- [g-formula](../methods/g-formula.md) — §7.6 g-method (Part II).
- [ip-weighting](../methods/ip-weighting.md) — §7.6 g-method (Part II).
- [g-estimation](../methods/g-estimation.md) — §7.6 g-method (Part II).
- [marginal-structural-models](../methods/marginal-structural-models.md) — §7.6 IP-weighting target model (Part II).
- [instrumental-variable-estimation](../methods/instrumental-variable-estimation.md) — §7.6 alternative-assumption method (Chapter 16).
- difference-in-differences — Technical Point 7.3 alternative-assumption method.
- proximal-causal-inference — Technical Point 7.3 alternative-assumption method.
- front-door-criterion — Technical Point 7.4 alternative-assumption method.
- [propensity-score](../methods/propensity-score.md) — §7.6 sidebar (Chapter 15).

Estimands:

- [ate](../estimands/ate.md) — chapter's identification target.

Related source pages:

- [src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects](src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects.md) — graphical apparatus prerequisite; same DAG/d-separation machinery.
- [src-hernan-2020-what-if-ch5-interaction](src-hernan-2020-what-if-ch5-interaction.md) — interaction, the joint effect of two or more treatments.
- [src-hernan-2020-what-if-ch4-effect-modification](src-hernan-2020-what-if-ch4-effect-modification.md) — effect modification; stratification and matching as forms of adjustment (Sections 4.4 and 4.5).
- [src-hernan-2020-what-if-ch3-observational-studies](src-hernan-2020-what-if-ch3-observational-studies.md) — observational-study confounding contextualisation.
- [src-hernan-2020-what-if-ch2-randomized-experiments](src-hernan-2020-what-if-ch2-randomized-experiments.md) — randomisation as the confounding-elimination benchmark.

## Common confusions

Per CLAUDE.md §Disambiguation Dictionary (canonical paired-concept reference) and Tier 1 Q4 requirement:

- **Confounding vs selection bias** ([Disambiguation row 7](../../_meta/constitution/disambiguation-dictionary.md#row-7)) — both are exchangeability violations, but confounding arises from *common causes* (open backdoor path; §7.5 graphical signature) whereas selection bias arises from *conditioning on a common effect* (collider stratification; Chapter 8). §7.4 Figure 7.4 + Figure 7.7 are direct examples where the traditional confounder definition mistakes selection-bias-inducing adjustment for confounding-adjustment.
- **Conditional exchangeability vs no unmeasured confounding** ([Disambiguation row 1](../../_meta/constitution/disambiguation-dictionary.md#row-1)) — operationally equivalent under potential outcomes, in that row's words; this chapter says "[f]or brevity" that there is no unmeasured confounding when a subset $`L`$ of measured non-descendants of $`A`$ suffices to block all backdoor paths (p. 94). Per Disambiguation row 1, "conditional exchangeability" is the Hernán-Robins / Greenland phrasing and "no unmeasured confounding" is the Rubin phrasing — this chapter sits in the Hernán-Robins tradition and uses both surface forms.
- **Confounding (absolute) vs confounder (relative)** (§7.4) — confounding is a property of the DAG; a confounder is a variable's role relative to a particular adjustment set. The same $`L`$ can be a confounder when $`U`$ is unmeasured and a non-confounder when $`U`$ is measured and used to block the backdoor.
- **Backdoor criterion vs structural confounding** — the backdoor criterion is the *test* for whether a candidate adjustment set suffices; structural confounding is the *condition* that requires adjustment in the first place. Both depend on the DAG.
- **d-separation vs statistical independence** ([Disambiguation row 9](../../_meta/constitution/disambiguation-dictionary.md#row-9)) — d-separation is a graphical (purely topological) criterion; statistical independence is a property of the joint distribution. Under an FFRCISTG model, d-separation on the SWIG also implies statistical independence between counterfactual and factual nodes (Y^a ⊥⊥ A | L) (§7.5 sidebar).
- **Traditional vs structural confounder definition** (§7.4) — the traditional definition uses two associational conditions and one on the causal pathway; the structural approach starts by identifying the common causes of treatment and outcome on the DAG and then identifies a sufficient set of adjustment variables: measured non-descendants of $`A`$ that block all backdoor paths. The chapter argues for the structural approach over the traditional one (the Robins 1997a "fix" in Technical Point 7.2, further discussed by Greenland-Pearl-Robins 1999, is presented as exchangeability-anchoring, not as a return to the associational form).
- **FFRCISTG vs NPSEM-IE** (Technical Point 7.1) — both are non-parametric structural-equation causal models, but NPSEM-IE additionally assumes cross-world counterfactual independencies that no randomized experiment can verify. The bidirectionality of the backdoor↔exchangeability correspondence holds under FFRCISTG and faithfulness (which the textbook assumes unless stated otherwise) but not under NPSEM-IE.
- **Confounder vs effect modifier** (§7.4 for the confounder, Chapter 4 for the effect modifier) — a confounder (per §7.4) is a variable needed to block a backdoor path from $`A`$ to $`Y`$, given the variables already included in the adjustment set; an effect modifier is a variable across whose levels the causal effect varies. The same variable can be both, neither, or only one. (Per §7.4, attempts to define confounding by a change in estimates "have been long abandoned".)
- **ATE vs ATT** ([Disambiguation row 2](../../_meta/constitution/disambiguation-dictionary.md#row-2)) — this chapter primarily identifies the ATE ($`E[Y^{a=1}] - E[Y^{a=0}]`$; §7.2 standardization, §7.6 g-methods); Technical Point 7.3's difference-in-differences instead identifies, under additive equi-confounding, the ATT (effect in the treated, $`E[Y^1 - Y^0 \mid A = 1]`$). Readers should track which estimand each §7.6 method targets — g-methods recover the ATE in the population or in any subset of it; conventional stratification recovers within-$`L`$-stratum CATE; DID recovers the ATT.
- **Conditional vs marginal effect measure** ([Disambiguation row 11](../../_meta/constitution/disambiguation-dictionary.md#row-11)) — the §7.6 partition is largely organised around this distinction: g-methods (standardization, IP weighting, g-estimation) recover marginal effects in the population or any subset of it; conventional stratification-based methods (stratification, restriction, matching) recover within-stratum (conditional) effects. Both classes require conditional exchangeability given $`L`$, but they need not target the same estimand.

## Quotes

Direct verbatim quotes (page numbers refer to the book; pdf-page mapping per `chapter-manifest.yaml` offset = +9):

> "Confounding is often viewed as the main shortcoming of observational studies. In the presence of confounding, the old adage 'association is not causation' holds even if the study population is arbitrarily large. This chapter provides a definition of confounding and reviews the methods to adjust for it." — chapter introduction

> "In a causal DAG, a backdoor path is a noncausal path between treatment and outcome that remains even if all arrows pointing from treatment to other variables (the descendants of treatment) are removed. That is, the path has an arrow pointing into treatment." — §7.1 margin sidebar

> "We say that a set L of measured non-descendants of A is a sufficient set for confounding adjustment when conditioning on L blocks all backdoor paths—that is, the treated and the untreated are exchangeable within levels of L." — §7.2

> "In this book we always assume an FFRCISTG model and faithfulness, unless stated otherwise." — Technical Point 7.1

> "Given a causal DAG, confounding is an absolute concept whereas confounder is a relative one." — §7.4

> "[A] SWIG is a graph that represents a counterfactual world created by a single intervention. In contrast, the variables on a standard causal diagram represent the actual world. A SWIG can then be viewed as a function that transforms a given causal diagram under a given intervention." — §7.5

> "The choice of adjustment method will depend on which unverifiable assumptions—either conditional exchangeability or the alternative conditions—are believed more likely to hold in a particular setting." — §7.6

> "His criticism is noninformative because he simply restated a characteristic of observational research that you and the critic already knew before the study was conducted." — §7.6, p. 104 (on non-substantive criticism of observational findings)

## Open Questions

- **Q1**: Where does the line between Figure 7.4 ("M-bias" structure, no confounding, conditioning on $`L`$ harms) and Figure 7.8 (surrogate confounder $`L`$ for unmeasured $`U`$, conditioning on $`L`$ helps) sit in practice? Both have $`L`$ as a non-cause of $`Y`$; both have $`L`$ associated with $`A`$ via shared ancestor and $`L`$ associated with $`Y`$ via shared ancestor — but in 7.4 these are *different* shared ancestors ($`U_1`$, $`U_2`$), whereas in 7.8 they are the *same* unmeasured cause $`U`$. The chapter recommends adjustment for surrogate confounders (Fine Point 7.3) but warns against adjustment for M-bias colliders (§7.4 + §7.5 SWIG argument). When subject-matter knowledge is insufficient to tell which structure obtains, what's the prudent default?
- **Q2**: How does the FFRCISTG-vs-NPSEM-IE distinction (Technical Point 7.1) play out in standard observational-research practice when the analyst is implicitly working with neither model explicitly? The chapter notes Chapter 23 returns to this.
- **Q3**: Section 7.6 argues that saying that a study may be confounded is a non-informative criticism. In practice, peer review often makes exactly this complaint without specifying which backdoor path is open. What's the most diplomatic way to redirect such a critique to the substantive question (cite the specific suspected confounder, or acknowledge limitations + run a sensitivity analysis)?
- **Q4**: Is the manifest's `paradigm_tentative: Pearl` classification or this page's `paradigm: hybrid` the better Tier-2 promotion target? Argument for hybrid: SWIG is Richardson-Robins, FFRCISTG is Robins-school, and Technical Point 7.1 makes the model-choice load-bearing. Argument for Pearl: the headline new machinery (backdoor + SWIG-as-graphical-tool) is graph-theoretic and the user-authored manifest pre-classifies it as Pearl-dominant. Defer to Tier 2.

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-09: Figure-fidelity fixes from the vault-wide confirming audit (AI-side figure QC) — corrected figure-caption attribution to credit co-author Robins (15 captions). Substantive layer unchanged → status `audit-passed` preserved. Verification ladder: L3.
- 2026-06-10 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 8 fixes applied across two passes: manifest source_pdf corrected from stale worktree path to vault-relative `raw/` path (CH7-D7-01); added omitted VanderWeele-Hernan-Robins 2008 citation for signed diagrams (CH7-D6-01); removed false exclusivity word "only" in surrogate-confounder Fine Point 7.3 (CH7-D3-04); bracketed editorial cross-reference in consistency assumption (CH7-D3-05); replaced imprecise "Chapters 2-5" bundle with specific ch2/ch4 section refs (CH7-D3-06); aligned "can introduce" to PDF's "may result in" (CH7-D3-03); corrected tag NPSEM to NPSEM-IE per PDF usage (CH7-D9-01); replaced editorial embellishment "establishes rigorously" with source-faithful "notes" in surrogate-confounder Fine Point 7.3 description (CH7-D3-01); residual fixes: resolved "measured confounder L … unknown" contradiction in reverse-causation definition (CH7-CONF-02) + log consolidation (CH7-CONF-01) in confirming round. Status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-12 — Cross-model check-triage-fix gate (`/cross-verify`, v2.4 `audit-passed → ai-verified`; verifier codex(gpt-5.5), 82k extract → 2 chunks). Round 1 caught 1 genuine fidelity error, fixed: `## Methods` §7.4 sentence mislabelled **Figure 7.7** as "where $`L`$ is a descendant of $`A`$ so adjustment is doubly inappropriate" → corrected to "where conditioning on $`L`$ opens a collider path, inducing selection bias rather than removing confounding". Source (p.103: "Unlike in Figures 7.4 and 7.7, conditioning on L does not cause selection bias… DAG in Figure 7.11. L is a descendant of treatment A") groups 7.4 + 7.7 as selection-bias cases and assigns the descendant-of-$`A`$ mode to Figure 7.11; the erroneous line also contradicted the page's own TL;DR, §Results, and §Common confusions (all already correct). Round 2 (full both-chunk re-run on the fixed page): both VERDICT=CLEAN, fix confirmed; 0 confirmed → converged → promoted ai-verified. Report: `_meta/audit-reports/2026-06-12-xmodel-hernan-2020-what-if-ch7-confounding.md`. Verification ladder: cross-model gate.
- 2026-06-21 [hardening-sweep]: 1 confirmed fidelity fix applied (§Identification backdoor-theorem cite "Pearl 1995" → "Pearl 1995, 2009", aligning with §Methods L59 + source p.93; structural finder false-negatived it, main-agent caught it). (report _meta/audit-reports/2026-06-21-hardening-sweep-ch7-confounding.md)
- 2026-06-21 [stale-reverify / cross-verify]: GPT cross-model re-verification of the hardening-sweep edit (verifier codex(gpt-5.5), 82k extract → 2 chunks; converged round 2). Round 1 caught 1 additional pre-existing quote-fidelity deviation, fixed: §Quotes §7.5 SWIG blockquote opened "A SWIG…" → house-style bracket-cap "[A] SWIG…" (source p.101 reads "…That is, a SWIG is a graph…"; the bare cap dropped "That is," + capitalised "a"→"A" without a bracket; original ingest + confirming audit + 2026-06-12 cross-verify all missed it). Round 2 full re-run converged 0 confirmed (codex round-2 TL;DR "no backdoor path" flag refuted — the DAG A→L,A→Y genuinely has no backdoor path and the NPSEM-IE cross-world mechanism is source-stated, p.94). Structural-blindspot supplementary check independently re-confirmed the backdoor "Pearl 1995, 2009" multi-year cite (source p.93) and the front-door "Pearl 1995" single-year (source p.107). Report: _meta/audit-reports/2026-06-21-xmodel-hernan-2020-what-if-ch7-confounding.md. Verification ladder: cross-model gate.
- 2026-06-22 [stale-reverify / cross-verify]: full-range cross-verify (re-verify C; verifier codex(gpt-5.5); converged round 2). 1 fidelity fix: §Definitions assumption attribution "and that the chosen diagram is the true causal DAG (§7.1 closing paragraph)" → corrected so the §7.1 closing list reads positivity / consistency / perfect measurement / random sample (no selection nodes) / no random variability, with the "true causal DAG" premise relocated to §7.2 where the source introduces it ("suppose that we know the true causal DAG", p.93). Report: `_meta/audit-reports/2026-06-22-reverify-c-full-range.md`. Stays ai-verified.

</details>
