from datetime import date , time , datetime
# calling the today
#function of date class
today = date.today()
now = datetime.now()
print("Today date is", today)
print("\nCurrent date and time is", now)

#printing date's components
print("Date components:", today.day , today.month , today.year)