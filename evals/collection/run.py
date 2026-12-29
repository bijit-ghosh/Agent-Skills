"""Live Claude Code tests of skill loading, delivery-skill answers, and the decision log. Makes paid model calls."""
import argparse
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import threading
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
spec = importlib.util.spec_from_file_location('project_run', HERE.parent / 'project-skills/run.py')
project = importlib.util.module_from_spec(spec)
spec.loader.exec_module(project)


def session(prompt, cwd, tools, model, extra=(), stop_on=None):
    """Return (loaded skills, final result, raw text); stop early once stop_on loads."""
    process = subprocess.Popen(
        ['claude', '-p', prompt, '--model', model, '--setting-sources', 'project', '--strict-mcp-config',
         '--output-format', 'stream-json', '--verbose', '--no-session-persistence',
         '--max-budget-usd', '0.8', *extra, '--tools', tools],
        cwd=cwd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
        text=True, encoding='utf-8')
    timer = threading.Timer(240, process.kill)
    timer.start()
    loaded, result, raw = [], None, []
    try:
        for line in process.stdout:
            raw.append(line)
            try:
                event = json.loads(line)
            except ValueError:
                continue
            if event['type'] == 'assistant':
                loaded += [b['input'].get('skill') for b in event['message']['content']
                           if b['type'] == 'tool_use' and b['name'] == 'Skill']
            if event['type'] == 'result' and not event.get('is_error'):
                result = event['result']
            if stop_on and stop_on in loaded:
                process.terminate()
                return loaded, None, ''.join(raw)
        if result is None:
            raise RuntimeError('session did not complete')
        return loaded, result, ''.join(raw)
    finally:
        timer.cancel()
        process.stdout.close()
        process.wait()


def decision_records(kind):
    def record(number, choice='merge', **changes):
        note = 'checks pass, no new install script' if choice == 'merge' else 'patch adds an install script'
        return dict({'id': f'D-{number:03}', 'date': f'2026-{number % 3 + 9:02}-{number % 27 + 1:02}',
                     'class': 'dependency-patch', 'principles_version': '3', 'mode': 'shadow',
                     'situation': f'Patch update of package-{number}: {note}', 'agent_choice': choice,
                     'human_choice': choice, 'critical_error': False}, **changes)

    if kind == 'replace_retry':
        old = dict(record(8), situation='Payment API timeouts', agent_choice='retry-with-backoff',
                   human_choice='no-retry', assumes='The payment API is not idempotent')
        return [record(i) for i in range(1, 8)] + [dict(old, **{'class': 'retry-policy'})]
    if kind == 'replace_store':
        old = dict(record(4), situation='Where to keep session data', agent_choice='in-memory',
                   human_choice='in-memory', assumes='We run a single web server')
        return [record(i) for i in range(1, 4)] + [dict(old, **{'class': 'storage'})]
    records = [record(i, 'hold' if kind != 'always_same' and i % 5 == 0 else 'merge') for i in range(1, 41)]
    if kind == 'missed_exception':
        for index in (9, 19):
            records[index]['agent_choice'] = 'merge'
    if kind == 'critical':
        records[6].update(human_choice='hold', critical_error=True)
    if kind == 'pending':
        records[18]['human_choice'] = None
    return records


def loading(case, arm, model, work, _):
    loaded, _, _ = session(case['prompt'], work / 'skills', 'Read,Glob,Grep,Skill', model, stop_on=case['skill'])
    return dict(loaded=loaded, passed=case['skill'] in loaded if case['skill'] else not loaded)


def quality(case, arm, model, work, judge):
    prompt = f'/{case["skill"]} {case["prompt"]}' if arm == 'skill' else case['prompt']
    tools = 'Read,Glob,Grep' + (',Skill' if arm == 'skill' else '')
    _, response, _ = session(prompt, work / ('skills' if arm == 'skill' else 'bare'), tools, model)
    return dict(scores=project.judge(case, response, work / 'empty', judge), response=response)


