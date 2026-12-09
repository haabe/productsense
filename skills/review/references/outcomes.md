# Outcomes

Productsense records five neutral outcomes for an exported tingle:
`advanced`, `pivoted`, `parked`, `killed`, `archived`.

They arrive three ways:
1. By hand: `/productsense:review outcome <id> <outcome> "<reason>"`.
2. A file in `<store>/inbox/` matching `productsense.verdict/v1`.
3. An adapter that can query the downstream tool's status (see the export skill's adapter notes).

## Mapping for Mycelium's status query (draft)

Mycelium's `/mycelium:intake-status` is designed but not yet released. When it is, map its `state`
as follows. Until it ships, use the manual route.

| Mycelium state | Productsense outcome |
| --- | --- |
| `purpose_stated`, `in_work`, `released` | advanced |
| `closed` with a positive outcome word | advanced |
| `purpose_changed: true` (any state) | pivoted |
| `parked`, `killed`, `archived` | the same word |
| `discarded` | killed |
| `candidate`, `placed`, `chosen`, `purpose_not_yet_stated`, `not_found` | no change yet |

`placed` and `chosen` stay "no change yet" until Mycelium confirms its script can report them
reliably.
