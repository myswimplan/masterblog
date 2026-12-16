import json
from dataclasses import asdict
from pathlib import Path

from data.BlogPost import BlogPost


class BlogPostRepository:
    def __init__(self, path: Path):
        self.path = path

    def get_all(self) -> list[BlogPost]:
        if not self.path.exists():
            return []
        with self.path.open(encoding="utf-8") as f:
            return [BlogPost(**d) for d in json.load(f)]

    def add(self, author: str, title: str, content: str) -> BlogPost:
        posts = self.get_all()
        new_id = max((p.id for p in posts), default=0) + 1
        post = BlogPost(new_id, author, title, content)
        posts.append(post)
        self._save(posts)
        return post

    def delete(self, post_id: int) -> bool:
        posts = self.get_all()
        remaining = [p for p in posts if p.id != post_id]
        if len(remaining) == len(posts):
            return False
        self._save(remaining)
        return True

    def _save(self, posts: list[BlogPost]) -> None:
        with self.path.open("w", encoding="utf-8") as f:
            json.dump(posts, f, default=asdict, indent=2, ensure_ascii=False)