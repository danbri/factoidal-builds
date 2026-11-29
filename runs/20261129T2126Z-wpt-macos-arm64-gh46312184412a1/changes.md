### Since the previous full run: -3 subtests (-0.0001 points)

Previous: `20261128T2117Z-wpt-macos-arm64-gh46190778279a1`, core `92fc7ebec`, 92.8199%. This run: core `92fc7ebec`, 92.8198% (the same commit: the difference is flakiness).
Tests that lost subtests: 3 (-4); that gained: 1 (+1). Page outcomes: NO_RESULT -1, OK -3, TIMEOUT +4.

**Directories that fell** (2; the first 2)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| third_party/test262 | 53,838 | 46,418 | 46,416 | -2 |
| webaudio | 5,873 | 3,651 | 3,649 | -2 |

**Directories that rose** (1; the first 1)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| html/canvas | 6,311 | 3,730 | 3,731 | +1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 2 directories, the first 2)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| third_party/test262 | 2 | 2 |
| webaudio/the-audio-api | 2 | 1 |

**Tests that lost most** (the first 3 of 3)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /webaudio/the-audio-api/the-offlineaudiocontext-interface/offlineaudiocontext-detached-execution-context.html | 4 | 2 | 7 |
| /third_party/test262/test/built-ins/Temporal/PlainDateTime/prototype/until/smallestunit-invalid-string.test262.html | 1 | 0 | 1 |
| /third_party/test262/test/built-ins/global/S10.2.3_A1.1_T1.test262.html | 1 | 0 | 1 |

