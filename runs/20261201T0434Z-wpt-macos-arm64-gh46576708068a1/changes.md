### Since the previous full run: +4 subtests (+0.0002 points)

Previous: `20261201T0012Z-wpt-macos-arm64-gh46543277949a1`, core `79361b6b8`, 92.8189%. This run: core `5ed35b39b`, 92.8191%; 8 commits between.
Tests that lost subtests: 1 (-1); that gained: 4 (+5). Page outcomes: CRASH -1, NO_RESULT -2, STALL +4, TIMEOUT -1.

**Directories that rose** (3; the first 3)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| webaudio | 5,873 | 3,649 | 3,651 | +2 |
| third_party/test262 | 53,838 | 46,416 | 46,417 | +1 |
| xhr | 2,344 | 1,832 | 1,833 | +1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 1 directories, the first 1)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| third_party/test262 | 1 | 1 |

**Tests that lost most** (the first 1 of 1)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /third_party/test262/test/language/expressions/dynamic-import/syntax/invalid/nested-do-while-no-new-call-expression.test262.html | 1 | 0 | 1 |

**Commits between** (8)

- `a9cedfe4d` Merge pull request #1262 from danbri/wip/1233-native-desktop-package
- `6c6d356db` Prepare Textnaut 0.1.6 with the Foafnaut 0.39.0 engines
- `fbe365f74` Merge pull request #1275 from danbri/wip/1233-textnaut-0.1.6
- `c3df70ce4` Default the macOS Foafnaut launcher to BubbleWrap
- `c6c33f8f6` Add the missing .claude/skills symlink for foafnaut-native-desktop
- `7835fc0b6` Keep the published status note within the paint budget
- `763d0e725` Regenerate the Foafnaut status demo page
- `5ed35b39b` Default the macOS Foafnaut launcher to BubbleWrap

