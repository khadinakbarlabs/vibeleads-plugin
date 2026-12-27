#!/usr/bin/env python3
"""Refresh source-catalog.json from Apify's public API: existence, retirement, description, build and required input.

Reads public metadata only: no token, no Actor runs, no cost. Run it before each release, then run
build_source_guides.py. An Actor that is gone or retired keeps its row here with state "retired", so the
plugin never lists it.
"""
from concurrent.futures import ThreadPoolExecutor
from datetime import date
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
CATALOG = HERE / 'source-catalog.json'
API = 'https://api.apify.com/v2/'
WORKERS = 12


def read(path):
    """Return the API data, or None when the API says the resource does not exist. Short server errors are retried."""
    result = subprocess.run(['curl', '-s', '-m', '20', '--retry', '3', '-w', '\n%{http_code}', API + path], capture_output=True, text=True, check=True)
    body, status = result.stdout.rsplit('\n', 1)
    if status == '404':
        return None
    if status != '200':
        raise RuntimeError(path + ' answered ' + status)
    return json.loads(body)['data']


def refresh(row, owner, today):
    actor = read('acts/{}~{}'.format(owner, row['name']))
    if actor is None or actor.get('isDeprecated'):
        return {**row, 'owner': owner, 'state': 'retired', 'public': actor is not None, 'verified_date': today}
    tag = actor['defaultRunOptions'].get('build') or 'latest'
    build = read('actor-builds/' + actor['taggedBuilds'][tag]['buildId'])
    schema = build.get('inputSchema') or (build.get('actorDefinition') or {}).get('input') or {}
    schema = json.loads(schema) if isinstance(schema, str) else schema
    has_snapshot = (HERE / 'schemas' / (row['name'] + '.json')).exists()
    return {**row, 'owner': owner, 'id': actor['id'], 'public': True, 'description': actor.get('description') or '',
            'state': 'public_schema_verified' if has_snapshot else 'public_live_checked',
            'runtime_tested': False,
            'build': {'id': build['id'], 'number': build['buildNumber'], 'status': build['status'], 'tag': tag},
            'required_keys': schema.get('required') or [], 'input_keys': list(schema.get('properties') or {}),
            'switches': {key: spec.get('default') is True for key, spec in (schema.get('properties') or {}).items()
                         if spec.get('type') == 'boolean'},
            'verified_date': today}


def main():
    catalog = json.loads(CATALOG.read_text(encoding='utf-8'))
    today = date.today().isoformat()
    with ThreadPoolExecutor(WORKERS) as pool:
        actors = list(pool.map(lambda row: refresh(row, catalog['owner'], today), catalog['actors']))
    updated = {**catalog, 'verified_date': today, 'actors': actors}
    CATALOG.write_text(json.dumps(updated, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    retired = [row['name'] for row in actors if row['state'] == 'retired']
    print(len(actors) - len(retired), 'live;', len(retired), 'retired:', ', '.join(retired))


if __name__ == '__main__':
    main()
