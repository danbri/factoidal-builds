### Since the previous full run: -3 subtests (-0.0001 points)

Previous: `20261227T0745Z-wpt-linux-x86_64-gh52076853339a1`, core `7e814731c`, 93.5015%. This run: core `7e814731c`, 93.5013% (the same commit: the difference is flakiness).
Tests that lost subtests: 2 (-6); that gained: 2 (+3). Page outcomes: unchanged.

**Directories that fell** (2; the first 2)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| shadow-dom | 14,798 | 14,190 | 14,185 | -5 |
| fetch | 13,334 | 9,030 | 9,029 | -1 |

**Directories that rose** (2; the first 2)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| webaudio | 5,884 | 3,851 | 3,853 | +2 |
| html/semantics | 22,936 | 16,814 | 16,815 | +1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 2 directories, the first 2)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| shadow-dom | 5 | 1 |
| fetch/metadata | 1 | 1 |

**Tests that lost most** (the first 2 of 2)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /shadow-dom/Document-caretPositionFromPoint.tentative.html | 7 | 2 | 14 |
| /fetch/metadata/generated/element-script.https.sub.html | 19 | 18 | 37 |

