"""Verify the original outputs of the standalone Apple Silicon engine producer."""

import hashlib
import json
import re
import sys
import tarfile
from pathlib import Path

ENGINE_SET = "foafnaut-engine-darwin-arm64"
ENGINE_LIBRARY = "foafnaut/libweb-render.dylib"
ENGINE_STAMP = "foafnaut/engine-build.txt"


def require(condition, message):
    if not condition:
        sys.exit(message)


def verify(directory, source, run_url):
    archive = directory / f"{ENGINE_SET}.tar.gz"
    record = json.loads((directory / "build-info.json").read_text())
    require(
        record["set"] == ENGINE_SET
        and record["source_repo"] == "danbri/factoidal-core"
        and record["source_commit"] == source
        and record["run_url"] == run_url
        and record["toolchains"]["platform"] == "darwin-arm64",
        "The Apple Silicon engine provenance differs from the checked run and requested source",
    )
    archive_record = record["artifacts"][archive.name]
    with archive.open("rb") as stream:
        require(
            archive.stat().st_size == archive_record["size"]
            and hashlib.file_digest(stream, "sha256").hexdigest() == archive_record["sha256"],
            "The engine archive differs from its build record",
        )

    files = archive_record["files"]
    require(ENGINE_LIBRARY in files and ENGINE_STAMP in files, "Missing engine or engine build stamp")
    with tarfile.open(archive, "r:gz") as tar:
        members = tar.getmembers()
        require(
            len(members) == len(files) and {member.name for member in members} == files.keys(),
            "The engine archive has missing or unexpected members",
        )
        for member in members:
            expected = files[member.name]
            require(
                member.isfile() and member.size == expected["size"],
                f"Invalid engine archive member {member.name}",
            )
            with tar.extractfile(member) as stream:
                require(
                    hashlib.file_digest(stream, "sha256").hexdigest() == expected["sha256"],
                    f"Engine archive checksum mismatch for {member.name}",
                )
        with tar.extractfile(ENGINE_STAMP) as stream:
            facts = dict(line.split("=", 1) for line in stream.read().decode().splitlines())
    version = facts.get("version", "")
    require(
        re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version)
        and facts.get("commit") == source
        and facts.get("release") == "true"
        and facts.get("dirty") == "false",
        "The engine build stamp must identify the requested clean, tagged Core release",
    )
    return version


if __name__ == "__main__":
    print(verify(Path(sys.argv[1]), sys.argv[2], sys.argv[3]))
