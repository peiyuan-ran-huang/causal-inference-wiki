# Frontmatter: fields by page type

The fields that every page has, and all lists of allowed values, are in [CLAUDE.md](../../CLAUDE.md). This file adds what each type needs. `/lint` checks what is marked "required".

## Form

The tools read a simple form of YAML: `field: value`, `field: [a, b]`, or `field:` followed by lines `- item`. No nested values. A value with a colon and a space in it stands in quotation marks. No mathematics.

```yaml
---
title: "<Title in sentence case>"
type: method
tags: [IPW, weighting]
created: <YYYY-MM-DD>
last_updated: <YYYY-MM-DD>
status: draft
sources: [hernan2020causalinferencewhat]
paradigm: Robins
estimand: ATE
drafted_by: claude(<model>)
---
```

## By type

**`source`**: a paper, preprint, chapter, protocol or talk.

- `citation_key`, required: surname of the first author, year, and the first three words of the title without small words, all in lower case and joined, e.g. `hernan2020causalinferencewhat`. The chapters of one book share the key of the book.
- `study_design`, required.
- An identifier, required: at least one of `pmid`, `doi`, `isbn`, `arxiv_id`, `biorxiv_id`, `url`, on the page or on a source page named in `sources:`. A preprint on medRxiv or a similar server uses its `doi`. Put `arxiv_id` in quotation marks, so that no program reads it as a number.
- `paradigm`: recommended for methods papers and chapters. `estimand`: if the source is about a particular one.
- `sources`: the keys of parent works; `[]` if there is none. The page's own key need not be repeated.

**`method`**: `paradigm`, required; `estimand` if the method aims at a particular one.

**`assumption`**: `paradigm`, required.

**`estimand`**, **`concept`**: `paradigm`, recommended.

**`entity`**: software, a dataset, a person. A page tagged `software` describes one release and has to say which:

- `version_date`, required: the publication date of that release; if the publisher gives no version, the day on which the documentation was read.
- `software_version`: required if the publisher gives one, in the publisher's own words. A page without it gets a warning, since a script cannot tell a product without versions from a forgotten field.
- When a page moves to a newer release, both fields and the text change together.

**`pitfall`**, **`comparison`**, **`synthesis`**: nothing further. A synthesis draws several pages together and argues something; a comparison sets two or more things side by side.

**`dag`**: one causal diagram; `paradigm`, required. **`diagram`**: another drawing, such as a study flow. The drawing is in the page itself: [Convention 11](conventions.md#convention-11-pictures-and-drawings).

## Paradigm

Which tradition a page speaks from: `Rubin` (potential outcomes), `Pearl` (graphs and the do-operator), `Robins` (g-methods), `hybrid` (deliberately more than one). It is a factual claim about the source, so the five questions in CLAUDE.md apply. Leave the field out if the source commits to none and the type does not require it.

## Fields of the checks

Written only by `python scripts/wiki/pages.py status`, never by hand.

| Field | Meaning |
|---|---|
| `audit_scope` | always `facts-only`: the audit judged facts, quotations, numbers, attributions and terms, not whether anyone has understood the subject |
| `audited_on`, `audited_by` | date of the audit and what ran it |
| `cross_model_verified_by` | `codex(<model>)`: through Codex, by the model named; `fresh-session(<model>)`: by a fresh session of the AI in use, **not** by another model family. |
| `cross_model_verified_on` | date of the pass without a confirmed finding |
| `superseded_by` | on an archived page: the page that replaces it |

`drafted_by`, `<tool>(<model>)`, is written when the page is drafted; `unreported` in the brackets if the tool does not say which model it is. It matters later: a check by the model family that also drafted the page is not a check by another family.

## Optional: how well you know a page

`confidence_in_my_understanding: zero / low / medium / high` is for the maintainer: not read; read once; can say it in my own words; can teach it and answer hard questions. No tool sets it.
