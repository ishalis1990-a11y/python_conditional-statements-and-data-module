city=input("Enter your city")
temperature=float(input("Enter the temperature"))
print("The city is",city)
print("The temperature is",temperature)

if temperature>35:
    print("It is the hottest day")

if temperature>30:
    print("It is hot")        
else:
    print("It is not a hot day")


if temperature>40:
    print("It is the hottest day") 
elif temperature>35:
    print("It is a hot day") 
else:
    print("It is not a hot day")

import datetime
import calendar

now = datetime.datetime.now()
print(now)
print(calendar.calendar(now.year))
    
