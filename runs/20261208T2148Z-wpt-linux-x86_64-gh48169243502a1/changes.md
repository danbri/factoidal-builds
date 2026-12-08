### Since the previous full run: -2 subtests (-0.0001 points)

Previous: `20261208T1945Z-wpt-linux-x86_64-gh48145701525a1`, core `7f0a13dce`, 92.7615%. This run: core `a4f39b03d`, 92.7614%; 16 commits between.
Tests that lost subtests: 4 (-5); that gained: 3 (+3). Page outcomes: OK +3, TIMEOUT -3.

**Directories that fell** (3; the first 3)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| html/semantics | 22,784 | 15,773 | 15,770 | -3 |
| html/editing | 956 | 555 | 554 | -1 |
| preload | 960 | 243 | 242 | -1 |

**Directories that rose** (3; the first 3)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| html/dom | 72,479 | 69,940 | 69,941 | +1 |
| html/interaction | 844 | 396 | 397 | +1 |
| html/rendering | 11,730 | 10,165 | 10,166 | +1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 3 directories, the first 3)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| html/semantics | 3 | 2 |
| html/editing | 1 | 1 |
| preload | 1 | 1 |

**Tests that lost most** (the first 4 of 4)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /html/semantics/embedded-content/the-iframe-element/iframe-loading-lazy-load-event.html | 2 | 0 | 2 |
| /html/editing/dnd/platform/mousedown-drag-select-input-display-change.html | 1 | 0 | 3 |
| /html/semantics/embedded-content/the-img-element/available-images-onload.html | 1 | 0 | 1 |
| /preload/link-header-preload-nonce.html | 1 | 0 | 2 |

**Commits between** (16)

- `6db083ca8` Settings: TLS platform trust store label follows the host platform (Android shows Android, not Apple SecTrust)
- `4a20599cf` Design record and read-only probe: LLM enrichment of Foafnaut pod bookmarks and history
- `c4a6a6a26` lws-solid skill: the local lws-serve is the Deno desktop host only (issue 1500)
- `2c11dbff7` CLAUDE.md: owner decision on LLM enrichment against the cloud pod (issue 1522)
- `358f5c607` pod enrichment: first runnable bookmark enrichment tool (issue 1522)
- `a7c060f4d` pod enrichment: record of the first enrichment on the Fly pod (issue 1522)
- `99e922925` Page text input: a value write does not restyle the whole document (issue 1518)
- `3091a7a93` WebSystemFonts.tableChecksum: UInt32 sum, no 2^32 literal parsed at each call (issue 1518)
- `aa23262b3` Script commands: a value write takes the place of the control's earlier one (issue 1518)
- `7375872bf` Foafnaut: start on the new tab page, with RSS and Atom feeds parsed in Lean
- `f89a2d6a1` Foafnaut start page and feeds: engine test, design record, skills (issue 1524)
- `687739258` native-desktop TLS tests: the deadline test uses a fixture trust anchor; the system trust test needs SSL_CERT_FILE unset (issue 1524)
- `bcd93afce` Feeds and pod sync: no wire while the host is in Tor mode (issue 1524)
- `13b51f035` New tab page: no redraw after a feed fetch while the page holds the person's input (issue 1524)
- `77862f8dd` iOS frame path: fewer pictures after 20 s on the ident page is the page, not a defect (issue 1381)
- `a4f39b03d` Phone hosts: paste and Select All in a page text control (issue 1518)

