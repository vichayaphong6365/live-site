#!/usr/bin/env python
"""
live-site — dev server + live rebuild, Python standard library only.

    python serve.py            # http://127.0.0.1:8080
    python serve.py 3000       # custom port

Serves public/ and regenerates it with build.py whenever a file under
content/ or assets/ changes (or build.py itself changes). The browser
polls /__mtime once a second and reloads when the build stamp moves.
"""

import os
import subprocess
import sys
import threading
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler

ROOT = os.path.dirname(os.path.abspath(__file__))
PUBLIC = os.path.join(ROOT, "public")
BUILD = os.path.join(ROOT, "build.py")
WATCH_DIRS = [os.path.join(ROOT, "content"), os.path.join(ROOT, "assets")]
WATCH_EXT = {".json", ".html", ".css", ".js", ".svg", ".md", ".png", ".jpg", ".webp"}

_lock = threading.Lock()
_stamp = 0.0
_port = 8080


def newest_mtime():
    newest = os.path.getmtime(BUILD) if os.path.exists(BUILD) else 0.0
    for base in WATCH_DIRS:
        for dirpath, dirnames, filenames in os.walk(base):
            dirnames[:] = [d for d in dirnames if not d.startswith(".")]
            for name in filenames:
                if os.path.splitext(name)[1].lower() not in WATCH_EXT:
                    continue
                try:
                    mtime = os.path.getmtime(os.path.join(dirpath, name))
                except OSError:
                    continue
                if mtime > newest:
                    newest = mtime
    return newest


def ensure_build(force=False):
    """Rebuild public/ when sources changed. Returns True if it rebuilt."""
    global _stamp
    with _lock:
        current = newest_mtime()
        marker = os.path.join(PUBLIC, ".build-mode")
        try:
            with open(marker, encoding="utf-8") as fh:
                mode = fh.read().strip()
        except OSError:
            mode = ""
        if not force and current <= _stamp and mode == "dev" and os.path.isdir(PUBLIC):
            return False
        env = dict(os.environ)
        env["LIVE_SITE_DEV"] = "1"
        env.setdefault("SITE_BASE_URL", "http://127.0.0.1:%d" % _port)
        result = subprocess.run(
            [sys.executable, BUILD],
            cwd=ROOT,
            capture_output=True,
            text=True,
            env=env,
        )
        if result.returncode != 0:
            sys.stderr.write(result.stdout)
            sys.stderr.write(result.stderr)
            sys.stderr.write("\n  build failed — serving the previous version\n\n")
            _stamp = current
            return False
        _stamp = current
        if result.stdout.strip():
            sys.stdout.write(result.stdout)
            sys.stdout.flush()
        return True


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=PUBLIC, **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store, must-revalidate")
        self.send_header("Pragma", "no-cache")
        super().end_headers()

    def do_GET(self):
        ensure_build()
        if self.path.split("?", 1)[0] == "/__mtime":
            body = ("%.3f" % _stamp).encode("ascii")
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        super().do_GET()

    def log_message(self, fmt, *args):
        sys.stderr.write("  %s\n" % (fmt % args))


def main():
    global _port
    port = 8080
    if len(sys.argv) > 1:
        try:
            port = int(sys.argv[1])
        except ValueError:
            print("usage: python serve.py [port]")
            return 1
    _port = port

    ensure_build(force=True)

    try:
        httpd = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    except OSError as exc:
        print("cannot start on port %d: %s" % (port, exc))
        print("try: python serve.py %d" % (port + 1))
        return 1

    print("")
    print("  live-site  ->  http://127.0.0.1:%d/" % port)
    print("  serving    ->  %s" % PUBLIC)
    print("  source     ->  %s" % os.path.join(ROOT, "content"))
    print("  auto-rebuild + live reload on. Ctrl+C to stop.")
    print("")

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n  stopped")
    finally:
        httpd.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
