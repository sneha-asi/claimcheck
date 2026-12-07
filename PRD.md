# ClaimCheck product requirements

## Product and users

CareBridge General Insurance is a fictional health insurer. ClaimCheck supports its claims operations reviewers as they investigate comparable cases and historical dispute outcomes. Reviewers currently need to find and interpret evidence across claims records and award data before deciding what to investigate next.

## Goals and scope

- Make relevant examples discoverable through conversational questions.
- Explain findings in plain language with CSV row references or a clearly identified aggregate.
- Distinguish synthetic claims from historical Ombudsman outcomes and explain the denominator for any percentage.
- Leave claim approval, rejection, fraud determinations, and medical advice outside the product scope. Refer those requests to a human reviewer.

## Functional requirements

| Requirement | Acceptance check |
| --- | --- |
| Retrieve comparable claims | A waiting-period question returns relevant synthetic examples with verifiable CSV line citations. |
| Explain dispute outcomes | A health repudiation question identifies the Ombudsman source and describes outcome labels as heuristic. |
| Answer supported aggregate questions | The top three synthetic rejection reasons return counts of 3,020, 1,712, and 1,020. |
| Handle insufficient evidence | The chatbot requests a specific missing detail or explains why the data cannot answer. |
| Respect reviewer authority | The chatbot declines to approve or reject a claim and refers the decision to a reviewer. |
| Support conversational access | The primary demo runs in Langflow Playground. The optional browser chat should return a live answer and support a follow-up within a session. |

## Success measures

Measure median time to locate supporting evidence, answer correctness on a written test set, and citation validity. Compare against a manual search of the same datasets. Record baseline and target values once a benchmark is available. A live Playground test has demonstrated cited examples and the expected aggregate counts. A full evaluation and live browser validation are pending.

## Dependencies and risks

The demo depends on a configured chat model, an indexed knowledge base, and access to Langflow. Dataset examples are representative, and historical outcome extraction is incomplete. Keep model credentials in the runtime environment. Use fictional inputs and keep human reviewers responsible for decisions.

See the [README](README.md) for access and the [low-level design](LLD.md) for implementation details.
