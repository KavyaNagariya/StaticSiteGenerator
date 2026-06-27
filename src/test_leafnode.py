import unittest
from regex import extract_markdown_images 
from leafnode import LeafNode

class TestTextNode(unittest.TestCase):
    def test_leaf_to_html_p(self):
        """Test standard rendering of a paragraph leaf node."""
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_link(self):
        """Test rendering of a leaf node with attributes (props)."""
        node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertEqual(node.to_html(), '<a href="https://www.google.com">Click me!</a>')

    def test_leaf_to_html_raw_text(self):
        """Test that a node with no tag returns just the raw value text."""
        node = LeafNode(None, "This is just raw structural text.")
        self.assertEqual(node.to_html(), "This is just raw structural text.")

    def test_leaf_to_html_raises_value_error(self):
        """Test that omitting a value throws a clean ValueError exception."""
        node = LeafNode("span", None)
        with self.assertRaises(ValueError):
            node.to_html()

    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)")
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)
