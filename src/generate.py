import pathlib

from markdown_blocks import markdown_to_html_node, markdown_to_blocks
from markdown_blocks import markdown_to_html_node
from htmlnode import HTMLNode
from copy_contents import copy_folder
import os
from pathlib import Path

def extract_title(markdown:str) -> str:
    lines = markdown.splitlines()
    for line in lines:
        if line.startswith("# "):
            return line[2:]
    raise Exception("no h1 in markdown")


def generate_page(from_path:str, template_path:str, dest_path: str, basepath: str):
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
    template = template.replace("{{ Title }}", title).replace("{{ Content }}", html_str).replace('href="/', f'href="{basepath}').replace('src="/', f'src="{basepath}')
    with open(dest_path, "w") as f:
        f.write(template)

def generate_pages_recursive(dir_path_content: str, template_path:str, dest_dir_path: str, basepath:str) -> None:
    print(f"generating page from path directory: {dir_path_content} to dest path directory: {dest_dir_path}")
    internals = os.listdir(dir_path_content)
    for internal in internals:
        path1 = os.path.join(dir_path_content, internal)
        path2 = os.path.join(dest_dir_path, internal)
        if os.path.isdir(path1):
            generate_pages_recursive(path1, template_path, path2, basepath)
        else:
            path2  = Path(path2)
            path2 = path2.with_suffix(".html")
            path2 = str(path2)
            generate_page(path1, template_path, path2, basepath)
