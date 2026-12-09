### Since the previous full run: +455 subtests (+0.0200 points)

Previous: `20261209T0205Z-wpt-linux-x86_64-gh48207753510a1`, core `8797af683`, 92.7988%. This run: core `35406141e`, 92.8187%; 19 commits between.
Tests that lost subtests: 8 (-14); that gained: 148 (+469). Page outcomes: CRASH +1, ERROR +35, OK +23, STALL +1, TIMEOUT -60.

**Directories that fell** (1; the first 1)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| connection-allowlist | 370 | 89 | 85 | -4 |

**Directories that rose** (21; the first 21)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| html/semantics | 22,784 | 16,283 | 16,458 | +175 |
| html/browsers | 3,327 | 802 | 923 | +121 |
| css/selectors | 6,269 | 5,783 | 5,831 | +48 |
| fetch | 13,329 | 8,833 | 8,869 | +36 |
| html/cross-origin-opener-policy | 658 | 5 | 21 | +16 |
| inert | 113 | 29 | 45 | +16 |
| html/syntax | 9,020 | 8,685 | 8,697 | +12 |
| client-hints | 205 | 59 | 68 | +9 |
| html/cross-origin-embedder-policy | 603 | 127 | 133 | +6 |
| cookies | 1,298 | 662 | 665 | +3 |
| css/css-ui | 2,422 | 2,244 | 2,247 | +3 |
| html/infrastructure | 1,664 | 999 | 1,002 | +3 |
| content-security-policy | 4,802 | 2,504 | 2,506 | +2 |
| service-workers | 3,269 | 1,399 | 1,401 | +2 |
| custom-elements | 4,985 | 3,833 | 3,834 | +1 |
| dom/nodes | 16,261 | 15,513 | 15,514 | +1 |
| html/document-isolation-policy | 328 | 4 | 5 | +1 |
| html/editing | 956 | 694 | 695 | +1 |
| html/rendering | 11,730 | 10,166 | 10,167 | +1 |
| html/webappapis | 3,694 | 3,103 | 3,104 | +1 |
| preload | 960 | 242 | 243 | +1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 4 directories, the first 4)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| html/semantics | 6 | 3 |
| connection-allowlist/tentative | 4 | 1 |
| html/browsers | 2 | 2 |
| html/cross-origin-embedder-policy | 2 | 2 |

**Tests that lost most** (the first 8 of 8)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /connection-allowlist/tentative/navigation-window-open.sub.window.html | 6 | 2 | 9 |
| /html/semantics/embedded-content/the-iframe-element/iframe_sandbox_window_open_download_block_downloads.tentative.html | 3 | 0 | 3 |
| /html/semantics/the-button-element/command-and-commandfor/button-event-dispatch.html | 48 | 46 | 57 |
| /html/browsers/sandboxing/sandbox-disallow-popups.html | 1 | 0 | 1 |
| /html/browsers/sandboxing/sandbox-popup-inherits-script-blocking.html | 1 | 0 | 1 |
| /html/cross-origin-embedder-policy/credentialless/iframe-coep-credentialless.https.window.html?1-4 | 3 | 2 | 4 |
| /html/cross-origin-embedder-policy/credentialless/iframe-coep-require-corp.https.window.html?1-4 | 3 | 2 | 4 |
| /html/semantics/popovers/popover-light-dismiss-command-edge-cases.html | 9 | 8 | 11 |

**Commits between** (19)

- `2086d47b6` window.open and user activation consumption: decisions in Lean (issue 1538)
- `58427d5de` DataTransfer in Lean; file entries from input.files (issues 1532, 1530)
- `19e80edf8` Modal inertness in Lean (issue 1531): the modal dialog that blocks its document (state bit 64), inert nodes take no focus, no sequential foc
- `8f50a9fd8` Top layer paint order for modal dialogs (topLayerKey); state round trip guard to the 128 bound (issue 1531)
- `791b97058` Issue 1531 expected failures after modal inertness: 15 now pass, 2 new in dialog-popover-closedby-complex (65 left)
- `aa9e2e0cb` CLAUDE.md: owner 2026-12-09, largest failing WPT directories next; forms continue for shared engine causes (issue 1546)
- `d86df6e9c` CLAUDE.md: owner 2026-12-09 on WebCrypto and the December 2026 cryptography announcements
- `7aef7dc57` Risk register: classical public-key algorithms of page WebCrypto and the December 2026 reports (issue 1551)
- `775af8ad9` A hit under a blocking modal dialog targets the dialog (its ::backdrop), issue 1531; WPT not yet measured
- `7d06afa65` Issue 1531 expected failures after the backdrop hit target: 5 now pass; record 1 dialog and 5 popover losses (67 left)
- `55d3ddfac` Select: appearance base-select, selectedcontent, the picker open state and :open (issue 1534)
- `20692fad8` Forms: details exclusivity and toggle events; button Auto type state; :focus-visible UA outline; user validity (issues 1543, 1544, 1545)
- `8f1513d48` foafnaut skill: element state bit allocation and the reflected setter fast path (issues 1545, 1546)
- `2f3fb125d` UA sheet: display block only for dialog[open], so a closed dialog popover stays hidden (issue 1531); WPT not yet measured
- `5a0c01318` Issue 1531 expected failures after the dialog[open] UA rule: 6 now pass (61 left)
- `7086f85b8` CLAUDE.md, foafnaut-android: owner 2026-12-09, libcrux approved; moto volume 0 from 21:00 to 06:00 UK time
- `63ad39d8a` Vendor libcrux ML-KEM C (tag libcrux-ml-kem-v0.0.12) with its C boundary and NIST known-answer test, 200 of 200 (issue 1551)
- `89f605657` Valgrind constant-time check of libcrux ML-KEM encapsulation and decapsulation: 0 errors, control 128 (issue 1551)
- `35406141e` iOS/Android view host: a page form's host action is no longer dropped (pod token not saved in the Keychain)

