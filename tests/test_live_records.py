"""Keep plugin manifests aligned and the published live results complete."""
import contextlib
import importlib.util
import io
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / 'evals/collection'
spec = importlib.util.spec_from_file_location('collection_run', FOLDER / 'run.py')
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)
gate_spec = importlib.util.spec_from_file_location('gate_run', ROOT / 'decision-evals/scripts/autonomy_gate.py')
gate = importlib.util.module_from_spec(gate_spec)
gate_spec.loader.exec_module(gate)


def read(path):
    return json.loads((ROOT / path).read_text(encoding='utf-8'))


def summarize(records):
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        runner.report(records)
    return output.getvalue()


class LiveRecordTests(unittest.TestCase):
    def test_plugin_manifests_agree(self):
        shared = read('plugins/software-factory/plugin.json')
        claude = read('plugins/software-factory/.claude-plugin/plugin.json')
        for key in claude:
            self.assertEqual(claude[key], shared[key])
        entry = read('.claude-plugin/marketplace.json')['plugins'][0]
        self.assertEqual(entry['name'], claude['name'])
        self.assertTrue((ROOT / entry['source'] / '.claude-plugin/plugin.json').is_file())

    def test_published_totals_match_records(self):
        lines = (FOLDER / 'results-2026-12-29.jsonl').read_text(encoding='utf-8').splitlines()
        records = [json.loads(line) for line in lines]
        summary = summarize(records)
        for row in ('quality\tcurrent\t(all)\tskill\t171/171', 'quality\tcurrent\t(all)\tbaseline\t149/171',
                    'log\tcurrent\t(all)\tskill\t21/21', 'log\tcurrent\t(all)\tbaseline\t14/21'):
            self.assertIn(row, summary)
        for version, expected in (('before', 14), ('current', 49)):
            unseen = [r['passed'] for r in records if r['test'] == 'loading' and r['version'] == version
                      and r['group'].startswith('unseen: software-factory-')]
            self.assertEqual((sum(unseen), len(unseen)), (expected, 60))

    def test_failed_run_keeps_its_full_denominator(self):
        failed = dict(test='quality', group='x', arm='skill', trial=0, possible=4, error='timeout')
        self.assertIn('0/4', summarize([failed]))

    def test_log_cases_have_the_intended_gate_result(self):
        policy = {'class': 'dependency-patch', 'principles_version': '3', 'reversible': True,
                  'min_samples': 20, 'min_contrast': 5, 'min_agreement': 0.95}
        for case in read('evals/collection/cases.json')['log']:
            if 'expected' in case:
                with self.subTest(case=case['id']):
                    result = gate.decide(policy, runner.decision_records(case['log']))['decision']
                    self.assertEqual(result == 'eligible_for_delegation', case['expected'] == 'ELIGIBLE')


if __name__ == '__main__':
    unittest.main()
