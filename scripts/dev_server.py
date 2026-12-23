"""Local dev server with Vercel-style cleanUrls support (serves /page as /page.html)."""
import http.server
import os
import urllib.parse

PORT = 5500


class CleanURLHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        parsed = urllib.parse.urlsplit(self.path)
        rel = parsed.path.lstrip("/")
        if rel and not os.path.exists(rel) and os.path.isfile(rel + ".html"):
            self.path = urllib.parse.urlunsplit(("", "", "/" + rel + ".html", parsed.query, ""))
        return super().do_GET()


if __name__ == "__main__":
    http.server.test(HandlerClass=CleanURLHandler, port=PORT)
