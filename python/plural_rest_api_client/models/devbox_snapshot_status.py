from enum import StrEnum


class DevboxSnapshotStatus(StrEnum):
    DELETING = "deleting"
    FAILED = "failed"
    PENDING = "pending"
    READY = "ready"

    def __str__(self) -> str:
        return str(self.value)
