# Connector adapter

Use a connector the host already has (Notion, Linear, Jira, GitHub Issues, Google Docs and so on) to
create **one** page or issue from `brief.md`.

1. Use only a tool the person names. Never pick one for them.
2. Show the title and the full text that will be created, and the destination (workspace, project,
   database or team). Create nothing until they say yes.
3. Title: the one-sentence change and people, shortened to fit.
4. Body: `brief.md` as is. Attach or link `assumptions.csv` if the tool supports it; otherwise paste
   the assumption table.
5. Never paste anything from `private/`, and never add names.
6. Record the created item's link in `exports/<id>/link.yml` with `adapter: connector` and the tool's
   name.

Outcomes do not come back automatically from connectors. Remind the person of
`/productsense:review outcome`.
