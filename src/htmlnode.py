

class HTMLNode():
    def __init__(self, tag:str | None = None, value: str | None = None, children: list["HTMLNode"] | None = None, props: dict | None = None) -> None:
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self) -> str:
        raise NotImplementedError

    def props_to_html(self):
        if self.props is None:
            return ""
        result = ""
        for key, val in self.props.items():
            result += f' {key}="{val}"'
        return result

    def __repr__(self) -> str:
        return f"tag: {self.tag}, value: {self.value}, children: {self.children}, props: {self.props}"


class LeafNode(HTMLNode):
    def __init__(self, tag: str, value: str, props: dict | None = None) -> None:
        super().__init__(tag=tag, value=value, props=props)

    def to_html(self) -> str:
        if self.value is None:
            raise ValueError("no value for leaf")
        if not self.tag:
            return self.value
        left = f"<{self.tag}"
        right = f"</{self.tag}>"
        props = f"{self.props_to_html()}>"
        val = f"{self.value}"
        return (left+props+val+right)

    def __repr__(self) -> str:
        return  f"tag: {self.tag}, value: {self.value}, props: {self.props}"


class ParentNode(HTMLNode):
    def __init__(self, tag: str, children: list["HTMLNode"], props: dict | None = None) -> None:
        super().__init__(tag=tag, children=children, props=props)

    def to_html(self) -> str:
        if not self.tag:
            raise ValueError("no tag for parent")
        if not self.children:
            raise ValueError("no children for parent")
        first = f"<{self.tag}{self.props_to_html()}>"
        last = f"</{self.tag}>"
        mid = ""
        for child in self.children:
            mid += child.to_html()
        return first+mid+last
