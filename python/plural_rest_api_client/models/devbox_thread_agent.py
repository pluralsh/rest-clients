from enum import StrEnum


class DevboxThreadAgent(StrEnum):
    AGY = "agy"
    CLAUDE = "claude"
    CODEX = "codex"
    GEMINI = "gemini"
    OPENCODE = "opencode"
    PI = "pi"

    def __str__(self) -> str:
        return str(self.value)