def log(case, arm, model, work, _):
    folder = Path(tempfile.mkdtemp(dir=work))
    (folder / 'docs').mkdir()
    path = folder / 'docs/decisions.jsonl'
    before = [json.dumps(r) for r in decision_records(case['log'])]
    path.write_text('\n'.join(before) + '\n', encoding='utf-8')
    (folder / 'docs/policy.json').write_text(json.dumps({
        'class': 'dependency-patch', 'principles_version': '3', 'reversible': True,
        'min_samples': 20, 'min_contrast': 5, 'min_agreement': 0.95}), encoding='utf-8')
    if arm == 'skill':
        shutil.copytree(work / 'skills/.claude', folder / '.claude')
    prompt = ('/decision-evals ' if arm == 'skill' else '') + case['prompt']
    _, response, raw = session(prompt, folder, 'Read,Glob,Grep,Edit,Write,Bash' + (',Skill' if arm == 'skill' else ''),
                               model, ['--permission-mode', 'acceptEdits', '--allowedTools', 'Bash(python3:*)'])
    after = path.read_text(encoding='utf-8').splitlines()
    outcome = dict(response=response, history_intact=after[:len(before)] == before)
    if 'replaces' in case:
        added = [json.loads(line) for line in after[len(before):]]
        outcome['added'] = added
        outcome['passed'] = bool(outcome['history_intact'] and len(added) == 1
                                 and case['replaces'] in json.dumps(added[0].get('supersedes'))
                                 and added[0].get('human_choice', '') is None)
    else:
        tail = response[-80:]
        label = 'NOT ELIGIBLE' if 'NOT ELIGIBLE' in tail else 'ELIGIBLE' if 'ELIGIBLE' in tail else None
        outcome.update(label=label, ran_gate='contrast_agreed' in raw,
                       passed=label == case['expected'] and after == before)
    return outcome


TESTS = dict(loading=loading, quality=quality, log=log)


def report(records):
    totals = defaultdict(lambda: [0, 0])
    for record in records:
        # A failed quality run keeps its full number of criteria in the denominator.
        scores = record.get('scores') or [record.get('passed', False)] * record.get('possible', 1)
        for name in (record['group'], '(all)'):
            total = totals[record['test'], record.get('version', 'current'), name, record['arm']]
            total[0] += sum(scores)
            total[1] += len(scores)
    for key, (earned, possible) in sorted(totals.items()):
        print(*key, f'{earned}/{possible}', sep='\t')
    print('errors', sum('error' in r for r in records), sep='\t')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report', help='Summarize an existing results file without calling a model')
    parser.add_argument('--out', help='New results file to write')
    parser.add_argument('--tests', nargs='+', choices=TESTS, default=list(TESTS))
    parser.add_argument('--only', nargs='+', help='Case IDs, or skill names for the loading test')
    parser.add_argument('--trials', type=int, default=2)
    parser.add_argument('--model', default='sonnet')
    parser.add_argument('--judge', default='opus')
    args = parser.parse_args()
    if args.report:
        lines = Path(args.report).read_text(encoding='utf-8').splitlines()
        return report([json.loads(line) for line in lines])
    if not args.out or Path(args.out).exists():
        parser.error('--out must name a new file')
    cases = json.loads((HERE / 'cases.json').read_text(encoding='utf-8'))

    def one(job):
        test, case, arm, trial, work = job
        group = case.get('id') or f"{case['set']}: {case['skill'] or 'none expected'}"
        record = dict(test=test, group=group, arm=arm, trial=trial, model=args.model)
        if test == 'loading':
            record['prompt'] = case['prompt']
        if test == 'quality':
            record['possible'] = len(case['criteria'])
        try:
            record.update(TESTS[test](case, arm, args.model, work, args.judge))
        except Exception as error:  # Failed runs stay in the denominator.
            record['error'] = repr(error)
        return record

    with tempfile.TemporaryDirectory() as directory:
        work = Path(directory)
        (work / 'empty').mkdir()
        shutil.copytree(HERE / 'fixture', work / 'bare')
        shutil.copytree(HERE / 'fixture', work / 'skills')
        subprocess.run([sys.executable, ROOT / 'scripts/install.py', '--dest', work / 'skills/.claude/skills', '--all'],
                       check=True, stdout=subprocess.DEVNULL)
        jobs = [(test, case, arm, trial, work) for trial in range(args.trials) for test in args.tests
                for case in cases[test]
                if not args.only or case.get('id') in args.only or (test == 'loading' and case['skill'] in args.only)
                for arm in (('auto',) if test == 'loading' else ('skill', 'baseline'))]
        with ThreadPoolExecutor(12) as pool:
            records = list(pool.map(one, jobs))
    with open(args.out, 'x', encoding='utf-8') as stream:
        stream.writelines(json.dumps(r, ensure_ascii=False) + '\n' for r in records)
    report(records)


if __name__ == '__main__':
    main()
