# Productsense habits (for agents without plugin hooks)

Add this to your agent instructions if your host runs Productsense's skills but not its hooks.

- At the start of a session, if a `.productsense/` folder exists in the current repo or the personal
  store exists, check `tingles.yml` and `probes.yml` for `due:` dates on or before today and
  `inbox/` for files. If any, say so in one line and suggest the review skill. Otherwise say nothing.
- Only capture a hunch when the person asks to note, log or capture one, or runs the sense skill.
  Never capture from ordinary conversation on your own.
