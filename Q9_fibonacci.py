# Description:
# Stage 1: Ask the user how many numbers they want
# Stage 2: Validate that n is a positive number
# Stage 3: Start with a=0 and b=1
# Stage 4: Loop n times, print a each time
#          then update a and b using a,b = b, a+b
# Stage 5: Print a new line at the end

n = int(input("How many Fibonacci numbers do you want? "))

if n <= 0:
    print("Please enter a positive integer.")
else:
    a, b = 0, 1
    print("Fibonacci sequence:")
    for _ in range(n):
        print(a, end=" ")
        a, b = b, a + b
    print()