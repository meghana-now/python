n=int(input("Enter a number: "))
n1=0
while n!=0:
    n1*=10
    n1+=n%10
    n=n//10

print("The reverse of the number is:", n1)
