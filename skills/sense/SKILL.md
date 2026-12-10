---
name: sense
description: Captures a product hunch in seconds and triages it in two minutes. Use when the person runs /productsense:sense, or asks to note, log, park or capture an idea, a hunch, an opportunity or a product signal ("note this idea", "I have a hunch", "log this as a tingle"). Also imports a capture inbox (sense --inbox) and moves a tingle between stores (sense move). Do not trigger on ordinary debugging or troubleshooting talk such as "weird that the build fails".
compatibility: Works in any Agent Skills host with file access; without file access it runs in chat-only mode and records nothing.
metadata:
  plugin: productsense
  version: "0.1.4"
---

# Sense: capture and triage

Productsense amplifies the person's own noticing. It never invents ideas for them. This skill is the
front door: capture fast, triage briefly, route to one next step.

## 1. Resolve the store

Follow `references/store.md`: flag, then repo store inside a git repo, then the personal store, then
chat-only mode. Create the store on first use. In chat-only mode, do everything below in the reply
and record nothing.

## 2. Capture (aim for 10 seconds)

- Save the person's words exactly to `private/tingles/<id>.md` with the date and any context they
  gave. Give the tingle the next id (`t-0001` style).
- Write a one-line **summary** in neutral words, using roles, not names, to `tingles.yml`, with
  `status: raw` and the person's short name as `author`.
- Ask nothing, unless the words point to a person: then ask the one privacy question in
  `references/privacy.md` and generalise the summary if needed.
- Confirm in one line: "Logged t-0007: <summary>." Do not praise the idea or evaluate it yet.

Then go on to locate and triage. Stop here only when the person says not to evaluate it yet
("just note it", "only log it", "don't analyse it", "for later"). A plain "log this idea" or
"note this" gets the triage.

### Capture inbox

`sense --inbox` reads the plain-text inbox file named in the personal store's `sources.yml`
(`capture_inbox:`), captures each non-empty line or paragraph as its own tingle, then empties the
inbox after the person confirms the list. This is how hunches noted on a phone or on paper get in.

### Move

`sense move t-0012 --personal` (or `--here`) moves a tingle and all its records to the other store,
keeping its id and noting the move in both stores' records.

## 3. Locate

- **Source**: one value from `sources` in `assets/tags.yml` (or the repo store's own `tags.yml`).
- **Shape**: `problem`, `solution` or `trend`. A solution-shaped tingle ("an app that...") is turned
  back into the problem and the people who have it. Keep the original wording in `private/`, and put
  the problem in the summary. `shape` records how the hunch arrived, so a reframed solution keeps
  `shape: solution`; never change it to `problem` after reframing. When you reframe, add one line
  to the reply: "It came in as a solution, so I logged the problem behind it; your exact words are
  kept in `private/tingles/<id>.md`."
- **Tags**: domains and roles. Reuse existing vocabulary entries; add a new one only when nothing
  fits, and add it to the vocabulary file.

## 4. Triage (about 2 minutes, no web search)

Answer three questions in the reply, briefly:

1. **Who has this problem**, in one line?
2. **What do they do about it today?** If unknown, say so.
3. **Anything disqualifying?** Run the two dam lenses from `references/dam-lenses.md` at sniff depth
   and give each its state: `none-detected` (say what was checked), `flagged`, `unknown` or
   `against`.

Then choose one result and record it in `tingles.yml`:

| Result | When | Record |
| --- | --- | --- |
| **read** | The problem and people are clear enough to read | `status: triaged`, then offer `/productsense:read t-0007` |
| **park** | Interesting but not now, or a dam concern | `status: parked`, a `tripwire` ("state by date") and its `due` date, and a one-line `reason` |
| **drop** | Clearly not worth more attention, for a reason other than a dam call | `status: dropped`, one-line `reason` |

Rules:
- A dam concern at triage means **park**, never drop. A drop or reshape caused by ethics or law goes
  through the skeptic first (see the read skill).
- If three or more tingles in the same cluster come from independent sources, recommend **read**.
- Every park needs a tripwire with a date. A park without one is not allowed.

## Tone

Short. No cheerleading, no scores, no lists of extra ideas. The person's hunch is the material; the
agent's job is to notice what it rests on.
