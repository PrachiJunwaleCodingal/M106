def SieveOfEratosthenes(num):
    prime = [True for i in range(num+1)]#we assumed all are prime
    p = 2    #as its first prime number
    while (p * p <= num): #We only need to check num up to √num.
        if (prime[p] == True):
            for i in range(p * p, num+1, p): #Mark all multiples of p(=2) as False (not prime).
                prime[i] = False
        p += 1

    for p in range(2, num+1):
        if prime[p]:  #p==True means prime number
            print(p)

num = int(input("Enter a number"))
print("Following are the prime numbers smaller")
print("than or equal to", num)
SieveOfEratosthenes(num)