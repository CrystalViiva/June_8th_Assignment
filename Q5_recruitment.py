# Description:
# Stage 1: Get name, gender and age from the user
# Stage 2: Check age policy first - reject if below
#          18 or above 50
# Stage 3: If male, check age to assign department:
#          under 25 = Customer Care
#          under 45 = Engineering
#          else = Security
# Stage 4: If female, check age to assign department:
#          under 31 = Customer Care
#          else = Admin
# Stage 5: Print the assigned department

name = input("Enter applicant name: ")
gender = input("Enter gender (male/female): ").strip().lower()
age = int(input("Enter age: "))
if age < 18 or age > 50:
    print (f"Sorry {name}, you do not meet the required age.")
    
elif gender == "male":
    if age < 25:
        dept = "Customer Care"
    elif age < 45:
        dept = "Engineering"
    else:
        dept = "Security"
    print(f"{name} is placed in the {dept} department.")
    
elif gender == "female":
    if age < 31:
        dept = "Customer Care"
    else: 
        dept = "Admin"
    print(f"{name} is placed in the {dept} department.")

else:
    print("Invalid gender. Please enter 'male' or 'female'.")
        