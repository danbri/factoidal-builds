### Since the previous full run: -63 subtests (-0.0028 points)

Previous: `20261204T2001Z-wpt-linux-x86_64-gh47414203495a1`, core `73ff37dea`, 92.7818%. This run: core `73ff37dea`, 92.7790% (the same commit: the difference is flakiness).
Tests that lost subtests: 3 (-65); that gained: 1 (+2). Page outcomes: CRASH -1, OK -1, STALL +4, TIMEOUT -2.

**Directories that fell** (3; the first 3)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| sanitizer-api | 3,839 | 2,639 | 2,576 | -63 |
| html/semantics | 22,750 | 15,776 | 15,775 | -1 |
| third_party/test262 | 53,866 | 46,433 | 46,432 | -1 |

**Directories that rose** (1; the first 1)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| webaudio | 5,893 | 3,861 | 3,863 | +2 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 3 directories, the first 3)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| sanitizer-api | 63 | 1 |
| html/semantics | 1 | 1 |
| third_party/test262 | 1 | 1 |

**Tests that lost most** (the first 3 of 3)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /sanitizer-api/sanitizer-processing-instructions.html | 63 | 0 | 63 |
| /html/semantics/embedded-content/the-img-element/list-of-available-images-does-not-coalesce-in-flight-requests.sub.tentative.html | 1 | 0 | 1 |
| /third_party/test262/test/built-ins/String/S15.5.5.1_A4_T2.test262.html | 1 | 0 | 1 |

