### Since the previous full run: +431 subtests (+0.0189 points)

Previous: `20261209T0114Z-wpt-linux-x86_64-gh48202119246a1`, core `82b74d3a5`, 92.7799%. This run: core `8797af683`, 92.7988%; 11 commits between.
Tests that lost subtests: 7 (-9); that gained: 244 (+440). Page outcomes: ERROR -2, OK +22, TIMEOUT -20.

**Directories that fell** (1; the first 1)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| preload | 960 | 243 | 242 | -1 |

**Directories that rose** (14; the first 14)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| html/semantics | 22,784 | 16,133 | 16,283 | +150 |
| html/editing | 956 | 555 | 694 | +139 |
| close-watcher | 100 | 0 | 91 | +91 |
| shadow-dom | 14,773 | 14,161 | 14,181 | +20 |
| html/dom | 72,479 | 69,955 | 69,968 | +13 |
| html/interaction | 844 | 397 | 406 | +9 |
| css/selectors | 6,269 | 5,781 | 5,783 | +2 |
| mathml | 4,678 | 1,587 | 1,589 | +2 |
| focus | 55 | 5 | 6 | +1 |
| html/rendering | 11,730 | 10,165 | 10,166 | +1 |
| html/webappapis | 3,694 | 3,102 | 3,103 | +1 |
| navigation-api | 626 | 1 | 2 | +1 |
| pointerevents | 2,779 | 1,528 | 1,529 | +1 |
| uievents | 499 | 402 | 403 | +1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 3 directories, the first 3)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| html/semantics | 7 | 5 |
| html/editing | 1 | 1 |
| preload | 1 | 1 |

**Tests that lost most** (the first 7 of 7)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /html/semantics/popovers/popover-attribute-basic.html | 248 | 246 | 249 |
| /html/semantics/popovers/popover-shadowhost-focus.html | 2 | 0 | 4 |
| /html/editing/dnd/platform/mousedown-drag-select-input-display-change.html | 1 | 0 | 3 |
| /html/semantics/popovers/popover-attribute-all-elements.html | 1,082 | 1,081 | 1,101 |
| /html/semantics/popovers/popover-top-layer-combinations.html | 1 | 0 | 5 |
| /html/semantics/scripting-1/the-script-element/execution-timing/150-noimport.html | 1 | 0 | 1 |
| /preload/link-header-preload-nonce.html | 1 | 0 | 2 |

**Commits between** (11)

- `e903c9856` Select: indexed properties of a select (select[i] and its setter), issue 1534
- `0655a9904` Tutorial: give an agent access to one file; record, skill and changelog of the Workload Authorization Grant (issue 1535)
- `1e49bf1d7` Panic-site ratchet: L4Factoidal.HTTP 14 to 13, total 1275 (the check was red on main since an earlier change removed one site)
- `7d50fc43e` Dialog and close watcher decisions in Lean (issue 1531): closed-by state, focusing steps, light dismiss, close watcher manager (not wired ye
- `4b76af08f` Dialog closedBy, close watchers, Esc close request, light dismiss, CloseWatcher, autofocus, focus fixup (issue 1531): wired through node_que
- `4707f755c` Dialog UA rules (HTML §15.3), close(null), focus fixup removed, WPT expected-failure checker (issue 1531)
- `485686a5d` Rendering tests: 24 UA rules; an open dialog is a block (issue 1531)
- `61c8632bd` WPT expected failures of issue 1531 (78 subtests: top layer, modal inertness, focus fixup, autofocus, centring in frames) and the convention
- `da9f9a9e6` Foafnaut: drag and drop from pointer input (HTML §6.11.5), issue 1532
- `ad63b6f8e` Drag and drop (issue 1532): keep the session after a canceled dragstart; keep the drop operation at dragend; img and link data; no drag from
- `8797af683` Select: a press on a list box picks the option under the pointer (issue 1534)

