# Comparing a native engine candidate with Foafnaut 0.38.1

The manual Release tests workflow accepts
`paired:<full core SHA>:<Linux build run>:<Apple Silicon build run>` as
its `release` input. Prepare both candidate artefacts first. The Linux run
needs the `foafnaut-linux-native-worker` artefact from `build.yml`; the
Apple Silicon run needs `foafnaut-engine-darwin-arm64` from
`foafnaut-macos.yml`. Their producing jobs must have passed. The comparison
uses read-only repository permissions and keeps its results in workflow
artefacts.

The workflow downloads both 0.38.1 input bundles independently and
checks their three SHA-256 digests against the paired run record. It
checks the web support archive against its pinned digest, then uses the
same platform-specific shard drivers, 0.38.1 core checkout, test and
Chrome snapshots, shard counts, Deno, Python and PyYAML versions. Each
shard checks that the candidate engine reports the full candidate commit
and includes a provenance receipt with the runner image, engine linkage
and library digest. The score jobs apply the existing full-run validity
gates before reporting a comparison. GitHub-hosted runner images can
change between runs and their recorded versions show any drift.

The baseline published raw results used the same scorer and were
re-scored at the pinned checkout. The headline includes 95,210 test
names and 2,275,702 Chrome subtests. The baseline passes were 2,112,286
on Linux and 2,112,303 on Apple Silicon. The Deno harness exercises the
native engine. The Rust desktop host and its TLS path have separate
acceptance checks.

[Core benchmark record](https://github.com/danbri/factoidal-core/blob/e146eca59c59f6cca8f1337de26d9ecb27407ff8/docs/20261130-foafnaut-paired-wpt.md)
