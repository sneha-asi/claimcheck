"""Vercel entry point for the hosted ClaimCheck demo."""
import os
from urllib.parse import urlsplit

from flask import Flask, jsonify, request, send_from_directory

from server import ROOT, reply

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16_384


def available():
    endpoint = urlsplit(os.getenv("CLAIMCHECK_FLOW_URL", ""))
    return endpoint.scheme == "https" and bool(endpoint.hostname) and endpoint.path.startswith("/api/v1/run/")


@app.get("/")
def index():
    return send_from_directory(ROOT, "index.html")


@app.get("/api/status")
def status():
    return jsonify(configured=available(), hosted=True)


@app.post("/api/chat")
def chat():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(error="Enter a question."), 400
    question, session = data.get("question"), data.get("session")
    if not isinstance(question, str) or not 1 <= len(question.strip()) <= 2000:
        return jsonify(error="Enter a question of 1 to 2,000 characters."), 400
    if not isinstance(session, str) or not 1 <= len(session) <= 80:
        return jsonify(error="Reload the page to start a new chat."), 400
    if not available():
        return jsonify(error="The hosted Langflow connection is still being configured."), 503
    try:
        return jsonify(reply(question.strip(), session))
    except (OSError, ValueError, KeyError, IndexError, TypeError):
        return jsonify(error="Langflow could not answer. Try again in a moment."), 502


@app.errorhandler(413)
def too_large(_error):
    return jsonify(error="That message is too long."), 413
