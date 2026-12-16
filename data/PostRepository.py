"""Persistence of blog posts in a JSON file."""

import json
from dataclasses import asdict
from pathlib import Path

from data.BlogPost import BlogPost


class PostRepository:
    """Read and manage blog posts stored in a JSON file."""

    def __init__(self, path: Path):
        """Create a repository.

        Args:
            path: Location of the JSON file.
        """
        self.path = path

    def get_all(self) -> list[BlogPost]:
        """Return all stored posts.

        Returns:
            The posts in file order, or an empty list if the file
            does not exist yet.
        """
        if not self.path.exists():
            return []
        with self.path.open(encoding="utf-8") as f:
            return [BlogPost(**d) for d in json.load(f)]

    def get_by_id(self, post_id: int) -> BlogPost | None:
        """Return the post with the given ID.

        Args:
            post_id: ID of the post to look up.

        Returns:
            The post, or None if the ID does not exist.
        """
        for post in self.get_all():
            if post.id == post_id:
                return post
        return None

    def add(self, author: str, title: str, content: str) -> BlogPost:
        """Create a post with a new ID and save it.

        Args:
            author: Name of the author.
            title: Title of the post.
            content: Text of the post.

        Returns:
            The newly created post.
        """
        posts = self.get_all()
        # max() + 1 instead of len() + 1,
        # so IDs stay unique after deletions.
        new_id = max((p.id for p in posts), default=0) + 1
        post = BlogPost(new_id, author, title, content)
        posts.append(post)
        self._save(posts)
        return post

    def update(
        self, post_id: int, author: str, title: str, content: str
    ) -> bool:
        """Overwrite author, title and content of an existing post.

        The ID stays the same.

        Args:
            post_id: ID of the post to change.
            author: New name of the author.
            title: New title of the post.
            content: New text of the post.

        Returns:
            True if the post was updated, False if the ID does not
            exist.
        """
        posts = self.get_all()
        for post in posts:
            if post.id == post_id:
                post.author = author
                post.title = title
                post.content = content
                self._save(posts)
                return True
        return False

    def delete(self, post_id: int) -> bool:
        """Delete the post with the given ID.

        Args:
            post_id: ID of the post to delete.

        Returns:
            True if a post was deleted, False if the ID does not exist.
        """
        posts = self.get_all()
        remaining = [p for p in posts if p.id != post_id]
        if len(remaining) == len(posts):
            return False
        self._save(remaining)
        return True

    def _save(self, posts: list[BlogPost]) -> None:
        """Write all posts to the JSON file, replacing its content."""
        with self.path.open("w", encoding="utf-8") as f:
            json.dump(posts, f, default=asdict, indent=2, ensure_ascii=False)