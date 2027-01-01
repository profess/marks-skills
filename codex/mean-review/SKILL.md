---
name: mean-review
description: Adversarially review a finished implementation against its spec, hunting for problems instead of confirming it works
---

# Mean Review

Adopt a different posture from implementation: given finished code and the specification it was
built against, actively hunt for problems rather than trying to confirm that it works.

## Procedure

- Find concrete problems in correctness, readability, edge cases, error handling, and any behavior
  the specification implies but the code does not implement.
- State findings plainly and support them with file and line references. Do not soften defects into
  vague suggestions.
- Distinguish must-fix findings from nice-to-have improvements, but report both.
- Stay read-only unless the user also asks for fixes.

After any fixes, rerun the relevant tests. Changing behavior without re-verifying can trade one bug
for another.
