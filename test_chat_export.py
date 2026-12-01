import unittest

from chat_export import Turn, export_summary, garden_demo


class ExportSummaryTests(unittest.TestCase):
    def test_demo_keeps_alternative_turn_in_history_only(self):
        report = garden_demo()

        self.assertEqual(
            [turn["key"] for turn in report["active_branch"]],
            ["request", "outdoors", "sign"],
        )
        self.assertEqual(
            [turn["key"] for turn in report["history"]],
            ["request", "outdoors", "indoors", "sign"],
        )
        self.assertEqual(report["skipped"], ["blank-record"])

    def test_selected_alternative_changes_only_active_branch(self):
        turns = [
            Turn("root", None, "planner", "Where should we meet?"),
            Turn("east", "root", "guest", "The east entrance."),
            Turn("west", "root", "guest", "The west entrance."),
        ]
        east = export_summary(turns, "east")
        west = export_summary(turns, "west")

        self.assertEqual(east["history"], west["history"])
        self.assertEqual(east["active_branch"][-1]["key"], "east")
        self.assertEqual(west["active_branch"][-1]["key"], "west")

    def test_unreadable_tip_preserves_its_readable_ancestor(self):
        turns = [
            Turn("agenda", None, "host", "Bring one idea."),
            Turn("incomplete", "agenda", "guest", None),
        ]

        report = export_summary(turns, "incomplete")

        self.assertEqual(report["active_branch"], report["history"])
        self.assertEqual(
            report["history"],
            [{"key": "agenda", "speaker": "host", "text": "Bring one idea."}],
        )
        self.assertEqual(report["skipped"], ["incomplete"])

    def test_missing_ancestor_prevents_partial_branch(self):
        turns = [Turn("reply", "absent", "guest", "I'll be there.")]

        with self.assertRaisesRegex(ValueError, "unknown turn"):
            export_summary(turns, "reply")

    def test_duplicate_key_prevents_ambiguous_export(self):
        turns = [
            Turn("same", None, "guest", "First"),
            Turn("same", None, "guest", "Second"),
        ]

        with self.assertRaisesRegex(ValueError, "Duplicate turn key"):
            export_summary(turns, "same")

    def test_repeated_ancestor_prevents_partial_branch(self):
        turns = [
            Turn("next", "earlier", "host", "What happens next?"),
            Turn("earlier", "next", "guest", "The first step comes earlier."),
        ]

        with self.assertRaisesRegex(ValueError, "revisits turn"):
            export_summary(turns, "next")


if __name__ == "__main__":
    unittest.main()
