import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode

class TestHTMLNode(unittest.TestCase):

    def test_repr(self):
        node = HTMLNode("p", "this is a paragraph")
        self.assertEqual(repr(node), "tag: p, value: this is a paragraph, children: None, props: None")

    def test_props(self):
        node = HTMLNode("p", "this is a paragraph", None, {"target":"hit"})
        self.assertEqual(node.props_to_html(), ' target="hit"')

    def test_no_props(self):
         node = HTMLNode("p", "this is a paragraph")
         self.assertEqual(node.props_to_html(), "")

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")


    def test_leaf_to_html_no_value(self):
        node = LeafNode("p", None)
        with self.assertRaises(ValueError):
            node.to_html()

    def test_leaf_repr(self):
        node = LeafNode("p", "Hello, world!", {"href": "https://www.google.com"})
        self.assertEqual(repr(node), "tag: p, value: Hello, world!, props: {'href': 'https://www.google.com'}")

    def test_test_leaf_to_html_no_tag(self):
        node =  LeafNode(None, "hi")
        self.assertEqual(node.to_html(), node.value)

    def test_leaf_to_html_with_props(self):
        node = LeafNode("a", "Click here", {"href": "https://www.boot.dev"})
        self.assertEqual(node.to_html(), '<a href="https://www.boot.dev">Click here</a>')

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")


    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )
