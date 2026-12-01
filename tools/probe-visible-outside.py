#!/usr/bin/env python3
"""Replay external-app confirmation without dispatching an application."""

from probe_visible_favicon import (HTML, PAGES, WIDTH, HEIGHT, command, evidence,
                                   run_fixture, shown_frame, title_is, visible_window, wait_for)

MAIL = "mailto:author@example.test?subject=one%20two"
PAGES["/external"] = (HTML, f"""<!doctype html><title>External link fixture</title>
<style>body{{margin:0}} a{{display:block;width:300px;height:44px;padding-left:16px;
background:#eef3fa;line-height:44px;font:16px/44px sans-serif}}</style>
<a href="{MAIL}">Mail this author</a>
<a href="unsupported:target">Unsupported link</a>
<a href="/ordinary">Ordinary website link</a>""".encode())
PAGES["/ordinary"] = (HTML, b"<!doctype html><title>Ordinary web destination</title><p>Same browser window</p>")


def replay(host, log, base, requests):
    first = base + "/external"
    window = wait_for(host, "native browser window", lambda: visible_window(host))
    command("xdotool", "windowsize", "--sync", window, str(WIDTH), str(HEIGHT))

    def sized_home(after):
        frame = shown_frame(log, first, after)
        if frame and (frame["width"], frame["height"]) == (WIDTH, HEIGHT):
            return frame

    before = wait_for(host, "wide origin page", lambda: sized_home(0))
    command("import", "-window", window, evidence / "origin.png")

    def click(x, y):
        command("xdotool", "mousemove", "--window", window, str(x), str(y), "click", "1")

    click(80, 83)
    confirmation = wait_for(host, "visible external-app confirmation",
                            lambda: shown_frame(log, MAIL, before["frame"]))
    command("import", "-window", window, evidence / "confirmation.png")
    click(18, 41)
    restored = wait_for(host, "origin restored by Back", lambda: sized_home(confirmation["frame"]))
    command("import", "-window", window, evidence / "cancelled.png")

    click(80, 128)
    click(80, 169)
    wait_for(host, "ordinary destination in the same window",
             lambda: shown_frame(log, base + "/ordinary", restored["frame"]))
    wait_for(host, "ordinary destination native title",
             lambda: title_is(window, "Ordinary web destination") or None)
    if shown_frame(log, "unsupported:target", 0):
        raise RuntimeError("The unsupported link entered the frame stream")
    if any(item["path"] not in ("/external", "/ordinary") for item in requests):
        raise RuntimeError(f"Unexpected HTTP request during the replay: {requests}")
    command("import", "-window", window, evidence / "ordinary.png")
    print(f"PASS: confirmation, Back cancellation, refused scheme and same window: {requests}")


if __name__ == "__main__":
    run_fixture("/external", replay)
