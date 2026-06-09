# Description:
# Stage 1: Create an empty list to store the numbers
# Stage 2: Loop 5 times, each time ask the user for
#          a number, convert with float() and add to list
# Stage 3: Add all numbers together and divide by 5
#          to get the mean
# Stage 4: Convert the mean to a string using str()
# Stage 5: Print the result

numbers = []
for i in range(1, 6):
    num = float(input(f"Enter number {i}:"))
    numbers.append(num)
    
mean = sum(numbers) / len(numbers)
mean_str = str(mean)
print(f"The mean of the 5 numbers: {mean_str}")