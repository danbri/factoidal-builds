#!/usr/bin/env python3
"""Decide whether to build and publish a new Apple Silicon native desktop package of core main.

The native package (release set foafnaut-native-darwin-arm64, what `foafnaut --update`
installs) is made by a chain of three workflows: Foafnaut macOS engine (foafnaut-macos.yml,
automatic) -> Foafnaut host tests with native_macos_engine_sha (packages the Rust host around
that engine) -> publish-foafnaut-native.yml with platforms=macos. Until 2026-12-09 the last two
were started by hand; nobody started them between 2026-12-01 and 2026-12-09, and the owner's
laptop ran an 8-day-old build. foafnaut-native-macos-follow.yml now runs this script after each
macOS engine build and every 6 hours, and runs the chain when it says go.

  decide   prints the decision; with GITHUB_OUTPUT set, writes go, core_sha, engine_run_id, reason.

Go when all hold:
  - the newest engine release (build-<12 hex>-foafnaut-engine-darwin-arm64) of a commit on core
    main still has its run artefact (the host tests job downloads it);
  - that commit is newer than the published native package's commit;
  - the compare between the two commits touches engine or host files (ENGINE_PATHS);
  - no chain started in the last MIN_INTERVAL_H hours (default 6: at most 4 chains a day),
    unless FORCE=true.

Env: GH_TOKEN, CORE_REPO (danbri/factoidal-core), BUILDS_REPO (GITHUB_REPOSITORY),
MIN_INTERVAL_H (6), FORCE (false), GITHUB_RUN_ID (this run, excluded from the recent chains).
"""
import datetime as dt
import json
import os
import pathlib
import re
import subprocess
import sys
import time

CORE = os.environ.get("CORE_REPO", "danbri/factoidal-core")
BUILDS = os.environ.get("BUILDS_REPO") or os.environ.get("GITHUB_REPOSITORY") or "danbri/factoidal-builds"
ROOT = pathlib.Path(__file__).resolve().parent.parent
ENGINE_TAG = re.compile(r"^build-([0-9a-f]{12})-foafnaut-engine-darwin-arm64$")
ENGINE_ARTIFACT = "foafnaut-engine-darwin-arm64"
# The engine (Lean, its C and the build scripts) and the hosts (labs/demos/foafnaut/native-desktop).
ENGINE_PATHS = ("formal/lean4/", "labs/demos/foafnaut/", "tools/wasmvm/")
FOLLOW_WORKFLOW = "foafnaut-native-macos-follow.yml"
CHAIN_JOB = "chain"


def ts(s):
    return dt.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc).timestamp()


def gh(path):
    out = subprocess.run(["gh", "api", path], capture_output=True, text=True)
    if out.returncode != 0:
        raise RuntimeError(f"gh api {path}: {out.stderr.strip()[:300]}")
    return json.loads(out.stdout)


# ---------- pure parts (tests/test_native_macos_follow.py) ----------

def engine_releases(releases):
    """Engine releases, newest published first: {tag, sha, run_id, published_at}. The notes name
    the core commit and the producing run."""
    out = []
    for r in releases:
        m = ENGINE_TAG.match(r.get("tag_name", ""))
        if not m or not r.get("published_at"):
            continue
        body = r.get("body") or ""
        sha = re.search(r"/commit/([0-9a-f]{40})", body)
        run = re.search(r"/actions/runs/([0-9]+)", body)
        if sha and run and sha.group(1).startswith(m.group(1)):
            out.append({"tag": r["tag_name"], "sha": sha.group(1), "run_id": run.group(1),
                        "published_at": r["published_at"]})
    out.sort(key=lambda r: r["published_at"], reverse=True)
    return out


def touches_engine(files):
    return [f for f in files if f.startswith(ENGINE_PATHS)]


