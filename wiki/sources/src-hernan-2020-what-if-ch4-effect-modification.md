---
title: "What If — Chapter 4: Effect modification"
type: source
tags: [textbook, hernan-robins, what-if, ch4, effect-modification, stratification, matching, collapsibility, transportability, surrogate-effect-modifier, ATE, ATT, CATE]
created: 2026-05-12
last_updated: 2026-06-21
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
chapter_pages: "47-60"
chapter_pdf_pages: "56-69"
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://miguelhernan.org/whatifbook)

# What If — Chapter 4: Effect modification

## TL;DR

Chapter 4 introduces **effect modification** as the central tool for moving beyond population-marginal average causal effects and into subset-specific effects. The chapter argues that "there is not such a thing as the causal effect of treatment" — the causal effect depends on the characteristics of the population under study, and a marginal population-level average effect can mask qualitative heterogeneity across subsets. A variable $`V`$ is an **effect modifier** of the effect of $`A`$ on $`Y`$ when the average causal effect of $`A`$ on $`Y`$ varies across levels of $`V`$; this is defined relative to an effect measure (additive vs multiplicative), and the chapter formalizes both **additive effect modification** ($`E[Y^{a=1} - Y^{a=0}|V=1] \neq E[Y^{a=1} - Y^{a=0}|V=0]`$) and **multiplicative effect modification** (analogous condition on the ratio of counterfactual risks). Three pedagogical moves anchor the chapter: (1) **stratification** is the canonical procedure for identifying effect modification — compute the causal effect within each stratum of $`V`$, after adjusting for any confounders $`L`$ via standardization or IP weighting in each stratum; (2) the distinction between **surrogate** effect modifiers (e.g., nationality as a marker for surgical-quality differences) and **causal** effect modifiers; (3) the difference between using stratification to **identify effect modification by $`V`$** versus using stratification as a **form of adjustment for $`L`$**. The chapter ends by comparing four adjustment methods — standardization, IP weighting, stratification/restriction, matching — and showing on Tables 4.3-4.4 that they generally produce different effect estimates because they target different estimands (marginal in the population vs conditional in a stratum vs in the treated vs in the untreated), not because one is "better" than another. Fine Point 4.3 introduces **collapsibility**: the risk ratio and risk difference are collapsible (the population effect is a weighted average of stratum-specific effects), but the **odds ratio is non-collapsible** and can lie outside the range of stratum-specific odds ratios even under exchangeability — Greenland, Robins, and Pearl (1999). Causal-graph treatment of surrogate vs causal modifiers is deferred to §6.6; the related but distinct concept of **interaction** is the subject of Chapter 5.

## Background

Chapter 4 sits at the conceptual hinge between Chapters 1-3 (which built the potential-outcomes apparatus for average causal effects in entire populations under exchangeability, positivity, and consistency) and Chapter 5 (which formalizes **interaction** as a causal concept distinct from effect modification). The chapter opens by re-using the 20-individual Zeus's-extended-family dataset of Table 1.1 — augmented with an indicator $`V`$ for sex (women in the first 10 rows, men in the last 10) — to demonstrate that the null marginal average causal effect of heart transplant $`A`$ on death $`Y`$ reported in Chapter 1 ($`\Pr[Y^{a=1}=1] / \Pr[Y^{a=0}=1] = 1`$) can mask qualitative heterogeneity by sex: a harmful effect in women ($`\text{RD}=0.2`$, $`\text{RR}=1.5`$) cancelled exactly by a beneficial effect in men ($`\text{RD}=-0.2`$, $`\text{RR}=2/3`$). The chapter is motivated by a policy framing: when an intervention reaches every household (fluoridation), the marginal effect is what matters; when the intervention can be **targeted** to subsets, or when findings must be **transported** to a population with different effect-modifier distributions, subset-specific effects are the load-bearing quantities. The transportability framing (section 4.3) explicitly links to Hernán and VanderWeele (2011), Pearl and Bareinboim (2014), and Dahabreh and Hernán (2019) on cross-population generalizability.

**Paradigm note (low confidence — see frontmatter)**: Ch 4 is tagged `paradigm: hybrid` for the same reason ch2 / ch3 / ch11 were so tagged. The chapter is built squarely on the Rubin-school potential-outcomes apparatus ($`Y^a`$ counterfactuals, exchangeability, the distinction between observed and counterfactual outcomes) but executes its adjustment / identification arguments using Robins-school methods (IP weighting via $`\text{Pr}[A=a'|L] / f(A|L)`$ weights derived in Hernán and Robins 2006a; standardization via $`\sum_l E[Y|A=a, L=l] \text{Pr}[L=l|A=a']`$; conditional exchangeability $`Y^a \perp\!\!\!\perp A | L`$). Pearl-school causal-graph apparatus is referenced as forward (§6.6 for graphical representation of surrogate vs causal modifiers; Pearl and Bareinboim 2014 for transportability) but not used to identify effect modification in the chapter itself. The five-question mantra (CLAUDE.md §Workflow) caps `confidence_in_my_understanding` at `low` because (i) the chapter's substantive content is paradigm-spanning rather than paradigm-specific, (ii) the `hybrid` tag is itself a judgment call for which a vault-wide convention has not yet been settled (deferred to Phase 1 per ch3 Gate #2 / ch11 Gate #3 deferral pattern), and (iii) `chapter-manifest.yaml` does not pre-classify paradigm for chapter 4 specifically. Consistent with ch3 and ch11, paradigm classification is best resolved at Phase 1 vault-wide review.

**Estimand note (low confidence)**: The chapter explicitly discusses **multiple estimands** — the average causal effect in the entire population (marginal ATE), the conditional causal effect within strata of $`V`$ (CATE-by-$`V`$), the conditional effect within strata of confounders $`L`$ (CATE-by-$`L`$), the average causal effect in the treated (ATT, via Fine Point 4.1 and Technical Point 4.1), the average causal effect in the untreated (ATU, computed via matching in §4.5), and the effect on a different outcome $`Z`$ (blood pressure, in Table 4.3). The vault `estimand` enum (CLAUDE.md §Schema: `ATE / ATT / CATE / LATE / ITT / per-protocol / NDE / NIE / CDE / TCE`) covers ATE / ATT / CATE explicitly; ATU has no dedicated slot and is treated as a population-mirror of ATT. The page is tagged `estimand: ATE` because the chapter's primary pedagogical scaffold remains the marginal-vs-stratified contrast — every "the effect on $`Y`$" computation in §4.1–§4.4 references the ATE first, then shows how stratification yields CATE-by-$`V`$ and CATE-by-$`L`$; §4.5 then introduces ATT/ATU as one further refinement and §4.6 compares all of them on Table 4.3's outcome $`Z`$. The CATE / ATT / ATU dimensions are documented in the `tags:` array and in §Methods below. Hedging via `confidence_in_my_understanding: low` is consistent with the Gate-deferral pattern.

## Methods

Ch 4 is methodological pedagogy on the **definition** and **detection** of effect modification, plus a comparative review of four adjustment methods through the lens of *what estimand each one targets*. The substance is the conceptual apparatus, not original empirics.

