---
title: "What If — Chapter 4: Effect modification"
type: source
tags: [textbook, hernan-robins, what-if, ch4, effect-modification, stratification, matching, collapsibility, transportability, surrogate-effect-modifier, ATE, ATT, CATE]
created: 2026-05-12
last_updated: 2026-12-24
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-09
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-6)
cross_model_verified_on: 2026-12-24
sources: [hernan2020causalinferencewhat]
citation_key: hernan2020causalinferencewhat
study_design: textbook-chapter
paradigm: hybrid
estimand: ATE
url: https://miguelhernan.org/whatifbook
chapter_pages: "47-60"
chapter_pdf_pages: "56-69"
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-12-24 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://miguelhernan.org/whatifbook)

# What If — Chapter 4: Effect modification

## TL;DR

Chapter 4 introduces **effect modification** as a tool for moving beyond population-marginal average causal effects and into subset-specific effects. The chapter argues that "there is not such a thing as the causal effect of treatment" — the causal effect depends on the characteristics of the population under study, and a marginal population-level average effect can mask qualitative heterogeneity across subsets. A variable $`V`$ is an **effect modifier** of the effect of $`A`$ on $`Y`$ when the average causal effect of $`A`$ on $`Y`$ varies across levels of $`V`$; this is defined relative to an effect measure (additive vs multiplicative), and the chapter formalizes both **additive effect modification** ($`E[Y^{a=1} - Y^{a=0}|V=1] \neq E[Y^{a=1} - Y^{a=0}|V=0]`$) and **multiplicative effect modification** (analogous condition on the ratio of counterfactual risks). Three pedagogical moves anchor the chapter: (1) **stratification** is "the natural way to identify effect modification by measured variables" (p. 49) — compute the causal effect within each stratum of $`V`$, after adjusting for any confounders $`L`$ via standardization or IP weighting in each stratum; (2) the distinction between **surrogate** effect modifiers (e.g., nationality as a marker for surgical-quality differences) and **causal** effect modifiers; (3) the difference between using stratification to **identify effect modification by $`V`$** versus using stratification as a **form of adjustment for $`L`$**. The chapter ends by comparing four adjustment methods — standardization, IP weighting, stratification/restriction, matching — and showing on Table 4.3 that with effect modification they generally produce different effect estimates because they target different estimands (marginal in the population vs conditional in each of the two strata of $`L`$ vs in the untreated), not because one is superior to another (p. 58). Fine Point 4.3 introduces **collapsibility**: the risk ratio and risk difference are collapsible (the population effect is a weighted average of stratum-specific effects), but the **odds ratio is non-collapsible** and can lie outside the range of stratum-specific odds ratios even under exchangeability (the chapter cites Greenland 1987 for the non-collapsibility, and Greenland, Robins, and Pearl 1999 for a review of its relation to lack of exchangeability). Causal-graph treatment of surrogate vs causal modifiers is deferred to §6.6; the related but distinct concept of **interaction** is the subject of Chapter 5.

## Background

Chapter 4 sits at the conceptual hinge between Chapters 1-3 (which built the potential-outcomes apparatus for average causal effects in entire populations under exchangeability, positivity, and consistency) and Chapter 5 (which formalizes **interaction** as a causal concept distinct from effect modification). The chapter opens by re-using the 20-individual Zeus's-extended-family dataset of Table 1.1 — augmented with an indicator $`V`$ for sex (women in the first 10 rows, men in the last 10) — to demonstrate that the null marginal average causal effect of heart transplant $`A`$ on death $`Y`$ reported in Chapter 1 ($`\Pr[Y^{a=1}=1] / \Pr[Y^{a=0}=1] = 1`$) can mask qualitative heterogeneity by sex: a harmful effect in women ($`\text{RD}=0.2`$, $`\text{RR}=1.5`$) cancelled exactly by a beneficial effect in men ($`\text{RD}=-0.2`$, $`\text{RR}=2/3`$). The chapter is motivated by a policy framing: when an intervention reaches every household (fluoridation), the marginal effect is of primary interest; when the intervention can be **targeted** to subsets, or when findings must be **transported** to a population with different effect-modifier distributions, subset-specific effects are the load-bearing quantities. The transportability framing (section 4.3) explicitly links to Hernán and VanderWeele (2011), Pearl and Bareinboim (2014), and Dahabreh and Hernán (2019) on cross-population generalizability.

**Paradigm note (low confidence — see frontmatter)**: Ch 4 is tagged `paradigm: hybrid` for the same reason ch2 / ch3 / ch11 were so tagged. The chapter is built squarely on the Rubin-school potential-outcomes apparatus ($`Y^a`$ counterfactuals, exchangeability, the distinction between observed and counterfactual outcomes) but executes its adjustment / identification arguments using Robins-school methods (IP weighting via $`\text{Pr}[A=a'|L] / f(A|L)`$ weights, with details in Hernán and Robins 2006a; standardization via $`\sum_l E[Y|A=a, L=l] \text{Pr}[L=l|A=a']`$; conditional exchangeability $`Y^a \perp\!\!\!\perp A | L`$). Pearl-school causal-graph apparatus is referenced as forward (§6.6 for graphical representation of surrogate vs causal modifiers; Pearl and Bareinboim 2014 for transportability) but not used to identify effect modification in the chapter itself. The five-question mantra (CLAUDE.md §Workflow) caps `confidence_in_my_understanding` at `low` because (i) the chapter's substantive content is paradigm-spanning rather than paradigm-specific, (ii) the `hybrid` tag is itself a judgment call for which a vault-wide convention has not yet been settled (deferred to Phase 1 per ch3 Gate #2 / ch11 Gate #3 deferral pattern), and (iii) `chapter-manifest.yaml` does not pre-classify paradigm for chapter 4 specifically. Consistent with ch3 and ch11, paradigm classification is best resolved at Phase 1 vault-wide review.

**Estimand note (low confidence)**: The chapter explicitly discusses **multiple estimands** — the average causal effect in the entire population (marginal ATE), the conditional causal effect within strata of $`V`$ (CATE-by-$`V`$), the conditional effect within strata of confounders $`L`$ (CATE-by-$`L`$), the average causal effect in the treated (ATT, via Fine Point 4.1 and Technical Point 4.1), the average causal effect in the untreated (ATU, computed via matching in §4.5), and the effect on a different outcome $`Z`$ (high blood pressure, in Table 4.3). The vault `estimand` enum (CLAUDE.md §Schema: `ATE / ATT / CATE / LATE / ITT / per-protocol / NDE / NIE / CDE / TCE`) covers ATE / ATT / CATE explicitly; ATU has no dedicated slot and is treated as a population-mirror of ATT. The page is tagged `estimand: ATE` because the chapter's primary pedagogical scaffold remains the marginal-vs-stratified contrast — for the population of Table 4.1 and for that of Tables 2.2 and 4.2 together the chapter gives the ATE first, then shows how stratification yields CATE-by-$`V`$ and CATE-by-$`L`$; Fine Point 4.1, Technical Point 4.1 and §4.5 add ATT/ATU as one further refinement and §4.6 compares the population, the two strata of $`L`$ and the untreated on Table 4.3's outcome $`Z`$. The CATE and ATT dimensions are documented in the `tags:` array, and all three (CATE, ATT, ATU) in §Methods below. Hedging via `confidence_in_my_understanding: low` is consistent with the Gate-deferral pattern.

## Methods

