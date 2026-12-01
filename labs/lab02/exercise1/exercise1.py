# Lab 02 Exercise 1: Mall Parking

import math

# Car 1
plate1 = "WXY 1234"
def time_to_minutes(hour, minute):
    minutes_parked = hour * 6 + minute
    return minutes_parked

def calculate_parking_fee(minutes_parked):
    if minutes_parked <= 15:
        fee = 0
    else:
        extra_hours = math.ceil((minutes_parked - 60) / 60)
        fee = 3 + extra_hours * 2
        if fee > 20:
            fee = 20
            return fee 


# Car 2
plate2 = "BKT 88"
entry_hour2 = 10
entry_minute2 = 0
exit_hour2 = 12
exit_minute2 = 30

entry_in_minutes2 = entry_hour2 * 60 + entry_minute2
exit_in_minutes2 = exit_hour2 * 60 + exit_minute2
minutes_parked2 = exit_in_minutes2 - entry_in_minutes2

if minutes_parked2 <= 15:
    fee2 = 0
else:
    extra_hours2 = math.ceil((minutes_parked2 - 60) / 60)
    fee2 = 3 + extra_hours2 * 2
    if fee2 > 20:
        fee2 = 20

print(f"{plate2}: {minutes_parked2} min, RM{fee2:.2f}")

# Car 3
plate3 = "SAB 7701"
entry_hour3 = 9
entry_minute3 = 15
exit_hour3 = 20
exit_minute3 = 40

entry_in_minutes3 = entry_hour3 * 60 + entry_minute3
exit_in_minutes3 = exit_hour3 * 60 + exit_minute3
minutes_parked3 = exit_in_minutes3 - entry_in_minutes3

if minutes_parked3 <= 15:
    fee3 = 0
else:
    extra_hours3 = math.ceil((minutes_parked3 - 60) / 60)
    fee3 = 3 + extra_hours3 * 2
    if fee3 > 20:
        fee3 = 20

print(f"{plate3}: {minutes_parked3} min, RM{fee3:.2f}")
