import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode


class TestHTMLNode(unittest.TestCase):
    def test_is_none(self):
        node = HTMLNode()
        self.assertIsNone(node.tag)
        self.assertIsNone(node.value)
        self.assertIsNone(node.children)
        self.assertIsNone(node.props)

    def test_string(self):
        test = "test"
        node = HTMLNode("test", "test", None, "test")
        self.assertEqual(node.tag, test)
        self.assertEqual(node.value, test)
        self.assertEqual(node.props, test)

    def test_list(self):
        child1 = HTMLNode("p", "First paragraph")
        child2 = HTMLNode("a", "Click here", None, {"href": "https://www.google.com"})

        parent = HTMLNode("div", None, [child1, child2])

        self.assertNotEqual(parent.children, None)

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_b(self):
        node = LeafNode("b", "Hello, world!")
        self.assertEqual(node.to_html(), "<b>Hello, world!</b>")

    def test_leaf_to_html_props(self):
        node = LeafNode("a", "Hello, world!", {"href": "https://www.helloworld.com"})
        self.assertEqual(node.to_html(), '<a href="https://www.helloworld.com">Hello, world!</a>')

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_many_children(self):
        child_node_1 = LeafNode("span", "child")
        child_node_2 = LeafNode(None, "child")
        child_node_3 = LeafNode("b", "child")
        child_node_4 = LeafNode("i", "child")
        parent_node = ParentNode("div", [child_node_1, child_node_2, child_node_3, child_node_4])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span>child<b>child</b><i>child</i></div>")

    def test_value_error(self):
        parent_node = ParentNode("div", None)
        self.assertRaises(ValueError, parent_node.to_html)

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )
if __name__ == "__main__":
    unittest.main()
