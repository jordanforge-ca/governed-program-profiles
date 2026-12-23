# Copyright 2026 Jordan Forge
# SPDX-License-Identifier: Apache-2.0
"""Composition and stable reference regression tests."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import build


class Composition(unittest.TestCase):
    def test_paste_parts_are_lossless_and_bounded(self):
        header = "Instructions 🍁\n"
        record = "===== BEGIN first-document =====\n## Heading\n" + "長" * 80 + "\n===== END first-document =====\n"
        next_record = "===== BEGIN last =====\n===== END last =====\n"
        full = header + record + next_record
        parts = build.paste_parts(full, limit=48)
        self.assertEqual(parts[0], ("Instructions and scenario", header))
        self.assertEqual(parts[-1], ("last", next_record))
        self.assertEqual("".join(text for _, text in parts), full)
        self.assertTrue(all(0 < len(text) <= 48 for _, text in parts))
        self.assertTrue(parts[2][1].startswith("## Heading"))

    def test_all_groups_use_only_selected_references(self):
        exercise = build.Exercise("demo/", {}, """## What changes?

### Title

- **First:** Check.

### Water

- **Second:** Check WU-A01.

## Things to try

- **Question:** Ask.
""", [])
        self.assertEqual(len(build.situations(exercise, "What changes?")), 2)
        with self.assertRaisesRegex(SystemExit, "Unknown reference WU-A01"):
            build.compare_changes(exercise)
        exercise.body = exercise.body.replace("- **Second:", "Second:")
        with self.assertRaisesRegex(SystemExit, "Malformed"):
            build.compare_changes(exercise)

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
        self.assertEqual(versions["bc-water-use"], "0.1.0")
        drilling, planning = build.discover_exercises(demo, profiles)
        self.assertIn("four mineral claims", build.extract_scenario(drilling))
        self.assertIn("Creek crossing", dict(build.situations(drilling, "Things to try")))
        self.assertEqual([p.pid for p in planning.profiles], ["ca-impact-planning", "bc-mine-assessment", "ca-fish-habitat"])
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

    def test_overview_fails_on_stale_version_or_reference(self):
        profiles, _ = build.discover()
        prof = profiles[0]
        with tempfile.TemporaryDirectory() as temp, patch.object(build, "SITE_DIR", Path(temp)):
            path = Path(temp) / "overviews" / f"{prof.pid}.md"
            path.parent.mkdir()
            for version, reason in (("unreviewed", "outdated overview"),
                                    (prof.meta["profile_version"], "missing reference")):
                path.write_text(f"---\nprofile_version: {version}\n---\n- **Ask?** Check. ZZ-I99\n")
                with self.assertRaisesRegex(SystemExit, reason):
                    build.prepare_overview(prof)

    def test_changed_facts_have_distinct_handoffs(self):
        profiles, _ = build.discover()
        demo, = (j for j in build.discover_journeys(profiles) if j.has_demo)
        drilling, planning = build.discover_exercises(demo, profiles)
        # These check the authored local exercise, never an assistant response.
        cases = [
            (drilling, "The CEO says", "registry", "MT-F02"),
            (drilling, "The simulated registry agrees", "map", "NOW-I05"),
            (drilling, "The simulated registry names", "owner authorization", "NOW-I14"),
            (drilling, "Our camp grows", "separately", "REL-05"),
            (drilling, "We move the intake", "specialist", "FH-I03"),
            (drilling, "Our camp grows", "short-term", "WU-F01"),
            (drilling, "The crossing was", "receipt", "WU-C04"),
            (drilling, "We add a crossing", "revised plans", "WU-F03"),
            (drilling, "An engineer", "Set aside", "WU-C03"),
            (drilling, "The trail", "surface ownership", "WU-K02"),
            (drilling, "Clearing rises", "Occupant Licence", "REL-04"),
            (drilling, "Our consultant", "proof", "WU-I01"),
            (drilling, "Our consultant", "authorized person", "NOW-I02"),
            (drilling, "We receive", "fresh adequacy period", "FH-SC01"),
            (drilling, "A suspension", "reinstatement", "FH-V01"),
            (drilling, "We only want", "aside", "MT-CH02"),
            (planning, "The designer confirms", "Agency still decides", "IA-O02"),
            (planning, "The larger number", "mill entry separately", "IA-A02"),
            (planning, "A smaller design", "project notification", "EA-A04"),
            (planning, "The new mine", "engagement plan", "EA-F03"),
            (planning, "BC posts", "further review", "EA-K01"),
            (planning, "A Nation", "out of the public filing", "EA-REL03"),
            (planning, "We have a survey", "permissions", "FH-I03"),
            (planning, "The Agency posts", "unresolved", "IA-K01"),
        ]
        for exercise, prefix, action, ref in cases:
            with self.subTest(change=prefix):
                answer, = [a for q, a in build.situations(exercise, "What changes?") if q.startswith(prefix)]
                self.assertIn(action, answer)
                self.assertIn(ref, answer)
