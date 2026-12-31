from textnode import TextNode, TextType
import re
from enum import Enum

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    result = []
    matches = {"`": TextType.CODE_TEXT, "_":TextType.ITALIC_TEXT, "**":TextType.BOLD_TEXT}
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            result.append(node)
            continue
        if delimiter not in ["`", "_", "**"]:
            raise Exception("invalid delimiter type")
        new_strings = node.text.split(delimiter)
        if len(new_strings) % 2 == 0:
            raise ValueError(f"Unclosed delimiter: {delimiter!r}")
        for i, part in enumerate(new_strings):
            if not part:
                continue
            part_type = TextType.TEXT if i % 2 == 0 else text_type
            result.append(TextNode(part, part_type))
    return result


def extract_markdown_images(text:str) -> list[tuple[str, str]]:
    return re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)


def extract_markdown_links(text:str) -> list[tuple[str, str]]:
    return re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

def split_nodes_image(old_nodes: list[TextNode]):
    result = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            result.append(node)
            continue
        chunks = extract_markdown_images(node.text)
        remaining = node.text
        for chunk in chunks:
            before, remaining = remaining.split(f"![{chunk[0]}]({chunk[1]})", 1)
            if before:
                result.append(TextNode(before, TextType.TEXT))
            result.append(TextNode(chunk[0], TextType.IMAGES, chunk[1]))

        if remaining:
            result.append(TextNode(remaining, TextType.TEXT))
    return result


def split_nodes_links(old_nodes: list[TextNode]):
    result = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            result.append(node)
            continue
        chunks = extract_markdown_links(node.text)
        remaining = node.text
        for chunk in chunks:
            before, remaining = remaining.split(f"[{chunk[0]}]({chunk[1]})", 1)
            if before:
                result.append(TextNode(before, TextType.TEXT))
            result.append(TextNode(chunk[0], TextType.LINKS, chunk[1]))

        if remaining:
            result.append(TextNode(remaining, TextType.TEXT))
    return result



def text_to_textnodes(text:str) -> list[TextNode]:
    one = split_nodes_delimiter([TextNode(text, TextType.TEXT)], "`", TextType.CODE_TEXT)
    two = split_nodes_delimiter(one, "_", TextType.ITALIC_TEXT)
    three = split_nodes_delimiter(two, "**", TextType.BOLD_TEXT)
    four = split_nodes_image(three)
    five = split_nodes_links(four)
    return five
