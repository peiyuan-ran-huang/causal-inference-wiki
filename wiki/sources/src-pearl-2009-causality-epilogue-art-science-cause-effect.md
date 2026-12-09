---
title: "Causality — Epilogue: The art and science of cause and effect"
type: source
tags: [causal-models, causal-diagrams, intervention, identification, do-calculus, confounding]
created: 2026-11-25
last_updated: 2026-11-25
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

Docling produced 58 raw images from 58 numbered slides. The images cover 55 distinct slides. Slides 28, 39, and 48 are available on printed pp. 414, 420, and 424 of the PDF. Slide 7 is partial, and slides 12, 24, and 57 each have two partial exports. Slide numbers were checked against the images and the PDF because Docling recovered no captions. The captions below describe the content. See printed p. 428 for reproduction credits. The Docling CLI version probe timed out.

### Slide 1 (printed p. 401, PDF p. 1)
*[Figure omitted from the reader edition; see the original source.]* Slide 1
*Dürer's engraving of Adam and Eve. Source: Pearl (2009), Causality, Epilogue, printed p. 401.*

### Slide 2 (printed p. 402, PDF p. 2)
*[Figure omitted from the reader edition; see the original source.]* Slide 2
*Doré's illustration of the flight of Lot. Source: Pearl (2009), Causality, Epilogue, printed p. 402.*

### Slide 3 (printed p. 402, PDF p. 2)
*[Figure omitted from the reader edition; see the original source.]* Slide 3
*Egyptian wall painting of a board game. Source: Pearl (2009), Causality, Epilogue, printed p. 402.*

### Slide 4 (printed p. 403, PDF p. 3)
*[Figure omitted from the reader edition; see the original source.]* Slide 4
*Illustration accompanying the story of Jonah. Source: Pearl (2009), Causality, Epilogue, printed p. 403.*

### Slide 5 (printed p. 403, PDF p. 3)
*[Figure omitted from the reader edition; see the original source.]* Slide 5
*A water-powered device. Source: Pearl (2009), Causality, Epilogue, printed p. 403.*

### Slide 6 (printed p. 403, PDF p. 3)
*[Figure omitted from the reader edition; see the original source.]* Slide 6
*An early lever illustration. Source: Pearl (2009), Causality, Epilogue, printed p. 403.*

### Slide 7 (printed p. 404, PDF p. 4)
*[Figure omitted from the reader edition; see the original source.]* Slide 7
*A system of pulleys and wheels. Source: Pearl (2009), Causality, Epilogue, printed p. 404.*
The export shows the mechanism and label. See the PDF for the text alongside the mechanism.

### Slide 8 (printed p. 404, PDF p. 4)
*[Figure omitted from the reader edition; see the original source.]* Slide 8
*An engraving showing a mechanical arrangement. Source: Pearl (2009), Causality, Epilogue, printed p. 404.*

### Slide 9 (printed p. 405, PDF p. 5)
*[Figure omitted from the reader edition; see the original source.]* Slide 9
*The title page of Recorde's book. Source: Pearl (2009), Causality, Epilogue, printed p. 405.*

### Slide 10 (printed p. 405, PDF p. 5)
*[Figure omitted from the reader edition; see the original source.]* Slide 10
*Portrait of Galileo. Source: Pearl (2009), Causality, Epilogue, printed p. 405.*

### Slide 11 (printed p. 406, PDF p. 6)
*[Figure omitted from the reader edition; see the original source.]* Slide 11
*Galileo before the Inquisition. Source: Pearl (2009), Causality, Epilogue, printed p. 406.*

### Slide 12 (printed p. 406, PDF p. 6)
*[Figure omitted from the reader edition; see the original source.]* Slide 12, export 1
*[Figure omitted from the reader edition; see the original source.]* Slide 12, export 2
*Title page of Galileo's Discourses. Source: Pearl (2009), Causality, Epilogue, printed p. 406.*
The exports show the device from the title page and its slide number. See the PDF for the full title page.

