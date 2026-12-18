from http.server import BaseHTTPRequestHandler, HTTPServer
import os

VERSION = os.getenv("APP_VERSION", "v1.0.0")
request_count = 0

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        global request_count
        request_count += 1

        if self.path == "/health":
            body = f'{{"status":"ok","version":"{VERSION}"}}'
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
        elif self.path == "/metrics":
            body = f"# HELP http_requests_total Total requests\n# TYPE http_requests_total counter\nhttp_requests_total {request_count}\n"
            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
        else:
            body = f"""
            <html><body style="font-family:Arial;text-align:center;margin-top:80px">
            <h1>Student Task Manager</h1>
            <p>DevOps Phase-2 MVP Project</p>
            <button>Add Task</button>
            <p>App Version: {VERSION}</p>
            </body></html>
            """
            self.send_response(200)
            self.send_header("Content-Type", "text/html")

        self.end_headers()
        self.wfile.write(body.encode())

if __name__ == "__main__":
    port = int(os.getenv("PORT", "8000"))
    print(f"Running on port {port}")
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()
