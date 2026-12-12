### Since the previous full run: +18,486 subtests (+0.8105 points)

Previous: `20261212T0645Z-wpt-linux-x86_64-gh48943239369a1`, core `82b74d3a5`, 92.7501%. This run: core `7e814731c`, 93.5606%; 236 commits between.
Tests that lost subtests: 41 (-610); that gained: 4,451 (+19,096). Page outcomes: CRASH -1, ERROR -318, OK +760, STALL -3, TIMEOUT -438.

**Directories that fell** (6; the first 6)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| css/css-text | 5,895 | 4,479 | 3,931 | -548 |
| encoding/streams | 500 | 463 | 451 | -12 |
| density-size-correction | 6 | 5 | 0 | -5 |
| html-aam | 1,016 | 856 | 852 | -4 |
| css/css-view-transitions | 1,481 | 1,147 | 1,145 | -2 |
| trusted-types | 3,762 | 2,743 | 2,742 | -1 |

**Directories that rose** (93; the first 40)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| third_party/test262 | 53,871 | 46,433 | 49,023 | +2,590 |
| webdriver | 10,677 | 889 | 3,272 | +2,383 |
| mathml | 4,678 | 1,587 | 3,580 | +1,993 |
| referrer-policy | 8,815 | 5,744 | 7,600 | +1,856 |
| editing/other | 16,742 | 13,799 | 15,597 | +1,798 |
| css/css-values | 10,538 | 6,287 | 8,029 | +1,742 |
| WebCryptoAPI/modern-algos | 14,348 | 7,192 | 8,390 | +1,198 |
| html/canvas | 6,458 | 3,725 | 4,652 | +927 |
| content-security-policy | 4,859 | 2,504 | 3,138 | +634 |
| WebCryptoAPI/derive_bits_keys | 24,918 | 21,026 | 21,654 | +628 |
| WebCryptoAPI/encrypt_decrypt | 2,938 | 370 | 994 | +624 |
| html/semantics | 22,852 | 16,162 | 16,771 | +609 |
| WebCryptoAPI/generateKey | 11,562 | 8,982 | 9,366 | +384 |
| fetch | 13,334 | 8,832 | 9,030 | +198 |
| html/rendering | 11,730 | 10,166 | 10,320 | +154 |
| html/editing | 956 | 554 | 696 | +142 |
| html/browsers | 3,327 | 802 | 938 | +136 |
| mixed-content | 2,284 | 1,319 | 1,430 | +111 |
| cookies | 1,298 | 662 | 759 | +97 |
| close-watcher | 100 | 0 | 91 | +91 |
| WebCryptoAPI/import_export | 10,642 | 9,538 | 9,618 | +80 |
| css/selectors | 6,334 | 5,842 | 5,892 | +50 |
| html/dom | 72,486 | 69,959 | 70,000 | +41 |
| import-maps | 396 | 17 | 58 | +41 |
| selection/(root) | 33,921 | 33,664 | 33,704 | +40 |
| html/cross-origin-embedder-policy | 608 | 127 | 165 | +38 |
| IndexedDB | 5,918 | 5,569 | 5,605 | +36 |
| css/css-font-loading | 251 | 43 | 72 | +29 |
| client-hints | 205 | 59 | 85 | +26 |
| x-frame-options | 164 | 69 | 94 | +25 |
| shadow-dom | 14,789 | 14,161 | 14,183 | +22 |
| worklets | 286 | 0 | 21 | +21 |
| imagebitmap-renderingcontext | 20 | 1 | 19 | +18 |
| clear-site-data | 59 | 2 | 19 | +17 |
| html/infrastructure | 1,664 | 999 | 1,016 | +17 |
| html/cross-origin-opener-policy | 654 | 5 | 21 | +16 |
| inert | 113 | 29 | 45 | +16 |
| webcodecs | 4,722 | 3,181 | 3,196 | +15 |
| css/cssom-view | 2,726 | 1,565 | 1,579 | +14 |
| speculation-rules | 646 | 0 | 13 | +13 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 15 directories, the first 15)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| css/css-text | 550 | 6 |
| third_party/test262 | 13 | 13 |
| encoding/streams | 12 | 1 |
| html/semantics | 7 | 4 |
| connection-allowlist/tentative | 5 | 3 |
| density-size-correction | 5 | 1 |
| html-aam/accname-computation-by-element | 4 | 1 |
| html/browsers | 4 | 3 |
| css/css-view-transitions | 2 | 2 |
| html/cross-origin-embedder-policy | 2 | 2 |
| webaudio/the-audio-api | 2 | 1 |
| html/anonymous-iframe | 1 | 1 |
| import-maps/csp | 1 | 1 |
| trusted-types | 1 | 1 |
| uievents/click | 1 | 1 |

