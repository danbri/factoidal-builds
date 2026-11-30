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
   main with `core_sha`, `linux_run_id`, and `macos_run_id`.

The promotion requires successful Linux archive, X11 display, HTTPS and
browser controls checks. The isolated HTTPS replay checks the stylesheet and
image pixels, a link click and the toolbar Back button on the archived
package. The Apple Silicon job verifies the engine, app
signature, package manifest and headless render and audio checks. A separate
desktop session is needed to verify interactive macOS browsing.

For a versioned source cut, dispatch the engine producers with the Core
`v<version>` tag. The renderer checkout verifies that the marker points to
the resolved commit and agrees with the version in the source tree. The
standalone engine producers preserve existing releases when a rebuild is
requested, including the archives pinned by Textnaut.

Release tags are `build-<core SHA prefix>-foafnaut-native-darwin-arm64` and
`build-<core SHA prefix>-foafnaut-native-linux-x86_64`. Each release carries
its original CI archive and a `build-info.json` containing the source SHA,
package run URL and the archive SHA-256. The launcher can find these sets
through `foafnaut --native --update`.
