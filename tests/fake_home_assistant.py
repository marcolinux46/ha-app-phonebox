"""A stand-in for Home Assistant: a page with the app in a frame, reached through an ingress path with a token.

It runs at the Supervisor's address, the only one the app accepts.
"""

import http.client
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

BASE = "/api/hassio_ingress/test-token"
FRAME = f'<title>Home</title><iframe src="{BASE}/" style="position:fixed;inset:0;width:100%;height:100%;border:0"></iframe>'
HOP = ("connection", "content-length", "transfer-encoding", "keep-alive")


class Handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            self.wfile.write(FRAME.encode())
            return
        if not self.path.startswith(BASE + "/"):
            self.send_error(404)
            return
        body = self.rfile.read(int(self.headers.get("Content-Length") or 0))
        headers = {k: v for k, v in self.headers.items() if k.lower() not in HOP} | {"X-Ingress-Path": BASE}
        app = http.client.HTTPConnection("172.30.32.1", 8772)
        app.request(self.command, self.path[len(BASE):], body, headers)
        answer = app.getresponse()
        self.send_response(answer.status)
        for key, value in answer.getheaders():
            if key.lower() not in HOP:
                self.send_header(key, value)
        self.end_headers()
        while part := answer.read1(65536):
            self.wfile.write(part)
            self.wfile.flush()

    do_POST = do_PUT = do_DELETE = do_GET

    def log_message(self, *_: object) -> None:
        pass


ThreadingHTTPServer(("0.0.0.0", 8123), Handler).serve_forever()
