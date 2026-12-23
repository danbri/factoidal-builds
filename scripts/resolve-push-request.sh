#!/usr/bin/env bash
# Print an exact core SHA when the push changed requests/build.txt; otherwise print nothing.
# Compare the two immutable endpoint trees, not a capped merge-base comparison.
set -euo pipefail
fail() { echo "::error::$*" >&2; exit 1; }
before=${PUSH_BEFORE:-}
after=${PUSH_AFTER:-}
for endpoint in "$before" "$after"; do
  [[ $endpoint =~ ^[0-9a-f]{40}$ && $endpoint != 0000000000000000000000000000000000000000 ]] || fail 'invalid build-request endpoint'
done
[[ $(git rev-parse HEAD) == "$after" ]] || fail 'build-request checkout is not the push after commit'
for endpoint in "$before" "$after"; do
  if [[ $(git cat-file -t "$endpoint" 2>/dev/null || true) != commit ]]; then
    git fetch --no-tags --depth=1 origin "$endpoint" >&2 || fail 'cannot fetch build-request endpoint'
  fi
  [[ $(git cat-file -t "$endpoint" 2>/dev/null || true) == commit ]] || fail 'unverified build-request endpoint'
done
path=requests/build.txt
old=$(git ls-tree "$before" -- "$path")
new=$(git ls-tree "$after" -- "$path")
for entry in "$old" "$new"; do
  [[ -z $entry || $entry =~ ^100(644|755)\ blob\ [0-9a-f]{40}$'\t'requests/build\.txt$ ]] || fail 'non-regular build-request entry'
done
[[ $old != "$new" ]] || exit 0
[[ -n $new ]] || fail 'build request deleted'
req=$(git show "$after:$path" | awk 'NF && $1 !~ /^#/ && !found { print $1; found=1 }')
[[ $req =~ ^[0-9a-f]{40}$ ]] || fail 'invalid build-request SHA'
printf '%s\n' "$req"
