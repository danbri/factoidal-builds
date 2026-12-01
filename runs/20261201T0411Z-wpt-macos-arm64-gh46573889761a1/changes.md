### Since the previous full run: -2 subtests (-0.0001 points)

Previous: `20261201T0434Z-wpt-macos-arm64-gh46576708068a1`, core `5ed35b39b`, 92.8191%. This run: core `5ed35b39b`, 92.8190% (the same commit: the difference is flakiness).
Tests that lost subtests: 4 (-4); that gained: 2 (+2). Page outcomes: NO_RESULT +1, OK +2, STALL -3.

**Directories that fell** (2; the first 2)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| preload | 956 | 243 | 242 | -1 |
| xhr | 2,344 | 1,833 | 1,832 | -1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 3 directories, the first 3)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| third_party/test262 | 2 | 2 |
| preload | 1 | 1 |
| xhr | 1 | 1 |

**Tests that lost most** (the first 4 of 4)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /preload/link-header-preload-nonce.html | 1 | 0 | 2 |
| /third_party/test262/test/language/expressions/async-generator/named-unscopables-with.test262.html | 1 | 0 | 1 |
| /third_party/test262/test/language/statements/class/accessor-name-static/computed.test262.html | 1 | 0 | 1 |
| /xhr/xhr-timeout-longtask.any.worker.html | 1 | 0 | 1 |

