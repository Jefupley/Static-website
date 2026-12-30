import unittest
from textnode import TextNode, TextType
from split_delimiter import split_nodes_delimiter, text_to_textnodes

class Test_split_delimiter(unittest.TestCase):
    def test_single_text(self):
        node = TextNode("This is a **text** node", TextType.TEXT)
        new_node = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertEqual(new_node, [
            TextNode("This is a ", TextType.TEXT),
            TextNode("text", TextType.BOLD),
            TextNode(" node", TextType.TEXT)
            ])

    def test_multiple_text(self):
        node_1 = TextNode("This is a **text** node", TextType.TEXT)
        node_2 = TextNode("`This` is a text node", TextType.TEXT)
        node_3 = TextNode("This is a text _node_", TextType.TEXT)
        full_node = [node_1, node_2, node_3]
        new_node_1 = split_nodes_delimiter(full_node, "**", TextType.BOLD)
        new_node_2 = split_nodes_delimiter(new_node_1, "`", TextType.CODE)
        new_node_3 = split_nodes_delimiter(new_node_2, "_", TextType.ITALIC)
        self.assertEqual(new_node_3, [
            TextNode("This is a ", TextType.TEXT),
            TextNode("text", TextType.BOLD),
            TextNode(" node", TextType.TEXT),
            TextNode("This", TextType.CODE),
            TextNode(" is a text node", TextType.TEXT),
            TextNode("This is a text ", TextType.TEXT),
            TextNode("node", TextType.ITALIC),
            ])

    def test_non_text(self):
        node = TextNode("This is a **text** node", TextType.BOLD)
        new_node = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertEqual(new_node, [node])

    def test_unbalanced(self):
        node = TextNode("This is a **text node", TextType.TEXT)
        with self.assertRaises(ValueError):
            split_nodes_delimiter([node], "**", TextType.BOLD)

    def test_split_all(self):
        text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        new_node = text_to_textnodes(text)
        self.assertEqual([
            TextNode("This is ", TextType.TEXT),
            TextNode("text", TextType.BOLD),
            TextNode(" with an ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" word and a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" and an ", TextType.TEXT),
            TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
            TextNode(" and a ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://boot.dev"),
            ]
            , new_node)
