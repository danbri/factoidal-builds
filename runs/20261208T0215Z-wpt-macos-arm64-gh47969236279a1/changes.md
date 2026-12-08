### Since the previous full run: -6 subtests (-0.0003 points)

Previous: `20261207T1349Z-wpt-macos-arm64-gh47834791148a1`, core `e21288ff6`, 92.7817%. This run: core `bc3ae1276`, 92.7814%; 56 commits between.
Tests that lost subtests: 3 (-6); that gained: 0 (+0). Page outcomes: CRASH +1, ERROR +1, TIMEOUT -2.

**Directories that fell** (3; the first 3)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| referrer-policy | 8,815 | 5,754 | 5,750 | -4 |
| preload | 956 | 243 | 242 | -1 |
| xhr | 2,382 | 1,864 | 1,863 | -1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 3 directories, the first 3)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| referrer-policy/gen | 4 | 1 |
| preload | 1 | 1 |
| xhr | 1 | 1 |

**Tests that lost most** (the first 3 of 3)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /referrer-policy/gen/iframe.meta/no-referrer/svg-a-tag.http.html | 4 | 0 | 4 |
| /preload/link-header-preload-nonce.html | 1 | 0 | 2 |
| /xhr/xhr-timeout-longtask.any.html | 1 | 0 | 1 |

**Commits between** (56)

- `c30718e7c` iOS fling decided in Lean; scroll tiles ahead of a fling made on worker tasks (issue 1473)
- `d965a84ca` Fling replay pacing; a tile task gets only the tile scene it reads (issue 1473)
- `93b495410` Record and skills: fling in Lean, tiles ahead on worker tasks (issue 1473)
- `80a3106f7` Foafnaut iOS: the long-press link menu is drawn by Lean (issue 1473)
- `9cb38e474` Tile tasks keep the page closure: the tile-scene variant measured slower (issue 1473)
- `e21689030` WebShell: touch menu checks inside the namespace (issue 1473)
- `f6525c39b` Merge remote-tracking branch 'origin/main' into wip/1473-lean-menu
- `7e40e5a7c` Merge remote-tracking branch 'origin/main' into wip/1473-fling
- `baddb3103` Merge remote-tracking branch 'origin/main' into wip/1473-fling
- `28b7a8063` Foafnaut iOS: the list of tabs is drawn by Lean (issue 1473)
- `a9923df54` Merge remote-tracking branch 'origin/main' into wip/1473-fling
- `de377761b` Save Particle Rex as the offline page source, with performance lines on the console
- `18bd640b3` Offline page: foafnaut://offline shows Particle Rex when a server cannot be reached
- `c097ad505` Foafnaut for Android: build tools, JNI host and app sources (issue 1495)
- `4e626bb85` Foafnaut for Android: design record, skill, CLAUDE.md and foafnaut skill links (issue 1495)
- `ad5b0a233` Foafnaut for Android: stage 0 compiles; link and APK checks (issue 1495)
- `7507151a4` Offline page: skill and design record (iOS browser foundation section 3b)
- `257debf84` Merge remote-tracking branch 'origin/main' into wip/1473-offline-rex
- `02c4faa1b` Foafnaut iOS: typed foafnaut://offline routes; device network errors classed by raw number (issue 1473)
- `4ef1a6a06` Foafnaut address field: a double tap selects a word, a triple tap all (issue 1473)
- `3f26b0b2d` Phone routine: env key BUBBLEPOP_SIGNING_XCCONFIG gives xcodebuild the signing team; build folders out of /private/tmp (rule 14)
- `9659df6bc` Foafnaut for Android: shared frame loop in the view host, browser app, Mac scripts (issue 1495)
- `6a26ed1f7` Foafnaut Settings: one-of-N choices as radio rows (issue 1473)
- `1760b3989` Foafnaut iOS: record the device network error trap and the address field taps (issue 1473)
- `6315653ff` Foafnaut iOS Settings: the bookmarks pod section says what goes there; token in the Keychain (issues 1473, 1500)
- `6142a4a1e` Foafnaut iOS: no pod state value until the pod transport exists (issue 1500)
- `382e9dc8e` Foafnaut iOS Settings: pass the saved boring mode to the page (issue 1473)
- `0cebe6ba9` Merge remote-tracking branch 'origin/main' into wip/1473-ios-round4
- `db1f77937` Foafnaut for Android: device record, Mac steps, first full link and APK sizes (issue 1495)
- `c46bbf716` Merge remote-tracking branch 'origin/main' into wip/1495-android-device
- `462410452` foafnaut-ios: a moved device build folder needs its core and libuv steps again (rule 14)
- `0b729467d` Foafnaut for Android: sizes and test counts of the build after the merge of main (issue 1495)
- `d73082347` Merge remote-tracking branch 'origin/main' into wip/1495-android-device
- `fdf261f2e` foafnaut-ios: paste into the address field, decided in Lean; a DNS failure gets its own reason (issue 1473)
- `34adabbe8` foafnaut-ios: load progress bar, tap highlight, one load per address (issue 1473)
- `98dfd62b5` Foafnaut: draw page canvases in frames of hosts with no layers (issue 1473)
- `df51fd235` native renderer: take Inherit when a surface offers no Opaque alpha mode (Android Mali Vulkan; issue 1495)
- `d232a9dc0` Merge remote-tracking branch 'origin/main' into wip/1473-rex-render
- `2a17e6801` foafnaut-ios: canvas frame cost left open, issue 1502 (rule 14)
- `674a1f2ca` foafnaut: nativeLinkHit keeps targetJSON and adds the link box; test follows (issue 1473)
- `451f2b860` Merge remote-tracking branch 'origin/main' into wip/1473-ios-paste
- `20e523425` iOS start request test: --lib draws the offline page through the view host's engine requests (issue 1473)
- `0d1c53a7c` Android app: profileable from the shell, for simpleperf on the device (issue 1495)
- `fec497cbc` Merge remote-tracking branch 'origin/main' into wip/1473-ios-paste
- `d4c177954` Foafnaut Android: render thread, frame loop through script wakes, kept pipelines and surface replacement, no fc-list on Android, pipeline an
- `c1dc3dd33` Merge remote-tracking branch 'origin/main' into wip/1495-android-first-run
- `c6622fffc` Android test: checks for the render thread, the surface replacement and the system font expected failure (issue 1495)
- `f6031f11a` Foafnaut Android: record section 13 (first phone run, four defects) and skill: threads rule, simpleperf commands, traps 12 to 17 (issue 1495
- `62c63d1b9` Android host: post the keyboard state to the main thread only when it changes (issue 1495)
- `45c3b1c66` Foafnaut Android: Vulkan pipeline cache in the code cache directory, build id on libfoafnaut.so, tools/android/symbolize.py (issue 1495)
- `9951133d8` Foafnaut Android record 13.6 and skill: device profile, pipeline cache, steady frames, memory commands, symbolize (issue 1495)
- `a6a1794fb` Merge remote-tracking branch 'origin/main' into wip/1473-ios-paste
- `c07c4d7e9` CLAUDE.md: owner goal of 2026-12-07, mobile Foafnaut browsers on iOS and Android with LWS pods
- `3b0e2c3d9` CLAUDE.md: owner permission for the night of 2026-12-07 (mobile builds and installs)
- `f696171ac` Merge remote-tracking branch 'origin/main' into wip/1495-android-first-run
- `bc3ae1276` Foafnaut Android record 13.7: APK link, build id, tests (issue 1495)

