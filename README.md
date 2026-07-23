# /sicp — a SICP-grounded coding skill for Claude Code

A [Claude Code skill](https://docs.anthropic.com/en/docs/claude-code) that anchors implementation work in *Structure and Interpretation of Computer Programs* (2nd edition). Before writing non-trivial code, the agent maps the task to relevant SICP sections, fetches them live, distills the engineering lessons (invariants, costs, abstraction barriers), and only then implements.

The book becomes part of the program that writes programs — a read–map–fetch–apply loop, not a quote dump.

## How it works

On each invocation the skill runs a mandatory loop:

1. **READ** — parse the task into computational concepts (state, abstraction, evaluation, data representation, concurrency, streams, …).
2. **MAP** — look up 1–3 section ids in [`references/task-index.md`](references/task-index.md), an anchor-first index of all 129 SICP sections tagged with *engineering tasks* and *consult-when* triggers.
3. **FETCH** — pull each section as plain text from the live [sarabander HTML edition](https://sarabander.github.io/sicp/html/) via [`scripts/fetch-section.sh`](scripts/fetch-section.sh).
4. **DISTILL** — emit a short *SICP constraints* block: concepts, invariants to uphold, failure modes the section warns about.
5. **APPLY** — implement, preferring the smallest correct decomposition.
6. **CLOSE** — end with `Applied: §x.y.z`, tying the diff back to the lesson.

You can also pin sections yourself: `/sicp 3.1.3 fix playback state bug`.

## Install

Copy (or clone) this repo into your Claude Code skills directory:

```bash
git clone https://github.com/cdiak/slash-sicp ~/.claude/skills/sicp
```

Then invoke it in any session with `/sicp <task>`, or let Claude trigger it automatically for state/abstraction work, interpreter and DSL design, or decomposition problems.

## Contents

| File | Role |
|------|------|
| `SKILL.md` | The skill definition and the READ→MAP→FETCH→DISTILL→APPLY→CLOSE loop |
| `references/task-index.md` | Anchor-first index: engineering tasks and triggers for every section |
| `references/toc.json` | Machine-readable TOC (ids, urls, parents) |
| `scripts/fetch-section.sh` | Fetch one section as plain text |
| `scripts/generate-references.py` | Regenerate the TOC and task index from the upstream edition |

## Regenerating references

If the upstream TOC changes:

```bash
python3 scripts/generate-references.py
```

## Notes

- The book text is **not** vendored here; sections are fetched at runtime from the [sarabander edition](https://github.com/sarabander/sicp) (CC BY-SA 4.0).
- Pairs well with a project-layout skill: SICP supplies the *why*, your layout conventions supply the *shape*.
