from enum import Enum


class MissionCountCriteria(Enum):
    SUCCESS = 1
    FAIL = 2
    PENDING = 3


success_statuses = ["true", "ok", "completado", "exitoso", "success"]
fail_statuses = ["false", "fail", "fallido", "error", "failed"]
pending_statuses = ["pending", "pendiente"]
statuses = {
    MissionCountCriteria.SUCCESS: success_statuses,
    MissionCountCriteria.FAIL: fail_statuses,
    MissionCountCriteria.PENDING: pending_statuses,
}


def get_mission_count(missions, criteria: MissionCountCriteria = None):
    """Returns the count of missions based on the given criteria and the rate of total missions."""
    """If criteria is None, returns total count and rate as 1.0."""

    total_count = len(missions) if missions else 0

    if criteria is None:
        return (total_count, 100.0)

    count = sum(
        1
        for mission in missions
        if mission.status and mission.status.lower() in statuses[criteria]
    )

    return (count, count / total_count * 100)
