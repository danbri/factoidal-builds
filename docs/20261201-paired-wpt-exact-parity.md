# Exact BubbleWrap parity WPT preview

This paired run uses the 0.38.1 input manifests, browser snapshot, harness and scorer from the [previous comparison](https://github.com/danbri/factoidal-builds/actions/runs/46522163767). It keeps 12 Linux shards, four Apple Silicon shards and separate score jobs. The comparison produces workflow artefacts with score recording disabled.

The [Linux preview](https://github.com/danbri/factoidal-builds/actions/runs/46560916621) supplies the worker from an alternate read-only workflow. Its exception checks the candidate Core SHA, Linux preview run ID, Builds revision, initial attempt, exact successful worker job and paired Mac run. Preparation still verifies the worker source marker and library SHA-256. The [Apple Silicon producer](https://github.com/danbri/factoidal-builds/actions/runs/46560917299) uses the existing engine archive, source manifest and checksum checks.

Wait for the two producer jobs to pass and for both engine artefacts to be available. The preview operator can then queue one run.

```sh
gh workflow run release-tests.yml --repo danbri/factoidal-builds \
  --ref wip/1233-paired-wpt-exact-parity \
  -f 'release=paired:c61bec1d324e2f5a08ce5996bfbdbda488c1ae46:46560916621:46560917299' \
  -f suites=wpt -f record=false
```

The preparation fixture exercised the two artefact shapes and verified the matrix and no-record plans. It also rejected changes to the pinned run, workflow, source commit, repository, Builds revision, attempt and producer job, and caught mismatched worker markers and library digests. The actual preparation and full comparison remain pending.
