from textnode import TextNode, TextType
from inline_markdown import split_nodes_image, split_nodes_link

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    result = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            result.append(node)
            continue

        texts = node.text.split(delimiter)

        if len(texts) % 2 == 0:
            raise ValueError(f'Inbalanced "{delimiter}"')

        for i, text in enumerate(texts):
            if not text:
                continue

            if i % 2:
                result.append(TextNode(text, text_type))
            else:
                result.append(TextNode(text, TextType.TEXT))

    return result

def text_to_textnodes(text: str) -> list[TextNode]:
    split_bold = split_nodes_delimiter([TextNode(text, TextType.TEXT)], "**", TextType.BOLD)
    split_italic = split_nodes_delimiter(split_bold, "_", TextType.ITALIC)
    split_code = split_nodes_delimiter(split_italic, "`", TextType.CODE)
    split_image = split_nodes_image(split_code)
    split_link = split_nodes_link(split_image)

    return split_link
