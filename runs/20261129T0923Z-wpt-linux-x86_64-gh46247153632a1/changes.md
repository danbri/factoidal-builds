### Since the previous full run: -7 subtests (-0.0003 points)

Previous: `20261129T0049Z-wpt-linux-x86_64-gh46208231369a1`, core `92fc7ebec`, 92.8194%. This run: core `92fc7ebec`, 92.8191% (the same commit: the difference is flakiness).
Tests that lost subtests: 3 (-13); that gained: 3 (+6). Page outcomes: OK +2, STALL -2.

**Directories that fell** (3; the first 3)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| referrer-policy | 8,815 | 5,751 | 5,744 | -7 |
| shadow-dom | 14,728 | 14,154 | 14,152 | -2 |
| fetch | 13,314 | 8,824 | 8,823 | -1 |

**Directories that rose** (2; the first 2)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| webaudio | 5,873 | 3,649 | 3,651 | +2 |
| third_party/test262 | 53,838 | 46,417 | 46,418 | +1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 3 directories, the first 3)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| referrer-policy/gen | 10 | 1 |
| shadow-dom | 2 | 1 |
| fetch/metadata | 1 | 1 |

**Tests that lost most** (the first 3 of 3)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /referrer-policy/gen/iframe.meta/origin-when-crossorigin/script-tag.http.html | 10 | 0 | 12 |
| /shadow-dom/attachShadow-with-ShadowRoot.html | 2 | 0 | 2 |
| /fetch/metadata/generated/element-img.https.sub.html | 19 | 18 | 45 |

