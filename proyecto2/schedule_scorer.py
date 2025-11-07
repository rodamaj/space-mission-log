from schedule import Schedule
import schedule_validator as validator
import schedule_metrics as metrics

# pesos para el scoring (menor score = mejor horario)
W_DAYS = 100.0
W_GAPS = 50.0
W_PREFERENCE = 20.0

# targets para preferencias
AM_TARGET = 9.0   # para quien prefiere mañanas
PM_TARGET = 14.0  # para quien prefiere tardes


def calculate_preference_penalty(schedule, preference):
    if preference is None:
        return 0.0
    
    avg_start = metrics.average_start_time(schedule)
    target = AM_TARGET if preference == 'am' else PM_TARGET
    
    return abs(avg_start - target)


def score_schedule(schedule, preference=None):
    # obligatorio: almuerzo
    if not validator.has_lunch_break(schedule):
        return float('inf')
    
    # calcular metricas
    days = metrics.count_days(schedule)
    gaps = metrics.count_gaps(schedule)
    pref_penalty = calculate_preference_penalty(schedule, preference)
    
    # formula del score
    score = W_DAYS * days + W_GAPS * gaps + W_PREFERENCE * pref_penalty
    
    return score
