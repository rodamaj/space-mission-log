from schedule_scorer import score_schedule
from schedule_generator import ScheduleGenerator
from math import exp
import random
from copy import deepcopy

COOLING_RATE = 0.95
COOLING_STAGES = 100
INITIAL_TEMPERATURE = 1000
ITERATIONS = 100


class SimulatedAnnealingScheduleGenerator(ScheduleGenerator):

    def generate_schedule(self, courses, time_preference, initial_schedule):
        best_schedule = initial_schedule
        best_score = score_schedule(initial_schedule, time_preference)
        current_temperature = INITIAL_TEMPERATURE

        for _ in range(COOLING_STAGES):
            for _ in range(ITERATIONS):
                # generar vecino
                neighbor_schedule = self._generate_neighbor(best_schedule, courses)

                if neighbor_schedule == best_schedule:
                    print("WHATTTTT")

                if neighbor_schedule is None:
                    continue

                neighbor_score = score_schedule(neighbor_schedule, time_preference)
                score_diff = best_score - neighbor_score

                if score_diff >= 0:
                    # mejor solución encontrada
                    best_schedule = neighbor_schedule
                    best_score = neighbor_score
                else:
                    # aceptar con cierta probabilidad
                    acceptance_probability = exp(score_diff / current_temperature)
                    if random.random() < acceptance_probability:
                        best_schedule = neighbor_schedule
                        best_score = neighbor_score

            current_temperature *= COOLING_RATE

        return best_schedule

    def _generate_neighbor(self, schedule, courses):
        neighbor = deepcopy(schedule)  # copiar el horario actual

        # seleccionar un curso aleatorio para modificar
        course_to_modify = random.choice(courses)
        if not course_to_modify.groups:
            return None

        # eliminar el grupo actual del curso seleccionado
        current_group = schedule.get_group_for_course(course_to_modify.code)
        if current_group:
            neighbor.remove_group(current_group)

        # seleccionar un nuevo grupo aleatorio para el curso
        new_group = random.choice(course_to_modify.groups)
        if current_group == new_group or not neighbor.add_group(new_group):
            return None

        return neighbor
