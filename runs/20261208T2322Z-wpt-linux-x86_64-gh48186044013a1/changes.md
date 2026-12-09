### Since the previous full run: +208 subtests (+0.0091 points)

Previous: `20261208T2148Z-wpt-linux-x86_64-gh48169243502a1`, core `a4f39b03d`, 92.7614%. This run: core `7d35dbb5a`, 92.7705%; 12 commits between.
Tests that lost subtests: 3 (-5); that gained: 21 (+213). Page outcomes: OK +14, STALL +1, TIMEOUT -15.

**Directories that fell** (2; the first 2)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| fetch | 13,329 | 8,835 | 8,833 | -2 |
| html/rendering | 11,730 | 10,166 | 10,165 | -1 |

**Directories that rose** (7; the first 7)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| html/semantics | 22,784 | 15,770 | 15,958 | +188 |
| html/infrastructure | 1,664 | 989 | 999 | +10 |
| service-workers | 3,269 | 1,392 | 1,399 | +7 |
| custom-elements | 4,985 | 3,830 | 3,833 | +3 |
| html/browsers | 3,327 | 799 | 800 | +1 |
| mimesniff | 3,899 | 2,630 | 2,631 | +1 |
| xhr | 2,387 | 1,870 | 1,871 | +1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 3 directories, the first 3)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| fetch/content-type | 2 | 1 |
| html/semantics | 2 | 1 |
| html/rendering | 1 | 1 |

**Tests that lost most** (the first 3 of 3)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /fetch/content-type/response.window.html | 57 | 55 | 121 |
| /html/semantics/forms/form-submission-0/constructing-form-data-set.html | 10 | 8 | 13 |
| /html/rendering/non-replaced-elements/the-fieldset-and-legend-elements/legend-sans-fieldset-display.html | 9 | 8 | 9 |

**Commits between** (12)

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

