# Description:
# Stage 1: Ask the user to enter a value for n
# Stage 2: Create a function is_prime() that checks
#          if a number is divisible by any number
#          up to its square root
# Stage 3: Loop from 2 to n and collect all numbers
#          that pass the is_prime() check
# Stage 4: Print all prime numbers found
# Stage 5: If no primes found, print a message

n = int(input("Enter the value of n: "))

def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

primes = [i for i in range(2, n + 1) if is_prime(i)]

if primes:
    print(f"Prime numbers between 1 and {n}:")
    print(", ".join(map(str, primes)))
else:
    print("No prime numbers found in that range.")