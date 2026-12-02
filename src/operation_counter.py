from dataclasses import dataclass


@dataclass
class StepCounter:
    """Counts deterministic operations such as loop iterations or comparisons."""

    steps: int = 0

    def tick(self, count: int = 1) -> None:
        self.steps += count

    def reset(self) -> None:
        self.steps = 0
