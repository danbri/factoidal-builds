### Since the previous full run: -84 subtests (-0.0037 points)

Previous: `20261208T0215Z-wpt-macos-arm64-gh47969236279a1`, core `bc3ae1276`, 92.7814%. This run: core `bc3ae1276`, 92.7778% (the same commit: the difference is flakiness).
Tests that lost subtests: 25 (-88); that gained: 1 (+4). Page outcomes: CRASH -1, ERROR +1, NO_RESULT +8, OK -14, TIMEOUT +6.

**Directories that fell** (4; the first 4)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| referrer-policy | 8,815 | 5,750 | 5,697 | -53 |
| html/canvas | 6,432 | 3,738 | 3,726 | -12 |
| scroll-to-text-fragment | 206 | 12 | 1 | -11 |
| scroll-animations | 2,173 | 1,344 | 1,336 | -8 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 4 directories, the first 4)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| referrer-policy/gen | 57 | 11 |
| html/canvas | 12 | 12 |
| scroll-to-text-fragment | 11 | 1 |
| scroll-animations/scroll-timelines | 8 | 1 |

**Tests that lost most** (the first 25 of 25)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /referrer-policy/gen/srcdoc.meta/unsafe-url/xhr.http.html | 12 | 0 | 12 |
| /scroll-to-text-fragment/idlharness.window.html | 11 | 0 | 21 |
| /referrer-policy/gen/srcdoc.meta/strict-origin/xhr.http.html | 12 | 3 | 12 |
| /scroll-animations/scroll-timelines/idlharness.window.html | 8 | 0 | 29 |
| /referrer-policy/gen/top.http-rp/strict-origin-when-cross-origin/script-tag.http.html | 12 | 6 | 12 |
| /referrer-policy/gen/top.meta/default/fetch.http.html | 12 | 6 | 12 |
| /referrer-policy/gen/top.meta/never/xhr.http.html | 12 | 6 | 12 |
| /referrer-policy/gen/top.meta/same-origin/script-tag.http.html | 10 | 4 | 10 |
| /referrer-policy/gen/top.http-rp/origin-when-cross-origin/svg-a-tag.http.html | 3 | 0 | 4 |
| /referrer-policy/gen/top.meta/origin-when-cross-origin/svg-a-tag.http.html | 3 | 0 | 4 |
| /referrer-policy/gen/top.meta/always/iframe-tag.http.html | 2 | 0 | 12 |
| /referrer-policy/gen/top.meta/never/a-tag.http.html | 2 | 0 | 4 |
| /referrer-policy/gen/top.meta/unset/iframe-tag.http.html | 2 | 0 | 12 |
| /html/canvas/element/fill-and-stroke-styles/2d.fillStyle.parse.css-color-4-hsl-4.html | 1 | 0 | 1 |
| /html/canvas/element/path-objects/2d.path.isPointInPath.nobitmap.winding.html | 1 | 0 | 1 |
| /html/canvas/offscreen/fill-and-stroke-styles/2d.fillStyle.parse.hsl-3.html | 1 | 0 | 1 |
| /html/canvas/offscreen/fill-and-stroke-styles/2d.fillStyle.parse.invalid.css-color-4-rgb-6.html | 1 | 0 | 1 |
| /html/canvas/offscreen/fill-and-stroke-styles/2d.gradient.linear.transform.3.html | 1 | 0 | 1 |
| /html/canvas/offscreen/fill-and-stroke-styles/2d.pattern.repeat.undefined.html | 1 | 0 | 1 |
| /html/canvas/offscreen/path-objects/2d.path.lineTo.nonfinite.worker.html | 1 | 0 | 1 |
| /html/canvas/offscreen/pixel-manipulation/2d.imageData.create2.basic.worker.html | 1 | 0 | 1 |
| /html/canvas/offscreen/pixel-manipulation/2d.imageData.put.dirty.zero.worker.html | 1 | 0 | 1 |
| /html/canvas/offscreen/shadows/2d.shadow.gradient.alpha.worker.html | 1 | 0 | 1 |
| /html/canvas/offscreen/text/2d.text.drawing.style.invalid.spacing.worker.html | 1 | 0 | 1 |
| /html/canvas/offscreen/transformations/2d.transformation.rotate.wrapnegative.html | 1 | 0 | 1 |

