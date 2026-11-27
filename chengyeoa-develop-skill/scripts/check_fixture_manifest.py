#!/usr/bin/env python3
"""Validate a cleanup plan and print child-before-parent order. Never connects or deletes."""
import argparse
import json
from pathlib import Path
import re


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def identity(item):
    if not isinstance(item, dict):
        raise ValueError('Object must be a mapping')
    kind, ident = item.get('kind'), item.get('id')
    if not isinstance(kind, str) or not re.fullmatch(r'[A-Za-z][A-Za-z0-9_-]*', kind):
        raise ValueError('Invalid object kind')
    if not nonempty(ident) or any(c in ident for c in '*?[]\n\r\0') or ':' in ident or ident != ident.strip():
        raise ValueError('Exact non-wildcard object ID is required')
    return f'{kind}:{ident}'


def validate(data):
    if not isinstance(data, dict):
        raise ValueError('Manifest must be an object')
    run = data.get('run_id')
    if not isinstance(run, str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]{5,99}', run):
        raise ValueError('run_id must be a distinct 6-100 character identifier')
    env = data.get('environment')
    if env not in ('isolated', 'staging', 'production'):
        raise ValueError('Explicit environment required')
    if not nonempty(data.get('authorization_reference')):
        raise ValueError('Reference to actual user authorization required')
    protected = data.get('protected')
    objects = data.get('objects')
    if not isinstance(protected, list) or not isinstance(objects, list):
        raise ValueError('protected and objects must be lists')
    denied = {identity(row) for row in protected}
    rows = {}
    for row in objects:
        key = identity(row)
        if key in denied:
            raise ValueError('Cleanup intersects protected object: ' + key)
        if key in rows:
            raise ValueError('Duplicate cleanup object: ' + key)
        if row.get('run_id') != run or row.get('environment') != env or row.get('created_by_run') is not True:
            raise ValueError('Object provenance does not match this run and environment: ' + key)
        if not nonempty(row.get('evidence')):
            raise ValueError('Creation evidence required: ' + key)
        version = row.get('expected_version')
        if not ((type(version) is int and version >= 1) or (nonempty(version) and type(version) is str)):
            raise ValueError('Current expected version/etag required: ' + key)
        if row.get('action') not in ('delete', 'revoke', 'remove_file'):
            raise ValueError('Unsupported action: ' + key)
        deps = row.get('depends_on')
        if not isinstance(deps, list) or not all(nonempty(d) for d in deps) or len(set(deps)) != len(deps):
            raise ValueError('depends_on must contain unique object keys: ' + key)
        rows[key] = row
    for key, row in rows.items():
        for dep in row['depends_on']:
            if dep not in rows and dep not in denied:
                raise ValueError('Dependency must be listed for cleanup or protection: ' + dep)
    active, done, parent_first = set(), set(), []
    def visit(key):
        if key in active:
            raise ValueError('Dependency cycle detected')
        if key in done or key in denied:
            return
        active.add(key)
        for dep in rows[key]['depends_on']:
            visit(dep)
        active.remove(key)
        done.add(key)
        parent_first.append(key)
    for key in rows:
        visit(key)
    return {
        'valid_structure': True, 'environment': env, 'run_id': run,
        'cleanup_order': [{'object': key, 'action': rows[key]['action'], 'expected_version': rows[key]['expected_version']} for key in reversed(parent_first)],
        'notice': 'PLAN ONLY. Verify live ownership, creation evidence, current versions, all inbound references and authorization before any cleanup. No action executed.',
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest', type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.manifest.read_text(encoding='utf-8'))
        result = validate(data)
    except (OSError, UnicodeError, ValueError, RecursionError) as exc:
        print(json.dumps({'valid_structure': False, 'error': str(exc)}, ensure_ascii=False))
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