Ch 4 is methodological pedagogy on the **definition** and **detection** of effect modification, plus a comparative review of four adjustment methods through the lens of *what estimand each one targets*. The substance is the conceptual apparatus, not original empirics.

**§4.1 Heterogeneity of treatment effects**:
- **Setup**: 20-individual Zeus dataset (Table 4.1), augmented with sex indicator $`V`$ ($`V = 1`$ women in rows 1-10, $`V = 0`$ men in rows 11-20). Counterfactual outcomes $`Y^{a=0}`$ and $`Y^{a=1}`$ visible per individual (as in Table 1.1).
- **Definition of effect modifier**: $`V`$ is a modifier of the effect of $`A`$ on $`Y`$ when the average causal effect of $`A`$ on $`Y`$ varies across levels of $`V`$. The definition is **effect-measure-relative**: the presence of effect modification depends on whether one uses the risk difference or the risk ratio (or another measure).
- **Additive effect modification** (sidebar): $`E[Y^{a=1} - Y^{a=0}|V = 1] \neq E[Y^{a=1} - Y^{a=0}|V = 0]`$.
- **Multiplicative effect modification** (sidebar): $`E[Y^{a=1}|V = 1] / E[Y^{a=0}|V = 1] \neq E[Y^{a=1}|V = 0] / E[Y^{a=0}|V = 0]`$.
- **Restriction on $`V`$**: "We only consider variables $`V`$ that are not affected by treatment $`A`$ as effect modifiers."
- **Qualitative effect modification**: causal effects in different strata of $`V`$ are in opposite directions. In Table 4.1 the causal RR is $`>1`$ in women ($`V=1`$) and $`<1`$ in men ($`V=0`$), and the causal RD is $`>0`$ in women and $`<0`$ in men — i.e., qualitative effect modification.
- **Asymmetry between scales**: in the presence of qualitative effect modification, additive effect modification implies multiplicative and vice versa. In the **absence** of qualitative effect modification, one can find modification on one scale but not the other — illustrated with the second hypothetical study where $`\Pr[Y^{a=0}=1|V=1]=0.8`$, $`\Pr[Y^{a=1}=1|V=1]=0.9`$, $`\Pr[Y^{a=0}=1|V=0]=0.1`$, $`\Pr[Y^{a=1}=1|V=0]=0.2`$: same additive RD of 0.1 in both strata, but different multiplicative RR ($`0.9/0.8 = 1.1`$, as printed, rounded from 1.125, vs $`0.2/0.1 = 2`$).
- **Effect-measure modification terminology**: some authors use "effect-measure modification" rather than "effect modification" to emphasize the dependence on choice of effect measure.
- **Why odds-ratio modification is excluded**: chapter sidebar — "We do not consider effect modification on the odds ratio scale because the odds ratio is rarely, if ever, the parameter of interest for causal inference." Fine Point 4.3 treats its non-collapsibility.
- **No-heterogeneity exception (sharp null)**: when the sharp null hypothesis of no individual causal effect holds, no effect-measure heterogeneity is possible because the effect is null for every individual.

**§4.2 Stratification to identify effect modification**:
- **Procedure for marginally randomized experiment**: when treatment $`A`$ is unconditionally randomized in an ideal experiment, and leaving aside random variability, the causal risk difference in stratum $`V=v`$ is identified by the observed associational risk difference within that stratum, $`\Pr[Y=1|A=1, V=v] - \Pr[Y=1|A=0, V=v]`$. Identifying effect modification by $`V`$ reduces to computing the association measure in each level of $`V`$.
- **Procedure for conditionally randomized experiment / observational study under conditional exchangeability**: two-stage procedure — (1) stratify by $`V`$, (2) **within each stratum of $`V`$**, adjust for $`L`$ via standardization (or, equivalently, IP weighting with weights depending on $`L`$). Step 2 drops out when $`V`$ equals $`L`$.
- **Worked example (Greeks/Romans, Tables 2.2 + 4.2)**: 40-person population partitioned 20 Greek ($`V=1`$) / 20 Roman ($`V=0`$); transplant $`A`$ randomly assigned with probability 0.75 to $`L=1`$ (severe) and 0.50 to $`L=0`$. Marginal population risks: $`\Pr[Y^{a=1}=1] = 0.55`$, $`\Pr[Y^{a=0}=1] = 0.40`$ → RD = 0.15, RR = 1.375. Stratified causal effects: Greeks stratum RD = 0, RR = 1; Romans stratum RD = 0.3, RR = 2 (from $`\Pr[Y^{a=1}=1|V=0] = 0.6`$ and $`\Pr[Y^{a=0}=1|V=0] = 0.3`$). Conclusion: additive **and** multiplicative effect modification by nationality, non-qualitative (effect is harmful or null in both strata).
- **Surrogate vs causal effect modifiers**: nationality may be a marker for an underlying causal modifier (e.g., quality of heart surgery). "Whenever we want to emphasize this distinction, we will refer to nationality as a surrogate effect modifier, and to quality of care as a causal effect modifier." Forward to §6.6 for graphical representation.
- **Terminology caveat**: because "effect modification by $`V`$" does not imply $`V`$ plays a causal role, some authors prefer the more neutral "effect heterogeneity across strata of $`V`$". Chapter 5 will reserve a distinct **interaction** concept for the causal-role case.

**§4.3 Why care about effect modification** — three reasons:
1. **Average causal effect varies with effect-modifier prevalence**: the marginal average effect in a population depends on the distribution of effect modifiers in that population. The Table 4.1 marginal effect is null because women (harmful effect) and men (beneficial effect) are 50/50; a graduating-college-students population (women-heavy) would yield a harmful marginal effect. For non-qualitative modification, magnitude (but not direction) may vary across populations.
2. **Identification of subsets that benefit most**: useful for targeted intervention. The Table 4.1 prescription would treat men only (if qualitative modification by sex is known and no other information is available). **Additive modification** is the appropriate scale for this purpose — in the absence of additive modification, learning that there is multiplicative effect modification "may not be very helpful for decision making." Multiplicative modification can be a consequence of differences in baseline risk $`\Pr[Y^{a=0}=1|V=v]`$ across $`v`$, not of differential effectiveness. The chapter recommends reporting the absolute counterfactual risks $`\Pr[Y^{a=1}=1|V=v]`$ and $`\Pr[Y^{a=0}=1|V=v]`$ rather than just ratios/differences.
3. **Mechanistic insight**: effect modification can illuminate biological, social, or other mechanisms — e.g., HIV-infection-risk difference between circumcised and uncircumcised men.

**Transportability** (introduced in §4.3 + Fine Point 4.2): the extrapolation of causal effects across populations. Transportability may be justified if study and target populations are similar in: (a) distribution of effect modifiers, (b) definition of treatment, (c) interference patterns. Stratum-specific (conditional) effects may transport better than marginal effects, but unmeasured / unknown causal effect modifiers limit even this. Methods literature cited: Westreich et al. (2017), Rudolph and van der Laan (2017), Dahabreh et al. (2020b). A setting "in which transportability may not be an issue" (p. 52, margin), parachute use: Smith and Pell (2003) — could not identify any major modifiers of the effect of parachute use on death after "gravitational challenge".

