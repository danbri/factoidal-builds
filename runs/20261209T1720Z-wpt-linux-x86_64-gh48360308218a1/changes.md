### Since the previous full run: +5,021 subtests (+0.2202 points)

Previous: `20261209T1440Z-wpt-linux-x86_64-gh48319775304a1`, core `9fae60660`, 93.2303%. This run: core `25078f3df`, 93.4506%; 52 commits between.
Tests that lost subtests: 0 (-0); that gained: 613 (+5,021). Page outcomes: CRASH +1, OK -3, STALL -1, TIMEOUT +3.

**Directories that rose** (26; the first 26)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| WebCryptoAPI/modern-algos | 14,348 | 7,192 | 8,390 | +1,198 |
| editing/other | 16,742 | 14,886 | 15,597 | +711 |
| WebCryptoAPI/derive_bits_keys | 24,918 | 21,026 | 21,654 | +628 |
| WebCryptoAPI/encrypt_decrypt | 2,938 | 370 | 994 | +624 |
| content-security-policy | 4,829 | 2,506 | 2,952 | +446 |
| html/canvas | 6,447 | 4,271 | 4,662 | +391 |
| WebCryptoAPI/generateKey | 11,562 | 8,982 | 9,366 | +384 |
| third_party/test262 | 53,871 | 48,474 | 48,800 | +326 |
| mixed-content | 2,284 | 1,334 | 1,424 | +90 |
| WebCryptoAPI/import_export | 10,642 | 9,538 | 9,618 | +80 |
| selection/(root) | 33,921 | 33,664 | 33,704 | +40 |
| html/dom | 72,479 | 69,972 | 69,993 | +21 |
| worklets | 286 | 0 | 21 | +21 |
| imagebitmap-renderingcontext | 20 | 1 | 19 | +18 |
| css/css-paint-api | 30 | 20 | 29 | +9 |
| WebCryptoAPI/wrapKey_unwrapKey | 806 | 208 | 216 | +8 |
| editing/run | 96,809 | 95,628 | 95,635 | +7 |
| WebCryptoAPI/serialization | 72 | 28 | 32 | +4 |
| fetch | 13,329 | 8,941 | 8,945 | +4 |
| selection/bidi | 142 | 78 | 81 | +3 |
| editing/whitespaces | 1,655 | 1,215 | 1,217 | +2 |
| webaudio | 5,882 | 3,850 | 3,852 | +2 |
| animation-worklet | 66 | 18 | 19 | +1 |
| css/css-layout-api | 14 | 4 | 5 | +1 |
| html/editing | 956 | 695 | 696 | +1 |
| html/semantics | 22,852 | 16,539 | 16,540 | +1 |

**Commits between** (52)

