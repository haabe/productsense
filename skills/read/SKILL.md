---
name: read
description: Reads a captured product hunch (a tingle such as t-0007) through Productsense's lenses, writes an open assumption ledger, names the riskiest testable assumption and ends in one reflex (drop, park, probe or export). Use when the person runs /productsense:read, asks to read, assess, think through or pressure-test a logged hunch, or after sense triage says read. Quick read by default; full read with a skeptic pass before an export or a costly probe.
metadata:
  plugin: productsense
  version: "0.1.4"
---

# Read: lenses, ledger, one reflex

## 0. Load and redact

Resolve the store (`references/store.md`) and load the tingle, its triage notes and any existing
ledger entries. Before sending tingle text anywhere, redact it as in `references/privacy.md`, unless
the person has approved an unredacted read for this tingle.

Decide the tier:
- **Quick read** (default): about 5 minutes, at most 5 web searches.
- **Full read**: about 20 minutes, at most 15 web searches. Run it when the person asks, before any
  export, or before a probe that costs more than the "cheap probe" threshold in `means.yml`.

State the tier and budget in one line before starting.

## 1. Outside view first

Before any inside detail: how often do things like this succeed, and who tried before? Use web
search. Every base rate needs a source link that actually supports the claim; otherwise mark it
`unsourced` and log it as an assumption with origin `agent`.

## 2. Lenses

Run the lenses for the tier from `references/lenses.md`, with the two dam lenses from
`references/dam-lenses.md`. For each: state and one sentence of evidence. Present them as a table.

- `strong` needs evidence at level `said` or higher (`references/evidence-ladder.md`).
- Founder fit is self-reported, so it is never above `faint` on its own.
- `faint` and `unknown` each create a ledger entry.

## 3. Assumption ledger

Write every belief the read rests on to `ledger.yml` (shape in `references/store.md`). Sources of
entries:
- every `faint` or `unknown` lens state,
- a scan of the tingle's own wording for hidden assumptions: "everyone", "always", "nobody has",
  "would pay", "just needs",
- each premortem cause (full read), restated as the belief that would have to be false,
- every dam `flagged` (type `ethical`, sub-tag `legal` for law),
- every unsourced claim the agent makes (origin `agent`).

Phrase beliefs as "We believe [who] [does or needs X]" and signals as "We'll see it when [observable
result] by [date]".

**Riskiest assumption**: rank by importance, then weakest evidence, then type (ethical, desirability,
viability, feasibility, usability). The probe targets the highest-ranked one that can be tested now;
any higher-ranked one that cannot stays visibly open and must be settled before export.

## 4. Full read only: premortem and skeptic

- **Premortem** (60 seconds): "It is a year from now and this failed. Why?" Three causes at most.
- **Skeptic**: follow `references/skeptic.md`. On Claude Code, delegate to the `skeptic` agent with
  the read card only. Elsewhere, run it as a clearly separated second step.

The skeptic also runs at any tier when a dam lens would cause a drop or reshape.

## 5. Respond: one reflex

| Reflex | Condition |
| --- | --- |
| **drop** | Not worth more attention. One-line reason. Never on a dam call alone without the skeptic |
| **park** | Not now. Needs a tripwire ("state by date") and `due` |
| **probe** | Hand to `/productsense:probe` with the riskiest testable assumption |
| **export** | The boundary rule holds (below). Hand to `/productsense:export` |

**Boundary rule for export**: the person can say in one sentence what they want to change and for
whom; there is at least one real story from someone other than the person; and every
high-importance assumption is tested or named as untested. Export also requires a full read.

If a dam lens is `against`: reshape or park. To go on, the person writes the objection and their
reason in their own words into the read card, and the skeptic reviews that reason once.

## 6. Write the read card

Write `reads/<id>.md` with: tier and date, the summary as captured, triage answers, outside view with
sources, lens table, top five ledger entries, premortem and skeptic output (full read), the riskiest
testable assumption, and the reflex. Update the tingle's `status`.

Never give a numeric score. Never add new ideas the person did not raise; if a better framing occurs,
log it as an assumption with origin `agent` and say so.
