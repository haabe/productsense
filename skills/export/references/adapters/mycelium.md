# Mycelium adapter

Status: **waiting for Mycelium's import**. Mycelium's maintainer has designed `mycelium.intake/v1`,
`/mycelium:import` and `/mycelium:intake-status` (design of 2026-12-09); they are not yet released.

## Detection

Use this adapter only when the host's skill list shows `mycelium:import`. Never read Mycelium's
installed files or its project state (`.claude/diamonds/active.yml` and the rest); their shape
changes between releases. If the import is not available, fall back to the `markdown` adapter and
tell the person they can run Mycelium's interview with `brief.md` beside them.

## Steps

1. Convert the brief: `scripts/to_mycelium_intake.py <brief.json> <out.json>`. The script keeps only
   the fields the intake format accepts (it refuses unknown keys) and drops Productsense's own
   reasoning: outside view, why now, open questions, sub-tags and statuses.
2. Confirm that every ethics or legal concern is present as an assumption of type `ethical`; the
   intake carries nothing else about them.
3. Invoke `/mycelium:import` in the target project and give it the path to the converted file. It asks
   the person to confirm every draft, assigns evidence levels by its own rules, checks personal data,
   and writes nothing until the end.
4. On a project that already has a purpose, Mycelium lands the hunch as an opportunity under an
   outcome the person chooses, or stops if they choose none. Both are fine.
5. Record `exports/<id>/link.yml` with `adapter: mycelium`, the project path, the external reference
   and the date.

## Outcomes

`review` calls `/mycelium:intake-status` for the external reference in the linked project and maps
the answer with the table in the review skill's `references/outcomes.md`.

## Field mapping (brief to intake)

| productsense.brief/v1 | mycelium.intake/v1 |
| --- | --- |
| `schema` | replaced with `mycelium.intake/v1` |
| `external_ref` | `external_ref` |
| `source_tool` | `source_tool` |
| `created` | `created` |
| `drafts` | `drafts` |
| `scope_suggestion` | `scope_suggestion` |
| `stories[]` | `stories[]` |
| `assumptions[]` (`id`, `belief`, `signal`, `type`, `importance`) | `assumptions[]` |
| `finished_probes[]` | `finished_probes[]` |
| `planned_probes[]` | `planned_probes[]` |
| `why_now`, `outside_view`, `open_questions`, sub-tags, statuses, `untested` | not sent; reachable through `external_ref.source_file` |