**Tests that lost most** (the first 40 of 41)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /css/css-text/text-spacing-trim/text-spacing-trim-combinations-001.html?class=htb&test=CO:FH | 140 | 0 | 140 |
| /css/css-text/text-spacing-trim/text-spacing-trim-combinations-001.html?class=vrl&test=CO:FH | 140 | 0 | 140 |
| /css/css-text/text-spacing-trim/text-spacing-trim-combinations-001.html?class=htb&test=OO:FH | 100 | 0 | 100 |
| /css/css-text/text-spacing-trim/text-spacing-trim-combinations-001.html?class=vrl&test=OO:FH | 100 | 0 | 100 |
| /css/css-text/text-spacing-trim/text-spacing-trim-combinations-001.html?class=htb&test=MO:FH | 40 | 0 | 40 |
| /css/css-text/text-spacing-trim/text-spacing-trim-combinations-001.html?class=vrl&test=MO:FH | 30 | 0 | 30 |
| /encoding/streams/realms.window.html | 12 | 0 | 12 |
| /density-size-correction/density-corrected-image-in-canvas.html | 5 | 0 | 5 |
| /html-aam/accname-computation-by-element/phrasing-elements.html | 135 | 131 | 135 |
| /connection-allowlist/tentative/navigation-redirect-block.sub.window.html | 2 | 0 | 3 |
| /connection-allowlist/tentative/navigation-redirect-default.sub.window.html | 2 | 0 | 3 |
| /html/browsers/windows/nested-browsing-contexts/window-top.html | 3 | 1 | 3 |
| /html/semantics/forms/the-select-element/customizable-select/selectedcontent-parser-removal-csp-strict-dynamic.html | 4 | 2 | 8 |
| /html/semantics/popovers/popover-shadowhost-focus.html | 2 | 0 | 4 |
| /html/semantics/the-button-element/command-and-commandfor/button-event-dispatch.html | 48 | 46 | 57 |
| /webaudio/the-audio-api/the-offlineaudiocontext-interface/offlineaudiocontext-detached-execution-context.html | 4 | 2 | 7 |
| /connection-allowlist/tentative/navigation-window-open.sub.window.html | 6 | 5 | 9 |
| /css/css-view-transitions/navigation/prerender-removed-during-navigation.html | 1 | 0 | 1 |
| /css/css-view-transitions/navigation/transition-to-prerender.html | 1 | 0 | 1 |
| /html/anonymous-iframe/embedding.tentative.https.window.html?11-11 | 1 | 0 | 1 |
| /html/browsers/sandboxing/sandbox-disallow-popups.html | 1 | 0 | 1 |
| /html/browsers/sandboxing/sandbox-popup-inherits-script-blocking.html | 1 | 0 | 1 |
| /html/cross-origin-embedder-policy/credentialless/iframe-coep-credentialless.https.window.html?1-4 | 3 | 2 | 4 |
| /html/cross-origin-embedder-policy/credentialless/iframe-coep-require-corp.https.window.html?1-4 | 3 | 2 | 4 |
| /html/semantics/popovers/popover-light-dismiss-command-edge-cases.html | 9 | 8 | 11 |
| /import-maps/csp/applied-to-target-dynamic.sub.html | 1 | 0 | 2 |
| /third_party/test262/test/built-ins/Function/prototype/toString/arrow-function.test262.html | 1 | 0 | 1 |
| /third_party/test262/test/built-ins/Function/prototype/toString/async-arrow-function.test262.html | 1 | 0 | 1 |
| /third_party/test262/test/built-ins/Object/defineProperty/15.2.3.6-4-611.test262.html | 1 | 0 | 1 |
| /third_party/test262/test/built-ins/Reflect/get/get.test262.html | 1 | 0 | 1 |
| /third_party/test262/test/built-ins/Reflect/prop-desc.test262.html | 1 | 0 | 1 |
| /third_party/test262/test/built-ins/Temporal/PlainMonthDay/from/fields-string.test262.html | 1 | 0 | 1 |
| /third_party/test262/test/built-ins/Temporal/PlainMonthDay/prototype/equals/argument-string-invalid.test262.html | 1 | 0 | 1 |
| /third_party/test262/test/built-ins/TypedArray/prototype/sort/sort-tonumber.test262.html | 1 | 0 | 1 |
| /third_party/test262/test/intl402/Temporal/PlainMonthDay/from/dont-calculate-month-info-for-out-of-range-year.test262.html | 1 | 0 | 1 |
| /third_party/test262/test/intl402/Temporal/PlainYearMonth/from/extreme-unsupported-dates.test262.html | 1 | 0 | 1 |
| /third_party/test262/test/language/module-code/source-phase-import/import-source.test262.html | 1 | 0 | 1 |
| /third_party/test262/test/staging/sm/String/internalUsage.test262.html | 1 | 0 | 1 |
| /third_party/test262/test/staging/sm/extensions/quote-string-for-nul-character.test262.html | 1 | 0 | 1 |
| /trusted-types/script-enforcement-016.html | 1 | 0 | 1 |

