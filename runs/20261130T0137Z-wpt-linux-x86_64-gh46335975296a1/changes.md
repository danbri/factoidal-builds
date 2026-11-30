### Since the previous full run: -2 subtests (-0.0001 points)

Previous: `20261129T2126Z-wpt-linux-x86_64-gh46312184412a1`, core `92fc7ebec`, 92.8196%. This run: core `92fc7ebec`, 92.8195% (the same commit: the difference is flakiness).
Tests that lost subtests: 2 (-3); that gained: 1 (+1). Page outcomes: CRASH +1, OK -3, STALL +2.

**Directories that fell** (2; the first 2)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| referrer-policy | 8,815 | 5,754 | 5,752 | -2 |
| preload | 956 | 243 | 242 | -1 |

**Directories that rose** (1; the first 1)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| html/semantics | 22,558 | 15,746 | 15,747 | +1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 2 directories, the first 2)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| referrer-policy/4K+1 | 2 | 1 |
| preload | 1 | 1 |

**Tests that lost most** (the first 2 of 2)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /referrer-policy/4K+1/gen/top.http-rp/strict-origin-when-cross-origin/worker-classic.http.html | 2 | 0 | 2 |
| /preload/link-header-preload-nonce.html | 1 | 0 | 2 |

