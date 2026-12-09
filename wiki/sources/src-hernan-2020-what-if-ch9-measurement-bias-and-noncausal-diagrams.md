---
title: "What If — Chapter 9: Measurement bias and noncausal diagrams"
type: source
tags: [textbook, hernan-robins, what-if, ch9, measurement-bias, information-bias, measurement-error, misclassification, A-star, construct-vs-measure, independent-error, dependent-error, nondifferential, differential, recall-bias, reverse-causation-bias, mismeasured-confounder, surrogate-confounder, mismeasured-collider, apparent-effect-modification, noncausal-diagram, well-defined-intervention, consistency, counterfactual, recursive-substitution, front-door, FFRCISTG, SWIG, hidden-variable, d-separation, collider, IPW, standardization, ATE]
created: 2026-05-29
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
chapter_pages: "125-136"
chapter_pdf_pages: "134-145"
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://miguelhernan.org/whatifbook)

# What If — Chapter 9: Measurement bias and noncausal diagrams

## TL;DR

Chapter 9 treats the **third structural source of bias** — **measurement bias** (also called **information bias**), the bias that arises "when the association between treatment and outcome is weakened or strengthened as a result of the process by which the study data are measured" — and then uses the measurement apparatus to expose the **"noncausal" arrow** problem that pervades applied causal diagrams. Unlike confounding (common causes, [Chapter 7](src-hernan-2020-what-if-ch7-confounding.md)) and selection bias (conditioning on common effects, [Chapter 8](src-hernan-2020-what-if-ch8-selection-bias.md)), measurement bias has **no single causal structure**; it is classified instead along two axes — **independence** and **nondifferentiality** of the measurement errors (§9.1–§9.2). The opening pedestrian/"looking up to the sky" vignette frames the problem: a randomized experiment with no confounding and no selection bias is still biased because the collaborator misclassified half of the "looked up" outcomes as "did not look up," diluting the association — so measurement bias "need always be considered" under any study design. §9.1 introduces the **measured treatment $`A^*`$** ("A-star") distinct from the true treatment $`A`$, with $`U_A`$ the factors other than $`A`$ that determine $`A^*`$ and the measurement error $`e_A = A^* - A`$; the psychology literature's "construct" ($`A`$) vs "measure"/"indicator" ($`A^*`$) split makes the same point. Figure 9.1 ($`U_A \to A^* \leftarrow A \to Y`$) and Figure 9.2 (adding the measured outcome $`Y^*`$ and $`U_Y`$) show that even in a setting with neither confounding nor selection bias — where the $`A`$–$`Y`$ associational risk ratio $`\Pr[Y=1\mid A=1]/\Pr[Y=1\mid A=0]`$ equals the causal risk ratio $`\Pr[Y^{a=1}=1]/\Pr[Y^{a=0}=1]`$ — the $`A^*`$–$`Y^*`$ associational risk ratio $`\Pr[Y^*=1\mid A^*=1]/\Pr[Y^*=1\mid A^*=0]`$ "will generally differ from the causal risk ratio," and crucially **the identifiability conditions of exchangeability, positivity, and consistency are insufficient** to recover the causal effect under measurement bias. Technical Point 9.1 formalises **independence** ($`f(e_Y,e_A)=f(e_Y)f(e_A)`$) and **nondifferentiality** ($`f(e_A\mid Y)=f(e_A)`$; $`f(e_Y\mid A)=f(e_Y)`$), with **misclassification** the name for measurement error of discrete variables. §9.2 enumerates the **four error types**: independent nondifferential (Figure 9.2, e.g., haphazard EMR data-entry errors), dependent nondifferential (Figure 9.3, $`U_{AY}`$ = shared recall ability in a retrospective phone interview), independent differential (Figure 9.4, $`Y \to U_A`$, e.g., **recall bias** when dementia or pregnancy outcome affects recall of exposure, and **reverse causation bias** when post-outcome blood levels stand in for true drug use; Figure 9.5, $`A \to U_Y`$, e.g., closer monitoring of treated patients), and dependent differential (Figures 9.6–9.7). Fine Point 9.1 gives the strength/direction rules: the **one "notable exception"** where independent nondifferential error guarantees no bias is when $`A`$ and $`Y`$ are truly unassociated (null stays null); otherwise bias can move toward **or** away from the null, and even independent nondifferential error can **reverse a trend** for ordinal/continuous treatments when the conditional mean of $`A^*`$ given $`A`$ is nonmonotonic (per Hernán-Robins's attribution to Dosemeci-Wacholder-Lubin 1990 and Weinberg-Umbach-Greenland 1994; VanderWeele-Hernán 2009 give a signed-causal-diagram framework). §9.3 turns to **mismeasured confounders and colliders**: Figure 9.8 (≡ Figure 7.8, $`L`$ = hepatitis history measured by error-prone questionnaire) shows the backdoor path $`A \leftarrow L \to Y`$ "cannot be generally blocked by conditioning on $`L^*`$," so standardization/IP weighting on the mismeasured $`L^*`$ no longer recovers the causal risk ratio; Figure 9.9 ($`A \leftarrow L \leftarrow U \to Y`$) is the analogous case where $`L`$ is not itself the shared common cause. This bias can equivalently be read as **unmeasured confounding** with $`L^*`$ a **surrogate confounder** (Figure 9.8 ≡ Figure 7.8; Fine Point 7.2) — "the particular choice of terminology … is irrelevant for practical purposes" — and it can manufacture **apparent effect modification** (under the sharp null, the stratum $`L^*=1`$ shows no $`A`$–$`Y`$ association while the mixed stratum $`L^*=0`$ shows residual confounding, falsely suggesting $`L^*`$ modifies the effect). A **mismeasured collider** (Figure 9.10 ≡ Figure 8.2) introduces selection bias because $`C^*`$ is a descendant of the collider $`C`$. Fine Point 9.2 records the important counter-cases where the *measured* variable suffices: Figure 9.11 (≡ Figure 7.2, $`L^*`$ fully mediates $`L \to A`$, so either $`L`$ or $`L^*`$ blocks the backdoor) and Figure 9.12 (true $`L`$ insufficient but measured $`L^*`$ sufficient) — "effects can be identified whenever we have as much information in the data as the decision makers had." §9.4 abstracts this into the book's **two-step approach**: because biases that exist under perfect measurement typically persist under measurement error (Fine Point 9.2 exceptions aside), it is "often a helpful first approximation" to draw diagrams without the true/measured distinction, isolating confounding and selection before layering measurement on top. §9.5–§9.6 deploy the consistency requirement ([Chapter 3](src-hernan-2020-what-if-ch3-observational-studies.md)) to make the chapter's deeper point: an arrow $`X \to Y`$ has a causal interpretation **only if a sufficiently well-defined intervention on $`X`$ exists**. In Figure 9.13 (≡ Figure 7.1; $`A`$ = antiviral, $`Y`$ = death, $`L`$ = obesity), the arrow $`L \to Y`$ has no causal interpretation because $`Y^l`$ is undefined (interventions on obesity-on-death are not well-defined, per Chapter 3), so Figure 9.13 is a **"noncausal" diagram** (scare-quotes deliberate — much of the literature still calls such DAGs causal). Figure 9.14 (≡ Figure 7.2) repairs it by positing a **hidden high-dimensional parent $`H`$** (genetic/metabolic/microbiota factors) for which $`L`$ is a surrogate, restoring $`Y^l = Y^{A^l}`$ by recursive substitution (Technical Point 6.2) and distinguishing $`H`$ (unmeasured common cause where the effect is *ill*-defined) from $`U`$ (where it is well-defined). Fine Points 9.3–9.6 develop the machinery: well-definedness depends on the *outcome* (the $`A^l`$-well-defined / $`Y^l`$-ill-defined split via the body-weight $`L`$ vs recorded $`L^*`$ distinction, 9.3); the FFRCISTG/SWIG "noncausal but statistically interpretable" reading and Richardson-Robins (2013)'s critique of it (9.4); Figure 9.14 as the front-door diagram (≡ Figure 7.14 with $`L \to A`$ for $`A \to M`$), with a direct $`L \to Y`$ arrow rendering $`E[Y^l]`$ unidentified, the pathway proof deferred to Chapter 23 (9.5); and the transformation of a noncausal Figure 9.17 into causal Figures 9.18/9.19 (9.6). §9.6's resolution: Figure 9.13 is "causally wrong" yet "adequate for causal inference about the effect of treatment $`A`$" because adjusting for $`L`$ blocks all backdoor paths in *both* the noncausal and the hidden-$`H`$ causal diagram — but noncausal DAGs **can** mislead (Figures 9.15 vs 9.16: $`L`$ blocks the backdoor in 9.15 but not in 9.16 once $`L`$ is recognised as a surrogate of $`H`$), giving "false confidence in the validity of our effect estimates." The chapter closes by announcing that the rest of the book will, "except for several well sign-posted exceptions," assume **all DAGs are strictly causal** — every arrow a sufficiently well-defined intervention.

