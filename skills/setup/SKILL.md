---
name: setup
description: Sets up Productsense for a person or a team - where records are stored, a capture inbox for hunches noted away from the computer, means and affordable loss (including the cheap-probe threshold), allowed scan sources, the tag vocabulary, retention of raw notes, redaction, and a plain statement that reads go to the model provider. Use when the person runs /productsense:setup, uses Productsense for the first time, or asks to change any of these settings.
metadata:
  plugin: productsense
  version: "0.1.3"
---

# Setup

Takes about 10 minutes the first time. Ask one thing at a time, offer the default, and write each
answer as it lands so nothing is lost if the person stops.

## 1. Where records go

Explain the store rule in two sentences (`references/store.md`): repo store inside a git repo,
personal store elsewhere, nothing recorded in a plain chat. Then:
- **Personal store path.** On Claude Code it is the plugin setting `store_path`; confirm it, or tell
  the person to change it with `/config`. On other hosts, ask and write it to
  `~/.productsense/config.yml` as `store_path:`. Create the store.
- **Synced folder check.** If the path is inside iCloud Drive, Dropbox, OneDrive, Google Drive or a
  synced notes vault, say that `private/` would be copied to that provider and offer to keep
  `private/` outside it (`private_path:` in `config.yml`).

## 2. Privacy

Say plainly: "When you read a hunch, its text is sent to the AI model provider your agent uses.
Names and figures are replaced with roles and ranges first." Then set:
- `retention_months` for raw notes (default 12),
- `redact_before_read` (default true; per-tingle exceptions are asked at read time),
- `lawful_basis`: for notes about clients, customers or colleagues, a short statement of why the
  person may keep them (for example legitimate interest in improving their own service). Not legal
  advice; suggest a lawyer if unsure.

## 3. Capture inbox

Ask where hunches noted away from the computer land: a plain-text file in a notes app, a synced
file, or none. Write it to `sources.yml` as `capture_inbox:`. `/productsense:sense --inbox` imports it.

## 4. Means

Write `means.yml` (copy the template in `assets/means.yml`). Ask every one of these; skip none:

1. `who_i_am`: a line or two on role, strengths and what they care about.
2. `what_i_know`: domains they know well.
3. `whom_i_know`: groups they can reach, as roles, never names.
4. `where_i_live_in_the_future`: where they already see what most people don't yet (Paul Graham).
5. **Affordable loss**: hours and money a month, and what reputation they would not risk.
6. **Cheap-probe threshold**: the largest probe (hours and money) they would run without a full read first.

Items 1 to 4 are the person's own words: ask them as open text (a text question, or plain words),
never as a choice list. If an answer comes back empty, or as a choice such as "write my own" with no
text, ask again in plain words before writing the file. Leave a field empty only when the person says
to skip it, and say which fields are empty in the setup summary.

## 5. Sources for scans

Write `sources.yml` from `assets/sources.yml`: folders, feeds and saved searches `review scan` may
read. Nothing outside this list is read.

## 6. Tags

Copy `assets/tags.yml` into the personal store if missing. For a team repo store, offer a repo-level
`tags.yml` and `means.yml` that override personal ones for that repo.

## 7. Author name

Use the git user name if set (`git config user.name`, or the `[user] name` line in `.git/config` or
`~/.gitconfig` when no shell is available), else ask for a short name. Every record carries it, so a team's
forecasts are scored per person.

End with a three-line summary of what was set and how to change it.
