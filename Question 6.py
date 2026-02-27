def days_since_birthday(birthday):
    """
    birthday: string in format "DD-MM-YYYY"
    Returns the number of days that have passed since the birthday,
    counting only full years (excluding the birth year and the current year).
    """

    # Split the string to extract the year
    parts = birthday.split("-")
    birth_year = int(parts[2])

    # Define current year
    current_year = 2026

    total_days = 0

    # Loop through full years only
    for year in range(birth_year + 1, current_year):

        # Check if the year is a leap year
        if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0):
            total_days += 366
        else:
            total_days += 365

    return total_days


# My birthday (May 8, 2006)
print(days_since_birthday("08-05-2006"))