from dataclasses import dataclass


@dataclass
class BlogPost:
    id: int
    author: str
    title: str
    content: str