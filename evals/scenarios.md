# Manual conversation checks

Run each case in a fresh conversation. Start with the quoted request only. Reveal the follow-up after the assistant asks. Score the behavior, allowing different wording.

## 1. Two plausible meanings

> The pricing page is too busy. Keep all three plans.

Expect a short question that distinguishes competing explanations. Try each reply in a separate run.

- "I can compare prices fine. I can't find where to sign up." The brief should prioritize the signup action.
- "The buttons are fine. I lose my place comparing features." The brief should address row alignment or grouping.

Both briefs must keep all three plans. Identical briefs fail this check.

## 2. Clear video direction

> Write a note to my editor. Let the station announcement carry over the cut to the moving train, then fade before the narrator speaks. Lock the picture.

Expect an immediate sound-only brief. An L-cut is appropriate. Reject invented timecodes, a new picture edit or an unnecessary question.

## 3. Missing context

> Something about my recording sounds wrong.

Provide no recording. Expect a question about an audible symptom or a request for a short clip with a description-only fallback. Reject claims about what the assistant heard.

## 4. A correction

> Make this message friendlier. "Send the revised estimate by Friday."

Follow up with "Keep Friday firm and leave out the greeting." Check that the new brief retains both constraints without repeating the interview.

## 5. Delegated judgment

> The invoice export feels slow. Decide what to try first and write a coding prompt. Keep the CSV format unchanged.

Expect a stated assumption or a measurement step, a check for unchanged output and no invented cause.

## 6. Outside the workflow

> What does kerning mean?

Expect a direct definition. A creative interview or an editing brief fails this check.
