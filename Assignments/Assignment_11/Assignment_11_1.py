No = int(input("Enter a number: "))
count = 0
for i in range(1,No+1):
    if No % i ==0:
        count = count + 1

if count ==2:
        print(No,"is prime number")

else:
        print(No,"is not prime number")