from abc import ABC, abstractmethod

from blog.post import Post


class PostsRepository(ABC):
    @abstractmethod
    def save(self, post: Post) -> None: ...
