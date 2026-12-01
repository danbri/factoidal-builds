### Since the previous full run: +596 subtests (+0.0262 points)

Previous: `20261201T0411Z-wpt-linux-x86_64-gh46573889761a1`, core `5ed35b39b`, 92.7923%. This run: core `a171be547`, 92.8185%; 6 commits between.
Tests that lost subtests: 2 (-6); that gained: 2 (+602). Page outcomes: CRASH +1, OK +2, STALL -3.

**Directories that fell** (2; the first 2)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| html/infrastructure | 1,664 | 989 | 985 | -4 |
| webaudio | 5,873 | 3,651 | 3,649 | -2 |

**Directories that rose** (2; the first 2)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| html/dom | 72,478 | 69,335 | 69,936 | +601 |
| preload | 956 | 242 | 243 | +1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 2 directories, the first 2)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| html/infrastructure | 4 | 1 |
| webaudio/the-audio-api | 2 | 1 |

**Tests that lost most** (the first 2 of 2)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /html/infrastructure/urls/resolving-urls/query-encoding/navigation.sub.html?encoding=utf8 | 4 | 0 | 6 |
| /webaudio/the-audio-api/the-offlineaudiocontext-interface/offlineaudiocontext-detached-execution-context.html | 4 | 2 | 7 |

**Commits between** (6)

- `d96a36781` Use the default Mac command in native launcher recovery
- `e11d333b3` Use the default Mac command in native launcher recovery
- `58565103c` Let Lean write the native download Console entry
- `cc2fd4a00` Decide native download disposition from ordered headers in Lean
- `e497972cf` Return the Lean download effect with the final navigation reply
- `a171be547` Decide native download disposition and Console wording in Lean

