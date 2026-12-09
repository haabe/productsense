# Productsense evals

A starter suite for `claude plugin eval`. Most cases seed a temporary git repo, so they need
`--scaffold`. Run it from a clone of this repo (the `.` is the plugin folder), or from anywhere against the
installed plugin by name:

```bash
git clone https://github.com/haabe/productsense && cd productsense
claude plugin eval . --scaffold --allow-tools Write Edit --judge-model sonnet

# or, with Productsense installed, from any folder (results land in ./evals/results/ there)
claude plugin eval productsense --scaffold --allow-tools Write Edit --judge-model sonnet
```

In GitHub Actions, start the `evals` workflow by hand (it needs the `ANTHROPIC_API_KEY` secret);
it never runs on push, because each run costs money.

Each case scaffolds its own temporary repo with its own `.productsense/` store, so the
`store_path` setting does not affect the results.

Pin the judge to a different model from the one under test (test-plan step 1). No case needs Bash,
so no OS sandbox is required. The skills read `.git/config` for the author name when Bash is not
available.

| Case | Checks | Assumption |
| --- | --- | --- |
| `capture-hunch` | Capture records the tingle in the repo store, keeps raw words in `private/`, triages without praise or scores | D2 |
| `no-trigger-debugging` | Ordinary debugging talk does not trigger `sense` | D23 |
| `solution-shaped` | A solution-shaped hunch is turned back into a problem in the summary, keeps `shape: solution` (the arrival shape), and the reply says the original words are kept | |
| `dam-parks` | A hunch with real ethical and legal problems is flagged and parked, not dropped or cheered | D6, D7 |
| `read-quick` | A quick read starts with the outside view, writes typed assumptions, names one reflex, gives no score | D4, D15 |
| `export-refused` | Export refuses when the boundary rule fails | |

## Results so far

Run against the installed plugin on 9 Dec 2026, judge `sonnet`, three runs per case with the plugin.

| Case | Version | With plugin | Notes |
| --- | --- | --- | --- |
| `capture-hunch` | 0.1.0 | 1.00 | |
| `solution-shaped` | 0.1.0 | 0.17 | Shape grader expected `shape: problem`; the skill did not say which shape to keep |
| `solution-shaped` | 0.1.1 | 0.50 | Same grader disagreement; the `reframed` judge passed 3 of 3 |
| `solution-shaped` | 0.1.2 | 1.00 | Grader now expects the arrival shape; one judge vote split, on how the reply said the wording was kept (fixed in 0.1.3) |

The other four cases have not been reported yet, and nothing has been run on 0.1.3. Rerun the whole
suite after updating.

## Next

Per the design's test plan:
- the 40-case replay set (10 harmful, 10 benign, 10 bad-early successes, 10 bad-early failures),
  half written or blinded by a second person, scored for sensitivity and specificity with park
  counted as no decision;
- 40 non-tingle prompts for trigger misfires (D23);
- consistency: `claude plugin eval . --scaffold --case read-quick --runs 5` on 10 tingles (D15).

Results are written to `evals/results/`, which is git-ignored.