### Slide 13 (printed p. 407, PDF p. 7)
*[Figure omitted from the reader edition; see the original source.]* Slide 13
*A slide illustrating Galileo's use of algebra. Source: Pearl (2009), Causality, Epilogue, printed p. 407.*

### Slide 14 (printed p. 407, PDF p. 7)
*[Figure omitted from the reader edition; see the original source.]* Slide 14
*A drawing with a proposed mechanical arrangement. Source: Pearl (2009), Causality, Epilogue, printed p. 407.*

### Slide 15 (printed p. 408, PDF p. 8)
*[Figure omitted from the reader edition; see the original source.]* Slide 15
*A geometric illustration of a physical process. Source: Pearl (2009), Causality, Epilogue, printed p. 408.*

### Slide 16 (printed p. 408, PDF p. 8)
*[Figure omitted from the reader edition; see the original source.]* Slide 16
*Portrait of David Hume. Source: Pearl (2009), Causality, Epilogue, printed p. 408.*

### Slide 17 (printed p. 409, PDF p. 9)
*[Figure omitted from the reader edition; see the original source.]* Slide 17
*Title page of Hume's Treatise. Source: Pearl (2009), Causality, Epilogue, printed p. 409.*

### Slide 18 (printed p. 409, PDF p. 9)
*[Figure omitted from the reader edition; see the original source.]* Slide 18
*Hume's text on the regular conjunction of flame and heat. Source: Pearl (2009), Causality, Epilogue, printed p. 409.*

### Slide 19 (printed p. 410, PDF p. 10)
*[Figure omitted from the reader edition; see the original source.]* Slide 19
*Russell and Suppes on the place of causality in physics. Source: Pearl (2009), Causality, Epilogue, printed p. 410.*

### Slide 20 (printed p. 410, PDF p. 10)
*[Figure omitted from the reader edition; see the original source.]* Slide 20
*Portrait of Francis Galton. Source: Pearl (2009), Causality, Epilogue, printed p. 410.*

### Slide 21 (printed p. 411, PDF p. 11)
*[Figure omitted from the reader edition; see the original source.]* Slide 21
*An image from Galton's work on correlation. Source: Pearl (2009), Causality, Epilogue, printed p. 411.*

### Slide 22 (printed p. 411, PDF p. 11)
*[Figure omitted from the reader edition; see the original source.]* Slide 22
*Portrait of Karl Pearson. Source: Pearl (2009), Causality, Epilogue, printed p. 411.*

### Slide 23 (printed p. 412, PDF p. 12)
*[Figure omitted from the reader edition; see the original source.]* Slide 23
*Portrait of Ronald Fisher. Source: Pearl (2009), Causality, Epilogue, printed p. 412.*

### Slide 24 (printed p. 412, PDF p. 12)
*[Figure omitted from the reader edition; see the original source.]* Slide 24, export 1
*[Figure omitted from the reader edition; see the original source.]* Slide 24, export 2
*Pearson's symbolic contingency table reproduced on a lecture slide. Source: Pearl (2009), Causality, Epilogue, printed p. 412.*
The exports show the slide number and table. See the PDF for the original heading and surrounding text.

### Slide 25 (printed p. 413, PDF p. 13)
*[Figure omitted from the reader edition; see the original source.]* Slide 25
*Photograph accompanying the discussion of statistical views on causation. Source: Pearl (2009), Causality, Epilogue, printed p. 413.*

### Slide 26 (printed p. 413, PDF p. 13)
*[Figure omitted from the reader edition; see the original source.]* Slide 26
*A robot exploring its surroundings. Source: Pearl (2009), Causality, Epilogue, printed p. 413.*

### Slide 27 (printed p. 414, PDF p. 14)
*[Figure omitted from the reader edition; see the original source.]* Slide 27
*A robot interacting with a person. Source: Pearl (2009), Causality, Epilogue, printed p. 414.*

### Slide 28 (printed p. 414, PDF p. 14)
*An example of a faulty inference from a rule about wet grass. Source: Pearl (2009), Causality, Epilogue, printed p. 414.*
See the publisher PDF for this slide.

