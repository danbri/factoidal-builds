#!/usr/bin/env python3
"""Verify a checked native desktop archive and write release metadata without repacking."""

import argparse
import hashlib
import json
import posixpath
import re
import tarfile
from pathlib import Path, PurePosixPath


SETS = ("foafnaut-native-darwin-arm64", "foafnaut-native-linux-x86_64")


def sha256(stream):
    return hashlib.file_digest(stream, "sha256").hexdigest()


def verify(archive, release_set, commit):
    prefix = f"{release_set}/"
    files = {}
    links = {}
    small_files = {}
    names = set()
    markers = ("host-source-commit.txt", "engine-source-commit.txt")
    with tarfile.open(archive, "r:gz") as bundle:
        for member in bundle:
            path = PurePosixPath(member.name)
            name = str(path)
            if name in names or ".." in path.parts:
                raise ValueError(f"duplicate or escaping archive path: {member.name}")
            names.add(name)
            if member.isdir() and name == release_set:
                continue
            if not name.startswith(prefix):
                raise ValueError(f"archive entry outside {release_set}: {name}")
            if member.isdir():
                continue
            if member.issym():
                if PurePosixPath(member.linkname).is_absolute():
                    raise ValueError(f"absolute archive link: {name}")
                target = posixpath.normpath(posixpath.join(str(path.parent), member.linkname))
                if not target.startswith(prefix):
                    raise ValueError(f"archive link escapes the package: {name}")
                links[name] = target
                continue
            if not member.isfile():
                raise ValueError(f"unsupported archive member: {name}")
            with bundle.extractfile(member) as stream:
                relative = name.removeprefix(prefix)
                if relative in (*markers, "SHA256SUMS"):
                    if member.size > 64 * 1024:
                        raise ValueError(f"package metadata too big: {name}")
                    content = stream.read()
                    small_files[relative] = content.decode("utf-8")
                    digest = hashlib.sha256(content).hexdigest()
                else:
                    digest = sha256(stream)
            files[name] = {
                "sha256": digest,
                "size": member.size,
                "mode": f"{member.mode & 0o777:o}",
            }

    leaves = files.keys() | links.keys()
    for name in names:
        if any(str(parent) in leaves for parent in PurePosixPath(name).parents):
            raise ValueError(f"non-directory archive parent: {name}")
    for name, target in links.items():
        if target not in files:
            raise ValueError(f"archive link target is not a regular file: {name}")
    for marker in markers:
        if small_files.get(marker, "").strip() != commit:
            raise ValueError(f"{marker} does not match the release source")

    actual = dict(files)
    actual.update((name, files[target]) for name, target in links.items())
    covered = set()
    for line in small_files.get("SHA256SUMS", "").splitlines():
        match = re.fullmatch(r"([0-9a-f]{64}) [ *](.+)", line)
        if not match:
            raise ValueError("invalid SHA256SUMS line")
        digest, relative = match.groups()
        name = prefix + relative
        if name in covered or name not in actual or actual[name]["sha256"] != digest:
            raise ValueError(f"missing, duplicated or damaged package file: {relative}")
        covered.add(name)
    if covered != actual.keys() - {prefix + "SHA256SUMS"}:
        raise ValueError("package manifest does not cover the entire archive")
    extension = "dylib" if release_set.endswith("darwin-arm64") else "so"
    required = ["foafnaut", "foafnaut-native-desktop", f"libweb-render.{extension}",
                f"libnative-window.{extension}", "LICENSE", "GMP-NOTICE.txt"]
    if extension == "dylib":
        contents = "Foafnaut Native.app/Contents"
        required.extend([f"{contents}/Info.plist", f"{contents}/MacOS/launch-foafnaut"])
    for file in required:
        if prefix + file not in covered:
            raise ValueError(f"required package file is missing: {file}")

    with archive.open("rb") as stream:
        return {"sha256": sha256(stream), "size": archive.stat().st_size, "files": files}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("release_set", choices=SETS)
    parser.add_argument("commit")
    parser.add_argument("archive", type=Path)
    parser.add_argument("built_at")
    parser.add_argument("run_url")
    parser.add_argument("record", type=Path)
    args = parser.parse_args()
    if not re.fullmatch(r"[0-9a-f]{40}", args.commit):
        parser.error("expected a full source commit SHA")
    if args.archive.name != f"{args.release_set}.tar.gz":
        parser.error("archive name disagrees with release set")
    try:
        artifact = verify(args.archive, args.release_set, args.commit)
    except (OSError, tarfile.TarError, ValueError) as error:
        parser.exit(1, f"native release: {error}\n")
    info = {
        "source_repo": "danbri/factoidal-core",
        "source_commit": args.commit,
        "source_ref": "main",
        "set": args.release_set,
        "built_at": args.built_at,
        "run_url": args.run_url,
        "artifacts": {args.archive.name: artifact},
    }
    args.record.write_text(json.dumps(info, indent=1, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
