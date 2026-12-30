import sys
from gencontent import generate_pages_recursive
from copystatic import copy_static_website

def main():
    basepath = "/"
    if len(sys.argv) > 1:
        basepath = sys.argv[1]

    copy_static_website("static", "docs")
    generate_pages_recursive("content", "template.html", "docs", basepath)

main()
