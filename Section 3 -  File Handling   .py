# Task 1 : 
"""
Q6. Create a Student Report System: (3 Marks)
• Create 'report.txt' with 5 students and marks:
Rahul-85, Priya-90, Rohan-78, Sneha-92, Amit-65
• Read file and print only students with marks > 80
• Handle FileNotFoundError with finally block
"""

try:
    with open("report.txt", "r") as file:
        for line in file:
            name, marks = line.strip().split("-")
            if int(marks) > 80:
                print(f"{name} scored {marks}")
except FileNotFoundError:
    print("File not found. Please create 'report.txt' with the required data.")
finally:
    print("Report generation completed.")



# Task 2 : -
"""
7. Create an Employee File System: (3 Marks)
• Create 'employees.txt' with 3 employees
• Read the file and print
• Append 2 more employees
• Read updated file
• Delete the file and verify using os.path.exists()
"""

import os
# Create 'employees.txt' with 3 employees
with open("employees.txt", "w") as file:
    file.write("John Doe\nJane Smith\nAlice Johnson\n")
# Read the file and print
with open("employees.txt", "r") as file:
    print("Employees:")
    print(file.read())
# Append 2 more employees
with open("employees.txt", "a") as file:
    file.write("Bob Brown\nCharlie Davis\n")
# Read updated file
with open("employees.txt", "r") as file:
    print("Updated Employees:")
    print(file.read())  
# Delete the file and verify using os.path.exists()
os.remove("employees.txt")
if not os.path.exists("employees.txt"):
    print("File successfully deleted.")
else:
    print("File deletion failed.")

        