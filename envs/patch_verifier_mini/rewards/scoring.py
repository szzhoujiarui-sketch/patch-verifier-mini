from __future__ import annotations

from dataclasses import dataclass



@dataclass(frozen=True)
class ScoreComponent:
    name: str
    passed: bool
    weight: float
    reason: str

    def to_dict(self) -> dict[str, object]:
        return {
            "name": self.name,
            "passed": self.passed,
            "weight": self.weight,
            "reason": self.reason,
        }


def aggregate_score(components: list[ScoreComponent]) -> float:
    total = sum(component.weight for component in components)
    if total == 0:
        return 0.0
    earned = sum(component.weight for component in components if component.passed)
    return round(earned / total, 4)
