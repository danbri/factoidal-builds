#!/usr/bin/env python3
"""Repeat native tab, scroll, history and Find interactions in one installed package."""

from probe_visible_favicon import (HTML, PAGES, WIDTH, HEIGHT, command, evidence,
                                   run_fixture, shown_frame, title_is, visible_window, wait_for)

PURPLE = (135, 61, 221)
PINK = (210, 31, 139)
STYLE = b"""<style>body{margin:0;font:16px sans-serif} a{display:block;width:300px;
height:44px;padding-left:16px;line-height:44px} .long{height:720px}
.marker{height:70px;width:200px}</style>"""

PAGES.update({
    "/tabs": (HTML, b"""<!doctype html><title>First tab fixture</title>""" + STYLE + b"""
        <a href="/history">Open independent history</a>
        <a href="/middle">Open with middle click</a>
        <a href="/shift">Open with Shift and Control</a>
        <p>qu<b>ick</b> QUICK</p><div class="long"></div>
        <div class="marker" style="background:#873ddd"></div><p>quick</p>"""),
    "/history": (HTML, b"<!doctype html><title>History start</title>" + STYLE +
                 b'<a href="/history-next">Continue in this tab</a>'),
    "/history-next": (HTML, b"""<!doctype html><title>History next</title>""" + STYLE + b"""
        <div class="long"></div><div class="marker" style="background:#d21f8b"></div>"""),
    "/middle": (HTML, b"<!doctype html><title>Middle tab</title><p>Middle click</p>"),
    "/shift": (HTML, b"<!doctype html><title>Foreground tab</title><p>Shift click</p>"),
})


def pixels(window, test):
    raw = command("import", "-window", window, "-crop", "960x405+0+65", "-depth", "8", "rgb:-")
    if len(raw) != 960 * 405 * 3:
        raise RuntimeError(f"Unexpected browser capture: {len(raw)} bytes")
    return sum(test(r, g, b) for r, g, b in zip(raw[::3], raw[1::3], raw[2::3]))


def marker(window, expected):
    return pixels(window, lambda r, g, b: sum((a - c) ** 2 for a, c in zip((r, g, b), expected)) <= 144)


def highlighting(window):
    return pixels(window, lambda r, g, b: r > 239 and 160 < g <= 255 and 90 < b < 223)


def replay(host, log, base, _requests):
    window = wait_for(host, "native window", lambda: visible_window(host))
    command("xdotool", "windowsize", "--sync", window, str(WIDTH), str(HEIGHT))
    command("xdotool", "windowfocus", "--sync", window)

    serial = 0
    def shown(path, title):
        nonlocal serial
        frame = wait_for(host, title + " presented", lambda: shown_frame(log, base + path, serial))
        wait_for(host, title + " window title", lambda: title_is(window, title) or None)
        serial = frame["frame"]

    def click(x, y, button=1, modifiers=()):
        keys = [part for modifier in modifiers for part in ("keydown", modifier)]
        release = [part for modifier in reversed(modifiers) for part in ("keyup", modifier)]
        command("xdotool", *keys, "mousemove", "--window", window, str(x), str(y), "click", str(button), *release)

    def key(value):
        command("xdotool", "key", "--clearmodifiers", value)

    first = wait_for(host, "first wide tab",
                     lambda: (f if (f := shown_frame(log, base + "/tabs", 0))
                              and f["width"] == WIDTH and f["height"] == HEIGHT else None))
    serial = first["frame"]
    click(80, 83, modifiers=("Control_L",))
    shown("/tabs", "First tab fixture")
    click(230, 16)
    shown("/history", "History start")
    click(80, 83)
    shown("/history-next", "History next")
    key("ctrl+End")
    wait_for(host, "second tab scrolled to bottom marker", lambda: marker(window, PINK) > 500 or None)
    command("import", "-window", window, evidence / "scrolled.png")

    click(60, 16)
    shown("/tabs", "First tab fixture")
    click(80, 130, button=2)
    shown("/tabs", "First tab fixture")
    key("ctrl+3")
    shown("/middle", "Middle tab")
    key("ctrl+1")
    shown("/tabs", "First tab fixture")
    click(80, 173, modifiers=("Control_L", "Shift_L"))
    shown("/shift", "Foreground tab")

    key("ctrl+2")
    shown("/history-next", "History next")
    wait_for(host, "second tab independent scroll", lambda: marker(window, PINK) > 500 or None)
    key("ctrl+w")
    shown("/middle", "Middle tab")
    key("ctrl+shift+t")
    shown("/history-next", "History next")
    wait_for(host, "reopened tab scroll", lambda: marker(window, PINK) > 500 or None)
    key("alt+Left")
    shown("/history", "History start")
    key("alt+Right")
    shown("/history-next", "History next")

    key("ctrl+1")
    shown("/tabs", "First tab fixture")
    key("ctrl+f")
    command("xdotool", "type", "quick")
    wait_for(host, "Find paints matches", lambda: highlighting(window) > 20 or None)
    key("shift+Return")
    wait_for(host, "Find wraps backwards to the offscreen match",
             lambda: marker(window, PURPLE) > 500 or None)
    command("import", "-window", window, evidence / "find-last.png")
    key("Return")
    wait_for(host, "Find wraps forwards to the first matches",
             lambda: (highlighting(window) > 20 and marker(window, PURPLE) == 0) or None)
    command("import", "-window", window, evidence / "find-first.png")

    command("xdotool", "key", "shift+Return", "ctrl+2")
    shown("/middle", "Middle tab")
    if highlighting(window) or marker(window, PURPLE):
        raise RuntimeError("The previous tab's Find result reached the selected tab")
    key("ctrl+1")
    shown("/tabs", "First tab fixture")
    key("Escape")
    wait_for(host, "Escape clears Find paint", lambda: highlighting(window) == 0 or None)
    command("import", "-window", window, evidence / "find-cleared.png")
    for _ in range(4):
        key("ctrl+w")
    if host.wait(timeout=8) != 0:
        raise RuntimeError("Closing the last tab did not leave a clean exit")
    print("PASS: foreground/background tabs, reopen, independent history and scroll, Find and window exit")


if __name__ == "__main__":
    run_fixture("/tabs", replay)
