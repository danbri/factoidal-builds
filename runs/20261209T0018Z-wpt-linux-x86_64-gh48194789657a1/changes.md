### Since the previous full run: -3 subtests (-0.0001 points)

Previous: `20261209T0020Z-wpt-linux-x86_64-gh48191861566a1`, core `894ce528a`, 92.7716%. This run: core `894ce528a`, 92.7715% (the same commit: the difference is flakiness).
Tests that lost subtests: 4 (-4); that gained: 1 (+1). Page outcomes: CRASH -1, OK -1, STALL +3, TIMEOUT -1.

**Directories that fell** (4; the first 4)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| html/editing | 956 | 555 | 554 | -1 |
| html/rendering | 11,730 | 10,166 | 10,165 | -1 |
| html/semantics | 22,784 | 15,980 | 15,979 | -1 |
| preload | 960 | 243 | 242 | -1 |

**Directories that rose** (1; the first 1)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| html/dom | 72,479 | 69,940 | 69,941 | +1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 4 directories, the first 4)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| html/editing | 1 | 1 |
| html/rendering | 1 | 1 |
| html/semantics | 1 | 1 |
| preload | 1 | 1 |

**Tests that lost most** (the first 4 of 4)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /html/editing/dnd/platform/mousedown-drag-select-input-display-change.html | 1 | 0 | 3 |
| /html/rendering/non-replaced-elements/the-fieldset-and-legend-elements/legend-sans-fieldset-display.html | 9 | 8 | 9 |
| /html/semantics/embedded-content/the-img-element/available-images-onload.html | 1 | 0 | 1 |
| /preload/link-header-preload-nonce.html | 1 | 0 | 2 |

