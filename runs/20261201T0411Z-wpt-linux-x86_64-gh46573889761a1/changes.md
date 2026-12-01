### Since the previous full run: -598 subtests (-0.0263 points)

Previous: `20261201T0413Z-wpt-linux-x86_64-gh46574213220a1`, core `5ed35b39b`, 92.8186%. This run: core `5ed35b39b`, 92.7923% (the same commit: the difference is flakiness).
Tests that lost subtests: 2 (-602); that gained: 1 (+4). Page outcomes: CRASH -1, OK -1, STALL +1, TIMEOUT +1.

**Directories that fell** (2; the first 2)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| html/dom | 72,478 | 69,936 | 69,335 | -601 |
| html/semantics | 22,558 | 15,747 | 15,746 | -1 |

**Directories that rose** (1; the first 1)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| html/infrastructure | 1,664 | 985 | 989 | +4 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 2 directories, the first 2)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| html/dom | 601 | 1 |
| html/semantics | 1 | 1 |

**Tests that lost most** (the first 2 of 2)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /html/dom/aria-attribute-reflection-enumerated.tentative.html | 601 | 0 | 1,761 |
| /html/semantics/embedded-content/the-img-element/list-of-available-images-does-not-coalesce-in-flight-requests.sub.tentative.html | 1 | 0 | 1 |

