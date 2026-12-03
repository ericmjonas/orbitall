"""The live web page: a small server that follows a stream file.

The server keeps the stream's state up to date, draws the page's parts with
`page.parts`, and sends the ones that changed to every open browser as
server-sent events. The browser swaps them in; it has no logic of its own.

It uses only Python's standard library. It listens on this machine only
(127.0.0.1) and serves nothing but the report, so to watch a calculation on
another machine, forward the port with ssh:

    ssh -L 8000:127.0.0.1:8000 other-machine
"""

import json
import os
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from orbitall.delphi.log.reports import page, source, state


class Live:
    """A stream's state and drawn parts, kept current, with a version number
    that goes up each time a part changes."""

    def __init__(self, path):
        self.path = os.fspath(path)
        self.follower = source.Follower(self.path)
        self.session = state.Session()
        self.changed = threading.Condition()
        self.version = 0
        self.order = []
        self.html = {}
        self.changed_at = {}  # part id -> the version it last changed at
        self.refresh()

    def refresh(self):
        """Read what's new in the file. Returns whether the page changed."""
        events = self.follower.poll()
        with self.changed:
            if not events and self.version:
                return False
            self.session.apply_all(events)
            pieces = page.parts(self.session)
            order = [part_id for part_id, _ in pieces]
            different = [
                part_id for part_id, text in pieces if self.html.get(part_id) != text
            ]
            if not different and order == self.order and self.version:
                return False
            self.version += 1
            self.order = order
            for part_id, text in pieces:
                self.html[part_id] = text
            for part_id in different:
                self.changed_at[part_id] = self.version
            self.changed.notify_all()
            return True

    def update(self, since):
        """What a browser that has version `since` needs to be current."""
        with self.changed:
            return {
                "version": self.version,
                "title": page.title(self.session),
                "order": list(self.order),
                "html": {
                    part_id: self.html[part_id]
                    for part_id in self.order
                    if self.changed_at.get(part_id, 0) > since
                },
            }

    def wait(self, since, timeout):
        """Wait until the version is past `since`. Returns whether it is."""
        with self.changed:
            return self.changed.wait_for(lambda: self.version > since, timeout)

    def page(self):
        with self.changed:
            return page.page(
                self.session, source_name=os.path.basename(self.path), live=True
            )

    def state_json(self):
        with self.changed:
            return json.dumps(self.session.to_dict())


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, format, *arguments):
        pass  # the server writes nothing of its own

    def send(self, content_type, body):
        body = body.encode("utf-8") if isinstance(body, str) else body
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        live = self.server.live
        route = self.path.split("?")[0]
        if route == "/":
            self.send("text/html; charset=utf-8", live.page())
        elif route == "/state.json":
            self.send("application/json", live.state_json())
        elif route == "/stream.jsonl":
            try:
                with open(live.path, "rb") as file:
                    self.send("application/x-ndjson", file.read())
            except OSError:
                self.send_error(404, "the stream file doesn't exist yet")
        elif route == "/events":
            self.events()
        else:
            self.send_error(404)

    def events(self):
        """Send updates for as long as the browser stays connected."""
        live = self.server.live
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Connection", "close")
        self.end_headers()
        self.close_connection = True
        sent = 0
        try:
            while not self.server.stopping.is_set():
                if live.wait(sent, timeout=1.0):
                    update = live.update(sent)
                    sent = update["version"]
                    self.wfile.write(f"data: {json.dumps(update)}\n\n".encode())
                else:
                    self.wfile.write(b": still here\n\n")
                self.wfile.flush()
        except ConnectionError:  # the browser went away
            pass


class Server:
    """A running live page. `url` is where it is; `close()` stops it."""

    def __init__(self, path, host, port, interval):
        self.live = Live(path)
        self.http = ThreadingHTTPServer((host, port), Handler)
        self.http.daemon_threads = True
        self.http.live = self.live
        self.http.stopping = threading.Event()
        self.interval = interval
        self.url = f"http://{host}:{self.http.server_address[1]}/"
        self.threads = [
            threading.Thread(target=self.http.serve_forever, daemon=True),
            threading.Thread(target=self.follow, daemon=True),
        ]
        for thread in self.threads:
            thread.start()

    def follow(self):
        while not self.http.stopping.wait(self.interval):
            self.live.refresh()

    def close(self):
        self.http.stopping.set()
        self.http.shutdown()
        self.http.server_close()
        for thread in self.threads:
            thread.join(timeout=5)

    def wait(self):
        """Serve until interrupted (Ctrl-C)."""
        try:
            self.http.stopping.wait()
        except KeyboardInterrupt:
            pass
        finally:
            self.close()

    def __enter__(self):
        return self

    def __exit__(self, *exception):
        self.close()


def serve(path, *, host="127.0.0.1", port=0, interval=0.1):
    """Start the live page for a stream file, and return its `Server`.

    The file doesn't have to exist yet. Port 0 picks a free port; see the
    server's `url`. It runs in background threads until `close()`.
    """
    return Server(path, host, port, interval)
