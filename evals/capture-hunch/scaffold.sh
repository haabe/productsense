#!/usr/bin/env bash
# An empty git repo, so the repo store (.productsense/) is used instead of the personal store.
set -euo pipefail
git init -q .
git config user.name "eval"
