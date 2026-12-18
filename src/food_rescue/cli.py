"""CLI + local HTTP server for ARA 1938 (127.0.0.1 only, stdlib)."""
import json
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

from .core import NAME_EN, PORT, demo_leftovers, plan, show, summary_json
from .grafico import chart_svg
from .web import PAGE


def make_handler():
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def _send(self, code, ctype, body):
            data = body.encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            if self.path == "/api/health":
                self._send(200, "application/json",
                           json.dumps({"ok": True, "agente": "ara1938", "porta": PORT}))
            elif self.path == "/api/demo":
                self._send(200, "application/json",
                           json.dumps(summary_json(plan(demo_leftovers()))))
            elif self.path in ("/", "/index.html"):
                self._send(200, "text/html; charset=utf-8", PAGE)
            else:
                self._send(404, "application/json", json.dumps({"error": "not found"}))

        def do_POST(self):
            if self.path != "/api/rescue":
                self._send(404, "application/json", json.dumps({"error": "not found"}))
                return
            try:
                length = min(int(self.headers.get("Content-Length", 0)), 1_000_000)
                data = json.loads(self.rfile.read(length) or b"{}")
                leftovers = data if isinstance(data, list) else data["leftovers"]
                self._send(200, "application/json", json.dumps(summary_json(plan(leftovers))))
            except Exception as exc:  # invalid JSON or values
                self._send(400, "application/json", json.dumps({"error": str(exc)}))

    return Handler


def serve():
    server = HTTPServer(("127.0.0.1", PORT), make_handler())
    print("ARA 1938 %s at http://127.0.0.1:%d" % (NAME_EN, PORT))
    server.serve_forever()


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    lang = args[args.index("--lang") + 1] if "--lang" in args else "en"
    cmd = args[0] if args else "demo"
    try:
        if cmd in ("--version", "version"):
            print("ara1938 1.0.0")
        elif cmd == "demo":
            show(plan(demo_leftovers()), lang)
        elif cmd == "rescue":
            if len(args) < 2:
                print("usage: ara1938 rescue exemplo/leftovers.json", file=sys.stderr)
                return 2
            with open(args[1], encoding="utf-8") as fh:
                data = json.load(fh)
            leftovers = data if isinstance(data, list) else data["leftovers"]
            show(plan(leftovers), lang)
        elif cmd == "grafico":
            out = args[1] if len(args) > 1 else "assets/grafico.svg"
            with open(out, "w", encoding="utf-8") as fh:
                fh.write(chart_svg())
            print("wrote", out)
        elif cmd == "serve":
            serve()
        else:
            print("commands: demo | rescue <file.json> | grafico [out.svg] | serve | "
                  "--version [--lang en|pt|es]", file=sys.stderr)
            return 2
    except (ValueError, KeyError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0
