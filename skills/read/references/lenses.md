<!-- Generated from shared/references/lenses.md by tools/sync_shared.py. Edit the source, not this copy. -->

# The 13 lenses

Each lens is a sniff, not an analysis: one or two questions, one state, one sentence of evidence,
and any assumption it rests on. Tier says where a lens first runs: T triage, Q quick read, F full
read. The two dam lenses are defined in `dam-lenses.md` and use their own scale.

| # | Lens | Tier | Sniff questions | Strong signal | Go deeper (method; Mycelium skill if installed) |
| --- | --- | --- | --- | --- | --- |
| 0 | Outside view | Q | How often do things like this succeed? Who tried, and how did they fail? | A known graveyard whose cause no longer holds; every base rate sourced or marked `unsourced` | Web search; `bias-check` |
| 1 | Novelty | F | What is new: the problem, the people, the mechanism, or only the packaging? | New mechanism or newly reachable people, not a reskin | Wardley mapping; `wardley-map` |
| 2 | Why now | Q | What changed recently in technology, cost, behaviour or rules? | A dated, checkable enabling change | Horizon scan |
| 3 | Stakeholders | T | Who uses it, who pays, who is affected without choosing to be? | Direct and indirect groups named; payer and user known | User needs mapping; `user-needs-map` |
| 4 | Value (desirability) | Q | When did someone last hit this, and what did they do? What do they use instead today? | A costly workaround, a spreadsheet, money spent on a substitute | Jobs to be done; `jtbd-map` |
| 5 | Usability | F | Could the people who need it adopt it in their context, including people with disabilities? | Fits an existing habit or moment; no access barrier | `usability-check`, `a11y-check` (later) |
| 6 | Feasibility | F | Could a crude version exist in two weeks with the means the person has? | A known path; the risk is effort, not invention | Spike |
| 7 | Viability and reach | Q | Who would pay, roughly how much, and how would the first 100 hear of it? | An existing budget line, a paid substitute, a channel already reached | `ice-score` (later) |
| 8 | Founder fit (means) | Q | Why this person? What do they know, whom do they know, what can they lose? | Unfair access to the people or the insight. Self-reported, so never above `faint` on its own | `means.yml` |
| 9 | Consequences | F | Intended and unintended outcomes, including environmental; which to amplify, which to mitigate? | Harms foreseeable and fixable by design | Consequence scanning; `harms-check` |
| 10 | Ethics and morals (dam) | T | See `dam-lenses.md` | `none-detected`, naming what was checked | Harms review; `harms-check` |
| 11 | Law and regulation (dam) | T | See `dam-lenses.md` | `none-detected` (not legal advice) | A lawyer; `regulatory-review`, `privacy-check` |
| 12 | Taste | F | Describe the good version in the user's own words. Which product they already love sets the bar? | A precise, user-worded picture of good and a named reference; otherwise `unknown` | Calibration record |

## States for lenses 0 to 9 and 12

- `strong`: must cite evidence at level `said` or higher (see `evidence-ladder.md`).
- `faint`: plausible, untested. Must create a ledger entry.
- `unknown`: no idea yet. Must create a ledger entry.
- `against`: evidence that it fails.

A read with mostly `unknown` is normal at this stage. Never sum states into a score.

## Tiers

- **Triage** (2 minutes, no web): stakeholders (3), ethics (10), law (11), plus "what do they do
  about it today?".
- **Quick read** (5 minutes, up to 5 web searches): outside view (0), why now (2), value (4),
  viability (7), founder fit (8), ethics (10), law (11).
- **Full read** (20 minutes, up to 15 web searches): all 13, a 60-second premortem, then the skeptic.
