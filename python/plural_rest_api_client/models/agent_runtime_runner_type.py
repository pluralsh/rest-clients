from enum import StrEnum


class AgentRuntimeRunnerType(StrEnum):
    DEVBOX = "devbox"
    KUBERNETES = "kubernetes"

    def __str__(self) -> str:
        return str(self.value)
