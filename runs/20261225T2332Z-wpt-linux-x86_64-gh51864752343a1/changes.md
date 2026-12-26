### Since the previous full run: -3 subtests (-0.0001 points)

Previous: `20261225T0803Z-wpt-linux-x86_64-gh51752056618a1`, core `7e814731c`, 93.5016%. This run: core `7e814731c`, 93.5014% (the same commit: the difference is flakiness).
Tests that lost subtests: 2 (-3); that gained: 0 (+0). Page outcomes: ERROR -1, OK +1.

**Directories that fell** (2; the first 2)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| webaudio | 5,884 | 3,853 | 3,851 | -2 |
| fetch | 13,334 | 9,030 | 9,029 | -1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 2 directories, the first 2)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| webaudio/the-audio-api | 2 | 1 |
| fetch/metadata | 1 | 1 |

**Tests that lost most** (the first 2 of 2)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /webaudio/the-audio-api/the-offlineaudiocontext-interface/offlineaudiocontext-detached-execution-context.html | 4 | 2 | 7 |
| /fetch/metadata/generated/element-script.https.sub.html | 19 | 18 | 37 |