**§4.1 Heterogeneity of treatment effects**:
- **Setup**: 20-individual Zeus dataset (Table 4.1), augmented with sex indicator $`V`$ ($`V = 1`$ women in rows 1-10, $`V = 0`$ men in rows 11-20). Counterfactual outcomes $`Y^{a=0}`$ and $`Y^{a=1}`$ visible per individual (as in Table 1.1).
- **Definition of effect modifier**: $`V`$ is a modifier of the effect of $`A`$ on $`Y`$ when the average causal effect of $`A`$ on $`Y`$ varies across levels of $`V`$. The definition is **effect-measure-relative**: the presence of effect modification depends on whether one uses the risk difference or the risk ratio (or another measure).
- **Additive effect modification** (sidebar): $`E[Y^{a=1} - Y^{a=0}|V = 1] \neq E[Y^{a=1} - Y^{a=0}|V = 0]`$.
- **Multiplicative effect modification** (sidebar): $`E[Y^{a=1}|V = 1] / E[Y^{a=0}|V = 1] \neq E[Y^{a=1}|V = 0] / E[Y^{a=0}|V = 0]`$.
- **Restriction on $`V`$**: "We only consider variables $`V`$ that are not affected by treatment $`A`$ as effect modifiers." Modifiers must be pre-treatment (or otherwise causally upstream of $`A`$).
- **Qualitative effect modification**: causal effects in different strata of $`V`$ are in opposite directions. In Table 4.1 the causal RR is $`>1`$ in women ($`V=1`$) and $`<1`$ in men ($`V=0`$), and the causal RD is $`>0`$ in women and $`<0`$ in men — i.e., qualitative effect modification.
- **Asymmetry between scales**: in the presence of qualitative effect modification, additive effect modification implies multiplicative and vice versa. In the **absence** of qualitative effect modification, one can find modification on one scale but not the other — illustrated with the second hypothetical study where $`\Pr[Y^{a=0}=1|V=1]=0.8`$, $`\Pr[Y^{a=1}=1|V=1]=0.9`$, $`\Pr[Y^{a=0}=1|V=0]=0.1`$, $`\Pr[Y^{a=1}=1|V=0]=0.2`$: same additive RD of 0.1 in both strata, but different multiplicative RR ($`0.9/0.8 = 1.1`$ vs $`0.2/0.1 = 2`$).
- **Effect-measure modification terminology**: some authors use "effect-measure modification" rather than "effect modification" to emphasize the dependence on choice of effect measure.
- **Why odds-ratio modification is excluded**: chapter sidebar — "We do not consider effect modification on the odds ratio scale because the odds ratio is rarely, if ever, the parameter of interest for causal inference." Fine Point 4.3 develops the non-collapsibility argument that motivates this exclusion.
- **No-heterogeneity exception (sharp null)**: when the sharp null hypothesis of no individual causal effect holds, no effect-measure heterogeneity is possible because the effect is null for every individual.

**§4.2 Stratification to identify effect modification**:
- **Procedure for marginally randomized experiment**: when treatment $`A`$ is unconditionally randomized, the causal risk difference in stratum $`V=v`$ is identified by the observed associational risk difference within that stratum, $`\Pr[Y=1|A=1, V=v] - \Pr[Y=1|A=0, V=v]`$. Identifying effect modification by $`V`$ reduces to computing the association measure in each level of $`V`$.
- **Procedure for conditionally randomized experiment / observational study under conditional exchangeability**: two-stage procedure — (1) stratify by $`V`$, (2) **within each stratum of $`V`$**, adjust for $`L`$ via standardization (or, equivalently, IP weighting with weights depending on $`L`$).
- **Worked example (Greeks/Romans, Tables 2.2 + 4.2)**: 40-person population partitioned 20 Greek ($`V=1`$) / 20 Roman ($`V=0`$); transplant $`A`$ randomly assigned with probability 0.75 to $`L=1`$ (severe) and 0.50 to $`L=0`$. Marginal population risks: $`\Pr[Y^{a=1}=1] = 0.55`$, $`\Pr[Y^{a=0}=1] = 0.40`$ → RD = 0.15, RR = 1.375. Stratified causal effects: Greeks stratum RD = 0, RR = 1; Romans stratum RD = 0.3, RR = 2 (from $`\Pr[Y^{a=1}=1|V=0] = 0.6`$ and $`\Pr[Y^{a=0}=1|V=0] = 0.3`$). Conclusion: additive **and** multiplicative effect modification by nationality, non-qualitative (effect is harmful or null in both strata).
- **Surrogate vs causal effect modifiers**: nationality may be a marker for an underlying causal modifier (e.g., quality of heart surgery). "Whenever we want to emphasize this distinction, we will refer to nationality as a surrogate effect modifier, and to quality of care as a causal effect modifier." Forward to §6.6 for graphical representation.
- **Terminology caveat**: because "effect modification by $`V`$" does not imply $`V`$ plays a causal role, some authors prefer the more neutral "effect heterogeneity across strata of $`V`$." Chapter 5 will reserve a distinct **interaction** concept for the causal-role case.

**§4.3 Why care about effect modification** — three reasons:
1. **Average causal effect varies with effect-modifier prevalence**: the marginal average effect in a population depends on the distribution of effect modifiers in that population. The Table 4.1 marginal effect is null because women (harmful effect) and men (beneficial effect) are 50/50; a graduating-college-students population (women-heavy) would yield a harmful marginal effect. For non-qualitative modification, magnitude (but not direction) varies across populations.
2. **Identification of subsets that benefit most**: useful for targeted intervention. The Table 4.1 prescription would treat men only (if qualitative modification by sex is known and no other information is available). **Additive modification** is the appropriate scale for this purpose — in the absence of additive modification, learning that there is multiplicative effect modification "may not be very helpful for decision making." Multiplicative modification can be a consequence of differences in baseline risk $`\Pr[Y^{a=0}=1|V=v]`$ across $`v`$, not of differential effectiveness. The chapter recommends reporting the absolute counterfactual risks $`\Pr[Y^{a=1}=1|V=v]`$ and $`\Pr[Y^{a=0}=1|V=v]`$ rather than just ratios/differences.
3. **Mechanistic insight**: effect modification can illuminate biological, social, or other mechanisms — e.g., HIV-infection-risk difference between circumcised and uncircumcised men.

**Transportability** (introduced in §4.3 + Fine Point 4.2): the extrapolation of causal effects across populations. Transportability requires similarity between study and target populations in: (a) distribution of effect modifiers, (b) definition of treatment, (c) interference patterns. Stratum-specific (conditional) effects may transport better than marginal effects, but unmeasured / unknown causal effect modifiers limit even this. Methods literature cited: Westreich et al. (2017), Rudolph and van der Laan (2017), Dahabreh et al. (2020b). Parachute counter-example: Smith and Pell (2003) — no major modifiers of the effect of parachute use on death after "gravitational challenge."

