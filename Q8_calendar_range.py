# Description:
# Stage 1: Import the calendar module
# Stage 2: Create a function to parse month input
#          accepting either a number or a name
# Stage 3: Ask the user for a year, start month
#          and end month
# Stage 4: Validate that both months are between
#          1 and 12 and start is not after end
# Stage 5: Loop from start month to end month
#          and print the calendar for each

import calendar

def parse_month(value):
    try:
        return int(value)
    except ValueError:
        month_names = [m.lower() for m in calendar.month_name]
        v = value.strip().lower()
        if v in month_names:
            return month_names.index(v)
        raise ValueError(f"'{value}' is not a valid month.")

year        = int(input("Enter the year: "))
start_month = parse_month(input("Enter the start month: "))
end_month   = parse_month(input("Enter the end month: "))

if not (1 <= start_month <= 12 and 1 <= end_month <= 12):
    print("Month values must be between 1 and 12.")
elif start_month > end_month:
    print("Start month must not be after end month.")
else:
    for m in range(start_month, end_month + 1):
        print(calendar.month(year, m))