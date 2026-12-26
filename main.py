#!/usr/bin/env python3
"""SHARDVALE — launcher.

The game itself is a single self-contained file, index.html, that plays
offline in any desktop browser (just open it — no server needed).

This script simply serves the folder over http://localhost:8000 and
opens it in your default browser, for convenience:

    python3 main.py            # serve + open browser
    python3 main.py --no-open  # serve only
"""

import http.server
import os
import socketserver
import sys
import webbrowser

PORT = 8000
HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    os.chdir(HERE)
    handler = http.server.SimpleHTTPRequestHandler
    with socketserver.TCPServer(("", PORT), handler) as httpd:
        url = f"http://localhost:{PORT}/index.html"
        print(f"SHARDVALE running at {url}  (Ctrl+C to stop)")
        print("Tip: you can also just double-click index.html — it works offline.")
        if "--no-open" not in sys.argv:
            webbrowser.open(url)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nStopped.")


if __name__ == "__main__":
    main()
