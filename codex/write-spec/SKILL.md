---
name: write-spec
description: Turn an agreed design into a durable, precisely implementable specification, with one file per feature
---

# Write Spec

Write the agreed design precisely enough to pass a zero-context `goldfish-test`. This workflow
produces a specification, not implementation code.

## Where it lives

Use `docs/plans/<feature-slug>.md`, one file per feature with a kebab-case name such as
`add-search-filter.md`. Keep completed design documents as project history; never use a single
shared file that each new feature overwrites.

If the repository already has a clearly established specification directory, preserve that local
convention instead of creating a competing one.

## Structure

- **Problem**: What is being solved, in one or two sentences
- **Technical Plan**: The agreed approach
- **Alternatives**: What else was considered and why it was rejected
- **Detailed Implementation**: Exactly what changes and how

Add acceptance criteria, edge cases, migration or compatibility requirements, and test expectations
when they are necessary to make the design implementable; do not add empty boilerplate sections.

## The test to write against

Could a fresh session with zero memory of this conversation implement the feature correctly from
the document alone, using only the relevant `AGENTS.md` hierarchy for architecture context? If the
document relies on something known only from the conversation, write it down or remove the
dependency.

## Mechanics

Draft the content in conversation first so the user can verify the decisions. Persist it only when
the user has asked for the spec to be written and file writes are allowed by the active mode. If the
current mode is read-only, return the complete draft and explain that it has not been saved.
