from enum import StrEnum


class DevboxThreadForegroundState(StrEnum):
    IDLE = "idle"
    REQUIRES_ACTION = "requires_action"
    RUNNING = "running"

    def __str__(self) -> str:
        return str(self.value)
