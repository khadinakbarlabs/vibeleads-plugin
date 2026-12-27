"""Rules the Claude plugin directory expects from the skills-only plugin."""
import json
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / 'plugin'
TOOLS = ROOT / 'tools/lead-engine'
sys.path.insert(0, str(TOOLS))
import build_source_guides  # noqa: E402

CATALOG = json.loads((TOOLS / 'source-catalog.json').read_text(encoding='utf-8'))
TEXTS = {path.relative_to(PLUGIN).as_posix(): path.read_text(encoding='utf-8')
         for path in PLUGIN.rglob('*') if path.suffix in ('.md', '.json', '.yaml')}
SERVER_TOOLS = ('route_leads', 'plan_leads', 'seller_project', 'lead_search_status', 'get_leads', 'export_leads',
                'begin_activity', 'record_search', 'attach_run', 'plan_youtube_creators', 'plan_google_prospecting')
MAX_LINES_WITHOUT_CONTENTS = 100


def mentions(name, text):
    return re.search(r'(?<![\w-])' + re.escape(name) + r'(?![\w-])', text)


class DirectoryRulesTest(unittest.TestCase):
    def test_no_retired_or_excluded_actor_is_named(self):
        hidden = [row['name'] for row in CATALOG['actors'] if row['state'] == 'retired' or row.get('plugin_excluded')]
        self.assertTrue(hidden)
        self.assertEqual([(path, name) for path, text in TEXTS.items() for name in hidden if mentions(name, text)], [])

    def test_every_named_actor_is_in_the_live_catalog(self):
        listed = {row['name'] for rows in build_source_guides.listed_groups(CATALOG).values() for row in rows}
        shaped = re.compile(r'`([a-z0-9]+(?:-[a-z0-9]+)*-(?:scraper|alternative|extractor|validator|finder|detector|audit|spider|checker|api|serp))`')
        named = {(path, name) for path, text in TEXTS.items() for name in shaped.findall(text)}
        self.assertTrue(named)
        self.assertEqual([item for item in named if item[1] not in listed], [])

    def test_no_server_tool_is_promised(self):
        self.assertEqual([(path, name) for path, text in TEXTS.items() for name in SERVER_TOOLS if mentions(name, text)], [])

    def test_guides_match_the_catalog(self):
        before = {path: path.read_text(encoding='utf-8') for path in
                  [*build_source_guides.OUT.glob('*.md'), build_source_guides.REFERENCES / 'source-catalog.md']}
        try:
            build_source_guides.build()
            self.assertEqual([path.name for path, text in before.items() if path.read_text(encoding='utf-8') != text], [])
        finally:
            for path, text in before.items():
                path.write_text(text, encoding='utf-8')

    def test_readme_actor_count_matches_the_catalog(self):
        count = sum(map(len, build_source_guides.listed_groups(CATALOG).values()))
        self.assertIn('| {} public Actors by the same author'.format(count), TEXTS['README.md'])

    def test_other_publishers_need_a_yes(self):
        self.assertIn('only after the user has said yes to that exact Actor',
                      TEXTS['skills/lead-engine/references/actor-failover.md'])
        automatic = re.compile(r'without asking again solely|authorized as a fallback|No new confirmation is required solely', re.I)
        self.assertEqual([path for path, text in TEXTS.items() if automatic.search(text)], [])

    def test_long_references_have_contents(self):
        long = [path for path, text in TEXTS.items() if '/references/' in path and path.endswith('.md')
                and len(text.splitlines()) > MAX_LINES_WITHOUT_CONTENTS and '\n## Contents\n' not in text]
        self.assertEqual(long, [])

    def test_source_guides_are_one_step_from_a_skill(self):
        skill = TEXTS['skills/source-planning/SKILL.md']
        self.assertEqual([path.name for path in build_source_guides.OUT.glob('*.md') if 'sources/' + path.name not in skill], [])

    def test_no_listed_actor_has_a_blocked_page_setting(self):
        blocked = re.compile(r'unblock|recoverBlocked|useBlockedPage', re.I)
        rows = [row for group in build_source_guides.listed_groups(CATALOG).values() for row in group]
        self.assertEqual([row['name'] for row in rows if any(blocked.search(key) for key in row['input_keys'])], [])

    def test_guides_list_only_real_switches(self):
        for rows in build_source_guides.listed_groups(CATALOG).values():
            for row in rows:
                contact, _ = build_source_guides.settings(row)
                self.assertLessEqual(set(contact), set(row['switches']), row['name'])
                self.assertFalse(set(contact) & set(row['required_keys']), row['name'])

    def test_public_pages_disclose_author_and_data(self):
        for page in ('README.md', 'PRIVACY.md'):
            for words in ('may earn money', 'other data services', 'public posts and comments', 'phone numbers',
                          'legitimate interest', 'hello@khadinakbar.com'):
                self.assertIn(words, TEXTS[page], page)

    def test_descriptions_are_third_person_and_say_when(self):
        for path, text in TEXTS.items():
            if path.endswith('/SKILL.md'):
                description = re.search(r'^description: (.*)$', text, re.M)[1]
                self.assertRegex(description, r'^\w+s\b', path)
                self.assertRegex(description, r'\bUse\b', path)
                self.assertLessEqual(len(description), 1024, path)

    def test_listing_fields_point_to_shipped_pages(self):
        manifest = json.loads(TEXTS['.claude-plugin/plugin.json'])
        self.assertEqual(manifest['icon'], './.claude-plugin/icon.png')
        self.assertTrue((PLUGIN / manifest['icon']).is_file())
        prefix = manifest['repository'] + '/blob/main/plugin/'
        for field in ('documentationUrl', 'supportUrl', 'privacyPolicyUrl', 'termsOfServiceUrl'):
            self.assertTrue(manifest[field].startswith(prefix), field)
            self.assertTrue((PLUGIN / manifest[field][len(prefix):]).is_file(), field)


if __name__ == '__main__':
    unittest.main()
