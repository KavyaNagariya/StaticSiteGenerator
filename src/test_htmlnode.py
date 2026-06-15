import unittest
from htmlnode import HTMLNode

class TestTextNode(unittest.TestCase):
    def test_props_to_html_single(self):
        node = HTMLNode(tag="a", props={"href": "https://google.com"})
        self.assertEqual(node.props_to_html(), ' href="https://google.com"')

    def test_props_to_html_multiple(self):
        node = HTMLNode(tag="div", props={"class": "main-container", "id": "ghost-div"})
        self.assertEqual(node.props_to_html(), ' class="main-container" id="ghost-div"')

    def test_values_initialize_correctly(self):
        node = HTMLNode(tag="h1", value="Title Text")
        self.assertEqual(node.tag, "h1")
        self.assertEqual(node.value, "Title Text")
        self.assertIsNone(node.children)
        self.assertIsNone(node.props)

    def test_to_html_raises_error(self):
        node = HTMLNode()
        with self.assertRaises(NotImplementedError):
            node.to_html()


if __name__ == "__main__":
    unittest.main()

