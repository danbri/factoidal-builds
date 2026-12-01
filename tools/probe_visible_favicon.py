#!/usr/bin/env python3
"""Verify the window title and actual X11 tab icon pixels of an installed package."""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import os
from pathlib import Path
import subprocess
import sys
import threading

bundle, fixture, evidence = map(Path, sys.argv[1:])
sys.path.insert(0, str(fixture))
from https_acceptance import shown_frame, wait_for

ADDRESS = "93.184.216.34"
WIDTH, HEIGHT = 960, 480
RED = (208, 32, 64)
GREEN = (32, 192, 64)
HTML = b"text/html; charset=utf-8"
SVG = b"image/svg+xml"


def icon(colour):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16">'
            f'<rect width="16" height="16" fill="{colour}"/></svg>').encode()


PAGES = {
    "/first": (HTML, b"""<!doctype html><title>Initial test title</title>
        <link rel="icon" type="image/svg+xml" href="/icon.svg">
        <p>Admitted icon fixture</p>
        <script>setTimeout(() => { document.title = 'Updated test title'; }, 400)</script>"""),
    "/second": (HTML, b"""<!doctype html><link rel="icon" type="image/svg+xml" href="/large.svg">
        <p>Oversize icon fixture without a title</p>"""),
    "/icon.svg": (SVG, icon("#d02040")),
    "/large.svg": (SVG, icon("#20c040") + b" " * 66_000),
}


def command(*args):
    return subprocess.run(args, stdout=subprocess.PIPE, check=True, timeout=5).stdout


def visible_window(host):
    try:
        ids = command("xdotool", "search", "--onlyvisible", "--pid", str(host.pid)).split()
    except subprocess.CalledProcessError:
        return None
    return ids[0].decode() if ids else None


def title_is(window, text):
    return command("xdotool", "getwindowname", window).decode().strip() == text


def crop_count(window, target):
    rgb = command("import", "-window", window, "-crop", "30x25+0+1", "-depth", "8", "rgb:-")
    if len(rgb) != 30 * 25 * 3:
        raise RuntimeError(f"Incorrect icon crop size: {len(rgb)} bytes")
    return sum(sum((a - b) ** 2 for a, b in zip(pixel, target)) <= 144
               for pixel in zip(rgb[::3], rgb[1::3], rgb[2::3]))


def replay(host, log, base, request_order):
    first, second = base + "/first", base + "/second"
    window = wait_for(host, "visible native window", lambda: visible_window(host))
    command("xdotool", "windowsize", "--sync", window, str(WIDTH), str(HEIGHT))
    wait_for(host, "the admitted favicon in the first tab",
             lambda: True if crop_count(window, RED) >= 80 else None)
    wait_for(host, "live window title", lambda: title_is(window, "Updated test title") or None)
    frame = wait_for(host, "first document presentation", lambda: shown_frame(log, first, 0))
    first_fetch = next((item for item in request_order if item["path"] == "/icon.svg"), {})
    if not first_fetch.get("presented"):
        raise RuntimeError(f"First icon fetched before the page presented: {request_order}")
    command("import", "-window", window, evidence / "admitted.png")

    command("xdotool", "windowfocus", "--sync", window, "key", "ctrl+l")
    command("xdotool", "type", second)
    command("xdotool", "key", "Return")
    wait_for(host, "second document presentation", lambda: shown_frame(log, second, frame["frame"]))
    wait_for(host, "untitled window fallback", lambda: title_is(window, "Foafnaut") or None)
    wait_for(host, "oversize icon offered by the fixture",
             lambda: any(item["path"] == "/large.svg" for item in request_order) or None)
    # Allow a full icon-transfer deadline to expire before checking both colour channels.
    for _ in range(20):
        if host.poll() is not None or crop_count(window, GREEN) or crop_count(window, RED):
            raise RuntimeError("The unavailable icon painted, the prior icon persisted, or the app stopped")
        threading.Event().wait(0.25)
    command("import", "-window", window, evidence / "refused.png")
    print(f"PASS: live title, untitled fallback, admitted and refused icon pixels: {request_order}")


def run_fixture(first, check):
    links = command("ip", "-o", "link", "show").decode().splitlines()
    if len(links) != 1 or " lo: " not in links[0]:
        raise RuntimeError("Expected a fresh loopback-only namespace")
    log = evidence / "host.log"
    requests = []

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            origin = f"http://{ADDRESS}:{self.server.server_port}"
            presented = shown_frame(log, origin + "/first", 0)
            requests.append({"path": self.path, "presented": presented["frame"] if presented else None})
            if self.path not in PAGES:
                self.send_error(404)
                return
            media, data = PAGES[self.path]
            self.send_response(200)
            self.send_header("Content-Type", media.decode())
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            try:
                self.wfile.write(data)
            except (BrokenPipeError, ConnectionResetError):
                pass

    with ThreadingHTTPServer((ADDRESS, 0), Handler) as server:
        runner = threading.Thread(target=server.serve_forever, daemon=True)
        runner.start()
        base = f"http://{ADDRESS}:{server.server_port}"
        env = {**os.environ, "FOAFNAUT_NO_STATE": "1", "FOAFNAUT_NATIVE_PERF": "1",
               "FOAFNAUT_NATIVE_GPU_TRACE": "1", "SDL_VIDEODRIVER": "x11"}
        with log.open("wb") as output, subprocess.Popen(
            [bundle / "foafnaut", "--browser", base + first],
            env=env, stdout=output, stderr=subprocess.STDOUT,
        ) as host:
            try:
                check(host, log, base, requests)
            finally:
                if host.poll() is None:
                    host.terminate()
                    try:
                        host.wait(timeout=3)
                    except subprocess.TimeoutExpired:
                        host.kill()
                server.shutdown()


if __name__ == "__main__":
    run_fixture("/first", replay)
