"""The automatic native macOS package chain (scripts/native-macos-follow.py) and the package's
age in latest/darwin-status.json (scripts/darwin-status.py native_package)."""
import importlib.util
import json
import pathlib
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / file)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


f = load("native_macos_follow", "native-macos-follow.py")
ds = load("darwin_status_native", "darwin-status.py")

NOW = f.ts("2026-12-09T12:00:00Z")
A, B = "a" * 40, "b" * 40
CAND = {"tag": "build-bbbbbbbbbbbb-foafnaut-engine-darwin-arm64", "sha": B, "run_id": "7", "published_at": "x"}
NATIVE = {"source_commit": A, "published_at": "2026-12-01T10:29:31Z"}
ENGINE_FILE = ["labs/demos/foafnaut/native-desktop/src/main.rs"]


def release(sha, published, run="123", tag=None):
    return {"tag_name": tag or f"build-{sha[:12]}-foafnaut-engine-darwin-arm64", "published_at": published,
            "body": f"Built from https://github.com/danbri/factoidal-core/commit/{sha} (main) by "
                    f"https://github.com/danbri/factoidal-builds/actions/runs/{run}. The macOS arm64 engine."}


class EngineReleases(unittest.TestCase):
    def test_newest_first_with_commit_and_run(self):
        rels = [release(A, "2026-12-08T10:00:00Z", "1"), release(B, "2026-12-09T01:00:00Z", "2"),
                release(A, "2026-12-09T02:00:00Z", tag="build-aaaaaaaaaaaa-foafnaut-native-darwin-arm64")]
        got = f.engine_releases(rels)
        self.assertEqual([(r["sha"], r["run_id"]) for r in got], [(B, "2"), (A, "1")])

    def test_notes_must_name_the_tagged_commit(self):
        bad = release(B, "2026-12-09T01:00:00Z")
        bad["tag_name"] = "build-aaaaaaaaaaaa-foafnaut-engine-darwin-arm64"
        self.assertEqual(f.engine_releases([bad]), [])

    def test_engine_and_host_paths(self):
        files = ["docs/x.md", "formal/lean4/A.lean", "labs/demos/foafnaut/native-desktop/src/main.rs", "npm/x.js"]
        self.assertEqual(f.touches_engine(files), files[1:3])


class Decide(unittest.TestCase):
    def d(self, cand=CAND, native=NATIVE, status="ahead", changed=ENGINE_FILE, last=None, force=False):
        return f.decide(cand, native, status, changed, last, NOW, 6, force)[0]

    def test_go_when_newer_and_changed(self):
        self.assertEqual(self.d(), "go")

    def test_first_package(self):
        self.assertEqual(self.d(native={}, status="", changed=[]), "go")

    def test_no_candidate_or_already_published(self):
        self.assertEqual(self.d(cand=None), "none")
        self.assertEqual(self.d(native={"source_commit": B}), "none")

    def test_candidate_not_newer(self):
        self.assertEqual(self.d(status="behind"), "none")
        self.assertEqual(self.d(status="diverged"), "none")

    def test_nothing_changed(self):
        self.assertEqual(self.d(changed=[]), "none")

    def test_at_most_one_chain_per_interval(self):
        self.assertEqual(self.d(last=NOW - 2 * 3600), "none")
        self.assertEqual(self.d(last=NOW - 2 * 3600, force=True), "go")
        self.assertEqual(self.d(last=NOW - 7 * 3600), "go")


class StatusAge(unittest.TestCase):
    def test_native_package_age(self):
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d) / "n.json"
            p.write_text(json.dumps({"tag": "build-aaaaaaaaaaaa-foafnaut-native-darwin-arm64",
                                     "source_commit": A, "published_at": "2026-12-01T10:29:31Z"}))
            got = ds.native_package(NOW, str(p))
            self.assertEqual(got["sha"], A)
            self.assertEqual(got["age_h"], 193.5)
            self.assertIsNone(ds.native_package(NOW, str(pathlib.Path(d) / "missing.json")))

    def test_summary_names_the_age(self):
        st = {"mac_release": {"tag": "t"}, "behind": False, "lag_min": 0, "main": {"sha": B},
              "native_package": {"sha": A, "age_h": 193.5}}
        line = ds.summary_line(st, {"action": "none", "reason": "r"})
        self.assertIn("native package aaaaaaaaaaaa is 193.5 h old", line)


if __name__ == "__main__":
    unittest.main()
