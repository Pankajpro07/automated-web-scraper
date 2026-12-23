import unittest
from scraper.parser import parse_items

class ParserTests(unittest.TestCase):
    def test_parses_item_and_absolute_link(self):
        html = '''
        <div class="entry">
          <h2 class="heading">Sample headline</h2>
          <p class="body">Example content.</p>
          <a href="/article/1">Read</a>
        </div>
        '''
        result = parse_items(
            html, "https://example.com/", ".entry", ".heading", "a", ".body"
        )
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["title"], "Sample headline")
        self.assertEqual(result[0]["url"], "https://example.com/article/1")
        self.assertEqual(result[0]["content"], "Example content.")

    def test_skips_empty_items(self):
        self.assertEqual(parse_items("<div class='entry'></div>", "https://example.com/",
                                     ".entry", ".heading", "a", ".body"), [])

if __name__ == "__main__":
    unittest.main()
