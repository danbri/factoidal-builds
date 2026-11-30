#!/usr/bin/env bash
set -euo pipefail

core_dir=$1
requested_ref=$2
[[ $requested_ref =~ ^v[0-9]+\.[0-9]+\.[0-9]+$ ]] || exit 0

# The producer checks out the resolved commit. A shallow SHA fetch omits
# even an annotated tag pointing at that commit, which WebBuild checks.
version=$(python3 -c 'import json, sys; print(json.load(open(sys.argv[1]))["version"])' \
  "$core_dir/npm/factoidal/package.json")
if [[ $requested_ref != "v$version" ]]; then
  echo "Engine release marker $requested_ref differs from source version $version" >&2
  exit 1
fi

tag="refs/tags/$requested_ref"
git -C "$core_dir" fetch --no-tags --depth=1 origin "$tag:$tag"
if [[ $(git -C "$core_dir" rev-parse "$tag^{commit}") != $(git -C "$core_dir" rev-parse HEAD) ]]; then
  echo "Engine release marker $requested_ref does not point to the resolved source commit" >&2
  exit 1
fi
