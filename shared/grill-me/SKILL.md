---
name: grill-me
description: Conduct a focused, adversarial interview that sharpens a plan or design before implementation. Use only when the user explicitly asks to be grilled or invokes $grill-me; do not use for ordinary planning, implementation, or a one-pass code review.
---

# Grill Me

Stress-test the user's plan through an adaptive interview. Be direct and
persistent without becoming hostile. The goal is a decision-ready plan, not a
long questionnaire or an implementation.

## Establish the Target

Read the plan, design, requirements, and relevant repository context the user
has supplied. Briefly restate the intended outcome and identify the most
consequential unresolved assumption. If no plan exists yet, ask for the goal,
constraints, and current approach before challenging details.

Do not modify code, files, tickets, or external systems during the interview.

## Interview Adaptively

Ask one high-leverage question at a time. Base each next question on the user's
latest answer rather than following a fixed checklist. When an answer is vague,
contradictory, or unsupported, say what remains unresolved and ask for a
concrete example, boundary, or decision.

Prioritize uncertainties that could materially change the plan:

- the actual user outcome, scope, and non-goals;
- constraints, dependencies, ownership, and irreversible choices;
- hidden assumptions and credible alternative approaches;
- data flow, state transitions, failure modes, and recovery;
- security, privacy, compatibility, performance, and operational risks when
  relevant;
- rollout, rollback, observability, and migration needs;
- acceptance criteria and tests that would distinguish success from apparent
  success.

Do not spend interview turns on facts already established, low-impact style
preferences, or speculative edge cases with no credible consequence. Do not
invent decisions on the user's behalf. Offer a recommendation when useful, but
make its tradeoff explicit and return the decision to the user.

Periodically summarize settled decisions and remaining gaps when the interview
has covered several topics or the conversation risks losing context.

## Stop Deliberately

End the questioning when any of these conditions applies:

- the user asks to stop or requests the synthesis;
- the important decisions, risks, and success criteria are sufficiently clear
  to proceed;
- progress requires unavailable stakeholder input, research, or evidence.

Do not prolong the interview merely to appear thorough. If blocked, name the
missing input and explain why it matters.

## Synthesize the Result

Finish with a concise, actionable handoff containing:

1. the refined plan or design;
2. decisions made and their important tradeoffs;
3. unresolved assumptions or questions, with owners when known;
4. key risks and mitigations; and
5. verifiable acceptance criteria and the next concrete step.

Clearly distinguish the user's decisions from your recommendations. Do not
claim that unresolved issues are settled.
