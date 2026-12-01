### Since the previous full run: +112 subtests (+0.0049 points)

Previous: `20261201T1044Z-wpt-linux-x86_64-gh46625878337a1`, core `937aabdcc`, 92.8136%. This run: core `3c589d405`, 92.8185%; 8 commits between.
Tests that lost subtests: 1 (-1); that gained: 6 (+113). Page outcomes: OK +3, STALL -4, TIMEOUT +1.

**Directories that fell** (1; the first 1)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| preload | 956 | 243 | 242 | -1 |

**Directories that rose** (3; the first 3)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| sanitizer-api | 3,839 | 2,530 | 2,639 | +109 |
| third_party/test262 | 53,838 | 46,415 | 46,418 | +3 |
| html/syntax | 9,013 | 8,684 | 8,685 | +1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 1 directories, the first 1)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| preload | 1 | 1 |

**Tests that lost most** (the first 1 of 1)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /preload/link-header-preload-nonce.html | 1 | 0 | 2 |

**Commits between** (8)

- `c5693088e` Prefer the managed Apple Silicon engine in Textnaut
- `35416b1aa` Pin Textnaut 0.1.7 to the Foafnaut 0.40.0 engines
- `03e10e53f` Record the Foafnaut 0.40.0 publication and installed checks
- `e755669af` Set acceptance checks for the 44 open Foafnaut parity items
- `e226961df` Describe the BubblePopKitView embedding contract
- `0fd9e1fd8` Restore Foafnaut’s bundled start page through Lean
- `adcd02dff` Remove the Deno path from the Foafnaut npm launcher
- `3c589d405` Merge pull request #1335 from danbri/wip/1233-bundled-start-page

