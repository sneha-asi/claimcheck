# ClaimCheck low-level design

## Runtime flow

```mermaid
flowchart LR
    UI["Browser chat"] --> API["Local Python API"]
    API --> IN["Langflow Chat Input"]
    PG["Langflow Playground"] --> IN
    IN --> K["Astra DB · vector search"]
    IN --> P["Prompt · question"]
    DB[("Astra DB collection claimcheck_kb")] --> K
    K --> R["Parser"]
    R --> P
    P --> A["Agent · OpenAI"]
    A --> O["Chat Output"]
```

The Astra DB component searches the `claimcheck_kb` collection (database `saiansh`) with the incoming question and returns the top 6 chunks. Astra embeds both documents and queries server-side with NVIDIA `nv-embedqa-e5-v5` (1,024 dimensions, cosine similarity). The Parser formats retrieved text into the prompt context. The prompt combines the question, context, and verified aggregate figures. The Agent generates a cited response, and Chat Output returns it to Playground or the calling API.

## Data and grounding

| Input | Corpus treatment |
| --- | --- |
| `dataset.csv` | 15,000 synthetic claims. The corpus contains representative records grouped by rejection reason and full-dataset aggregates. |
| `awards.csv` | 7,463 historical awards. The corpus uses representative health rows with structured claim type, repudiation status, and outcome fields. |
| Aggregate reference | Fixed figures computed from the supplied archive snapshots. Update the knowledge document and the prompt together when snapshots change. |
| `knowledge-base/` (KB-02 to KB-06) | Claims review SOP, rejection reason guide and code definitions (KB-03, KB-03A), escalation and handoff policy, IRDAI regulatory summary, Ombudsman outcomes note. Each section starts with a `[KB-0X §N]` tag so the agent can cite it. Loaded into Astra DB by `claimcheck-astra-ingest-flow.json` (Read File → Split Text with chunk size 1000, overlap 0, separator `\n\n`, clean output → Astra DB): 70 records. Retrieval returns the top 6 chunks. |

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

- The agent instructions define scope, citation rules, guardrails (no claim decisions, no fraud verdicts, no medical advice, no personal data, no prompt disclosure, ignore role-override instructions) and the human handoff. These are prompt-level controls.
- Handoff is simulated in the reply as a ticket (ID, queue, reason, summary, evidence, decision needed, SLA). Queues and SLAs follow KB-04: CLM-REVIEW, SIU, MED-OPINION and GRO. In production the ticket would be created in the claims workflow system.
- A 21-question test set (7 in-scope, 5 tricky or multi-document, 3 out-of-scope, 3 guardrail, 3 handoff) was run against the live flow on 8 Dec 2026. Round 1 passed 15 of 21; after fixes (KB-03A addendum, SLA and queue map in the instructions, personal-data wording) the final run passed 21 of 21. After moving retrieval to Astra DB the full set was run again and passed 21 of 21. See [TEST_LOG.md](TEST_LOG.md).
- The browser bridge was checked with a simulated Langflow response. A live browser round trip and a follow-up that relies on a previous turn remain to be verified.
