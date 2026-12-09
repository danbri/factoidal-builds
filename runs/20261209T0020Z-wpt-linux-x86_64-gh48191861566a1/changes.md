### Since the previous full run: +24 subtests (+0.0011 points)

Previous: `20261208T2322Z-wpt-linux-x86_64-gh48186044013a1`, core `7d35dbb5a`, 92.7705%. This run: core `894ce528a`, 92.7716%; 2 commits between.
Tests that lost subtests: 1 (-1); that gained: 11 (+25). Page outcomes: CRASH +1, OK -1, STALL -2, TIMEOUT +2.

**Directories that fell** (1; the first 1)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| html/dom | 72,479 | 69,941 | 69,940 | -1 |

**Directories that rose** (4; the first 4)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| html/semantics | 22,784 | 15,958 | 15,980 | +22 |
| html/editing | 956 | 554 | 555 | +1 |
| html/rendering | 11,730 | 10,165 | 10,166 | +1 |
| preload | 960 | 242 | 243 | +1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 1 directories, the first 1)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| html/dom | 1 | 1 |

**Tests that lost most** (the first 1 of 1)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /html/dom/documents/dom-tree-accessors/document.getElementsByName/document.getElementsByName-id.html | 1 | 0 | 1 |

**Commits between** (2)

- `f86ff9598` Dataflow inventory: name the new L4Factoidal/Agent directory (release 0.42.0 Lean gate)
- `894ce528a` Select: the selectedness setting algorithm as a Lean step after each DOM change (issue 1534)

