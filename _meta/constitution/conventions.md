# Conventions, in full

The short form is in [CLAUDE.md](../../CLAUDE.md). The numbers are fixed.

## Convention 1: tags

Abbreviations in capitals (`IV`, `MR`, `TTE`, `IPTW`), words in lower case (`confounding`, `pre-registration`). Names of people, places and software keep their own spelling (`Bayesian`, `SuperLearner`); `/lint` knows some and warns about the rest, which you may ignore or add to its list.

## Convention 2: fields that do not apply

Leave the field out. Never write `NA` or an empty text. Required fields cannot be left out.

## Convention 3: identifiers and relation words

Every source page leads to the original through at least one identifier, its own or that of a parent work named in `sources:`.

Methods link to the assumptions they need, the estimand they aim at and the software that carries them out, and those pages link back.

In `## Connections`, and only there, the text of a link may be one of ten words that name the relation:

| Word | This page … |
|---|---|
| `uses` | uses the other as a tool |
| `assumes` | needs the other as an identifying assumption (positivity, exchangeability, exclusion restriction, …) |
| `depends-on` | needs the other in another way: software, data, a protocol |
| `contradicts` | disagrees with the other in substance |
| `supersedes` | replaces the other |
| `extends` | builds on the other and goes further |
| `signalled-by` | takes up something that the other points to |
| `operationalized-by` | is put into practice by the other |
| `grounds` | gives the basis for the other |
| `defines` | defines what the other uses |

If the literature calls it an identifying assumption, the word is `assumes`, also when it depends on the data. A plain link is always right too.

## Convention 4: mathematics

Inline: a dollar sign and a backtick, the formula, a backtick and a dollar sign, ``$`E[Y^{a=1}]`$``. Display: a fenced block that opens with three backticks and the word `math`. No mathematics in frontmatter or in a page title.

## Convention 5: lists of allowed values

They stand in [CLAUDE.md](../../CLAUDE.md), and the scripts carry a copy in `scripts/wiki/wikilib.py`. A new value goes into both and into [changelog.md](changelog.md).

## Convention 6: status

See [status-flow.md](status-flow.md).

## Convention 7: two tracks

The maintainer's own marks are not content: highlights and notes in a PDF, signs in a file name such as `[read]`, and everything from `## Personal Notes` on. Read every source as if it had no marks, and take a page's tags from its content. The heading is always spelled `## Personal Notes`.

## Convention 8: the folder raw

Source files stand below `raw/`: `papers/`, `preprints/`, `textbooks/<book>/`, `protocols/`, `talks/`, `webpages/`. A file directly in `raw/` has not been sorted; propose a folder and wait for a yes before you move it. Never delete a file there. Two files that look like the same work are shown to the maintainer side by side: name, size, pages, title.

## Convention 9: file names of pages

`src-<author>-<year>-<short-title>.md` for source pages: the surname of the first author, the year, three to eight words. Lower case letters, digits and hyphens only. A chapter names the book and the chapter: `src-hernan-2020-what-if-ch22-target-trial-emulation.md`. All other pages: plain words, `ip-weighting.md`.

## Convention 10: index and map

`wiki/index.md` is built from the pages. `wiki/overview.md` is kept by the scripts too; its reading lists and its order are yours to change by hand. These two and `wiki/log.md` have no frontmatter and no status.

## Convention 11: pictures and drawings

Pictures from a source: `wiki/source-figures/<page name without src->/`; see [source-template.md](source-template.md) for the form and the rights. Never redraw or alter a source's figure and present it as the original.

Drawings of the wiki's own are text in the page:

- A drawing helps only where arrows or an order carry the meaning; otherwise use a table. It stands on a page that is not a source page, after the text that it illustrates, and only once in the wiki.
- Every node, arrow and label says something that the page also says with its source. Nothing is made up for the drawing.
- Flows are Mermaid (`flowchart LR` or `TD`). Causal diagrams are a formula in a `math` block, with treatment and outcome on one line in the order of time, unmeasured common causes above it, and a box around what is conditioned on.
- The paragraph below begins with **How to read the drawing.** It says what an arrow means and what a shape means, names every arrow of a causal diagram, and gives the source.

## Convention 12: links

Relative Markdown links from the page's own folder, such as `[positivity](../assumptions/positivity.md)` or `[row 12](../../_meta/constitution/disambiguation-dictionary.md#row-12)`. No `[[…]]` links: GitHub does not follow them. Older pages have some below Personal Notes; leave those.

## Convention 13: names of source files

`<Surname> - <Year> - <keywords>.pdf`: the first author's surname only, the year of publication as the services give it and never guessed, three to eight words. A supplement gets ` - Suppl` before `.pdf`.

## Convention 14: quotations

- Word for word, with the source's spelling. Every quotation has a place.
- Quotation marks are always straight (`"`, `'`), whatever the source prints. That is a matter of typing and not a fault in the quotation.
- If the first letter changes case, the changed letter stands in square brackets: `"[T]he …"` for a source that has `"the …"`. A check names it as harmless.
- Square brackets may also add words or a word ending, change the case of a later letter (`"… [w]e …"`), or stand for the source's own words or word ending (`"align[ing]"` for a source that has `"aligns"`). The change is a short adjustment and no paraphrase; everything outside the brackets is the source's, in its order and with left-out words marked; the meaning is unchanged (what it is about, negation, strength, quantity); and the brackets do not join two passages. A check names it as harmless.
- Any other change of case, and any other change of a word, is a fault. Left-out words marked `[…]` are an omission, not a change in brackets.
- Left-out words are marked `…`, and what remains must not say something else.
- On a page that is not a source page, quotation marks stand only around words that also stand as a quotation on the source page.
