import unittest

from creatorflow.planner import build_plan


class PlannerTests(unittest.TestCase):
    def test_plan_contains_topic_and_sections(self):
        result = build_plan("How solar panels work", "beginners", "science", 7)
        self.assertIn("# Video Content Plan: How solar panels work", result)
        self.assertIn("Research and fact-checking", result)
        self.assertIn("Production checklist", result)

    def test_rejects_blank_topic(self):
        with self.assertRaises(ValueError):
            build_plan(" ", "beginners", "science")

    def test_rejects_invalid_length(self):
        with self.assertRaises(ValueError):
            build_plan("A topic", "beginners", "science", 0)


if __name__ == "__main__":
    unittest.main()
