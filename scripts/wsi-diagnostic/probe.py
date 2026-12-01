"""Capture one first-presentation attempt against an already verified package."""

import os
from pathlib import Path
import subprocess
import sys
import time


def capture_stall(process: subprocess.Popen, report: Path) -> None:
    with report.open("wb") as output:
        try:
            subprocess.run(
                [
                    "sudo",
                    "-n",
                    "gdb",
                    "--batch",
                    "-nx",
                    "-iex",
                    "set auto-load off",
                    "-ex",
                    "set debuginfod enabled off",
                    "-ex",
                    "thread apply all bt 24",
                    "--pid",
                    str(process.pid),
                ],
                stdout=output,
                stderr=subprocess.STDOUT,
                timeout=20,
                check=False,
            )
        except subprocess.TimeoutExpired:
            output.write(b"Backtrace exceeded the diagnostic deadline.\n")


def main() -> None:
    host, package, results = map(Path, sys.argv[1:])
    results.mkdir()
    runtime = results / "runtime"
    runtime.mkdir(mode=0o700)
    log = results / "host.log"
    args = [host, package / "libweb-render.so", "--window", package / "libnative-window.so"]
    env = dict(os.environ, XDG_RUNTIME_DIR=str(runtime.resolve()))
    start = time.monotonic()
    with log.open("wb") as output, subprocess.Popen(
        args, env=env, stdout=output, stderr=subprocess.STDOUT
    ) as process:
        try:
            while True:
                elapsed = time.monotonic() - start
                trace = log.read_text(errors="replace")
                if "native GPU: frame presented" in trace:
                    outcome = "present returned"
                    break
                if process.poll() is not None:
                    outcome = f"host exited early with status {process.returncode}"
                    break
                if elapsed >= 25:
                    if "native GPU: presenting frame" in trace:
                        outcome = "present still blocked"
                    else:
                        outcome = "host has not reached present"
                    capture_stall(process, results / "backtrace.txt")
                    break
                time.sleep(0.1)
        finally:
            if process.poll() is None:
                process.terminate()
                try:
                    process.wait(timeout=3)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait()
    print(f"- {results.name}: {outcome} at {elapsed:.2f}s")


if __name__ == "__main__":
    main()
