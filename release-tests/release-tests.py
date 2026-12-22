#!/usr/bin/env python3
"""release-tests.py: full test runs of Factoidal releases, with records that can be trusted.

`.github/workflows/release-tests.yml` calls it. Every step also runs on a laptop.

  resolve      choose what to test: the release (core commit and its release tags), the
               WPT commit, the platform, the shards, the suites; write plan.json
  wpt-inputs   Chrome's wpt.fyi summary at the WPT commit and the list of every name
               Chrome runs (the denominator and the work list of a full run)
  wpt-shard    run one shard of that list with the release's engine library and a WPT
               server of the shard's own; check the server for the whole run
  wpt-merge    join the shards, score with core's wpt-full.py, apply the validity rules
  suite-run    run a group of the other conformance suites from the release's binaries
  suite-score  parse the suite logs (l4w3c's TOTAL lines; for lean-semweb, core's scoreboard
               JSON and owl-populations.py's populations.json)
  rivals       other browsers' wpt.fyi results at the WPT commit, on the same scale
  record       append the rows to runs.csv / rivals.csv / differential.csv and write
               runs/<run_id>/meta.json on the results branch, and push
  seed-local   rows for a local full run (the first: core tests/browser-wpt/wpt-full-20261113.json)

Validity (wpt_validity, suite_validity) is decided here, before a row is written. A row
with valid=false is kept with its reasons and is never a score. The README of the
results branch defines every column (README-results.md in this directory).

Nothing here builds Lean or F*. Downloads (releases, WPT, wpt.fyi summaries) are data:
they go to directories of their own, and no interpreter runs from inside them; the one
program that runs from the WPT tree is WPT's own server, which core's tool starts.
"""
import argparse, csv, datetime, gzip, hashlib, io, json, os, platform, re, shutil, signal, socket
import subprocess, sys, tarfile, time, urllib.error, urllib.request

BUILDS_REPO = os.environ.get("GITHUB_REPOSITORY") or "danbri/factoidal-builds"
CORE_REPO = "danbri/factoidal-core"
RESULTS_BRANCH = os.environ.get("RESULTS_BRANCH", "wpt-scores")
RESULTS_RELEASE = "test-results"
RAW = f"https://raw.githubusercontent.com/{BUILDS_REPO}/{RESULTS_BRANCH}"
WPT_REPO = "https://github.com/web-platform-tests/wpt"
CORE_RUNTIME = "labs/demos/foafnaut/.build/native-html/runtime"
WPT_PORTS = (8000, 8001, 8002, 8003, 8443, 8444, 8445, 8446, 8888, 8889, 9000)

# A test-server failure: the page or a subtest could not reach WPT's server.
SERVER_FAILURE = re.compile(r"fetch failed|Connection refused|ECONNREFUSED")
SERVER_FAILURE_MAX = 0.005           # share of names; at or above it the run is invalid
PROBE_FAILURES_MAX = 3               # consecutive failed probes of the WPT server (one every 10 s)

# The macOS engine set and the Linux one (the Linux set is published once build.yml
# makes it; until then a Linux WPT run has no engine and resolve does not plan one).
ENGINE_SET = {"macos-arm64": "foafnaut-darwin-arm64", "linux-x86_64": "foafnaut-linux-x86_64"}
ENGINE_FILE = {"macos-arm64": "foafnaut/libweb-render.dylib", "linux-x86_64": "foafnaut/libweb-render.so"}
# The engine library alone for macOS (foafnaut-macos.yml): built for main commits without
# build.yml's other gates, so that a commit has a macOS engine when build.yml publishes
# no foafnaut-darwin-arm64 set. It stands in for that set where only the library is needed.
MAC_ENGINE_ONLY = "foafnaut-engine-darwin-arm64"
RUNNER_LABEL = {"macos-arm64": "macos-15", "linux-x86_64": "ubuntu-latest"}

RUNS_COLUMNS = [
    "run_id", "started_utc", "finished_utc", "trigger", "suite", "platform", "engine", "script_engine",
    "factoidal_commit", "commit_utc", "snapshot_branch", "release_tag", "wpt_commit",
    "names_total", "names_run", "passed", "denominator", "share_pct", "share_ex_encoding_pct",
    "ok", "error", "timeout", "skip", "crash", "stall", "no_result", "other",
    "failed", "server_failures", "valid", "invalid_reason", "kind", "shards", "wall_minutes",
    "repeat_of", "runner", "workflow_run_url", "result_url", "meta_url",
]
RIVALS_COLUMNS = ["recorded_utc", "wpt_commit", "browser", "version", "channel", "wptfyi_run_id", "run_time_utc",
                  "passed", "denominator", "share_pct", "share_ex_encoding_pct", "names_total", "names_reported",
                  "partial", "summary_url", "status", "reason"]
# rivals.csv had no status/reason before 2026-11-15: append_csv extends that one header in place
# (the rows already there keep their fields; the two new ones read as empty = "ok").
RIVALS_COLUMNS_V1 = RIVALS_COLUMNS[:-2]
RIVALS = [("chrome", "stable"), ("firefox", "stable"), ("safari", "stable"), ("edge", "stable"),
          ("servo", "experimental"), ("wpewebkit", "experimental"), ("ladybird", "experimental")]
PARTIAL_BELOW = 0.95                 # a rival run reporting fewer of Chrome's names is partial


def log(msg):
    print(f"release-tests: {msg}", file=sys.stderr, flush=True)


def die(msg, code=1):
    log(f"FAILED: {msg}")
    # A GitHub annotation, so the reason is on the run's page and not only in the step log.
    if os.environ.get("GITHUB_ACTIONS"):
        print(f"::error title=release-tests::{msg}".replace("\n", " "), flush=True)
    sys.exit(code)


LOG_CAUSE = re.compile(r"^(error:|\w*Error\b|Traceback|panicked|Killed|Segmentation fault|Aborted|.*Module not found|.*Cannot find module|.*No such file)")


def log_excerpt(path, lines=40, limit=4000):
    """The last lines of a log, for the record of a shard that failed (at most limit bytes)."""
    try:
        with open(path, "rb") as f:
            f.seek(max(0, os.path.getsize(path) - 64000))
            tail = f.read().decode(errors="replace").splitlines()[-lines:]
    except OSError:
        return ""
    return "\n".join(tail)[-limit:]


def log_cause(path, limit=400):
    """The first line of a log that says why a process failed (else its last line), or ''."""
    try:
        lines = [l.strip() for l in open(path, errors="replace") if l.strip()]
    except OSError:
        return ""
    hit = next((l for l in lines if LOG_CAUSE.match(l)), lines[-1] if lines else "")
    return hit[:limit]


def now_utc():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def http(url, dest=None, accept=None, timeout=120, tries=4, method="GET"):
    """GET with a time limit and a few tries. The token goes to api.github.com only."""
    headers = {"User-Agent": "factoidal-release-tests"}
    if accept:
        headers["Accept"] = accept
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if token and url.startswith("https://api.github.com/"):
        headers["Authorization"] = f"Bearer {token}"
    last = None
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers, method=method), timeout=timeout) as r:
                if dest is None:
                    return r.read()
                with open(dest + ".part", "wb") as f:
                    shutil.copyfileobj(r, f)
                os.replace(dest + ".part", dest)
                return None
        except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as e:
            last = e
            if isinstance(e, urllib.error.HTTPError) and e.code in (401, 403, 404, 422):
                break
            time.sleep(3 * (attempt + 1))
    raise RuntimeError(f"GET {url}: {last}")


def api(path):
    return json.loads(http("https://api.github.com/" + path.lstrip("/"), accept="application/vnd.github+json"))


def gh_output(**kv):
    out = os.environ.get("GITHUB_OUTPUT")
    lines = [f"{k}={v}" for k, v in kv.items()]
    if out:
        with open(out, "a") as f:
            f.write("\n".join(lines) + "\n")
    for l in lines:
        log("output " + l)


def summary(text):
    p = os.environ.get("GITHUB_STEP_SUMMARY")
    if p:
        with open(p, "a") as f:
            f.write(text.rstrip() + "\n\n")
    print(text)


def runner_info():
    info = {"os": platform.system(), "machine": platform.machine(), "cpus": os.cpu_count(),
            "python": platform.python_version(), "image_os": os.environ.get("ImageOS"),
            "image_version": os.environ.get("ImageVersion"), "runner_name": os.environ.get("RUNNER_NAME"),
            "runner_environment": os.environ.get("RUNNER_ENVIRONMENT")}
    try:
        if platform.system() == "Darwin":
            info["os_version"] = subprocess.run(["sw_vers", "-productVersion"], capture_output=True, text=True).stdout.strip()
            info["memory_bytes"] = int(subprocess.run(["sysctl", "-n", "hw.memsize"], capture_output=True, text=True).stdout.strip() or 0)
        else:
            info["os_version"] = platform.release()
            for l in open("/proc/meminfo"):
                if l.startswith("MemTotal:"):
                    info["memory_bytes"] = int(l.split()[1]) * 1024
    except Exception as e:  # runner facts are notes, not inputs
        info["note"] = f"runner facts incomplete: {e}"
    for tool, args in (("deno", ["--version"]), ("node", ["--version"]), ("git", ["--version"])):
        if shutil.which(tool):
            out = subprocess.run([tool] + args, capture_output=True, text=True).stdout.strip().splitlines()
            info[tool] = out[0] if out else None
    return info


# ---- releases ---------------------------------------------------------------------------

def list_releases(pages=3):
    out = []
    for page in range(1, pages + 1):
        got = api(f"repos/{BUILDS_REPO}/releases?per_page=100&page={page}")
        out += got
        if len(got) < 100:
            break
    return out


def releases_by_commit(releases):
    """{short: {"sets": {set: release}, "commit": 40-hex or None}} for build-<short>-<set> tags."""
    by = {}
    for r in releases:
        m = re.fullmatch(r"build-([0-9a-f]{12})-(.+)", r.get("tag_name") or "")
        if not m or r.get("draft"):
            continue
        e = by.setdefault(m[1], {"sets": {}, "commit": None})
        e["sets"][m[2]] = r
        c = re.search(r"/commit/([0-9a-f]{40})", r.get("body") or "")
        if c and c[1].startswith(m[1]):
            e["commit"] = c[1]
    for e in by.values():
        if MAC_ENGINE_ONLY in e["sets"]:
            e["sets"].setdefault(ENGINE_SET["macos-arm64"], e["sets"][MAC_ENGINE_ONLY])
    return by


def complete(entry, sets):
    return all(s in entry["sets"] for s in sets)


def newest_complete(by, sets):
    order = sorted(((k, v) for k, v in by.items() if complete(v, sets)),
                   key=lambda kv: max(kv[1]["sets"][s].get("published_at") or "" for s in sets), reverse=True)
    return order[0] if order else (None, None)


def fetch_set(tag, set_name, dest):
    """Download <set>.tar.gz and build-info.json of a release, check the tarball's sha256
    and every file against build-info.json, and unpack it into dest/<set>."""
    d, dl = os.path.join(dest, set_name), os.path.join(dest, "download-" + set_name)
    for p in (d, dl):
        if os.path.exists(p):
            shutil.rmtree(p)
        os.makedirs(p)
    for name in ("build-info.json", set_name + ".tar.gz"):
        target = os.path.join(dl, name)
        try:
            http(f"https://github.com/{BUILDS_REPO}/releases/download/{tag}/{name}", dest=target, timeout=900)
        except RuntimeError as e:
            rel = api(f"repos/{BUILDS_REPO}/releases/tags/{tag}")
            asset = next((x for x in rel.get("assets", []) if x.get("name") == name), None)
            if not asset:
                die(f"{tag}: no asset {name} ({e})")
            log(f"{name}: download address failed; trying the API")
            http(asset["url"], dest=target, accept="application/octet-stream", timeout=900)
    info = json.load(open(os.path.join(dl, "build-info.json")))
    art = info["artifacts"][set_name + ".tar.gz"]
    tarball = os.path.join(dl, set_name + ".tar.gz")
    if sha256(tarball) != art["sha256"]:
        die(f"{tag}: the sha256 of {set_name}.tar.gz is not the one in build-info.json; nothing unpacked")
    with tarfile.open(tarball) as tf:
        tf.extractall(d, filter="data")
    listed, seen = art["files"], set()
    for dp, _, fs in os.walk(d):
        for f in fs:
            p = os.path.join(dp, f)
            if os.path.islink(p):
                continue
            relp = os.path.relpath(p, d)
            seen.add(relp)
            if relp not in listed or sha256(p) != listed[relp]["sha256"]:
                die(f"{tag}: {relp} is not listed in build-info.json or its sha256 differs")
    if set(listed) - seen:
        die(f"{tag}: files of build-info.json are missing: {sorted(set(listed) - seen)[:5]}")
    os.remove(tarball)
    log(f"{tag}: {len(seen)} files checked against build-info.json (core {info['source_commit'][:12]})")
    return {"tag": tag, "tarball_sha256": art["sha256"], "files": len(seen),
            "build_info": {k: v for k, v in info.items() if k != "artifacts"}}


# ---- wpt.fyi ------------------------------------------------------------------------------

def wptfyi_runs(query):
    return json.loads(http("https://wpt.fyi/api/runs?" + query))


def newest_aligned():
    runs = wptfyi_runs("label=master&label=stable&aligned&product=chrome&product=firefox&product=safari&product=edge&max-count=1")
    if not runs:
        die("wpt.fyi gave no aligned stable runs")
    return runs[0]["full_revision_hash"], runs


def chrome_run(sha):
    for q in (f"product=chrome&label=master&label=stable&sha={sha}", f"product=chrome&label=master&sha={sha}"):
        runs = wptfyi_runs(q)
        if runs:
            return runs[0]
    die(f"wpt.fyi has no Chrome run at WPT {sha}: without it there is no denominator", 2)


def load_summary(url, dest):
    if not os.path.exists(dest):
        raw = http(url, timeout=600)
        if raw[:2] == b"\x1f\x8b":
            raw = gzip.decompress(raw)
        with open(dest, "wb") as f:
            f.write(raw)
    return json.load(open(dest))


def top(name):
    return name.split("?")[0].split("/")[1]


# ---- results branch -------------------------------------------------------------------------

def read_csv_url(name):
    try:
        text = http(f"{RAW}/{name}", tries=2).decode()
    except RuntimeError:
        return []
    return list(csv.DictReader(io.StringIO(text)))


# ---- snapshot branches in factoidal-core -------------------------------------------------------

SNAPSHOT_KEEP_DAYS = 14


def core_api(method, path, body=None):
    """factoidal-core's API with CORE_SNAPSHOT_TOKEN (the workflow token can not write to
    another repository)."""
    token = os.environ.get("CORE_SNAPSHOT_TOKEN")
    req = urllib.request.Request(f"https://api.github.com/repos/{CORE_REPO}/{path}", method=method,
                                 data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json",
                                          "User-Agent": "factoidal-release-tests"})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read()
        return json.loads(data) if data else None


def snapshot(commit, chosen_utc, runs):
    """Point wpt-snap/<YYYYMMDD-HHMM>-<sha12> at the tested commit, so the tool and source
    of the run stay named when main moves. Snapshots older than SNAPSHOT_KEEP_DAYS are
    deleted unless a valid run in runs.csv names them."""
    if not os.environ.get("CORE_SNAPSHOT_TOKEN"):
        return "", "no snapshot: the secret CORE_SNAPSHOT_TOKEN (contents: write on factoidal-core) is not set; the commit id pins the source"
    stamp = chosen_utc[:16].replace("-", "").replace(":", "").replace("T", "-")
    name = f"wpt-snap/{stamp}-{commit[:12]}"
    try:
        core_api("POST", "git/refs", {"ref": f"refs/heads/{name}", "sha": commit})
    except urllib.error.HTTPError as e:
        return "", f"no snapshot: creating {name} answered HTTP {e.code}"
    keep = {r["snapshot_branch"] for r in runs if r.get("valid") == "true"}
    cutoff = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=SNAPSHOT_KEEP_DAYS)).strftime("%Y%m%d")
    try:
        for ref in core_api("GET", "git/matching-refs/heads/wpt-snap/") or []:
            b = ref["ref"][len("refs/heads/"):]
            m = re.match(r"wpt-snap/(\d{8})-", b)
            if m and m[1] < cutoff and b not in keep:
                core_api("DELETE", f"git/refs/heads/{b}")
                log(f"deleted old snapshot {b}")
    except urllib.error.HTTPError as e:
        log(f"snapshot clean-up: HTTP {e.code}")
    return name, "made by this run"


# ---- resolve ------------------------------------------------------------------------------

