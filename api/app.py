from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os
from pathlib import Path
import sqlite3
import sys

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR))

from db.migrate import run_migrations  # noqa: E402

REQUIRED_VARS = ["APP_ENV", "APP_PORT", "DB_PATH", "API_SECRET_KEY"]


def load_config() -> dict:
    missing = [var for var in REQUIRED_VARS if not os.getenv(var, "").strip()]
    if missing:
        raise RuntimeError(f"Contrato de configuracion incumplido. Faltan: {missing}")
    return {
        "app_env": os.getenv("APP_ENV"),
        "app_port": int(os.getenv("APP_PORT")),
        "db_path": os.getenv("DB_PATH"),
        "api_secret_key": os.getenv("API_SECRET_KEY"),
        "feature_audit_log": os.getenv("FEATURE_AUDIT_LOG", "true").lower() == "true",
        "feature_banner_msg": os.getenv("FEATURE_BANNER_MSG", "Sistema operativo bajo control SCM"),
        "version": (ROOT_DIR / "VERSION").read_text(encoding="utf-8").strip(),
    }


def log_event(config: dict, level: str, event: str, **extra) -> None:
    payload = {
        "level": level,
        "env": config["app_env"],
        "version": config["version"],
        "event": event,
        **extra,
    }
    print(json.dumps(payload, ensure_ascii=False), flush=True)


class AppHandler(BaseHTTPRequestHandler):
    config: dict = {}

    def _send_json(self, status: int, data: dict) -> None:
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:  # noqa: N802
        if self.path == "/health":
            if self.config["feature_audit_log"]:
                log_event(self.config, "INFO", "health_check")
            self._send_json(
                200,
                {
                    "status": "ok",
                    "env": self.config["app_env"],
                    "version": self.config["version"],
                    "feature_audit_log": self.config["feature_audit_log"],
                },
            )
            return

        if self.path == "/api/info":
            self._send_json(
                200,
                {
                    "project": "SCM Ops Blueprint - Campus UNO",
                    "owner": "Yasmani Maqueda",
                    "version": self.config["version"],
                    "env": self.config["app_env"],
                },
            )
            return

        if self.path == "/version":
            self._send_json(
                200,
                {
                    "version": self.config["version"],
                    "env": self.config["app_env"],
                },
            )
            return

        if self.path == "/api/items":
            conn = sqlite3.connect(self.config["db_path"])
            try:
                rows = conn.execute(
                    "SELECT id, nombre, version_origen, estado FROM items"
                ).fetchall()
            finally:
                conn.close()
            items = [
                {
                    "id": r[0],
                    "nombre": r[1],
                    "version_origen": r[2],
                    "estado": r[3],
                }
                for r in rows
            ]
            self._send_json(200, {"version": self.config["version"], "items": items})
            return

        if self.path == "/" or self.path == "/index.html":
            html_file = ROOT_DIR / "web" / "index.html"
            content = html_file.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(content)))
            self.end_headers()
            self.wfile.write(content)
            return

        self._send_json(404, {"error": "not_found"})

    def log_message(self, format: str, *args) -> None:  # noqa: A002
        return


def main() -> None:
    cfg = load_config()
    run_migrations(cfg["db_path"])
    AppHandler.config = cfg
    server = HTTPServer(("0.0.0.0", cfg["app_port"]), AppHandler)
    log_event(cfg, "INFO", "server_started", port=cfg["app_port"])
    server.serve_forever()


if __name__ == "__main__":
    main()
