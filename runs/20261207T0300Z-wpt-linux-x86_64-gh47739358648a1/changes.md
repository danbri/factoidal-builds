### Since the previous full run: +1 subtests (+0.0000 points)

Previous: `20261207T0128Z-wpt-linux-x86_64-gh47729250799a1`, core `73ff37dea`, 92.7949%. This run: core `d89cb3046`, 92.7950%; 32 commits between.
Tests that lost subtests: 1 (-1); that gained: 2 (+2). Page outcomes: OK +1, STALL -2, TIMEOUT +1.

**Directories that rose** (1; the first 1)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| preload | 956 | 242 | 243 | +1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 1 directories, the first 1)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| third_party/test262 | 1 | 1 |

**Tests that lost most** (the first 1 of 1)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /third_party/test262/test/built-ins/RegExp/prototype/sticky/this-val-invalid-obj.test262.html | 1 | 0 | 1 |

**Commits between** (32)

- `937d36eca` Record native UI migration integration sequence and parity gates
- `73f4e931e` Unify native browser transport and rendering across platform hosts
- `c038a8a0a` Bound Float16 kernel checks with separately proved blocks
- `e7f83b8b5` Restore Lean-admitted default input sessions in the native browser
- `7291cd24b` Share browser navigation and restore CSS runtime and layout transport
- `7e68e95d0` Repair browser SVG cascade, exact frame numbers and iOS cancellation
- `30cb8c247` Verify URL and file SVG rendering and measure browser transport
- `7fee6adb4` Restore native browser script and sound Settings through Lean
- `7843b0090` Include runtime Settings in the browser hygiene root
- `22af61b0c` Verify native Settings lifecycle and optimized browser transport
- `b5e35bece` Share browser loading continuations and document inputs across native hosts
- `9224b04bb` Retain stable session identity for browser accessibility
- `249f90d0f` Integrate browser chrome and hit frames with the shared compositor
- `8515931df` Record source-matched browser compositor validation and timings
- `5e193b5ab` Move document startup count into Lean and reuse checked build metadata
- `d891c280e` Enforce Linux renderer binary checks and record build-cache evidence
- `3f0a2c6dd` Share Lean-owned startup with UIKit and export Lake development caches
- `8dd60bea4` Keep optional Lake receipt failures outside native build gates
- `3ae709b36` phone routine: stage perf/phone-records.py in the host tree
- `50dab43e5` build-web-render: build the native HTTP codec in --source-only mode too
- `e11017316` Record owner decisions for Foafnaut iOS stage 4
- `6f157cfda` iOS view host: browser adapter for native-core Browser (issue 1473 step 1)
- `91417f32a` iOS host: engine browser chrome, address keyboard and offline navigation (issue 1473 step 1)
- `b2979ac4e` iOS host: hide-keyboard button above the software keyboard (issue 1473)
- `42d718c95` iOS host: load the bundled fonts that the engine chooses (issue 1473)
- `07cc1d97c` iOS app: bundle the pinned OFL fonts and give them to the view host (issue 1473)
- `33e9433c6` Record owner decision: foafnaut:// addresses for built-in pages
- `bf7bfec3b` Foafnaut: foafnaut:// is the canonical address of the browser's own pages
- `2de4a97db` WebRoute: canonical-address theorem and checks compile
- `ef3b474f0` Merge remote-tracking branch 'origin/wip/1473-foafnaut-scheme' into claude/brave-darwin-8j862e
- `937d61376` Foafnaut address field: draw non-ASCII text from the shaped word (issue 1473)
- `d89cb3046` Foafnaut engine: shape the address with the held faces; op shellPlace (issue 1473)