**Commits between** (236)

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
- `a1f98a078` WebDriver classic in Lean: execute async, actions, click, clear, send keys, cookies, prompts, windows, frames, history (issue 1547)
- `346a7f0ea` iOS/Android view host: idle records give the time and the wake reason (issue 1553)
- `9e295a8cd` iOS/Android async host: a display tick posts an engine tick only when one is wanted (issue 1553)
- `8f335886e` Sandboxed downloads flag for navigation responses (issue 1542), work in progress
- `6959e9e1e` foafnaut-ios skill: trap, a dropped frame loop answer loses the host action (pod token not kept)
- `6a7947749` Settings: the pod token field shows a fixed mask when a token is saved (issue 1555)
- `bee705ebe` iOS: paste key above the keyboard and paste with no prompt from system controls (issue 1555)
- `3aa59bc86` Android: paste key above the soft keyboard (issue 1555)
- `11ec7ae4b` BubblePopJS: Function.prototype.toString gives the source text (issue 1556)
- `f2d035e31` import() in page scripts and module scripts in frames (issues 1170, 1548)
- `6ad015a9a` Window postMessage detaches transferred ArrayBuffers (issue 1548)
- `ca2c69210` calc-size() in layout and animation (issue 1550): Length.calcSize, block width and height with calc-size over auto or a content keyword, int
- `c7b044402` calc-size() (issue 1550): nonNegative_range excludes calc-size values (hypothesis hc, documented), calc-size in add and lerpKind only for si
- `22d5a7b8f` calc-size() (issue 1550): a keyword next to calc-size() interpolates as calc-size(keyword, size); a percentage basis is calc-size(100%, scal
- `08ff33900` Sound setting "Sound: on/off" in Lean, in Settings on every platform (issue 1528)
- `479b42ee7` Android sound output through AAudio, built by default (issue 1528, stage 2b)
- `d38a62261` Test: "Sound: off" gives silence at the audio sink; records name the setting (issue 1528)
- `fe19ac526` getComputedStyle: margins with a percentage part and the aspect-ratio of width and height attributes (issue 1559)
- `6a99900b0` CLAUDE.md: owner 2026-12-09, portfolio of what Foafnaut can do is the new priority
- `efd52a8b0` Editing: a join keeps only author white-space; a moved line that is one inline element takes the style itself (issue 1558)
- `a82f7d493` WebDriver: input parse limits, timeouts, references, clicks in frames, navigation by click (issue 1547)
- `90ccb3990` Design record: Rust verification tools and their connection to Lean and Rocq (survey, 2026-12-09)
- `dd4f18e55` Design record: when the phone apps sync with the pod (issue 1500)
- `193017b1d` Sophia oracle: pin Sophia 0.10.0, inventory of standards in both, external-code record (issue 1563)
- `8dce838e4` Sophia oracle: runner that writes one JSON line per W3C test (issue 1563)
- `d877238e3` Sophia differential: join of expected, Lean and Sophia outcomes (issue 1563)
- `29c150bd0` Sophia differential: results 2026-12-09, expected Lean failure, skill entry (issues 1563, 1565)
- `ec8b784ca` Sophia differential: one command, gate on new only-Factoidal-wrong cases (issue 1563)
- `3a9b91973` Temporal: twelve calendars other than ISO 8601, in Lean (issue 1548)
- `3ced6593b` WebDriver: dialogs at page load, stale references, closed frames, location navigation (issue 1547)
- `c5695da18` Canvas (issue 1557): ImageBitmap and ImageData are serializable (structured clone); SVG images draw on a canvas at their natural size; WPT n
- `03dfd2d43` Canvas (issue 1557): FontFace and script font faces for canvas text; images that a script loads draw on a canvas (engine keeps image answers
- `74bacd7fa` UA style: appearance auto for form controls, the hidden elements, embed[hidden], hr, form in table parts (issue 1559)
- `cc79def56` Showcase: a card at the top of the new tab page, and pages held by the engine at foafnaut://showcase/NAME (issue 1562)
- `a1738c639` Showcase record: the measured size of the XForms page (+529,816 B) and of the landing (+90,792 B) (issue 1562)
- `a8e457f3a` CLAUDE.md: owner 2026-12-09, XForms size budget raise and RDFC-1.0 low default step limit
- `c8a53f17e` iOS async host: timer wake for a due pod sync or feed check (issue 1553)
- `c1d467b43` Portfolio as pages of the project site, not copies in the app (owner, 2026-12-09; issue 1562)
- `dc883a5be` iOS/Android view host: tick until the first frame is presented; retry a failed render (issue 1553)
- `bdeaae0c6` CLAUDE.md: owner 2026-12-09, mobile text size scale and default from screenshots (issue 1568)
- `fdff9e509` portfolio.html is a demo list, not the portfolio: title, Hub link and new tab link renamed (owner, 2026-12-09: the portfolio is new work, is
- `6f2c3bbd8` CLAUDE.md: owner 2026-12-09, portfolio: do not over-push RDF, no security or crypto claims
- `02f31d193` CLAUDE.md: owner 2026-12-09, portfolio pages show no numbers
- `e410a8637` Portfolio design record: demos in order, each with one claim and its evidence (issue 1570)
- `ab1bf09ca` RDFC-1.0: low default limit of Hash N-Degree Quads calls on every shipped surface (issue 1565)
- `2d086269f` createImageBitmap: resizeWidth or resizeHeight 0 rejects with InvalidStateError (issue 1557); WPT not yet measured
- `b53631e52` getContext (issue 1557): 2D settings read once in WebIDL order, and converted before the context mode is checked (element and OffscreenCanva
- `5ea310f49` FontFace and self.fonts in worker scopes (CSS Font Loading 3 §2.5, issue 1557); a face's url resolves against the worker's URL; WPT not yet 
- `9550d6645` img: a request started before the window's load event delays it, connected or not (HTML 4.8.4.3, issue 1557); WPT not yet measured
- `1dc70f6a5` Portfolio 1.1: the WPT score page, style sheet, cover page, evidence and check tools (issue 1570)