**§4.4 Stratification as a form of adjustment**:
- **Two distinct uses of stratification**: (a) to identify effect modification by $`V`$ (the §4.2 procedure); (b) to adjust for confounders $`L`$ (the more common use). These uses are **not interchangeable**: when stratification is used for adjustment, all variables $`L`$ required for conditional exchangeability must be included in the stratification, even those of no substantive interest. In contrast, the §4.2 procedure stratifies by $`V`$ only and uses standardization or IP weighting to adjust for $`L`$.
- **Conditional effect measures from stratification**: under conditional exchangeability $`Y^a \perp\!\!\!\perp A | L`$, the associational RR in stratum $`L=l`$ equals the causal RR in that stratum, i.e., $`\Pr[Y=1|A=1, L=l] / \Pr[Y=1|A=0, L=l] = \Pr[Y^{a=1}=1|L=l] / \Pr[Y^{a=0}=1|L=l]`$. These are **conditional** effect measures — one per stratum, none of them is the marginal average causal effect in the entire population.
- **Stratification requires positivity in every stratum** — "the causal effect cannot be computed in subsets $`L = l`$ in which there are only treated, or untreated, individuals."
- **Restriction**: when one computes the effect in only some strata, this is restriction — i.e., stratification applied to a single subset (or a few subsets). Restriction is the canonical fix for failed positivity: limit causal inference to the strata where positivity holds.
- **Limitations of stratification as adjustment**: (i) requires stratifying by **all** variables $`L`$ needed for conditional exchangeability, regardless of substantive interest; (ii) non-collapsibility of the odds ratio (Fine Point 4.3); (iii) inappropriate adjustment when $`L`$ is a time-varying covariate affected by prior treatment — handled in Part III.

