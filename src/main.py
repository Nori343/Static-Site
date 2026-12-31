from textnode import TextNode, TextType
from copy_contents import copy_folder
from generate import generate_page, generate_pages_recursive
import sys

def main():
    basepath = sys.argv[1]
    if not basepath:
        basepath = "/"
    copy_folder("static", "docs")
    generate_pages_recursive("content", "template.html", "docs", basepath)


if __name__ == "__main__":
    main()
