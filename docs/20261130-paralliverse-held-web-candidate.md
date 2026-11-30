# Held web candidate browser replay

The manually selected `held-web-candidate` job runs Paralliverse and GDSL browser acceptance against an already checked, exact `lean-wasm` artefact. The job reads the producer run and artefact from `danbri/factoidal-builds`, requires the `lean-wasm` and `web-gates` jobs to pass, and verifies the Actions ZIP digest and its complete file inventory before installation. The evidence records the run, workflow commit, artefact ID, source commit, and installed and rendered hashes.

The installer checks the producer's Paralliverse manifest, Lean and Emscripten versions, source hashes, module files and runtime patch witness. The full Wasm copies must match their own generated build receipt. The legacy generated `docs/npm/lean/version.json` is copied byte for byte to the two npm mirrors whose tracked version placeholders are excluded by staging. Its build metadata carries no release fields. The installed artefact modes are preserved and an exact check runs before and after the existing browser smokes.

The published-release browser gate in core remains independent. The replay covers Paralliverse and GDSL. Full neighboring HTML and SVG scene parity is a separate check. The b995 predecessor artefact provides the initial installer verification. [Checked predecessor](https://github.com/danbri/factoidal-builds/actions/runs/46489656414/artifacts/15415520382)

After review, choose the exact producer run and `lean-wasm` artefact ID:

```sh
gh workflow run foafnaut-host-tests.yml --repo danbri/factoidal-builds \
  --ref wip/1233-paralliverse-held-web-candidate \
  -f core_ref=FULL_CORE_SHA -f engines_run_id=PRODUCER_RUN_ID \
  -f web_candidate_artifact_id=LEAN_WASM_ARTIFACT_ID
```
