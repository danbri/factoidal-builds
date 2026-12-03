### Since the previous full run: +268 subtests (+0.0118 points)

Previous: `20261203T2017Z-wpt-linux-x86_64-gh47194378634a1`, core `881d37351`, 92.7837%. This run: core `27e516552`, 92.7955%; 74 commits between.
Tests that lost subtests: 3 (-3); that gained: 29 (+271). Page outcomes: ERROR +576, OK -195, STALL +1, TIMEOUT -382.

**Directories that fell** (2; the first 2)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| html/semantics | 22,651 | 15,767 | 15,766 | -1 |
| preload | 956 | 243 | 242 | -1 |

**Directories that rose** (4; the first 4)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| webaudio | 5,873 | 3,651 | 3,859 | +208 |
| html/webappapis | 3,683 | 3,036 | 3,094 | +58 |
| IndexedDB | 5,887 | 5,538 | 5,541 | +3 |
| workers | 1,599 | 717 | 718 | +1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 3 directories, the first 3)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| html/semantics | 1 | 1 |
| preload | 1 | 1 |
| third_party/test262 | 1 | 1 |

**Tests that lost most** (the first 3 of 3)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /html/semantics/embedded-content/the-img-element/list-of-available-images-does-not-coalesce-in-flight-requests.sub.tentative.html | 1 | 0 | 1 |
| /preload/link-header-preload-nonce.html | 1 | 0 | 2 |
| /third_party/test262/test/built-ins/Object/assign/Target-Number.test262.html | 1 | 0 | 1 |

**Commits between** (74)

