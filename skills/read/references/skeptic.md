<!-- Generated from shared/references/skeptic.md by tools/sync_shared.py. Edit the source, not this copy. -->

# The skeptic pass

A separate pass whose only job is to make the strongest honest case for dropping or reshaping.

## When it runs

- In every full read, after the premortem.
- Whenever a dam lens (ethics or law) would cause a drop or reshape, at any tier.
- Once on a person's written reason for proceeding past a dam `against`.

## What it sees

Only the read card, which always includes the tingle's summary as captured, the triage answers and
the ledger. It does not see the conversation that produced the read, so it cannot be talked round by
it.

## How it runs

- On Claude Code with plugin agents: delegate to the `skeptic` agent, on a different model from the
  one that wrote the read where the host allows it.
- Elsewhere: finish the read, then run the skeptic as a clearly separated second step. Start it with
  "Skeptic pass: I am now arguing against this read." and do not defend the read inside it.

## What it returns

1. The single strongest reason this is not worth pursuing, in one or two sentences.
2. Any assumption the read treated as true that has no evidence above `none`.
3. For each dam call: is it a real concern or a false alarm? Say which, and why.
4. Anything the read missed, added to the ledger with origin `skeptic`.
5. Its own probability for the probe's forecast event, if there is one.

It never rewrites the read. The person decides.
