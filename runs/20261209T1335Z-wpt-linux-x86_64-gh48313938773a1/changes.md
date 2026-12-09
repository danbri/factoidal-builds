### Since the previous full run: +259 subtests (+0.0114 points)

Previous: `20261209T1336Z-wpt-linux-x86_64-gh48313759795a1`, core `747541e7e`, 93.2190%. This run: core `9fae60660`, 93.2303%; 25 commits between.
Tests that lost subtests: 2 (-2); that gained: 261 (+261). Page outcomes: ERROR -1, OK +5, STALL -4.

**Directories that rose** (1; the first 1)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| third_party/test262 | 53,871 | 48,215 | 48,474 | +259 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 1 directories, the first 1)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| third_party/test262 | 2 | 2 |

**Tests that lost most** (the first 2 of 2)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /third_party/test262/test/staging/sm/String/internalUsage.test262.html | 1 | 0 | 1 |
| /third_party/test262/test/staging/sm/extensions/quote-string-for-nul-character.test262.html | 1 | 0 | 1 |

**Commits between** (25)

- `8dbd10ec0` Editing tests: expected failure for copy, cut, paste, undo, redo in the document (issue 1558)
- `10aa5ad0f` Portfolio 1.4: SVG beside Chrome (issue 1570)
- `a80ede361` Portfolio: commit the comparison pictures (the lab's .gitignore ignored *.png); pictures only for pages with a pictures section (issue 1570)
- `9db49b87c` Portfolio 1.5: forms that work (issue 1570)
- `e80180b29` New tab page: the Showcase card links the portfolio after the intro (issue 1570)
- `2ec3acf8c` Portfolio 3d: XSLT 4.0 in the browser (issue 1570)
- `23579a975` Intl: language tags, getCanonicalLocales, Locale, supportedValuesOf, in Lean (issues 1548, 505)
- `cd4061ca4` Portfolio 3e: verified cryptography in the page (issue 1570)
- `3debc6f39` Portfolio 3b: SPARQL built into the browser (issue 1570)
- `d7550abca` Portfolio: record of what is built, the measures chosen and what is not built; Hub index links the portfolio (issue 1570)
- `ebcaf5ef4` iOS async host: frame trace records; render thread stall record (issue 1553)
- `07628705a` PageGpu: theorems that page GPU commands name only their own page's objects (issue 1577)
- `f71e40df0` Portfolio cover: a measured result under each page title (issue 1570)
- `79117aeb3` iOS async host: scripted drags scroll; queued moves merge (issue 1553)
- `aecce838e` iOS/Android view host: frame trace gives shown and the display time (issue 1553)
- `75233daa2` native-renderer: replay of page WebGPU and WebGL host commands (issue 1311)
- `6500622fb` foafnaut-native-desktop skill: how the macOS package follows main, and the 2026-12-01 publish failure
- `b8101dbda` Portfolio: no measured figures on the pages, no cryptography page, linked data as one demo (owner, 2026-12-09; issue 1570)
- `d4f8af484` Net.Xhr: at most 6 fetches per connection group and 256 per page go to the host (issue 1564)
- `4d73d134c` wpt-score.py run: kill a test's whole process tree at a thread, process or open-file limit; restart an overloaded WPT server (issue 1564)
- `92207cb7c` skills/wpt-runs: the trap of a page that opens connections without end, and the runner's watchdog (issue 1564)
- `a9d920a9a` native-renderer: page GPU canvases in composite frames (issue 1311)
- `a69c0f32c` Portfolio: part 3 'Built into the browser'; a modest SPARQL page; old page data removed (issue 1570)
- `b3e6c8b8c` Native hosts replay page WebGPU and WebGL turns (issue 1311)
- `9fae60660` foafnaut-native-desktop skill: get the terminal log first when the desktop app closes

