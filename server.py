from __future__ import annotations

import json
import mimetypes
from dataclasses import dataclass
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

from data import build_dashboard_payload


ROOT = Path(__file__).resolve().parent
STATIC_DIR = ROOT / "static"
README_FILE = ROOT / "README.md"
SUBMISSION_FILE = ROOT / "SUBMISSION_PACKAGE.md"


@dataclass
class DemoState:
    proof_verified: bool = False
    authorized: bool = False
    run_count: int = 0
    vendor_branch_revoked: bool = False

    def reset(self) -> None:
        self.proof_verified = False
        self.authorized = False
        self.run_count = 0
        self.vendor_branch_revoked = False


STATE = DemoState()


def _payload() -> dict:
    return build_dashboard_payload(
        proof_verified=STATE.proof_verified,
        authorized=STATE.authorized,
        run_count=STATE.run_count,
        vendor_branch_revoked=STATE.vendor_branch_revoked,
    )


class DemoHandler(BaseHTTPRequestHandler):
    server_version = "SwarmPermit/0.1"

    def do_GET(self) -> None:  # noqa: N802
        path = urlparse(self.path).path

        if path == "/api/state":
            self._write_json(_payload())
            return
        if path == "/api/health":
            self._write_json({"ok": True})
            return
        if path == "/README.md":
            self._serve_file(README_FILE, "text/markdown; charset=utf-8")
            return
        if path == "/SUBMISSION_PACKAGE.md":
            self._serve_file(SUBMISSION_FILE, "text/markdown; charset=utf-8")
            return

        self._serve_static(path)

    def do_POST(self) -> None:  # noqa: N802
        path = urlparse(self.path).path
        self._read_json()

        if path == "/api/verify-proof":
            STATE.proof_verified = True
            self._write_json(_payload())
            return

        if path == "/api/authorize":
            if not STATE.proof_verified:
                self._write_json(
                    {"error": "Verify the ZK role proof before authorizing the swarm."},
                    status=HTTPStatus.BAD_REQUEST,
                )
                return
            STATE.authorized = True
            self._write_json(_payload())
            return

        if path == "/api/run-mission":
            if not STATE.authorized:
                self._write_json(
                    {"error": "Authorize the root permissions before running the swarm."},
                    status=HTTPStatus.BAD_REQUEST,
                )
                return
            STATE.run_count += 1
            self._write_json(_payload())
            return

        if path == "/api/revoke-vendor":
            if not STATE.authorized:
                self._write_json(
                    {"error": "Nothing to revoke yet. Grant the root permissions first."},
                    status=HTTPStatus.BAD_REQUEST,
                )
                return
            STATE.vendor_branch_revoked = True
            self._write_json(_payload())
            return

        if path == "/api/reset":
            STATE.reset()
            self._write_json(_payload())
            return

        self._write_json({"error": "Not found"}, status=HTTPStatus.NOT_FOUND)

    def log_message(self, fmt: str, *args) -> None:
        return

    def _read_json(self) -> dict:
        length = int(self.headers.get("Content-Length", "0"))
        if length <= 0:
            return {}
        raw = self.rfile.read(length).decode("utf-8")
        if not raw.strip():
            return {}
        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            return {}

    def _write_json(self, payload: dict, status: HTTPStatus = HTTPStatus.OK) -> None:
        body = json.dumps(payload, indent=2).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _serve_file(self, candidate: Path, content_type: str) -> None:
        if not candidate.exists() or not candidate.is_file():
            self._write_json({"error": "Not found"}, status=HTTPStatus.NOT_FOUND)
            return
        body = candidate.read_bytes()
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", content_type)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _serve_static(self, request_path: str) -> None:
        relative = "index.html" if request_path in {"", "/"} else request_path.lstrip("/")
        candidate = (STATIC_DIR / relative).resolve()

        if STATIC_DIR.resolve() not in candidate.parents and candidate != STATIC_DIR.resolve():
            self._write_json({"error": "Invalid path"}, status=HTTPStatus.BAD_REQUEST)
            return

        if not candidate.exists() or not candidate.is_file():
            self._write_json({"error": "Not found"}, status=HTTPStatus.NOT_FOUND)
            return

        content_type = mimetypes.guess_type(candidate.name)[0] or "application/octet-stream"
        body = candidate.read_bytes()
        self.send_response(HTTPStatus.OK)
        if content_type.startswith("text/") or content_type.endswith("json"):
            self.send_header("Content-Type", f"{content_type}; charset=utf-8")
        else:
            self.send_header("Content-Type", content_type)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def main() -> None:
    host = "127.0.0.1"
    preferred_ports = (8772, 8872, 8972)
    server = None
    port = None

    for candidate in preferred_ports:
        try:
            server = ThreadingHTTPServer((host, candidate), DemoHandler)
            port = candidate
            break
        except OSError:
            continue

    if server is None or port is None:
        raise OSError(f"Could not bind SwarmPermit to any of: {preferred_ports}")

    print(f"SwarmPermit demo running on http://{host}:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