def cmd_resolve(a):
    event = a.event
    plan = {"resolved_utc": now_utc(), "event": event, "workflow_run_url": a.run_url}
    releases = list_releases()
    by = releases_by_commit(releases)
    platforms = [p for p in (a.platforms or "macos-arm64").split(",") if p]
    for p in platforms:
        if p not in ENGINE_SET:
            die(f"unknown platform {p}", 2)
    suites_wanted = set(s for s in (a.suites or "wpt,w3c").split(",") if s)
    short = None
    why = None
    if event == "workflow_run":
        trigger = "factoidal-release"
        if a.build_workflow == "Foafnaut Linux engine":
            # The Linux engine is published after build.yml: run Linux WPT for it.
            platforms, suites_wanted = ["linux-x86_64"], {"wpt"}
        mark = f"/actions/runs/{a.build_run_id}"
        hits = [k for k, v in by.items() if any(mark in (r.get("body") or "") for r in v["sets"].values())]
        if not hits:
            log(f"build run {a.build_run_id} published no release: nothing to test")
            gh_output(wpt="false", suites="false", rivals="false", matrix=json.dumps({"include": []}), platforms="[]")
            json.dump({**plan, "nothing": "no release from that build run"}, open(a.out, "w"), indent=1)
            return
        short = sorted(hits, key=lambda k: max(r.get("published_at") or "" for r in by[k]["sets"].values()))[-1]
        why = f"published by build run {a.build_run_id}"
    elif event == "schedule":
        trigger = "schedule"
    else:
        trigger = a.trigger or "manual"
    if a.release and not short:
        m = re.fullmatch(r"(?:build-)?([0-9a-f]{12})[0-9a-f]*(?:-.+)?", a.release.strip())
        if not m or m[1] not in by:
            die(f"no release of core commit {a.release}", 2)
        short, why = m[1], f"named by the dispatch ({a.release})"
    # The candidate: the newest commit with every set that the asked runs need.
    need = sorted({ENGINE_SET[p] for p in platforms}) if "wpt" in suites_wanted else []
    if not short and "wpt" in suites_wanted and not newest_complete(by, need)[0] and "linux-x86_64" in platforms:
        platforms = [p for p in platforms if p != "linux-x86_64"] or ["macos-arm64"]
        plan["platform_note"] = "no release has a Linux engine yet: macOS only"
        need = sorted({ENGINE_SET[p] for p in platforms})
    if not short:
        waited = 0
        while True:
            short, _ = newest_complete(by, need or ["linux-x86_64"])
            why = "newest commit with complete releases"
            if event != "schedule" or a.wait_minutes <= 0:
                break
            # A build of a newer main commit that is running and should end within the
            # slack: wait for it (owner, 2026-11-13: "an hour ish wiggleroom").
            runs = api(f"repos/{BUILDS_REPO}/actions/workflows/build.yml/runs?status=in_progress&per_page=5").get("workflow_runs", [])
            started = [datetime.datetime.fromisoformat(r["run_started_at"].replace("Z", "+00:00")) for r in runs]
            if not started or waited >= a.wait_minutes:
                if started:
                    why += f"; a build was still running after {waited} min of waiting"
                break
            age = (datetime.datetime.now(datetime.timezone.utc) - min(started)).total_seconds() / 60
            if age + (a.wait_minutes - waited) < a.build_minutes:
                why += f"; a build running for {age:.0f} min would not end within the slack"
                break
            log(f"a build has run for {age:.0f} min; waiting for its releases ({waited} of {a.wait_minutes} min)")
            time.sleep(300)
            waited += 5
            by = releases_by_commit(list_releases(1) + releases)
            before = short
            short, _ = newest_complete(by, need or ["linux-x86_64"])
            if short != before:
                why = f"newest commit with complete releases, after waiting {waited} min for a running build"
                break
    if not short:
        die("no release has the sets needed: " + ", ".join(need), 2)
    entry = by[short]
    commit = entry["commit"]
    if not commit:
        info = json.loads(http(f"https://github.com/{BUILDS_REPO}/releases/download/{next(iter(entry['sets'].values()))['tag_name']}/build-info.json"))
        commit = info["source_commit"]
    c = api(f"repos/{CORE_REPO}/commits/{commit}")
    on_main = api(f"repos/{CORE_REPO}/compare/main...{commit}").get("status") in ("behind", "identical")
    sets = {s: {"tag": r["tag_name"], "published_at": r.get("published_at"), "url": r.get("html_url")}
            for s, r in sorted(entry["sets"].items())}
    if "foafnaut-web" not in sets and "wpt" in suites_wanted:
        # A Linux engine built before build.yml published this commit: the runner loads
        # (and for WPT never calls) the Wasm module, so the newest released one serves.
        wshort, w = newest_complete(by, ["foafnaut-web"])
        if w:
            r = w["sets"]["foafnaut-web"]
            sets["foafnaut-web"] = {"tag": r["tag_name"], "published_at": r.get("published_at"), "url": r.get("html_url"),
                                    "note": f"of core {wshort}, not of this commit: the Wasm module is loaded, not used, by a native run"}
    plan.update({
        "trigger": trigger, "core_commit": commit, "core_short": short, "on_main": on_main,
        "commit_author_utc": c["commit"]["author"]["date"], "commit_committer_utc": c["commit"]["committer"]["date"],
        "commit_subject": c["commit"]["message"].splitlines()[0], "release_sets": sets,
        "candidate_chosen_utc": now_utc(), "candidate_why": why,
        "script_engine": a.script_engine, "kind": "differential" if a.script_engine == "quickjs" else "full",
    })
    if not on_main and trigger != "manual":
        die(f"core {commit} is not on main; branch builds run only when asked", 2)
    # The WPT commit: as asked, else the newest commit with aligned stable runs, so that
    # our result and the other browsers' share one WPT commit.
    aligned, _ = newest_aligned()
    wpt_commit = a.wpt_commit or aligned
    if not re.fullmatch(r"[0-9a-f]{40}", wpt_commit):
        die("--wpt-commit is a 40-hex WPT commit", 2)
    rivals_rows = read_csv_url("rivals.csv")
    known = {r["wpt_commit"] for r in rivals_rows}
    if trigger == "schedule" and wpt_commit not in known:
        trigger = plan["trigger"] = "browser-release"
        plan["trigger_why"] = "a WPT commit with new aligned browser runs on wpt.fyi"
    plan["wpt_commit"] = wpt_commit
    plan["wpt_aligned"] = wpt_commit == aligned
    runs = read_csv_url("runs.csv")
    # Same commit as the last valid run of this kind: still run (the repeat shows flakiness).
    prev = [r for r in runs if r["suite"] == "wpt" and r["valid"] == "true" and r["factoidal_commit"] == commit
            and r["wpt_commit"] == wpt_commit and r["platform"] in platforms]
    plan["repeat_of"] = prev[-1]["run_id"] if prev else ""
    if "wpt" in suites_wanted:
        missing_p = [p for p in platforms if ENGINE_SET[p] not in sets]
        if missing_p and len(missing_p) < len(platforms):
            plan["platform_note"] = f"{', '.join(missing_p)}: no engine release for this commit"
            platforms = [p for p in platforms if p not in missing_p]
    do_wpt = "wpt" in suites_wanted and all(ENGINE_SET[p] in sets for p in platforms) and "foafnaut-web" in sets
    if do_wpt and trigger == "factoidal-release" and prev and not a.force:
        log(f"WPT already measured validly for {short} at {wpt_commit[:10]} ({prev[-1]['run_id']}); not run again on the release trigger")
        do_wpt = False
    have_suites = [r for r in runs if r["suite"] != "wpt" and r["valid"] == "true" and r["factoidal_commit"] == commit]
    do_suites = "w3c" in suites_wanted and "linux-x86_64" in sets and not (have_suites and not a.force)
    if trigger in ("schedule", "browser-release") and have_suites:
        do_suites = False
    if do_wpt or do_suites:
        plan["snapshot_branch"], plan["snapshot_note"] = snapshot(commit, plan["candidate_chosen_utc"], runs)
    else:
        plan["snapshot_branch"], plan["snapshot_note"] = "", "nothing run"
    count = {"macos-arm64": a.shards, "linux-x86_64": a.linux_shards}
    jobs = {"macos-arm64": 3, "linux-x86_64": 3}
    include = [{"platform": p, "shard": k, "shards": count[p], "jobs": jobs[p], "runs_on": RUNNER_LABEL[p]}
               for p in platforms for k in range(count[p])] if do_wpt else []
    plan.update({"wpt": do_wpt, "suites": do_suites, "platforms": platforms if do_wpt else [],
                 "shards_by_platform": {p: count[p] for p in platforms}, "shards": a.shards})
    with open(a.out, "w") as f:
        json.dump(plan, f, indent=1)
    gh_output(wpt=str(do_wpt).lower(), suites=str(do_suites).lower(), rivals=str(do_wpt).lower(),
              matrix=json.dumps({"include": include}), platforms=json.dumps(platforms if do_wpt else []),
              core_commit=commit, core_short=short, wpt_commit=wpt_commit, trigger=trigger)
    summary(f"### Release tests plan\n\nTrigger `{trigger}`; core `{commit[:12]}` ({plan['commit_subject']}, "
            f"committed {plan['commit_committer_utc']}), {why}. WPT `{wpt_commit[:10]}`"
            f"{' (newest aligned)' if plan['wpt_aligned'] else ''}. WPT run: {do_wpt} on " + ", ".join(f"{p} ({count[p]} shards)" for p in platforms) + "; "
            f"other suites: {do_suites}." + (f" Repeat of `{plan['repeat_of']}`." if plan["repeat_of"] else ""))


# ---- WPT: inputs, shards, merge ------------------------------------------------------------

def cmd_wpt_inputs(a):
    if bool(a.timing_file) != bool(a.timing_sha256):
        die("WPT timing plan requires both --timing-file and --timing-sha256")
    os.makedirs(a.out, exist_ok=True)
    crun = chrome_run(a.wpt_commit)
    chrome = load_summary(crun["results_url"], os.path.join(a.out, "chrome.json"))
    names = sorted(n for n, v in chrome.items() if v["c"][1] > 0)
    with open(os.path.join(a.out, "full.list"), "w") as f:
        f.write("\n".join(names) + "\n")
    denominator = sum(v["c"][1] for v in chrome.values())
    enc = sum(v["c"][1] for n, v in chrome.items() if top(n) == "encoding")
    inputs = {"wpt_commit": a.wpt_commit, "chrome_run": {k: crun.get(k) for k in ("id", "browser_version", "os_name", "os_version", "time_start", "results_url")},
              "names": len(names), "denominator": denominator, "denominator_encoding": enc,
              "full_list_sha256": sha256(os.path.join(a.out, "full.list")), "chrome_json_sha256": sha256(os.path.join(a.out, "chrome.json"))}
    if a.timing_file:
        import wpt_timing_plan

        inputs["timing_plan_sha256"] = wpt_timing_plan.create(
            a.out, a.timing_file, a.timing_sha256, inputs["full_list_sha256"], a.wpt_commit)
    json.dump(inputs, open(os.path.join(a.out, "inputs.json"), "w"), indent=1)
    log(f"WPT {a.wpt_commit[:10]}: {len(names)} names, denominator {denominator} (Chrome {crun.get('browser_version')})")


def port_open(port):
    s = socket.socket()
    s.settimeout(1)
    try:
        return s.connect_ex(("127.0.0.1", port)) == 0
    finally:
        s.close()


def run_logged(cmd, logfile, timeout, env=None, cwd=None, monitor=None):
    """Run cmd with output to logfile (and stderr). monitor() is called every 30 s."""
    log("$ " + " ".join(cmd))
    with open(logfile, "ab") as out:
        p = subprocess.Popen(cmd, stdout=out, stderr=subprocess.STDOUT, env=env, cwd=cwd, start_new_session=True)
        deadline, next_probe = time.time() + timeout, time.time() + 10
        while p.poll() is None:
            time.sleep(2)
            if monitor and time.time() >= next_probe:
                monitor()
                next_probe = time.time() + 10
            if time.time() > deadline:
                os.killpg(p.pid, signal.SIGKILL)
                p.wait()
                return 124
    return p.returncode


def read_results(d):
    out = {}
    for fn in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if fn.endswith(".jsonl"):
            for line in open(os.path.join(d, fn), errors="replace"):
                if line.strip():
                    try:
                        c = json.loads(line)
                    except ValueError:
                        continue
                    out[c["file"]] = (c, line)
    return out


