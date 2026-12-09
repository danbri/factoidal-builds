### Since the previous full run: +816 subtests (+0.0358 points)

Previous: `20261209T1720Z-wpt-linux-x86_64-gh48360308218a1`, core `25078f3df`, 93.4506%. This run: core `c99e0e710`, 93.4864%; 28 commits between.
Tests that lost subtests: 16 (-574); that gained: 515 (+1,390). Page outcomes: CRASH -2, ERROR -224, OK +512, TIMEOUT -286.

**Directories that fell** (4; the first 4)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| css/css-text | 5,893 | 4,479 | 3,931 | -548 |
| encoding/streams | 484 | 447 | 435 | -12 |
| css/css-view-transitions | 1,481 | 1,147 | 1,145 | -2 |
| trusted-types | 3,762 | 2,743 | 2,742 | -1 |

**Directories that rose** (38; the first 38)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| referrer-policy | 8,815 | 6,946 | 7,600 | +654 |
| html/semantics | 22,852 | 16,540 | 16,775 | +235 |
| content-security-policy | 4,829 | 2,952 | 3,067 | +115 |
| third_party/test262 | 53,871 | 48,800 | 48,911 | +111 |
| fetch | 13,329 | 8,945 | 9,029 | +84 |
| import-maps | 396 | 18 | 58 | +40 |
| x-frame-options | 157 | 69 | 94 | +25 |
| css/cssom-view | 2,726 | 1,565 | 1,579 | +14 |
| speculation-rules | 646 | 0 | 11 | +11 |
| html/browsers | 3,327 | 928 | 938 | +10 |
| html/user-activation | 114 | 22 | 32 | +10 |
| clear-site-data | 59 | 2 | 10 | +8 |
| css/cssom | 4,476 | 3,760 | 3,766 | +6 |
| mixed-content | 2,284 | 1,424 | 1,429 | +5 |
| IndexedDB | 5,915 | 5,601 | 5,605 | +4 |
| domparsing | 3,765 | 2,437 | 2,441 | +4 |
| fs | 1,123 | 1,004 | 1,008 | +4 |
| secure-contexts | 86 | 14 | 18 | +4 |
| webnn | 14,509 | 14,449 | 14,453 | +4 |
| connection-allowlist | 370 | 85 | 88 | +3 |
| document-policy | 19 | 0 | 3 | +3 |
| html/dom | 72,479 | 69,993 | 69,996 | +3 |
| html/infrastructure | 1,664 | 1,013 | 1,016 | +3 |
| clipboard-apis | 257 | 30 | 32 | +2 |
| shadow-dom | 14,773 | 14,181 | 14,183 | +2 |
| webcodecs | 4,563 | 3,164 | 3,166 | +2 |
| xhr | 2,387 | 1,870 | 1,872 | +2 |
| FileAPI | 1,645 | 1,226 | 1,227 | +1 |
| cookies | 1,298 | 755 | 756 | +1 |
| gamepad | 92 | 34 | 35 | +1 |
| hr-time | 167 | 130 | 131 | +1 |
| mediacapture-streams | 501 | 25 | 26 | +1 |
| navigation-timing | 468 | 293 | 294 | +1 |
| subresource-integrity | 495 | 214 | 215 | +1 |
| svg/linking | 166 | 23 | 24 | +1 |
| wasm/serialization | 76 | 10 | 11 | +1 |
| web-bundle | 83 | 0 | 1 | +1 |
| webusb | 865 | 76 | 77 | +1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 7 directories, the first 7)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| css/css-text | 550 | 6 |
| encoding/streams | 12 | 1 |
| connection-allowlist/tentative | 4 | 2 |
| third_party/test262 | 3 | 3 |
| css/css-view-transitions | 2 | 2 |
| html/browsers | 2 | 1 |
| trusted-types | 1 | 1 |

