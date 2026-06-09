# Description:
# Stage 1: Import the calendar module
# Stage 2: Ask the user to enter a year and month
# Stage 3: Try to convert month to a number
#          if it fails, look it up by name
# Stage 4: Validate that the month is between 1 and 12
# Stage 5: Print the calendar for that month and year

import calendar

year_input = input("Enter the year: ")
month_input = input("Enter the month (number or full name): ").strip()

year = int(year_input)

try:
    month = int(month_input)
except ValueError:
    month_names = [m.lower() for m in calendar.month_name]
    if month_input.lower() in month_names:
        month = month_names.index(month_input.lower())
    else:
        print("Invalid month entered.")
        exit()
        
if 1 <= month <= 12:
    print(calendar.month(year, month))
else:
    print(calendar.month (year, month))
    
