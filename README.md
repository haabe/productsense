# Productsense

Senses product opportunities before discovery starts. Productsense amplifies your own noticing: it
captures a hunch in seconds, triages it in two minutes, reads the promising ones through 13 lenses
with an open assumption ledger, designs cheap probes, scores your forecasts over time, and exports a
neutral brief to whatever you use for discovery.

It never generates ideas for you, never gives a numeric score, and never treats your own experience
as outside evidence.

Version 0.1.4 (Core tier). Changes are listed in [CHANGELOG.md](CHANGELOG.md). Design and rationale:
the Productsense design doc.

## Install (Claude Code)

To try it locally:

```bash
claude --plugin-dir ./productsense
```

To install it for everyday use:

```
/plugin install productsense --marketplace haabe/productsense
```

On enable, Claude Code asks for your **personal store** folder (default `~/.productsense`). Then run
`/productsense:setup` once.

Other hosts that support Agent Skills: copy the folders under `skills/` into the host's skills
folder, and add `AGENTS.md` from this repo to your agent instructions.

## Skills

| Skill | Use it to |
| --- | --- |
| `/productsense:sense` | Capture and triage a hunch. `--inbox` imports hunches noted elsewhere; `move` switches stores |
| `/productsense:read` | Read a hunch: outside view, lenses, assumption ledger, one reflex |
| `/productsense:probe` | Design the smallest test of the riskiest assumption, with forecasts; record results |
| `/productsense:review` | Weekly: due tripwires, outcomes, calibration, clusters, retention. Subcommands `outcome`, `ledger`, `scan` |
| `/productsense:export` | Export a neutral brief (Markdown, JSON, CSV) and hand it to an adapter |
| `/productsense:setup` | Store, capture inbox, means, sources, tags, retention and redaction |

A `skeptic` agent argues against full reads. A `SessionStart` hook prints one line when something is
due; it does nothing until a store exists.

## Where records go

- Inside a git repo: `<repo>/.productsense/`. `private/` (raw words) is git-ignored; the rest can be
  committed if you choose.
- Elsewhere: your personal store.
- A plain chat with no file access: nothing is recorded.

Reads send redacted text to the model provider your agent uses. See `skills/sense/references/privacy.md`.

## Adapters

`markdown` (default), `json`, `connector` (one page or issue in a tool your agent is connected to),
and `mycelium`, which waits for Mycelium's import skill (`mycelium.intake/v1`) and is used only when
the host lists `mycelium:import`.

## Develop

```
shared/           # single source for references and assets used by several skills
tools/sync_shared.py   # copies shared/ into each skill; --check fails if a copy is stale
tests/            # python3 -m unittest discover tests
evals/            # six starter cases and results so far; see evals/README.md
```

Edit files in `shared/`, never the copies, then run `python3 tools/sync_shared.py`.

Checks run in three places:

- **Before each commit**, once you run `git config core.hooksPath tools/hooks` in your clone
  (`tools/hooks/pre-commit`): the sync check and the unit tests always; and, when the staged changes
  can affect behaviour, the model-graded evals for the affected cases, one run each. A change to
  `skills/sense` runs its four cases, `skills/read` runs `read-quick`, `skills/export` runs
  `export-refused`, a change to `shared/`, `agents/`, `hooks/` or `plugin.json` runs all six, and a
  change to one case's folder runs that case. Docs, tests and tools run none. This needs a signed-in
  Claude Code and costs money; `PS_EVAL_RUNS=3` raises the runs, `PS_SKIP_EVALS=1` skips the evals
  for one commit, and `git commit --no-verify` skips every check.
- **On every push and pull request** (`.github/workflows/ci.yml`): the same two, plus
  `claude plugin validate --strict`. On `main`, CI tags each new version `v<version>`.
- **Both places** also run `tools/check_version_bump.py`: if any shipped file changed since the
  current version's tag, bump the version in `plugin.json`. Claude Code caches installed plugins per
  version, so a change shipped under an old number never reaches anyone.
- **By hand** (`.github/workflows/evals.yml`, Actions tab, Run workflow): the model-graded evals,
  all six or one case. They cost money, so they never run on push. Needs the repository secret
  `ANTHROPIC_API_KEY`; results are uploaded as the `eval-results` artifact.

Scripts need Python 3. The review scripts also need PyYAML; `jsonschema` is used for full brief
validation when installed.
