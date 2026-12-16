### Since the previous full run: -247 subtests (-0.0108 points)

Previous: `20261215T1058Z-wpt-macos-arm64-gh49524235465a1`, core `82b74d3a5`, 92.7122%. This run: core `82b74d3a5`, 92.7014% (the same commit: the difference is flakiness).
Tests that lost subtests: 5 (-248); that gained: 1 (+1). Page outcomes: CRASH -1, ERROR +4, OK -6, STALL +3.

**Directories that fell** (3; the first 3)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| wasm/jsapi | 2,559 | 2,074 | 1,830 | -244 |
| wasm/webapi | 1,078 | 1,026 | 1,024 | -2 |
| third_party/test262 | 53,871 | 46,432 | 46,431 | -1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 3 directories, the first 3)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| wasm/jsapi | 244 | 2 |
| third_party/test262 | 2 | 2 |
| wasm/webapi | 2 | 1 |

**Tests that lost most** (the first 5 of 5)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /wasm/jsapi/constructor/instantiate-bad-imports.any.worker.html | 212 | 0 | 212 |
| /wasm/jsapi/table/get-set.any.worker.html | 32 | 0 | 32 |
| /wasm/webapi/instantiateStreaming-omitted-imports.any.worker.html | 2 | 0 | 2 |
| /third_party/test262/test/built-ins/Array/prototype/filter/15.4.4.20-4-2.test262.html | 1 | 0 | 1 |
| /third_party/test262/test/language/statements/for-await-of/async-gen-dstr-const-async-obj-ptrn-id-trailing-comma.test262.html | 1 | 0 | 1 |

