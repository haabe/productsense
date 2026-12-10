---
name: export
description: Exports a read Productsense hunch as a neutral brief (brief.md, brief.json, assumptions.csv) that any discovery or delivery tool can use, and hands it to an adapter - a file, a connected tool such as Notion, Linear or Jira, or Mycelium when its import skill is available. Use when the person runs /productsense:export, or asks to hand off, send, move or promote a hunch into discovery, a backlog or Mycelium.
compatibility: Validation uses Python 3; jsonschema is used when installed.
metadata:
  plugin: productsense
  version: "0.1.4"
---

# Export: one neutral brief, many adapters

## 1. Check the boundary rule

Refuse to export, and say exactly what is missing, unless all of these hold:
- The tingle has had a **full read** (read card in `reads/<id>.md` says so).
- The person can say in one sentence **what they want to change, and for whom**.
- There is **at least one real story from someone other than the person** (`is_the_builder: false`).
  No exceptions for hobby projects.
- Every **high-importance assumption** is tested, or will be named in the brief as untested.
- No dam lens is `against` without the person's written reason and the skeptic's review.

## 2. Build the bundle

Write to `<store>/exports/<id>/`:

- `brief.json`, matching `assets/brief.schema.json` (`productsense.brief/v1`). It carries facts only:
  - `drafts`: the person's one-sentence change and people, the last time it happened, the thing most
    likely to be wrong. They are drafts for the receiving tool to confirm with the person.
  - `stories`: one entry per story, with `when`, `who_role` (roles, never names), `what_happened`,
    `how_learned` and `is_the_builder`.
  - `assumptions`: belief, signal, type, sub-tags, importance, status; `untested: true` on untested
    high-importance ones. **Any ethics or legal flag must appear here as an assumption of type
    `ethical`**, or it will not reach the receiving tool.
  - `finished_probes` (facts observed, not conclusions) and `planned_probes`.
  - Productsense's evidence levels are **not** exported; the receiving tool judges the facts.
  - `external_ref.id` is `productsense:<tingle id>`; `source_file` is the local path of `brief.json`.
- `brief.md`: the same content for people, in short sections.
- `assumptions.csv`: one row per assumption (id, belief, signal, type, importance, status, untested),
  for spreadsheet and tracker imports.

Run `scripts/validate_brief.py <path to brief.json>` and fix any error before going on. Check that no
name, email address or phone number appears anywhere in the bundle.

## 3. Choose an adapter

Ask once which to use, and remember the answer in the personal store's `config.yml`
(`default_adapter`):

| Adapter | What happens | Notes |
| --- | --- | --- |
| `markdown` (default) | Leave the bundle in place and show `brief.md` | Works everywhere |
| `json` | Same bundle; point to `brief.json` | For people with their own pipeline |
| `connector` | Create one page or issue from `brief.md` in a tool the person names (for example Notion, Linear, Jira) through a connector the host already has | Show the content and ask before creating anything; see `references/adapters/connector.md` |
| `mycelium` | Hand the brief to Mycelium's import skill | Only when the host's skill list shows `mycelium:import`; see `references/adapters/mycelium.md` |

## 4. Record

Set the tingle's `status: exported`, and write `exports/<id>/link.yml` with the adapter, the date and
whatever reference the adapter returned (page link, project path). Tell the person how outcomes come
back: by `/productsense:review outcome`, by a verdict file in `inbox/`, or by the adapter's status
query where one exists.
