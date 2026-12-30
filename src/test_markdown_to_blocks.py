import unittest
from markdown_to_blocks import markdown_to_blocks, block_to_block_type, BlockType, markdown_to_html_node, extract_title

class Test_markdown_to_block(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_block_to_block_type(self):
        md = """
### This is a heading

This is **bolded** paragraph

```
eq = 10
```

> This is a quote

- This is a list
- with items

1. this is a
2. ordered list
3. in numbers
"""
        blocks = markdown_to_blocks(md)
        block_type = []

        for block in blocks:
            block_type.append(block_to_block_type(block))

        self.assertEqual(
            block_type,
            [
                BlockType.HEADING,
                BlockType.PARAGRAPH,
                BlockType.CODE,
                BlockType.QUOTE,
                BlockType.UNORDERED_LIST,
                BlockType.ORDERED_LIST
            ]
        )

    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_headings(self):
        md = """
# Heading one

### Heading **three**
"""
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><h1>Heading one</h1><h3>Heading <b>three</b></h3></div>",
        )

    def test_quote(self):
        md = """
> A wise bear
> once said _something_
"""
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><blockquote>A wise bear once said <i>something</i></blockquote></div>",
        )

    def test_unordered_list(self):
        md = """
- Apples
- **Bananas**
- Cherries
"""
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><ul><li>Apples</li><li><b>Bananas</b></li><li>Cherries</li></ul></div>",
        )

    def test_ordered_list(self):
        md = """
1. First
2. Second with `code`
3. Third
"""
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><ol><li>First</li><li>Second with <code>code</code></li><li>Third</li></ol></div>",
        )

    def test_mixed_document(self):
        md = """
## Shopping

Buy these:

- Milk
- Eggs
"""
        node = markdown_to_html_node(md)
        self.assertEqual(
            node.to_html(),
            "<div><h2>Shopping</h2><p>Buy these:</p><ul><li>Milk</li><li>Eggs</li></ul></div>",
        )

    def test_h1_header(self):
        md = """
Bring a map.\n# Trail Guide \nPack lunch.
"""
        title = extract_title(md)
        self.assertEqual(title, "Trail Guide")

if __name__ == "__main__":
    unittest.main()

