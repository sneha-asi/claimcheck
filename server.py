"""ClaimCheck browser interface and server-side Langflow connection."""
import json
import os
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.request import Request, urlopen

from claimcheck import retrieve

ROOT = Path(__file__).parent
AGGREGATES = """Synthetic claims: 15,000 rows, 7,595 marked rejected (50.6%).
Leading reasons among rejected rows: PED waiting period 3,020 (39.8%), nondisclosure
1,712 (22.5%), incomplete documentation 1,020 (13.4%).
Ombudsman health repudiation subset: 164 awards, 74 allowed, 4 partly allowed,
34 dismissed, 52 outcome not extracted. Outcome labels are heuristic.
Denominators: 78 of 112 awards with an extracted outcome, or 78 of all 164."""
FLOW = os.getenv("CLAIMCHECK_FLOW_URL")


def reply(question, session):
    if not FLOW:
        sources = []
        if re.search(r"most common|how many|percent|top reasons", question, re.I):
            text = (AGGREGATES.split("Ombudsman", 1)[0].strip()
                    if not re.search(r"ombudsman|award|dispute", question, re.I)
                    else AGGREGATES[AGGREGATES.index("Ombudsman"):])
            sources = ["dataset.csv — full dataset" if text.startswith("Synthetic")
                       else "awards.csv — health repudiation subset"]
        else:
            sources = retrieve(question).splitlines()
            reasons = [record.split("rejection_reason=", 1)[1].split(";", 1)[0]
                       for record in sources if "rejection_reason=" in record]
            if reasons and len(set(reasons)) == 1 and reasons[0] != "N/A":
                reason = reasons[0].replace("PED", "pre-existing disease").replace("_", " ").lower()
                text = (f"The {len(reasons)} closest synthetic claims were all recorded as rejected "
                        f"for the same reason: {reason}. You can open the matching records below.")
            elif sources and all("Ombudsman" in record and "outcome=allowed" in record for record in sources):
                text = (f"I found {len(sources)} similar health insurance disputes with an outcome "
                        "label of allowed. The dataset derives those labels from the award text.")
            elif sources:
                text = f"I found {len(sources)} records with matching terms. Open the evidence below to compare their outcomes."
            else:
                text = "I couldn’t find a matching record. Try naming a diagnosis, rejection reason, or award outcome."
        return {"text": text, "sources": sources, "mode": "Dataset preview"}
    payload = json.dumps({"input_value": question, "input_type": "chat",
                          "output_type": "chat", "session_id": session}).encode()
    headers = {"Content-Type": "application/json"}
    if key := os.getenv("LANGFLOW_API_KEY"):
        headers["x-api-key"] = key
    with urlopen(Request(FLOW, data=payload, headers=headers), timeout=60) as response:
        result = json.load(response)
    message = result["outputs"][0]["outputs"][0]["results"]["message"]
    text = message.get("text") or message.get("data", {}).get("text")
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Langflow returned an empty chat message.")
    return {"text": text, "sources": [], "mode": "Langflow"}


class Handler(BaseHTTPRequestHandler):
    def send(self, status, media, content):
        self.send_response(status)
        self.send_header("Content-Type", media)
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def do_GET(self):
        if self.path == "/":
            self.send(200, "text/html; charset=utf-8", (ROOT / "index.html").read_bytes())
        elif self.path == "/api/status":
            self.send(200, "application/json", json.dumps({"configured": bool(FLOW)}).encode())
        else:
            self.send(404, "text/plain", b"Not found")

    def do_POST(self):
        if self.path != "/api/chat":
            self.send(404, "text/plain", b"Not found")
            return
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 16384:
                raise ValueError
            data = json.loads(self.rfile.read(size))
            question, session = data["question"].strip(), data["session"]
            if not question or len(question) > 2000 or not isinstance(session, str) or len(session) > 80:
                raise ValueError
        except (KeyError, ValueError, AttributeError, TypeError):
            self.send(400, "application/json", b'{"error":"Enter a question of 1 to 2,000 characters."}')
            return
        try:
            result = reply(question, session)
        except (OSError, ValueError, KeyError, IndexError, TypeError):
            self.send(502, "application/json", b'{"error":"The chat engine could not answer. Check the Langflow endpoint and retry."}')
            return
        self.send(200, "application/json", json.dumps(result).encode())


if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", int(os.getenv("CLAIMCHECK_PORT", "8765"))), Handler).serve_forever()
