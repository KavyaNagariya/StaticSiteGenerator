from htmlnode import HTMLNode
from typing import Optional, Dict

class LeafNode(HTMLNode):
    def __init__(
            self,
            tag: Optional[str]=None,
            value: Optional[str]=None,
            props: Optional[Dict[str, str]]=None
     ):
        super().__init__(tag=tag, value=value, children=None, props=props)

    def to_html(self):
        if not self.value:
            raise ValueError("All the nodes must have values")
        if not self.tag:
            return self.value

        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"
        
    def __repr__(self) -> str:
        return f"LeafNode({self.tag!r}, {self.value!r}, {self.props})"
