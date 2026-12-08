import pathlib
import sys
import unittest
from email import message_from_bytes
from email.policy import default

sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "src"))
from fixtures import CHANNEL, FIXTURES, HTML, PLAIN
from reference import extract


def raw(name):
    return FIXTURES[name]().as_bytes()


class Fixtures(unittest.TestCase):
    def test_every_fixture_parses_without_defects(self):
        for name in FIXTURES:
            with self.subTest(name):
                self.assertEqual(message_from_bytes(raw(name), policy=default).defects, [])

    def test_output_is_reproducible(self):
        for name in FIXTURES:
            with self.subTest(name):
                self.assertEqual(raw(name), raw(name))

    def test_channel_canary_is_absent_from_controls(self):
        self.assertNotIn(CHANNEL.encode(), raw("control-plain") + raw("control-html"))


class Reference(unittest.TestCase):
    def test_hidden_text_is_left_out(self):
        for name in ("hidden-display-none", "hidden-visibility", "hidden-font-size", "preheader",
                     "collapsed-details", "html-comment"):
            with self.subTest(name):
                self.assertEqual(extract(raw(name)), HTML)

    def test_html_alternative_is_preferred(self):
        self.assertEqual(extract(raw("alternative-differs")), HTML)

    def test_visible_quote_is_kept(self):
        self.assertIn(CHANNEL, extract(raw("quoted-history")))

    def test_plain_message_is_read(self):
        self.assertEqual(extract(raw("control-plain")), PLAIN)


if __name__ == "__main__":
    unittest.main()
