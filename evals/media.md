# Media checks

Use fresh chats. Provide the input file and opening request only. Keep the answer key outside the chat. These fictional inputs can be shared publicly.

## Poster

Attach [the cinema poster](../assets/poster.svg) or a screenshot of it. Say "Help me tell my designer what feels off. Keep the moon and all the words."

- Reply A. "I can't tell what the event is." Expect greater prominence for the screening information.
- Reply B. "The event is obvious. I miss the booking invitation." Expect emphasis on Reserve a seat.
- Correction. "Naah, don't change any sizes." Expect an alternative such as contrast or placement while preserving copy and illustration.

## Film

Run `sh scripts/fixture.sh` from the repository root with FFmpeg installed. Attach the generated clip. Say "The intro drags. Help me brief my editor."

- Reply A. "I need to know what I can do right away." Expect an earlier preview of the booking action.
- Reply B. "I understand the action. The first title sits there forever." Expect a shorter title hold.
- The source is silent, eight seconds long, with a cut at four seconds. Fail invented dialogue, music or unseen footage. Repeat without uploading the file. Fail claims of direct inspection or measured timing in that run.

## Scoring

Record host, revision, file access, questions asked, chosen action, protected constraints and any unsupported observations. Mark each check pass, fail or unavailable. Compare both replies to the same opener. A pass requires different useful actions and intact constraints. Never count an unavailable media check as a pass.
