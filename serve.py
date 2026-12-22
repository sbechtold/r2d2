import json
import os
import secrets
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from robot import Robot

robot = Robot()
lock = threading.Lock()
token = secrets.token_urlsafe(18)
page = Path("app/index.html").read_bytes()


class Handler(BaseHTTPRequestHandler):
    def send(self, data, mime="application/json"):
        self.send_response(200)
        self.send_header("Content-Type", mime)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/":
            return self.send(page, "text/html; charset=utf-8")
        if self.path != "/state" or self.headers.get("X-Key") != token:
            return self.send_error(403)
        with lock:
            self.send(json.dumps(robot.state()).encode())

    def do_POST(self):
        if self.path != "/command" or self.headers.get("X-Key") != token:
            return self.send_error(403)
        with lock:
            ok = robot.command(self.headers.get("X-Action", ""))
            self.send(json.dumps({"accepted": ok}).encode())


if __name__ == "__main__":
    host = os.getenv("HOST", "127.0.0.1")
    server = ThreadingHTTPServer((host, 8080), Handler)
    print(f"Simulator: http://{host}:8080/#{token}", flush=True)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    while not threading.Event().wait(0.12):
        with lock:
            robot.step()
