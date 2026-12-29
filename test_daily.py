import datetime as dt
import json
from pathlib import Path
import tempfile
import unittest

from collect import pib, rss, suggest
from publish import ROOT, compile_feed, encode, trusted


class TestEdition(unittest.TestCase):
    def setUp(self):
        self.file = ROOT / "approved" / "2026-12-29.json"
        self.day = dt.date(2026, 12, 29)
        self.batch = json.loads(self.file.read_text())

    def reject(self):
        with tempfile.TemporaryDirectory() as tmp:
            file = Path(tmp) / "batch.json"
            file.write_text(json.dumps(self.batch))
            with self.assertRaises(ValueError):
                compile_feed([file], self.day)

    def test_initial_release(self):
        result = compile_feed([self.file], self.day)
        self.assertEqual(len(result["items"]), 100)
        for level in range(1, 6):
            self.assertEqual(sum(q["level"] == level for q in result["items"]), 20)
        # A new collection date must never re-date old content.
        self.assertEqual(encode(result), encode(compile_feed([self.file], dt.date(2027, 3, 1))))

    def test_every_card_has_four_distinct_hindi_choices(self):
        for card in compile_feed([self.file], self.day)["items"]:
            self.assertEqual(list(card["hi"]["choices"]), card["choices"])
            self.assertEqual(len(set(card["hi"]["choices"].values())), 4)

    def test_missing_hindi(self):
        self.batch["stories"][0]["cards"][0].pop()
        self.reject()

    def test_invalid_hindi(self):
        item = self.batch["stories"][0]["cards"][0]
        for bad in [["Bad?", "1|2|3|4", "No Hindi"], ["क्या?", "1|2|2|4", "गलत"],
                    ["क्या?", "1|2|3|4", "लिंक https://example.org"], ["क्या?", "1|2|3|4", ""]]:
            item[4] = bad
            self.reject()

    def test_draft(self):
        self.batch["status"] = "draft"
        self.reject()

    def test_invalid_sources(self):
        for url in ["http://www.nasa.gov/a", "https://www.nasa.gov.evil.example/a",
                    "https://bad@www.nasa.gov/a", "https://www.nasa.gov:443/a"]:
            self.assertFalse(trusted(url))
        self.batch["stories"][0]["source"] = "https://example.org/"
        self.reject()

    def test_duplicate(self):
        self.batch["stories"].append(self.batch["stories"][0])
        self.reject()

    def test_bad_answer(self):
        self.batch["stories"][0]["cards"][0][2] = "Chess|CHESS|Golf|Tennis"
        self.reject()

    def test_future(self):
        self.batch["stories"][0]["date"] = "2026-12-30"
        self.reject()

    def test_sources(self):
        page = "<a href='/PressReleseDetail.aspx?PRID=42'>A new lab in Jaipur</a><span>Posted on: 28 Dec 2026"
        self.assertEqual(list(pib(page))[0][0], dt.date(2026, 12, 28))
        feed = """<rss><channel><item><title>Mars</title><link>https://www.nasa.gov/a</link>
          <pubDate>Mon, 28 Dec 2026 20:30:00 +0000</pubDate></item></channel></rss>"""
        self.assertEqual(list(rss(feed))[0][0], self.day)
        with self.assertRaises(ValueError):
            list(rss("<!DOCTYPE rss><rss/>"))

    def test_draft_ambiguity(self):
        self.assertIsNone(suggest("Study comparing Mars and Saturn"))
        self.assertIsNone(suggest("An attack in Jaipur"))
        draft = suggest("Paint testing centre opens in Jaipur")
        self.assertEqual(draft["choices"][0], "Jaipur")
        self.assertNotIn("Jaipur", draft["prompt"])
