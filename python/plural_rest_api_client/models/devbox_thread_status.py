from enum import StrEnum


class DevboxThreadStatus(StrEnum):
    ACTIVE = "active"
    CLOSED = "closed"
    DELETED = "deleted"
    WAITING = "waiting"

    def __str__(self) -> str:
        return str(self.value)
