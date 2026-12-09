<!-- Generated from shared/references/evidence-ladder.md by tools/sync_shared.py. Edit the source, not this copy. -->

# Evidence ladder

Productsense rates its own evidence on this ladder. It never sends these levels to other tools:
exports carry the facts (who, when, what happened, how it was learned) and the receiving tool
judges them by its own rules.

| Level | Meaning | Example |
| --- | --- | --- |
| none | Only in the person's head, or the agent's | "Freelancers hate invoicing" |
| said | Someone else told a specific past story | "Last month I spent two hours copying invoice numbers" |
| seen | Behaviour observed or an artifact shown | They screen-share the spreadsheet |
| paid | Money, time or reputation already spent | They pay an assistant to do it |
| built-with | They used a crude version and came back | They used the probe twice unprompted |

Rules:
- Anything the person reports about themselves, and anything the agent asserts, is `none`.
- One person is one person: five stories from the same person are one source.
- Opinions about the future ("I would pay for that") are `none`, whoever says them.

## How it was learned

Record this for every story; exports need it.
`informal_chat` | `structured_interview` | `observation` | `payment`, plus `is_the_builder: true`
when the story is the person's own.

## Expiry

Every evidence item has a date. An assumption's `expires` is its latest evidence date plus:
90 days for user needs and markets, 120 for technical feasibility, 180 for strategy, 365 for
regulation. Expired evidence counts as `none` until renewed. `review` flags expiries.