**§4.4 Stratification as a form of adjustment**:
- **Two distinct uses of stratification**: (a) to identify effect modification by $`V`$ (the §4.2 procedure); (b) to adjust for confounders $`L`$ (a widespread use). These uses are **not interchangeable**: when stratification is used for adjustment, all variables $`L`$ required for conditional exchangeability must be included in the stratification, even those of no substantive interest. In contrast, the §4.2 procedure stratifies by $`V`$ only and uses standardization or IP weighting to adjust for $`L`$.
- **Conditional effect measures from stratification**: under conditional exchangeability $`Y^a \perp\!\!\!\perp A | L`$, the associational RR in stratum $`L=l`$ equals the causal RR in that stratum, i.e., $`\Pr[Y=1|A=1, L=l] / \Pr[Y=1|A=0, L=l] = \Pr[Y^{a=1}=1|L=l] / \Pr[Y^{a=0}=1|L=l]`$. These are **conditional** effect measures — one per stratum; in general, none of them is the marginal average causal effect in the entire population.
- **Stratification requires positivity in every stratum for which an effect is computed** — "the causal effect cannot be computed in subsets $`L = l`$ in which there are only treated, or untreated, individuals."
- **Restriction**: when one computes the effect in only some strata, this is restriction — i.e., no stratum-specific effect measure is computed for the other strata. Restriction is used when positivity fails: limit causal inference to the strata where positivity holds.
- **Limitations of stratification as adjustment**: (i) requires stratifying by **all** variables $`L`$ needed for conditional exchangeability, regardless of substantive interest; (ii) non-collapsibility of the odds ratio (Fine Point 4.3); (iii) inappropriate adjustment when $`L`$ is a time-varying covariate affected by prior treatment — handled in Part III.

**§4.5 Matching as another form of adjustment**:
- **Goal**: construct a subset of the population in which $`L`$ has the same distribution in treated and untreated. Under conditional exchangeability given $`L`$, the matched subset achieves **unconditional exchangeability** of treated and untreated.
- **Matched-pair example**: 7 matched pairs from Table 2.2 (Rheia-Hestia, Kronos-Poseidon, ...) under matching on $`L`$. In the matched subset, risk in treated = risk in untreated = $`3/7`$ → causal RR = 1.
- **Estimand the matched effect represents**: the causal effect in the **chosen group** (often the smaller group). When matching untreated → treated, the chosen group is the untreated, so the effect is the average causal effect in the untreated (ATU). The chapter notes "[i]n settings with fewer treated than untreated individuals across all strata of $`L`$, we generally compute the effect in the treated" (ATT). Matching can also create a matched population with any chosen distribution of $`L`$, not just that in the treated or the untreated (p. 56).
- **Matching ensures positivity in the matched population** — strata with only treated or only untreated are excluded by construction.
- **Frequency matching vs individual matching**: matching can be one-to-one, one-to-many, or by frequency (e.g., choosing the treated, and then the untreated, so that 70% of each have $`L=1`$).
- **Cohort vs case-control caveat**: the chapter's matching discussion applies to **cohort studies only**. In case-control designs (briefly mentioned, with forward to Ch 8), cases and non-cases (controls) are often matched rather than the treated and the untreated, and this matching does **not** yield unconditional exchangeability of treated/untreated in the matched population — stratification by the matching factors is still required to estimate conditional effect measures.
- **Approximate matching**: as the number of matching factors grows, exact matches become rare; the chapter notes a vast literature on approximate matching and refers to Stuart (2010) for an introduction.
- **Effect modifiers in matched populations**: the distribution of causal effect modifiers in the matched subset will generally differ from that in the unmatched population, a point that §4.6 takes up.

**§4.6 Effect modification and adjustment methods** — the four-method comparison:
- **Method classification by estimand**:
  - **Standardization and IP weighting**: can target either **marginal** effects (in the entire population) or **conditional** effects.
  - **Stratification / restriction and matching**: target only **conditional** effects in subsets of the population.
- **Common requirements**: all four methods require exchangeability and positivity, but the *scope* of the requirement depends on the target estimand — conditional effect among $`L=l`$ needs exchangeability + positivity in that subset only; marginal effect needs them in all levels of $`L`$.
- **Convergence under no effect modification**: when there is no effect modification, all four methods yield the **same** effect measure value (risk ratio or risk difference). This is the Table 2.2 case where standardization, IP weighting, stratification, and matching all give a causal RR of 1.
- **Divergence under effect modification** (Table 4.3 worked example on high blood pressure $`Z`$): the same population, the same exchangeability assumption $`Z^a \perp\!\!\!\perp A | L`$, yields four different effect estimates:
  - Standardization / IP weighting (marginal in population): $`\Pr[Z^{a=1}=1] / \Pr[Z^{a=0}=1] = 0.8`$.
  - Stratification (conditional on $`L=0`$): $`2.0`$.
  - Stratification (conditional on $`L=1`$): $`0.5`$.
  - Matching (effect in the untreated, with the same 7 matched pairs): $`1.0`$.
- **Interpretation**: all four estimates are correct — they answer different causal questions about different (sub)populations. "[O]ne investigator who used IP weighting (and computed the effect in the entire population) and another one who used matching (and computed the effect in the untreated) need not engage in a debate about the superiority of one analytic approach over the other. Their discrepant effect measures result from the different causal question asked by each investigator rather than from their choice of analytic approach."
- **Pre-requisite for meaningful causal inference**: well-characterized target population. Ch 3 established that well-defined causal effects are a prerequisite; Ch 4 adds a well-characterized target population as another.

**Fine Point 4.1 — Effect in the treated**: counterfactual definition $`\Pr[Y^{a=1}=1|A=1] - \Pr[Y^{a=0}=1|A=1]`$; by consistency, the observed risk minus the counterfactual risk of the treated: $`\Pr[Y=1|A=1] - \Pr[Y^{a=0}=1|A=1]`$. The causal risk ratio in the treated is **also known as the standardized morbidity ratio (SMR)**. Analogous quantities for the untreated by swapping $`A=1 \to A=0`$. In the chapter's words, the effect in the treated "will differ from the average effect in the population if the distribution of individual causal effects varies between the treated and the untreated" — the treatment group $`A=1`$ acts as a marker for the factors truly responsible for between-group modification. Modification "by treatment $`A`$" itself is not used because it sounds confusing — the modification is by unidentified variables differentially distributed across treatment groups. Effect in the treated/untreated does **not directly generalize** to time-varying treatments (Part III).

**Technical Point 4.1 — Computing the effect in the treated**: under **partial exchangeability** $`Y^{a=0} \perp\!\!\!\perp A | L`$ (weaker than full conditional exchangeability; $`Y^{a=1} \perp\!\!\!\perp A | L`$ for the effect in the untreated), counterfactual means of the form $`E[Y^a|A=a']`$ are computed via:
- **Standardization**: $`E[Y^a|A=a'] = \sum_l E[Y|A=a, L=l] \Pr[L=l|A=a']`$. References: Miettinen (1972), Greenland and Rothman (2008) for standardized risk ratios.
- **IP weighting**: $`E[Y^a|A=a'] = E\left[\frac{I(A=a)Y}{f(A|L)} \Pr[A=a'|L]\right] / E\left[\frac{I(A=a)}{f(A|L)} \Pr[A=a'|L]\right]`$, i.e., weights $`\Pr[A=a'|L] / f(A|L)`$. Derived for dichotomous $`A`$ by Sato and Matsuyama (2003); Hernán and Robins (2006a) for full details.

