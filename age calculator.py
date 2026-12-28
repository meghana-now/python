from datetime import date
day=int(input("Enter your birth date: "))
month=int(input("Enter your birth month: "))
year=int(input("Enter your birth year: "))
today=date.today()
dob=date(year,month,day)
age=today.year-dob.year
if(today.month,today.day)<(dob.month,dob.day):
    age-=1
print("Your age is:", age)
 