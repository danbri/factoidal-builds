### Since the previous full run: -1 subtests (-0.0000 points)

Previous: `20261207T1241Z-wpt-linux-x86_64-gh47822631093a1`, core `e21288ff6`, 92.7799%. This run: core `a9923df54`, 92.7798%; 11 commits between.
Tests that lost subtests: 1 (-1); that gained: 0 (+0). Page outcomes: CRASH +1, STALL -2, TIMEOUT +1.

**Directories that fell** (1; the first 1)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| html/semantics | 22,767 | 15,773 | 15,772 | -1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 1 directories, the first 1)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| html/semantics | 1 | 1 |

**Tests that lost most** (the first 1 of 1)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /html/semantics/embedded-content/the-img-element/list-of-available-images-does-not-coalesce-in-flight-requests.sub.tentative.html | 1 | 0 | 1 |

**Commits between** (11)

- `c30718e7c` iOS fling decided in Lean; scroll tiles ahead of a fling made on worker tasks (issue 1473)
- `d965a84ca` Fling replay pacing; a tile task gets only the tile scene it reads (issue 1473)
- `93b495410` Record and skills: fling in Lean, tiles ahead on worker tasks (issue 1473)
- `80a3106f7` Foafnaut iOS: the long-press link menu is drawn by Lean (issue 1473)
- `9cb38e474` Tile tasks keep the page closure: the tile-scene variant measured slower (issue 1473)
- `e21689030` WebShell: touch menu checks inside the namespace (issue 1473)
- `f6525c39b` Merge remote-tracking branch 'origin/main' into wip/1473-lean-menu
- `7e40e5a7c` Merge remote-tracking branch 'origin/main' into wip/1473-fling
- `baddb3103` Merge remote-tracking branch 'origin/main' into wip/1473-fling
- `28b7a8063` Foafnaut iOS: the list of tabs is drawn by Lean (issue 1473)
- `a9923df54` Merge remote-tracking branch 'origin/main' into wip/1473-fling

