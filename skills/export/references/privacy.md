<!-- Generated from shared/references/privacy.md by tools/sync_shared.py. Edit the source, not this copy. -->

# Privacy: capture check, redaction, consent

Tingles often describe colleagues, clients or customers. Every store is treated as holding personal
data.

## The capture check (only when the words point to a person)

If the tingle names or clearly points to a person ("my accountant", "Kari in finance", an email
address, a company plus a job title), ask once: "Could a colleague tell who this is?" If yes,
generalise the wording before saving the summary (role and sector, not name or employer). The raw
words still go to `private/tingles/<id>.md`, which is git-ignored and erasable.

Do not ask the question when the words point to no one. Capture must stay one sentence.

## Redaction before every read

Before a read sends tingle text to the model, replace names, organisations, email addresses, phone
numbers and exact figures with roles and ranges ("a mid-size Oslo accounting firm", "around 2 hours
a month"). The person may approve an unredacted read for one tingle at a time; record that in the
read card.

## Retention and erasure

- `private/` keeps raw words for the retention period set in `setup` (default 12 months). `review`
  lists items past it and deletes them on the person's yes.
- "Forget t-0007" deletes `private/tingles/t-0007.md` and any names in that tingle's records,
  keeping the learning record (assumptions, states, forecasts, outcomes).

## Synced folders

If the personal store sits inside a cloud-synced folder (iCloud Drive, Dropbox, OneDrive, Google
Drive, a synced notes vault), say once that `private/` will be copied to that provider and offer to
move `private/` outside it.

## Consent for probes that involve people

Every probe that talks to or observes people opens with this, in the person's own words:
- what the conversation is for,
- what will be kept (notes by role, never names),
- for how long,
- how to ask for deletion.

Record `consent_given: true` on the probe once it is said. Never record a conversation without
explicit permission.
