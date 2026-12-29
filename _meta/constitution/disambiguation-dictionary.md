# Disambiguation dictionary

Pairs of terms that are easily confused, each with the rule that keeps them apart. `/ingest` and
`/audit` hold a page's terms against this file, and `/query` uses it for questions about a
distinction. Pages cite a pair by its number, as in "row 12"; the numbers never change.

- A page on a concept, method, assumption, estimand, pitfall or comparison cites, in its section
  `## Common confusions`, each row that concerns it most directly. Source pages need not.
- The dictionary grows with the wiki. A new pair gets the next number at the end; an old number is
  never given to another pair. Add a pair when two terms were in fact confused, not in advance.
- A row that says "alias to one canonical page" joins two names for the same thing. Every other row
  separates two different things.

## The 57 pairs

1. [Conditional exchangeability (Hernán-Robins) vs No unmeasured confounding (Rubin)](#row-1)
2. [ATE vs ATT](#row-2)
3. [Exclusion restriction (IV) vs No horizontal pleiotropy (MR)](#row-3)
4. [ITT (TTE) vs Per-protocol (TTE)](#row-4)
5. [Propensity score matching (PSM) vs Inverse probability weighting (IPW)](#row-5)
6. [NDE (natural direct effect) vs CDE (controlled direct effect)](#row-6)
7. [Confounding vs Selection bias](#row-7)
8. [Causal effect modifier vs Surrogate effect modifier](#row-8)
9. [d-separation (graphical) vs Statistical independence (distributional)](#row-9)
10. [Effect modification vs Interaction](#row-10)
11. [Conditional effect measure vs Marginal effect measure](#row-11)
12. [Estimand vs Estimator / Estimate](#row-12)
13. [Identification vs Estimation](#row-13)
14. [Identifiability vs Identifying assumption](#row-14)
15. [Censoring vs Competing event](#row-15)
16. [Informative censoring vs Non-informative censoring](#row-16)
17. [Over-adjustment (for a mediator) vs Collider bias](#row-17)
18. [Collider (role) vs Confounder (role)](#row-18)
19. [Confounder vs Effect modifier](#row-19)
20. [Confounding (absolute) vs Confounder (relative)](#row-20)
21. [Mediator vs Collider](#row-21)
22. [Mediator vs Confounder](#row-22)
23. [Surrogate mediator vs True mediator](#row-23)
24. [Collider bias via covariate adjustment vs Collider bias via sample selection](#row-24)
25. [Total causal effect (TCE) vs Direct effect](#row-25)
26. [Instrument (the randomiser) vs Exposure under test (what the instrument proxies)](#row-26)
27. [Index trial vs Target trial](#row-27)
28. [Exposure effect vs Intervention effect](#row-28)
29. [As-treated analysis vs As-treated estimand](#row-29)
30. [Sequential trial emulation vs Clone-censor-weight](#row-30)
31. [Reduced-form effect (ITT on the instrument) vs IV-scaled exposure effect](#row-31)
32. [Right censoring vs Left truncation](#row-32)
33. [Individual treatment effect (ITE) vs Conditional average treatment effect (CATE)](#row-33)
34. [SUTVA (the compound) vs Consistency + no-interference (the components)](#row-34)
35. [Prognostic (factual) prediction vs Counterfactual prediction](#row-35)
36. [Risk ratio vs Rate ratio](#row-36)
37. [Faithfulness (causal-discovery assumption) vs Faithfulness (explanation metric)](#row-37)
38. [Rung-2 interventional query vs Rung-3 counterfactual query](#row-38)
39. [Immortal time bias vs Prevalent-user bias](#row-39)
40. [Time-varying confounding vs Treatment-confounder feedback](#row-40)
41. [Static intervention vs Threshold intervention (depends on the natural value of treatment)](#row-41)
42. [Static strategy (including sustained static strategies such as "always treat" / "never treat") vs Dynamic strategy](#row-42)
43. [Artificial censoring (at deviation from a strategy) vs Censoring by loss to follow-up or administrative end of follow-up](#row-43)
44. [Intention-to-treat effect (effect of assignment) vs Observational analogue of the ITT effect (effect of initiation or prescription)](#row-44)
45. [Per-protocol effect vs Effect of the treatment strategy itself](#row-45)
46. [Design-related bias vs Data-related bias](#row-46)
47. [Risk of the outcome among live births (conditional) vs Risk of a live birth with the outcome (joint)](#row-47)
48. [Consistency (identifying assumption) vs Consistency (property of an estimator)](#row-48)
49. [Cloning for assignment (clone-censor-weight) vs Copying for prediction (empirical standardization)](#row-49)
50. [Confounding by indication vs Channelling (channeling) bias](#row-50)
51. [Confounding (common cause) vs Chance imbalance between randomised arms ("chance confounding")](#row-51)
52. [Selection bias (conditioning on a common effect) vs "Selection bias" of trialists (systematic baseline differences between the groups compared)](#row-52)
53. [g-formula (also called g-computation) vs g-estimation](#row-53)
54. [Structural nonpositivity vs Random nonpositivity](#row-54)
55. [Hazard ratio vs Contrast of risks (risk ratio, risk difference)](#row-55)
56. [Targeted minimum loss-based estimation (TMLE) vs Augmented IP weighting (AIPW)](#row-56)
57. [Ascertainment bias (who is in the sample) vs Ascertainment bias (how the outcome is determined)](#row-57)

## The rules

### Row 1

**Conditional exchangeability (Hernán-Robins)** vs **No unmeasured confounding (Rubin)**

Operationally equivalent under potential outcomes; alias to one canonical page ([conditional-exchangeability](../../wiki/assumptions/conditional-exchangeability.md)); other paradigm names redirect via `## Common confusions`.

### Row 2

**ATE** vs **ATT**

Different estimands. ATE = `E[Y(1) − Y(0)]` over the population; ATT = `E[Y(1) − Y(0) | A=1]` restricted to the treated. Methods that target one do not necessarily target the other (e.g., matching-only → ATT). With an instrumental variable the estimand can be a third one: if monotonicity is assumed and not homogeneity of the effect, a dichotomous causal instrument gives the effect in the compliers (LATE), in general not the ATE; in a trial where nobody can get the treatment without being assigned to it, that is the ATT (Hernán & Robins Ch 16, §16.3-§16.4, pp. 214-220).

### Row 3

**Exclusion restriction (IV)** vs **No horizontal pleiotropy (MR)**

Related but not identical. Exclusion restriction is the general IV assumption (instrument affects outcome only through exposure). No horizontal pleiotropy is the MR-specific instantiation (genetic variant affects outcome only through the exposure pathway, not through alternative biological pathways).

### Row 4

**ITT (TTE)** vs **Per-protocol (TTE)**

Different estimands. ITT preserves randomization-style analysis (everyone analyzed in original assignment, regardless of adherence). Per-protocol estimates the effect under sustained adherence. Adherence is not randomized, so this generally requires adjustment for prognostic factors that also bear on adherence, at baseline and during follow-up, generally by g-methods if the strategies are sustained over time. Instrumental variable estimation can sometimes be used instead, under strong assumptions of its own (Hernán & Robins Ch 22, pp. 308, 319-320; Fu et al. 2026 source page, § Identification).

### Row 5

**Propensity score matching (PSM)** vs **Inverse probability weighting (IPW)**

Both use the propensity score, different mechanics. PSM resamples (matches treated to control on PS); IPW reweights (each unit weighted by `1/P(A|L)` or `1/P(A=a|L)`). PSM discards unmatched units; IPW retains all but with variable weights.

### Row 6

**NDE (natural direct effect)** vs **CDE (controlled direct effect)**

Mediation analysis. NDE allows the mediator to vary as it would naturally for each unit under the reference exposure level (counterfactual mediator value). CDE fixes the mediator at a specified level for everyone. NDE is identifiable under stronger assumptions; CDE is more easily identified but answers a different question.

### Row 7

**Confounding** vs **Selection bias**

Different mechanisms. Confounding arises from a shared cause of exposure and outcome (open backdoor path). Selection bias arises from conditioning on a shared effect (collider) — induced by sample selection, censoring, or analytic restrictions. Both produce non-causal associations but require different remediation.

### Row 8

**Causal effect modifier** vs **Surrogate effect modifier**

Different causal status. A **causal** effect modifier `V` itself causally contributes to the heterogeneity in the effect of `A` on `Y` (e.g., quality of surgical care). A **surrogate** effect modifier `V` marks heterogeneity without playing any causal role (e.g., nationality marking underlying genetic / environmental / healthcare factors). Observed effect modification in data does NOT distinguish which type `V` is — the empirical heterogeneity pattern is identical in both cases (Hernán-Robins 2020 Ch 4 §4.2 informal; §6.6 DAG formalisation). Practical consequence: extrapolation to a new population requires the causal modifier to be present and operative; surrogate modifiers may not transport.

### Row 9

**d-separation (graphical)** vs **Statistical independence (distributional)**

Different concepts linked by two distinct assumptions. d-separation is a purely graphical criterion on the DAG; statistical independence is a distributional property. Under the causal Markov assumption, d-separation ⇒ statistical independence (Pearl 1988 theorem; Hernán-Robins Fine Point 6.1). The converse (statistical independence ⇒ d-separation) is the **faithfulness** assumption — a separate, additional assumption (Fine Point 6.2). Cancelling-effect violations of faithfulness mean two variables can be statistically independent despite an open path.

### Row 10

**Effect modification** vs **Interaction**

Different causal status. **Effect modification** (Hernán-Robins 2020 Ch 4) is descriptive — the average causal effect of `A` on `Y` varies across levels of a second variable `V` (i.e., `E[Y^(a=1) − Y^(a=0) | V=v]` differs by `v`); `V` is NOT required to have any causal role. **Interaction** (Hernán-Robins 2020 Ch 5) is a causal concept — defined via joint potential outcomes `Y^(a,e)` under intervention on BOTH `A` and a second exposure `E` (where `E` is also amenable to intervention). The two terms are often used synonymously in the broader literature, but Part I of Hernán-Robins 2020 reserves the distinction throughout; Ch 4 §4.2 / §4.3 closings flag the boundary. A surrogate effect modifier (row 8 above) is effect-modifying without being an interaction.

### Row 11

**Conditional effect measure** vs **Marginal effect measure**

Different targets, different identification routes. **Conditional effect measure** is the effect within a stratum `L=l` — e.g., `E[Y^(a=1) − Y^(a=0) | L=l]`; stratification, restriction, and matching yield conditional estimates by construction. **Marginal effect measure** is the population-weighted average — `E[Y^(a=1) − Y^(a=0)] = Σ_l E[Y^(a=1) − Y^(a=0) | L=l] Pr[L=l]`; standardization and IPW yield marginal estimates (or conditional if the weights are restricted). Hernán-Robins 2020 Ch 4 §4.4 + §4.6 four-method comparison hinges on this distinction — divergent stratification / restriction / matching / IPW / standardization results reflect different causal questions, NOT method superiority. On collapsible scales (risk difference, risk ratio — Fine Point 4.3), conditional and marginal coincide absent effect modification; on non-collapsible scales (odds ratio), they can differ even without effect modification (Greenland-Robins-Pearl 1999).

### Row 12

**Estimand** vs **Estimator / Estimate**

Three distinct objects routinely conflated (Hernán-Robins 2020 Ch 10 §10.1). The **estimand** is the fixed parameter of interest in the (super-)population — e.g., `Pr[Y=1 | A=a]`, or in causal inference a counterfactual contrast such as `Pr[Y^(a=1)=1] − Pr[Y^(a=0)=1]`. The **estimator** is the rule mapping the data from any sample to a numerical value for the estimand (e.g., the sample-proportion function). The **estimate** is the number that rule produces in a particular sample; a single-number estimate is a **point estimate**. The three-way distinction is the bridge from identification to estimation, linked by **consistency** (estimates approach the estimand as sample size grows). Conflation yields ambiguous statements — e.g., "the confidence interval contains the effect" (effect = estimand or estimate?). (3-way pair: Concept A = estimand; Concept B = estimator / estimate.)

### Row 13

**Identification** vs **Estimation**

Different problems at different stages (Hernán-Robins 2020 Ch 10 §10.1 — the Part I → Part II hinge of the book). **Identification** asks whether a causal estimand is a unique function of the observed-data distribution under the identifying conditions (exchangeability, positivity, consistency); it assumes an effectively infinite population, so it is a property of the model + assumptions, NOT of sample size. **Estimation** asks how to recover an identified estimand from a FINITE sample, introducing sampling variability and statistical tools (point estimates, confidence intervals, consistency, bias-variance trade-offs). A parameter can be identified yet poorly estimated (small sample); an unidentified parameter cannot be validly estimated at any sample size.

### Row 14

**Identifiability** vs **Identifying assumption**

Different logical types. **Identifiability** is a joint property of an assumption-set and the observed-data distribution — the assumption-set is *identifying* when it implies the observed-data distribution is compatible with a single value of the effect measure (nonidentifiable when compatible with multiple values) (Hernán-Robins 2020 Ch 3 Fine Point 3.1). An **identifying assumption** is a specific assumption that supplements the data to achieve identification — e.g., conditional exchangeability `Y^a ⊥⊥ A | L`, which combined with positivity and consistency identifies the average causal effect (§3.1). Confusing "the effect is identified" (a property of data + assumptions jointly) with "this assumption is identifying" / "identifiable in principle" (a property of the assumption-set alone) is a frequent source of imprecision. Distinct axis from Identification vs Estimation (process/stage) and Estimand vs Estimator vs Estimate (object-distinction).

### Row 15

**Censoring** vs **Competing event**

Both leave the outcome unobserved, but differ in whether a **well-defined removing intervention** exists. Ordinary censoring (administrative end; loss to follow-up) is recast in *What If* as a second treatment intervened on jointly with $`A`$; the target $`Y^{a,c=0}`$ is estimable by inverse-probability-of-censoring weighting **under a well-defined censoring intervention** (consistency). A **competing event** (e.g., death from another cause that forecloses the outcome) can be *handled as* censoring, but doing so targets a hypothetical population in which the competing event is *removed* — an intervention often **not well defined**, so it violates consistency; the separable-effects framework (intervening on components of treatment) is the emerging alternative. (Hernán-Robins 2020 Ch 8 §8.5; Ch 17 Fine Point 17.1; separable effects Ch 23.)

### Row 16

**Informative censoring** vs **Non-informative censoring**

Censoring biases the effect estimate **only when informative** — when $`C`$ is a common effect of treatment (or its causes) and the outcome (or its causes), so restricting to the uncensored ($`C=0`$) conditions on a **collider** and opens a noncausal $`A`$–$`Y`$ path (a selection bias). Censoring is effectively **non-informative** — inducing no bias — when it is independent of the outcome given the measured $`A`$ and $`L`$ (so exchangeability for $`C`$ holds and adjusting for $`L`$ removes any bias); in the special case of a common administrative censoring time it is unconditionally independent of treatment and outcome and needs no adjustment. (Hernán-Robins 2020 Ch 8 §8.1–§8.2; Ch 17 §17.3.)

### Row 17

**Over-adjustment (for a mediator)** vs **Collider bias**

Both are failures of adjusting for the "wrong" variable, but **structurally opposite**. A **collider** is a common effect ($`A \to C \leftarrow Y`$) *blocked* until conditioned on, so adjusting for it **opens** a previously-blocked noncausal path and **adds** a spurious association. A **mediator** lies *on* the causal path ($`A \to M \to Y`$); adjusting for it **blocks** a genuine path and **removes** the mediated portion of the total effect — yielding, **in the simple no-$`M`$–$`Y`$-confounding structure (Figure 18.4)**, an unbiased estimator of the *direct* effect, but isolating that effect *properly* is the province of mediation methods, not naive adjustment. Collider bias **adds** a path; overadjustment **removes** one. (The other overadjustment route — adjusting for an **instrument** — instead **amplifies** an existing confounding bias: Z-bias, Figure 18.7.) (Hernán-Robins 2020 Ch 18 §18.2, Figures 18.4/18.6/18.7; Ch 8 §8.3.)

### Row 18

**Collider (role)** vs **Confounder (role)**

*(Variable-role axis — distinct from Row 7, which contrasts the two bias mechanisms.)* A variable is **not a collider or a confounder in itself** — the role is **path-relative**. A common *cause* on a path ($`A \leftarrow C \to Y`$) is a **confounder** that *should* be adjusted for (adjusting blocks a backdoor path); a common *effect* on a path ($`A \to C \leftarrow Y`$) is a **collider** that should generally *not* be conditioned on (adjusting *opens* a spurious path). The Table 2 Fallacy and the M-bias structure are the canonical demonstrations that treating "any covariate associated with treatment and outcome" as adjustment-worthy conflates the two — exactly what the traditional non-graphical confounder definition gets wrong. (Hernán-Robins 2020 Ch 7 §7.3–§7.4; Westreich & Greenland 2013.)

### Row 19

**Confounder** vs **Effect modifier**

A **confounder** is a variable needed in the adjustment set to block backdoor paths (a common cause, $`A \leftarrow C \to Y`$); an **effect modifier** is a variable across whose levels the average causal effect varies ($`E[Y^{a=1}-Y^{a=0} \mid V=v]`$ differs by $`v`$). The same variable may be **both, either, or neither**: observed effect modification does not make a variable a confounder, and adjusting for a confounder does not imply the effect is modified by it. (Hernán-Robins 2020 Ch 7 §7.4; effect modification developed Ch 4. Relates to Row 8 Causal vs Surrogate effect modifier and Row 10 Effect modification vs Interaction.)

### Row 20

**Confounding (absolute)** vs **Confounder (relative)**

Confounding is a property of the causal DAG (bias from an open backdoor path through a common cause) — an **absolute** concept given the diagram; a **confounder** is a variable's role **relative** to a chosen adjustment set. "Given a causal DAG, confounding is an absolute concept whereas confounder is a relative one" (Ch 7 §7.4): the same $`L`$ can be a confounder when an upstream common cause $`U`$ is unmeasured (so $`L`$ is needed to block the backdoor path) and cease to be one once $`U`$ is measured and used instead. Confounding can be present with **no single identifiable confounder**. (Hernán-Robins 2020 Ch 7 §7.4.)

### Row 21

**Mediator** vs **Collider**

Opposite consequences of conditioning. A **collider** is a common effect where two arrowheads meet ($`A \to S \leftarrow Y`$); conditioning on it **opens** a path (selection/collider bias). A **mediator** sits on a directed path ($`A \to M \to Y`$); conditioning on it **removes** the mediated portion of the effect. The two coincide **only when a single variable is simultaneously a mediator on one path and a collider on another** — the case where adjusting for the mediator to remove the indirect effect can *also* open a collider path. (Lipsky & Greenland 2022 §Methods; Hernán-Robins 2020 Ch 23; Ch 18 §18.2.)

### Row 22

**Mediator** vs **Confounder**

A **confounder** is a common cause on an open backdoor path ($`A \leftarrow C \to Y`$), a **non-descendant** of $`A`$ whose backdoor path must be **closed** by adjustment; a **mediator** is a **descendant** of $`A`$ on the causal path ($`A \to M \to Y`$) that must **not** be adjusted for when the target is the total effect. Ch 7's sufficient-adjustment-set criterion (measured non-descendants of $`A`$ blocking all backdoor paths, §7.2) formalises the exclusion — treating a mediator as if it were a confounder is the **mediator route to overadjustment**. Adjust for the confounder; do not adjust for the mediator (for the total effect). (Hernán-Robins 2020 Ch 7 §7.2; Ch 18 §18.2; Lipsky & Greenland 2022.)

### Row 23

**Surrogate mediator** vs **True mediator**

In the causal-diagram theory of *What If* (§9.5), a **true** mediator is one on which intervening to set $`M`$ is **well defined**; when no well-defined intervention on $`M`$ exists, $`M`$ is only a **surrogate** for an unknown variable $`H`$ for which such interventions exist — and the mediator-based direct effects (pure/natural and controlled) do **not exist**. **Separable effects**, which concern interventions on components of *treatment* rather than on $`M`$, can still exist if such components are substantively meaningful and can be intervened on. Interventions on a putative mediator are often not well defined. (Hernán-Robins 2020 Ch 23 §23.4 and Fine Point 23.2, p. 330.)

### Row 24

**Collider bias via covariate adjustment** vs **Collider bias via sample selection**

**Same structural mechanism** (conditioning on a common effect), differing only in the **conditioning action**: including the collider as a regression covariate, vs restricting or selecting the sample on it. These are **not two biases** — regression adjustment is itself a model-based form of stratification, conditioning on the covariate just as a stratified analysis does (Hernán & Robins Ch 15). The distinction governs **page routing and remedy**, not structure: the **adjustment** route lives in the analysis ([collider-bias](../../wiki/pitfalls/collider-bias.md), the umbrella — Day 2016 GWAS height-adjustment, the Table 2 fallacy), the **selection** route lives in the design ([collider-stratification-bias](../../wiki/pitfalls/collider-stratification-bias.md) — ascertainment, live-birth restriction), and, with the exception named next, only the latter is repairable by design or by IPW-on-selection. **Treatment-confounder feedback** (Row 40) reaches the collider through adjustment for confounding: a time-varying confounder that shares a cause with the outcome, and is affected by prior treatment or shares an unmeasured cause with it, is conditioned on by stratification, outcome regression or matching alike, and the remedy is a g-method (Hernán & Robins Ch 20, pp. 268-269, 271-274) or, if the question is only the effect of starting treatment, a design that conditions on past treatment (Danaei et al. 2013, Appendix, pp. 95-96). *What If* calls the resulting bias "selection bias" (p. 272), its name for bias from conditioning on a common effect (Ch 8, §8.3). Do not infer a different *mechanism* from the different page name.

### Row 25

**Total causal effect (TCE)** vs **Direct effect**

The **TCE** is the whole effect of $`A`$ on $`Y`$ along all directed paths; a **direct** effect is what remains once mediating paths are blocked. Adjusting for a mediator does **not** "clean up" a total-effect estimate — it **changes the estimand**. A coefficient from a mutually-adjusted model is therefore **at best** a direct effect *with respect to the other covariates in that model*, and is a *controlled* or *natural* direct effect **only** if the further mediation assumptions of row 6 are also made. An unqualified "direct effect" in a source must therefore **not** be read as NDE/CDE, and `estimand: TCE` is the correct tag for a source that argues about mediator adjustment without invoking that machinery. (Hernán-Robins 2020 Ch 18 §18.2, Figure 18.4 — mediator adjustment yields the direct effect in the no-M–Y-confounding structure; NDE/CDE machinery Ch 23. Cf. Row 6, Row 17.)

### Row 26

**Instrument (the randomiser)** vs **Exposure under test (what the instrument proxies)**

Distinct nodes in an IV/MR design. The **instrument** (e.g., the genotype) only induces quasi-random variation in the exposure; the **exposure under test** (the modifiable phenotype) is the target of intervention and interpretation. The estimated effect and the contemplated intervention are on the *exposure*, never the instrument — reading an MR estimate as "the effect of carrying the allele" rather than of the exposure the allele proxies is the core confusion. (Davey Smith & Ebrahim 2003; IV formalisation Hernán-Robins 2020 Ch 16.)

### Row 27

**Index trial** vs **Target trial**

Same object (a hypothetical trial protocol), different causal question. The **index trial** matches the *original* causal question — it "may be proposed based on background knowledge or based on the design of an actual ongoing or completed trial" (Hernán et al. 2026, p. 283). The **target trial** matches the *final, emulatable* causal question, obtained by adapting the index-trial protocol to what the observational data support; TTE is the documented passage index → adaptation → target (Figure 1). NOT synonyms — conflating them erases the modified-question step the framework is about. (Hernán et al. 2026, "Where do target trials come from?", pp. 283-285.) This row keeps to that paper's sense. In benchmarking work the same term names the **actual randomized trial** with whose result an emulation is compared, for example REDUCE-AMI in Matthews et al. (2024 source page, § Background). *Tell*: ask whether the index trial enrolled anyone.

### Row 28

**Exposure effect** vs **Intervention effect**

The reference condition differs. An **exposure effect** is a counterfactual contrast with the exposure set for the whole population — the *class* of such contrasts, not only its canonical everyone-vs-no-one instance. An **intervention effect** contrasts observed (natural-course) risk against expected risk under a *shift in the exposure distribution* brought about by a well-defined intervention, quantifying disease burden *potentially averted*. Only the intervention effect is anchored to the observed distribution, so only it absorbs exposure prevalence and reports outcomes averted relative to the natural course. It too is a contrast of two risks: the distinction is the reference, not whether a risk contrast is reported. (Lesko et al. 2026, AAM pp. 6-7, citing [38,58,59].)

### Row 29

**As-treated analysis** vs **As-treated estimand**

Both name a contrast defined by treatment **received** rather than assigned, so what separates them is the **estimator, not the estimand** (row 12). The **as-treated analysis** is the classical naive comparison by treatment received, leaving the confounding that receipt induces unadjusted; it is generally invalid and effectively observational, and not on its own a valid per-protocol estimate (Mansournia et al. 2017, § Methods; *What If* Ch 22, Fine Point 22.3). The **as-treated estimand** is the target parameter itself — the effect of the treatment sequences actually taken — a legitimate causal quantity, validly estimable by g-methods: e.g. a marginal structural model fitted over all treatment sequences with inverse-probability weights for switching (the `TrialEmulation` package's `estimand_type = "As-Treated"` / `trial_sequence_AT`). Two consequences run in **opposite directions**: the invalidity verdict attaches to the unadjusted *analysis* and does NOT transfer to the estimand; and validly estimating the as-treated estimand does NOT deliver the **per-protocol** effect (sustained adherence to an assigned strategy), which is a different estimand (row 4). *Tell*: ask whether the speaker is naming a **quantity** or a **procedure**.

### Row 30

**Sequential trial emulation** vs **Clone-censor-weight**

Two designs answering the same difficulty — an individual eligible at **multiple possible times zero**, and/or with data compatible with **more than one strategy** at eligibility — differing in **what gets multiplied**. **Sequential trial emulation** multiplies the *trials*: eligibility is applied at every visit to form a sequence of trials, each with its own time origin $`t=0`$; in a per-protocol analysis, individuals are artificially censored within trial $`k`$ at the first visit where treatment departs from the trial-start assignment (an intention-to-treat contrast needs no such censoring: Fan et al. 2026 source page, § Common confusions), and the stacked person-trial data are pooled into one MSM (Keogh et al. 2023, § Methods; the approach of Hernán et al. 2008 and Gran et al. 2010). The variance must account for the repeated use of the same individual (Fu et al. 2026, § Methods), and a count of person-trials is not a count of people: Danaei et al. (2013, § Methods) pool 844,800 person-trials from 74,806 individuals. **Clone-censor-weight** multiplies the *person*: at a single time zero each individual is cloned into every strategy that is compatible with their data at that time (Hansford et al. 2026, § Background; Fu et al. 2026, § Methods), each clone is artificially censored when its observed treatment becomes incompatible with its assigned strategy, and inverse-probability-of-censoring weights restore the censored clones (Lin et al. 2026, § Methods). They are **not mutually exclusive**: when a person "has multiple possible times zero and have data compatible with assignment to multiple strategies, sequential trial emulation can be combined with cloning" (Fu et al. 2026, § Methods, decision diagram Fig 3). *Tell*: ask what the design replicates — the **trial**, or the **person**.

### Row 31

**Reduced-form effect (ITT on the instrument)** vs **IV-scaled exposure effect**

*(Mirror of Row 26, which covers only the scaled direction.)* One design, two estimands, separated by whether the **first stage is divided through**. The **reduced form** contrasts the outcome across levels of the instrument or assignment itself — $`E[Y \mid Z=1] - E[Y \mid Z=0]`$ — an ITT-type quantity whose contemplated intervention is on the *assignment* (a policy change, an encouragement, a genotype-proxied allocation). The **IV-scaled effect** divides that contrast by the first stage $`E[A \mid Z=1] - E[A \mid Z=0]`$, rescaling it into the *exposure* metric and thereby importing the conditions that license the rescaling (relevance, exclusion restriction, independence, plus monotonicity for a LATE reading or effect homogeneity for an ATE reading — Rows 3 and 26). Row 26 warns in one direction only, against reading a *scaled* estimate as the effect of the instrument; **this row is the mirror, and the likelier failure in natural-experiment work**: a paper reporting only the reduced form has estimated the effect of the *policy change*, not the effect of a unit of the exposure that policy shifted, and reading it as the latter silently supplies a first stage nobody estimated. *Tell*: ask whether a denominator was estimated at all — if not, the estimate is on the assignment scale, whatever the prose calls it. (Anchors as Row 26: Davey Smith & Ebrahim 2003; IV formalisation Hernán-Robins 2020 Ch 16. Example in this wiki: [src-zheng-2025-sugar-rationing-cardiovascular-outcomes](../../wiki/sources/src-zheng-2025-sugar-rationing-cardiovascular-outcomes.md), which contrasts adult outcomes across birth cohorts either side of the September 1953 end of UK sugar rationing and reports that assignment-level contrast without scaling it to sugar intake.)

### Row 32

**Right censoring** vs **Left truncation**

Both leave events unobserved, but they act at **opposite ends of the timeline and on different populations**, and only one of them is an analysis problem. **Right censoring** ends an individual's *observed* follow-up before the event occurs: the individual is present in the data, contributes a known event-free interval, and is handled inside the analysis — recast in *What If* as a second treatment intervened on jointly with $`A`$, with $`Y^{a,c=0}`$ estimable by inverse-probability-of-censoring weighting under a well-defined censoring intervention (Hernán-Robins 2020 Ch 8 §8.5; Ch 17 — Rows 15 and 16 carry the competing-event and informative/non-informative axes). **Left truncation** (delayed entry) removes individuals from the data *entirely*: only those who reached enrolment event-free are ever observed, the interval between the time origin and entry is immortal, and events occurring before entry are invisible rather than partially observed. It is a **selection problem of design**, not a partially-observed follow-up time, so IPCW does not reach it; the remedies are design-side — comparison groups with a similar distribution of time-at-entry, a pre-baseline enrolment window, or re-defining time zero ([src-huybrechts-2025-modern-evidence-generation-pregnancy](../../wiki/sources/src-huybrechts-2025-modern-evidence-generation-pregnancy.md) § 3.3, which also separates it from *right* truncation at § 3.6; [src-hernan-2025-structural-description-immortal-time-biases](../../wiki/sources/src-hernan-2025-structural-description-immortal-time-biases.md) notes that eligibility-assignment synchronisation "is not possible if the dataset is left-truncated"). *Tell*: is the person **in** the dataset carrying a censoring time (right censoring), or **absent from it altogether** (left truncation)? Example in this wiki: [src-zheng-2025-sugar-rationing-cardiovascular-outcomes](../../wiki/sources/src-zheng-2025-sugar-rationing-cardiovascular-outcomes.md) quotes the paper's "The study is subject to right-censoring and lacks pre-study mortality data" — for a cohort born October 1951 – March 1956 and recruited decades later in a fixed recruitment window, the second clause names left truncation, which neither Row 15 nor Row 16 covers.

### Row 33

**Individual treatment effect (ITE)** vs **Conditional average treatment effect (CATE)**

*(One axis below Row 11, which separates two **averages**; this row separates the finest average from the **individual realization** it is routinely named after.)* The **CATE** is $`\tau(x) = \mathbb{E}[Y(1) - Y(0) \mid X = x]`$, a conditional mean over everyone sharing covariate value $`x`$; the **ITE** is $`\tau_i = Y_i(1) - Y_i(0)`$, one person's own contrast. "The literature often conflates the two, but $`Y_i(1) - Y_i(0) \neq \mathbb{E}[Y(1) - Y(0) \mid X = x]`$: the CATE is a conditional mean, the ITE an individual realization" — the CATE at $`x`$ is a good **point estimate** for the ITE of an individual with $`X = x`$, but not for its **uncertainty**: the ITE "carries more uncertainty" and is "generally **much harder** to estimate (more uncertainty, prediction intervals wider than for a mean, stronger assumptions)" ([src-li-2024-sta640-ch04-1-subgroup-analysis](../../wiki/sources/src-li-2024-sta640-ch04-1-subgroup-analysis.md), STA 640 Ch 4.1 slide 10). Underneath sits the harder fact that no ITE is ever observable for anyone, one of the two potential outcomes always being counterfactual (Hernán-Robins 2020 Ch 1). *Why the row is needed*: the causal-ML literature markets CATE estimation under the label **individualized treatment effect** — Feuerriegel et al. 2024 uses that phrase in its abstract (p. 958), its Fig. 1c caption (p. 959) and its Fig. 2 step-3 box (p. 961) while its own taxonomy names the cell `Conditional average treatment effect` (Fig. 3b, p. 962), and the in-figure arrow labelled `Individual treatment effect` in Fig. 1c departs from the ATE line indexed by *age*, so the quantity drawn is a CATE ([src-feuerriegel-2024-causal-machine-learning-treatment-outcomes](../../wiki/sources/src-feuerriegel-2024-causal-machine-learning-treatment-outcomes.md)). *Tell*: ask what the estimate is conditioned on — if the answer is a covariate vector, it is an average over everyone who shares it, however "individualized" the label.

### Row 34

**SUTVA (the compound)** vs **Consistency + no-interference (the components)**

**One bundled assumption versus the two named conditions inside it**, so "we assume SUTVA" and "we assume consistency" are not the same commitment and the second is strictly the weaker. **SUTVA**, in Rubin's articulation, packs *no-interference* — individual $`i`$'s counterfactual $`Y_i^a`$ does not depend on other individuals' treatment values (Hernán-Robins 2020 Ch 1, Fine Point 1.1, p. 5) — together with *no multiple versions of treatment*, of which VanderWeele & Hernán (2013, p. 3) record that SUTVA "includes a no-multiple-versions-of-treatment assumption and this no-multiple-versions-of-treatment assumption itself includes the consistency assumption". **Hernán and Robins present the same content unbundled**: consistency is one of the three identifiability conditions, itself decomposed into (a) sufficiently well-defined interventions and (b) linkage of the counterfactuals to the observed data (Ch 3, §3.4–§3.5), while no-interference stays a separate stipulation in Ch 1. Both components hide in the same place: "both the no-interference assumption and the no-multiple-versions-of-treatment assumption are concealed by the notation $`Y_j(a)`$" (VanderWeele & Hernán 2013, p. 14). The two consequences run in **opposite directions** — a paper stating only *consistency* has said nothing about spillover between individuals, and a paper stating only *SUTVA* has not said which of the two components it thinks is at risk. *Tell*: ask whether the threat is **between** individuals (interference) or **within** one (versions of treatment); the compound cannot answer, its components can. Full expansion, including VanderWeele's (C1) treatment-variation-irrelevance / (C2) consistency-proper refinement: [consistency](../../wiki/assumptions/consistency.md).

### Row 35

**Prognostic (factual) prediction** vs **Counterfactual prediction**

**Whether the estimand contains a "what if"** — that is the whole boundary, and Dickerman & Hernán (2020) draw it exactly there: "Any estimand whose definition includes a 'what if' question is a counterfactual estimand for counterfactual prediction. Analogously, any estimand whose definition does not include a 'what if' question [...] is a factual estimand for factual prediction" (p. 615). **Prognostic (factual) prediction** maps baseline predictors to outcome risk *under whatever care the training data happened to record*; its estimand is a function of observed variables and it requires "no unverifiable assumptions". **Counterfactual prediction** targets risk under a *specified* hypothetical intervention and therefore "requires the same data, methods, and assumptions as causal inference", sequential exchangeability included (p. 616); every such estimand "can therefore be defined in terms of a (hypothetical) target trial with a single arm" (p. 615). A trap sits on each side. **Reading a prognostic model as decision support**: where treatment is allocated on a risk factor and treatment patterns differ across settings, predictor-outcome associations *reverse*, so a model well calibrated at home can fail on deployment — and a model that prompts effective action erodes the very associations it was fitted on, making such models "victims of their own success". And **counterfactual prediction is not itself causal inference**: causal inference contrasts two or more interventions, whereas counterfactual prediction may be single-arm, where "the primary goal is not to make decisions between different interventions, but simply to map the inputs to the outputs in hypothetical (counter to the fact) scenarios that differ from the observed world" (p. 615) ([src-dickerman-2020-counterfactual-prediction](../../wiki/sources/src-dickerman-2020-counterfactual-prediction.md)). Feuerriegel et al. 2024 reach the same object from the ML side as a third target class beside ATE and CATE, naming it a "risk under intervention" estimand (p. 962, their reference 26), for which this wiki's `estimand` enum currently carries no value. *Tell*: ask whether the prediction would change if the treatment policy changed — a factual prediction is silent on that question by construction.

### Row 36

**Risk ratio** vs **Rate ratio**

**Different denominators, so different quantities — not two estimates of one number.** A **risk ratio** divides two *risks* (cumulative incidences): the denominator is the people at risk at baseline, the quantity is dimensionless, and it is defined only relative to a stated period, so an 8-year risk ratio and a 15-year risk ratio on the same cohort are different parameters. A **rate ratio** divides two *incidence rates*: the denominator is accumulated **person-time**, so it conditions on survival to each moment and is not tied to a period in the same way. They **coincide only in the limit** — rare outcome over the period and an approximately constant rate — and the approximation degrades exactly where the risk is high, which is where a ratio is most often reported. **The tell**: ask what is under the line. Per-person-at-baseline is a risk; per-person-time is a rate. **Why this row exists**: a source may report one of each and compare them without reconciling the measures — [src-walker-2026-tte-observational-to-causal](../../wiki/sources/src-walker-2026-tte-observational-to-causal.md) sets an emulation **risk ratio** of 1.06 beside the PLCO **rate ratio** of 1.11 and offers no reconciliation, which is a source feature to be transcribed with both labels intact, never harmonised into one word. Compare Row 11 (*Conditional vs Marginal effect measure*), which separates two effect measures by what is **conditioned on**; this row separates them by what is **divided by**, and the two axes are independent.

### Row 37

**Faithfulness (causal-discovery assumption)** vs **Faithfulness (explanation metric)**

As an **assumption**, faithfulness says every conditional independence holding in the distribution is entailed by d-separation in the DAG — the converse of the causal Markov condition, which supplies the other direction, so no two causal paths cancel to produce an independence the graph does not imply; it is what licenses reading structure off observed independencies, and it is a claim about the world. As an **XAI metric**, faithfulness says how closely an explanation (saliency map, attention weight, surrogate model) tracks the computation the model actually performed; it is a claim about an explanation's relation to a model, carries no causal content, and can be high for a model whose causal structure is wrong. *Why this row exists*: [src-mesinovic-2026-causal-graph-neural-networks-healthcare](../../wiki/sources/src-mesinovic-2026-causal-graph-neural-networks-healthcare.md) uses both senses on **p. 1546** without marking the shift. Compare the d-separation row above, which names the assumption sense in its own terms (the converse direction of d-separation ⇒ independence); this row separates that sense from the XAI one, which is not a causal claim at all.

### Row 38

**Rung-2 interventional query** vs **Rung-3 counterfactual query**

A **rung-2** query is $`P(Y \mid do(X = x))`$ — the distribution of the outcome were the exposure *set* for the population — and is identifiable from the graph plus observational data whenever a back-door or front-door adjustment exists; no unit-level information is required. A **rung-3** query is $`P(Y_x \mid X = x', Y = y')`$ — what *this* unit's outcome would have been under an exposure it did not receive, conditioned on what actually happened to it — and requires the **full structural causal model** via abduction → action → prediction; it is **not in general** identifiable from rung-2 quantities alone — not even with unlimited interventional data — absent additional structural assumptions. The practical consequence: a method validated on rung-2 estimands does not thereby support rung-3 claims. *Why this row exists*: the tier discussion in [src-mesinovic-2026-causal-graph-neural-networks-healthcare](../../wiki/sources/src-mesinovic-2026-causal-graph-neural-networks-healthcare.md) turns on exactly that gap.

### Row 39

**Immortal time bias** vs **Prevalent-user bias**

**Two design-related biases with one root and two different misalignments.** Both are introduced by the investigators' design choices rather than by the data, and both trace to a failure to align eligibility, treatment assignment and the start of follow-up (time zero), which a randomised trial aligns by construction; the difference is *which* alignment failed, and the remedies differ accordingly ([src-hansford-2026-design-related-biases-target-trial-framework](../../wiki/sources/src-hansford-2026-design-related-biases-target-trial-framework.md), TL;DR and § Results). **Prevalent-user bias** arises when people already taking the treatment for some time before time zero are included: to be included they had to remain alive and event-free until then, so those susceptible to early adverse events are systematically excluded, a selection bias also called depletion of susceptibles (Hansford et al. 2026 source page, § Results and Figure 1). Acton et al. (2023) give the definition (their ref 32) as distortion "associated with 'the extent that time-dependent risk can result in the early attrition of those individuals most susceptible to the event and in the follow-up of low-risk individuals.'" (§4.1). Remedy: new-user (incident-user) eligibility with a look-back period, in both the target trial and its emulation. **Immortal time** is a period included in the analysis during which, because of design choices, the outcome cannot occur; it arises when information measured *after* time zero is used either to define eligibility (a selection bias) or to classify individuals into treatment strategies that cannot be distinguished at time zero (a misclassification of treatment assignment) (Hansford et al. 2026 source page, § Results). Hernán et al. (2025) treat the name itself as a misnomer: the immortal time is a consequence of one of those two mechanisms, not the source of the bias ([src-hernan-2025-structural-description-immortal-time-biases](../../wiki/sources/src-hernan-2025-structural-description-immortal-time-biases.md), TL;DR). Remedy: define every eligibility criterion at time zero (Hernán et al. 2025 source page, § Methods); where strategies cannot be distinguished at baseline, clone-censor-weight, the plug-in g-formula, or redefining the strategies so that they can, which changes the causal question and is the remedy under which both papers place sequential trial emulation (Hansford et al. 2026 source page, § Results and § Limitations; Hernán et al. 2025 source page, § Methods). **The two can be one selection handled two ways.** When eligibility is applied after assignment, keeping time zero at assignment leaves immortal time in the analysis, while moving time zero to the eligibility point removes the immortal time but leaves a selection bias with differential depletion of susceptibles, which Hernán et al. note is sometimes called "prevalent user bias" (Hernán et al. 2025 source page, § Results). Restarting follow-up at the eligibility point therefore does not remove the bias; defining eligibility at time zero does. **The direction of the bias is not a tell.** Only one variant of immortal time is given a fixed sign in these sources: Acton et al. state that "the misclassification of unexposed immortal time (during which there could not have been outcome occurrence or death) as exposed time will always favor the drug exposure, yielding a spurious underestimation of its association with the outcome." (§4.2), whereas the eligibility variant biases the estimate when follow-up response differs by intervention and shares common causes with the outcome, with no stated sign (Hansford et al. 2026 source page, § Results). Prevalent-user bias makes the arm that carries the prevalent users look lower-risk, because its susceptible members have already left: that arm was the hormone-therapy users, whose *reduced* coronary heart disease risk conflicted with the later trial's *increased* one (Hansford et al. 2026 source page, § Results), and in Acton et al.'s newer-versus-older drug comparison it is the older drug, which produces "a spurious overestimation of the comparative risk of adverse outcomes with the newer versus the older drug" (§4.1; [src-acton-2023-core-concepts-pharmacoepidemiology-biases](../../wiki/sources/src-acton-2023-core-concepts-pharmacoepidemiology-biases.md)). Its sign relative to the drug under study therefore depends on which arm holds the prevalent users, and Hansford et al. note that predicting the direction of these design-related biases is challenging (Hansford et al. 2026 source page, § Limitations). **The two co-occur**: the earlier statins-and-cancer analyses that Dickerman et al. reframed as sequential trials were flawed by both (Hansford et al. 2026 source page, § Results). Compare the *Confounding vs Selection bias* row: both biases here are design-related and are removed by aligning time zero, which confounding adjustment cannot do. *Tell*: ask what happened before time zero and what information is used after it. Anyone already on treatment at time zero means prevalent users; eligibility or strategy assignment that uses information from after time zero means immortal time.

### Row 40

**Time-varying confounding** vs **Treatment-confounder feedback**

**Feedback is an extra structure on top of time-varying confounding, not a synonym for it.** A **time-varying confounder** $`L_k`$ is a covariate whose history, together with treatment history, is needed at each time $`k`$ to block backdoor paths from $`A_k`$ to $`Y`$ (Hernán-Robins 2020 Ch 19 §19.6, pp. 265–266). **Treatment-confounder feedback** is the additional structure in which that confounder is itself affected by prior treatment ($`A_{k-1} \to L_k \to A_k`$) (Ch 20 §20.1, p. 267), or shares an unmeasured cause $`W`$ with prior treatment ($`A_{k-1} \leftarrow W \to L_k`$; Figure 20.4, p. 268; §20.1, p. 269; §20.3, p. 272). Time-varying confounding can exist without feedback: in Figure 20.2 the arrows from $`A_{k-1}`$ to later $`L_k`$ and $`U_k`$ are deleted, and $`L_k`$ is still a time-varying confounder (p. 267). Under feedback, stratifying on or regressing on $`L_1`$ conditions on the collider $`L_1`$ and opens the noncausal path $`A_0 \to L_1 \leftarrow U_1 \to Y`$ (in the shared-cause form, $`A_0 \leftarrow W_0 \to L_1 \leftarrow U_1 \to Y`$), so traditional adjustment is generally biased even when every confounder is measured (Ch 20 §20.3–§20.4, pp. 271–274); the book presents g-methods as the appropriate adjustment for time-varying confounders (Ch 19, pp. 265–266). *Tell*: ask whether earlier treatment changes the later confounder, or shares an unmeasured cause with it (arrows from $`W`$ into both); the observed data cannot distinguish these two forms of feedback (p. 272). A paper that says only "time-varying confounders" has not asserted feedback.

### Row 41

**Static intervention** vs **Threshold intervention (depends on the natural value of treatment)**

**Stating one number does not make an intervention static: the question is whether the assigned level depends on what each person would otherwise have done.** A **static** intervention assigns treatment without reference to covariate history or to the natural value of treatment (deterministic or random), e.g. "set exercise to 30 min every day" (Young, Hernán & Robins 2014, Section 2). A **threshold** intervention assigns treatment from each person's **natural value of treatment**, the value treatment would take at time $`k`$ were the intervention discontinued right before $`k`$: a value short of the threshold is set to the threshold, and otherwise there is no intervention; in Lajous et al.'s words, fish intake "is not changed in those who meet or exceed the threshold" (p. 384). Young et al. 2014 (Section 4, eq. [5]) write the Taubman et al. (2009) exercise intervention in this form; under the identifying condition of Richardson & Robins (2013) its risk is identified by the extended g-formula, which Young et al. show equals the ordinary g-formula of a particular random dynamic regime that does not depend on the natural value. The two answer different questions, and how many people a threshold intervention changes depends on the natural exposure distribution (Lajous et al. 2013, Table 4, p. 389: at least 1 fish serving/week changed 57% of the men and 75% of the women). *Tell*: if the rule says "raise to", "at least" or "at most", ask whether people already past the threshold are left alone.

### Row 42

**Static strategy (including sustained static strategies such as "always treat" / "never treat")** vs **Dynamic strategy**

**"Sustained" is a time axis; static vs dynamic is a covariate-dependence axis, so a sustained strategy can be either.** A **static** strategy fixes the treatment course whatever happens to the individual ("do this, no matter what happens"); a **dynamic** strategy makes treatment depend on how the individual's covariates evolve ("do this, if X happens then do this other thing") (Hernán & Robins 2020, *What If* Ch 22, p. 311). Keogh et al. (2023) contrast two sustained static strategies, never starting DNase and starting it and continuing throughout ([src-keogh-2023-sequential-trials-and-msm](../../wiki/sources/src-keogh-2023-sequential-trials-and-msm.md), § Methods). For per-protocol effects *What If* Ch 22 says the comparison "generally involves" dynamic strategies, because "[s]ensible trial protocols will not mandate that treatment be continued no matter what happens to the individual": its strategy $`g_1`$, continuous treatment, mandates discontinuation when a contraindication or toxicity arises (p. 311). Stopping that the protocol mandates is therefore adherence, not deviation; censoring those individuals as if discontinuation were by definition a deviation from protocol is the "common mistake" behind the analysis also known as on-treatment analysis, and individuals who stop because of toxicity or a contraindication "are not deviating from protocol and therefore should not be censored" (p. 320). Row 41 is a different question: whether the assigned level depends on the natural value of treatment. *Tell*: ask whether the rule says "no matter what happens".

### Row 43

**Artificial censoring (at deviation from a strategy)** vs **Censoring by loss to follow-up or administrative end of follow-up**

**Who ends the follow-up: the analysis, or the data.** **Artificial censoring** is created by the design: in a per-protocol analysis a person-trial or a clone is censored where its observed treatment departs from the assigned strategy ([src-keogh-2023-sequential-trials-and-msm](../../wiki/sources/src-keogh-2023-sequential-trials-and-msm.md), § Methods; [src-lin-2026-clone-censor-weight-hpv-vaccination](../../wiki/sources/src-lin-2026-clone-censor-weight-hpv-vaccination.md), § Background). **Loss to follow-up** and the **administrative end** of follow-up stop the observation itself. Maringe et al. (2020) stress that the censoring of clones "is not the same as censoring due to loss to follow-up or administrative censoring. It is instead a consequence of the methodology used" ([src-maringe-2020-trial-emulation-immortal-time-bias](../../wiki/sources/src-maringe-2020-trial-emulation-immortal-time-bias.md), § Quotes, p. 1726). Each kind needs its own assumption and, if informative, its own adjustment: Keogh et al. (2023) use two weights and multiply them, while Lin et al. (2026) weight the artificial censoring and assume that administrative censoring is noninformative (source pages, § Methods). **The name of the weight does not say which censoring it handles**: Keogh et al. keep "IPCW" for loss to follow-up and call the other weight IPACW, whereas Fourati et al. (2026) use "IPCW" for censoring when an untreated person starts treatment ([src-fourati-2026-practical-guide-tte-cardiovascular](../../wiki/sources/src-fourati-2026-practical-guide-tte-cardiovascular.md), § Methods), and Row 30 uses it for clones. Row 16 is a different question: censoring of either kind can be informative or not. This row does not cover the device that *What If* Ch 17 also calls artificial censoring (Technical Point 17.3, g-estimation of a survival model). *Tell*: ask whether observation stopped, or whether the analysis stopped counting.

### Row 44

**Intention-to-treat effect (effect of assignment)** vs **Observational analogue of the ITT effect (effect of initiation or prescription)**

**What the contrast is indexed by: an assignment, or what the data record at baseline.** The **ITT effect** contrasts outcomes under assignment to each strategy and "can therefore be referred to as the effect of assignment" ([src-hernan-2025-target-trial-framework-why-when](../../wiki/sources/src-hernan-2025-target-trial-framework-why-when.md), § Methods). In observational data the assignment is usually unknown: *What If* Ch 22 says that emulating an ITT effect "is rarely possible" and that in its example the closest analog is a comparison of **initiators**, a contrast indexed by the treatment started at baseline and not by assignment ([src-hernan-2020-what-if-ch22-target-trial-emulation](../../wiki/sources/src-hernan-2020-what-if-ch22-target-trial-emulation.md), § Methods, pp. 313-314). A comparison of initiators parallels the ITT analysis of a target trial in which assignment and initiation always occur together at baseline ([src-hernan-2016-using-big-data-to-emulate-a-target-trial](../../wiki/sources/src-hernan-2016-using-big-data-to-emulate-a-target-trial.md), § Methods, p. 761); a margin note in *What If* equates it with a *modified* ITT analysis (p. 314), not with the full one. **Sources differ, and the difference is to be reported, not harmonised**: most write observational analog or analogue, for example DiTosto et al. (2026; [src-ditosto-2026-antihypertensive-gestational-hypertension-botswana](../../wiki/sources/src-ditosto-2026-antihypertensive-gestational-hypertension-botswana.md), § Methods), whereas Matthews et al. (2024) give the emulated effect of prescription versus no prescription the plain name ([src-matthews-2024-benchmarking-swedeheart-reduce-ami](../../wiki/sources/src-matthews-2024-benchmarking-swedeheart-reduce-ami.md), § Results); and *What If* and Hernán & Robins (2016) say only that a comparison based on prescription would be somewhat more analogous to the ITT analysis than one based on dispensing. Row 4 is a different question: assignment or adherence. *Tell*: ask what the data record at time zero, an assignment or a start.

### Row 45

**Per-protocol effect** vs **Effect of the treatment strategy itself**

**One intervention or two.** In a randomized trial, Dahabreh et al. (2026) define the **per-protocol effect** as a contrast under *joint* intervention on assignment and treatment, $`E[Y^{z=1,a=1} - Y^{z=0,a=0}]`$, so that it "encompasses the effect of the treatment strategy and any effect of assignment that does not operate through the received treatment" (§ Quotes, Abstract, p. 1). The **effect of the treatment strategy** intervenes on treatment only, $`E[Y^{a=1} - Y^{a=0}]`$, and leaves assignment at its natural value (§ Identification, p. 3). The per-protocol effect "is guaranteed to equal the effect of treatment when assignment affects the outcome only through treatment" (§ Quotes, p. 8), which is the exclusion restriction of Row 3 applied to assignment. Without that guarantee the two are "generally distinct (even though their numerical values may coincide in a particular population)" (p. 7), and the per-protocol effect of the same strategies "may vary between trials with different assignment processes", for example blinded and nonblinded ones (p. 1) ([src-dahabreh-2026-role-of-assignment-in-randomized-trials](../../wiki/sources/src-dahabreh-2026-role-of-assignment-in-randomized-trials.md)). So *the effect of the treatment itself* is not a gloss of *per-protocol effect* unless that condition is stated. *Tell*: ask whether being assigned could change the outcome by any route other than the treatment received.

### Row 46

**Design-related bias** vs **Data-related bias**

**What the investigators decided, or what the data lack.** **Design-related biases** "occur because of decisions made by researchers during analyses of observational data" ([src-hansford-2026-design-related-biases-target-trial-framework](../../wiki/sources/src-hansford-2026-design-related-biases-target-trial-framework.md), § Quotes): eligibility, treatment assignment and the start of follow-up are misaligned, which gives prevalent-user bias and immortal time (Row 39). **Data-related biases**, such as confounding and measurement error, come from limitations of the data. Applied correctly, the target trial framework avoids the first kind; it does not remove the second (same page, § Identification; [src-hernan-2025-target-trial-framework-why-when](../../wiki/sources/src-hernan-2025-target-trial-framework-why-when.md), § Results; [src-fu-2026-time-zero-alignment-target-trial](../../wiki/sources/src-fu-2026-time-zero-alignment-target-trial.md), § Limitations), so having emulated a target trial is no answer to unmeasured confounding. Hernán et al. (2025) and Fu et al. (2026) write "design biases"; Hernán et al. write "data biases" for the other kind. **This is not the line that Row 7 draws.** Selection bias stands on both sides: Hansford et al. count prevalent-user bias and the eligibility variant of immortal time as design-related selection biases (§ Common confusions), while Hernán et al. name insufficient information to adjust for "selection bias from losses to follow-up" among the data limitations (§ Results). *Tell*: ask whether aligning eligibility, assignment and time zero in the same dataset would remove the bias.

### Row 47

**Risk of the outcome among live births (conditional)** vs **Risk of a live birth with the outcome (joint)**

**The same cases over different denominators, and different causal questions.** The **conditional** risk divides by live births, the **joint** risk by all pregnancies at baseline: it is the probability of live birth multiplied by the risk among live births ([src-chiu-2024-metformin-first-trimester-nonlive-birth](../../wiki/sources/src-chiu-2024-metformin-first-trimester-nonlive-birth.md), § Methods; [src-brown-2026-glp1ra-continuation-first-trimester](../../wiki/sources/src-brown-2026-glp1ra-continuation-first-trimester.md), § Common confusions). Under insulin monotherapy Chiu et al. (2024) estimate a risk of major malformations of 11.8% among live births and a risk of live birth with a major malformation of 8.0% (§ Results, strict-eligibility trial). Live birth is a **post-baseline** event that treatment may affect, so a contrast of conditional risks compares survivors: Huybrechts et al. (2025) say that it "estimates the direct effect in the stratum of survivors (known as the controlled direct effect)" (§ Quotes, p. 902), and that this is valid only if no uncontrolled common cause of the early loss and the malformation exists or treatment is not associated with losses ([src-huybrechts-2025-modern-evidence-generation-pregnancy](../../wiki/sources/src-huybrechts-2025-modern-evidence-generation-pregnancy.md), § Results, 3.6, under the heading "right truncation"). In the extreme case, terathanasia, a harmful intervention can look protective among live births ([src-hernandez-diaz-2022-emulating-target-trial-pregnancy](../../wiki/sources/src-hernandez-diaz-2022-emulating-target-trial-pregnancy.md), § Methods). The joint risk does not condition on survival, but losses caused by treatment lower it when the risk among live births stays the same, so neither replaces the other: Hernández-Díaz et al. (2022) propose reporting the risk of livebirth together with the joint and the conditional probabilities (§ Methods). *Tell*: ask for the denominator, live births or pregnancies at baseline.

### Row 48

**Consistency (identifying assumption)** vs **Consistency (property of an estimator)**

**One word for two unrelated things.** As an **identifying assumption**, consistency links the observed outcome to the counterfactual one, $`Y = Y^A`$ ([src-hernan-2020-what-if-ch1-a-definition-of-causal-effect](../../wiki/sources/src-hernan-2020-what-if-ch1-a-definition-of-causal-effect.md), § Identification, p. 4; Row 34 gives its place within SUTVA). As a **property of an estimator**, it says that "the estimates get (arbitrarily) closer to the parameter as the sample size increases" ([src-hernan-2020-what-if-ch10-random-variability](../../wiki/sources/src-hernan-2020-what-if-ch10-random-variability.md), § Methods). *What If* warns of the clash: "the term 'consistency' when applied to estimators has a different meaning from that which it has when applied to counterfactual outcomes" (Ch 1 source page, § Quotes, p. 9). Neither gives the other: a consistent estimator may converge to a quantity that has no causal meaning, and the assumption says nothing about how an estimator behaves. Row 13 uses both senses, the first in its list of identifying conditions and the second among its statistical tools; Row 12 uses the second. *Tell*: ask whether the word describes an outcome or an estimator.

### Row 49

**Cloning for assignment (clone-censor-weight)** vs **Copying for prediction (empirical standardization)**

**When the copies are made, and what for.** In **clone-censor-weight** the copies are made at time zero, before the outcome analysis: each is assigned to a strategy compatible with the person's data, followed, and censored when it deviates, with weights for that censoring (Hansford et al. 2026 source page, § Background and § Results). In **empirical standardization** the copies are made after a model has been fitted: treatment is set to each strategy in turn, risks are predicted for every copy, and the predictions are averaged (Keogh et al. 2023 source page, § Methods; Limozin et al. 2025 source page, § Methods). The second step is "sometimes called 'cloning'" (Keogh et al. 2023, p. 2200), but nobody is followed or censored in it, and it does not deal with strategies that cannot be told apart at time zero. *Tell*: are the copies followed and censored, or only used to predict?

### Row 50

**Confounding by indication** vs **Channelling (channeling) bias**

**Why treated at all, or why with this treatment and not another for a similar indication.** In **confounding by indication** the reason for giving a treatment, or a factor that goes with that reason, also bears on the outcome ([src-acton-2023-core-concepts-pharmacoepidemiology-biases](../../wiki/sources/src-acton-2023-core-concepts-pharmacoepidemiology-biases.md), § Results; *What If* Ch 7 source page, § Methods). In **channelling**, as Acton et al. define it, two or more treatments have similar indications, and patients who differ in risk or prognosis are steered to one rather than the other, for example to a new drug rather than an established one (same Acton page); the Catalogue of Bias describes the steering by prognosis without that condition (group 1 source page, § Results). Usage overlaps: Acton et al. report that the first term is often used as a synonym for the second, or divided into kinds of which it is one, and *What If* names the two together, with the remark that channelling is often reserved for the bias created by patient risk factors that encourage doctors to use a certain drug within a class. By structure both are confounding if the steering factor is a cause of the outcome or shares a cause with it; the Catalogue's "form of Selection bias" for channelling is not this wiki's sense (row 7). *Tell*: were treatments with similar indications prescribed differently to patients who differed in risk or prognosis? Then it is channelling as Acton et al. define it, also where the strength of the indication differs between the groups.

### Row 51

**Confounding (common cause)** vs **Chance imbalance between randomised arms ("chance confounding")**

**A systematic error, or a random one.** **Confounding** in this wiki is bias due to common causes of treatment and outcome; it does not vanish as the sample grows, and random assignment removes it by design ([confounding](../../wiki/concepts/confounding.md), § TL;DR). A **chance imbalance** is a difference in prognostic factors between arms that arises although the randomisation was perfect. It is expected to become smaller as the sample grows, confidence intervals allow for it, and adjustment for the measured factors that are imbalanced mitigates its effect on the estimate ([src-mansournia-2017-biases-randomized-trials](../../wiki/sources/src-mansournia-2017-biases-randomized-trials.md), § Identification; *What If* Ch 10 source page, § Common confusions). Mansournia et al. note that the second is sometimes called "allocation bias" or "accidental bias". *Tell*: would the difference between the arms be expected to disappear as the number of randomised units grows without limit? If yes, it is chance; if no, the error is systematic (for example confounding, or selection as in row 52).

### Row 52

**Selection bias (conditioning on a common effect)** vs **"Selection bias" of trialists (systematic baseline differences between the groups compared)**

**One term, two vocabularies.** In this wiki **selection bias** is bias due to conditioning on a common effect of treatment, or a cause of it, and outcome, or a cause of it ([selection-bias](../../wiki/concepts/selection-bias.md)). In the Cochrane Risk of Bias Tool that Mansournia et al. (2017) describe, the term means the result of "systematic differences between baseline characteristics of the groups that are compared"; in structural terms that is confounding when knowledge of the treatment influences assignment, and selection bias when it influences recruitment ([src-mansournia-2017-biases-randomized-trials](../../wiki/sources/src-mansournia-2017-biases-randomized-trials.md), § Results). Differential loss to follow-up, which is selection bias here, is attrition bias there. Row 7 is a different question: it separates two structures, not two uses of one word. *Tell*: does the text define the term by how the groups differ at baseline, or by what the analysis conditions on?

### Row 53

**g-formula (also called g-computation)** vs **g-estimation**

**Similar names, different methods.** **g-formula** and **g-computation** are synonyms; *What If* uses only the first, as the second is often confused with g-estimation (Hernán & Robins Ch 13, p. 181). Its parametric version models the outcome and standardizes over the confounders. **g-estimation** estimates the parameters of a structural nested model, which describes the treatment effect within levels of the confounders: it looks for the parameter value at which the outcome, with the modelled effect taken away, is no longer associated with treatment, given the confounders; in a mean model only its mean has to agree (Ch 14, §14.2-§14.5 and Technical Point 14.2, pp. 188-198). Without censoring and without time-varying confounders, the first needs a correct model for the outcome and none for the confounders (Ch 13, pp. 181-182); the second needs one for the effect and, in its basic form, one for the treatment (Ch 14, pp. 194-198). As described here, both assume exchangeability given the measured confounders. *Tell*: is the outcome predicted and averaged over the confounders, or is a parameter of a structural nested model sought?

### Row 54

**Structural nonpositivity** vs **Random nonpositivity**

**Impossible, or absent by chance.** **Structural**: people with certain values of the confounders cannot receive one of the treatment levels. A larger sample does not help (Petersen et al. 2010 source page, § Background), and IP weighting or standardization cannot give the average effect in the whole population (Hernán & Robins Ch 12, Fine Point 12.2, p. 169). One can change the question, to the strata in which positivity holds (same place) or to treatment rules that the data support (Petersen, § Results), or add an assumption: an outcome model that extrapolates, which brings bias if it is wrong where there are no data (Ch 13, Fine Point 13.1, p. 176; p. 182, margin). **Random**: every level is possible in every stratum, but in a finite sample some strata happen to contain nobody at one level. A parametric model can smooth over these empty cells with data from other strata; for IP weights this assumes that the nonpositivity is random (Fine Point 12.2). An empty cell in the data does not say which kind it is; subject-matter knowledge has to. *Tell*: would the cell still be empty if the sample were unlimited?

### Row 55

**Hazard ratio** vs **Contrast of risks (risk ratio, risk difference)**

**Different denominators.** The **risk** by a given time is a proportion of everybody present at baseline. The **hazard** at a given time, in discrete time, is the proportion who have the event then among those still event-free, so a hazard ratio compares survivors (Hernán & Robins Ch 17, p. 229). Two consequences (Fine Point 17.2, p. 231): hazard ratios generally change over time, and the single one that a Cox model reports is a weighted average of them; and once treatment has affected who is still event-free, the survivors of the two groups generally differ in other causes of the event, a selection bias that random assignment does not prevent. It is absent if treatment has no effect on the event at any time. A risk ratio is free of this bias under randomization (Ch 8, Technical Point 8.1). *Tell*: at a later time, does the denominator hold everybody who started, or only those who are left?

### Row 56

**Targeted minimum loss-based estimation (TMLE)** vs **Augmented IP weighting (AIPW)**

**Two doubly robust estimators, not two names for one.** Both combine a model for the treatment with one for the outcome, and under the usual identifiability assumptions both are consistent if either model is correct. **AIPW** averages, for each treatment level, the predictions of the outcome model and adds a correction term, the IP weighted residuals of the people who had that level (Hernán & Robins Ch 13, Technical Point 13.2, p. 184). **TMLE**, in the form the book shows, puts a covariate made from the treatment model into the outcome model and averages the predictions; fitted so, the correction term for the effect is zero in every sample. The doubly robust plug-in estimator of Bang and Robins is one (Fine Point 13.2, p. 182; Technical Point 13.3, p. 185). "Doubly robust" names the class, not one member. Machine learning for the two models is possible with both (p. 184). *Tell*: is a correction term added to an average, or is the outcome model refitted so that this term is zero?

### Row 57

**Ascertainment bias (who is in the sample)** vs **Ascertainment bias (how the outcome is determined)**

**One term, two senses, taken from different papers.** Griffith et al. (2020) give **ascertainment bias** as another name for collider bias: being in the sample depends on the risk factor and the outcome, or on their causes ([src-griffith-2020-collider-bias-covid](../../wiki/sources/src-griffith-2020-collider-bias-covid.md), § Background). Row 24 uses the word so. Mansournia et al. (2017) give it as another name for detection bias: the outcome is assessed differently because the treatment or the assignment is known, a measurement bias that masking the assessors can avoid ([src-mansournia-2017-biases-randomized-trials](../../wiki/sources/src-mansournia-2017-biases-randomized-trials.md)). The Catalogue of Bias defines the term by who is included, but also uses it for outcomes recorded differently (group 5 source page, § Limitations). The line between the two senses is this wiki's own; one study can have both. *Tell*: does the bias come from who is in the analysis, or from how the outcome was determined?
