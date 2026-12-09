### Since the previous full run: +1,631 subtests (+0.0715 points)

Previous: `20261209T2012Z-wpt-linux-x86_64-gh48394983531a1`, core `c99e0e710`, 93.4864%. This run: core `d48a04f7e`, 93.5579%; 23 commits between.
Tests that lost subtests: 0 (-0); that gained: 195 (+1,631). Page outcomes: ERROR +8, OK -9, STALL -1, TIMEOUT +2.

**Directories that rose** (2; the first 2)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| mathml | 4,678 | 1,589 | 3,108 | +1,519 |
| third_party/test262 | 53,871 | 48,911 | 49,023 | +112 |

**Commits between** (23)

- `2c081f833` iOS host: a far or failed script wake does not keep the display link on (issue 1553)
- `eca2de9c7` MathML Core layout step 1: math formatting context, mrow, mspace, operator spacing (issue 1592, work in progress, not yet measured)
- `198557756` MathML: a valid dir attribute on math wins over the user agent direction: ltr (issue 1592)
- `5f281146a` Canvas prelude: empty the flush buffers in place; Particle Rex cost grows with play time (issues 1561, 1599)
- `313968f23` Glyph warp prototype: render request field glyphWarp pulls every glyph outline of HTML text towards a point, CPU path (issue 1562, WIP)
- `525649094` Showcase record: the glyph warp and the proposed authorization of the privileged page API (issue 1562)
- `34f2da7b4` Glyph warp: swirl, waves around the centre and 2D gradient noise; a warped frame is not kept whole (issue 1562, WIP)
- `6555a6caf` glyph-warp-demo: drive swirl, waves and noise (issue 1562, WIP)
- `b9d7401ea` Glyph warp: contour mode (each contour moves, turns, takes a colour) and segment mode (each outline segment a stroked piece that moves acros
- `6cddaa343` glyph-warp-demo: modes, spread, spin, colour, weight; test page with Latin, Arabic and Japanese text (issue 1562, WIP)
- `051e64b5a` Glyph warp: foafnaut://warp and foafnaut.glyphWarp for top-level foafnaut:// pages only (web_api op 230, privileged session flag, frames nev
- `72d4bd460` WebScripts.startLimits: one field per line (parse fix; issue 1562, WIP)
- `734a01d2c` WebDocument: warp and builtinPage answers as helper functions, so answerWith compiles within its heartbeat budget (issue 1562, WIP)
- `afe5d1f2c` WebDocument: the page's warp goes into the render request (withPageWarp in answerIn); answerWith reads one field (issue 1562, WIP)
- `3be3d29b6` WebDocument: warp applied where the frame's scene is made; a warped request loses compositeLayers (answerWith within its compile budget; iss
- `66ed13c4f` Glyph warp: quartic falloff (the bend stays near the point); foafnaut://warp moves the point over its text only; demo tool path options (iss
- `c57eb7ef3` Portfolio part 3: Letters that bend (09-glyph-warp): the warp page drawn by the native engine as an animation, the two authority theorems; c
- `f024c1889` session-economy: one-line answers to a repeated goal check when blocked; limit parallel sessions
- `227a02e2e` BubblePopJS: using and await using declarations in blocks (issue 1548, work in progress)
- `d1a4fc7bc` BubblePopJS: using in for and for-of heads; using in a case clause is an early error (issue 1548, work in progress)
- `5a9a96b8e` BubblePopJS: lexical and var name check for using heads; using guards (issue 1548, work in progress)
- `0dcfce7fa` BubblePopJS: one hidden global for the using operations (issue 1548, work in progress)
- `d48a04f7e` foafnaut-android skill: adb over Wi-Fi from the Mac, and the stale adb server trap

