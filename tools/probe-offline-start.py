#!/usr/bin/env python3
"""Verify the installed Foafnaut launcher, local Settings route and toolbar Home."""

from collections import Counter
import os
from pathlib import Path
import subprocess
import sys
import time

bundle, fixture, evidence = map(Path, sys.argv[1:])
sys.path.insert(0, str(fixture))
from https_acceptance import shown_frame, wait_for


START = "foafnaut:start"
SETTINGS = "foafnaut:settings"
WIDTH, HEIGHT = 960, 480


def run(*args):
    return subprocess.run(args, stdout=subprocess.PIPE, check=True, timeout=5).stdout


def visible_window(host):
    try:
        ids = run("xdotool", "search", "--onlyvisible", "--pid", str(host.pid)).decode().split()
        return ids[0] if ids else None
    except subprocess.CalledProcessError:
        return None


def full_size_frame(log, url, after):
    frame = shown_frame(log, url, after)
    if frame and (frame["width"], frame["height"]) == (WIDTH, HEIGHT):
        return frame


def capture_start(window, path):
    run("import", "-window", window, path)
    # The bundled 0.38 page has a navy heading on a pale background.
    # Use a crop below the browser toolbar to exclude the chrome.
    pixels = run("convert", path, "-crop", "900x160+30+66", "+repage", "-depth", "8", "rgb:-")
    if len(pixels) != 900 * 160 * 3:
        raise RuntimeError("Incorrect dimensions for the captured page region")
    palette = Counter(zip(pixels[::3], pixels[1::3], pixels[2::3]))
    for rgb, minimum in [((24, 64, 120), 30), ((247, 248, 251), 20_000)]:
        matching = sum(count for colour, count in palette.items()
                       if sum((a - b) ** 2 for a, b in zip(colour, rgb)) <= 144)
        if matching < minimum:
            raise RuntimeError(f"Expected at least {minimum} page pixels near {rgb}, found {matching}")


def replay(host, log):
    window = wait_for(host, "Foafnaut X11 window", lambda: visible_window(host))
    started = time.monotonic()
    initial = None
    # The full start page can take longer than a tiny fixture on software Vulkan.
    for checkpoint in (15, 30, 60, 120):
        while time.monotonic() - started < checkpoint:
            if host.poll() is not None:
                raise RuntimeError("Foafnaut exited before it presented the start page")
            initial = shown_frame(log, START, 0)
            if initial:
                break
            time.sleep(0.2)
        if initial:
            break
        report = run("ps", "-o", "pid,stat,etime,time,pcpu,wchan", "-p", str(host.pid))
        print(f"No start frame after {checkpoint}s\n{report.decode()}", flush=True)
        run("import", "-window", window, evidence / f"waiting-{checkpoint}s.png")
    if initial is None:
        raise RuntimeError("Timed out waiting for the first start page presentation")
    print(f"First start-page presentation after {time.monotonic() - started:.1f}s", flush=True)
    run("xdotool", "windowsize", "--sync", window, str(WIDTH), str(HEIGHT))
    first = wait_for(host, "wide Start frame", lambda: full_size_frame(log, START, initial["frame"] - 1))
    capture_start(window, evidence / "launch.png")

    run("xdotool", "windowfocus", "--sync", window, "key", "ctrl+l")
    run("xdotool", "type", ":settings")
    run("xdotool", "key", "Return")
    settings = wait_for(host, "local Settings", lambda: full_size_frame(log, SETTINGS, first["frame"]))
    run("import", "-window", window, evidence / "settings.png")

    # WebShell's wide toolbar places Home at x=94..122, y=30..58 at X11 scale 1.
    run("xdotool", "mousemove", "--window", window, "104", "40", "click", "1")
    home = wait_for(host, "toolbar Home", lambda: full_size_frame(log, START, settings["frame"]))
    capture_start(window, evidence / "home.png")
    print(f"PASS: offline Start, local Settings and toolbar Home at frames "
          f'{first["frame"]}, {settings["frame"]}, {home["frame"]}')


def main():
    links = run("ip", "-o", "link", "show").decode().splitlines()
    if len(links) != 1 or " lo: " not in links[0] or "state DOWN" not in links[0]:
        raise RuntimeError(f"Expected only a down loopback device, found {links}")
    log = evidence / "host.log"
    env = {**os.environ, "FOAFNAUT_NO_STATE": "1", "FOAFNAUT_NATIVE_PERF": "1",
           "FOAFNAUT_NATIVE_GPU_TRACE": "1", "SDL_VIDEODRIVER": "x11"}
    with log.open("wb") as output, subprocess.Popen(
        [bundle / "foafnaut"], env=env, stdout=output, stderr=subprocess.STDOUT,
    ) as host:
        try:
            replay(host, log)
        finally:
            if host.poll() is None:
                host.terminate()
                try:
                    host.wait(timeout=3)
                except subprocess.TimeoutExpired:
                    host.kill()


if __name__ == "__main__":
    main()
