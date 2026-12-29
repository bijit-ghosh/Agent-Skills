"""Keep plugin distribution and review coverage aligned with the portable catalog."""
import json
import re
import subprocess
import sys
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

    def test_full_install_cli_and_conflicts(self):
        with tempfile.TemporaryDirectory() as work:
            dest = Path(work) / 'agent skills'
            cmd = [sys.executable, str(ROOT / 'scripts/install.py'), '--dest', str(dest)]
            for args in ([], ['--all', self.names[0]]):
                result = subprocess.run(cmd + args, capture_output=True)
                self.assertEqual(result.returncode, 2)
                self.assertFalse(dest.exists())
            subprocess.run(cmd + ['--all'], check=True, capture_output=True)
            self.assertEqual(set(self.names), {p.name for p in dest.iterdir()})
            local = dest / self.names[-1] / 'SKILL.md'
            local.write_text('local edit', encoding='utf-8')
            self.assertEqual(subprocess.run(cmd + ['--all'], capture_output=True).returncode, 1)
            self.assertEqual(local.read_text(encoding='utf-8'), 'local edit')

    def test_guide_covers_skills_and_shares_lifecycle(self):
        guide = (ROOT / 'README.md').read_text(encoding='utf-8')
        architecture = (ROOT / 'docs/ARCHITECTURE.md').read_text(encoding='utf-8')
        for name in self.names:
            self.assertIn(f']({name}/SKILL.md)', guide)
        diagram = r'```mermaid\n(.*?)```'
        self.assertEqual(re.search(diagram, guide, re.S)[1],
                         re.search(diagram, architecture, re.S)[1])
        assets = re.findall(r'(?:srcset="|src="|\()(docs/[^")]+\.(?:png|mp4))', guide)
        self.assertIn('docs/software-factory-20-skills-mobile.png', assets)
        self.assertIn('docs/software-factory-20-skills.png', assets)
        self.assertIn('docs/software-factory-20-skills.mp4', assets)
        for asset in set(assets):
            self.assertTrue((ROOT / asset).is_file(), asset)
