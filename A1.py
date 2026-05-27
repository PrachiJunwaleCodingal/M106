#note- We only check till square root because: If a number has a factor bigger than √number, it must also have a smaller factor already checked.
#EX- 16=sqrt(16)=4, so check whether 4 is divided by 2,3,4 . if yes then its not prime
from math import sqrt 
number = int(input("Enter your number : "))
print("\n")
if number > 1:
    # check if number is divisible from 2 to number/2
    for i in range(2, int(sqrt(number))+1):
        if (number % i) == 0:
            print(number, "is not a prime number")
            break
    else:
        print(number, "is a prime number")
else:
    print(number, "is not a prime number") #for 0,negative