### Since the previous full run: -115 subtests (-0.0051 points)

Previous: `20261201T0958Z-wpt-linux-x86_64-gh46620628274a1`, core `9201d053b`, 92.8187%. This run: core `937aabdcc`, 92.8136%; 51 commits between.
Tests that lost subtests: 8 (-115); that gained: 0 (+0). Page outcomes: OK -5, STALL +4, TIMEOUT +1.

**Directories that fell** (5; the first 5)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| sanitizer-api | 3,839 | 2,639 | 2,530 | -109 |
| third_party/test262 | 53,838 | 46,418 | 46,415 | -3 |
| fetch | 13,314 | 8,824 | 8,823 | -1 |
| html/semantics | 22,558 | 15,747 | 15,746 | -1 |
| html/syntax | 9,013 | 8,685 | 8,684 | -1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 5 directories, the first 5)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| sanitizer-api | 109 | 2 |
| third_party/test262 | 3 | 3 |
| fetch/metadata | 1 | 1 |
| html/semantics | 1 | 1 |
| html/syntax | 1 | 1 |

**Tests that lost most** (the first 8 of 8)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /sanitizer-api/sanitizer-processing-instructions.html | 63 | 0 | 63 |
| /sanitizer-api/sanitizer-parseHTML.html | 46 | 0 | 49 |
| /fetch/metadata/generated/element-img.https.sub.html | 19 | 18 | 45 |
| /html/semantics/embedded-content/the-img-element/list-of-available-images-does-not-coalesce-in-flight-requests.sub.tentative.html | 1 | 0 | 1 |
| /html/syntax/speculative-parsing/generated/page-load/svg-script-xlinkhref.tentative.html | 1 | 0 | 1 |
| /third_party/test262/test/built-ins/AsyncDisposableStack/prototype/move/still-returns-new-asyncdisposablestack-when-subclassed.test262.html | 1 | 0 | 1 |
| /third_party/test262/test/built-ins/RegExp/property-escapes/generated/Script_-_Kawi.test262.html | 1 | 0 | 1 |
| /third_party/test262/test/built-ins/RegExp/property-escapes/generated/Script_-_Tai_Viet.test262.html | 1 | 0 | 1 |

**Commits between** (51)

- `c547fb301` Keep the published status note within the paint budget
- `e2dc63d7f` Carry Lean stylesheet import requests through BubbleWrap
- `898eade29` Decode stylesheet and classic script response bytes in Lean
- `d56b586b4` Apply Lean click cancellation before BubbleWrap link navigation
- `49b8540b6` Keep an allowed link when a competing form route is refused
- `eefbdc906` Carry Lean page network effects in BubbleWrap
- `f8fcff07d` Connect native keyboard scrolling and saved text zoom
- `24e8ef324` Route native trackpad swipes through Lean history
- `0eb20528f` Check per-tab history and scroll against the packaged engine
- `097644fa5` Route browser form POST through Lean navigation and HTTP
- `b1b66eae1` Resolve scripted link activation from the live Lean DOM
- `72f7153d1` Carry dedicated worker entries through the Lean network effects
- `24abdd3d2` Follow approved worker redirects and isolate script caches
- `97fc236cd` Open selected local files from the Mac browser menu
- `ce808489b` Qualify the combined BubbleWrap parity follow-up
- `00b9d915a` Restore local tab and profile search in BubbleWrap
- `0ea8b950c` Load classic worker imports within each worker policy
- `2a093f1e2` Select and copy native page text through Lean
- `4198cfe9d` Regenerate the Foafnaut status demo page
- `6bbde2acb` Use Lean search choices in native Settings
- `70b6a7b6e` Show Lean-authorised context actions in the Mac popup
- `9e11d29d7` Open held page source in a Lean-authorised local tab
- `15598b5c5` Keep the native search choice consistent within a window
- `fea44ce36` Verify source tabs with the combined browser preferences
- `071c7061e` Relay Lean accessibility trees to AppKit on request
- `5017afad1` Add an opt-in ALSA PCM sink for native audio
- `8b910da7d` Keep the native audio probe help formatting stable
- `315e511e2` Reopen closed native tabs through Lean history
- `c641e5b99` Show Lean-selected favicons on their native tabs
- `558935c25` Replay clicks with more than one MiB of link regions
- `ab2500b00` Resolve imported CSS against the final response URL
- `c61bec1d3` Resolve fixed desktop routes before inspecting search URLs
- `2d08a4640` Measure native first scenes against held loopback resources
- `e2ad66b4a` Prove the initial image phase and document ownership
- `216e97964` Resume native HTTP effects on the owning document
- `70e5c0a84` Present script-free pages before loading deferred images
- `b7e51466b` Require a committed confirmation before opening an external program
- `eb14c276e` Check native confirmation in the combined document handler
- `0f0826a82` Save the committed page source through the native macOS panel
- `c64dc0ee4` Prove the bundled-font query needs no host capability
- `9810ee5b3` Route the BubbleWrap Console toolbar click through Lean
- `2385db881` Apply Lean click cancellation before BubbleWrap link navigation
- `652265319` Keep an allowed link when a competing form route is refused
- `be6f7571d` Use a verified Apple Silicon dev package for bleeding edge
- `cca734064` Carry Lean stylesheet import requests through BubbleWrap
- `1fd1a9c35` Decode stylesheet and classic script response bytes in Lean
- `08a0d4e88` Resolve imported CSS against the final response URL
- `6574c15eb` Prepare the Foafnaut 0.40.0 source cut
- `bd0520ee7` Integrate the Lean-owned BubbleWrap desktop migration
- `e4080caf4` Include the Lean web metadata extractor in the 0.40.0 cut
- `937aabdcc` Record all migration checks for the 0.40.0 candidate

