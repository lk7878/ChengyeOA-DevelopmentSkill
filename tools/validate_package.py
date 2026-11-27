#!/usr/bin/env python3
"""Read-only package checks. Does not verify production behavior or Git history."""
import json
import re
from pathlib import Path


def main():
    root = Path(__file__).resolve().parents[1]
    skill = root / 'chengyeoa-develop-skill'
    failures = []
    markdown = [root / 'README.md', root / 'VALIDATION.md', *skill.rglob('*.md')]
    for path in markdown:
        if not path.is_file():
            failures.append(f'Missing document: {path.relative_to(root)}')
            continue
        content = path.read_text(encoding='utf-8')
        for target in re.findall(r'\]\(([^)]+)\)', content):
            if re.match(r'\w+://', target) or target.startswith('#'):
                continue
            destination = (path.parent / target.split('#')[0]).resolve()
            if not destination.is_relative_to(root) or not destination.exists():
                failures.append(f'Invalid local link in {path.relative_to(root)}')
    entry = (skill / 'SKILL.md').read_text(encoding='utf-8')
    if not entry.startswith('---\nname: chengyeoa-develop-skill\ndescription:'):
        failures.append('Skill metadata missing or unexpected name')
    if len(entry.splitlines()) > 500:
        failures.append('Skill entry exceeds 500 lines')
    for ref in (skill / 'references').glob('*.md'):
        if f'references/{ref.name}' not in entry:
            failures.append(f'Reference missing entry route: {ref.name}')
    evidence = json.loads((skill / 'references/evidence.json').read_text(encoding='utf-8'))
    baselines = evidence['baselines']
    for base in baselines.values():
        if not all(re.fullmatch(r'[0-9a-f]{40}', base[key]) for key in ('commit', 'tree')):
            failures.append('Invalid evidence baseline')
    for item in evidence['evidence']:
        path = Path(item['path'])
        if (item['repository'] not in baselines or
                not re.fullmatch(r'[0-9a-f]{40}', item['commit']) or
                path.is_absolute() or '..' in path.parts):
            failures.append('Invalid evidence entry')
    # Report filenames only, never print potential secrets.
    patterns = [r'gh[pousr]_[A-Za-z0-9]{20,}', r'github_pat_[A-Za-z0-9_]{20,}',
                r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----',
                r'\b(?:\d{1,3}\.){3}\d{1,3}\b', r'/home/ubuntu/',
                r'\bchengye(?:lzh|lmj|lj|lym|shm|000)\b']
    for path in [*skill.rglob('*.md'), *skill.rglob('*.json'), *skill.rglob('*.yaml'),
                 *skill.rglob('*.csv'), *skill.rglob('*.py')]:
        content = path.read_text(encoding='utf-8')
        if any(re.search(pattern, content) for pattern in patterns):
            failures.append(f'Review possible private data: {path.relative_to(root)}')
    if failures:
        print('\n'.join(failures))
        return 1
    print(f'PASS: {len(markdown)} documents, local links, reference routes, metadata, '
          f'{len(evidence["evidence"])} evidence entries and limited privacy scan.')
    print('This is a package check, not a full secret audit, source test run or deployment proof.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
