#!/usr/bin/env python3
"""Offline documentation checks; optionally compare a fresh source-index HTML file.

Usage: python3 scripts/verify_docs.py [--source-html path/to/downloaded.html]
No Marketing Cloud execution is performed.
"""
import argparse
import collections
import hashlib
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SECTIONS = ('Syntax', 'Parameters', 'Return value', 'Practical example',
            'Context and restrictions', 'Edge cases and common errors',
            'Sources and verification')

class SourceIndex(HTMLParser):
    """Read only category headings and their list entries, not navigation links."""
    def __init__(self, categories):
        super().__init__()
        self.categories = categories
        self.category = None
        self.capture = None
        self.buffer = []
        self.entries = []

    def handle_starttag(self, tag, attrs):
        if tag in ('h2', 'li'):
            self.capture, self.buffer = tag, []

    def handle_data(self, data):
        if self.capture:
            self.buffer.append(data)

    def handle_endtag(self, tag):
        if tag != self.capture:
            return
        value = ''.join(self.buffer).strip()
        if tag == 'h2':
            self.category = value
        elif self.category in self.categories and value:
            self.entries.append((self.category, value))
        self.capture = None


def anchors(text):
    text = re.sub(r'```.*?```', '', text, flags=re.S)
    result = set()
    counts = collections.Counter()
    for heading in re.findall(r'^#{1,6}\s+(.+?)\s*#*$', text, re.M):
        key = re.sub(r'[^\w\- ]', '', heading.lower()).replace(' ', '-')
        duplicate = counts[key]
        counts[key] += 1
        result.add(key + (f'-{duplicate}' if duplicate else ''))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-html', type=Path)
    args = parser.parse_args()
    source = json.loads((ROOT / 'data/source-index.json').read_text())
    catalog = json.loads((ROOT / 'data/functions.json').read_text())
    errors = []
    expected = [(x['category'], x['name']) for x in source['entries']]
    actual = [(x['category'], x['name']) for x in catalog]
    if collections.Counter(expected) != collections.Counter(actual):
        errors.append('Catalog does not exactly match source inventory')
    if len(actual) != len(set(actual)):
        errors.append('Duplicate catalog entries')
    if len({x['name'].casefold() for x in catalog}) != len(catalog):
        errors.append('Case-insensitive name collision')
    readme = (ROOT / 'README.md').read_text()
    recorded_paths = set()
    for entry in catalog:
        path = ROOT / entry['path']
        recorded_paths.add(path.resolve())
        if not path.is_file():
            errors.append(f'Missing page: {path}')
            continue
        text = path.read_text()
        if not text.startswith('# ' + entry['name'] + '\n'):
            errors.append(f'Incorrect entry heading: {path}')
        for section in SECTIONS:
            if not re.search(r'^## ' + re.escape(section) + r'\n\n\S', text, re.M):
                errors.append(f'Missing/empty section {section}: {path}')
        if f'[{entry["name"]}]({entry["path"]})' not in readme:
            errors.append(f'Missing README index link: {entry["name"]}')
        if urlsplit(entry['official_url']).hostname != 'developer.salesforce.com':
            errors.append(f'Nonofficial reference: {entry["name"]}')
        if entry['official_url'] not in text:
            errors.append(f'Missing official reference: {path}')
        if not re.fullmatch('[a-f0-9]{64}', entry['official_sha256']):
            errors.append(f'Invalid provenance hash: {path}')
        for param in entry['parameters']:
            if '`' + param['name'] + '`' not in text:
                errors.append(f'Missing documented parameter {param["name"]}: {path}')
        blocks = re.findall(r'```ampscript\n(.*?)\n```', text, re.S)
        if len(blocks) < 2:
            errors.append(f'Missing syntax/example block: {path}')
        if len(re.findall(r'^```', text, re.M)) % 2:
            errors.append(f'Unbalanced code fence: {path}')
        for block in blocks[1:]:
            if block.count('%%[') != block.count(']%%'):
                errors.append(f'Unbalanced AMPscript block: {path}')
            remainder = re.sub(r'%%=.*?=%%', '', block, flags=re.S)
            if '%%=' in remainder or '=%%' in remainder:
                errors.append(f'Unbalanced inline expression: {path}')
    found_paths = {p.resolve() for p in (ROOT / 'docs/functions').glob('*/*.md') if p.name != 'README.md'}
    if found_paths != recorded_paths:
        errors.append('Catalog/page set differs (missing or unindexed function pages)')
    links = 0
    for path in ROOT.rglob('*.md'):
        # The preserved historical file is deliberately not rewritten or linted.
        if 'legacy' in path.parts:
            continue
        text = re.sub(r'```.*?```', '', path.read_text(), flags=re.S)
        for target in re.findall(r'(?<!!)\[[^\]]+\]\(([^)]+)\)', text):
            if urlsplit(target).scheme:
                continue
            links += 1
            filename, _, fragment = target.partition('#')
            destination = (path.parent / unquote(filename)).resolve() if filename else path
            if not destination.is_file():
                errors.append(f'Broken local link in {path}: {target}')
            elif fragment and destination.suffix == '.md' and unquote(fragment) not in anchors(destination.read_text()):
                errors.append(f'Broken anchor in {path}: {target}')
    if args.source_html:
        fetched = SourceIndex({x[0] for x in expected})
        fetched.feed(args.source_html.read_text())
        if collections.Counter(fetched.entries) != collections.Counter(expected):
            missing = sorted(set(fetched.entries) - set(expected))
            removed = sorted(set(expected) - set(fetched.entries))
            errors.append(f'Live source differs: undocumented={missing}; absent-from-source={removed}')
        print(f'Source comparison: {len(fetched.entries)} entries parsed from supplied HTML')
    preservation = json.loads((ROOT / 'data/preservation.json').read_text())
    legacy = ROOT / preservation['preserved_path']
    if hashlib.sha256(legacy.read_bytes()).hexdigest() != preservation['original_sha256']:
        errors.append('Preserved original README differs from recorded original hash')
    print(f'Completeness: {len(catalog)} entries; {len({x[0] for x in actual})} categories')
    print(f'Document structure: {len(recorded_paths)} pages checked; {links} local links checked')
    print('Preservation: original README hash checked')
    print('Runtime: NOT TESTED (requires Marketing Cloud tenant)')
    if errors:
        print('\n'.join('ERROR: ' + error for error in errors), file=sys.stderr)
        return 1
    print('PASS: all static documentation checks')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
