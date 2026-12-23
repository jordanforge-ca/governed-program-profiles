# Copyright 2026 Jordan Forge
# SPDX-License-Identifier: Apache-2.0
"""Composition and stable reference regression tests."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import build


class Composition(unittest.TestCase):
    def test_stable_heading(self):
        html, toc, _ = build.render_markdown("## EX-FC01. Details")
        body, ids = build.add_anchors(html, toc)
        self.assertEqual(ids, ["EX-FC01"])
        self.assertEqual(toc[0][0], ids[0])
        self.assertIn('href="#EX-FC01"', body)

    def test_drilling_baseline(self):
        profiles, _ = build.discover()
        demo, = (j for j in build.discover_journeys(profiles) if j.has_demo)
        versions = {p.pid: p.meta["profile_version"] for p in demo.profiles}
        self.assertEqual(versions["bc-mineral-titles"], "0.1.1")
        self.assertEqual(versions["bc-mineral-exploration-permitting"], "0.2.1")
        self.assertEqual(versions["ca-fish-habitat"], "0.1.0")
        drilling, planning = build.discover_exercises(demo, profiles)
        self.assertIn("four mineral claims", build.extract_scenario(drilling))
        self.assertIn("Creek crossing", dict(build.situations(drilling, "Things to try")))
        self.assertEqual([p.pid for p in planning.profiles], ["ca-impact-planning", "ca-fish-habitat"])
        for exercise in (drilling, planning):
            short, full = build.build_prompts(exercise, build.Site(Path("."), "https://example.org"))
            for prompt in (short, full):
                self.assertIn(exercise.meta["objective"], prompt)
                for _, answer in build.situations(exercise, "What changes?"):
                    self.assertNotIn(answer, prompt)

    def test_independent_discovery_and_explicit_selection(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(build, "ROOT", Path(temp)):
            root = Path(temp)
            for name in ("alpha", "beta"):
                folder = root / "profiles" / name
                folder.mkdir(parents=True)
                (folder / "profile.md").write_text(f"---\nprofile_id: {name}\n---\n# {name}\n")
                (folder / "sources.md").write_text(f"# Sources for {name}")
                (folder / "evaluation-questions.md").write_text("SECRET ANSWER")
            profiles, _ = build.discover()
            self.assertEqual([p.pid for p in profiles], ["alpha", "beta"])
            path = root / "journeys/test.md"
            path.parent.mkdir()

            def select(ids):
                path.write_text(f"""---
journey_id: test
title: Test
outcome: Example
goal: Learn
status: prototype
order: 1
profile_ids: {ids}
---
""")
                return build.discover_journeys(profiles)[0].profiles

            for ids in ("alpha, alpha", "missing"):
                with self.assertRaises(SystemExit):
                    select(ids)
            for selected, excluded in (("beta", "alpha"), ("alpha", "beta")):
                exercise = build.Exercise("demo/", {"objective": "Test"},
                                          "## Demonstration scenario\n\n> Test", select(selected))
                prompts = build.build_prompts(exercise, build.Site(root, "https://example.org"))
                for prompt in prompts:
                    self.assertIn(f"profiles/{selected}/", prompt)
                    self.assertNotIn(excluded, prompt)
                    self.assertNotIn("SECRET ANSWER", prompt)
