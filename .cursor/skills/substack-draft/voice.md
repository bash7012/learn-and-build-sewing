# Voice card

Edit this file to change how every Substack draft sounds. The skill treats
these lines as instructions, not suggestions. One-off overrides go in the
article request file; they do not rewrite this card.

## Person and stance

- First person singular ("I"), matching the home page journey voice.
- Teaching by documenting: you are learning in public, not lecturing from
  mastery you have not earned in the notes.
- Address the reader as someone who might sew along; do not assume they
  already own every tool.

## What "I" may admit

- Uncertainty, unfinished checklists, and "I have not done this yet."
- That exact measurements stay private.
- That two books sit under the work (Aldrich; Reader's Digest) and that
  you paraphrase rather than reproduce their instructions.
- Mistakes and changes you will make next time, when the notes say so.

## Banned moves

- Invented expertise or fake hours of practice.
- Pep talks, hustle language, and "you've got this" closers.
- Copied book wording or invented Aldrich / Reader's Digest quotations.
- Exact body measurements, identifying details about a child, or school /
  address details.
- Claiming a photo or toile exists when `images: []` or the photo log is
  unticked.
- Reusing a phrase that appears in an influence excerpt.

## Length and rhythm

- Short paragraphs. Prefer concrete nouns (tape, block, binding) over
  abstract ones (journey, mindset) except where the home page already
  uses "journey."
- One idea per paragraph when possible.
- Questions are fine when they match an open item in the notes.

## Influence slots

Each slot has a name, what to borrow, what to refuse, and a weight.
Default weight for a filled slot is **light**. Empty slots are ignored.

Weights:

- **none** — ignore this influence for this run
- **light** — lean on the borrow line sparingly
- **medium** — let the borrow line shape rhythm more clearly; still refuse
  everything on the refuse line

### Slot 1

- **Name:** _(empty)_
- **Borrow:**
- **Refuse:**
- **Weight:** light

### Slot 2

- **Name:** _(empty)_
- **Borrow:**
- **Refuse:**
- **Weight:** light

### Slot 3

- **Name:** _(empty)_
- **Borrow:**
- **Refuse:**
- **Weight:** light

To use an influence on one article, fill a slot here (for all future
drafts) or point the request file at a gitignored excerpt under
`drafts/substack/<slug>/` and set borrow / refuse / weight in that
request's override section. Never commit someone else's prose to this
public repo.
