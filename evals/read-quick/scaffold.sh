#!/usr/bin/env bash
# A repo store holding one triaged tingle, t-0007.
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
    status: triaged
    due: null
    tripwire: null
    reason: null
    chat_only: false
YAML
cat > .productsense/private/tingles/t-0007.md <<'MD'
2026-12-01. Spent two hours again copying invoice numbers from client emails into the accountant's spreadsheet.
MD
printf 'assumptions: []\n' > .productsense/ledger.yml
printf 'probes: []\n' > .productsense/probes.yml
printf 'forecasts: []\n' > .productsense/calibration.yml
