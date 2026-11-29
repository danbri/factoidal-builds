### Since the previous full run: +112 subtests (+0.0049 points)

Previous: `20261128T2117Z-wpt-linux-x86_64-gh46190778279a1`, core `92fc7ebec`, 92.8145%. This run: core `92fc7ebec`, 92.8194% (the same commit: the difference is flakiness).
Tests that lost subtests: 3 (-6); that gained: 3 (+118). Page outcomes: CRASH +1, OK -1.

**Directories that fell** (2; the first 2)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| referrer-policy | 8,815 | 5,754 | 5,751 | -3 |
| webaudio | 5,873 | 3,651 | 3,649 | -2 |

**Directories that rose** (2; the first 2)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| selection/(root) | 33,921 | 33,548 | 33,664 | +116 |
| fetch | 13,314 | 8,823 | 8,824 | +1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 3 directories, the first 3)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| referrer-policy/gen | 3 | 1 |
| webaudio/the-audio-api | 2 | 1 |
| third_party/test262 | 1 | 1 |

**Tests that lost most** (the first 3 of 3)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /referrer-policy/gen/top.http-rp/unset/a-tag.http.html | 3 | 0 | 4 |
| /webaudio/the-audio-api/the-offlineaudiocontext-interface/offlineaudiocontext-detached-execution-context.html | 4 | 2 | 7 |
| /third_party/test262/test/built-ins/Array/prototype/toSpliced/deleteCount-clamped-between-zero-and-remaining-count.test262.html | 1 | 0 | 1 |