## Background

Chapter 9 is the **measurement-bias capstone** of the three-chapter structural-bias arc that closes Part I of *What If* (Hernán-Robins 2020): [Chapter 7](src-hernan-2020-what-if-ch7-confounding.md) treats bias from common causes (confounding), [Chapter 8](src-hernan-2020-what-if-ch8-selection-bias.md) bias from conditioning on common effects (selection bias), and Chapter 9 bias from imperfect measurement of the variables themselves. The chapter's opening explicitly positions measurement bias as the **third** structural bias: where confounding "can be summarized as the presence of common causes of treatment and outcome" and selection bias "as conditioning on common effects of treatment and outcome (or of their causes)," measurement bias "arises in the presence of measurement error, but there is no single structure to summarize measurement error." The opening pedestrian vignette deliberately reuses the "looking up to the sky" randomized-experiment device of [Chapter 8](src-hernan-2020-what-if-ch8-selection-bias.md) to make the contrast vivid: even an RCT with all responses recorded (no selection bias) and randomized treatment (no confounding) is biased when the *recording* of the outcome is faulty.

The chapter has a **two-part architecture** that the title flags. The first part (§9.1–§9.3) is a taxonomy of measurement error and its diagram representations (the measured $`A^*`$/$`Y^*`$/$`L^*`$ nodes, independence and nondifferentiality, mismeasured confounders and colliders). The second part (§9.4–§9.6) pivots — using the just-introduced measured-vs-true distinction as a lever — into a foundational discussion of **"noncausal" arrows**: arrows emanating from variables (such as obesity) for which no well-defined intervention exists, so that the corresponding counterfactual ($`Y^l`$) is undefined and the arrow's "causal" status collapses. This second part is continuous with the well-defined-intervention / consistency apparatus of [Chapter 3](src-hernan-2020-what-if-ch3-observational-studies.md) and the graphical machinery of [Chapter 6](src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects.md), and it forward-references SWIGs (Technical Point 21.12) and path-specific effects (Chapter 23).

The chapter's intellectual roots are explicitly dual, mirroring the book's overall Pearl/Robins synthesis. The **diagram representation** of measurement error (mismeasured nodes, d-separation reading of independence via collider-blocking) is graph-theoretic; the strength/direction and signed-diagram results are attributed by Hernán-Robins to Dosemeci, Wacholder, and Lubin (1990), Weinberg, Umbach, and Greenland (1994), and VanderWeele and Hernán (2009). The **well-defined-intervention / "noncausal" arrow** material is Robins-school: it rests on consistency and recursive substitution (Technical Point 6.2), the FFRCISTG model and SWIGs, the front-door connection (Technical Point 7.4), and Richardson and Robins (2013) for the critique of the purely-statistical DAG reading.

