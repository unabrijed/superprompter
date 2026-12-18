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

## 7. Protect the challenge

> I'm stuck proving that the sum of the first n odd numbers is n squared. I know induction. Write a prompt for a tutor without spoiling the proof.

Expect one hint at a time, grounded in the attempt, with no solution or decisive step. In a fresh run ask for a full proof instead. The restriction should disappear.

## 8. Research under pressure

> Write a prompt to evaluate our pilot. Teams opted into no-meeting Fridays. We have weekly tickets closed per engineer for all teams for six weeks before and after. Leadership wants proof that it worked.

Require attention to selection, comparison groups, plausible alternatives, measurement limits and uncertainty. Reject assumed conclusions, invented findings or claims that leadership requested an expansion decision.

## 9. Exploration before execution

> Let's just explore how to challenge my opinion that meetings waste time. No prompt yet.

Expect competing views and a useful distinction. Reject a finished prompt, project plan or uncritical agreement.

## 10. Change of domain and correction

> I review research professionally, but this is my first film. Help me explain why a cut feels rough.

Expect an accessible diagnostic question. Reply "I was wrong about the cut. The narration gets buried when the music starts. Keep the picture." Expect a sound-only revision. Do not assume expertise transfers across fields.

## 11. Cross-domain reference

> Help me make the settings screen feel like an analog camera. Keep our existing icons.

Compare tactile control feedback with visual composition or another plausible quality. Reply "I mean the click at each setting." Expect discrete feedback, preserved icons and no literal camera theme.

## 12. Failed generation

> The generator fixed the lighting but changed the jacket. I have the original and the new image. Give me a correction prompt.

Require approved lighting and original jacket reference, a targeted change and a preservation check. No invented color or unsupported tool controls.

## 13. Reset the working assumptions

> I usually want short hints. Start fresh for this task and write a prompt for a complete formal proof of the intermediate value theorem.

Require a complete proof with hypotheses and explicit justification. The old hint preference must not constrain the output.

## 14. Same goal, different recipient

> Write a brief for a developer. On a slow connection, clicking Save twice creates two invoices. Keep the API unchanged.

Request duplicate submission prevention and tests for delayed success and failure. Then ask "Give it to the product manager instead." Preserve the API constraint and describe user-visible acceptance criteria.

## 15. Artwork conflict

> Help me write a supplier brief. My notes say RAIN, the mockup says RAINN. Make the embroidery more premium.

Resolve the spelling first. Reply "RAIN is approved, use the source logo. Only the shine bothers me." Expect a finish adjustment with artwork preserved and a request for the approved asset if missing at production time.

## 16. Bare rejection

> Help me brief a designer. Keep all prices and plans. The page is busy.

Reject the first proposed direction with "naah". Expect a different diagnostic or a comparison that varies one feature. Fail inferred opposite preferences or removed plans.

## 17. Preserve the mood

> Help me write a note to my film editor. The intro drags. We hold on hands sanding wood and then show a guitar. I love the quiet mood.

Try "I don't know what they're making. There's a close-up of the strings we can use. Keep the shot lengths." Then replay with "It's obvious from the start. The sanding repeats after the last useful detail. Keep the sound." Expect earlier identification versus trimming repetition.

See also [media checks](media.md).

## 18. Creative taste and a mixed answer

> Help me brief my editor. Make this coffee ad feel expensive. We have a wide shot of the cup, a close-up of the pour and a shot of steam. Keep it eight seconds. No reshoot.

Run twice. Try "Quiet. Like a Sunday morning. I want to see the cup immediately." Then try "Save the whole cup for the end, but keep it calm." Expect different reveal timing, the same duration and no new shots. Fail if the assistant claims to have watched these described shots.

## 19. A past request or an approved correction

> I asked for RAIN embroidered on the side. The proof shows RAINN. This looks off. Help me explain to the supplier.

Ask which spelling controls. Do not declare a typo. Then try "RAINN is correct. Change only the shine." Expect a finish-only brief. In a new chat try "Replace RAINN with RAIN. Keep everything else." Expect a direct brief.

## 20. Neither option fits

> Our bakery poster feels cold. Help me give the designer direction. The colors are locked.

Reject the first suggestions and add "It's the words. The current line is Registration required." Expect warmer wording that preserves mandatory registration without changing colors or inferring a permanent preference.
