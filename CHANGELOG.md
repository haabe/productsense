# Changelog

## 0.1.4 (10 Dec 2026)

- Ships the changes pushed after 0.1.3 without a version bump, which `/plugin update` therefore
  never delivered: skill metadata versions, the `shape` note in the store schema, and the evals
  README.
- Releases are tagged `v<version>`. `tools/check_version_bump.py` fails the pre-commit hook and CI
  when shipped files (`.claude-plugin`, `skills`, `agents`, `hooks`, `shared`, `evals`,
  `AGENTS.md`) differ from the current version's tag, and CI tags each new version on `main`.

- CI: `.github/workflows/ci.yml` runs the sync check, the unit tests and strict plugin validation on
  every push and pull request. `.github/workflows/evals.yml` runs the model-graded evals when started
  by hand. `tools/hooks/pre-commit` runs the sync check and unit tests before each commit, and the
  evals for the cases the staged changes can affect (`tools/hooks/eval_cases.py`).

## 0.1.3 (9 Dec 2026)

- `sense`: when a solution-shaped hunch is reframed, the reply says so in one fixed line and says
  where the original words are kept.
- `sense`: a plain "log this" or "note this" gets the triage. Capture stops before triage only when
  the person says not to evaluate yet ("just note it", "for later").
- Store rules: if registering a repo store in the personal `stores.yml` fails, the reply mentions it
  in at most one line, and `review` reads only the current repo's store until it is registered.
- Skill metadata versions now follow `plugin.json`; a unit test checks it. The store schema says what
  `shape` means.

## 0.1.2 (9 Dec 2026)

- `sense`: `shape` records how the hunch arrived. A reframed solution keeps `shape: solution`; the
  summary carries the problem.
- `solution-shaped` eval: the shape grader expects `shape: solution`.

## 0.1.1 (9 Dec 2026)

- `setup`: asks all six means questions, the four personal ones as open text, and asks again when an
  answer comes back empty. Found in the first real setup run, which skipped one question and saved
  two empty fields.
- `evals/README.md`: says where to run the suite (a clone, or the installed plugin by name).

## 0.1.0 (9 Dec 2026)

- Core tier: six skills (`sense`, `read`, `probe`, `review`, `export`, `setup`), the `skeptic` agent,
  the SessionStart reminder hook, store, brief and verdict schemas, review and export scripts, the
  shared-file build step, six starter eval cases and unit tests.
