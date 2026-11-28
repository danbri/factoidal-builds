### Since the previous full run: +2 subtests (+0.0001 points)

Previous: `20261128T1157Z-wpt-macos-arm64-gh46142310707a1`, core `bd0d78dd1`, 92.8198%. This run: core `92fc7ebec`, 92.8199%; 2 commits between.
Tests that lost subtests: 1 (-1); that gained: 2 (+3). Page outcomes: NO_RESULT +1, OK +3, STALL +1, TIMEOUT -5.

**Directories that fell** (1; the first 1)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| html/canvas | 6,311 | 3,731 | 3,730 | -1 |

**Directories that rose** (2; the first 2)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| webaudio | 5,873 | 3,649 | 3,651 | +2 |
| preload | 956 | 242 | 243 | +1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 1 directories, the first 1)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| html/canvas | 1 | 1 |

**Tests that lost most** (the first 1 of 1)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /html/canvas/offscreen/manual/filter/offscreencanvas.filter.html | 1 | 0 | 1 |

**Commits between** (2)

- `59f9aad51` Exercise Foafnaut native engine sessions from Rust (#1233)
- `92fc7ebec` Merge pull request #1244 from danbri/wip/1233-native-desktop

