units=int(input("Enter the number of units consumed: "))
bill=0
if units>=200:
    bill+=100*2+100*3+(units-200)*5
elif units>100 :
    bill+=100*2+(units-100)*3
else:
   bill+=units*2
print("The electricity bill is:",bill)