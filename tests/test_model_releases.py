"""Check the release watcher's parsing and URL limits without touching the network."""
from email.message import Message
import importlib.util
import io
from pathlib import Path
import unittest
from unittest import mock
import urllib.error
import urllib.request
import urllib.response


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    'check_model_releases', ROOT / 'scripts/check_model_releases.py'
)
WATCH = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(WATCH)

POLICY = (ROOT / 'skills/model-preflight/SKILL.md').read_text(encoding='utf-8')
CLAUDE_PAGE = 'Opus 5.6 and Sonnet 5.6 and Haiku 5.5 and Fable 5.2. Older Opus 4.6.'
OPENAI_PAGE = 'GPT-6.2 Sol, GPT-6.1 Terra, GPT-6 Luna, GPT-6.3 Astra, earlier GPT-6.2 Astra.'


def pages(claude=CLAUDE_PAGE, openai=OPENAI_PAGE):
    def get(url):
        return claude if 'claude' in url else openai
    return get


class ReleaseWatchTests(unittest.TestCase):
    def test_reads_the_real_policy(self):
        listed = WATCH.reviewed(WATCH.OPENAI, POLICY)
        self.assertEqual(set(listed), {'Sol', 'Terra', 'Luna', 'Astra'})
        listed = WATCH.reviewed(WATCH.CLAUDE, POLICY)
        self.assertEqual(set(listed), {'Haiku', 'Sonnet', 'Opus', 'Fable'})

    def test_older_mentions_do_not_count_as_listed(self):
        self.assertEqual(WATCH.reviewed(WATCH.OPENAI, POLICY)['Astra'], (6, 3))

    def test_matching_pages_are_current(self):
        self.assertEqual(WATCH.check(POLICY, pages()), ([], []))

    def test_newer_release_is_reported(self):
        ahead, problems = WATCH.check(POLICY, pages(openai=OPENAI_PAGE + ' GPT-6.4 Astra'))
        self.assertEqual(problems, [])
        self.assertEqual(len(ahead), 1)
        self.assertIn('GPT-6.4 Astra', ahead[0])
        ahead, _ = WATCH.check(POLICY, pages(claude=CLAUDE_PAGE + ' Opus 99.0'))
        self.assertIn('Opus 99.0', ahead[0])

    def test_numeric_not_string_comparison(self):
        self.assertTrue(WATCH.newer({'Opus': (5, 5)}, {'Opus': (5, 10)}))

    def test_unreadable_page_is_a_problem_not_a_pass(self):
        def get(url):
            raise OSError('blocked')
        ahead, problems = WATCH.check(POLICY, get)
        self.assertEqual(ahead, [])
        self.assertTrue(problems)

    def test_page_without_versions_is_a_problem(self):
        _, problems = WATCH.check(POLICY, pages(openai='nothing here'))
        self.assertTrue(any('no model versions' in line for line in problems))

    def test_missing_policy_sentence_is_a_problem(self):
        _, problems = WATCH.check('### Claude\nno sentence\n', pages())
        self.assertTrue(any('reviewed' in line for line in problems))


class FetchTests(unittest.TestCase):
    PAGE = 'https://support.claude.com/en/articles/12138966-release-notes'

    def fetch(self, url, redirects=None):
        """Fetch url with the network replaced; return (body, URLs requested)."""
        requested = []

        def https_open(handler, request):
            requested.append(request.full_url)
            target = (redirects or {}).get(request.full_url)
            headers = Message()
            if target:
                headers['Location'] = target
            response = urllib.response.addinfourl(
                io.BytesIO(b'Opus 5.6'), headers, request.full_url, 302 if target else 200
            )
            response.msg = 'Found' if target else 'OK'
            return response

        with mock.patch.object(urllib.request.HTTPSHandler, 'https_open', https_open):
            try:
                return WATCH.fetch(url), requested
            except urllib.error.URLError as error:
                return error, requested

    def test_every_vendor_page_is_allowed(self):
        for vendor in WATCH.VENDORS:
            for url in vendor['pages']:
                with self.subTest(url=url):
                    self.assertEqual(self.fetch(url), ('Opus 5.6', [url]))

    def test_disallowed_urls_are_never_requested(self):
        for url in (
            'https://example.com/',
            'http://code.claude.com/docs',
            'https://169.254.169.254/latest/meta-data/',
            'https://code.claude.com.example.com/',
            'https://code.claude.com@example.com/',
            'https://code.claude.com:8443/',
            'file:///etc/hosts',
        ):
            with self.subTest(url=url):
                result, requested = self.fetch(url)
                self.assertIn('not an allowed vendor page', str(result))
                self.assertEqual(requested, [])

    def test_allowed_redirect_is_followed(self):
        target = 'https://claude.com/changelog'
        self.assertEqual(
            self.fetch(self.PAGE, {self.PAGE: target}), ('Opus 5.6', [self.PAGE, target])
        )

    def test_disallowed_redirect_is_not_followed(self):
        for target in ('https://example.com/', 'http://claude.com/changelog', 'http://127.0.0.1/'):
            with self.subTest(target=target):
                result, requested = self.fetch(self.PAGE, {self.PAGE: target})
                self.assertIn('not an allowed vendor page', str(result))
                self.assertEqual(requested, [self.PAGE])


if __name__ == '__main__':
    unittest.main()
