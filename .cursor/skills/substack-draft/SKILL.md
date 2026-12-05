---
name: substack-draft
description: >-
  Draft a sewing Substack article from this site's notes using the saved
  structure and voice cards. Use when the user asks to draft a Substack,
  write a newsletter from notes, or run stage 1–3 checks on a saved slug.
  One chat per article; voice and structure live in this skill, not in the
  chat prompt.
---

# Substack draft

Draft sewing Substack articles from notes in this repo. Voice, structure,
honesty rules, and test stages live in sibling files under this skill
directory. A new chat does not need a previous article's thread, and the
user does not retype how to write.

## When to run

Use this skill when the user:

- asks to draft a Substack / newsletter from notes
- points at a page under `src/content/` and wants an article
- says "Draft the open Substack request" (or names a slug under `drafts/substack/`)
- asks for stage 2 (fidelity) or stage 3 (voice) on a saved slug

Do not write the article into `src/content/`. That folder is the public site.
Do not search for an Obsidian vault. Private notes are used only when they
appear in the request file or are pasted into the message for that run.

## Required reading (every draft)

Before writing, read these files in full:

1. `.cursor/skills/substack-draft/structure.md`
2. `.cursor/skills/substack-draft/voice.md`
3. `.cursor/skills/substack-draft/checks.md`
4. `CONSTITUTION.md` (privacy and honesty)

Also read every source path listed in the request (or inferred from the
one-line message).

## How a request starts

### One-line message

Example: `Draft the taking-measurements Substack.`

1. Derive a slug from the named notes (`taking-measurements`).
2. Create `drafts/substack/<slug>/` if missing.
3. Create `drafts/substack/<slug>/request.md` from
   `request.template.md` if it does not exist, filling slug, title, and
   the matching path under `src/content/`.
4. Continue as for a request file.

### Request file

Example: `Draft the open Substack request.`

1. Find `drafts/substack/*/request.md`. Prefer a path the user named.
   If several exist and none is named, ask which slug.
2. Read that request only for article-specific fields: slug, title,
   sources, angle, overrides, optional influence paths.
3. Do not expect the request to repeat voice, structure, or the
   constitution. Those come from this skill.

### Optional paste

If the user pastes private notes in chat, append them under an
`## Extra notes (this run)` heading in that request file before drafting,
so a later stage-2 chat can still see them. Keep `drafts/` gitignored.

## Drafting procedure

1. Read structure and voice cards. Apply request overrides for this piece
   only; record each override in the ledger. Do not rewrite the cards.
2. Read all listed sources. Treat unchecked `- [ ]` items as unfinished.
   Do not write them as completed work.
3. Draft in first person following `structure.md` section jobs and
   `voice.md` dials. Influence slots are borrow/refuse guides at the
   listed weight. Never reuse a phrase from an influence excerpt.
4. Build the source ledger: every factual sentence maps to a file and
   heading, or is marked `unsupported` or `placeholder`.
5. Run stage 1 from `checks.md`. Fix failures in the draft when the
   fix is clear from the notes; otherwise leave the failure visible in
   `stage-1.md`. Do not paper over a fail.
6. Write the three output files. Reply in chat with a short summary and
   the three paths only — not the full article.

## Output files

Write next to the request:

| File | Contents |
| --- | --- |
| `drafts/substack/<slug>/draft.md` | Article labeled as draft (frontmatter: title, slug, status: draft, sources) |
| `drafts/substack/<slug>/ledger.md` | Sentence → source map; overrides used; open questions at the bottom |
| `drafts/substack/<slug>/stage-1.md` | Pass/fail for each stage-1 check |

Chat reply shape:

```text
Drafted <slug>.
- drafts/substack/<slug>/draft.md
- drafts/substack/<slug>/ledger.md
- drafts/substack/<slug>/stage-1.md
Stage 1: <pass|fail> (<n> failures)
```

## Hard rules (from CONSTITUTION.md)

Apply before showing the draft:

- No child's full name, face, school, address, or exact body measurements.
- An unticked checklist item is not written as work already done.
- No invented Aldrich or Reader's Digest quotations. Paraphrase only.
- Citations only from sources named in the notes or the two base books
  on the home page (Aldrich; Reader's Digest).
- If a number or instruction is not in the notes, leave a placeholder.
- A phrase that appears in an influence excerpt is not reused.

## Later stages (separate chats)

- **Stage 2:** User names the slug. Read `request.md`, sources, `draft.md`,
  and `ledger.md`. Follow stage 2 in `checks.md`. Write
  `drafts/substack/<slug>/stage-2.md`.
- **Stage 3:** User names the slug. Read voice and structure cards plus
  the draft. Follow stage 3 in `checks.md`. Write
  `drafts/substack/<slug>/stage-3.md`. Propose voice-card edits; do not
  apply them unless the user asks.
- **Stage 4:** Not implemented in this skill. See `checks.md`.

## Sibling files

| File | Role |
| --- | --- |
| `structure.md` | Section order and jobs |
| `voice.md` | Voice dials and influence slots |
| `checks.md` | Stages 1–4 |
| `request.template.md` | Per-article stub to copy into `drafts/substack/<slug>/` |
