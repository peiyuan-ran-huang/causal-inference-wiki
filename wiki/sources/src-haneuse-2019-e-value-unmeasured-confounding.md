---
title: "Using the E-Value to Assess the Potential Effect of Unmeasured Confounding in Observational Studies"
type: source
tags:
  - confounding
  - sensitivity-analysis
  - E-value
  - unmeasured-confounding
  - observational
  - bias-analysis
  - methods-paper
created: 2026-06-07
last_updated: 2026-12-29
status: cross-verified
audit_scope: facts-only
audited_on: 2026-06-10
audited_by: fable5-reverify-v1
cross_model_verified_by: codex(gpt-5.5)
cross_model_verified_on: 2026-06-22
sources:
  - haneuse2019usingevalueassess
citation_key: haneuse2019usingevalueassess
study_design: methods-paper
doi: 10.1001/jama.2018.21554
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-06-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. It was last updated on 2026-12-29, after that check, so later changes may not have been checked again. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1001/jama.2018.21554](https://doi.org/10.1001/jama.2018.21554)

# Using the E-Value to Assess the Potential Effect of Unmeasured Confounding in Observational Studies

## TL;DR
Haneuse, VanderWeele & Arterburn (JAMA, 2019) present the E-value as a sensitivity analysis tool for unmeasured confounding in observational studies, illustrating its use with a worked example from a bariatric surgery study (the E-value itself was introduced by VanderWeele & Ding, 2017; see §Methods). The E-value quantifies the minimum strength of association (on the risk ratio scale) that an unmeasured confounder must have with both treatment and outcome to negate an observed association, without requiring investigators to make assumptions about the nature of the confounder.

## Background
Randomized trials serve as the standard for comparative studies of treatment effects, but in many settings it may not be feasible or ethical to conduct a randomized study. Observational studies are pursued as an alternative, but a central limitation is the potential for confounding bias because treatment assignment is not random. Even after adjusting for measured confounders (via matching, regression, etc.), the potential for unmeasured confounding remains.

Most sensitivity analysis methods for unmeasured confounding require two inputs: (1) the strength and direction of association between the unmeasured confounder and treatment choice, and (2) the strength and direction of association between the unmeasured confounder and outcome. Additional inputs or information may also be needed, such as the prevalence of the unmeasured confounder and how it is associated with measured confounders. These approaches have limitations: the approach has been criticized as being susceptible to misuse (investigators may focus on assumptions that make the original result seem robust), and if many scenarios are considered, conflicting results may make it difficult to draw firm conclusions.

The paper cites Ding & VanderWeele (2016) for sensitivity analysis formulas, VanderWeele & Ding (2017) for the introduction of the E-value, and Mathur et al (2018) for software implementation.

## Methods
This is a JAMA Guide to Statistics and Methods paper (methodological tutorial), not an empirical study. Its structure proceeds through four questions applied to a motivating example (Fisher et al, 2018 bariatric surgery study): (1) Why is the E-value used? (2) What are the limitations of the E-value? (3) Why did the authors use the E-value in this particular study? (4) How should the E-value findings be interpreted in this particular study?

The E-value is defined as the minimum strength of association on the risk ratio scale that an unmeasured confounder must have with both the treatment and the outcome, while simultaneously considering the measured covariates, to negate the observed treatment-outcome association. The E-value can also be applied to the bounds of a 95% CI to assess how strong unmeasured confounding would need to be to shift the confidence interval to include a risk ratio of 1.0.

The paper notes that the E-value is simple to calculate for a range of effect measures, including relative risks, hazard ratios, and risk differences, and study designs. Formulas for different effect measures, including continuous outcomes, are available in Ding & VanderWeele (2016) and implemented in freely available software and an online calculator (https://evalue.hmdc.harvard.edu/app/).

## Identification
The paper does not develop its own identification framework but operates within the standard framework for observational causal inference. The core concern is unmeasured confounding: the E-value directly addresses the question of how strong unmeasured confounding would have to be to negate the observed results. Specifically, the E-value quantifies the minimum strength of association on the risk ratio scale that an unmeasured confounder must have with both the treatment and outcome to negate the observed treatment-outcome association, providing a metric for assessing robustness to unmeasured confounding.

The motivating Fisher et al (2018) study used two strategies to mitigate confounding: (1) a matched cohort design matching nonsurgical to surgical patients on a priori-identified potential confounders (study site, age, sex, body mass index, hemoglobin A1c level, insulin use, observed diabetes duration, and prior health care use); (2) multivariable Cox model adjustment for all matching factors plus a broader range of potential confounders. Despite these efforts, given the observational design, the potential for unmeasured confounding remained.

## Results
The paper's key findings are normative claims about the E-value's properties and a worked numerical example.

**E-value properties:**
- Requires no assumptions from investigators about the nature of the unmeasured confounder (in contrast to standard sensitivity analysis methods).
- The lowest possible E-value is 1; higher values indicate stronger unmeasured confounding would be required to explain the observed association.
- Applicable to the bounds of a 95% CI (not only the point estimate).
- Simple to calculate for relative risks, hazard ratios, risk differences, and across study designs; formulas for different effect measures, including continuous outcomes, are available.

**Worked example (Fisher et al, 2018):**
- Bariatric surgery was associated with a lower composite incidence of macrovascular events at 5 years: 2.1% in the surgical group vs 4.3% in the nonsurgical group; HR 0.60 (95% CI, 0.42-0.86).
- Data from 5301 patients with severe obesity and type 2 diabetes, aged 19 to 79 years, who underwent bariatric surgery at 1 of 4 integrated health systems in the United States between 2005 and 2011, and 14 934 matched nonsurgical patients.
- The E-value for the point estimate (HR 0.60) was **2.72**, meaning residual confounding could explain the observed association if there exists an unmeasured covariate having a relative risk association at least as large as 2.72 with both macrovascular events and with bariatric surgery.
- The E-value for the upper limit of the confidence interval was **1.60**.
- For context, HRs for some of the known, powerful macrovascular disease risk factors in the Fisher et al study were: 1.09 (95% CI, 0.85-1.41) for hypertension, 1.88 (95% CI, 1.34-2.63) for dyslipidemia, and 1.48 (95% CI, 1.17-1.87) for being a current smoker.
- The authors conclude it is not likely that an unmeasured or unknown confounder would have a substantially greater effect on macrovascular disease development than these known risk factors by having a relative risk exceeding 2.72.

**Interpretation caveats:**
- E-values must be interpreted, and indeed only have meaning, within the context of the study at hand; magnitude may be large or small depending on the magnitude of the associations of other risk factors.
- If most other risk factors have an HR of 1.1, an E-value of 1.3 is relatively large; if many risk factors have an HR of 2.0, an E-value of 1.3 is relatively modest.
- The adjustments that have been performed (ie, for the observed confounders) should also be considered.

<!-- no figures extracted; this source is text-only or figure-extract was skipped -->
## Limitations
The paper states that the E-value is a general tool that does not require assumptions about the nature of the unmeasured confounder, but acknowledges:

- In some settings, investigators may be amenable to making assumptions (e.g., about the prevalence of an unmeasured confounder) so that their sensitivity analyses can be tailored to their specific study design and/or statistical analyses. Such analyses "should always be considered in the context of the plausibility of the assumptions made" (p. 603).

## Connections
- [src-hernan-2020-what-if-ch7-confounding](src-hernan-2020-what-if-ch7-confounding.md) — the E-value directly addresses robustness of observational findings to unmeasured confounding, the central concern of Ch 7.
- [src-hernan-2020-what-if-ch3-observational-studies](src-hernan-2020-what-if-ch3-observational-studies.md) — the E-value is motivated by the fundamental limitation of observational studies: non-random treatment assignment and the resulting potential for confounding bias.
- [src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores](src-hernan-2020-what-if-ch15-outcome-regression-and-propensity-scores.md) — the motivating example uses matched cohort design and multivariable Cox regression.
- [src-dahabreh-2024-causal-inference-effects-of-interventions-observational-studies-medical-journals](src-dahabreh-2024-causal-inference-effects-of-interventions-observational-studies-medical-journals.md) — Dahabreh (2024) Q6 names quantitative bias/sensitivity analyses (of which the E-value is an instance) as part of evaluating whether a causal interpretation is tenable.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) — the E-value quantifies robustness to unmeasured confounding, which per the Disambiguation Dictionary is operationally the conditional-exchangeability assumption.
- unmeasured-confounding · quantitative-bias-analysis · sensitivity-analysis — forward-refs to concepts and methods central to this paper.

## Common confusions
- **Confounding vs Selection bias** (Disambiguation Dictionary) — the E-value addresses unmeasured confounding (a shared cause of treatment and outcome creating an open backdoor path), not selection bias (conditioning on a collider). The two produce non-causal associations via different mechanisms and require different remediation. This paper is exclusively concerned with confounding bias arising from unmeasured common causes; it does not address selection bias.
- **Conditional exchangeability vs No unmeasured confounding** (Disambiguation Dictionary) — this paper uses "unmeasured confounding" throughout; it never invokes the term "conditional exchangeability." Per the Disambiguation Dictionary, "no unmeasured confounding" is operationally the conditional-exchangeability assumption — the E-value thus assesses robustness to violations of that assumption, though the paper frames it entirely in confounding language rather than exchangeability language.

## Quotes
> "The E-value provides a measure related to the *evidence* for causality, hence the name \"E-value.\"" (p. 602)

> "[H]ow strong would the unmeasured confounding have to be to negate the observed results?" (p. 602)

> "It is not likely that an unmeasured or unknown confounder would have a substantially greater effect on macrovascular disease development than these known risk factors by having a relative risk exceeding 2.72." (p. 603)

## Open Questions
- How does the E-value relate to other quantitative bias analysis tools (e.g., probabilistic bias analysis per Lash et al, 2011)? What are the relative strengths and limitations of assumption-free vs assumption-rich sensitivity analyses?
- The E-value has attracted criticism (e.g., Ioannidis et al, 2019 commentary in Annals of Internal Medicine) — what are the specific objections, and how do VanderWeele and colleagues respond?
- How should E-values be reported alongside other sensitivity analyses (e.g., negative control outcomes, falsification tests) in a triangulation framework?

## Personal Notes
<!-- user reflection zone; AI does not read or write here -->

<details>
<summary>Maintenance history</summary>

- 2026-06-10 — Full re-verification against the raw PDF by Fable 5 multi-agent audit (verify -> adversarial confirm -> fix -> confirming re-audit). 12 fixes applied across two rounds (2026-06-09/06-10): replaced editorial "builds on" with precise citation roles (H19-D3-01); removed two out-of-source Limitations bullets and relocated the E-value scale-range point to Results as a feature (H19-D3-02, H19-D3-03); restored "treatment choice" from source (H19-D4-01); restored "or information" and "associated with measured confounders" clause (H19-D3-04); removed spliced parenthetical "(move to 1.0)" from E-value definition (H19-D3-05); corrected "continuous outcomes" to "study designs" and separated the continuous-outcomes sentence (H19-D3-06); restored verbatim inner double quotes in Quotes blockquote (H19-D2-01); restored "the original result" from source (H19-D3-07); restored "in this particular study" qualifier on question (4) (NEW-1); restored "ie, for the observed confounders" parenthetical wording from source (NEW-2); separated "continuous outcomes" from the "simple to calculate" enumeration into its own clause to match PDF's two-sentence structure (NEW-3); residual fixes: restored italics on "evidence" in first Quotes blockquote (R1-ITALICS), restored "has been criticized as being" attribution framing from source (R2-QUALIFICATION), + log consolidation in confirming round. Status unchanged (audit-passed); audited_on/audited_by refreshed.
- 2026-06-12 — Cross-model check-triage-fix gate (`/cross-verify`, v2.4 `audit-passed → ai-verified`; verifier codex(gpt-5.5), single call, 2 rounds). 1 attribution error caught + fixed: the TL;DR said Haneuse et al. "introduce the E-value" — but the E-value was introduced by VanderWeele & Ding (2017), as the page's own §Methods (L36) already states; the 2019 JAMA Guide *presents* it. Corrected "introduce" → "present … (the E-value itself was introduced by VanderWeele & Ding, 2017; see §Methods)". Round 2 (full re-run): VERDICT=CLEAN, fix held; 0 confirmed → converged → promoted ai-verified. Quote "[H]ow strong…" resolved-in-favour (standard bracket-capitalization editorial convention). Report: `_meta/audit-reports/2026-06-12-xmodel-haneuse-2019-e-value.md`. Verification ladder: cross-model gate.
- 2026-06-21 — [hardening-sweep] (full-80 batch4, audit-only — status stays ai-verified): clean. 3 blind finders returned 0 candidates; main-agent ch7-lesson spot-check found 0 multi-year citations (the "2005 and 2011" is a data-collection date range, not a citation) and no section/figure cross-ref anomaly. Report: `_meta/audit-reports/2026-06-21-hardening-sweep-full80-batch4.md`.
<!--
Tier 1 light review (2026-06-07):
Q1 source-grounding: yes — all claims trace to Haneuse, VanderWeele & Arterburn (2019) JAMA
Q2 out-of-source (no LLM filler): yes — no knowledge introduced beyond the cited paper; Open Questions are flagged as questions, not assertions
Q3 term-drift vs Disambiguation Dictionary: yes — "unmeasured confounding" used consistently with the paper's own terminology; "conditional exchangeability" referenced only as the vault's Disambiguation Dictionary bridge term, not attributed to the paper
Q4 common-confusions cited: yes — cites "Confounding vs Selection bias" and "Conditional exchangeability vs No unmeasured confounding" rows
Q5 quantitative fidelity (verbatim numbers): yes — HR 0.60 (95% CI, 0.42-0.86), E-value 2.72, CI upper-limit E-value 1.60, n=5301 surgical / 14 934 matched, risk factor HRs all copied verbatim from source
Q6 negation/qualification fidelity: yes — "it is not likely that" preserved; "should always be considered in the context of" preserved; "does not require assumptions" preserved
Q7 causal-vs-associational language preserved: yes — source's "associated with" preserved throughout (bariatric surgery "was associated with" lower incidence); "evidence for causality" preserved as the paper's own phrasing for the E-value name
Q8 cross-page conflict with a canonical page: no — no contradiction with existing canonical pages detected
-->

</details>
