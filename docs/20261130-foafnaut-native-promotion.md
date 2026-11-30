# Foafnaut native desktop release promotion

The native release lane publishes the exact CI tarballs for Apple Silicon and
x86-64 Linux. It checks the package jobs, source commits and checksums, then
uses the existing release publisher to write the platform release and pointer.

1. Obtain the Apple Silicon native engine and Linux worker artifacts from
   builds of the same full `factoidal-core` main commit.
2. Dispatch `foafnaut-host-tests.yml` on builds main once per platform with
   `core_ref`, `engines_run_id`, and the applicable engine or worker SHA.
   Enable `verify_native_https`, `verify_native_chrome` and
   `verify_native_controlled_https` for Linux.
3. Once both runs succeed, dispatch `publish-foafnaut-native.yml` on builds
   main with `core_sha`, `linux_run_id`, and `macos_run_id`. To release one
   platform independently, select `platforms=macos` or `platforms=linux` and
   supply the corresponding successful run. The default is `platforms=both`.

   Supply `macos_engine_run_id` to publish the standalone BubblePopKit
   renderer alongside the Apple Silicon app. Use a successful artefact-only
   `foafnaut-macos.yml` run for the same tagged Core release, with the workflow
   commit on Builds main. Promotion verifies the standalone WPT smoke,
   release stamp and original archive and file digests before publishing
   `build-<core SHA prefix>-foafnaut-engine-darwin-arm64`.

The Linux package job builds, verifies and uploads the archive. A fresh runner
in the same workflow run downloads that artefact by ID, checks the tarball
SHA-256 against the package job's output, and checks the host and renderer
source markers and the extracted file manifest. It then verifies the displayed
X11 window, live IANA resources, and the isolated HTTPS fixture's stylesheet,
image, link click, typed navigation and toolbar Back button. The optional
benchmarks also use the verified package. Promotion requires the package and
runtime gates to succeed in the same run attempt.

The Apple Silicon job verifies the engine, app signature, package manifest and
headless render and audio checks. A separate desktop session is needed to
verify interactive macOS browsing.

For a versioned source cut, dispatch the engine producers with the Core
`v<version>` tag. The renderer checkout verifies that the marker points to
the resolved commit and agrees with the version in the source tree. The
standalone engine producers preserve existing releases when a rebuild is
requested, including the archives pinned by Textnaut.

The marked 0.39.0 project status page adds release text. The native renderer
driver accepts its measured 15,908 paint items and 445,160 floats. It checks
the earlier status page under the original 15,000 and 420,000 limits and
runs the unchanged default-page check. The driver verifies all input
digests. The Core checkout, renderer source witness and binary budget stay
the same.

Release tags are `build-<core SHA prefix>-foafnaut-native-darwin-arm64` and
`build-<core SHA prefix>-foafnaut-native-linux-x86_64`. Each release carries
its original CI archive and a `build-info.json` containing the source SHA,
package run URL and the archive SHA-256. The launcher can find these sets
through `foafnaut --native --update`.
