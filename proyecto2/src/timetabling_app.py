import os
from brute_force_schedule_generator import (
    BruteForceScheduleGenerator as BruteForceGenerator,
)
from course_reader import load_courses_from_csv
from herustic_schedule_generator import HerusticScheduleGenerator
from random_schedule_generator import RandomScheduleGenerator
from simulated_annealing_schedule_generator import SimulatedAnnealingScheduleGenerator
from statistics_generator import display_statistics


class TimetablingApp:

    def run(self):
        print("Generador de Horarios Universitarios")
        print("-" * 60)

        print("Cargando cursos...")
        route = os.path.join(os.path.dirname(__file__), "../horarios.csv")
        all_courses = load_courses_from_csv(route)

        # sample setup for convenience
        # TODO: remove before handing in the assignment
        pref = "pm"
        courses = []
        course_ids = [
            "EG0125",
            "CI0111",
            "CI0112",
            "MA0292",
            "MA0293",
            "EG0124",
            "CI0113",
            # "CI0114",
            # "CI0130",
        ]
        for id in course_ids:
            if id not in all_courses.keys():
                print(f"Curso {id} no encontrado")
                return
            else:
                courses.append(all_courses[id])

        # while True:
        #     pref = input("Indique su preferencia de horario (am/pm): ").strip().lower()
        #     if pref in ["am", "pm"]:
        #         break
        #     print("Por favor ingresa 'am' o 'pm'")

        # courses = []
        # while True:
        #     course = (
        #         input(
        #             "Ingrese el código de un curso a agregar (sin guion) o 'done' sin comillas para terminar: "
        #         )
        #         .strip()
        #         .upper()
        #     )
        #     if course == "DONE":
        #         break
        #     elif course in all_courses.keys():
        #         courses.append(all_courses[course])
        #         print(f"Curso agregado: {all_courses[course].name}")
        #     else:
        #         print("Lo sentimos, el curso no está registrado.")

        print("\nBuscando el mejor horario...")
        best_schedule = BruteForceGenerator().generate_schedule(courses, pref)
        random_schedule = RandomScheduleGenerator().generate_schedule(courses)
        preferable_schedule = HerusticScheduleGenerator().generate_schedule(
            courses, pref
        )
        better_schedule = SimulatedAnnealingScheduleGenerator().generate_schedule(
            courses, pref, random_schedule
        )

        if best_schedule is None or random_schedule is None or better_schedule is None or preferable_schedule is None:
            print("\nNo se encontró ningún horario válido.")
        else:
            #print("Mejor horario encontrado con fuerza bruta:\n")
            #best_schedule.display()
            #display_statistics(best_schedule, pref)

            #print("\nHorario generado con el método aleatorio:\n")
            #random_schedule.display()
            #display_statistics(random_schedule, pref)

            #print("\nMejor horario encontrado con recocido simulado:\n")
            #better_schedule.display()
            #display_statistics(better_schedule, pref)

            print("\nHorario generado con el método heurístico:\n")
            preferable_schedule.display()
            display_statistics(preferable_schedule, pref)
