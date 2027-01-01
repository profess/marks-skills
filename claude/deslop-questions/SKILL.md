---
name: deslop-questions
description: Review PrairieLearn (or other) quiz and exam questions for AI-sounding wording and for answer giveaways, then report findings for the instructor to approve before anything is edited. Use this whenever the user asks to "deslop", de-AI, clean up, tighten, or review the wording of quiz/exam/homework questions, asks whether a question "gives the answer away", "is too easy", or "leaks", or wants a second pair of eyes on questions that were drafted by an AI, even if they don't say "deslop".
---

# Deslop and leak-check exam questions

Questions drafted by an AI tend to fail in two predictable ways:

1. **Slop**: they say more than a student needs: hand-holding, restated tasks, re-explaining lecture material, tutorial-style answer panels.
2. **Giveaways**: they quietly leak answers. The correct option is the longest one, an example is a valid answer, or a later part names the bug an earlier part asks students to find.

This skill runs a read-only review by a fresh subagent, which hasn't seen how the question was built and so reads it like a student would. You then check each finding yourself before reporting, because the reviewer's suggested fixes are sometimes wrong.

## Workflow

### 1. Scope
Work out which questions to review: a folder such as `questions/<user>/RQ5/`, one question, or "the ones we just built". For PrairieLearn, the student-facing text is in `question.html` **and** in the strings in `server.py` (variant text, explanations, grader feedback). Review both, but not the Python logic itself.

Collect context the reviewer needs: the course and unit, what students have already seen (lecture notes, earlier quizzes), and anything the user has already said they don't want tested. That last item matters. If the user called something pedantic, say so, so the reviewer doesn't suggest it again.

### 2. Spawn a read-only reviewer
Use the Agent tool with the `Explore` agent type (read-only), and tell it explicitly not to edit files. Give it the paths and the context from step 1, and ask for two separate categories.

**Category A: slop and excess wording.** Flag:
- hand-holding and reminders of what the question already says;
- restating the task;
- explaining UI mechanics ("drag the blocks…") or terms students already know;
- code, helpers or comments students don't need to answer;
- wordy or repetitive answer panels, such as a bullet for every distractor or the same point made twice;
- AI tics: "only", "exactly", "note that", "directly", "simply", stacked "so…, and…, so" clauses, colon-heavy sentences, unneeded bold or italics, morals at the end ("Recursion is only a problem when…");
- anything that doesn't read like a TA-written exam question.

**Category B: giveaways and accuracy.** Check:
- **Option shape:** is the correct choice the longest, most specific, or most parallel to the stem? Is it the only one with examples or an explanation tacked on? Are the distractors plausible to a student who doesn't know the answer?
- **Cross-part leaks:** does an example, placeholder, label, code comment, or another part of the same question reveal an answer? In particular, does a later part's correct option name the thing an earlier part asks students to find?
- **Correctness:** is any distractor accidentally correct, or any "correct" answer wrong? Have the reviewer reason it through, or simulate it.
- **Spec ambiguity:** does the spec pin down exactly one correct answer for every allowed input? For example, does "first match wins" combined with a table order contradict the intended answer?
- **Grader feedback:** does it reveal more than the score, for example hinting which bug is still missing, or showing the correct output for free?

For each finding, ask for the file and line, the exact quoted text, the problem in a short phrase, and a concrete rewrite (or "delete"). Findings should be grouped by question and ordered by severity, with an explicit list of what's fine and should stay.

### 3. Verify before relaying
Don't pass the report through unchanged. For each finding, especially suggested fixes, check it against the files. Problems we've hit before:

- **A suggested distractor that actually fixes the bug.** Example: "move the int check above the ID check" also moved it above `-`. If the question has a grader or reference implementation, test candidate options with it, for example by running a Python copy of the lexer on random inputs.
- **"Put it in a separate question" as a leak fix.** In a PrairieLearn **Exam**, students can open any question in any order, so a separate question doesn't hide anything. Only a lockpoint zone does, and that changes the exam flow for everyone. Real fixes are:
  - drop the leaking part;
  - reweight to accept the leak;
  - replace the leaking part with something that names nothing, like a trace of the student's own input.
- **Cutting text the grader depends on.** Format rules for exact-match inputs ("oldest first, keep shadowed bindings"), instructions an order-blocks grader requires ("each case's lines stay together"), and allowed-character limits a server enforces must stay. Shorten them, don't delete them.
- **Cutting the rule that makes the answer unique.** A tie-breaking sentence (for example "each token is as long as possible; `if` is a keyword") can look like slop but be what makes the grading fair.
- **Reintroducing pedantry the user already rejected.**

### 4. Report to the user
Use this shape, keeping it tight:

1. **Real problems first.** Leaks and correctness bugs, each with one or two concrete fixes and your recommendation.
2. **Smaller fixes you agree with.** Grouped by question, one line each.
3. **Where the reviewer is wrong.** Name the finding and why, for example: "its suggested distractor fixes the bug".
4. **A question.** Which fixes to apply, and when a leak has several fixes, which one.

Don't edit anything in this step. The instructor decides what changes. Questions are the instructor's voice, and some "slop" is deliberate.

### 5. Apply what the user approves
Make exactly the approved edits, then re-check:
- HTML tags are balanced (an `html.parser` stack check is enough).
- `python -m py_compile` passes on any `server.py` you touched, and any grader tests from earlier still pass. Remove `__pycache__` folders afterwards.
- A grader that does exact matching still matches the instructions you shortened.
- An edit didn't make two options differ in length again, or bring back an example that's also an answer.

Summarize what changed per question in a line or two, and note anything you left alone.

## Calibration

- **Bare minimum, not minimal.** Keep everything a student needs to answer unambiguously: the grammar, the rules, the code being asked about, and input format constraints. Cut everything that only explains, reassures, or restates.
- **Answer panels are for after the exam.** One or two lines per part, stating the reason. No bullet for every distractor unless the distractor is a common misconception worth naming.
- **Multiple-choice options should look alike.** Similar length, similar specificity, same grammatical form. If the correct one needs to be longer, shorten it, or lengthen the distractors with plausible wrong detail.
- **A part that asks students to *find* something must not share a page with a part that *names* it.**
