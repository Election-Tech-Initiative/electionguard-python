from threading import RLock
from typing import Any, ClassVar, Self


class Singleton:
    """A Singleton Class"""

    _instances: ClassVar[dict[type, "Singleton"]] = {}
    _lock: ClassVar[Any] = RLock()

    @classmethod
    def get_instance(cls) -> Self:
        """Get a static instance of the derived class."""
        instance = Singleton._instances.get(cls)
        if instance is None:
            with Singleton._lock:
                instance = Singleton._instances.get(cls)
                if instance is None:
                    created = cls()
                    instance = Singleton._instances.setdefault(cls, created)
        assert isinstance(instance, cls)
        return instance

    def __init__(self) -> None:
        """Share this instance. Subclasses call this once they are ready for use."""
        Singleton._instances.setdefault(type(self), self)
