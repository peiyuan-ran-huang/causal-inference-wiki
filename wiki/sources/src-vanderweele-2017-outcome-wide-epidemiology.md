---
title: "Outcome-wide epidemiology"
type: source
tags:
  - outcome-wide
  - exposure-wide
  - confounding
  - collider-bias
  - selection-bias
  - mediation
  - study-design
  - GWAS
  - public-health
  - commentary
created: 2026-07-20
last_updated: 2026-07-20
status: cross-verified
sources:
  - vanderweele2017outcomewideepidemiology
citation_key: vanderweele2017outcomewideepidemiology
study_design: commentary
doi: 10.1097/EDE.0000000000000641
pmid: 28166102
pmc: PMC5378648
paradigm: hybrid
estimand: TCE
audit_scope: facts-only
audited_on: 2026-07-20
audited_by: CI-wiki-audit-v0.1
cross_model_verified_by: codex(gpt-5.4)
cross_model_verified_on: 2026-07-20
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-07-20 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1097/EDE.0000000000000641](https://doi.org/10.1097/EDE.0000000000000641) · [PubMed 28166102](https://pubmed.ncbi.nlm.nih.gov/28166102/)

# Outcome-wide epidemiology

## TL;DR

VanderWeele proposes that epidemiologic studies should more often assess the associations of a **single exposure with multiple outcomes simultaneously** ("outcome-wide epidemiology"), and argues this will *generally* be both more straightforward methodologically and more useful for public health than the converse "exposure-wide" design (one outcome, many exposures), a *recent* proposal of Ioannidis [1]. The methodological core of the argument is that exposure-wide designs are "likely to be plagued by biases" arising from the **nature of confounding**: when exposures are causally ordered, a single regression containing all of them both (a) leaves each "association estimate" representing, "at best", a direct effect not through any of the other exposures *in the model* downstream of it, and (b) *can* induce collider stratification bias. Fixing the exposure instead of the outcome, and controlling for that same temporally-prior covariate set for every outcome, means the confounding-control decision "effectively only has to be made once".

## Background

- Writing in 2017, the paper responds to what it twice calls a **recent** proposal: "there has been a recent suggestion that the research community begin to move toward an 'exposure-wide epidemiology'" [1], in which associations between one outcome and many — "possibly very many" — exposures are assessed simultaneously (p. 399). The motivating precedent is GWAS, which the paper reports "have now yielded thousands of replicated associations between genetic variants and various diseases" [3,4] — a time-indexed claim whose supporting GWAS Catalog reference is recorded as "Accessed 1 July 2016" (p. 399; reference list p. 402), so the count is a 2016 snapshot rather than a current one.
- The paper's stated purpose is to argue that, **due to the nature of confounding**, exposure-wide studies "are likely to be plagued by biases", while an outcome-wide epidemiology "may in fact be more feasible" and — the firmer of the two claims, in the source's own escalation — "will likely also be more relevant for public health recommendations" (p. 399).
- The asymmetry rests on two claims the paper marks **differently**, and the difference is worth keeping. The first it *reports* rather than asserts: "it is often thought to be the case that", subject to control for population stratification, "the association between the variant and the outcome is roughly unconfounded" [2]. The second it states in its **own voice**, after allowing that "a particular variant may serve as a proxy for the true effect of another" — "it is the case that" once the genome is fixed, each variant acts on the outcome "possibly in conjunction with, but not by altering the value of, any other variant" (p. 399). This is "manifestly not the case" for environmental, behavioural and social exposures, where one exposure is likely to affect many others downstream (p. 399).

## Methods

This is an argumentative commentary, not an empirical study: it proposes a design and supports the proposal with structural reasoning, a causal diagram, and examples drawn from the existing literature. No new data are analysed and no new estimator is developed. (*Classification note*: the journal itself heads the piece "ORIGINAL ARTICLE" on p. 399. This page records `study_design: commentary` because the enum's alternative, `methods-paper`, would over-claim — there is no estimator, identification result, proof, or simulation. The journal's label is the counter-signal, recorded here so a reader meeting it in the PDF is not left with an unexplained mismatch.)

**The two potential problems the paper identifies with exposure-wide designs** (p. 399–400):

1. **Downstream exposures will likely act as mediators.** If all exposures enter one model and some are downstream of others, the downstream ones "will likely mediate, and potentially block, the effects of prior exposure". Each "association estimate" therefore represents, "at best", the direct effect of that exposure not through any of the other exposures in the model downstream of it; where many subsequent exposures mediate the effect, "the importance of the prior exposure (in terms of its overall influence on the outcome) might be severely misrepresented" [5,6].
2. **Conditioning on mediators *can* induce collider stratification bias.** If control is made for mediating variables on pathways from exposure to outcome, "any unmeasured common cause of the mediating variable and the outcome can induce bias" — spurious exposure–outcome associations "can be generated even if the exposure has no effect on the outcome whatsoever". The paper reports that this problem "is sometimes referred to in the literature as one of 'collider stratification bias'" [7,8] — attributing the label to existing literature rather than coining it (p. 399–400).

**Worked examples** (p. 400):

- **Race and self-rated health.** In an exposure-wide model for self-rated health with race, age, educational attainment, various health behaviours "and so on" as possible exposures: analyses of National Longitudinal Survey of Youth data indicate that after control for a measure of educational test scores, "the gap between black and white men in self-reported health effectively disappears entirely" [9,10]. Concluding that race is irrelevant "would be misleading as race affects educational opportunities that are themselves arguably on the pathway from race to health".
- **Maternal smoking, birthweight and infant mortality.** Numerous studies document "a seemingly protective association between maternal smoking and infant mortality for low-birthweight infants" [11,12]; one explanation is again collider stratification bias via an unmeasured common cause of low birthweight and infant mortality, "e.g., malnutrition or a birth defect" [13,14]. Among nonsmoking mothers with low-birthweight infants, smoking cannot be the cause of the low birthweight, so the cause "might well instead have been something like malnutrition or a birth defect, the consequences of which for infant mortality are worse than smoking".

**The proposed outcome-wide design** (p. 400): only a single exposure is under study, but its effects on multiple outcomes are considered simultaneously. In such a design one "could potentially attempt" to control for confounding for all outcomes at once, by controlling for all variables temporally prior to the exposure that might affect the exposure (and possibly one or more outcomes). Because the same covariate set serves every outcome, "the confounding control decision effectively only has to be made once". The paper concedes that this is a *superset* strategy rather than a claim that one set is the right confounder set for each outcome: "While some variables may confound the relationship between the exposure and one outcome, but not another, we do still have the option, unlike in the exposure-wide epidemiologic setting, of simply controlling for all variables prior to the exposure." The structural asymmetry it states plainly: with the exposure fixed, the set of variables temporally before the exposure stays the same as the outcome changes; with the outcome fixed, that set changes as the exposure changes.

## Identification

The paper does not develop formal identification conditions or counterfactual notation; it argues structurally from a causal diagram [19–21] and from standard confounding-control practice.

- **The stated confounding-control convention.** The typical approach for a single exposure at a specific point in time is to consider all possible temporally prior variables that might affect the exposure or the outcome, including possibly prior values of the exposure and the outcome [15,16]. While precise strategies "do vary" [17,18], the paper asserts a **consensus**: "if the total effect of the exposure on the outcome is desired, then adjustment should not be made for variables that might be affected by the exposure" (p. 400).
- **The consequence for exposure-wide designs.** Because each exposure "will thus likely require" its own confounder set — "consisting only of other exposures that are temporally before it" — "We cannot make the decision about confounding for all variables at once when we are supposedly examining the effects of multiple exposures". A single regression model "will not suffice; nor will simply looking at each bivariate association one at a time, as in genome-wide studies" (pp. 399–400).
- **What outcome-wide does and does not buy.** It can resolve the *multiplicity* of confounder-set decisions, not unmeasured confounding itself. In the Figure's structure, an outcome-wide analysis of E<sub>4</sub> remains biased "because of confounding" (p. 401). The paper is explicit that a single unmeasured confounder has different reach in the two designs (see `## Results`).

**Note on the estimand vocabulary** (wiki-voice observation, not the source's own qualification): the paper names the **total effect** explicitly exactly once, inside the confounder-selection convention quoted above, and separately argues that "the importance of the prior exposure ... might be severely misrepresented" (p. 399). Joining those two statements into "total effect is the target exposure-wide fails to deliver" is *this page's* inference, not a sentence the source writes. What the source does not do anywhere is qualify "the direct effect" as *controlled* or *natural* — across all six of its direct-effect mentions. This page therefore records `estimand: TCE` and declines to attribute a controlled-direct-effect target to the source. See `## Common confusions`.

## Results

The paper reports **no new empirical estimates**; it is a commentary. All quantitative and substantive findings mentioned are cited from prior literature, and the central worked example is a hypothetical causal diagram.

**The Figure's structure and its consequence** (p. 400–401). The diagram has five exposures E<sub>1</sub>–E<sub>5</sub>, baseline covariates C, an outcome Y, and a **single** unmeasured common cause U of E<sub>4</sub> and Y.

| Design | What is estimated | Bias |
|---|---|---|
| Exposure-wide (regress Y on all five exposures plus C) | direct effects | Biased for E<sub>4</sub> (unmeasured confounder U) **and** for E<sub>1</sub>, E<sub>2</sub>, E<sub>3</sub> (collider stratification [7,8]) — E<sub>4</sub> is a common effect of U and each of E<sub>1</sub>, E<sub>2</sub>, E<sub>3</sub>, so controlling for it introduces spurious associations with Y through U |
| Outcome-wide focused on E<sub>3</sub> | effect of E<sub>3</sub> on outcomes E<sub>4</sub>, E<sub>5</sub>, Y | Unbiased |
| Outcome-wide focused on E<sub>1</sub> or E<sub>2</sub> ("on everything subsequent") | effects on all subsequent variables | Unbiased |
| Outcome-wide focused on E<sub>4</sub> | effect of E<sub>4</sub> | Still biased, because of confounding by U |

The paper's summary count: in the exposure-wide study, "the causal effect estimates (even acknowledging these are at best direct effects) of four out of our five exposures will be biased by a single unmeasured confounder" (p. 401).

The stated general principle (p. 401): a single unmeasured confounder of a particular exposure–outcome relationship introduces bias in an outcome-wide analysis **for that particular exposure**; but in an exposure-wide analysis it generates bias "for that exposure and also all prior exposures that affect that exposure".

**Cited examples of divergent-direction effects** motivating the public-health argument (p. 401):

- Moderate drinking "may have some benefit for all-cause mortality, but also increases the likelihood of accidents and liver cirrhosis" [22–24].
- For postmenopausal women, studies indicate estrogen plus progestin "increases the likelihood of coronary heart disease, breast cancer, and stroke but decreases the risk of colorectal cancer and hip fractures" [25,26].

## Figures

### FIGURE (p. 401)
![FIGURE. Causal diagram with five exposures E1-E5, covariates C, outcome Y, and unmeasured common cause U](../source-figures/vanderweele-2017-outcome-wide-epidemiology/raw/fig-01-page-3.png)

*FIGURE. Causal diagram illustrating the confounding challenges that can arise in trying to assess the effects of multiple exposures (E1–E5) on a single outcome (Y) in the presence of measured (C) and unmeasured (U) confounding variables. Source: VanderWeele (2017), Outcome-wide Epidemiology, p. 401.*

*Figure from VanderWeele (2017), [original source](https://doi.org/10.1097/EDE.0000000000000641). © its authors or publisher; not covered by this repository's licence.*

<!-- Caption provenance: the Docling sidecar returned caption=null and fig_label=null
     (manifest extraction_caveats: "1 figures had NO caption (all 3 tiers exhausted)";
     caption_quality=low-needs-review). Root cause: this paper's sole figure is labelled
     "FIGURE." with NO number, so the caption/label regexes — which require a digit — did
     not match. The caption above is HAND-TRANSCRIBED VERBATIM from the source PDF.
     Locator note: manifest page_no=3 is the PDF page; the journal page is 401 (this is a
     typeset VOR, so journal pagination is the correct scholarly locator). -->

## Limitations

The paper states its own limitations mainly in the Discussion (pp. 401–402); the last two bullets below are drawn from the preceding *Public Health Importance* section (p. 401). Bullet **bodies** quote or closely track the source; bullet **headings** are this page's wiki-voice labels, so where the author writes in the first person ("I do not want to…") the heading necessarily restates it — read the quoted body for the source's own force:

- **It does not dismiss exposure-wide studies entirely.** "A single regression model for a given outcome using many exposures may be valuable for predictive purposes."
- **An intermediate design is offered, not foreclosed.** With cohort data carrying repeated exposure measures, another approach "might be to examine a single outcome at the end of follow-up and fit a series of regressions", each controlling for all exposures simultaneously in one wave but also including a single subsequent exposure — one per regression — from the next wave [15,16]; the paper suggests "one might refer to this as" a **"confounder-lagged exposure-wide epidemiologic design"**, and points to Betancourt et al. [27] as a recent example using both this and an outcome-wide approach in the study of mental health outcome for war-affected youth. It further allows that "Other variations that attempt to straightforwardly automate the confounder selection process for exposure-wide epidemiologic studies containing numerous exposures might also be considered".
- **Outcome-wide designs do not eliminate bias.** The author explicitly does "not want to minimize the potential biases that may still be present" in an outcome-wide study: confounding-control decisions "even for a single exposure, can be challenging with numerous subtleties" [16–21,28–31]; "temporal ordering may not always be clear"; "issues of measurement error and selection bias must likewise be evaluated carefully" [21]; and "careful modeling including potential interactions between the exposure and covariates may be necessary". (The paper does *not* characterise these residual biases as substantial; it reserves "the likelihood of such biases is substantial" for the *exposure-wide* case, p. 400.)
- **The scope of the claim is bounded.** "Focusing on a single exposure certainly does not sweep all problems away." The concluding claim is comparative and framed from a specific vantage point — "from the perspective of public health recommendations, and individual decision-making, the outcome-wide approach will be of more direct and immediate benefit" — and the final recommendation is hedged: for exposures with both beneficial and detrimental effects, epidemiologists "should perhaps be employing such approaches routinely" (p. 402).
- **One-at-a-time analysis is not disparaged for causal assessment.** The paper grants that examining exposure–outcome relationships one at a time "is arguably still the soundest approach for assessing evidence for causality" (p. 401).
- **Large cohort resources would be especially useful.** Stated as an enabling condition rather than a limitation: "Large cohort studies with extensive covariate information, long-term follow-up, and data on a wide range of outcomes would of course be extremely useful both for the purposes of confounding control and for examining numerous outcomes, including rarer outcomes, simultaneously" (p. 401).

## Connections

- [collider-bias](../pitfalls/collider-bias.md) (uses) — **the primary link for problem (2)**. The vault assigns the **covariate-adjustment route** ("including a collider as a covariate in a regression") to this umbrella page, and that is precisely VanderWeele's mechanism: "controlling for it in the regression will introduce spurious associations" (p. 401).
- [collider-stratification-bias](../pitfalls/collider-stratification-bias.md) — the **terminological** sibling: "collider stratification bias" is the phrase VanderWeele uses [7,8]. That page treats the sample-selection/stratification route in depth and states plainly that the two pages describe the *same* structural bias, not different ones; the umbrella above is linked as primary because it owns the covariate-adjustment route this paper describes. (One of that page's scope items — treatment-confounder feedback, $`A_0 \to L_1 \leftarrow U_1 \to Y`$ — is structurally the same shape as this paper's Figure.)
- [overadjustment](../pitfalls/overadjustment.md) (uses) — problem (1) is the mediator route to overadjustment: conditioning on downstream exposures removes the mediated portion of the total effect.
- [mediator](../concepts/mediator.md) (depends-on) — the argument turns on downstream exposures being mediators of prior ones.
- [collider](../concepts/collider.md) (depends-on) — E<sub>4</sub> functions as a collider on paths from E<sub>1</sub>, E<sub>2</sub>, E<sub>3</sub> through U to Y.
- [confounding](../concepts/confounding.md) (depends-on) — the whole argument is a claim about how confounding structure differs between genetic and non-genetic exposures.
- [selection-bias](../concepts/selection-bias.md) (depends-on) — collider stratification is the selection-bias mechanism in structural terms.
- [backdoor-path](../concepts/backdoor-path.md) — **wiki-voice gloss, NOT the paper's framing**: the paper argues from a causal diagram but uses none of this formalism (no "backdoor", no d-separation, no do-operator). Its temporally-prior-covariate rule is the epidemiologic analogue of backdoor reasoning, but is *not* equivalent to it — per that page, conditioning on a collider can *introduce* selection bias where there was none, and the M-bias structure is the standing counterexample. See `## Open Questions`.
- [src-westreich-2013-table-2-fallacy](src-westreich-2013-table-2-fallacy.md) (extends) — **wiki-voice connection, NOT a citation**: VanderWeele does not cite Westreich & Greenland, but the exposure-wide critique generalises the Table 2 fallacy from "do not read every coefficient in one model as its own causal effect" to "do not build a research programme on doing so".
- [src-hernan-2020-what-if-ch8-selection-bias](src-hernan-2020-what-if-ch8-selection-bias.md) (grounds) — the structural treatment of selection bias / collider conditioning that underpins refs [7,8].
- [src-hernan-2020-what-if-ch18-variable-selection-and-high-dimensional-data](src-hernan-2020-what-if-ch18-variable-selection-and-high-dimensional-data.md) (grounds) — overadjustment, mediator adjustment, and variable-selection hazards.
- [src-lipsky-2022-causal-directed-acyclic-graphs](src-lipsky-2022-causal-directed-acyclic-graphs.md) (grounds) — DAG-based reasoning about mediator/collider roles.
- [src-day-2016-collider-bias-gwas](src-day-2016-collider-bias-gwas.md) — **scope marker, not a contradiction** (deliberately an untyped link: `contradicts` would assert in the machine-readable typed graph something this gloss retracts). VanderWeele reports, subject to control for population stratification, that the variant–outcome association is "roughly unconfounded" [2]; Day et al. show GWAS is not immune to collider distortion under covariate adjustment. These do not conflict: Day's univariate `sex ~ SNP` model was null, and the spurious associations appear only *under height adjustment* — so Day is consistent with the premise VanderWeele reports, not a counterexample to it. (Day's structure is not this paper's Figure — height is not a mediator on a SNP→sex path, and the collider's other parent is the outcome itself rather than an unmeasured confounder — so the two are the same bias *family*, not the same configuration.)
- [src-griffith-2020-collider-bias-covid](src-griffith-2020-collider-bias-covid.md) — same scope marker, applied setting.
- [src-munafo-2017-collider-scope](src-munafo-2017-collider-scope.md) — frames selection bias as a form of collider bias. (Its route is selection, not covariate adjustment, so like Day/Griffith it marks a scope limit rather than a contradiction.)
- [src-vanderweele-2009-concerning-the-consistency-assumption](src-vanderweele-2009-concerning-the-consistency-assumption.md) — same author, different topic.
- [src-vanderweele-2013-causal-inference-under-multiple-versions-of-treatment](src-vanderweele-2013-causal-inference-under-multiple-versions-of-treatment.md) — same author, different topic.

## Common confusions

- **Over-adjustment (for a mediator) vs collider bias** ([Disambiguation row 17](../../_meta/constitution/disambiguation-dictionary.md#row-17)). This paper is an unusually clean illustration that the two are **structurally opposite** yet can co-occur: its problem (1) is overadjustment (conditioning on a mediator **removes** a genuine path, leaving a direct effect), while its problem (2) is collider bias (conditioning **opens** a previously-blocked noncausal path and **adds** spurious association). Both arise from putting all exposures in one model, but they are different failures with different consequences — do not collapse them.
- **Mediator vs collider** ([Disambiguation row 21](../../_meta/constitution/disambiguation-dictionary.md#row-21)). The Figure is precisely the case the row flags as the coincidence: E<sub>4</sub> is simultaneously a **mediator** (on the directed path from E<sub>1</sub>/E<sub>2</sub>/E<sub>3</sub> to Y) and a **collider** (a common effect of U and each of E<sub>1</sub>, E<sub>2</sub>, E<sub>3</sub>). That dual role is exactly why adjusting for it does both things at once to E<sub>1</sub>/E<sub>2</sub>/E<sub>3</sub>: it truncates *their* total effects (the mediator role) and induces spurious associations in *their* estimates via U (the collider role).
- **Mediator vs confounder** ([Disambiguation row 22](../../_meta/constitution/disambiguation-dictionary.md#row-22)). The paper's stated consensus — "adjustment should not be made for variables that might be affected by the exposure" when the total effect is desired — is the applied statement of this row: adjust for the confounder (a non-descendant of the exposure), never for the mediator (a descendant).
- **Collider (role) vs confounder (role)** ([Disambiguation row 18](../../_meta/constitution/disambiguation-dictionary.md#row-18)) — **wiki-voice connection, not the paper's framing.** This row completes the triangle the two rows above open (mediator–collider, mediator–confounder, collider–confounder). Roles are **path-relative**, and E<sub>4</sub> illustrates it: on the relevant paths it is both a mediator and a collider. Row 18 names the **Table 2 Fallacy** and the **M-bias structure** as its canonical demonstrations. Note the limit of the analogy: VanderWeele never invokes the traditional "associated with treatment and outcome" confounder definition, and in an exposure-wide model E<sub>4</sub> enters as an *exposure of interest* rather than through any confounder judgment — the role-theoretic reading is the vault's, not his.
- **Confounding vs selection bias** ([Disambiguation row 7](../../_meta/constitution/disambiguation-dictionary.md#row-7)). The paper's two problems sit on opposite sides of this row: unmeasured U acting on E<sub>4</sub> and Y is *confounding* (a shared cause), whereas the spurious E<sub>1</sub>/E<sub>2</sub>/E<sub>3</sub>–Y associations induced by conditioning on E<sub>4</sub> are *selection bias* (conditioning on a shared effect). The paper's phrase "collider stratification bias" belongs to the second.
- **NDE vs CDE** ([Disambiguation row 6](../../_meta/constitution/disambiguation-dictionary.md#row-6)) — **a confusion this page deliberately avoids importing.** VanderWeele writes only "the direct effect ... not through any of the other exposures in the model downstream of it", never *controlled* or *natural* direct effect. Regression adjustment for mediators is often glossed as targeting a controlled direct effect, but the source does not make that identification, so neither does this page. Readers importing NDE/CDE machinery here are adding structure the commentary does not supply.
- **Causal vs surrogate effect modifier** ([Disambiguation row 8](../../_meta/constitution/disambiguation-dictionary.md#row-8)), and secondarily **confounder vs effect modifier** (row 19) — **wiki-voice inference**: the paper suggests outcome-wide analyses "could also potentially be stratified by gender and age, or by race" (p. 401) without itself framing this as effect modification. Row 8 is the closer fit, since its own worked example (nationality as a marker for underlying genetic/environmental/healthcare factors) is structurally the same move as stratifying by race — the modifier may mark heterogeneity without causing it, which matters for whether such strata transport to a new population.

## Quotes

> The author proposes that epidemiologic studies should more often assess the associations of a single exposure with multiple outcomes simultaneously. (p. 399)

> Such "outcome-wide epidemiology" will be especially important for exposures that may be beneficial for some outcomes but harmful for others. (p. 399)

> I would like to argue here that, due to the nature of confounding, attempts at "exposure-wide epidemiologic" studies are likely to be plagued by biases, but that instead an "outcome-wide epidemiology" may in fact be more feasible, and that, moreover, such outcome-wide epidemiology will likely also be more relevant for public health recommendations. (p. 399)

> While a particular variant may serve as a proxy for the true effect of another, it is the case that once the genome is fixed, each variant is acting on the outcome, possibly in conjunction with, but not by altering the value of, any other variant. This is manifestly not the case with environmental, behavioral, and social exposures, wherein one exposure is likely to affect many others downstream. (p. 399)

> If there are numerous subsequent exposures that mediate the effect of the prior exposure then the importance of the prior exposure (in terms of its overall influence on the outcome) might be severely misrepresented. (p. 399)

> spurious associations between exposure and outcome can be generated even if the exposure has no effect on the outcome whatsoever. (p. 400)

> the number of potential instances of such biases that must be considered when dozens, or hundreds, of exposures are considered simultaneously is mind-boggling. (p. 400)

> there is consensus that, if the total effect of the exposure on the outcome is desired, then adjustment should not be made for variables that might be affected by the exposure. (p. 400)

> If we simply control for all variables temporally prior to the exposure and include this same set of covariates as control variables for each outcome, then the confounding control decision effectively only has to be made once. (p. 400)

> With the exposure fixed, the set of all variables temporally before the exposure stays the same even when we change the outcome. With the outcome fixed, the set of variables temporally before the exposure changes as we change the exposure. (p. 400)

> Thus, in our exposure-wide epidemiologic study, the causal effect estimates (even acknowledging these are at best direct effects) of four out of our five exposures will be biased by a single unmeasured confounder. (p. 401)

> A single unmeasured confounder of a particular exposure–outcome relationship introduces bias in an outcome-wide analysis for that particular exposure; but a single unmeasured confounder in an exposure-wide analysis generates bias for that exposure and also all prior exposures that affect that exposure. (p. 401)

> Epidemiology has traditionally examined exposure–outcome relationships one at a time. This is arguably still the soundest approach for assessing evidence for causality. (p. 401)

> I do not want to dismiss the potential utility of exposure-wide epidemiologic studies entirely. A single regression model for a given outcome using many exposures may be valuable for predictive purposes. (p. 401)

> Focusing on a single exposure certainly does not sweep all problems away. However, I would still maintain that, from the perspective of public health recommendations, and individual decision-making, the outcome-wide approach will be of more direct and immediate benefit. For exposures with both beneficial and detrimental effects, epidemiologists should perhaps be employing such approaches routinely. (p. 402)

## Open Questions

- The paper asserts a **consensus** that adjustment should not be made for variables affected by the exposure when the total effect is desired, citing [17,18] for the fact that "precise confounding control strategies do vary". How settled is that consensus in 2017 versus now, and does that variation in [17,18] bear on the outcome-wide proposal itself?
- The proposed strategy controls for *all* variables temporally prior to the exposure. Does that blanket strategy risk its own harms — adjusting for instruments (Z-bias / bias amplification, cf. [28,29]) or inducing M-bias [31] — that the paper's "decide once" convenience obscures? The paper cites these works among the "numerous subtleties" but does not work through the trade-off.
- The "confounder-lagged exposure-wide epidemiologic design" is offered as a possible label for a pattern in [15,16] with an example in [27], but not developed. What are its identification conditions?
- Multiple testing: the paper mentions multiple-testing control once, as a proviso within the *exposure-wide* setup (p. 399). An outcome-wide study assesses one exposure against many outcomes — what is the corresponding inferential correction, and does the shared covariate set induce dependence across outcome-specific tests?
- Empirically, has the outcome-wide design been adopted since 2017, and did the confounding-control simplification hold up in practice?

## Personal Notes

<!-- User's reflection zone. AI does not read or write this section (Dual-track, Convention 7). -->

<details>
<summary>Maintenance history</summary>

- 2026-07-20 — [ci-wiki-audit] verdict **needs-fix** (audit-id `b8af257d205b`; report `_meta/audit-reports/2026-07-20-1000-src-vanderweele-2017-outcome-wide-epidemiology.md`). 6 fresh-spawn D-rounds pointed at the source PDF, run under a declared maximal self-review CoI (the orchestrator authored this page in the same session). 0 Critical / 9 Major / 20 Minor. **The structural finding**: every Major sat in the page's *connective tissue* — TL;DR, Background prose, bold section ledes, wiki-voice glosses, one typed-graph edge — while the quoting, numeric, citation and classification layers were clean (all 15 quote blocks verbatim, all 31 reference-number mappings correct, `estimand: TCE` and `paradigm: hybrid` both verified right, including the deliberate refusal to assign CDE). Four independent rounds converged on that pattern unprompted.
- 2026-07-20 — [audit-fix] all 9 Majors and the substantive Minors applied. Restored dropped hedges ("recent", "at best", "can induce", "generally", "downstream of it", "will thus likely require", and the attribution hedge "it is often thought to be the case that" — the last load-bearing, since a cross-page link rested on how firmly the author held the granted GWAS premise); de-strengthened "retain substantial biases" → "do not eliminate bias" (the source reserves "substantial" for the *opposite* design); time-indexed the 2016 GWAS-Catalog snapshot; restored the per-outcome-heterogeneity concession and the confounder-lagged design's single-outcome anchor. **Two structural fixes**: (a) demoted two `contradicts` typed verbs to untyped links — the machine-readable edge asserted what the adjacent gloss retracted, and Day 2016 is in fact an *instance* of this paper's own problem (2), not a counterexample; (b) added `[[wiki/pitfalls/collider-bias]]` as the primary link for problem (2) — the page had linked only the stratification sibling, whose scope is the sample-selection route, for a mechanism the source states as covariate-adjustment ("controlling for it in the regression"); root cause was a Tier-1 self-check that **conflated term-match with mechanism-match**. Added the missing Disambiguation row 18 (collider role vs confounder role), which completes the role-triangle and owns the Table 2 Fallacy the page invokes in prose. Stripped 10 instances of unmarked emphasis added inside verbatim quotes. Re-audit pending.
- 2026-07-20 — [ci-wiki-audit re-audit] verdict **needs-fix** again: 0 Critical / 5 Major / ~18 Minor across 5 rounds (RA1-RA5). **The fix round reproduced the very pattern it was fixing.** All five Majors were in newly-written connective tissue and shared one signature — *an unmarked wiki-voice inference stated with more structural precision than the source supports*. Two were over-corrections in the opposite direction from the original defect (the Background paragraph ended up under-hedging one clause and over-hedging the next); one was a finding I had logged in the first report and then simply failed to apply; two attached over-claimed justifications to edge moves that were themselves correct. No fidelity regression: every quote, number, citation and classification re-verified clean, including a third independent confirmation that refusing CDE is right (exactly 6 direct-effect mentions, none qualified).
- 2026-07-20 — [audit-fix round 2] fixed **subtractively** rather than by further patching, on the principle that each new interpretive sentence adds fresh surface to fault. Deleted the over-claims and kept only what the source states: dropped "Day is an instance of VanderWeele's own problem (2)" (Day's structure is the same bias *family*, not the same configuration — height is not a mediator on a SNP→sex path and the collider's other parent is the outcome itself); dropped the categorical "not this paper's mechanism" denial about the collider-stratification sibling (its scope includes treatment-confounder feedback, $`A_0 \to L_1 \leftarrow U_1 \to Y`$, structurally the same shape as this paper's Figure, and that page states the two describe the same bias); marked the row-18 bullet wiki-voice and removed the claim that the exposure-wide analyst assigns E<sub>4</sub> a confounder role (E<sub>4</sub> enters as an *exposure of interest*). Restored the source's own epistemic contrast in `## Background` ("it is often thought to be the case that" vs "it is the case that") and its modality escalation ("may in fact" vs the firmer "will likely also"). Plus 13 mechanical Minors (nature-not-structure of confounding, "two potential problems", "in the model", "effectively", two sentence-initial capitals inside quotes, two en dashes) and the one omitted limitation (the large-cohort data precondition). Stale self-descriptions in this log and in `__ingest_review` Q4/Q8 corrected — three separate rounds caught that fixing a page while leaving its own records describing the old state is its own integrity gap.
- 2026-07-20 — [verify-pass round 3] two independent fresh-spawn verification agents (not a `/CI-wiki-audit` run, so this entry carries no audit verdict): one checking whether the round-2 deletions left anything ungrounded, one sweeping every non-quoted sentence for unmarked wiki-voice. Combined: 0 Critical / 3 Major / ~7 Minor. **The structural result vindicates the subtractive rule empirically**: of the seven round-2 changes, six were subtractive and *all six held* — including the four hardest, which had been wrong in both directions across the two prior cycles — while the single defect attributable to round 2 sat in the one change that was **additive** (the new large-cohort limitation bullet, whose verbatim quote was correct but whose wiki-voice lede added an unsourced "most studies will not have" and hardened the source's "would of course be extremely useful" into "presumes"). Defect count across cycles: 9 → 5 → 1-attributable. **The most consequential finding was a wrong-mechanism error, not a prose defect**: the `[[wiki/concepts/backdoor-path]]` gloss claimed blanket pre-treatment adjustment "does not guarantee blocking every backdoor path, and M-bias is the standing counterexample" — but M-bias arises because adjustment *opens* a collider path, not because a backdoor path goes unblocked, and the page cited `backdoor-path.md` as its authority while stating the opposite of what that page's L52 says. The same bullet also carried a false universal ("the paper uses no graphical vocabulary at all") that contradicted this page's own `## Methods` and `## Identification`, both of which say the paper argues structurally from a causal diagram. Both defects were *marked* wiki-voice, which is plausibly why two prior audits tuned to hunt **unmarked** source-inference drift walked past them — a marked gloss can still be internally inconsistent with its own page and with the vault page it cites. Fixed subtractively (11 items + one tightening to match the cited page's term "selection bias"); remaining Minors were dropped hedges and term substitutions restored verbatim ("one might refer to this as", "association estimate" not "coefficient", the "and so on" open list, the truncated confounding quote's scoping clause, "do vary" not "disagreement", and the TL;DR's dropped enabling condition).
- 2026-07-20 — [ci-wiki-audit] verdict **passed** (audit-id `c5c091d5812c`; report `_meta/audit-reports/2026-07-20-1215-src-vanderweele-2017-outcome-wide-epidemiology.md`). 6 fresh-spawn D-rounds + 2 V-rounds; 0 Critical / 2 Major / ~42 Minor. **Verdict sensitivity declared rather than buried**: the result sits exactly at the `Major <= 2` boundary, MA's severity was contested (R2 Major / R6 Minor, held at Major), and the page passes because a V-Round *lowered* MB from Major to Minor — not because the author judged his own page charitably. The two Majors: the `## Limitations` preamble mis-stated how many bullets come from *Public Health Importance* (two, not one — mechanically confirmed from the section headers); and a **misattribution of Munafo's thesis** — the page had Munafo challenging the low-confounding premise when Munafo *grants* it and adds a separate selection/collider channel. The V-Round settled that from the raw PDF: the paper's "because conventional confounding is typically low" clause cites Davey Smith et al. 2007, the canonical low-confounding paper — and Davey Smith co-authors Munafo. The defective sentence had been contradicting itself, its lede calling Munafo a challenge while its parenthetical correctly called it a scope limit. **What the audit could not fault**: the fidelity layer, on six independent re-derivations — every quote, number, reference mapping and Dictionary row number, with locators checked against rendered page images rather than the two-column text layer, and `estimand: TCE` re-derived by six agents who each counted the six direct-effect mentions before reading the page's claim. No mechanism anywhere on the page is stated backwards, and the round-3 M-bias repair was verified genuinely repaired rather than reworded. Fix round 4 then applied 9 repairs — all subtractive, restorative or single-word — while deliberately leaving ~30 single-round stylistic Minors unchased, on the evidence from rounds 1-3 that rewriting flagged prose into new prose is what reintroduced defects each time. Two traps the V-Round caught and the fix script guard-protected: the `## Limitations` use of "grants" at the one-at-a-time bullet is *correct* (VanderWeele's own concessive voice), and the dated entries in this log are append-only history — neither was touched.

</details>


