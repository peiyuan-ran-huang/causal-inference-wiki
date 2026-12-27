---
title: "Causality — Epilogue: The art and science of cause and effect"
type: source
tags: [causal-models, causal-diagrams, intervention, identification, do-calculus, confounding]
created: 2026-11-25
last_updated: 2026-12-27
status: draft
sources: [pearl2009causalitymodelsreasoning]
citation_key: pearl2009causalitymodelsreasoning
study_design: textbook-chapter
paradigm: Pearl
drafted_by: codex(unreported)
doi: 10.1017/CBO9780511803161.014
book_doi: 10.1017/CBO9780511803161
isbn: "9780521895606"
edition: 2
book_section: epilogue
book_pages: [401, 428]
---
> **Status: draft.** This page was drafted by an AI model. It has not yet passed this wiki's AI audit or its cross-model check. The maintainer has not reviewed it. See [About this reader edition](../../README.md).

**Original source:** [doi:10.1017/CBO9780511803161.014](https://doi.org/10.1017/CBO9780511803161.014)

# Causality — Epilogue: The art and science of cause and effect

## TL;DR

Pearl uses a public lecture to show how a causal model predicts what will happen when an intervention replaces a mechanism. The circuit example shows how model structure determines the intervention's consequences. The smoking–cancer and covariate-selection examples show how graphical assumptions determine whether observational data identify an effect (pp. 414–427).

## Background

The 2009 second-edition Epilogue presents Pearl's 1996 UCLA Faculty Research Lectureship talk. The publisher PDF (DOI [10.1017/CBO9780511803161.014](https://doi.org/10.1017/CBO9780511803161.014)) uses printed pp. 401–428, corresponding to PDF pp. 1–28. The chapter gives November 1996 on p. 401. The [author's online transcript](https://bayes.cs.ucla.edu/LECTURE/lecture_sec1.htm) gives October 29, 1996. The exact lecture date is unresolved here.

Pearl divides the talk into a historical sketch, the representation of causal knowledge, and applications in statistics and social science (pp. 401–402). He uses Hume's discussion of regularities to pose two questions: how people acquire causal knowledge, and what that knowledge enables them to do. The observed sequence of a rooster crowing and the sun rising motivates the first question. The consequences of making the rooster crow earlier motivate the second. In the robot example, the questions become how a system learns from limited actions and noisy observations and how it uses causal information supplied by its programmer (pp. 406–408, 412–414).

## Methods

- **Mechanisms and interventions.** A diagram identifies which equation governs each variable and which mechanisms retain their form when a particular input, component, or equation is changed. To set $`Y=y`$ externally, replace the equation governing $`Y`$ with $`Y=y`$, keep the other mechanisms, and solve the resulting system. Pearl uses the boundary of the system under study to explain how outside intervention gives direction to otherwise symmetric equations (pp. 414–421; slides 29, 32–39).
- **Randomization and policy.** In the treatment example, experimental assignment replaces the mechanism through which socioeconomic conditions affect treatment choice. Random assignment supplies an external input, with the exposition assuming patients follow the assigned treatment. The recovery mechanism can still depend on both treatment and socioeconomic conditions. In the taxation example, historical tax decisions respond to economic conditions; the intervention used for evaluation severs that link to compare alternative tax policies under the same conditions (pp. 417–419; slides 34–35).
- **Causal calculus.** Pearl uses the grass example to introduce $`P(\mathrm{Rain}\mid\mathrm{Wet})`$ and $`P(\mathrm{Rain}\mid do(\mathrm{Wet}))`$. Wet grass can be evidence of rain. In the example, setting the grass to wet leaves the probability of rain at $`P(\mathrm{Rain})`$. The three rules in slide 45 let the analyst drop an irrelevant observation, exchange an action and an observation, or drop an irrelevant action when the appropriate modified graph gives the required separation (pp. 421–423; slides 43–45).

## Identification

**Smoking, tar, and cancer (pp. 423–425; slides 46–47).** Pearl contrasts a causal-link graph with a graph where an unmeasured genotype is a common cause of smoking and cancer. With both a smoking-to-cancer link and the common cause allowed, the effect is unidentified from smoking and cancer alone in the combined graph. The refined graph has $`S\to T\to C`$ and an unmeasured parent of $`S`$ and $`C`$, where $`S`$ denotes smoking, $`T`$ tar deposits, and $`C`$ cancer. It has no second directed path from $`S`$ to $`C`$, no open backdoor path from $`S`$ to $`T`$, and $`S`$ blocks the backdoor paths from $`T`$ to $`C`$. Measured tar supplies the intermediate variable for the displayed front-door derivation under that graph.

**Covariate selection (pp. 425–427; slides 50–56).** The input is an assumed graph and a set of candidate measurements. The demonstration first checks that $`Z_1,Z_2`$ are not descendants of $`X`$. It then drops non-ancestors of $`\{X,Y,Z_1,Z_2\}`$ and arrows out of $`X`$, connects parents of common children, makes the edges undirected, and removes $`Z_1`$ and $`Z_2`$. Disconnection of $`X`$ and $`Y`$ in the resulting graph supplies the adjustment test in the example. The calculation concerns adjustment for a total effect in the specified graph.

## Results

- **Circuit (pp. 416–417; slides 32–33).** The models $`Y=2X,\ Z=Y+1`$ and $`X=Y/2,\ Y=Z-1`$ entail the same preintervention constraints. After setting $`Y=0`$, the first gives $`Z=1`$. The second gives $`X=0`$ and leaves $`Z`$ unconstrained by the remaining equations. These results depend on which equation the circuit design identifies as the mechanism for $`Y`$.
- **Front-door formula (p. 424; slide 47).** With lower-case letters denoting levels of the variables, the derivation ends at

```math
P(c\mid do(s))=\sum_t P(t\mid s)\sum_{s'}P(c\mid t,s')P(s').
```

The displayed result is an identifying functional of observational probabilities for the refined graph, with conditionals evaluated where they are defined.
- **Adjustment (pp. 425–427; slides 51–56).** In the worked graph the test disconnects $`X`$ and $`Y`$, so adjustment for the two candidate measurements is sufficient. The Berkeley example motivates the need for an adjustment criterion: Pearl describes higher aggregate admission for men and a slight overall shift toward women in the department-level comparison, relating the reversal to which departments applicants chose. The [original study](https://doi.org/10.1126/science.187.4175.398) was published in 1975 using fall 1973 applications. The adjusted comparison and the aggregate comparison address different quantities; the example does not give a universal prescription to stratify whenever rates reverse.

## Figures

> The figures of this book are not shown in this public edition, out of respect for the copyright of its authors and publisher. The captions are kept, and the figures can be seen in [the book itself](https://doi.org/10.1017/CBO9780511803161.014).

Docling produced 58 raw images from 58 numbered slides. The images cover 55 distinct slides. Slides 28, 39, and 48 (printed pp. 414, 420, and 424) and the complete slides 7, 12, and 24, whose exports were partial, were cut from the PDF. Slide 57 has two partial exports. Slide numbers were checked against the images and the PDF because Docling recovered no captions. The captions below describe the content. See printed p. 428 for reproduction credits. The Docling CLI version probe timed out.

### Slide 1 (printed p. 401, PDF p. 1)
*Dürer's engraving of Adam and Eve. Source: Pearl (2009), Causality, Epilogue, printed p. 401.* (figure not shown)

### Slide 2 (printed p. 402, PDF p. 2)
*Doré's illustration of the flight of Lot. Source: Pearl (2009), Causality, Epilogue, printed p. 402.* (figure not shown)

### Slide 3 (printed p. 402, PDF p. 2)
*Egyptian wall painting of a board game. Source: Pearl (2009), Causality, Epilogue, printed p. 402.* (figure not shown)

### Slide 4 (printed p. 403, PDF p. 3)
*Illustration accompanying the story of Jonah. Source: Pearl (2009), Causality, Epilogue, printed p. 403.* (figure not shown)

### Slide 5 (printed p. 403, PDF p. 3)
*A water-powered device. Source: Pearl (2009), Causality, Epilogue, printed p. 403.* (figure not shown)

### Slide 6 (printed p. 403, PDF p. 3)
*An early lever illustration. Source: Pearl (2009), Causality, Epilogue, printed p. 403.* (figure not shown)

### Slide 7 (printed p. 404, PDF p. 4)
*A system of pulleys and wheels. Source: Pearl (2009), Causality, Epilogue, printed p. 404.* (figure not shown)

### Slide 8 (printed p. 404, PDF p. 4)
*An engraving showing a mechanical arrangement. Source: Pearl (2009), Causality, Epilogue, printed p. 404.* (figure not shown)

### Slide 9 (printed p. 405, PDF p. 5)
*The title page of Recorde's book. Source: Pearl (2009), Causality, Epilogue, printed p. 405.* (figure not shown)

### Slide 10 (printed p. 405, PDF p. 5)
*Portrait of Galileo. Source: Pearl (2009), Causality, Epilogue, printed p. 405.* (figure not shown)

### Slide 11 (printed p. 406, PDF p. 6)
*Galileo before the Inquisition. Source: Pearl (2009), Causality, Epilogue, printed p. 406.* (figure not shown)

### Slide 12 (printed p. 406, PDF p. 6)
*Title page of Galileo's Discourses. Source: Pearl (2009), Causality, Epilogue, printed p. 406.* (figure not shown)

### Slide 13 (printed p. 407, PDF p. 7)
*A slide illustrating Galileo's use of algebra. Source: Pearl (2009), Causality, Epilogue, printed p. 407.* (figure not shown)

### Slide 14 (printed p. 407, PDF p. 7)
*A drawing with a proposed mechanical arrangement. Source: Pearl (2009), Causality, Epilogue, printed p. 407.* (figure not shown)

### Slide 15 (printed p. 408, PDF p. 8)
*A geometric illustration of a physical process. Source: Pearl (2009), Causality, Epilogue, printed p. 408.* (figure not shown)

### Slide 16 (printed p. 408, PDF p. 8)
*Portrait of David Hume. Source: Pearl (2009), Causality, Epilogue, printed p. 408.* (figure not shown)

### Slide 17 (printed p. 409, PDF p. 9)
*Title page of Hume's Treatise. Source: Pearl (2009), Causality, Epilogue, printed p. 409.* (figure not shown)

### Slide 18 (printed p. 409, PDF p. 9)
*Hume's text on the regular conjunction of flame and heat. Source: Pearl (2009), Causality, Epilogue, printed p. 409.* (figure not shown)

### Slide 19 (printed p. 410, PDF p. 10)
*Russell and Suppes on the place of causality in physics. Source: Pearl (2009), Causality, Epilogue, printed p. 410.* (figure not shown)

### Slide 20 (printed p. 410, PDF p. 10)
*Portrait of Francis Galton. Source: Pearl (2009), Causality, Epilogue, printed p. 410.* (figure not shown)

### Slide 21 (printed p. 411, PDF p. 11)
*An image from Galton's work on correlation. Source: Pearl (2009), Causality, Epilogue, printed p. 411.* (figure not shown)

### Slide 22 (printed p. 411, PDF p. 11)
*Portrait of Karl Pearson. Source: Pearl (2009), Causality, Epilogue, printed p. 411.* (figure not shown)

### Slide 23 (printed p. 412, PDF p. 12)
*Portrait of Karl Pearson. Source: Pearl (2009), Causality, Epilogue, printed p. 412.* (figure not shown)

### Slide 24 (printed p. 412, PDF p. 12)
*Pearson's symbolic contingency table reproduced on a lecture slide. Source: Pearl (2009), Causality, Epilogue, printed p. 412.* (figure not shown)

### Slide 25 (printed p. 413, PDF p. 13)
*Photograph accompanying the discussion of statistical views on causation. Source: Pearl (2009), Causality, Epilogue, printed p. 413.* (figure not shown)

### Slide 26 (printed p. 413, PDF p. 13)
*A robot exploring its surroundings. Source: Pearl (2009), Causality, Epilogue, printed p. 413.* (figure not shown)

### Slide 27 (printed p. 414, PDF p. 14)
*A robot interacting with a person. Source: Pearl (2009), Causality, Epilogue, printed p. 414.* (figure not shown)

### Slide 28 (printed p. 414, PDF p. 14)
*An example of a faulty inference from a rule about wet grass. Source: Pearl (2009), Causality, Epilogue, printed p. 414.* (figure not shown)

### Slide 29 (printed p. 415, PDF p. 15)
*A logic circuit with separately manipulable components. Source: Pearl (2009), Causality, Epilogue, printed p. 415.* (figure not shown)

### Slide 30 (printed p. 415, PDF p. 15)
*Wright's path diagram for guinea-pig coat patterns. Source: Pearl (2009), Causality, Epilogue, printed p. 415.* (figure not shown)

### Slide 31 (printed p. 416, PDF p. 16)
*Illustration introducing understanding under hypothetical changes. Source: Pearl (2009), Causality, Epilogue, printed p. 416.* (figure not shown)

### Slide 32 (printed p. 416, PDF p. 16)
*Algebraically equivalent equations with two distinct circuit diagrams. Source: Pearl (2009), Causality, Epilogue, printed p. 416.* (figure not shown)

### Slide 33 (printed p. 417, PDF p. 17)
*The results of setting the middle variable to zero in each circuit. Source: Pearl (2009), Causality, Epilogue, printed p. 417.* (figure not shown)

### Slide 34 (printed p. 417, PDF p. 17)
*Treatment and recovery graphs with natural and randomized assignment. Source: Pearl (2009), Causality, Epilogue, printed p. 417.* (figure not shown)

### Slide 35 (printed p. 418, PDF p. 18)
*The taxation graph in the historical data and under a policy change. Source: Pearl (2009), Causality, Epilogue, printed p. 418.* (figure not shown)

### Slide 36 (printed p. 418, PDF p. 18)
*Descartes' drawing used to motivate the model-boundary example. Source: Pearl (2009), Causality, Epilogue, printed p. 418.* (figure not shown)

### Slide 37 (printed p. 419, PDF p. 19)
*A boundary that places the external object outside the system. Source: Pearl (2009), Causality, Epilogue, printed p. 419.* (figure not shown)

### Slide 38 (printed p. 419, PDF p. 19)
*A different boundary used to illustrate a different causal direction. Source: Pearl (2009), Causality, Epilogue, printed p. 419.* (figure not shown)

### Slide 39 (printed p. 420, PDF p. 20)
*The lecture's summary of ingredients of a causal model. Source: Pearl (2009), Causality, Epilogue, printed p. 420.* (figure not shown)

### Slide 40 (printed p. 420, PDF p. 20)
*Illustration accompanying the discussion of observation. Source: Pearl (2009), Causality, Epilogue, printed p. 420.* (figure not shown)

### Slide 41 (printed p. 421, PDF p. 21)
*Illustration accompanying the discussion of intervention. Source: Pearl (2009), Causality, Epilogue, printed p. 421.* (figure not shown)

### Slide 42 (printed p. 421, PDF p. 21)
*A laboratory illustrating observation and intervention together. Source: Pearl (2009), Causality, Epilogue, printed p. 421.* (figure not shown)

### Slide 43 (printed p. 422, PDF p. 22)
*Seeing wet grass and making it wet pose different probability queries. Source: Pearl (2009), Causality, Epilogue, printed p. 422.* (figure not shown)

### Slide 44 (printed p. 422, PDF p. 22)
*The multiplication analogy for defining the new operator and its rules. Source: Pearl (2009), Causality, Epilogue, printed p. 422.* (figure not shown)

### Slide 45 (printed p. 423, PDF p. 23)
*The three transformations of the causal calculus and their graphical conditions. Source: Pearl (2009), Causality, Epilogue, printed p. 423.* (figure not shown)

### Slide 46 (printed p. 423, PDF p. 23)
*Four graphs for the smoking–cancer example, including the model with measured tar. Source: Pearl (2009), Causality, Epilogue, printed p. 423.* (figure not shown)

### Slide 47 (printed p. 424, PDF p. 24)
*The front-door derivation for the refined graph. Source: Pearl (2009), Causality, Epilogue, printed p. 424.* (figure not shown)

### Slide 48 (printed p. 424, PDF p. 24)
*The reversal motivating the covariate-selection problem. Source: Pearl (2009), Causality, Epilogue, printed p. 424.* (figure not shown)

### Slide 49 (printed p. 424, PDF p. 24)
*The fish-net analogy for the Berkeley example. Source: Pearl (2009), Causality, Epilogue, printed p. 424.* (figure not shown)

### Slide 50 (printed p. 425, PDF p. 25)
*A causal graph and the task of choosing measurements. Source: Pearl (2009), Causality, Epilogue, printed p. 425.* (figure not shown)

### Slide 51 (printed p. 425, PDF p. 25)
*Step 1 checks the candidate variables' descendant status. Source: Pearl (2009), Causality, Epilogue, printed p. 425.* (figure not shown)

### Slide 52 (printed p. 425, PDF p. 25)
*Step 2 removes non-ancestors of the query and candidate variables. Source: Pearl (2009), Causality, Epilogue, printed p. 425.* (figure not shown)

### Slide 53 (printed p. 426, PDF p. 26)
*Step 3 removes arrows out of the exposure. Source: Pearl (2009), Causality, Epilogue, printed p. 426.* (figure not shown)

### Slide 54 (printed p. 426, PDF p. 26)
*Step 4 joins parents that share a child. Source: Pearl (2009), Causality, Epilogue, printed p. 426.* (figure not shown)

### Slide 55 (printed p. 426, PDF p. 26)
*Step 5 replaces directed edges with undirected edges. Source: Pearl (2009), Causality, Epilogue, printed p. 426.* (figure not shown)

### Slide 56 (printed p. 427, PDF p. 27)
*Step 6 removes the candidates and checks whether exposure and outcome disconnect. Source: Pearl (2009), Causality, Epilogue, printed p. 427.* (figure not shown)

### Slide 57 (printed p. 427, PDF p. 27)
*A child using an abacus. Source: Pearl (2009), Causality, Epilogue, printed p. 427.*
The photograph and slide number are in separate exports. The PDF also shows the caption. (figure not shown)

### Slide 58 (printed p. 428, PDF p. 28)
*Closing illustration accompanying the discussion of the power of symbols. Source: Pearl (2009), Causality, Epilogue, printed p. 428.* (figure not shown)

## Limitations

- Pearl presents the smoking–cancer calculation as a hypothetical model refinement. He explicitly questions whether the parties would accept that all directed effects of smoking on lung cancer pass through tar deposits. Availability of tar measurements leaves that causal assumption to be justified. The calculation is conditional on the model (pp. 423–425).
- The graph-based adjustment test evaluates proposed measurements using the supplied graph. The talk treats learning causal relations from limited observations and actions as a separate problem (pp. 406–407, 413, 425–428).
- The July 2020 author errata was searched across all 47 PDF pages for Epilogue locators. The closest numbered correction pages are 399 and 438, and the Epilogue mention on errata PDF p. 2 is in the preface. The precise printing underlying the chapter PDF is unconfirmed.

## Connections

- [src-pearl-2009-causality-ch1-probabilities-graphs-causal-models](src-pearl-2009-causality-ch1-probabilities-graphs-causal-models.md) develops the graph and separation definitions, including the graphical calculation behind the adjustment slides.
- [src-pearl-2009-causality-ch2-inferred-causation](src-pearl-2009-causality-ch2-inferred-causation.md) develops the discovery question posed in the lecture.
- [src-pearl-2009-causality-ch3-causal-diagrams-identification](src-pearl-2009-causality-ch3-causal-diagrams-identification.md) gives the back-door and front-door criteria and the formal rules of causal calculus.
- [src-pearl-2009-causality-ch5-structural-models-social-science-economics](src-pearl-2009-causality-ch5-structural-models-social-science-economics.md) develops autonomous structural equations and the interpretation of coefficients under intervention.
- [src-pearl-2009-causality-ch6-simpsons-paradox-confounding](src-pearl-2009-causality-ch6-simpsons-paradox-confounding.md) treats Simpson's paradox and covariate adjustment explicitly.
- [d-separation](../concepts/d-separation.md) and [backdoor-path](../concepts/backdoor-path.md) describe the graphical distinctions used in the identification examples.

## Common confusions

- **Observation and intervention.** The probability conditional on seeing wet grass can inform inference about rain. The probability after making the grass wet is determined by the modified causal model (pp. 421–422).
- **Algebraic equivalence and causal equivalence.** Rearranging a system can preserve its solution set while obscuring which equation represents the mechanism a given intervention replaces (pp. 416–417).
- **Identification and empirical validation.** The calculation shows how to recover a causal effect from the observed distribution if the refined smoking–tar–cancer graph holds. Whether that graph adequately describes the setting remains an empirical and substantive question (pp. 423–425).
- **Reversal and adjustment.** Conditional and marginal relationships can have opposite signs. The graph determines whether a particular adjustment identifies the intervention effect (pp. 424–427).

## Quotes

> "intervention amounts to a surgery on equations (guided by a diagram)" (p. 417)

## Open Questions

- For a substantive application of the tar example, what additional mechanisms or measurement errors would change the identification result?
- Which parts of a policy model can be defended as invariant when changing how the policy variable is set?

## Personal Notes


<!--
- Q1 yes. The lecture account, graph operations, and examples have printed page and slide locators. Bibliographic context is attributed to its source.
- Q2 yes. Historical interpretations are attributed to Pearl, with the date discrepancy and the Berkeley publication and observation years distinguished.
- Q3 yes. Used conditioning, intervention, d-separation, backdoor, identification, and covariate adjustment within the dictionary's scope.
- Q4 yes. Distinguished observation from intervention, algebraic constraints from autonomous mechanisms, and identification from checking a causal model.
- Q5 yes. Circuit inputs and outcomes and the front-door formula were checked against the slide images.
- Q6 yes. The front-door and adjustment results are conditioned on the declared graph, and the lecture's explicit assumption about mediation by tar is preserved.
- Q7 yes. Reversal is described as a statistical result, while the causal statements concern interventions in the stated graphs.
- Q8 yes. The live index showed draft entries and no canonical rows for the conflict check. Related pages are linked for navigation.
-->
