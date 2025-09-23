from dataclasses import dataclass
from datetime import date, time


@dataclass
class Mission:
    date: date
    time: time | None
    username: str
    mission_name: str  # also known as "description"
    objectives: list[str]  # also known as "goals"
    resources: list[str]
    status: str  # also known as "result"
    notes: str
    tags: list[str]  # also known as "hashtags"
    codes: list[str]
    urls: list[str]
    comments: list[str]
    coordinates: list[tuple[float, float]]  # (x, y)
