"""Keep plugin distribution and review coverage aligned with the portable catalog."""
import json
import tempfile
import unittest
from pathlib import Path

from scripts.install import ROOT, install


def read_json(path):
    return json.loads((ROOT / path).read_text(encoding='utf-8'))


def inventory(folder):
    return {p.relative_to(folder) for p in folder.rglob('*')
            if p.is_file() and '__pycache__' not in p.parts and p.suffix != '.pyc'}


class CollectionTests(unittest.TestCase):
    def setUp(self):
        self.names = [entry['name'] for entry in read_json('catalog.json')['skills']]

    def test_plugin_matches_full_standalone_install(self):
        plugin = ROOT / 'plugins/software-factory/skills'
        with tempfile.TemporaryDirectory() as work:
            install(self.names, work)
            files = inventory(Path(work))
            self.assertEqual(files, inventory(plugin))
            for path in sorted(files):
                with self.subTest(path=path):
                    self.assertEqual((Path(work) / path).read_bytes(), (plugin / path).read_bytes())

    def test_scenarios_cover_catalog(self):
        scenarios = read_json('evals/scenarios.json')['scenarios']
        self.assertEqual(set(self.names), {case['primary_skill'] for case in scenarios})

    def test_public_count_matches_catalog(self):
        count = len(self.names)
        manifest = read_json('plugins/software-factory/plugin.json')
        self.assertTrue(manifest['description'].startswith(f'{count} '))
        self.assertIn(f'{count} focused skills', (ROOT / 'README.md').read_text(encoding='utf-8'))
