### Since the previous full run: +192 subtests (+0.0084 points)

Previous: `20261209T0018Z-wpt-linux-x86_64-gh48194789657a1`, core `894ce528a`, 92.7715%. This run: core `82b74d3a5`, 92.7799%; 6 commits between.
Tests that lost subtests: 3 (-3); that gained: 43 (+195). Page outcomes: ERROR -26, OK +14, STALL -1, TIMEOUT +13.

**Directories that fell** (1; the first 1)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| xhr | 2,387 | 1,871 | 1,870 | -1 |

**Directories that rose** (9; the first 9)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| html/semantics | 22,784 | 15,979 | 16,133 | +154 |
| html/user-activation | 114 | 5 | 22 | +17 |
| html/dom | 72,479 | 69,941 | 69,955 | +14 |
| html/browsers | 3,327 | 800 | 802 | +2 |
| html/document-isolation-policy | 328 | 2 | 4 | +2 |
| html/cross-origin-embedder-policy | 603 | 126 | 127 | +1 |
| html/editing | 956 | 554 | 555 | +1 |
| preload | 960 | 242 | 243 | +1 |
| webidl | 838 | 652 | 653 | +1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 2 directories, the first 2)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| html/dom | 2 | 2 |
| xhr | 1 | 1 |

**Tests that lost most** (the first 3 of 3)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /html/dom/documents/dom-tree-accessors/document.getElementsByName/document.getElementsByName-id.html | 1 | 0 | 1 |
| /html/dom/elements/global-attributes/dir-auto-form-associated.window.html | 16 | 15 | 22 |
| /xhr/xmlhttprequest-sync-default-permissions-policy.tentative.sub.html | 2 | 1 | 5 |

**Commits between** (6)

- `94a3b6e91` Forms: showPicker() with user activation in Lean; textarea raw value and dirty value flag (issue 1533)
- `6d18a4c3c` Forms: setRangeText on a textarea sets the raw value, not the DOM; MessageEventInit userActivation (issue 1533)
- `b03246e21` Select: pick an option from a key in a focused select, with input and change (issue 1534)
- `29360ca7c` Forms: target _blank opens a navigable in the session; rel noopener, noreferrer, opener in Lean (issue 1536)
- `e1cc533fe` Native desktop: load the frame navigations that Lean gives (issue 1537)
- `82b74d3a5` iOS view host: expected failure for frame navigations (issue 1537)

