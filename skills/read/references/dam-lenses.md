<!-- Generated from shared/references/dam-lenses.md by tools/sync_shared.py. Edit the source, not this copy. -->

# Dam lenses: ethics and law

Two lenses can stop a read on their own, whatever the others say. They use their own scale, because
"strong" on a harm or legal question would read as a clearance.

## Scale

- `none-detected`: nothing found. Always say what was checked. Never write "clear", "safe" or
  "legal".
- `flagged`: a plausible concern. Always creates a ledger entry of type `ethical` (sub-tag `legal`
  for lens 11), importance `high` unless the person lowers it with a reason.
- `unknown`: not enough information to check.
- `against`: a credible objection the idea cannot avoid as it stands.

## Lens 10: ethics and morals

Ask:
- Would the people affected object if they understood how it works?
- Does it rely on deception, addictive design, dark patterns, or exploiting someone's vulnerability
  (age, money trouble, health, loneliness, dependence on an employer)?
- How could it be misused, and by whom?
- Who is affected without choosing to be (indirect stakeholders)?

## Lens 11: law and regulation

Ask which of these it touches, and in which jurisdictions it would launch:
health, finance, children, personal data, AI, safety, employment, consumer protection,
accessibility (for example the European Accessibility Act), intellectual property.

Name each domain touched. This lens never gives legal advice; when `flagged` or `against`, point to
a lawyer, or to Mycelium's `regulatory-review` and `privacy-check` if installed.

## The dam rule

- `against` on either lens ends the read with "reshape or park". Never "drop" on a dam alone: a dam
  call at triage or in a quick read defaults to **park**, and the skeptic reviews it (see
  `skeptic.md`) before any drop.
- To continue past `against`, the person writes the objection and their reason to proceed, in their
  own words, into the read card. The skeptic then reviews that reason once. The agent does not argue
  the objection away.
- False alarms matter as much as missed harms: a wrongly parked idea is a real cost. When unsure,
  say `unknown`, not `against`.
