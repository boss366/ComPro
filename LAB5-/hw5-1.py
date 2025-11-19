from datetime import datetime, timedelta
import math


def parse_time(t):
    return datetime.strptime(t, "%H:%M")


def get_period(dt):

    if dt.time() >= datetime.strptime("06:00", "%H:%M").time() and dt.time() <= datetime.strptime("18:00",
                                                                                                  "%H:%M").time():
        return 'day'
    else:
        return 'night'


def calculate_parking_fee(start_time_str, end_time_str):
    start = parse_time(start_time_str)
    end = parse_time(end_time_str)

    if end <= start:
        end += timedelta(days=1)

    total_fee = 0
    current = start

    while current < end:
        period = get_period(current)

        if period == 'day':

            next_boundary = current.replace(hour=18, minute=0, second=0, microsecond=0)
            if next_boundary <= current:
                next_boundary += timedelta(days=1)
        else:

            if current.time() <= datetime.strptime("05:59", "%H:%M").time():
                next_boundary = current.replace(hour=6, minute=0)
            else:
                next_boundary = (current + timedelta(days=1)).replace(hour=6, minute=0)

        period_end = min(end, next_boundary)
        duration = (period_end - current).total_seconds() / 3600
        hours = math.ceil(duration)

        if period == 'day':
            if hours > 8:
                fee = 200
            else:
                fee = 30 + max(0, hours - 1) * 20
        else:
            fee = 100

        total_fee += fee
        current = period_end

    print(int(total_fee))
start_time = input().strip()
end_time = input().strip()
calculate_parking_fee(start_time, end_time)