**§4.5 Matching as another form of adjustment**:
- **Goal**: construct a subset of the population in which $`L`$ has the same distribution in treated and untreated. Under conditional exchangeability given $`L`$, the matched subset achieves **unconditional exchangeability** of treated and untreated.
- **Matched-pair example**: 7 matched pairs from Table 2.2 ((Rheia-Hestia, Kronos-Poseidon, ...) under matching on $`L`$. In the matched subset, risk in treated = risk in untreated = $`3/7`$ → causal RR = 1.
- **Estimand the matched effect represents**: the causal effect in the **chosen group** (typically the smaller group). When matching untreated → treated, the chosen group is the untreated, so the effect is the average causal effect in the untreated (ATU). The chapter notes "in settings with fewer treated than untreated individuals across all strata of $`L`$, we generally compute the effect in the treated" (ATT).
- **Matching ensures positivity in the matched population** — strata with only treated or only untreated are excluded by construction.
- **Frequency matching vs individual matching**: matching can be one-to-one, one-to-many, or by frequency (e.g., choosing treated individuals to ensure 70% have $`L=1`$ matches untreated 70% $`L=1`$).
- **Cohort vs case-control caveat**: the chapter's matching discussion applies to **cohort studies only**. In case-control designs (briefly mentioned, with forward to Ch 8), matching is on case status rather than treatment, and matching on the matching factors does **not** yield unconditional exchangeability of treated/untreated in the matched population — stratification by the matching factors is still required.
- **Approximate matching**: as the number of matching factors grows, exact matches become rare; the chapter notes a vast literature on approximate matching with forward reference to Stuart (2010).
- **Effect modifiers in matched populations**: the distribution of causal effect modifiers in the matched subset will generally differ from that in the unmatched population — so the effect-modifier-prevalence consideration of §4.3 applies.

**§4.6 Effect modification and adjustment methods** — the four-method comparison:
- **Method classification by estimand**:
  - **Standardization and IP weighting**: can target either **marginal** effects (in the entire population) or **conditional** effects.
  - **Stratification / restriction and matching**: target only **conditional** effects in subsets of the population.
- **Common requirements**: all four methods require exchangeability and positivity, but the *scope* of the requirement depends on the target estimand — conditional effect among $`L=l`$ needs exchangeability + positivity in that subset only; marginal effect needs them in all levels of $`L`$.
- **Convergence under no effect modification**: when there is no effect modification, all four methods yield the **same** effect measure value. This is the Table 2.2 case where standardization, IP weighting, stratification, and matching all give a causal RR of 1.
- **Divergence under effect modification** (Table 4.3 worked example on blood pressure $`Z`$): the same population, the same exchangeability assumption $`Z^a \perp\!\!\!\perp A | L`$, yields four different effect estimates:
  - Standardization / IP weighting (marginal in population): $`\Pr[Z^{a=1}=1] / \Pr[Z^{a=0}=1] = 0.8`$.
  - Stratification (conditional on $`L=0`$): $`2.0`$.
  - Stratification (conditional on $`L=1`$): $`0.5`$.
  - Matching (effect in the untreated, with the same 7 matched pairs): $`1.0`$.
- **Interpretation**: all four estimates are correct — they answer different causal questions about different (sub)populations. "[O]ne investigator who used IP weighting (and computed the effect in the entire population) and another one who used matching (and computed the effect in the untreated) need not engage in a debate about the superiority of one analytic approach over the other. Their discrepant effect measures result from the different causal question asked by each investigator."
- **Pre-requisite for meaningful causal inference**: well-characterized target population. Ch 3 established that well-defined causal effects are a prerequisite; Ch 4 adds that well-characterized target subset is another.

**Fine Point 4.1 — Effect in the treated**: counterfactual definition $`\Pr[Y^{a=1}=1|A=1] - \Pr[Y^{a=0}=1|A=1]`$; observed-data analogue via consistency: $`\Pr[Y=1|A=1] - \Pr[Y^{a=0}=1|A=1]`$. The causal risk ratio in the treated is **also known as the standardized morbidity ratio (SMR)**. Analogous quantities for the untreated by swapping $`A=1 \to A=0`$. The effect-in-treated may differ from the population effect when the distribution of individual causal effects differs between treated and untreated — formally, the treatment group $`A=1`$ acts as a marker for the unmeasured factors responsible for between-group modification. Modification "by treatment $`A`$" itself is not used because it sounds confusing — the modification is by unidentified variables differentially distributed across treatment groups. Effect in the treated/untreated does **not directly generalize** to time-varying treatments (Part III).

**Technical Point 4.1 — Computing the effect in the treated**: under **partial exchangeability** $`Y^{a=0} \perp\!\!\!\perp A | L`$ (weaker than full conditional exchangeability), counterfactual means of the form $`E[Y^a|A=a']`$ are computed via:
- **Standardization**: $`E[Y^a|A=a'] = \sum_l E[Y|A=a, L=l] \Pr[L=l|A=a']`$. References: Miettinen (1972), Greenland and Rothman (2008) for standardized risk ratios.
- **IP weighting**: $`E[Y^a|A=a'] = E\left[\frac{I(A=a)Y}{f(A|L)} \Pr[A=a'|L]\right] / E\left[\frac{I(A=a)}{f(A|L)} \Pr[A=a'|L]\right]`$, i.e., weights $`\Pr[A=a'|L] / f(A|L)`$. Derived for dichotomous $`A`$ by Sato and Matsuyama (2003); Hernán and Robins (2006a) for full details.

**Technical Point 4.2 — Pooling of stratum-specific effect measures**: Until Ch 10 the chapters assume the entire population is observed; in practice, estimation from finite samples motivates pooling. **Pooling methods** — Woolf, Mantel-Haenszel, maximum likelihood — combine stratum-specific effect measures into a single "common" effect measure with reduced variance. Pooling is appropriate when the stratum-specific causal effects are believed equal (variability is sampling noise, not effect modification); inappropriate when stratum-specific effects truly differ. Saturated-in-$`L`$ regression models (no product terms between $`A`$ and $`L`$) are an equivalent way to compute pooled effects. The example: Mantel-Haenszel stratum-specific RR for $`Z`$ is 0.88; meaningful only if the truth-level stratum-specific RRs of 2 and 0.5 are sampling-noise variants of one common RR — otherwise the MH RR cannot be easily interpreted. Cross-references: Greenland and Rothman (2008) for review; Dahabreh et al. (2020a) for parallel issues in meta-analysis.

**Technical Point 4.3 — Relation between marginal and conditional causal risk ratios**: The marginal RR is a weighted average of stratum-specific RRs, with weights $`w(l) = \Pr[Y^{a=0}=1|L=l] \Pr[L=l] / \Pr[Y^{a=0}=1]`$, $`\sum_l w(l) = 1`$. In the Table 4.3 example, conditional RRs are 0.5 and 2.0; the marginal RR will be $`<1`$ iff $`\Pr[Y^{a=0}=1|L=1] / \Pr[Y^{a=0}=1|L=0] > 2 \Pr[L=0] / \Pr[L=1]`$.

**Fine Point 4.2 — Transportability**: see §Methods section above; the Fine Point is the canonical formulation.

**Fine Point 4.3 — Collapsibility and the odds ratio** (key contribution of Ch 4):
- **Collapsibility** (formal): an effect measure is **collapsible** when the population effect measure equals a weighted average of the stratum-specific effect measures (and therefore must lie within the range of stratum-specific values).
- **Risk ratio and risk difference are collapsible** in follow-up studies (Greenland 1987).
- **Odds ratio is non-collapsible** — the population odds ratio can lie **outside** the range of stratum-specific odds ratios even when treated and untreated are exchangeable. Hypothetical Table 4.4 (altitude $`A`$ → depression $`Y`$, sex $`V`$): $`\Pr[Y=1|A=1]/\Pr[Y=1|A=0] = 2.3`$ marginal RR; marginal OR $`= 5.4`$; stratum-specific (sex-specific) ORs are 6 for both men and women — i.e., the marginal OR (5.4) is smaller than both stratum-specific ORs (6, 6). **Why**: in the example, $`V`$ is an independent risk factor for $`Y`$ and $`A`$ is independent of $`V`$ (randomized) — but the OR's logit transform creates the divergence per Miettinen and Cook (1981).
- **Special cases**: odds ratio is collapsible under the sharp null (all effects equal the null value); approximately collapsible when the outcome is rare ($`<10\%`$) in every stratum.
- **Implications**: (i) the change in OR between conditional and unconditional analyses is **not** a valid test for exchangeability — Greenland, Robins, and Pearl (1999); (ii) the OR's non-collapsibility is a special case of Jensen's inequality (Samuels 1981); (iii) this is the chapter's principal reason for excluding odds-ratio modification from the effect-modifier framework.

## Identification

Ch 4's identification machinery is **inherited** from Chapters 2-3: the assumptions required for the causal effects discussed are exchangeability (marginal in randomized experiments; conditional $`Y^a \perp\!\!\!\perp A | L`$ in observational studies), positivity (within each stratum used for stratification or matching), and consistency (used implicitly when observed risks $`\Pr[Y=1|A=a]`$ are read as counterfactual risks $`\Pr[Y^a=1]`$ in randomized settings).

**New identification points specific to Ch 4**:

1. **Partial exchangeability for effect-in-the-treated / effect-in-the-untreated** (Technical Point 4.1): computing $`E[Y^{a=0}|A=1]`$ (the counterfactual mean of "had they been untreated" among the treated) requires only the **partial** exchangeability assumption $`Y^{a=0} \perp\!\!\!\perp A | L`$. The treatment-specific-subset estimand is **weaker-identified** than the population marginal estimand — full exchangeability $`Y^a \perp\!\!\!\perp A | L`$ for both values of $`a`$ is not needed. This is methodologically important: studies that can only justify one-arm exchangeability (e.g., the untreated arm) can still identify the effect in the treated under SMR/Sato-Matsuyama machinery.

2. **Positivity requirement for stratification** (§4.4 margin sidebar): stratification requires positivity **within every stratum used**. For stratum $`L=l`$ this means $`0 < \Pr[A=1|L=l] < 1`$. Positivity failure in some strata is the canonical motivation for **restriction** (§4.4) — limit causal inference to the strata where positivity holds.

3. **No-affected-by-treatment requirement on effect modifiers** (§4.1): "We only consider variables $`V`$ that are not affected by treatment $`A`$ as effect modifiers." This is a structural (causal-DAG) restriction, not an identification assumption per se — it ensures that conditioning on $`V`$ does not introduce collider-stratification bias. Forward to §6.6 for the graphical formalization.

4. **Surrogate vs causal modifiers as a structural distinction** (§4.2 + §6.6 forward): the surrogate-vs-causal distinction is itself an identification-adjacent question — when $`V`$ is a marker for an upstream causal modifier, the "effect modification by $`V`$" we identify is a function of the joint distribution of $`V`$ and the true modifier, not of $`V`$ alone. The chapter notes this informally; §6.6 develops the graphical apparatus.

5. **Collapsibility as an identification-adjacent property** (Fine Point 4.3): the OR's non-collapsibility means that the OR cannot be expressed as a weighted average of stratum-specific ORs, even under correct identification. This is a property of the effect-measure scale, not a failure of any assumption — the chapter uses it to motivate why **odds-ratio modification is not used** as an effect-modifier indicator, and why differences between marginal and conditional ORs cannot diagnose lack of exchangeability.

6. **Estimand-method matching**: a methodologically novel identification point — identification is **relative to the target estimand**. Standardization / IP weighting identify the marginal ATE under conditional exchangeability + positivity in all $`L`$ levels; stratification / matching identify conditional or treatment-specific estimands under exchangeability + positivity in the relevant subset only. The four methods discussed in §4.6 are not "competing estimators of the same thing" but tools for **different identification programs**.

Punted to subsequent chapters / Part III: time-varying $`V`$ and $`L`$, time-varying effect modification, interference (Fine Point 4.2 mentions it for transportability but defers; main interference treatment is Ch 1 Fine Point 1.1 + Part III), case-control matching (briefly mentioned, forward to Ch 8), causal-graph treatment of effect modifiers (§6.6), the distinction between effect modification and **interaction** (Ch 5).

## Results

A textbook chapter has no original empirical results; the chapter uses six tables and one figure plus three Fine Points and three Technical Points to motivate concepts. Verbatim numbers below.

**Table 4.1 — sex-stratified effect of $`A`$ on $`Y`$** (Zeus's family + sex column):
- Women ($`V=1`$, rows 1-10): $`\Pr[Y^{a=1}=1|V=1] = 6/10 = 0.6`$; $`\Pr[Y^{a=0}=1|V=1] = 4/10 = 0.4`$. Causal RR = $`1.5`$, causal RD = $`+0.2`$ (heart transplant **increases** risk of death in women).
- Men ($`V=0`$, rows 11-20): $`\Pr[Y^{a=1}=1|V=0] = 4/10 = 0.4`$; $`\Pr[Y^{a=0}=1|V=0] = 6/10 = 0.6`$. Causal RR = $`0.4/0.6 = 2/3`$, causal RD = $`-0.2`$ (heart transplant **decreases** risk of death in men).
- Marginal (entire 20-person population): causal RR = $`1`$, causal RD = $`0`$ (null, as in Table 1.1). The two sex-specific effects of equal magnitude and opposite sign cancel out under the 50/50 sex distribution.

**§4.1 second example — additive vs multiplicative dissociation** (hypothetical):
- $`\Pr[Y^{a=0}=1|V=1] = 0.8`$, $`\Pr[Y^{a=1}=1|V=1] = 0.9`$ → RD $`= 0.1`$, RR $`= 1.1`$.
- $`\Pr[Y^{a=0}=1|V=0] = 0.1`$, $`\Pr[Y^{a=1}=1|V=0] = 0.2`$ → RD $`= 0.1`$, RR $`= 2`$.
- Additive RD same in both strata (0.1) → **no additive modification**. RR different (1.1 vs 2) → **multiplicative modification**. Illustrates that modification on one scale does not imply modification on the other in the absence of qualitative modification.

**Tables 2.2 + 4.2 — nationality-stratified effect under conditional randomization** (40-person Greek/Roman population):
- Marginal (entire 40-person population): $`\Pr[Y^{a=1}=1] = 0.55`$, $`\Pr[Y^{a=0}=1] = 0.40`$. Causal RR = $`1.375`$, causal RD = $`0.15`$. (Computed under conditional exchangeability $`Y^a \perp\!\!\!\perp A | L`$ via standardization or IP weighting.)
- Greeks ($`V=1`$): $`\Pr[Y^{a=1}=1|V=1] = \Pr[Y^{a=0}=1|V=1]`$ (causal RD = 0, causal RR = 1). (Numerical values per Ch 2.)
- Romans ($`V=0`$): $`\Pr[Y^{a=1}=1|V=0] = 0.6`$, $`\Pr[Y^{a=0}=1|V=0] = 0.3`$. Causal RR = $`2`$, causal RD = $`0.3`$.
- Conclusion: additive **and** multiplicative effect modification by nationality, non-qualitative.

**§4.5 Matching on $`L`$ — 7 matched pairs from Table 2.2**: Rheia-Hestia, Kronos-Poseidon, Demeter-Hera, Hades-Zeus (4 pairs in $`L=0`$); Artemis-Ares, Apollo-Aphrodite, Leto-Hermes (3 pairs in $`L=1`$). In the matched subset of 14 people: risk in treated = $`3/7`$, risk in untreated = $`3/7`$ → causal RR = $`1`$. Proportion in critical condition ($`L=1`$): $`3/7`$ in both groups by design.

**Table 4.3 — four-method comparison on outcome $`Z`$ (blood pressure)** (20-person heart transplant population, exchangeability $`Z^a \perp\!\!\!\perp A | L`$):
- Standardization / IP weighting (marginal in entire population): $`\Pr[Z^{a=1}=1] / \Pr[Z^{a=0}=1] = 0.8`$.
- Stratification, conditional on $`L=0`$: causal RR = $`2.0`$.
- Stratification, conditional on $`L=1`$: causal RR = $`0.5`$.
- Matching (effect in untreated, 7 matched pairs as above): causal RR = $`1.0`$.
- The four methods produce four different but mutually consistent estimates of four different causal estimands.

**Table 4.4 — collapsibility example** (altitude $`A`$ → depression $`Y`$ in 20 not-depressed individuals; sex $`V`$; effectively $`Y^a \perp\!\!\!\perp A`$):
- Marginal: $`\Pr[Y=1|A=1] / \Pr[Y=1|A=0] = 2.3`$ (causal RR).
- Marginal: $`\Pr[Y^{a=1}=1] \Pr[Y^{a=1}=0]^{-1} / \Pr[Y^{a=0}=1] \Pr[Y^{a=0}=0]^{-1} = 5.4`$ (causal OR).
- Sex-stratified causal RR: $`2`$ in men ($`V=0`$); $`3`$ in women ($`V=1`$).
- Sex-stratified causal OR: $`6`$ in men; $`6`$ in women.
- **Key observation**: marginal OR ($`5.4`$) is **smaller** than both stratum-specific ORs ($`6`$, $`6`$). Marginal RR ($`2.3`$) lies between stratum-specific RRs ($`2`$, $`3`$) — collapsibility holds for RR.
- Numerical demonstration of OR non-collapsibility under exchangeability — Greenland, Robins, and Pearl (1999); Greenland (1987).

## Figures

### Figure 4.1 (page 5)
*[Figure omitted from the reader edition; see the original source.]* Figure 4.1
*Figure 4.1. Source: Hernán & Robins (2020), What If Ch4 Effect Modification, p.51.*

### Table 4.1 (page 1)
*[Figure omitted from the reader edition; see the original source.]* Table 4.1
*Table 4.1. Source: Hernán & Robins (2020), What If Ch4 Effect Modification, p.47.*

### Table 4.2 — Stratum V = 0 (page 3)
*[Figure omitted from the reader edition; see the original source.]* Table 4.2 (Stratum V = 0)
*Table 4.2 (Stratum V = 0). Source: Hernán & Robins (2020), What If Ch4 Effect Modification, p.49.*

### Table 4.3 (page 11)
*[Figure omitted from the reader edition; see the original source.]* Table 4.3
*Table 4.3. Source: Hernán & Robins (2020), What If Ch4 Effect Modification, p.57.*

### Table 4.4 (page 12)
*[Figure omitted from the reader edition; see the original source.]* Table 4.4
*Table 4.4. Source: Hernán & Robins (2020), What If Ch4 Effect Modification, p.58.*

## Limitations

Ch 4 is explicit about the limits of its framework.

- **Effect modification is effect-measure-relative** (§4.1, §4.3): there is no scale-free statement of "effect modification exists." A finding of "modification" on one scale carries no implication for another scale in the absence of qualitative modification. Practitioners are advised to **report absolute counterfactual risks** $`\Pr[Y^{a}=1|V=v]`$ for each $`a`$ and $`v`$ rather than just ratios or differences.
- **Surrogate vs causal modifier distinction requires substantive knowledge** (§4.2): without external knowledge, observed effect modification by $`V`$ does not establish a causal role for $`V`$. Chapter 5's interaction concept addresses the causal-role question explicitly.
- **Stratification requires complete-stratum positivity** (§4.4): effects cannot be computed in strata where positivity fails. Restriction is the only fix.
- **Stratification-as-adjustment forces evaluation of all-$`L`$ modification regardless of substantive interest** (§4.4): the analyst must stratify by every variable in $`L`$, not just by the modifiers of substantive interest. Standardization or IP weighting **separates** the modification question ($`V`$) from the adjustment question ($`L`$); stratification couples them.
- **Matching changes the distribution of effect modifiers in the matched subset** (§4.5): the matched-population effect-modifier mix differs from the unmatched-population mix; transportability considerations apply to matching as well as to subset effects.
- **Cohort-only matching guarantee** (§4.5): the unconditional-exchangeability-of-matched-subset result applies to cohort studies, not to case-control designs.
- **Time-varying treatments not addressed** (Fine Point 4.1 + §4.3): effect-in-the-treated and effect-in-the-untreated do not directly generalize to time-varying treatments — deferred to Part III.
- **Pooling assumes equal stratum-specific effects** (Technical Point 4.2): pooled effect measures (Mantel-Haenszel, Woolf, ML) are only meaningful when the stratum-specific effects are believed equal — otherwise the pooled measure has no straightforward interpretation. Standard sample-size-driven variability vs true heterogeneity is "not always obvious" to distinguish.
- **Odds-ratio modification is excluded by design** (§4.1 sidebar + Fine Point 4.3): the OR's non-collapsibility means OR-modification cannot be cleanly interpreted; the chapter excludes it from the effect-modifier framework. Practitioners reporting OR-modification are using a non-collapsible scale.
- **Transportability is an unverifiable assumption** (§4.3 + Fine Point 4.2): "Hence, transportability of causal effects is an unverifiable assumption that relies heavily on subject-matter knowledge." The chapter does not provide a formal test for transportability — only a structural framework (similarity in effect-modifier distribution, treatment definition, interference patterns).
- **Interaction vs effect modification not yet distinguished** (§4.2 + §4.3 endings): the terms are "sometimes used as synonymous in the scientific literature." Ch 5 reserves "interaction" for the causal-role case; readers of Ch 4 alone may conflate the two.

## Connections

Companion vault pages already present:

- [src-hernan-2020-what-if-ch1-a-definition-of-causal-effect](src-hernan-2020-what-if-ch1-a-definition-of-causal-effect.md) — defines $`Y^a`$, marginal average causal effect, and the Table 1.1 baseline that Ch 4's Table 4.1 augments with sex $`V`$.
- [src-hernan-2020-what-if-ch2-randomized-experiments](src-hernan-2020-what-if-ch2-randomized-experiments.md) (extends) — Ch 2 defines marginal vs conditional randomization, standardization, and IP weighting on Table 2.2 — Ch 4 reuses Table 2.2 (with the Roman/Greek expansion in Table 4.2) for the within-stratum standardization and IP-weighting procedure. The Greek-stratum effect (RR=1, RD=0) is computed in Ch 2 and re-cited in Ch 4 §4.2.
- [src-hernan-2020-what-if-ch3-observational-studies](src-hernan-2020-what-if-ch3-observational-studies.md) (extends) — Ch 3 establishes conditional exchangeability $`Y^a \perp\!\!\!\perp A | L`$ as the observational-study identification assumption; Ch 4 reuses it for the Greek/Roman stratified analysis under conditional randomization and observationally. Ch 3's distinction between identification assumptions and modeling assumptions is presupposed in Ch 4 (the chapter assumes correctly identified marginal effects and asks about within-stratum heterogeneity, not about violations of marginal identification).
- [src-hernan-2020-what-if-ch11-why-model](src-hernan-2020-what-if-ch11-why-model.md) (extends) — Ch 11's parametric vs nonparametric apparatus + bias-variance trade-off frame becomes load-bearing in Part II when the four methods of §4.6 are implemented with finite-sample parametric models. Ch 4's stratification + standardization + IP weighting + matching are introduced as nonparametric procedures in the Ch 11 sense (saturated, no a priori restrictions); Part II's chapters extend them with parametric models.

Forward-references in prose (target pages not yet ingested):

- **Chapter 5 (interaction)**: [src-hernan-2020-what-if-ch5-interaction](src-hernan-2020-what-if-ch5-interaction.md) (forward) — interaction as a causal concept distinct from effect modification. Ch 4 ends by explicitly flagging the distinction; Ch 5 develops it via the joint potential outcomes $`Y^{a, e}`$ apparatus and the structural-causal-graph formalization.
- **Chapter 6 §6.6 (causal-graph representation of effect modifiers)**: [src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects](src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects.md) (forward) — surrogate vs causal modifiers are structural distinctions formalized via causal DAGs.
- **Chapter 8 (selection bias / case-control)**: [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) (forward) — matching in case-control vs cohort designs.
- **Chapter 12 (IP weighting and MSMs)**: [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) — Ch 4 §4.2's within-stratum IP weighting becomes parametric in Ch 12 (logistic propensity scores). The Ch 4 weights $`\Pr[A=a'|L] / f(A|L)`$ for SMR computation generalize to MSMs in Ch 12.
- **Chapter 13 (parametric g-formula)**: [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md) — Ch 4 §4.2's standardization becomes the parametric g-formula in Ch 13.
- **Part III (time-varying treatments)**: forward — Ch 4's effect-in-the-treated does not generalize directly; time-varying effect modifiers and time-varying confounders require g-methods.
- **Future `wiki/concepts/effect-modification.md`**: should anchor on §4.1's definition + the additive/multiplicative scale-dependence + the qualitative-vs-non-qualitative distinction.
- **Future `wiki/concepts/collapsibility.md`**: should anchor on Fine Point 4.3 + Greenland (1987) + Greenland, Robins, Pearl (1999); Jensen-inequality / OR-non-collapsibility connection.
- **Future `wiki/concepts/transportability.md`**: should anchor on §4.3 + Fine Point 4.2 + Westreich et al. (2017) + Pearl and Bareinboim (2014) + Dahabreh et al. (2020b).
- **Future `wiki/concepts/surrogate-vs-causal-effect-modifier.md`**: should anchor on §4.2 + §6.6 (graphical) + Ch 5 interaction.
- **Future `wiki/methods/standardized-morbidity-ratio.md`**: should anchor on Fine Point 4.1 + Technical Point 4.1 (Miettinen 1972; Sato and Matsuyama 2003; Hernán and Robins 2006a).
- **Future `wiki/methods/matching.md`**: should anchor on §4.5 + Stuart (2010) for approximate matching.
- **Future `wiki/methods/restriction.md`**: should anchor on §4.4 — restriction as the canonical positivity-failure remedy.
- **Future `wiki/estimands/att.md`**: should anchor on Fine Point 4.1 + Technical Point 4.1; mention SMR as the standardized-RR scale.
- **Future `wiki/concepts/effect-measure-modification.md`**: alternative terminology for "effect modification" emphasizing the scale-dependence (per §4.1 closing); cross-reference to Greenland and Rothman (2008).
- **Dictionary-expansion candidates** (for `_meta/ingest-pipeline/dictionary-proposals.md`):
  - **Effect modification vs interaction** — a STRONG candidate (Ch 4 §4.2 + §4.3 closings explicitly flag the distinction; Ch 5 develops it). The two terms are sometimes used synonymously in the literature but the book reserves a careful distinction.
  - **Conditional vs marginal effect measure** — a STRONG candidate (Ch 4 §4.4 + §4.6 highlight the systematic gap; the four-method comparison hinges on this distinction).
  - **Collapsibility vs effect modification** — a MODERATE candidate (Fine Point 4.3 shows that the OR can change between marginal and conditional analyses **even under exchangeability**; this is a separate phenomenon from effect modification but easily confused with it).
  - **Surrogate vs causal effect modifier** — a MODERATE candidate (§4.2 + §6.6 distinction; useful for any vault page discussing observed modification).
  - **Effect in the treated (ATT) vs SMR** — a WEAK candidate (Fine Point 4.1 establishes the SMR = causal RR in the treated equivalence under SMR machinery).

## Common confusions

Related distinctions:

- **Disambig row 2 (ATE vs ATT)** — directly relevant to Ch 4. ATE = $`E[Y^{a=1} - Y^{a=0}]`$ over the entire population; ATT = $`E[Y^{a=1} - Y^{a=0}|A=1]`$ restricted to the treated. Ch 4 §4.5 (matching) computes ATT (or ATU) under partial exchangeability; Ch 4 §4.2 stratification computes CATE-by-$`V`$ (which may equal ATE in some strata, may not in others); Ch 4 §4.6 explicitly shows the four methods target different estimands. The chapter does not always use the ATE/ATT/CATE acronyms in body — readers must map "effect in the entire population" to ATE, "effect in stratum $`L=l`$" to CATE-by-$`L`$, "effect in the treated" to ATT, etc.
- **Disambig row 1 (Conditional exchangeability (Hernán-Robins) vs No unmeasured confounding (Rubin))** — Ch 4 §4.2 cites $`Y^a \perp\!\!\!\perp A | L`$ as the identification assumption for the Greek/Roman stratified analysis under conditional randomization; the Rubin-school equivalent "no unmeasured confounding given $`L`$" applies identically. Per CLAUDE.md Disambig row 1, these are operationally equivalent under potential outcomes.

Chapter-internal terminology disambiguation (should seed future Disambiguation Dictionary rows):

- **Effect modification vs effect-measure modification (§4.1 closing)** — "Effect modification" is the broader term; "effect-measure modification" is sometimes used to emphasize the scale-dependence (modification on the additive scale need not imply modification on the multiplicative scale). The two terms refer to the **same phenomenon** but the latter signals the scale-relativity explicitly. STRONG Dictionary candidate.
- **Effect modification vs interaction (§4.2 + §4.3 closings; full development in Ch 5)** — Some authors treat them as synonyms; the book reserves "effect modification" for the **descriptive** observation (effect of $`A`$ varies across levels of $`V`$, without committing to a causal role for $`V`$) and "interaction" for the **causal** concept (joint counterfactuals $`Y^{a, e}`$ under intervention on both $`A`$ and a second exposure $`E`$). Confusing the two leads to overclaiming when only modification is identified. STRONG Dictionary candidate.
- **Surrogate vs causal effect modifier (§4.2)** — A surrogate modifier (nationality) is a marker for an underlying causal modifier (quality of surgical care); the observed effect modification by $`V`$ is a function of the joint distribution of $`V`$ and the true modifier. Treating an observed modifier as automatically causal overclaims. MODERATE Dictionary candidate; cross-reference to §6.6 once that page exists.
- **Conditional effect measure vs marginal effect measure (§4.4 + §4.6)** — The conditional effect in stratum $`L=l`$ is the causal effect in that subset only; the marginal effect is the population-weighted average. Stratification produces conditional effect measures only; standardization and IP weighting can produce either. Conflating the two leads to mismatched-estimand confusion (e.g., assuming the conditional RR within $`L=0`$ would be the marginal RR if positivity held everywhere). STRONG Dictionary candidate.
- **Stratification as identification of effect modification vs stratification as adjustment for $`L`$ (§4.4)** — Two distinct uses of the same statistical operation: (a) stratify by $`V`$ (the modifier of substantive interest) and adjust separately for $`L`$ → identifies effect modification by $`V`$; (b) stratify by $`L`$ (the confounder) and report stratum-specific effects → adjusts for $`L`$ but does not address modification by $`V`$ unless $`V \subseteq L`$. Conflating the two confuses the role of $`V`$ vs $`L`$ in the analysis.
- **Adjustment vs stratification (§4.4)** — Some investigators use "adjustment" and "stratification" synonymously; the book uses "adjustment" as the general goal (eliminate confounding by $`L`$) and "stratification" as one method among several (standardization, IP weighting, matching) that can achieve adjustment.
- **Restriction vs stratification (§4.4)** — Restriction is stratification applied to one (or a few) strata; both are case-deletion methods for the $`L`$-values not retained. The chapter notes that restriction is the canonical fix for positivity failure.
- **Collapsibility vs effect modification (Fine Point 4.3)** — A non-collapsible effect measure (the OR) can show a difference between marginal and stratum-specific values **even under exchangeability and even under no true effect modification**. Conflating the OR's non-collapsibility with effect modification leads to spurious modification claims. MODERATE Dictionary candidate.
- **Effect in the treated (ATT) vs Standardized Morbidity Ratio (SMR) (Fine Point 4.1)** — These are the **same quantity** (causal RR in the treated, under partial exchangeability) — SMR is the historical epidemiologic name used in occupational and registry studies (Miettinen 1972); ATT is the causal-inference acronym used in econometrics. Conflating them with cohort-wide RR misses the partial-exchangeability identification.
- **Pooling vs effect modification (Technical Point 4.2)** — Pooling stratum-specific effects assumes the stratum-specific effects are equal (heterogeneity is sampling noise); finding heterogeneity is finding effect modification. The two are mutually exclusive operations: if effect modification is present, the pooled estimate has no clean interpretation.
- **Transportability vs effect modification (§4.3 + Fine Point 4.2)** — Effect modification within a study is necessary but not sufficient for transportability problems across populations; transportability requires also matched treatment definition and interference patterns. Treating "effect modification detected" as automatically "transportability concern" overclaims.

## Quotes

> "This chapter emphasizes that there is not such a thing as *the* causal effect of treatment. Rather, the causal effect depends on the characteristics of the particular population under study." (chapter intro, p. 47 / pdf 56)

> "We say that $`V`$ is a modifier of the effect of $`A`$ on $`Y`$ when the average causal effect of $`A`$ on $`Y`$ varies across levels of $`V`$. Since the average causal effect can be measured using different effect measures (e.g., risk difference, risk ratio), the presence of effect modification depends on the effect measure being used." (§4.1, p. 48 / pdf 57)

> "We only consider variables $`V`$ that are not affected by treatment $`A`$ as effect modifiers." (§4.1, p. 48 / pdf 57)

> "Since one cannot generally state that there is, or there is not, effect modification without referring to the effect measure being used (e.g., risk difference, risk ratio), some authors use the term effect-measure modification, rather than effect modification, to emphasize the dependence of the concept on the choice of effect measure." (§4.1 closing, p. 48 / pdf 57)

> "Whenever we want to emphasize this distinction, we will refer to nationality as a *surrogate effect modifier*, and to quality of care as a *causal effect modifier*." (section 4.2, p. 50 / pdf 59)

> "Therefore, our use of the term effect modification by $`V`$ does not necessarily imply that $`V`$ plays a causal role in the modification of the effect. To avoid potential confusions, some authors prefer to use the more neutral term \"effect heterogeneity across strata of $`V`$\" rather than \"effect modification by $`V`$.\"" (section 4.2 closing, p. 51 / pdf 60)

> "There is generally no such a thing as \"*the* average causal effect of treatment $`A`$ on outcome $`Y`$ (period)\", but \"the average causal effect of treatment $`A`$ on outcome $`Y`$ in a population with a particular mix of causal effect modifiers.\"" (§4.3, p. 51 / pdf 60)

> "Therefore, as a general rule, it is more informative to report the (absolute) counterfactual risks $`\Pr[Y^{a=1}=1|V=v]`$ and $`\Pr[Y^{a=0}=1|V=v]`$ in every level $`v`$ of $`V`$, rather than simply their ratio or difference." (§4.3, p. 53 / pdf 62)

> "Hence, transportability of causal effects is an unverifiable assumption that relies heavily on subject-matter knowledge." (§4.3, p. 52 / pdf 61)

> "Stratification can be used to compute average causal effects in subsets of the population, but not individual effects (see Fine Points 2.1 and 3.2)." (section 4.2, p. 49 / pdf 58)

> "In summary, standardization (or IP weighting) is used to adjust for $`L`$ and stratification is used to identify effect modification by $`V`$." (section 4.4 closing, p. 54 / pdf 63)

> "Their discrepant effect measures result from the different causal question asked by each investigator rather than from their choice of analytic approach." (§4.6, p. 58 / pdf 67)

> "We say that an effect measure is collapsible when the population effect measure can be expressed as a weighted average of the stratum-specific measures. In follow-up studies the risk ratio and the risk difference are collapsible effect measures, but the odds ratio—or the rarely used odds difference—is not (Greenland 1987)." (Fine Point 4.3, p. 60 / pdf 69)

> "One important consequence of the noncollapsibility of the odds ratio is the logical impossibility of equating 'lack of exchangeability' and 'change in the conditional odds ratio compared with the unconditional odds ratio.'" (Fine Point 4.3 closing, p. 60 / pdf 69)

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

## Open Questions

- **Effect-measure-modification as a presentation default**: Ch 4 §4.3 recommends reporting absolute counterfactual risks rather than ratios/differences when modification is present, to avoid the additive-vs-multiplicative-only artifact. How widely is this followed in published epidemiology? Anecdotally, RR/HR reporting still dominates and absolute-risk reporting is rare outside RCT main tables — worth a methods-paper survey at Phase 1 if `wiki/methods/effect-measure-modification.md` is created.
- **Collapsibility and the OR-vs-HR analogue**: Ch 4 Fine Point 4.3 treats the binary-outcome OR; the analogous non-collapsibility of the Cox-model hazard ratio (Greenland 1996; Hernán 2010 "the hazards of hazard ratios") is not addressed here. Does Hernán-Robins develop the HR-collapsibility issue in a later chapter (Ch 17 on survival analysis)? Worth cross-checking at ch17 ingest.
- **Transportability identification under partial-exchangeability**: Ch 4 Fine Point 4.2 cites Westreich et al. (2017), Rudolph and van der Laan (2017), Dahabreh et al. (2020b) for transportability formalization. The book itself does not develop the identifying assumptions for transportability (e.g., the **exchangeability over selection** assumption). Where in the Hernán-Robins ecosystem are these developed? Dahabreh's PhD thesis or the IEU-Bristol Annual Review papers?
- **Stratum-specific positivity in finite samples**: §4.4 sidebar notes that stratification requires positivity in every stratum; in practice, positivity violations are continuous (e.g., near-zero propensity scores) and the boundary between "trim the stratum" and "use overlap weights" is not crisp. Ch 4 does not engage; Ch 12-13 should.
- **The role of saturated-in-$`L`$ regression for pooling**: Technical Point 4.2 notes that pooled effect measures equal effect estimates from regression models saturated in $`L`$ with no $`A`$-by-$`L`$ product terms. This is the implicit-pooling case; when $`A`$-by-$`L`$ product terms are added, the model recovers stratum-specific effects (effect modification). Worth a dedicated `wiki/methods/saturated-in-l-regression.md` page tied to Ch 11 saturated-model machinery.
- **Effect modification by treatment $`A`$ itself**: Fine Point 4.1 notes that "one would not say that there is modification of the effect of $`A`$ by treatment $`A`$ because it sounds confusing." But functionally, ATT vs ATU is exactly this — modification of the effect of $`A`$ across levels of $`A`$ (i.e., across treated vs untreated). Is there a clean terminological move that lets the field discuss ATT-ATU divergence without invoking the awkward "modification by $`A`$" phrasing? VanderWeele's "interaction-by-treatment" framework may address this — worth cross-reference at Ch 5 ingest.
- **Heterogeneity in modern causal-ML**: Ch 4 establishes stratification as the canonical heterogeneity-identification tool; modern practice uses meta-learners (T-learner, S-learner, X-learner — Künzel et al. 2019), causal forests (Wager and Athey 2018), and BART-based CATE estimators. Hernán-Robins Part III does not cover these directly. Is the book's silence on causal-ML CATE estimators intentional (out of scope), historical (book pre-dating ML's mainstream adoption), or pedagogical (to keep focus on classical g-methods)? — note for cross-check at later Part III chapter ingests.
- **Robins-school marker density in Ch 4**: This chapter has fewer overt Robins-school markers than Ch 11 (Robins-Greenland 1986 model citation, identifiability-vs-modeling distinction) — the IP weighting machinery for SMR (Hernán-Robins 2006a) is the main one. Most of Ch 4 reads as paradigm-agnostic epidemiology with Rubin counterfactual notation. Re-visit the paradigm:hybrid tag at Phase 1 once the vault-wide convention is settled (Gate-deferral pattern from ch3 + ch11).

<details>
<summary>Maintenance history</summary>

- 2026-06-09: Figure-fidelity fixes from the vault-wide confirming audit (AI-side figure QC) — corrected figure-caption attribution to credit co-author Robins (1 caption). Substantive layer unchanged → status `audit-passed` preserved. Verification ladder: L3.
- 2026-06-09 — [table-backfill]: Backfilled 4 Docling-detected-but-not-copied tables (Table 4.1 p.1, Table 4.2 p.3, Table 4.3 p.11, Table 4.4 p.12) as PNG renders → `curated/`; added `## Figures` entries + `manifest.json` `figures[]` entries (Convention 11 v2.3 dropped-table-backfill case). Rendered from the Docling element bbox via PyMuPDF (BOTTOMLEFT→top-left clip); each cell cross-checked ≥2× (Docling grid + visual render + pdftotext) plus an independent Opus image-correspondence subagent check per table. Content augmentation — `status` stays `audit-passed`; `last_updated` → 2026-06-09. Verification ladder: L3.
- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 11 fixes applied: CH4-D1-01 RR 1.125→1.1 verbatim fidelity (lines 48, 148, 149); CH4-D2-01 added italic on "the" in quote 1; CH4-D2-02 restored double quotes + italic "the" in quote 7; CH4-D2-03 restored parenthetical "(see Fine Points 2.1 and 3.2)" in quote 10; CH4-D6-01 corrected page locator p.50/pdf59→p.49/pdf58 in quote 10; CH4-D2-04 restored "In summary," in quote 11; CH4-D3-01 fixed grammatically broken construction in Methods §4.3; NEW-1 restored "Therefore," + double quotes in quote 6; NEW-2 restored "Therefore," in quote 8; NEW-3 appended "(Greenland 1987)" in collapsibility quote; NEW-4 added italic emphasis on "surrogate/causal effect modifier" in quote 5. status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-21 — [hardening-sweep] (full-80 batch1, audit-only — status stays ai-verified; beyond-cosmetic edit → queued for stale-reverify): 1 confirmed quote-fidelity fix — §4.6 four-estimates interpretation quote restored to the source word "one" with house-style capitalization bracket ("An investigator" → "[O]ne investigator"; PDF p.58 reads "…one investigator who used IP weighting…"). Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch1.md`.

</details>
