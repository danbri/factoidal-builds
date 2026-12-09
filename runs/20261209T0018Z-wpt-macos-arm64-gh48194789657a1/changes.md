### Since the previous full run: +224 subtests (+0.0098 points)

Previous: `20261208T1431Z-wpt-macos-arm64-gh48082481126a1`, core `76a2d999e`, 92.7628%. This run: core `894ce528a`, 92.7726%; 31 commits between.
Tests that lost subtests: 5 (-8); that gained: 27 (+232). Page outcomes: ERROR +1, OK +17, STALL -1, TIMEOUT -17.

**Directories that fell** (3; the first 3)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| fetch | 13,329 | 8,845 | 8,843 | -2 |
| html/rendering | 11,730 | 10,168 | 10,166 | -2 |
| preload | 960 | 243 | 242 | -1 |

**Directories that rose** (7; the first 7)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| html/semantics | 22,784 | 15,774 | 15,980 | +206 |
| html/infrastructure | 1,664 | 989 | 999 | +10 |
| service-workers | 3,269 | 1,392 | 1,399 | +7 |
| custom-elements | 4,985 | 3,830 | 3,833 | +3 |
| html/browsers | 3,327 | 799 | 800 | +1 |
| mimesniff | 3,899 | 2,630 | 2,631 | +1 |
| xhr | 2,387 | 1,868 | 1,869 | +1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 4 directories, the first 4)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| html/semantics | 3 | 2 |
| fetch/content-type | 2 | 1 |
| html/rendering | 2 | 1 |
| preload | 1 | 1 |

**Tests that lost most** (the first 5 of 5)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /fetch/content-type/response.window.html | 57 | 55 | 121 |
| /html/rendering/non-replaced-elements/tables/table-attribute.html | 37 | 35 | 58 |
| /html/semantics/forms/form-submission-0/constructing-form-data-set.html | 10 | 8 | 13 |
| /html/semantics/embedded-content/the-img-element/list-of-available-images-does-not-coalesce-in-flight-requests.sub.tentative.html | 1 | 0 | 1 |
| /preload/link-header-preload-nonce.html | 1 | 0 | 2 |

**Commits between** (31)

- `7f0a13dce` Phone hosts: a tap on a scrolled page carries the shown scroll to hitAt (issue 1518)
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
- `60d0b23e9` Phone routine: pass app launch arguments after -- so devicectl does not read them as its options (rule 14)
- `127bc4efe` CLAUDE.md: owner decision of 2026-12-08, HTML forms and page scripts first
- `03ca608a6` CHANGELOG 0.42.0: all work from 0.41.0 to 2026-12-08, test numbers of 2026-12-08 (issue 1406)
- `48b43e2e5` Forms and page-script baseline from existing WPT and Test262 runs
- `143c617df` Tail-recursion gate: list the Repr functions of JSON-LD fromRdf's value tree (issue 1529); the gate failed on every Lean Linux build since b
- `3dc539350` Design record: agent identity and delegation in the browser (WAG, WebMCP, Foafnaut)
- `1cf5e0ca5` Forms: urlencoded, text/plain and multipart/form-data bodies in Lean, with file entries and script entry lists (issue 1530)
- `5e14a7712` CLAUDE.md: owner decision of 2026-12-08, cross-platform behaviour in Lean
- `cf66b332b` Binary budget: web-render.wasm to 59,153,469 B, the measured size of main (owner-approved 2026-12-08); CLAUDE.md records the permission
- `e3aeddd61` Authorization server: Workload Authorization Grant in Lean, off by default; Foafnaut agent grant decision in Lean (issue 1535)
- `79dc0ba60` Forms: POST into a frame with all three encoding types; formdata event in submission; text/plain frame documents (issue 1530)
- `7d35dbb5a` svg_test: a shader for each set of draw kinds (f9be6c9a53) — pages with the same kinds share a shader; no path, no winding code. Release 0.4
- `f86ff9598` Dataflow inventory: name the new L4Factoidal/Agent directory (release 0.42.0 Lean gate)
- `894ce528a` Select: the selectedness setting algorithm as a Lean step after each DOM change (issue 1534)