def cmd_wpt_shard(a):
    t0 = time.time()
    started = now_utc()
    with open(os.path.join(a.inputs, "inputs.json")) as f:
        inputs = json.load(f)
    with open(os.path.join(a.inputs, "full.list")) as f:
        names = [l.strip() for l in f if l.strip()]
    mine = names[a.index::a.shards]
    timing_plan = None
    if inputs.get("timing_plan_sha256") and a.platform == "linux-x86_64":
        import wpt_timing_plan

        if a.script_engine != wpt_timing_plan.ENGINE:
            die("WPT timing plan requires the BubblePop script engine")
        lists, timing_plan = wpt_timing_plan.load(a.inputs, inputs, names, a.shards, a.jobs)
        if not 0 <= a.index < len(lists):
            die("WPT timing plan shard index out of range")
        mine = lists[a.index]
    work, out = os.path.abspath(a.work), os.path.abspath(a.out)
    os.makedirs(work, exist_ok=True)
    os.makedirs(out, exist_ok=True)
    shard_list = os.path.join(work, "shard.list")
    with open(shard_list, "w") as f:
        f.write("\n".join(mine) + "\n")
    meta = {"index": a.index, "shards": a.shards, "names": len(mine), "started_utc": started, "runner": runner_info(),
            "platform": a.platform, "script_engine": a.script_engine, "wpt_commit": inputs["wpt_commit"]}
    if timing_plan:
        meta["timing_plan_sha256"] = inputs["timing_plan_sha256"]
        meta["shard_list_sha256"] = timing_plan["shard_sha256"][a.index]

    def finish(**kv):
        meta.update(kv, finished_utc=now_utc(), wall_seconds=round(time.time() - t0))
        # status: complete (every name has a result), partial (some), no-results (an error
        # before any test ran). A shard's own record; the merge shows it per shard.
        if "error" in meta:
            meta.setdefault("status", "no-results")
        elif "names_run" in meta:
            meta["status"] = "complete" if meta["names_run"] >= meta["names"] else ("partial" if meta["names_run"] else "no-results")
        json.dump(meta, open(os.path.join(out, "shard-meta.json"), "w"), indent=1)

    core = os.path.abspath(a.core)
    tool = os.path.join(core, "tests/browser-wpt/wpt-score.py")
    meta["tool_commit"] = subprocess.run(["git", "-C", core, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    meta["tool_sha256"] = sha256(tool)
    # The engine: the release's library and the Wasm module that the runner also loads.
    engine_dir = os.path.abspath(a.engine_dir)
    sets = {}
    # The set's name is the tag's: build-<12 hex>-<set> (macOS: the full set or the engine-only one).
    eset = (re.fullmatch(r"build-[0-9a-f]{12}-(.+)", a.engine_tag or "") or [None, ENGINE_SET[a.platform]])[1]
    if not a.engine_lib:
        sets[ENGINE_SET[a.platform]] = fetch_set(a.engine_tag, eset, engine_dir)
    sets["foafnaut-web"] = fetch_set(a.web_tag, "foafnaut-web", engine_dir)
    meta["release_sets"] = sets
    # --engine-lib: a library built from a branch (branch-wpt.yml); no release names it.
    lib = os.path.abspath(a.engine_lib) if a.engine_lib else os.path.join(engine_dir, eset, ENGINE_FILE[a.platform])
    web = os.path.join(engine_dir, "foafnaut-web", "docs/web/hub")
    if not os.path.exists(lib):
        finish(error=f"the release has no {ENGINE_FILE[a.platform]}")
        die(meta["error"])
    meta["engine_sha256"] = sha256(lib)
    runtime = os.path.join(core, CORE_RUNTIME)
    os.makedirs(runtime, exist_ok=True)
    for n in ("web-render.mjs", "web-render.wasm"):
        shutil.copyfile(os.path.join(web, "html-webgpu/runtime", n), os.path.join(runtime, n))
    # The engine library must be of the runner's commit. The Wasm module may be of another
    # (resolve says so in the plan): a native run loads it and never calls it.
    for c in ([] if a.engine_lib else [sets[ENGINE_SET[a.platform]]]):
        if c["build_info"]["source_commit"] != meta["tool_commit"]:
            meta.setdefault("problems", []).append(f"{c['tag']} is of core {c['build_info']['source_commit'][:12]}, the runner of {meta['tool_commit'][:12]}")
    # The WPT tree for this shard's names (core's tool, from GitHub's tarball of the commit).
    wpt_root = os.path.join(work, "wpt")
    tool_log = os.path.join(out, "tool.log")
    env = dict(os.environ, PYTHONPATH=os.path.abspath(a.pydeps) if a.pydeps else "", NO_COLOR="1")
    t_tree = time.time()
    rc = run_logged([sys.executable, tool, "tree", "--wpt-root", wpt_root, "--list", shard_list, "--commit", inputs["wpt_commit"]],
                    tool_log, 3600, env=env, cwd=work)
    meta["tree_seconds"] = round(time.time() - t_tree)
    if rc != 0:
        finish(error=f"WPT tree: exit {rc}: {log_cause(tool_log)}", log_excerpt=log_excerpt(tool_log))
        die(meta["error"])
    busy = [p for p in WPT_PORTS if port_open(p)]
    if busy:
        finish(error=f"ports {busy} in use before the run")
        die(meta["error"])
    extra = ["--", "--script-engine", a.script_engine, "--wpt-commit", inputs["wpt_commit"]]
    # The WebDriver classic tests (wdspec files of webdriver/tests/classic/) run only with this flag:
    # the engine's WebDriver endpoint is remote control of the browser (core's testharness-run.ts).
    if a.webdriver:
        extra += ["--dangerously-enable-webdriver-endpoint"]
        meta["webdriver_endpoint"] = True
    if a.script_engine == "quickjs":
        extra += ["--quickjs-wasm", os.path.join(web, "wasm-guests/qjs-wasmvm.wasm")]
    # The WPT server is checked every 30 s for the whole run: a server that stops makes
    # every later test "fetch failed", which a score must not count.
    probes = {"ok": 0, "failed": 0, "streak_max": 0, "streak": 0, "up_seen": False}

    memory = {"min_available_mb": None, "kills": [], "last_log": 0}

    def mem_available_mb():
        try:
            for l in open("/proc/meminfo"):
                if l.startswith("MemAvailable:"):
                    return int(l.split()[1]) // 1024
        except OSError:
            return None

    def cgroup_line():
        # The shard runs in a systemd scope with MemoryMax: the scope's own use (page cache
        # and shared memory count) can be at the limit while the machine has memory free,
        # and then every process in it waits in reclaim. Pressure "full" says so.
        try:
            rel = next(l.split("::", 1)[1].strip() for l in open("/proc/self/cgroup") if "::" in l)
            base = "/sys/fs/cgroup" + rel
            mb = lambda n: int(n) // (1 << 20)
            stat = dict(l.split()[:2] for l in open(base + "/memory.stat"))
            ev = dict(l.split()[:2] for l in open(base + "/memory.events"))
            full = next((l for l in open(base + "/memory.pressure") if l.startswith("full")), "")
            m = re.search(r"avg10=([0-9.]+)", full)
            return (f"scope memory {mb(open(base + '/memory.current').read())} MB (anon {mb(stat.get('anon', 0))}, file {mb(stat.get('file', 0))}, "
                    f"shmem {mb(stat.get('shmem', 0))}), at max {ev.get('max', '?')} times, pressure full avg10 {m[1] if m else '?'}")
        except (OSError, StopIteration, ValueError):
            return "scope memory ?"

    def memory_guard():
        # Linux runners stop without a word when memory runs out (2026-11-13: 6 of 16
        # shards). Kill the largest test process first: core's tool records the test it
        # was on as CRASH and starts the process again past it.
        avail = mem_available_mb()
        if avail is None:
            return
        if memory["min_available_mb"] is None or avail < memory["min_available_mb"]:
            memory["min_available_mb"] = avail
        if time.time() - memory["last_log"] > 60:
            # One line a minute for a diagnosis when a runner stops with no result:
            # free memory and disk, the largest test processes, the test each part is on.
            memory["last_log"] = time.time()
            disk = shutil.disk_usage(work).free // (1 << 20)
            memory["min_disk_free_mb"] = min(memory.get("min_disk_free_mb") or disk, disk)
            ps = subprocess.run(["ps", "-eo", "rss=,args="], capture_output=True, text=True).stdout.splitlines()
            top = sorted((int(l.split(None, 1)[0]) // 1024 for l in ps if l.strip() and l.split(None, 1)[0].isdigit()), reverse=True)[:3]
            on = []
            for i in range(a.jobs):
                lp = os.path.join(work, "results", f"part{i}.log")
                try:
                    with open(lp, "rb") as f:
                        f.seek(max(0, os.path.getsize(lp) - 4000))
                        starts = [l for l in f.read().decode(errors="replace").splitlines() if l.startswith("START ")]
                    on.append(starts[-1][6:] if starts else "-")
                except OSError:
                    on.append("-")
            # Load and the busiest processes: run 43550560855 shard 9 made no progress for
            # 31 min (03:38-04:09Z) with memory and disk free; this line is to show what ran.
            try:
                load = " ".join(f"{x:.1f}" for x in os.getloadavg())
                cpu = sorted(((float(l.split(None, 2)[0]), l.split(None, 2)[2][:60]) for l in
                              subprocess.run(["ps", "-eo", "pcpu=,pid=,args="], capture_output=True, text=True).stdout.splitlines()
                              if len(l.split(None, 2)) == 3), reverse=True)[:3]
                busy = "; ".join(f"{c:.0f}% {a}" for c, a in cpu)
            except (OSError, ValueError):
                load, busy = "?", "?"
            log(f"memory available {avail} MB; disk free {disk} MB; largest processes {top} MB; load {load}; busiest: {busy}; {cgroup_line()}; on {on}")
        if avail < a.min_free_mb:
            ps = subprocess.run(["ps", "-eo", "pid=,rss=,args="], capture_output=True, text=True).stdout.splitlines()
            procs = [(int(l.split(None, 2)[1]), int(l.split(None, 2)[0]), l.split(None, 2)[2]) for l in ps
                     if "testharness-run.ts" in l and work in l]
            if procs:
                rss, pid, args = max(procs)
                try:
                    os.kill(pid, signal.SIGKILL)
                except ProcessLookupError:
                    return
                memory["kills"].append({"utc": now_utc(), "pid": pid, "rss_mb": rss // 1024, "available_mb": avail})
                log(f"memory guard: {avail} MB available; killed test process {pid} ({rss // 1024} MB)")

    def monitor():
        memory_guard()
        if port_open(8000) and port_open(8443):
            probes["ok"] += 1
            probes["up_seen"] = True
            probes["streak"] = 0
        elif probes["up_seen"]:
            probes["failed"] += 1
            probes["streak"] += 1
            probes["streak_max"] = max(probes["streak_max"], probes["streak"])

    # Start check: one test, at most 6 minutes. A runner that can not start would
    # otherwise be restarted until the time limit, with no result. Up to --start-tries
    # tries, a fresh directory each: a passing retry rescues a passing shard from a
    # transient start failure; a failure on every try is recorded with its cause and the
    # log, and the shard has no results (never test failures: an infrastructure failure
    # must not lower a score).
    first = next((n for n in mine if n.endswith(".html") and "?" not in n), mine[0]).lstrip("/")
    tries = []
    for attempt in range(max(1, a.start_tries)):
        check_dir = os.path.join(work, f"start-check-{attempt}")
        os.makedirs(check_dir, exist_ok=True)
        with open(os.path.join(check_dir, "one.list"), "w") as f:
            f.write("/" + first + "\n")
        t_try = time.time()
        rc = run_logged([sys.executable, tool, "run", "--list", os.path.join(check_dir, "one.list"), "--dir", check_dir,
                         "--wpt-root", wpt_root, "--native-engine", lib, "--jobs", "1", "--max-hours", "0.08"] + extra,
                        os.path.join(out, "start-check.log"), 420, env=env, cwd=work)
        for _ in range(40):
            if not any(port_open(p) for p in WPT_PORTS):
                break
            time.sleep(1)
        ok = bool(read_results(check_dir))
        entry = {"try": attempt + 1, "exit": rc, "seconds": round(time.time() - t_try), "result": ok}
        if not ok:
            for fn in ("part0.log", "wptserve.log"):
                if os.path.exists(os.path.join(check_dir, fn)):
                    shutil.copyfile(os.path.join(check_dir, fn), os.path.join(out, f"start-check-{attempt}-" + fn))
            # Say why: the test process's own error (2026-11-16: a module the engine host imports
            # was not in the sparse checkout, and every shard of two runs gave only "no result").
            entry["cause"] = next((c for c in (log_cause(os.path.join(check_dir, fn)) for fn in ("part0.log", "wptserve.log"))
                                   if c), "") or log_cause(os.path.join(out, "start-check.log"))
            entry["log_excerpt"] = log_excerpt(os.path.join(check_dir, "part0.log")) or log_excerpt(os.path.join(out, "start-check.log"))
        tries.append(entry)
        meta["start_check"] = tries
        if ok:
            break
        log(f"start check try {attempt + 1} of {a.start_tries}: no result for {first} (exit {rc}): {entry['cause']}")
        time.sleep(10)
    if not tries[-1]["result"]:
        cause = tries[-1].get("cause", "")
        finish(status="no-results", error=f"start check: no result for {first} after {len(tries)} tries (exit {rc})" + (f": {cause}" if cause else ""),
               start_check_cause=cause, log_excerpt=tries[-1].get("log_excerpt", ""))
        die(meta["error"])
    log(f"start check passed: {first}")
    results = os.path.join(work, "results")
    os.makedirs(results, exist_ok=True)
    t_run = time.time()
    rc = run_logged([sys.executable, tool, "run", "--list", shard_list, "--dir", results, "--wpt-root", wpt_root,
                     "--native-engine", lib, "--jobs", str(a.jobs), "--max-hours", f"{a.max_minutes / 60:.3f}"] + extra,
                    tool_log, a.max_minutes * 60 + 300, env=env, cwd=work, monitor=monitor)
    run_seconds = round(time.time() - t_run)
    # One retry pass, in new processes, for the names that could not reach the WPT server.
    # Seen 2026-11-13 (run 43477054739): one runner process lost every connection to a
    # healthy server after preload/prefetch-cache.html and failed the remaining 6,653
    # names "fetch failed"; the other processes went on. The retry results replace the
    # first ones (zz-retry.jsonl sorts last); meta.json keeps both counts.
    first = read_results(results)
    retry_names = sorted("/" + n for n, (c, line) in first.items() if SERVER_FAILURE.search(line))
    retry = {"names": len(retry_names), "seconds": 0}
    if retry_names and len(retry_names) <= a.retry_max:
        for _ in range(40):
            if not any(port_open(p) for p in WPT_PORTS):
                break
            time.sleep(1)
        rdir = os.path.join(work, "retry")
        os.makedirs(rdir, exist_ok=True)
        with open(os.path.join(rdir, "retry.list"), "w") as f:
            f.write("\n".join(retry_names) + "\n")
        t_retry = time.time()
        retry["tool_exit"] = run_logged([sys.executable, tool, "run", "--list", os.path.join(rdir, "retry.list"), "--dir", rdir,
                                         "--wpt-root", wpt_root, "--native-engine", lib, "--jobs", str(a.jobs),
                                         "--max-hours", f"{a.retry_minutes / 60:.3f}"] + extra,
                                        os.path.join(out, "retry-tool.log"), a.retry_minutes * 60 + 300, env=env, cwd=work, monitor=monitor)
        retry["seconds"] = round(time.time() - t_retry)
        got = read_results(rdir)
        with open(os.path.join(results, "zz-retry.jsonl"), "w") as f:
            for n, (c, line) in sorted(got.items()):
                f.write(line if line.endswith("\n") else line + "\n")
        retry["results"] = len(got)
        retry["still_failing"] = sum(1 for c, line in got.values() if SERVER_FAILURE.search(line))
    elif retry_names:
        retry["skipped"] = f"more than {a.retry_max} names: not retried"
    text = open(tool_log, errors="replace").read()
    # Completion passes: a test process that ends with exit 0 in the middle of a test is
    # not started again by core's tool (before core 2026-11-14), and the rest of its list
    # is not run (fa4b3c77a: 200 names after a Test262 page). The test it ended on is
    # recorded as CRASH, and the names with no result run in a new pass.
    completion = []
    log_dir = results
    for attempt in range(6):
        have = read_results(results)
        missing = [n for n in mine if n.lstrip("/") not in have]
        if not missing or "stopped at --max-hours" in text or time.time() - t0 > (a.max_minutes + a.retry_minutes) * 60:
            break
        blamed = []
        for fn in sorted(os.listdir(log_dir)):
            if re.fullmatch(r"part\d+\.log", fn):
                starts = [l[6:].strip() for l in open(os.path.join(log_dir, fn), errors="replace") if l.startswith("START ")]
                if starts and starts[-1] not in have:
                    blamed.append(starts[-1])
        with open(os.path.join(results, f"zy-ended-{attempt}.jsonl"), "w") as f:
            for n in blamed:
                f.write(json.dumps({"file": n, "harness": "CRASH", "message": "the test process ended during this test with no result (exit 0)", "subtests": []}) + "\n")
        rest = [n for n in missing if n.lstrip("/") not in set(blamed)]
        entry = {"pass": attempt, "missing": len(missing), "ended_on": blamed, "run": len(rest)}
        completion.append(entry)
        log(f"completion pass {attempt}: {len(missing)} names had no result; ended on {blamed}; running {len(rest)}")
        if not rest:
            break
        for _ in range(40):
            if not any(port_open(p) for p in WPT_PORTS):
                break
            time.sleep(1)
        cdir = os.path.join(work, f"complete-{attempt}")
        os.makedirs(cdir, exist_ok=True)
        with open(os.path.join(cdir, "rest.list"), "w") as f:
            f.write("\n".join(rest) + "\n")
        entry["tool_exit"] = run_logged([sys.executable, tool, "run", "--list", os.path.join(cdir, "rest.list"), "--dir", cdir, "--wpt-root", wpt_root,
                                         "--native-engine", lib, "--jobs", str(a.jobs), "--max-hours", f"{a.retry_minutes / 60:.3f}"] + extra,
                                        os.path.join(out, "completion-tool.log"), a.retry_minutes * 60 + 300, env=env, cwd=work, monitor=monitor)
        got = read_results(cdir)
        with open(os.path.join(results, f"zz-complete-{attempt}.jsonl"), "w") as f:
            for n, (c, line) in sorted(got.items()):
                f.write(line if line.endswith("\n") else line + "\n")
        entry["results"] = len(got)
        log_dir = cdir
    done = read_results(results)
    want = {n.lstrip("/") for n in mine}
    ran = len(want & set(done))
    outcomes, server_failures = {}, 0
    for n, (c, line) in done.items():
        outcomes[c.get("harness", "?")] = outcomes.get(c.get("harness", "?"), 0) + 1
        if SERVER_FAILURE.search(line):
            server_failures += 1
    # Results and logs for the merge job (the runner's logs are large: gzip).
    keep = os.path.join(out, "results")
    os.makedirs(keep, exist_ok=True)
    for fn in sorted(os.listdir(results)):
        src = os.path.join(results, fn)
        if fn.endswith(".jsonl"):
            shutil.copyfile(src, os.path.join(keep, fn))
        elif fn.endswith(".log"):
            with open(src, "rb") as fi, gzip.open(os.path.join(out, fn + ".gz"), "wb") as fo:
                shutil.copyfileobj(fi, fo)
    finish(tool_exit=rc, run_seconds=run_seconds, retry=retry, completion=completion, memory=memory, names_run=ran, outcomes=outcomes, server_failures=server_failures,
           wptserve={"probes_ok": probes["ok"], "probes_failed": probes["failed"], "failed_streak_max": probes["streak_max"],
                     "exited_during_run": "wptserve exited" in text, "stopped_at_limit": "stopped at --max-hours" in text},
           jobs=a.jobs, max_minutes=a.max_minutes, log_excerpt=log_excerpt(tool_log) if ran < len(mine) else "")
    log(f"shard {a.index}/{a.shards}: {ran} of {len(mine)} names in {run_seconds} s, server failures {server_failures}, "
        f"probes {probes['ok']} ok / {probes['failed']} failed, tool exit {rc}")


def completeness(m):
    """complete, partial (some names have results) or none."""
    if not m.get("names_run"):
        return "none"
    return "complete" if m.get("names_run") == m.get("names_total") and m.get("shards_present") == m.get("shards") else "partial"


def shard_rows(shards, names_total, metas, missing_reasons):
    """One row per planned shard, present or not: what was planned, what ran, how it ended,
    why, and the end of its log. Missing shards are rows too, with the reason."""
    by = {x.get("index"): x for x in metas}
    rows = []
    for k in range(shards):
        x = by.get(k, {})
        planned = x.get("names", len(range(k, names_total, shards)) if names_total else None)
        rows.append({
            "index": k, "status": x.get("status") or ("missing" if str(k) in missing_reasons else "unknown"),
            "names_planned": planned, "names_run": x.get("names_run", 0),
            "tool_exit": x.get("tool_exit"), "started_utc": x.get("started_utc"), "finished_utc": x.get("finished_utc"),
            "wall_seconds": x.get("wall_seconds"), "runner": {kk: (x.get("runner") or {}).get(kk) for kk in ("os", "machine", "cpus", "image_version")},
            "start_check_tries": len(x.get("start_check") or []),
            "cause": missing_reasons.get(str(k)) or x.get("error") or "",
            "log_excerpt": x.get("log_excerpt", "")})
    return rows


def wpt_validity(m):
    """The rules for a full WPT run to count as a score. Returns the reasons it does not."""
    r = []
    if m.get("kind") != "full":
        r.append(f"kind {m.get('kind')}: not a full run")
    if not re.fullmatch(r"[0-9a-f]{40}", m.get("factoidal_commit") or ""):
        r.append("engine commit unknown")
    if not m.get("release_tag"):
        r.append("release tag unknown")
    if not re.fullmatch(r"[0-9a-f]{40}", m.get("wpt_commit") or ""):
        r.append("WPT commit unknown")
    if m.get("shards_present") != m.get("shards"):
        r.append(f"{completeness(m)} run: {m.get('shards_present')} of {m.get('shards')} shards gave results, "
                 f"{m.get('names_run') or 0} of {m.get('names_total')} names; shards missing: {m.get('shards_missing')}")
        # Each missing shard with its reason, the same reason once for all shards that share it.
        why = {}
        for k in m.get("shards_missing") or []:
            why.setdefault(re.sub(r"no result for \S+", "no result for its first test", (m.get("shards_missing_reasons") or {}).get(str(k), "reason unknown")), []).append(k)
        for reason, ks in why.items():
            r.append(f"shard{'s' if len(ks) > 1 else ''} {', '.join(map(str, ks))} missing: {reason}")
    if m.get("names_run") != m.get("names_total"):
        r.append(f"{(m.get('names_total') or 0) - (m.get('names_run') or 0)} of {m.get('names_total')} names not run")
    total = m.get("names_total") or 0
    if total and (m.get("server_failures") or 0) / total >= SERVER_FAILURE_MAX:
        r.append(f"test-server failures on {m['server_failures']} names ({100 * m['server_failures'] / total:.2f}%, limit {100 * SERVER_FAILURE_MAX:.1f}%)")
    for s in m.get("shard_health", []):
        if s.get("exited_during_run"):
            r.append(f"shard {s['index']}: wptserve exited during the run")
        if (s.get("failed_streak_max") or 0) >= PROBE_FAILURES_MAX:
            r.append(f"shard {s['index']}: wptserve did not answer {s['failed_streak_max']} probes in a row")
        if s.get("stopped_at_limit"):
            r.append(f"shard {s['index']}: stopped at the time limit")
        for p in s.get("problems", []):
            if s["index"] not in (m.get("shards_missing") or []):  # a missing shard's reason is above
                r.append(f"shard {s['index']}: {p}")
    if not m.get("denominator"):
        r.append("no denominator")
    return r


def outcome_columns(outcomes):
    o = {k.split(" ")[0]: 0 for k in outcomes}
    for k, v in outcomes.items():
        o[k.split(" ")[0]] = o.get(k.split(" ")[0], 0) + v
    cols = {c: o.pop(c.upper(), 0) for c in ("ok", "error", "timeout", "skip", "crash", "stall")}
    cols["no_result"] = o.pop("NO_RESULT", 0)
    cols["other"] = sum(o.values())
    return cols


def run_id_of(plan, suite, platform_):
    t = (plan.get("resolved_utc") or now_utc()).replace("-", "").replace(":", "")[:13] + "Z"
    gh = os.environ.get("GITHUB_RUN_ID")
    att = os.environ.get("GITHUB_RUN_ATTEMPT", "1")
    return f"{t}-{suite}-{platform_}" + (f"-gh{gh}a{att}" if gh else "-local")


# ---- what changed since the previous full run ----------------------------------------------
DROP_ALERT_POINTS = 0.2              # a fall of the share by more than this is reported as a drop


def load_full(path_or_url, work):
    """A factoidal-wpt-full-v1 result from a file (.json or .json.gz) or an address."""
    p = path_or_url
    if re.match(r"https?://", p):
        p = os.path.join(work, os.path.basename(path_or_url))
        http(path_or_url, dest=p, timeout=300)
    with (gzip.open(p, "rt") if p.endswith(".gz") else open(p)) as f:
        return json.load(f)


def previous_valid_run(runs, row):
    """The newest valid full run of the same platform, script engine and WPT commit whose
    engine commit is not newer than this one's (another commit, or an earlier run of the
    same commit: then the difference is flakiness)."""
    c = [r for r in runs if r["suite"] == "wpt" and r["valid"] == "true" and r["kind"] == "full" and r["platform"] == row["platform"]
         and r["script_engine"] == row["script_engine"] and r["wpt_commit"] == row["wpt_commit"] and r["run_id"] != row["run_id"]
         and r.get("result_url") and (r["commit_utc"] or "") <= (row["commit_utc"] or "") and (r["started_utc"] or "") < (row["started_utc"] or "~")]
    c.sort(key=lambda r: (r["commit_utc"] or "", r["started_utc"] or ""))
    return c[-1] if c else None


def full_changes(prev, cur, limit=60):
    """Differences between two full results: totals, each directory (top level and the
    finer strata) whose passed count changed, and the tests that lost or gained subtests."""
    def table(key):
        rows = []
        for d in sorted(set(prev.get(key, {})) | set(cur.get(key, {}))):
            b, a = prev.get(key, {}).get(d, {}), cur.get(key, {}).get(d, {})
            delta = a.get("passed", 0) - b.get("passed", 0)
            if delta:
                rows.append({"dir": d, "chrome": a.get("chrome", b.get("chrome", 0)), "before": b.get("passed", 0), "after": a.get("passed", 0), "delta": delta})
        return sorted(rows, key=lambda r: (r["delta"], r["dir"]))
    pb, pa = prev.get("passing", {}), cur.get("passing", {})
    worse, better = [], []
    for n in set(pb) | set(pa):
        b, a = pb.get(n, [0, 0, 0])[0], pa.get(n, [0, 0, 0])[0]
        if a != b:
            (worse if a < b else better).append({"test": n, "before": b, "after": a, "chrome": (pa.get(n) or pb.get(n))[2]})
    worse.sort(key=lambda t: (t["after"] - t["before"], t["test"]))
    better.sort(key=lambda t: (t["before"] - t["after"], t["test"]))
    lost = {}
    for t in worse:
        e = lost.setdefault(group_of(t["test"]), {"lost": 0, "tests": 0})
        e["lost"] += t["before"] - t["after"]
        e["tests"] += 1
    lost_by_dir = sorted(({"dir": d, **e} for d, e in lost.items()), key=lambda e: (-e["lost"], e["dir"]))
    tb, ta = prev["totals"], cur["totals"]
    den = cur["denominator"]["subtests"] if isinstance(cur.get("denominator"), dict) else cur.get("denominator")
    outcomes = {k: ta.get("outcomes", {}).get(k, 0) - tb.get("outcomes", {}).get(k, 0)
                for k in sorted(set(ta.get("outcomes", {})) | set(tb.get("outcomes", {})))}
    return {"passed_before": tb["passed"], "passed_after": ta["passed"], "passed_delta": ta["passed"] - tb["passed"],
            "points": round(100 * (ta["passed"] - tb["passed"]) / den, 4) if den else None,
            "outcomes_delta": {k: v for k, v in outcomes.items() if v},
            "directories": table("directories"), "strata": table("strata"), "lost_by_directory": lost_by_dir,
            "tests_worse": len(worse), "tests_better": len(better), "subtests_lost": sum(t["before"] - t["after"] for t in worse),
            "subtests_gained": sum(t["after"] - t["before"] for t in better),
            "worse": worse[:limit], "better": better[:limit], "worse_all": worse, "better_all": better}


def changes_markdown(ch, limit=25):
    p, c = ch["previous"], ch["changes"]
    drop = c["points"] is not None and c["points"] < -DROP_ALERT_POINTS
    L = [f"### {'DROP: ' if drop else ''}Since the previous full run: {c['passed_delta']:+,} subtests ({c['points']:+.4f} points)", "",
         f"Previous: `{p['run_id']}`, core `{p['commit'][:9]}`, {p['share_pct']}%. This run: core `{ch['commit'][:9]}`, {ch['share_pct']}%"
         + (" (the same commit: the difference is flakiness)." if p["commit"] == ch["commit"] else f"; {len(ch['commits_between'])} commits between."),
         f"Tests that lost subtests: {c['tests_worse']:,} (-{c['subtests_lost']:,}); that gained: {c['tests_better']:,} (+{c['subtests_gained']:,}). "
         f"Page outcomes: {', '.join(f'{k} {v:+}' for k, v in c['outcomes_delta'].items()) or 'unchanged'}.", ""]
    down = [d for d in c["strata"] if d["delta"] < 0]
    up = sorted((d for d in c["strata"] if d["delta"] > 0), key=lambda d: -d["delta"])
    for title, rows in (("Directories that fell", down), ("Directories that rose", up)):
        if rows:
            L += [f"**{title}** ({len(rows)}; the first {min(limit, len(rows))})", "", "| directory | Chrome | before | after | change |", "| --- | ---: | ---: | ---: | ---: |"]
            L += [f"| {d['dir']} | {d['chrome']:,} | {d['before']:,} | {d['after']:,} | {d['delta']:+,} |" for d in rows[:limit]] + [""]
    if c.get("lost_by_directory"):
        rows = c["lost_by_directory"]
        L += [f"**Where subtests were lost** (the losses alone, whatever the directory gained elsewhere; {len(rows)} directories, the first {min(limit, len(rows))})", "",
              "| directory | subtests lost | tests |", "| --- | ---: | ---: |"]
        L += [f"| {d['dir']} | {d['lost']:,} | {d['tests']:,} |" for d in rows[:limit]] + [""]
    if c["worse"]:
        L += [f"**Tests that lost most** (the first {min(limit, len(c['worse']))} of {c['tests_worse']:,})", "", "| test | before | after | Chrome |", "| --- | ---: | ---: | ---: |"]
        L += [f"| {t['test']} | {t['before']:,} | {t['after']:,} | {t['chrome']:,} |" for t in c["worse"][:limit]] + [""]
    if ch["commits_between"]:
        L += [f"**Commits between** ({len(ch['commits_between'])})", ""] + [f"- `{x['sha'][:9]}` {x['subject']}" for x in ch["commits_between"][:80]] + [""]
    return "\n".join(L)


def changes_since_previous(row, cur_full, work):
    """The changes record of a run against the previous valid one, or None. Never fatal."""
    try:
        prev = previous_valid_run(read_csv_url("runs.csv"), row)
        if not prev:
            return None
        os.makedirs(work, exist_ok=True)
        c = full_changes(load_full(prev["result_url"], work), cur_full)
        between = []
        if prev["factoidal_commit"] != row["factoidal_commit"]:
            try:
                cmp = api(f"repos/{CORE_REPO}/compare/{prev['factoidal_commit']}...{row['factoidal_commit']}")
                between = [{"sha": x["sha"], "subject": x["commit"]["message"].splitlines()[0][:140],
                            "committed_utc": x["commit"]["committer"]["date"]} for x in cmp.get("commits", [])]
            except RuntimeError as e:
                log(f"commits between: {e}")
        return {"format": "factoidal-wpt-changes-v1", "run_id": row["run_id"], "commit": row["factoidal_commit"], "share_pct": row["share_pct"],
                "previous": {"run_id": prev["run_id"], "commit": prev["factoidal_commit"], "share_pct": prev["share_pct"],
                             "share_ex_encoding_pct": prev["share_ex_encoding_pct"], "result_url": prev["result_url"]},
                "drop_alert": c["points"] is not None and c["points"] < -DROP_ALERT_POINTS, "commits_between": between, "changes": c}
    except Exception as e:  # a missing previous file must not lose the run's record
        log(f"changes since the previous run: {type(e).__name__}: {e}")
        return None


def cmd_wpt_changes(a):
    """Compare two full results by hand: --prev and --cur are files or addresses."""
    os.makedirs(a.out, exist_ok=True)
    prev, cur = load_full(a.prev, a.out), load_full(a.cur, a.out)
    c = full_changes(prev, cur)
    den = cur["denominator"]["subtests"]
    ch = {"format": "factoidal-wpt-changes-v1", "run_id": cur.get("notes", {}).get("run_id", ""), "commit": a.cur_commit,
          "share_pct": f"{100 * cur['totals']['passed'] / den:.4f}",
          "previous": {"run_id": prev.get("notes", {}).get("run_id", ""), "commit": a.prev_commit,
                       "share_pct": f"{100 * prev['totals']['passed'] / den:.4f}"},
          "drop_alert": c["points"] < -DROP_ALERT_POINTS, "commits_between": [], "changes": c}
    json.dump(ch, open(os.path.join(a.out, "changes.json"), "w"), indent=1)
    md = changes_markdown(ch, a.limit)
    open(os.path.join(a.out, "changes.md"), "w").write(md + "\n")
    print(md)


def cmd_wpt_merge(a):
    plan = json.load(open(a.plan))
    inputs = json.load(open(os.path.join(a.inputs, "inputs.json")))
    shard_dirs, health, metas = [], [], []
    plan["shards"] = plan.get("shards_by_platform", {}).get(a.platform, plan["shards"])
    for k in range(plan["shards"]):
        d = os.path.join(a.shards_dir, f"wpt-shard-{a.platform}-{k}")
        mp = os.path.join(d, "shard-meta.json")
        if os.path.exists(mp):
            m = json.load(open(mp))
            metas.append(m)
            health.append({"index": k, **m.get("wptserve", {}), "problems": m.get("problems", []) + ([m["error"]] if m.get("error") else [])})
            if os.path.isdir(os.path.join(d, "results")):
                shard_dirs.append(os.path.join(d, "results"))
    present = sorted(m["index"] for m in metas if os.path.isdir(os.path.join(a.shards_dir, f"wpt-shard-{a.platform}-{m['index']}", "results")))
    missing = sorted(set(range(plan["shards"])) - set(present))
    # Why each missing shard has no results: its own error, or what its artifact says.
    missing_reasons = {}
    for k in missing:
        d = os.path.join(a.shards_dir, f"wpt-shard-{a.platform}-{k}")
        sm = next((x for x in metas if x.get("index") == k), None)
        if not os.path.isdir(d):
            why = "no artifact: the job ended before uploading (cancelled, timed out, or its runner was lost)"
        elif sm is None:
            why = "artifact without shard-meta.json: the shard tool did not start or was killed"
        elif sm.get("error"):
            why = sm["error"]
        else:
            why = "shard-meta.json without results: " + (log_cause(os.path.join(d, "tool.log")) or "no error recorded")
        missing_reasons[str(k)] = why
        print(f"::error title=WPT {a.platform} shard {k} gave no results::{why}", flush=True)
    shard_table = shard_rows(plan["shards"], inputs["names"], metas, missing_reasons)
    os.makedirs(a.out, exist_ok=True)
    run_id = run_id_of(plan, "wpt", a.platform)
    full_json = os.path.join(a.out, "wpt-full.json")
    notes = {"run_id": run_id, "engine": f"factoidal-core {plan['core_commit'][:12]} ({plan['release_sets'][ENGINE_SET[a.platform]]['tag']}), "
             f"page scripts on {'BubblePopJS' if plan['script_engine'] == 'bubblepop' else 'QuickJS-NG in WasmVM (differential)'}",
             "run": f"{plan['shards']} shards on {a.platform}, workflow {plan.get('workflow_run_url')}"}
    json.dump(notes, open(os.path.join(a.out, "notes.json"), "w"))
    totals, dirs = {}, {}
    if shard_dirs:
        rc = subprocess.run([sys.executable, "-I", os.path.join(a.core, "tests/browser-wpt/wpt-full.py"), "--chrome", os.path.join(a.inputs, "chrome.json"),
                             "--results"] + shard_dirs + ["--denominator", str(inputs["denominator"]), "--wpt-commit", inputs["wpt_commit"],
                             "--notes", os.path.join(a.out, "notes.json"), "--out", full_json]).returncode
        if rc == 0:
            rep = json.load(open(full_json))
            totals, dirs = rep["totals"], rep["directories"]
    server_failures = 0
    for d in shard_dirs:
        for n, (c, line) in read_results(d).items():
            if SERVER_FAILURE.search(line):
                server_failures += 1
    enc = dirs.get("encoding", {"passed": 0, "chrome": 0})
    passed = totals.get("passed", 0)
    den = inputs["denominator"]
    # The webdriver/ group (WebDriver classic, wdspec) is in the headline whole. It runs only with the
    # engine's WebDriver endpoint (wpt-shard --webdriver, since 2026-11-27); before that every name was SKIP.
    # The share without it is in meta.json and the job summary, beside the headline (skills/wpt-runs).
    wd = dirs.get("webdriver", {"passed": 0, "chrome": 0})
    wd_share_ex = f"{100 * (passed - wd['passed']) / (den - wd['chrome']):.4f}" if den > wd["chrome"] else ""
    started = min((m["started_utc"] for m in metas), default=None)
    finished = max((m.get("finished_utc") or "" for m in metas), default=None)
    wall = round(max((m.get("wall_seconds") or 0 for m in metas), default=0) / 60, 1)
    tag = plan["release_sets"].get(ENGINE_SET[a.platform], {}).get("tag")
    m = {
        "run_id": run_id, "suite": "wpt", "platform": a.platform, "engine": "bubblepopkit-native", "script_engine": plan["script_engine"],
        "kind": plan["kind"], "trigger": plan["trigger"], "factoidal_commit": plan["core_commit"], "release_tag": tag,
        "wpt_commit": inputs["wpt_commit"], "names_total": inputs["names"], "names_run": totals.get("namesRun", 0),
        "passed": passed, "denominator": den, "shards": plan["shards"], "shards_present": len(present), "shards_missing": missing,
        "shards_missing_reasons": missing_reasons, "server_failures": server_failures, "shard_table": shard_table, "shard_health": health,
        "server_failures_first_pass": sum((x.get("retry") or {}).get("names", 0) for x in metas),
    }
    reasons = wpt_validity(m)
    out_cols = outcome_columns(totals.get("outcomes", {}))
    row = {
        "run_id": run_id, "started_utc": started, "finished_utc": finished, "trigger": plan["trigger"], "suite": "wpt",
        "platform": a.platform, "engine": "bubblepopkit-native", "script_engine": plan["script_engine"],
        "factoidal_commit": plan["core_commit"], "commit_utc": plan["commit_committer_utc"], "snapshot_branch": plan.get("snapshot_branch", ""),
        "release_tag": tag, "wpt_commit": inputs["wpt_commit"], "names_total": inputs["names"], "names_run": totals.get("namesRun", 0),
        "passed": passed, "denominator": den, "share_pct": f"{100 * passed / den:.4f}",
        "share_ex_encoding_pct": f"{100 * (passed - enc['passed']) / (den - enc['chrome']):.4f}" if den > enc["chrome"] else "",
        **out_cols, "failed": "", "server_failures": server_failures, "valid": "false" if reasons else "true",
        "invalid_reason": "; ".join(reasons), "kind": plan["kind"], "shards": plan["shards"], "wall_minutes": wall,
        "repeat_of": plan.get("repeat_of", ""), "runner": f"{RUNNER_LABEL[a.platform]} x{plan['shards']}",
        "workflow_run_url": plan.get("workflow_run_url", ""),
        "result_url": f"https://github.com/{BUILDS_REPO}/releases/download/{RESULTS_RELEASE}/{run_id}.wpt-full.json.gz" if totals else "",
        "meta_url": f"{RAW}/runs/{run_id}/meta.json",
    }
    meta = {"format": "factoidal-release-test-run-v1", "row": row, "plan": plan, "inputs": inputs,
            "validity": {"valid": not reasons, "reasons": reasons, "rules": wpt_validity.__doc__,
                         "server_failure_limit": SERVER_FAILURE_MAX, "probe_failure_limit": PROBE_FAILURES_MAX},
            "server_failures_first_pass": m["server_failures_first_pass"],
            "shards_missing_reasons": missing_reasons, "shard_table": shard_table,
            # completeness: complete (every shard, every name), partial (some results; the share
            # counts the missing names as not passed, so it is not a score), none (no results).
            "webdriver": {"passed": wd["passed"], "denominator": wd["chrome"], "share_ex_webdriver_pct": wd_share_ex,
                          "endpoint_enabled": any(x.get("webdriver_endpoint") for x in metas)},
            "completeness": completeness(m), "totals": totals, "shards": metas,
            "directories": {k: {kk: v[kk] for kk in ("names", "run", "chrome", "passed", "reported", "share", "outcomes")} for k, v in dirs.items()}}
    # What changed since the previous valid full run: the summary goes into meta.json and
    # the job summary, the whole record (every test that changed) into changes.json.
    ch = changes_since_previous(row, rep, os.path.join(a.out, "previous")) if totals and not reasons else None
    if ch:
        full = dict(ch, changes=dict(ch["changes"]))
        with gzip.open(os.path.join(a.out, f"{run_id}.wpt-changes.json.gz"), "wt") as f:
            json.dump(full, f)
        meta["changes_url"] = f"https://github.com/{BUILDS_REPO}/releases/download/{RESULTS_RELEASE}/{run_id}.wpt-changes.json.gz"
        for k in ("worse_all", "better_all"):
            ch["changes"].pop(k)
        meta["since_previous"] = ch
        open(os.path.join(a.out, "changes.md"), "w").write(changes_markdown(ch) + "\n")
        shutil.rmtree(os.path.join(a.out, "previous"), ignore_errors=True)
    json.dump(meta, open(os.path.join(a.out, "meta.json"), "w"), indent=1)
    json.dump(row, open(os.path.join(a.out, "row.json"), "w"), indent=1)
    if totals:
        with open(full_json, "rb") as fi, gzip.open(os.path.join(a.out, f"{run_id}.wpt-full.json.gz"), "wb") as fo:
            shutil.copyfileobj(fi, fo)
    verdict = "VALID" if not reasons else "INVALID (not a score): " + "; ".join(reasons)
    text = (f"### WPT {a.platform}: {verdict}\n\n" + (f"{passed:,} of {den:,} Chrome subtests = **{row['share_pct'][:5]}%**; "
            f"without encoding/ {row['share_ex_encoding_pct'][:5]}%; without webdriver/ {wd_share_ex[:5]}% "
            f"(webdriver/: {wd['passed']:,} of {wd['chrome']:,}). " if not reasons else
            f"Measured {passed:,} of {den:,} (not shown as a score). ") +
            f"{row['names_run']:,} of {row['names_total']:,} names; outcomes {totals.get('outcomes')}; server failures {server_failures}; "
            f"{len(present)} of {plan['shards']} shards; wall {wall} min. Run `{run_id}`.")
    summary(text)
    bad = [x for x in shard_table if x["status"] != "complete"]
    if bad:
        summary(f"{meta['completeness'].capitalize()} run. Shards not complete:\n\n| shard | status | names run | planned | cause |\n|---|---|---|---|---|\n" +
                "".join(f"| {x['index']} | {x['status']} | {x['names_run']} | {x['names_planned']} | {(x['cause'] or '').replace('|', '/')[:300]} |\n" for x in bad))
    if ch:
        summary(changes_markdown(ch))


# ---- the other suites -------------------------------------------------------------------------

# ("l4w3c:<name>", group, log file name, runner in bin/linux-x86_64, arguments, time budget
#  in s, submodules needed). Lean only: the F* suites (and their runners in the release) were
#  dropped on 2026-11-15 when automatic F* builds stopped; a key without the l4w3c: prefix is
#  read from formal/fstar/generate-report.sh's totals if one is added back.
SUITES = [
    ("l4w3c:sparql11", "lean-w3c", "l4w3c_sparql11.log", "l4w3c", ["--quiet", "third_party/testing/w3c/sparql/sparql11/manifest-all.ttl"], 1800, ["w3c"]),
    ("l4w3c:sparql12", "lean-w3c", "l4w3c_sparql12.log", "l4w3c", ["--quiet", "third_party/testing/w3c/sparql/sparql12/manifest.ttl"], 900, ["w3c"]),
    ("l4w3c:rdf11", "lean-w3c", "l4w3c_rdf11.log", "l4w3c", ["--quiet", "third_party/testing/w3c/rdf/rdf11/manifest.ttl"], 900, ["w3c"]),
    ("l4w3c:rdf12", "lean-w3c", "l4w3c_rdf12.log", "l4w3c", ["--quiet", "third_party/testing/w3c/rdf/rdf12/manifest.ttl"], 900, ["w3c"]),
    ("l4w3c:rdfc10", "lean-w3c", "l4w3c_rdfc10.log", "l4w3c", ["--quiet", "third_party/testing/rdf-canon/tests/manifest.ttl"], 900, ["rdf-canon"]),
]

# ---- lean-semweb: the semantic-web and data-format suites on the built-in engine ---------------
# The F* runners of these suites left the release on 2026-11-15. Their Lean runners are not
# release products, so the suites job of this group builds them from the release's core commit
# (build.yml's Lake cache, restore only, as test262.yml does), runs them through core's
# tools/lean-scoreboard.sh (one job per runner, its own parsers, a timeout per runner) and
# runs the OWL 2 test cases population by population (owl-populations.py).
SEMWEB_GROUP = "lean-semweb"
SEMWEB_EXES = ["l4shacl", "l4shacl-nodeexpr", "l4shacl-rules", "l4shex", "l4shexc", "l4rif", "l4csvw-rdf",
               "l4csvw-json", "l4csvw-validate", "l4xmlconf", "l4xslt", "l4schematron", "l4mathml", "l4jsonschema",
               "l4jsonld-probe", "l4jsonld-api", "l4jsonld-frame", "l4rml", "l4vc-probe", "l4rdf-semantics",
               "l4owl-probe"]
SEMWEB_JOBS = ["l4shacl-core10", "l4shacl-sparql10", "l4shacl-core12", "l4shacl-sparql12", "l4shacl-nodeexpr",
               "l4shacl-rules", "l4shex", "l4shexc", "l4rif", "l4csvw-rdf", "l4csvw-json", "l4csvw-validate",
               "l4xmlconf", "l4xslt", "l4schematron", "l4mathml", "l4jsonschema", "l4jsonld-probe", "l4jsonld-api",
               "l4jsonld-frame", "l4rml", "l4vc-probe", "l4rdf-semantics", "l4owl-probe-species"]
SEMWEB_SUBMODULES = ["w3c", "shacl", "shex", "json-ld", "csvw", "rml", "rml-modules/rml-core", "rml-modules/rml-io",
                     "rml-modules/rml-cc", "rml-modules/rml-fnml", "rml-modules/rml-star", "vc", "did",
                     "xslt1-xalan/xalan-test-src"]
SEMWEB_BUDGET = 2700                 # s, the scoreboard jobs together; each runner also has 1500 s
OWL_BUDGET = 2400                    # s, the OWL population runs (two processes at once)
# (suite, scoreboard job, spec_area of the row or None for the job's only row, label or None,
#  F* suite it continues or "").
SEMWEB_ROWS = [
    ("l4-shacl_core", "l4shacl-core10", None, None, "shacl_core"),
    ("l4-shacl_sparql", "l4shacl-sparql10", None, None, "shacl_sparql"),
    ("l4-shacl12_core", "l4shacl-core12", None, None, "shacl12_core"),
    ("l4-shacl12_sparql", "l4shacl-sparql12", None, None, "shacl12_sparql"),
    ("l4-shacl12_node_expr", "l4shacl-nodeexpr", None, None, "shacl12_node_expr"),
    ("l4-shacl12_rules", "l4shacl-rules", None, None, ""),
    ("l4-shex", "l4shex", None, None, "shex"),
    ("l4-shexc_differential", "l4shexc", "ShEx (ShExC parser vs ShExJ twins)", None, ""),
    ("l4-shexc_negative_syntax", "l4shexc", "ShEx negative syntax (ShExC reject fixtures)", None, ""),
    ("l4-shexc_negative_structure", "l4shexc", "ShEx negative structure (ShEx 2.1 section 5.7 schema requirements)", None, ""),
    ("l4-jsonld_tordf", "l4jsonld-probe", None, None, "jsonld_tordf"),
    ("l4-jsonld_expand", "l4jsonld-api", "JSON-LD expand", None, "jsonld_expand"),
    ("l4-jsonld_compact", "l4jsonld-api", "JSON-LD compact", None, "jsonld_compact"),
    ("l4-jsonld_flatten", "l4jsonld-api", "JSON-LD flatten", None, "jsonld_flatten"),
    ("l4-jsonld_fromrdf", "l4jsonld-api", "JSON-LD fromRdf", None, "jsonld_fromrdf"),
    ("l4-jsonld_html", "l4jsonld-api", "JSON-LD html", None, ""),
    ("l4-jsonld_frame", "l4jsonld-frame", None, None, ""),
    ("l4-csvw_csv2rdf", "l4csvw-rdf", None, None, "csvw_csv2rdf"),
    ("l4-csvw_csv2json", "l4csvw-json", None, None, "csvw_csv2json"),
    ("l4-csvw_validation", "l4csvw-validate", None, None, "csvw_validation"),
    ("l4-rml_core", "l4rml", "RML-Core", None, "rml_core"),
    ("l4-rml_io", "l4rml", "RML-IO", None, ""),
    ("l4-rml_cc", "l4rml", "RML-CC", None, ""),
    ("l4-rml_star", "l4rml", "RML-star", None, ""),
    ("l4-rml_fnml", "l4rml", "RML-FNML", None, ""),
    ("l4-rif_core", "l4rif", None, None, "rif_core"),
    ("l4-rdf12entail", "l4rdf-semantics", None, None, "rdf12entail"),
    ("l4-vc_stage1", "l4vc-probe", None, "vc-credential-structural", "vc_stage1"),
    ("l4-did_key", "l4vc-probe", None, "did:key", "did_key"),
    ("l4-vc_di_eddsa_rdfc_2022", "l4vc-probe", None, "vc-dataintegrity-eddsa-rdfc-2022", ""),
    ("l4-vc_di_eddsa_vectors", "l4vc-probe", None, "vc-di-eddsa-spec-vectors", ""),
    ("l4-vc_di_ecdsa_vectors", "l4vc-probe", None, "vc-di-ecdsa-spec-vectors", ""),
    ("l4-xml_conformance", "l4xmlconf", None, None, "xml_conformance"),
    ("l4-xslt", "l4xslt", None, None, "xslt"),
    ("l4-schematron", "l4schematron", None, None, "schematron"),
    ("l4-mathml", "l4mathml", None, None, "mathml"),
    ("l4-jsonschema", "l4jsonschema", None, None, "jsonschema"),
    ("l4-owl2-species-all", "l4owl-probe-species", None, "species verdict, all cases", ""),
    ("l4-owl2-species-dl", "l4owl-probe-species", None, "species, cases annotated DL", "owl_syntax_dl_species"),
    ("l4-owl2-species-full-only", "l4owl-probe-species", None, "species, cases annotated FULL only", ""),
]
# OWL 2 populations (owl-populations.py keys) -> suite. EL/QL/RL profile identification is the
# probe's --profile-id mode; a core commit whose probe lacks it is recorded with valid=false and
# that reason, so the population and its official size show and nothing reads it as a score.
OWL_POPULATIONS = [
    ("PositiveEntailmentTest/direct", "l4-owl2-positive-entailment-direct", ""),
    ("NegativeEntailmentTest/direct", "l4-owl2-negative-entailment-direct", ""),
    ("ConsistencyTest/direct", "l4-owl2-consistency-direct", ""),
    ("InconsistencyTest/direct", "l4-owl2-inconsistency-direct", "owl2_dl_inconsistency"),
    ("PositiveEntailmentTest/rdfbased", "l4-owl2-positive-entailment-rdfbased", ""),
    ("NegativeEntailmentTest/rdfbased", "l4-owl2-negative-entailment-rdfbased", ""),
    ("ConsistencyTest/rdfbased", "l4-owl2-consistency-rdfbased", ""),
    ("InconsistencyTest/rdfbased", "l4-owl2-inconsistency-rdfbased", ""),
    ("ProfileIdentificationTest/EL", "l4-owl2-profile-el", ""),
    ("ProfileIdentificationTest/QL", "l4-owl2-profile-ql", ""),
    ("ProfileIdentificationTest/RL", "l4-owl2-profile-rl", ""),
]
NO_PROFILE_CHECKER = ("the probe of this core commit has no --profile-id mode (OWL 2 EL/QL/RL recogniser): "
                      "not run (official size recorded)")

# ---- lean-xml: the XML family beyond XML 1.0 and XSLT 1.0 on the built-in engine -----------------
# The QT4 Community Group suites (XPath 4.0, XQuery 4.0, XSLT 4.0), the W3C XML Schema suite (XSD 1.1
# Part 1), RELAX NG, XInclude and Canonical XML: core's lean-scoreboard jobs of the same names (core
# PR 522). The QT4 runs take tens of minutes each, so they have a group of their own, in lanes
# that run at once (each lane one lean-scoreboard process with its own logs and JSON).
XML_GROUP = "lean-xml"
XML_EXES = ["l4qt4", "l4xslt4", "l4xsd11", "l4relaxng", "l4xinclude", "l4c14n"]
# Three lanes (the Linux runner has four CPUs; each lane runs one test set at a time): the XQuery
# run reads all fourteen qt4tests families, so it has a lane of its own.
XML_LANES = [["l4xslt4", "l4xslt4-xalan", "l4relaxng", "l4xinclude", "l4c14n"], ["l4qt4-xquery"], ["l4qt4-xpath", "l4xsd11"]]
# w3c: lean-scoreboard.sh refuses to run without third_party/testing/w3c/sparql (its fixtures check).
XML_SUBMODULES = ["w3c", "xsd", "xslt1-xalan/xalan-test-src"]
XML_JOB_TIMEOUT = 4800               # s, each runner
XML_BUDGET = 8400                    # s, each lane
# The QT4 jobs also have one row per family or test directory (label "family F"): each is the
# population of one specification (F&O, Serialization, Update, Full Text, EXPath, ...), a part of
# its run's total. The total rows have the empty label.
QT4_FAMILIES = ["prod", "op", "fn", "map", "array", "math", "app", "misc", "ser", "upd", "ft", "bin", "file", "xs"]
XML_ROWS = [
    ("l4-qt4-xpath", "l4qt4-xpath", None, "", ""),
    ("l4-qt4-xquery", "l4qt4-xquery", None, "", ""),
] + [(f"l4-qt4-xquery-{f}", "l4qt4-xquery", None, f"family {f}", "") for f in QT4_FAMILIES] + [
    ("l4-xslt4", "l4xslt4", None, "", ""),
    ("l4-xslt4-strm", "l4xslt4", None, "family strm", ""),
    # The Apache Xalan XSLT 1.0 corpus, by both engines (core job l4xslt4-xalan).
    ("l4-xslt10-xalan", "l4xslt4-xalan", None, "XSLT 1.0 engine", ""),
    ("l4-xslt4-xalan", "l4xslt4-xalan", None, "XSLT 4.0 engine", ""),
    ("l4-xsd11", "l4xsd11", None, None, ""),
    ("l4-relaxng-spec", "l4relaxng", None, "spectest (RELAX NG Specification)", ""),
    ("l4-relaxng-compact", "l4relaxng", None, "compacttest (Compact Syntax)", ""),
    ("l4-xinclude", "l4xinclude", None, None, ""),
    ("l4-c14n", "l4c14n", None, None, ""),
]
GROUP_EXES = {SEMWEB_GROUP: SEMWEB_EXES, XML_GROUP: XML_EXES}

SUITE_GROUPS = sorted({s[1] for s in SUITES} | {SEMWEB_GROUP, XML_GROUP})


def cmd_suite_groups(a):
    if a.exes:
        print(" ".join(GROUP_EXES.get(a.exes, [])))
        return
    groups = {g: sorted({sub for s in SUITES if s[1] == g for sub in s[6]}) for g in SUITE_GROUPS}
    groups[SEMWEB_GROUP] = sorted(SEMWEB_SUBMODULES)
    groups[XML_GROUP] = sorted(XML_SUBMODULES)
    print(json.dumps(groups) if a.json else "\n".join(f"{g}: {' '.join(v)}" for g, v in groups.items()))


def semweb_run(core, out):
    """The lean-semweb group: core's scoreboard jobs, then the OWL 2 populations. The runners
    must already be built in core (formal/lean4/.lake/build/bin)."""
    sw = os.path.join(out, "semweb")
    os.makedirs(sw, exist_ok=True)
    status = {}
    t0 = time.time()
    st = {"command": ["tools/lean-scoreboard.sh", "--only", ",".join(SEMWEB_JOBS)], "started_utc": now_utc()}
    with open(os.path.join(sw, "scoreboard.out"), "wb") as f:
        try:
            p = subprocess.run(["bash", "tools/lean-scoreboard.sh", "--only", ",".join(SEMWEB_JOBS), "--timeout", "1500",
                                "--json", os.path.join(sw, "scoreboard.json"), "--logdir", os.path.join(sw, "logs")],
                               cwd=core, stdout=f, stderr=subprocess.STDOUT, timeout=SEMWEB_BUDGET)
            st["exit"] = p.returncode
        except subprocess.TimeoutExpired:
            st.update(exit=124, error=f"no end in {SEMWEB_BUDGET} s")
    st.update(seconds=round(time.time() - t0), finished_utc=now_utc())
    status["scoreboard"] = st
    log(f"scoreboard: exit {st.get('exit')} in {st['seconds']} s")
    t0 = time.time()
    st = {"started_utc": now_utc()}
    owl = os.path.join(sw, "owl")
    cmd = [sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "owl-populations.py"), "run",
           "--probe", os.path.join(core, "formal/lean4/.lake/build/bin/l4owl-probe"),
           "--catalog", os.path.join(core, "third_party/testing/owl/all.rdf"), "--work", owl, "--timeout", str(OWL_BUDGET)]
    st["command"] = cmd[1:]
    with open(os.path.join(sw, "owl-populations.out"), "wb") as f:
        try:
            st["exit"] = subprocess.run(cmd, stdout=f, stderr=subprocess.STDOUT, timeout=OWL_BUDGET + 120).returncode
        except subprocess.TimeoutExpired:
            st.update(exit=124, error=f"no end in {OWL_BUDGET + 120} s")
    for fn in os.listdir(owl) if os.path.isdir(owl) else []:
        if fn.endswith(".rdf"):
            os.remove(os.path.join(owl, fn))      # the split catalogs: made again from all.rdf
    st.update(seconds=round(time.time() - t0), finished_utc=now_utc())
    status["owl-populations"] = st
    log(f"owl populations: exit {st.get('exit')} in {st['seconds']} s")
    json.dump(status, open(os.path.join(sw, "status.json"), "w"), indent=1)


def raise_stack():
    """The QT4 runners recurse deeply on large test documents: measured on macOS with a 64 MB stack
    (ulimit -s 65520). Linux starts processes with 8 MB, so the lanes get the hard limit (the
    runners' child processes inherit it)."""
    import resource
    _, hard = resource.getrlimit(resource.RLIMIT_STACK)
    try:
        resource.setrlimit(resource.RLIMIT_STACK, (hard, hard))
    except (ValueError, OSError):
        pass


def xml_run(core, out):
    """The lean-xml group: core's scoreboard jobs of XML_LANES, the lanes at once. The runners must
    already be built in core (formal/lean4/.lake/build/bin)."""
    xd = os.path.join(out, "xml")
    os.makedirs(xd, exist_ok=True)
    procs, t0 = [], time.time()
    for i, jobs in enumerate(XML_LANES):
        cmd = ["bash", "tools/lean-scoreboard.sh", "--only", ",".join(jobs), "--timeout", str(XML_JOB_TIMEOUT),
               "--json", os.path.join(xd, f"scoreboard-{i}.json"), "--logdir", os.path.join(xd, f"logs-{i}")]
        f = open(os.path.join(xd, f"scoreboard-{i}.out"), "wb")
        procs.append((cmd, f, {"command": cmd[1:], "started_utc": now_utc()},
                      subprocess.Popen(cmd, cwd=core, stdout=f, stderr=subprocess.STDOUT, preexec_fn=raise_stack)))
    status, rows = {}, []
    for i, (cmd, f, st, p) in enumerate(procs):
        try:
            st["exit"] = p.wait(timeout=max(1, XML_BUDGET - (time.time() - t0)))
        except subprocess.TimeoutExpired:
            p.kill()
            p.wait()
            st.update(exit=124, error=f"no end in {XML_BUDGET} s")
        f.close()
        st.update(seconds=round(time.time() - t0), finished_utc=now_utc())
        status[f"lane-{i}"] = st
        log(f"lean-xml lane {i} ({' '.join(XML_LANES[i])}): exit {st.get('exit')} in {st['seconds']} s")
        jp = os.path.join(xd, f"scoreboard-{i}.json")
        if os.path.exists(jp):
            rows += json.load(open(jp)).get("rows", [])
    json.dump({"rows": rows}, open(os.path.join(xd, "scoreboard.json"), "w"), indent=1)
    json.dump(status, open(os.path.join(xd, "status.json"), "w"), indent=1)


def cmd_suite_run(a):
    core, out = os.path.abspath(a.core), os.path.abspath(a.out)
    os.makedirs(os.path.join(out, "logs"), exist_ok=True)
    if a.group == SEMWEB_GROUP:
        return semweb_run(core, out)
    if a.group == XML_GROUP:
        return xml_run(core, out)
    bindir = os.path.join(os.path.abspath(a.bin), "bin", "linux-x86_64")
    status = {"group": a.group, "runner": runner_info(), "suites": {}}
    for key, group, logname, runner, args, budget, _ in SUITES:
        if group != a.group:
            continue
        exe = os.path.join(bindir, runner)
        t0 = time.time()
        st = {"runner": runner, "args": args, "budget_seconds": budget, "started_utc": now_utc()}
        if not os.access(exe, os.X_OK):
            st.update(exit=None, error=f"{runner} is not in the release")
        else:
            with open(os.path.join(out, "logs", logname), "wb") as f:
                try:
                    p = subprocess.run([exe] + args, cwd=core, stdout=f, stderr=subprocess.STDOUT, timeout=budget)
                    st["exit"] = p.returncode
                except subprocess.TimeoutExpired:
                    st["exit"] = 124
                    st["error"] = f"no end in {budget} s"
        st.update(seconds=round(time.time() - t0), finished_utc=now_utc())
        status["suites"][key] = st
        log(f"{key}: exit {st.get('exit')} in {st['seconds']} s")
    json.dump(status, open(os.path.join(out, f"status-{a.group}.json"), "w"), indent=1)


L4_TOTAL = re.compile(r"^TOTAL: (\d+) pass, (\d+) fail(.*)$", re.M)


# l4w3c's score line of each manifest it ran (one per sub-manifest of an umbrella manifest such as
# sparql11/manifest-all.ttl), before the TOTAL line: "<label>: P pass, F fail, S skip, U unsupported
# [, X expected-fail] (out of N)". Recorded in meta.json "parts", so the Hub can split SPARQL into
# Query, Update, result formats, ... and RDF into its syntaxes (core tests/browser-wpt/specs-data.py).
L4_PART = re.compile(r"^(?!TOTAL:)(\S[^\n]*?): (\d+) pass, (\d+) fail, (\d+) skip, (\d+) unsupported"
                     r"(?:, (\d+) expected-fail)? \(out of (\d+)\)$", re.M)


def parse_l4w3c_parts(text):
    return [{"label": m[0], "pass": int(m[1]), "fail": int(m[2]), "skip": int(m[3]), "unsupported": int(m[4]),
             "xfail": int(m[5] or 0), "total": int(m[6])} for m in L4_PART.findall(text)]


def parse_l4w3c(text):
    m = L4_TOTAL.findall(text)
    if not m:
        return None
    p, f, rest = int(m[-1][0]), int(m[-1][1]), m[-1][2]
    nums = dict((k, int(v)) for v, k in re.findall(r"(\d+) (skip|unsupported|error)", rest))
    tot = re.search(r"out of (\d+)", rest)
    total = int(tot[1]) if tot else p + f + sum(nums.values())
    return {"pass": p, "fail": f, "total": total, **nums}


def suite_validity(st, t):
    r = []
    if st is None:
        return ["the suite did not run (group job missing)"]
    if st.get("error"):
        r.append(st["error"])
    # 0: all passed; 1: some failed; 2: w3c_runner's "a sub-suite discovered nothing",
    # which still prints the score of the rest (kept in meta.json status.exit).
    if st.get("exit") not in (0, 1, 2) or (st.get("exit") == 2 and not (t or {}).get("total")):
        r.append(f"runner exit {st.get('exit')}")
    if t is None:
        r.append("no score line in the log")
    elif not t.get("total"):
        r.append("0 tests found")
    return r


def semweb_row(plan, suite, st, p, f, other, total, reasons):
    run_id = run_id_of(plan, suite, "linux-x86_64")
    row = {c: "" for c in RUNS_COLUMNS}
    row.update({
        "run_id": run_id, "started_utc": (st or {}).get("started_utc", ""), "finished_utc": (st or {}).get("finished_utc", ""),
        "trigger": plan["trigger"], "suite": suite, "platform": "linux-x86_64", "engine": "lean",
        "factoidal_commit": plan["core_commit"], "commit_utc": plan["commit_committer_utc"], "snapshot_branch": plan.get("snapshot_branch", ""),
        "release_tag": plan["release_sets"].get("linux-x86_64", {}).get("tag", ""),
        "names_total": total, "names_run": p + f, "passed": p, "denominator": total,
        "share_pct": f"{100 * p / total:.4f}" if total else "", "failed": f, "skip": other,
        "valid": "false" if reasons else "true", "invalid_reason": "; ".join(reasons), "kind": "full", "shards": 1,
        "wall_minutes": round(((st or {}).get("seconds") or 0) / 60, 1), "runner": "ubuntu-latest",
        "workflow_run_url": plan.get("workflow_run_url", ""), "meta_url": f"{RAW}/runs/{run_id}/meta.json",
    })
    return run_id, row


def scoreboard_rows(plan, group, table, sb, st):
    """One row per entry of table (suite, scoreboard job, spec_area or None, label or None, F* suite)
    from core's scoreboard JSON sb; a missing group, job or row is a row with valid=false."""
    rows, metas = [], {}
    for suite, job, area, label, fstar in table:
        reasons, r = [], None
        if sb is None:
            reasons.append(f"the {group} group did not run" if not st else f"no scoreboard JSON (exit {st.get('exit')})")
        else:
            cand = [x for x in sb.get("rows", []) if x.get("job") == job and (area is None or x.get("spec_area") == area)
                    and (label is None or x.get("label") == label)]
            if len(cand) != 1:
                reasons.append(f"scoreboard job {job}: {len(cand)} rows match, 1 expected")
            else:
                r = cand[0]
                if r.get("status") != "ok":
                    reasons.append(f"scoreboard status {r.get('status')}: {r.get('raw_summary_line') or r.get('note') or ''}"[:300])
                elif not r.get("total"):
                    reasons.append("0 tests found")
        p, f, o, tot = ((r or {}).get("pass") or 0, (r or {}).get("fail") or 0, (r or {}).get("other") or 0, (r or {}).get("total") or 0)
        run_id, row = semweb_row(plan, suite, {**(st or {}), "seconds": (r or {}).get("seconds") or 0}, p, f, o, tot, reasons)
        rows.append(row)
        metas[run_id] = {"format": "factoidal-release-test-run-v1", "row": row, "plan": plan, "status": st,
                         "scoreboard_row": r, "continues_fstar_suite": fstar, "group": group,
                         "parser": "core tools/lean-scoreboard.sh (its parser for the runner)",
                         "validity": {"valid": not reasons, "reasons": reasons}}
    return rows, metas


def xml_score(plan, logs):
    """Rows of the lean-xml group: one per XML_ROWS entry, from the lanes' scoreboard JSON. The group
    runs on the daily 13:41 run and by hand only; when it did not run there are no rows."""
    xd = os.path.join(logs, "xml")
    if not os.path.isdir(xd):
        return [], {}                  # the group did not run (resolve's xml=false): nothing to record
    status = json.load(open(os.path.join(xd, "status.json"))) if os.path.exists(os.path.join(xd, "status.json")) else {}
    sb_path = os.path.join(xd, "scoreboard.json")
    sb = json.load(open(sb_path)) if os.path.exists(sb_path) else None
    lanes = [status.get(f"lane-{i}") for i in range(len(XML_LANES))]
    st = None
    if any(lanes):
        st = {"started_utc": min(x["started_utc"] for x in lanes if x), "finished_utc": max(x.get("finished_utc", "") for x in lanes if x),
              "exit": max((x.get("exit") or 0) for x in lanes if x), "lanes": lanes}
    return scoreboard_rows(plan, XML_GROUP, XML_ROWS, sb, st)


def semweb_score(plan, logs):
    """Rows of the lean-semweb group: one per SEMWEB_ROWS entry (from core's scoreboard JSON)
    and one per OWL 2 population. A missing group, job or row is a row with valid=false."""
    sw = os.path.join(logs, "semweb")
    status = json.load(open(os.path.join(sw, "status.json"))) if os.path.exists(os.path.join(sw, "status.json")) else {}
    sb_path, pop_path = os.path.join(sw, "scoreboard.json"), os.path.join(sw, "owl", "populations.json")
    sb = json.load(open(sb_path)) if os.path.exists(sb_path) else None
    pops = json.load(open(pop_path)) if os.path.exists(pop_path) else None
    rows, metas = scoreboard_rows(plan, SEMWEB_GROUP, SEMWEB_ROWS, sb, status.get("scoreboard"))
    st = status.get("owl-populations")
    for key, suite, fstar in OWL_POPULATIONS:
        reasons, pp = [], (pops or {}).get("populations", {}).get(key)
        if pops is None:
            reasons.append("the lean-semweb group did not run" if not st else f"no populations.json (exit {st.get('exit')})")
        elif pp is None:
            reasons.append(f"population {key} not in populations.json")
        elif key.startswith("ProfileIdentificationTest/") and not pp.get("measured"):
            reasons.append(NO_PROFILE_CHECKER)
        elif not pp.get("measured"):
            reasons.append("the probe printed no line for this population"
                           + (f" ({pops['status'][key.split('/')[1]].get('error')})" if pops.get("status", {}).get(key.split("/")[1], {}).get("error") else ""))
        elif pp.get("reported") != pp.get("total"):
            reasons.append(f"the probe reported {pp.get('reported')} units, the official count is {pp.get('total')}")
        pp = pp or {}
        sem = "profile" if key.startswith("ProfileIdentificationTest/") else key.split("/")[1]
        pst = dict(st or {}, seconds=((pops or {}).get("status", {}).get(sem) or {}).get("seconds", (st or {}).get("seconds")))
        run_id, row = semweb_row(plan, suite, pst, pp.get("pass", 0), pp.get("fail", 0), pp.get("other", 0),
                                 pp.get("total", 0), reasons)
        rows.append(row)
        metas[run_id] = {"format": "factoidal-release-test-run-v1", "row": row, "plan": plan, "status": st,
                         "population": dict(pp, key=key), "source": (pops or {}).get("source"),
                         "regime": (pops or {}).get("regimes", {}).get(sem), "refute_ms": (pops or {}).get("refute_ms"),
                         "probe": (pops or {}).get("status", {}).get(sem), "continues_fstar_suite": fstar, "group": SEMWEB_GROUP,
                         "parser": "release-tests/owl-populations.py (the probe's per-type lines of each split catalog)",
                         "validity": {"valid": not reasons, "reasons": reasons}}
    return rows, metas


def cmd_suite_score(a):
    plan = json.load(open(a.plan))
    core = os.path.abspath(a.core)
    status = {}
    for fn in os.listdir(a.logs):
        if fn.startswith("status-"):
            status.update(json.load(open(os.path.join(a.logs, fn)))["suites"])
    od = os.path.join(core, "formal/fstar/ocaml-output")
    os.makedirs(od, exist_ok=True)
    for fn in os.listdir(os.path.join(a.logs, "logs")):
        shutil.copyfile(os.path.join(a.logs, "logs", fn), os.path.join(od, fn))
    totals = {}
    if any(not s[0].startswith("l4w3c:") for s in SUITES):
        rc = subprocess.run(["bash", "formal/fstar/generate-report.sh"], cwd=core, capture_output=True, text=True)
        latest = os.path.join(core, "docs/test-results/latest.json")
        if rc.returncode == 0 and os.path.exists(latest):
            totals = json.load(open(latest)).get("totals", {})
        else:
            log("generate-report.sh failed: " + (rc.stderr or "")[-2000:])
    rows, metas = [], {}
    for key, group, logname, runner, args, budget, subs in SUITES:
        st = status.get(key)
        lp = os.path.join(od, logname)
        parts = None
        if key.startswith("l4w3c:"):
            text = open(lp, errors="replace").read() if os.path.exists(lp) else ""
            t = parse_l4w3c(text) if text else None
            parts = parse_l4w3c_parts(text) if t else None
            engine = "lean"
        else:
            t = totals.get(key) if os.path.exists(lp) else None
            if t is not None and (t.get("present") is False or not isinstance(t, dict)):
                t = None
            engine = "fstar"
        reasons = suite_validity(st, t)
        suite = key.replace("l4w3c:", "l4w3c-")
        run_id = run_id_of(plan, suite, "linux-x86_64")
        p, tot = (t or {}).get("pass", 0), (t or {}).get("total", 0)
        row = {c: "" for c in RUNS_COLUMNS}
        row.update({
            "run_id": run_id, "started_utc": (st or {}).get("started_utc", ""), "finished_utc": (st or {}).get("finished_utc", ""),
            "trigger": plan["trigger"], "suite": suite, "platform": "linux-x86_64", "engine": engine,
            "factoidal_commit": plan["core_commit"], "commit_utc": plan["commit_committer_utc"], "snapshot_branch": plan.get("snapshot_branch", ""),
            "release_tag": plan["release_sets"].get("linux-x86_64", {}).get("tag", ""),
            "names_total": tot, "names_run": tot, "passed": p, "denominator": tot,
            "share_pct": f"{100 * p / tot:.4f}" if tot else "", "failed": (t or {}).get("fail", ""),
            "skip": (t or {}).get("skip", 0) + (t or {}).get("unsupported", 0) if t else "",
            "valid": "false" if reasons else "true", "invalid_reason": "; ".join(reasons), "kind": "full", "shards": 1,
            "wall_minutes": round(((st or {}).get("seconds") or 0) / 60, 1), "runner": "ubuntu-latest",
            "workflow_run_url": plan.get("workflow_run_url", ""), "meta_url": f"{RAW}/runs/{run_id}/meta.json",
        })
        rows.append(row)
        metas[run_id] = {"format": "factoidal-release-test-run-v1", "row": row, "plan": plan, "status": st, "totals": t,
                         **({"parts": parts} if parts else {}),
                         "command": [f"bin/linux-x86_64/{runner}"] + args, "submodules": subs,
                         "parser": "l4w3c TOTAL line" if engine == "lean" else "formal/fstar/generate-report.sh latest.json totals." + key,
                         "validity": {"valid": not reasons, "reasons": reasons}}
    sr, sm = semweb_score(plan, a.logs)
    rows += sr
    metas.update(sm)
    sr, sm = xml_score(plan, a.logs)
    rows += sr
    metas.update(sm)
    os.makedirs(a.out, exist_ok=True)
    json.dump(rows, open(os.path.join(a.out, "suite-rows.json"), "w"), indent=1)
    json.dump(metas, open(os.path.join(a.out, "suite-metas.json"), "w"), indent=1)
    md = ["### Other suites", "", "| Suite | Passed | Total | Share | Valid |", "| --- | ---: | ---: | ---: | --- |"]
    for r in rows:
        md.append(f"| {r['suite']} | {r['passed']} | {r['denominator']} | {r['share_pct'][:5] if r['valid'] == 'true' else '-'} | "
                  f"{'yes' if r['valid'] == 'true' else 'no: ' + r['invalid_reason']} |")
    summary("\n".join(md))


# ---- rivals ---------------------------------------------------------------------------------

def cmd_rivals(a):
    work = os.path.abspath(a.work)
    os.makedirs(work, exist_ok=True)
    chrome = json.load(open(os.path.join(a.inputs, "chrome.json")))
    want = {n: v["c"][1] for n, v in chrome.items() if v["c"][1] > 0}
    den = sum(v["c"][1] for v in chrome.values())
    enc_den = sum(c for n, c in want.items() if top(n) == "encoding")
    old = read_csv_url("rivals.csv")
    known = {(r["wpt_commit"], r["wptfyi_run_id"]) for r in old}
    known_missing = {(r["wpt_commit"], r["browser"]) for r in old if r.get("status") == "unavailable"}
    rows, missing = [], []

    def unavailable(product, channel, reason):
        # A rival that wpt.fyi cannot give is recorded as such (once per WPT commit) and never
        # fails the job: our own numbers must always be recorded.
        missing.append((product, reason))
        log(f"{product}: unavailable: {reason}")
        if (a.wpt_commit, product) not in known_missing:
            rows.append({"recorded_utc": now_utc(), "wpt_commit": a.wpt_commit, "browser": product, "channel": channel,
                         "status": "unavailable", "reason": reason[:200]})

    for product, channel in RIVALS:
        label = "&label=stable" if channel == "stable" else ""
        runs, err = None, ""
        for attempt in range(3):          # a few tries a few seconds apart; a 404 is "no run"
            try:
                runs = wptfyi_runs(f"product={product}&label=master{label}&sha={a.wpt_commit}")
                break
            except Exception as e:  # noqa: BLE001 - any failure of one rival is that rival's
                err = str(e)
                if "404" in err:
                    runs = []
                    break
                time.sleep(5 * (attempt + 1))
        if runs is None:
            unavailable(product, channel, f"wpt.fyi did not answer: {err}")
            continue
        if not runs:
            unavailable(product, channel, f"no {channel} run on wpt.fyi at this WPT commit")
            continue
        r = runs[0]
        if (a.wpt_commit, str(r["id"])) in known:
            continue
        try:
            s = load_summary(r["results_url"], os.path.join(work, f"{product}.json"))
        except Exception as e:  # noqa: BLE001
            unavailable(product, channel, f"summary of wpt.fyi run {r['id']} not loaded: {e}")
            continue
        passed = enc = reported = 0
        for n, c in want.items():
            v = s.get(n)
            if v:
                reported += 1
                p = min(v["c"][0], c)
                passed += p
                if top(n) == "encoding":
                    enc += p
        rows.append({"recorded_utc": now_utc(), "wpt_commit": a.wpt_commit, "browser": product, "version": r.get("browser_version"),
                     "channel": channel, "wptfyi_run_id": r["id"], "run_time_utc": r.get("time_start"), "passed": passed,
                     "denominator": den, "share_pct": f"{100 * passed / den:.4f}",
                     "share_ex_encoding_pct": f"{100 * (passed - enc) / (den - enc_den):.4f}", "names_total": len(want),
                     "names_reported": reported, "partial": str(reported < PARTIAL_BELOW * len(want)).lower(),
                     "summary_url": r["results_url"], "status": "ok", "reason": ""})
        os.remove(os.path.join(work, f"{product}.json"))
        log(f"{product} {r.get('browser_version')}: {passed} ({100 * passed / den:.2f}%), {reported} of {len(want)} names")
    os.makedirs(a.out, exist_ok=True)
    json.dump(rows, open(os.path.join(a.out, "rival-rows.json"), "w"), indent=1)
    ok = [r for r in rows if r.get("status") == "ok"]
    if ok or missing:
        summary("### Other browsers at WPT " + a.wpt_commit[:10] + "\n\n" + "\n".join(
            [f"- {r['browser']} {r['version']}: {r['share_pct'][:5]}%{' (partial run)' if r['partial'] == 'true' else ''}" for r in ok]
            + [f"- {p}: unavailable ({why})" for p, why in missing]))


# ---- record ---------------------------------------------------------------------------------

def append_csv(path, columns, rows):
    new = not os.path.exists(path)
    if not new:
        with open(path) as f:
            head = next(csv.reader(f), [])
        if head != columns and head == columns[:len(head)] and head == RIVALS_COLUMNS_V1:
            # the one allowed widening: rivals.csv gains status and reason (header line only)
            with open(path) as f:
                rest = f.read().split("\n", 1)[1]
            with open(path, "w") as f:
                f.write(",".join(columns) + "\n" + rest)
            head = columns
        if head != columns:
            die(f"{path}: its columns are not {columns[:4]}...; runs.csv is never rewritten, so a column change needs a new file")
    with open(path, "a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=columns, lineterminator="\n")
        if new:
            w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in columns})


def cmd_record(a):
    """Append rows found under --from (row.json + meta.json, suite-rows.json + suite-metas.json,
    rival-rows.json) to the results branch, with a new worktree each attempt, and push."""
    runs, metas, rivals, diffs = [], {}, [], []
    for dp, _, fs in os.walk(a.src):
        if "row.json" in fs and "meta.json" in fs:
            row = json.load(open(os.path.join(dp, "row.json")))
            metas[row["run_id"]] = json.load(open(os.path.join(dp, "meta.json")))
            (diffs if row["kind"] == "differential" else runs).append(row)
        if "suite-rows.json" in fs:
            runs += json.load(open(os.path.join(dp, "suite-rows.json")))
            metas.update(json.load(open(os.path.join(dp, "suite-metas.json"))))
        if "rival-rows.json" in fs:
            rivals += json.load(open(os.path.join(dp, "rival-rows.json")))
    if not (runs or rivals or diffs):
        log("nothing to record")
        return
    repo = os.path.abspath(a.repo)
    tmp = os.path.join(os.environ.get("RUNNER_TEMP", "/tmp"), f"results-{os.getpid()}")
    for attempt in range(1, 6):
        tree = f"{tmp}-{attempt}"
        if subprocess.run(["git", "-C", repo, "fetch", "-q", "origin", f"+refs/heads/{RESULTS_BRANCH}:refs/remotes/origin/{RESULTS_BRANCH}"]).returncode:
            time.sleep(5 * attempt)
            continue
        subprocess.run(["git", "-C", repo, "worktree", "add", "-q", "--detach", tree, f"refs/remotes/origin/{RESULTS_BRANCH}"], check=True)
        known = {r["run_id"] for r in (csv.DictReader(open(os.path.join(tree, "runs.csv"))) if os.path.exists(os.path.join(tree, "runs.csv")) else [])}
        new_runs = [r for r in runs if r["run_id"] not in known]
        append_csv(os.path.join(tree, "runs.csv"), RUNS_COLUMNS, new_runs)
        known_d = {r["run_id"] for r in (csv.DictReader(open(os.path.join(tree, "differential.csv"))) if os.path.exists(os.path.join(tree, "differential.csv")) else [])}
        if diffs:
            append_csv(os.path.join(tree, "differential.csv"), RUNS_COLUMNS, [r for r in diffs if r["run_id"] not in known_d])
        old_r = list(csv.DictReader(open(os.path.join(tree, "rivals.csv")))) if os.path.exists(os.path.join(tree, "rivals.csv")) else []
        known_r = {(r["wpt_commit"], r["wptfyi_run_id"]) for r in old_r if r.get("status") != "unavailable"}
        known_m = {(r["wpt_commit"], r["browser"]) for r in old_r if r.get("status") == "unavailable"}
        new_rivals = [r for r in rivals if (r.get("status") == "unavailable" and (r["wpt_commit"], r["browser"]) not in known_m)
                      or (r.get("status") != "unavailable" and (r["wpt_commit"], str(r["wptfyi_run_id"])) not in known_r)]
        if new_rivals:
            append_csv(os.path.join(tree, "rivals.csv"), RIVALS_COLUMNS, new_rivals)
        for rid, m in metas.items():
            d = os.path.join(tree, "runs", rid)
            os.makedirs(d, exist_ok=True)
            if not os.path.exists(os.path.join(d, "meta.json")):
                with open(os.path.join(d, "meta.json"), "w") as f:
                    json.dump(m, f, indent=1)
            if m.get("since_previous") and not os.path.exists(os.path.join(d, "changes.md")):
                with open(os.path.join(d, "changes.md"), "w") as f:
                    f.write(changes_markdown(m["since_previous"], 40) + "\n")
        subprocess.run(["git", "-C", tree, "add", "-A"], check=True)
        if subprocess.run(["git", "-C", tree, "diff", "--cached", "--quiet"]).returncode == 0:
            log("nothing new on the branch")
            return
        msg = f"results: {len(new_runs)} runs, {len(new_rivals)} rival rows" + (f" ({os.environ.get('GITHUB_RUN_ID')})" if os.environ.get("GITHUB_RUN_ID") else "")
        subprocess.run(["git", "-C", tree, "-c", "user.name=github-actions[bot]", "-c",
                        "user.email=41898282+github-actions[bot]@users.noreply.github.com", "commit", "-q", "-m", msg], check=True)
        if a.no_push:
            log(f"committed, not pushed: {tree}")
            return
        if subprocess.run(["git", "-C", tree, "push", "-q", "origin", f"HEAD:refs/heads/{RESULTS_BRANCH}"]).returncode == 0:
            log(f"pushed: {msg}")
            for r in new_runs + diffs:
                log(f"  {r['run_id']} {r['suite']} valid={r['valid']} {r['share_pct']}")
            return
        subprocess.run(["git", "-C", repo, "worktree", "remove", "--force", tree])
        time.sleep(5 * attempt)
    die("could not push to the results branch after 5 attempts")


# ---- main on Linux without waiting for build.yml (foafnaut-linux.yml's schedule) ------------

ENGINE_PATHS = ("formal/lean4/", "labs/demos/foafnaut/", "tools/wasmvm/", "tests/browser-wpt/")
NOT_ENGINE = re.compile(r"\.(md|json|txt|html|png|svg)$")


def engine_changed(base, head):
    """True when base...head changes a file that the engine or the WPT runner is built from."""
    cmp = api(f"repos/{CORE_REPO}/compare/{base}...{head}")
    files = [f["filename"] for f in cmp.get("files", [])]
    if cmp.get("status") not in ("ahead",) or len(files) >= 300:
        return True, f"compare status {cmp.get('status')}, {len(files)} files"
    hit = [f for f in files if f.startswith(ENGINE_PATHS) and not (f.startswith("tests/browser-wpt/") and NOT_ENGINE.search(f))]
    return bool(hit), (f"{len(hit)} engine files changed, e.g. {hit[0]}" if hit else f"{len(files)} files changed, none of the engine")


def cmd_linux_candidate(a):
    """The newest main commit, when it has no Linux engine release and it changes engine
    code since the newest commit that has one. Also starts build.yml for main when no
    build run was made since that commit (the hourly poll of build.yml is often late)."""
    head = api(f"repos/{CORE_REPO}/commits/main")
    sha, when = head["sha"], head["commit"]["committer"]["date"]
    by = releases_by_commit(list_releases(2))
    short = sha[:12]
    have = by.get(short, {"sets": {}})["sets"]
    out = {"sha": "", "short": "", "arches": "[]"}
    lset = ENGINE_SET["linux-x86_64"]
    if lset in have:
        why = f"main {short} has a Linux engine release"
    else:
        last, _ = newest_complete(by, [lset])
        changed, note = engine_changed(by[last]["commit"] or last, sha) if last else (True, "no Linux engine release yet")
        if changed:
            out = {"sha": sha, "short": short, "arches": '["x86_64"]'}
            why = f"main {short}: {note} since {last}: build"
        else:
            why = f"main {short}: {note} since {last}: no build (same engine as {last})"
    # build.yml for main: the macOS and other sets.
    if a.dispatch_build and "linux-x86_64" not in have:
        runs = api(f"repos/{BUILDS_REPO}/actions/workflows/build.yml/runs?per_page=30").get("workflow_runs", [])
        mine = [r for r in runs if r["event"] in ("schedule", "push") or (r["event"] == "workflow_dispatch" and (r.get("actor") or {}).get("login") == "github-actions[bot]")]
        seen = [r for r in mine if r["created_at"] > when]
        busy = [r for r in mine if r["status"] != "completed"]
        if not seen and not busy:
            req = urllib.request.Request(f"https://api.github.com/repos/{BUILDS_REPO}/actions/workflows/build.yml/dispatches", method="POST",
                                         data=json.dumps({"ref": "main"}).encode(),
                                         headers={"Authorization": f"Bearer {os.environ.get('GH_TOKEN')}", "Accept": "application/vnd.github+json",
                                                  "User-Agent": "factoidal-release-tests"})
            try:
                urllib.request.urlopen(req, timeout=60).read()
                why += "; build.yml started for main (no build run since that commit)"
            except urllib.error.HTTPError as e:
                why += f"; build.yml not started: HTTP {e.code}"
        else:
            why += f"; build.yml: {'a run is active' if busy else 'a run was made after that commit'}"
    gh_output(**out)
    summary(why)


def cmd_macos_candidate(a):
    """The main commit to build the macOS engine library for (foafnaut-macos.yml): the one
    asked, else the newest main commit that has a Linux engine release (so it compiles and
    changes the engine). Nothing when that commit has a macOS engine already."""
    by = releases_by_commit(list_releases(2))
    out = {"sha": "", "short": "", "release": "true"}
    if a.branch:
        # A branch commit on request: built and gated the same way, kept as a workflow
        # artifact only. Releases are of main commits.
        if not a.ref:
            die("a branch build needs core_ref", 2)
        sha = api(f"repos/{CORE_REPO}/commits/{a.ref}")["sha"]
        gh_output(sha=sha, short=sha[:12], release="false")
        summary(f"branch build asked: `{a.ref}` = {sha[:12]}; artifact only, no release")
        return
    if a.ref:
        sha = api(f"repos/{CORE_REPO}/commits/{a.ref}")["sha"]
        status = api(f"repos/{CORE_REPO}/compare/main...{sha}").get("status")
        if status not in ("behind", "identical"):
            die(f"{sha} is not on core main ({status}); for a branch commit dispatch with branch=true (artifact only)", 2)
        why = f"asked: {sha[:12]}"
    else:
        last, e = newest_complete(by, [ENGINE_SET["linux-x86_64"]])
        if not last:
            gh_output(**out)
            summary("no Linux engine release: nothing to build")
            return
        sha = e["commit"] or api(f"repos/{CORE_REPO}/commits/{last}")["sha"]
        why = f"newest main commit with a Linux engine: {sha[:12]}"
    have = by.get(sha[:12], {"sets": {}})["sets"]
    if ENGINE_SET["macos-arm64"] in have and not a.force:
        why += f"; it has {have[ENGINE_SET['macos-arm64']]['tag_name']}: no build"
    else:
        out = {"sha": sha, "short": sha[:12], "release": "true"}
        why += "; no macOS engine yet: build"
    gh_output(**out)
    summary(why)


def cmd_tail_gate_report(a):
    """The result of core's tail-recursion gate as a job summary and annotations. The
    declarations of modules compiled in this job (their .c is newer than --newer-than) are
    of this ref or of main since the Lake cache was made; the others come from that cache
    and may be of an older main."""
    text = open(a.log, errors="replace").read()
    if a.exit == 0:
        summary("Tail-recursion gate (build.yml's): passes.\n")
        return
    lines = text.splitlines()
    start = next((i for i, l in enumerate(lines) if l.startswith("GATE FAIL")), None)
    if start is None:
        summary(f"Tail-recursion gate: the audit ended with exit {a.exit} and no GATE FAIL list. Last lines:\n```\n" + "\n".join(lines[-15:]) + "\n```\n")
        print(f"::warning::tail-recursion audit: exit {a.exit}")
        return
    ref_time = os.path.getmtime(a.newer_than) if a.newer_than and os.path.exists(a.newer_than) else 0
    own, cached = [], []
    for l in lines[start + 1:]:
        m = re.match(r"\s+(\S+)\s+\(([^)]*)\)\s+(formal/lean4/(\S+)\.lean):(\d+)", l)
        if not m:
            continue
        c = os.path.join(a.core, "formal/lean4/.lake/build/ir", m[4] + ".c")
        fresh = os.path.exists(c) and os.path.getmtime(c) > ref_time
        (own if fresh else cached).append(f"{m[1]} ({m[2]}) {m[3]}:{m[5]}")
    out = [f"**Tail-recursion gate (build.yml's): FAIL.** {len(own)} declaration(s) in modules compiled here (this ref's, or main's since the Lake cache was made)"
           + (f", {len(cached)} in modules taken from the Lake cache (an older main: check them on main)" if cached else "") + ". "
           "With these on main, build.yml publishes no linux, web or macOS release. Make each tail-recursive or structural, "
           "or add a line with its bound to tools/lean-tail-recursion-allow.txt.", "", "```"] + own + (["-- from the cache:"] + cached if cached else []) + ["```", ""]
    summary("\n".join(out))
    for d in own[:10]:
        print(f"::warning::tail-recursion gate: {d} is not in tools/lean-tail-recursion-allow.txt")


# ---- branch check (branch-wpt.yml): a development check, never a score ---------------------

def group_of(name):
    parts = name.split("?")[0].strip("/").split("/")
    return "/".join(parts[:2]) if len(parts) > 2 else parts[0]


def cmd_branch_plan(a):
    """Choose the names (path prefixes and/or sample:N of the full list), the WPT commit and
    the baseline (the newest valid full run in runs.csv, at that WPT commit when one exists)."""
    os.makedirs(a.out, exist_ok=True)
    rows = [r for r in read_csv_url("runs.csv") if r["suite"] == "wpt" and r["valid"] == "true" and r["kind"] == "full"]
    if not rows:
        die("runs.csv has no valid full run for a baseline", 2)
    # Newest engine commit last; of one commit the Linux run (the check runs on Linux), then
    # the later run. (Before 2026-11-14 the order was the start time alone: a macOS run of
    # an older commit that started later would have become the baseline.)
    rows.sort(key=lambda r: (r["commit_utc"] or "", r["platform"] == "linux-x86_64", r["started_utc"] or ""))
    wpt_commit = a.wpt_commit or rows[-1]["wpt_commit"]
    same = [r for r in rows if r["wpt_commit"] == wpt_commit]
    base = (same or rows)[-1]
    # The baseline that tells most about the ref: the newest scored commit that the ref
    # contains. With the newest run of main as the baseline, a ref made from an older main
    # shows main's later changes as its own losses.
    base_note = ""
    if a.core_ref:
        try:
            sha = api(f"repos/{CORE_REPO}/commits/{a.core_ref}")["sha"]
            seen, tried = set(), 0
            for r in reversed(same or rows):
                c = r["factoidal_commit"]
                if c in seen:
                    continue
                seen.add(c)
                tried += 1
                if tried > 8:
                    base_note = " The ref contains none of the 8 newest scored commits of main: part of a difference is main's."
                    break
                if c == sha or api(f"repos/{CORE_REPO}/compare/{c}...{sha}").get("status") in ("ahead", "identical"):
                    if r is not base:
                        base_note = (f" The ref does not contain main's newest scored commit `{base['factoidal_commit'][:9]}`"
                                     f" ({base['share_pct'][:5]}%): the baseline is the newest scored commit it contains.")
                    base = r
                    break
            else:
                base_note = " The ref contains no scored commit of main: part of a difference is main's."
        except (RuntimeError, KeyError) as e:
            base_note = f" (The ref's ancestry was not read: {str(e)[:80]}; baseline: the newest run.)"
    crun = chrome_run(wpt_commit)
    chrome = load_summary(crun["results_url"], os.path.join(a.out, "chrome.json"))
    full = sorted(n for n, v in chrome.items() if v["c"][1] > 0)
    chosen, notes = set(), []
    for item in [x.strip() for x in (a.names or "").split(",") if x.strip()]:
        m = re.fullmatch(r"sample:(\d+)", item)
        if m:
            got = full[::max(1, int(m[1]))]
            notes.append(f"`{item}`: {len(got)} names (every {m[1]}th of {len(full)})")
        else:
            pre = "/" + item.strip("/")
            got = [n for n in full if n == pre or n.startswith(pre + "/") or n.startswith(pre + "?") or (item.endswith("/") is False and n.startswith(pre))]
            notes.append(f"`{item}`: {len(got)} names")
        chosen.update(got)
    if not chosen:
        die(f"no WPT name matches {a.names!r} at {wpt_commit[:10]} (names are path prefixes such as /dom/abort/, or sample:N)", 2)
    names = sorted(chosen)
    with open(os.path.join(a.out, "full.list"), "w") as f:
        f.write("\n".join(names) + "\n")
    raw = http(base["result_url"], timeout=300)
    passing = json.loads(gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw)["passing"]
    baseline = {n: passing[n][0] for n in names if n in passing}
    json.dump({"run": {k: base[k] for k in ("run_id", "factoidal_commit", "wpt_commit", "platform", "share_pct", "started_utc", "result_url")},
               "passed": baseline}, open(os.path.join(a.out, "baseline.json"), "w"))
    # At most 8 runners: the account runs 40 Linux jobs at a time (39 seen at once on
    # 2026-11-14), shared with the full runs of main (13 each) and other branch checks.
    shards = min(a.shards, 12) if a.shards else max(1, min(8, -(-len(names) // 3000)))
    web = newest_complete(releases_by_commit(list_releases(1)), ["foafnaut-web"])[1]
    inputs = {"wpt_commit": wpt_commit, "names": len(names), "selection": a.names, "selection_notes": notes, "shards": shards,
              "denominator": sum(chrome[n]["c"][1] for n in names), "wpt_same_as_baseline": bool(same),
              "chrome_run": {k: crun.get(k) for k in ("id", "browser_version", "results_url")},
              "web_tag": web["sets"]["foafnaut-web"]["tag_name"]}
    json.dump(inputs, open(os.path.join(a.out, "inputs.json"), "w"), indent=1)
    gh_output(matrix=json.dumps({"include": [{"shard": k, "shards": shards} for k in range(shards)]}),
              wpt_commit=wpt_commit, web_tag=inputs["web_tag"], names=len(names))
    summary(f"### Branch WPT check: plan\n\n{len(names)} names in {shards} shards at WPT `{wpt_commit[:10]}`: " + "; ".join(notes) +
            f". Baseline: `{base['run_id']}` (core `{base['factoidal_commit'][:12]}`, {base['platform']}, {base['share_pct'][:5]}% of all WPT)" +
            ("" if same else " at ANOTHER WPT commit: differences may be WPT's") + "." + base_note)


def cmd_branch_report(a):
    inputs = json.load(open(os.path.join(a.inputs, "inputs.json")))
    chrome = json.load(open(os.path.join(a.inputs, "chrome.json")))
    base = json.load(open(os.path.join(a.inputs, "baseline.json")))
    names = [l.strip() for l in open(os.path.join(a.inputs, "full.list")) if l.strip()]
    os.makedirs(a.out, exist_ok=True)
    got, shard_notes = {}, []
    with open(os.path.join(a.out, "results.jsonl"), "w") as allf:
        for k in range(inputs["shards"]):
            d = os.path.join(a.shards_dir, f"branch-shard-{k}")
            mp = os.path.join(d, "shard-meta.json")
            if not os.path.exists(mp):
                shard_notes.append(f"shard {k}: no result (the job failed)")
                continue
            m = json.load(open(mp))
            if m.get("error"):
                shard_notes.append(f"shard {k}: {m['error']}")
            if m.get("server_failures"):
                shard_notes.append(f"shard {k}: {m['server_failures']} names with a test-server failure after the retry")
            for n, (c, line) in read_results(os.path.join(d, "results")).items():
                got["/" + n] = c
                allf.write(line if line.endswith("\n") else line + "\n")
    groups, worse, better, missing = {}, [], [], []
    for n in names:
        ch = chrome[n]["c"][1]
        g = groups.setdefault(group_of(n), {"names": 0, "run": 0, "chrome": 0, "passed": 0, "baseline": 0, "outcomes": {}})
        b = min(base["passed"].get(n, 0), ch)
        g["names"] += 1
        g["chrome"] += ch
        g["baseline"] += b
        c = got.get(n)
        if c is None:
            missing.append(n)
            continue
        p = min(sum(1 for t in c.get("subtests", []) if t["status"] == "PASS"), ch)
        g["run"] += 1
        g["passed"] += p
        g["outcomes"][c.get("harness", "?")] = g["outcomes"].get(c.get("harness", "?"), 0) + 1
        if p < b:
            worse.append({"name": n, "baseline": b, "now": p, "chrome": ch, "harness": c.get("harness"), "message": (c.get("message") or "")[:200]})
        elif p > b:
            better.append({"name": n, "baseline": b, "now": p, "chrome": ch})
    tot = {k: sum(g[k] for g in groups.values()) for k in ("names", "run", "chrome", "passed", "baseline")}
    report = {"format": "factoidal-branch-wpt-v1", "core_ref": a.core_ref, "core_commit": a.core_commit, "inputs": inputs,
              "baseline": base["run"], "totals": tot, "groups": dict(sorted(groups.items())), "worse": worse, "better": better,
              "missing": missing, "shard_notes": shard_notes, "note": "a development check of selected names, not a score"}
    json.dump(report, open(os.path.join(a.out, "report.json"), "w"), indent=1)
    d = tot["passed"] - tot["baseline"]
    md = [f"## Branch WPT check: `{a.core_ref}` ({a.core_commit[:12]})", "",
          f"**{tot['passed']:,} of {tot['chrome']:,} Chrome subtests passed; baseline {tot['baseline']:,}; difference {d:+,}.** "
          f"{tot['run']:,} of {tot['names']:,} names run at WPT `{inputs['wpt_commit'][:10]}`. {len(worse)} tests got worse, {len(better)} got better. "
          f"Baseline: `{base['run']['run_id']}` (core `{base['run']['factoidal_commit'][:12]}`). A development check of the selected names, not a score.", ""]
    if missing or shard_notes:
        md += ["**Incomplete:** " + "; ".join(shard_notes + ([f"{len(missing)} names have no result"] if missing else [])), ""]
    md += ["| Directory | Names | Chrome subtests | Passed | Baseline | Difference | Outcomes |", "| --- | ---: | ---: | ---: | ---: | ---: | --- |"]
    order = sorted(groups.items(), key=lambda kv: (-abs(kv[1]["passed"] - kv[1]["baseline"]), kv[0]))
    for k, g in order[:150]:
        md.append(f"| {k} | {g['run']}/{g['names']} | {g['chrome']:,} | {g['passed']:,} | {g['baseline']:,} | {g['passed'] - g['baseline']:+,} | "
                  + ", ".join(f"{o} {c}" for o, c in sorted(g["outcomes"].items())) + " |")
    if len(order) > 150:
        md.append(f"| ({len(order) - 150} more directories in report.json) | | | | | | |")
    md += ["", f"### Tests that got worse ({len(worse)})", ""]
    for w in sorted(worse, key=lambda w: w["now"] - w["baseline"])[:200]:
        md.append(f"- `{w['name']}`: {w['baseline']} -> {w['now']} of {w['chrome']} ({w['harness']}{': ' + w['message'] if w['message'] else ''})")
    if len(worse) > 200:
        md.append(f"- ({len(worse) - 200} more in report.json)")
    md += ["", f"### Tests that got better ({len(better)}; the largest 40)", ""]
    for w in sorted(better, key=lambda w: w["baseline"] - w["now"])[:40]:
        md.append(f"- `{w['name']}`: {w['baseline']} -> {w['now']} of {w['chrome']}")
    text = "\n".join(md) + "\n"
    open(os.path.join(a.out, "report.md"), "w").write(text)
    summary(text[:900000])


# ---- seed: a local full run --------------------------------------------------------------------

def cmd_seed_local(a):
    rep = json.load(open(a.report))
    t = rep["totals"]
    den = rep["denominator"]["subtests"]
    enc = rep["directories"]["encoding"]
    run_id = a.run_id
    row = {c: "" for c in RUNS_COLUMNS}
    row.update({
        "run_id": run_id, "started_utc": a.started, "finished_utc": a.finished, "trigger": "manual", "suite": "wpt",
        "platform": "macos-arm64", "engine": "bubblepopkit-native", "script_engine": "bubblepop",
        "factoidal_commit": a.commit, "commit_utc": a.commit_utc, "release_tag": a.release_tag, "wpt_commit": rep["wptCommit"],
        "names_total": t["namesInChrome"], "names_run": t["namesRun"], "passed": t["passed"], "denominator": den,
        "share_pct": f"{100 * t['passed'] / den:.4f}", "share_ex_encoding_pct": f"{100 * (t['passed'] - enc['passed']) / (den - enc['chrome']):.4f}",
        **outcome_columns(t["outcomes"]), "server_failures": a.server_failures, "kind": "full", "shards": 1,
        "wall_minutes": a.wall_minutes, "runner": "local Mac (8 CPUs, 16 GB), wpt-score.py run --jobs 3",
        "result_url": f"https://github.com/{BUILDS_REPO}/releases/download/{RESULTS_RELEASE}/{run_id}.wpt-full.json.gz",
        "meta_url": f"{RAW}/runs/{run_id}/meta.json",
    })
    m = {"run_id": run_id, "kind": "full", "factoidal_commit": a.commit, "release_tag": a.release_tag, "wpt_commit": rep["wptCommit"],
         "names_total": t["namesInChrome"], "names_run": t["namesRun"], "server_failures": int(a.server_failures),
         "shards": 1, "shards_present": 1, "shards_missing": [], "denominator": den, "shard_health": []}
    reasons = wpt_validity(m)
    row.update(valid="false" if reasons else "true", invalid_reason="; ".join(reasons))
    meta = {"format": "factoidal-release-test-run-v1", "row": row, "validity": {"valid": not reasons, "reasons": reasons},
            "notes": rep.get("notes"), "local": a.note, "totals": t,
            "directories": {k: {kk: v[kk] for kk in ("names", "run", "chrome", "passed", "reported", "share", "outcomes")} for k, v in rep["directories"].items()}}
    os.makedirs(a.out, exist_ok=True)
    json.dump(row, open(os.path.join(a.out, "row.json"), "w"), indent=1)
    json.dump(meta, open(os.path.join(a.out, "meta.json"), "w"), indent=1)
    meta["source_report"] = f"https://github.com/{CORE_REPO}/blob/{a.core_commit_of_report}/tests/browser-wpt/wpt-full-20261113.json"
    json.dump(meta, open(os.path.join(a.out, "meta.json"), "w"), indent=1)
    with open(a.report, "rb") as fi, gzip.open(os.path.join(a.out, f"{run_id}.wpt-full.json.gz"), "wb") as fo:
        shutil.copyfileobj(fi, fo)
    print(json.dumps(row, indent=1))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("resolve")
    r.add_argument("--event", required=True)
    r.add_argument("--build-run-id", default="")
    r.add_argument("--run-url", default="")
    r.add_argument("--release", default="")
    r.add_argument("--wpt-commit", default="")
    r.add_argument("--suites", default="wpt,w3c")
    r.add_argument("--platforms", default="macos-arm64")
    r.add_argument("--script-engine", default="bubblepop", choices=["bubblepop", "quickjs"])
    r.add_argument("--shards", type=int, default=4, help="macOS shards")
    r.add_argument("--linux-shards", type=int, default=12)
    r.add_argument("--trigger", default="", help="dispatch only: the trigger to record (factoidal-release from foafnaut-linux.yml)")
    r.add_argument("--build-workflow", default="", help="workflow_run: the name of the workflow that ended")
    r.add_argument("--force", action="store_true")
    r.add_argument("--wait-minutes", type=int, default=0, help="schedule only: how long to wait for a running build")
    r.add_argument("--build-minutes", type=int, default=100, help="the usual length of a build.yml run")
    r.add_argument("--out", required=True)
    w = sub.add_parser("wpt-inputs")
    w.add_argument("--wpt-commit", required=True)
    w.add_argument("--out", required=True)
    w.add_argument("--timing-file", help="opt in to a local Linux BubblePop WPT timing artifact")
    w.add_argument("--timing-sha256", help="expected SHA-256 of --timing-file")
    s = sub.add_parser("wpt-shard")
    for k in ("--inputs", "--core", "--engine-dir", "--work", "--out", "--web-tag"):
        s.add_argument(k, required=True)
    s.add_argument("--engine-tag", default="")
    s.add_argument("--engine-lib", default="", help="an engine library file to use in place of a release's")
    s.add_argument("--index", type=int, required=True)
    s.add_argument("--shards", type=int, required=True)
    s.add_argument("--platform", default="macos-arm64", choices=sorted(ENGINE_SET))
    s.add_argument("--script-engine", default="bubblepop", choices=["bubblepop", "quickjs"])
    s.add_argument("--jobs", type=int, default=3)
    s.add_argument("--max-minutes", type=int, default=150)
    s.add_argument("--pydeps", help="directory with PyYAML for wptserve's Test262 pages")
    s.add_argument("--webdriver", action="store_true", help="run the wdspec files of webdriver/tests/classic/ "
                   "(passes --dangerously-enable-webdriver-endpoint to the test runner)")
    s.add_argument("--retry-max", type=int, default=15000, help="retry the server-failure names once when at most this many")
    s.add_argument("--retry-minutes", type=int, default=40)
    s.add_argument("--min-free-mb", type=int, default=1200, help="Linux: below this, kill the largest test process")
    s.add_argument("--start-tries", type=int, default=3, help="tries of the one-test start check before the shard gives up")
    m = sub.add_parser("wpt-merge")
    for k in ("--plan", "--inputs", "--shards-dir", "--core", "--out"):
        m.add_argument(k, required=True)
    m.add_argument("--platform", default="macos-arm64")
    wc = sub.add_parser("wpt-changes")
    for k in ("--prev", "--cur", "--out"):
        wc.add_argument(k, required=True)
    wc.add_argument("--prev-commit", default="")
    wc.add_argument("--cur-commit", default="")
    wc.add_argument("--limit", type=int, default=25)
    g = sub.add_parser("suite-groups")
    g.add_argument("--json", action="store_true")
    g.add_argument("--exes", default="", help="print the Lean executables a group builds")
    sr = sub.add_parser("suite-run")
    for k in ("--group", "--core", "--bin", "--out"):
        sr.add_argument(k, required=True)
    ss = sub.add_parser("suite-score")
    for k in ("--plan", "--core", "--logs", "--out"):
        ss.add_argument(k, required=True)
    rv = sub.add_parser("rivals")
    for k in ("--wpt-commit", "--inputs", "--work", "--out"):
        rv.add_argument(k, required=True)
    rc = sub.add_parser("record")
    rc.add_argument("--from", dest="src", required=True)
    rc.add_argument("--repo", default=".")
    rc.add_argument("--no-push", action="store_true")
    lc = sub.add_parser("linux-candidate")
    lc.add_argument("--dispatch-build", action="store_true")
    tg = sub.add_parser("tail-gate-report")
    tg.add_argument("--log", required=True)
    tg.add_argument("--exit", type=int, required=True)
    tg.add_argument("--core", default=".")
    tg.add_argument("--newer-than", default="")
    mc = sub.add_parser("macos-candidate")
    mc.add_argument("--ref", default="")
    mc.add_argument("--branch", action="store_true", help="a branch commit: artifact only, no release")
    mc.add_argument("--force", action="store_true")
    bp = sub.add_parser("branch-plan")
    bp.add_argument("--names", required=True)
    bp.add_argument("--core-ref", default="", help="the ref checked: the baseline is the newest scored commit it contains")
    bp.add_argument("--wpt-commit", default="")
    bp.add_argument("--shards", type=int, default=0)
    bp.add_argument("--out", required=True)
    br = sub.add_parser("branch-report")
    for k in ("--inputs", "--shards-dir", "--out", "--core-ref", "--core-commit"):
        br.add_argument(k, required=True)
    sl = sub.add_parser("seed-local")
    for k in ("--report", "--run-id", "--started", "--finished", "--commit", "--commit-utc", "--release-tag",
              "--server-failures", "--wall-minutes", "--core-commit-of-report", "--note", "--out"):
        sl.add_argument(k, required=True)
    a = ap.parse_args()
    {"resolve": cmd_resolve, "wpt-inputs": cmd_wpt_inputs, "wpt-shard": cmd_wpt_shard, "wpt-merge": cmd_wpt_merge, "wpt-changes": cmd_wpt_changes,
     "suite-groups": cmd_suite_groups, "suite-run": cmd_suite_run, "suite-score": cmd_suite_score, "rivals": cmd_rivals,
     "record": cmd_record, "seed-local": cmd_seed_local, "linux-candidate": cmd_linux_candidate, "macos-candidate": cmd_macos_candidate, "tail-gate-report": cmd_tail_gate_report, "branch-plan": cmd_branch_plan, "branch-report": cmd_branch_report}[a.cmd](a)


if __name__ == "__main__":
    main()
