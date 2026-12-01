### Since the previous full run: -2 subtests (-0.0001 points)

Previous: `20261201T0741Z-wpt-linux-x86_64-gh46600348898a1`, core `a171be547`, 92.8185%. This run: core `e59d3f2b1`, 92.8184%; 36 commits between.
Tests that lost subtests: 2 (-2); that gained: 0 (+0). Page outcomes: STALL +1, TIMEOUT -1.

**Directories that fell** (2; the first 2)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| preload | 956 | 243 | 242 | -1 |
| referrer-policy | 8,815 | 5,754 | 5,753 | -1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 2 directories, the first 2)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| preload | 1 | 1 |
| referrer-policy/gen | 1 | 1 |

**Tests that lost most** (the first 2 of 2)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /preload/link-header-preload-nonce.html | 1 | 0 | 2 |
| /referrer-policy/gen/srcdoc-inherit.http-rp/no-referrer/iframe-tag.http.html | 12 | 11 | 12 |

**Commits between** (36)

- `5fa7710c7` Track the BubbleWrap migration against the shipped desktop host
- `e875662e1` Track physical scroll, pending URL and native window acceptance
- `98553651f` Audit every TypeScript source and expand the desktop parity checklist
- `6fbaaa4e2` Record native controls and paired Linux WPT results
- `96e630e25` Record the full paired WPT results and corrected controls builds
- `733a5b860` Record signed preview and visible Linux control receipts
- `b5c250194` Record native real-page smoke and GOV.UK failure
- `b4c325b92` Record Slashdot cookie behaviour on signed Mac preview
- `fcef7f235` Record combined native host control replay
- `80b5ea4e9` Record desktop draft CI source and failed gates
- `4d36c92b4` Record exact BubbleWrap package acceptance results
- `3a5b8aa02` Record the native desktop clipboard replay
- `ac2328a81` Record paired WPT scores and the exact Linux startup comparison
- `02c00db0d` Record the verified Apple Silicon desktop candidate
- `acdc5e19f` Distinguish verified desktop controls from remaining parity work
- `19c333e65` Audit the shipped BubbleWrap migration and remaining gaps
- `63f3e6df1` Record exact BubbleWrap parity receipts and pending checks
- `6f7203b12` Record exact BubbleWrap preview checks and live page baselines
- `d6a13efa5` Record launcher landing and corrected parity build pins
- `f86443237` Record tested desktop packages and next-stage timings gate
- `530be4e75` Record the exact Linux desktop parity replay
- `ba116fd73` Record paired WPT and signed live-page measurements
- `746b478fe` Record the staged package and progressive frame evidence
- `d34e68084` Record the landed Mac launcher recovery change
- `44d2105f1` Verify the everyday controls on the published native package
- `e7a90ef12` Report the actual filename after a download collision
- `2222271e1` Keep an interrupted attachment in the download Console
- `f6609c967` Check that an oversized attachment retains its download failure
- `e4729f62c` Record the exact Lean download candidate controls replay
- `483401e3d` Record the landed Lean download authority change
- `05c91e20b` Record the exact download follow-up package and visible replay
- `9f62659ee` Record the signed progressive Apple Silicon preview checks
- `f52bbd8f1` Verify all everyday controls on the final Linux candidate
- `3c405db8d` Report the actual download outcome in the Console
- `9ddfb380c` Record the merged BubbleWrap controls follow-up
- `e59d3f2b1` Track BubbleWrap desktop migration and UX parity

