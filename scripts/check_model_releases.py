#!/usr/bin/env python3
"""Report stable model releases newer than the versions the policy lists.

Reads the reviewed versions from the "latest stable versions reviewed" sentence in each
surface section of skills/model-preflight/SKILL.md, scans the vendors' official pages for the
newest version of each family, and reports any family where a page is ahead of the policy.
Exit codes: 0 current, 1 a newer release exists, 2 a page could not be read or parsed.
A newer release is a prompt to run docs/model-policy-maintenance.md, never an edit.

Limits: it matches the family names the policy already lists (Haiku, Sonnet, Opus, Fable,
Sol, Terra, Luna, Astra). A brand-new family name is not detected, and a page that lists a
preview release reads as newer, so read the linked page before acting on a report.
"""
import argparse
from pathlib import Path
import re
import sys
import urllib.error
import urllib.parse
import urllib.request


ROOT = Path(__file__).resolve().parents[1]
POLICY = ROOT / 'skills/model-preflight/SKILL.md'
USER_AGENT = 'Mozilla/5.0 (compatible; model-preflight-release-check)'

CLAUDE = {
    'name': 'Claude',
    'section': '### Claude',
    'pattern': re.compile(r'\b(Haiku|Sonnet|Opus|Fable) (\d+(?:\.\d+)?)\b'),
    'pages': (
        'https://code.claude.com/docs/en/model-config',
        'https://support.claude.com/en/articles/12138966-release-notes',
    ),
}
OPENAI = {
    'name': 'OpenAI',
    'section': '### OpenAI agent surfaces',
    'pattern': re.compile(r'\bGPT-(\d+(?:\.\d+)?) (Sol|Terra|Luna|Astra)\b'),
    'pages': (
        'https://learn.chatgpt.com/docs/models',
        'https://learn.chatgpt.com/docs/changelog',
    ),
    'swap': True,
}
VENDORS = (CLAUDE, OPENAI)
# Every host a page or its redirects may use. support.claude.com redirects to claude.com.
ALLOWED_HOSTS = frozenset({
    'claude.com',
    'code.claude.com',
    'learn.chatgpt.com',
    'support.claude.com',
})


def parse_version(text):
    return tuple(int(part) for part in text.split('.'))


def families(vendor, text):
    """Return the newest version of each family found in text."""
    found = {}
    for match in vendor['pattern'].finditer(text):
        left, right = match.groups()
        family, version = (right, left) if vendor.get('swap') else (left, right)
        number = parse_version(version)
        if number > found.get(family, (-1,)):
            found[family] = number
    return found


def reviewed(vendor, policy_text):
    """Return the versions the policy lists for one vendor's surface section."""
    start = policy_text.find(vendor['section'])
    if start < 0:
        raise ValueError(f"policy has no {vendor['section']!r} section")
    section = policy_text[start:]
    end = re.search(r'^### ', section[len(vendor['section']):], re.MULTILINE)
    if end:
        section = section[:len(vendor['section']) + end.start()]
    flat = ' '.join(section.split())
    sentence = re.search(r'latest stable versions reviewed .*?\. Verify', flat)
    if not sentence:
        raise ValueError(f"{vendor['name']}: no 'latest stable versions reviewed' sentence")
    versions = families(vendor, sentence.group(0))
    if not versions:
        raise ValueError(f"{vendor['name']}: the reviewed sentence names no versions")
    return versions


def newer(listed, seen):
    """Return {family: (listed, seen)} where the page is ahead of the policy."""
    return {
        family: (listed[family], seen[family])
        for family in listed
        if family in seen and seen[family] > listed[family]
    }


def require_allowed(url):
    """Raise URLError unless url is https on an allowed host, with no port or credentials."""
    parts = urllib.parse.urlsplit(url)
    if parts.scheme != 'https' or parts.netloc not in ALLOWED_HOSTS:
        raise urllib.error.URLError(f'{url} is not an allowed vendor page')


class AllowedRedirects(urllib.request.HTTPRedirectHandler):
    """Follow a redirect only when its target is also an allowed vendor page."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        require_allowed(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


OPENER = urllib.request.build_opener(AllowedRedirects)


def fetch(url):
    require_allowed(url)
    request = urllib.request.Request(url, headers={'User-Agent': USER_AGENT})
    with OPENER.open(request, timeout=60) as response:
        return response.read().decode('utf-8', errors='replace')


def label(vendor, family, number):
    version = '.'.join(map(str, number))
    return f'GPT-{version} {family}' if vendor.get('swap') else f'{family} {version}'


def check(policy_text, get=fetch):
    """Return (newer_lines, problems) across both vendors."""
    ahead, problems = [], []
    for vendor in VENDORS:
        try:
            listed = reviewed(vendor, policy_text)
        except ValueError as error:
            problems.append(str(error))
            continue
        seen = {}
        for url in vendor['pages']:
            try:
                page = families(vendor, get(url))
            except (OSError, urllib.error.URLError) as error:
                problems.append(f'{vendor["name"]}: could not fetch {url}: {error}')
                continue
            if not page:
                problems.append(f'{vendor["name"]}: no model versions found on {url}')
            for family, number in page.items():
                seen[family] = max(number, seen.get(family, (-1,)))
        for family, (old, new) in newer(listed, seen).items():
            ahead.append(
                f'{vendor["name"]}: {label(vendor, family, new)} is on the vendor pages; '
                f'the policy lists {label(vendor, family, old)}'
            )
    return ahead, problems


def main():
    parser = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    parser.parse_args()
    ahead, problems = check(POLICY.read_text(encoding='utf-8'))
    for line in ahead:
        print(f'NEWER  {line}')
    for line in problems:
        print(f'PROBLEM  {line}')
    if problems:
        sys.exit(2)
    if ahead:
        sys.exit(1)
    print('Policy lists the newest version of every family on the vendor pages.')


if __name__ == '__main__':
    main()
