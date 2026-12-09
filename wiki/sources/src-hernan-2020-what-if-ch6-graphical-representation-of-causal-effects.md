---
title: "What If — Chapter 6: Graphical representation of causal effects"
type: source
tags: [textbook, hernan-robins, what-if, ch6, causal-diagrams, DAG, d-separation, faithfulness, collider, common-cause, NPSEM, FFRCISTG, causal-markov-assumption, confounding, selection-bias, effect-modification, ATE]
created: 2026-05-13
last_updated: 2026-06-21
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
chapter_pages: "75-90"
chapter_pdf_pages: "84-99"
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [web page](https://miguelhernan.org/whatifbook)

# What If — Chapter 6: Graphical representation of causal effects

## TL;DR

Chapter 6 introduces **causal directed acyclic graphs (DAGs)** as a graphical language for encoding qualitative expert knowledge about a problem's causal structure and reading off the conditional-independence implications of that structure. A causal DAG is a DAG in which (i) missing arrows mean **no direct causal effect** between the linked variables (relative to the variables on the graph), (ii) **all common causes** of any pair of variables on the graph are themselves on the graph, and (iii) **every variable is a cause of its descendants** (Technical Point 6.1). Under the **causal Markov assumption** — a variable is independent of its non-descendants given its parents — every causal DAG factors as $`f(v) = \prod_j f(v_j \mid pa_j)`$ and Pearl's (1988) theorem gives the central correspondence: **d-separation $`\Rightarrow`$ statistical independence**; the converse (statistical independence $`\Rightarrow`$ d-separation) is the separate **faithfulness** assumption (Fine Point 6.2). The chapter develops d-separation heuristically (§6.2 marginal, §6.3 conditional) via three structural reasons two variables become associated — (1) one causes the other, (2) shared common causes (confounding), (3) conditioning on a common effect or its descendant (selection bias / collider conditioning) — then formalises the rules in Fine Point 6.1 (d-separation rules 1–4, per Hernán-Robins's attribution to Pearl 1995). §6.4 discusses how DAGs relate to positivity and consistency: positivity is **implicit** unless a deterministic arrow is bolded, and consistency requires **well-defined interventions** on treatment nodes (Fine Point 6.4 — the dose-finding-trial argument shows that under faithfulness one can obtain empirical evidence for well-defined counterfactuals on states like blood pressure). §6.5 gives a **structural classification of bias**: lack of exchangeability arises from (1) common causes — confounding (Chapter 7) — or (2) conditioning on common effects — selection bias under the null (Chapter 8); a third source is measurement error (Chapter 9). §6.6 returns to **effect modification** in graph form: an effect modifier with an arrow into $`Y`$ but no arrow into $`A`$ (Figure 6.12); the graphical formalism does **not** distinguish among qualitative, quantitative, or null-in-one-stratum modification, and the distinction between **causal** and **surrogate** effect modifiers (§4.2) reappears as graph structures with shared causes, common effects, or direct edges between modifiers (Figures 6.14–6.16). The chapter is paradigm-spanning: the DAG apparatus descends from Pearl's tradition (per Hernán-Robins's attribution: Pearl 1988, 1995, 2009), while the underlying counterfactual model is the **NPSEM** (introduced by Robins 1986 under the FCISTG name; Hernán-Robins Technical Point 6.2) or its variant the **FFRCISTG** (Robins 1986) — which assumes joint independence of one-step-ahead counterfactuals (a weaker assumption than Pearl's NPSEM-IE, which additionally assumes all errors $`\epsilon_m`$ are mutually independent); per the textbook's stated convention, "a causal DAG represents an FFRCISTG as detailed as the data" unless specified otherwise (per Hernán-Robins's attribution to Robins 1986 and Robins-Richardson 2010). The **Single World Intervention Graph (SWIG)** of Richardson and Robins (2013) — which adds counterfactual variables explicitly to the graph — is forward-referenced to Chapter 7.

## Background

Chapter 6 opens **Part I, second half** of *What If* (Hernán-Robins 2020), pivoting from the chapter-1–5 single-treatment counterfactual machinery to graph-theoretic representation. Chapters 1–5 deliberately used "oversimplified scenarios" (the look-up pedestrian study, an idealised heart-transplant study) where the causal network could be left implicit; Chapter 6 makes the network explicit because subsequent chapters (Chapter 7 confounding, Chapter 8 selection bias, Chapter 9 measurement bias, Chapter 10 random variability) need the graph apparatus to discuss bias structurally. The chapter intro frames the move as a corollary of the methodological principle "**draw your assumptions before your conclusions**".

The graph approach has two intellectual roots that Chapter 6 weaves together. The **DAG / d-separation tradition** is attributed by Hernán-Robins to computer science and artificial intelligence — Pearl (1988, 1995, 2009) and Spirtes, Glymour, and Scheines (2000) for full treatments. The **structural-equation / counterfactual tradition** that underlies the graphs comes from Robins (1986), who introduced the underlying NPSEM under the name finest causally interpreted structural tree graph (FCISTG) "as detailed as the data" (Hernán-Robins Technical Point 6.2) — and, under independence assumptions, Pearl's (2000) NPSEM with independent errors (NPSEM-IE) (per Hernán-Robins's attribution to Pearl 2000 in Technical Point 6.3). The relationship is that NPSEM-IE $`\subseteq`$ FFRCISTG but not vice versa: NPSEM-IE makes many more independence assumptions than FFRCISTG (Robins and Richardson 2010, per Hernán-Robins's attribution).

**Paradigm note (low confidence — see frontmatter)**: Chapter 6 is tagged `paradigm: hybrid` consistent with the pattern set by ch2 / ch3 / ch4 / ch5 / ch11. The DAG and d-separation machinery descend from Pearl's tradition (Pearl 1988, 1995, 2009; per Hernán-Robins's attribution); the NPSEM / FFRCISTG / SWIG counterfactual scaffolding under the graphs descends from Robins-school work (Robins 1986; Robins and Richardson 2010; Richardson and Robins 2013; per Hernán-Robins's attribution). The textbook is explicit about both lineages in this chapter and describes the two approaches as "intimately linked" (the underlying counterfactual model — Technical Points 6.2 and 6.3 — provides the mathematical justification for the heuristic graphical methods); the chapter also notes that "many people find the graphical approach to causal inference easier to use and more intuitive than the counterfactual approach" (§6.1 body text). Hernán-Robins's stated convention "a causal DAG represents an FFRCISTG as detailed as the data" (Technical Point 6.3) operationalises the hybrid stance. The five-question mantra (CLAUDE.md §Workflow) caps `confidence_in_my_understanding` at `low` because (i) the chapter is paradigm-spanning by design — DAG language is conventionally Pearl-school but the underlying counterfactual model in this textbook is Robins-school, (ii) the `hybrid` tag remains a vault-wide convention judgment call (deferred to Phase 1 per ch3 Gate #2 / ch11 Gate #3 / ch4 / ch5 deferral pattern), and (iii) `chapter-manifest.yaml` does not pre-classify paradigm for chapter 6 specifically.

**Estimand note (low confidence)**: Chapter 6 does not estimate a particular effect — it develops the graphical apparatus that subsequent chapters use to identify the **average causal effect** $`\Pr[Y^{a=1}=1] - \Pr[Y^{a=0}=1]`$. The d-separation rules and the bias taxonomy (§6.5) are deployed to argue when the associational and causal contrasts coincide. The page is tagged `estimand: ATE` because the chapter's discussion of identification (positivity, consistency, exchangeability via graph structure) is fundamentally about ATE identification; conditional contrasts within strata of $`L`$ map onto CATE-by-$`L`$. Hedging via `confidence_in_my_understanding: low` is consistent with the Gate-deferral pattern.

## Methods

Chapter 6 is methodological pedagogy on **causal-DAG-based representation and inference**. The substance is the graph apparatus (DAG structure + d-separation rules + faithfulness + the well-defined-intervention constraint on treatment nodes + the structural-bias taxonomy), not original empirics.

**§6.1 Causal diagrams** (introducing DAGs and the causal Markov assumption):
- **Graph structure**: a DAG comprises **nodes** (random variables $`V = (V_1, \ldots, V_M)`$) and **directed edges** (arrows) with **no directed cycles**. The convention adopted is that **time flows left to right**, so $`L`$ precedes $`A`$ which precedes $`Y`$ in Figure 6.1.
- **Arrow semantics**: an arrow from $`V`$ to $`W`$ means there is a **direct causal effect** of $`V`$ on $`W`$ (not mediated through any other variable on the graph) for **at least one individual**. The absence of an arrow means $`V`$ has **no direct effect** on $`W`$ for **any individual**. A standard DAG does **not** distinguish harmful from protective effects; if a variable has multiple parents, the diagram does not encode how the parents interact.
- **Causal DAG definition** (Technical Point 6.1, three conditions): (1) missing arrows mean no direct causal effect of the parent on the child **relative to other variables on the graph**; (2) **all common causes**, even unmeasured, of any pair of variables on the graph are themselves on the graph; (3) any variable is a cause of its descendants.
- **Markov factorisation**: a distribution $`f(v)`$ is **Markov with respect to** $`G`$ iff for each $`V_j`$, $`V_j`$ is independent of its non-descendants conditional on its parents — equivalently, $`f(v) = \prod_{j=1}^M f(v_j \mid pa_j)`$.
- **Causal Markov assumption**: in a causal DAG, conditional on its direct causes (parents), a variable is independent of any variable for which it is not a cause; this is the link between the causal structure $`G`$ and the joint distribution of $`V`$. Without this assumption, "Causal DAGs are of no practical use" (Technical Point 6.1).
- **Underlying counterfactual model** (Technical Point 6.2): in this textbook, a causal DAG $`G`$ represents an underlying **nonparametric structural equation model (NPSEM)** over ordered $`V = (V_1, \ldots, V_M)`$: there exist unobserved error terms $`\epsilon_m`$ and deterministic functions $`f_m(pa_m, \epsilon_m)`$ such that $`V_1 = f_1(\epsilon_1)`$ and the one-step-ahead counterfactual $`V_m^{\overline{v}_{m-1}} = f_m(pa_m, \epsilon_m)`$. An NPSEM implies any $`V_j`$ can be intervened on. Counterfactuals $`V_m^r`$ for any $`R \subset V`$ are obtained recursively from $`V_1`$ and the one-step-ahead $`V_j^{\overline{v}_{j-1}}`$ ($`M \geq j > 1`$). Robins (1986) introduced this construction as the FCISTG "as detailed as the data" (per Hernán-Robins's attribution); Pearl (2009) showed how to represent it with a DAG (per Hernán-Robins's attribution).
- **Independence variants** (Technical Point 6.3): an FCISTG does **not** automatically satisfy the causal Markov assumption — additional independence assumptions are required. Pearl (2000) usually assumed all error terms $`\epsilon_m`$ are mutually independent (NPSEM-IE; per Hernán-Robins's attribution); Robins (1986) assumed only that the one-step-ahead counterfactuals for $`m = 1, \ldots, M`$ are jointly independent given $`\overline{v}_M`$, calling this the **finest fully randomised causally interpreted structured tree graph (FFRCISTG)** model as detailed as the data (per Hernán-Robins's attribution). Robins and Richardson (2010) showed that this FFRCISTG assumption is equivalent (for a positive distribution) to a more precise sequential formulation, in which for each $`m`$ the future one-step-ahead counterfactuals are independent of the factual $`V_m`$ given the factual past (per Hernán-Robins's attribution); without positivity the model is defined by the jointly-independent formulation above. The FFRCISTG implies the causal Markov assumption; an NPSEM-IE is an FFRCISTG but not vice versa (NPSEM-IE makes many more independence assumptions; per Hernán-Robins's attribution to Robins-Richardson 2010). Per the textbook's stated convention, when the underlying model is not specified, "a causal DAG represents an FFRCISTG as detailed as the data."
- **SWIG forward-reference**: Richardson and Robins (2013) developed the **Single World Intervention Graph (SWIG)** which unifies the counterfactual and graphical approaches by explicitly including counterfactual variables on the graph (per Hernán-Robins's attribution). Chapter 6 defers introduction of SWIGs to Chapter 7.

**§6.2 Causal diagrams and marginal independence** (heuristic association-flow rules):
- **Two-variable cases (Figures 6.2, 6.3, 6.4)**: (a) A causes Y (Figure 6.2: $`A \to Y`$); (b) A and Y share a common cause L (Figure 6.3: $`A \leftarrow L \to Y`$); (c) A and Y share a common effect L (Figure 6.4: $`A \to L \leftarrow Y`$).
- **Association flow heuristic**: visualise paths between two variables as "pipes or wires through which association flows". Association is **symmetric** — when present, it flows regardless of arrow direction.
- **Path definition**: a route connecting two variables by a sequence of edges visiting no variable more than once. A path is **causal** if it consists entirely of edges pointing in the same direction; otherwise **noncausal**.
- **Collider**: a node where two arrowheads meet on a path (e.g., $`L`$ in $`A \to L \leftarrow Y`$).
- **Marginal-independence rules**: (1) $`A \to Y`$: A and Y associated; (2) $`A \leftarrow L \to Y`$: A and Y associated via the open backdoor path through the common cause L; (3) $`A \to L \leftarrow Y`$: A and Y are marginally independent — the collider $`L`$ **blocks** the path.
- **Summary**: two variables are marginally associated iff (a) one causes the other or (b) they share a common cause. Otherwise they are marginally independent.

**§6.3 Causal diagrams and conditional independence** (conditioning rules):
- **Notation**: a **square box** around a variable denotes that the analysis is restricted (conditioned) on that variable's value.
- **Figure 6.5** ($`A \to B \to Y`$, box around $`B`$): conditioning on the **mediator** B blocks the chain; A and Y are conditionally independent given B.
- **Figure 6.6** ($`A \leftarrow L \to Y`$, box around $`L`$): conditioning on the **common cause** L blocks the backdoor path; A and Y are conditionally independent given L (this is the graph-based justification for stratification to achieve exchangeability).
- **Figure 6.7** ($`A \to L \leftarrow Y`$, box around $`L`$): conditioning on the **collider** L **opens** the previously blocked path; A and Y become conditionally associated given L. "[T]wo causes of a given effect generally become associated once we stratify on the common effect."
- **Figure 6.8**: conditioning on a **descendant of a collider** (C in $`A \to L \leftarrow Y`$ with $`L \to C`$) also opens the collider path.
- **Third structural reason for association**: §6.2 introduced two reasons (direct effect, shared common cause); §6.3 adds the third — conditioning on a common effect or its descendants.
- **D-separation rules** (Fine Point 6.1, formal version, per Hernán-Robins's attribution to Pearl 1995):
  1. If no variables are conditioned on, a path is blocked iff two arrowheads on the path collide at some variable (a collider on the path blocks it).
  2. Any path containing a non-collider that has been conditioned on is blocked.
  3. A collider that has been conditioned on does **not** block a path (it opens it).
  4. A collider that has a **descendant** that has been conditioned on does **not** block a path (in Figure 6.8, the path between $`A`$ and $`Y`$ is open after conditioning on $`C`$, a descendant of the collider $`L`$).
- **D-separation summary**: a path is blocked iff it contains a non-collider that has been conditioned on, OR a collider that has not been conditioned on and has no descendants conditioned on. Two variables are **d-separated** if all paths between them are blocked; otherwise **d-connected**.
- **Pearl's (1988) theorem** (per Hernán-Robins's attribution): under the causal Markov assumption, for disjoint sets $`A, B, C`$, d-separation of $`A`$ from $`B`$ given $`C`$ implies statistical independence of $`A`$ and $`B`$ given $`C`$. The converse is the separate **faithfulness** assumption.
- **Alternative formalism**: an equivalent set of graphical rules, **moralization**, was developed by Lauritzen et al. (1990) (per Hernán-Robins's attribution).

**§6.4 Positivity and consistency in causal diagrams** (limits of the graph apparatus):
- **Faithfulness** (Fine Point 6.2): the assumption that statistical independence implies d-separation. Faithfulness can be violated when: (i) effect modification produces perfect cancellation of equal-magnitude opposite-direction effects (the Table 4.1 men-women example), (ii) **matching** (Figure 6.9 — selection $`S`$ determined by both $`A`$ and $`L`$; matching creates an association via the collider path $`L \to S \leftarrow A`$ that exactly cancels the association via $`L \to A`$), (iii) **deterministic relations** between variables. Faithfulness is assumed throughout the textbook unless stated otherwise; "in practice lack of d-separation can be almost always equated to non-zero association."
- **Positivity** is **not generally encoded** in causal diagrams; an exception is when positivity is violated because $`A`$ is a deterministic function of a pretreatment $`L`$, in which case the $`L \to A`$ arrow is **bolded**. Positivity concerns arrows **into** the treatment nodes.
- **Consistency**: the first component (well-defined counterfactuals) means the $`A \to Y`$ arrow corresponds to a "possibly hypothetical but relatively unambiguous intervention". Well-defined interventions concern arrows **leaving** the treatment nodes.
- **Treatment nodes have implicit special status**: treatment nodes correspond to interventions; non-treatment nodes do not need to. The decision-theoretic / influence-diagram approach (Dawid 2000, 2002, per Hernán-Robins's attribution) makes the distinction explicit; the textbook uses standard causal DAGs and is "explicit about the potential interventions on the variable $`A`$" instead. The ill-defined-intervention warning from Chapter 3 (the "obesity as treatment" example) reappears: a node for obesity as outcome or covariate is acceptable, but as a treatment $`A`$ is generally not.
- **Causal discovery** (Fine Point 6.3): under faithfulness, statistical independencies in observed data imply missing arrows on the DAG. With an infinite sample, the textbook works through a $`Z, A, Y`$ example where $`Z \perp\!\!\!\perp Y \mid A`$ and all three are marginally associated implies the DAG $`Z \to A \to Y`$ (possibly with an unmeasured common cause $`U_1`$ of $`Z`$ and $`A`$, in addition to or in place of the $`Z \to A`$ arrow). Causal discovery is discussed comprehensively in Spirtes, Glymour, and Scheines (2000) and Peters et al. (2017) (per Hernán-Robins's attribution). Discovery is often impossible because association is consistent with many causal diagrams. Finite-sample discovery deferred to Technical Point 10.7.
- **State variables (Fine Point 6.4)**: for non-intervention variables like blood pressure where the counterfactual $`Y^a`$ may seem ill-defined, a four-arm factorial **dose-finding trial** randomising drug $`Z`$ and target blood-pressure level $`A`$ can, under faithfulness, provide empirical evidence that the $`A \to Y`$ arrow exists and identifies $`E[Y^{a_1} - Y^{a_2}]`$ via $`E[Y \mid A = a_1] - E[Y \mid A = a_2]`$ — even when unknown common causes $`U`$ of $`A`$ and $`Y`$ remain. The argument compares Figures 6.17 (standard trial with unmeasured $`U`$ as common cause) and 6.18 (dose-finding trial with $`A = A_\text{ass}`$ deterministic so no arrows into $`A`$ except from $`A_\text{ass}`$).

**§6.5 A structural classification of bias** (organising bias by graph mechanism):
- **Systematic bias**: data insufficient to identify the causal effect even at infinite sample size; informally, any structural association between $`A`$ and $`Y`$ that does not arise from the causal effect of $`A`$ on $`Y`$. "When there is systematic bias, no estimator can be consistent."
- **Lack of exchangeability** as a bias source: unconditional bias when $`\Pr[Y^{a=1}=1] - \Pr[Y^{a=0}=1] \neq \Pr[Y=1 \mid A=1] - \Pr[Y=1 \mid A=0]`$; conditional bias when the analogous inequality holds within at least one stratum of $`L`$.
- **Bias under the null**: bias that exists even when the sharp causal null holds (no causal effect of $`A`$ on $`Y`$ for any individual). Any causal structure that yields bias under the null also yields bias under the alternative; the converse is **not true** (e.g., conditioning on certain variables can produce selection bias under the alternative but not under the null — Greenland 1977 and Hernán 2017, per Hernán-Robins's attribution; see also Chapter 18).
- **Two structural sources of lack of exchangeability**: (1) **Common causes** of $`A`$ and $`Y`$ → **confounding** (most epidemiologists' usage; treated in Chapter 7). (2) **Conditioning on common effects** of $`A`$ and $`Y`$ (or descendants thereof) → **selection bias under the null** (treated in Chapter 8).
- **Third structural source of bias**: measurement error (treated in Chapter 9). Some types of measurement bias also produce bias under the null.
- **Randomised experiments are not immune**: Chapters 7–10 elaborate on the "fuzzy boundary between experimenting and observing".

**§6.6 The structure of effect modification** (graph form of Chapter 4 / Chapter 5):
- **Setup**: heart-transplant $`A`$ randomly assigned (Figure 6.2 valid); investigators classify quality of care $`V`$ (high $`V=1`$ vs normal $`V=0`$) and find effect modification by $`V`$ on the additive scale.
- **Figure 6.12**: $`A \to Y`$, $`V \to Y`$, no $`V \to A`$ (since $`A`$ randomly assigned, $`A \perp\!\!\!\perp V`$).
- **Caveat 1 — V not strictly necessary on the diagram**: $`V`$ is not a common cause of $`A`$ and $`Y`$, so omitting $`V`$ would still yield a valid causal diagram. $`V`$ is included only because the causal question makes reference to it. Mediators of $`V`$'s effect on $`Y`$ (e.g., **therapy complications** $`N`$ in Figure 6.13) can also qualify as effect modifiers.
- **Caveat 2 — graph does not distinguish qualitative types of effect modification**: Figure 6.12 implies both $`A`$ and $`V`$ affect $`Y`$ but does not distinguish among (a) same-direction effect in both strata, (b) qualitative effect modification (opposite directions in strata), (c) effect in one stratum but not the other. "Valid causal graphs … fail to distinguish between the above three different qualitative types of effect modification by $`V`$."
- **Surrogate vs causal effect modifiers** (§4.2 revisited graphically):
  - **Figure 6.14**: $`A \to Y`$, $`V \to S`$, $`V \to Y`$ — cost of treatment $`S`$ is affected by quality of care $`V`$ but has no effect on $`Y`$. Stratifying by $`S`$ generally detects effect modification by $`S`$ even though $`V`$ is the true modifier; $`S`$ is a **surrogate effect modifier**, $`V`$ is the **causal effect modifier**.
  - **Figure 6.15**: $`U \to V \to Y`$, $`U \to P`$, $`A \to Y`$ — place of residence $`U`$ is a common cause of quality of care $`V`$ and passport-defined nationality $`P`$. $`P`$ behaves as a surrogate effect modifier because it is associated with the causal modifier $`V`$ via the shared cause $`U`$.
  - **Figure 6.16**: $`V \to S \leftarrow W`$ with study restricted to low-cost hospitals $`S=0`$ — conditioning on the common effect $`S`$ induces association between use of bottled water $`W`$ and quality of care $`V`$; $`W`$ becomes a surrogate effect modifier via collider conditioning.
- **Three graphical structures producing surrogate modifiers**: shared common cause, conditioning on common effects, or direct edge from causal to surrogate modifier.
- **Interaction in graphs**: standard DAGs are "in principle agnostic about the presence of interaction between two treatments $`A`$ and $`E`$"; interaction information can be encoded via **augmented DAGs with sufficient-component-cause nodes** (deterministic arrows from treatments to sufficient causes; treated in Chapter 8 because conditioning on common effects interacts with the magnitude of induced association).
- **Finer classification of effect modification via DAGs**: VanderWeele and Robins (2007b) (per Hernán-Robins's attribution).

## Identification

Chapter 6 does not identify a specific estimand — it equips the reader with the graphical machinery that subsequent chapters use to argue identification. The chapter's identification content is:

- **Causal Markov assumption + faithfulness**: together they make d-separation a reliable proxy for statistical independence. Under both, the missing arrows on the DAG are observable in the data as conditional independencies.
- **Sufficient identification of marginal contrasts via blocking common-cause paths**: §6.3 (Figure 6.6) establishes that conditioning on a common cause $`L`$ blocks the $`A \leftarrow L \to Y`$ path — the "graph-based justification to use stratification as a method to achieve exchangeability" (§6.3 margin). Chapter 7 will formalise this in terms of the **backdoor criterion**.
- **Mediator-conditioning as a blocking mechanism**: §6.3's Figure 6.5 chain example ($`A \to B \to Y`$) shows conditioning on a mediator $`B`$ blocks the chain — operationally relevant whenever subsequent analysis distinguishes mediated from unmediated effects (ch6 itself does not develop the mediation vocabulary; deferred to later chapters).
- **Positivity**: implicit in causal diagrams unless a $`L \to A`$ arrow is bolded to denote $`A`$ is a deterministic function of $`L`$.
- **Consistency** (well-defined counterfactuals): a constraint on **what kind of variable can be a treatment node**. Treatment nodes must correspond to "sufficiently well-defined interventions" (§3.4 cross-reference); for state-type variables (blood pressure), Fine Point 6.4's dose-finding-trial argument provides a route to empirical evidence for well-defined counterfactuals.
- **Exchangeability** in graph language: Chapter 7 ("conditional exchangeability given $`L`$, $`Y^a \perp\!\!\!\perp A \mid L`$ for all $`a`$") will translate exchangeability into graph criteria (no open backdoor paths from $`A`$ to $`Y`$ after conditioning on $`L`$); §6.1's Figure 6.1 observational-study reading is the bridge.

## Results

Chapter 6 is pedagogical and produces no empirical estimates. Its deliverables are:

- The **causal Markov assumption** as the link between graph structure and joint distribution (Technical Point 6.1).
- The **d-separation rules** (Fine Point 6.1, rules 1–4) and the d-separation–independence theorem (Pearl 1988, per Hernán-Robins's attribution) plus the faithfulness assumption (Fine Point 6.2).
- The **three structural sources of association** (shared cause / direct effect / conditioning on common effect) and the corresponding **three structural sources of bias** in §6.5 (common causes → confounding; common-effect conditioning → selection bias under the null; measurement error preview).
- A **graphical classification of effect modifiers** (§6.6) — causal vs surrogate — with three graph structures producing surrogate modifiers (shared common cause; common-effect conditioning; direct edge to surrogate).

No effect sizes (other than the causal risk ratio 1 and associational risk ratio 1.26 re-cited from Chapter 3's Table 3.1 in the §6.5 "bias under the null" discussion), sample sizes, or confidence intervals are reported in Chapter 6.

## Figures

### Figure 6.1 (page 1)
*[Figure omitted from the reader edition; see the original source.]* Figure 6.1
*Figure 6.1. Source: Hernán & Robins (2020), What If Ch6, p.75.*

### Figure 6.2 (page 2)
*[Figure omitted from the reader edition; see the original source.]* Figure 6.2
*Figure 6.2. Source: Hernán & Robins (2020), What If Ch6 Graphical Representation Of Causal Effects, p.76.*

### Figure 6.3 (page 4)
*[Figure omitted from the reader edition; see the original source.]* Figure 6.3
*Figure 6.3. Source: Hernán & Robins (2020), What If Ch6, p.78.*

### Figure 6.4 (page 5)
*[Figure omitted from the reader edition; see the original source.]* Figure 6.4
*Figure 6.4. Source: Hernán & Robins (2020), What If Ch6, p.79.*

### Figure 6.5 (page 6)
*[Figure omitted from the reader edition; see the original source.]* Figure 6.5
*Figure 6.5. Source: Hernán & Robins (2020), What If Ch6, p.80.*

### Figure 6.6 (page 6)
*[Figure omitted from the reader edition; see the original source.]* Figure 6.6
*Figure 6.6. Source: Hernán & Robins (2020), What If Ch6, p.80.*

### Figure 6.7 (page 7)
*[Figure omitted from the reader edition; see the original source.]* Figure 6.7
*Figure 6.7. Source: Hernán & Robins (2020), What If Ch6, p.81.*

### Figure 6.8 (page 7)
*[Figure omitted from the reader edition; see the original source.]* Figure 6.8
*Figure 6.8. Source: Hernán & Robins (2020), What If Ch6, p.81.*

### Figure 6.9 (page 7)
*[Figure omitted from the reader edition; see the original source.]* Figure 6.9
*Figure 6.9. Source: Hernán & Robins (2020), What If Ch6, p.81.*

### Figure 6.10 (page 10)
*[Figure omitted from the reader edition; see the original source.]* Figure 6.10
*Figure 6.10. Source: Hernán & Robins (2020), What If Ch6, p.84.*

### Figure 6.11 (page 11)
*[Figure omitted from the reader edition; see the original source.]* Figure 6.11
*Figure 6.11. Source: Hernán & Robins (2020), What If Ch6, p.85.*

### Figure 6.12 (page 13)
*[Figure omitted from the reader edition; see the original source.]* Figure 6.12
*Figure 6.12. Source: Hernán & Robins (2020), What If Ch6, p.87.*

### Figure 6.13 (page 13)
*[Figure omitted from the reader edition; see the original source.]* Figure 6.13
*Figure 6.13. Source: Hernán & Robins (2020), What If Ch6, p.87.*

### Figure 6.14 (page 13)
*[Figure omitted from the reader edition; see the original source.]* Figure 6.14
*Figure 6.14. Source: Hernán & Robins (2020), What If Ch6, p.87.*

### Figure 6.15 (page 13)
*[Figure omitted from the reader edition; see the original source.]* Figure 6.15
*Figure 6.15. Source: Hernán & Robins (2020), What If Ch6, p.87.*

### Figure 6.16 (page 13)
*[Figure omitted from the reader edition; see the original source.]* Figure 6.16
*Figure 6.16. Source: Hernán & Robins (2020), What If Ch6, p.87.*

### Figure 6.17 (page 14)
*[Figure omitted from the reader edition; see the original source.]* Figure 6.17
*Figure 6.17. Source: Hernán & Robins (2020), What If Ch6, p.88.*

### Figure 6.18 (page 14)
*[Figure omitted from the reader edition; see the original source.]* Figure 6.18
*Figure 6.18. Source: Hernán & Robins (2020), What If Ch6, p.88.*

## Limitations

Self-stated limitations / open issues from Chapter 6:

- **Causal diagrams cannot encode violations of positivity** in general (§6.4) — only a special case (deterministic $`L \to A`$) is representable, via bolding the arrow.
- **DAGs do not distinguish harmful from protective effects** (§6.1) — arrow direction encodes presence of a direct effect, not its sign.
- **DAGs do not distinguish qualitative types of effect modification** (§6.6 Caveat 2) — Figure 6.12 is consistent with same-direction, opposite-direction, or one-stratum-null modification.
- **DAGs do not encode interaction between two treatments** without augmentation with sufficient-component-cause nodes (§6.6 closing) — standard DAGs are agnostic about interaction.
- **Faithfulness can be violated** (Fine Point 6.2): by perfect cancellation in effect modification, by matching, by deterministic relations between variables — though the textbook regards unfaithful distributions as rare in practice.
- **Causal discovery is often impossible** even under faithfulness (Fine Point 6.3) — many causal diagrams are statistically indistinguishable, and unmeasured common causes break the discovery argument.
- **Treatment nodes require well-defined interventions** (§6.4 + Fine Point 6.4) — for ill-defined-intervention variables (e.g., "obesity"), source's wording is that it is "generally not okay to draw a causal diagram that includes a node for 'obesity' as a treatment $`A`$" (a node for obesity as outcome $`Y`$ or covariate $`L`$ is acceptable; the four-arm dose-finding-trial argument in Fine Point 6.4 provides a route under faithfulness for state variables like blood pressure).
- **The chapter's intuitive arguments are heuristic** — the d-separation rules are formalised in Fine Point 6.1 (per Hernán-Robins's attribution to Pearl 1995) but the §6.2 / §6.3 motivating arguments rely on causal intuition rather than formal proof.

## Connections

- [src-hernan-2020-what-if-ch4-effect-modification](src-hernan-2020-what-if-ch4-effect-modification.md) — §6.6 develops the graphical formalisation of effect modification introduced informally in Chapter 4 (causal vs surrogate effect modifiers).
- [src-hernan-2020-what-if-ch5-interaction](src-hernan-2020-what-if-ch5-interaction.md) — Chapter 5's counterfactual interaction definition is graph-agnostic; §6.6 closing notes that interaction is encoded via SCC-augmented DAGs (treated in Chapter 8).
- [src-hernan-2020-what-if-ch3-observational-studies](src-hernan-2020-what-if-ch3-observational-studies.md) — §6.1's observational-study reading of Figure 6.1 bridges to Chapter 3's conditional exchangeability $`Y^a \perp\!\!\!\perp A \mid L`$.
- [src-hernan-2020-what-if-ch2-randomized-experiments](src-hernan-2020-what-if-ch2-randomized-experiments.md) — Figure 6.2 represents a marginally randomised experiment; Figure 6.1 represents a conditionally randomised experiment.
- [src-hernan-2020-what-if-ch11-why-model](src-hernan-2020-what-if-ch11-why-model.md) — Chapter 11 develops parametric modelling; Chapter 6 develops the qualitative DAG language used to specify which adjustments the model must include.
- [conditional-exchangeability-cross-paradigm](../syntheses/conditional-exchangeability-cross-paradigm.md) — the synthesis page already covers conditional exchangeability across Rubin / Pearl / Robins paradigms; Chapter 6 sharpens the Pearl-school instantiation.
- Forward references: **Chapter 7** (confounding bias via common causes; introduces SWIG explicitly); **Chapter 8** (selection bias via common-effect conditioning; augmented SCC-DAGs for interaction); **Chapter 9** (measurement bias); **Chapter 10** (random variability); **Technical Point 10.7** (finite-sample causal discovery).

## Common confusions

Per Tier 1 Q4 (CLAUDE.md §Workflow rules) and the §Disambiguation Dictionary:

- **Confounding vs selection bias** (Dictionary row 7): both produce non-causal association between $`A`$ and $`Y`$ but via different graph mechanisms. **Confounding** arises from a shared cause — an open common-cause path $`A \leftarrow L \to Y`$ (§6.3 Figure 6.6 shows conditioning on $`L`$ blocks the path). **Selection bias** arises from conditioning on a shared effect (collider) $`L`$ in $`A \to L \leftarrow Y`$ — including conditioning induced by sample selection, censoring, or analytic restriction (§6.3 Figures 6.7–6.8 show such conditioning opens the previously-blocked collider path). Chapter 6 §6.5 makes this distinction graphically explicit; the chapter introduces both as bias under the null. (Methodological remedies — specific adjustment strategies — are deferred to Chapters 7–8.)
- **Causal vs surrogate effect modifier** (per §4.2 + §6.6): both produce stratified estimates that vary across levels of the modifier. A **causal** effect modifier (e.g., quality of care $`V`$) has a causal effect on $`Y`$. A **surrogate** effect modifier (e.g., cost $`S`$, nationality $`P`$, bottled-water use $`W`$) is associated with the causal modifier via shared common cause, common-effect conditioning, or direct edge but does not itself have a causal effect on $`Y`$. Stratifying by either produces apparent effect modification.
- **Causal DAG vs influence diagram** (§6.4): standard causal DAGs treat all variables as having implicit "intervenability" via the underlying NPSEM; **influence diagrams** (Dawid 2000, 2002, per Hernán-Robins's attribution) add explicit **decision nodes** to mark which variables are intervention targets. The textbook prefers standard DAGs and "is explicit about the potential interventions on the variable $`A`$" instead.
- **NPSEM vs NPSEM-IE vs FFRCISTG** (Technical Point 6.3 nuance): the three differ in how much error-term independence they assume. The **bare NPSEM** was introduced by Robins (1986) under the name FCISTG (per Hernán-Robins Technical Point 6.2). **NPSEM-IE** additionally assumes all $`\epsilon_m`$ are mutually independent (Pearl 2000, per Technical Point 6.3). FFRCISTG (Robins 1986) assumes one-step-ahead counterfactuals $`V_m^{v_{m-1}}`$ are jointly independent given $`v_M`$ — strictly weaker than NPSEM-IE. NPSEM-IE $`\Rightarrow`$ FFRCISTG but not vice versa (Robins-Richardson 2010, per Hernán-Robins's attribution). The textbook's stated default is FFRCISTG when unspecified.
- **D-separation vs statistical independence** (Pearl's 1988 theorem, per Hernán-Robins's attribution): d-separation $`\Rightarrow`$ statistical independence (under causal Markov). The converse (statistical independence $`\Rightarrow`$ d-separation) is the **faithfulness** assumption — a **separate** assumption. Cancelling-effect violations of faithfulness mean two variables can be statistically independent despite an open path (e.g., the Table 4.1 men-women perfect-cancellation example).

## Quotes

> "Comprehensive books on this subject have been written by Pearl (2009) and Spirtes, Glymour and Scheines (2000)." (p. 75, §6.1 margin note)

> "The modern theory of diagrams for causal inference arose within the disciplines of computer science and artificial intelligence." (p. 75, §6.1)

> "Directed acyclic graphs have applications other than causal inference. Here [...] we focus on causal directed acyclic graphs. A defining property of causal DAGs is that, conditional on its direct causes, any variable on the DAG is independent of any other variable for which it is not a cause. This assumption, referred to as the causal Markov assumption, implies that in a causal DAG the common causes of any pair of variables in the graph must be also in the graph." (p. 75–76, §6.1; body prose joined across the Technical Point 6.1 sidebar break in source layout)

> "A heuristic that captures the causation-association correspondence in causal diagrams is the visualization of the paths between two variables as pipes or wires through which association flows." (p. 78, §6.2)

> "[T]wo causes of a given effect generally become associated once we stratify on the common effect." (p. 81, §6.3)

> "Pearl (1988) proved the following fundamental theorem: The causal Markov assumption implies that, given any three disjoint sets $`A`$, $`B`$, $`C`$ of variables, if $`A`$ is d-separated from $`B`$ conditional on $`C`$, then $`A`$ is statistically independent of $`B`$ given $`C`$. The assumption that the converse holds, i.e., that $`A`$ is d-separated from $`B`$ conditional on $`C`$ if $`A`$ is statistically independent of $`B`$ given $`C`$, is a separate assumption — the faithfulness assumption described in Fine Point 6.2." (p. 82, Fine Point 6.1)

> "In causal diagrams, nodes for treatment variables need to correspond to sufficiently well-defined interventions." (p. 84, §6.4)

> "When there is systematic bias, no estimator can be consistent." (p. 86, §6.5 margin note)

> "Causal diagrams are less helpful to illustrate the concept of effect modification that we discussed in Chapter 4." (p. 87, §6.6)

> "[...] valid causal graphs such as Figure 6.12 fail to distinguish between the above three different qualitative types of effect modification by $`V`$." (p. 87, §6.6; source's leading "That is, " omitted)

## Personal Notes

<!-- User personal reflection zone. AI never reads or writes this section per CLAUDE.md §Conventions rule 7 Dual-track. -->

## Open Questions

- **SWIG vs SCM-DAG mapping clarity** (deferred to Chapter 7): the textbook introduces SWIGs (Richardson and Robins 2013, per Hernán-Robins's attribution) in §6.1 as a graph type that unifies counterfactual and graphical approaches by including counterfactuals on the graph, but defers detail to Chapter 7. The page's `paradigm: hybrid` tag will likely tighten once SWIG-vs-classic-DAG distinction is page-explicit (Chapter 7 ingest).
- **Faithfulness in practice — empirical detection?**: Fine Point 6.2 says unfaithful distributions are rare and the textbook assumes faithfulness throughout, but provides no empirical test. The matching example (Figure 6.9) is a design-induced violation; effect-modification cancellation (Table 4.1) is in-data. Is there a principled way to detect faithfulness violations short of the design knowledge that produces them?
- **Bolded-arrow notation scope**: §6.4 introduces the bolded $`L \to A`$ arrow to mark deterministic relationships violating positivity. Does this notation extend to deterministic relations on the outcome side ($`A \to Y`$ deterministic), or only to treatment-side parents?
- **Discovery limits with unmeasured confounders** (Fine Point 6.3): the textbook acknowledges that the $`Z, A, Y`$ discovery example breaks if there is an unmeasured common cause $`U_3`$ of $`A`$ and $`Y`$. What is the state of the art for partial discovery under suspected unmeasured-confounder structures? — Peters et al. (2017) referenced.
- **Dose-finding-trial argument (Fine Point 6.4) generalisation**: the four-arm factorial dose-finding trial provides empirical evidence for well-defined counterfactuals on a state $`A`$ under faithfulness. Does the argument generalise to non-state interventions where the assigned target and the observed value can come apart (e.g., compliance issues, partial adherence)?
- **CLAUDE.md `paradigm` classification for chapter pages mixing Pearl + Robins traditions**: ch6 is paradigm-hybrid by design — DAG + d-separation are conventionally Pearl-school; NPSEM / FFRCISTG / SWIG are Robins-school. The vault's `paradigm: hybrid` tag is consistent with ch2 / ch3 / ch4 / ch5 / ch11 but defers the principled classification to Phase 1.

<details>
<summary>Maintenance history</summary>

- 2026-05-13: M1 (R2-1 Major) from CI-wiki-audit 35a4eae12f88 applied — corrected bare NPSEM attribution in `## Common confusions` (was: "NPSEM (Pearl 2000) is the bare NPSEM model"; now: Robins 1986 under FCISTG name per Hernán-Robins Technical Point 6.2). NPSEM-IE (Pearl 2000 per Technical Point 6.3) unchanged. Audit metadata fields preserved (`audit_scope`/`audited_on`/`audited_by`) — fix applies the audit's own recommendation; no reverse status transition (audit-passed → draft) required.
- 2026-05-14: Minor batch from CI-wiki-audit 35a4eae12f88 applied — ~13 edit zones. m1/m6 (Background FCISTG/precursor wording), m2/m10/m16 (Methods "strictly more" → "many more" per source TP 6.3), m3 (d-separation rule 4 editorial gloss removed, source's Figure 6.8 example restored), m4 (Quotes leading-ellipsis indicator for omitted "That is,"), m5 (Quotes splice marker added — body prose joined across Technical Point 6.1 sidebar layout break), m7 (TL;DR FFRCISTG direction-of-relationship clarified), m8 (Identification + Common confusions "backdoor path" → "common-cause path"; backdoor retained only as ch7 forward-reference), m9 (Background Robins-Richardson 2010 parenthetical scope clarified as NPSEM-IE ⊆ FFRCISTG many-more-assumptions claim), m11 (Identification "total effect" mediation vocab removed), m12 (Common confusions "remediation"/"re-block" removed; ch6 methodological remedies deferred to ch7-8 noted), m13/m24 (Forward references "noncausal diagrams" Ch9 label → "measurement bias" only), m17 (Background restored source's "intimately linked" + "many people find ... easier to use and more intuitive" pedagogical qualifier), m18 (Connections 6 typed-verb wikilinks stripped to plain `[[page]]` form per CLAUDE.md §Conventions rule 3 fallback validity — `extends`/`complements`/`cross-references` aliases outside starter set), m22 (Limitations obesity-treatment "cannot serve" softened to source's "generally not okay"). Skipped: m14, m15 (Dictionary cross-link gaps — defensibly within-source per audit), m23 (Pearl 2018/2019 "listen to others" margin-note — non-load-bearing for ch6 substance). No-action confirmed: m19, m20, m21, m25 (audit confirmed). Audit metadata fields preserved (`audit_scope`/`audited_on`/`audited_by`) — Minor batch is non-blocking polish; no reverse status transition required. Verification ladder: L2 (`---qc --loop` 3-pass).
- 2026-05-30: Figure backfill — added **Figure 6.2** (`A → Y`, the marginally-randomized DAG, p.2/book p.76), which Docling had skipped entirely (pure-vector diagram, no rasterised text). Re-rasterised via pdftocairo 300 DPI + Pillow autotrim; `## Figures` renumbered to 18 (raw/ + Stage-2 curated/ mirror); manifest `extraction_caveats` records the backfill. Substantive layer (facts/claims/attributions) unchanged → `audit-passed` preserved (figure completeness is not a `facts-only` audit dimension). Detection: new `.claude/skills/ingest/scripts/check-figure-completeness.py` (PDF figure-label set vs manifest `fig_label` set). Verification ladder: L3 (`/auto-run` figure-backfill).
- 2026-06-09: Figure-fidelity fixes from the vault-wide confirming audit (AI-side figure QC) — corrected figure-caption attribution to credit co-author Robins (18 captions); removed leftover page-adjacency heuristic annotations from 1 caption. Substantive layer unchanged → status `audit-passed` preserved. Verification ladder: L3.
- 2026-06-09 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 4 fixes applied: CH6-F01 quote page ref p.80→p.81 (§6.3 collider-conditioning quote); CH6-F02 quote page ref p.81→p.82 (Fine Point 6.1 Pearl theorem); CH6-F03 quote page ref p.85→p.86 (§6.5 systematic-bias margin note); CH6-F04 restored omitted word "above" in §6.6 effect-modification quote (Quotes section). status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-10 — Confirming-round residual fix (CH6-R01): restored omitted word "above" in §6.6 body text (Methods Caveat 2, line 97) — the Quotes-section instance (line 255) had already been fixed by CH6-F04 but the body-text paraphrase still carried an ellipsis in place of "above"; verified against PDF p.87. CH6-R02 (wiki-log-integrity) resolved by CH6-R01 landing. audited_on/audited_by refreshed.
- 2026-06-21 — [hardening-sweep] (full-80 batch1, audit-only — status stays ai-verified; beyond-cosmetic edits → queued for stale-reverify): 2 confirmed fixes. (1) g-methods notation — restored the overline (history-vector) notation in the §6.1 Technical Point 6.2/6.3 NPSEM/FFRCISTG paraphrase: $`v_M`$ → $`\overline{v}_M`$ and $`V_m^{v_{m-1}}`$/$`V_j^{v_{j-1}}`$ → $`V_m^{\overline{v}_{m-1}}`$/$`V_j^{\overline{v}_{j-1}}`$ (3 loci; the bar denotes the full ordered history per the book's own $`\overline{w}_m=(w_1,…,w_m)`$ definition, p.77–78). (2) quote-cap house style — "Two causes of a given effect…" → "[T]wo causes…" (2 loci, §6.2 Methods bullet + Quotes; source p.81 has lowercase mid-sentence "two"). Both PDF-confirmed (ch6.pdf p.3–4 / book p.77–78, p.81). Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch1.md`.
- 2026-06-21 — [cross-verify] (stale-reverify of the batch1 hardening-sweep edits; GPT codex(gpt-5.5), converged round 4): the GPT re-verify independently caught **3 further source-fidelity issues the audit-only sweep had missed**, each main-agent-verified against the source extract before fixing. (1) §6.5 effect-sizes qualifier — "No effect sizes … reported in Chapter 6" narrowed to note the causal/associational risk ratios 1 and 1.26 re-cited from Ch3 Table 3.1 in the bias-under-the-null discussion. (2) §6.4 causal-discovery (Fine Point 6.3) — restored the dropped clause: the learned DAG is $`Z\to A\to Y`$ "possibly with an unmeasured common cause $`U_1`$ of $`Z`$ and $`A`$, in addition to or in place of the $`Z\to A`$ arrow" (source p.85 "…in addition to (or in place of) the arrow from Z to A" — the wiki had lost the *in-place-of* case). (3) §6.1 Technical Point 6.3 — corrected a misattributed equivalence: the wiki read "Robins and Richardson (2010) showed these assumptions [NPSEM-IE & FFRCISTG] are equivalent," which contradicts the adjacent correct "an NPSEM-IE is an FFRCISTG but not vice versa"; the source's R&R-2010 equivalence (p.78) is between two FFRCISTG formulations (the jointly-independent and the more-precise sequential), for a positive distribution. A recurring em-dash-spacing flag on the Fine-Point-6.1 Pearl-theorem quote was refuted (typographic/extraction-unreliable; verbatim quote). `last_updated` + `cross_model_verified_on` → 2026-06-21. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch1.md` (stale-reverify section).

</details>
