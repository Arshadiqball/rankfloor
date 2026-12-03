"""decaycurve — unused memories lose rank on a visible half-life."""
from __future__ import annotations


def rank(base: float, days_unused: int, half_life: float) -> float:
    if base < 0:
        raise ValueError("base must be >= 0")
    if days_unused < 0:
        raise ValueError("days_unused must be >= 0")
    if half_life <= 0:
        raise ValueError("half_life must be positive")
    return base * (0.5 ** (days_unused / half_life))


def curve(base: float, half_life: float, days: int) -> list[dict]:
    if days < 1:
        raise ValueError("days must be >= 1")
    return [{"day": day, "rank": rank(base, day, half_life)} for day in range(days)]
