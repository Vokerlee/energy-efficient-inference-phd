"""Regressions for stable scientific answers and bounded research records."""

from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check
import navigate


class ResearchNavigationTests(unittest.TestCase):
    def setUp(self):
        self.plan = navigate.read(navigate.PROGRAM / 'PLAN.md')
        self.original_read = navigate.read
        self.latest = next(navigate.history('V2', [])).splitlines()[0]
        self.number = int(self.latest.split('-')[1])

    def with_added_history(self, count):
        original = self.original_read(navigate.PROGRAM / 'history/V2.md')
        extra = ''.join(
            f'\n## V2-{self.number + offset:03d}\n\n'
            '**Limit.** Local result only.\n\n'
            '**Reopen when** the [group](../SERIES.md#service) changes.\n'
            for offset in range(1, count + 1)
        )

        def read(path):
            if path == navigate.PROGRAM / 'history/V2.md':
                return original + extra
            return self.original_read(path)

        return patch.object(navigate, 'read', side_effect=read)

    def test_local_result_does_not_replace_cumulative_handoff(self):
        before = navigate.resume()
        with self.with_added_history(1):
            self.assertEqual(before, navigate.resume())
            navigate.check_assessments(self.plan)

    def test_four_unreviewed_results_require_consolidation(self):
        with self.with_added_history(4):
            with self.assertRaisesRegex(ValueError, 'more than three unreviewed'):
                navigate.check_assessments(self.plan)

    def test_invalid_review_reference_is_rejected(self):
        def read(path):
            text = self.original_read(path)
            if path == navigate.PROGRAM / 'ASSESSMENT.md':
                return text.replace(self.latest, 'V2-999').replace(self.latest.lower(), 'v2-999')
            return text

        with patch.object(navigate, 'read', side_effect=read):
            with self.assertRaisesRegex(ValueError, 'Unknown reviewed history'):
                navigate.check_assessments(self.plan)

    def test_overall_answer_cannot_link_only_to_latest_result(self):
        plan = self.plan.replace('(ASSESSMENT.md#v2)', f'(history/V2.md#{self.latest.lower()})')
        with self.assertRaisesRegex(ValueError, 'Link cumulative V2'):
            navigate.check_assessments(plan)

    def test_large_collection_cannot_receive_another_section(self):
        old = '# Collection\n\n## Existing\n' + 'Existing argument.\n' * 801
        with self.assertRaisesRegex(SystemExit, 'focused page'):
            check.check_collection_growth(Path('SERVICE.md'), old, old + '\n## Another result\n')
        check.check_collection_growth(Path('SERVICE.md'), old, old.replace('argument.', 'argument!'))

    def test_large_unheaded_append_is_also_rejected(self):
        old = 'Existing argument.\n' * 801
        with self.assertRaisesRegex(SystemExit, 'in-place corrections'):
            check.check_collection_growth(Path('SERVICE.md'), old, old + 'New argument.\n' * 200)

    def test_resume_and_group_are_bounded(self):
        self.assertLessEqual(len(navigate.resume()), 3000)
        navigate.check_assessments(self.plan)


if __name__ == '__main__':
    unittest.main()
