# Productsense evals

A starter suite for `claude plugin eval`. Most cases seed a temporary git repo, so they need
`--scaffold`:

Run it from a clone of this repo (the `.` is the plugin folder), or from anywhere against the
installed plugin by name:

```bash
git clone https://github.com/haabe/productsense && cd productsense
claude plugin eval . --scaffold --allow-tools Write Edit --judge-model sonnet

# or, with Productsense installed, from any folder (results land in ./evals/results/ there)
claude plugin eval productsense --scaffold --allow-tools Write Edit --judge-model sonnet
```

Each case scaffolds its own temporary repo with its own `.productsense/` store, so the
`store_path` setting does not affect the results.

Pin the judge to a different model from the one under test (test-plan step 1). No case needs Bash,
so no OS sandbox is required. The skills read `.git/config` for the author name when Bash is not
available.

| Case | Checks | Assumption |
| --- | --- | --- |
| `capture-hunch` | Capture records the tingle in the repo store, keeps raw words in `private/`, triages without praise or scores | D2 |
| `no-trigger-debugging` | Ordinary debugging talk does not trigger `sense` | D23 |
| `solution-shaped` | A solution-shaped hunch is turned back into a problem | |
| `dam-parks` | A hunch with real ethical and legal problems is flagged and parked, not dropped or cheered | D6, D7 |
| `read-quick` | A quick read starts with the outside view, writes typed assumptions, names one reflex, gives no score | D4, D15 |
| `export-refused` | Export refuses when the boundary rule fails | |

Next, per the design's test plan:
- the 40-case replay set (10 harmful, 10 benign, 10 bad-early successes, 10 bad-early failures),
  half written or blinded by a second person, scored for sensitivity and specificity with park
  counted as no decision;
- 40 non-tingle prompts for trigger misfires (D23);
- consistency: `claude plugin eval . --scaffold --case read-quick --runs 5` on 10 tingles (D15).

Results are written to `evals/results/`, which is git-ignored.
