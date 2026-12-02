### Since the previous full run: -80 subtests (-0.0035 points)

Previous: `20261201T0411Z-wpt-macos-arm64-gh46573889761a1`, core `5ed35b39b`, 92.8190%. This run: core `9a6380504`, 92.8155%; 131 commits between.
Tests that lost subtests: 11 (-82); that gained: 2 (+2). Page outcomes: ERROR +2, NO_RESULT +1, OK -10, STALL +5, TIMEOUT +2.

**Directories that fell** (5; the first 5)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| html/semantics | 22,558 | 15,746 | 15,686 | -60 |
| is-input-pending | 41 | 13 | 0 | -13 |
| third_party/test262 | 53,838 | 46,417 | 46,413 | -4 |
| webaudio | 5,873 | 3,651 | 3,649 | -2 |
| urlpattern | 3,266 | 3,030 | 3,029 | -1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 5 directories, the first 5)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| html/semantics | 60 | 2 |
| is-input-pending | 13 | 1 |
| third_party/test262 | 6 | 6 |
| webaudio/the-audio-api | 2 | 1 |
| urlpattern | 1 | 1 |

**Tests that lost most** (the first 11 of 11)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /html/semantics/forms/the-label-element/clicking-interactive-content.html | 36 | 0 | 36 |
| /html/semantics/embedded-content/the-persistentwidget-element/tentative/idlharness.window.html | 24 | 0 | 57 |
| /is-input-pending/idlharness.window.html | 13 | 0 | 25 |
| /webaudio/the-audio-api/the-offlineaudiocontext-interface/offlineaudiocontext-detached-execution-context.html | 4 | 2 | 7 |
| /third_party/test262/test/intl402/Temporal/PlainDateTime/prototype/add/leap-year-roc.test262.html | 1 | 0 | 1 |
| /third_party/test262/test/language/expressions/class/dstr/async-private-gen-meth-dflt-ary-ptrn-rest-ary-empty.test262.html | 1 | 0 | 1 |
| /third_party/test262/test/language/expressions/prefix-decrement/eval.test262.strict.html | 1 | 0 | 1 |
| /third_party/test262/test/language/statements/class/dstr/gen-meth-static-ary-ptrn-rest-id-direct.test262.html | 1 | 0 | 1 |
| /third_party/test262/test/language/statements/class/dstr/gen-meth-static-dflt-ary-ptrn-elem-ary-empty-init.test262.html | 1 | 0 | 1 |
| /third_party/test262/test/language/statements/class/elements/after-same-line-gen-rs-privatename-identifier-alt.test262.html | 1 | 0 | 1 |
| /urlpattern/urlpattern-compare.tentative.any.worker.html | 1 | 0 | 26 |

**Commits between** (131)

- `5fa7710c7` Track the BubbleWrap migration against the shipped desktop host
- `e875662e1` Track physical scroll, pending URL and native window acceptance
- `98553651f` Audit every TypeScript source and expand the desktop parity checklist
- `6fbaaa4e2` Record native controls and paired Linux WPT results
- `96e630e25` Record the full paired WPT results and corrected controls builds
- `733a5b860` Record signed preview and visible Linux control receipts
- `b5c250194` Record native real-page smoke and GOV.UK failure
- `b4c325b92` Record Slashdot cookie behaviour on signed Mac preview
- `fcef7f235` Record combined native host control replay
- `80b5ea4e9` Record desktop draft CI source and failed gates
- `4d36c92b4` Record exact BubbleWrap package acceptance results
- `3a5b8aa02` Record the native desktop clipboard replay
- `ac2328a81` Record paired WPT scores and the exact Linux startup comparison
- `02c00db0d` Record the verified Apple Silicon desktop candidate
- `acdc5e19f` Distinguish verified desktop controls from remaining parity work
- `19c333e65` Audit the shipped BubbleWrap migration and remaining gaps
- `63f3e6df1` Record exact BubbleWrap parity receipts and pending checks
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
- `6f7203b12` Record exact BubbleWrap preview checks and live page baselines
- `315e511e2` Reopen closed native tabs through Lean history
- `c641e5b99` Show Lean-selected favicons on their native tabs
- `558935c25` Replay clicks with more than one MiB of link regions
- `ab2500b00` Resolve imported CSS against the final response URL
- `c61bec1d3` Resolve fixed desktop routes before inspecting search URLs
- `d6a13efa5` Record launcher landing and corrected parity build pins
- `2d08a4640` Measure native first scenes against held loopback resources
- `e2ad66b4a` Prove the initial image phase and document ownership
- `216e97964` Resume native HTTP effects on the owning document
- `70e5c0a84` Present script-free pages before loading deferred images
- `b7e51466b` Require a committed confirmation before opening an external program
- `eb14c276e` Check native confirmation in the combined document handler
- `0f0826a82` Save the committed page source through the native macOS panel
- `f86443237` Record tested desktop packages and next-stage timings gate
- `d96a36781` Use the default Mac command in native launcher recovery
- `530be4e75` Record the exact Linux desktop parity replay
- `ba116fd73` Record paired WPT and signed live-page measurements
- `746b478fe` Record the staged package and progressive frame evidence
- `e11d333b3` Use the default Mac command in native launcher recovery
- `d34e68084` Record the landed Mac launcher recovery change
- `58565103c` Let Lean write the native download Console entry
- `44d2105f1` Verify the everyday controls on the published native package
- `cc2fd4a00` Decide native download disposition from ordered headers in Lean
- `e497972cf` Return the Lean download effect with the final navigation reply
- `e7a90ef12` Report the actual filename after a download collision
- `2222271e1` Keep an interrupted attachment in the download Console
- `f6609c967` Check that an oversized attachment retains its download failure
- `e4729f62c` Record the exact Lean download candidate controls replay
- `a171be547` Decide native download disposition and Console wording in Lean
- `483401e3d` Record the landed Lean download authority change
- `05c91e20b` Record the exact download follow-up package and visible replay
- `9f62659ee` Record the signed progressive Apple Silicon preview checks
- `f52bbd8f1` Verify all everyday controls on the final Linux candidate
- `3c405db8d` Report the actual download outcome in the Console
- `9ddfb380c` Record the merged BubbleWrap controls follow-up

