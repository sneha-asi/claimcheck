"""Offline dataset retrieval for the ClaimCheck fictional-insurer demo."""
import csv
import io
import re
import zipfile
from functools import lru_cache
from pathlib import Path

CLAIM_FIELDS = (
    "diagnosis_category", "ped_type", "ped_waiting_period_served",
    "specific_disease_waiting_period_served", "hospitalization_type",
    "claim_status", "rejection_reason", "claim_settlement_type",
)
AWARD_FIELDS = ("claim_type", "is_repudiation", "outcome")
ALIASES = {"ped": "pre existing disease", "overturned": "allowed",
           "denied": "rejected", "repudiated": "repudiation rejected",
           "periods": "period", "cases": "case", "awards": "award"}
STOP = set("a an and are can did for had in is of or show that the to was what where with me".split())


def tokens(text):
    words = re.findall(r"[a-z0-9]+", text.lower())
    return set(" ".join(ALIASES.get(word, word) for word in words).split()) - STOP


@lru_cache(maxsize=4)
def load(directory):
    records = []
    sources = (
        ("archive.zip", "dataset.csv", "Synthetic claims", CLAIM_FIELDS),
        ("archive (1).zip", "awards.csv", "Ombudsman awards", AWARD_FIELDS),
    )
    for archive, member, source, fields in sources:
        with zipfile.ZipFile(directory / archive) as bundle, bundle.open(member) as handle:
            rows = csv.DictReader(io.TextIOWrapper(handle, encoding="utf-8-sig"))
            for number, row in enumerate(rows, start=2):
                if member == "awards.csv" and row["claim_type"].lower() != "health":
                    continue
                values = "; ".join(f"{field}={row[field]}" for field in fields)
                record = f"[{source}, {member} line {number}] {values}"
                records.append((record, tokens(source + " " + values)))
    return records


def retrieve(question, directory=Path.home() / "Downloads", limit=5):
    query = tokens(question)
    ranked = []
    for record, terms in load(directory):
        shared = query & terms
        if shared:
            reason = re.search(r"rejection_reason=([^;]+)", record)
            reason_terms = tokens(reason.group(1)) if reason else set()
            ranked.append((len(shared) + len(query & reason_terms), record))
    ranked.sort(key=lambda item: item[0], reverse=True)
    return "\n".join(record for _, record in ranked[:limit])


def answer(question):
    if re.search(r"\b(percent(age)?|how many|all claims|approve|medical advice)\b", question, re.I):
        return "This demo searches individual examples. A reviewer handles claim decisions, and full-dataset counts require an aggregate query."
    context = retrieve(question)
    if not context:
        return "I could not find relevant examples. Try a rejection reason, diagnosis, or Ombudsman outcome."
    return "Retrieved examples from the project datasets. These describe historical or synthetic outcomes.\n\n" + context


if __name__ == "__main__":
    while True:
        try:
            question = input("ClaimCheck> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not question:
            break
        print(answer(question))
