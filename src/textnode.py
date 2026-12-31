from enum import Enum

from htmlnode import LeafNode


class TextType(Enum):
    TEXT = "text"
    BOLD_TEXT = "bold"
    ITALIC_TEXT = "italic"
    CODE_TEXT = "code"
    LINKS = "links"
    IMAGES = "images"

class TextNode():
    def __init__(self, text: str, text_type: TextType, url = None):
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, value: "TextNode") -> bool:
        if not isinstance(value, TextNode):
            return NotImplemented
        return (
            self.text == value.text
            and self.text_type == value.text_type
            and self.url == value.url
        )

    def __repr__(self) -> str:
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"

def text_node_to_html_node(text_node: TextNode) -> LeafNode:
    if text_node.text_type not in TextType:
        raise Exception("not a valid text type")

    if text_node.text_type.value == "text":
        return LeafNode(tag=None, value=text_node.text)

    if text_node.text_type.value == "bold":
        return LeafNode(tag="b", value=text_node.text)

    if text_node.text_type.value == "italic":
        return LeafNode(tag="i", value=text_node.text)

    if text_node.text_type.value == "code":
        return LeafNode(tag="code", value=text_node.text)

    if text_node.text_type.value == "links":
        return LeafNode(tag="a", value=text_node.text, props={"href": text_node.url})

    if text_node.text_type.value == "images":
        props = {}
        props["src"] = text_node.url
        props["alt"] = text_node.text
        return LeafNode(tag="img", value="", props=props)
