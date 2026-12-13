### Since the previous full run: -2 subtests (-0.0001 points)

Previous: `20261212T0645Z-wpt-macos-arm64-gh48943239369a1`, core `82b74d3a5`, 92.7521%. This run: core `82b74d3a5`, 92.7520% (the same commit: the difference is flakiness).
Tests that lost subtests: 3 (-3); that gained: 1 (+1). Page outcomes: ERROR +1, OK -1, STALL +2, TIMEOUT -2.

**Directories that fell** (3; the first 3)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| html/canvas | 6,458 | 3,728 | 3,727 | -1 |
| html/semantics | 22,852 | 16,162 | 16,161 | -1 |
| xhr | 2,387 | 1,869 | 1,868 | -1 |

**Directories that rose** (1; the first 1)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| third_party/test262 | 53,871 | 46,432 | 46,433 | +1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 3 directories, the first 3)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| html/canvas | 1 | 1 |
| html/semantics | 1 | 1 |
| xhr | 1 | 1 |

**Tests that lost most** (the first 3 of 3)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /html/canvas/offscreen/manual/filter/offscreencanvas.filter.html | 1 | 0 | 1 |
| /html/semantics/popovers/popover-light-dismiss.html | 16 | 15 | 33 |
| /xhr/xhr-timeout-longtask.any.html | 1 | 0 | 1 |

