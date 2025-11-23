import os
from brute_force_schedule_generator import (
    BruteForceScheduleGenerator as BruteForceGenerator,
)
from course_reader import load_courses_from_csv
from herustic_schedule_generator import HerusticScheduleGenerator
from random_schedule_generator import RandomScheduleGenerator
from simulated_annealing_schedule_generator import SimulatedAnnealingScheduleGenerator
from statistics_generator import display_statistics
from schedule_scorer import ScoringPreferences


class TimetablingApp:

    def run(self):
        print("Generador de Horarios Universitarios")
        print("-" * 60)

        print("Cargando cursos...")
        route = os.path.join(os.path.dirname(__file__), "../horarios.csv")
        all_courses = load_courses_from_csv(route)

        # Preferencia de horario (am/pm)
        while True:
            pref = input("Indique su preferencia de horario (am/pm) o n si no tiene preferencias: ").strip().lower()
            if pref in ["am", "pm", "n"]:
                break
            print("Por favor ingresa 'am', 'pm' o 'n'.")
        
        if pref == "n":
            pref = None
        
        # Crear objeto de preferencias
        scoring_prefs = ScoringPreferences()
        
        # Preferencia por almuerzo
        while True:
            resp = input("¿Desea tener una hora de almuerzo? (s/n): ").strip().lower()
            if resp in ["s", "n"]:
                scoring_prefs.enable_lunch_break = (resp == "s")
                break
            print("Por favor ingresa 's' o 'n'.")
        
        # Preferencia por minimizar cajones (gaps)
        while True:
            resp = input("¿Desea minimizar el número de cajones (gaps)? (s/n): ").strip().lower()
            if resp in ["s", "n"]:
                scoring_prefs.enable_gaps = (resp == "s")
                break
            print("Por favor ingresa 's' o 'n'.")
        
        # Preferencia por minimizar días
        while True:
            resp = input("¿Desea minimizar el número de días de clases? (s/n): ").strip().lower()
            if resp in ["s", "n"]:
                scoring_prefs.enable_days = (resp == "s")
                break
            print("Por favor ingresa 's' o 'n'.")

        courses = []
        while True:
            course = (
            input(
                "Ingrese el código de un curso a agregar (sin guion) o 'done' sin comillas para terminar: "
                )
                .strip()
                .upper()
            )
            if course == "DONE":
                break
            elif course in all_courses.keys():
                courses.append(all_courses[course])
                print(f"Curso agregado: {all_courses[course].name}")
            else:
                print("Lo sentimos, el curso no está registrado.")

        print("\nBuscando el mejor horario...")
        #best_schedule = BruteForceGenerator().generate_schedule(courses, pref, scoring_prefs)
        random_schedule = RandomScheduleGenerator().generate_schedule(courses)
        preferable_schedule = HerusticScheduleGenerator().generate_schedule(
            courses, pref, scoring_prefs
        )
        better_schedule = SimulatedAnnealingScheduleGenerator().generate_schedule(
            courses, pref, preferable_schedule, scoring_prefs
        )

        if random_schedule is None or better_schedule is None or preferable_schedule is None:
            print("\nNo se encontró ningún horario válido.")
        else:
            #print("Mejor horario encontrado con fuerza bruta:\n")
            #best_schedule.display()
            #display_statistics(best_schedule, pref)

            print("\nHorario generado con el método aleatorio:\n")
            random_schedule.display()
            display_statistics(random_schedule, pref)

            print("\nHorario generado con el método heurístico:\n")
            preferable_schedule.display()
            display_statistics(preferable_schedule, pref)

            print("\nMejor horario encontrado con recocido simulado:\n")
            better_schedule.display()
            display_statistics(better_schedule, pref)
