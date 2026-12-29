"""Offline screen for delegating one decision class. Grants nothing; the owner decides."""
import argparse
import json
import math
from collections import Counter


def text(value):
    return isinstance(value, str) and bool(value.strip())


def decide(policy, records):
    def result(decision, reason, **counts):
        return {'decision': decision, 'reason': reason, **counts}

    try:
        name, version = policy['class'], policy['principles_version']
        minimum, threshold = policy['min_samples'], policy['min_agreement']
        contrast_minimum = policy['min_contrast']
        if not (text(name) and text(version) and type(policy['reversible']) is bool
                and type(minimum) is int and minimum > 0
                and type(contrast_minimum) is int and contrast_minimum > 0
                and type(threshold) in (int, float) and math.isfinite(threshold) and 0 < threshold <= 1):
            return result('insufficient_evidence', 'invalid_policy')
    except (KeyError, TypeError):
        return result('insufficient_evidence', 'invalid_policy')
    if not policy['reversible']:
        return result('keep_human', 'irreversible_class')

    seen, current, excluded = set(), [], 0
    try:
        for record in records:
            if not all(text(record[k]) for k in ('id', 'class', 'principles_version', 'agent_choice')):
                raise ValueError('missing identity or choice')
            if record['mode'] not in ('shadow', 'delegated') or type(record['critical_error']) is not bool:
                raise ValueError('invalid mode or critical_error')
            if record['human_choice'] is not None and not text(record['human_choice']):
                raise ValueError('invalid human_choice')
            if record['id'] in seen:
                return result('insufficient_evidence', 'duplicate_id')
            seen.add(record['id'])
            if record['class'] != name:
                continue
            if record['principles_version'] != version:
                excluded += 1
                continue
            current.append(record)
    except (KeyError, TypeError, ValueError):
        return result('insufficient_evidence', 'invalid_record')

    reviewed = [r for r in current if r['human_choice'] is not None]
    agreed = [r['agent_choice'] == r['human_choice'] for r in reviewed]
    # Agreement on one repeated answer cannot show that the agent knows when to choose otherwise.
    usual = Counter(r['human_choice'] for r in reviewed).most_common(1)
    contrast = [ok for r, ok in zip(reviewed, agreed) if r['human_choice'] != usual[0][0]]
    unreviewed = [r['mode'] for r in current if r['human_choice'] is None]
    counts = dict(reviewed=len(agreed), agreed=sum(agreed), contrast=len(contrast),
                  contrast_agreed=sum(contrast), pending=unreviewed.count('shadow'),
                  unaudited=unreviewed.count('delegated'), other_version=excluded)
    if any(r['critical_error'] for r in current):
        return result('keep_human', 'critical_error', **counts)
    if counts['pending']:
        return result('insufficient_evidence', 'unreviewed_shadow_decisions', **counts)
    if len(agreed) < minimum:
        return result('insufficient_evidence', 'too_few_reviewed', **counts)
    if len(contrast) < contrast_minimum:
        return result('insufficient_evidence', 'too_few_contrasting_decisions', **counts)
    if sum(contrast) / len(contrast) < threshold:
        return result('keep_human', 'contrast_agreement_below_threshold', **counts)
    if sum(agreed) / len(agreed) < threshold:
        return result('keep_human', 'agreement_below_threshold', **counts)
    if sum(agreed[-minimum:]) / minimum < threshold:
        return result('keep_human', 'recent_agreement_below_threshold', **counts)
    return result('eligible_for_delegation', 'gates_pass', **counts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('policy', help='JSON policy for one decision class')
    parser.add_argument('log', help='JSON Lines decision log, oldest first')
    args = parser.parse_args()
    try:
        with open(args.policy, encoding='utf-8') as stream:
            policy = json.load(stream)
        with open(args.log, encoding='utf-8') as stream:
            records = [json.loads(line) for line in stream if line.strip()]
        outcome = decide(policy, records)
    except (OSError, ValueError):
        outcome = {'decision': 'insufficient_evidence', 'reason': 'unreadable_input'}
    print(json.dumps(outcome, indent=2))
    return 0 if outcome['decision'] == 'eligible_for_delegation' else 2


if __name__ == '__main__':
    raise SystemExit(main())