**Technical Point 4.2 — Pooling of stratum-specific effect measures**: Until Ch 10 the chapters assume the entire population is observed; in practice, estimation from finite samples motivates pooling. **Pooling methods** — Woolf, Mantel-Haenszel, maximum likelihood — combine stratum-specific effect measures into one pooled effect measure, in order to reduce the variability of the estimates. Pooling is appropriate when the stratum-specific causal effect measures are believed equal (variability is sampling noise, not effect-measure modification); it "makes little sense" when they truly differ. Saturated-in-$`L`$ regression models (no product terms between $`A`$ and $`L`$) can also be used to compute pooled effects. The example: the pooled (Mantel-Haenszel) RR for $`Z`$ is 0.88; meaningful only if the stratum-specific RRs of 2 and 0.5 are estimates of one common RR — otherwise the MH RR cannot be easily interpreted. Cross-references: Greenland and Rothman (2008) for review; Dahabreh et al. (2020a) for parallel issues in meta-analysis.

**Technical Point 4.3 — Relation between marginal and conditional causal risk ratios**: The marginal RR is a weighted average of stratum-specific RRs, with weights $`w(l) = \Pr[Y^{a=0}=1|L=l] \Pr[L=l] / \Pr[Y^{a=0}=1]`$, $`\sum_l w(l) = 1`$. In the Table 4.3 example (printed with $`Y`$, although the outcome of that table is $`Z`$), conditional RRs are 0.5 and 2.0; the marginal RR will be $`<1`$ iff $`\Pr[Y^{a=0}=1|L=1] / \Pr[Y^{a=0}=1|L=0] > 2 \Pr[L=0] / \Pr[L=1]`$.

**Fine Point 4.2 — Transportability**: see §Methods section above; the Fine Point is the canonical formulation.

**Fine Point 4.3 — Collapsibility and the odds ratio**:
- **Collapsibility** (formal): an effect measure is **collapsible** when the population effect measure equals a weighted average of the stratum-specific effect measures (and therefore must lie within the range of stratum-specific values).
- **Risk ratio and risk difference are collapsible** in follow-up studies (Greenland 1987).
- **Odds ratio is non-collapsible** — the population odds ratio can lie **outside** the range of stratum-specific odds ratios even when treated and untreated are exchangeable. Hypothetical Table 4.4 (altitude $`A`$ → depression $`Y`$, sex $`V`$): $`\Pr[Y=1|A=1]/\Pr[Y=1|A=0] = 2.3`$ marginal RR; marginal OR $`= 5.4`$; stratum-specific (sex-specific) ORs are 6 for both men and women — i.e., the marginal OR (5.4) is smaller than both stratum-specific ORs (6, 6). **When**: this can occur when $`V`$ is an independent risk factor for $`Y`$ and $`A`$ is independent of $`V`$, as in the randomized example (Miettinen and Cook 1981).
- **Special cases**: odds ratio is collapsible under the sharp null (all effects equal the null value); approximately collapsible when the outcome is rare (say, $`<10\%`$) in every stratum of a follow-up study.
- **Implications**: (i) the change in OR between conditional and unconditional analyses is **not** a valid test for exchangeability (Greenland, Robins, and Pearl 1999 is cited for a review of the relation between the two); (ii) the OR's non-collapsibility is a special case of Jensen's inequality (Samuels 1981).

## Identification

Ch 4's identification machinery is **inherited** from Chapters 2-3: the assumptions required for the causal effects discussed are exchangeability (marginal under unconditional randomization; conditional $`Y^a \perp\!\!\!\perp A | L`$ under conditional randomization and, by assumption, in observational studies; for the effect in the treated a weaker form, point 1 below), positivity (within each stratum used for stratification or matching), and consistency (named in Fine Point 4.1, p. 50; used implicitly when observed risks $`\Pr[Y=1|A=a]`$ are read as counterfactual risks $`\Pr[Y^a=1]`$ in randomized settings).

**New identification points specific to Ch 4**:

1. **Partial exchangeability for effect-in-the-treated / effect-in-the-untreated** (Technical Point 4.1): computing $`E[Y^{a=0}|A=1]`$ (the counterfactual mean among the treated, had they been untreated) requires only the **partial** exchangeability assumption $`Y^{a=0} \perp\!\!\!\perp A | L`$. The effect in the treated thus needs a **weaker assumption** than the effect in the population: exchangeability $`Y^a \perp\!\!\!\perp A | L`$ for both values of $`a`$ is not needed.

2. **Positivity requirement for stratification** (§4.4 margin sidebar): stratification requires positivity **within every stratum used**. For stratum $`L=l`$ this means $`0 < \Pr[A=1|L=l] < 1`$. Positivity failure in some strata is one reason for **restriction** (§4.4) — limit causal inference to the strata where positivity holds.

3. **No-affected-by-treatment requirement on effect modifiers** (§4.1): "We only consider variables $`V`$ that are not affected by treatment $`A`$ as effect modifiers." In the wiki's reading this is a structural restriction, not an identification assumption per se. The chapter points to §6.6 for "a structural classification of effect modifiers" (p. 48, margin).

4. **Surrogate vs causal modifiers as a structural distinction** (§4.2 + §6.6 forward): the surrogate-vs-causal distinction is itself an identification-adjacent question — when $`V`$ is a marker for an upstream causal modifier, the "effect modification by $`V`$" we identify is a function of the joint distribution of $`V`$ and the true modifier, not of $`V`$ alone. The chapter itself says only that $`V`$ may be simply a marker for the causal factor that is truly responsible (p. 50); the wording in terms of a joint distribution is this page's. §6.6 develops the graphical apparatus.

5. **Collapsibility as an identification-adjacent property** (Fine Point 4.3): the OR's non-collapsibility means that the OR cannot in general be expressed as a weighted average of stratum-specific ORs, even under correct identification. This is a property of the effect-measure scale, not a failure of any assumption — the chapter uses it to show why differences between marginal and conditional ORs cannot diagnose lack of exchangeability.

6. **Estimand-method matching**: identification is **relative to the target estimand**. Standardization / IP weighting identify the marginal ATE under conditional exchangeability + positivity in all $`L`$ levels; for the conditional effect among individuals with $`L=l`$, any of the four needs exchangeability + positivity in that subset only (p. 57). In the chapter's words, the four are "different approaches to estimate average causal effects, but they estimate different types of causal effects" (p. 56).

Left to other chapters: time-varying treatments and time-varying $`L`$ (Part III; p. 50, 55), interference (Fine Point 4.2 names it for transportability and refers to Fine Point 1.1), case-control matching (briefly mentioned, forward to Ch 8), causal-graph treatment of effect modifiers (§6.6), the distinction between effect modification and **interaction** (Ch 5).

## Results

A textbook chapter has no original empirical results; the chapter uses four tables of its own and one figure plus three Fine Points and three Technical Points to motivate concepts. The numbers below are the chapter's, except for simple counts made on this page (4 and 3 matched pairs, 14 matched people).

