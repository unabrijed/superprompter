# Super Prompter in practice

These illustrative conversations show how one answer changes the instructions. To try them, give your assistant the opening line and wait for its question before revealing the next detail.

## UI design

**You** · The pricing page is too busy. We need to keep all three plans.

**Super Prompter** · When you try to pick a plan, do you lose your place comparing features, or can you compare them easily but struggle to find the next step?

### If you lose your place

**You** · I keep reading across the row and landing on the wrong feature.

**Brief for a designer**

> Keep all three plans, their prices and the existing copy. Give each feature one shared row across the plans. When text wraps in one column, expand the entire row so the next feature still lines up. Use subtle dividers between rows. Check the longest feature label first. A reader should be able to trace it across all three plans without drifting into the next row.

### If you can't find the next step

**You** · I know what I want. I just keep clicking Learn more instead of Select plan.

**Brief for a designer**

> Keep all three plans and the comparison layout. Make Select plan the most prominent action in each column and align it directly under the price. Keep Learn more available as a secondary text link. Ask a reader to choose the middle plan and observe which control they reach for first.

The first answer changes alignment. The second changes visual hierarchy. Dropping a plan would violate both briefs.

## Video editing

**You** · The cut from the cafe to the street feels rough.

**Super Prompter** · Watch it once on mute. Does the picture still jump, or does the cut only bother you when the sound is on?

**You** · Only with sound. The music cuts out. Keep the picture exactly as it is.

**Brief for an editor**

> Use an L-cut at the cafe exit. Carry the cafe music under the first street shot and fade it into the street ambience. Lower the music under dialogue so the first word is clear. Leave every picture cut in place. Listen with your eyes closed and check that the music trails away naturally.

If the picture still jumps on mute, ask what changes across the cut before recommending an audio fix.

## Software engineering

**You** · Saving an invoice feels slow. Write a prompt for a coding agent.

**Super Prompter** · After you click Save, are you waiting for any sign that the click worked, or does it say Saved while the old invoice is still showing?

**You** · Nothing happens for a while. People click twice. Leave the API alone.

**Prompt for a coding agent**

> Inspect the invoice form's submit handler. Give immediate pending feedback on a valid submission and prevent duplicate submissions while the request is in flight. Keep the API contract unchanged. Show success only after confirmation. On failure, preserve edits, explain the error and allow retry. Test rapid double clicks and keyboard submission with a delayed response. Verify that one request is sent and a failed attempt can be retried.

## Writing

**You** · This sounds pushy. "Send the revised estimate by Friday." Friday is firm.

**Super Prompter** · Which sounds more like you, "Could you send the revised estimate by Friday?" or "Please send the revised estimate by Friday"?

**You** · The first one. No need to explain why.

**Prompt for a writing assistant**

> Turn the instruction into a polite question. Keep the revised estimate and Friday deadline explicit. Use one sentence and leave out greetings, apologies and explanations. Don't add a reason for the deadline.

Both versions keep Friday firm. The choice isolates how directly to ask.

[Back to the quick start](../README.md#quick-start)
