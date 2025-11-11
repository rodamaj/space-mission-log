import schedule_metrics as metrics
import schedule_validator as validator
import schedule_scorer as scorer


def get_schedule_stats(schedule, time_preference):
    return {
        "days": metrics.count_days(schedule),
        "gaps": metrics.count_gaps(schedule),
        "has_lunch": validator.has_lunch_break(schedule),
        "avg_start_time": metrics.average_start_time(schedule),
        "score": scorer.score_schedule(schedule, time_preference),
    }


def display_statistics(schedule, time_preference):
    stats = get_schedule_stats(schedule, time_preference)

    print("Estadísticas:")
    print(f"  Días de clase: {stats['days']}")
    print(f"  Cajones entre clases: {stats['gaps']}")
    print(f"  Receso para almuerzo: {'Sí' if stats['has_lunch'] else 'No'}")
    print(f"  Hora promedio de inicio: {round(stats['avg_start_time'])}:00")
    print(f"  Costo total del horario: {round(stats['score'], 2)}")
