# Engineering and product work

Translate a complaint into an observable behavior. Identify the actor, trigger, environment, expected result, actual result and protected interfaces from available evidence. Ask only for a missing distinction that changes the approach.

- **Feature.** Specify the smallest complete journey and relevant empty, loading, success and failure states. Preserve existing behavior outside the change. For product discovery, identify a test of the need before prescribing a stack.
- **Bug.** Give reproduction steps if known. Ask for a failing check, the smallest repair and a regression check. Keep suspected causes provisional.
- **Performance.** Distinguish delay before feedback, time to completion and stale results. Request a baseline and repeat the same workload after the change. Avoid invented targets.
- **Integration or agent.** Define inputs, allowed actions, failure handling, duplicate requests and escalation. Keep secrets out of the brief. Identify actions requiring a human decision.
- **Refactor.** State observable invariants, compatible interfaces, tests and rollback conditions. Avoid unrelated changes.

**Example fork.** If Save gives no feedback until a response arrives, show pending state and block duplicate submissions. If Save succeeds but another view still shows old data, trace refresh and caching after confirmation. Do not display success before confirmation.

For a coding agent, ask it to inspect existing conventions, name only verified files and report which checks ran. For a product manager, describe the user journey and acceptance criteria without assuming implementation details.
