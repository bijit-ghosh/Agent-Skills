"""Keep the published project-skill results complete and reproducible from saved records."""
import importlib.util
import json
import unittest
from collections import Counter
from pathlib import Path

FOLDER = Path(__file__).resolve().parents[1] / 'evals/project-skills'
spec = importlib.util.spec_from_file_location('project_skill_run', FOLDER / 'run.py')
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)


class ProjectSkillResultTests(unittest.TestCase):
    def setUp(self):
        self.cases = {c['id']: c for c in json.loads((FOLDER / 'cases.json').read_text(encoding='utf-8'))}
        lines = (FOLDER / 'results-2026-12-29.jsonl').read_text(encoding='utf-8').splitlines()
        self.records = [json.loads(line) for line in lines]

    def test_no_trial_is_missing_from_either_arm(self):
        counts = Counter((r['case'], r['model'], r['arm']) for r in self.records)
        for (case, model, arm), count in counts.items():
            with self.subTest(case=case, model=model, arm=arm):
                self.assertEqual(count, 2 if arm == 'auto' else 4)
                if arm != 'auto':
                    self.assertEqual(counts[case, model, 'baseline'], counts[case, model, 'skill'])
        self.assertEqual({r['case'] for r in self.records}, set(self.cases))

    def test_published_table_matches_records(self):
        readme = (FOLDER / 'README.md').read_text(encoding='utf-8')
        for skill in ('design-principles', 'project-goals', 'empirical-research', 'decision-evals'):
            cells = []
            for arm in ('skill', 'baseline'):
                scored = [runner.points(self.cases[r['case']], r) for r in self.records
                          if r['arm'] == arm and r['suite'] == 'rubric' and self.cases[r['case']]['skill'] == skill]
                cells.append(f'{sum(e for e, _ in scored)}/{sum(p for _, p in scored)}')
            self.assertIn(f'| {skill} | {cells[0]} | {cells[1]} |', readme)

    def test_failed_runs_score_zero_but_still_count(self):
        for case in self.cases.values():
            with self.subTest(case=case['id']):
                earned, possible = runner.points(case, {'error': 'timeout'})
                self.assertEqual(earned, 0)
                self.assertGreater(possible, 0)


if __name__ == '__main__':
    unittest.main()
