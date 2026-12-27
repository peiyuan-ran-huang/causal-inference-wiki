# The detailed rules

[CLAUDE.md](../../CLAUDE.md) holds the rules that are needed all the time. The files here hold the detail; each is read when its subject comes up.

| File | Read it before you |
|---|---|
| [schema-layer-2.md](schema-layer-2.md) | write or check the frontmatter of a page |
| [source-template.md](source-template.md) | write a source page, or a page of another type |
| [conventions.md](conventions.md) | link pages, quote, name files, add pictures or drawings |
| [status-flow.md](status-flow.md) | change the status of a page |
| [workflow-rules.md](workflow-rules.md) | change a page after its check, or have the same source twice |
| [tier-2-review.md](tier-2-review.md) | audit a page, or make one `canonical` |
| [cross-verify-gate.md](cross-verify-gate.md) | run the second check, or say what it showed |
| [disambiguation-dictionary.md](disambiguation-dictionary.md) | use terms that are easily confused |
| [changelog.md](changelog.md) | change a rule |

To change a rule, change it in one place, look for the other places that mention it, and add a line to the changelog. If a script checks the rule, change the script as well: the lists of allowed values are in `scripts/wiki/wikilib.py`.

These rules were written for a private working copy of this wiki and were shortened for the public edition. Older pages mention files, tools and check numbers of that working copy which do not exist here.
