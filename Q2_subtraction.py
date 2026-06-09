# Description:
# Stage 1: Get two numbers A and B from the user
#          and convert them to decimals using float()
# Stage 2: if A is greater than B, subtract B from A
#          and print "A-B=diff"
# Stage 3: elif B is greater than A, subtract A from B
#          and print "B-A=diff"
# Stage 4: else if they are equal, print
#          "A and B are the same"

A = float(input("Enter value for A: "))
B = float(input("Enter value for B: "))
if A > B:
    diff = A-B
    print(f"A-B={diff}")
elif B > A:
    diff = B - A
    print(f"B-A={diff}")
else:
    print("A and B are the same")