### Slide 29 (printed p. 415, PDF p. 15)
*[Figure omitted from the reader edition; see the original source.]* Slide 29
*A logic circuit with separately manipulable components. Source: Pearl (2009), Causality, Epilogue, printed p. 415.*

### Slide 30 (printed p. 415, PDF p. 15)
*[Figure omitted from the reader edition; see the original source.]* Slide 30
*Wright's path diagram for guinea-pig coat patterns. Source: Pearl (2009), Causality, Epilogue, printed p. 415.*

### Slide 31 (printed p. 416, PDF p. 16)
*[Figure omitted from the reader edition; see the original source.]* Slide 31
*Illustration introducing understanding under hypothetical changes. Source: Pearl (2009), Causality, Epilogue, printed p. 416.*

### Slide 32 (printed p. 416, PDF p. 16)
*[Figure omitted from the reader edition; see the original source.]* Slide 32
*Algebraically equivalent equations with two distinct circuit diagrams. Source: Pearl (2009), Causality, Epilogue, printed p. 416.*

### Slide 33 (printed p. 417, PDF p. 17)
*[Figure omitted from the reader edition; see the original source.]* Slide 33
*The results of setting the middle variable to zero in each circuit. Source: Pearl (2009), Causality, Epilogue, printed p. 417.*

### Slide 34 (printed p. 417, PDF p. 17)
*[Figure omitted from the reader edition; see the original source.]* Slide 34
*Treatment and recovery graphs with natural and randomized assignment. Source: Pearl (2009), Causality, Epilogue, printed p. 417.*

### Slide 35 (printed p. 418, PDF p. 18)
*[Figure omitted from the reader edition; see the original source.]* Slide 35
*The taxation graph in the historical data and under a policy change. Source: Pearl (2009), Causality, Epilogue, printed p. 418.*

### Slide 36 (printed p. 418, PDF p. 18)
*[Figure omitted from the reader edition; see the original source.]* Slide 36
*Descartes' drawing used to motivate the model-boundary example. Source: Pearl (2009), Causality, Epilogue, printed p. 418.*

### Slide 37 (printed p. 419, PDF p. 19)
*[Figure omitted from the reader edition; see the original source.]* Slide 37
*A boundary that places the external object outside the system. Source: Pearl (2009), Causality, Epilogue, printed p. 419.*

### Slide 38 (printed p. 419, PDF p. 19)
*[Figure omitted from the reader edition; see the original source.]* Slide 38
*A different boundary used to illustrate a different causal direction. Source: Pearl (2009), Causality, Epilogue, printed p. 419.*

### Slide 39 (printed p. 420, PDF p. 20)
*The lecture's summary of ingredients of a causal model. Source: Pearl (2009), Causality, Epilogue, printed p. 420.*
See the publisher PDF for this slide.

### Slide 40 (printed p. 420, PDF p. 20)
*[Figure omitted from the reader edition; see the original source.]* Slide 40
*Illustration accompanying the discussion of observation. Source: Pearl (2009), Causality, Epilogue, printed p. 420.*

### Slide 41 (printed p. 421, PDF p. 21)
*[Figure omitted from the reader edition; see the original source.]* Slide 41
*Illustration accompanying the discussion of intervention. Source: Pearl (2009), Causality, Epilogue, printed p. 421.*

### Slide 42 (printed p. 421, PDF p. 21)
*[Figure omitted from the reader edition; see the original source.]* Slide 42
*A laboratory illustrating observation and intervention together. Source: Pearl (2009), Causality, Epilogue, printed p. 421.*

### Slide 43 (printed p. 422, PDF p. 22)
*[Figure omitted from the reader edition; see the original source.]* Slide 43
*Seeing wet grass and making it wet pose different probability queries. Source: Pearl (2009), Causality, Epilogue, printed p. 422.*

### Slide 44 (printed p. 422, PDF p. 22)
*[Figure omitted from the reader edition; see the original source.]* Slide 44
*The multiplication analogy for defining the new operator and its rules. Source: Pearl (2009), Causality, Epilogue, printed p. 422.*

