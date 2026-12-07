# ClaimCheck

ClaimCheck is a Langflow chatbot for the claims operations team at **CareBridge General Insurance**, a fictional health insurer. It helps reviewers find comparable synthetic claims, explore historical Ombudsman outcomes, and explain the evidence in plain language. A human reviewer makes claim decisions.

## Run the live demo in Langflow

1. Install and open [Langflow Desktop](https://docs.langflow.org/getting-started-installation/). This project was built with version 1.13.1.
2. Clone or download this repository. In Langflow, use **Upload a flow** and select [claimcheck-flow.json](claimcheck-flow.json).
3. In **Model Providers**, configure OpenAI with your own key. Enable an available chat model and the **text-embedding-3-small** embedding model.
4. Open **Knowledge → Add Knowledge**. Name the knowledge base `ClaimCheck Dataset`, select **SQLite Local** and **text-embedding-3-small**, then upload [claimcheck-knowledge.md](claimcheck-knowledge.md). Finish the wizard and wait for indexing.
5. Open the imported flow. In **Knowledge → Retrieve**, select your newly indexed knowledge base. In **Agent**, choose the OpenAI chat model enabled in step 3.
6. Open **Playground** and ask **“Across all 15,000 synthetic claims, what were the top three rejection reasons and their counts?”** Expect 3,020 for the pre-existing disease waiting period, 1,712 for nondisclosure, and 1,020 for incomplete documentation.

For a record-level check, ask **“Show examples of synthetic claims rejected for a pre-existing disease waiting period and cite the CSV rows.”** Historical award labels are heuristic and should be interpreted as dataset outcomes.

For course submission, share this repo and these access instructions. A reviewer who runs their own copy needs their own model credentials and knowledge index.

## Optional browser interface

With Langflow running, open the imported flow’s **Share → API access** and copy its full Run API URL. Use that URL because imports can receive a new flow ID.

```bash
export CLAIMCHECK_FLOW_URL='http://127.0.0.1:7860/api/v1/run/YOUR_FLOW_ID'
# If your Langflow instance requires an API key, set LANGFLOW_API_KEY locally.
python3 server.py
```

Open **http://127.0.0.1:8765**. The server uses Python 3.9+ and the standard library. The live flow was tested in Desktop Playground. The browser-to-Langflow path still needs an end-to-end test. Running without a flow URL enables the optional dataset preview, which reads the original ZIPs from Downloads for record lookup.

## Repository guide

| File | Purpose |
| --- | --- |
| [claimcheck-flow.json](claimcheck-flow.json) | Langflow flow export |
| [claimcheck-knowledge.md](claimcheck-knowledge.md) | Prepared corpus with representative rows and verified aggregate figures |
| [index.html](index.html) and [server.py](server.py) | Browser chat and local API bridge |
| [claimcheck.py](claimcheck.py) | Offline dataset retrieval |
| [langflow_component.py](langflow_component.py) and [LANGFLOW.md](LANGFLOW.md) | Optional custom retrieval integration |
| [LLD.md](LLD.md) | Low-level design, API contract, and verification notes |

The original archives and credentials are kept outside the repository.
