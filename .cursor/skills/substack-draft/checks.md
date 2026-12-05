# Checks

Staged tests for Substack drafts. A later chat can run a named stage on a
saved slug without redefining these rules. Read the saved files under
`drafts/substack/<slug>/` — do not depend on the drafting thread.

## Stage 1 — honesty (every draft)

The draft skill runs this itself and writes `stage-1.md`. Mechanical
checks only. Verdict per check: **pass** or **fail**. Overall **fail** if
any check fails. Fix clear failures in the draft before finishing; leave
ambiguous failures visible here. Do not paper over a fail.

| ID | Check |
| --- | --- |
| S1-privacy | No child's full name, face, school, address, or exact body measurements |
| S1-quotes | No invented Aldrich or Reader's Digest quotations; paraphrase only |
| S1-citations | Citations only from sources named in the notes or the two base books |
| S1-checkboxes | Unticked `- [ ]` items are not written as completed work |
| S1-structure | Structure sections present and in order (or request override recorded) |
| S1-ledger | Every factual sentence appears in the ledger (mapped, unsupported, or placeholder) |

`stage-1.md` format:

```markdown
# Stage 1 — <slug>

Overall: pass | fail

| ID | Result | Note |
| --- | --- | --- |
| S1-privacy | pass | |
| ... | ... | ... |

Failures to leave visible:
- (none, or list)
```

## Stage 2 — fidelity (later chat)

User names the slug. Read `request.md`, listed sources, `draft.md`, and
`ledger.md`. Write `stage-2.md`.

Procedure:

1. Sample at least five factual claims from the draft (or every claim if
   fewer than five).
2. For each, confirm it traces to a sentence in the pinned notes. Mark
   **supported**, **overstated**, or **missing-from-notes**.
3. List structure points the notes support that the draft dropped.
4. List open questions from the ledger that the draft treated as settled.
5. Overall: **pass** only if every sampled claim is **supported** and no
   settled-as-done open question remains.

Do not rewrite the article unless the user asks. Report first.

## Stage 3 — voice and structure (later chat)

User names the slug. Read `voice.md`, `structure.md`, `draft.md`, and any
influence excerpts listed in the request. Write `stage-3.md`.

Procedure:

1. Score structure jobs: each section present and doing its job (or
   override recorded).
2. Score voice dials: person, banned moves, length/rhythm.
3. Compare against influence **borrow/refuse** lines at their weights —
   never against the full excerpt as a style to imitate.
4. Flag any phrase that appears in an influence excerpt as **too close**.
5. Ask the user (or record if they already marked lines) which lines sound
   wrong; propose new bullet lines for `voice.md`. Do not edit `voice.md`
   unless the user asks.

Overall: **fail** if any banned move, any **too close** phrase, or a
missing required structure section without an override.

## Stage 4 — later (not in this skill)

Only if the same check keeps failing across articles: pin two or three
notes plus a frozen voice card and repeat the draft under controlled
inputs. That needs a separate eval project (for example Agent SDK
`defineEval`). This Cursor skill does not run those evals.
