#!/usr/bin/env bash
# Resolve which danbri/factoidal-core commit to build, and whether to build.
#
# Inputs (env): INPUT_REF (branch, tag or 40-hex commit; empty = default),
#   FORCE ("true" to rebuild a commit that already has releases),
#   EVENT (github.event_name), GH_TOKEN, GITHUB_OUTPUT, GITHUB_REPOSITORY.
# Default ref: `main` if core has it, else `claude/core-split` (the branch
# the 2026-10-09 split was pushed to; the owner renames it to main).
# Outputs: ref, sha, short (12 hex), proceed, foafnaut (true|false),
#   foafnaut_native_macos (true|false; requires the BubbleWrap package script),
#   foafnaut_web (true|false; requires the page and Lean engine source),
#   foafnaut_linux_browser (true|false; requires the bundle builder and window check),
#   macos (true|false: run the macOS jobs; scripts/resolve-macos.sh), nightly (true|false).
set -euo pipefail
CORE_URL="https://github.com/${CORE_REPO:-danbri/factoidal-core}"
REF="${INPUT_REF:-}"
# A push that changes requests/build.txt asks for a build of the core commit
# named on its first non-comment line (see requests/README.md). Scheduled runs
# have never started in this repository, and a push to core cannot start this
# workflow without a cross-repository token, so this file is how a core
# commit reaches a build.
REQUESTED=false
if [ -z "$REF" ] && [ "${EVENT:-}" = push ] && [ -f requests/build.txt ]; then
  CHANGED=""
  if [ -n "${PUSH_BEFORE:-}" ] && [ "${PUSH_BEFORE}" != 0000000000000000000000000000000000000000 ]; then
    CHANGED="$(gh api "repos/$GITHUB_REPOSITORY/compare/${PUSH_BEFORE}...${PUSH_AFTER}" \
               --jq '.files[].filename' 2>/dev/null || true)"
  fi
  if printf '%s\n' "$CHANGED" | grep -qx 'requests/build.txt'; then
    REQ="$(grep -vE '^[[:space:]]*(#|$)' requests/build.txt | head -n 1 | awk '{print $1}')"
    if [[ "$REQ" =~ ^[0-9a-f]{40}$ ]]; then
      REF="$REQ"; REQUESTED=true
    else
      echo "::error::requests/build.txt: first line is not a 40-hex core commit: '$REQ'"; exit 1
    fi
  fi
fi
if [ -z "$REF" ]; then
  # Exact match: `git ls-remote URL main` also matches refs/heads/claude/main.
  if git ls-remote "$CORE_URL" refs/heads/main | grep -q 'refs/heads/main$'; then
    REF=main
  else
    REF=claude/core-split
  fi
fi
if [[ "$REF" =~ ^[0-9a-f]{40}$ ]]; then
  SHA="$REF"
else
  SHA="$(git ls-remote "$CORE_URL" "refs/heads/$REF" "refs/tags/$REF" "refs/tags/$REF^{}" \
         | awk -v h="refs/heads/$REF" -v t="refs/tags/$REF" '
           $2 == h { branch = $1 }
           $2 == t { tag = $1 }
           $2 == t "^{}" { peeled = $1 }
           END {
             if (branch) print branch
             else if (peeled) print peeled
             else if (tag) print tag
           }')"
fi
[ -n "$SHA" ] || { echo "::error::cannot resolve $REF in $CORE_URL"; exit 1; }
SHORT="${SHA:0:12}"

# A commit is "already built" only when EVERY set has a release
# (danbri/factoidal issue 1038, P1). Before, the linux-x86_64 release alone
# counted, so a commit whose web set failed (web-gates red) was never built
# again: 25 of 102 built core commits had no web set on 2026-10-26.
SETS="linux-x86_64 darwin-arm64 web"
FOAFNAUT=$(python3 "$(dirname "$0")/core-has-path.py" "${CORE_REPO:-danbri/factoidal-core}" \
  "$SHA" labs/demos/foafnaut/build-engines.sh)
FOAFNAUT_NATIVE_MACOS=$(python3 "$(dirname "$0")/core-has-path.py" "${CORE_REPO:-danbri/factoidal-core}" \
  "$SHA" labs/demos/foafnaut/native-desktop/package.sh)
if [ "$FOAFNAUT_NATIVE_MACOS" = true ]; then SETS="$SETS foafnaut-native-darwin-arm64"; fi
FOAFNAUT_LINUX_BROWSER=$(python3 "$(dirname "$0")/core-has-path.py" "${CORE_REPO:-danbri/factoidal-core}" \
  "$SHA" labs/demos/foafnaut/build-linux-browser.sh)
if [ "$FOAFNAUT_LINUX_BROWSER" = true ]; then
  LINUX_BROWSER_CHECK=$(python3 "$(dirname "$0")/core-has-path.py" "${CORE_REPO:-danbri/factoidal-core}" \
    "$SHA" labs/demos/foafnaut/check-linux-browser.py)
  if [ "$FOAFNAUT" != true ] || [ "$LINUX_BROWSER_CHECK" != true ]; then
    echo "::error::Linux browser builder exists without the Foafnaut engine builder or window check"; exit 1
  fi
  SETS="$SETS foafnaut-browser-linux-x86_64"