### Slide 45 (printed p. 423, PDF p. 23)
*[Figure omitted from the reader edition; see the original source.]* Slide 45
*The three transformations of the causal calculus and their graphical conditions. Source: Pearl (2009), Causality, Epilogue, printed p. 423.*

### Slide 46 (printed p. 423, PDF p. 23)
*[Figure omitted from the reader edition; see the original source.]* Slide 46
*Four graphs for the smoking–cancer example, including the model with measured tar. Source: Pearl (2009), Causality, Epilogue, printed p. 423.*

### Slide 47 (printed p. 424, PDF p. 24)
*[Figure omitted from the reader edition; see the original source.]* Slide 47
*The front-door derivation for the refined graph. Source: Pearl (2009), Causality, Epilogue, printed p. 424.*

### Slide 48 (printed p. 424, PDF p. 24)
*The reversal motivating the covariate-selection problem. Source: Pearl (2009), Causality, Epilogue, printed p. 424.*
See the publisher PDF for this slide.

### Slide 49 (printed p. 424, PDF p. 24)
*[Figure omitted from the reader edition; see the original source.]* Slide 49
*The fish-net analogy for the Berkeley example. Source: Pearl (2009), Causality, Epilogue, printed p. 424.*

### Slide 50 (printed p. 425, PDF p. 25)
*[Figure omitted from the reader edition; see the original source.]* Slide 50
*A causal graph and the task of choosing measurements. Source: Pearl (2009), Causality, Epilogue, printed p. 425.*

### Slide 51 (printed p. 425, PDF p. 25)
*[Figure omitted from the reader edition; see the original source.]* Slide 51
*Step 1 checks the candidate variables' descendant status. Source: Pearl (2009), Causality, Epilogue, printed p. 425.*

### Slide 52 (printed p. 425, PDF p. 25)
*[Figure omitted from the reader edition; see the original source.]* Slide 52
*Step 2 removes non-ancestors of the query and candidate variables. Source: Pearl (2009), Causality, Epilogue, printed p. 425.*

### Slide 53 (printed p. 426, PDF p. 26)
*[Figure omitted from the reader edition; see the original source.]* Slide 53
*Step 3 removes arrows out of the exposure. Source: Pearl (2009), Causality, Epilogue, printed p. 426.*

### Slide 54 (printed p. 426, PDF p. 26)
*[Figure omitted from the reader edition; see the original source.]* Slide 54
*Step 4 joins parents that share a child. Source: Pearl (2009), Causality, Epilogue, printed p. 426.*

### Slide 55 (printed p. 426, PDF p. 26)
*[Figure omitted from the reader edition; see the original source.]* Slide 55
*Step 5 replaces directed edges with undirected edges. Source: Pearl (2009), Causality, Epilogue, printed p. 426.*

### Slide 56 (printed p. 427, PDF p. 27)
*[Figure omitted from the reader edition; see the original source.]* Slide 56
*Step 6 removes the candidates and checks whether exposure and outcome disconnect. Source: Pearl (2009), Causality, Epilogue, printed p. 427.*

### Slide 57 (printed p. 427, PDF p. 27)
*[Figure omitted from the reader edition; see the original source.]* Slide 57, export 1
*[Figure omitted from the reader edition; see the original source.]* Slide 57, export 2
*A child using an abacus. Source: Pearl (2009), Causality, Epilogue, printed p. 427.*
The photograph and slide number are in separate exports. The PDF also shows the caption.

### Slide 58 (printed p. 428, PDF p. 28)
*[Figure omitted from the reader edition; see the original source.]* Slide 58
*Closing illustration accompanying the discussion of the power of symbols. Source: Pearl (2009), Causality, Epilogue, printed p. 428.*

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

## Personal Notes

## Open Questions

- For a substantive application of the tar example, what additional mechanisms or measurement errors would change the identification result?
- Which parts of a policy model can be defended as invariant when changing how the policy variable is set?


