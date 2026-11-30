# Compare Linux desktop typography

Run the typography job after the candidate's Linux package job. Use the
package run ID and the TAR SHA-256 from its controlled HTTPS step summary.
The typography job reuses that archive and checks both full core commit
markers. It makes no package or release.

```sh
gh workflow run foafnaut-host-tests.yml -R danbri/factoidal-builds \
  --ref wip/1233-linux-typography \
  -f core_ref=FULL_CORE_COMMIT -f engines_run_id=LINUX_PACKAGE_RUN_ID \
  -f native_typography_archive_sha256=CANDIDATE_TAR_SHA256
```

The job verifies the checksums of both archives and compares their first
presented fixture frames on the same Xvfb display and Mesa software Vulkan
driver. The baseline is the pinned
[Foafnaut 0.38.0 Linux x86-64 release](https://github.com/danbri/factoidal-builds/releases/tag/build-023a9ce1211b-foafnaut-browser-linux-x86_64).
The comparison uses a local file. The
[controlled HTTPS package replay](https://github.com/danbri/factoidal-core/blob/e146eca59c59f6cca8f1337de26d9ecb27407ff8/docs/20261129-foafnaut-combined-https-acceptance.md)
covers network loads and toolbar navigation separately.

Download `foafnaut-linux-typography-evidence` for the parity report,
screenshots and logs. A mismatch fails the job and preserves the evidence.
The [core comparison driver](https://github.com/danbri/factoidal-core/blob/e146eca59c59f6cca8f1337de26d9ecb27407ff8/docs/20261130-bubblewrap-typography-parity.md)
defines the pixel thresholds and font samples.
