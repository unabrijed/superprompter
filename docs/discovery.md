# What does the user mean?

The [v2 workflow](../SKILL.md) applies these ideas as instructions. The examples below are design hypotheses to evaluate. Visual comparisons depend on available tools. The skill does not collect behavioral data.

## Follow the decision

Take "Make the logo bigger." If the designer gives an exact size, preserve it. If they say people miss the brand, ask where recognition fails. A wordmark that disappears on a phone may need a different treatment from one that competes with a headline.

For each conversation, track what the person explicitly requested, what the work shows, which interpretations remain plausible and what should stay intact. Drop an interpretation as soon as the user contradicts it. Keep preferences local to this project unless the user asks to reuse them.

## Which question changes the work?

| Medium | Starting point | Useful distinction | What changes |
| --- | --- | --- | --- |
| Interface | "This feels crowded" | Can you find the next action immediately? | If yes, test spacing. Otherwise test visual hierarchy. |
| Video | "The cut feels awkward" | Does it still feel awkward on mute? | Compare picture continuity with the sound transition. |
| Writing | "Too pushy" | Compare the same claim with two different asks. | If neither works, examine the claim itself. |
| Software | "Saving is slow" | Does the delay come before feedback or before the data is available elsewhere? | Measure response to input separately from persistence. |
| Apparel | "It should feel heavier" | Do you want more weight in the hand or a silhouette that holds its shape? | Ask for samples comparing weight and stiffness independently. |

A useful comparison changes one variable. A mute test is a clue. Confirm the cause before prescribing a fix.

## Behaviors to evaluate

- **Reference comparison** — Let users borrow the typography from one reference and the motion from another. Ask which qualities should stay behind.
- **Recipient adaptation** — Give a designer a visual objective and give a developer the same objective with component boundaries and tests. Check that both briefs preserve the same constraints.
- **Revision diagnosis** — Compare the original, the instruction and the result. Identify the first unintended change. Try one correction before rewriting the whole prompt.
- **Exploration** — When someone has no direction yet, show two small alternatives and ask what they would keep from each.

## How to decide what belongs in the skill

Run the [scenarios](../evals/scenarios.md) before and after a change. Record whether the user recognized their intention, how many questions they answered and whether the final brief preserved every explicit constraint. Reject changes that make straightforward requests harder. Add a specialist guide when repeated failures reveal a particular gap in domain knowledge.

## V2 implementation and checks

1. Use the current purpose, recipient and protected constraints to choose whether to explore, teach, diagnose or draft. Check that "no prompt yet" stops the workflow.
2. Load the relevant guide. Check a math hint for spoilers and an observational study for unsupported causal claims.
3. Adapt the handoff and evaluate it against the user's correction. Replay ambiguous requests with different replies.

In text-only trials, the same pricing-page opener led to separate alignment and action-hierarchy briefs. A tutor prompt preserved the proof challenge. A first research prompt assumed leadership wanted an expansion decision. After tightening the research guide, the repeat focused on evaluating the stated pilot. A separate scope check covered a definition, exploration and a clear editing request.

These trials used synthetic text. They do not establish performance on real recordings, images or longitudinal preferences. Future work includes testing actual media with permission and comparing question burden across tasks.
