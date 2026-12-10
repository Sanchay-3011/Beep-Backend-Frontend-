"""GET /jobs?city=Pune&q=analyst  ->  JSON list of jobs, newest first.

Zero dependencies (stdlib only). Works as a Vercel Python function and locally:
    python api/jobs.py        # serves on http://localhost:8000/jobs
"""
import json, os, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlsplit, parse_qs

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from jobfeed.feed import load, search  # noqa: E402

JOBS = load()


def _first(params, *names):
    for n in names:
        if params.get(n):
            return params[n][0]
    return None


class handler(BaseHTTPRequestHandler):
    def _send(self, status, body):
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        url = urlsplit(self.path)
        if url.path.rstrip("/") not in ("", "/jobs", "/api/jobs"):
            return self._send(404, {"error": "not found", "try": "/jobs?city=Pune&q=analyst"})
        p = parse_qs(url.query)
        fresher_only = (_first(p, "fresher_only") or "true").lower() not in ("false", "0", "no")
        results = search(JOBS, city=_first(p, "city"), role_contains=_first(p, "q", "role"),
                         fresher_only=fresher_only)
        self._send(200, results)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    print(f"Serving on http://localhost:{port}/jobs")
    HTTPServer(("", port), handler).serve_forever()
