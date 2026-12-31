from htmlnode import HTMLNode, ParentNode, LeafNode
from delimiter import text_to_textnodes
from textnode import TextNode, TextType, text_node_to_html_node
from enum import Enum

def markdown_to_blocks(text:str):
    lines = text.split("\n\n")
    cleaned = []
    for line in lines:
        line = line.strip()
        if line:
            cleaned.append(line)
    return cleaned


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

def block_to_block_type(text:str):
    lines = text.splitlines()
    if text.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### ")):
        return BlockType.HEADING
    if text.startswith("```\n") and text.endswith("\n```"):
        return BlockType.CODE
    quote = True
    unordered = True
    ordered = True
    for i, line in enumerate(lines, start=1):
        if not line.startswith(">"):
            quote = False
        if not line.startswith("- "):
            unordered = False
        if not line.startswith(f"{i}. "):
            ordered = False
    if quote:
        return BlockType.QUOTE
    if unordered:
        return BlockType.UNORDERED_LIST
    if ordered:
        return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH


def markdown_to_html_node(text:str) -> ParentNode:
    document = ParentNode(tag="div", children=[], props=None)
    blocks = markdown_to_blocks(text)
    block_list = []
    for block in blocks:
        type = block_to_block_type(block)
        if type == BlockType.PARAGRAPH:
            block = clean_paragraphs(block)
            internal_node = ParentNode(tag=type_to_tag(type, block), children=[])
            internal_node.children = text_to_children(block)
            block_list.extend([internal_node])
            continue
        if type == BlockType.CODE:
            clean = block[4:-3]
            new_node = TextNode(clean, TextType.CODE_TEXT)
            new_html_node = ParentNode(tag="pre", children=[])
            new_child = text_node_to_html_node(new_node)
            new_html_node.children = [new_child]
            block_list.extend([new_html_node])
            continue
        if type == BlockType.ORDERED_LIST:
            new_html_node = ParentNode(tag=type_to_tag(type, block), children=[])
            lines = block.splitlines()
            for line in lines:
                index = line.find(" ")
                line = line[index+1:]
                list_parent = ParentNode(tag="li", children=[])
                list_parent.children = text_to_children(line)
                new_html_node.children.append(list_parent)
            block_list.extend([new_html_node])
            continue
        if type == BlockType.UNORDERED_LIST:
            new_html_node = ParentNode(tag=type_to_tag(type, block), children=[])
            lines = block.splitlines()
            for line in lines:
                line = line[2:]
                list_parent = ParentNode(tag="li", children=[])
                list_parent.children = text_to_children(line)
                new_html_node.children.append(list_parent)
            block_list.extend([new_html_node])
            continue
        if type == BlockType.HEADING:
            new_html_node = ParentNode(tag=type_to_tag(type, block), children=[])
            index = int(type_to_tag(type, block)[1])+1
            new_html_node.children = text_to_children(block[index:])
            block_list.extend([new_html_node])
            continue
        if type == BlockType.QUOTE:
            block = block.splitlines()
            block = [line[1:].strip() for line in block]
            block = " ".join(block)
            internal_node = ParentNode(tag=type_to_tag(type, block), children=[])
            internal_node.children = text_to_children(block)
            block_list.extend([internal_node])
            continue
    document.children = block_list
    return document



def text_to_children(text:str)->list[HTMLNode]:
    text_nodes = text_to_textnodes(text)
    result = []
    for node in text_nodes:
        new_html = text_node_to_html_node(node)
        result.append(new_html)
    return result

def clean_paragraphs(block:str):
    blocks = block.split("\n")
    block = " ".join(blocks)
    return block

def type_to_tag(type: BlockType, block: str):
    if type == BlockType.CODE:
        return "code"
    if type == BlockType.PARAGRAPH:
        return "p"
    if type == BlockType.ORDERED_LIST:
        return "ol"
    if type == BlockType.UNORDERED_LIST:
        return "ul"
    if type == BlockType.HEADING:
        if block.startswith("# "):
            return "h1"
        if block.startswith("## "):
           return "h2"
        if block.startswith("### "):
           return "h3"
        if block.startswith("#### "):
           return "h4"
        if block.startswith("##### "):
           return "h5"
        if block.startswith("###### "):
            return "h6"
    if type == BlockType.QUOTE:
        return "blockquote"
    return "error"
