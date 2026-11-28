### Since the previous full run: -111 subtests (-0.0049 points)

Previous: `20261128T1720Z-wpt-linux-x86_64-gh46169960717a1`, core `92fc7ebec`, 92.8194%. This run: core `92fc7ebec`, 92.8145% (the same commit: the difference is flakiness).
Tests that lost subtests: 2 (-117); that gained: 3 (+6). Page outcomes: STALL +1, TIMEOUT -1.

**Directories that fell** (2; the first 2)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| selection/(root) | 33,921 | 33,664 | 33,548 | -116 |
| third_party/test262 | 53,838 | 46,418 | 46,417 | -1 |

**Directories that rose** (3; the first 3)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| referrer-policy | 8,815 | 5,750 | 5,754 | +4 |
| html/syntax | 9,013 | 8,684 | 8,685 | +1 |
| svg/interact | 9,304 | 8,859 | 8,860 | +1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 2 directories, the first 2)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| selection | 116 | 1 |
| third_party/test262 | 1 | 1 |

**Tests that lost most** (the first 2 of 2)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /selection/addRange-56.html | 116 | 0 | 116 |
| /third_party/test262/test/built-ins/Object/prototype/hasOwnProperty/8.12.1-1_18.test262.html | 1 | 0 | 1 |

