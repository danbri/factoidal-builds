### Since the previous full run: -12 subtests (-0.0005 points)

Previous: `20261203T0205Z-wpt-linux-x86_64-gh47016868943a1`, core `b5d4cb60b`, 92.7840%. This run: core `881d37351`, 92.7834%; 70 commits between.
Tests that lost subtests: 8 (-14); that gained: 2 (+2). Page outcomes: OK -1, TIMEOUT +1.

**Directories that fell** (5; the first 5)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| css/css-animations | 1,451 | 1,140 | 1,135 | -5 |
| secure-contexts | 86 | 14 | 10 | -4 |
| dom/events | 929 | 705 | 703 | -2 |
| html/semantics | 22,651 | 15,767 | 15,766 | -1 |
| preload | 956 | 243 | 242 | -1 |

**Directories that rose** (1; the first 1)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| fetch | 13,315 | 8,822 | 8,823 | +1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 6 directories, the first 6)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| css/css-animations | 5 | 3 |
| secure-contexts | 4 | 1 |
| dom/events | 2 | 1 |
| html/semantics | 1 | 1 |
| preload | 1 | 1 |
| third_party/test262 | 1 | 1 |

**Tests that lost most** (the first 8 of 8)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /secure-contexts/basic-dedicated-worker.html | 4 | 0 | 7 |
| /css/css-animations/display-none-dont-cancel.tentative.html | 3 | 0 | 5 |
| /dom/events/EventListener-invoke-legacy.html | 3 | 1 | 6 |
| /css/css-animations/display-contents-animates.html | 1 | 0 | 1 |
| /css/css-animations/display-none-to-display-block-dont-cancel.tentative.html | 1 | 0 | 1 |
| /html/semantics/embedded-content/the-img-element/list-of-available-images-does-not-coalesce-in-flight-requests.sub.tentative.html | 1 | 0 | 1 |
| /preload/link-header-preload-nonce.html | 1 | 0 | 2 |
| /third_party/test262/test/language/statements/for/dstr/let-obj-ptrn-id-init-fn-name-gen.test262.html | 1 | 0 | 1 |

**Commits between** (70)

