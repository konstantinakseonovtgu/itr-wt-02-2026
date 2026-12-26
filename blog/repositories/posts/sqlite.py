import sqlite3

from blog.post import Post
from blog.repositories.posts.interface import PostsRepository


class SqlitePostsRepository(PostsRepository):
    def __init__(self, connection: sqlite3.Connection) -> None:
        self._connection = connection

    def save(self, post: Post) -> None:
        self._connection.execute(
            "INSERT INTO posts (uuid, user_uuid, title, text) "
            "VALUES (:uuid, :user_uuid, :title, :text)",
            {
                "uuid": str(post.uuid),
                "user_uuid": str(post.user_uuid),
                "title": post.title,
                "text": post.text,
            },
        )
        self._connection.commit()
