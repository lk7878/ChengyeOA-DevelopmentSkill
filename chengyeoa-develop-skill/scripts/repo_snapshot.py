#!/usr/bin/env python3
"""Read-only Git snapshots. No fetch, remote URLs, checkout, writes or deployment."""
import argparse
import json
import os
from pathlib import Path
import subprocess


def git(repo, *args):
    result = subprocess.run(
        ['git', '--no-optional-locks', '-c', 'core.fsmonitor=false', '-C', str(repo), *args],
        stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
        env={**os.environ, 'GIT_OPTIONAL_LOCKS': '0'}, timeout=20,
    )
    if result.returncode:
        raise ValueError('Git query failed (invalid repository or unresolved revision)')
    return result.stdout.decode('utf-8', errors='replace')


def resolve(repo, ref, kind='commit'):
    return git(repo, 'rev-parse', '--verify', '--end-of-options', f'{ref}^{{{kind}}}').strip()


def snapshot(repo, refs=()):
    repo = Path(repo).resolve()
    root = Path(git(repo, 'rev-parse', '--show-toplevel').strip())
    commit = resolve(root, 'HEAD')
    tree = resolve(root, 'HEAD', 'tree')
    status = git(root, 'status', '--porcelain=v1', '-z', '--untracked-files=all')
    entries = status.split('\0')
    tracked = untracked = 0
    i = 0
    while i < len(entries):
        entry = entries[i]
        i += 1
        if not entry:
            continue
        code = entry[:2]
        if code == '??':
            untracked += 1
        else:
            tracked += 1
        if 'R' in code or 'C' in code:
            i += 1  # rename/copy's second path is not a second change
    try:
        branch = git(root, 'symbolic-ref', '--quiet', '--short', 'HEAD').strip()
    except ValueError:
        branch = None
    comparisons = []
    for ref in refs:
        try:
            other = resolve(root, ref)
            other_tree = resolve(root, ref, 'tree')
            relation = 'same_commit' if commit == other else 'same_tree_different_history' if tree == other_tree else 'different_tree'
            comparisons.append({'ref': ref, 'exists_locally': True, 'commit': other, 'tree': other_tree, 'relation': relation})
        except ValueError:
            comparisons.append({'ref': ref, 'exists_locally': False})
    return {
        'repository': str(root), 'branch': branch, 'commit': commit, 'tree': tree,
        'clean': tracked == 0 and untracked == 0,
        'tracked_changes': tracked, 'untracked_files': untracked,
        'comparisons': comparisons,
        'limits': 'Local refs only; ignored files, live server, dependencies, database and remote freshness are not verified.',
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('repositories', nargs='+', help='Local Git working trees')
    parser.add_argument('--refs', nargs='*', default=[], help='Compare local refs, e.g. origin/main; never fetches')
    args = parser.parse_args()
    rows, failed = [], False
    for path in args.repositories:
        try:
            rows.append(snapshot(path, args.refs))
        except (ValueError, OSError, subprocess.TimeoutExpired) as exc:
            failed = True
            rows.append({'repository': str(Path(path).resolve()), 'error': type(exc).__name__, 'detail': 'Cannot read repository snapshot'})
    print(json.dumps(rows, ensure_ascii=False, indent=2))
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())
