import re
from textnode import TextNode, TextType

image_pattern = r"!\[([^\[\]]*)\]\(([^\(\)]*)\)"

link_pattern = r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)"

def extract_markdown_images(text: str) -> list[tuple]:
    matches = re.findall(image_pattern, text)

    return matches


def extract_markdown_links(text: str) -> list[tuple]:
    matches = re.findall(link_pattern, text)

    return matches

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        full_text = node.text
        extract = extract_markdown_images(node.text)

        for alt, link in extract:
            before, after = full_text.split(f"![{alt}]({link})", 1)
            if before:
                new_nodes.append(TextNode(before, TextType.TEXT))
            new_nodes.append(TextNode(alt, TextType.IMAGE, link))
            full_text = after

        if full_text:
            new_nodes.append(TextNode(full_text, TextType.TEXT))

    return new_nodes

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        full_text = node.text
        extract = extract_markdown_links(node.text)

        for anchor, link in extract:
            before, after = full_text.split(f"[{anchor}]({link})", 1)
            if before:
                new_nodes.append(TextNode(before, TextType.TEXT))
            new_nodes.append(TextNode(anchor, TextType.LINK, link))
            full_text = after

        if full_text:
            new_nodes.append(TextNode(full_text, TextType.TEXT))

    return new_nodes
