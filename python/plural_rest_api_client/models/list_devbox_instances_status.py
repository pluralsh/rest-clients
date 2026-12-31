from enum import StrEnum


class ListDevboxInstancesStatus(StrEnum):
    CANCELLED = "cancelled"
    COMPLETED = "completed"
    FAILED = "failed"
    PENDING = "pending"
    PROVISIONING = "provisioning"
    RUNNING = "running"
    SNAPSHOTTING = "snapshotting"
    SUSPENDED = "suspended"

    def __str__(self) -> str:
        return str(self.value)
