"""Check the release watcher's parsing without touching the network."""
import importlib.util
from pathlib import Path
import unittest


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


if __name__ == '__main__':
    unittest.main()
