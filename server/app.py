from __future__ import annotations

import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from flask import Flask, jsonify, make_response, request, send_from_directory

BASE_DIR = Path(__file__).resolve().parents[1]
CLIENT_DIR = BASE_DIR / "client"
LOG_DIR = BASE_DIR / "logs"
LOG_FILE = LOG_DIR / "visits.jsonl"

# If set to "1", the server allows all client-side probes on the consented page.
CONSENT_ALL = os.getenv("CONSENT_ALL", "0") == "1"
# If set to "1", trust proxy headers for client IP resolution.
TRUST_PROXY = os.getenv("TRUST_PROXY", "1") == "1"

app = Flask(__name__)


def _venv_active() -> bool:
    return os.environ.get("VIRTUAL_ENV") is not None


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _client_ip() -> str:
    if TRUST_PROXY:
        forwarded_for = request.headers.get("X-Forwarded-For", "")
        if forwarded_for:
            # Use the left-most IP per RFC 7239 style usage.
            return forwarded_for.split(",")[0].strip()
        real_ip = request.headers.get("X-Real-IP", "")
        if real_ip:
            return real_ip.strip()
    return request.remote_addr or ""


def _base_request_log() -> dict[str, Any]:
    return {
        "timestamp": _utc_now(),
        "path": request.path,
        "method": request.method,
        "ip": _client_ip(),
        "user_agent": request.headers.get("User-Agent", ""),
        "accept_language": request.headers.get("Accept-Language", ""),
        "referrer": request.headers.get("Referer", ""),
        "sec_fetch_site": request.headers.get("Sec-Fetch-Site", ""),
        "sec_fetch_mode": request.headers.get("Sec-Fetch-Mode", ""),
        "sec_fetch_user": request.headers.get("Sec-Fetch-User", ""),
        "sec_fetch_dest": request.headers.get("Sec-Fetch-Dest", ""),
        "cookies": request.cookies,
    }


def _write_log(entry: dict[str, Any]) -> None:
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    with LOG_FILE.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(entry, ensure_ascii=True) + "\n")


@app.after_request
def add_headers(response):
    # Keep responses from being cached while experimenting.
    response.headers["Cache-Control"] = "no-store"
    return response


@app.route("/")
def consented_page():
    entry = _base_request_log()
    entry["consent"] = True
    entry["event"] = "page_view"
    _write_log(entry)
    return send_from_directory(CLIENT_DIR, "consented.html")


@app.route("/consent/accept", methods=["POST"])
def accept_consent():
    response = make_response(jsonify({"ok": True}))
    response.set_cookie("consent", "1", httponly=True, samesite="Lax")
    return response


@app.route("/log", methods=["POST"])
def client_log():
    payload = request.get_json(silent=True) or {}
    consent_cookie = request.cookies.get("consent") == "1"

    entry = _base_request_log()
    entry["event"] = "client_probe"
    entry["consent"] = bool(consent_cookie)
    entry["consent_all"] = CONSENT_ALL

    # Only accept detailed probes when consent is explicit.
    if consent_cookie:
        entry["probe"] = payload
    else:
        entry["probe"] = {"note": "no consent"}

    _write_log(entry)
    return jsonify({"ok": True})


def _read_most_recent(path_filter: str | None, event_filter: str | None) -> dict[str, Any] | None:
    if not LOG_FILE.exists():
        return None
    try:
        lines = LOG_FILE.read_text(encoding="utf-8").splitlines()
    except OSError:
        return None
    for line in reversed(lines):
        try:
            entry = json.loads(line)
        except json.JSONDecodeError:
            continue
        if path_filter and entry.get("path") != path_filter:
            continue
        if event_filter and entry.get("event") != event_filter:
            continue
        return entry
    return None


@app.route("/recent")
def recent_log():
    path_filter = request.args.get("path")
    event_filter = request.args.get("event")
    entry = _read_most_recent(path_filter, event_filter)
    if entry is None:
        return jsonify({"ok": False, "message": "no log entries yet"}), 404
    return jsonify({"ok": True, "entry": entry})


@app.route("/favicon.ico")
def favicon():
    return "", 204


@app.route("/debug")
def debug_headers():
    headers = {key: value for key, value in request.headers.items()}
    payload = {
        "ip": _client_ip(),
        "path": request.path,
        "method": request.method,
        "headers": headers,
        "cookies": request.cookies,
    }
    return jsonify(payload)


if __name__ == "__main__":
    if not _venv_active():
        print("Error: .venv is not active. Run: source .venv/bin/activate")
        sys.exit(1)
    app.run(host="0.0.0.0", port=8000, debug=True)
