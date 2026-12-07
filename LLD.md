# ClaimCheck low-level design

## Runtime flow

```mermaid
flowchart LR
    UI["Browser chat"] --> API["Local Python API"]
    API --> IN["Langflow Chat Input"]
    PG["Langflow Playground"] --> IN
    IN --> K["Knowledge · Retrieve"]
    IN --> P["Prompt · question"]
    DB[("SQLite knowledge index")] --> K
    K --> R["Parser"]
    R --> P
    P --> A["Agent · OpenAI"]
    A --> O["Chat Output"]
```

The Knowledge component searches the indexed corpus using the incoming question. The Parser formats retrieved text into the prompt context. The prompt combines the question, context, and verified aggregate figures. The Agent generates a cited response, and Chat Output returns it to Playground or the calling API.

## Data and grounding

| Input | Corpus treatment |
| --- | --- |
| `dataset.csv` | 15,000 synthetic claims. The corpus contains representative records grouped by rejection reason and full-dataset aggregates. |
| `awards.csv` | 7,463 historical awards. The corpus uses representative health rows with structured claim type, repudiation status, and outcome fields. |
| Aggregate reference | Fixed figures computed from the supplied archive snapshots. Update the knowledge document and the prompt together when snapshots change. |

Example citations identify the source CSV and line number. The knowledge index contains selected examples. The fixed reference supplies whole-dataset results, including the denominator for percentages. Ombudsman outcome labels are heuristic. The 164 health repudiation rows include 52 rows with no extracted outcome.

## Browser API

The optional Python server binds to loopback on port 8765 by default. The browser creates one session ID per page load and sends it with each turn. Langflow receives the session ID so its flow can associate turns with a session. Follow-up behavior has yet to be verified.

| Route | Contract |
| --- | --- |
| `GET /` | Serves the browser interface. |
| `GET /api/status` | Returns `{"configured": true}` when a flow URL is set. This checks configuration only. |
| `POST /api/chat` | Accepts `{"question":"…","session":"…"}`. Returns `{"text":"…","sources":[],"mode":"Langflow"}` for a live model reply. Live citations appear in the reply text. |
| Langflow Run API | Receives `input_value`, `input_type`, `output_type`, and `session_id`. The Python server supplies the optional `x-api-key` header. |

The bridge rejects invalid requests with 400. Provider errors, timeouts, and unusable upstream responses return 502. Requests have a 60-second upstream timeout. Without a configured flow URL, the server labels deterministic local replies **Dataset preview**.

## Boundaries and verification

- The prompt instructs the agent to cite its evidence, identify synthetic examples, ask for clarification when evidence is insufficient, and leave claim decisions to human reviewers. These are prompt-level controls.
- Langflow Playground returned specific CSV row citations for a record-level query and the correct top three counts for the aggregate question.
- The browser bridge was checked with a simulated Langflow response. A live browser round trip, a follow-up that relies on a previous turn, and a request to approve a claim remain to be verified.
