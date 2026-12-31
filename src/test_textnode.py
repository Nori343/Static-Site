import unittest
from htmlnode import HTMLNode
from htmlnode import LeafNode
from textnode import TextNode, TextType, text_node_to_html_node
from delimiter import split_nodes_delimiter, extract_markdown_images, extract_markdown_links, split_nodes_image, split_nodes_links, text_to_textnodes


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD_TEXT)
        node2 = TextNode("This is a text node", TextType.BOLD_TEXT)
        self.assertEqual(node, node2)

    def test_repr(self):
        node = TextNode("This is some anchor text", TextType.LINKS, "https://www.boot.dev" )
        self.assertEqual(print(node), print("TextNode(This is some anchor text, links, https://www.boot.dev)"))

    def test_not_eq_link(self):
        node = TextNode("This is a text node", TextType.BOLD_TEXT)
        node2 = TextNode("This is a text node", TextType.BOLD_TEXT, "https://www.boot.dev")
        self.assertNotEqual(node, node2)

    def test_not_eq_type(self):
        node = TextNode("This is a text node", TextType.BOLD_TEXT)
        node2 = TextNode("This is a text node", TextType.LINKS)
        self.assertNotEqual(node, node2)

    def test_not_eq_text(self):
        node = TextNode("This is text node", TextType.BOLD_TEXT)
        node2 = TextNode("This is a text node", TextType.BOLD_TEXT)
        self.assertNotEqual(node, node2)

    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_text_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        html2 = LeafNode(tag=None, value="This is a text node")
        self.assertEqual(html_node.value, html2.value)
        self.assertEqual(html_node.tag, html2.tag)

    def test_text_img(self):
        node = TextNode("golden retriever jumping", TextType.IMAGES, url="fake_url")
        html_node = text_node_to_html_node(node)
        htmlnode2 = LeafNode(tag="img", value="", props={"src": "fake_url", "alt":"golden retriever jumping"})
        self.assertEqual(html_node.tag, htmlnode2.tag)
        self.assertEqual(html_node.value, htmlnode2.value)
        self.assertEqual(html_node.props_to_html(), htmlnode2.props_to_html())

    def test_mrk_to_text_code(self):
        val = TextNode("This is a text with a `big` phrase", TextType.TEXT)
        list_vals = [TextNode("This is a text with a ", TextType.TEXT),
        TextNode("big", TextType.CODE_TEXT),
        TextNode(" phrase", TextType.TEXT)]
        self.assertEqual(list_vals, split_nodes_delimiter([val], "`", TextType.CODE_TEXT))

    def test_mrk_to_text_italic(self):
        val = TextNode("This is a text with a _big_ phrase", TextType.TEXT)
        list_vals = [TextNode("This is a text with a ", TextType.TEXT),
        TextNode("big", TextType.ITALIC_TEXT),
        TextNode(" phrase", TextType.TEXT)]
        self.assertEqual(list_vals, split_nodes_delimiter([val], "_", TextType.ITALIC_TEXT))

    def test_mrk_to_text_bold(self):
        val = TextNode("This is a text with a **big** phrase", TextType.TEXT)
        list_vals = [TextNode("This is a text with a ", TextType.TEXT),
        TextNode("big", TextType.BOLD_TEXT),
        TextNode(" phrase", TextType.TEXT)]
        self.assertEqual(list_vals, split_nodes_delimiter([val], "**", TextType.BOLD_TEXT))


    def test_mrk_to_text_not_text(self):
        first = TextNode("This is not text", TextType.CODE_TEXT)
        val = TextNode("This is a text with a **big** phrase", TextType.TEXT)
        list_vals = [first, TextNode("This is a text with a ", TextType.TEXT),
        TextNode("big", TextType.BOLD_TEXT),
        TextNode(" phrase", TextType.TEXT)]
        self.assertEqual(list_vals, split_nodes_delimiter([first, val], "**", TextType.BOLD_TEXT))


    def test_mrk_to_text_wrong_delimeter(self):
        val = TextNode("This is a text with a **big** phrase", TextType.TEXT)
        list_vals = [TextNode("This is a text with a ", TextType.TEXT),
        TextNode("big", TextType.BOLD_TEXT),
        TextNode(" phrase", TextType.TEXT)]
        with self.assertRaises(Exception):
            split_nodes_delimiter(list_vals, "x", TextType.BOLD_TEXT)

    def test_mrk_to_text_odd_delimeter(self):
       val = TextNode("This is a text with a **big phrase", TextType.TEXT)
       with self.assertRaises(ValueError):
           split_nodes_delimiter([val], "**", TextType.BOLD_TEXT)

    def test_extract_markdown_images(self):
        text = "![dog](dog.jpg) and ![cat](cat.jpg)"
        self.assertEqual(
            extract_markdown_images(text),
            [("dog", "dog.jpg"), ("cat", "cat.jpg")]
        )

    def test_extract_markdown_links(self):
        text = "[Google](google.com) and [YouTube](youtube.com)"
        self.assertEqual(
            extract_markdown_links(text),
            [("Google", "google.com"), ("YouTube", "youtube.com")]
        )

    def test_mixed_markdown(self):
        text = "![dog](dog.jpg) and [Google](google.com)"
        self.assertEqual(extract_markdown_images(text), [("dog", "dog.jpg")])
        self.assertEqual(extract_markdown_links(text), [("Google", "google.com")])
        self.assertEqual(extract_markdown_images("hello"), [])
        self.assertEqual(extract_markdown_links("hello"), [])

    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGES, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second image", TextType.IMAGES, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )

    def test_split_links(self):
        node = TextNode(
            "This is text with an [link](https://www.boot.dev) and another [second link](https://www.boot.dev2)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_links([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("link", TextType.LINKS, "https://www.boot.dev"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second link", TextType.LINKS, "https://www.boot.dev2"),
            ],
            new_nodes,
        )

    def test_split_image_no_text_before(self):
        node = TextNode(
            "![image](https://i.imgur.com/zjjcJKZ.png) followed by text",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("image", TextType.IMAGES, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" followed by text", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_image_no_text_after(self):
        node = TextNode(
            "Text before ![image](https://i.imgur.com/zjjcJKZ.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("Text before ", TextType.TEXT),
                TextNode("image", TextType.IMAGES, "https://i.imgur.com/zjjcJKZ.png"),
            ],
            new_nodes,
        )

    def test_split_image_no_images(self):
        nodes = [
            TextNode("This is plain text", TextType.TEXT),
            TextNode("This is a [link](https://www.boot.dev)", TextType.TEXT),
        ]
        new_nodes = split_nodes_image(nodes)
        self.assertListEqual(nodes, new_nodes)

    def test_split_link_no_text_before(self):
        node = TextNode(
            "[link](https://www.boot.dev) followed by text",
            TextType.TEXT,
        )
        new_nodes = split_nodes_links([node])
        self.assertListEqual(
            [
                TextNode("link", TextType.LINKS, "https://www.boot.dev"),
                TextNode(" followed by text", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_link_no_text_after(self):
        node = TextNode(
            "Text before [link](https://www.boot.dev)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_links([node])
        self.assertListEqual(
            [
                TextNode("Text before ", TextType.TEXT),
                TextNode("link", TextType.LINKS, "https://www.boot.dev"),
            ],
            new_nodes,
        )

    def test_split_link_no_links(self):
        nodes = [
            TextNode("This is plain text", TextType.TEXT),
            TextNode("This is an ![image](https://i.imgur.com/zjjcJKZ.png)", TextType.TEXT),
        ]
        new_nodes = split_nodes_links(nodes)
        self.assertListEqual(nodes, new_nodes)

    def test_split_image_only(self):
        node = TextNode(
            "![image](https://i.imgur.com/zjjcJKZ.png)",
            TextType.TEXT,
        )
        self.assertListEqual(
            [
                TextNode("image", TextType.IMAGES, "https://i.imgur.com/zjjcJKZ.png"),
            ],
            split_nodes_image([node]),
        )

    def test_split_link_only(self):
        node = TextNode(
            "[link](https://www.boot.dev)",
            TextType.TEXT,
        )
        self.assertListEqual(
            [
                TextNode("link", TextType.LINKS, "https://www.boot.dev"),
            ],
            split_nodes_links([node]),
        )

    def test_text_to_textnodes(self):
        text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        new_nodes = text_to_textnodes(text)
        self.assertListEqual(
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("text", TextType.BOLD_TEXT),
                TextNode(" with an ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC_TEXT),
                TextNode(" word and a ", TextType.TEXT),
                TextNode("code block", TextType.CODE_TEXT),
                TextNode(" and an ", TextType.TEXT),
                TextNode("obi wan image", TextType.IMAGES, "https://i.imgur.com/fJRm4Vk.jpeg"),
                TextNode(" and a ", TextType.TEXT),
                TextNode("link", TextType.LINKS, "https://boot.dev"),
            ],
            new_nodes,
        )


if __name__ == "__main__":
    unittest.main()