- `234b7db05` Foafnaut: CSS compositor snapshot for transform and opacity animations
- `325659e26` Foafnaut compositor: fix the render's state read; replay records compositor values and pixels; design record
- `93ed9307d` WIP: Foafnaut compositor: transform values as numbers, keyframes read once
- `707e711ce` Merge branch 'main' of https://github.com/danbri/factoidal-core into worktree-agent-a988b0b1f2effe64d
- `b8a61bac2` tools/frame-budget: send the compositor fields that the hosts send
- `703ef9fb9` WIP: css-compositor record: why opacity is not a paint slot in this change
- `bc4311067` WIP: replay-frame-loop --host-rule phone; host contract for composited frames
- `04a73d7fe` WIP: Compositor.motion; reply nativeAnimation and compositorNextMs on composited frames
- `2e7aaf7c1` WIP: compositor snapshot reads a part's keyframes only when a time needs them
- `34d817a47` WIP: css-compositor record: lazy keyframes, motion guards, cost of the timing functions
- `01727be7b` Merge branch 'main' of https://github.com/danbri/factoidal-core into worktree-agent-a988b0b1f2effe64d
- `b5637a341` WIP: css-compositor record: measurements of the branch library (values, pixels, turns, instructions, host rule, Foafnaut tests)
- `451702582` frame-budget: ratchet with the CSS compositor (library of 01727be7b)
- `6ad882419` css-compositor record: frame budget gate before and after; how to run the host-rule test
- `97f5fdf30` rendering-performance skill: two traps of the CSS compositor (host frame loop test, cache cost)
- `cd98b5aa1` Merge origin/main (881d37351) into wip/css-compositor
- `9f352dc5d` Frame path record 9.9: phone build 3 (depth steps and CSS compositor), 27 frames per second at the screen's own scale
- `20926d42e` Frame path record 9.10: test host with three drawables (36 frames per second at scale 3, 50 at scale 2)
- `cef16762b` Web Audio real time: make the processing order once per batch, and fast for a graph with no cycle
- `ccd417039` Web Audio rendering: connections per node in the plan, unboxed automation values, cheaper time conversion and panning
- `7b1a9381c` Web Audio mixing: add a connection with the target channel count directly
- `60f2cfe6c` Web Audio automation: binary64 fast form for value curves
- `012c18aba` Web Audio: ConvolverNode in Lean (partitioned FFT convolution, buffer and normalize)
- `020c88847` WebAudio ConvolverNode: two-stage partitions (128, 256), FFT ownership fix, plan edge index, JS surface
- `410928dfe` Web Audio graph: cycle tests in one pass for a graph with cycles (onCycleFn, orderCyc)
- `a0901617e` Web Audio rendering: a node that is not actively processing is not computed
- `b2b34ce18` Web Audio real time: stop flag between the messages of a batch; batch and first-sound measures
- `239d114fc` WebScripts: activated, audioActivated and audio in a turn's answer
- `2c38073f8` BubblePopJS: report unhandled promise rejections (unhandledrejection, then errors)
- `37318d1ce` LeanJS: rejectionStep_trusted proof; Render: inputsActive doc states how entries start
- `9777a5a75` Web Audio rendering: one silence block per quantum; a mix leaves out nodes that are not actively processing
- `0e8ab6abb` Web Audio real time: sleep until half the target is left, not a fixed half-target time
- `8e6547677` webaudio-voices: time the batch one message at a time, as WebAudioRun.serve applies it
- `52d916d9a` BubblePopJS typed arrays: same-type copy clones the bytes; Float32 and Float16 reads with no powers; length takes no steps for the size
- `7732ca8d7` replay-frame-loop: --frame-work, the class of each render call
- `32cd2aeec` Merge origin/main (52d916d9a, Web Audio and BubblePopJS typed arrays) into the CSS compositor
- `9be164d38` Frame path record 9.11: the long frames are layout calls for animated opacity (241 of 4,118 render calls)
- `f77b304d2` Frame tools: --nesting, pixel gaps (issue 1385), group-opacity fixture
- `61b85aa8e` Frame path record 9.12: phone build 4; with sound on each frame has a script turn with a layout (3 to 13 frames per second after a tap)
- `60d5bcd48` Remote debugging for BubblePopView: survey, stages and security rules (issue 1386); owner steer in CLAUDE.md; skills: page file is a build i
- `f4478981b` Frame path record 9.12: phone check with the repository page: score starts at load, one turn for each frame, 12.8 frames per second
- `4a0df2d7c` WIP (saved at a container restart, not run after it): frame budget and replay tools for paint writes and reads; compositor record
- `b05c94959` subagent-prompting: push source before a long build; one heavy build at a time in a cloud container; steps after a container restart
- `1fc3937bb` Foafnaut: a presentation of a composited page makes no layout when nothing changed (A2)
- `8fcd6f4db` Remote debugging for BubblePopView: owner decision (WebDriver endpoint behind a dangerously option, over Wi-Fi); stage 1 design for a networ
- `161243faf` CLAUDE.md: owner steer on order of work: the largest open speed win keeps its agent slot and its build
- `2c3449eb6` Frame path record: threads and memory of the iPhone host (section 10)
- `39ef03fce` Foafnaut: animation events that no script hears do not stop the compositor (A3)
- `460b7076b` Foafnaut: a style change on a composited page takes the animated properties at its own time
- `87d489d05` Frame budget: page ident-sound, layouts of quiet turns and inputs; record and trap
- `c0d369be2` Frame path record 9.13: phone builds 5 and 6 (sound from load); two build slots in the cloud
- `37137fd5f` Frame path record 9.13: memory cause (audio buffer copies, issue 1387); the first 5 s are ends of CSS animations
- `7417d310e` Frame path record 9.14: one walk of the item list for a pixel whose four samples agree (issue 1388); edge share estimate tools
- `d002ee0ea` buildslot.sh: priority option (-p N), a speed-win build goes before a tool or new-surface build; test
- `a5c743f64` Merge wip/css-compositor: CSS transform and opacity animations in the render with no script turn (A1 to A3), delayed animation write fix, fr
- `43f1d9389` Foafnaut: the reason of each layout, for turns and for render calls (issue 1381)
- `5e6c97ceb` Merge branch 'main' of https://github.com/danbri/factoidal-core into worktree-agent-a988b0b1f2effe64d
- `5d4640d7c` Frame path record 9.15: phase split of a steady frame (issue 1389), render-phases.py; owner: ship layers stage 1 to the phone
- `181dd4043` buildslot.sh: a third slot for priority 1 builds
- `4ea3b8399` Foafnaut: drop the acts of CSS animations that no script holds (issue 1381)
- `b911215b5` Merge main (181dd4043) into wip/css-compositor
- `42781110e` Frame path record 9.16: phone build 7, sound underruns at scale 3 from 638 to 21, quantum time by window
- `18ec3428d` tools/ios/perf/phone-records.py: summary of a phone run's one-second records, with the layers fields
- `ed4280aa1` Compositor record: A4 and the reason of each layout; layout budgets of ident-sound (issue 1381)
- `69c1282a2` Merge main (42781110e) into wip/css-compositor
- `ddce8f74b` Foafnaut compositor: ended animations as segments (issue 1381, A5)
- `c0a891dfc` Merge wip/css-compositor (69c1282a2): A4, acts of CSS animations that no script holds are dropped; reason of each layout
- `192305823` Merge remote-tracking branch 'origin/main' into worktree-agent-a988b0b1f2effe64d
- `b3b4236cf` build-web-render.sh: LAB_SKIP=1 does not compile again a lab module or a C object with no newer input (issue 1390)
- `c00857b44` tools/lab-precheck.py: compile only the changed lab modules against the last build, before a full build (issue 1390)
- `3570fc5f6` Merge commit 'c00857b44' into worktree-agent-a988b0b1f2effe64d
- `f66c74e7a` Compositor record: A5 measurements; budgets after A5 (issue 1381)
- `fac0f6b14` Phone build 8: compositor layers stage 1 measured on the iPhone (record 9.17)
- `27e516552` Layers default (owner steer), build cache record, scripted tap and window picture on the phone (record 9.18)

