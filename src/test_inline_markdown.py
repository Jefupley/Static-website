import unittest
from inline_markdown import extract_markdown_images, extract_markdown_links, split_nodes_image, split_nodes_link
from textnode import TextNode, TextType

class test_extract_markdown(unittest.TestCase):
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
        )
        self.assertListEqual([("to boot dev", "https://www.boot.dev"),("to youtube", "https://www.youtube.com/@bootdotdev")], matches)

    def test_extract_markdown_empty(self):
        matches = extract_markdown_links(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([], matches)

    def test_split_nodes_image_no_image(self):
        new_node = split_nodes_image([TextNode("This is a normal text", TextType.TEXT)])
        self.assertListEqual([TextNode("This is a normal text", TextType.TEXT)], new_node)

    def test_split_nodes_image_start_image(self):
        new_node = split_nodes_image([TextNode("![image](https://i.imgur.com/zjjcJKZ.png) This is an image text", TextType.TEXT)])
        self.assertListEqual([
            TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
            TextNode(" This is an image text", TextType.TEXT),
            ], new_node)

    def test_split_nodes_image_end_image(self):
        new_node = split_nodes_image([TextNode("This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)", TextType.TEXT)])
        self.assertListEqual([
            TextNode("This is text with an ", TextType.TEXT),
            TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
            ], new_node)

    def test_split_nodes_image_two_image(self):
        new_node = split_nodes_image([TextNode("![image](https://i.imgur.com/zjjcJKZ.png) ![image](https://i.imgur.com/zjjcJKZ.png)", TextType.TEXT)])
        self.assertListEqual([
            TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
            TextNode(" ", TextType.TEXT),
            TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
            ], new_node)

    def test_split_nodes_link_no_link(self):
        new_node = split_nodes_link([TextNode("This is a normal text", TextType.TEXT)])
        self.assertListEqual([TextNode("This is a normal text", TextType.TEXT)], new_node)

    def test_split_nodes_link_start_link(self):
        new_node = split_nodes_link([TextNode("[to boot dev](https://www.boot.dev) This is an image text", TextType.TEXT)])
        self.assertListEqual([
            TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
            TextNode(" This is an image text", TextType.TEXT),
            ], new_node)

    def test_split_nodes_link_end_link(self):
        new_node = split_nodes_link([TextNode("This is text with an [to boot dev](https://www.boot.dev)", TextType.TEXT)])
        self.assertListEqual([
            TextNode("This is text with an ", TextType.TEXT),
            TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
            ], new_node)

    def test_split_nodes_link_two_link(self):
        new_node = split_nodes_link([TextNode("[to boot dev](https://www.boot.dev) [to boot dev](https://www.boot.dev)", TextType.TEXT)])
        self.assertListEqual([
            TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
            TextNode(" ", TextType.TEXT),
            TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
            ], new_node)

    def test_split_nodes_image_and_link(self):
        new_node_1 = split_nodes_image([TextNode("![image](https://i.imgur.com/zjjcJKZ.png) [to boot dev](https://www.boot.dev)", TextType.TEXT)])
        new_node_2 = split_nodes_link(new_node_1)
        self.assertListEqual([
            TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
            TextNode(" ", TextType.TEXT),
            TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
            ], new_node_2)
