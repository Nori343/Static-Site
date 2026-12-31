from textnode import TextNode, TextType
from copy_contents import copy_folder
from generate import generate_page, generate_pages_recursive


def main():
    copy_folder("static", "public")
    generate_pages_recursive("content", "template.html", "public")


if __name__ == "__main__":
    main()
