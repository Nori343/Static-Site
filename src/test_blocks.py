from markdown_blocks import markdown_to_blocks, block_to_block_type, BlockType, markdown_to_html_node
import unittest



class TestBlocks(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        print(blocks)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )


    def test_markdown_to_blocks_empty(self):
        md = """

        """
        blocks = markdown_to_blocks(md)
        self.assertEqual(
        blocks,
        []
        )

    def test_markdown_to_blocks_whitesapce(self):
        md = """
                This is **bolded** paragraph

           This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items


        """
        blocks = markdown_to_blocks(md)
        self.assertEqual(
        blocks,
        ["This is **bolded** paragraph",
        "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
        "- This is a list\n- with items",],
        )


    def test_markdown_to_blocks_newlines(self):
        md = """
This is **bolded** paragraph


This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items



        """
        blocks = markdown_to_blocks(md)
        self.assertEqual(
        blocks,
        ["This is **bolded** paragraph",
        "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
        "- This is a list\n- with items",],
        )

        def test_blocktype_heading(self):
            block = "### hello"
            self.assertEqual(block_to_block_type(block), BlockType.HEADING)

        def test_blocktype_paragraph(self):
            block = "This is a normal paragraph.\nThis is another line."
            self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

        def test_blocktype_code(self):
            block = "```\nprint('hello')\n```"
            self.assertEqual(block_to_block_type(block), BlockType.CODE)

        def test_blocktype_quote(self):
            block = "> This is a quote\n> This is another line"
            self.assertEqual(block_to_block_type(block), BlockType.QUOTE)

        def test_blocktype_unordered_list(self):
            block = "- First item\n- Second item\n- Third item"
            self.assertEqual(block_to_block_type(block), BlockType.UNORDERED_LIST)

        def test_blocktype_ordered_list(self):
            block = "1. First item\n2. Second item\n3. Third item"
            self.assertEqual(block_to_block_type(block), BlockType.ORDERED_LIST)

    def test_blocktype_heading_six_hashes(self):
        block = "###### Heading"
        self.assertEqual(block_to_block_type(block), BlockType.HEADING)

    def test_blocktype_heading_seven_hashes(self):
        block = "####### Heading"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_blocktype_heading_missing_space(self):
        block = "###Heading"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_blocktype_code_missing_closing(self):
        block = "```\nprint('hello')"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_blocktype_code_missing_opening(self):
        block = "print('hello')\n```"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_blocktype_quote_no_space(self):
        block = ">hello\n>world"
        self.assertEqual(block_to_block_type(block), BlockType.QUOTE)

    def test_blocktype_quote_missing_prefix(self):
        block = "> hello\nworld"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_blocktype_unordered_list_missing_dash(self):
        block = "- First item\nSecond item"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_blocktype_unordered_list_missing_space(self):
        block = "-First item\n-Second item"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_blocktype_ordered_list_wrong_start(self):
        block = "2. First item\n3. Second item"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_blocktype_ordered_list_skipped_number(self):
        block = "1. First item\n3. Second item"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_blocktype_ordered_list_repeated_number(self):
        block = "1. First item\n1. Second item"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_blocktype_ordered_list_missing_space(self):
        block = "1.First item\n2.Second item"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_blocktype_mixed_blocks(self):
        block = "> This is a quote\n- This is a list item"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )


    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )


    def test_ordered(self):
        md = """
1. first
2. second

    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ol><li>first</li><li>second</li></ol></div>",
        )


    def test_unordered(self):
        md = """
- first
- second

    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>first</li><li>second</li></ul></div>",
        )

    def test_ordered_paragraph(self):
       md = """
1. first
2. second
a. **third**
   """

       node = markdown_to_html_node(md)
       html = node.to_html()
       self.assertEqual(
           html,
           "<div><p>1. first 2. second a. <b>third</b></p></div>",
       )

    def test_unordered_paragraph(self):
       md = """
- first
- second
-a **third**
   """

       node = markdown_to_html_node(md)
       html = node.to_html()
       self.assertEqual(
           html,
           "<div><p>- first - second -a <b>third</b></p></div>",
       )

    def test_heading(self):
        md = """
###### this is a heading
its still going
        """
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h6>this is a heading\nits still going</h6></div>",
        )


    def test_quote(self):
        md = """
> this is a quote with long length
> this is the second quote
        """
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>this is a quote with long length this is the second quote</blockquote></div>",
        )

    def test_heading_too_many_hashes(self):
        md = "####### This is not a heading"
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>####### This is not a heading</p></div>",
        )

    def test_heading_inline_markdown(self):
        md = "### This is a **bold** and _italic_ heading"
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h3>This is a <b>bold</b> and <i>italic</i> heading</h3></div>",
        )

    def test_ordered_inline_markdown(self):
        md = """
1. This is **bold**
2. This is _italic_
3. This is `code`
    """
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ol><li>This is <b>bold</b></li><li>This is <i>italic</i></li><li>This is <code>code</code></li></ol></div>",
        )

    def test_unordered_inline_markdown(self):
        md = """
- This is **bold**
- This is _italic_
- This is `code`
    """
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>This is <b>bold</b></li><li>This is <i>italic</i></li><li>This is <code>code</code></li></ul></div>",
        )

    def test_quote_inline_markdown(self):
        md = """
> This is **bold**
> This is _italic_ and `code`
    """
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>This is <b>bold</b> This is <i>italic</i> and <code>code</code></blockquote></div>",
        )

    def test_mixed_blocks(self):
        md = """
# A **bold** heading

This is a paragraph with _italic_ text.

- First **item**
- Second _item_

1. First `item`
2. Second **item**

> This is a **quote**
> with _italic_ text

```
This **should not** be parsed
```
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            (
                "<div>"
                "<h1>A <b>bold</b> heading</h1>"
                "<p>This is a paragraph with <i>italic</i> text.</p>"
                "<ul><li>First <b>item</b></li><li>Second <i>item</i></li></ul>"
                "<ol><li>First <code>item</code></li><li>Second <b>item</b></li></ol>"
                "<blockquote>This is a <b>quote</b> with <i>italic</i> text</blockquote>"
                "<pre><code>This **should not** be parsed\n</code></pre>"
                "</div>"
            ),
        )

    def test_ordered_list_double_digits(self):
        md = """
1. first
2. second
3. third
4. fourth
5. fifth
6. sixth
7. seventh
8. eighth
9. ninth
10. tenth
11. eleventh
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
        html,
        (
            "<div><ol>"
            "<li>first</li>"
            "<li>second</li>"
            "<li>third</li>"
            "<li>fourth</li>"
            "<li>fifth</li>"
            "<li>sixth</li>"
            "<li>seventh</li>"
            "<li>eighth</li>"
            "<li>ninth</li>"
            "<li>tenth</li>"
            "<li>eleventh</li>"
            "</ol></div>"
        ),
    )
