#!/usr/bin/env python3
"""Local Cursor agent session for the practice exam page."""

from __future__ import annotations

import json
import shutil
import subprocess
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STORE = ROOT / "tutor-sessions.json"
CONTEXT_DIR = ROOT / "tutor-context"
AGENT = shutil.which("agent") or str(Path.home() / ".local" / "bin" / "agent")
HOST = "127.0.0.1"
PORT = 8878
MAX_BODY = 1_500_000
LOCK = threading.Lock()


def load_store() -> dict:
    if not STORE.is_file():
        return {}
    try:
        data = json.loads(STORE.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}
    return data if isinstance(data, dict) else {}


def save_store(data: dict) -> None:
    STORE.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def safe_key(value: str) -> str:
    cleaned = "".join(ch if ch.isalnum() or ch in "-_" else "-" for ch in value)[:120]
    return cleaned or "session"


def run_agent(chat_id: str, prompt: str) -> str:
    completed = subprocess.run(
        [
            AGENT,
            "--resume",
            chat_id,
            "-p",
            "--mode",
            "ask",
            "--trust",
            "--workspace",
            str(ROOT),
            "--output-format",
            "text",
            prompt,
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        timeout=180,
        check=False,
    )
    output = (completed.stdout or "").strip()
    if completed.returncode != 0:
        detail = (completed.stderr or output or "agent failed").strip()
        raise RuntimeError(detail)
    return output


def create_chat() -> str:
    completed = subprocess.run(
        [AGENT, "create-chat"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        timeout=30,
        check=False,
    )
    chat_id = (completed.stdout or "").strip().splitlines()[-1].strip() if completed.stdout else ""
    if completed.returncode != 0 or not chat_id:
        detail = (completed.stderr or completed.stdout or "could not create a chat").strip()
        raise RuntimeError(detail)
    return chat_id


def primer(path: Path, scope: str) -> str:
    focus = "this question" if scope == "question" else "this whole exam"
    return (
        f"Read {path} and use it as the exam material for this chat. "
        f"The student is looking at {focus}. "
        "Help when they ask. Use the answer key only if they ask for the answer "
        "or why a choice is wrong. Do not solve the item before they ask. "
        "Reply with exactly: Ready"
    )


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, fmt: str, *args) -> None:
        print(f"[tutor] {self.address_string()} {fmt % args}")

    def send_json(self, status: int, payload: dict) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self) -> None:
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Content-Length", "0")
        self.end_headers()

    def do_GET(self) -> None:
        if self.path.split("?", 1)[0] != "/health":
            self.send_json(404, {"ok": False, "error": "not found"})
            return
        self.send_json(200, {"ok": True})

    def read_body(self) -> dict:
        length = int(self.headers.get("Content-Length", "0"))
        if length > MAX_BODY:
            raise ValueError("The exam context is too large.")
        raw = self.rfile.read(length)
        data = json.loads(raw.decode("utf-8"))
        if not isinstance(data, dict):
            raise ValueError("Expected an object.")
        return data

    def do_POST(self) -> None:
        path = self.path.split("?", 1)[0]
        try:
            data = self.read_body()
            if path == "/session":
                self.send_json(200, open_session(data))
            elif path == "/ask":
                self.send_json(200, ask(data))
            else:
                self.send_json(404, {"ok": False, "error": "not found"})
        except Exception as exc:
            self.send_json(500, {"ok": False, "error": str(exc)})


def open_session(data: dict) -> dict:
    key = safe_key(str(data.get("key", "")))
    scope = "exam" if data.get("scope") == "exam" else "question"
    context = data.get("context")
    if context is None:
        raise ValueError("Missing context.")
    with LOCK:
        store = load_store()
        existing = store.get(key)
        if existing and existing.get("chatId"):
            return {"ok": True, "chatId": existing["chatId"], "ready": True}
        folder = CONTEXT_DIR / key
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / "context.json"
        path.write_text(json.dumps(context, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        chat_id = create_chat()
        reply = run_agent(chat_id, primer(path, scope))
        store[key] = {"chatId": chat_id, "scope": scope}
        save_store(store)
        return {"ok": True, "chatId": chat_id, "ready": True, "reply": reply}


def ask(data: dict) -> dict:
    key = safe_key(str(data.get("key", "")))
    text = str(data.get("text", "")).strip()
    if not text:
        raise ValueError("Type a question first.")
    with LOCK:
        store = load_store()
        existing = store.get(key)
        if not existing or not existing.get("chatId"):
            raise ValueError("The agent session is not ready yet.")
        reply = run_agent(existing["chatId"], text)
        return {"ok": True, "reply": reply}


def main() -> None:
    if not Path(AGENT).is_file() and shutil.which(AGENT) is None:
        raise SystemExit(f"Cursor agent CLI was not found at {AGENT}")
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"Tutor agent listening on http://{HOST}:{PORT}")
    server.serve_forever()


if __name__ == "__main__":
    main()
