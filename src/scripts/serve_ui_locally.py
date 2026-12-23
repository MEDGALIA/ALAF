"""Assemble a local copy of docs/ that reads repo files instead of GitHub raw.

Lets the UI be exercised before the data it reads exists on main. Copies docs/
verbatim, rewrites RAW_BASE in config.js to the local server, and places the
repo's data/ under a ref-named folder so the raw URL shape still matches. (#40)

Usage:
    python src/scripts/serve_ui_locally.py --build
    python src/scripts/serve_ui_locally.py --serve --port 8123
"""

from __future__ import annotations

import argparse
import functools
import http.server
import json
import os
import re
import shutil
import socketserver
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
DOCS = REPO / "docs"
OUT = REPO / ".local-ui"
REF = "main"
DATA_PATHS = ["data/json", "data/summaries", "data/alaf"]


def build(port: int) -> Path:
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(DOCS, OUT)

    config = OUT / "config.js"
    text = config.read_text(encoding="utf-8")
    patched, count = re.subn(
        r"export const RAW_BASE = `[^`]*`;",
        f'export const RAW_BASE = "http://localhost:{port}";',
        text,
    )
    if count != 1:
        raise SystemExit("RAW_BASE not found in docs/config.js, update this script")
    config.write_text(patched, encoding="utf-8", newline="\n")

    for rel in DATA_PATHS:
        src = REPO / rel
        if src.is_dir():
            shutil.copytree(src, OUT / REF / rel)

    # listDirectory asks the GitHub API, which only knows main, so files added
    # in this branch (e.g. new summaries) would not show. Serve a local listing
    # in the API's shape instead.
    api = OUT / "github-api.js"
    text = api.read_text(encoding="utf-8")
    patched, count = re.subn(
        r"(export async function listDirectory\(path, ref\) \{\n).*?\n\}",
        r"\1  const res = await fetch(`${RAW_BASE}/_listings/${ref}/${path}.json`);\n"
        r'  if (!res.ok) throw new ApiError(describe(res.status, "", path), res.status, path);\n'
        r"  return res.json();\n}",
        text,
        flags=re.S,
    )
    if count != 1:
        raise SystemExit("listDirectory not found in docs/github-api.js, update this script")
    api.write_text(patched, encoding="utf-8", newline="\n")
    for rel in DATA_PATHS:
        src = REPO / rel
        if src.is_dir():
            listing = OUT / "_listings" / REF / f"{rel}.json"
            listing.parent.mkdir(parents=True, exist_ok=True)
            entries = [
                {"name": p.name, "type": "file" if p.is_file() else "dir"}
                for p in sorted(src.iterdir())
            ]
            listing.write_text(json.dumps(entries), encoding="utf-8", newline="\n")
    return OUT


def serve(port: int) -> None:
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(OUT))
    # Windows SO_REUSEADDR lets a second process bind a port that is already
    # being listened on, and requests then reach either server. Leave it off
    # there so a duplicate fails loudly instead of silently serving stale
    # files. On POSIX it only reclaims a TIME_WAIT socket, which is wanted. (#40)
    socketserver.TCPServer.allow_reuse_address = os.name != "nt"
    try:
        httpd = socketserver.TCPServer(("127.0.0.1", port), handler)
    except OSError as err:
        raise SystemExit(
            f"Port {port} is already in use. Stop the other server, or pass a "
            f"different --port. On Windows: netstat -ano | findstr :{port}"
        ) from err
    with httpd:
        print(f"Serving {OUT} at http://localhost:{port}")
        print("Press Ctrl+C to stop.")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            # Ctrl+C is how this is meant to end, so report it as a normal stop
            # rather than letting the traceback through. (#40)
            print("\nStopped.")
            httpd.shutdown()


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--build", action="store_true")
    p.add_argument("--serve", action="store_true")
    p.add_argument("--port", type=int, default=8123)
    args = p.parse_args()
    if args.build or not OUT.exists():
        print(f"Built {build(args.port)}")
    if args.serve:
        serve(args.port)


if __name__ == "__main__":
    main()
