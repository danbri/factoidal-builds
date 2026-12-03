### Since the previous full run: -61 subtests (-0.0027 points)

Previous: `20261203T1354Z-wpt-linux-x86_64-gh47120752135a1`, core `881d37351`, 92.7834%. This run: core `881d37351`, 92.7808% (the same commit: the difference is flakiness).
Tests that lost subtests: 1 (-63); that gained: 2 (+2). Page outcomes: unchanged.

**Directories that fell** (1; the first 1)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| wasm/core | 188,514 | 188,295 | 188,232 | -63 |

**Directories that rose** (2; the first 2)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| preload | 956 | 242 | 243 | +1 |
| third_party/test262 | 53,866 | 46,432 | 46,433 | +1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 1 directories, the first 1)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| wasm/core | 63 | 1 |

**Tests that lost most** (the first 1 of 1)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /wasm/core/simd/simd_store64_lane.wast.js.html | 63 | 0 | 63 |

