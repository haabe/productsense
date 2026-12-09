---
name: review
description: Weekly review of Productsense hunches across all stores. Applies due tripwires, scores resolved forecasts, takes in outcomes from other tools, expires old evidence, clusters related tingles and flags raw notes past retention. Use when the person runs /productsense:review, asks for a weekly review, or asks what is due. Subcommands - review outcome <id> <outcome> "<reason>", review ledger <id>, review scan.
compatibility: The cluster and calibration scripts need Python 3 with PyYAML; without them the agent does the same steps by reading the files.
metadata:
  plugin: productsense
  version: "0.1.0"
---

# Review: close the loop

Resolve the stores: the current one, plus every repo store listed in the personal store's
`stores.yml` (see `references/store.md`). Skip any that no longer exist and say so.

## Weekly review

Work through these in order and report each in a line or two:

1. **Due tripwires and probes.** Every tingle or probe with `due` on or before today. For each parked
   tingle, ask: keep (new tripwire and date), reshape (read again) or drop (reason). For each probe,
   ask for what was observed and record it as the probe skill describes.
2. **Inbox.** Read every file in `inbox/`. Each must match `productsense.verdict/v1` (fields
   `tingle_id`, `date`, `outcome`, `reason`, `source`). Apply the outcome to the tingle's record,
   resolve any open forecast it settles, then delete the file. Report files that do not match and
   leave them.
3. **Linked tools.** If an exported tingle has a link record (`exports/<id>/link.yml`) for an adapter
   that offers a status query, ask it and map the answer (see `references/outcomes.md`).
4. **Calibration.** Run `scripts/calibration.py <store paths>` to score resolved forecasts per
   author. Report the person's own Brier score and count, the agent's for comparison, and per-tag
   scores only for tags with at least 30 resolved forecasts.
5. **Evidence expiry.** Assumptions whose `expires` date has passed: their evidence counts as `none`
   until renewed. List them.
6. **Clusters.** Run `scripts/clusters.py <store paths>` and report new clusters (tingles sharing a
   domain or role from independent sources). Suggest a read when a cluster reaches three tingles.
7. **Retention.** List raw notes in `private/` older than the retention period set in `setup`
   (default 12 months) and delete them on the person's yes (`references/privacy.md`).

Keep the whole report short. The point is decisions, not a dashboard.

## Subcommands

- `review outcome t-0007 killed "accountant software already does it"`: record an outcome by hand.
  Valid outcomes: `advanced`, `pivoted`, `parked`, `killed`, `archived`. Write it as a verdict and
  apply it as in step 2.
- `review ledger t-0007`: show the full assumption ledger for a tingle, ranked as in the read skill.
- `review scan`: optional scan for new signals. Read only the folders, feeds and saved queries in
  `sources.yml`, plus up to 15 web searches across the nine sources in `assets/tags.yml`. Link what
  is found to existing tingles. At most three new tingles per scan may have origin `agent`; label them
  as such. Never generate ideas the sources do not support.
