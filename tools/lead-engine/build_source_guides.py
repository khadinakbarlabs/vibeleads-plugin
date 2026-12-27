#!/usr/bin/env python3
"""Rebuild the source catalog page and the per-family source guides in plugin/ from the maintainer catalog.

Run refresh_catalog.py first. The full catalog and the dated input-schema snapshots live here in tools/, outside
the installable plugin. Retired Actors and rows marked plugin_excluded are never written to the plugin. Guides name
each Actor's purpose, required input and the settings that need care; the live input schema stays the authority.
"""
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
CATALOG = HERE / 'source-catalog.json'
SCHEMAS = HERE / 'schemas'
REFERENCES = HERE.parents[1] / 'plugin/skills/lead-engine/references'
OUT = REFERENCES / 'sources'
MAX_PURPOSE = 260
PROMO = re.compile(r'\$|^free filters|per 1,000|\bMCP\b|\bAPI\b|no login|no cookies|cookie|captcha|\bbilled|\bbilling|\bpay\b(?! as| ranges| with| when)|charged|cheap|AI-ready|AI agents|alternative\b.*crawler|not affiliated|no browser', re.I)
CONTACT = re.compile(r'e-?mail|phone|contact|decisionMaker|ownerName|ownerDetails|ownerProfile|keyPeople|makerLinkedIn|crawlWebsites|includeSubpages', re.I)
CONTACT_NOT = re.compile(r'^(defaultPhoneCountry|onlyWithPhone|findContactPage|includeEmailHashes)$|^whatsapp', re.I)
UNSET = re.compile(r'proxy|unblock|internalTest|private(Profiles)|accessToken|botToken|webhook|cookie|password|secret|apiKey|recoverBlocked|useBlockedPage|useFallbackRoutes|^gender$|^age$|deriveEmails|includeCommitEmails|includeMxValidatedCandidates|includePersonalData', re.I)

HEADER = """# {group} source guide

Purpose, required input and care points for each Actor, checked {date} against public metadata. Apply the [contact-use gate](../contact-use.md) and [source access gate](../access-safety.md) first, then read the live input and price with `apify actors info <exact-id> --input` before a run.

- **Contact and detail switches:** during discovery, set every switch that collects people, emails or phones to false, including those marked “on by default”. Turn one on only for named, qualified businesses under the contact-use gate. Plain detail, such as an event page or a full job text, may be used when the request needs it and the price allows it.
- **Leave alone** settings are not filled in by VibeLeads. Proxy settings stay at the Actor's default and are never changed to get past a refusal. Keys, webhooks and personal-data options stay empty or off. Set a fallback or address-guessing setting to off or none if it is on by default; if that is not possible, use another Actor.
- Check the actual output rows before mapping them. Summary and error rows are not leads.

## Contents
"""

CATALOG_PAGE = """# Source catalog

{count} public Actors in {families} source families, all published by `khadinakbar` on Apify. Checked {date} against public metadata and live input settings. The check did not run any Actor, so it does not prove a source works today. Read the live input and price before each run, and apply the [source access gate](access-safety.md).

Several Actors cover the same platform, so this is a list of routes, not of independent data providers. See [source coverage](source-coverage.md) for what each kind of source can and cannot prove, and the [connection guide](connection-guide.md) for running one.

| Source family | Guide | Actors |
| --- | --- | --- |
"""


def slug(group):
    return re.sub(r'[^a-z0-9]+', '-', group.lower()).strip('-')


def purpose(row):
    """Return the factual part of the Store description, without prices or promotion."""
    sentences = re.split(r'(?<=[.!?])\s+', row.get('description', '').replace('|', '/').strip())
    kept = [sentence for sentence in sentences if sentence and not PROMO.search(sentence)]
    text = row.get('plugin_purpose') or ''
    for sentence in ([] if text else kept):
        if text and len(text) + len(sentence) > MAX_PURPOSE:
            break
        text = (text + ' ' + sentence).strip()
    if not text:
        raise SystemExit('Add plugin_purpose to the catalog row: ' + row['name'])
    return text


def settings(row):
    """Return the contact or extra-detail switches and the settings VibeLeads never fills in."""
    path = SCHEMAS / (row['name'] + '.json')
    snapshot = json.loads(path.read_text(encoding='utf-8')).get('properties', {}) if path.exists() else {}
    unset, contact = [], []
    for key in row['input_keys']:
        spec = snapshot.get(key, {})
        if UNSET.search(key) or spec.get('x-vibeleads-execution') == 'unsupported':
            unset.append(key)
        elif key not in row['switches']:
            continue
        elif spec.get('x-vibeleads-use-review') == 'required' or (CONTACT.search(key) and not CONTACT_NOT.search(key)):
            contact.append(key)
    return contact, unset


def names(keys):
    return ', '.join('`' + key + '`' for key in keys)


def marked(keys, row):
    return ', '.join('`{}`{}'.format(key, ' (on by default)' if row['switches'].get(key) else '') for key in keys)


def actor_section(row):
    contact, unset = settings(row)
    lines = ['## ' + row['name'], '', '`{}/{}` · [Store page]({})'.format(row['owner'], row['name'], row['url']), '',
             purpose(row), '',
             '- Required input: ' + (names(row['required_keys']) or 'depends on the mode; check the live input') + '.']
    if contact:
        lines.append('- Contact and detail switches: ' + marked(contact, row) + '.')
    if unset:
        lines.append('- Leave alone: ' + marked(unset, row) + '.')
    if row['name'].endswith('-alternative'):
        lines.append('- Independent Actor. Not access to, or affiliated with, the vendor in its name.')
    return lines + ['']


def listed_groups(catalog):
    groups = {}
    for row in catalog['actors']:
        if row['state'] != 'retired' and not row.get('plugin_excluded'):
            groups.setdefault(row['group'], []).append({**row, 'url': 'https://apify.com/{}/{}'.format(row['owner'], row['name'])})
    return groups


def build():
    catalog = json.loads(CATALOG.read_text(encoding='utf-8'))
    groups = listed_groups(catalog)
    written = []
    for group, rows in groups.items():
        lines = [HEADER.format(group=group, date=catalog['verified_date'])]
        lines += ['- [{0}](#{0})'.format(row['name']) for row in rows] + ['']
        for row in rows:
            lines += actor_section(row)
        path = OUT / (slug(group) + '.md')
        path.write_text('\n'.join(lines).rstrip() + '\n', encoding='utf-8')
        written.append(path)
    page = CATALOG_PAGE.format(count=sum(map(len, groups.values())), families=len(groups), date=catalog['verified_date'])
    page += ''.join('| {} | [Guide](sources/{}.md) | {} |\n'.format(group, slug(group), len(rows)) for group, rows in groups.items())
    path = REFERENCES / 'source-catalog.md'
    path.write_text(page, encoding='utf-8')
    return written + [path]


if __name__ == '__main__':
    for path in build():
        print(path.stat().st_size, path.name)
