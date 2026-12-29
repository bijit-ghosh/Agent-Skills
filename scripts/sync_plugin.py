"""Refresh the bundled plugin from tracked skill files. Review obsolete files manually."""
import json
import shutil
import subprocess
from pathlib import Path

from validate import ROOT, validate


def main():
    errors = validate()
    if errors:
        raise SystemExit('\n'.join(errors))
    catalog = json.loads((ROOT / 'catalog.json').read_text(encoding='utf-8'))
    names = [entry['name'] for entry in catalog['skills']]
    files = subprocess.check_output(['git', 'ls-files', '-z', '--', *names], cwd=ROOT)
    for relative in files.decode('utf-8').split('\0'):
        if not relative:
            continue
        source = ROOT / relative
        target = ROOT / 'plugins/software-factory/skills' / relative
        for path in (source, target):
            if any(p.is_symlink() for p in (path, *path.parents) if p.is_relative_to(ROOT)):
                raise SystemExit(f'Refusing symbolic link in {path}')
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
    print(f'Bundled {len(names)} skills. Run the test suite to check for stale files.')


if __name__ == '__main__':
    main()
