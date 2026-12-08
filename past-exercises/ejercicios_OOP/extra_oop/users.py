"""Exercise 2 — User: abstraction with an abstract base class.

User defines the contract (get_role, has_permission). AdminUser and
RegularUser decide how to fulfil it, so code that receives "a user" never
needs to ask which kind it is.
"""

from abc import ABC, abstractmethod


class User(ABC):
    """Contract that every kind of user must implement."""

    def __init__(self, name: str) -> None:
        if not isinstance(name, str) or not name.strip():
            raise ValueError("name must be a non-empty string.")
        self._name = name.strip()

    @property
    def name(self) -> str:
        return self._name

    @abstractmethod
    def get_role(self) -> str:
        """Return the role name of this user."""

    @abstractmethod
    def has_permission(self, permission: str) -> bool:
        """Return True if this user is allowed to perform `permission`."""

    def __repr__(self) -> str:
        return f"{type(self).__name__}(name={self._name!r})"


class AdminUser(User):
    """An administrator is allowed to do everything."""

    def get_role(self) -> str:
        return "admin"

    def has_permission(self, permission: str) -> bool:
        return True


class RegularUser(User):
    """A regular user only has the permissions listed in PERMISSIONS."""

    PERMISSIONS = frozenset({"read"})

    def get_role(self) -> str:
        return "regular"

    def has_permission(self, permission: str) -> bool:
        return permission in self.PERMISSIONS


if __name__ == "__main__":
    user1 = AdminUser("Carlos")
    user2 = RegularUser("Andrea")

    print(user1.has_permission("delete"))  # True
    print(user2.has_permission("delete"))  # False

    users: list[User] = [user1, user2]
    for user in users:
        print(f"{user.name} ({user.get_role()}) "
              f"can read: {user.has_permission('read')}")

    try:
        User("Nobody")
    except TypeError as error:
        print(f"Rejected: {error}")
