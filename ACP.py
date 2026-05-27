from math import sqrt

print("Two-digit prime numbers are:")

for num in range(10, 100):  # all 2-digit numbers
    if num > 1:
        for i in range(2, int(sqrt(num)) + 1):
            if num % i == 0:
                break
        else:
            print(num, end=" ")