from typing import Optional, List, Dict

class HTMLNode:
    def __init__(
            self,
            tag: Optional[str]=None,
            value: Optional[str]=None,
            children: Optional[List["HTMLNode"]]=None,
            props: Optional[Dict[str, str]]=None
     ):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError("to_html method not implemented")

    def props_to_html(self) -> str:
        if not self.props:
            return ""
        output_html = "" 
        for key, val in self.props.items():
            output_html += f' {key}="{val}"'
        return output_html


    def __repr__(self) -> str:
        return f"Tag - {self.tag!r}, Value - {self.value!r}, children - {self.children}, props - {self.props}"

