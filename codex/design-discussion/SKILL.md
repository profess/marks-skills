---
name: design-discussion
description: Scope a new feature, load only the relevant context, and discuss its design in prose before any code is written
---

# Design Discussion

Design discussion only: do not implement the feature during this workflow. Stay read-only unless
the user separately asks to persist the agreed design with `write-spec`.

## 1. Scope the feature

Ask what the feature touches if it is not obvious. Identify which modules it most likely lives in
or affects; do not load the whole context hierarchy.

## 2. Load only the relevant context

Read that module's `AGENTS.md` plus its ancestors from the project root to the module. Do not read
sibling modules unless the feature genuinely spans them, and do not inspect raw source beyond what
is needed to verify that a summary remains accurate.

Codex discovers `AGENTS.md` files from the project root down to the session's working directory at
startup. A nested file is not automatically added merely because Codex later reads source beneath
it, so read the selected hierarchy files deliberately for this workflow.

## 3. First draft

Describe an approach in prose, not code. State what remains uncertain, not only what you would do.
Challenge assumptions and explain material tradeoffs plainly.

## 4. Hand off

Once the design is settled, capture it durably with `write-spec` before it lives only in the
conversation.
