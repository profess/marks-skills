---
name: goldfish-test
description: Test a feature spec for zero-context comprehension in a genuinely fresh Codex session
---

# Goldfish Test

This test only works in a session with no memory of the discussion that produced the specification.
If the current session already has that context, say so and tell the user to start a fresh session
before invoking this skill. Do not imitate a zero-context review from a contaminated session.

## What to load

Load only:

- The specific specification file being tested
- The `AGENTS.md` hierarchy relevant to the feature, using the same scope as `design-discussion`

Do not load the conversation that produced the specification, raw source beyond what is necessary
to validate the standing hierarchy, or files outside the feature's scope. Zero-context means free
of the design discussion, not free of the codebase's standing documentation. A real implementer
would have that documentation too.

## The three checks

1. **Comprehension**: Explain the feature back. Determine whether the explanation matches the spec.
2. **Critic**: Identify holes, ambiguous cases, and unstated assumptions.
3. **Readiness**: Decide whether implementation could begin immediately and precisely without a
   follow-up question.

Stay read-only. Report every gap so the specification can be revised before implementation starts.
