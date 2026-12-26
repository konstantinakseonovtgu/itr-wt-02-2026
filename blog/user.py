import hashlib
import hmac
from dataclasses import dataclass, field

from blog.uuid import UUID
from blog.person.name import Name

@dataclass(frozen=True)
class User:
    uuid: UUID
    username: str
    hashed_password: str = field(repr=False)
    name: Name

    @staticmethod
    def _hash(password: str, uuid: UUID) -> str:
        # Соль — UUID пользователя: одинаковые пароли дают разные хеши.
        # В реальных проектах используют bcrypt/argon2 или hashlib.scrypt.
        return hashlib.sha256(f"{uuid}{password}".encode()).hexdigest()

    @classmethod
    def create_from(cls, username: str, password: str, name: Name) -> "User":
        uuid = UUID.random()
        return cls(uuid, username, cls._hash(password, uuid), name)

    def check_password(self, password: str) -> bool:
        return hmac.compare_digest(self.hashed_password, self._hash(password, self.uuid))

    def __str__(self) -> str:
        return f"Пользователь {self.username}: {self.name}"
