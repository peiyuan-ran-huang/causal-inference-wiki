# Page templates

## Source pages

Twelve sections in this order. A section with nothing to say is left out, except TL;DR, Connections, Quotes and Personal Notes.

```markdown
---
<frontmatter>
---

# <Title of the source>

**Original source:** [doi:<doi>](https://doi.org/<doi>)

## TL;DR
One to three sentences: what the source contributes.

## Background
The problem it addresses and the work it builds on.

## Methods
What was done. For a target trial emulation, the seven parts of the protocol: eligibility criteria,
treatment strategies, assignment, follow-up, outcome, causal contrast, analysis plan.

## Identification
The assumptions that the source relies on (conditional exchangeability, positivity, consistency,
no interference, the instrumental conditions, …), and whether it states them itself or the page
infers them. Say which.

## Results
Numbers with units, sample sizes and intervals, exactly as in the source, each with its place.

## Figures
Optional, see below.

## Limitations
Those that the source states, with their force. Mark a paraphrase as one. A limitation that the
source does not state does not belong here.

## Connections
Links to other pages of the wiki, each with a few words on the relation.

## Common confusions
Rows of the dictionary that a reader of this source needs.

## Quotes
Short passages word for word, each as a block quotation with its place:

> "<words of the source>" (p. <n>)

## Open Questions
What the source leaves open, and what the page could not settle.

## Personal Notes
```

`## Personal Notes` stands last and empty. The tools never read below that heading, so anything they must be able to read stands above it. If the page contradicts another page, a section `## Knowledge Conflict` stands before `## Open Questions`: it links to the other page, says what the two claim, and leaves the decision to the maintainer.

The banner with the status is put in by the script, between frontmatter and title.

**Places.** `(p. 12)`, `(§ 3.1)`, `(Table 2)`: always as printed in the source. If the page numbers of the file differ from the printed ones, use the printed ones and say so once.

**Pictures.** Optional, and only with care: a figure from a paper or book remains the property of its authors or publisher, also when you may read the paper for free. You may keep pictures with a page for your own use where the law of your country allows it; before you make a repository public, look at the licence of each one. Form:

```markdown
### Figure 1 (p. 4)
![Figure 1](../source-figures/<page name without src->/fig-01.png)
*<Caption of the source.> Figure from <first author> et al. (<year>), [original source](<address>). © its authors or publisher.*
```

Under an open licence, name the licence instead of the last sentence. Tables are better typed as Markdown tables into `## Results`.

## Pages of other types

These pages draw on source pages. After the title: `## TL;DR`, then sections that suit the subject, then `## Connections`, `## Common confusions`, `## Open Questions`, `## Personal Notes`.

- **method**: how it works; which assumptions it needs; which estimand it aims at; where it goes wrong (link the pitfalls).
- **assumption**: a formal statement; what it means in words; when it is doubtful; what can be checked.
- **estimand**: a formal definition; what question it answers; under which assumptions it is identified.
- **concept**, **entity**: a definition or description; how the sources use it, and where they differ.
- **pitfall**: how the error arises; how to recognise it; how to avoid it.
- **comparison**: a table of the differences; when to use which.
- **synthesis**: the question; what the sources say; the conclusion, marked as the wiki's own.

A sentence on such a page is one of three things: a **quotation** that also stands in quotation marks on the source page; a **summary** with a link to the source page that supports exactly this sentence, neither stronger nor weaker; or an **inference** of the wiki, marked as one ("taken together, this suggests"). A sentence that is none of these goes to Open Questions or goes away.

A reference to a section of a source *page* says so: "(Hernán et al. 2022 source page, § Results)". A reference without "source page" points to the source itself.
