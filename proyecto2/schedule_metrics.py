from collections import defaultdict
from schedule import Schedule


def count_days(schedule):
    days = set()
    for group in schedule.groups:
        for slot in group.slots:
            days.add(slot.day)
    return len(days)


def count_gaps(schedule):
    days_slots = defaultdict(list)
    
    # agrupar por dia
    for group in schedule.groups:
        for slot in group.slots:
            days_slots[slot.day].append((slot.start_time, slot.end_time))
    
    total_gaps = 0
    for day, intervals in days_slots.items():
        intervals.sort()
        
        # contar separaciones entre clases
        for i in range(len(intervals) - 1):
            prev_end = intervals[i][1]
            next_start = intervals[i + 1][0]
            if next_start > prev_end:
                total_gaps += 1
    
    return total_gaps


def average_start_time(schedule):
    start_times = []
    for group in schedule.groups:
        for slot in group.slots:
            start_times.append(slot.start_time)
    
    if not start_times:
        return 12.0
    
    return sum(start_times) / len(start_times)


def get_days_schedule(schedule):
    days_schedule = {}
    
    for group in schedule.groups:
        for slot in group.slots:
            if slot.day not in days_schedule:
                days_schedule[slot.day] = []
            days_schedule[slot.day].append(
                (slot.start_time, slot.end_time, group.course_code, group.id)
            )
    
    return days_schedule
