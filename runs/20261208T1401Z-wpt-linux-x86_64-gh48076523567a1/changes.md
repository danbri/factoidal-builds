### Since the previous full run: +1 subtests (+0.0000 points)

Previous: `20261208T0956Z-wpt-linux-x86_64-gh48034559644a1`, core `78bb4353d`, 92.7615%. This run: core `76a2d999e`, 92.7615%; 26 commits between.
Tests that lost subtests: 1 (-1); that gained: 2 (+2). Page outcomes: OK -1, TIMEOUT +1.

**Directories that fell** (1; the first 1)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| html/semantics | 22,784 | 15,773 | 15,772 | -1 |

**Directories that rose** (2; the first 2)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| html/rendering | 11,730 | 10,165 | 10,166 | +1 |
| preload | 960 | 242 | 243 | +1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 1 directories, the first 1)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| html/semantics | 1 | 1 |

**Tests that lost most** (the first 1 of 1)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /html/semantics/embedded-content/the-iframe-element/content_document_changes_only_after_load_matures.html | 1 | 0 | 1 |

**Commits between** (26)

- `f9be6c9a5` Android first use: a shader for each set of draw kinds, engine thread priority, font index, cover colour, canvas fallback reason (issue 1495
- `c90814058` WebLayers: kinds in the pending section tasks; native-core Scene kinds by serde default; skill traps 24 to 26 (issue 1495)
- `5aa98dedc` WebAudio resampler kernel table made at first use, not at library start (402 M instructions); layers gate takes no plan for pixel rasters; r
- `b54c0e457` Merge origin/main into wip/1495-first-use
- `6a35761d6` Record 15.5: gate results at scale 2 and 3 (issue 1495)
- `56cf06841` Record 15.7: instructions after the kernel table change (issue 1495)
- `49ad4f00e` Merge origin/main (GPU canvas, issue 1502) into wip/1495-first-use
- `91bd61e4d` Record 15.8 and skill: APK of 49ad4f00e3, tests, phone steps (issue 1495)
- `191cb4e48` Particle Rex SLOPES: dive rule (hold downhill = speed, let go uphill = fly), hill runs, hero outline
- `bf0eb9948` Skill: gate pages rerun with the merged library (issue 1495)
- `ad327b01c` Merge origin/main into wip/1495-first-use
- `5943a321a` Android: bundle the offline page (Particle Rex) and give it to the view host
- `77639af5d` CLAUDE.md: Foafnaut platform parity, classical layout, AI (owner, 2026-12-08)
- `569c3f734` Foafnaut desktop: bookmarks and history in the remote LWS pod (issue 1500)
- `bed67f2aa` Records and skill: the desktop pod sync, the polling trap (issue 1500)
- `f6bd3997f` Foafnaut phones: text input in page controls; Settings at device width (issue 1473)
- `bd9f36c3a` Skills: text input in page controls on the phones (issue 1473)
- `b9d9fe4ef` test_page_text_input: a tall window, so that the forms need no scroll (issue 1473)
- `c1917ea72` HTTP/2 record: relation to the HTTPS transport setting (issue 1330)
- `01268da25` Expected-failure test: address-bar search ignores pod-only history (issue 1515)
- `54e8939e8` Settings: HTTPS transport labels state the HTTP version (issue 1330)
- `918a0db85` Android view host: keep the wgpu surface when surfaceChanged gives the same window
- `41d1c92b3` Record: where Foafnaut keeps bookmarks and history; no local LWS server (issue 1500)
- `4111872c5` Android view host: the keyboard bit of a tick follows the page text control (issue 1495)
- `d67ffb2fe` Pod test: check the macOS Keychain text of the Settings pod section (issue 1500)
- `76a2d999e` Desktop host: Settings test reads the pod section text; macOS build notes (issue 1500)

