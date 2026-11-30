### Since the previous full run: -49 subtests (-0.0022 points)

Previous: `20261130T0137Z-wpt-linux-x86_64-gh46335975296a1`, core `92fc7ebec`, 92.8195%. This run: core `92fc7ebec`, 92.8173% (the same commit: the difference is flakiness).
Tests that lost subtests: 2 (-51); that gained: 1 (+2). Page outcomes: OK +1, TIMEOUT -1.

**Directories that fell** (2; the first 2)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| streams | 5,800 | 5,584 | 5,545 | -39 |
| referrer-policy | 8,815 | 5,752 | 5,742 | -10 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 2 directories, the first 2)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| streams/readable-streams | 39 | 1 |
| referrer-policy/gen | 12 | 1 |

**Tests that lost most** (the first 2 of 2)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /streams/readable-streams/general.any.html | 39 | 0 | 39 |
| /referrer-policy/gen/iframe.http-rp/strict-origin/script-tag.http.html | 12 | 0 | 12 |

