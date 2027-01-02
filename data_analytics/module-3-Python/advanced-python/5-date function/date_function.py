# what is date function in python ?
# In Python, the date function is part of the `datetime` module, which provides classes for manipulating dates and times.
# The `date` class specifically represents a date (year, month, and day) in an idealized calendar.

# formate of date function in python is as follows:
# from datetime import date
# # You can create a date object using the `date` class by providing the year, month, and day as arguments. For example:
# from datetime import date

# Create a date object for January 1, 2023
# my_date = date(2023, 1, 1)
# print(my_date)  # Output: 2023-01-01

# create dynamic date object using today() method
# You can also create a date object representing the current date using the `today()` method of the `date` class. For example:

# today=date.today()
# print("Today's date:", today)  # Output: Today's date: YYYY-MM-DD (current date)    


# now we can also get the current year, month and day using the `year`, `month`, and `day` attributes of the date object. For example:
# from datetime import date
# today = date.today()
# print("Current year:", today.year)  # Output: Current year: YYYY
# print("Current month:", today.month)  # Output: Current month: MM
# print("Current day:", today.day)  # Output: Current day: DD



# used datetime we used to print current time zone date and time of systems 
# import datetime
# print(datetime.datetime.now())

# print all formate of date & time 

import datetime
from datetime import date 
print("current date & time",datetime.datetime.now())
my_date = date(2023, 1, 1)
print(my_date)  # Output: 2023-01-01
today=date.today()
print("Today's date:", today)  # Output: Today's date: YYYY-MM-DD (current date) 

today1 = date.today()
print("Current year:", today1.year)  # Output: Current year: YYYY
print("Current month:", today1.month)  # Output: Current month: MM
print("Current day:", today1.day)  # Output: Current day: DD

