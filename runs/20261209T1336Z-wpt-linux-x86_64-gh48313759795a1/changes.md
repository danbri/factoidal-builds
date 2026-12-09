### Since the previous full run: +1,936 subtests (+0.0849 points)

Previous: `20261209T1241Z-wpt-linux-x86_64-gh48304115088a1`, core `dc883a5be`, 93.1341%. This run: core `747541e7e`, 93.2190%; 23 commits between.
Tests that lost subtests: 2 (-2); that gained: 260 (+1,938). Page outcomes: ERROR -7, OK +50, TIMEOUT -43.

**Directories that fell** (1; the first 1)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| third_party/test262 | 53,871 | 48,216 | 48,215 | -1 |

**Directories that rose** (19; the first 19)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| referrer-policy | 8,815 | 6,044 | 6,946 | +902 |
| editing/other | 16,742 | 14,263 | 14,886 | +623 |
| html/semantics | 22,852 | 16,432 | 16,539 | +107 |
| html/canvas | 6,447 | 4,174 | 4,271 | +97 |
| cookies | 1,298 | 665 | 755 | +90 |
| fetch | 13,329 | 8,901 | 8,941 | +40 |
| html/cross-origin-embedder-policy | 608 | 133 | 165 | +32 |
| webdriver | 10,592 | 3,249 | 3,269 | +20 |
| css/css-sizing | 6,759 | 5,233 | 5,242 | +9 |
| html/anonymous-iframe | 57 | 1 | 6 | +5 |
| html/dom | 72,479 | 69,970 | 69,972 | +2 |
| html/webappapis | 3,694 | 3,104 | 3,106 | +2 |
| webmessaging | 318 | 202 | 204 | +2 |
| css/css-flexbox | 4,941 | 3,912 | 3,913 | +1 |
| html/browsers | 3,327 | 927 | 928 | +1 |
| html/infrastructure | 1,664 | 1,012 | 1,013 | +1 |
| html/rendering | 11,730 | 10,319 | 10,320 | +1 |
| webcodecs | 4,563 | 3,163 | 3,164 | +1 |
| webidl | 838 | 653 | 654 | +1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 2 directories, the first 2)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| html/anonymous-iframe | 1 | 1 |
| third_party/test262 | 1 | 1 |

**Tests that lost most** (the first 2 of 2)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /html/anonymous-iframe/embedding.tentative.https.window.html?11-11 | 1 | 0 | 1 |
| /third_party/test262/test/built-ins/Temporal/PlainMonthDay/prototype/with/subclassing-ignored.test262.html | 1 | 0 | 1 |

**Commits between** (23)

- `bdeaae0c6` CLAUDE.md: owner 2026-12-09, mobile text size scale and default from screenshots (issue 1568)
- `fdff9e509` portfolio.html is a demo list, not the portfolio: title, Hub link and new tab link renamed (owner, 2026-12-09: the portfolio is new work, is
- `6f2c3bbd8` CLAUDE.md: owner 2026-12-09, portfolio: do not over-push RDF, no security or crypto claims
- `02f31d193` CLAUDE.md: owner 2026-12-09, portfolio pages show no numbers
- `e410a8637` Portfolio design record: demos in order, each with one claim and its evidence (issue 1570)
- `ab1bf09ca` RDFC-1.0: low default limit of Hash N-Degree Quads calls on every shipped surface (issue 1565)
- `2d086269f` createImageBitmap: resizeWidth or resizeHeight 0 rejects with InvalidStateError (issue 1557); WPT not yet measured
- `b53631e52` getContext (issue 1557): 2D settings read once in WebIDL order, and converted before the context mode is checked (element and OffscreenCanva
- `5ea310f49` FontFace and self.fonts in worker scopes (CSS Font Loading 3 §2.5, issue 1557); a face's url resolves against the worker's URL; WPT not yet 
- `9550d6645` img: a request started before the window's load event delays it, connected or not (HTML 4.8.4.3, issue 1557); WPT not yet measured
- `1dc70f6a5` Portfolio 1.1: the WPT score page, style sheet, cover page, evidence and check tools (issue 1570)
- `7580c921b` Issue 1549: BMP images, CORS-clean image pixels for canvas, image size in layout, MathML links
- `366c89eef` Issue 1549: element referrerpolicy kept, self.origin from Lean, typed import() rejected in the call
- `6f744fc0b` Portfolio 1.1: Chrome, Firefox and Safari shares on the same WPT subtests (issue 1570)
- `fb4abac6b` Portfolio part 4, first version: every listed claim with its checks; test.sh runs the evidence check (issue 1570)
- `7049a7114` Portfolio 1.2: CSS grid, flexbox and tables beside Chrome (issue 1570)
- `8aa7f76eb` WebDriver: closed shadow roots, action origin checks, await in scripts, frame paths (issue 1547)
- `c39da8581` Portfolio 1.3: writing systems beside Chrome; Chromium capture with font hinting off (issue 1570)
- `a1ff0aed1` Editing: div wrapper for a line with an inline p or div; select content not editable; empty inline host keeps its line
- `66a2c6ce3` Mutation records for the changes Lean makes in editing; insertText newline keeps overrides
- `fbf0d3e76` Editing: Enter with the caret in a select makes the paragraph before the select
- `7dde3dd63` Text controls: copy, cut, paste, undo and redo
- `747541e7e` Host state: the four editing fields in one sub-structure (HostEdits)