def decide(candidate, native, compare_status, changed, last_chain_at, now, min_interval_h=6, force=False):
    """('go'|'none', reason). candidate: newest usable engine release or None. native: the
    published package {source_commit, published_at} or {}. compare_status: core compare
    native...candidate status. changed: engine or host files in that compare (list)."""
    if candidate is None:
        return "none", "no engine release of a main commit with its run artefact"
    if native.get("source_commit") == candidate["sha"]:
        return "none", f"the native package is at the newest engine release ({candidate['sha'][:12]})"
    if native.get("source_commit") and compare_status not in ("ahead",):
        return "none", f"the engine release {candidate['sha'][:12]} is not newer than the package (compare {compare_status})"
    if last_chain_at and not force and now - last_chain_at < min_interval_h * 3600:
        return "none", (f"a chain started {int((now - last_chain_at) // 60)} min ago; "
                        f"at most one per {min_interval_h:g} h")
    if native.get("source_commit") and not changed:
        return "none", "no engine or host file changed since the package's commit"
    return "go", f"package {candidate['sha'][:12]}" + (f" ({len(changed)} engine or host files changed)" if changed else "")


# ---------- GitHub reads ----------

def releases(pages=3):
    out = []
    for page in range(1, pages + 1):
        batch = gh(f"repos/{BUILDS}/releases?per_page=100&page={page}")
        out.extend(batch)
        if len(batch) < 100:
            break
    return out


def on_main(sha):
    return gh(f"repos/{CORE}/compare/main...{sha}").get("status") in ("behind", "identical")


def artifact_kept(run_id):
    arts = gh(f"repos/{BUILDS}/actions/runs/{run_id}/artifacts?per_page=100")["artifacts"]
    return any(a["name"] == ENGINE_ARTIFACT and not a["expired"] for a in arts)


def newest_candidate(rels, limit=6):
    for r in engine_releases(rels)[:limit]:
        if on_main(r["sha"]) and artifact_kept(r["run_id"]):
            return r
    return None


def last_chain_start(now, window_h):
    """Start time of the newest chain job of this workflow in the window (this run excluded)."""
    me = os.environ.get("GITHUB_RUN_ID", "")
    since = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now - window_h * 3600))
    runs = gh(f"repos/{BUILDS}/actions/workflows/{FOLLOW_WORKFLOW}/runs?per_page=50&created=%3E%3D{since}")
    newest = None
    for run in runs.get("workflow_runs", []):
        if str(run["id"]) == me:
            continue
        jobs = gh(f"repos/{BUILDS}/actions/runs/{run['id']}/jobs?per_page=20")["jobs"]
        for j in jobs:
            if j["name"] == CHAIN_JOB and j.get("started_at") and j.get("conclusion") != "skipped":
                t = ts(j["started_at"])
                newest = t if newest is None or t > newest else newest
    return newest


def native_package():
    try:
        return json.loads((ROOT / "latest" / "foafnaut-native-darwin-arm64.json").read_text())
    except (OSError, ValueError):
        return {}


def main():
    now = time.time()
    min_h = float(os.environ.get("MIN_INTERVAL_H") or 6)
    force = os.environ.get("FORCE", "false") == "true"
    native = native_package()
    cand = newest_candidate(releases())
    status, changed = "", []
    if cand and native.get("source_commit") and native["source_commit"] != cand["sha"]:
        cmp = gh(f"repos/{CORE}/compare/{native['source_commit']}...{cand['sha']}?per_page=100")
        status = cmp.get("status", "")
        files = [f["filename"] for f in cmp.get("files", [])]
        # The compare lists at most 300 files: treat a large compare as a change.
        changed = touches_engine(files) or (files if len(files) >= 300 else [])
    action, reason = decide(cand, native, status, changed, last_chain_start(now, min_h), now, min_h, force)
    line = (f"native package {native.get('source_commit', 'none')[:12]} "
            f"(published {native.get('published_at', '?')}); newest engine release "
            f"{cand['sha'][:12] if cand else 'none'}; decision: {action} ({reason})")
    print(line)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as f:
            f.write(line + "\n")
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as f:
            f.write(f"go={'true' if action == 'go' else 'false'}\n")
            f.write(f"core_sha={cand['sha'] if cand else ''}\n")
            f.write(f"engine_run_id={cand['run_id'] if cand else ''}\n")
            f.write(f"reason={reason}\n")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] != "decide":
        sys.exit("usage: native-macos-follow.py decide")
    main()
