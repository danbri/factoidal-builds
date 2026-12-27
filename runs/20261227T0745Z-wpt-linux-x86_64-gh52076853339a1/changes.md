### Since the previous full run: -3 subtests (-0.0001 points)

Previous: `20261226T2259Z-wpt-linux-x86_64-gh52021631530a1`, core `7e814731c`, 93.5016%. This run: core `7e814731c`, 93.5015% (the same commit: the difference is flakiness).
Tests that lost subtests: 2 (-3); that gained: 0 (+0). Page outcomes: CRASH +1, ERROR -1, STALL -1, TIMEOUT +1.

**Directories that fell** (2; the first 2)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| webaudio | 5,884 | 3,853 | 3,851 | -2 |
| html/semantics | 22,936 | 16,815 | 16,814 | -1 |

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

