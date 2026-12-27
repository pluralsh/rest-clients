from enum import StrEnum


class DevboxSnapshotFidelity(StrEnum):
    FILESYSTEM = "filesystem"
    MEMORY = "memory"

    def __str__(self) -> str:
        return str(self.value)
