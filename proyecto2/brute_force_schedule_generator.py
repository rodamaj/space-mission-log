from itertools import product
from schedule_generator import ScheduleGenerator
from schedule import Schedule
import schedule_scorer as scorer
from typing import override


class BruteForceScheduleGenerator(ScheduleGenerator):

    @override
    def generate_schedule(self, courses, time_preference):
        # verificar que todos los cursos tengan grupos
        for course in courses:
            if not course.groups:
                return None

        groups_per_course = [course.groups for course in courses]

        best_schedule = None
        best_score = float("inf")

        # fuerza bruta
        for combination in product(
            *groups_per_course
        ):  # todas las combinaciones de grupos
            schedule = Schedule()
            valid = True

            # intentar armar el horario
            for group in combination:
                if not schedule.add_group(group):
                    valid = False
                    break

            if not valid:
                continue

            # evaluar este horario
            score = scorer.score_schedule(schedule, time_preference)

            # quedarse con el mejor
            if score < best_score:
                best_score = score
                best_schedule = schedule

        return best_schedule
