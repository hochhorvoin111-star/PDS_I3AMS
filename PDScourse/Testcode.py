""" def letter_grade(score):
    if score < 0 or score > 100:
        return "Invalid"
    elif score >= 97:
        return "A+"
    elif score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


for score in [99, 90, 85.5, 72, 60, 59.9, -5, 101]:
    print(f"{score:>5} -> {letter_grade(score)}")  """

# (a) leap year with ONE boolean expression
def is_leap(year):
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0


# (b) days in a month
def days_in_month(month, year):
    if month < 1 or month > 12:
        return None
    elif month == 2:
        if is_leap(year):
            return 29
        else:
            return 28
    elif month in (4, 6, 9, 11):
        return 30
    else:
        return 31


# (c) print whether each year is leap
for year in [1900, 2000, 2024, 2026]:
    if is_leap(year):
        print(year, "leap")
    else:
        print(year, "not leap")

# Days in month tests
print("Feb 2024:", days_in_month(2, 2024),
      "| Feb 2026:", days_in_month(2, 2026),
      "| Apr:", days_in_month(4, 2026),
      "| month 13:", days_in_month(13, 2026))

# (d) count leap years from 2000 to 2100 (both included)
count = 0
for year in range(2000, 2101):
    if is_leap(year):
        count = count + 1
print("Leap years from 2000 to 2100:", count)