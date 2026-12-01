#!/usr/bin/env python3
"""Prepare and verify an artefact-only WPT comparison against Foafnaut 0.38.1."""

import argparse
import base64
import ctypes
from datetime import UTC, datetime
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tarfile

BUILDS = "danbri/factoidal-builds"
CORE = "danbri/factoidal-core"
BASE = "bd0d78dd12ff727140262b5f88934c69d1f2d005"
WPT = "67903cd58bad06f6eb145dd58c5ff2822b5204b8"
WEB = "build-bd0d78dd12ff-foafnaut-web"
WEB_SHA = "f2b121436df58c06fa35e753d16e42e41607257ec95d02d079e696f86037f8e6"
TOOL_SHA = "f20fca2bb07647e2141ce278db9165bc261ac213f953a081ccdfcf7f79271d32"
# One read-only preview emitted the ordinary Linux worker from a different workflow.
LINUX_PREVIEW_RUN = "46560916621"
LINUX_PREVIEW_CORE = "c61bec1d324e2f5a08ce5996bfbdbda488c1ae46"
LINUX_PREVIEW_HEAD = "f2b1e4fd91aa8601e1e922ef52214d4d5ce75b10"
LINUX_PREVIEW_JOB = 142347867306
LINUX_PREVIEW_MAC_PAIR = "46560917299"
INPUTS = {
    "full.list": "f9191290dcfd560b6e8e9a6e5379ab47c4efc77faa846ade5d4c974990c51a06",
    "chrome.json": "de760cf668380f21f31071dad25803218069bacff55e53c5ebb1722c31dead42",
    "inputs.json": "3727ebd0a2f9a8ba91ac869952f51baf603ca37c3066bc3d8f38f06130a96f02",
}
PLATFORMS = {
    "linux-x86_64": {
        "baseline_run": "46164843294", "baseline_passed": 2112286,
        "driver_ref": "992d2b789f1ea101706c8382e1ce0571ca29fdcf",
        "image": "ubuntu-latest", "baseline_image_version": "20261122.9.1", "python": "3.13.18", "shards": 12,
        "producer": "build.yml", "job": "foafnaut-linux-native-worker",
        "artifact": "foafnaut-linux-native-worker", "library": "libweb-render.so", "set": "foafnaut-linux-x86_64",
    },
    "macos-arm64": {
        "baseline_run": "46142310707", "baseline_passed": 2112303,
        "driver_ref": "f95abb2bce8dcf0b5074c79e2c8fabdc704fb4be",
        "image": "macos-15", "baseline_image_version": "20261123.0558.1", "python": "3.13.17", "shards": 4,
        "producer": "foafnaut-macos.yml", "job": "libweb-render.dylib arm64",
        "artifact": "foafnaut-engine-darwin-arm64", "library": "libweb-render.dylib", "set": "foafnaut-darwin-arm64",
    },
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def read(path):
    return json.loads(path.read_text())


def write(path, value):
    path.write_text(json.dumps(value, indent=2) + "\n")


def api(path):
    return json.loads(subprocess.check_output(["gh", "api", path]))


def run_record(run_id, workflow, *, candidate_commit=None):
    run = api(f"repos/{BUILDS}/actions/runs/{run_id}")
    require(run["repository"]["full_name"] == BUILDS and run["head_repository"]["full_name"] == BUILDS,
            f"Run {run_id} has an unexpected repository")
    if workflow == "build.yml" and run_id == LINUX_PREVIEW_RUN:
        require(candidate_commit == LINUX_PREVIEW_CORE
                and run["id"] == int(LINUX_PREVIEW_RUN)
                and run["head_sha"] == LINUX_PREVIEW_HEAD and run["run_attempt"] == 1
                and run["event"] == "workflow_dispatch",
                f"Run {run_id} does not match the pinned Linux preview")
        workflow = "foafnaut-host-tests.yml"
    require(run["path"].split("@")[0] == f".github/workflows/{workflow}", f"Run {run_id} has an unexpected workflow")
    return run


def download(run_id, name, destination):
    subprocess.run(["gh", "run", "download", run_id, "-R", BUILDS, "-n", name, "-D", str(destination)], check=True)


def verify_inputs(path):
    for name, sha in INPUTS.items():
        require(digest(path / name) == sha, f"Unexpected SHA-256 for {path / name}")


def verify_harness(path):
    commit = subprocess.check_output(["git", "-C", str(path), "rev-parse", "HEAD"], text=True).strip()
    require(commit == BASE, "Wrong harness checkout")
    require(digest(path / "tests/browser-wpt/wpt-score.py") == TOOL_SHA, "Wrong shard runner digest")


def verify_web(path):
    path.mkdir()
    subprocess.run(["gh", "release", "download", WEB, "-R", BUILDS, "-p", "foafnaut-web.tar.gz",
                    "-p", "build-info.json", "-D", str(path)], check=True)
    info = read(path / "build-info.json")
    require(info["source_commit"] == BASE and info["artifacts"]["foafnaut-web.tar.gz"]["sha256"] == WEB_SHA
            and digest(path / "foafnaut-web.tar.gz") == WEB_SHA, "Wrong pinned web support release")


def stage_engine(source, target, commit, config, run):
    lib = target / config["library"]
    if lib.suffix == ".so":
        require((source / "source-commit.txt").read_text().strip() == commit, "Linux source marker mismatch")
        checksum, name = (source / "SHA256SUMS").read_text().split()
        require(name == lib.name and digest(source / name) == checksum, "Linux engine checksum mismatch")
        shutil.copyfile(source / name, lib)
        return {"library_sha256": checksum}

    info = read(source / "build-info.json")
    require(info["source_repo"] == CORE and info["source_commit"] == commit and info["set"] == config["artifact"]
            and info["run_url"] == run["html_url"] and info["toolchains"]["platform"] == "darwin-arm64",
            "Mac engine build marker mismatch")
    archive = source / (config["artifact"] + ".tar.gz")
    manifest = info["artifacts"][archive.name]
    require(archive.stat().st_size == manifest["size"] and digest(archive) == manifest["sha256"], "Mac engine archive mismatch")
    member_name = f"foafnaut/{lib.name}"
    expected = manifest["files"][member_name]
    with tarfile.open(archive, "r:gz") as tar:
        members = [member for member in tar if member.name == member_name]
        require(len(members) == 1 and members[0].isfile() and members[0].size == expected["size"], "Invalid Mac engine member")
        with tar.extractfile(members[0]) as stream, lib.open("wb") as destination:
            shutil.copyfileobj(stream, destination)
    require(digest(lib) == expected["sha256"], "Mac engine checksum mismatch")
    return {"archive_sha256": manifest["sha256"], "library_sha256": expected["sha256"], "toolchains": info["toolchains"]}


def prepare(a):
    match = re.fullmatch(r"paired:([0-9a-f]{40}):([1-9][0-9]*):([1-9][0-9]*)", a.selection)
    require(match is not None, "Expected paired:<full core SHA>:<Linux build run>:<Apple Silicon build run>")
    commit, linux, mac = match.groups()
    if linux == LINUX_PREVIEW_RUN:
        require(mac == LINUX_PREVIEW_MAC_PAIR, "Wrong Mac producer for the pinned Linux preview")
    source = api(f"repos/{CORE}/commits/{commit}")
    require(source["sha"] == commit, "Candidate commit mismatch")
    tc = api(f"repos/{CORE}/contents/formal/lean4/lean-toolchain?ref={commit}")
    require(tc["encoding"] == "base64", "Unexpected Lean toolchain receipt encoding")
    lean_toolchain = base64.b64decode(tc["content"]).decode().strip()
    matrix, score_matrix = [], []
    for (platform, config), run_id in zip(PLATFORMS.items(), [linux, mac]):
        base_id = config["baseline_run"]
        base = run_record(base_id, "release-tests.yml")
        require(base["head_sha"] == config["driver_ref"], f"Wrong baseline workflow revision for {platform}")
        target = a.out / platform
        download(base_id, "wpt-inputs", target / "inputs")
        verify_inputs(target / "inputs")
        download(base_id, "plan", target / "baseline")
        plan = read(target / "baseline" / "plan.json")
        require(plan["core_commit"] == BASE and plan["script_engine"] == "bubblepop" and
                plan.get("shards_by_platform", {}).get(platform, plan["shards"]) == config["shards"],
                f"Unexpected baseline plan for {platform}")

        run = run_record(run_id, config["producer"], candidate_commit=commit)
        jobs = api(f"repos/{BUILDS}/actions/runs/{run_id}/attempts/{run['run_attempt']}/jobs?per_page=100")["jobs"]
        require(any(job["name"] == config["job"] and job["conclusion"] == "success"
                    and (run_id != LINUX_PREVIEW_RUN
                         or (job["id"] == LINUX_PREVIEW_JOB and job["head_sha"] == LINUX_PREVIEW_HEAD))
                    for job in jobs),
                f"Run {run_id} has no passing expected producer job")
        engine = target / "engine"
        engine.mkdir()
        download(run_id, config["artifact"], target / "download")
        receipt = stage_engine(target / "download", engine, commit, config, run)
        shutil.rmtree(target / "download")
        receipt.update(commit=commit, platform=platform, producer_url=run["html_url"], producer_attempt=run["run_attempt"],
                       producer_workflow_sha=run["head_sha"], lean_toolchain=lean_toolchain,
                       baseline_core=BASE, baseline_run_url=base["html_url"],
                       baseline_image_version=config["baseline_image_version"], driver_ref=config["driver_ref"],
                       inputs_sha256=INPUTS, harness_tool_sha256=TOOL_SHA, web_sha256=WEB_SHA)
        write(engine / "receipt.json", receipt)
        # The pinned validity driver requires a nonempty engine identifier in its tag field.
        # The artifact run and attempt identify the candidate; no published release is involved.
        engine_id = f"ci-run-{run_id}-attempt-{run['run_attempt']}"
        plan.update(core_commit=commit, commit_committer_utc=source["commit"]["committer"]["date"],
                    trigger="paired-comparison", kind="full", workflow_run_url=os.environ["RUN_URL"],
                    resolved_utc=datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
                    engine_artifact=receipt,
                    release_sets={config["set"]: {"tag": engine_id}, "foafnaut-web": {"tag": WEB}})
        plan.pop("repeat_of", None)
        plan.pop("snapshot_branch", None)
        plan["record"] = False
        write(target / "plan.json", plan)
        score_matrix.append({"platform": platform, "driver_ref": config["driver_ref"]})
        for index in range(config["shards"]):
            matrix.append({"platform": platform, "index": index, "shards": config["shards"], "image": config["image"],
                           "python": config["python"], "driver_ref": config["driver_ref"], "library": config["library"]})
    verify_web(a.out.parent / "verified-web")
    with open(os.environ["GITHUB_OUTPUT"], "a") as out:
        print("matrix=" + json.dumps({"include": matrix}, separators=(",", ":")), file=out)
        print("score_matrix=" + json.dumps({"include": score_matrix}, separators=(",", ":")), file=out)
        print("commit=" + commit, file=out)


def preflight(a):
    verify_inputs(a.stage / "inputs")
    verify_harness(a.harness)
    engine = a.stage / "engine"
    receipt = read(engine / "receipt.json")
    config = PLATFORMS[a.platform]
    require(receipt["commit"] == a.commit and receipt["platform"] == a.platform, "Wrong staged engine")
    lib = engine / config["library"]
    require(digest(lib) == receipt["library_sha256"], "Staged engine checksum mismatch")
    linkage = ["ldd", str(lib)] if lib.suffix == ".so" else ["otool", "-L", str(lib)]
    receipt["linkage"] = subprocess.check_output(linkage, text=True)
    ffi = ctypes.CDLL(str(lib))
    call = ffi.web_document_call
    call.argtypes = [ctypes.c_char_p, ctypes.c_char_p, ctypes.c_uint32, ctypes.c_uint32]
    call.restype = ctypes.c_void_p
    ffi.web_render_free.argtypes = [ctypes.c_void_p]
    ffi.web_render_free.restype = None
    result = call(b"", b'{"op":"engineBuild"}', 1, 1)
    require(result, "Engine did not return its build facts")
    try:
        facts = json.loads(ctypes.string_at(result))
    finally:
        ffi.web_render_free(result)
    require(facts["commit"] == a.commit and facts["dirty"] is False, "Engine reports unexpected build facts")
    receipt.update(engine_build=facts, image_version=os.environ.get("ImageVersion"))
    a.out.mkdir(parents=True, exist_ok=True)
    write(a.out / "paired-receipt.json", receipt)


def merge(a):
    verify_inputs(a.stage / "inputs")
    verify_harness(a.harness)
    config = PLATFORMS[a.platform]
    receipt = read(a.stage / "engine" / "receipt.json")
    for index in range(config["shards"]):
        shard = a.shards / f"wpt-shard-{a.platform}-{index}"
        if not (shard / "shard-meta.json").exists():
            continue
        meta = read(shard / "shard-meta.json")
        shard_receipt = read(shard / "paired-receipt.json")
        web = meta.get("release_sets", {}).get("foafnaut-web", {})
        require(shard_receipt["engine_build"]["commit"] == receipt["commit"] and meta["index"] == index and
                meta["platform"] == a.platform and meta["engine_sha256"] == receipt["library_sha256"] and
                meta["shards"] == config["shards"] and meta["tool_commit"] == BASE and meta["tool_sha256"] == TOOL_SHA
                and meta["wpt_commit"] == WPT and meta["script_engine"] == "bubblepop"
                and web.get("tag") == WEB and web.get("tarball_sha256") == WEB_SHA,
                f"Unexpected shard provenance for {shard}")
    driver_env = {key: value for key, value in os.environ.items() if key != "GITHUB_STEP_SUMMARY"}
    subprocess.run(["python3", str(a.driver), "wpt-merge", "--plan", str(a.stage / "plan.json"),
                    "--inputs", str(a.stage / "inputs"), "--shards-dir", str(a.shards), "--core", str(a.harness),
                    "--platform", a.platform, "--out", str(a.out)], check=True, env=driver_env)
    result = read(a.out / "meta.json")
    result["engine_artifact"] = receipt
    for name in ("release_tag", "result_url", "meta_url"):
        result["row"][name] = ""
    result.pop("changes_url", None)
    write(a.out / "row.json", result["row"])
    write(a.out / "meta.json", result)
    want = 2275702
    valid = result["validity"]["valid"] and result["row"]["denominator"] == want and result["row"]["names_run"] == 95210
    with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as out:
        print(f"### {a.platform} paired comparison\n", file=out)
        if valid:
            row = result["row"]
            passed = row["passed"]
            baseline = config["baseline_passed"]
            delta = passed - baseline
            print(f"Candidate passed {passed:,} of {want:,} ({row['share_pct']}%). "
                  f"0.38.1 passed {baseline:,} ({100 * baseline / want:.4f}%). "
                  f"Change {delta:+,} ({100 * delta / want:+.4f} percentage points).", file=out)
            print(f"\nWith encoding excluded: {row['share_ex_encoding_pct']}%. "
                  f"With WebDriver excluded: {result['webdriver']['share_ex_webdriver_pct']}%. "
                  f"Crashes: {row['crash']:,}. Stalls: {row['stall']:,}.", file=out)
        else:
            print("Comparison invalid. No change in score reported.", file=out)
            for reason in result["validity"]["reasons"]:
                print(f"- {reason}", file=out)
    require(valid, f"Invalid paired comparison on {a.platform}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    prep = commands.add_parser("prepare")
    prep.add_argument("--selection", required=True)
    for name in ["preflight", "merge"]:
        command = commands.add_parser(name)
        command.add_argument("--platform", choices=PLATFORMS, required=True)
        command.add_argument("--harness", type=Path, required=True)
        command.add_argument("--stage", type=Path, required=True)
    commands.choices["preflight"].add_argument("--commit", required=True)
    for flag in ["shards", "driver"]:
        commands.choices["merge"].add_argument(f"--{flag}", type=Path, required=True)
    for command in commands.choices.values():
        command.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    globals()[args.command](args)


if __name__ == "__main__":
    main()
