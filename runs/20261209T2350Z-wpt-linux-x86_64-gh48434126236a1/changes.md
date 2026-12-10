### Since the previous full run: +97 subtests (+0.0043 points)

Previous: `20261209T2257Z-wpt-linux-x86_64-gh48425644023a1`, core `b77ab6f31`, 93.5729%. This run: core `5c2979227`, 93.5772%; 3 commits between.
Tests that lost subtests: 1 (-3); that gained: 42 (+100). Page outcomes: CRASH -2, ERROR +7, OK +48, STALL +2, TIMEOUT -55.

**Directories that fell** (1; the first 1)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| fs | 1,123 | 1,008 | 1,005 | -3 |

**Directories that rose** (12; the first 12)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| content-security-policy | 4,829 | 3,067 | 3,128 | +61 |
| client-hints | 205 | 68 | 85 | +17 |
| clear-site-data | 59 | 10 | 19 | +9 |
| cookies | 1,298 | 756 | 759 | +3 |
| speculation-rules | 646 | 11 | 13 | +2 |
| webstorage | 1,293 | 1,252 | 1,254 | +2 |
| connection-allowlist | 370 | 88 | 89 | +1 |
| fetch | 13,329 | 9,029 | 9,030 | +1 |
| html/dom | 72,479 | 69,996 | 69,997 | +1 |
| html/semantics | 22,852 | 16,774 | 16,775 | +1 |
| mixed-content | 2,284 | 1,429 | 1,430 | +1 |
| secure-contexts | 86 | 18 | 19 | +1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 1 directories, the first 1)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| fs | 3 | 1 |

**Tests that lost most** (the first 1 of 1)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /fs/FileSystemBaseHandle-postMessage-windows.https.window.html | 3 | 0 | 3 |

**Commits between** (3)

- `b0db23919` Real-page survey: the seven live pages run on each release; search results pages measured; owner's three answers recorded (issue 1600)
- `484b658a3` CLAUDE.md: owner permission for work through the night of 2026-12-09
- `5c2979227` Issue 1549: CSP nonce hiding and one nonce slot; a popup's opener.postMessage reaches the page

