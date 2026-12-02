### Since the previous full run: +598 subtests (+0.0263 points)

Previous: `20261202T1158Z-wpt-linux-x86_64-gh46876445246a1`, core `9a6380504`, 92.7924%. This run: core `9a6380504`, 92.8187% (the same commit: the difference is flakiness).
Tests that lost subtests: 2 (-3); that gained: 1 (+601). Page outcomes: ERROR -1, STALL +2, TIMEOUT -1.

**Directories that fell** (2; the first 2)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| webaudio | 5,873 | 3,651 | 3,649 | -2 |
| html/semantics | 22,558 | 15,747 | 15,746 | -1 |

**Directories that rose** (1; the first 1)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| html/dom | 72,478 | 69,335 | 69,936 | +601 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 2 directories, the first 2)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| webaudio/the-audio-api | 2 | 1 |
| html/semantics | 1 | 1 |

**Tests that lost most** (the first 2 of 2)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /webaudio/the-audio-api/the-offlineaudiocontext-interface/offlineaudiocontext-detached-execution-context.html | 4 | 2 | 7 |
| /html/semantics/embedded-content/the-img-element/list-of-available-images-does-not-coalesce-in-flight-requests.sub.tentative.html | 1 | 0 | 1 |

