import unittest
from generate import extract_title

class TestGenerate(unittest.TestCase):
    def test_extract(self):
        header = extract_title("""
# hello my friend
""")
        self.assertEqual(header, "hello my friend")

    def test_extract_error(self):
        with self.assertRaisesRegex(Exception, "no h1 in markdown"):
            extract_title("""
    ##
    ###
    idk
    """)

    def test_multiple_h1(self):
        header = extract_title("""

# hello there
# hello my friend
""")
        self.assertEqual(header, "hello there")
