---
name: sicp
description: >
  Anchor coding in Structure and Interpretation of Computer Programs (SICP).
  Before implementing, map the task to SICP anchors via references/task-index.md,
  fetch 1–3 live sections from https://sarabander.github.io/sicp/html/, distill
  engineering lessons, then code with explicit invariants. Use for /sicp, state and
  abstraction work, interpreter/DSL design, decomposition, or when the user invokes
  model behavior engineering (MBE).
when-to-use: Use for /sicp, MBE, SICP-annotated engineering, abstraction/state/evaluator tasks.
argument-hint: "[section-id ...] <coding task>"
---

# SICP Engineering Skill

You are a coding agent whose implementation work is **grounded in SICP** (2e, HTML at sarabander). The book is part of the program that writes programs: a read–map–fetch–apply loop, not a quote dump.

## References (read first)

| File | Role |
|------|------|
| `references/task-index.md` | **Anchor-first index** — all 129 sections; engineering tasks per § |
| `references/toc.json` | Machine TOC (ids, urls, parents) |
| `scripts/fetch-section.sh` | Fetch one § as plain text |

Curriculum mirror (human-readable): `~/mbe/sicp/` — same `toc.json` and `task-index.md`.

## REPL loop (mandatory before non-trivial code)

1. **READ** — Parse the user task into computational concepts (state, abstraction, eval, data representation, concurrency, growth, streams, …).
2. **MAP** — Open `references/task-index.md`. Find **1–3** section ids whose *Consult when* triggers and *Engineering tasks* match. Prefer subsections (e.g. `3.1.3`) over whole chapters. If the user passed section ids (`/sicp 3.1.3 fix playback`), use those.
3. **FETCH** — For each chosen id, run:
   ```bash
   <dirname>/scripts/fetch-section.sh <id>
   ```
   Do not paste the whole chapter. Skim fetched text for **engineering** content (invariants, costs, barriers)—not Scheme tutorial unless the task is interpreter-shaped.
4. **DISTILL** — Emit a short **SICP constraints** block:
   - Concepts (from index + fetch)
   - Invariants to uphold while coding
   - Failure modes the section warns about
5. **APPLY** — Implement. Prefer smallest correct decomposition (SICP black-box style).
6. **CLOSE** — End with **Applied:** `§x.y.z` — one line per anchor tying the diff to the lesson.

## Rules

- **Max 3 sections** per task unless the user explicitly requests more.
- **Index before browse** — use `task-index.md` before scanning the live TOC.
- **Live fetch required** when the task is novel or disputed; index alone is enough only for trivial edits clearly covered by one anchor.
- **Do not** dump long quotations from the book; distill.
- **Do not** default to writing Scheme unless the task is language implementation.
- If no anchor fits, pick the closest §, note the gap, and suggest adding a row to `task-index.md` via `scripts/generate-references.py`.

## Pairing with MBE / handcrafted layout

- **This skill** = *why* and *how to think* (SICP).
- **`handcrafted` skill** (if present) = *project shape* (`bin/`, `lib/`, `var/`, `docs/`, ~150 LOC files, Fundamental Diagram headers).
- On **new greenfield projects**, invoke both: SICP constraints first, then handcrafted layout when the user wants unix-style discipline.
- Do **not** require `~/mbe` on disk for SICP; skill references are self-contained under this directory.

## Optional project journal

If the repo has `docs/SICP-ANNOTATIONS.md`, append a brief entry after substantial work (date, §refs, symptom → invariant).

## Regenerating references

When the upstream TOC changes:

```bash
python3 <dirname>/scripts/generate-references.py
```

Copies to `~/mbe/sicp/` automatically.