### Since the previous full run: -55 subtests (-0.0024 points)

Previous: `20261207T1030Z-wpt-linux-x86_64-gh47800725671a1`, core `8f4f17e6f`, 92.7823%. This run: core `e21288ff6`, 92.7799%; 14 commits between.
Tests that lost subtests: 29 (-67); that gained: 7 (+12). Page outcomes: CRASH -1, ERROR +44, OK -26, STALL +2, TIMEOUT -19.

**Directories that fell** (6; the first 6)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| pointerevents | 2,779 | 1,584 | 1,526 | -58 |
| html/rendering | 11,730 | 10,168 | 10,166 | -2 |
| html/dom | 72,479 | 69,941 | 69,940 | -1 |
| html/editing | 877 | 553 | 552 | -1 |
| mathml | 4,678 | 1,588 | 1,587 | -1 |
| uievents | 497 | 401 | 400 | -1 |

**Directories that rose** (4; the first 4)

| directory | Chrome | before | after | change |
| --- | ---: | ---: | ---: | ---: |
| css/css-values | 10,509 | 6,274 | 6,279 | +5 |
| css/css-grid | 16,049 | 11,308 | 11,310 | +2 |
| html/semantics | 22,767 | 15,772 | 15,773 | +1 |
| resize-observer | 135 | 82 | 83 | +1 |

**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; 8 directories, the first 8)

| directory | subtests lost | tests |
| --- | ---: | ---: |
| pointerevents | 57 | 21 |
| html/semantics | 3 | 2 |
| html/rendering | 2 | 1 |
| html/dom | 1 | 1 |
| html/editing | 1 | 1 |
| mathml/relations | 1 | 1 |
| pointerevents/compat | 1 | 1 |
| uievents/click | 1 | 1 |

**Tests that lost most** (the first 29 of 29)

| test | before | after | Chrome |
| --- | ---: | ---: | ---: |
| /pointerevents/pointerevent_releasepointercapture_events_to_original_target.html?pen | 16 | 0 | 17 |
| /pointerevents/pointerevent_releasepointercapture_events_to_original_target.html?touch | 16 | 0 | 17 |
| /pointerevents/pointerevent_suppress_compat_events_on_click.html | 4 | 1 | 4 |
| /pointerevents/pointerevent_suppress_compat_events_on_drag_mouse.html | 4 | 1 | 4 |
| /html/rendering/non-replaced-elements/tables/table-attribute.html | 37 | 35 | 58 |
| /html/semantics/interactive-elements/the-dialog-element/dialog-popover-closedby-complex.html | 4 | 2 | 40 |
| /pointerevents/pointerevent_setpointercapture_pointerup_mouse.html | 2 | 0 | 2 |
| /pointerevents/pointerevent_setpointercapture_relatedtarget.html | 2 | 0 | 2 |
| /html/dom/documents/dom-tree-accessors/document.head-01.html | 1 | 0 | 1 |
| /html/editing/dnd/platform/mousedown-drag-select-input-display-change.html | 1 | 0 | 3 |
| /html/semantics/popovers/popover-light-dismiss-hint.html | 7 | 6 | 10 |
| /mathml/relations/html5-tree/attribute-overflow.html | 3 | 2 | 3 |
| /pointerevents/compat/pointerevent_touch-action_two-finger_interaction.html | 1 | 0 | 2 |
| /pointerevents/pointerevent_disabled_form_control.html?pen | 1 | 0 | 1 |
| /pointerevents/pointerevent_disabled_form_control.html?touch | 1 | 0 | 1 |
| /pointerevents/pointerevent_pointermove_isprimary_same_as_pointerdown.html?mouse | 1 | 0 | 1 |
| /pointerevents/pointerevent_releasepointercapture_pointerup_mouse.html | 1 | 0 | 2 |
| /pointerevents/pointerevent_releasepointercapture_pointerup_touch.html | 1 | 0 | 1 |
| /pointerevents/pointerevent_releasepointercapture_release_right_after_capture.html?mouse | 1 | 0 | 1 |
| /pointerevents/pointerevent_releasepointercapture_release_right_after_capture.html?pen | 1 | 0 | 1 |
| /pointerevents/pointerevent_releasepointercapture_release_right_after_capture.html?touch | 1 | 0 | 1 |
| /pointerevents/pointerevent_sequence_at_implicit_release_on_click.html?mouse | 1 | 0 | 2 |
| /pointerevents/pointerevent_setpointercapture_override_pending_capture_element.html?pen | 1 | 0 | 1 |
| /pointerevents/pointerevent_setpointercapture_override_pending_capture_element.html?touch | 1 | 0 | 1 |
| /pointerevents/pointerevent_setpointercapture_pointerup_touch.html | 1 | 0 | 1 |
| /pointerevents/pointerevent_touch-action-button-none-test_touch.html | 1 | 0 | 1 |
| /pointerevents/pointerevent_touch-action-inherit_child-auto-child-none_touch.html | 1 | 0 | 1 |
| /pointerevents/pointerevent_touch-action-inherit_child-pan-x-child-pan-y_touch.html | 1 | 0 | 1 |
| /uievents/click/click_event_target_child_parent.html | 1 | 0 | 1 |

**Commits between** (14)

- `cb6900c58` Foafnaut: expected failure for line-height normal from font metrics (issue 1485)
- `7e9623575` HTTP/1.1 client: decide response framing in Lean, read to close (issue 1480)
- `9ca8c7290` HTTP/1.1 framing theorems; te-not-chunked-read-to-close passes (issue 1480)
- `e20017b4c` claims: te-not-chunked case now read to close (issue 1480)
- `28cb38fa5` Rendering: line-height normal from the font's metrics (issue 1485)
- `3a7a5def2` Foafnaut: viewport meta width from Boring mode on iOS; page scripts see the layout width (issue 1473)
- `f2fd7fa00` Merge remote-tracking branch 'origin/main' into wip/1485-line-height
- `3d367704f` Layout differential record: line-height normal, Boring mode viewport, numbers before and after (issues 1485, 1473)
- `de5831f70` CLAUDE.md: owner decision, long-press menu drawn by Lean on iOS
- `b5fc3b57a` CLAUDE.md: owner decision, Apple Developer Program
- `2959cc46c` Merge remote-tracking branch 'origin/main' into wip/1480-read-to-close
- `d34a8f25f` Merge remote-tracking branch 'origin/main' into wip/1485-line-height
- `c7c78a43e` iOS: Settings shows 'Build: <commit>' read from the app's Info.plist (issue 1473)
- `e21288ff6` iOS runtime test crate includes build_id.rs; foafnaut-ios: new modules need a #[path] line (rule 14)

