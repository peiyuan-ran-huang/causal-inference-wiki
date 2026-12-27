---
title: "CausalPFN: Amortized causal effect estimation via in-context learning"
type: source
tags:
  - causal-ML
  - machine-learning
  - deep-learning
  - transformer
  - in-context-learning
  - prior-fitted-network
  - bayesian-inference
  - strong-ignorability
  - CATE
  - ATE
  - uplift-modeling
  - uncertainty-quantification
  - calibration
  - simulation
  - methods-paper
created: 2026-10-06
last_updated: 2026-10-22
status: cross-verified
audit_scope: facts-only
audited_on: 2026-10-21
audited_by: CI-wiki-audit-v0.21
cross_model_verified_by: codex(gpt-6.1-sol)
cross_model_verified_on: 2026-10-22
sources:
  - balazadehmeresht2025causalpfnamortizedcausal
citation_key: balazadehmeresht2025causalpfnamortizedcausal
study_design: methods-paper
paradigm: Rubin
doi: 10.52202/085713-5184
drafted_by: claude(claude-opus-5-5)
---
> **Status: cross-verified.** This page was drafted by an AI model. It passed an AI audit of its facts, citations, attributions, classifications and terminology, run by a Claude model, and on 2026-10-22 a cross-model check by a GPT model run through Codex, whose last full pass had no confirmed findings. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.52202/085713-5184](https://doi.org/10.52202/085713-5184)

# CausalPFN: Amortized causal effect estimation via in-context learning

Balazadeh Meresht V, Kamkari H, Thomas V, Ma J, Li B, Cresswell J, Krishnan R. In: *Advances in Neural Information Processing Systems 38* (NeurIPS 2025), pp. 172106–172145. The author list follows the bibliographic record, as do the volume, page range and DOI, which the PDF does not print; the PDF's title page (p. 1) prints the names "Vahid Balazadeh" and "Benson Li" and orders the authors Balazadeh, Kamkari, Thomas, Li, Ma, Cresswell, Krishnan, with Balazadeh and Kamkari marked as equal contribution (University of Toronto, Vector Institute, Layer 6 AI). The PDF is the 40-page conference version (main text pp. 1–10, references pp. 11–18, NeurIPS paper checklist pp. 19–25, appendix contents p. 26, Appendices A–E pp. 27–40); locators "p. N" are the PDF's own printed page numbers, which equal the PDF page index. Code: https://github.com/vdblm/CausalPFN (p. 1).

## TL;DR

CausalPFN is a single transformer, trained once on a large library of simulated data-generating processes (DGPs) that satisfy strong ignorability, that takes a new observational dataset as context and returns, with no further training or tuning, estimates of the conditional expected potential outcomes (CEPOs) $`\mu_t(\mathbf{x}) = \mathbb{E}[Y_t \mid \mathbf{X} = \mathbf{x}]`$, from which it forms CATE and ATE estimates and credible intervals (abstract, p. 1; pp. 3–6). It applies the prior-fitted network (PFN) idea from tabular prediction to causal estimation: rather than computing a posterior for each dataset, the network learns to output the posterior predictive distribution of the CEPO directly (pp. 2–4). The theoretical result (Proposition 1) is that, under regularity conditions, the posterior-predictive mean converges to the true CEPO for almost all DGPs drawn from the prior **if and only if** the prior is CEPO-identifiable, i.e., its CEPOs depend only on the observational distribution (p. 4; formal statement and proof pp. 28–30). On IHDP, ACIC 2016 and Lalonde CPS/PSID (310 realizations), CausalPFN had the best average rank for CATE error (PEHE) and the third-best average rank for ATE relative error, against baselines (Table 1, p. 7). Its credible intervals were miscalibrated on out-of-distribution DGPs, which the authors correct by temperature scaling tuned on an observable "regression calibration" (p. 9).

## Background

The authors frame the problem as estimator selection: dozens of specialized causal estimators exist (meta-learners, doubly robust methods, double machine learning, neural approaches), and selecting, tuning or designing one "demands substantial manual effort and domain expertise" (abstract, p. 1; pp. 1–2). They describe a four-step Bayesian route (put a prior on DGPs, define the estimand as a functional of the DGP parameters, compute the posterior given the data, derive the posterior predictive distribution (PPD) of the estimand), and note that its practical adoption "remains limited" because posterior computation usually needs expensive sampling, which "often leads researchers to make specific assumptions about the DGPs or priors" (p. 2). Prior-fitted networks (PFNs, Müller et al.) approximate PPDs by in-context learning: a transformer trained on many simulated datasets maps a context set directly to the PPD, moving the computational burden from inference to pre-training; PFNs such as TabPFN were "only designed for regression and classification, not for causal inference" (p. 2).

## Methods

**Setting and targets (Section 2, p. 3).** Treatment $`T \in \mathcal{T}`$ from a finite set, covariates $`\mathbf{X} \in \mathcal{X}`$, potential outcomes $`Y_t \in \mathbb{R}`$, observed outcome $`Y := Y_T`$. The DGP is the joint distribution $`P(\mathbf{X}, T, \{Y_t\}_{t \in \mathcal{T}}, Y)`$; $`P_{\text{obs}}`$ is its marginal over $`(\mathbf{X}, T, Y)`$. The CEPOs are $`\mu_t(\mathbf{x}) := \mathbb{E}[Y_t \mid \mathbf{X} = \mathbf{x}]`$ (Eq. 1). For binary treatment, ATE $`\lambda := \mathbb{E}[Y_1 - Y_0] = \mathbb{E}[\mu_1(\mathbf{X}) - \mu_0(\mathbf{X})]`$ (Eq. 2) and CATE $`\tau(\mathbf{x}) := \mathbb{E}[Y_1 - Y_0 \mid \mathbf{X} = \mathbf{x}] = \mu_1(\mathbf{x}) - \mu_0(\mathbf{x})`$ (Eq. 3); the paper calls the three together "causal effects" (p. 3).

**CEPO-PPD and the causal data-prior loss (Section 3, pp. 4–5).** The CEPOs are parameterized as $`\mu_t(\mathbf{x}\,;\,\psi)`$ for a DGP index $`\psi`$ with prior $`\pi`$; the target is the CEPO posterior predictive distribution $`\pi^{\mu_t}(\cdot \mid \mathbf{x}, \mathcal{D}_{\text{obs}})`$ (Definition 2, Eq. 7). A single transformer $`q_\theta`$ is trained to minimize the causal data-prior loss $`\mathcal{L}_t(\theta) := \mathbb{E}_{\psi \sim \pi,\, \mathcal{D}_{\text{obs}} \cup \{\mathbf{x}\} \sim P^{\psi}_{\text{obs}}}[-\log q_\theta(\mu_t(\mathbf{x}\,;\,\psi) \mid \mathbf{x}, t, \mathcal{D}_{\text{obs}})]`$ (Definition 3, Eq. 9): at each step a DGP is sampled from the prior, an observational dataset and a query $`(\mathbf{x}, t)`$ are simulated from it, and the network is scored on the probability it assigns to the true CEPO (Fig. 3, p. 5). Under a density assumption (Assumption 4, p. 30), Appendix C shows this loss has the same optima as the expected forward KL divergence between the true CEPO-PPD and $`q_\theta`$ (Proposition 4, p. 30), for a fixed treatment and a fixed sample size; in training both are randomized (Remark 2, p. 31). Point estimates of CEPOs are the means of the predicted CEPO-PPDs; CATE and ATE estimates follow from Eqs. 3 and 2, the ATE "by empirical averaging across units in $`\mathcal{D}_{\text{obs}}`$"; credible intervals come from sampling $`q_\theta(\cdot \mid \mathbf{x}, t=1, \mathcal{D}_{\text{obs}})`$ and $`q_\theta(\cdot \mid \mathbf{x}, t=0, \mathcal{D}_{\text{obs}})`$ (p. 5).

**The prior (Section 4, pp. 5–6; Appendix D.1, pp. 31–32).** The implementation restricts to binary treatment $`\mathcal{T} = \{0, 1\}`$ under strong ignorability; extensions are "left for future work" (p. 5). Each simulated DGP starts from a base table, either one of 337 OpenML tables "checked to avoid leakage" (footnote 2, p. 6) or a synthetic table from the TabPFN v1 random-network generator (p. 31). Covariates $`\mathbf{X}`$ are a random subset of columns; two other columns become $`\mu_0(\mathbf{X})`$ and $`\mu_1(\mathbf{X})`$, post-processed by a heterogeneity control that shrinks the unit-level CATE toward the sample ATE by a parameter $`\gamma`$ sampled uniformly from $`[0, 1]`$ while preserving the ATE (Eqs. 41–43, p. 32). Zero-mean noise is optionally added to form the potential outcomes, "or simply set $`Y_0 = \mu_0(X)`$ and $`Y_1 = \mu_1(X)`$" (p. 6); Appendix D.1 gives the noise form $`Y_t = \mu_t(\mathbf{x}) + \eta_t(\mathbf{x})\epsilon_t`$, with $`\eta_t`$ taken from two further base-table columns (Eq. 44, p. 32). Treatment is $`T \sim \text{Bernoulli}(\text{Sigmoid}(f(\mathbf{X})))`$ with $`f`$ constant (randomized), linear, or a random MLP (p. 32); a post-processing step with parameter $`\xi \in [0, 1]`$ pushes propensities toward 0 or 1 "to mimic poor positivity" (Eq. 45, p. 32). Because $`T`$ is generated from $`\mathbf{X}`$ alone, "This approach guarantees strong ignorability by design", and the sigmoid gives $`0 < P(T = 1 \mid \mathbf{X}) < 1`$ (p. 6). The authors state "We assume no distributional assumptions on covariates and potential outcomes" (p. 6).

**Architecture and training (p. 6; Appendix D.2, p. 33).** A PFN-style transformer encoder: each context row $`(t, \mathbf{x}, y)`$ and each query $`(t, \mathbf{x})`$ is one token (covariates padded to $`F = 100`$, no positional encodings, preserving permutation invariance); 20 layers, hidden size 384, about 20M parameters; context and query tokens attend only to context tokens, so predicted CEPO-PPDs "are mutually independent" (p. 6). Each CEPO-PPD is a histogram over $`L = 1024`$ bins on $`[-10, 10]`$ rescaled to the outcome; training minimizes a histogram loss that places a narrow Gaussian at the true CEPO (Eq. 10), an approximation to Eq. (9) that "coincides in the limit $`\sigma \to 0`$ and $`L \to \infty`$" (p. 6). Training has a predictive phase (standard PFN training, context length 16K) and a causal phase (CEPO loss, context length 2,048) (p. 33). Inference uses a default maximum context of 4,096 rows; larger tables use a retrieval step that sorts rows by a gradient-boosting "weak CATE" estimate and gives each query batch a window of rows with similar estimates (pp. 33–34). In the marketing experiments the authors "increased the model's maximum context length from the default 4,096 to 50,000 tokens", which "is sufficient for the subsampled datasets in Table 2"; because "extending beyond 50K for the *full-table* runs is not feasible in GPU memory", they "use the retrieval approach" for those runs (p. 36). Credible intervals use 10,000 samples from the predicted distribution (pp. 8, 33).

**Benchmarks and metrics (Section 5, pp. 6–8).** CATE and ATE: 100 IHDP realizations, 10 ACIC 2016 realizations and Lalonde CPS and PSID cohorts with effects supplied by RealCause (100 realizations each), 310 in all (p. 7). Metrics: relative ATE error $`|\hat\lambda - \lambda| / |\lambda|`$ and PEHE $`\sqrt{\frac{1}{N}\sum_n (\tau(\mathbf{x}^{(n)}) - \hat\tau(\mathbf{x}^{(n)}))^2}`$ (Eq. 11, p. 7), with average ranks over all 310 tasks. Baselines: DML, DR-Learner, T-, S-, X- and DA-Learner (EconML), TarNet, DragonNet and RA-Net (CATENets), IPW, BART and GRF; IPW gives only ATE (p. 6). "Importantly, we tune most of the baselines with cross-validation via grid search" (p. 6); the grids and untuned results are in Appendix D.5 (p. 35). Policy evaluation: five marketing RCTs from scikit-uplift (Hillstrom split into two tasks, Hill⁽¹⁾ men's and Hill⁽²⁾ women's merchandise e-mail vs no e-mail; Lenta, Retail Hero (X5), Megafon and Criteo), scored by normalized Qini scores, i.e., the area under the Qini curve of policies ranking units by predicted CATE (Eq. 12, p. 8). Calibration: synthetic polynomial and sinusoidal DGP families, with in-distribution and out-of-distribution (OOD) train/test pairings (pp. 8–9; Appendix D.7, pp. 36–39).

## Identification

**Stated assumptions.** "Throughout, we assume *strong ignorability*, a standard *sufficient* assumption that makes CEPOs identifiable" (p. 3), which "posits that, conditional on observed covariates, treatment assignment has positive probability for all $`t \in \mathcal{T}`$ and is independent of all potential outcomes" (p. 3); formally, Assumption 1, (i) $`Y_t \perp\!\!\!\perp T \mid \mathbf{X}`$ for all $`t`$ (Unconfoundedness) and (ii) $`P(T = t \mid \mathbf{X}) > 0`$ almost everywhere for all $`t`$ (Positivity) (p. 3). The paper elsewhere names the same condition "no unobserved confounding (ignorability or backdoor)" (p. 1) and "the strong ignorability or backdoor assumption" (p. 10). Consistency is built into the setup by defining $`Y := Y_T`$ (p. 3). No-interference, the other component of SUTVA (Disambiguation Dictionary row "SUTVA (the compound) vs Consistency + no-interference (the components)"), is not part of Assumption 1 (p. 3) but is built into the same setup: each potential outcome $`Y_t`$ is indexed only by the unit's own treatment $`t`$, and the data are "i.i.d. observations" (p. 3). Appendix A adds technical conditions for the theory: measurability of the map from parameters to laws (Assumption 2) and integrability of the CEPOs (Assumption 3) (p. 27). Proposition 1 also requires i.i.d. sampling: the setup takes "i.i.d. observations $`\mathcal{D}_{\text{obs}}`$" from the observational distribution (p. 3), the informal statement holds "for almost all $`\psi^\star \sim \pi`$ and any set of i.i.d. samples $`\mathcal{D}_{\text{obs}} \sim P^{\psi^\star}_{\text{obs}}`$" (p. 4), and the formal statement, "Under Assumptions 2 and 3", applies "if $`Z_1, Z_2, \ldots \sim P^{\psi^\star}_{\text{obs}}`$ i.i.d." (p. 28).

**Identifiability as a property of the prior.** Definition 1 calls the CEPOs identifiable when $`\mu_t`$ "can be written as a functional of the observational distribution $`P_{\text{obs}}`$" (p. 3); Appendix A restates it for a prior: $`\pi`$ is CEPO-identifiable if, for each $`t`$, there is a map $`f_t`$ such that for $`\pi`$-almost all $`\psi`$ and $`P^{\pi}_{\mathbf{X}}`$-almost all $`\mathbf{x}`$ the CEPO equals $`f_t(\mathbf{x}, [\psi])`$, a function of $`\mathbf{x}`$ and the observational equivalence class $`[\psi]`$ (p. 28). Proposition 1 (informal, p. 4; formal, p. 28) states that the posterior-predictive mean of the CEPO converges almost surely to the true CEPO, for almost all $`\psi^\star \sim \pi`$ and almost all $`\mathbf{x}`$, **if and only if** the prior is CEPO-identifiable. The proof applies Doob's consistency theorem on the quotient space of DGPs that share an observational distribution (proof sketch p. 4; Appendix B, pp. 28–30). The authors draw two design rules: the prior "must rule out non-identifiable cases", and, once identifiability holds, broadening it raises the chance that the true DGP lies in its support (Remark 2, p. 4). Remark 1 notes that Proposition 1 itself does not require ignorability and "can be extended to DGPs that are not necessarily ignorable, but whose CEPOs satisfy identifiability" (p. 4); the implementation enforces identifiability through strong ignorability.

**Paradigm (`Rubin`).** Section 2 opens "We adopt the potential–outcomes framework for causal inference" (p. 3), citing Rubin (2005); the Bayesian formulation cites Rubin (1978) (p. 3); strong ignorability cites Rubin (1974), Rosenbaum and Rubin (1983) and Peters, Janzing and Schölkopf (2017) (p. 3). No graphical identification criterion is used.

**Estimand (no `estimand` field).** The paper states "Our primary estimands of interest are the CEPOs from (1)" (p. 4); the CEPO is not in the vault's `estimand` enum. The CATE and ATE are defined as functionals of the CEPOs (Eqs. 2–3) and are the two quantities scored in Tables 1, 3, 6, 8, and the contributions name both ("the best average rank on CATE ... and competitive ATE performance", p. 2). Because the stated primary estimand is outside the enum and the alternative, a `[CATE, ATE]` array under the co-primary rule, would override the paper's own statement, no value is assigned here; the choice is left for audit.

## Results

**CATE and ATE benchmarks (Table 1, p. 7; transcribed from a high-resolution page render).** Mean ± standard error; Lalonde PEHE in thousands (×10³). In the source the best cell in each column is underlined in blue and the second best is in purple bold; here **bold** marks best and *italic* second best. No cell is highlighted in the ACIC 2016 ATE column.

| Method | PEHE IHDP | PEHE ACIC 2016 | PEHE Lalonde CPS | PEHE Lalonde PSID | PEHE avg. rank | ATE IHDP | ATE ACIC 2016 | ATE Lalonde CPS | ATE Lalonde PSID | ATE avg. rank |
|---|---|---|---|---|---|---|---|---|---|---|
| CausalPFN | **0.58±0.07** | 0.92±0.11 | **8.96±0.02** | **14.40±0.20** | **2.30±0.10** | 0.20±0.04 | 0.05±0.01 | **0.13±0.01** | 0.22±0.02 | 4.45±0.19 |
| T-Learner | *1.73±0.30* | 0.76±0.07 | *9.22±0.04* | 15.16±0.46 | *3.57±0.16* | 0.21±0.04 | 0.03±0.01 | 0.24±0.02 | *0.16±0.03* | **4.31±0.18** |
| DA-Learner | 2.07±0.36 | 0.72±0.08 | 9.39±0.06 | *14.55±0.24* | 3.60±0.16 | 0.23±0.04 | 0.03±0.01 | 0.27±0.02 | 0.20±0.03 | 4.83±0.19 |
| DragonNet | 2.16±0.25 | 2.11±0.19 | 10.93±0.15 | 16.45±0.29 | 5.99±0.18 | 0.20±0.04 | 0.06±0.02 | 0.55±0.03 | 0.47±0.03 | 6.26±0.17 |
| IPW | — | — | — | — | — | 0.24±0.04 | 0.21±0.05 | *0.17±0.01* | **0.10±0.01** | *4.41±0.21* |
| RA-Net | 2.35±0.19 | 2.35±0.25 | 11.74±0.09 | 18.33±0.43 | 7.15±0.16 | 0.20±0.04 | 0.07±0.03 | 0.74±0.02 | 0.50±0.04 | 6.78±0.17 |
| X-Learner | 3.31±0.51 | **0.60±0.08** | 12.15±0.15 | 20.28±0.49 | 7.46±0.19 | *0.16±0.04* | 0.03±0.01 | 0.84±0.03 | 0.72±0.03 | 7.31±0.19 |
| TarNet | 1.82±0.14 | 2.20±0.21 | 12.88±0.02 | 19.19±0.18 | 8.38±0.14 | 0.20±0.04 | 0.05±0.02 | 1.00±0.00 | 0.78±0.01 | 8.83±0.15 |
| S-Learner | 2.57±0.41 | 0.85±0.13 | 12.66±0.05 | 21.80±0.18 | 8.43±0.18 | 0.20±0.04 | 0.03±0.01 | 0.97±0.01 | 0.90±0.02 | 8.85±0.18 |
| BART | 2.50±0.39 | *0.68±0.11* | 12.81±0.05 | 21.36±0.16 | 8.55±0.16 | 0.44±0.09 | 0.04±0.01 | 0.99±0.01 | 0.86±0.01 | 8.99±0.18 |
| GRF | 3.67±0.61 | 1.32±0.30 | 12.33±0.06 | 22.91±0.17 | 8.82±0.18 | 0.18±0.03 | 0.07±0.02 | 0.82±0.02 | 0.85±0.02 | 8.02±0.18 |
| Forest DML | 4.53±0.73 | 1.48±0.31 | 12.95±0.04 | 22.99±0.15 | 9.83±0.17 | **0.08±0.01** | 0.05±0.01 | 1.03±0.01 | 1.05±0.01 | 9.60±0.21 |
| Forest DR Learner | 4.02±0.67 | 1.34±0.29 | 15.98±0.68 | 22.78±0.54 | 10.00±0.17 | 0.17±0.03 | 0.04±0.02 | 1.20±0.23 | 3.64±2.78 | 8.38±0.18 |

The text reads this as CausalPFN outperforming "all baselines in terms of average CATE rank, while being competitive for average ATE rank", adding that the model "is trained entirely on simulated data and *never* sees the evaluation data during pre-training" (p. 7). Figure 1 (p. 1) plots median rank against median time per 1,000 samples; the time for baselines includes hyperparameter tuning or cross-validation, while CausalPFN "requires only forward passes" (p. 2). Appendix D.4 adds that Figure 1 "does not claim that CausalPFN is intrinsically faster than every baseline; rather, it reflects practitioner-facing wall-clock time from data arrival to effects returned" (p. 34). Without baseline tuning (Table 6, p. 35), CausalPFN "attains the best (second-best) average rank on CATE (ATE)" (p. 35): PEHE rank 2.17±0.09, ATE rank 4.26±0.18 against DA-Learner's 4.15±0.19.

**Marketing RCTs (Table 2, p. 8; from the render).** Normalized Qini scores (higher is better; 1.000 = best model in the column). Hill⁽¹⁾ and Hill⁽²⁾ use the full 64k rows, the other four 50k stratified subsamples.

| Method | Hill⁽¹⁾ | Hill⁽²⁾ | Criteo | X5 | Lenta | Mega | Avg. |
|---|---|---|---|---|---|---|---|
| CausalPFN | 0.992 | 0.968 | 0.859 | 0.922 | 1.000 | 0.970 | 0.952 |
| X Learner | 0.975 | 0.980 | 1.000 | 0.937 | 0.771 | 1.000 | 0.944 |
| S Learner | 1.000 | 1.000 | 0.881 | 1.000 | 0.651 | 0.941 | 0.912 |
| DA Learner | 0.985 | 0.964 | 0.626 | 0.929 | 0.781 | 0.998 | 0.881 |
| T Learner | 0.991 | 0.972 | 0.701 | 0.964 | 0.644 | 0.986 | 0.876 |

On the full tables, using the retrieval step (Table 7, p. 36), CausalPFN's average fell to 0.924 (X5 0.746) and ranked last of the five, against S Learner's 0.985; the authors "conjecture that the relative under-performance compared to Table 2 is due to this retrieval heuristic" (p. 36) and link it to "known context-length limitations of PFN-style transformers on large tables" (p. 8). For Hillstrom the paper reads Hill⁽²⁾'s larger gains as "*suggesting focusing on women's-merchandise ad campaigns, compared to men's, can drive more gains in the number of website visits*" (p. 8).

**Calibration (Section 5, pp. 8–9; Figure 7).** A unit's true CATE is "covered" if it lies in the predicted $`100(1-\alpha)\%`$ interval; CATE coverage plotted against nominal level was "reliably calibrated under in-distribution settings but becomes severely overconfident" on OOD DGPs (p. 9). Because CATE coverage cannot be computed without the true CATE, the authors define a regression calibration on observed $`(t, \mathbf{x}, y)`$ triples and integrated coverage errors $`\text{ICE}_\mu`$ and $`\text{ICE}_\tau`$ (Eq. 13; negative values = overconfidence), observe $`\text{ICE}_\mu \le \text{ICE}_\tau`$ across all model–DGP pairs in Figure 7 (middle), and tune a softmax temperature $`\theta_T`$ by grid search "to drive $`\text{ICE}_\mu`$ to zero using a 5-fold calibration on the observational data" (p. 9). After temperature scaling, "CausalPFN's overconfidence on the OOD test-sets disappears" (p. 9). The authors note that regression intervals combine epistemic uncertainty with aleatoric noise in $`Y`$, "so $`\text{ICE}_\mu`$ is biased", while still giving "a useful signal" (p. 9). For the large pre-trained model, Appendix D.7 reports that it "generally appears conservative", attributes this possibly to the Gaussian smoothing in the histogram loss, and shows post-hoc regression calibration bringing the curves closer to the diagonal on synthetic data and on IHDP, ACIC 2016 and Lalonde (Figures 12–14, p. 39; text p. 37).

**TabPFN comparison (Table 3, p. 10; from the render).** The comparator is "the latest version of TabPFN [43]" (p. 9), the model the appendix cites as "TabPFN v2 [43]" and calls "a newer and stronger model" whose "training data is not publicly available", the stated reason the prior uses "the v1 generator to ensure transparent evaluation and leakage control" (p. 31). TabPFN's regression output is used as a CEPO proxy, and TabPFN⋆ is TabPFN fine-tuned on the causal prior "for 48 hours on an H100 GPU" (p. 9).

| Method | PEHE IHDP | PEHE ACIC 2016 | PEHE Lalonde CPS (×10³) | PEHE Lalonde PSID (×10³) | ATE IHDP | ATE ACIC 2016 | ATE Lalonde CPS | ATE Lalonde PSID |
|---|---|---|---|---|---|---|---|---|
| CausalPFN | 0.58±0.07 | 0.92±0.11 | 8.96±0.02 | 14.40±0.20 | 0.20±0.04 | 0.05±0.01 | 0.13±0.01 | 0.22±0.02 |
| TabPFN⋆ | 0.90±0.16 | 0.47±0.05 | 8.97±0.06 | 14.90±0.95 | 0.21±0.04 | 0.03±0.01 | 0.17±0.02 | 0.22±0.08 |
| TabPFN | 0.95±0.20 | 0.54±0.08 | 9.45±0.19 | 18.7±0.83 | 0.21±0.04 | 0.03±0.01 | 0.32±0.05 | 0.60±0.07 |

The text: TabPFN "is surprisingly competitive without any causal tuning, yet CausalPFN outperforms it on every benchmark except ACIC 2016", and fine-tuning "confirms the added value of identifiable priors for causal effect estimation" (p. 9).

**Context size and dimensionality (Appendix D.3, Tables 4–5, p. 34; from the render).** On synthetic polynomial DGPs (50 datasets per configuration, test size 100), CausalPFN's PEHE with 10 covariates fell from 1.34±0.02 at 10 rows to 0.46±0.01 at 500, 0.29±0.01 at 5,000 and 0.31±0.01 at 10,000 rows ("a slight plateau at very large contexts"), while the best baseline at 10,000 rows (T-Learner) was 0.81±0.02. With 1,000 rows, CausalPFN's PEHE rose from 0.08±0.00 at 1 covariate to 1.01±0.02 at 100, 1.28±0.02 at 500 and 1.32±0.02 at 1,000 covariates; the gap "narrows as the number of covariates grows", which the authors say is "likely due to training exposure being limited to up to 100 dimensions" (p. 34).

**Do-PFN (Appendix E, Table 8, p. 40).** Against the concurrent Do-PFN (Robertson et al. 2025), PEHE for Do-PFN was 6.07±0.89 (IHDP), 4.11±0.52 (ACIC 2016), 12.01±0.03 and 20.91±0.14 (Lalonde CPS and PSID, ×10³), and ATE relative error 0.57±0.10, 0.67±0.04, 0.87±0.01 and 0.92±0.01; the CausalPFN row equals its Table 1 row.

## Figures

### Figure 1 (page 1)
![Figure 1](../source-figures/balazadeh-meresht-2025-causalpfn-amortized-causal-effect-estimation/raw/fig-01-page-1.png)

*Figure 1: Time vs. Performance. Comparison across 310 causal inference tasks from IHDP, ACIC, and Lalonde. CausalPFN achieves the best average rank (by precision in estimation of heterogeneous effect) while being much faster than other baselines. Source: Balazadeh Meresht, Kamkari, Thomas, Ma, Li, Cresswell & Krishnan (2025), Adv Neural Inf Process Syst 38:172106–172145, doi:10.52202/085713-5184, p. 1.*

*Figure from Balazadeh Meresht et al. (2025), [original source](https://doi.org/10.52202/085713-5184). © its authors or publisher; not covered by this repository's licence.*

### Figure 2 (page 2)
![Figure 2](../source-figures/balazadeh-meresht-2025-causalpfn-amortized-causal-effect-estimation/raw/fig-02-page-2.png)

*Figure 2: Traditional Causal Inference vs. CausalPFN. (Left): A domain expert manually builds or selects an estimator for a DGP that they deem appropriate for the given data. (Right): The domain expert simulates diverse DGPs for pre-training, and a transformer learns to amortize causal inference automatically. Source: Balazadeh Meresht, Kamkari, Thomas, Ma, Li, Cresswell & Krishnan (2025), Adv Neural Inf Process Syst 38:172106–172145, doi:10.52202/085713-5184, p. 2.*

*Figure from Balazadeh Meresht et al. (2025), [original source](https://doi.org/10.52202/085713-5184). © its authors or publisher; not covered by this repository's licence.*

### Figure 3 (page 5)
![Figure 3](../source-figures/balazadeh-meresht-2025-causalpfn-amortized-causal-effect-estimation/raw/fig-03-page-5.png)

*Figure 3: Causal Data-Prior Training. At each iteration an index $`\psi_i \sim \pi`$ is sampled (left), yielding the DGP $`P^{\psi_i}(\mathbf{X}, T, \{Y_t\}_{t \in \mathcal{T}}, Y)`$. From this DGP we simulate an observational context $`\mathcal{D}_{\text{obs}}`$ and a query $`(\mathbf{x}, t)`$ with its true $`\mu_t(\mathbf{x}\,;\,\psi_i)`$ (center). Passing $`(\mathbf{x}, t, \mathcal{D}_{\text{obs}})`$ through the transformer predicts the CEPO-PPD $`q_\theta(\cdot \mid \mathbf{x}, t, \mathcal{D}_{\text{obs}})`$ (in yellow), which is derived from an implicit posterior $`\pi(\cdot \mid \mathcal{D}_{\text{obs}})`$ that is never explicitly computed (right). We train $`\theta`$ to minimize the causal data-prior loss (bottom). Source: Balazadeh Meresht, Kamkari, Thomas, Ma, Li, Cresswell & Krishnan (2025), Adv Neural Inf Process Syst 38:172106–172145, doi:10.52202/085713-5184, p. 5.*

*Figure from Balazadeh Meresht et al. (2025), [original source](https://doi.org/10.52202/085713-5184). © its authors or publisher; not covered by this repository's licence.*

### Figure 4 (page 5)
![Figure 4](../source-figures/balazadeh-meresht-2025-causalpfn-amortized-causal-effect-estimation/raw/fig-04-page-5.png)

*Figure 4: Prior construction. Sample diverse base tables (OpenML or synthetic TabPFN), select covariates $`X`$, draw treatment $`T`$ with a random propensity model, select columns $`\mu_0, \mu_1`$ and add zero-mean noise to form $`Y_0, Y_1`$, and $`Y`$. Source: Balazadeh Meresht, Kamkari, Thomas, Ma, Li, Cresswell & Krishnan (2025), Adv Neural Inf Process Syst 38:172106–172145, doi:10.52202/085713-5184, p. 5.*

*Figure from Balazadeh Meresht et al. (2025), [original source](https://doi.org/10.52202/085713-5184). © its authors or publisher; not covered by this repository's licence.*

### Figure 5 (page 7)
![Figure 5](../source-figures/balazadeh-meresht-2025-causalpfn-amortized-causal-effect-estimation/raw/fig-05-page-7.png)

*Figure 5: Architecture, Training, and Inference Details. (Left): An observational data, and a batch of queries along with their true CEPO values are sampled from the prior. Each observational row forms a context token, while query tokens consist of only the treatment and covariates. (Middle): The context and query tokens are fed into a transformer encoder with an asymmetric attention masking, where both context and query tokens attend only to the context tokens. (Bottom-Right): The output tokens are projected into a 1024-dimensional logit vector and softmaxed to form a discretized CEPO-PPD. Then, the true CEPO value corresponding to each output token is smoothed by adding narrow-width Gaussian, and training is done by minimizing the cross-entropy (histogram) loss. (Top-Right): At inference time, the CEPO-PPD mean is used as the point estimate. Source: Balazadeh Meresht, Kamkari, Thomas, Ma, Li, Cresswell & Krishnan (2025), Adv Neural Inf Process Syst 38:172106–172145, doi:10.52202/085713-5184, p. 7.*

*Figure from Balazadeh Meresht et al. (2025), [original source](https://doi.org/10.52202/085713-5184). © its authors or publisher; not covered by this repository's licence.*

### Figure 6 (page 8)
![Figure 6](../source-figures/balazadeh-meresht-2025-causalpfn-amortized-causal-effect-estimation/raw/fig-06-page-8.png)

*Figure 6: Hill(1) & Hill(2) Qini curves. Source: Balazadeh Meresht, Kamkari, Thomas, Ma, Li, Cresswell & Krishnan (2025), Adv Neural Inf Process Syst 38:172106–172145, doi:10.52202/085713-5184, p. 8.*

*Figure from Balazadeh Meresht et al. (2025), [original source](https://doi.org/10.52202/085713-5184). © its authors or publisher; not covered by this repository's licence.*

### Figure 7 (page 9)
![Figure 7](../source-figures/balazadeh-meresht-2025-causalpfn-amortized-causal-effect-estimation/raw/fig-07-page-9.png)

*Figure 7: Calibration. (Left): CATE coverage vs. nominal credibility. In-distribution DGPs (blue) lie on or above the diagonal (calibrated/conservative), while OOD DGPs (orange) fall below it (overconfident). (Middle): Across model–DGP pairs, CATE ICE (x-axis) exceeds regression ICE (y-axis). (Right): Temperature scaling based on regression ICE ensures the model is either calibrated or conservative for both in- and out-of-distribution DGPs. Source: Balazadeh Meresht, Kamkari, Thomas, Ma, Li, Cresswell & Krishnan (2025), Adv Neural Inf Process Syst 38:172106–172145, doi:10.52202/085713-5184, p. 9.*

*Figure from Balazadeh Meresht et al. (2025), [original source](https://doi.org/10.52202/085713-5184). © its authors or publisher; not covered by this repository's licence.*

In the middle panel the two y-axis ticks below 0.0 read "0.2" and "0.4" on a page render, with no minus sign visible at that resolution; whether the PDF omits the minus signs is unconfirmed.

### Figure 8 (page 37)
![Figure 8](../source-figures/balazadeh-meresht-2025-causalpfn-amortized-causal-effect-estimation/raw/fig-09-page-37.png)

*Figure 8: CATE and regression calibration curves for synthetic sinusoidal datasets, before calibration. Models are trained on Linear/Sinusoidal (L1)/Sinusoidal (L2) datasets and tested on Linear/Sinusoidal (L1)/Sinusoidal (L2)/Sinusoidal (L3) benchmarks. Source: Balazadeh Meresht, Kamkari, Thomas, Ma, Li, Cresswell & Krishnan (2025), Adv Neural Inf Process Syst 38:172106–172145, doi:10.52202/085713-5184, p. 37.*

*Figure from Balazadeh Meresht et al. (2025), [original source](https://doi.org/10.52202/085713-5184). © its authors or publisher; not covered by this repository's licence.*

### Figure 9 (page 38)
![Figure 9](../source-figures/balazadeh-meresht-2025-causalpfn-amortized-causal-effect-estimation/raw/fig-10-page-38.png)

*Figure 9: CATE and regression calibration curves for synthetic sinusoidal datasets, after calibration. Models are trained on Linear/Sinusoidal (L1)/Sinusoidal (L2) datasets and tested on Linear/Sinusoidal (L1)/Sinusoidal (L2)/Sinusoidal (L3) benchmarks. Source: Balazadeh Meresht, Kamkari, Thomas, Ma, Li, Cresswell & Krishnan (2025), Adv Neural Inf Process Syst 38:172106–172145, doi:10.52202/085713-5184, p. 38.*

*Figure from Balazadeh Meresht et al. (2025), [original source](https://doi.org/10.52202/085713-5184). © its authors or publisher; not covered by this repository's licence.*

### Figure 10 (page 38)
![Figure 10](../source-figures/balazadeh-meresht-2025-causalpfn-amortized-causal-effect-estimation/raw/fig-11-page-38.png)

*Figure 10: CATE and regression calibration curves for synthetic polynomial datasets, before calibration. Models are trained on Quadratic/Cubic datasets and tested on Quadratic/Cubic/Quartic ones. Source: Balazadeh Meresht, Kamkari, Thomas, Ma, Li, Cresswell & Krishnan (2025), Adv Neural Inf Process Syst 38:172106–172145, doi:10.52202/085713-5184, p. 38.*

*Figure from Balazadeh Meresht et al. (2025), [original source](https://doi.org/10.52202/085713-5184). © its authors or publisher; not covered by this repository's licence.*

### Figure 11 (page 39)
![Figure 11](../source-figures/balazadeh-meresht-2025-causalpfn-amortized-causal-effect-estimation/raw/fig-12-page-39.png)

*Figure 11: CATE and regression calibration curves for synthetic polynomial datasets, after calibration. Models are trained on Quadratic/Cubic datasets and tested on Quadratic/Cubic/Quartic ones. Source: Balazadeh Meresht, Kamkari, Thomas, Ma, Li, Cresswell & Krishnan (2025), Adv Neural Inf Process Syst 38:172106–172145, doi:10.52202/085713-5184, p. 39.*

*Figure from Balazadeh Meresht et al. (2025), [original source](https://doi.org/10.52202/085713-5184). © its authors or publisher; not covered by this repository's licence.*

### Figure 12 (page 39)
![Figure 12](../source-figures/balazadeh-meresht-2025-causalpfn-amortized-causal-effect-estimation/raw/fig-13-page-39.png)

*Figure 12: CausalPFN's CATE calibration on sinusoidal datasets, before and after calibration. Source: Balazadeh Meresht, Kamkari, Thomas, Ma, Li, Cresswell & Krishnan (2025), Adv Neural Inf Process Syst 38:172106–172145, doi:10.52202/085713-5184, p. 39.*

*Figure from Balazadeh Meresht et al. (2025), [original source](https://doi.org/10.52202/085713-5184). © its authors or publisher; not covered by this repository's licence.*

### Figure 13 (page 39)
![Figure 13](../source-figures/balazadeh-meresht-2025-causalpfn-amortized-causal-effect-estimation/raw/fig-14-page-39.png)

*Figure 13: CausalPFN's CATE calibration on polynomial datasets, before and after calibration. Source: Balazadeh Meresht, Kamkari, Thomas, Ma, Li, Cresswell & Krishnan (2025), Adv Neural Inf Process Syst 38:172106–172145, doi:10.52202/085713-5184, p. 39.*

*Figure from Balazadeh Meresht et al. (2025), [original source](https://doi.org/10.52202/085713-5184). © its authors or publisher; not covered by this repository's licence.*

### Figure 14 (page 39)
![Figure 14](../source-figures/balazadeh-meresht-2025-causalpfn-amortized-causal-effect-estimation/raw/fig-15-page-39.png)

*Figure 14: CausalPFN's CATE calibration on standard benchmarks, before and after calibration. Source: Balazadeh Meresht, Kamkari, Thomas, Ma, Li, Cresswell & Krishnan (2025), Adv Neural Inf Process Syst 38:172106–172145, doi:10.52202/085713-5184, p. 39.*

*Figure from Balazadeh Meresht et al. (2025), [original source](https://doi.org/10.52202/085713-5184). © its authors or publisher; not covered by this repository's licence.*

<!-- Page numbering: each heading's "(page N)" is the manifest page_no, which here equals the PDF's printed page (no cover sheet). Docling ground truth (raw/) holds 15 crops: the 14 figures (fig-01 to fig-07 = Figures 1-7; fig-09 to fig-15 = Figures 8-14) and fig-08-page-35, a crop of Table 6 (manifest label "Table 6", Tier-1 caption), which is a table, not a figure, and is excluded from this view; Table 6 is cited in ## Results. Algorithm 1 (p. 33) was not extracted as a figure. No publisher furniture was extracted. The manifest has Figure 7 (fig-07) with no caption (all tiers null, low-needs-review) and Tier-3 page-adjacency labels for Figures 1, 11 and 12 (fig-01, fig-12, fig-13), all of which name the correct figure; Docling's Figure 1 caption is truncated after "(by precision in estimation of heterogeneous effect)". The manifest is left unedited (Convention 11). All 15 crops were opened via a labelled contact sheet. Captions are transcribed from the PDF and checked against the renders of PDF pp. 1, 2, 5, 7, 8, 9, 37, 38 and 39. Tables 1-8 were not copied to the manifest (Docling reported 9 tables); Tables 1, 2, 3, 4, 5, 7 and 8 are transcribed or cited in ## Results from page renders, Table 6 in part. Figure-label inventory: 14 figure labels (Figures 1-7 main text, 8-14 Appendix D.7), 8 table labels and 1 algorithm; all 14 figures extracted. -->

## Limitations

- **Strong ignorability is assumed and is "an untestable assumption in practice" (p. 10).** The authors: "Without this condition, CausalPFN has no guarantees of validity. Domain expertise still remains essential to determine whether this method is appropriate or whether alternative approaches should be used" (p. 10). The prior generates ignorable DGPs by construction (p. 6).
- **Asymptotic, well-specified theory only.** Proposition 1 is asymptotic, assumes i.i.d. samples (pp. 4, 28), and assumes the true DGP lies in the prior's support; "We lack finite-sample theory characterizing the estimator's behavior in practical settings" (p. 10). The forward-KL equivalence is proved only for fixed $`t`$ and fixed $`n`$ (Remark 2, p. 31) and under the density assumption, Assumption 4 (p. 30).
- **Out-of-distribution miscalibration.** Credible intervals were "severely overconfident" on OOD DGPs before temperature scaling (p. 9); the large model was generally conservative (p. 37).
- **Scale.** "Performance degradation is evident on the largest marketing tables (Table 7)" (p. 10); training used at most 2,048 rows and 100 covariates in the causal phase, and the gap to baselines narrowed with more covariates (pp. 33–34).
- **Binary treatment only in the implementation;** continuous treatments are "fully unexplored" (p. 10).
- **Simulated or semi-synthetic ground truth** for all CATE/ATE and calibration results; the marketing RCTs are scored by Qini curves, not against known effects (pp. 7–8).
- **Inconsistencies in the source, recorded as printed and not reconciled:**
  - The abstract claims "superior average performance on heterogeneous and average treatment effect estimation benchmarks (IHDP, Lalonde, ACIC)" (p. 1); the contributions say "competitive ATE performance" (p. 2), and in Table 1 CausalPFN's ATE average rank (4.45±0.19) is third, after T-Learner (4.31±0.18) and IPW (4.41±0.21) (p. 7).
  - Training compute: the paper checklist states "We use a single A100 GPU for 7 days to train the base CausalPFN" (p. 22, from the render); Appendix D.2 states "We use four A100 GPUs trained for at most one week for the initial phase, and two days on an H100 for the second phase" (p. 33).
  - The four large marketing datasets are described as "each with ∼10⁶ rows" (p. 8), while Table 7's caption gives X5 200K, Lenta 687K, Mega 600K and Criteo 2.5M rows (p. 36).
  - Section 5 calls the policy-evaluation benchmarks "five large marketing RCTs from the scikit-uplift library" (p. 8); Appendix D.6 describes Megafon as "Synthetic yet domain-faithful data released for the MegaFon Uplift competition", in which "Users are randomly offered a telecom upsell offer (treatment)" (p. 36).
  - Appendix D.3 says "CausalPFN consistently outperforms the baselines" as covariates grow (p. 34); in Table 5 it ties T-Learner at 500 covariates (1.28±0.02) and ties DA-Learner and T-Learner at 1,000 (1.32±0.02).
  - Section 5 describes the calibration-DGP noise as "drawn from a standard Uniform, Gaussian, or Laplace" (p. 8); Appendix D.7 specifies Uniform(−1, 1) (p. 36).
  - Table 7's caption reads "All datasets use full stratified subsamples" (p. 36).
  - Strong ignorability is defined in prose as treatment assignment that, "conditional on observed covariates", "is independent of all potential outcomes" (p. 3), a joint independence, while Assumption 1(i) states the per-$`t`$ form $`Y_t \perp\!\!\!\perp T \mid \mathbf{X}`$ for all $`t`$ (p. 3). The prior meets the prose form: since $`T`$ "is determined solely from $`\mathbf{X}`$, it is conditionally independent from the potential outcomes $`Y_0, Y_1`$" (p. 6). The vault's assumption pages report "strong ignorability" as full exchangeability plus positivity and "weak ignorability" as exchangeability plus positivity (`wiki/assumptions/conditional-exchangeability.md:L61`; `wiki/assumptions/positivity.md:L67`).

## Connections

- [src-li-2024-sta640-ch04-2-machine-learning](src-li-2024-sta640-ch04-2-machine-learning.md): the vault's survey of machine-learning CATE estimators (S-, T- and DR-learners, DML, BART, causal forests), the family CausalPFN is benchmarked against. Not cited by this paper; the paper cites several of the underlying works (Künzel et al. 2019, Chernozhukov et al. 2018, Hill 2011, Athey et al. 2019).
- [src-feuerriegel-2024-causal-machine-learning-treatment-outcomes](src-feuerriegel-2024-causal-machine-learning-treatment-outcomes.md): review of causal machine learning for treatment-outcome estimation. Not cited by this paper.
- [src-li-2024-sta640-ch10-bayesian-causal](src-li-2024-sta640-ch10-bayesian-causal.md): Bayesian causal inference; this paper builds on the Bayesian formulation of causal inference, citing Rubin (1978) among others for it (p. 3). The deck itself is not cited by this paper.
- [src-li-2024-sta640-ch04-1-subgroup-analysis](src-li-2024-sta640-ch04-1-subgroup-analysis.md): the vault's source for the ITE-versus-CATE distinction. Not cited by this paper.
- [src-liu-2026-ai-powered-bayesian-generative-causal-inference](src-liu-2026-ai-powered-bayesian-generative-causal-inference.md): another Bayesian deep-learning effect estimator with posterior intervals, fitted per dataset rather than amortized. Not cited by this paper.
- [conditional-exchangeability](../assumptions/conditional-exchangeability.md) (assumes): Assumption 1(i), "Unconfoundedness" (p. 3).
- [positivity](../assumptions/positivity.md) (assumes): Assumption 1(ii), "Positivity" (p. 3); the prior deliberately includes low-positivity DGPs (p. 32).

## Common confusions

- **CATE vs ITE.** The paper's unit-level quantity is the CATE $`\tau(\mathbf{x}) = \mathbb{E}[Y_1 - Y_0 \mid \mathbf{X} = \mathbf{x}]`$, a conditional mean; PEHE in Eq. (11) is computed against ground-truth CATE values $`\tau(\mathbf{x}^{(n)})`$, not against unit-level differences $`Y_1 - Y_0`$ (p. 7). Scope of the following negative claim: the text layer of all 40 pages, searched for "ITE", "ITEs" and "individual(ized) treatment"; the body never uses "individual treatment effect" or "ITE", and the phrase appears only in the titles of three cited references (one as "individualized treatment effects").
- **CEPO vs regression function.** Under strong ignorability $`\mu_t(\mathbf{x})`$ equals $`\mathbb{E}[Y \mid T = t, \mathbf{X} = \mathbf{x}]`$ (this page's gloss, the standard consequence of Assumption 1; the paper does not write the identity out). The CEPO-PPD captures epistemic uncertainty about $`\mu_t`$, whereas the regression calibration's intervals for observed $`y`$ also contain aleatoric noise, which is why the authors call $`\text{ICE}_\mu`$ biased (p. 9). Appendix E contrasts CausalPFN's target, the expectation $`\mathbb{E}[Y_t \mid \mathbf{X} = \mathbf{x}]`$, with Do-PFN's distribution over $`Y_t`$ (p. 40).
- **Identifiability vs identifying assumption.** The paper keeps them apart: Definition 1 defines CEPO-identifiability as a property (CEPOs as functionals of $`P_{\text{obs}}`$), and strong ignorability is introduced as "a standard *sufficient* assumption that makes CEPOs identifiable" (p. 3). Unusually, identifiability is then predicated of the prior (p. 28), meaning almost every DGP in its support has identifiable CEPOs.
- **Identification vs estimation.** Proposition 1 links the two: identifiability of the prior is necessary and sufficient for the posterior-predictive mean of the CEPO to converge almost surely to the true CEPO (p. 4). Estimation is the trained network's approximation of the CEPO-PPD, whose quality is checked empirically.
- **Counterfactual consistency vs estimator consistency.** The setup's definition "the observed (factual) outcome is $`Y := Y_T`$" (p. 3) is counterfactual consistency, which links counterfactual outcomes to observed data (`wiki/assumptions/consistency.md:L22`). The paper uses the word in the estimator sense, convergence to the true parameter as $`n \to \infty`$ (`wiki/sources/src-hernan-2020-what-if-ch1-a-definition-of-causal-effect.md:L124`): "asymptotically consistent" (p. 2), "Consistent Estimation of CEPOs" and "for the consistency result to hold" (p. 4), "Doob's consistency theorem" (pp. 27–28) and Appendix B, "Consistency Result" (p. 28). The two senses differ: "the term 'consistency' when applied to estimators has a different meaning from that which it has when applied to counterfactual outcomes" (`wiki/sources/src-hernan-2020-what-if-ch1-a-definition-of-causal-effect.md:L124`; `wiki/assumptions/consistency.md:L95`).
- **Credible intervals vs confidence intervals.** The intervals are Bayesian credible intervals from the CEPO-PPD; their "Bayesian coverage" (p. 9) is assessed on synthetic DGPs (pp. 8–9). Table "± Standard Error" values are across benchmark realizations, not credible intervals.

## Quotes

> Throughout, we assume *strong ignorability*, a standard *sufficient* assumption that makes CEPOs identifiable. (p. 3)

> This approach guarantees strong ignorability *by design*: since treatment $`T`$ is determined solely from $`\mathbf{X}`$, it is conditionally independent from the potential outcomes $`Y_0, Y_1`$. (p. 6)

> Thus, identifiability is both necessary and sufficient to ensure that $`\mu_t`$ is constant throughout the equivalence class, and for the consistency result to hold. (p. 4)

> Our approach fundamentally assumes strong ignorability, which is an untestable assumption in practice. Without this condition, CausalPFN has no guarantees of validity. (p. 10)

> However, direct CATE calibration is impossible because $`\tau(\mathbf{x})`$ is never observed at test-time. (p. 9)

## Open Questions

- The prior is ignorable by construction, so CausalPFN will return effect estimates for any dataset; what diagnostic, if any, could signal that a real dataset lies outside the prior's support (for example through the regression-calibration error)?
- Proposition 1 requires the true DGP to be in the prior's support; how much of the strong benchmark performance reflects the closeness of the RealCause-based Lalonde and the IHDP/ACIC generating processes to the OpenML/TabPFN-based prior?
- The retrieval heuristic for large tables uses a gradient-boosting weak CATE estimate; does that reintroduce the per-dataset model choice the method sets out to remove?

## Personal Notes

<!-- User's reflection zone. AI does not read or write this section (Convention 7). -->

<!--
## __ingest_review

Tier 1 light review (2026-10-06, drafted_by claude(claude-opus-5-5), ingest-only session):

1. Source-grounding: yes. Claims cite the paper by printed page (= PDF page); sources: holds the one citation_key.
2. Out-of-source: yes. Connections entries the paper does not cite (STA640 Ch 4.1, 4.2 and 10, Feuerriegel 2024, Liu 2026) are labelled as vault links; the two assumption pages are linked to the paper's own Assumption 1 parts. Cited works without a vault page (Rubin 1974/1978/2005, Rosenbaum and Rubin 1983, Peters et al. 2017, Pearl 2009, Do-PFN 2025, TabPFN) are named in prose only.
3. Term-drift: yes. Checked against the Disambiguation rows "Individual treatment effect (ITE) vs Conditional average treatment effect (CATE)" (handoff requirement; the paper uses CATE throughout and defines PEHE against CATE values; "ITE" does not occur in the body), "Identification vs Estimation" (handoff requirement; Proposition 1 ties identifiability of the prior to consistency of the estimator, recorded in ## Identification and ## Common confusions) and "Identifiability vs Identifying assumption" (Definition 1 vs Assumption 1, p. 3; identifiability predicated of the prior, p. 28). "Unconfoundedness" and "Positivity" are the paper's labels, linked to the conditional-exchangeability and positivity assumption pages.
4. Common confusions: yes. Section present; row citations not required on source pages (v2.23).
5. Quantitative fidelity: yes. Tables 1, 2, 3, 4, 5 and 7 read from 250-dpi crops of PDF pp. 7, 8, 10, 34 and 36; Table 8 from the p. 40 render; Table 6 cells from the p. 35 render. Table 2 and Table 7 averages and the 310-task total checked by arithmetic; CausalPFN's row checked equal across Tables 1, 3 and 8.
6. Negation & qualification fidelity: yes. Kept: "no guarantees of validity", "never sees the evaluation data", "does not claim that CausalPFN is intrinsically faster than every baseline", "We lack finite-sample theory", "only for regression and classification, not for causal inference", "impossible because τ(x) is never observed".
7. Causal vs associational language: yes. The paper's "causal effects" wording is attributed to it; benchmark results are reported as error metrics against simulated or semi-synthetic truths; the Hillstrom marketing suggestion is quoted, not restated as a finding.
8. Cross-page conflict: no conflict with an existing canonical page; no ## Knowledge Conflict block.

Frontmatter: study_design methods-paper. paradigm Rubin: the paper states "We adopt the potential–outcomes framework" (p. 3) citing Rubin 2005, and "backdoor" appears only as a second name for strong ignorability (pp. 1, 10); candidates Rubin / hybrid, first-party text resolves to Rubin. No estimand field: the stated primary estimands are the CEPOs (p. 4), not in the enum; CATE and ATE are both evaluated, so [CATE, ATE] is the alternative left for audit. Author names: bib record (Balazadeh Meresht; Bingru Li; Ma before Li) vs PDF title page (Balazadeh; Benson Li; Li before Ma), both recorded in the header. Locator rendering: PDF pp. 1-10, 22, 26-40 rendered; pp. 11-21 and 23-25 (references, rest of the checklist) from the text layer.
-->