fi
SVG_STROKE=$(python3 "$(dirname "$0")/core-has-path.py" "${CORE_REPO:-danbri/factoidal-core}" \
  "$SHA" labs/demos/foafnaut/SVGStroke.lean)
SVG_PAGE=$(python3 "$(dirname "$0")/core-has-path.py" "${CORE_REPO:-danbri/factoidal-core}" \
  "$SHA" docs/web/hub/svg-webgpu/index.njk)
if [ "$SVG_PAGE" = true ] && [ "$SVG_STROKE" != true ]; then
  echo "::error::SVG browser page exists without the Lean SVGStroke engine source"; exit 1
fi
HTML_PAGE=$(python3 "$(dirname "$0")/core-has-path.py" "${CORE_REPO:-danbri/factoidal-core}" \
  "$SHA" docs/web/hub/html-webgpu/index.njk)
FOAFNAUT_WEB="$SVG_PAGE"
if [ "$HTML_PAGE" = true ] || [ "$FOAFNAUT_LINUX_BROWSER" = true ]; then
  HTML_ENGINE=$(python3 "$(dirname "$0")/core-has-path.py" "${CORE_REPO:-danbri/factoidal-core}" \
    "$SHA" labs/demos/foafnaut/WebRender.lean)
  HTML_BUILD=$(python3 "$(dirname "$0")/core-has-path.py" "${CORE_REPO:-danbri/factoidal-core}" \
    "$SHA" labs/demos/foafnaut/build-web-render.sh)
  if [ "$HTML_ENGINE" != true ] || [ "$HTML_BUILD" != true ]; then
    echo "::error::HTML browser sources exist without the Lean engine or build entry point"; exit 1
  fi
  if [ "$HTML_PAGE" = true ]; then FOAFNAUT_WEB=true; fi
fi
if [ "$FOAFNAUT_WEB" = true ] && [ "$FOAFNAUT" != true ]; then
  echo "::error::Browser sources exist without the foafnaut engine build entry point"; exit 1
fi
if [ "$FOAFNAUT_WEB" = true ]; then SETS="$SETS foafnaut-web"; fi
HAVE=""; MISSING=""; NEWEST=""
for s in $SETS; do
  AT="$(gh release view "build-$SHORT-$s" --repo "$GITHUB_REPOSITORY" \
        --json publishedAt -q .publishedAt 2>/dev/null || true)"
  if [ -n "$AT" ]; then
    HAVE="$HAVE $s"
    [[ "$AT" > "$NEWEST" ]] && NEWEST="$AT"
  else
    MISSING="$MISSING $s"
  fi
done
EXISTS=false
[ -z "$MISSING" ] && EXISTS=true
# A scheduled run retries a partly built commit at most once per
# RETRY_HOURS (default 24), counted from its newest set release (a retry
# publishes the sets that pass again, so that time moves). A gate that
# fails every time therefore costs one build a day, not one an hour.
RETRY_DUE=true
if [ -n "$HAVE" ] && [ -n "$MISSING" ] && [ -n "$NEWEST" ]; then
  AGE_H=$(python3 -c 'import sys,datetime as d; t=d.datetime.strptime(sys.argv[1],"%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=d.timezone.utc); print(int((d.datetime.now(d.timezone.utc)-t).total_seconds()//3600))' "$NEWEST")
  if [ "$AGE_H" -lt "${RETRY_HOURS:-24}" ]; then RETRY_DUE=false; fi
  echo "::warning::core $SHORT is partly built: has${HAVE}; missing${MISSING}; newest set release ${AGE_H} h old (retry after ${RETRY_HOURS:-24} h: due=$RETRY_DUE)"
fi
eval "$(SHA="$SHA" bash "$(dirname "$0")/resolve-macos.sh")"   # sets macos, nightly, on_main
PROCEED=true
case "$EVENT" in
  schedule) { [ "$EXISTS" = true ] || [ "$RETRY_DUE" = false ]; } && PROCEED=false ;;
  workflow_dispatch) [ "$EXISTS" = true ] && [ "${FORCE:-false}" != true ] && PROCEED=false ;;
  push) PROCEED=true ;;   # a change to this repository's build scripts
esac
# The nightly run builds main's head with every job, released or not: the macOS jobs are no
# longer a merge gate, so this is where a macOS failure on main shows (nightly-report opens an issue).
if [ "$nightly" = true ]; then PROCEED=true; fi
echo "macOS jobs: $macos (core main compare: $on_main; nightly: $nightly)"
echo "core $REF = $SHA (requested by requests/build.txt: $REQUESTED; all sets released: $EXISTS; missing:${MISSING:- none}) -> proceed=$PROCEED"
{
  echo "ref=$REF"; echo "sha=$SHA"; echo "short=$SHORT"; echo "proceed=$PROCEED"; echo "foafnaut=$FOAFNAUT"; echo "foafnaut_web=$FOAFNAUT_WEB"
  echo "foafnaut_native_macos=$FOAFNAUT_NATIVE_MACOS"
  echo "foafnaut_linux_browser=$FOAFNAUT_LINUX_BROWSER"
  echo "macos=$macos"; echo "nightly=$nightly"
} >> "$GITHUB_OUTPUT"
