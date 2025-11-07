from timetabling_app import TimetablingApp
from course import Course
from group import Group
from time_slot import TimeSlot
import schedule_metrics as metrics


def create_sample_courses():
    # definir horarios
    lunes_8_10 = TimeSlot(day="lunes", start_time=8, end_time=10)
    lunes_10_12 = TimeSlot(day="lunes", start_time=10, end_time=12)
    lunes_13_15 = TimeSlot(day="lunes", start_time=13, end_time=15)
    
    martes_8_10 = TimeSlot(day="martes", start_time=8, end_time=10)
    martes_13_15 = TimeSlot(day="martes", start_time=13, end_time=15)
    
    miercoles_10_12 = TimeSlot(day="miercoles", start_time=10, end_time=12)
    miercoles_14_16 = TimeSlot(day="miercoles", start_time=14, end_time=16)
    
    # CI0110
    ci_grupo1 = Group(id=1, course_code="CI0110", slots=[lunes_8_10, miercoles_10_12])
    ci_grupo2 = Group(id=2, course_code="CI0110", slots=[martes_13_15])
    
    curso_ci = Course(code="CI0110", name="Introducción a la Computación", 
                      groups=[ci_grupo1, ci_grupo2])
    
    # MA1005
    ma_grupo1 = Group(id=1, course_code="MA1005", slots=[lunes_10_12, miercoles_14_16])
    ma_grupo2 = Group(id=2, course_code="MA1005", slots=[lunes_13_15])
    
    curso_ma = Course(code="MA1005", name="Cálculo I", 
                      groups=[ma_grupo1, ma_grupo2])
    
    return [curso_ci, curso_ma]


def display_schedule(app, schedule):
    print("Mejor horario: ")
    
    stats = app.get_schedule_stats(schedule)
    days_schedule = metrics.get_days_schedule(schedule)
    
    # mostrar por dia
    for day in sorted(days_schedule.keys()):
        print(f"\n{day.upper()}:")
        slots = sorted(days_schedule[day])
        for start, end, code, gid in slots:
            print(f"  {start:02d}:00 - {end:02d}:00  |  {code} (Grupo {gid})")
    
    # estadisticas
    print("Estadisticas:")
    print(f"  Días de clase: {stats['days']}")
    print(f"  Huecos entre clases: {stats['gaps']}")
    print(f"  Hora promedio de inicio: {stats['avg_start_time']:.1f}:00")

def main():
    print("Generador de Horarios Universitarios")
    print("-" * 60)
    
    while True:
        pref = input("Indique su preferencia de horario (am/pm): ").strip().lower()
        if pref in ['am', 'pm']:
            break
        print("Por favor ingresa 'am' o 'pm'")
    
    courses = create_sample_courses()
    
    app = TimetablingApp()
    app.set_preference(pref)
    
    print("\nBuscando el mejor horario...")
    best_schedule = app.find_best_schedule(courses)
    
    if best_schedule is None:
        print("\nNo se encontró ningún horario válido.")
    else:
        display_schedule(app, best_schedule)


if __name__ == "__main__":
    main()


