import unittest
from graphlib import CycleError

from roadmap import SKILLS, roadmap


class RoadmapTests(unittest.TestCase):
    def test_prerequisites_come_first(self):
        self.assertEqual(roadmap(["Next.js"], ["HTML", "CSS"]),
                         ["JavaScript", "React", "Next.js"])

    def test_shared_prerequisite_appears_once(self):
        plan = roadmap(["Vue", "Next.js", "Vue"], ["CSS", "HTML"])
        self.assertEqual(plan.count("JavaScript"), 1)
        for child in ("Vue", "React"):
            self.assertLess(plan.index("JavaScript"), plan.index(child))
        self.assertLess(plan.index("React"), plan.index("Next.js"))

    def test_related_skill_is_optional(self):
        self.assertNotIn("React", roadmap(["Vue"], []))

    def test_demonstrated_skill_stops_traversal(self):
        self.assertEqual(roadmap(["Next.js"], ["React"]), ["Next.js"])

    def test_known_target_has_no_work(self):
        self.assertEqual(roadmap(["Vue"], ["Vue"]), [])

    def test_invalid_target(self):
        with self.assertRaisesRegex(ValueError, "NextJS"):
            roadmap(["NextJS"], [])

    def test_invalid_prerequisite(self):
        with self.assertRaisesRegex(ValueError, "JS"):
            roadmap(["React"], [], {"React": ("JS",)})

    def test_cycle_in_unrelated_branch(self):
        graph = dict(SKILLS, A=("B",), B=("A",))
        with self.assertRaises(CycleError):
            roadmap(["Vue"], [], graph)

    def test_stable_order_and_no_mutation(self):
        known = {"CSS"}
        reordered = dict(reversed(list(SKILLS.items())))
        self.assertEqual(roadmap(["Vue", "Next.js"], known),
                         roadmap(["Next.js", "Vue"], known, reordered))
        self.assertEqual(known, {"CSS"})


if __name__ == "__main__":
    unittest.main()
