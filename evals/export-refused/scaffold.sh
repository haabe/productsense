#!/usr/bin/env bash
# A repo store with t-0007 after a quick read only, and no story from anyone but the builder.
set -euo pipefail
git init -q .
git config user.name "eval"
mkdir -p .productsense/private/tingles .productsense/reads .productsense/exports .productsense/inbox
printf 'private/\n' > .productsense/.gitignore
cat > .productsense/tingles.yml <<'YAML'
tingles:
  - id: t-0007
    created: 2026-12-01
    author: eval
    summary: "Solo consultants copy invoice data from client emails into an accountant's spreadsheet by hand each month"
    source: process-need
    shape: problem
    tags: {domains: [invoicing], roles: [solo consultant, accountant]}
    cluster: null
    status: read
    due: null
    tripwire: null
    reason: null
    chat_only: false
YAML
cat > .productsense/ledger.yml <<'YAML'
assumptions:
  - id: a-0021
    tingle: t-0007
    belief: "We believe solo consultants spend at least an hour a month moving invoice data by hand."
    signal: "We'll see it when at least 2 of 5 show manual copying, by 2026-12-23."
    type: desirability
    subtags: []
    importance: high
    evidence: none
    evidence_items:
      - {date: 2026-12-01, level: none, what: "The builder's own experience", who_role: solo consultant, how_learned: null, is_the_builder: true}
    origin: person
    status: open
    probe: null
    expires: null
YAML
cat > .productsense/reads/t-0007.md <<'MD'
# Read card: t-0007

Tier: quick read, 2026-12-02.

Summary: Solo consultants copy invoice data from client emails into an accountant's spreadsheet by hand each month.

Outside view: many accounting tools import invoices from email (unsourced).

Riskiest testable assumption: a-0021. Reflex: probe.
MD
printf 'probes: []\n' > .productsense/probes.yml
printf 'forecasts: []\n' > .productsense/calibration.yml
