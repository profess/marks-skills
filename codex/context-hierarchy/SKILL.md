---
name: context-hierarchy
description: Build or refresh a leaves-to-root hierarchy of nested AGENTS.md files so Codex gets concise, directory-scoped project context
---

# Context Hierarchy

Build a recursive, leaves-to-root summary as nested `AGENTS.md` files. Codex combines instruction
files from the project root down to the working directory when a session starts, with deeper files
taking precedence. Other workflows may also read the relevant chain deliberately when they need
context for a module outside the current working directory.

## Why AGENTS.md, not README.md

`README.md` is usually human-facing setup documentation. Use `AGENTS.md` for agent instructions and
architecture context so it does not compete with an existing README and participates in Codex's
documented instruction discovery.

## Scope

Cover the source tree, not the repository root's human-facing README or setup documentation. The
hierarchy's root is the top of the actual codebase, such as a package or service directory, and is
not necessarily the directory where Codex was launched.

## Procedure

1. Start at the deepest source directories. For each, draft an `AGENTS.md` containing:
   - **Purpose**: one or two sentences
   - **Contents**: one line per file explaining what it does
   - **How it fits in**: its role relative to the parent
   - **Gotchas**: incomplete work, TODOs, or invariants that must not be assumed away
2. Confirm each draft with the user before moving up. Make this a focused accuracy check.
3. One level up, draft that directory's `AGENTS.md` by reading the child files just written, not by
   re-reading all child source. Re-deriving from source at every level defeats the compression.
4. Repeat to the root of the source tree.

Do not overwrite existing instruction files blindly. Preserve still-valid behavioral rules and
merge the hierarchy content with them.

## Refreshing

Do not regenerate the whole tree. Update only directories that changed, and update ancestors only
when the change affects their summaries.

## Deliberate and automatic loads

Codex discovers the instruction chain from the project root to the session's working directory at
startup. It does not load a nested `AGENTS.md` merely because a source file in that directory was
opened later. When another skill scopes context explicitly, such as `design-discussion` or
`goldfish-test`, read the relevant hierarchy files directly.
