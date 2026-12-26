import inspect
import typing

from blog.post import Post
from blog.uuid import UUID

post = Post(UUID.random(), UUID.random(), "Заголовок", "некоторый текст")

print(post)

print(UUID(None))
