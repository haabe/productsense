---
name: probe
description: Designs the smallest, cheapest test of a hunch's riskiest assumption, with consent wording, a dated kill criterion, a budget within affordable loss, and forecasts from the person and the agent. Use when the person runs /productsense:probe, asks how to test or validate a logged hunch or assumption cheaply, or after a read chooses probe. Also records what a probe observed when it is done.
metadata:
  plugin: productsense
  version: "0.1.4"
---

# Probe: the smallest honest test

## Design

1. **Target.** One assumption: the highest-ranked one in the ledger that can be tested now. Say which
   and why in one line.
2. **Method.** The cheapest thing that could prove it wrong: a handful of conversations about past
   events, a shadowed afternoon, one landing page or fake door with honest disclosure. For anything
   involving people, follow `references/mom-test.md`.
3. **Consent.** If people are involved, write the consent line from `references/privacy.md` in the
   person's voice, and leave `consent_given` unset until they confirm it was said.
4. **Kill criterion.** A state and a date: "Fewer than 2 of 5 show manual copying, by 2026-12-23."
5. **Budget.** Hours and money, checked against affordable loss in `means.yml`. If it exceeds the
   "cheap probe" threshold, run a full read first.
6. **Forecasts.** Ask the person for their probability that the kill criterion's event happens. Only
   after they answer, give the agent's own probability. Record both in `calibration.yml` as a
   forecast with the event wording, date, author and the tingle's tags.

Write the probe to `probes.yml`, set the tingle's `status: probing` and `due` to the probe's date,
and set the targeted assumption's `status: testing`.

## Record results

When the person reports back (or `review` finds a probe past its date):
- Write `observed` in plain facts, with roles, not names. Interpretations go in the read card, not
  here.
- Set `completed`.
- Resolve the forecast: `outcome` true or false and `resolved` date.
- Update each targeted assumption: add an evidence item (date, level from
  `references/evidence-ladder.md`, what, who_role, how_learned, is_the_builder) and set its status to
  `supported` or `refuted`, or back to `open` if the result was unclear.
- Suggest the next step: another read, a park, a drop or an export.
