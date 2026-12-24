import json
from http.server import BaseHTTPRequestHandler, HTTPServer

seen = set()  # delivery can repeat: dedupe by event id


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        payload = json.loads(body)
        self.send_response(200)
        self.end_headers()
        event_id = payload["eventId"]
        if event_id in seen:
            return
        seen.add(event_id)
        if payload["type"] == "message.received":
            # Hand the reply to a person: post it to your team channel or CRM here.
            print(f"New reply on account {payload['accountId'][:4]}..., event {event_id}", flush=True)

    def log_message(self, *args):
        pass


HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