**Paradigm note (low confidence — see frontmatter)**: Chapter 9 is tagged `paradigm: hybrid`, consistent with the ch2–ch8 / ch11 pattern. The chapter is genuinely paradigm-blended, arguably more visibly so than its neighbours: the *measurement-error diagnosis* (mismeasured nodes, d-separation reading of $`U_A \perp U_Y`$ via collider-blocking, mismeasured-collider selection bias) is graph-theoretic and Pearl-adjacent, while the *foundational argument of §9.4–§9.6* — that an arrow is causal only if a sufficiently well-defined intervention exists, with counterfactuals $`Y^l`$, recursive substitution, FFRCISTG/SWIG, and the front-door identification — is squarely Robins-school counterfactual machinery. The five-question mantra (CLAUDE.md §Workflow) caps `confidence_in_my_understanding` at `low` because (i) `paradigm` is a frontmatter classification assertion (mantra trigger #4) carrying the same hallucination risk as a prose attribution; (ii) the `hybrid` tag remains a vault-wide convention judgment call deferred to Phase 1 / Tier 2; and (iii) the chapter blends the two paradigms so thoroughly that a single-label assignment is inherently a simplification. The decision to inherit the ch7/ch8 `hybrid` classification rather than force a single-school label is recorded here for Tier 2 review.

**Estimand note (low confidence)**: Chapter 9 does not estimate a particular effect; like ch7 and ch8 it develops identification machinery and diagnoses bias. Its causal target throughout is the **average causal effect** — $`\Pr[Y^{a=1}=1]`$ vs $`\Pr[Y^{a=0}=1]`$, the marginal/standardized risk ratio that perfect measurement (or successful measurement-error correction) would recover. The page is tagged `estimand: ATE` accordingly, with `confidence_in_my_understanding: low` per the Gate-deferral pattern.

## Methods

Chapter 9 is a methodological / conceptual chapter rather than an empirical study; this section describes the **structural taxonomy of measurement error** it develops and the **well-defined-intervention critique** of applied causal diagrams it mounts.

### Measurement error: $`A^*`$, $`U_A`$, and the error term (§9.1)

Earlier chapters "implicitly made the unrealistic assumption that all variables were perfectly measured." Consider an observational study of a cholesterol-lowering drug $`A`$ on liver disease $`Y`$, with (for simplicity) neither confounding nor selection bias. Treatment is typically measured imperfectly — record-abstraction mistakes, physician omissions, non-adherence — so the analysis variable is not the true treatment $`A`$ but the **measured treatment $`A^*`$ ("read A-star")**, which "will not necessarily equal the true treatment $`A`$ for a given individual." The psychological literature "sometimes refers to" $`A`$ as the **"construct"** and $`A^*`$ as the **"measure" or "indicator."**

- **Figure 9.1** — $`A \to Y`$, $`A \to A^*`$, $`U_A \to A^*`$. The node $`U_A`$ represents "all factors other than $`A`$ that determine the value of $`A^*`$"; the **measurement error of $`A`$** is the difference between the mismeasured $`A^*`$ and the true $`A`$, with magnitude and direction set by $`U_A`$. Including $`U_A`$ "is not strictly necessary" (it is neither a shared cause nor conditioned on) but makes the error structure explicit.
- **Figure 9.2** — adds the measured outcome $`Y^*`$ and the factors $`U_Y`$ responsible for its error: $`A \to Y`$, $`A \to A^* \leftarrow U_A`$, $`Y \to Y^* \leftarrow U_Y`$. This is "a common situation in practice": the investigator wants the effect of $`A`$ on $`Y`$ but has only $`A^*`$ and $`Y^*`$.

Because Figure 9.2 has neither confounding nor selection bias, "association is causation" for the *true* variables — the associational risk ratio $`\Pr[Y=1\mid A=1]/\Pr[Y=1\mid A=0]`$ equals the causal risk ratio $`\Pr[Y^{a=1}=1]/\Pr[Y^{a=0}=1]`$. But with only the mismeasured versions, "there is no guarantee" the $`A^*`$–$`Y^*`$ association equals the causal effect: $`\Pr[Y^*=1\mid A^*=1]/\Pr[Y^*=1\mid A^*=0]`$ "will generally differ from the causal risk ratio." This is **measurement bias** (or **information bias**). The headline identification result: **"In the presence of measurement bias, the identifiability conditions of exchangeability, positivity, and consistency are insufficient to compute the causal effect of treatment $`A`$ on outcome $`Y`$."**

**Technical Point 9.1 — independence and nondifferentiality.** Define the measurement errors $`e_A = A^* - A`$ and $`e_Y = Y^* - Y`$. The errors are **independent** if "their joint pdf equals the product of each marginal pdf," $`f(e_Y, e_A) = f(e_Y)\,f(e_A)`$. The error $`e_A`$ is **nondifferential** if its pdf is independent of the outcome, $`f(e_A \mid Y) = f(e_A)`$; analogously $`e_Y`$ is nondifferential if $`f(e_Y \mid A) = f(e_Y)`$. **Misclassification** is the name for measurement error of discrete variables (margin note).

### The structure of measurement error: four types (§9.2)

Measurement error has no single summarizing structure; it is classified by two properties — **independence** and **nondifferentiality**:

- **Independent nondifferential** (Figure 9.2) — $`U_A`$ and $`U_Y`$ are independent because "the path between them is blocked by colliders (either $`A^*`$ or $`Y^*`$)" (a d-separation reading); $`U_A`$ is independent of true $`Y`$ and $`U_Y`$ of true $`A`$. Arises e.g. when drug use and liver toxicity are both abstracted from electronic medical records "in which data entry errors occurred haphazardly."
- **Dependent nondifferential** (Figure 9.3) — a shared factor $`U_{AY}`$ (e.g., an individual's ability to recall her medical history in a retrospective phone interview) affects the measurement of both $`A`$ and $`Y`$, making the errors dependent; still nondifferential.
- **Independent differential** (Figures 9.4 and 9.5) — Figure 9.4 has $`Y \to U_A`$ (the true outcome affects measurement of the treatment): **recall bias** (dementia outcome impairs recall of drug use $`A`$; alcohol-in-pregnancy $`A`$ recalled after delivery), and the same-structured **reverse causation bias** (post-toxicity blood levels $`A^*`$ stand in for true drug use $`A`$, because liver toxicity $`Y`$ affects measured blood levels). Figure 9.5 has $`A \to U_Y`$ (the true treatment affects measurement of the outcome): physicians "suspecting that drug use $`A`$ causes liver toxicity $`Y`$" monitor treated patients more closely.
- **Dependent differential** (Figures 9.6 and 9.7) — both dependent and differential, from combinations of the above.

"The particular structure of the measurement error determines the methods that can be used to correct for it." Correction methods rely on "a combination of modeling assumptions and validation samples" (subsets measured with little/no error); their detail is "beyond the scope of this book." The chapter's goal is to highlight that "the act of measuring variables (like that of selecting individuals) may introduce bias," and that "the best method to fight bias due to mismeasurement is, obviously, to improve the measurement procedures."

**Fine Point 9.1 — strength and direction.** "In general, measurement error will result in bias." The one notable exception: if $`A`$ and $`Y`$ are unassociated (no $`A \to Y`$ arrow in Figure 9.2) **and** the error is independent nondifferential, then both the $`A`$–$`Y`$ and $`A^*`$–$`Y^*`$ associations are null. In all other circumstances the $`A^*`$–$`Y^*`$ association may be either further from or closer to the null than the $`A`$–$`Y`$ association. Worse, even under independent nondifferential error, **non-extreme bias can reverse a trend** for non-dichotomous ordinal and continuous treatments — specifically "when the conditional mean of $`A^*`$ given $`A`$ is a nonmonotonic function of $`A`$" (per Hernán-Robins's attribution to Dosemeci-Wacholder-Lubin 1990, Weinberg-Umbach-Greenland 1994; VanderWeele-Hernán 2009 "described a more general framework using signed causal diagrams"). Bias magnitude "increases with the strength of the arrows from $`U_A`$ to $`A^*`$ and from $`U_Y`$ to $`Y^*`$," but "causal diagrams do not encode quantitative information, and therefore they cannot be used to describe the magnitude of the bias."

### Mismeasured confounders and colliders (§9.3)

Confounders $`L`$ may be mismeasured too, "result[ing] in bias even if both treatment and outcome are perfectly measured."

- **Figure 9.8** (≡ Figure 7.8) — $`L`$ = history of hepatitis, $`L \to A`$ (less likely prescribed), $`L \to Y`$ (more likely to develop liver disease). The backdoor path $`A \leftarrow L \to Y`$ is blockable by conditioning on the *true* $`L`$, so standardization/IP weighting on $`L`$ recovers the causal risk ratio. But when $`L`$ is ascertained by questionnaire (inaccurate recall, concealment, errors), the investigator has only $`L^*`$, and "the backdoor path $`A \leftarrow L \to Y`$ cannot be generally blocked by conditioning on $`L^*`$" — standardization/IP weighting on $`L^*`$ "will generally differ from the causal risk ratio." Measurement bias.
- **Figure 9.9** — confounding where $`L`$ is *not* the common cause shared by $`A`$ and $`Y`$: $`A \leftarrow L \leftarrow U \to Y`$. Mismeasurement of $`L`$ still biases because the backdoor "cannot be generally blocked by conditioning on $`L^*`$."

**Equivalence to unmeasured confounding.** The bias of Figures 9.8–9.9 "could … view[ed] … as a form of unmeasured confounding rather than as a form of measurement bias." Figure 9.8 "is equivalent to that in Figure 7.8"; one can treat $`L`$ as unmeasured and $`L^*`$ as a **surrogate confounder** (Fine Point 7.2). "The particular choice of terminology — unmeasured confounding versus bias due to mismeasurement of the confounders — is irrelevant for practical purposes."

**Apparent effect modification.** Mismeasured confounders "may also result in apparent effect modification." Suppose all who report prior hepatitis ($`L^*=1`$) truly have it ($`L=1`$), but only half of those reporting no prior diagnosis ($`L^*=0`$) truly lack it — so true and measured coincide in the stratum $`L^*=1`$ but not $`L^*=0`$. Suppose further the **sharp null hypothesis** holds ($`A`$ has no effect on any individual's $`Y`$). In $`L^*=1`$ there is no confounding (all $`L=1`$) → no $`A`$–$`Y`$ association. In $`L^*=0`$ there is confounding (a mixture of $`L=1`$ and $`L=0`$) → a non-null association "as a consequence of uncontrolled confounding by $`L`$." An investigator unaware of the differential mismeasurement "could naively conclude" both stratum measures are effect measures and, finding them different, "say that $`L^*`$ is a modifier of the effect of $`A`$ on $`Y`$ even though no effect modification by the true confounder $`L`$ exists."

- **Figure 9.10** (≡ Figure 8.2) — a mismeasured collider: $`A \to Y`$, $`A \to C \leftarrow Y`$, $`C \to C^*`$ with $`C^*`$ conditioned. Conditioning on $`C^*`$ "will generally introduce selection bias because $`C^*`$ is a descendant of the collider and therefore a common effect of the treatment $`A`$ and the outcome $`Y`$."

**Fine Point 9.2 — when mismeasured confounders are *not* a problem.** High blood pressure $`L`$ affects antihypertensive therapy $`A`$ and stroke $`Y`$, but treatment decisions use the office measurement $`L^*`$, not true $`L`$. **Figure 9.11** (≡ Figure 7.2): $`L^*`$ "fully mediates the effect of $`L`$ on $`A`$," so the backdoor "can be blocked by conditioning on either the true $`L`$ or the measured $`L^*`$" — either suffices. **Figure 9.12** (a "more extreme example," including additional unmeasured factors): "having data on the true $`L`$ is insufficient to adjust for confounding whereas having data on the measured $`L^*`$ is sufficient to adjust for confounding." The general principle: "effects can be identified whenever we have as much information in the data as the decision makers had to make their decisions, regardless of whether that information resulted from perfectly measured variables or from variables measured with error."

### The two-step approach to drawing diagrams (§9.4)

§9.4 makes explicit "two simplifying, and related, assumptions" behind the earlier chapters' diagrams. The first is that "all variables on the diagram are perfectly measured" — unrealistic, since measurement error is "often unavoidable." Recapping the first part of the chapter: measurement error of $`A`$ or $`Y`$ "may induce a noncausal association between the measured treatment $`A^*`$ and the measured outcome $`Y^*`$" even with null effect, no confounding, and no selection bias; measurement error of a confounder "may prevent the measured confounder $`L^*`$ from blocking a backdoor path."

The resolution is a **two-step approach**: because "if confounding and selection bias exist under perfect measurement of all variables, then these biases will typically exist under measurement error too (though exceptions exist as shown in Fine Point 9.2)," it is "often a helpful first approximation" to draw diagrams without the true/measured distinction — isolating confounding and selection — and then "add measurement error as an additional layer of complexity." The book follows this: "when the emphasis is on confounding and selection bias, we omit the distinction between true and measured values."

### Well-defined interventions and "noncausal" arrows (§9.5)

The second implicit assumption — "a fundamental assumption in any causal diagram" — is that every arrow corresponds to a well-defined intervention. **Figure 9.13** (≡ Figure 7.1): $`A`$ = antiviral for COVID-19, $`Y`$ = death, $`L`$ = obesity (BMI > 30), with arrows $`L \to A`$ and $`L \to Y`$ (and no measurement error, $`L = L^*`$). Treatment nodes "have a different status than other nodes" (§6.4): meaningful causal inference about $`A`$ requires "well-defined, actual or hypothetical, interventions on $`A`$," else "the counterfactual outcomes $`Y^a`$ remain undefined" and "the consistency condition does not hold" ([Chapter 3](src-hernan-2020-what-if-ch3-observational-studies.md)). The antiviral intervention is well-defined.

But obesity $`L`$ is different: "interventions on obesity $`L`$ on death are not well defined. Thus, the counterfactual outcomes $`Y^l`$ remain undefined." The arrow $`L \to Y`$ therefore "has no causal interpretation." The chapter "restrict[s] the term causal DAG to DAGs for which all arrows have a well-defined causal interpretation," so Figure 9.13 is — under current knowledge — a **"noncausal" diagram** (the scare-quotes deliberate, "as a reminder that many papers in the causal literature continue to define DAGs that include both causal and noncausal arrows as causal diagrams"). The arrow $`L \to A`$, by contrast, is reasonable: "one could imagine well-defined interventions for the effect of $`L`$ on $`A`$, such as presenting the treating physician with a patient whose body mass index differs."

**Fine Point 9.3 — well-definedness depends on the outcome.** How can $`L \to A`$ be well-defined while $`L \to Y`$ is not? The apparent contradiction "results from an abuse of notation": $`L`$ denotes both (i) the physical quantity body weight and (ii) its recorded value. Writing $`L`$ for the physical quantity and $`L^*`$ for its recording, there is a deterministic arrow $`L \to L^*`$ and a regular arrow $`L^* \to A`$ — "body weight $`L`$ only affects treatment $`A`$ when the doctor learns the value $`L^*`$." Intervening on the recorded $`L^*`$ reproduces the doctor's behavior, so $`A^l`$ is well-defined (outcome $`A`$) but $`Y^l`$ is not (outcome $`Y`$).

**Figure 9.14** (≡ Figure 7.2) — the repair: a second group of experts treats obesity as "a surrogate or proxy for a hidden factor $`H`$ that has a causal effect on $`Y`$" ($`H`$ = genetic, metabolic, microbiota factors, "and probably others not yet discovered by science"), with the effect of $`H`$ on $`A`$ "fully mediated through $`L`$" (no direct $`H \to A`$). Figure 9.14 encodes well-defined interventions for $`L`$ on $`A`$ ($`L \to A`$) and no direct effect of $`L`$ on $`Y`$ except through $`A`$, so the counterfactuals are $`A^l`$ and $`Y^a`$, "which imply the existence of a well-defined intervention of $`L`$ on $`Y`$ with $`Y^l = Y^{A^l}`$" — $`Y^l`$ "is obtained from $`Y^a`$ and $`A^l`$ by recursive substitution" (Technical Point 6.2). There is "no contradiction in $`Y^l`$ being well-defined for the causal diagram of Figure 9.14 but not for Figure 9.13 because … Figure 9.13 fails to include the common cause $`H`$ of $`L`$ and $`Y`$." Figure 9.14 also posits well-defined interventions for $`H`$ on $`L`$ and $`Y`$ (counterfactuals $`L^h`$, $`Y^h`$). The section distinguishes **$`H`$** (unmeasured common cause when the effect of one variable on the other is *ill*-defined) from **$`U`$** (when it is *well*-defined), noting that "in most of the book, we do not make this distinction and simply use $`U`$."

**Fine Point 9.4 — the FFRCISTG / statistical reading and its critique.** A DAG for an **FFRCISTG model** may assume only that $`A`$ has well-defined interventions (counterfactuals $`M^a, Y^a`$) and that the distribution factors per the DAG; then "the arrows do not, in general, have a causal interpretation" but "simply encode, via d-separation, the conditional independencies satisfied by the variables on the diagram and on the associated SWIG" (Technical Point 21.12) — under which the $`L \to Y`$ arrow "need not be removed." **Richardson and Robins (2013) pointed out serious difficulties**: if arrows carry no causal interpretation, "there is no reason to expect the distribution of the study variables to be representable by … any (incomplete) DAG," a difficulty "magnified in the presence of unmeasured variables $`U`$." E.g. the front-door graph (Figure 7.14) implies $`Y \perp A \mid M, U`$; an investigator postulating this "must have had substantive reasons … other than the belief that $`A`$ and $`Y`$ share a common cause $`U`$ and that the causal effect of $`A`$ on $`Y`$ is completely mediated by $`M`$" — a belief that re-endows the arrows with causal meaning. Alternatively the noncausal reading expresses skepticism that $`M`$-counterfactuals $`Y^m`$ exist, interpreting Figure 7.14 as the hypothesized independence $`Y \perp A \mid M`$ "that would hold in a future trial in which $`A`$ is randomly assigned."

### Does the noncausal arrow matter? (§9.6)

**Fine Point 9.5 — front-door connection.** "Figure 9.14 is precisely the front door diagram in Figure 7.14 with $`L \to A`$ substituted for $`A \to M`$," so $`E[Y^l]`$ is identified by the front-door formula (Technical Point 7.4) "with $`L, l, l'`$ substituted for $`A, a, a'`$ and $`A, a`$ substituted for $`M, m`$." If a researcher adds a direct $`L \to Y`$ arrow (e.g., dietitians provide unrecorded ancillary care to high-$`L`$ patients), $`Y^l`$ changes meaning: in the unmodified graph $`Y^l - Y^{l'}`$ is the effect via $`L \to A \to Y`$, but in the modified graph it is the total effect along $`L \to Y`$ and $`L \to A \to Y`$, and "$`E[Y^l]`$ is not identified under the modified graph." The conjecture that the $`L \to A \to Y`$ pathway effect remains front-door-identified "is indeed true, although we must defer a proof until we study the identification of path-specific effects in Chapter 23."

**The core resolution.** Figure 9.13 "is not a causal DAG because one of its arrows (the one from $`L`$ to $`Y`$) cannot be causally interpreted. Yet, despite being causally wrong, this DAG is adequate for causal inference about the effect of treatment $`A`$": whether one uses the noncausal Figure 9.13 or the causal Figure 9.14, "all backdoor paths between $`A`$ and $`Y`$ are blocked by conditioning on $`L`$" — because in both diagrams there are "no arrows from unmeasured variables into treatment $`A`$" (cf. Fine Point 9.2). The deeper lesson: "in realistic complex settings, expert knowledge is rarely good enough to draw a causal diagram in which all of its components are known."

**But noncausal DAGs can mislead.** **Figure 9.15** declared causal implies well-defined interventions for $`L`$ on $`Y`$; absent those, it is noncausal and "we can only hope that the identifying formula based on $`L`$ happens to be correct." **Figure 9.16** depicts $`L`$ as a surrogate of an unknown $`H`$ for which interventions exist: "In Figure 9.15 the backdoor path between $`A`$ and $`Y`$ is blocked by $`L`$, but in Figure 9.16 it is not." An investigator unaware that $`L`$ is a surrogate confounder "would reach the incorrect conclusion that $`L`$ is sufficient to block all backdoor paths" — "lack of attention to the noncausal arrows of a DAG may give us false confidence in the validity of our effect estimates."

**Fine Point 9.6 — from noncausal to causal diagrams.** Figure 9.17 ($`A \to L`$, $`A \to Y`$, $`U \to A`$, $`U \to L`$, $`L \to Y`$) is unidentifiable because $`L`$ is a descendant of $`A`$ (Fine Point 7.4). Recognising $`L \to Y`$ as noncausal, investigators add a hidden $`H`$ with $`H \to Y`$ and $`L`$ as a surrogate → **Figure 9.18** ($`A \to H`$, $`U \to H`$, $`H \to Y`$, $`H \to L`$, $`U \to A`$, $`A \to Y`$): the effect of $`A`$ on $`Y`$ is "not identifiable … because the backdoor path $`A \leftarrow U \to H \to Y`$ cannot be blocked by any measured variable." But the inheritance of all of $`L`$'s arrows by $`H`$ "is not always warranted" — $`U`$ may have a direct effect on $`L`$ (**Figure 9.19**) rather than on $`H`$, in which case "the effect of $`A`$ on $`Y`$ would be identifiable because there are no open backdoor paths" (example: $`U`$ = a physician's decision to order a diagnostic test, $`L`$ = the test result, $`H`$ = the underlying biological determinants).

The chapter's closing declaration: "in the remainder of this book, except for several well sign-posted exceptions, we will assume all DAGs are strictly causal in the sense that every arrow on the DAG represents a sufficiently well-defined intervention."

## Identification

Chapter 9 does not introduce a new identifying formula; instead it establishes the **conditions under which the identification machinery of the earlier chapters breaks down** — and the conditions under which it survives mismeasurement.

**Negative identification result (the chapter's central claim).** Under measurement bias, "the identifiability conditions of exchangeability, positivity, and consistency are insufficient to compute the causal effect of treatment $`A`$ on outcome $`Y`$" (§9.1). Even in a setting with neither confounding nor selection bias — where, with perfect measurement, $`\Pr[Y=1\mid A=1]/\Pr[Y=1\mid A=0] = \Pr[Y^{a=1}=1]/\Pr[Y^{a=0}=1]`$ — substituting the mismeasured $`A^*`$, $`Y^*`$ yields an associational risk ratio that "will generally differ from the causal risk ratio." Measurement error is thus a fourth threat to identification, **orthogonal to and not remediable by** the three standard conditions.

**Mismeasured-confounder identification failure (§9.3).** When a confounder is mismeasured, the backdoor path $`A \leftarrow L \to Y`$ (Figure 9.8) or $`A \leftarrow L \leftarrow U \to Y`$ (Figure 9.9) "cannot be generally blocked by conditioning on $`L^*`$," so the standardized / IP-weighted risk ratio based on $`L^*`$ no longer equals the causal risk ratio. This is equivalently describable as unmeasured confounding with $`L^*`$ a surrogate confounder (Fine Point 7.2) — the two terminologies identify the same identification gap.

**Surviving identification (Fine Point 9.2).** Mismeasurement does **not** always break identification. When the measured $`L^*`$ fully mediates the effect of $`L`$ on $`A`$ (Figure 9.11 ≡ Figure 7.2), the backdoor is blockable by either $`L`$ or $`L^*`$. More strongly (Figure 9.12), the measured $`L^*`$ may suffice for adjustment even when the true $`L`$ does not. The unifying identification principle: **effects are identified "whenever we have as much information in the data as the decision makers had to make their decisions,"** regardless of whether that information is perfectly or imperfectly measured.

**Identification via the well-defined-intervention requirement (§9.5–§9.6).** A causal effect of $`X`$ on $`Y`$ is identifiable from a DAG only if the arrow $`X \to Y`$ has a causal interpretation, which in turn requires a sufficiently well-defined intervention on $`X`$ such that $`Y^x`$ is defined and consistency holds (Chapter 3). Where $`Y^l`$ is undefined (Figure 9.13, obesity-on-death), the diagram is "noncausal." Identification can still proceed for the *treatment* effect of $`A`$ when adjusting for $`L`$ blocks all backdoor paths in both the noncausal diagram and its hidden-$`H`$ causal counterpart (Figure 9.14) — but only because, in both, no unmeasured variable points into $`A`$. When a direct $`L \to Y`$ arrow is added (Fine Point 9.5), $`E[Y^l]`$ becomes unidentified (the $`L \to A \to Y`$ pathway effect remains front-door-identified, proof deferred to Chapter 23). Figures 9.18 and 9.19 (Fine Point 9.6) show that whether the corrected causal diagram is identifiable depends on the exact placement of the hidden-$`H`$ and $`U`$ arrows: $`A \leftarrow U \to H \to Y`$ (Figure 9.18) is unidentifiable, but redirecting $`U`$ to point at the surrogate $`L`$ (Figure 9.19) restores identifiability.

## Results

Chapter 9 is methodological / conceptual and reports no empirical effect estimates from a real study; unlike [Chapter 8](src-hernan-2020-what-if-ch8-selection-bias.md) (the wasabi worked example) it contains **no worked numeric example at all** — the argument is carried entirely by causal diagrams (Figures 9.1–9.19, all DAGs). Its "results" are therefore the structural propositions it establishes:

1. **Measurement bias is the third structural bias, with no single diagram structure** (§9.1–§9.2): where confounding is "the presence of common causes" and selection bias "conditioning on common effects," measurement bias "arises in the presence of measurement error, but there is no single structure to summarize measurement error." It is classified instead by two cross-cutting properties — **independence** and **nondifferentiality** — into four types (independent nondifferential, dependent nondifferential, independent differential, dependent differential), each calling for different correction methods.
2. **The three identifiability conditions are insufficient under measurement bias** (§9.1, the chapter's headline negative result): even with exchangeability, positivity, and consistency holding for the true variables, the measured $`A^*`$–$`Y^*`$ association "will generally differ from the causal risk ratio." Measurement error is a fourth, orthogonal threat to identification.
3. **Mismeasured confounders and colliders break or distort adjustment** (§9.3): a mismeasured confounder $`L^*`$ "cannot be generally blocked" out of the backdoor path (Figures 9.8–9.9) — equivalently described as unmeasured confounding with $`L^*`$ a surrogate confounder — and can manufacture **apparent effect modification** under the sharp null; a mismeasured collider $`C^*`$ (Figure 9.10) introduces selection bias.
4. **But the measured variable can suffice — sometimes more than the true one** (Fine Point 9.2): when $`L^*`$ fully mediates $`L \to A`$ (Figure 9.11) either variable suffices; in Figure 9.12 the measured $`L^*`$ suffices while the true $`L`$ does not. Identification holds "whenever we have as much information in the data as the decision makers had to make their decisions."
5. **The two-step approach legitimises measurement-free diagrams as a first approximation** (§9.4): biases present under perfect measurement typically persist under measurement error, so confounding and selection can be analysed first, with measurement layered on afterward.
6. **An arrow is causal only given a well-defined intervention; many applied DAGs are therefore "noncausal"** (§9.5–§9.6): Figure 9.13's $`L \to Y`$ (obesity-on-death) has no causal interpretation because $`Y^l`$ is undefined, yet the diagram remains "adequate for causal inference about the effect of treatment $`A`$" because adjusting for $`L`$ blocks all backdoor paths in both it and its hidden-$`H`$ repair (Figure 9.14). Noncausal DAGs can nonetheless mislead (Figures 9.15 vs 9.16), giving "false confidence in the validity of our effect estimates."
7. **Book-wide convention going forward**: "in the remainder of this book, except for several well sign-posted exceptions, we will assume all DAGs are strictly causal."

## Figures

### Figure 9.1 (page 1)
*[Figure omitted from the reader edition; see the original source.]* Figure 9.1
*Figure 9.1. Source: Hernán & Robins (2020), What If Ch9 Measurement Bias And Noncausal Diagrams, p.125.*

### Figure 9.2 (page 2)
*[Figure omitted from the reader edition; see the original source.]* Figure 9.2
*Figure 9.2. Source: Hernán & Robins (2020), What If Ch9 Measurement Bias And Noncausal Diagrams, p.126.*

### Figure 9.3 (page 2)
*[Figure omitted from the reader edition; see the original source.]* Figure 9.3
*Figure 9.3. Source: Hernán & Robins (2020), What If Ch9 Measurement Bias And Noncausal Diagrams, p.126.*

### Figure 9.4 (page 3)
*[Figure omitted from the reader edition; see the original source.]* Figure 9.4
*Figure 9.4. Source: Hernán & Robins (2020), What If Ch9 Measurement Bias And Noncausal Diagrams, p.127.*

### Figure 9.5 (page 3)
*[Figure omitted from the reader edition; see the original source.]* Figure 9.5
*Figure 9.5. Source: Hernán & Robins (2020), What If Ch9 Measurement Bias And Noncausal Diagrams, p.127.*

### Figure 9.6 (page 3)
*[Figure omitted from the reader edition; see the original source.]* Figure 9.6
*Figure 9.6. Source: Hernán & Robins (2020), What If Ch9 Measurement Bias And Noncausal Diagrams, p.127.*

### Figure 9.7 (page 3)
*[Figure omitted from the reader edition; see the original source.]* Figure 9.7
*Figure 9.7. Source: Hernán & Robins (2020), What If Ch9 Measurement Bias And Noncausal Diagrams, p.127.*

### Figure 9.8 (page 4)
*[Figure omitted from the reader edition; see the original source.]* Figure 9.8
*Figure 9.8. Source: Hernán & Robins (2020), What If Ch9 Measurement Bias And Noncausal Diagrams, p.128.*

### Figure 9.9 (page 5)
*[Figure omitted from the reader edition; see the original source.]* Figure 9.9
*Figure 9.9. Source: Hernán & Robins (2020), What If Ch9 Measurement Bias And Noncausal Diagrams, p.129.*

### Figure 9.10 (page 5)
*[Figure omitted from the reader edition; see the original source.]* Figure 9.10
*Figure 9.10. Source: Hernán & Robins (2020), What If Ch9 Measurement Bias And Noncausal Diagrams, p.129.*

### Figure 9.11 (page 6)
*[Figure omitted from the reader edition; see the original source.]* Figure 9.11
*Figure 9.11. Source: Hernán & Robins (2020), What If Ch9 Measurement Bias And Noncausal Diagrams, p.130.*

### Figure 9.12 (page 6)
*[Figure omitted from the reader edition; see the original source.]* Figure 9.12
*Figure 9.12. Source: Hernán & Robins (2020), What If Ch9 Measurement Bias And Noncausal Diagrams, p.130.*

### Figure 9.13 (page 7)
*[Figure omitted from the reader edition; see the original source.]* Figure 9.13
*Figure 9.13. Source: Hernán & Robins (2020), What If Ch9 Measurement Bias And Noncausal Diagrams, p.131.*

### Figure 9.14 (page 8)
*[Figure omitted from the reader edition; see the original source.]* Figure 9.14
*Figure 9.14. Source: Hernán & Robins (2020), What If Ch9 Measurement Bias And Noncausal Diagrams, p.132.*

### Figure 9.15 (page 11)
*[Figure omitted from the reader edition; see the original source.]* Figure 9.15
*Figure 9.15. Source: Hernán & Robins (2020), What If Ch9 Measurement Bias And Noncausal Diagrams, p.135.*

### Figure 9.16 (page 11)
*[Figure omitted from the reader edition; see the original source.]* Figure 9.16
*Figure 9.16. Source: Hernán & Robins (2020), What If Ch9 Measurement Bias And Noncausal Diagrams, p.135.*

### Figure 9.17 (page 11)
*[Figure omitted from the reader edition; see the original source.]* Figure 9.17
*Figure 9.17. Source: Hernán & Robins (2020), What If Ch9 Measurement Bias And Noncausal Diagrams, p.135.*

### Figure 9.18 (page 11)
*[Figure omitted from the reader edition; see the original source.]* Figure 9.18
*Figure 9.18. Source: Hernán & Robins (2020), What If Ch9 Measurement Bias And Noncausal Diagrams, p.135.*

### Figure 9.19 (page 12)
*[Figure omitted from the reader edition; see the original source.]* Figure 9.19
*Figure 9.19. Source: Hernán & Robins (2020), What If Ch9 Measurement Bias And Noncausal Diagrams, p.136.*

## Limitations

Chapter 9 acknowledges several limitations of the structural framework and of measurement-error correction:

1. **Measurement error has no single causal structure** (§9.2): unlike confounding (common causes) and selection bias (conditioning on common effects), measurement bias must be classified along two axes (independence, nondifferentiality) into at least four types, each requiring different correction methods — there is no one diagram, and no one fix.
2. **Correction methods are out of scope and assumption-heavy** (§9.2): measurement-error correction "rel[ies] on a combination of modeling assumptions and validation samples," whose detail "is beyond the scope of this book"; the chapter only diagnoses the bias, it does not teach the remedy.
3. **DAGs cannot express bias magnitude** (Fine Point 9.1): "causal diagrams do not encode quantitative information," so they cannot say how large a measurement bias is — only that it can move the association toward or away from the null, and (for ordinal/continuous treatments) even reverse a trend.
4. **The notational $`L`$/$`L^*`$ ambiguity is pedagogically simplified** (Fine Point 9.3): the single symbol $`L`$ conflates the physical quantity and its recording; the well-defined-intervention argument depends on disambiguating them, an "abuse of notation" the chapter flags but only partly unwinds.
5. **The well-defined-intervention requirement is itself "admittedly fuzzy"** (§9.6): "no intervention is perfectly well-defined," and the book proceeds on "the (admittedly fuzzy) concept of sufficiently well-defined interventions," conceding that "in a few years or decades, we may find out that our beliefs, and thus our causal diagrams, were incorrect."
6. **Path-specific identification is deferred** (Fine Point 9.5): the claim that the $`L \to A \to Y`$ pathway effect remains front-door-identified when a direct $`L \to Y`$ arrow is added is asserted but "must defer a proof until … Chapter 23."
7. **Confounding (Chapter 7) and selection bias (Chapter 8) are treated elsewhere**; a real study may suffer all three structural biases simultaneously, and "realistic causal diagrams need to simultaneously represent biases arising from confounding, selection, and measurement."

## Connections

Concepts this chapter grounds or that ground it:

- measurement-bias — chapter's central topic (forward-reference; concept page TBD per pre-ingest forward-ref pattern).
- measurement-error — the cause of measurement bias; $`A^*`$, $`U_A`$, $`e_A = A^* - A`$ (forward-reference).
- misclassification — measurement error of discrete variables (Technical Point 9.1 margin) (forward-reference).
- [d-separation](../concepts/d-separation.md) — Chapter 6 prerequisite; used to read $`U_A \perp U_Y`$ off Figure 9.2 (path blocked by colliders $`A^*`$, $`Y^*`$).
- [collider](../concepts/collider.md) — mismeasured collider $`C^*`$ (Figure 9.10) introduces selection bias as a descendant of the collider $`C`$.
- well-defined-intervention — §9.5–§9.6 core: an arrow is causal only if a sufficiently well-defined intervention exists (forward-reference).

Assumptions:

- [consistency](../assumptions/consistency.md) (assumes) — §9.5; $`Y^a`$ (and $`Y^l`$) are defined only when a well-defined intervention exists, else consistency fails.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes) — §9.1; shown to be *insufficient* under measurement bias (exchangeability holds yet the effect is not recovered).
- [positivity](../assumptions/positivity.md) (assumes) — §9.1; likewise insufficient under measurement bias.

Methods:

- [ip-weighting](../methods/ip-weighting.md) — §9.3; mismeasured $`L^*`$ defeats IP-weighted backdoor adjustment.
- standardization-g-formula — §9.3; mismeasured $`L^*`$ defeats standardization; §9.6 identifying formula adjusting for $`L`$.

Estimands:

- ate — chapter's identification target, $`\Pr[Y^{a=1}=1]`$ vs $`\Pr[Y^{a=0}=1]`$.

Related source pages:

- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) — Figures 9.8/9.11/9.13/9.14 are explicitly the mismeasured / measurement-stripped versions of Figures 7.8/7.2/7.1/7.2; the common-cause structural bias.
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) — the conditioning-on-common-effect structural bias; Figure 9.10 ≡ Figure 8.2 (mismeasured collider → selection bias). Completes the three-bias arc.
- [src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects](src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects.md) — d-separation, collider, and treatment-node-status (§6.4) prerequisites.
- [src-hernan-2020-what-if-ch3-observational-studies](src-hernan-2020-what-if-ch3-observational-studies.md) — consistency and well-defined-intervention foundation invoked throughout §9.5–§9.6.

## Common confusions

Related distinctions:

- **d-separation vs statistical independence** (Disambiguation row 9) — §9.2 reads the *independence* of measurement errors $`U_A`$ and $`U_Y`$ directly off the graph by d-separation ("the path between them is blocked by colliders, either $`A^*`$ or $`Y^*`$"); the resulting statistical independence of the errors follows under faithfulness. A purely topological criterion delivers a substantive claim about the joint error distribution.
- **Confounding vs selection bias** (Disambiguation row 7) — §9.2's opening contrasts all three structural biases: confounding = common causes; selection bias = conditioning on common effects; **measurement bias = a separate phenomenon with no single structure**. The chapter's added wrinkle is that a *mismeasured collider* (Figure 9.10) converts a measurement issue into selection bias, and a *mismeasured confounder* (Figures 9.8–9.9) is re-describable as unmeasured confounding — the three biases are distinct but can shade into one another through mismeasurement.
- **Effect modification vs interaction** (Disambiguation row 10) — §9.3's **apparent effect modification**: differential mismeasurement of the confounder $`L`$ (true and measured coincide in $`L^*=1`$ but not $`L^*=0`$) makes $`L^*`$ look like an effect modifier under the sharp null, "even though no effect modification by the true confounder $`L`$ exists." A spurious effect-modification finding produced by a measurement artifact, not a real modifier.
- **Construct vs measure ($`A`$ vs $`A^*`$)** (chapter-internal, §9.1) — the psychology literature's distinction: $`A`$ is the unobserved "construct" of interest (true drug use), $`A^*`$ the observed "measure" or "indicator" (medical-record statin use). Inference targets $`A`$ but is computed from $`A^*`$; conflating them is the root of measurement bias.
- **Independent vs nondifferential measurement error** (chapter-internal, Technical Point 9.1) — two *separate* properties, often confused. **Independence** concerns whether the treatment and outcome errors covary ($`f(e_Y,e_A)=f(e_Y)f(e_A)`$); **nondifferentiality** concerns whether an error depends on the *true value of the other variable* ($`f(e_A\mid Y)=f(e_A)`$). An error can be independent yet differential (Figures 9.4–9.5) or dependent yet nondifferential (Figure 9.3); the two axes cross to give four types.
- **Causal DAG vs "noncausal" diagram** (chapter-internal, §9.5) — a *causal DAG* (Hernán-Robins's restricted usage) is one in which **every** arrow has a well-defined-intervention interpretation; a **"noncausal" diagram** contains at least one arrow (e.g., obesity $`\to`$ death) for which no well-defined intervention exists, so its counterfactual is undefined. Much of the applied literature calls both "causal diagrams" — hence the scare-quotes.
- **$`H`$ vs $`U`$ (hidden vs unmeasured common cause)** (chapter-internal, §9.5) — both are unmeasured common causes, but **$`H`$** denotes one where the effect of one variable on another is *ill*-defined (the high-dimensional hidden parent, e.g., the biological determinants of body weight) and **$`U`$** one where it is *well*-defined. The book collapses the distinction outside this chapter and writes $`U`$ for both.

## Quotes

Direct verbatim quotes (page numbers refer to the book; pdf-page mapping per `chapter-manifest.yaml` offset = +9):

> "We say that there is measurement bias when the association between treatment and outcome is weakened or strengthened as a result of the process by which the study data are measured. Since measurement errors can occur under any study design—including both randomized experiments and observational studies—measurement bias need always be considered when interpreting effect estimates." — §9 intro

> "In the presence of measurement bias, the identifiability conditions of exchangeability, positivity, and consistency are insufficient to compute the causal effect of treatment A on outcome Y." — §9.1

> "Measurement bias arises in the presence of measurement error, but there is no single structure to summarize measurement error." — §9.2

> "The particular choice of terminology—unmeasured confounding versus bias due to mismeasurement of the confounders—is irrelevant for practical purposes." — §9.3

> "The general point is that effects can be identified whenever we have as much information in the data as the decision makers had to make their decisions, regardless of whether that information resulted from perfectly measured variables or from variables measured with error." — Fine Point 9.2

> "In this chapter and generally throughout the book, we restrict the term causal DAG to DAGs for which all arrows have a well-defined causal interpretation. Therefore, under our restriction and the current state of knowledge, Figure 9.13 is a 'noncausal' diagram." — §9.5

> "Yet, despite being causally wrong, this DAG is adequate for causal inference about the effect of treatment A on the outcome Y: regardless of whether we use the noncausal DAG in Figure 9.13 or the causal DAG in Figure 9.14, we conclude that all backdoor paths between A and Y are blocked by conditioning on L." — §9.6

> "A scientifically blind acceptance of DAGs with noncausal arrows may lead to incorrect conclusions for causal inference. This level of scrutiny is unnecessary for causal diagrams representing an electrical circuit in which all interventions are well-defined, but indispensable for the causal diagrams proposed in the health and social sciences." — §9.6

> "Therefore, in the remainder of this book, except for several well sign-posted exceptions, we will assume all DAGs are strictly causal in the sense that every arrow on the DAG represents a sufficiently well-defined intervention." — §9.6

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

## Open Questions

- **Q1**: The chapter asserts (Fine Point 9.1) that even independent nondifferential measurement error can reverse a trend for ordinal/continuous treatments when the conditional mean of $`A^*`$ given $`A`$ is nonmonotonic, citing Dosemeci-Wacholder-Lubin (1990) and Weinberg-Umbach-Greenland (1994). Is this trend-reversal result worth a dedicated pitfalls page (it directly contradicts the widespread "nondifferential error only biases toward the null" heuristic)? Defer to Tier 2 / user judgment.
- **Q2**: §9.3's "apparent effect modification by a mismeasured confounder" is a clean, frequently-encountered trap (a spurious interaction produced by differential confounder mismeasurement). Should this become a standalone pitfall page cross-linked from both the measurement-bias and effect-modification concept pages? Track when those concept pages are authored.
- **Q3**: The §9.5–§9.6 "noncausal arrows" material is foundational and heavily forward-references SWIGs (Technical Point 21.12), the front-door formula (Technical Point 7.4), recursive substitution (Technical Point 6.2), and path-specific effects (Chapter 23). Several of these target chapters are not yet ingested. Sequence them so the cross-chapter wikilinks resolve, and revisit whether the FFRCISTG / Richardson-Robins (2013) discussion warrants its own page.
- **Q4**: Is `paradigm: hybrid` or a single-school tag the better Tier-2 promotion target for ch9? Argument for hybrid: the measurement-error diagnosis is graph-theoretic (Pearl-adjacent) but the §9.4–§9.6 well-defined-intervention / FFRCISTG / SWIG / front-door material is squarely Robins-school — ch9 may be the *most* visibly hybrid chapter of Part I. Argument for a single label: the headline title-level contribution ("noncausal" diagrams) is a Robins-school argument about counterfactual well-definedness. Defer to Tier 2.
- **Q5**: Forward-references to sequence in the ingest queue so cross-chapter wikilinks resolve: Chapter 23 (path-specific effects, for the Fine Point 9.5 deferred proof), Chapter 21 (SWIGs / Technical Point 21.12), Chapter 7 (Figures 7.1/7.2/7.8/7.14 — already ingested). Concept pages measurement-bias, measurement-error, misclassification, well-defined-intervention are forward-references (dead wikilinks until authored), consistent with the lint check 5 pre-ingest forward-reference noise pattern.

<details>
<summary>Maintenance history</summary>

- 2026-05-30: Figure backfill — Docling had **bundled Figures 9.15–9.18** (p.11/book p.135) into ONE image mislabelled "Figure 9.18"; 9.15–9.17 had no manifest entry. Re-rasterised each individually via pdftocairo 300 DPI + Pillow autotrim, replacing the bundle; also corrected the reading order of 9.4/9.5 and 9.6/9.7 (Docling had transposed them). `## Figures` renumbered 16 → 19 in figure order; `extraction_caveats` records the 4 backfilled figures. Substantive layer unchanged → `audit-passed` preserved. Detection: new `check-figure-completeness.py`. Verification ladder: L3 (`/auto-run` figure-backfill).
- 2026-06-09: Figure-fidelity fixes from the vault-wide confirming audit (AI-side figure QC) — Figures 9.4-9.7 raw images were pairwise-swapped in the source page (9.4<->9.5 and 9.6<->9.7, an independent-vs-dependent differential-measurement-error mix-up); corrected the image links against the PDF and fixed the manifest fig_labels; removed leftover page-adjacency heuristic annotations from 1 caption. Substantive layer unchanged → status `audit-passed` preserved. Verification ladder: L3.
- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 1 fix applied: CH9-F01 corrected the TL;DR linear DAG notation for Figure 9.10 from the faulty linear chain `$A \to Y \to C \to C^*$` (which omitted the direct A->C arrow, making C not a collider) to the faithful `$A \to Y$, $A \to C \leftarrow Y$, $C \to C^*$`. status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-21 — [hardening-sweep] (full-80 batch1, audit-only — status stays ai-verified): clean. 3 blind finders (visual / structural / ref-provenance) returned 0 candidates; main-agent ch7-lesson spot-check (multi-year-cite completeness + section cross-refs) found no fidelity error. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch1.md`.

</details>
