<!-- Generated from shared/references/store.md by tools/sync_shared.py. Edit the source, not this copy. -->

# Stores: where Productsense records things

Results are shown where the person is working. Records go to a **store**. Resolve the store before
writing anything, in this order:

1. An explicit flag in the request: `--here` (repo store), `--personal` (personal store) or
   `--store <path>`.
2. Inside a git repo (a `.git` folder in the working directory or a parent): the **repo store**,
   `<repo root>/.productsense/`.
3. Anywhere else with file access: the **personal store**. On Claude Code its path is the plugin
   setting `store_path` (`${user_config.store_path}`). On other hosts, read `config.yml` in
   `~/.productsense/`; if neither exists, use `~/.productsense/`.
4. No file access at all (a plain chat): **chat-only mode**. Show results in the reply, record
   nothing, and say once that the tingle is not part of calibration. Offer the result as a block the
   person can copy.

Never store anything in the plugin's own folders. `${CLAUDE_PLUGIN_DATA}` is deleted when the plugin
is uninstalled; use it for caches only.

## First use of a store

If the resolved store does not exist, create it with this layout and tell the person in one line:

```
<store>/
  tingles.yml        # tingles: list of tingle records (no raw words)
  ledger.yml         # assumptions: list of assumption records
  probes.yml         # probes: list of probe records
  calibration.yml    # forecasts: list of forecast records
  reads/             # read cards, one file per tingle: t-0001.md
  exports/           # export bundles, one folder per tingle
  inbox/             # verdict files dropped by other tools
  private/           # raw words and anything naming people. Git-ignored, erasable
    tingles/         # t-0001.md holds the words as said
  .gitignore         # contains the single line: private/
```

When a repo store is created, also register it in the personal store's `stores.yml`
(`stores: [{path: <repo root>, added: <date>}]`) so `review` can read across stores. Create the
personal store first if needed. If that write fails (a sandbox or permissions), carry on with the
repo store and mention it in at most one line at the end of the reply; `review` then reads only the
current repo's store until it is registered.

## Ids

`t-0001` tingles, `a-0001` assumptions, `p-0001` probes, `f-0001` forecasts, `c-001` clusters. To
pick the next id, read the file and take the highest existing number plus one, compared as numbers,
keeping four digits (three for clusters). Ids are never reused, even after a drop.

## Record shapes

Write YAML. Keep these field names exactly; other tools and the review scripts read them.
`assets/store.schema.json` is the formal definition.

```yaml
tingles:
  - id: t-0007
    created: 2026-12-09
    author: <short name: the git user name (git config user.name, or [user] name in .git/config), else asked once>
    summary: "Solo consultants copy invoice data into an accountant's spreadsheet by hand"
    source: process-need        # see tags.yml: sources
    shape: problem              # problem | solution | trend
    tags: {domains: [invoicing], roles: [solo consultant, accountant]}
    cluster: null
    status: raw                 # raw | triaged | read | parked | probing | exported | dropped
    due: null                   # date a tripwire or probe falls due (the reminder hook reads this)
    tripwire: null              # "state by date", e.g. "3 more consultants mention it by 2027-01-15"
    reason: null                # one line, required for dropped and parked
    chat_only: false

assumptions:
  - id: a-0021
    tingle: t-0007
    belief: "We believe solo consultants spend at least an hour a month moving invoice data by hand."
    signal: "We'll see it when at least 2 of 5 show manual copying, by 2026-12-23."
    type: desirability          # desirability | usability | feasibility | viability | ethical
    subtags: []                 # legal, timing (viability), founder-fit (feasibility)
    importance: high            # high | medium | low
    evidence: none              # none | said | seen | paid | built-with
    evidence_items: []          # [{date, level, what, who_role}]
    origin: person              # person | agent | skeptic
    status: open                # open | testing | supported | refuted | retired
    probe: null
    expires: null               # last evidence date + window by type (see evidence-ladder.md)

probes:
  - id: p-0004
    tingle: t-0007
    targets: [a-0022]
    method: "Ask five consultants to show how they handled last month's invoices"
    consent_given: true
    participants: [solo consultant, solo consultant, accountant]
    kill_criterion: "Fewer than 2 of 5 copy by hand, by 2026-12-23"
    budget: {hours: 3, money: 0}
    started: 2026-12-09
    due: 2026-12-23
    observed: null
    completed: null

forecasts:
  - id: f-0012
    tingle: t-0007
    probe: p-0004
    author: havard
    event: "At least 2 of 5 consultants show manual copying within 14 days"
    by: 2026-12-23
    p_person: 0.60
    p_agent: 0.35
    outcome: null               # true | false, set when resolved
    resolved: null
    tags: [process-need, invoicing]
```

Raw words go to `private/tingles/<id>.md`, never into `tingles.yml`. Everything outside `private/`
uses roles, not names, so it can be committed if the person chooses.
