# The second check

## What it is

After the audit, a second reader compares the page with its evidence, item by item: every number, identifier, attribution and quotation, and every claim with its conditions. For a source page the evidence is the source itself. For any other page it is the source pages that it cites, which must themselves be `cross-verified` first.

Two claims in the list are false on purpose. A reader that calls one of them right has not compared, and its answer does not count.

Then each finding is judged against the evidence, because the second reader also makes mistakes:

- **confirmed**: the page is wrong. It is repaired, and the check is run again on the whole page.
- **refuted**: the second reader misread; the report says with which evidence.
- **artefact**: the difference comes from turning the PDF into text (see below), and the printed page agrees with the wiki.
- **unverifiable**: neither. The claim is hedged or removed.

The check has **converged** when one complete pass ends without a confirmed finding. After three rounds without that, stop: the page keeps its status, and the maintainer decides. The count starts again when a round has converged and the page is changed later. A page whose fingerprint equals the one in a converged report is covered by that report.

## Who checks, and what may be said about it

1. **Codex**, if it is installed and the maintainer agrees that the texts are sent to its provider. `cross_model_verified_by: codex(<model>)`, with the model that Codex names in its start lines.
2. Otherwise **a fresh session** of the AI in use, which gets only the evidence and the list of claims. `cross_model_verified_by: fresh-session(<model>)`.

The second is a real check, since the reader starts without the conversation in which the page was written, but it is **not a check by another model family**, and neither the page nor the report may call it one. Nor is the first, if the page was drafted by a model of the same company: compare `drafted_by`.

## What the check shows, and what it does not

It shows that a second reader, going through the whole text once, found nothing against the evidence that held up. It does **not** show that

- the page is free of errors: two models can make the same mistake with the same text;
- the source is right;
- the page has chosen the important points, or understood them;
- figures and drawings are right: only text is compared. Numbers from tables are compared, with care;
- section numbers and lists of years are right. Models confirm too easily that a cited section says a thing when another one does. Whoever judges the findings checks every section number, and every citation with several years, against the source themselves, also when the second reader reported none.

So write "passed the second check on <date>", not "verified" or "correct" without more. An error found later is no scandal; repair it and check again.

## Text from a PDF

Two differences between page and extracted text are often not errors of the page:

- **Lost mathematics**: roots, exponents, indices, fraction bars, Greek letters, sums. Only if all ordinary words and digits around them agree.
- **Shifted table cells**: a value of the last column stands one row too low or too high, and the values as a set are the same.

In both cases look at the printed page before you decide, best through a fresh subagent that copies out what it sees and is not told what value is expected. Anything else (another digit, another year, another word) is a possible error, whatever the second reader calls it.
