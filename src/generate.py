from markdown_blocks import markdown_to_html_node, markdown_to_blocks
from markdown_blocks import markdown_to_html_node
from htmlnode import HTMLNode
from copy_contents import copy_folder
import os

def extract_title(markdown:str) -> str:
    lines = markdown.splitlines()
    for line in lines:
        if line.startswith("# "):
            return line[2:]
    raise Exception("no h1 in markdown")


def generate_page(from_path:str, template_path:str, dest_path: str):
    directory = os.path.dirname(dest_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    print(f"generating page from path: {from_path} to dest path: {dest_path}")
    with open(from_path, "r") as f:
        markdown = f.read()
    with open(template_path, "r") as f:
        template = f.read()

    html_str = markdown_to_html_node(markdown).to_html()
    title = extract_title(markdown)
    template = template.replace("{{ Title }}", title).replace("{{ Content }}", html_str)

    print(template)

    with open(dest_path, "w") as f:
        f.write(template)
