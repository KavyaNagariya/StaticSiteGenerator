from htmlnode import HTMLNode
from typing import Optional, Dict, List

class ParentNode(HTMLNode):
    def __init__(
            self,
            tag: str,
            children: List["HTMLNode"]=None,
            props: Optional[Dict[str, str]]=None
            ):
        super().__init__(tag=tag, value=None, children=children, props=props)

    def to_html(self):
        if not self.tag:
            raise ValueError("Tag is required for the Parent Node")
        if not self.children:
            raise ValueError("Children is missing in the Parent Node")
        return f"<{self.tag}{self.props_to_html()}>{''.join(child.to_html() for child in self.children)}</{self.tag}>"
 
