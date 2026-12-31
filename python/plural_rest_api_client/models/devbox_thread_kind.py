from enum import StrEnum


class DevboxThreadKind(StrEnum):
    SUBAGENT = "subagent"
    THREAD = "thread"

    def __str__(self) -> str:
        return str(self.value)