- `ef44c7712` CLAUDE.md: owner approves WebCrypto size and extern raises, no short-tag construction
- `1c67218bb` Foafnaut: paste to the focused field, Tab between address bar and page, text caret, text field menu (issue 1578, WIP)
- `de7f56d32` Foafnaut focus, paste, caret: engine test, design record, skill entry (issue 1578)
- `c6648e93e` Foafnaut desktop: no exit when Settings is rebuilt (issue 1578, item 5)
- `a606b77b3` Engine: page GPU canvases as pixel rasters for the native hosts (issue 1311), not yet built
- `1bf20644e` WebDocument: type annotations in heldGpuCanvases (issue 1311)
- `04949d118` page_gpu_engine: end-to-end test of page WebGL and WebGPU in the native replay (issue 1311)
- `a04eb0360` Page GPU record: section 11, the native hosts (issue 1311)
- `c220bcbe6` Foafnaut: caret keys in page text controls (issue 1578, item 6)
- `e9697f46f` Text size on the phones: Settings steps, autosizing, pinch on the GPU (issue 1568, work in progress)
- `4634967dc` WebState: the settings read test expects the text size fields (issue 1568)
- `62732873e` WebRepaint.sameShape: compare text-size-adjust (issue 1568)
- `f403039bb` WebDocumentTests: autosize test helper named runSize, not the root sizeOf (issue 1568)
- `138566747` WebDocumentTests: the phone layout request sends textScalePercent as the hosts do (issue 1568)
- `a41fd9934` test_text_autosize: characters for each line from the line rectangles of a find match (issue 1568)
- `782abb91d` view host: remove the unused pinch_plan; the limits come with textSizeFor (issue 1568)
- `dd868296e` Design record: pod access for tools and agents, one credential per tool, path-scoped grants, WAG
- `282adf4a3` A selection and editing flags for each document (frames)
- `1e2cc2404` Selection ops check the root against the current document, not the page's
- `d3e801c56` Editing: a deletion that takes a line break keeps a child block's first line; design-mode body takes the focus
- `2a68300ba` iOS: phone.sh run --start; trace start lines; pod and feed wires take turns (issue 1553)
- `c6739aa8a` Skills: browse a remote pod in Finder over WebDAV; typing into the desktop browser from a script
- `cd2f4ad6c` Page WebCrypto: ML-KEM-768 and ML-KEM-1024 through libcrux (keys, formats, encapsulate, decapsulate, supports); Wasm refuses (issue 1551)
- `86f5b7887` ML-KEM externs take the parameter set explicitly (the implicit argument shifted the C arguments); record and check in crypto-policy; design 
- `de3bec07e` prelude.js: JsonWebKey members pub and priv (modern algorithms draft) reach Lean (issue 1551)
- `7921c6818` Page WebCrypto AES-GCM through HACL* Vale on native x86-64, refused elsewhere (issue 1551)
- `f0f3cc09d` aes-hardware-only and risk register: page WebCrypto AES-GCM on native x86-64 (issue 1551)
- `f696a26a5` AES-GCM: SyntaxError for empty usages before the refusal of a 192-bit key (issue 1551)
- `ef2680317` binary-budget: Linux engine 86,695,448 -> 89,968,528 B for libcrux ML-KEM and Vale AES-GCM (owner 2026-12-09, issue 1551)
- `cb4f59ee6` binary-budget: Linux engine budget is the measured 91,197,160 B of the rebased branch; design record section 10, AES-GCM (issues 1551, 1584)
- `cefeec98a` CLAUDE.md: owner permission for phone builds and runs for the rest of 2026-12-09 UK time
- `6dcc8afa6` Issue 1549: Worklet.addModule over the Lean module loader; the document's CSP decides a module worker's imports
- `96f8e232f` Codec.Icc: ICC matrix/TRC RGB profiles to sRGB (ICC.1:2010 §10.6, §10.18, §F.3), with guards on Display P3 and sRGB profiles (issue 1557); n
- `6b09a3f86` PageCanvas.Resize: createImageBitmap output size from resizeWidth and resizeHeight, nearest-pixel scaling and flipY (HTML 8.10, issue 1557);
- `be917ab4f` Canvas (issue 1557): PNG iCCP profiles converted to sRGB at decode (Codec.Icc); createImageBitmap resizeWidth, resizeHeight and flipY (op 96
- `e3abc8aee` ImagePNG: rename the managed pixels (a mutable variable cannot be shadowed)
- `757af7d64` createImageBitmap resize (issue 1557): an output larger than a canvas may be is not made; the promise rejects with InvalidStateError (fixes 
- `4055ded72` SVG images (img and canvas sources): CSS Color 4 colours rewritten as for a page's own SVG (issue 1557; shared cause, issue 1546); WPT not y
- `a95685b87` getContext (issue 1557): context id and options converted first for every kind (2D settings, ImageBitmapRenderingContextSettings, WebGLConte
- `09253ca13` Canvas text (issue 1586): TextMetrics getIndexFromOffset, getSelectionRects and getActualBoundingBox, answered by Lean (PageCanvas.TextClust
- `8808561c9` foafnaut skill: no lake build during the native stage of the lab build either (cost on 2026-12-09)
- `6e38180a7` WPT expected failures of html/canvas (issue 1557): 1,085 subtests in 321 files, each with its issue (1585 display-p3 store, 1586 proposal AP
- `68814c626` test-suites skill: how to check xfail-1557.json (run the files it names)
- `fe6784b46` Issue 1590 (not yet built): local WAG identity provider (wag-idp), ContainerAndMembers grant target, pod end-to-end test
- `4550f8509` Issue 1590: design record for an OIDC login service that issues WAG assertions; pod-access record and skills
- `eedd9a893` Issue 1590: WorkloadIdp proofs, op tables, ContainerAndMembers guards; lake build of l4wasm and both test modules passes
- `974b39dea` Issue 1590: test results for the WAG pod test and the regression runs
- `ce867c3c8` Temporal: Chinese and Dangi calendars (work in progress, issue 1548)
- `c7a28a90f` Temporal: date difference checks the constrained month too; leap month-day constrain (issue 1548, work in progress)
- `88095c26c` Temporal: fix compile errors of the month-day changes (issue 1548, work in progress)
- `2c847903b` Temporal: constrain a month-day day to 30 before the leap-month fallback (issue 1548, work in progress)
- `25078f3df` Temporal: maxDays scans the same reference years as monthDayReference (issue 1548, work in progress)

