# Changing the status of a page

```
draft  →  audit-passed  →  cross-verified  →  reviewed  →  canonical  →  archived
```

Always with `python scripts/wiki/pages.py status <page> <status> …`. The script writes the frontmatter, the banner, the index, the map and a line in `wiki/log.md` together. `last_updated` stays, since the text of the page does not change.

| Step | Who decides | What has to be there |
|---|---|---|
| `draft` → `audit-passed` | the maintainer says yes after the report | a report of `/audit` with the verdict `passed` on exactly this text: `--report <file>` |
| `audit-passed` → `cross-verified` | the maintainer says yes after the report | a report of `/cross-verify` with the verdict `converged` on exactly this text: `--report <file>` |
| → `reviewed` | the maintainer alone | they have read the page and find that it gives a correct account; nothing on it is left to do |
| `reviewed` → `canonical` | the maintainer alone | the eighteen questions of [tier-2-review.md](tier-2-review.md) answered by a fresh subagent; every finding repaired or accepted with a reason; the page is going to be cited |
| → `archived` | the maintainer alone | the page that replaces it: `--superseded-by <page>` |
| any step back, any step left out | the maintainer alone | a reason |

For the maintainer's own decisions the script needs `--maintainer-decided` and `--reason "<why>"`. Pass `--maintainer-decided` only after a clear yes to this very step in this conversation. A yes to "please repair the page" is not one.

**What the checks leave behind.** On a step up, the fields of earlier checks stay. On a step back:

- to `draft`: the fields of both checks go; the page needs both again;
- to `audit-passed`: the fields of the second check go;
- to `cross-verified` or `reviewed`: all stay.

A page can only step back to a status whose fields it has. If it comes back from `archived`, `superseded_by` goes.

**Reports.** A report belongs to one text. It carries a fingerprint, the SHA-256 of the page above Personal Notes without banner and status fields. If the page was changed after the check, the script refuses, and the check has to run again. Do not edit a report to make it fit.
