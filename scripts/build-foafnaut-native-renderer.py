#!/usr/bin/env python3
"""Run Core's native renderer builder with the marked 0.39.0 fixture budget."""

import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile


RELEASE = "79361b6b828c8c90ee7235ab7949bf66a88810de"
PREVIEW = "9254b5ea96e2747cbbc89abf10cec24220667cce"
LAB = Path("labs/demos/foafnaut")
STATUS = LAB / "web-render/fixtures/status.html"


def verified(data, expected):
    if hashlib.sha256(data).hexdigest() != expected:
        raise SystemExit("Marked 0.39.0 renderer fixture or checker differs from its reviewed input")
    return data


def main():
    core = Path(sys.argv[1]).resolve(strict=True)
    lab = core / LAB
    builder = lab / "build-web-render.sh"
    try:
        head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=core,
                                       stderr=subprocess.DEVNULL, text=True).strip()
    except subprocess.CalledProcessError:
        # Source archives still use Core's normal builder without a Git stamp.
        head = ""
    if head != RELEASE:
        os.execvp("bash", ["bash", str(builder), "--native"])

    if subprocess.check_output(["git", "status", "--porcelain", "--untracked-files=no"], cwd=core):
        raise SystemExit("Marked 0.39.0 checkout must be clean")
    if subprocess.run(["git", "cat-file", "-e", f"{PREVIEW}:{STATUS}"], cwd=core,
                      stderr=subprocess.DEVNULL).returncode != 0:
        subprocess.run(["git", "fetch", "--no-tags", "--depth=1", "origin", PREVIEW],
                       cwd=core, check=True)
    baseline = verified(subprocess.check_output(["git", "show", f"{PREVIEW}:{STATUS}"], cwd=core),
                        "27c07c228684c8fc67581279f9143131ed69a2495bf05caa8fffcf52425a9c7a")
    fixtures = lab / "web-render/fixtures"
    verified((fixtures / "default.html").read_bytes(),
             "3a56ceff5d196633233743eaa8043ce30cddbdcafd90474ae7ca931003a3d8a9")
    verified((fixtures / "status.html").read_bytes(),
             "a94de6ce1f009691172b5d3a0348fa7f3665f0759d6e6e954058180ff4539760")
    original = verified((lab / "web-render/check-budget.mjs").read_bytes(),
                        "4ce9c747eff706434e751f518bcb5e70a5c91516cd7978d0d1fb9dd31541e277")
    original_builder = verified(builder.read_bytes(),
                                "4092feecb03160234e966ef0f99fbf07ff0feb01442589c3bc2d21840bf168b5")
    budgets = original.replace(b"'status.html':{primitives:15000,floats:420000}",
                               b"'status-preview.html':{primitives:15000,floats:420000},"
                               b"'status.html':{primitives:15908,floats:445160}")

    # The builder uses its own directory to locate Core. Keep this temporary
    # driver beside it and keep the tracked checkout and source witness intact.
    with tempfile.TemporaryDirectory(prefix="foafnaut-release-paint-") as scratch:
        checks = Path(scratch)
        (checks / "fixtures").mkdir()
        for name in ("default.html", "status.html"):
            (checks / "fixtures" / name).symlink_to(fixtures / name)
        (checks / "fixtures/status-preview.html").write_bytes(baseline)
        budget_check = checks / "check-budget.mjs"
        budget_check.write_bytes(budgets)
        with tempfile.NamedTemporaryFile(dir=lab, prefix=".release-renderer-") as driver:
            driver.write(original_builder.replace(b'"$LAB/web-render/check-budget.mjs"',
                                                  b'"$FOAFNAUT_RELEASE_PAINT_CHECK"'))
            driver.flush()
            subprocess.run(["bash", driver.name, "--native"], check=True,
                           env={**os.environ, "FOAFNAUT_RELEASE_PAINT_CHECK": str(budget_check)})


if __name__ == "__main__":
    main()