**Table 4.1 — sex-stratified effect of $`A`$ on $`Y`$** (Zeus's family + sex column):
- Women ($`V=1`$, rows 1-10): $`\Pr[Y^{a=1}=1|V=1] = 6/10 = 0.6`$; $`\Pr[Y^{a=0}=1|V=1] = 4/10 = 0.4`$. Causal RR = $`1.5`$, causal RD = $`+0.2`$ (heart transplant **increases** risk of death in women).
- Men ($`V=0`$, rows 11-20): $`\Pr[Y^{a=1}=1|V=0] = 4/10 = 0.4`$; $`\Pr[Y^{a=0}=1|V=0] = 6/10 = 0.6`$. Causal RR = $`0.4/0.6 = 2/3`$, causal RD = $`-0.2`$ (heart transplant **decreases** risk of death in men).
- Marginal (entire 20-person population): causal RR = $`1`$, causal RD = $`0`$ (null, as in Table 1.1). The two sex-specific effects of equal magnitude and opposite sign cancel out under the 50/50 sex distribution.

**§4.1 second example — additive vs multiplicative dissociation** (hypothetical):
- $`\Pr[Y^{a=0}=1|V=1] = 0.8`$, $`\Pr[Y^{a=1}=1|V=1] = 0.9`$ → RD $`= 0.1`$, RR $`= 1.1`$ (rounded).
- $`\Pr[Y^{a=0}=1|V=0] = 0.1`$, $`\Pr[Y^{a=1}=1|V=0] = 0.2`$ → RD $`= 0.1`$, RR $`= 2`$.
- Additive RD same in both strata (0.1) → **no additive modification**. RR different (1.1 vs 2) → **multiplicative modification**. Illustrates that modification on one scale does not imply modification on the other in the absence of qualitative modification.

**Tables 2.2 + 4.2 — nationality-stratified effect under conditional randomization** (40-person Greek/Roman population):
- Marginal (entire 40-person population): $`\Pr[Y^{a=1}=1] = 0.55`$, $`\Pr[Y^{a=0}=1] = 0.40`$. Causal RR = $`1.375`$, causal RD = $`0.15`$. (Computed under conditional exchangeability $`Y^a \perp\!\!\!\perp A | L`$ via standardization or IP weighting.)
- Greeks ($`V=1`$): $`\Pr[Y^{a=1}=1|V=1] = \Pr[Y^{a=0}=1|V=1]`$ (causal RD = 0, causal RR = 1). (Numerical values per Ch 2.)
- Romans ($`V=0`$): $`\Pr[Y^{a=1}=1|V=0] = 0.6`$, $`\Pr[Y^{a=0}=1|V=0] = 0.3`$. Causal RR = $`2`$, causal RD = $`0.3`$.
- Conclusion: additive **and** multiplicative effect modification by nationality, non-qualitative.

**§4.5 Matching on $`L`$ — 7 matched pairs from Table 2.2**: Rheia-Hestia, Kronos-Poseidon, Demeter-Hera, Hades-Zeus (4 pairs in $`L=0`$); Artemis-Ares, Apollo-Aphrodite, Leto-Hermes (3 pairs in $`L=1`$). In the matched subset of 14 people: risk in treated = $`3/7`$, risk in untreated = $`3/7`$ → causal RR = $`1`$. Proportion in critical condition ($`L=1`$): $`3/7`$ in both groups by design.

**Table 4.3 — four-method comparison on outcome $`Z`$ (high blood pressure)** (20-person heart transplant population, exchangeability $`Z^a \perp\!\!\!\perp A | L`$ and positivity assumed):
- Standardization / IP weighting (marginal in entire population): $`\Pr[Z^{a=1}=1] / \Pr[Z^{a=0}=1] = 0.8`$.
- Stratification, conditional on $`L=0`$: causal RR = $`2.0`$.
- Stratification, conditional on $`L=1`$: causal RR = $`0.5`$.
- Matching (effect in untreated, 7 matched pairs as above): causal RR = $`1.0`$.
- Four different causal risk ratios, all correct, for four different estimands.

**Table 4.4 — collapsibility example** (altitude $`A`$ → depression $`Y`$ in 20 not-depressed individuals; sex $`V`$; effectively $`Y^a \perp\!\!\!\perp A`$):
- Marginal: $`\Pr[Y=1|A=1] / \Pr[Y=1|A=0] = 2.3`$ (causal RR).
- Marginal: $`\frac{\Pr[Y^{a=1}=1] / \Pr[Y^{a=1}=0]}{\Pr[Y^{a=0}=1] / \Pr[Y^{a=0}=0]} = 5.4`$ (causal OR).
- Sex-stratified causal RR: $`2`$ in men ($`V=0`$); $`3`$ in women ($`V=1`$).
- Sex-stratified causal OR: $`6`$ in men; $`6`$ in women.
- **Key observation**: marginal OR ($`5.4`$) is **smaller** than both stratum-specific ORs ($`6`$, $`6`$). Marginal RR ($`2.3`$) lies between stratum-specific RRs ($`2`$, $`3`$) — collapsibility holds for RR.
- Numerical demonstration of OR non-collapsibility under exchangeability; the chapter cites Greenland, Robins, and Pearl (1999) and Greenland (1987) on the topic.

## Figures

> The figures of this book are not shown in this public edition, out of respect for the copyright of its authors and publisher. The captions are kept, and the figures can be seen in [the book itself](https://miguelhernan.org/whatifbook).

### Figure 4.1 (page 5)
*Figure 4.1. Source: Hernán & Robins (2020), What If Ch4 Effect Modification, p.51.* (figure not shown)

### Table 4.1 (page 1)
*Table 4.1. Source: Hernán & Robins (2020), What If Ch4 Effect Modification, p.47.* (figure not shown)

### Table 4.2 — Stratum V = 0 (page 3)
*Table 4.2 (Stratum V = 0). Source: Hernán & Robins (2020), What If Ch4 Effect Modification, p.49.* (figure not shown)

### Table 4.3 (page 11)
*Table 4.3. Source: Hernán & Robins (2020), What If Ch4 Effect Modification, p.57.* (figure not shown)

### Table 4.4 (page 12)
*Table 4.4. Source: Hernán & Robins (2020), What If Ch4 Effect Modification, p.58.* (figure not shown)

## Limitations

Ch 4 is explicit about the limits of its framework.

- **Effect modification is effect-measure-relative** (§4.1, §4.3): there is in general no scale-free statement that effect modification exists. In the absence of qualitative modification, modification on one scale does not imply modification on the other. Practitioners are advised to **report absolute counterfactual risks** $`\Pr[Y^{a}=1|V=v]`$ for each $`a`$ and $`v`$ rather than just ratios or differences.
- **Effect modification by $`V`$ does not establish a causal role for $`V`$** (§4.2, p. 50-51). Chapter 5's interaction concept addresses the causal-role question explicitly.
- **Stratification requires complete-stratum positivity** (§4.4): effects cannot be computed in strata where positivity fails. Restriction limits the inference to the other strata.
- **Stratification-as-adjustment forces evaluation of all-$`L`$ modification regardless of substantive interest** (§4.4): the analyst must stratify by every variable in $`L`$, not just by the modifiers of substantive interest. Standardization or IP weighting **separates** the modification question ($`V`$) from the adjustment question ($`L`$); stratification couples them.
- **Matching changes the distribution of effect modifiers in the matched subset** (§4.5): the matched-population mix of causal effect modifiers generally differs from the unmatched-population mix (p. 56).
- **Cohort-only matching guarantee** (§4.5): the unconditional-exchangeability-of-matched-subset result applies to cohort studies, not to case-control designs.
- **Time-varying treatments not addressed** (Fine Point 4.1): effect-in-the-treated and effect-in-the-untreated do not directly generalize to time-varying treatments, for which the chapter refers to Part III (p. 50).
- **Pooling assumes equal stratum-specific effects** (Technical Point 4.2): the pooled (Mantel-Haenszel) risk ratio of the chapter's example is only meaningful if the stratum-specific risk ratios are estimates of the same stratum-specific causal effect; otherwise it "could not be easily interpreted" (p. 57). Standard sample-size-driven variability vs true heterogeneity is "not always obvious" to distinguish.
- **Odds-ratio modification is excluded by design** (§4.1 sidebar): the odds ratio "is rarely, if ever, the parameter of interest for causal inference". It is also non-collapsible (Fine Point 4.3).
- **Transportability is an unverifiable assumption** (§4.3 + Fine Point 4.2): "Hence, transportability of causal effects is an unverifiable assumption that relies heavily on subject-matter knowledge." The chapter names three characteristics that should be similar (effect-modifier distribution, treatment definition, interference patterns).
- **Interaction vs effect modification only announced** (§4.2 + §4.3 endings): the terms are "sometimes used as synonymous in the scientific literature." The next chapter describes "interaction" as "a causal concept that is related to, but different from, effect modification" (p. 53).

## Connections

Companion vault pages already present:

- [src-hernan-2020-what-if-ch1-a-definition-of-causal-effect](src-hernan-2020-what-if-ch1-a-definition-of-causal-effect.md) — defines $`Y^a`$, marginal average causal effect, and the Table 1.1 baseline that Ch 4's Table 4.1 augments with sex $`V`$.
- [src-hernan-2020-what-if-ch2-randomized-experiments](src-hernan-2020-what-if-ch2-randomized-experiments.md) (extends) — Ch 2 defines marginal vs conditional randomization, standardization, and IP weighting on Table 2.2 — Ch 4 reuses Table 2.2 (as the Greek stratum, with the Roman stratum added in Table 4.2) for the within-stratum standardization and IP-weighting procedure. The Greek-stratum effect (RR=1, RD=0) is computed in Ch 2 and re-cited in Ch 4 §4.2.
- [src-hernan-2020-what-if-ch3-observational-studies](src-hernan-2020-what-if-ch3-observational-studies.md) (extends) — Ch 3 establishes conditional exchangeability $`Y^a \perp\!\!\!\perp A | L`$ as the observational-study identification assumption; Ch 4 says that the calculation of the causal effect in the Greek/Roman population would have been the same in an observational study in which this assumption is believed to hold (p. 49).
- [src-hernan-2020-what-if-ch11-why-model](src-hernan-2020-what-if-ch11-why-model.md) (extends) — Ch 11's parametric vs nonparametric apparatus + bias-variance trade-off frame becomes load-bearing in Part II when standardization, IP weighting and stratification are combined with parametric or semiparametric models. Ch 4's stratification + standardization + IP weighting + matching are introduced as nonparametric procedures in the Ch 11 sense (saturated, no a priori restrictions); Part II combines the first three with parametric or semiparametric models (p. 58, margin).

Later chapters referred to in the prose:

- **Chapter 5 (interaction)**: [src-hernan-2020-what-if-ch5-interaction](src-hernan-2020-what-if-ch5-interaction.md) — interaction as a causal concept distinct from effect modification. Ch 4 §4.2 and §4.3 end by flagging the distinction; Ch 5 develops it within the counterfactual framework (joint counterfactuals $`Y^{a, e}`$) and the sufficient-component-cause framework.
- **Chapter 6 §6.6 (causal-graph representation of effect modifiers)**: [src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects](src-hernan-2020-what-if-ch6-graphical-representation-of-causal-effects.md) — surrogate vs causal modifiers are structural distinctions formalized via causal DAGs.
- **Chapter 8 (selection bias / case-control)**: [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) — case-control designs, for which Ch 4 (p. 56, margin) refers to Ch 8; matching itself is not treated there.
- **Chapter 12 (IP weighting and MSMs)**: [src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models](src-hernan-2020-what-if-ch12-ip-weighting-and-marginal-structural-models.md) — Ch 4 §4.2's within-stratum IP weighting becomes parametric in Ch 12 (logistic propensity scores). For the effect in the treated, Ch 12 (§12.3, margin) refers back to the weights of Technical Point 4.1.
- **Chapter 13 (parametric g-formula)**: [src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula](src-hernan-2020-what-if-ch13-standardization-and-the-parametric-g-formula.md) — Ch 4 §4.2's standardization becomes the parametric g-formula in Ch 13.
- **Part III (time-varying treatments)**: forward — Ch 4's effect-in-the-treated does not generalize directly to time-varying treatments (p. 50).
- **Future `wiki/concepts/effect-modification.md`**: should anchor on §4.1's definition + the additive/multiplicative scale-dependence + the qualitative-vs-non-qualitative distinction.
- **Future `wiki/concepts/collapsibility.md`**: should anchor on Fine Point 4.3 + Greenland (1987) + Greenland, Robins, Pearl (1999); Jensen-inequality / OR-non-collapsibility connection.
- **Future `wiki/concepts/transportability.md`**: should anchor on §4.3 + Fine Point 4.2 + Westreich et al. (2017) + Pearl and Bareinboim (2014) + Dahabreh et al. (2020b).
- **Future `wiki/concepts/surrogate-vs-causal-effect-modifier.md`**: should anchor on §4.2 + §6.6 (graphical) + Ch 5 interaction.
- **Future `wiki/methods/standardized-morbidity-ratio.md`**: should anchor on Fine Point 4.1 + Technical Point 4.1 (Miettinen 1972; Sato and Matsuyama 2003; Hernán and Robins 2006a).
- **Future `wiki/methods/matching.md`**: should anchor on §4.5 + Stuart (2010) for approximate matching.
- **Future `wiki/methods/restriction.md`**: should anchor on §4.4 — restriction when positivity fails.
- **Future `wiki/estimands/att.md`**: should anchor on Fine Point 4.1 + Technical Point 4.1; mention SMR as the standardized-RR scale.
- **Future `wiki/concepts/effect-measure-modification.md`**: alternative terminology for "effect modification" emphasizing the scale-dependence (per §4.1 closing).
- **Dictionary-expansion candidates** (for `_meta/ingest-pipeline/dictionary-proposals.md`):
  - **Effect modification vs interaction** — a Dictionary row by now (Ch 4 §4.2 + §4.3 closings explicitly flag the distinction; Ch 5 develops it). The two terms are sometimes used synonymously in the literature but the book reserves a careful distinction.
  - **Conditional vs marginal effect measure** — a Dictionary row by now (Ch 4 §4.4 + §4.6 highlight the systematic gap; the four-method comparison hinges on this distinction).
  - **Collapsibility vs effect modification** — a MODERATE candidate (Fine Point 4.3 shows that the OR can change between marginal and conditional analyses **even under exchangeability**; this is a separate phenomenon from effect modification but easily confused with it).
  - **Surrogate vs causal effect modifier** — a Dictionary row by now (§4.2 + §6.6 distinction; useful for any vault page discussing observed modification).
  - **Effect in the treated (ATT) vs SMR** — a WEAK candidate (Fine Point 4.1 establishes the SMR = causal RR in the treated equivalence under SMR machinery).

## Common confusions

Per CLAUDE.md §Disambiguation Dictionary cross-reference (Tier 1 Q4 mandatory):

- **Disambig row 2 (ATE vs ATT)** — directly relevant to Ch 4. ATE = $`E[Y^{a=1} - Y^{a=0}]`$ over the entire population; ATT = $`E[Y^{a=1} - Y^{a=0}|A=1]`$ restricted to the treated. Ch 4 §4.5 (matching) computes the effect in the untreated, as a risk ratio, under conditional exchangeability given $`L`$, and says that one generally computes the effect in the treated when the treated are fewer in all strata of $`L`$; Ch 4 §4.2 stratification computes CATE-by-$`V`$ (which may equal ATE in some strata, may not in others); Ch 4 §4.6 explicitly shows the four methods target different estimands. The chapter does not use the acronyms ATE, ATT and CATE — readers must map "effect in the entire population" to ATE, "effect in the subset $`L=l`$" to CATE-by-$`L`$, "effect in the treated" to ATT, etc. These labels name the population; the chapter gives several of these effects as risk ratios.
- **Disambig row 1 (Conditional exchangeability (Hernán-Robins) vs No unmeasured confounding (Rubin))** — Ch 4 §4.2 cites $`Y^a \perp\!\!\!\perp A | L`$ as the assumption under which the calculation for the Greek/Roman population would have been the same in an observational study (p. 49); the corresponding condition "no unmeasured confounding given $`L`$", which the vault's Dictionary labels as Rubin's term (label not checked against Rubin's own writing), applies in the same way. Per CLAUDE.md Disambig row 1, these are operationally equivalent under potential outcomes.

Chapter-internal terminology disambiguation (the second to the fourth have a Disambiguation Dictionary row by now):

- **Effect modification vs effect-measure modification (§4.1 closing)** — "Effect modification" is the chapter's term; "effect-measure modification" is sometimes used to emphasize the scale-dependence (modification on the additive scale need not imply modification on the multiplicative scale). The two terms refer to the **same phenomenon** but the latter signals the scale-relativity explicitly. STRONG Dictionary candidate.
- **Effect modification vs interaction (§4.2 + §4.3 closings; full development in Ch 5)** — Some authors treat them as synonyms; the book reserves "effect modification" for the **descriptive** observation (effect of $`A`$ varies across levels of $`V`$, without committing to a causal role for $`V`$) and "interaction" for the **causal** concept (joint counterfactuals $`Y^{a, e}`$ under intervention on both $`A`$ and a second exposure $`E`$). Confusing the two leads to overclaiming when only modification is identified.
- **Surrogate vs causal effect modifier (§4.2)** — A surrogate modifier (say, nationality) is a marker for an underlying causal modifier (say, quality of surgical care); the effect modification by $`V`$ that is found may be due to the true modifier (p. 50). Treating an observed modifier as automatically causal overclaims. §6.6 shows the two in causal diagrams (Ch 6 page, linked above).
- **Conditional effect measure vs marginal effect measure (§4.4 + §4.6)** — The conditional effect in stratum $`L=l`$ is the causal effect in that subset only; the marginal effect is, for a collapsible measure, a weighted average. Stratification produces conditional effect measures only; standardization and IP weighting can produce either. Conflating the two leads to mismatched-estimand confusion (e.g., assuming the conditional RR within $`L=0`$ would be the marginal RR if positivity held everywhere).
- **Stratification as identification of effect modification vs stratification as adjustment for $`L`$ (§4.4)** — Two distinct uses of the same statistical operation: (a) stratify by $`V`$ (the modifier of substantive interest) and adjust separately for $`L`$ → identifies effect modification by $`V`$; (b) stratify by $`L`$ (the confounder) and report stratum-specific effects → adjusts for $`L`$ but does not by itself give the effect in each level of $`V`$ unless $`V`$ is equal to $`L`$. Conflating the two confuses the role of $`V`$ vs $`L`$ in the analysis.
- **Adjustment vs stratification (§4.4)** — Many investigators, according to the chapter, consider "adjustment" and "stratification" synonymous (p. 54); the book uses "adjustment" as the general goal (eliminate confounding by $`L`$) and "stratification" as one method among several (standardization, IP weighting, matching) that can achieve adjustment.
- **Restriction vs stratification (§4.4)** — Restriction computes the effect in only some of the strata; stratification applies restriction to several comprehensive and mutually exclusive subsets of the population, with exchangeability within each of these subsets. The chapter notes that restriction is used when positivity fails.
- **Collapsibility vs effect modification (Fine Point 4.3)** — A non-collapsible effect measure (the OR) can show a difference between marginal and stratum-specific values **even under exchangeability and even under no effect modification on that scale**. Conflating the OR's non-collapsibility with effect modification leads to spurious modification claims. MODERATE Dictionary candidate.
- **Effect in the treated (ATT) vs Standardized Morbidity Ratio (SMR) (Fine Point 4.1)** — The SMR is the causal effect in the treated on the **risk ratio** scale; ATT, as defined above under row 2, is on the difference scale. Conflating them with cohort-wide RR misses the partial-exchangeability identification.
- **Pooling vs effect modification (Technical Point 4.2)** — Pooling stratum-specific effects assumes the stratum-specific effects are equal (heterogeneity is sampling noise); observed heterogeneity can be sampling variability or effect modification. If the effect measure that is pooled truly differs between the strata, the pooled estimate "could not be easily interpreted" (p. 57, of the risk ratios of the example).
- **Transportability vs effect modification (§4.3 + Fine Point 4.2)** — A different distribution of effect modifiers is one of three reasons why an effect may not transport; different definitions of treatment and different interference patterns are the others. Treating "effect modification detected" as automatically "transportability concern" overclaims.

## Quotes

The number after "pdf" is the printed page plus 9, the page of the full-book PDF as in `chapter_pdf_pages` of the frontmatter; the chapter PDF itself has pages 1 to 14. The offset of 9 was not checked against the full-book PDF in the cross-model round. The book's web address, authorship and year in the frontmatter and the captions were not checked against the book's title page in the cross-model round.

> "This chapter emphasizes that there is not such a thing as *the* causal effect of treatment. Rather, the causal effect depends on the characteristics of the particular population under study." (chapter intro, p. 47 / pdf 56)

> "We say that $`V`$ is a modifier of the effect of $`A`$ on $`Y`$ when the average causal effect of $`A`$ on $`Y`$ varies across levels of $`V`$. Since the average causal effect can be measured using different effect measures (e.g., risk difference, risk ratio), the presence of effect modification depends on the effect measure being used." (§4.1, p. 48 / pdf 57)

> "We only consider variables $`V`$ that are not affected by treatment $`A`$ as effect modifiers." (§4.1, p. 48 / pdf 57)

> "Since one cannot generally state that there is, or there is not, effect modification without referring to the effect measure being used (e.g., risk difference, risk ratio), some authors use the term effect-measure modification, rather than effect modification, to emphasize the dependence of the concept on the choice of effect measure." (§4.1 closing, p. 48 / pdf 57)

> "Whenever we want to emphasize this distinction, we will refer to nationality as a *surrogate effect modifier*, and to quality of care as a *causal effect modifier*." (section 4.2, p. 50 / pdf 59)

> "Therefore, our use of the term effect modification by $`V`$ does not necessarily imply that $`V`$ plays a causal role in the modification of the effect. To avoid potential confusions, some authors prefer to use the more neutral term \"effect heterogeneity across strata of $`V`$\" rather than \"effect modification by $`V`$.\"" (section 4.2 closing, pp. 50-51 / pdf 59-60)

> "There is generally no such a thing as \"*the* average causal effect of treatment $`A`$ on outcome $`Y`$ (period)\", but \"the average causal effect of treatment $`A`$ on outcome $`Y`$ in a population with a particular mix of causal effect modifiers.\"" (§4.3, p. 51 / pdf 60)

> "Therefore, as a general rule, it is more informative to report the (absolute) counterfactual risks $`\Pr[Y^{a=1}=1|V=v]`$ and $`\Pr[Y^{a=0}=1|V=v]`$ in every level $`v`$ of $`V`$, rather than simply their ratio or difference." (§4.3, p. 53 / pdf 62)

> "Hence, transportability of causal effects is an unverifiable assumption that relies heavily on subject-matter knowledge." (§4.3, p. 52 / pdf 61)

> "Stratification can be used to compute average causal effects in subsets of the population, but not individual effects (see Fine Points 2.1 and 3.2)." (section 4.2, p. 49 / pdf 58)

> "In summary, standardization (or IP weighting) is used to adjust for $`L`$ and stratification is used to identify effect modification by $`V`$." (section 4.4, p. 54 / pdf 63)

> "Their discrepant effect measures result from the different causal question asked by each investigator rather than from their choice of analytic approach." (§4.6, p. 58 / pdf 67)

> "We say that an effect measure is collapsible when the population effect measure can be expressed as a weighted average of the stratum-specific measures. In follow-up studies the risk ratio and the risk difference are collapsible effect measures, but the odds ratio—or the rarely used odds difference—is not (Greenland 1987)." (Fine Point 4.3, p. 60 / pdf 69)

> "One important consequence of the noncollapsibility of the odds ratio is the logical impossibility of equating 'lack of exchangeability' and 'change in the conditional odds ratio compared with the unconditional odds ratio.'" (Fine Point 4.3 closing, p. 60 / pdf 69)

## Open Questions

- **Effect-measure-modification as a presentation default**: Ch 4 §4.3 recommends reporting absolute counterfactual risks rather than ratios/differences when modification is present, to avoid the additive-vs-multiplicative-only artifact. How widely is this followed in published epidemiology? Anecdotally, RR/HR reporting still dominates and absolute-risk reporting is rare outside RCT main tables — worth a methods-paper survey at Phase 1 if `wiki/methods/effect-measure-modification.md` is created.
- **Collapsibility and the OR-vs-HR analogue**: Ch 4 Fine Point 4.3 treats the binary-outcome OR; the analogous non-collapsibility of the Cox-model hazard ratio (Greenland 1996; Hernán 2010 "the hazards of hazard ratios") is not addressed here. Does Hernán-Robins develop the HR-collapsibility issue in a later chapter (Ch 17 on survival analysis)? Worth cross-checking at ch17 ingest.
- **Transportability identification under partial-exchangeability**: Ch 4 Fine Point 4.2 cites Westreich et al. (2017), Rudolph and van der Laan (2017), Dahabreh et al. (2020b) for transportability formalization. The book itself does not develop the identifying assumptions for transportability (e.g., the **exchangeability over selection** assumption). Where in the Hernán-Robins ecosystem are these developed? Dahabreh's PhD thesis or the IEU-Bristol Annual Review papers?
- **Stratum-specific positivity in finite samples**: §4.4 sidebar notes that stratification requires positivity in every stratum; in practice, positivity violations are continuous (e.g., near-zero propensity scores) and the boundary between "trim the stratum" and "use overlap weights" is not crisp. Ch 4 does not engage; Ch 12-13 should.
- **The role of saturated-in-$`L`$ regression for pooling**: Technical Point 4.2 notes that pooled effect measures equal effect estimates from regression models saturated in $`L`$ with no $`A`$-by-$`L`$ product terms. This is the implicit-pooling case; when $`A`$-by-$`L`$ product terms are added, the model recovers stratum-specific effects (effect modification). Worth a dedicated `wiki/methods/saturated-in-l-regression.md` page tied to Ch 11 saturated-model machinery.
- **Effect modification by treatment $`A`$ itself**: Fine Point 4.1 notes that "one would not say that there is modification of the effect of $`A`$ by treatment $`A`$ because it sounds confusing." But functionally, ATT vs ATU is exactly this — modification of the effect of $`A`$ across levels of $`A`$ (i.e., across treated vs untreated). Is there a clean terminological move that lets the field discuss ATT-ATU divergence without invoking the awkward "modification by $`A`$" phrasing? VanderWeele's "interaction-by-treatment" framework may address this — worth cross-reference at Ch 5 ingest.
- **Heterogeneity in modern causal-ML**: Ch 4 establishes stratification as the canonical heterogeneity-identification tool; modern practice uses meta-learners (T-learner, S-learner, X-learner — Künzel et al. 2019), causal forests (Wager and Athey 2018), and BART-based CATE estimators. Hernán-Robins Part III does not cover these directly. Is the book's silence on causal-ML CATE estimators intentional (out of scope), historical (book pre-dating ML's mainstream adoption), or pedagogical (to keep focus on classical g-methods)? — note for cross-check at later Part III chapter ingests.
- **Robins-school marker density in Ch 4**: This chapter has fewer overt Robins-school markers than Ch 11 (Robins-Greenland 1986 model citation, identifiability-vs-modeling distinction) — the IP weighting machinery for SMR (Hernán-Robins 2006a) is the main one. Most of Ch 4 reads as paradigm-agnostic epidemiology with Rubin counterfactual notation. Re-visit the paradigm:hybrid tag at Phase 1 once the vault-wide convention is settled (Gate-deferral pattern from ch3 + ch11).

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

<details>
<summary>Maintenance history</summary>

- 2026-06-09: Figure-fidelity fixes from the vault-wide confirming audit (AI-side figure QC) — corrected figure-caption attribution to credit co-author Robins (1 caption). Substantive layer unchanged → status `audit-passed` preserved. Verification ladder: L3.
- 2026-06-09 — [table-backfill]: Backfilled 4 Docling-detected-but-not-copied tables (Table 4.1 p.1, Table 4.2 p.3, Table 4.3 p.11, Table 4.4 p.12) as PNG renders → `curated/`; added `## Figures` entries + `manifest.json` `figures[]` entries (Convention 11 v2.3 dropped-table-backfill case). Rendered from the Docling element bbox via PyMuPDF (BOTTOMLEFT→top-left clip); each cell cross-checked ≥2× (Docling grid + visual render + pdftotext) plus an independent Opus image-correspondence subagent check per table. Content augmentation — `status` stays `audit-passed`; `last_updated` → 2026-06-09. Verification ladder: L3.
- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 11 fixes applied: CH4-D1-01 RR 1.125→1.1 verbatim fidelity (lines 48, 148, 149); CH4-D2-01 added italic on "the" in quote 1; CH4-D2-02 restored double quotes + italic "the" in quote 7; CH4-D2-03 restored parenthetical "(see Fine Points 2.1 and 3.2)" in quote 10; CH4-D6-01 corrected page locator p.50/pdf59→p.49/pdf58 in quote 10; CH4-D2-04 restored "In summary," in quote 11; CH4-D3-01 fixed grammatically broken construction in Methods §4.3; NEW-1 restored "Therefore," + double quotes in quote 6; NEW-2 restored "Therefore," in quote 8; NEW-3 appended "(Greenland 1987)" in collapsibility quote; NEW-4 added italic emphasis on "surrogate/causal effect modifier" in quote 5. status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-21 — [hardening-sweep] (full-80 batch1, audit-only — status stays ai-verified; beyond-cosmetic edit → queued for stale-reverify): 1 confirmed quote-fidelity fix — §4.6 four-estimates interpretation quote restored to the source word "one" with house-style capitalization bracket ("An investigator" → "[O]ne investigator"; PDF p.58 reads "…one investigator who used IP weighting…"). Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch1.md`.

</details>