- `eaf961a8b` iOS audio and touch for BubblePopView
- `4dc5c2852` audio_sink.c: ca_get is macOS only (the iOS SDK has no AudioObject API)
- `3614635d2` BubblePopView: 64 MB stack for new Lean threads (iOS refuses the 1 GB default)
- `87878179c` Foafnaut: keep the style measure across script actions
- `4c7bd96c1` tools/ios/replay-frame-loop.py: --step, fixed animation time per frame
- `441d8d3b1` skills/foafnaut-ios: traps of the physical iPhone (developer trust, locked phone, Lean thread stack, audio, 30-minute limit, issue 1368)
- `68c88fc6a` BubblePopView: page inside the safe area; one line per touch turn; window snapshot at 3 s
- `6114595c1` skills/foafnaut-ios: safe-area trap (top of page under the status bar)
- `439a1d28c` tools/ios/touch-replay.py: BubblePopView frame loop with touch actions turns
- `c80d1b639` CLAUDE.md: audio with no tap in our own app; state labels use a colon (owner, 2026-12-03)
- `4f7f461b6` BubblePopView: audio with no tap; 7,000 steps per ms of page clock; step rate in turn lines
- `369ef8e8b` tools/ios/pages: ident page with sound, gain in place of the convolver, sound at load
- `d18300106` BubblePopView frame path: read of every call, profile, findings and plan
- `077e9a76d` Runtime without GMP: fast path for lean_cstr_to_nat, with a differential test
- `95a40c6e7` skills/rendering-performance: frame budget checklist; owner rule of 2026-12-03 in CLAUDE.md
- `52bf747ab` Frame path: owner decisions on build optimisation and on joining earlier GPU work; related work and generality
- `498eab1b8` Frame budget gate: measure, gate, compare and ratchet for the frames of a page
- `7d4ad8689` Frame budget gate: compare leaves out metrics that neither side measured
- `be1e5c1c0` Frame budget gate on main: targets for invisible rows, exact static counts, skill commands
- `8e1e61969` Owner decision: the whole Foafnaut browser on iOS and iPadOS is a major goal; mobile needs fluid motion
- `411b7b714` Add tools/ios/build-device.sh: one script and one flag set for the iPhone device build, with a Linux test
- `10cfb8163` build-device: take the engine source lists from files written on every native build; check stamps before inputs; record object flags
- `853de102a` WIP: skip primitives that paint no pixel (frame path finding 4.1)
- `2e9dc3d59` Frame path record: phone builds so far with their frame records, estimate for the next build, device build script
- `7c8e4fea8` build-leanrt-no-gmp.sh: capture grep -c status explicitly (rule 14)
- `77f962a56` WIP: import Prim.FloatOfNat in the five render modules that convert Nat to Float
- `f085590af` WIP: arcBox from the centre of the arc; WebPaint guards that the interpreter runs in a minute
- `15184547b` WIP: run cull_scroll_test.ts in test.sh; page-rows.py counts skipped records by reason
- `ef0582406` Merge iOS audio, safe area and touch for BubblePopView (wip/ios-audio) and the touch replay tool (wip/ios-touch-replay)
- `f4a58696d` Device build: record which steps ran on a Mac (runtime, libuv, core-c, core, engine) and the flags-only phone build that waits for a frame r
- `5d9a20d6d` Frame path record: flags-only build measured on the phone (-O3 for all C against -O2 and -O1): no gain in frame rate; skill trap updated
- `914da06ef` foafnaut skill: current location of leanlock.sh on the shared Mac
- `75750eb29` iOS view host: time split of each frame (bpk_view_timing)
- `586b39256` WIP: cull: square-cap stroke reach; opacity 0/0.5/0 session and hit tests
- `d3ae8e09e` Merge branch 'main' of https://github.com/danbri/factoidal-core into wip/cull-invisible
- `cb02cb6cb` WIP: foafnaut skill: trap of skip records on the kept compile and hit testing
- `c39952a98` BubblePopView: frame record with time split, CPU, heat; no work when idle
- `41f3d0759` Merge branch 'main' of https://github.com/danbri/factoidal-core into wip/cstr-to-nat-fast
- `bdc7045e4` Frame path 4.2: result of both steps; lean4-performance note on the runtime fast path
- `d6b6f5e13` tools/ios/frame-record.py: read the BubblePopView frame record
- `2cae67fbf` Frame path record: rate by second of the flags-only phone run; script turn rise on the phone not reproduced on Linux
- `d5747adae` Frame record: GPU time of the render pass (gpuPassMs)
- `7696a11e3` frame-budget: ratchet after the Nat-to-Float fixes; three share limits follow the smaller total
- `cbc320bf8` frame-budget: ratchet after the skip of primitives that paint nothing
- `d82c1d666` page-rows.py: find skip records after the backend widens their empty rectangle
- `739145585` WIP: frame path record: result of finding 4.1 (pixel compare not yet in)
- `8abf1f5c6` Frame path record: first phone record with the time split; the GPU limits the frame rate in most seconds
- `8cd27e839` Merge wip/cstr-to-nat-fast: fast path for lean_cstr_to_nat and Float.ofNat imports in the render modules
- `0e17aec2c` Number conversion fix: record the macOS run of build-leanrt-no-gmp.sh and the targets that have the fast path
- `4a85dcea1` GPU pass timer: counts, time-based choice; render scale test option
- `ef5e8aaa0` Docs: limit rule, GPU pass counts, render scale option, phone status
- `c02cd7651` Rendering performance: deploy a measured fix to the device before a new measuring tool (owner, 2026-12-03)
- `e3aad2009` Frame path record: result of finding 4.1, with the pixel compare
- `2b06196e1` Merge branch 'main' of https://github.com/danbri/factoidal-core into wip/cull-invisible
- `733115632` Merge wip/ios-frame-record: phone host with GPU pass counts, render scale option and limit verdict
- `74e612419` Frame path record: phone result of the cull and number conversion build; scale test shows a GPU cost in proportion to pixels
- `60be98ec8` iOS host: shader test option and GPU timer rejects by reason
- `ce04e9590` Design record: compositor layers on the GPU (animated subtrees as textures); linked from the skills and the frame path record
- `f1f6807e2` foafnaut skill: place the compositor layers link after the frame path entry
- `9ee0a1376` frame-budget: ratchet on the merged engine (skip of invisible primitives and the Nat-to-Float fixes)
- `aca4478f6` Merge wip/cull-invisible: primitives that paint no pixel are skipped before the compile; budgets measured on the merged engine
- `d69dc016e` Merge wip/ios-frame-record: test-only shader variants by launch argument; GPU timer rejects by reason
- `1356690b3` Frame path record: shader test on the phone; the 64-entry group arrays are the GPU limit
- `7b54e691b` WIP: grouped shader sized to the scene's opacity nesting (steps 2 to 64)
- `8c32aca28` iOS host: GPU loop test option, on-screen test label, timer order offset
- `9b60c8ec4` Grouped shader sized to the scene's nesting: GPU pixel test, record finding 4.4 result, trap 11
- `7dabfc2ac` frame budget: resolve the library path before the callgrind jobs, which run in their own folder; GPU test names the adapter
- `00ebaa592` Merge wip/shader-group-depth: the grouped shader's group stack is sized to the scene's nesting (steps 2 to 64)
- `a5af2ea96` Merge wip/ios-gpu-loop: GPU loop test option of the iOS host, on-screen test label, timer order offset in the record
- `881d37351` Frame path record 9.8: GPU pass time on the phone for each shader variant (GPU loop)

