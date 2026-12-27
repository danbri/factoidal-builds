### Since the previous full run: +11 subtests (+0.0005 points)

Previous: `20261226T1820Z-wpt-macos-arm64-gh51988959265a1`, core `82b74d3a5`, 92.6914%. This run: core `82b74d3a5`, 92.6919% (the same commit: the difference is flakiness).
Tests that lost subtests: 4 (-4); that gained: 10 (+15). Page outcomes: ERROR -3, NO_RESULT -3, OK +8, STALL +2, TIMEOUT -4.

**Directories that fell** (2; the first 2)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| third_party/test262 | 54,042 | 46,588 | 46,586 | -2 |
| preload | 960 | 243 | 242 | -1 |

**Directories that rose** (4; the first 4)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| html/canvas | 7,235 | 4,108 | 4,116 | +8 |
| websockets | 2,389 | 1,257 | 1,260 | +3 |
| webrtc-stats | 338 | 0 | 2 | +2 |
| xhr | 2,388 | 1,869 | 1,870 | +1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 2 directories, the first 2)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| third_party/test262 | 3 | 3 |
| preload | 1 | 1 |

**Tests that lost most** (the first 4 of 4)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /preload/link-header-preload-nonce.html | 1 | 0 | 2 |
| /third_party/test262/test/intl402/Temporal/ZonedDateTime/prototype/since/leap-months-hebrew.test262.html | 1 | 0 | 1 |
| /third_party/test262/test/language/expressions/assignment/dstr/obj-prop-elem-target-memberexpr-optchain-prop-ref-init.test262.html | 1 | 0 | 1 |
| /third_party/test262/test/language/expressions/object/dstr/async-gen-meth-dflt-obj-ptrn-prop-id.test262.html | 1 | 0 | 1 |

