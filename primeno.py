#Python program to check if a no. is prime
#Tke input from the user
num=int(input("Enter a no:"))
#Check if number is greater than 1 (since primes are > 1)
if num >1:
    #Loop only up to the square root of num for efficiency
    for i in range(2, int(num **0.5) + 1):
        #If num is divisible by any number, it's not prime
        if num % i==0:
            print(f"{num} is not a prime no")
            break
        #if no divisors were found, the no. is prime
    else: 
        print(f"{num} is a prime no")
else:
    #Numbers less than 2 are not prime
    print(f"{num} is not a prime no")