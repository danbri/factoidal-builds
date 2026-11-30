#!/usr/bin/env python3
"""Install and check the existing Lean Wasm artefact for browser acceptance."""

import argparse
import io
import json
from pathlib import Path
import re
import runpy
import stat
import subprocess
from types import SimpleNamespace
from zipfile import BadZipFile, ZipFile


REPO = "danbri/factoidal-builds"
JOBS = {"lean-wasm", "web-gates"}
LEGACY = "docs/npm/lean/version.json"
META = "meta/toolchains-lean-wasm.json"


def api(path, binary=False):
    reply = subprocess.check_output(["gh", "api", f"repos/{REPO}/actions/{path}"])
    return reply if binary else json.loads(reply)


def install(check, core, sha, run_id, artifact_id):
    run = api(f"runs/{run_id}")
    check.require(run["repository"]["full_name"] == REPO and run["id"] == int(run_id)
                  and run["head_repository"]["full_name"] == REPO
                  and run["path"] == ".github/workflows/build.yml",
                  "Expected a factoidal-builds build.yml run")
    jobs = api(f"runs/{run_id}/jobs?per_page=100")
    gated = {job["name"]: job["id"] for job in jobs["jobs"] if job["conclusion"] == "success"}
    check.require(JOBS <= gated.keys(), "The producer must pass both Lean Wasm and web gates")
    artifact = api(f"artifacts/{artifact_id}")
    check.require(artifact["name"] == "lean-wasm" and artifact["id"] == int(artifact_id)
                  and artifact["workflow_run"]["id"] == int(run_id)
                  and artifact["workflow_run"]["head_sha"] == run["head_sha"] and not artifact["expired"],
                  "Expected the exact producer's non-expired lean-wasm artefact")
    archive = api(f"artifacts/{artifact_id}/zip", binary=True)
    zip_facts = check.facts(archive)
    check.require(artifact["digest"] == f"sha256:{zip_facts['sha256']}"
                  and artifact["size_in_bytes"] == zip_facts["bytes"], "Artefact ZIP digest or size mismatch")
    with ZipFile(io.BytesIO(archive)) as zipped:
        outputs, modes, emscripten = verified_products(check, core, sha, zipped)
        paths = {name: check.safe_path(core, name) for name in outputs}
        for name, path in paths.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(outputs[name])
            path.chmod(modes[name])
    return {
        "format": "factoidal-held-web-candidate-v1", "sourceCommit": sha,
        "producer": {"repository": REPO, "runId": int(run_id), "runUrl": run["html_url"],
                     "workflowCommit": run["head_sha"], "jobs": {name: gated[name] for name in sorted(JOBS)},
                     "artifactId": int(artifact_id), "archive": zip_facts},
        "emscripten": emscripten,
        "installedFiles": {p: {**check.facts(data), "mode": modes[p]} for p, data in outputs.items()},
    }


def verified_products(check, core, sha, zipped):
    full_names = {f"l4factoidal.{extension}" for extension in ("js", "mjs", "wasm")}
    expected = {f"{directory}/{name}" for directory in ("docs/npm/lean", "npm/factoidal-lean",
                "npm/factoidal/l4-assets") for name in full_names}
    hub = "docs/web/hub/assets/l4"
    expected |= {f"{hub}/{name}" for name in full_names - {"l4factoidal.js"}}
    expected |= {f"{hub}/l4factoidal-core.{extension}" for extension in ("js", "mjs", "wasm")}
    expected |= {f"{check.PAR}/{name}" for name in ("manifest.json", "paralliverse.mjs", "paralliverse.wasm")}
    expected |= {LEGACY, "docs/npm/lean/LICENSE", "docs/npm/lean/README.md", "docs/npm/lean/package.json"}
    names = zipped.namelist()
    check.require(len(names) == len(set(names)) and set(names) == {META} | {f"stage/{p}" for p in expected},
                  "Unexpected, missing or duplicate Lean Wasm artefact entries")
    check.require(all(stat.S_IFMT(entry.external_attr >> 16) == stat.S_IFREG
                      and not entry.is_dir() for entry in zipped.infolist()),
                  "Expected regular files in the Lean Wasm artefact")
    check.require(not check.tree(core, sha, sorted(expected)), "Candidate would overwrite tracked source")
    products = {path: zipped.read(f"stage/{path}") for path in sorted(expected)}
    modes = {path: stat.S_IMODE(zipped.getinfo(f"stage/{path}").external_attr >> 16) for path in expected}
    check.require(set(modes.values()) <= {0o644, 0o755}, "Unexpected file mode in the Lean Wasm artefact")
    emscripten = json.loads(zipped.read(META))["emscripten"]
    check.require(re.fullmatch(r"\d+\.\d+\.\d+", emscripten), "Invalid Emscripten toolchain")
    emscripten_version = re.compile(r"(?<![\d.])" + re.escape(emscripten) + r"(?![\d.])")
    toolchain = (core / "formal/lean4/lean-toolchain").read_text().strip()
    receipt = json.loads(products[LEGACY])
    check.require(receipt.get("stamped") is True and receipt["gitSha"] == sha
                  and receipt["leanToolchain"] == toolchain and str(receipt["abiVersion"]) == "1"
                  and emscripten_version.search(receipt["emscripten"]) and receipt["builtAt"]
                  and not ({"release", "releaseRun"} & receipt.keys()), "Invalid full Wasm build receipt")
    for path, data in products.items():
        if path.endswith("/l4factoidal.wasm"):
            check.check_facts(data, {"sha256": receipt["wasmSha256"], "bytes": receipt["wasmBytes"]}, path)

    manifest = json.loads(products[f"{check.PAR}/manifest.json"])
    check.require(manifest["sourceCommit"] == sha and manifest["leanToolchain"] == toolchain
                  and manifest["abiVersion"] == manifest["inputLayoutVersion"] == 1
                  and emscripten_version.search(manifest["emscripten"]), "Invalid Paralliverse build receipt")
    modules = subprocess.check_output(["python3", str(core / "tools/lean-module-closure.py"),
        "--lean-dir", str(core / "formal/lean4"), "Wasm.ParalliverseHub"], text=True).splitlines()
    check.require(set(manifest["sources"]) == check.PAR_SOURCES | {f"formal/lean4/{p}" for p in modules},
                  "Invalid Paralliverse producer inventory")
    for name, entry in manifest["sources"].items():
        check.check_facts(check.git(core, "show", f"{sha}:{name}"), entry, name)
    check.require(set(manifest["files"]) == {"paralliverse.mjs", "paralliverse.wasm"},
                  "Invalid Paralliverse artefact inventory")
    for name, entry in manifest["files"].items():
        check.check_facts(products[f"{check.PAR}/{name}"], entry, name)
    patch = manifest["runtimePatch"]
    check.require(patch["scheme"] == "wasm32-string-list-v1"
                  and all(re.fullmatch(r"[0-9a-f]{64}", patch[key]) for key in ("sourceSha256", "objectSha256")),
                  "Invalid Paralliverse runtime patch witness")
    witness = "\n".join((patch["scheme"], patch["sourceSha256"], patch["objectSha256"], "")).encode()
    check.check_facts(witness, patch["witness"], "Paralliverse runtime patch witness")
    for name in check.STAMPED:
        products[name] = products[LEGACY]
        modes[name] = modes[LEGACY]
    return products, modes, emscripten


