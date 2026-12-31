from enum import StrEnum


class AgentRunRunnerType(StrEnum):
    DEVBOX = "devbox"
    KUBERNETES = "kubernetes"

    def __str__(self) -> str:
        return str(self.value)
