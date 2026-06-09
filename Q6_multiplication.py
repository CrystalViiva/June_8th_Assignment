# Description:
# Stage 1: Start an outer loop from 2 to 12
#          to go through each table
# Stage 2: Print the heading for each table
# Stage 3: Start an inner loop from 1 to 12
#          to print each line of the table
# Stage 4: Multiply the outer and inner loop
#          numbers and print the result

for i in range (2, 13):
    print(f"\n--- Multiplication Table of {i} ---")
    for j in range(1, 13):
        print(f"{i} x {j} = {i * j}")