### Since the previous full run: -10 subtests (-0.0004 points)

Previous: `20261225T1927Z-wpt-macos-arm64-gh51836395763a1`, core `82b74d3a5`, 92.6919%. This run: core `82b74d3a5`, 92.6914% (the same commit: the difference is flakiness).
Tests that lost subtests: 9 (-14); that gained: 4 (+4). Page outcomes: ERROR +3, NO_RESULT +3, OK -6, STALL -1, TIMEOUT +1.

**Directories that fell** (3; the first 3)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| html/canvas | 7,235 | 4,116 | 4,108 | -8 |
| websockets | 2,389 | 1,260 | 1,257 | -3 |
| webrtc-stats | 338 | 2 | 0 | -2 |

**Directories that rose** (3; the first 3)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| preload | 960 | 242 | 243 | +1 |
| third_party/test262 | 54,042 | 46,587 | 46,588 | +1 |
| xhr | 2,388 | 1,868 | 1,869 | +1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 5 directories, the first 5)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| html/canvas | 8 | 5 |
| webrtc-stats | 2 | 1 |
| websockets/constructor | 2 | 1 |
| third_party/test262 | 1 | 1 |
| websockets/interfaces | 1 | 1 |

**Tests that lost most** (the first 9 of 9)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /html/canvas/offscreen/the-canvas-state/2d.state.saverestore.lineCap.worker.html | 4 | 0 | 4 |
| /webrtc-stats/idlharness.window.html | 2 | 0 | 2 |
| /websockets/constructor/017.html?wpt_flags=h2 | 2 | 0 | 2 |
| /html/canvas/offscreen/conformance-requirements/2d.conformance.requirements.basics.worker.html | 1 | 0 | 1 |
| /html/canvas/offscreen/fill-and-stroke-styles/2d.gradient.radial.touch2.worker.html | 1 | 0 | 1 |
| /html/canvas/offscreen/path-objects/2d.path.quadraticCurveTo.ensuresubpath.1.html | 1 | 0 | 1 |
| /html/canvas/offscreen/path-objects/2d.path.roundrect.zero.3.html | 1 | 0 | 1 |
| /third_party/test262/test/language/statements/class/async-gen-method/yield-identifier-strict.test262.strict.html | 1 | 0 | 1 |
| /websockets/interfaces/WebSocket/readyState/004.html?default | 1 | 0 | 1 |