def verify_rendered(check, core, site, report):
    for name, entry in report["installedFiles"].items():
        path = check.safe_path(core, name)
        check.check_facts(path.read_bytes(), entry, name)
        check.require(stat.S_IMODE(path.stat().st_mode) == entry["mode"], f"Mode mismatch: {name}")
    rendered = {}
    for name, entry in {**report["hostSource"], **report["installedFiles"], **report["runtimeInputs"]}.items():
        dest = name.removeprefix("docs/") if name.startswith("docs/web/hub/assets/l4/") else check.rendered_path(name)
        if dest:
            rendered[dest] = check.check_facts(check.safe_path(site, dest).read_bytes(), entry, dest)
    report["renderedFiles"] = rendered


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("core", type=Path)
    args.add_argument("source_sha")
    args.add_argument("run_id")
    args.add_argument("artifact_id")
    args.add_argument("evidence", type=Path)
    args.add_argument("--site", type=Path)
    opts = args.parse_args()
    if not (re.fullmatch(r"[0-9a-f]{40}", opts.source_sha)
            and all(re.fullmatch(r"[1-9][0-9]*", value) for value in (opts.run_id, opts.artifact_id))):
        args.error("Use the full lowercase core SHA, numeric run ID and numeric artifact ID")
    core = opts.core.resolve()
    check = SimpleNamespace(**runpy.run_path(str(core / "tools/check-web-runtime-compat.py")))
    try:
        sha = check.git(core, "rev-parse", "HEAD").decode().strip()
        check.require(sha == opts.source_sha, "The core checkout must match the exact candidate")
        inputs = {p: entry for p, entry in check.tree(core, sha, check.INPUT_ROOTS).items() if check.runtime_input(p)}
        hosts = {p: entry for p, entry in check.tree(core, sha, check.HOST_ROOTS).items()
                 if opts.site is None or p not in check.STAMPED}
        runtime_facts = check.current_source(core, inputs)
        host_facts = check.current_source(core, hosts)
        untracked = check.git(core, "ls-files", "--others", "--exclude-standard", "-z", "--",
                              *check.INPUT_ROOTS, *check.HOST_ROOTS)
        check.require(not untracked, "Untracked candidate runtime or host input")
        if opts.site is None:
            report = install(check, core, sha, opts.run_id, opts.artifact_id)
            report["runtimeInputs"] = runtime_facts
            report["hostSource"] = {p: entry for p, entry in host_facts.items() if p not in check.STAMPED}
        else:
            report = json.loads(opts.evidence.read_text())
            check.require(report["sourceCommit"] == sha and report["producer"]["runId"] == int(opts.run_id)
                          and report["producer"]["artifactId"] == int(opts.artifact_id)
                          and report["hostSource"] == host_facts and report["runtimeInputs"] == runtime_facts,
                          "Candidate source or artefact identity changed before rendering")
            verify_rendered(check, core, opts.site.resolve(), report)
    except (BadZipFile, KeyError, OSError, ValueError, subprocess.CalledProcessError) as error:
        args.exit(1, f"held web candidate: {error}\n")
    opts.evidence.parent.mkdir(parents=True, exist_ok=True)
    opts.evidence.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(f"held web candidate {sha} from {report['producer']['runUrl']} artefact {opts.artifact_id}")


if __name__ == "__main__":
    main()