**Tests that lost most** (the first 16 of 16)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /css/css-text/text-spacing-trim/text-spacing-trim-combinations-001.html?class=htb&test=CO:FH | 140 | 0 | 140 |
| /css/css-text/text-spacing-trim/text-spacing-trim-combinations-001.html?class=vrl&test=CO:FH | 140 | 0 | 140 |
| /css/css-text/text-spacing-trim/text-spacing-trim-combinations-001.html?class=htb&test=OO:FH | 100 | 0 | 100 |
| /css/css-text/text-spacing-trim/text-spacing-trim-combinations-001.html?class=vrl&test=OO:FH | 100 | 0 | 100 |
| /css/css-text/text-spacing-trim/text-spacing-trim-combinations-001.html?class=htb&test=MO:FH | 40 | 0 | 40 |
| /css/css-text/text-spacing-trim/text-spacing-trim-combinations-001.html?class=vrl&test=MO:FH | 30 | 0 | 30 |
| /encoding/streams/realms.window.html | 12 | 0 | 12 |
| /connection-allowlist/tentative/navigation-redirect-block.sub.window.html | 2 | 0 | 3 |
| /connection-allowlist/tentative/navigation-redirect-default.sub.window.html | 2 | 0 | 3 |
| /html/browsers/windows/nested-browsing-contexts/window-top.html | 3 | 1 | 3 |
| /css/css-view-transitions/navigation/prerender-removed-during-navigation.html | 1 | 0 | 1 |
| /css/css-view-transitions/navigation/transition-to-prerender.html | 1 | 0 | 1 |
| /third_party/test262/test/built-ins/Object/defineProperty/15.2.3.6-4-611.test262.html | 1 | 0 | 1 |
| /third_party/test262/test/built-ins/Reflect/get/get.test262.html | 1 | 0 | 1 |
| /third_party/test262/test/built-ins/Reflect/prop-desc.test262.html | 1 | 0 | 1 |
| /trusted-types/script-enforcement-016.html | 1 | 0 | 1 |

**Commits between** (28)

- `6ab616e6c` PageCanvas, SVG: canvas pixels of the phone host path without per-byte closures (issue 1561)
- `42a4d538d` PageCanvas.Gpu: op words with no lists; frame-budget pages for Particle Rex (issue 1561)
- `cd4ecd8a5` web_render_shim: keep the last document string of a plain session (issue 1561)
- `96568af0b` Particle Rex speed: record, frame budgets, skill rules (issue 1561)
- `2d50afcb3` CLAUDE.md: owner approves the WebDriver size raise, BiDi next, file upload behind the dangerously option
- `0a0f828bf` iOS/Android view host: trace says why the engine asks for the next turn (issue 1553)
- `b9c0f51c9` Import maps for page JavaScript in Lean (issue 1582)
- `04293e012` Import maps: type whitespace, CSP, already-resolved rules (issue 1582)
- `c6fd22b11` Module loader: a checkpoint after import() calls that settle at once (issue 1582)
- `19d66106e` ScriptType: strip whitespace only from the type attribute for the JavaScript check (issue 1582)
- `20194cfcc` Design record: import maps (issue 1582)
- `28c78544b` Import maps: supports() is node query 159 (main took 158) (issue 1582)
- `6beb18a3f` CSSOM View (issue 1586, shared cause issue 1546): document.caretPositionFromPoint and CaretPosition (node_query 37, WebSelection.caretAt), a
- `3a466a9b4` Issue 1549: a same-origin frame's parent.postMessage reaches the page; a frame document's meta CSP decides its own requests
- `13543f95c` Pod sync on Android: tick at the wake time; Sync now; last try time (issue 1500)
- `6585b3167` CLAUDE.md: owner order, Test262 and WPT html/css in the high 90s before social sites; search engines as targets
- `b7648f90c` Real-page survey: YouTube, Instagram, X and Facebook login pages as live-only targets (issue 1600)
- `3705f4a33` Video and social sites: measured state, ranked gaps and staged plan; skill link; refusal text without trailing context (issue 1600)
- `a9370f97b` Real-page survey: Google, Bing and DuckDuckGo results pages as live-only targets, not run (issue 1600); record: owner's order, measurement o
- `cbed4e727` Video and social sites record: the realpages.yml run (issue 1600)
- `f3a4e8a40` XPath 4.0: TOAN computer algebra as extension functions (urn:factoidal:toan)
- `7dfccd016` Portfolio: equation page from XML data, XSLT 4.0 and TOAN (work in progress)
- `17bde7711` TOAN and MathML: 16 partial defs made total (subst, diff, simplify, eval, render, exprOf, det)
- `ec11e86e8` MathML.Expr: no derived Repr (it was a partial def of a nested inductive)
- `3894f4082` Portfolio: equation page checked in the engine and listed (issue 1593)
- `95a1de53b` Demo list: link the equation page (issue 1593)
- `cac851082` Temporal: islamic-umalqura calendar from the ICU 76.1 table (issue 1548, work in progress)
- `c99e0e710` Tail-recursion gate: BoxAlign sizeLin and Length.same; FromRdf Ov.reprListAux as a loop (issue 1529)

